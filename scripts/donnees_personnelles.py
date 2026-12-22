"""Mots personnels à ne jamais publier, lus dans `.donnees_personnelles.txt` (un par ligne).

Ce fichier reste local (exclu par .gitignore). S'il manque, le contrôle est sans objet et un avertissement s'affiche.
"""
import pathlib
import sys

_F = pathlib.Path(__file__).resolve().parent.parent / ".donnees_personnelles.txt"
MOTS = tuple(m.strip().lower() for m in _F.read_text(encoding="utf-8").splitlines() if m.strip()) if _F.exists() else ()
if not MOTS:
    print("AVERTISSEMENT : .donnees_personnelles.txt absent, contrôle des données personnelles non effectué", file=sys.stderr)
