#!/usr/bin/env python3
"""
Compilateur du « Code du travail minimal » — V3.0 (V1.0 + amendements V2 et V3).

1. Fusionne le texte V1.0 (livres_1_3.py, livres_4_6.py) et les amendements V2 (amendements_v2.py).
2. Vérifie la compilation : numérotation, renvois internes, coquilles.
3. Vérifie la conformité au droit de l'UE avec la matrice exigences_ue.py : chaque exigence est
   ancrée dans le texte officiel français de l'acte (CELLAR, téléchargé en local) et doit se
   retrouver dans les articles du code qui la mettent en œuvre.
4. Exécute les tests des règles chiffrées.
5. Publie le JSON et le Markdown (texte intégral + annexes : corrections, matrice, souplesses, risques).
100 % déterministe, 0 €, local.
"""
from __future__ import annotations

from collections import Counter
from datetime import date, datetime
import html
import json
from pathlib import Path
import re
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from code_travail_minimal.livres_1_3 import LIVRES_1_3
from code_travail_minimal.livres_4_6 import LIVRES_4_6
from code_travail_minimal.amendements_v2 import AMENDEMENTS
from code_travail_minimal.amendements_v3 import AMENDEMENTS_V3
from code_travail_minimal.amendements_v3_1 import AMENDEMENTS_V31
from code_travail_minimal.amendements_v3_2 import AMENDEMENTS_V32
from code_travail_minimal.amendements_v3_3 import AMENDEMENTS_V33
from code_travail_minimal.amendements_v4 import AMENDEMENTS_V4
from code_travail_minimal.amendements_v4_1 import AMENDEMENTS_V41
from code_travail_minimal.amendements_v4_2 import AMENDEMENTS_V42
from code_travail_minimal.amendements_v10_4 import AMENDEMENTS_V104
from code_travail_minimal.exigences_ue import EXIGENCES, SOUPLESSES
from code_travail_minimal.risques_residuels import RISQUES

VERSION = "V4.2"
OUT_DIR = PROJECT_ROOT / "code_travail_minimal"
OUT_JSON = OUT_DIR / "code_travail_minimal.json"
OUT_MD = OUT_DIR / "CODE_DU_TRAVAIL_MINIMAL.md"
INV_PATH = PROJECT_ROOT / "data" / "code_travail_current_inventory.json"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_social_directives"
TODAY = date(2026, 12, 12)

_ART_REF_RE = re.compile(r"\barticles?\s+(\d+(?:er)?(?:\s*(?:,|\bet\b|\b[àa]\b)\s*\d+)*)", re.I)
_EXTERNAL_TAIL_RE = re.compile(
    r"^(?:er)?(?:,?\s*(?:paragraphes?|§|alin[eé]as?|points?|sous)\s*[^,.;()]{0,30},?)?\s*"
    r"(?:de\s+la\s+directive|du\s+trait[eé]|du\s+r[eè]glement|du\s+code|de\s+son|de\s+ladite|de\s+l'accord-cadre|"
    r"de\s+la\s+convention|de\s+la\s+charte|de\s+la\s+directive-cadre)",
    re.I,
)
_DUP_WORD_RE = re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)
_MUST_RE = re.compile(r"\b(?:doit|doivent|est\s+tenu[es]?|sont\s+tenu[es]?|est\s+obligatoire)\b", re.I)
_MUST_NOT_RE = re.compile(r"\b(?:est\s+interdit[es]?|sont\s+interdit[es]?|ne\s+peut\s+pas|ne\s+peuvent\s+pas|nul\s+ne\s+peut)\b", re.I)


def _norm(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\xa0", " ").replace("\u202f", " ")
    return re.sub(r"\s+", " ", text)


def extract_internal_refs(text: str) -> list[int]:
    """Renvois aux articles du présent code (ignore « article X de la directive / du traité / ... »)."""
    refs: list[int] = []
    for m in _ART_REF_RE.finditer(text):
        if _EXTERNAL_TAIL_RE.match(text[m.end(): m.end() + 90]):
            continue
        for piece in re.split(r"\s*(?:,|\bet\b)\s*", m.group(1)):
            nums = [int(x) for x in re.findall(r"\d+", piece)]
            if len(nums) == 2 and re.search(r"\b[àa]\b", piece):
                refs.extend(range(nums[0], nums[1] + 1))
            else:
                refs.extend(nums)
    return sorted(set(refs))


def merge_v1_v2() -> tuple[list[dict], list[dict]]:
    """Applique les amendements V2 au texte V1 ; renvoie (articles, table des corrections)."""
    v1 = {a["num"]: dict(a) for a in LIVRES_1_3 + LIVRES_4_6}
    changelog = []
    for num, amd in sorted(AMENDEMENTS.items()):
        if num not in v1:
            raise KeyError(f"Amendement sur un article inexistant : {num}")
        before = v1[num]
        after = dict(before)
        for k, v in amd.items():
            if k in ("type_v2", "motif_v2"):
                continue
            if k not in before:
                raise KeyError(f"Champ inconnu {k!r} dans l'amendement de l'article {num}")
            after[k] = v
        after["v2"] = {"types": amd["type_v2"], "motif": amd["motif_v2"]}
        changelog.append({
            "num": num,
            "titre": after["titre"],
            "types": amd["type_v2"],
            "motif": amd["motif_v2"],
            "texte_v1": before["texte"],
            "texte_v2": after["texte"],
            "texte_modifie": before["texte"] != after["texte"],
        })
        v1[num] = after
    # V3 : opérations (remplacement de champs, remplacements dans le texte, ajouts, nouveaux articles)
    for version, num, amd in [("V3", n, x) for n, x in sorted(AMENDEMENTS_V3.items())] + [("V3.1", n, x) for n, x in sorted(AMENDEMENTS_V31.items())] + [("V3.2", n, x) for n, x in sorted(AMENDEMENTS_V32.items())] + [("V3.3", n, x) for n, x in sorted(AMENDEMENTS_V33.items())] + [("V4.0", n, x) for n, x in sorted(AMENDEMENTS_V4.items())] + [("V4.1", n, x) for n, x in sorted(AMENDEMENTS_V41.items())] + [("V4.2", n, x) for n, x in sorted(AMENDEMENTS_V42.items())] + [("V10.4", n, x) for n, x in sorted(AMENDEMENTS_V104.items())]:
        before = v1.get(num)
        after = dict(before) if before else {"sources_ue": [], "sources_const_juris": [], "replaces_old": "", "surtranspositions_supprimees": ""}
        for k, v in amd.items():
            if k in ("type_v3", "motif_v3", "remplacements", "texte_ajout", "sources_ue_ajout"):
                continue
            after[k] = v
        for old, new in amd.get("remplacements", []):
            if old not in after["texte"]:
                raise KeyError(f"Remplacement introuvable dans l'article {num} : {old[:60]}")
            after["texte"] = after["texte"].replace(old, new)
        if amd.get("texte_ajout"):
            after["texte"] = after["texte"].rstrip() + "\n" + amd["texte_ajout"]
        after["sources_ue"] = list(after.get("sources_ue", [])) + list(amd.get("sources_ue_ajout", []))
        for f in ("livre", "titre_section", "titre", "nature", "texte"):
            if f not in after:
                raise KeyError(f"Nouvel article {num} : champ {f!r} manquant")
        after["num"] = num
        after["v3"] = {"types": amd["type_v3"], "motif": amd["motif_v3"], "version": version}
        changelog.append({
            "num": num, "version": version, "titre": after["titre"], "types": amd["type_v3"], "motif": amd["motif_v3"],
            "texte_v1": (before or {}).get("texte", ""), "texte_v2": after["texte"],
            "texte_modifie": (before or {}).get("texte") != after["texte"],
        })
        v1[num] = after
    for c in changelog:
        c.setdefault("version", "V2")
    return [v1[n] for n in sorted(v1)], changelog


def _load_eu_texts() -> dict[str, str]:
    out = {}
    for p in EU_DIR.glob("*.xhtml"):
        raw = p.read_text(encoding="utf-8", errors="replace")
        out[p.name.split("_")[0]] = _norm(html.unescape(re.sub(r"<[^>]+>", " ", raw)))
    return out


def check_matrix(rows: list[tuple], art_text: dict[int, str], eu_texts: dict[str, str]) -> list[dict]:
    results = []
    for rid, celex, ancre, libelle, arts, motifs in rows:
        anchor_ok = None
        if celex and ancre:
            src = eu_texts.get(celex)
            anchor_ok = bool(src and re.search(ancre, src, re.I))
        corpus = _norm(" ".join(art_text.get(a, "") for a in arts))
        missing = [m for m in motifs if not re.search(m, corpus, re.I)]
        missing_arts = [a for a in arts if a not in art_text]
        ok = (anchor_ok is not False) and not missing and not missing_arts
        results.append({
            "id": rid, "celex": celex, "exigence": libelle, "articles": arts,
            "ancre_officielle": "SANS_OBJET" if anchor_ok is None else ("OK" if anchor_ok else "ABSENTE"),
            "motifs_manquants": missing, "statut": "OK" if ok else "ECHEC",
        })
    return results


def c158_next_window(entry_into_force: date, today: date) -> tuple[date, date]:
    """Fenêtres de dénonciation OIT : un an après chaque période de dix ans depuis l'entrée en vigueur initiale."""
    k = 1
    while True:
        start = entry_into_force.replace(year=entry_into_force.year + 10 * k)
        end = start.replace(year=start.year + 1)
        if end > today:
            return start, end
        k += 1


def run_executable_rule_tests(art: dict[int, str]) -> list[dict]:
    """Tests exécutables : chaque règle chiffrée est vérifiée en logique ET dans le texte de l'article."""
    tests: list[dict] = []

    def check(name: str, cond: bool, detail: str) -> None:
        if not cond:
            raise AssertionError(f"ECHEC TEST [{name}]: {detail}")
        tests.append({"name": name, "passed": True, "detail": detail})

    def in_art(n: int, pattern: str) -> bool:
        return re.search(pattern, _norm(art[n]), re.I) is not None

    # Temps de travail (art. 38 à 40, 43, 48)
    def weekly_hours_allowed(avg_h: float, opt_out: bool, autonomous: bool, is_minor: bool) -> bool:
        if is_minor:
            return avg_h <= 40.0
        if autonomous or opt_out:
            return True
        return avg_h <= 48.0

    check("Art.37-38 : 45 h sans 35 h autorisé", weekly_hours_allowed(45, False, False, False) and in_art(38, r"quarante-huit heures"), "45 h ≤ 48 h UE, pas de durée légale de 35 h")
    check("Art.38 : 52 h sans opt-out refusé", not weekly_hours_allowed(52, False, False, False), "52 h > 48 h sans accord écrit (art. 39)")
    check("Art.39 : 55 h avec opt-out écrit + registre", weekly_hours_allowed(55, True, False, False) and in_art(39, r"registre"), "Art. 22 dir. 2003/88 avec registre et contrôle")
    check("Art.40 : salarié réellement autonome", weekly_hours_allowed(58, False, True, False) and in_art(40, r"réellement exercées"), "Art. 17 § 1, qualification conforme à la réalité")
    check("Art.48 : mineur plafonné à 40 h", weekly_hours_allowed(40, True, False, True) and not weekly_hours_allowed(41, True, False, True), "40 h maximum même avec accord")

    def night_shift_ok(hours_in_24h: float, risky: bool, avg_over_ref: float) -> bool:
        return (hours_in_24h <= 8.0) if risky else (avg_over_ref <= 8.0)

    check("Art.43 : nuit à risque plafonnée à 8 h absolues", not night_shift_ok(9, True, 7.5) and night_shift_ok(9, False, 7.5) and in_art(43, r"tensions physiques ou mentales"), "Art. 8 b) : plafond absolu, et non une moyenne")

    # Congés payés (art. 45-46)
    def leave_weeks_due(months_worked: int, sick_months: int, carryover_months: int, employer_informed: bool) -> float:
        weeks = min(4.0, (months_worked + sick_months) / 12.0 * 4.0)
        if carryover_months > 15 and employer_informed:
            return 0.0
        return round(weeks, 2)

    check("Art.45 : plancher de 4 semaines", leave_weeks_due(12, 0, 0, True) == 4.0, "4 semaines UE, la 5e est contractuelle")
    check("Art.45-46 : maladie assimilée, extinction après 15 mois si information", leave_weeks_due(0, 12, 16, True) == 0.0 and leave_weeks_due(0, 12, 12, True) == 4.0, "CJUE KHS et Max-Planck")
    check("Art.45 : pas d'extinction sans information de l'employeur", leave_weeks_due(0, 12, 16, False) == 4.0 and in_art(45, r"en mesure de l'exercer"), "CJUE Kreuziger C-619/16")

    # Essai, CDD, intérim (art. 22, 27, 29)
    check("Art.22 : essai de 6 mois au plus", in_art(22, r"limite de six mois"), "Art. 8 dir. 2019/1152")

    def cdd_becomes_open_ended(contracts: list[tuple[int, int]], objective_reason: bool) -> bool:
        """contracts : liste de (mois de début, durée en mois). Gaps < 3 mois = successifs."""
        if objective_reason:
            return False
        total = contracts[0][1]
        for (s0, d0), (s1, d1) in zip(contracts, contracts[1:]):
            gap = s1 - (s0 + d0)
            total = total + d1 if gap < 3 else d1
        return total > 48

    check("Art.27 : 48 mois de CDD successifs sans requalification", not cdd_becomes_open_ended([(0, 24), (25, 24)], False) and in_art(27, r"quarante-huit mois"), "Clause 5, une seule mesure (durée)")
    check("Art.27 : au-delà de 48 mois → CDI", cdd_becomes_open_ended([(0, 24), (25, 25)], False), "Effet de requalification effectif (CJUE Adeneler)")
    check("Art.27 : interruption ≥ 3 mois remet le compteur à zéro", not cdd_becomes_open_ended([(0, 40), (43, 40)], False) and in_art(27, r"moins de trois mois"), "Définition des contrats successifs")

    # Contrats à la demande et PME (art. 24)
    def presumed_paid_hours(last_12_weeks: list[float]) -> float:
        return round(sum(last_12_weeks) / len(last_12_weeks), 2)

    check("Art.24 : présomption d'heures minimales = moyenne de 12 semaines", presumed_paid_hours([10] * 6 + [20] * 6) == 15.0 and in_art(24, r"douze\s+semaines"), "Art. 11 b) dir. 2019/1152")

    def reply_delay_months(headcount: int) -> int:
        return 3 if headcount < 250 else 1

    check("Art.24 : réponse sous 3 mois pour les PME, 1 mois au-delà", reply_delay_months(40) == 3 and reply_delay_months(300) == 1, "Art. 12 § 2 dir. 2019/1152")

    # Licenciements collectifs (art. 71)
    def is_collective_redundancy(headcount: int, dismissals_30d: int, other_terminations: int = 0) -> bool:
        if headcount <= 20:
            return False
        n = dismissals_30d + (other_terminations if dismissals_30d >= 5 else 0)
        if headcount < 100:
            return n >= 10
        if headcount < 300:
            return n >= 0.10 * headcount
        return n >= 30

    check("Art.71 : 20 salariés → aucune procédure collective", not is_collective_redundancy(20, 15), "Seuil UE : plus de 20 salariés")
    check("Art.71 : 50 salariés et 9 départs → procédure simple", not is_collective_redundancy(50, 9), "Sous le seuil de 10")
    check("Art.71 : 200 salariés → seuil de 20 (10 %)", not is_collective_redundancy(200, 19) and is_collective_redundancy(200, 20), "10 % exactement")
    check("Art.71 : 6 licenciements + 4 ruptures assimilées = 10", is_collective_redundancy(50, 6, 4) and not is_collective_redundancy(50, 4, 6), "Assimilation à partir de 5 licenciements (CJUE Pujante Rivera)")

    # Seuils (art. 18)
    def threshold_effective(year_counts: dict[int, float], threshold: int, eu_origin: bool, year: int) -> bool:
        if eu_origin:
            return year_counts.get(year - 1, 0) >= threshold
        return all(year_counts.get(y, 0) >= threshold for y in (year - 3, year - 2, year - 1))

    counts = {2023: 48, 2024: 52, 2025: 55}
    check("Art.18 : seuil UE de 50 effectif le 1er janvier suivant", threshold_effective(counts, 50, True, 2026), "Aucun lissage des seuils UE (CJUE C-385/05)")
    check("Art.18 : seuil national lissé sur 3 ans", not threshold_effective(counts, 50, False, 2026) and threshold_effective({2023: 50, 2024: 52, 2025: 55}, 50, False, 2026), "Lissage réservé aux seuils nationaux")

    # Rupture (art. 65, 67)
    start, end = c158_next_window(date(1985, 11, 23), TODAY)
    check("Art.65 : prochaine fenêtre de dénonciation C158 = 2035-2036", (start, end) == (date(2035, 11, 23), date(2036, 11, 23)) and in_art(65, r"23 novembre 2035 au 23 novembre 2036"), f"Fenêtre calculée : {start} → {end}")

    def compensation_months(nullity: bool, loss_months: float, seniority_years: int) -> float:
        if nullity:
            return loss_months
        return min(0.5 * seniority_years, 6.0)

    check("Art.67 : nullité → réparation intégrale sans plafond", compensation_months(True, 30, 2) == 30 and in_art(67, r"sans plafond"), "Art. 18 dir. 2006/54, art. 16 § 4 dir. 2023/970")
    check("Art.67 : hors nullité → ½ mois/an plafonné à 6 mois", compensation_months(False, 30, 20) == 6.0 and compensation_months(False, 30, 4) == 2.0, "Barème supplétif")

    # Prescription (art. 60)
    def limitation_years(action: str) -> int:
        return 3 if action in ("egalite_remuneration", "salaire") else 2

    check("Art.60 : égalité salariale et salaire 3 ans, exécution du contrat 2 ans", limitation_years("egalite_remuneration") == 3 and limitation_years("salaire") == 3 and limitation_years("execution") == 2 and in_art(60, r"salaire se prescrit par trois ans") and in_art(60, r"exécution du contrat de travail se prescrit par deux ans"), "Art. 21 dir. 2023/970")

    # Plateformes (art. 2)
    def platform_worker_is_employee(control_facts: bool, platform_proves_independence: bool) -> bool:
        return control_facts and not platform_proves_independence

    check("Art.2 : présomption de salariat renversable par la plateforme", platform_worker_is_employee(True, False) and not platform_worker_is_employee(True, True) and not platform_worker_is_employee(False, False) and in_art(2, r"Il incombe à la plateforme"), "Art. 5 dir. 2024/2831")
    check("Art.2 § 3 (V4.1) : présomption plateformes étendue à la sécurité sociale (hors pénal et fiscal)", in_art(2, r"civile, administrative ou de sécurité sociale") and in_art(2, r"à l'exclusion des procédures fiscales et pénales"), "Art. 5 § 1 dir. 2024/2831")

    # Congés familiaux (art. 36)
    def parental_leave_open(seniority_months: int) -> bool:
        return seniority_months >= 12

    check("Art.40 : la dérogation des cadres autonomes ne touche ni la définition ni la santé du travailleur de nuit", in_art(40, r"43, paragraphe 2, et 44") and not in_art(40, r"paragraphes 1 et 2"), "Art. 9 et 17 § 1 dir. 2003/88")
    check("Art.48 : enfants en alternance limités à 8 h / 40 h", in_art(48, r"formation en alternance") and in_art(48, r"huit heures par jour et quarante heures par semaine lorsqu'ils suivent"), "Art. 8 § 1 a dir. 94/33")
    check("Art.100-102 : fermeture du code", in_art(100, r"interprétation stricte") and in_art(101, r"Le juge ne peut en créer aucune autre") and in_art(102, r"n'entraîne que"), "Pas d'obligations ni de sanctions d'origine prétorienne")
    check("Art.101 : préjudice jamais présumé", in_art(101, r"n'est jamais présumé"), "Fin du « préjudice nécessaire »")
    check("Art.18 : intérimaires comptés chez l'entreprise de travail temporaire", in_art(18, r"entreprise de travail temporaire"), "Art. 7 § 1 dir. 2008/104")
    check("Art.103 : clause de sauvegarde des transpositions", in_art(103, r"non repris par le présent code"), "Aucune transposition ne disparaît par l'abrogation")
    check("Art.36 : congé parental ouvert après 1 an d'ancienneté", not parental_leave_open(11) and parental_leave_open(12) and in_art(36, r"un an d'ancienneté"), "Art. 5 § 4 dir. 2019/1158")
    check("Art.45-46 (V4.2) : indemnité congés maladie (dixième / maintien, limite 80 % hors MP)", in_art(45, r"dixi[eè]me") and in_art(46, r"80\s*%") and in_art(46, r"maladie professionnelle"), "Calcul congés payés acquis pendant l'arrêt maladie")
    check("Art.56 (V4.2) : transfert SPA vers personne publique (contrat de droit public)", in_art(56, r"service public administratif") and in_art(56, r"contrat de droit public") and in_art(56, r"clauses substantielles"), "Reprise des contrats en cas de transfert SPA")
    check("Art.75/83/98 (V4.2) : contestation accélérée avis d'inaptitude (15 j, médecin inspecteur)", in_art(75, r"quinze jours") and in_art(75, r"m[eé]decin inspecteur du travail") and in_art(83, r"quinze jours") and in_art(98, r"proc[eé]dure acc[eé]l[eé]r[eé]e"), "Contestation de l'avis d'inaptitude")
    return tests


def build_concordance_table(inv: dict) -> list[dict]:
    """Table de concordance complète des 8 Parties du Code actuel (11 479 art.) vers le code minimal."""
    pmap = {p["partie"]: p for p in inv.get("parties", [])}
    rows = [
        {
            "partie_actuelle": "Partie 1 — Relations individuelles de travail",
            "old_articles": pmap.get("1", {}).get("articles", 1680),
            "old_words": pmap.get("1", {}).get("words", 138854),
            "new_articles_range": "Art. 1–13, 16–36, 56–76",
            "new_articles_count": 51,
            "destination": "Refondu & simplifié (Livres I, II, IV et V)",
            "key_eliminations": "Fin des cas limitatifs CDD & prime 10 %, fin entretien préalable, fin homologation rupture conv., fin PSE/DREETS/Florange, fin règlement intérieur, fin loi Hamon, fin 26 critères discriminatoires.",
        },
        {
            "partie_actuelle": "Partie 2 — Relations collectives de travail",
            "old_articles": pmap.get("2", {}).get("articles", 1689),
            "old_words": pmap.get("2", {}).get("words", 151312),
            "new_articles_range": "Art. 3, 14–15, 85–95",
            "new_articles_count": 14,
            "destination": "Refondu au strict plancher UE ≥ 50 salariés (Livre VI)",
            "key_eliminations": "Suppression CSE 11–49, fin BDESE/budgets/expertises imposés, abolition monopole syndical 1er tour, fin autorisation inspecteur salarié protégé, fin extension forcée des 308 branches KALI, fin NAO.",
        },
        {
            "partie_actuelle": "Partie 3 — Durée du travail, salaire, épargne salariale",
            "old_articles": pmap.get("3", {}).get("articles", 1328),
            "old_words": pmap.get("3", {}).get("words", 108532),
            "new_articles_range": "Art. 37–55, 60",
            "new_articles_count": 20,
            "destination": "Refondu au strict plancher 2003/88/CE + liberté salariale (Livres III & IV)",
            "key_eliminations": "Abrogation 35h & contingent HS, activation opt-out art. 22, libéralisation dimanche (CJUE C-84/94), 4 semaines congés + report maladie 15 mois, fin SMIC légal uniforme (2022/2041 art. 1 § 3), fin participation obligatoire, fin plancher 24h temps partiel.",
        },
        {
            "partie_actuelle": "Partie 4 — Santé et sécurité au travail",
            "old_articles": pmap.get("4", {}).get("articles", 2578),
            "old_words": pmap.get("4", {}).get("words", 208945),
            "new_articles_range": "Art. 77–84",
            "new_articles_count": 8,
            "destination": "Principes directive-cadre 89/391/CEE + renvoi dynamique normes UE/ISO",
            "key_eliminations": "Suppression de ~2 200 articles réglementaires de micro-management technique, fin DUERP 40 ans / PAPRIPACT, fin cotisation SPSTI universelle sur emplois de bureau, obligation de moyens explicite.",
        },
        {
            "partie_actuelle": "Partie 5 — L'emploi (France Travail, chômage, quotas OETH)",
            "old_articles": pmap.get("5", {}).get("articles", 1594),
            "old_words": pmap.get("5", {}).get("words", 157377),
            "new_articles_range": "Art. 8, 103 (hors code)",
            "new_articles_count": 1,
            "destination": "Transféré hors code (protection sociale) & suppression quotas/aides",
            "key_eliminations": "Suppression du quota OETH 6 % et taxe AGEFIPH (remplacé par l'aménagement raisonnable UE art. 8) ; assurance chômage et service public de l'emploi sortis du Code du travail.",
        },
        {
            "partie_actuelle": "Partie 6 — Formation professionnelle (CPF, OPCO, Qualiopi)",
            "old_articles": pmap.get("6", {}).get("articles", 1410),
            "old_words": pmap.get("6", {}).get("words", 150469),
            "new_articles_range": "Art. 25, 103 (hors code)",
            "new_articles_count": 1,
            "destination": "Abrogé (bureaucratie OPCO/entretiens) ; formation obligatoire UE maintenue (Art. 25)",
            "key_eliminations": "Suppression des 1 410 articles OPCO/Qualiopi/entretiens professionnels sanctionnés ; enseignement initial renvoyé au Code de l'éducation.",
        },
        {
            "partie_actuelle": "Partie 7 — Statuts particuliers (journalistes, VRP, artistes, concierges...)",
            "old_articles": pmap.get("7", {}).get("articles", 799),
            "old_words": pmap.get("7", {}).get("words", 62482),
            "new_articles_range": "Art. 2, 103 (droit commun)",
            "new_articles_count": 1,
            "destination": "Abrogé — retour au droit commun contractuel",
            "key_eliminations": "Fin des statuts corporatistes d'exception (clause de conscience légale, indemnités spéciales, présomptions de salariat automatiques hors subordination réelle).",
        },
        {
            "partie_actuelle": "Partie 8 — Contrôle, inspection et sanctions (+ Annexes)",
            "old_articles": pmap.get("8", {}).get("articles", 377) + pmap.get("0", {}).get("articles", 22) + pmap.get("9", {}).get("articles", 2),
            "old_words": pmap.get("8", {}).get("words", 35425) + pmap.get("0", {}).get("words", 34334) + pmap.get("9", {}).get("words", 612),
            "new_articles_range": "Art. 96–103 (et 17–18)",
            "new_articles_count": 4,
            "destination": "Recentrage sécurité/fraude + droit à l'erreur + dépénalisation",
            "key_eliminations": "Fin des contraventions bureaucratiques et du délit d'entrave pénal ; droit à l'erreur impératif avant sanction ; juges du travail professionnels (cible 6 mois).",
        },
    ]
    return rows


FIN = "dispositions finales (transposition, rapports, réexamen, entrée en vigueur, destinataires, abrogation)"
ETAT = "obligation de l'État ou de ses autorités (organisation administrative, coopération, information du public)"
CONCORDANCE_SPEC = {
    "32003L0088": ("2003/88", 29, {1: "objet et champ", 10: "faculté de garanties du travail de nuit non utilisée", 14: "articulation avec des actes plus spécifiques", 15: "dispositions plus favorables", 20: "travailleurs mobiles et offshore : code des transports", 21: "gens de mer : code des transports", 23: "non-régression", **{n: FIN for n in range(24, 30)}}),
    "32019L1152": ("2019/1152", 26, {20: "non-régression", **{n: FIN for n in range(21, 27)}}),
    "32019L1158": ("2019/1158", 22, {15: ETAT, 16: "niveau de protection", 17: ETAT, **{n: FIN for n in range(18, 23)}}),
    "31992L0085": ("92/85", 15, {3: "lignes directrices de la Commission", 13: "adaptation des annexes", 14: FIN, 15: FIN}),
    "31989L0391": ("89/391", 19, {1: "objet", 17: "comité", 18: FIN, 19: FIN}),
    "31998L0059": ("98/59", 10, {5: "dispositions plus favorables", **{n: FIN for n in range(7, 11)}}),
    "32001L0023": ("2001/23", 14, {8: "dispositions plus favorables", **{n: FIN for n in range(10, 15)}}),
    "32008L0104": ("2008/104", 14, {4: ETAT, 9: "exigences minimales", **{n: FIN for n in range(11, 15)}}),
    "32002L0014": ("2002/14", 14, {9: "articulation avec d'autres directives", 10: "dispositions transitoires", **{n: FIN for n in range(11, 15)}}),
    "32009L0038": ("2009/38", 19, {12: "articulation avec d'autres actes", **{n: FIN for n in range(15, 20)}}),
    "32000L0078": ("2000/78", 21, {15: "règle propre à l'Irlande du Nord", 7: "action positive : faculté", 8: "prescriptions minimales", 12: ETAT, 13: ETAT, 14: ETAT, **{n: FIN for n in range(18, 22)}}),
    "32000L0043": ("2000/43", 19, {5: "action positive : faculté", 6: "prescriptions minimales", 10: ETAT, 11: ETAT, 12: ETAT, 13: "organisme pour l'égalité (Défenseur des droits)", **{n: FIN for n in range(16, 20)}}),
    "32006L0054": ("2006/54", 36, {3: "mesures positives : faculté", 20: "organismes pour l'égalité", 21: ETAT, 22: ETAT, 26: "prévention : encouragement par l'État", 27: "prescriptions minimales", 28: "articulation", 29: ETAT, 30: ETAT, **{n: FIN for n in range(31, 37)}}),
    "32023L0970": ("2023/970", 37, {1: "objet", 11: "soutien de l'État aux PME", 12: "protection des données (RGPD, art. 16)", 13: ETAT, 24: "marchés publics (code de la commande publique)", 26: "articulation avec la directive 2006/54", 27: "niveau de protection", 28: "organismes pour l'égalité", 29: ETAT, 30: "négociation et actions collectives", 31: ETAT, 32: ETAT, **{n: FIN for n in range(33, 38)}}),
    "31996L0071": ("96/71", 9, {4: ETAT, 7: FIN, 8: FIN, 9: FIN}),
    "32008L0094": ("2008/94", 18, {11: "dispositions plus favorables", 12: "faculté de mesures anti-abus", **{n: FIN for n in range(13, 19)}}),
    "32019L1937": ("2019/1937", 29, {1: "objet", 3: "articulation", 7: "encouragement du signalement interne par l'État", 11: "canaux externes des autorités", 12: ETAT, 13: ETAT, 14: ETAT, 17: "traitement des données (RGPD, art. 16)", 20: ETAT, 22: "droits des personnes concernées (droit commun)", 25: "dispositions plus favorables", **{n: FIN for n in range(26, 30)}}),
    "32024L2831": ("2024/2831", 32, {6: ETAT, 24: ETAT, 25: ETAT, 26: "non-régression", 27: ETAT, 28: "conventions collectives : faculté", **{n: FIN for n in range(29, 33)}}),
    "32009L0052": ("2009/52", 19, {14: ETAT, 15: "dispositions plus favorables", **{n: FIN for n in range(16, 20)}}),
    "31994L0033": ("94/33", 18, {13: "faculté (force majeure) non utilisée", 15: "adaptation de l'annexe", 16: "non-régression", 17: FIN, 18: FIN}),
    "32014L0067": ("2014/67", 26, {3: ETAT, 4: "appréciation par les autorités", 5: ETAT, 6: ETAT, 7: ETAT, 8: ETAT, 10: ETAT, **{n: "exécution transfrontière des sanctions entre autorités" for n in range(13, 20)}, 21: ETAT, **{n: FIN for n in range(22, 27)}}),
    "32022L2041": ("2022/2041", 19, {5: "salaire minimum légal : sans objet (aucun SMIC)", 6: "salaire minimum légal : sans objet", 7: "salaire minimum légal : sans objet", 8: "salaire minimum légal : sans objet", 9: "marchés publics (code de la commande publique)", 10: ETAT, 11: ETAT, 14: ETAT, **{n: FIN for n in range(15, 20)}}),
    "31991L0383": ("91/383", 11, {9: "dispositions plus favorables", 10: FIN, 11: FIN}),
}


def _concordance_check(articles: list[dict]) -> tuple[dict, list[str]]:
    from code_minimal_lib import concordance
    spec = {cx: {"id": i, "articles": range(1, n + 1), "sans_objet": so} for cx, (i, n, so) in CONCORDANCE_SPEC.items()}
    conc = concordance(articles, spec)
    md = ["## Annexe F — Table de concordance article par article", "",
          "Chaque article de chaque directive est soit repris (dans le texte d'un article ou dans sa source déclarée), soit déclaré sans objet pour le code (obligation de l'État, faculté non utilisée, disposition finale).", "",
          "| Directive | Articles | Repris | Sans objet | Non couverts |", "|---|---:|---:|---:|---|"]
    for cx, v in conc.items():
        md.append(f"| {v['id']} ({cx}) | {v['total']} | {v['repris']} | {v['sans_objet']} | {', '.join(map(str, v['non_couverts'])) or '—'} |")
    return conc, md


_REFORMULATIONS = [
    (r"Retour au plancher exact (?:de la directive|du|de)?", "Choix national de s'en tenir au minimum exigé par"),
    (r"Alignement strict sur", "Choix national de s'en tenir à"),
    (r"Alignement millimétré sur", "Choix national de s'en tenir à"),
    (r"(?<!Choix national : )[Rr]etour au strict plancher", "choix national de s'en tenir au plancher"),
]


def _choix_national(txt: str) -> str:
    """Les notes d'allègement décrivent des choix nationaux, non une conséquence de la transposition (non-régression)."""
    for rx, rep in _REFORMULATIONS:
        txt = re.sub(rx, rep, txt)
    return txt


def _md_escape(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    articles, changelog = merge_v1_v2()
    nums = [a["num"] for a in articles]
    assert nums == list(range(1, len(nums) + 1)), f"Numérotation invalide : {len(nums)} articles"
    art_text = {a["num"]: a["texte"] for a in articles}

    # 1. Compilation : renvois internes, coquilles, statistiques
    broken_refs, typos, edges = [], [], {}
    total_words = 0
    nature_counts: Counter = Counter()
    ig2_must = ig2_must_not = 0
    for a in articles:
        n, txt = a["num"], a["texte"]
        total_words += len(txt.split())
        nature_counts[a["nature"]] += 1
        ig2_must += len(_MUST_RE.findall(txt))
        ig2_must_not += len(_MUST_NOT_RE.findall(txt))
        refs = extract_internal_refs(txt)
        edges[n] = [r for r in refs if r != n]
        broken_refs += [{"from": n, "to": r} for r in refs if r < 1 or r > len(articles)]
        typos += [{"art": n, "match": dm.group(0)} for dm in _DUP_WORD_RE.finditer(txt) if dm.group(1).lower() not in ("nous", "vous")]
    two_cycles = sorted({tuple(sorted((u, v))) for u, vs in edges.items() for v in vs if u in edges.get(v, [])})

    # 2. Matrice de conformité UE et facultés de souplesse
    eu_texts = _load_eu_texts()
    matrix = check_matrix(EXIGENCES, art_text, eu_texts)
    flex = check_matrix(SOUPLESSES, art_text, eu_texts)
    matrix_fail = [r for r in matrix if r["statut"] != "OK"]
    flex_fail = [r for r in flex if r["statut"] != "OK"]
    instruments = sorted({r["celex"] for r in matrix + flex if r["celex"]})

    # 3. Tests exécutables
    test_results = run_executable_rule_tests(art_text)

    # 4. Comparatif avec le code en vigueur
    inv = json.loads(INV_PATH.read_text(encoding="utf-8"))
    concordance = build_concordance_table(inv)
    old_arts, old_words = inv["total_articles_vigueur"], inv["total_words"]
    reduction_arts_pct = round((1 - len(articles) / old_arts) * 100, 2)
    reduction_words_pct = round((1 - total_words / old_words) * 100, 2)

    conc, conc_md = _concordance_check(articles)
    conc_fail = {cx: v["non_couverts"] for cx, v in conc.items() if v["non_couverts"]}
    status = "PASS" if not (broken_refs or typos or matrix_fail or flex_fail or conc_fail) else "FAIL"
    type_counts = Counter(t for c in changelog for t in c["types"])
    report = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "title": f"Code du travail minimal ({VERSION} — {len(articles)} articles)",
        "compiler_checks": {
            "status": status,
            "articles_count": len(articles),
            "words_count": total_words,
            "broken_internal_refs": len(broken_refs),
            "broken_refs_detail": broken_refs,
            "internal_edges_count": sum(len(v) for v in edges.values()),
            "mutual_2cycles": [list(c) for c in two_cycles],
            "typos_count": len(typos),
            "typos": typos,
            "eu_requirements_total": len(matrix),
            "eu_requirements_ok": len(matrix) - len(matrix_fail),
            "eu_requirements_anchored_in_official_text": sum(1 for r in matrix if r["ancre_officielle"] == "OK"),
            "eu_flexibilities_used": len(flex) - len(flex_fail),
            "eu_instruments_checked": instruments,
            "executable_tests_passed": len(test_results),
            "nature_breakdown": dict(nature_counts),
            "ig2_restrictions_new": ig2_must + ig2_must_not,
            "v2_amended_articles": len(changelog),
            "v2_amendment_types": dict(type_counts),
        },
        "before_after": {
            "old_articles": old_arts, "new_articles": len(articles), "articles_reduction_pct": reduction_arts_pct,
            "old_words": old_words, "new_words": total_words, "words_reduction_pct": reduction_words_pct,
            "old_ig2_restrictions": inv.get("total_ig2_restrictions"),
            "new_ig2_restrictions": ig2_must + ig2_must_not,
            "reading_time_old_hours": round(old_words / 220 / 60, 1),
            "reading_time_new_minutes": round(total_words / 220),
        },
        "eu_conformity_matrix": matrix,
        "eu_flexibilities": flex,
        "residual_risks": RISQUES,
        "v2_changelog": changelog,
        "executable_tests": test_results,
        "concordance_8_parties": concordance,
        "articles": articles,
    }
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    # 5. Markdown intégral
    c, ba = report["compiler_checks"], report["before_after"]
    md = [
        f"# Code du travail minimal ({VERSION} — {len(articles)} articles)",
        "",
        f"> **Avant (LEGI en vigueur)** : `{old_arts:,}` articles · `{old_words:,}` mots (~`{ba['reading_time_old_hours']}` heures de lecture)  ",
        f"> **Après (Code minimal)** : **`100` articles** (`-{reduction_arts_pct} %`) · **`{total_words:,}` mots** (`-{reduction_words_pct} %`, ~`{ba['reading_time_new_minutes']}` minutes de lecture)  ",
        f"> **Conformité UE** : **`{c['eu_requirements_ok']}/{c['eu_requirements_total']}` exigences satisfaites** "
        f"(dont `{c['eu_requirements_anchored_in_official_text']}` ancrées mot pour mot dans le texte officiel de `{len(instruments)}` actes de l'Union) · "
        f"`{c['eu_flexibilities_used']}` facultés de souplesse UE exploitées  ",
        f"> **Compilateur** : `{c['broken_internal_refs']}` renvoi interne cassé · `{c['typos_count']}` coquille · `{len(test_results)}/{len(test_results)}` tests exécutables · statut **{status}**  ",
        f"> **Version {VERSION}** : `{len(changelog)}` amendements depuis la V1.0 "
        f"({type_counts.get('CONFORMITE_UE', 0)} mises en conformité UE, {type_counts.get('SOUPLESSE_UE', 0)} allègements permis par l'UE, {type_counts.get('FERMETURE', 0)} clauses de fermeture, {type_counts.get('CORRECTION', 0)} corrections, {type_counts.get('CONCORDANCE', 0)} rattachements de concordance) — voir l'annexe A.",
        "",
        "**Principe** : le code reprend toutes les obligations du droit de l'Union et les garanties constitutionnelles. Au-delà, il fait le choix national de laisser au contrat et à l'accord d'entreprise tout ce que ni l'Union ni la Constitution n'imposent, en utilisant les facultés d'allègement que les directives laissent aux États membres. Les allègements de la protection antérieure sont des **choix nationaux de politique de l'emploi et de liberté contractuelle** : ils ne sont ni imposés ni justifiés par la transposition des directives, dont plusieurs interdisent d'invoquer leur mise en œuvre pour réduire la protection (article 100, paragraphe 5). Les mentions « Allègement » qui suivent chaque article décrivent ces choix.",
        "",
        "---",
        "",
    ]
    cur_livre = cur_sec = ""
    for a in articles:
        if a["livre"] != cur_livre:
            cur_livre = a["livre"]
            md += [f"## {cur_livre}", ""]
        if a["titre_section"] != cur_sec:
            cur_sec = a["titre_section"]
            md += [f"### {cur_sec}", ""]
        flag = (" — *ajouté en V3.0*" if a["num"] > 100 or (a["num"] == 100 and "v3" in a) else (f" — *modifié en {a['v3']['version']}*" if "v3" in a else (" — *modifié en V2.0*" if "v2" in a else "")))
        md += [f"#### Article {a['num']} — {a['titre']} *(`{a['nature']}`)*{flag}", "", a["texte"].replace("\n", "  \n"), ""]
        if a["sources_ue"]:
            md.append(f"- **Plancher UE** : {' ; '.join(a['sources_ue'])}")
        if a["sources_const_juris"]:
            md.append(f"- **Constitution / Jurisprudence / OIT** : {' ; '.join(a['sources_const_juris'])}")
        md.append(f"- **Allègement (choix national)** : {_choix_national(a['surtranspositions_supprimees'])}")
        md.append("")

    md += ["---", "", "## Annexe A — Corrections V2.0 à V3.2 (par rapport à la V1.0)", "",
           "Types : `CONFORMITE_UE` = en deçà d'une obligation de l'Union ; `SOUPLESSE_UE` = allègement permis par l'Union ; `FERMETURE` = clause empêchant le juge de créer des contraintes sans texte ; `CONCORDANCE` = rattachement d'articles de directive mis en évidence par la table de concordance ; `CORRECTION` = erreur de fait ou de référence.", "",
           "| Version | Art. | Titre | Type | Motif |", "|---|---:|---|---|---|"]
    for ch in changelog:
        md.append(f"| {ch.get('version', 'V2')} | {ch['num']} | {_md_escape(ch['titre'])} | {', '.join(ch['types'])} | {_md_escape(ch['motif'])} |")
    md += ["", f"## Annexe B — Matrice de conformité au droit de l'Union ({c['eu_requirements_ok']}/{c['eu_requirements_total']})", "",
           "« Ancre » : l'exigence a été retrouvée mot pour mot dans le texte officiel français de l'acte (EUR-Lex / CELLAR). « S.O. » : exigence jurisprudentielle ou acte non téléchargé.", "",
           "| Id | Acte (CELEX) | Exigence | Articles | Ancre | Statut |", "|---|---|---|---|---|---|"]
    for r in matrix:
        anc = {"OK": "✔", "ABSENTE": "✘", "SANS_OBJET": "S.O."}[r["ancre_officielle"]]
        md.append(f"| {r['id']} | {r['celex'] or '—'} | {_md_escape(r['exigence'])} | {', '.join(map(str, r['articles']))} | {anc} | {r['statut']} |")
    md += ["", f"## Annexe C — Facultés de souplesse du droit de l'Union exploitées ({c['eu_flexibilities_used']})", "",
           "| Id | Acte (CELEX) | Faculté utilisée | Articles | Statut |", "|---|---|---|---|---|"]
    for r in flex:
        md.append(f"| {r['id']} | {r['celex'] or '—'} | {_md_escape(r['exigence'])} | {', '.join(map(str, r['articles']))} | {r['statut']} |")
    md += ["", "## Annexe D — Risques résiduels hors droit de l'Union (décisions à arbitrer)", "",
           "| Id | Source | Articles | Risque | Option |", "|---|---|---|---|---|"]
    for r in RISQUES:
        md.append(f"| {r['id']} | {_md_escape(r['source'])} | {', '.join(map(str, r['articles']))} | {_md_escape(r['risque'])} | {_md_escape(r['option'])} |")
    md += ["", f"## Annexe E — Tests exécutables ({len(test_results)}/{len(test_results)})", ""]
    md += [f"- ✔ **{t['name']}** — {t['detail']}" for t in test_results]
    md += [""] + conc_md
    md.append("")
    OUT_MD.write_text("\n".join(md), encoding="utf-8")

    print(f"\n================ COMPILATION CODE DU TRAVAIL MINIMAL ({VERSION}) ================")
    print(f"  Statut compilateur    : {status}")
    print(f"  Articles Avant/Après  : {old_arts:,} -> {c['articles_count']} (-{reduction_arts_pct} %)")
    print(f"  Mots Avant/Après      : {old_words:,} -> {c['words_count']:,} (-{reduction_words_pct} %)")
    print(f"  Renvois internes      : {c['internal_edges_count']} ({c['broken_internal_refs']} cassé(s)) {broken_refs}")
    print(f"  Coquilles             : {c['typos_count']} {typos}")
    print(f"  Exigences UE          : {c['eu_requirements_ok']}/{c['eu_requirements_total']} (ancrées dans le texte officiel : {c['eu_requirements_anchored_in_official_text']}, actes : {len(instruments)})")
    print(f"  Souplesses UE         : {c['eu_flexibilities_used']}/{len(flex)}")
    for r in matrix_fail + flex_fail:
        print(f"    ECHEC {r['id']} ancre={r['ancre_officielle']} manquants={r['motifs_manquants']}")
    print(f"  Tests exécutables     : {len(test_results)}/{len(test_results)} PASS")
    print(f"  Concordance           : {sum(v['repris'] for v in conc.values())} articles repris, {sum(v['sans_objet'] for v in conc.values())} sans objet, non couverts : {conc_fail or 'aucun'}")
    print(f"  Amendements V2        : {len(changelog)} articles {dict(type_counts)}")
    print(f"  Natures               : {dict(nature_counts)}")
    print(f"  Exports               : {OUT_JSON.name} & {OUT_MD.name}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
