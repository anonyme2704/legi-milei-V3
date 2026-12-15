#!/usr/bin/env python3
"""
Télécharge les 5 actes UE structurants du Code de la sécurité sociale (coordination, santé transfrontalière,
fonds de pension IORP II, épargne retraite PEPP, égalité) depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_secu"
UA = "code-secu-minimal/1.0"

EU_ACTS = [
    ("32004R0883", "Coordination_Secu_2004_883", "Règlement (CE) n° 883/2004 : coordination des systèmes de sécurité sociale"),
    ("32011L0024", "Soins_Transfrontaliers_2011_24", "Directive 2011/24/UE : droits des patients en matière de soins de santé transfrontaliers"),
    ("32016L2341", "Fonds_Pension_IORP2_2016_2341", "Directive (UE) 2016/2341 (IORP II) : institutions de retraite professionnelle par capitalisation"),
    ("32019R1238", "Epargne_Retraite_PEPP_2019_1238", "Règlement (UE) 2019/1238 (PEPP) : produit paneuropéen d'épargne-retraite individuelle"),
    ("31979L0007", "Egalite_Secu_1979_7", "Directive 79/7/CEE : égalité de traitement hommes/femmes en sécurité sociale"),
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
    print(f"\n[SECU-UE] {ok}/{len(manifest)} actes UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
