#!/usr/bin/env python3
"""
Télécharge les 5 actes UE structurants du Code de la santé publique
depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_sante"
UA = "code-sante-minimal/1.0"

EU_ACTS = [
    ("32001L0083", "Medicaments_2001_83", "Directive 2001/83/CE : code communautaire des médicaments à usage humain (AMM, pharmacovigilance, vente en ligne)"),
    ("32017R0745", "Dispositifs_Med_MDR_2017_745", "Règlement (UE) 2017/745 (MDR) : dispositifs médicaux et marquage CE"),
    ("32014R0536", "Essais_Cliniques_2014_536", "Règlement (UE) n° 536/2014 : essais cliniques de médicaments à usage humain"),
    ("32005L0036", "Diplomes_Sante_2005_36", "Directive 2005/36/CE : reconnaissance automatique des diplômes médicaux, infirmiers et pharmaciens"),
    ("32022R2371", "Menaces_Sante_2022_2371", "Règlement (UE) 2022/2371 : menaces transfrontières graves pour la santé"),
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
    print(f"\n[SANTE-UE] {ok}/{len(manifest)} actes UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
