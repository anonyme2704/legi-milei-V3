#!/usr/bin/env python3
"""
Télécharge les 5 directives UE structurantes du Code unique des activités réglementées
(Artisanat, Tourisme, Sport & Cinéma) depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_activites"
UA = "code-activites-minimal/1.0"

EU_ACTS = [
    ("32006L0123", "Services_2006_123", "Directive 2006/123/CE : services dans le marché intérieur (liberté d'établissement, silence=accord, fin des tests économiques)"),
    ("32005L0036", "Qualifications_2005_36", "Directive 2005/36/CE : reconnaissance des qualifications professionnelles"),
    ("32018L0958", "Proportionnalite_2018_958", "Directive (UE) 2018/958 : contrôle de proportionnalité avant toute réglementation de profession"),
    ("32015L2302", "Voyages_Forfait_2015_2302", "Directive (UE) 2015/2302 : voyages à forfait et prestations de voyage liées (insolvabilité, information)"),
    ("32018L1808", "SMA_Audiovisuel_2018_1808", "Directive (UE) 2018/1808 (mod. 2010/13/UE) : services de médias audiovisuels (mineurs, 30 % œuvres UE)"),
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
    print(f"\n[ACTIVITES-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
