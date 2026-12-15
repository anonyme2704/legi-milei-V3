# -*- coding: utf-8 -*-
"""Télécharge depuis CELLAR (EUR-Lex) le socle UE impératif des 4 codes (CIBS, Mutualité, Voirie, Pensions)."""
from __future__ import annotations

import pathlib
import sys
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent / "extracted" / "opendata"

BATCH = {
    "eu_cibs": [
        ("32020L0262", "32020L0262_Regime_General_Accises.xhtml"),
        ("32003L0096", "32003L0096_Taxation_Energie.xhtml"),
    ],
    "eu_mutualite": [
        ("32009L0138", "32009L0138_Solvabilite_II.xhtml"),
    ],
    "eu_voirie": [
        ("32008L0096", "32008L0096_Securite_Infrastructures.xhtml"),
        ("31999L0062", "31999L0062_Eurovignette_Peages.xhtml"),
    ],
    "eu_pensions": [
        ("32004R0883", "32004R0883_Coordination_Secu_Pensions.xhtml"),
    ],
}


def fetch_one(out_dir: pathlib.Path, celex: str, filename: str) -> None:
    dest = out_dir / filename
    if dest.exists() and dest.stat().st_size > 10_000:
        print(f"[CACHE] {out_dir.name}/{filename} ({dest.stat().st_size:,} o)")
        return
    url = f"https://publications.europa.eu/resource/celex/{celex}"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/xhtml+xml, text/html",
            "Accept-Language": "fr",
            "User-Agent": "LegiMinimalCompiler/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    if len(data) < 5_000:
        raise RuntimeError(f"{celex}: réponse trop petite ({len(data)} o)")
    dest.write_bytes(data)
    print(f"[OK]    {out_dir.name}/{filename} ({len(data):,} o)")


def main() -> int:
    for folder, acts in BATCH.items():
        d = BASE / folder
        d.mkdir(parents=True, exist_ok=True)
        for celex, fn in acts:
            fetch_one(d, celex, fn)
    return 0


if __name__ == "__main__":
    sys.exit(main())
