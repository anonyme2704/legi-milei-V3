# -*- coding: utf-8 -*-
"""Télécharge depuis CELLAR (EUR-Lex) le socle UE impératif du Code de l'action sociale et des familles."""
from __future__ import annotations

import pathlib
import sys
import urllib.request

OUT_DIR = pathlib.Path(__file__).resolve().parent.parent / "extracted" / "opendata" / "eu_casf"

ACTS = [
    ("32004L0038", "32004L0038_Libre_Circulation_2004_38.xhtml"),
    ("32003L0109", "32003L0109_Residents_Longue_Duree_2003_109.xhtml"),
    ("32019L0882", "32019L0882_Accessibilite_2019_882.xhtml"),
    ("32024L2841", "32024L2841_Carte_Handicap_2024_2841.xhtml"),
]


def fetch_one(celex: str, filename: str) -> None:
    dest = OUT_DIR / filename
    if dest.exists() and dest.stat().st_size > 10_000:
        print(f"[CACHE] {filename} ({dest.stat().st_size:,} o)")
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
    with urllib.request.urlopen(req, timeout=45) as r:
        data = r.read()
    if len(data) < 5_000:
        raise RuntimeError(f"{celex}: réponse trop petite ({len(data)} o)")
    dest.write_bytes(data)
    print(f"[OK]    {filename} ({len(data):,} o)")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for celex, fn in ACTS:
        fetch_one(celex, fn)
    return 0


if __name__ == "__main__":
    sys.exit(main())
