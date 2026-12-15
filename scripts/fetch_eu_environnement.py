#!/usr/bin/env python3
"""
Télécharge les 6 directives UE structurantes du Code de l'environnement depuis CELLAR (officiel, 0 €).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_environnement"
UA = "code-environnement-minimal/1.0"

EU_ACTS = [
    ("32010L0075", "IED_Industrie_2010_75", "Directive 2010/75/UE : émissions industrielles (IED, MTD, seuils UE)"),
    ("32014L0052", "EIE_Evaluation_2014_52", "Directive 2014/52/UE (mod. 2011/92/UE) : évaluation des incidences sur l'environnement (EIE)"),
    ("31992L0043", "Habitats_Natura2000_92_43", "Directive 92/43/CEE : habitats naturels, Natura 2000 et dérogations RIIPM"),
    ("32000L0060", "Eau_DCE_2000_60", "Directive 2000/60/CE : directive-cadre sur l'eau (DCE)"),
    ("32008L0098", "Dechets_2008_98", "Directive 2008/98/CE : directive-cadre déchets, sortie de statut et REP"),
    ("32004L0035", "Resp_Env_2004_35", "Directive 2004/35/CE : responsabilité environnementale (pollueur-payeur)"),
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
    print(f"\n[ENVIRONNEMENT-UE] {ok}/{len(manifest)} directives UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
