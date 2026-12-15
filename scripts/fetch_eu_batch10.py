# -*- coding: utf-8 -*-
"""Télécharge depuis CELLAR (EUR-Lex) le socle UE impératif de la salve finale (Civil, CPC, Exécution, Clôture)."""
from __future__ import annotations
import pathlib, sys, urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent / "extracted" / "opendata"
BATCH = {
    "eu_civil": [
        ("32012R0650", "32012R0650_Successions_UE.xhtml"),
        ("32019R1111", "32019R1111_Bruxelles_II_ter.xhtml"),
        ("32008R0593", "32008R0593_Rome_I_Contrats.xhtml"),
    ],
    "eu_cpc": [
        ("32020R1784", "32020R1784_Signification_Actes.xhtml"),
        ("32007R0861", "32007R0861_Petits_Litiges.xhtml"),
    ],
    "eu_cpce_exec": [
        ("32014R0655", "32014R0655_OESC_Saisie_Comptes.xhtml"),
    ],
    "eu_cloture": [
        ("32018R1139", "32018R1139_Aviation_EASA.xhtml"),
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
