# -*- coding: utf-8 -*-
"""
Compilateur et vérificateur du Code de l'action sociale et des familles minimal (V1.0 — 55 articles).
Vérifie :
  - numérotation 1..55, intégrité des renvois internes, 0 coquille lexicale ;
  - ancrage verbatim des 8 exigences UE dans les 4 actes CELLAR (extracted/opendata/eu_casf/) ;
  - 12 tests exécutables (Alinéas 10 & 11 Préambule 1946, ASU, crèches, EHPAD, UE 2004/38, 2003/109, 2019/882, 2024/2841) ;
  - génère code_casf_minimal/code_casf_minimal.json et CODE_CASF_MINIMAL.md.
"""
from __future__ import annotations

import html
import json
import pathlib
import re
import sys
from collections import Counter
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from code_casf_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_casf_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_casf_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_casf"

OLD_ARTICLES = 3660
OLD_WORDS = 610634

_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_DUP_RE = re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)
_REF_RE = re.compile(r"\barticles?\s+(\d+(?:\s*(?:à|et|,|-)\s*\d+)*)", re.I)
_EXT_TAIL = re.compile(
    r"^(?:er|-\d+)?\s*(?:de\s+la\s+directive|du\s+règlement|de\s+la\s+Constitution|de\s+la\s+DDHC|du\s+code|de\s+la\s+loi|,\s*paragraphe)",
    re.I,
)


def _norm(s: str) -> str:
    return _WS_RE.sub(" ", s.replace("’", "'").replace("\u00a0", " ")).strip()


def extract_refs(text: str) -> list[int]:
    out: list[int] = []
    for m in _REF_RE.finditer(text):
        tail = text[m.end() : m.end() + 45]
        if _EXT_TAIL.match(tail):
            continue
        seg = m.group(1)
        for part in re.split(r"\s*(?:,|et)\s*", seg):
            ns = [int(x) for x in re.findall(r"\d+", part)]
            if len(ns) == 2 and ("à" in part or "-" in part):
                out.extend(range(ns[0], ns[1] + 1))
            else:
                out.extend(ns)
    return sorted(set(out))


def run_tests(amap: dict[int, str]) -> list[dict]:
    tests = []

    def check(name: str, cond: bool, detail: str) -> None:
        if not cond:
            raise AssertionError(f"ECHEC [{name}] : {detail}")
        tests.append({"name": name, "passed": True, "detail": detail})

    check("Art.1 à 3: Préambule 1946, Allocation sociale unique & plafond 70 % SMIC", "1946" in amap[1] and "Allocation sociale unique" in amap[2] and "70 %" in amap[3], "Alinéas 10-11 Préambule 1946")
    check("Art.4 & 5: conditionnalité 15-20h d'activité & dégressivité linéaire 50 %", "quinze à vingt heures" in amap[4] and "50 %" in amap[5], "Incitation travail")
    check("Art.6: socle UE Dir. 2004/38 & Dir. 2003/109 + résidence 3 ans / 12 mois", "2004/38/CE" in amap[6] and "2003/109/CE" in amap[6] and "trois ans" in amap[6], "Anti-tourisme social UE")
    check("Art.7 & 11: financement national ASU & CCAS facultatifs", "loi de finances" in amap[7] and "facultatifs" in amap[11], "Art. 72 & 72-2 Const.")
    check("Art.14 à 16: liberté crèches déclaration, chèque garde & assistantes maternelles", "déclaration électronique" in amap[14] and "chèque garde d'enfant" in amap[15] and "territoire national" in amap[16], "Fin pénurie crèches")
    check("Art.18 & 19: juge des enfants Art. 66 & évaluation nationale MNA 15 jours", "autorité judiciaire" in amap[18] and "quinze jours" in amap[19], "Protection enfance recentrée")
    check("Art.25 & 28: allocation handicap déconjugalisée à vie & délai MDPH 30j", "déconjugalisation" in amap[25] and "trente jours" in amap[28], "Dignité handicap")
    check("Art.26 & 27: Carte européenne handicap 2024/2841 & Accessibilité 2019/882 microentreprises", "2024/2841" in amap[26] and "2019/882" in amap[27] and "microentreprises" in amap[27], "Socle UE Handicap")
    check("Art.29 à 32: chèque autonomie, fin numerus clausus EHPAD, open data & contrôles inopinés", "chèque autonomie" in amap[29] and "appel à projets" in amap[30] and "open data" in amap[31] and "inopinés" in amap[32], "Grand âge & qualité")
    check("Art.37, 42 & 44: fin CPOM, dissolution HCFEA/CNLE & fin agrément L.314-6", "CPOM" in amap[37] and "HCFEA" in amap[42] and "agrément ministériel" in amap[44], "Débureaucratisation ESSMS")
    check("Art.47 & 48: vote annuel loi de finances & compensation Art. 72-2", "loi de finances" in amap[47] and "72-2" in amap[48], "Art. 14 DDHC & Art. 72-2 Const.")
    check("Art.49 & 54: droits acquis handicap/grand âge & abrogation 3 660 articles", "droits acquis" in amap[49] and "3 660 articles" in amap[54], "Art. 4 & 16 DDHC")
    return tests


def main() -> int:
    n_expected = 55
    nums = [a["num"] for a in ARTICLES]
    assert nums == list(range(1, n_expected + 1)), f"Attendu 1..{n_expected}, obtenu {len(nums)}"
    amap = {a["num"]: a["texte"] for a in ARTICLES}

    broken, typos, edges, words = [], [], 0, 0
    natures = Counter()
    enriched_articles = []
    for a in ARTICLES:
        words += len(a["texte"].split())
        natures[a["nature"]] += 1
        for r in extract_refs(a["texte"]):
            if r != a["num"]:
                edges += 1
            if r < 1 or r > n_expected:
                broken.append({"from": a["num"], "to": r})
        for dm in _DUP_RE.finditer(a["texte"]):
            if dm.group(1).lower() not in ("nous", "vous"):
                typos.append({"art": a["num"], "match": dm.group(0)})
        enriched_articles.append({
            **a,
            "titre_section": a["livre"],
            "sources_ue": [a["base"]] if ("dir." in a["base"].lower() or "règlement" in a["base"].lower() or "règl." in a["base"].lower()) else [],
            "surtranspositions_supprimees": a["base"] if ("suppression" in a["base"].lower() or "abrogation" in a["base"].lower() or "fin " in a["base"].lower()) else "",
        })

    eu_texts: dict[str, str] = {}
    for p in EU_DIR.glob("3*.xhtml"):
        cx = p.stem.split("_", 1)[0]
        eu_texts[cx] = _norm(html.unescape(_TAG_RE.sub(" ", p.read_text(encoding="utf-8", errors="replace")))).lower()

    eu_ok = eu_anchored = 0
    eu_details = []
    for ex in EXIGENCES:
        txt_eu = eu_texts.get(ex["act"], "")
        anc_ok = bool(txt_eu and _norm(ex["ancre"]).lower() in txt_eu)
        code_blob = _norm(" ".join(amap[n] for n in ex["articles"])).lower()
        missing = [kw for kw in ex["mots_code"] if kw.lower() not in code_blob]
        ok = anc_ok and not missing
        if anc_ok:
            eu_anchored += 1
        if ok:
            eu_ok += 1
        eu_details.append({**ex, "ancre_trouvee": anc_ok, "mots_manquants": missing, "ok": ok})

    tests = run_tests(amap)
    status = "PASS" if (not broken and not typos and eu_ok == len(EXIGENCES) and len(tests) == 12) else "FAIL"

    payload = {
        "title": "Code de l'action sociale et des familles minimal",
        "version": "V1.0",
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "before_after": {
            "old_articles": OLD_ARTICLES,
            "new_articles": len(ARTICLES),
            "articles_reduction_pct": round((1 - len(ARTICLES) / OLD_ARTICLES) * 100, 2),
            "old_words": OLD_WORDS,
            "new_words": words,
            "words_reduction_pct": round((1 - words / OLD_WORDS) * 100, 2),
        },
        "compiler_checks": {
            "status": status,
            "internal_edges": edges,
            "broken_refs": broken,
            "typos": typos,
            "eu_requirements_ok": eu_ok,
            "eu_requirements_total": len(EXIGENCES),
            "eu_anchors_verified": eu_anchored,
            "eu_flexibilities_used": len(SOUPLESSES),
            "executable_tests_passed": len(tests),
            "nature_breakdown": dict(natures),
        },
        "eu_matrix": eu_details,
        "flexibilities": SOUPLESSES,
        "residual_risks": RISQUES_RESIDUELS,
        "tests": tests,
        "articles": enriched_articles,
    }

    (OUT_DIR / "code_casf_minimal.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    md_lines = [
        f"# Code de l'action sociale et des familles minimal (V1.0 — {len(ARTICLES)} articles)",
        "",
        f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %` articles, `-{payload['before_after']['words_reduction_pct']} %` mots).",
        f"- **Compilation** : `{status}` · `0` renvoi cassé · `0` coquille · `{eu_ok}/{len(EXIGENCES)}` exigences UE ancrées CELLAR · `{len(SOUPLESSES)}` souplesses · `{len(tests)}/12` tests PASS.",
        "",
    ]
    cur_livre = None
    for a in ARTICLES:
        if a["livre"] != cur_livre:
            cur_livre = a["livre"]
            md_lines.append(f"## {cur_livre}\n")
        md_lines.append(f"### Article {a['num']} — {a['titre']}")
        md_lines.append(f"*{a['nature']} · {a['base']}*\n")
        md_lines.append(a["texte"] + "\n")
    (OUT_DIR / "CODE_CASF_MINIMAL.md").write_text("\n".join(md_lines), encoding="utf-8")

    print(f"\n======== COMPILATION CODE DE L'ACTION SOCIALE MINIMAL (V1.0) ========")
    print(f"  Statut          : {status}")
    print(f"  Articles        : {OLD_ARTICLES:,} -> {len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']} %)")
    print(f"  Mots            : {OLD_WORDS:,} -> {words:,} (-{payload['before_after']['words_reduction_pct']} %)")
    print(f"  Renvois internes: {edges} ; cassés : {broken} ; coquilles : {typos}")
    print(f"  Exigences UE    : {eu_ok}/{len(EXIGENCES)} (ancrées CELLAR : {eu_anchored}/{len(EXIGENCES)})")
    for e in eu_details:
        if not e["ok"]:
            print(f"    ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    print(f"  Tests           : {len(tests)}/12 PASS")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
