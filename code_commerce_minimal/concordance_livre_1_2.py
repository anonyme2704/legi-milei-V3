"""
Table de concordance — Code de commerce minimal, livres I et II (art. 1 à 34).

CONCORDANCE : directives relevant entièrement des livres I et II.
CONCORDANCE_PARTIELLE : directive (UE) 2017/1132, partagée avec le livre III ; seuls les articles 13 à 43
(et les articles insérés bis, ter… comptés avec l'article de base) sont couverts ici. Le livre III couvre les autres.
Le règlement (UE) 2019/1150 et la directive 2006/123/CE (cités aux articles 4, 14, 30 et 34) ne figurent pas ici :
le premier est un règlement, la seconde est partagée avec d'autres codes.
"""
from __future__ import annotations

CONCORDANCE = {
    "31986L0653": {
        "id": "86/653",
        "articles": range(1, 24),
        "sans_objet": {
            21: "Clause de sauvegarde d'ordre public dispensant de divulguer des données : aucune mesure nationale requise",
            22: "Délais de transposition (1990, 1993, 1994) expirés et communication à la Commission",
            23: "Destinataires",
        },
    },
    "32011L0007": {
        "id": "2011/7",
        "articles": range(1, 16),
        "sans_objet": {
            8: "Transparence et sensibilisation : publication du taux et campagnes, mesures administratives de l'État ; codes de paiement rapide (§ 4) non promus",
            11: "Rapport de la Commission",
            13: "Abrogation de la directive 2000/35/CE",
            14: "Entrée en vigueur",
            15: "Destinataires",
        },
    },
    "32016L0943": {
        "id": "2016/943",
        "articles": range(1, 22),
        "sans_objet": {
            17: "Désignation de correspondants nationaux : mesure administrative de l'État",
            18: "Rapports de l'EUIPO et de la Commission",
            19: "Transposition",
            20: "Entrée en vigueur",
            21: "Destinataires",
        },
    },
    "32019L0633": {
        "id": "2019/633",
        "articles": range(1, 16),
        "sans_objet": {
            7: "Promotion de la médiation : faculté non exercée (article 146, paragraphe 3) ; la médiation conventionnelle reste ouverte (article 5)",
            11: "Comité",
            12: "Évaluation par la Commission",
            13: "Transposition",
            14: "Entrée en vigueur",
            15: "Destinataires",
        },
    },
}

CONCORDANCE_PARTIELLE = {
    "32017L1132": {
        "id": "2017/1132",
        "articles": range(13, 44),
        "sans_objet": {
            17: "Informations sur le droit national destinées au portail e-Justice : obligation d'information de l'État",
            23: "Développement et gestion de la plate-forme centrale européenne par la Commission",
            24: "Actes d'exécution de la Commission (y compris le § 2 ajouté par la directive 2025/25)",
            25: "Financement de la plate-forme par le budget de l'Union",
            43: "Comité de contact : article supprimé par la directive 2019/1151",
        },
    },
}
