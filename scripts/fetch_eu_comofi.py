#!/usr/bin/env python3
"""
Télécharge les 6 actes UE structurants du Code monétaire et financier (COMOFI)
depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_comofi"
UA = "code-comofi-minimal/1.0"

EU_ACTS = [
    ("32013L0036", "CRD_Banque_2013_36", "Directive 2013/36/UE (CRD) : accès à l'activité bancaire et surveillance prudentielle"),
    ("32014L0065", "MiFID2_Marches_2014_65", "Directive 2014/65/UE (MiFID II) : marchés d'instruments financiers et services d'investissement"),
    ("32015L2366", "DSP2_Paiements_2015_2366", "Directive (UE) 2015/2366 (DSP2) : services de paiement et open banking"),
    ("32014L0049", "Garantie_Depots_2014_49", "Directive 2014/49/UE (DGSD) : garantie harmonisée des dépôts (100 000 €)"),
    ("32023R1114", "MiCA_Crypto_2023_1114", "Règlement (UE) 2023/1114 (MiCA) : marchés de crypto-actifs"),
    ("32024R1624", "AMLR_LCBFT_2024_1624", "Règlement (UE) 2024/1624 (AMLR) : lutte anti-blanchiment et plafond espèces UE 10 000 €"),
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
    print(f"\n[COMOFI-UE] {ok}/{len(manifest)} actes UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
