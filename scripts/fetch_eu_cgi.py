#!/usr/bin/env python3
"""
Télécharge les 5 directives UE structurantes du Code général des impôts (CGI)
depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_cgi"
UA = "code-cgi-minimal/1.0"

EU_ACTS = [
    ("32006L0112", "TVA_2006_112", "Directive 2006/112/CE : système commun de taxe sur la valeur ajoutée (TVA)"),
    ("32016L1164", "ATAD_2016_1164", "Directive (UE) 2016/1164 (ATAD) : lutte contre l'évasion fiscale (intérêts 30 % EBITDA, GAAR)"),
    ("32022L2523", "Pilier2_2022_2523", "Directive (UE) 2022/2523 : niveau minimal mondial d'imposition de 15 % (groupes >= 750 M€)"),
    ("32011L0096", "Mere_Filiale_2011_96", "Directive 2011/96/UE : régime fiscal commun applicable aux sociétés mères et filiales"),
    ("32011L0016", "DAC_Coop_2011_16", "Directive 2011/16/UE (DAC) : coopération administrative dans le domaine fiscal"),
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
    print(f"\n[CGI-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
