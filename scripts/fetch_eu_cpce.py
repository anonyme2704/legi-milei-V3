#!/usr/bin/env python3
"""
Télécharge les 4 directives UE structurantes du Code des postes et des communications électroniques (CPCE)
depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_cpce"
UA = "code-cpce-minimal/1.0"

EU_ACTS = [
    ("32018L1972", "CCEE_Telecoms_2018_1972", "Directive (UE) 2018/1972 : Code des communications électroniques européen (autorisation générale, spectre, accès, service universel, droits utilisateurs)"),
    ("32002L0058", "ePrivacy_2002_58", "Directive 2002/58/CE : vie privée et communications électroniques (confidentialité, trafic, localisation)"),
    ("31997L0067", "Services_Postaux_1997_67", "Directive 97/67/CE : règles communes pour le marché intérieur des services postaux"),
    ("32008L0006", "Ouverture_Postale_2008_6", "Directive 2008/6/CE : achèvement du marché intérieur des services postaux (fin des monopoles)"),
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
    print(f"\n[CPCE-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
