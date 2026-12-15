#!/usr/bin/env python3
"""
Télécharge les 5 directives UE structurantes du Code des transports depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_transports"
UA = "code-transports-minimal/1.0"

EU_ACTS = [
    ("32012L0034", "Ferroviaire_Unique_2012_34", "Directive 2012/34/UE : espace ferroviaire unique européen (accès, redevances, régulateur)"),
    ("32016L2370", "Quatrieme_Paquet_2016_2370", "Directive (UE) 2016/2370 : ouverture du marché des services intérieurs de transport ferroviaire de voyageurs"),
    ("32016L0798", "Securite_Ferroviaire_2016_798", "Directive (UE) 2016/798 : sécurité ferroviaire (certificat de sécurité unique ERA)"),
    ("32009L0012", "Redevances_Aeroport_2009_12", "Directive 2009/12/CE : redevances aéroportuaires (transparence, non-discrimination)"),
    ("32009L0016", "Controle_Port_2009_16", "Directive 2009/16/CE : contrôle maritime par l'État du port"),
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
    print(f"\n[TRANSPORTS-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
