# -*- coding: utf-8 -*-
"""Télécharge depuis CELLAR (EUR-Lex) le socle UE impératif des 4 codes pénaux."""
from __future__ import annotations

import pathlib
import sys
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent / "extracted" / "opendata"

BATCH = {
    "eu_penal": [
        ("32017L0541", "32017L0541_Terrorisme.xhtml"),
        ("32011L0093", "32011L0093_Protection_Mineurs.xhtml"),
    ],
    "eu_proc_pen": [
        ("32013L0048", "32013L0048_Droit_Avocat.xhtml"),
        ("32012L0029", "32012L0029_Droits_Victimes.xhtml"),
        ("32012L0013", "32012L0013_Droit_Information.xhtml"),
    ],
    "eu_penitentiaire": [
        ("32008F0909", "32008F0909_Transfert_Detenus_UE.xhtml"),
    ],
    "eu_cjpm": [
        ("32016L0800", "32016L0800_Garanties_Enfants_Suspects.xhtml"),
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
