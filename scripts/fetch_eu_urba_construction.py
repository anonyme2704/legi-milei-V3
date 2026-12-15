#!/usr/bin/env python3
"""
Télécharge les 9 actes UE du socle Urbanisme & Construction depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_urba_construction"
UA = "code-urba-construction-minimal/1.0"

EU_ACTS = [
    ("32024L1275", "EPBD_2024_1275", "Performance énergétique des bâtiments (refonte 2024 : ZEB, DPE, rénovation)"),
    ("32011L0092", "EIA_2011_92", "Évaluation des incidences de certains projets publics et privés sur l'environnement"),
    ("32001L0042", "SEA_2001_42", "Évaluation des incidences de certains plans et programmes (PLU/SCoT)"),
    ("32014L0033", "Ascenseurs_2014_33", "Sécurité et mise sur le marché des ascenseurs"),
    ("32002L0049", "Bruit_2002_49", "Évaluation et gestion du bruit dans l'environnement (cartes de bruit)"),
    ("32007L0002", "INSPIRE_2007_2", "Infrastructure d'information géographique (données parcellaires/urbanisme)"),
    ("32009L0147", "Oiseaux_2009_147", "Conservation des oiseaux sauvages (zones Natura 2000)"),
    ("31992L0043", "Habitats_92_43", "Conservation des habitats naturels (évaluation incidences Natura 2000)"),
    ("32024R3110", "Produits_Construction_2024_3110", "Règlement Produits de construction (application directe, marquage CE)"),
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
            print(f"  [OK] {cx} {sh:32s} ({sz:,} o)")
            manifest.append({"celex": cx, "short": sh, "desc": desc, "file": p.name, "bytes": sz})
        except Exception as exc:
            print(f"  [ERR] {cx} {sh}: {exc}")
            manifest.append({"celex": cx, "short": sh, "desc": desc, "file": p.name, "bytes": 0, "error": str(exc)})
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    ok = sum(1 for m in manifest if m["bytes"] > 1500)
    print(f"\n[URBA-UE] {ok}/{len(manifest)} actes UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
