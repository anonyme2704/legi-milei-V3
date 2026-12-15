#!/usr/bin/env python3
"""
Télécharge les 7 actes UE du socle Code de l'énergie depuis CELLAR (officiel, 0 €),
en réutilisant le cache local `eu_cellar/` si déjà présent.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_energie"
CACHE_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_cellar"
UA = "code-energie-minimal/1.0"

EU_ACTS = [
    ("32019L0944", "Electricite_2019_944", "Marché intérieur de l'électricité (concurrence, accès réseau, consommateurs)"),
    ("32024L1711", "Reforme_Elec_2024_1711", "Réforme du marché de l'électricité 2024 (PPA, partage d'énergie, protection crise)"),
    ("32024L1788", "Gaz_Hydrogene_2024_1788", "Marchés intérieurs du gaz renouvelable, du gaz naturel et de l'hydrogène"),
    ("32018L2001", "RED_II_2018_2001", "Promotion de l'énergie produite à partir de sources renouvelables (RED II)"),
    ("32023L2413", "RED_III_2023_2413", "Révision RED III (permis accélérés 3/12 mois, zones d'accélération)"),
    ("32023L1791", "Efficacite_Energ_2023_1791", "Efficacité énergétique EED refonte 2023 (audits >= 10 TJ, SME >= 85 TJ)"),
    ("32009L0071", "Surete_Nucleaire_2009_71", "Cadre communautaire pour la sûreté nucléaire (Euratom)"),
]


def fetch_celex(celex: str, out_path: Path) -> int:
    if out_path.exists() and out_path.stat().st_size > 1500:
        return out_path.stat().st_size
    cands = list(CACHE_DIR.glob(f"{celex}_*.xhtml"))
    if cands and cands[0].stat().st_size > 1500:
        out_path.write_bytes(cands[0].read_bytes())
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
    print(f"\n[ENERGIE-UE] {ok}/{len(manifest)} actes UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
