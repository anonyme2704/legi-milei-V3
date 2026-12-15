# -*- coding: utf-8 -*-
"""Télécharge depuis CELLAR (EUR-Lex) le socle UE impératif des 4 codes (Minier, Forestier, CG3P, CRPA)."""
from __future__ import annotations

import pathlib
import sys
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent / "extracted" / "opendata"

BATCH = {
    "eu_minier": [
        ("32024R1252", "32024R1252_CRMA_Matieres_Critiques.xhtml"),
        ("32006L0021", "32006L0021_Dechets_Extractifs.xhtml"),
    ],
    "eu_forestier": [
        ("32023R1115", "32023R1115_EUDR_Deforestation.xhtml"),
        ("32010R0995", "32010R0995_RBUE_Bois.xhtml"),
    ],
    "eu_cg3p": [
        ("32014L0023", "32014L0023_Concessions.xhtml"),
        ("32006L0123", "32006L0123_Services_Art12.xhtml"),
    ],
    "eu_crpa": [
        ("32019L1024", "32019L1024_Open_Data.xhtml"),
        ("32018R1724", "32018R1724_Portail_Numerique_Unique.xhtml"),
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
