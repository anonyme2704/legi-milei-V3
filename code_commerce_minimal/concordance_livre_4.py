"""
Table de concordance du livre IV du Code de commerce minimal (articles 75 à 106).

Chaque article de chaque directive est soit repris (dans le champ « ue » ou dans le texte d'un article du livre), soit déclaré
sans objet avec un motif. Les articles sont comptés dans leur état modifié : les articles insérés par les actes modificatifs
(bis, ter… ; 2014/56, 2021/2101, 2022/2464, 2025/794, 2026/470) sont comptés avec leur article de base. Les actes modificatifs
n'ont pas d'entrée propre. Le règlement (UE) n° 537/2014, d'application directe, n'y figure pas.
"""
from __future__ import annotations

FIN = "dispositions finales (transposition, entrée en vigueur, destinataires)"
COM = "pouvoirs de la Commission (actes délégués, comité, réexamen)"

CONCORDANCE = {
    "32013L0034": {"id": "2013/34", "articles": range(1, 56), "sans_objet": {
        35: "modification de l'article 28 de la directive 2006/43/CE, elle-même remplacée par la directive 2014/56/UE "
            "(contenu du rapport d'audit repris à l'article 98)",
        49: COM + " ; articles 49 et 49 bis modifiés par 2021/2101, 2022/2464 et 2026/470",
        50: COM,
        52: "abrogation des directives 78/660/CEE et 83/349/CEE",
        53: FIN + " (transposition au 20 juillet 2015, échue)",
        54: FIN,
        55: FIN,
    }},
    "32006L0043": {"id": "2006/43", "articles": range(1, 56), "sans_objet": {
        1: "objet (champ repris par les définitions, articles 86 et 94)",
        31: "rapport de la Commission sur la responsabilité des contrôleurs (échu) ; la responsabilité civile reste de droit commun",
        35: "supprimé par la directive 2014/56/UE (contenu repris à l'article 32, paragraphe 4 bis)",
        40: "supprimé par la directive 2014/56/UE (rapport de transparence : article 13 du règlement (UE) n° 537/2014)",
        41: "supprimé par la directive 2014/56/UE (comité d'audit : article 39, repris à l'article 99)",
        42: "supprimé par la directive 2014/56/UE (indépendance des contrôleurs d'EIP : règlement (UE) n° 537/2014)",
        43: "supprimé par la directive 2014/56/UE (assurance qualité des contrôleurs d'EIP : règlement (UE) n° 537/2014)",
        48: COM + " (articles 48 et 48 bis)",
        49: "supprimé par la directive 2014/56/UE (modification des directives 78/660/CEE et 83/349/CEE)",
        50: "abrogation de la directive 84/253/CEE",
        51: "disposition transitoire épuisée (agréments délivrés sous la directive 84/253/CEE ; maintien des agréments existants "
            "par la clause de sauvegarde de l'article 150)",
        53: FIN + " (transposition au 29 juin 2008, échue)",
        54: FIN,
        55: FIN,
    }},
    "32024L1760": {"id": "2024/1760", "articles": range(1, 40), "sans_objet": {
        18: "orientations de la Commission sur les clauses contractuelles types volontaires",
        19: "lignes directrices de la Commission",
        20: "mesures d'accompagnement : portail d'information de l'État et de la Commission (organisation administrative) ; "
            "faculté de soutien financier aux PME non exercée",
        21: "guichet unique d'assistance mis en place par la Commission",
        32: "modification de la directive (UE) 2019/1937 (lanceurs d'alerte : régime général, article 105)",
        33: "modification du règlement (UE) 2023/2859 (point d'accès unique européen)",
        34: COM + " (exercice de la délégation)",
        35: COM + " (comité)",
        36: COM + " (réexamen et rapports)",
        38: FIN,
        39: FIN,
    }},
}
