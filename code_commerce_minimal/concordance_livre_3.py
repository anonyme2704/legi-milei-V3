"""
Table de concordance du livre III (sociétés). Les articles insérés (bis, ter…) sont comptés avec l'article de base.
La directive 2017/1132 est partagée avec le livre II (art. 13 à 43 : registre, publicité, succursales) ; le livre III
déclare les articles 1 à 12 et 44 à 168. La directive 2004/109 (franchissements de seuils, art. 66) relève pour le
reste du code monétaire et financier et n'est pas déclarée ici ; les règlements (SE, GEIE) ne figurent pas dans la table.
"""
from __future__ import annotations

_FIN = "dispositions finales (transposition, entrée en vigueur, destinataires)"

CONCORDANCE = {
    "32009L0102": {"id": "2009/102", "articles": range(1, 12), "sans_objet": {
        7: "faculté d'interdire la société unipersonnelle en présence d'un patrimoine affecté : non exercée",
        8: "communication des dispositions à la Commission", 9: "abrogation de la directive 89/667/CEE",
        10: "entrée en vigueur", 11: "destinataires"}},
    "32007L0036": {"id": "2007/36", "articles": range(1, 18), "sans_objet": {
        15: "transposition et notification des délais à la Commission (obligation de l'État)", 16: "entrée en vigueur", 17: "destinataires"}},
    "32022L2381": {"id": "2022/2381", "articles": range(1, 15), "sans_objet": {
        1: "objet de la directive, sans contenu normatif propre",
        9: "faculté de dispositions plus favorables : non exercée (art. 146 § 3)",
        11: "transposition et communication à la Commission, y compris des conditions de la suspension",
        13: "rapports de l'État et réexamen par la Commission"}},
    "32024L2810": {"id": "2024/2810", "articles": range(1, 10), "sans_objet": {
        6: "réexamen par la Commission ; statistiques transmises par l'État", 7: "transposition et communication des garanties retenues",
        8: "entrée en vigueur", 9: "destinataires"}},
    "32004L0025": {"id": "2004/25", "articles": range(1, 24), "sans_objet": {
        5: "offre obligatoire et prix équitable : code monétaire et financier (art. 67 § 1)",
        6: "information sur l'offre et document d'offre : code monétaire et financier",
        7: "période d'acceptation : code monétaire et financier",
        8: "publicité de l'offre : code monétaire et financier",
        13: "autres règles de déroulement de l'offre : règlement général de l'AMF",
        14: "information et consultation des représentants du personnel : code du travail",
        18: "comitologie", 19: "comité de contact", 20: "révision", 21: _FIN, 22: "entrée en vigueur", 23: "destinataires"}},
}

CONCORDANCE_PARTIELLE = {
    "32017L1132": {
        "id": "2017/1132",
        "articles": list(range(1, 13)) + list(range(44, 169)),
        "sans_objet": {
            55: "clause de non-préjudice sur la compétence et la procédure de modification des statuts",
            157: "scission sous le contrôle d'une autorité judiciaire : faculté non exercée",
            161: "protection des données : règlement (UE) 2016/679, d'application directe",
            162: "rapports et réexamen par la Commission", 163: "adaptation des annexes et actes délégués",
            164: "exercice de la délégation", 165: "comité", 166: "communication à la Commission",
            167: "abrogation", 168: "entrée en vigueur et destinataires",
        },
    },
}
