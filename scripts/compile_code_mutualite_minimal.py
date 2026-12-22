# -*- coding: utf-8 -*-
"""Compilateur du Code de la mutualité minimal (V2.2 — 42 articles)."""
from __future__ import annotations

import html, json, pathlib, re, sys
from collections import Counter
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from code_mutualite_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_mutualite_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_mutualite_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_mutualite"
OLD_ARTICLES, OLD_WORDS = 533, 94485
_TAG_RE, _WS_RE, _DUP_RE = re.compile(r"<[^>]+>"), re.compile(r"\s+"), re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)
_REF_RE = re.compile(r"\barticles?\s+(\d+(?:\s*(?:à|et|,|-)\s*\d+)*)", re.I)
_EXT_TAIL = re.compile(r"^(?:er|-\d+)?\s*(?:de\s+la\s+directive|du\s+règlement|de\s+la\s+Constitution|de\s+la\s+DDHC|du\s+code|de\s+la\s+loi|,\s*paragraphe)", re.I)

def _norm(s: str) -> str:
    return _WS_RE.sub(" ", s.replace("’", "'").replace("\u00a0", " ")).strip()

def extract_refs(text: str) -> list[int]:
    out: list[int] = []
    for m in _REF_RE.finditer(text):
        if _EXT_TAIL.match(text[m.end() : m.end() + 45]): continue
        for part in re.split(r"\s*(?:,|et)\s*", m.group(1)):
            ns = [int(x) for x in re.findall(r"\d+", part)]
            out.extend(range(ns[0], ns[1] + 1) if len(ns) == 2 and ("à" in part or "-" in part) else ns)
    return sorted(set(out))

def run_tests(amap: dict[int, str]) -> list[dict]:
    tests = []
    def check(name: str, cond: bool, detail: str) -> None:
        if not cond: raise AssertionError(f"ECHEC [{name}] : {detail}")
        tests.append({"name": name, "passed": True, "detail": detail})
    check("Art.1, 2 & 5: statut non lucratif, Solvabilité II & open data frais de gestion", "Solvabilité II" in amap[2] and "frais de gestion" in amap[5], "Égalité & transparence")
    check("Art.6, 8 & 13: honorabilité, personne prudente & exemption petites mutuelles", "compétence et d'honorabilité" in amap[6] and "personne prudente" in amap[8] and "petites mutuelles" in amap[13], "Socle UE 2009/138")
    check("Art.15 à 18: fin contrat responsable, résiliation 3 clics & suppression TSA", "contrats responsables" in amap[16] and "trois clics" in amap[17] and "taxe de solidarité additionnelle" in amap[18], "Pouvoir d'achat")
    check("Art.20, 21 & 26: remboursement 5j, euros réels & interdiction résiliation santé", "cinq jours ouvrés" in amap[20] and "euros réels" in amap[21] and "état de santé" in amap[26], "Protection assuré")
    check("Art.9 & 29: fin Conseil supérieur mutualité & supervision unique ACPR", "Conseil supérieur de la mutualité" in amap[9] and "ACPR" in amap[29], "Débureaucratisation")
    check("Art.32 & 39: continuité contrats & abrogation 533 articles", "pleinement valables" in amap[32] and "abrog" in amap[39].lower(), "Sécurité juridique")
    check("Art.15, 39 & 42 (V2.2): renvoi contrat mutualiste au Code des assurances minimal & litiges en cours", "Code des assurances minimal" in amap[15] and "notification individuelle préalable" in amap[15] and "prescription biennale" in amap[15] and "litiges contractuels engagés" in amap[39] and "articles 2, 11, 15 et 37" in amap[42], "Audit R4")
    return tests

def main() -> int:
    n_expected = 42
    assert [a["num"] for a in ARTICLES] == list(range(1, n_expected + 1))
    amap = {a["num"]: a["texte"] for a in ARTICLES}
    broken, typos, edges, words, natures, enriched = [], [], 0, 0, Counter(), []
    for a in ARTICLES:
        words += len(a["texte"].split()); natures[a["nature"]] += 1
        for r in extract_refs(a["texte"]):
            if r != a["num"]: edges += 1
            if r < 1 or r > n_expected: broken.append({"from": a["num"], "to": r})
        for dm in _DUP_RE.finditer(a["texte"]):
            if dm.group(1).lower() not in ("nous", "vous"): typos.append({"art": a["num"], "match": dm.group(0)})
        enriched.append({**a, "titre_section": a["livre"], "sources_ue": [a["base"]] if ("dir." in a["base"].lower() or "règl." in a["base"].lower()) else [], "surtranspositions_supprimees": a["base"] if ("suppression" in a["base"].lower() or "abrogation" in a["base"].lower() or "fin " in a["base"].lower()) else ""})
    eu_texts = {p.stem.split("_", 1)[0]: _norm(html.unescape(_TAG_RE.sub(" ", p.read_text(encoding="utf-8", errors="replace")))).lower() for p in EU_DIR.glob("3*.xhtml")}
    eu_ok = eu_anchored = 0; eu_details = []
    for ex in EXIGENCES:
        txt_eu = eu_texts.get(ex["act"], "")
        anc_ok = bool(txt_eu and _norm(ex["ancre"]).lower() in txt_eu)
        code_blob = _norm(" ".join(amap[n] for n in ex["articles"])).lower()
        missing = [kw for kw in ex["mots_code"] if kw.lower() not in code_blob]
        ok = anc_ok and not missing; eu_anchored += int(anc_ok); eu_ok += int(ok)
        eu_details.append({**ex, "ancre_trouvee": anc_ok, "mots_manquants": missing, "ok": ok})
    tests = run_tests(amap)
    status = "PASS" if (not broken and not typos and eu_ok == len(EXIGENCES) and len(tests) == 7) else "FAIL"
    payload = {"title": "Code de la mutualité minimal", "version": "V2.2", "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "before_after": {"old_articles": OLD_ARTICLES, "new_articles": len(ARTICLES), "articles_reduction_pct": round((1 - len(ARTICLES) / OLD_ARTICLES) * 100, 2), "old_words": OLD_WORDS, "new_words": words, "words_reduction_pct": round((1 - words / OLD_WORDS) * 100, 2)}, "compiler_checks": {"status": status, "internal_edges": edges, "broken_refs": broken, "typos": typos, "eu_requirements_ok": eu_ok, "eu_requirements_total": len(EXIGENCES), "eu_anchors_verified": eu_anchored, "eu_flexibilities_used": len(SOUPLESSES), "executable_tests_passed": len(tests), "nature_breakdown": dict(natures)}, "eu_matrix": eu_details, "flexibilities": SOUPLESSES, "residual_risks": RISQUES_RESIDUELS, "tests": tests, "articles": enriched}
    (OUT_DIR / "code_mutualite_minimal.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Code de la mutualité minimal (V2.2 — {len(ARTICLES)} articles)\n", f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %`).\n"]
    cur = None
    for a in ARTICLES:
        if a["livre"] != cur: cur = a["livre"]; md.append(f"## {cur}\n")
        md.append(f"### Article {a['num']} — {a['titre']}\n*{a['nature']} · {a['base']}*\n\n{a['texte']}\n")
    (OUT_DIR / "CODE_MUTUALITE_MINIMAL.md").write_text("\n".join(md), encoding="utf-8")
    print(f"MUTUALITE: {status} | {OLD_ARTICLES}->{len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']}%) | {OLD_WORDS}->{words} mots | UE {eu_ok}/{len(EXIGENCES)} | Tests {len(tests)}/7 | broken={broken}")
    for e in eu_details:
        if not e["ok"]: print(f"  ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    return 0 if status == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
