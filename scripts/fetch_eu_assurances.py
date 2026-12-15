#!/usr/bin/env python3
"""
Télécharge les 5 directives UE structurantes du Code des assurances depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_assurances"
UA = "code-assurances-minimal/1.0"

EU_ACTS = [
    ("32009L0138", "Solvabilite_II_2009_138", "Solvabilité II (accès, gouvernance, SCR/MCR, surveillance prudentielle)"),
    ("32016L0097", "Distribution_IDD_2016_97", "Distribution d'assurances IDD (immatriculation, information, conflits d'intérêts)"),
    ("32009L0103", "Assurance_Auto_2009_103", "Assurance responsabilité civile automobile (seule assurance obligatoire UE)"),
    ("32021L2118", "Revision_Auto_2021_2118", "Révision 2021 assurance automobile (insolvabilité, plafonds minimaux, relevé sinistres)"),
    ("32025L0001", "IRRD_Resolution_2025_1", "Redressement et résolution des entreprises d'assurance et de réassurance (IRRD)"),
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
    print(f"\n[ASSURANCES-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
