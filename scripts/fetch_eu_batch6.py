# -*- coding: utf-8 -*-
"""Télécharge depuis CELLAR (EUR-Lex) le socle UE impératif des 4 codes (CESEDA, CSI, Défense, Expropriation)."""
from __future__ import annotations

import pathlib
import sys
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent / "extracted" / "opendata"

BATCH = {
    "eu_ceseda": [
        ("32016R0399", "32016R0399_Code_Frontieres_Schengen.xhtml"),
        ("32008L0115", "32008L0115_Directive_Retour.xhtml"),
        ("32024R1348", "32024R1348_Procedure_Asile_Pacte2024.xhtml"),
        ("32021L1883", "32021L1883_Carte_Bleue_UE.xhtml"),
    ],
    "eu_csi": [
        ("32021L0555", "32021L0555_Armes.xhtml"),
        ("32016L0680", "32016L0680_Police_Justice_Donnees.xhtml"),
    ],
    "eu_defense": [
        ("32009L0081", "32009L0081_Marches_Defense.xhtml"),
        ("32009L0043", "32009L0043_Transferts_Defense.xhtml"),
    ],
    "eu_expropriation": [
        ("32011L0092", "32011L0092_Evaluation_Incidences_Projets.xhtml"),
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
