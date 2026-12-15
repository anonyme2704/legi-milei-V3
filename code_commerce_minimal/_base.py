"""
Code de commerce minimal — éléments communs aux livres (fabrique d'articles, intitulés).
Même format que code_conso_minimal/livres.py.
"""
from __future__ import annotations

L1 = "Livre I — Dispositions générales"
L2 = "Livre II — Activité commerciale et contrats entre entreprises"
L3 = "Livre III — Sociétés"
L4 = "Livre IV — Comptes, contrôle légal, durabilité et vigilance"
L5 = "Livre V — Concurrence"
L6 = "Livre VI — Difficultés des entreprises"
L7 = "Livre VII — Interprétation, articulation avec le droit commun et dispositions finales"

NATURES = ("ORDRE_PUBLIC_UE", "ORDRE_PUBLIC_CONSTITUTION", "ORDRE_PUBLIC_INTERNATIONAL", "ORDRE_PUBLIC_MINIMAL", "SUPPLETIF")


def A(num, livre, section, titre, nature, texte, ue=(), cj=(), old="", surt=""):
    assert nature in NATURES, nature
    return {"num": num, "livre": livre, "titre_section": section, "titre": titre, "nature": nature,
            "texte": texte, "sources_ue": list(ue), "sources_const_juris": list(cj), "replaces_old": old,
            "surtranspositions_supprimees": surt}
