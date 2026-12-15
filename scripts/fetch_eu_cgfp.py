#!/usr/bin/env python3
"""
Télécharge les 5 directives UE structurantes applicables au Code général de la fonction publique (CGFP)
depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_cgfp"
UA = "code-cgfp-minimal/1.0"

EU_ACTS = [
    ("32003L0088", "Temps_Travail_2003_88", "Directive 2003/88/CE : aménagement du temps de travail (48h max, 4 semaines de congés)"),
    ("31999L0070", "CDD_1999_70", "Directive 1999/70/CE : travail à durée déterminée (prévention des abus dans le secteur public)"),
    ("32019L1152", "Transparence_2019_1152", "Directive (UE) 2019/1152 : conditions de travail transparentes et prévisibles"),
    ("32000L0078", "Egalite_Emploi_2000_78", "Directive 2000/78/CE : égalité de traitement en matière d'emploi et de travail"),
    ("32019L1937", "Lanceurs_Alerte_2019_1937", "Directive (UE) 2019/1937 : protection des lanceurs d'alerte dans les administrations"),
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
            print(f"  [OK] {cx} {sh:28s} ({sz:,} o)")
            manifest.append({"celex": cx, "short": sh, "desc": desc, "file": p.name, "bytes": sz})
        except Exception as exc:
            print(f"  [ERR] {cx} {sh}: {exc}")
            manifest.append({"celex": cx, "short": sh, "desc": desc, "file": p.name, "bytes": 0, "error": str(exc)})
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    ok = sum(1 for m in manifest if m["bytes"] > 1500)
    print(f"\n[CGFP-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
