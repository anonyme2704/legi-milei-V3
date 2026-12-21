# -*- coding: utf-8 -*-
"""Compilateur du Code de procédure pénale minimal (V3.3 — 81 articles)."""
from __future__ import annotations

import html, json, pathlib, re, sys
from collections import Counter
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from code_proc_pen_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_proc_pen_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_proc_pen_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_proc_pen"
OLD_ARTICLES, OLD_WORDS = 2033, 230893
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
    check("Art.1 à 5: équilibre fermeté/droits, Dir. 2012/29 victimes & plainte numérique", "2012/29/UE" in amap[3] and "en ligne" in amap[4], "Droits victimes")
    check("Art.19 à 21: GAV 96h/144h, Dir. 2012/13 information & Dir. 2013/48 avocat", "quatre-vingt-seize heures" in amap[19] and "2012/13/UE" in amap[20] and "2013/48/UE" in amap[21], "Socle UE GAV")
    check("Art.23 à 28: perquisitions nocturnes JLD, IMSI, infiltration, repentis & témoins anonymes", "toute heure de la nuit" in amap[23] and "IMSI-catchers" in amap[24] and "changement d'identité" in amap[27] and "identité protégée" in amap[28], "Arsenal anti-gangs")
    check("Art.41, 50 & 51: détention provisoire JLD & fin des vices de forme sans grief", "détention provisoire" in amap[41] and "substantielle et prouvée" in amap[50], "Anti-impunité")
    check("Art.56 à 60: comparution immédiate 48-72h, mandat de dépôt par défaut & assises spéciales anti-narcos", "comparution immédiate" in amap[56] and "mandat de dépôt" in amap[57] and "spécialement composée" in amap[60], "Fermeté jugement")
    check("Art.68, 71 & 79: visio haut risque, dossier 100 % numérique & abrogation 2 033 art.", "visioconférence" in amap[68] and "plateforme numérique unique" in amap[71] and "est abrogé et remplacé" in amap[79] and "officiers" in amap[79] and "casier judiciaire" in amap[79], "Modernisation")
    check("Art.3, 43 & 64 (V3.1): prescription action civile, appel CNID 10j & réexamen post-CEDH 1 an", "Code civil minimal" in amap[3] and "dix jours" in amap[43] and "commission nationale d'indemnisation des détentions" in amap[43] and "Cour de révision et de réexamen" in amap[64] and "délai d'un an" in amap[64], "Correctifs jurisprudence R2")
    check("Art.21 (V3.2): report initial avocat 12h confié au JLD indépendant sur circonstances impérieuses in concreto", "juge des libertés et de la détention, autorité judiciaire indépendante" in amap[21] and "circonstances exceptionnelles impérieuses" in amap[21] and "procureur" not in amap[21].lower(), "Dir. 2013/48/UE & CEDH Salduz")
    check("Art.13, 40, 41, 65 & 78 (V3.3): suspension médicale art. 3 CEDH, avis tuteur/curateur DP, appel mesures sûreté irresponsable & créancier sur bien saisi", "titre exécutoire" in amap[13] and "pénalement irresponsable" in amap[40] and "tuteur ou son curateur" in amap[41] and "titre exécutoire" in amap[65] and "suspension de peine pour raison médicale grave" in amap[78] and "article 3 de la Convention européenne" in amap[78], "Correctifs R4")
    return tests

def main() -> int:
    n_expected = 81
    assert [a["num"] for a in ARTICLES] == list(range(1, n_expected + 1))
    amap = {a["num"]: a["texte"] for a in ARTICLES}
    broken, typos, edges, words, natures, enriched = [], [], 0, 0, Counter(), []
    for a in ARTICLES:
        words += len(a["texte"].split()); natures[a["nature"]] += 1
        for r in extract_refs(re.sub(r"\(articles [^)]*\)", "", a["texte"]) if a["num"] == 79 else a["texte"]):  # 79 : articles de l'ancien code maintenus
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
    payload = {"title": "Code de procédure pénale minimal", "version": "V3.3", "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "before_after": {"old_articles": OLD_ARTICLES, "new_articles": len(ARTICLES), "articles_reduction_pct": round((1 - len(ARTICLES) / OLD_ARTICLES) * 100, 2), "old_words": OLD_WORDS, "new_words": words, "words_reduction_pct": round((1 - words / OLD_WORDS) * 100, 2)}, "compiler_checks": {"status": status, "internal_edges": edges, "broken_refs": broken, "typos": typos, "eu_requirements_ok": eu_ok, "eu_requirements_total": len(EXIGENCES), "eu_anchors_verified": eu_anchored, "eu_flexibilities_used": len(SOUPLESSES), "executable_tests_passed": len(tests), "nature_breakdown": dict(natures)}, "eu_matrix": eu_details, "flexibilities": SOUPLESSES, "residual_risks": RISQUES_RESIDUELS, "tests": tests, "articles": enriched}
    (OUT_DIR / "code_proc_pen_minimal.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Code de procédure pénale minimal (V3.3 — {len(ARTICLES)} articles)\n", f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %`).\n"]
    cur = None
    for a in ARTICLES:
        if a["livre"] != cur: cur = a["livre"]; md.append(f"## {cur}\n")
        md.append(f"### Article {a['num']} — {a['titre']}\n*{a['nature']} · {a['base']}*\n\n{a['texte']}\n")
    (OUT_DIR / "CODE_PROC_PEN_MINIMAL.md").write_text("\n".join(md), encoding="utf-8")
    print(f"PROC_PEN: {status} | {OLD_ARTICLES}->{len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']}%) | {OLD_WORDS}->{words} mots | UE {eu_ok}/{len(EXIGENCES)} | Tests {len(tests)}/9 | broken={broken}")
    for e in eu_details:
        if not e["ok"]: print(f"  ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    return 0 if status == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
