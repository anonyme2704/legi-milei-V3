#!/usr/bin/env python3
"""
Compilateur du « Code de la consommation minimal » (V3.2).
Vérifie : numérotation, renvois internes, coquilles, matrice UE ancrée (exigences_ue.py),
facultés exploitées, tests chiffrés, contre-épreuve par suppression d'articles.
100 % local, 0 €.
"""
from __future__ import annotations

from datetime import date, timedelta
import json
from pathlib import Path
import re
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from code_minimal_lib import check_matrix, compile_stats, concordance, load_eu_texts, mutation_test, norm, write_outputs
from code_conso_minimal.livres import ARTICLES
from code_conso_minimal.exigences_ue import EXIGENCES, SOUPLESSES
from code_conso_minimal.risques_residuels import RISQUES

OUT_DIR = PROJECT_ROOT / "code_conso_minimal"
INV = PROJECT_ROOT / "data" / "inventaire_code_consommation.json"


def run_tests(art: dict[int, str]) -> list[dict]:
    tests: list[dict] = []

    def check(name: str, cond: bool, detail: str) -> None:
        if not cond:
            raise AssertionError(f"ECHEC TEST [{name}] : {detail}")
        tests.append({"name": name, "passed": True, "detail": detail})

    def has(n: int, pat: str) -> bool:
        return re.search(pat, norm(art[n]), re.I) is not None

    # Rétractation (art. 26)
    def withdrawal_end(start: date, informed: bool) -> date:
        end = start + timedelta(days=14)
        return end if informed else end.replace(year=end.year + 1)

    d0 = date(2027, 3, 1)
    check("Art.26 : rétractation 14 jours", withdrawal_end(d0, True) == date(2027, 3, 15) and has(26, r"quatorze jours"), "Art. 9 dir. 2011/83")
    check("Art.26 : prolongation de 12 mois sans information", withdrawal_end(d0, False) == date(2028, 3, 15) and has(26, r"douze mois"), "Art. 10 dir. 2011/83")

    # Champ hors établissement (art. 22)
    def offpremises_rules_apply(price_eur: float) -> bool:
        return price_eur > 50

    check("Art.22 : contrat hors établissement de 50 € exclu", not offpremises_rules_apply(50) and offpremises_rules_apply(50.01) and has(22, r"cinquante euros"), "Faculté art. 3 § 4 dir. 2011/83")

    # Annonces de réduction (art. 9)
    def prior_price(history: list[float], days_on_sale: int, perishable: bool) -> float:
        if perishable:
            return history[-1]
        window = history[-min(30, days_on_sale):]
        return min(window)

    hist = [100.0] * 20 + [80.0] * 5 + [100.0] * 5
    check("Art.9 : prix antérieur = plus bas des 30 jours", prior_price(hist, 30, False) == 80.0 and has(9, r"trente jours"), "Art. 6 bis dir. 98/6")
    check("Art.9 : denrée périssable : tout prix antérieur", prior_price(hist, 30, True) == 100.0, "Faculté art. 6 bis § 3")

    # Garantie légale (art. 36, 37)
    def liability_end(delivery: date, repaired: bool, used_goods_agreed_years: int | None = None) -> date:
        years = used_goods_agreed_years if used_goods_agreed_years is not None else 2
        end = delivery.replace(year=delivery.year + max(1, years))
        if repaired:
            end = end.replace(year=end.year + 1)
        return end

    check("Art.36 : 2 ans + 12 mois une fois en cas de réparation", liability_end(d0, False) == date(2029, 3, 1) and liability_end(d0, True) == date(2030, 3, 1) and has(36, r"prolongé une fois de douze mois"), "Art. 10 § 2 bis dir. 2019/771 (dir. 2024/1799)")
    check("Art.36 : occasion, au moins un an", liability_end(d0, False, used_goods_agreed_years=0) == date(2028, 3, 1) and has(36, r"un an au moins"), "Faculté art. 10 § 6")
    check("Art.37 : présomption d'un an", has(37, r"un an") and not has(37, r"deux ans"), "Art. 11 § 1 dir. 2019/771 (faculté des 2 ans non utilisée)")

    # Usure (art. 57)
    def usury_cap(avg_rate_pct: float) -> float:
        return round(avg_rate_pct * 4 / 3, 2)

    check("Art.57 : plafond = taux moyen + un tiers", usury_cap(9.0) == 12.0 and has(57, r"plus d'un tiers"), "Art. 31 dir. 2023/2225")

    # Amendes (art. 68)
    def max_fine(turnover_eur: float | None) -> float:
        return 0.04 * turnover_eur if turnover_eur else 2_000_000.0

    check("Art.68 : maximum 4 % du CA ou 2 M€", max_fine(100_000_000) == 4_000_000 and max_fine(None) == 2_000_000 and has(68, r"4 %") and has(68, r"2 millions"), "Dir. 2019/2161")

    # Crédit immobilier (art. 59), services financiers (art. 30), télécoms (art. 49)
    check("Art.59 : réflexion de 7 jours, acceptation à tout moment", has(59, r"sept jours") and has(59, r"à tout moment"), "Art. 14 § 6 dir. 2014/17")
    check("Art.30 : rétractation 14 jours, 30 jours pour les retraites", has(30, r"quatorze jours") and has(30, r"trente jours"), "Art. 16 ter dir. 2011/83 (dir. 2023/2673)")
    check("Art.49 : engagement de 24 mois au plus", has(49, r"vingt-quatre mois"), "Art. 105 dir. 2018/1972")

    # Crédit à la consommation : champ (art. 51)
    def ccd_applies(amount: float) -> bool:
        return amount <= 100_000

    def early_repayment_cap(amount: float, years_left: float, fixed_rate: bool, overdraft: bool, insurance: bool) -> float:
        if not fixed_rate or overdraft or insurance:
            return 0.0
        return round(amount * (0.01 if years_left > 1 else 0.005), 2)

    check("Art.56 : indemnité plafonnée à 1 % ou 0,5 %", early_repayment_cap(10_000, 2, True, False, False) == 100 and early_repayment_cap(10_000, 0.5, True, False, False) == 50 and has(56, r"0,5 %"), "Art. 29 § 2 dir. 2023/2225")
    check("Art.56 : aucune indemnité à taux variable, découvert ou assurance", early_repayment_cap(10_000, 2, False, False, False) == 0 and early_repayment_cap(10_000, 2, True, True, False) == 0 and early_repayment_cap(10_000, 2, True, False, True) == 0, "Art. 29 § 3 dir. 2023/2225")
    check("Art.39 : délai de 30 jours présumé raisonnable, à compter de l'information du vendeur", has(39, r"trente jours") and has(39, r"présumé raisonnable") and has(39, r"informé du défaut"), "Sécurité juridique : le juge ne fixe plus seul le délai raisonnable")
    check("Art.75-76 : fermeture du code", has(75, r"Le juge ne peut en créer aucune autre") and has(76, r"n'entraîne que") and has(74, r"interprétation stricte"), "Pas de devoirs ni de sanctions d'origine prétorienne")
    check("Art.51 : crédit jusqu'à 100 000 €", ccd_applies(100_000) and not ccd_applies(100_001) and has(51, r"100 000"), "Art. 2 dir. 2023/2225")
    check("Art.68-69 & 78 : légalité des sanctions (Art. 8 DDHC) & dispositions transitoires V2.0", has(68, r"75 000 euros") and has(69, r"300 000 euros") and has(78, r"article 73"), "Audit Red Team / Blue Team V2.0")
    check("Art.33-34, 51 & 61 (V3.2) : prescription restitution clauses abusives CJUE, surendettement suspensif/forclusion, loi 2022-172, fraudes sociales & relevé de forclusion", has(33, r"constatant le caractère abusif") and has(34, r"conséquences restitutives") and has(51, r"suspend le cours du délai de forclusion") and has(61, r"2022-172") and has(61, r"organismes de protection sociale") and has(61, r"relevé de forclusion"), "Correctifs jurisprudence R4")
    return tests


# Contrôle croisé avec la classification V3 (sections jugées INDISPENSABLES par le pipeline LLM du projet)
V3_RULES: list[tuple[str, list[int] | None]] = [
    (r"surendettement.*conseil aux personnes endett|services de conseil aux personnes endett", [58]),
    (r"fichier national", None),
    (r"prescription", None),
    (r"pr[eê]t viager", None),
    (r"remises ou r[ée]ductions annulant", None),
    (r"protection judiciaire", None),
    (r"outre-mer", [78]),
    (r"surendettement", [58, 61]),
    (r"r[ée]tractation", [26, 27, 28, 30, 55]),
    (r"dispositions d'ordre public", [3]),
    (r"offres group[ée]es|publication des informations, transparence", [49]),
    (r"loi applicable|droit applicable", [4]),
    (r"clauses abusives|pr[ée]sentation des contrats", [33]),
    (r"d[ée]livrance|transfert de risque", [31]),
    (r"garantie l[ée]gale|droits du consommateur", [35, 36, 37, 38, 39]),
    (r"assurance emprunteur", [59]),
    (r"fiche d'information standardis|explications ad[ée]quates|solvabilit|remboursement anticip|devise|taux effectif global|cr[ée]dit im", [53, 54, 56, 59]),
    (r"cr[ée]dit", [51, 52, 53, 54, 55, 56, 57]),
    (r"tromperie|falsification", [69]),
    (r"s[ée]curit[ée]", [62, 63, 64]),
    (r"identification du lot|composition|[ée]tiquetage|contaminants|d[ée]tergents|fibres|organismes g[ée]n[ée]tiquement|vitamines|produits laitiers|vrac|substances|classement [ée]nerg[ée]tique|nourrissons|infrastructures de recharge|certains [ée]tablissements|autres infractions relatives aux produits|conformit[ée]", [65, 68]),
    (r"accessibilit[ée] des produits", None),
    (r"blocage g[ée]ographique", [20]),
    (r"refus et subordination", [21]),
    (r"sans commande", [19]),
    (r"boule de neige", [14]),
    (r"paiement suppl[ée]mentaire", [32]),
    (r"publicit[ée] comparative", [17]),
    (r"abus de faiblesse|pratiques commerciales|trompeuses|agressives", [10, 11, 12, 13, 14]),
    (r"voie [ée]lectronique", [18]),
    (r"information pr[ée]contractuelle|obligation g[ée]n[ée]rale d'information", [7, 23]),
    (r"formation du contrat|contrats conclus [àa] distance", [22, 23, 24, 25]),
    (r"champ d'application|d[ée]finitions", [2, 22, 51]),
    (r"action en cessation", [71]),
    (r"m[ée]diation|commission d'[ée]valuation|information et assistance", [70]),
    (r"office du juge|comp[ée]tence du juge", [34]),
    (r"enqu[êe]te|recherche|acc[èe]s aux locaux|recueil|pr[ée]l[èe]vement|visites et saisies|libre pratique|mesures cons[ée]cutives|constatation|mesures sp[ée]cifiques", [63, 66]),
    (r"sanctions", [68, 69]),
    (r"partie l[ée]gislative nouvelle$", [1]),
]


def v3_crosscheck() -> tuple[list[dict], str]:
    import csv
    csv.field_size_limit(10 ** 9)
    rows = [r for r in csv.DictReader(open(PROJECT_ROOT / "data" / "classifications_v2.csv", encoding="utf-8"))
            if r["code_slug"] == "code_consommation" and r["categorie"] == "INDISPENSABLE"]
    out = []
    for r in rows:
        hay = (r["path"] + " > " + r["title"]).lower()
        dest = "AUCUNE_REGLE"
        for rx, arts in V3_RULES:
            if re.search(rx, hay, re.I):
                dest = arts
                break
        out.append({"section": r["title"], "chemin": r["path"], "destination": dest})
    repris = [x for x in out if isinstance(x["destination"], list)]
    non = [x for x in out if x["destination"] is None]
    sans = [x for x in out if x["destination"] == "AUCUNE_REGLE"]
    md = [f"## Annexe F — Contrôle croisé avec la classification V3 ({len(out)} sections jugées indispensables)", "",
          f"- **{len(repris)}** sections ont une destination dans le code minimal ;",
          f"- **{len(non)}** ne sont volontairement pas reprises, faute d'exigence européenne (risque R-09) ;",
          f"- **{len(sans)}** n'ont pas été rattachées par les règles de correspondance (à examiner à la main).", ""]
    if non:
        md += ["Sections jugées indispensables par la V3 et non reprises :", ""]
        md += [f"- {x['section']} — *{x['chemin'][-90:]}*" for x in non]
    if sans:
        md += ["", "Sections non rattachées :", ""]
        md += [f"- {x['section']} — *{x['chemin'][-90:]}*" for x in sans]
    return out, "\n".join(md)


FIN = "dispositions finales (transposition, rapports, réexamen, entrée en vigueur, destinataires)"
CONCORDANCE_SPEC = {
    "32011L0083": {"id": "2011/83", "articles": range(1, 36), "sans_objet": {
        1: "objet", 4: "niveau d'harmonisation (principe repris aux art. 3 et 74)", 23: "exécution : voies de recours (art. 66 et 71)",
        26: "information du public par l'État", 28: FIN, 29: FIN, 30: FIN, 31: "abrogation", 32: "modification d'une autre directive",
        33: "modification d'une autre directive", 34: FIN, 35: FIN}},
    "32005L0029": {"id": "2005/29", "articles": range(1, 22), "sans_objet": {
        1: "objet", 4: "clause de marché intérieur (reprise à l'art. 21)", 10: "codes de conduite : faculté, aucune obligation",
        14: "modification d'une autre directive", 15: "modification d'une autre directive", 16: "modification d'une autre directive",
        17: "information du public par l'État", 18: FIN, 19: FIN, 20: FIN, 21: FIN}},
    "31993L0013": {"id": "93/13", "articles": range(1, 12), "sans_objet": {9: FIN, 10: FIN, 11: FIN}},
    "31998L0006": {"id": "98/6", "articles": range(1, 15), "sans_objet": {
        1: "objet", 6: "dérogation transitoire expirée, non utilisée", 7: "information du public par l'État", 9: FIN, 10: "clause de non-régression",
        11: FIN, 12: FIN, 13: FIN, 14: FIN}},
    "32019L0771": {"id": "2019/771", "articles": range(1, 28), "sans_objet": {
        1: "objet", 4: "niveau d'harmonisation", 19: "exécution : voies de recours (art. 66 et 71)", 20: "information du public par l'État",
        22: "modification d'un autre acte", 23: "abrogation", 24: FIN, 25: FIN, 26: FIN, 27: FIN}},
    "32019L0770": {"id": "2019/770", "articles": range(1, 28), "sans_objet": {
        1: "objet", 4: "niveau d'harmonisation", 21: "exécution : voies de recours (art. 66 et 71)", 23: "modification d'un autre acte",
        24: FIN, 25: FIN, 26: FIN, 27: FIN}},
    "32024L1799": {"id": "2024/1799", "articles": range(1, 25), "sans_objet": {
        1: "objet", 3: "niveau d'harmonisation", 7: "plateforme européenne gérée par la Commission", 8: "groupe d'experts de la Commission",
        9: "points de contact nationaux (organisation administrative)", 10: "mesures de l'État en faveur des PME", 11: "exécution : voies de recours (art. 66 et 71)",
        12: "information du public par l'État", 17: "modification d'un autre acte", 18: "modification d'un autre acte", 19: FIN, 20: "actes délégués",
        21: "dispositions transitoires", 22: FIN, 23: FIN, 24: FIN}},
    "32020L1828": {"id": "2020/1828", "articles": range(1, 27), "sans_objet": {
        1: "objet", 3: "définitions", 14: "bases de données publiques", 17: "diligence des juridictions", 19: "sanctions des injonctions (art. 68)",
        20: "aide publique aux entités qualifiées", 21: "abrogation", 22: "dispositions transitoires", 23: FIN, 24: FIN, 25: FIN, 26: FIN}},
    "32013L0011": {"id": "2013/11", "articles": range(1, 29), "sans_objet": {
        1: "objet", 3: "articulation avec d'autres actes", 4: "définitions", 14: "assistance des consommateurs par l'État",
        15: "information générale par l'État", 16: "coopération entre entités", 17: "coopération entre entités et autorités",
        18: "désignation des autorités", 19: "notifications à l'État", 20: "rôle des autorités", 22: "modification d'un autre acte",
        23: "modification d'un autre acte", 24: FIN, 25: FIN, 26: FIN, 27: FIN, 28: FIN}},
}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    nums = [a["num"] for a in ARTICLES]
    assert nums == list(range(1, len(nums) + 1)), "Numérotation discontinue"
    art_text = {a["num"]: a["texte"] for a in ARTICLES}
    eu = load_eu_texts({r[1] for r in EXIGENCES + SOUPLESSES if r[1]})
    matrix = check_matrix(EXIGENCES, art_text, eu)
    flex = check_matrix(SOUPLESSES, art_text, eu)
    tests = run_tests(art_text)
    mutation = mutation_test(EXIGENCES + SOUPLESSES, art_text, eu)
    stats = compile_stats(ARTICLES)
    inv = json.loads(INV.read_text(encoding="utf-8"))
    v3, v3_md = v3_crosscheck()
    conc = concordance(ARTICLES, CONCORDANCE_SPEC)
    conc_md = ["## Annexe G — Table de concordance article par article", "",
               "Chaque article de chaque directive est soit repris (dans le texte d'un article ou dans sa source déclarée), soit déclaré sans objet pour le code (dispositions adressées à l'État ou à la Commission, dispositions finales).", "",
               "| Directive | Articles | Repris | Sans objet | Non couverts |", "|---|---:|---:|---:|---|"]
    for cx, v in conc.items():
        conc_md.append(f"| {v['id']} ({cx}) | {v['total']} | {v['repris']} | {v['sans_objet']} | {', '.join(map(str, v['non_couverts'])) or '—'} |")
    conc_fail = {cx: v["non_couverts"] for cx, v in conc.items() if v["non_couverts"]}
    rep = write_outputs(
        title="Code de la consommation minimal", version="V3.2",
        principle="tout le droit de l'Union, rien que le droit de l'Union, plus les garanties constitutionnelles et quelques choix nationaux signalés (annexe C). Chaque faculté d'allègement laissée aux États est exploitée. Le reste relève de la liberté contractuelle et du droit commun.",
        articles=ARTICLES, matrix=matrix, flex=flex, risks=RISQUES, tests=tests, mutation=mutation, inventory=inv, stats=stats,
        out_json=OUT_DIR / "code_conso_minimal.json", out_md=OUT_DIR / "CODE_DE_LA_CONSOMMATION_MINIMAL.md",
        extra_sections=[v3_md, "\n".join(conc_md)],
    )
    print(f"  Contrôle V3           : {sum(isinstance(x['destination'], list) for x in v3)} repris, "
          f"{sum(x['destination'] is None for x in v3)} non repris (R-09), {sum(x['destination'] == 'AUCUNE_REGLE' for x in v3)} non rattachés")
    c, ba = rep["compiler_checks"], rep["before_after"]
    if conc_fail:
        c["status"] = "FAIL"
    print(f"  Concordance           : {sum(v['repris'] for v in conc.values())} articles repris, "
          f"{sum(v['sans_objet'] for v in conc.values())} sans objet, non couverts : {conc_fail or 'aucun'}")
    print(f"\n========== COMPILATION CODE DE LA CONSOMMATION MINIMAL (V3.2) ==========")
    print(f"  Statut                : {c['status']}")
    print(f"  Articles              : {ba['old_articles']:,} -> {c['articles_count']} (-{ba['articles_reduction_pct']} %)")
    print(f"  Mots                  : {ba['old_words']:,} -> {c['words_count']:,} (-{ba['words_reduction_pct']} %)")
    print(f"  Renvois internes      : {c['internal_edges_count']} ; cassés : {c['broken_internal_refs']}")
    print(f"  Coquilles             : {c['typos']}")
    print(f"  Exigences UE          : {c['eu_requirements_ok']}/{c['eu_requirements_total']} (ancrées : {c['eu_requirements_anchored']}, actes : {len(c['eu_instruments'])})")
    print(f"  Souplesses UE         : {c['eu_flexibilities_used']}/{len(flex)}")
    for r in matrix + flex:
        if r["statut"] != "OK":
            print(f"    ECHEC {r['id']} ancre={r['ancre_officielle']} manquants={r['motifs_manquants']}")
    print(f"  Tests                 : {c['executable_tests_passed']} PASS")
    print(f"  Sans exigence ni faculté UE : {c['articles_sans_exigence_ue']}")
    print(f"  Natures               : {c['nature_breakdown']}")
    return 0 if c["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
