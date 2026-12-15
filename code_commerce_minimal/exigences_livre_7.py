"""
Matrice UE du livre VII (dispositions finales). Les clauses de fermeture (art. 146 à 148) ne transposent pas d'obligation
de l'Union ; elles sont contrôlées par les tests exécutables du compilateur.
"""
from __future__ import annotations

EXIGENCES: list[tuple] = [
    ("FIN-01", "32017L1132", r"la nullit[ée] ne peut [êe]tre prononc[ée]e que", "Nullité des sociétés limitée aux cas prévus et régularisable (dir. 2017/1132, art. 11 et 12 ; fermeture art. 148)", [148], [r"n'est encourue que", r"régulariser"]),
]
SOUPLESSES: list[tuple] = []
