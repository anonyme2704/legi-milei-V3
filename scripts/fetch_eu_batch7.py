# -*- coding: utf-8 -*-
"""Télécharge depuis CELLAR (EUR-Lex) le socle UE impératif des 4 codes (CJA, COJ, CJF, Électoral)."""
from __future__ import annotations

import pathlib
import sys
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent / "extracted" / "opendata"

BATCH = {
    "eu_cja": [
        ("32007L0066", "32007L0066_Directive_Recours.xhtml"),
        ("32023R2844", "32023R2844_Numerisation_Justice.xhtml"),
    ],
    "eu_coj": [
        ("32023R2844", "32023R2844_Numerisation_Justice.xhtml"),
        ("32012R1215", "32012R1215_Bruxelles_I_bis.xhtml"),
    ],
    "eu_cjf": [
        ("32011L0085", "32011L0085_Cadres_Budgetaires.xhtml"),
    ],
    "eu_electoral": [
        ("31993L0109", "31993L0109_Vote_UE_Europeennes.xhtml"),
        ("31994L0080", "31994L0080_Vote_UE_Municipales.xhtml"),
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
