#!/usr/bin/env python3
"""
Télécharge les 6 directives UE structurantes du Code de la propriété intellectuelle (CPI)
depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_pi"
UA = "code-pi-minimal/1.0"

EU_ACTS = [
    ("32001L0029", "InfoSoc_2001_29", "Directive 2001/29/CE : droit d'auteur et droits voisins (reproduction, communication, exceptions, triple test)"),
    ("32019L0790", "DSM_2019_790", "Directive (UE) 2019/790 : droit d'auteur marché unique numérique (TDM/IA, presse, plateformes)"),
    ("32009L0024", "Logiciels_2009_24", "Directive 2009/24/CE : protection juridique des programmes d'ordinateur (décompilation, employeur)"),
    ("32015L2436", "Marques_2015_2436", "Directive (UE) 2015/2436 : rapprochement des législations sur les marques"),
    ("32024L2823", "Dessins_Modeles_2024_2823", "Directive (UE) 2024/2823 : protection des dessins ou modèles (clause de réparation pièces auto)"),
    ("32004L0048", "Respect_PI_2004_48", "Directive 2004/48/CE : respect des droits de propriété intellectuelle (contrefaçon, saisie, dommages)"),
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
    print(f"\n[PI-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
