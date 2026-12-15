# -*- coding: utf-8 -*-
"""Compilateur du Code de la route minimal (V1.0 — 50 articles)."""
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

from code_route_minimal.exigences_ue import EXIGENCES, RISQUES_RESIDUELS, SOUPLESSES
from code_route_minimal.livres import ARTICLES

OUT_DIR = PROJECT_ROOT / "code_route_minimal"
EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_route"
OLD_ARTICLES, OLD_WORDS = 1141, 182760

_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_DUP_RE = re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)
_REF_RE = re.compile(r"\barticles?\s+(\d+(?:\s*(?:à|et|,|-)\s*\d+)*)", re.I)
_EXT_TAIL = re.compile(r"^(?:er|-\d+)?\s*(?:de\s+la\s+directive|du\s+règlement|de\s+la\s+Constitution|de\s+la\s+DDHC|du\s+code|de\s+la\s+loi|,\s*paragraphe)", re.I)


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

    check("Art.1 à 4: liberté circuler, 90 km/h & abrogation ZFE Crit'Air", "liberté de circuler" in amap[1].lower() and "90 km/h" in amap[3] and "Crit'Air" in amap[4], "Liberté automobile")
    check("Art.5 & 8: signalisation radars & inter-files moto", "banalisées privées" in amap[5] and "inter-files" in amap[8], "Prévention réelle")
    check("Art.13 & 14: Dir. 2006/126 & fin monopole auto-écoles / 20h", "2006/126/CE" in amap[13] and "vingt heures" in amap[14], "Permis libéré")
    check("Art.16 & 17: pas de visite médicale âge & zéro point sous 10 km/h", "quinze ans" in amap[16] and "10 km/h" in amap[17], "Proportionnalité")
    check("Art.20 & 21: permis numérique sans amende papier & conduite 16 ans", "plaque d'immatriculation" in amap[20] and "seize ans" in amap[21], "Modernisation")
    check("Art.23 & 24: Dir. 2014/45 M1 4 ans/2 ans & abrogation CT moto Art.2 §2", "2014/45/UE" in amap[23] and "catégorie L" in amap[24], "Socle UE CT")
    check("Art.27 & 29: rétrofit/collection & assurance RC UE", "rétrofit" in amap[27] and "responsabilité civile" in amap[29], "Liberté technique")
    check("Art.33 & 34: tolérance zéro alcool/stupéfiants/refus obtempérer/rodéos", "stupéfiants" in amap[33] and "rodéos" in amap[34], "Fermeté délits graves")
    check("Art.35: Dir. 2015/413 échange transfrontière", "2015/413" in amap[35] and "échange transfrontière" in amap[35], "Socle UE 2015/413")
    check("Art.36 à 38: contestation sans consignation & présomption innocence", "consignation" in amap[36] and "présumé auteur" in amap[38], "Art. 9 & 16 DDHC")
    check("Art.40 & 41: recettes amendes loi de finances & fin CNSR", "loi de finances" in amap[40] and "Conseil national de la sécurité routière" in amap[41], "Transparence")
    check("Art.44 & 49: continuité permis & abrogation 1 141 articles", "pleinement valables" in amap[44] and "1 141 articles" in amap[49], "Sécurité juridique")
    return tests


def main() -> int:
    n_expected = 50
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
        "title": "Code de la route minimal",
        "version": "V1.0",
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
    (OUT_DIR / "code_route_minimal.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Code de la route minimal (V1.0 — {len(ARTICLES)} articles)\n", f"- **Remplace** : {OLD_ARTICLES:,} articles ({OLD_WORDS:,} mots) → **{len(ARTICLES)} articles ({words:,} mots)** (`-{payload['before_after']['articles_reduction_pct']} %`).\n"]
    cur = None
    for a in ARTICLES:
        if a["livre"] != cur:
            cur = a["livre"]; md.append(f"## {cur}\n")
        md.append(f"### Article {a['num']} — {a['titre']}\n*{a['nature']} · {a['base']}*\n\n{a['texte']}\n")
    (OUT_DIR / "CODE_ROUTE_MINIMAL.md").write_text("\n".join(md), encoding="utf-8")
    print(f"ROUTE: {status} | {OLD_ARTICLES}->{len(ARTICLES)} (-{payload['before_after']['articles_reduction_pct']}%) | {OLD_WORDS}->{words} mots | UE {eu_ok}/{len(EXIGENCES)} | Tests {len(tests)}/12 | broken={broken}")
    for e in eu_details:
        if not e["ok"]:
            print(f"  ECHEC {e['id']} ancre={e['ancre_trouvee']} manquants={e['mots_manquants']}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
