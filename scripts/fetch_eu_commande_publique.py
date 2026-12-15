#!/usr/bin/env python3
"""
Télécharge les 6 directives UE structurantes du Code de la commande publique depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_commande_publique"
UA = "code-commande-publique-minimal/1.0"

EU_ACTS = [
    ("32014L0024", "Marches_Publics_2014_24", "Directive 2014/24/UE : marchés publics classiques (seuils, procédures, sélection, attribution, exécution)"),
    ("32014L0025", "Secteurs_Speciaux_2014_25", "Directive 2014/25/UE : entités adjudicatrices (eau, énergie, transports, services postaux)"),
    ("32014L0023", "Concessions_2014_23", "Directive 2014/23/UE : attribution de contrats de concession"),
    ("32009L0081", "Defense_Securite_2009_81", "Directive 2009/81/CE : marchés de défense et de sécurité"),
    ("32007L0066", "Recours_2007_66", "Directive 2007/66/CE (mod. 89/665 et 92/13) : délai de standstill, référé précontractuel et privation d'effets"),
    ("32014L0055", "Facturation_Elec_2014_55", "Directive 2014/55/UE : facturation électronique dans le cadre des marchés publics (norme EN 16931)"),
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
    print(f"\n[COMMANDE-PUBLIQUE-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
