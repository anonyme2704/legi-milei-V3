# -*- coding: utf-8 -*-
"""Compilateur du Code des procédures civiles d'exécution minimal (V3.1 — 46 articles)."""
from __future__ import annotations

import html, json, pathlib, re, sys
from collections import Counter
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from code_proc_civ_exec_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_proc_civ_exec_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_proc_civ_exec_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_cpce_exec"
OLD_ARTICLES, OLD_WORDS = 755, 72520
_TAG_RE, _WS_RE, _DUP_RE = re.compile(r"<[^>]+>"), re.compile(r"\s+"), re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)
_REF_RE = re.compile(r"\barticles?\s+(\d+(?:\s*(?:à|et|,|-)\s*\d+)*)", re.I)
_EXT_TAIL = re.compile(r"^(?:er|-\d+)?\s*(?:de\s+la\s+directive|du\s+règlement|de\s+la\s+Constitution|de\s+la\s+Convention|de\s+la\s+DDHC|du\s+code|de\s+la\s+loi|,\s*paragraphe)", re.I)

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
    check("Art.4 & 5: concours force publique 15j & indemnisation automatique État", "quinze jours" in amap[4] and "indemnité" in amap[5], "Exécution effective")
    check("Art.10 & 24: accès infos comptes & OESC Règl. (UE) 655/2014", "655/2014" in amap[10] and "saisie conservatoire des comptes bancaires" in amap[24], "Socle UE 655/2014")
    check("Art.12 & 13: biens vitaux & solde bancaire insaisissable (dignité)", "insaisissables" in amap[12] and "minimum vital" in amap[13], "Dignité humaine")
    check("Art.15, 17 & 20: saisie bancaire numérique, salaires & crypto-actifs", "saisie-attribution" in amap[15] and "commissaire de justice" in amap[17] and "actifs numériques" in amap[20], "Saisies modernes")
    check("Art.29, 30 & 35: expulsion squat 48h, trêve ciblée indemnisée & JEX 30j", "quarante-huit heures" in amap[29] and "situation personnelle et familiale" in amap[29] and "indemnisant intégralement" in amap[30] and "trente jours" in amap[35], "Expulsions & JEX")
    check("Art.41 & 44: open data concours préfectoral & abrogation 755 articles", "données ouvertes" in amap[41] and "abrog" in amap[44].lower(), "Transparence & abrogation")
    check("Art.21, 26 & 35 (V3.0): assignation 2 mois/caducité/2020/1784, distribution 15j & contradictoire JEX", "deux mois" in amap[21] and "caducité du commandement" in amap[21] and "2020/1784" in amap[21] and "quinze jours" in amap[26] and "projet de distribution amiable" in amap[26] and "contradictoire" in amap[35] and "convocation et audition" in amap[35], "Correctifs jurisprudence R2")
    check("Art.1, 3, 9, 15, 21, 23 & 34 (V3.1): titre provisoire infirmé, sûreté 2 mois/prescription, mainlevée saisie-attribution, mise à prix & clauses abusives JEX", "aux risques du créancier" in amap[1] and "article 1er" in amap[3] and "interrompt la prescription" in amap[9] and "mainlevée de la saisie-attribution" in amap[15] and "mise à prix" in amap[21] and "publicité définitive dans un délai de deux mois" in amap[23] and "relève d'office le caractère abusif" in amap[34], "Correctifs jurisprudence R4")
    return tests

def main() -> int:
    n_expected = 46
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
    status = "PASS" if (not broken and not typos and eu_ok == len(EXIGENCES) and len(tests) == 8) else "FAIL"
    payload = {"title": "Code des procédures civiles d'exécution minimal", "version": "V3.1", "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "before_after": {"old_articles": OLD_ARTICLES, "new_articles": len(ARTICLES), "articles_reduction_pct": round((1 - len(ARTICLES) / OLD_ARTICLES) * 100, 2), "old_words": OLD_WORDS, "new_words": words, "words_reduction_pct": round((1 - words / OLD_WORDS) * 100, 2)}, "compiler_checks": {"status": status, "internal_edges": edges, "broken_refs": broken, "typos": typos, "eu_requirements_ok": eu_ok, "eu_requirements_total": len(EXIGENCES), "eu_anchors_verified": eu_anchored, "eu_flexibilities_used": len(SOUPLESSES), "executable_tests_passed": len(tests), "nature_breakdown": dict(natures)}, "eu_matrix": eu_details, "flexibilities": SOUPLESSES, "residual_risks": RISQUES_RESIDUELS, "tests": tests, "articles": enriched}
    (OUT_DIR / "code_proc_civ_exec_minimal.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Code des procédures civiles d'exécution minimal (V3.1 — {len(ARTICLES)} articles)\n", f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %`).\n"]
    cur = None
    for a in ARTICLES:
        if a["livre"] != cur: cur = a["livre"]; md.append(f"## {cur}\n")
        md.append(f"### Article {a['num']} — {a['titre']}\n*{a['nature']} · {a['base']}*\n\n{a['texte']}\n")
    (OUT_DIR / "CODE_PROC_CIV_EXEC_MINIMAL.md").write_text("\n".join(md), encoding="utf-8")
    print(f"CPCE_EXEC: {status} | {OLD_ARTICLES}->{len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']}%) | {OLD_WORDS}->{words} mots | UE {eu_ok}/{len(EXIGENCES)} | Tests {len(tests)}/8 | broken={broken}")
    for e in eu_details:
        if not e["ok"]: print(f"  ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    return 0 if status == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
