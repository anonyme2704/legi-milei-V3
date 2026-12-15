#!/usr/bin/env python3
"""
Télécharge les 5 règlements UE structurants du Code rural et de la pêche maritime (CRPM)
depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_rural"
UA = "code-rural-minimal/1.0"

EU_ACTS = [
    ("32021R2115", "PAC_2021_2115", "Règlement (UE) 2021/2115 : plans stratégiques PAC, paiements directs, conditionnalité BCAE"),
    ("32009R1107", "Phyto_EFSA_2009_1107", "Règlement (CE) n° 1107/2009 : mise sur le marché des produits phytopharmaceutiques et reconnaissance mutuelle"),
    ("32002R0178", "Securite_Alim_2002_178", "Règlement (CE) n° 178/2002 : législation alimentaire générale, EFSA et traçabilité"),
    ("32016R0429", "Sante_Animale_2016_429", "Règlement (UE) 2016/429 : législation sur la santé animale"),
    ("32013R1380", "Peche_PCP_2013_1380", "Règlement (UE) n° 1380/2013 : politique commune de la pêche (PCP)"),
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
    print(f"\n[RURAL-UE] {ok}/{len(manifest)} règlements UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
