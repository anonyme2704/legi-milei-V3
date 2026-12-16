# -*- coding: utf-8 -*-
"""Compilateur du Code du patrimoine minimal (V2.1 — 52 articles)."""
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

from code_patrimoine_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_patrimoine_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_patrimoine_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_patrimoine"
OLD_ARTICLES, OLD_WORDS = 1634, 178752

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

    check("Art.1 à 3: propriété Art. 17 DDHC, avis simple ABF & fin rayon 500 m", "1789" in amap[1] and "avis simple" in amap[2] and "cinq cents mètres" in amap[3], "Déblocage ABF")
    check("Art.4 & 5: rénovation/solaire de plein droit & silence = accord 30j", "panneaux solaires" in amap[4] and "trente jours" in amap[5], "Fin blocages chantier")
    check("Art.8 & 10: fin monopole ACMH & fin SPR/PSMV bloquants", "monopole des architectes" in amap[8] and "PSMV" in amap[10], "Liberté restauration")
    check("Art.13 à 15: fin monopole INRAP, délais 45j/90j & fin taxe RAP", "INRAP" in amap[13] and "quarante-cinq jours" in amap[14] and "RAP" in amap[15], "Archéologie libérée")
    check("Art.22: Dir. 2014/60 restitution biens culturels", "2014/60/UE" in amap[22] and "diligence requise" in amap[22], "Socle UE 2014/60")
    check("Art.23 & 24: Règl. 116/2009 export & Règl. 2019/880 import", "116/2009" in amap[23] and "2019/880" in amap[24], "Socle UE export/import")
    check("Art.25 & 26: trésor national 12 mois max & certificat 15j", "douze mois" in amap[25] and "quinze jours" in amap[26], "Marché de l'art")
    check("Art.29 & 30: réserves 30 ans & open data domaine public gratuit", "trente ans" in amap[29] and "domaine public" in amap[30], "Musées dynamiques")
    check("Art.32 & 33: open data archives & dépôt légal numérique", "open data" in amap[32] and "cinq cents exemplaires" in amap[33], "Modernisation")
    check("Art.36 & 37: suppression CNPA/CRPA & fin tutelle DRAC", "CNPA" in amap[36] and "DRAC" in amap[37], "Débureaucratisation")
    check("Art.43 & 44: vote loi de finances & libre administration Art. 72", "loi de finances" in amap[43] and "collectivités territoriales" in amap[44], "Constitution")
    check("Art.45 & 49: droits acquis & abrogation 1 634 articles", "pleinement valables" in amap[45] and "1 634 articles" in amap[49], "Sécurité juridique")
    return tests


def main() -> int:
    n_expected = 52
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
        "title": "Code du patrimoine minimal",
        "version": "V2.1",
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
    (OUT_DIR / "code_patrimoine_minimal.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Code du patrimoine minimal (V2.1 — {len(ARTICLES)} articles)\n", f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %`).\n"]
    cur = None
    for a in ARTICLES:
        if a["livre"] != cur:
            cur = a["livre"]; md.append(f"## {cur}\n")
        md.append(f"### Article {a['num']} — {a['titre']}\n*{a['nature']} · {a['base']}*\n\n{a['texte']}\n")
    (OUT_DIR / "CODE_PATRIMOINE_MINIMAL.md").write_text("\n".join(md), encoding="utf-8")
    print(f"PATRIMOINE: {status} | {OLD_ARTICLES}->{len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']}%) | {OLD_WORDS}->{words} mots | UE {eu_ok}/{len(EXIGENCES)} | Tests {len(tests)}/12 | broken={broken}")
    for e in eu_details:
        if not e["ok"]:
            print(f"  ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
