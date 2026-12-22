#!/usr/bin/env python3
"""
Compilateur du prototype de Partie réglementaire minimale du Code de l'urbanisme et de la construction (R. 1 à R. 40).
Remplace les 4 108 articles réglementaires (R, D et A) du Code de l'urbanisme et du CCH LEGI (-99,02 %).
Vérifie numérotation, renvois législatifs (Art. 1..62), renvois internes (R. 1..40), coquilles,
longueur (60-140 mots/article), zéro PII et 8 tests opérationnels concrets.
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

from code_urba_construction_minimal.reglementaire import ARTICLES_R
from scripts.appliquer_corrections_reglementaire import appliquer as _appliquer_corrections

ARTICLES_R = _appliquer_corrections(ARTICLES_R, "code_urba_construction_minimal")  # V10.2 : mise en cohérence avec la partie législative

OUT_DIR = PROJECT_ROOT / "code_urba_construction_minimal"
LEG_JSON = OUT_DIR / "code_urba_construction_minimal.json"
OUT_JSON = OUT_DIR / "reglementaire_urba_minimal.json"
OUT_MD = OUT_DIR / "REGLEMENTAIRE_URBA_MINIMAL.md"

OLD_REG_ARTICLES = 4108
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
    r"de\s+la\s+charte|de\s+la\s+constitution|de\s+la\s+d[eé]claration|du\s+code\s+civil|de\s+la\s+convention)",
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
        "T1 — Verrou sur les arrêtés et circulaires d'application, caducité 12 mois et répertoire unique",
        "arrêtés, instructions et circulaires" in rmap[1]
        and "CERFA" in rmap[1]
        and "douze mois" in rmap[1]
        and "inopposable" in rmap[2],
        "Art. R. 1 & R. 2 : interdiction des sur-normes locales/CERFA, caducité 12 mois et répertoire unique",
    )
    check(
        "T2 — Planification simplifiée à 3 zones (INSPIRE), fin des règles esthétiques et du stationnement imposé",
        "trois zones" in rmap[4]
        and "2007/2/CE" in rmap[4]
        and "prescription esthétique arbitraire" in rmap[5]
        and "stationnement" in rmap[5],
        "Art. R. 4 & R. 5 : 3 zones exclusives (urbaine, agricole/naturelle, risques), fin esthétique arbitraire & parkings imposés",
    )
    check(
        "T3 — Permis unique à 4 pièces, complétude 15 jours, délais de l'art. 16 (30/60 j sans prorogation), SVA et attestation automatique",
        "quatre pièces essentielles" in rmap[11]
        and "quinze jours" in rmap[12]
        and "trente jours" in rmap[13]
        and "soixante jours" in rmap[13]
        and "ne peuvent être prorogés" in rmap[13]
        and "vaut accord impératif" in rmap[13]
        and "attestation d'accord tacite" in rmap[13],
        "Art. R. 11 à R. 13 : guichet unique 4 pièces, complétude 15j (1 demande), SVA impératif et attestation auto",
    )
    check(
        "T4 — Dispense totale <= 40 m², libre transformation bureaux en logements et ABF encadré 100 m / 15 j",
        "quarante mètres carrés" in rmap[14]
        and "transformation de bureaux" in rmap[14]
        and "cent mètres" in rmap[15]
        and "quinze jours" in rmap[15],
        "Art. R. 14 & R. 15 : dispense <= 40 m², bureaux -> logements libre, ABF limité à 100 m et 15 jours",
    )
    check(
        "T5 — Produits de construction marquage CE (RPC), incendie/sismique/accessibilité par objectifs de résultat",
        "305/2011" in rmap[19]
        and "marquage CE" in rmap[19]
        and "objectifs de résultat" in rmap[21]
        and "EN 13501" in rmap[21]
        and "objectifs de résultat" in rmap[22]
        and "évolutifs" in rmap[22],
        "Art. R. 19, R. 21 & R. 22 : renvoi direct RPC marquage CE, équivalence de solution incendie/sismique/accessibilité",
    )
    check(
        "T6 — Performance énergétique strict plancher EPBD 2024/1275 sans RE2020 et DPE sans interdiction de louer",
        "2024/1275" in rmap[23]
        and "RE2020" in rmap[23]
        and "2028" in rmap[23]
        and "2030" in rmap[23]
        and "interdiction nationale de louer" in rmap[25]
        and "dix ans" in rmap[25],
        "Art. R. 23 & R. 25 : calendrier strict EPBD 2028/2030, abrogation surtransposition RE2020 et DPE informatif",
    )
    check(
        "T7 — Garantie décennale, VEFA simplifiée, bail libre sans encadrement et AG copropriété numérique",
        "responsabilité décennale" in rmap[27]
        and "dommages-ouvrage" in rmap[27]
        and "garantie financière d'achèvement" in rmap[28]
        and "sans encadrement" in rmap[29]
        and "voie électronique" in rmap[32],
        "Art. R. 27, R. 28, R. 29 & R. 32 : décennale sans DO particuliers, VEFA souple, bail libre et AG numérique",
    )
    check(
        "T8 — Contentieux purgé (2 mois/6 mois/abusif), visite JLD, astreinte contradictoire et abrogation 4 108 art.",
        "cristallisation des moyens" in rmap[35]
        and "six mois" in rmap[35]
        and "amende civile" in rmap[36]
        and "procédure contradictoire" in rmap[37]
        and "juge des libertés et de la détention" in rmap[38]
        and "l'ensemble des dispositions réglementaires" in rmap[39]
        and "douze mois" in rmap[39]
        and "douze mois" in rmap[40],
        "Art. R. 35 à R. 40 : cristallisation 2 mois, jugement 6 mois, amende abusif, JLD, astreinte et abrogation 4 108 art. R/D/A",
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
        "| Indicateur | Anciens Codes (Urbanisme + CCH LEGI R/D/A) | Partie réglementaire minimale | Variation |",
        "| --- | ---: | ---: | ---: |",
        f"| Nombre d'articles réglementaires | {stats['old_reg_articles']:,} | {stats['new_reg_articles']} | **-{stats['articles_reduction_pct']:.2f} %** |".replace(",", " "),
        f"| Volume rédactionnel (partie R minimale) | — | {checks['words_count']:,} mots (moy. {checks['avg_words_per_article']} mots/art.) | Lecture ~{stats['reading_time_new_minutes']} min |".replace(",", " "),
        f"| Cohérence renvois législatifs (`Art. 1..62`) | — | {checks['leg_refs_count']} renvois vérifiés | **0 cassé** |",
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
    assert leg_nums == set(range(1, 63)), f"Partie législative attendue 1..62, obtenu {len(leg_nums)}"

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
        # R. 30 est un simple renvoi au Code des procédures civiles d'exécution (régime unique de l'expulsion).
        if (w < 60 and a["code_num"] != "R. 30") or w > 140:
            word_count_violations.append({"code_num": a["code_num"], "words": w})

        field_leg_refs = extract_leg_refs_from_field(a["art_leg"])
        assert field_leg_refs, f"Aucun renvoi législatif valide dans art_leg de {a['code_num']}"
        text_leg_refs = extract_leg_refs_from_text(a["texte"])
        for ref in sorted(set(field_leg_refs + text_leg_refs)):
            leg_refs_total += 1
            if ref not in leg_nums:
                broken_leg_refs.append({"from": a["code_num"], "to_leg": ref})

        for rref in extract_r_refs(a["texte"]):
            if rref != a["num"]:
                internal_r_edges += 1
            if rref < 1 or rref > n_expected:
                broken_r_refs.append({"from": a["code_num"], "to_r": f"R. {rref}"})

        for dm in _DUP_RE.finditer(a["texte"]):
            if dm.group(1).lower() not in ("nous", "vous"):
                typos.append({"code_num": a["code_num"], "match": dm.group(0)})

        blob = " ".join(str(a[f]) for f in REQUIRED_FIELDS).lower()
        for pat in PII_PATTERNS:
            if pat in blob:
                pii_hits.append({"code_num": a["code_num"], "pattern": pat})

    assert not broken_leg_refs, f"Renvois législatifs cassés : {broken_leg_refs}"
    assert not broken_r_refs, f"Renvois internes R. cassés : {broken_r_refs}"
    assert not word_count_violations, f"Articles hors plage 60-140 mots : {word_count_violations}"
    assert not typos, f"Coquilles détectées : {typos}"
    assert not pii_hits, f"PII détectées : {pii_hits}"

    op_tests = run_operational_tests(rmap)
    reduction_pct = round((1 - (n_expected / OLD_REG_ARTICLES)) * 100, 2)

    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "title": "Partie réglementaire minimale du Code de l'urbanisme et de la construction (R. 1 à R. 40)",
        "legislative_source": "code_urba_construction_minimal.json (62 articles)",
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
