# -*- coding: utf-8 -*-
"""Compilateur du Code des douanes minimal (V2.2 — 47 articles)."""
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

from code_douanes_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_douanes_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_douanes_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_douanes"
OLD_ARTICLES, OLD_WORDS = 1428, 126615

_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_DUP_RE = re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)
_REF_RE = re.compile(r"\barticles?\s+(\d+(?:\s*(?:à|et|,|-)\s*\d+)*)", re.I)
_EXT_TAIL = re.compile(r"^(?:er|-\d+)?\s*(?:de\s+la\s+directive|du\s+règlement|de\s+la\s+Constitution|de\s+la\s+DDHC|de\s+la\s+Déclaration|du\s+code|de\s+la\s+loi|,\s*paragraphe)", re.I)


def _norm(s: str) -> str:
    return _WS_RE.sub(" ", s.replace("’", "'").replace("\u00a0", " ")).strip()


def extract_refs(text: str) -> list[int]:
    out: list[int] = []
    for m in _REF_RE.finditer(text):
        if _EXT_TAIL.match(text[m.end() : m.end() + 45]):
            continue
        for part in re.split(r"\s*(?:,|et)\s*", m.group(1)):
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

    check("Art.1 à 4: CDU 952/2013 direct, libre circulation UE, 24h/24 & OEA", "952/2013" in amap[1] and "24 heures sur 24" in amap[3] and "opérateur économique agréé" in amap[4], "Socle UE CDU")
    check("Art.5 à 7: RTC/RCO, libre représentation & autoliquidation TVA", "RTC" in amap[5] and "agrément corporatiste" in amap[6] and "autoliquidée" in amap[7], "Fluidité PME")
    check("Art.9 & 10: droit d'être entendu 30j & remboursement avec intérêts", "trente jours" in amap[9] and "intérêts moratoires" in amap[10], "Garanties CDU")
    check("Art.12 & 38: fin taxes douanières annexes & unification fiscale DGFiP", "Code général des impôts" in amap[12] and "administration fiscale unique" in amap[38], "Art. 14 DDHC")
    check("Art.14 & 19: recentrage stupéfiants/armes & scanners/analyse risques", "stupéfiants" in amap[14] and "scanners" in amap[19], "Efficacité régalienne")
    check("Art.15: Règl. 2018/1672 argent liquide 10 000 € frontières externes", "2018/1672" in amap[15] and "10 000 euros" in amap[15], "Socle UE 2018/1672")
    check("Art.16: Règl. 608/2013 retenue anti-contrefaçon", "608/2013" in amap[16] and "contrefaçon" in amap[16], "Socle UE 608/2013")
    check("Art.25 à 27: encadrement visites CC 2022-1010 QPC, JLD & avocat 1re heure", "procureur de la République" in amap[25] and "juge des libertés" in amap[26] and "première heure" in amap[27], "Art. 66 Const.")
    check("Art.28 & 29: droit à l'erreur bonne foi & sanctions proportionnées Art.42 CDU", "bonne foi" in amap[28] and "proportionnées" in amap[29], "Art. 8 & 9 DDHC")
    check("Art.31 & 32: transaction libre avocat & recours tribunal judiciaire Art.44 CDU", "avocat" in amap[31] and "délai raisonnable" in amap[32], "Art. 16 DDHC")
    check("Art.35 & 36: mainlevée contre garantie & réparation blocage fautif", "mainlevée" in amap[35] and "préjudice direct et certain" in amap[36], "Art. 17 DDHC")
    check("Art.39, 44 & 47: continuité OEA, abrogation & dispositions transitoires", "pleinement valables" in amap[39] and "abrogées" in amap[44] and "article 47" in amap[44], "Sécurité juridique")
    return tests


def main() -> int:
    n_expected = 47
    assert [a["num"] for a in ARTICLES] == list(range(1, n_expected + 1))
    amap = {a["num"]: a["texte"] for a in ARTICLES}
    broken, typos, edges, words = [], [], 0, 0
    natures = Counter()
    enriched = []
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
        enriched.append({
            **a,
            "titre_section": a["livre"],
            "sources_ue": [a["base"]] if ("dir." in a["base"].lower() or "règl." in a["base"].lower()) else [],
            "surtranspositions_supprimees": a["base"] if ("suppression" in a["base"].lower() or "abrogation" in a["base"].lower() or "fin " in a["base"].lower()) else "",
        })
    eu_texts = {p.stem.split("_", 1)[0]: _norm(html.unescape(_TAG_RE.sub(" ", p.read_text(encoding="utf-8", errors="replace")))).lower() for p in EU_DIR.glob("3*.xhtml")}
    eu_ok = eu_anchored = 0
    eu_details = []
    for ex in EXIGENCES:
        txt_eu = eu_texts.get(ex["act"], "")
        anc_ok = bool(txt_eu and _norm(ex["ancre"]).lower() in txt_eu)
        code_blob = _norm(" ".join(amap[n] for n in ex["articles"])).lower()
        missing = [kw for kw in ex["mots_code"] if kw.lower() not in code_blob]
        ok = anc_ok and not missing
        eu_anchored += int(anc_ok)
        eu_ok += int(ok)
        eu_details.append({**ex, "ancre_trouvee": anc_ok, "mots_manquants": missing, "ok": ok})
    tests = run_tests(amap)
    status = "PASS" if (not broken and not typos and eu_ok == len(EXIGENCES) and len(tests) == 12) else "FAIL"
    payload = {
        "title": "Code des douanes minimal",
        "version": "V2.2",
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "before_after": {
            "old_articles": OLD_ARTICLES, "new_articles": len(ARTICLES),
            "articles_reduction_pct": round((1 - len(ARTICLES) / OLD_ARTICLES) * 100, 2),
            "old_words": OLD_WORDS, "new_words": words,
            "words_reduction_pct": round((1 - words / OLD_WORDS) * 100, 2),
        },
        "compiler_checks": {
            "status": status, "internal_edges": edges, "broken_refs": broken, "typos": typos,
            "eu_requirements_ok": eu_ok, "eu_requirements_total": len(EXIGENCES), "eu_anchors_verified": eu_anchored,
            "eu_flexibilities_used": len(SOUPLESSES), "executable_tests_passed": len(tests), "nature_breakdown": dict(natures),
        },
        "eu_matrix": eu_details, "flexibilities": SOUPLESSES, "residual_risks": RISQUES_RESIDUELS, "tests": tests, "articles": enriched,
    }
    (OUT_DIR / "code_douanes_minimal.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Code des douanes minimal (V2.2 — {len(ARTICLES)} articles)\n", f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %`).\n"]
    cur = None
    for a in ARTICLES:
        if a["livre"] != cur:
            cur = a["livre"]; md.append(f"## {cur}\n")
        md.append(f"### Article {a['num']} — {a['titre']}\n*{a['nature']} · {a['base']}*\n\n{a['texte']}\n")
    (OUT_DIR / "CODE_DOUANES_MINIMAL.md").write_text("\n".join(md), encoding="utf-8")
    print(f"DOUANES: {status} | {OLD_ARTICLES}->{len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']}%) | {OLD_WORDS}->{words} mots | UE {eu_ok}/{len(EXIGENCES)} | Tests {len(tests)}/12 | broken={broken}")
    for e in eu_details:
        if not e["ok"]:
            print(f"  ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
