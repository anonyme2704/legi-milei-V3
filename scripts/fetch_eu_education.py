#!/usr/bin/env python3
"""
Télécharge les 3 actes UE structurants du Code de l'éducation
depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_education"
UA = "code-education-minimal/1.0"

EU_ACTS = [
    ("32021R0817", "Erasmus_Plus_2021_817", "Règlement (UE) 2021/817 (Erasmus+) : mobilité, reconnaissance automatique des crédits et diplômes"),
    ("32016L0801", "Etudiants_Chercheurs_2016_801", "Directive (UE) 2016/801 : entrée, séjour et mobilité des étudiants et chercheurs"),
    ("32005L0036", "Qualifications_2005_36", "Directive 2005/36/CE : niveaux d'enseignement supérieur et reconnaissance des titres de formation"),
]


def fetch_celex(celex: str, out_path: Path) -> int:
    if out_path.exists() and out_path.stat().st_size > 1500:
        return out_path.stat().st_size
    url = f"https://publications.europa.eu/resource/celex/{urllib.parse.quote(celex)}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept": "application/xhtml+xml, text/html;q=0.9",
            "Accept-Language": "fr",
        },
    )
    with urllib.request.urlopen(req, timeout=45) as r:
        body = r.read()
    out_path.write_bytes(body)
    return len(body)


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = []
    for cx, sh, desc in EU_ACTS:
        p = OUT_DIR / f"{cx}_{sh}.xhtml"
        try:
            sz = fetch_celex(cx, p)
            print(f"  [OK] {cx} {sh:30s} ({sz:,} o)")
            manifest.append({"celex": cx, "short": sh, "desc": desc, "file": p.name, "bytes": sz})
        except Exception as exc:
            print(f"  [ERR] {cx} {sh}: {exc}")
            manifest.append({"celex": cx, "short": sh, "desc": desc, "file": p.name, "bytes": 0, "error": str(exc)})
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    ok = sum(1 for m in manifest if m["bytes"] > 1500)
    print(f"\n[EDUCATION-UE] {ok}/{len(manifest)} actes UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
