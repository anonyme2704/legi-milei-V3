# -*- coding: utf-8 -*-
"""Télécharge depuis CELLAR (EUR-Lex) le socle UE impératif des 4 codes (Patrimoine, Route, Recherche, Douanes)."""
from __future__ import annotations

import pathlib
import sys
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent / "extracted" / "opendata"

BATCH = {
    "eu_patrimoine": [
        ("32014L0060", "32014L0060_Restitution_Biens_Culturels.xhtml"),
        ("32009R0116", "32009R0116_Exportation_Biens_Culturels.xhtml"),
        ("32019R0880", "32019R0880_Importation_Biens_Culturels.xhtml"),
    ],
    "eu_route": [
        ("32006L0126", "32006L0126_Permis_Conduire.xhtml"),
        ("32014L0045", "32014L0045_Controle_Technique.xhtml"),
        ("32015L0413", "32015L0413_Infractions_Transfrontieres.xhtml"),
    ],
    "eu_recherche": [
        ("32021R0695", "32021R0695_Horizon_Europe.xhtml"),
        ("32010L0063", "32010L0063_Protection_Animaux_Science.xhtml"),
        ("32022R0868", "32022R0868_Data_Governance_Act.xhtml"),
    ],
    "eu_douanes": [
        ("32013R0952", "32013R0952_CDU_Douanes.xhtml"),
        ("32018R1672", "32018R1672_Argent_Liquide_10000.xhtml"),
        ("32013R0608", "32013R0608_Douanes_Contrefacon_PI.xhtml"),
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
