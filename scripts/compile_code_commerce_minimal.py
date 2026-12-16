#!/usr/bin/env python3
"""
Compilateur du « Code de commerce minimal » (V2.0).
Vérifie : numérotation, renvois internes, coquilles, matrice UE ancrée, facultés exploitées, tests chiffrés,
contre-épreuve par suppression d'articles, table de concordance article par article, contrôle croisé V3.
100 % local, 0 €.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from code_minimal_lib import check_matrix, compile_stats, concordance, load_eu_texts, mutation_test, norm, write_outputs
from code_commerce_minimal.livres import ARTICLES, CONCORDANCE_SPEC, EXIGENCES, RISQUES, SOUPLESSES

VERSION = "V2.0"
OUT_DIR = PROJECT_ROOT / "code_commerce_minimal"
INV = PROJECT_ROOT / "data" / "inventaire_code_commerce.json"


def run_tests(art: dict[int, str]) -> list[dict]:
    tests: list[dict] = []

    def has(n: int, rx: str) -> bool:
        return bool(re.search(rx, norm(art.get(n, "")), re.I))

    def check(name: str, ok: bool, ref: str) -> None:
        tests.append({"name": name, "ok": bool(ok), "detail": ref})

    # --- Livres I et II ---------------------------------------------------------------------------
    def late_interest(principal: float, days: int, ecb_rate: float) -> float:
        return round(principal * (ecb_rate + 8.0) / 100 * days / 365, 2)

    check("Art.16 : délai de 60 jours, 30 jours à défaut de stipulation", has(16, r"soixante jours") and has(16, r"trente jours"), "Art. 3 dir. 2011/7")
    check("Art.17 : taux BCE + 8 points et indemnité de 40 €", late_interest(10_000, 365, 2.15) == 1015.0 and has(17, r"huit points") and has(17, r"quarante euros"), "Art. 2, 5 et 6 dir. 2011/7")

    def agent_indemnity_cap(annual_commissions: list[float]) -> float:
        last = annual_commissions[-5:]
        return round(sum(last) / len(last), 2)

    check("Art.24 : indemnité plafonnée à une année de rémunération moyenne (5 dernières années)", agent_indemnity_cap([50, 60, 70, 80, 90, 100]) == 80.0 and has(24, r"une année"), "Art. 17 § 2 dir. 86/653")
    check("Art.24 : non-concurrence de deux ans au plus", has(24, r"deux ans"), "Art. 20 dir. 86/653")
    check("Art.26 : prescription de cinq ans (six au plus)", has(26, r"cinq ans"), "Art. 8 dir. 2016/943")

    # --- Livre III --------------------------------------------------------------------------------
    check("Art.48 : capital minimum de la SA de 25 000 €", has(48, r"vingt-cinq mille euros"), "Art. 45 dir. 2017/1132")
    check("Art.51 : perte de la moitié du capital, assemblée dans les quatre mois", has(51, r"moitié") and has(51, r"quatre mois"), "Art. 58 dir. 2017/1132")
    check("Art.45 : opérations transfrontalières à la majorité des deux tiers", has(45, r"deux tiers"), "Art. 86 nonies, 126 et 160 nonies dir. 2017/1132")
    check("Art.58 : actions à votes multiples plafonnées à 25 voix", has(58, r"vingt-cinq"), "Art. 4 § 1 b) i) dir. 2024/2810")
    check("Art.60 : convocation à 21 jours (14 sur autorisation)", has(60, r"vingt et uni[èe]me jour") and has(60, r"quatorze jours"), "Art. 5 dir. 2007/36")
    check("Art.67 : retrait obligatoire à 90 %", has(67, r"quatre-vingt-dix"), "Art. 15 dir. 2004/25")

    # --- Livre IV ---------------------------------------------------------------------------------
    def category(bilan: float, ca: float, salaries: int) -> str:
        def over(limits):
            return sum((bilan > limits[0], ca > limits[1], salaries > limits[2])) >= 2
        if not over((450_000, 900_000, 10)):
            return "micro"
        if not over((7_500_000, 15_000_000, 50)):
            return "petite"
        if not over((25_000_000, 50_000_000, 250)):
            return "moyenne"
        return "grande"

    check("Art.76 : seuils maximaux (micro 450 k€/900 k€/10 ; petite 7,5 M€/15 M€/50 ; moyenne 25 M€/50 M€/250)",
          category(400_000, 950_000, 9) == "micro" and category(7_000_000, 16_000_000, 40) == "petite" and category(8_000_000, 16_000_000, 40) == "moyenne"
          and category(30_000_000, 60_000_000, 100) == "grande"
          and has(76, r"quatre cent cinquante mille euros") and has(76, r"sept millions cinq cent mille euros") and has(76, r"deux cent cinquante"),
          "Art. 3 dir. 2013/34 ; dir. déléguée 2023/2775")
    check("Art.86 : contrôle légal limité aux EIP, moyennes et grandes entreprises", has(86, r"moyennes") and has(86, r"grandes") and has(86, r"intérêt public"), "Art. 34 dir. 2013/34")
    check("Art.90 : durabilité au-delà de 1 000 salariés et 450 M€ (Omnibus I)", has(90, r"mille salariés") and has(90, r"quatre cent cinquante millions"), "Dir. 2026/470")
    check("Art.99 : rotation EIP portée à 20 / 24 ans", has(99, r"vingt ans") and has(99, r"vingt-quatre ans"), "Art. 17 § 4 règl. 537/2014")
    check("Art.102 : vigilance au-delà de 5 000 salariés et 1,5 Md€", has(102, r"cinq mille salariés") and has(102, r"milliard"), "Art. 2 dir. 2024/1760 modifiée")

    # --- Livres V et VI ---------------------------------------------------------------------------
    check("Art.113 : amende maximale d'au moins 10 % du chiffre d'affaires mondial", has(113, r"dix pour cent"), "Art. 15 dir. 2019/1")
    check("Art.117 : prescription de cinq ans", has(117, r"cinq ans"), "Art. 10 dir. 2014/104")

    def stay_ok(months: list[int]) -> bool:
        return months[0] <= 4 and sum(months) <= 12

    check("Art.126 : suspension de 4 mois, 12 mois au total", stay_ok([4, 4, 4]) and not stay_ok([5]) and not stay_ok([4, 4, 5]) and has(126, r"quatre mois") and has(126, r"douze mois"), "Art. 6 dir. 2019/1023")
    check("Art.128 : majorité des deux tiers par classe (≤ 75 %)", has(128, r"deux tiers"), "Art. 9 § 6 dir. 2019/1023")
    check("Art.123 : demande d'ouverture dans les trois mois", has(123, r"trois mois"), "Dir. 2026/799")
    check("Art.137 : actions révocatoires (3, 12 et 24 mois ; prescription 3 ans)", has(137, r"trois mois") and has(137, r"douze mois") and has(137, r"trois ans"), "Dir. 2026/799")
    check("Art.142 : remise de dettes dans les trois ans", has(142, r"trois ans"), "Art. 21 dir. 2019/1023")

    # --- Livre VII : fermeture -------------------------------------------------------------------
    check("Art.146 : facultés de durcissement réputées non exercées", has(146, r"cette faculté n'est pas exercée"), "Fermeture")
    check("Art.146 : non-régression (choix nationaux distincts de la transposition)", has(146, r"ni imposés ni justifiés"), "Clauses de non-régression")
    check("Art.147 : aucune obligation sans texte", has(147, r"ne peut en créer aucune autre"), "Fermeture")
    check("Art.147 : préjudice jamais présumé", has(147, r"n'est jamais présumé"), "Fermeture")
    check("Art.148 : liste fermée des conséquences civiles", has(148, r"n'entraîne que"), "Fermeture")
    check("Art.150 : clause de sauvegarde (contrats, baux, sûretés, procédures)", all(has(150, rx) for rx in (r"contrats en cours", r"baux commerciaux en cours", r"sûretés", r"procédures collectives ouvertes")), "Sécurité juridique")
    check("V2.0 : garanties Art. 76, 89, 105, 123, 143 (Constitution & non-cumul)", has(76, r"décret constate") and has(89, r"montant cumulé") and has(105, r"juge des libertés") and has(123, r"projet de loi de ratification") and has(143, r"ne peuvent se cumuler"), "Audit Red Team / Blue Team V2.0")
    return tests


# Contrôle croisé avec la classification V3 (sections jugées INDISPENSABLES par le pipeline LLM du projet).
# Règles ordonnées : la première qui correspond l'emporte. None = volontairement non repris (voir les risques).
V3_RULES: list[tuple[str, list[int] | None]] = [
    (r"interdits de g[ée]rer", [144]),
    (r"banqueroute", None),
    (r"responsabilit[ée] pour insuffisance d'actif|responsabilit[ée]s et des sanctions", [143, 144]),
    (r"privil[èe]ge des salari[ée]s|garantie du paiement des cr[ée]ances r[ée]sultant du contrat", [140]),
    (r"droits du conjoint", None),
    (r"droits du vendeur de meubles|revendications", [19, 134]),
    (r"d[ée]claration (?:de|des) cr[ée]ances|v[ée]rification|admission des cr[ée]ances", [134]),
    (r"nullit[ée] de certains actes", [137]),
    (r"cession des actifs|ventes des immeubles|dispositions communes [àa] toutes les ventes", [135, 136]),
    (r"rang des cr[ée]ances|r[èe]glement de certaines cr[ée]ances|frais de proc[ée]dure", [140]),
    (r"cl[ôo]ture des op[ée]rations", [141]),
    (r"proc[ée]dures d'insolvabilit[ée]|cr[ée]anciers [ée]trangers|suspension de la r[ée]alisation", [145]),
    (r"liquidation judiciaire", [133]),
    (r"classes de parties affect", [127, 128, 129]),
    (r"plan de sauvegarde|jugement arr[êe]tant le plan", [127, 129, 131]),
    (r"sauvegarde acc[ée]l[ée]r[ée]e|p[ée]riode d'observation|gestion de l'entreprise|redressement judiciaire", [125, 126]),
    (r"difficult[ée]s des entreprises|de la sauvegarde", [119, 125]),
    (r"secret des affaires|information prot[ée]g[ée]e|d[ée]tention l[ée]gitime|exceptions [àa] la protection", [25, 26, 27]),
    (r"s[ée]questre", None),
    (r"lettre de change", [31]),
    (r"statut de l'entrepreneur individuel|qualit[ée] de commer[cç]ant", [2, 14]),
    (r"obligations comptables applicables [àa] tous les commer[cç]ants", None),
    (r"commissionnaires", None),
    (r"soci[ée]t[ée] europ[ée]enne", [9, 57]),
    (r"registre du commerce|immatriculation|registre des soci[ée]t[ée]s|consultation des informations", [7, 8, 9, 10]),
    (r"nouvelle-cal[ée]donie|polyn[ée]sie", [149]),
    (r"commissaires aux comptes", [94, 95, 96, 100]),
    (r"anonymes.*responsabilit[ée] civile", [74]),
    (r"juges des tribunaux|tribunal de commerce|discipline des juges", [5, 150]),
    (r"dommages et int[ée]r[êe]ts|prescription des actions|solidarit[ée] des responsables|incidence des transactions|conditions de la responsabilit[ée]|communication et (?:de la )?production des pi[èe]ces", [116, 117]),
    (r"pouvoirs d'enqu[êe]te", [111]),
    (r"autorit[ée] de la concurrence|notification des griefs|sursis [àa] ex[ée]cution", [110, 111, 112]),
    (r"pratiques anticoncurrentielles", [108, 109]),
    (r"groupement europ[ée]en", [72]),
    (r"infractions", None),
    (r"fusion|scission|apport partiel|transfrontali[èe]re", [44, 45, 46, 47]),
    (r"filiales, des participations", [84]),
    (r"valeurs mobili[èe]res repr[ée]sentatives d'un droit de cr[ée]ance", None),
    (r"actions simplifi[ée]es", [69]),
    (r"soci[ée]t[ée]s anonymes", [48, 56]),
    (r"dispositions pr[ée]liminaires|dissolution de la soci[ée]t[ée]", [35, 36, 37, 43]),
]


def v3_crosscheck() -> tuple[list[dict], str]:
    import csv
    csv.field_size_limit(10 ** 9)
    rows = [r for r in csv.DictReader(open(PROJECT_ROOT / "data" / "classifications_v2.csv", encoding="utf-8"))
            if r["code_slug"] == "code_commerce" and r["categorie"] == "INDISPENSABLE"]
    out = []
    for r in rows:
        hay = (r["path"] + " > " + r["title"]).lower()
        dest: list[int] | None | str = "AUCUNE_REGLE"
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
          f"- **{len(non)}** ne sont volontairement pas reprises, faute d'exigence européenne ou constitutionnelle (voir l'annexe C) ;",
          f"- **{len(sans)}** n'ont pas été rattachées par les règles de correspondance (à examiner à la main).", ""]
    if non:
        md += ["Sections jugées indispensables par la V3 et non reprises :", ""]
        md += [f"- {x['section']} — *{x['chemin'][-90:]}*" for x in non]
    if sans:
        md += ["", "Sections non rattachées :", ""]
        md += [f"- {x['section']} — *{x['chemin'][-90:]}*" for x in sans]
    return out, "\n".join(md)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    nums = [a["num"] for a in ARTICLES]
    assert nums == list(range(1, len(nums) + 1)), f"Numérotation discontinue : {[n for i, n in enumerate(nums, 1) if n != i][:5]}"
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
               "Chaque article de chaque directive est soit repris (dans le texte d'un article ou dans sa source déclarée), soit déclaré sans objet pour le code (dispositions adressées à l'État ou à la Commission, dispositions finales, modifications d'autres actes). Les articles insérés par des actes modificatifs (bis, ter…) sont comptés avec l'article de base.", "",
               "| Directive | Articles | Repris | Sans objet | Non couverts |", "|---|---:|---:|---:|---|"]
    for cx, v in conc.items():
        conc_md.append(f"| {v['id']} ({cx}) | {v['total']} | {v['repris']} | {v['sans_objet']} | {', '.join(map(str, v['non_couverts'])) or '—'} |")
    conc_fail = {cx: v["non_couverts"] for cx, v in conc.items() if v["non_couverts"]}
    rep = write_outputs(
        title="Code de commerce minimal", version=VERSION,
        principle="le code reprend toutes les obligations du droit de l'Union et les garanties constitutionnelles et conventionnelles. Au-delà, il fait le choix national de laisser au contrat, aux statuts et au droit commun tout ce que ni l'Union, ni la Constitution, ni un traité n'imposent, en utilisant les facultés d'allègement que les actes de l'Union laissent aux États membres (art. 146 § 6).",
        articles=ARTICLES, matrix=matrix, flex=flex, risks=RISQUES, tests=tests, mutation=mutation, inventory=inv, stats=stats,
        out_json=OUT_DIR / "code_commerce_minimal.json", out_md=OUT_DIR / "CODE_DE_COMMERCE_MINIMAL.md",
        extra_sections=[v3_md, "\n".join(conc_md)],
    )
    c, ba = rep["compiler_checks"], rep["before_after"]
    if conc_fail or any(not t["ok"] for t in tests):
        c["status"] = "FAIL"
    print(f"\n========== COMPILATION CODE DE COMMERCE MINIMAL ({VERSION}) ==========")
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
    print(f"  Tests                 : {sum(t['ok'] for t in tests)}/{len(tests)} PASS")
    for t in tests:
        if not t["ok"]:
            print(f"    ECHEC test : {t['name']}")
    print(f"  Concordance           : {sum(v['repris'] for v in conc.values())} articles repris, "
          f"{sum(v['sans_objet'] for v in conc.values())} sans objet, non couverts : {conc_fail or 'aucun'}")
    print(f"  Contrôle V3           : {sum(isinstance(x['destination'], list) for x in v3)} repris, "
          f"{sum(x['destination'] is None for x in v3)} non repris, {sum(x['destination'] == 'AUCUNE_REGLE' for x in v3)} non rattachés")
    print(f"  Sans exigence ni faculté UE : {c['articles_sans_exigence_ue']}")
    print(f"  Natures               : {c['nature_breakdown']}")
    return 0 if c["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
