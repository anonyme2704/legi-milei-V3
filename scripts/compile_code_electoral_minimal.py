# -*- coding: utf-8 -*-
"""Compilateur du Code électoral minimal (V3.1 — 55 articles)."""
from __future__ import annotations

import html, json, pathlib, re, sys
from collections import Counter
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from code_electoral_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_electoral_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_electoral_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_electoral"
OLD_ARTICLES, OLD_WORDS = 1250, 140299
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
    check("Art.1 à 3: Art. 3 Const., Dir. 93/109 européennes & Dir. 94/80 + Art. 88-3 municipales", "article 3" in amap[1] and "93/109/CE" in amap[2] and "94/80/CE" in amap[3] and "88-3" in amap[3], "Socle UE & Const.")
    check("Art.7 & 12: probité inéligibilité & respect domaine organique", "droit d'éligibilité" in amap[7] and "loi organique" in amap[12], "Constitution")
    check("Art.13 à 18: identité obligatoire, vote blanc, procuration numérique, open data & fin papier", "photographie" in amap[13] and "bulletins blancs" in amap[14].lower() and "France Identité" in amap[15] and "envoi postal papier" in amap[18], "Modernisation")
    check("Art.25, 27 & 30: interdiction dons entreprises, open data comptes & proportionnalité CNCCFP", "personnes morales" in amap[25] and "1 000 euros" in amap[27] and "particulière gravité" in amap[30], "Transparence financière")
    check("Art.33 & 42: répression fraude 5 ans & contentieux local 60j", "75 000 euros" in amap[33] and "soixante jours" in amap[42], "Sincérité scrutin")
    check("Art.41, 51 & 54: Art. 59 CC, stabilité 12 mois & abrogation hors LO", "article 59" in amap[41] and "douze mois" in amap[51] and "abrogées" in amap[54] and "article 12" in amap[54], "Loyauté démocratique")
    check("Art.1, 4 & 6: domicile 6 mois, militaires mutés, qualité à agir & dénonciation 3j cassation", "domicile réel" in amap[1] and "militaires" in amap[4] and "tiers électeur inscrit" in amap[6] and "préfet" in amap[6] and "trois jours" in amap[6] and "irrecevabilité" in amap[6], "Contentieux listes électorales")
    return tests

def main() -> int:
    n_expected = 55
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
    payload = {"title": "Code électoral minimal", "version": "V3.1", "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "before_after": {"old_articles": OLD_ARTICLES, "new_articles": len(ARTICLES), "articles_reduction_pct": round((1 - len(ARTICLES) / OLD_ARTICLES) * 100, 2), "old_words": OLD_WORDS, "new_words": words, "words_reduction_pct": round((1 - words / OLD_WORDS) * 100, 2)}, "compiler_checks": {"status": status, "internal_edges": edges, "broken_refs": broken, "typos": typos, "eu_requirements_ok": eu_ok, "eu_requirements_total": len(EXIGENCES), "eu_anchors_verified": eu_anchored, "eu_flexibilities_used": len(SOUPLESSES), "executable_tests_passed": len(tests), "nature_breakdown": dict(natures)}, "eu_matrix": eu_details, "flexibilities": SOUPLESSES, "residual_risks": RISQUES_RESIDUELS, "tests": tests, "articles": enriched}
    (OUT_DIR / "code_electoral_minimal.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Code électoral minimal (V3.1 — {len(ARTICLES)} articles)\n", f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %`).\n"]
    cur = None
    for a in ARTICLES:
        if a["livre"] != cur: cur = a["livre"]; md.append(f"## {cur}\n")
        md.append(f"### Article {a['num']} — {a['titre']}\n*{a['nature']} · {a['base']}*\n\n{a['texte']}\n")
    (OUT_DIR / "CODE_ELECTORAL_MINIMAL.md").write_text("\n".join(md), encoding="utf-8")
    print(f"ELECTORAL: {status} | {OLD_ARTICLES}->{len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']}%) | {OLD_WORDS}->{words} mots | UE {eu_ok}/{len(EXIGENCES)} | Tests {len(tests)}/7 | broken={broken}")
    for e in eu_details:
        if not e["ok"]: print(f"  ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    return 0 if status == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
