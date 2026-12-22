#!/usr/bin/env python3
"""
Compilateur du prototype de Partie réglementaire minimale du Code de l'environnement (R. 1 à R. 40).
Remplace les 5 020 articles réglementaires (R, D et A) du Code de l'environnement LEGI (-99,20 %).
Vérifie numérotation, renvois législatifs (Art. 1..63), renvois internes (R. 1..40), coquilles,
longueur (60-200 mots/article), zéro PII et 8 tests opérationnels concrets.
100 % local, 0 €.
"""
from __future__ import annotations
import pathlib as _pathlib
import sys as _sys

_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from donnees_personnelles import MOTS  # noqa: E402

from collections import OrderedDict
from datetime import datetime
import json
from pathlib import Path
import re
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from code_environnement_minimal.reglementaire import ARTICLES_R
from scripts.appliquer_corrections_reglementaire import appliquer as _appliquer_corrections

ARTICLES_R = _appliquer_corrections(ARTICLES_R, "code_environnement_minimal")  # V10.2 : mise en cohérence avec la partie législative

OUT_DIR = PROJECT_ROOT / "code_environnement_minimal"
LEG_JSON = OUT_DIR / "code_environnement_minimal.json"
OUT_JSON = OUT_DIR / "reglementaire_environnement_minimal.json"
OUT_MD = OUT_DIR / "REGLEMENTAIRE_ENVIRONNEMENT_MINIMAL.md"

OLD_REG_ARTICLES = 5020
REQUIRED_FIELDS = ("num", "code_num", "livre", "titre", "art_leg", "base_ue", "texte")
PII_PATTERNS = MOTS

_ART_LEG_FIELD_RE = re.compile(r"\bArt\.\s*(\d+)\b")
_R_REF_RE = re.compile(r"\bR\.\s*(\d+)\b")
_TEXT_LEG_REF_RE = re.compile(
    r"\barticles?\s+(?!R\.)(\d+(?:er)?(?:\s*(?:,|\bet\b|\b[àa]\b)\s*(?!R\.)\d+)*)",
    re.I,
)
_EXT_TAIL_RE = re.compile(
    r"^(?:er)?(?:,?\s*(?:et\s+suivants|bis|ter|quater|paragraphes?|§|alin[eé]as?|points?)\s*[^,.;()]{0,35},?)?\s*"
    r"(?:de\s+la\s+directive|de\s+ladite|de\s+cette\s+directive|de\s+son|du\s+trait[eé]|du\s+r[eè]glement|"
    r"de\s+la\s+charte|de\s+la\s+constitution|de\s+la\s+d[eé]claration)",
    re.I,
)
_DUP_RE = re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)


def extract_leg_refs_from_field(art_leg: str) -> list[int]:
    return sorted({int(m.group(1)) for m in _ART_LEG_FIELD_RE.finditer(art_leg)})


def extract_r_refs(text: str) -> list[int]:
    return sorted({int(m.group(1)) for m in _R_REF_RE.finditer(text)})


def extract_leg_refs_from_text(text: str) -> list[int]:
    out: list[int] = []
    for m in _TEXT_LEG_REF_RE.finditer(text):
        tail = text[m.end() : m.end() + 120]
        if _EXT_TAIL_RE.match(tail):
            continue
        # Exclure "son article 14" quand il suit une directive dans la même phrase
        prefix = text[max(0, m.start() - 12) : m.start()].lower()
        if "son " in prefix:
            continue
        for piece in re.split(r"\s*(?:,|\bet\b)\s*", m.group(1)):
            ns = [int(x) for x in re.findall(r"\d+", piece)]
            if len(ns) == 2 and re.search(r"\b[àa]\b", piece):
                out.extend(range(ns[0], ns[1] + 1))
            else:
                out.extend(ns)
    return sorted(set(out))


def run_operational_tests(rmap: dict[int, str]) -> list[dict]:
    tests: list[dict] = []

    def check(name: str, cond: bool, detail: str) -> None:
        if not cond:
            raise AssertionError(f"ECHEC [{name}] : {detail}")
        tests.append({"name": name, "passed": True, "detail": detail})

    check(
        "T1 — Verrou sur les arrêtés et circulaires d'application et répertoire unique",
        "arrêtés, instructions et circulaires" in rmap[1]
        and "douze mois" in rmap[1]
        and "inopposable" in rmap[2],
        "Art. R. 1 & R. 2 : verrou anti-surtransposition, caducité 12 mois, opposabilité du répertoire unique",
    )
    check(
        "T2 — Guichet numérique unique, complétude 15 jours, silence vaut accord 2 mois et 6 mois max",
        "quinze jours" in rmap[3]
        and "guichet numérique unique" in rmap[3]
        and "deux mois" in rmap[4]
        and "vaut accord" in rmap[4]
        and "six mois" in rmap[4],
        "Art. R. 3 & R. 4 : dématérialisation intégrale, complétude 15j, SVA 2 mois, autorisation unique 6 mois",
    )
    check(
        "T3 — EIE annexes I-II UE, cas par cas 30 jours (art. 5, clause filet comprise), annexe IV et consultation 30 jours",
        "annexes I et II" in rmap[5]
        and "2011/92/UE" in rmap[5]
        and "trente jours" in rmap[6]
        and "clause filet" in rmap[6]
        and "annexe IV" in rmap[7]
        and "trente jours" in rmap[8]
        and "consultation électronique" in rmap[8],
        "Art. R. 5 à R. 8 : EIE strict UE sans surtransposition, cas par cas 30 j (art. 5), consultation électronique 30 j",
    )
    check(
        "T4 — Nomenclature ICPE réduite UE (IED/Seveso) et renvoi direct MTD/BREF au JOUE",
        "2010/75/UE" in rmap[11]
        and "2012/18/UE" in rmap[11]
        and "MTD" in rmap[13]
        and "BREF" in rmap[13]
        and "JOUE" in rmap[13]
        and "disproportionnés" in rmap[14],
        "Art. R. 11, R. 13 & R. 14 : nomenclature stricte UE, application directe MTD/BREF JOUE et dérogation art. 15 § 4",
    )
    check(
        "T5 — Seveso III, remise en état simplifiée, autocontrôle numérisé et sûreté nucléaire",
        "2012/18/UE" in rmap[15]
        and "rapport de base" in rmap[16]
        and "tiers aménageur" in rmap[16]
        and "autocontrôle" in rmap[17]
        and "Euratom" in rmap[19],
        "Art. R. 15, R. 16, R. 17 & R. 19 : Seveso III, friches industrielles, autosurveillance numérique et continuité nucléaire",
    )
    check(
        "T6 — Eau DCE 2000/60, Air 2024/2881 sans ZFE/PCAET, Déchets 2008/98 et fin AGEC/Triman",
        "2000/60/CE" in rmap[20]
        and "2024/2881" in rmap[24]
        and "ZFE" in rmap[24]
        and "2008/98/CE" in rmap[31]
        and "Triman" in rmap[32],
        "Art. R. 20, R. 24, R. 31 & R. 32 : seuils UE directs Eau/Air/Déchets et suppression des surcouches nationales",
    )
    check(
        "T7 — Natura 2000, espèces protégées avec instruction prioritaire RIIPM et IAL numérique unique",
        "IAL" in rmap[10]
        and "Natura 2000" in rmap[27]
        and "instruction prioritaire" in rmap[28]
        and "RIIPM" in rmap[28]
        and "2009/147/CE" in rmap[29],
        "Art. R. 10, R. 27, R. 28 & R. 29 : IAL en un clic, Natura 2000 contractuel, dérogation RIIPM et liste UE espèces",
    )
    check(
        "T8 — Police judiciaire sous procureur, sanctions contradictoires, abrogation 5 020 art. R/D/A sous réserve des maintiens légaux, entrée en vigueur avec la loi",
        "procureur de la République" in rmap[36]
        and "procédure contradictoire" in rmap[37]
        and "abrog" in rmap[39].lower()
        and "vingt-quatre mois" in rmap[39]
        and "septième mois" in rmap[40],
        "Art. R. 36, R. 37, R. 39 & R. 40 : recentrage régalien, sanctions contradictoires, abrogation des 5 020 articles R/D/A et maintien 24 mois (art. 59)",
    )
    return tests


def render_markdown(payload: dict) -> str:
    stats = payload["before_after"]
    checks = payload["compiler_checks"]
    lines = [
        f"# {payload['title']}",
        "",
        f"> Généré le {payload['generated_at']} — Statut compilateur : **{checks['status']}**",
        "",
        "## Synthèse chiffrée — Réponse au risque de rebureaucratisation",
        "",
        "| Indicateur | Ancien Code (LEGI R/D/A) | Partie réglementaire minimale | Variation |",
        "| --- | ---: | ---: | ---: |",
        f"| Nombre d'articles réglementaires | {stats['old_reg_articles']:,} | {stats['new_reg_articles']} | **-{stats['articles_reduction_pct']:.2f} %** |".replace(",", " "),
        f"| Volume rédactionnel (partie R minimale) | — | {checks['words_count']:,} mots (moy. {checks['avg_words_per_article']} mots/art.) | Lecture ~{stats['reading_time_new_minutes']} min |".replace(",", " "),
        f"| Cohérence renvois législatifs (`Art. 1..63`) | — | {checks['leg_refs_count']} renvois vérifiés | **0 cassé** |",
        f"| Cohérence renvois internes (`R. 1..40`) | — | {checks['internal_r_edges_count']} renvois vérifiés | **0 cassé** |",
        f"| Tests opérationnels exécutés | — | {checks['operational_tests_passed']}/{checks['operational_tests_total']} | **100 % PASS** |",
        "",
        "## Vérifications opérationnelles",
        "",
    ]
    for t in payload["operational_tests"]:
        lines.append(f"- [x] **{t['name']}** — {t['detail']}")
    lines.append("")

    by_livre: OrderedDict[str, list[dict]] = OrderedDict()
    for a in payload["articles"]:
        by_livre.setdefault(a["livre"], []).append(a)

    for livre, arts in by_livre.items():
        lines.append(f"## {livre}")
        lines.append("")
        for a in arts:
            lines.append(f"### Article {a['code_num']} — {a['titre']}")
            lines.append(f"*Renvoi législatif : {a['art_leg']} | Base / objectif : {a['base_ue']}*")
            lines.append("")
            lines.append(a["texte"])
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    leg_data = json.loads(LEG_JSON.read_text(encoding="utf-8"))
    leg_nums = {int(a["num"]) for a in leg_data["articles"]}
    assert leg_nums == set(range(1, 64)), f"Partie législative attendue 1..63, obtenu {len(leg_nums)}"

    n_expected = 40
    nums = [a["num"] for a in ARTICLES_R]
    assert nums == list(range(1, n_expected + 1)), f"Numérotation attendue 1..{n_expected}, obtenu {nums}"

    broken_leg_refs: list[dict] = []
    broken_r_refs: list[dict] = []
    word_count_violations: list[dict] = []
    typos: list[dict] = []
    pii_hits: list[dict] = []
    leg_refs_total = 0
    internal_r_edges = 0
    total_words = 0
    word_counts: list[int] = []
    rmap: dict[int, str] = {}

    for a in ARTICLES_R:
        for field in REQUIRED_FIELDS:
            assert field in a and str(a[field]).strip(), f"Champ manquant ou vide '{field}' dans {a.get('code_num')}"
        expected_code_num = f"R. {a['num']}"
        assert a["code_num"] == expected_code_num, f"code_num attendu '{expected_code_num}', obtenu '{a['code_num']}'"

        rmap[a["num"]] = a["texte"]
        w = len(a["texte"].split())
        total_words += w
        word_counts.append(w)
        if w < 60 or w > 200:
            word_count_violations.append({"code_num": a["code_num"], "words": w})

        # Vérification des renvois législatifs (champ art_leg + corps texte)
        field_leg_refs = extract_leg_refs_from_field(a["art_leg"])
        assert field_leg_refs, f"Aucun renvoi législatif valide dans art_leg de {a['code_num']}"
        text_leg_refs = extract_leg_refs_from_text(a["texte"])
        for ref in sorted(set(field_leg_refs + text_leg_refs)):
            leg_refs_total += 1
            if ref not in leg_nums:
                broken_leg_refs.append({"from": a["code_num"], "to_leg": ref})

        # Vérification des renvois internes (R. X)
        for rref in extract_r_refs(a["texte"]):
            if rref != a["num"]:
                internal_r_edges += 1
            if rref < 1 or rref > n_expected:
                broken_r_refs.append({"from": a["code_num"], "to_r": f"R. {rref}"})

        # Vérification coquilles (mots doublés)
        for dm in _DUP_RE.finditer(a["texte"]):
            if dm.group(1).lower() not in ("nous", "vous"):
                typos.append({"code_num": a["code_num"], "match": dm.group(0)})

        # Vérification 0 PII
        blob = " ".join(str(a[f]) for f in REQUIRED_FIELDS).lower()
        for pat in PII_PATTERNS:
            if pat in blob:
                pii_hits.append({"code_num": a["code_num"], "pattern": pat})

    assert not broken_leg_refs, f"Renvois législatifs cassés : {broken_leg_refs}"
    assert not broken_r_refs, f"Renvois internes R. cassés : {broken_r_refs}"
    assert not word_count_violations, f"Articles hors plage 60-200 mots : {word_count_violations}"
    assert not typos, f"Coquilles détectées : {typos}"
    assert not pii_hits, f"PII détectées : {pii_hits}"

    op_tests = run_operational_tests(rmap)
    reduction_pct = round((1 - (n_expected / OLD_REG_ARTICLES)) * 100, 2)

    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "title": "Partie réglementaire minimale du Code de l'environnement (R. 1 à R. 40)",
        "legislative_source": "code_environnement_minimal.json (63 articles)",
        "compiler_checks": {
            "status": "PASS",
            "articles_count": n_expected,
            "words_count": total_words,
            "min_words_per_article": min(word_counts),
            "max_words_per_article": max(word_counts),
            "avg_words_per_article": round(total_words / n_expected, 1),
            "leg_refs_count": leg_refs_total,
            "broken_leg_refs": broken_leg_refs,
            "internal_r_edges_count": internal_r_edges,
            "broken_r_refs": broken_r_refs,
            "typos": typos,
            "pii_hits": pii_hits,
            "operational_tests_passed": len(op_tests),
            "operational_tests_total": len(op_tests),
        },
        "before_after": {
            "old_reg_articles": OLD_REG_ARTICLES,
            "new_reg_articles": n_expected,
            "articles_reduction_pct": reduction_pct,
            "new_words": total_words,
            "reading_time_new_minutes": round(total_words / 220, 1),
        },
        "operational_tests": op_tests,
        "articles": ARTICLES_R,
    }

    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(render_markdown(payload), encoding="utf-8")

    print(
        f"[PASS] Partie réglementaire minimale compilée : {n_expected} articles (R. 1..R. 40), "
        f"{total_words} mots (min={min(word_counts)}, max={max(word_counts)}, moy={round(total_words / n_expected, 1)}), "
        f"-{reduction_pct:.2f} % vs {OLD_REG_ARTICLES} articles R/D/A, "
        f"{leg_refs_total} renvois Art. OK, {internal_r_edges} renvois R. OK, "
        f"0 PII, {len(op_tests)}/{len(op_tests)} tests opérationnels PASS."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
