#!/usr/bin/env python3
"""
Inventaire d'un code en vigueur (générique) à partir du cache LEGI local (db/legi_vigueur_cache.json) :
articles, mots, répartition législatif / réglementaire, contraintes IG2 (obligations, interdictions,
autorisations préalables), par livre. 100 % local, 0 €.

Usage : python scripts/extract_code_inventory.py code_consommation
Sortie : data/inventaire_<slug>.json
"""
from __future__ import annotations

from collections import defaultdict
import json
from pathlib import Path
import re
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CACHE = PROJECT_ROOT / "db" / "legi_vigueur_cache.json"

_MUST_RE = re.compile(r"\b(?:doit|doivent|est\s+tenu[es]?|sont\s+tenu[es]?|il\s+est\s+obligatoire|est\s+soumis[es]?\s+[àa])\b", re.I)
_MUST_NOT_RE = re.compile(r"\b(?:il\s+est\s+interdit|est\s+interdit[es]?|sont\s+interdit[es]?|ne\s+peut\s+pas|ne\s+peuvent\s+pas|nul\s+ne\s+peut)\b", re.I)
_PRIOR_AUTH_RE = re.compile(r"\b(?:autorisation\s+pr[eé]alable|homologation|agr[eé]ment\s+pr[eé]alable|d[eé]claration\s+pr[eé]alable|avis\s+conforme)\b", re.I)
_LIVRE_RE = re.compile(r"(Livre\s+(?:[IVXL]+|Ier|préliminaire)[^>]*)", re.I)
_ROMAN = {"I": 1, "IER": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10}


def _nature(num: str) -> str:
    n = (num or "").upper().lstrip("*")
    for p in ("LO", "L", "R", "D", "A"):
        if n.startswith(p):
            return "L" if p == "LO" else p
    return "AUTRE"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    slug = sys.argv[1] if len(sys.argv) > 1 else "code_consommation"
    arts = [a for a in json.loads(CACHE.read_text(encoding="utf-8")) if a.get("code_slug") == slug]
    tot = {"articles": 0, "words": 0, "must": 0, "must_not": 0, "prior_auth": 0}
    nature = defaultdict(int)
    livres: dict[str, dict] = defaultdict(lambda: {"articles": 0, "words": 0, "must": 0, "must_not": 0, "prior_auth": 0, "L": 0, "R": 0, "D": 0, "A": 0, "intitule": ""})
    for a in arts:
        txt = a.get("text") or ""
        w = len(txt.split())
        must, mustn, pa = len(_MUST_RE.findall(txt)), len(_MUST_NOT_RE.findall(txt)), len(_PRIOR_AUTH_RE.findall(txt))
        nat = _nature(a.get("num", ""))
        nature[nat] += 1
        m = _LIVRE_RE.search(a.get("section_path") or "")
        intitule = m.group(1).strip() if m else "Hors livre"
        key_m = re.match(r"Livre\s+([IVXL]+|Ier)", intitule, re.I)
        key = str(_ROMAN.get(key_m.group(1).upper(), key_m.group(1))) if key_m else "0"
        lv = livres[key]
        if not lv["intitule"] or len(intitule) < len(lv["intitule"]):
            lv["intitule"] = intitule
        for k, v in (("articles", 1), ("words", w), ("must", must), ("must_not", mustn), ("prior_auth", pa)):
            lv[k] += v
            tot[k] += v
        if nat in ("L", "R", "D", "A"):
            lv[nat] += 1
    out = {
        "code_slug": slug,
        "total_articles_vigueur": tot["articles"],
        "total_words": tot["words"],
        "total_ig2_restrictions": tot["must"] + tot["must_not"] + tot["prior_auth"],
        "ig2_detail": {k: tot[k] for k in ("must", "must_not", "prior_auth")},
        "nature": dict(nature),
        "livres": [dict(livre=k, **v) for k, v in sorted(livres.items(), key=lambda kv: int(kv[0]) if kv[0].isdigit() else 99)],
    }
    p = PROJECT_ROOT / "data" / f"inventaire_{slug}.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[INV] {slug} : {tot['articles']} articles, {tot['words']:,} mots, {out['total_ig2_restrictions']} contraintes IG2 -> {p.name}")
    for lv in out["livres"]:
        print(f"  Livre {lv['livre']:>2} | {lv['articles']:5d} art. | {lv['words']:7,d} mots | L {lv['L']:4d} R {lv['R']:4d} D {lv['D']:3d} A {lv['A']:3d} | "
              f"contraintes {lv['must'] + lv['must_not'] + lv['prior_auth']:4d} | {lv['intitule'][:70]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
