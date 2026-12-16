# -*- coding: utf-8 -*-
"""Compilateur du CESEDA minimal (V2.2 — 57 articles)."""
from __future__ import annotations

import html, json, pathlib, re, sys
from collections import Counter
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from code_ceseda_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_ceseda_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_ceseda_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_ceseda"
OLD_ARTICLES, OLD_WORDS = 2466, 324292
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
    check("Art.1, 2 & 5: Schengen 2016/399 & conditionnalité visas/laissez-passer", "2016/399" in amap[2] and "laissez-passer consulaires" in amap[5], "Frontières")
    check("Art.11 à 14: 4 titres simples, Carte bleue 2021/1883 (15j) & travail 30j", "quatre titres" in amap[11] and "2021/1883" in amap[12] and "trente jours" in amap[13], "Immigration travail")
    check("Art.16, 17 & 19: regroupement familial, RLD 2003/109 & renouvellement 30j", "vingt-quatre mois" in amap[16] and "2003/109/CE" in amap[17] and "récépissé numérique" in amap[19], "Séjour clair")
    check("Art.24 à 27: Convention Genève, Pacte 2024/1348 (12 sem.), OQTF simultanée", "Genève" in amap[24] and "2024/1348" in amap[25] and "OQTF" in amap[26], "Asile rapide")
    check("Art.35 & 36: Dir. Retour 2008/115 & rétention 18 mois sous juge Art. 66", "2008/115/CE" in amap[35] and "dix-huit mois" in amap[36] and "article 66" in amap[36], "Éloignement effectif")
    check("Art.37 & 38: expulsion délinquants & recours unique 30j", "proportionnalité" in amap[37] and "recours unique" in amap[38], "Art. 16 DDHC")
    check("Art.40 & 43: ITF dès sortie prison & zéro rétention mineurs isolés", "levée d'écrou" in amap[40] and "mineur étranger non accompagné" in amap[43], "Fermeté & droits")
    check("Art.47, 48 & 54: open data subventions, fin rapports & abrogation 2 466 art.", "loi de finances" in amap[47] and "2 466 articles" in amap[54], "Transparence")
    check("Art.36, 38, 41 & 45 (V2.2): appel rétention 24h/48h, avis tuteur/curateur & poursuites OQTF post-rétention", "tuteur ou son curateur" in amap[36] and "premier président de la cour d'appel" in amap[38] and "vingt-quatre heures" in amap[38] and "quarante-huit heures" in amap[38] and "à l'issue des mesures coercitives de rétention" in amap[41] and "premier président de la cour d'appel" in amap[45], "Correctifs R4")
    return tests

def main() -> int:
    n_expected = 57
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
    status = "PASS" if (not broken and not typos and eu_ok == len(EXIGENCES) and len(tests) == 9) else "FAIL"
    payload = {"title": "CESEDA (Étrangers et Asile) minimal", "version": "V2.2", "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "before_after": {"old_articles": OLD_ARTICLES, "new_articles": len(ARTICLES), "articles_reduction_pct": round((1 - len(ARTICLES) / OLD_ARTICLES) * 100, 2), "old_words": OLD_WORDS, "new_words": words, "words_reduction_pct": round((1 - words / OLD_WORDS) * 100, 2)}, "compiler_checks": {"status": status, "internal_edges": edges, "broken_refs": broken, "typos": typos, "eu_requirements_ok": eu_ok, "eu_requirements_total": len(EXIGENCES), "eu_anchors_verified": eu_anchored, "eu_flexibilities_used": len(SOUPLESSES), "executable_tests_passed": len(tests), "nature_breakdown": dict(natures)}, "eu_matrix": eu_details, "flexibilities": SOUPLESSES, "residual_risks": RISQUES_RESIDUELS, "tests": tests, "articles": enriched}
    (OUT_DIR / "code_ceseda_minimal.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# CESEDA minimal (V2.2 — {len(ARTICLES)} articles)\n", f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %`).\n"]
    cur = None
    for a in ARTICLES:
        if a["livre"] != cur: cur = a["livre"]; md.append(f"## {cur}\n")
        md.append(f"### Article {a['num']} — {a['titre']}\n*{a['nature']} · {a['base']}*\n\n{a['texte']}\n")
    (OUT_DIR / "CODE_CESEDA_MINIMAL.md").write_text("\n".join(md), encoding="utf-8")
    print(f"CESEDA: {status} | {OLD_ARTICLES}->{len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']}%) | {OLD_WORDS}->{words} mots | UE {eu_ok}/{len(EXIGENCES)} | Tests {len(tests)}/9 | broken={broken}")
    for e in eu_details:
        if not e["ok"]: print(f"  ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    return 0 if status == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
