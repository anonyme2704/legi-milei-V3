"""
Code du travail minimal — amendements V3.2 (2026-12-13), appliqués après la V3.1.
Origine : seconde passe de la relecture indépendante (17/22 constats réglés, 5 partiellement, 1 nouveau grave).
Même format d'opérations que amendements_v3.py.
"""
from __future__ import annotations

AMENDEMENTS_V32: dict[int, dict] = {
    6: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture : les conditions de travail des enfants autorisés dans les activités culturelles ou sportives doivent être fixées par la loi (dir. 94/33 art. 5 § 2), pas seulement par chaque autorisation.",
        "remplacements": [("l'autorisation fixe la durée du travail et les repos.", "l'autorisation précise les conditions de travail dans les limites de l'article 48, paragraphe 2.")],
    },
    13: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture : l'employeur qui n'a pas respecté ses obligations de transparence salariale doit prouver l'absence de discrimination (dir. 2023/970 art. 18 § 2).",
        "texte_ajout": "4. Lorsque l'employeur n'a pas respecté les obligations de transparence de l'article 10, il lui incombe, dans un litige relatif à l'égalité de rémunération, de prouver l'absence de discrimination.",
    },
    36: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture : avant tout report du congé parental, l'employeur propose dans la mesure du possible une solution flexible (dir. 2019/1158 art. 5 § 7). Note reformulée (non-régression).",
        "remplacements": [("Après avoir consulté le salarié, l'employeur peut reporter le congé,", "Après avoir consulté le salarié et lui avoir proposé, dans la mesure du possible, une solution flexible, l'employeur peut reporter le congé,")],
        "surtranspositions_supprimees": "Choix national : congés familiaux limités aux droits garantis par la directive 2019/1158, avec ses facultés d'allègement (ancienneté d'un an, report motivé, condition d'activité pour l'indemnisation) ; les congés spéciaux nationaux relèvent du contrat ou de l'accord.",
    },
    40: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture : écarter l'article 43, paragraphe 1 (définition du travailleur de nuit) privait indirectement les cadres autonomes de l'évaluation de santé, à laquelle on ne peut déroger (dir. 2003/88 art. 9 et 17 § 1).",
        "remplacements": [("les articles 38, 41, 42, 43, paragraphes 1 et 2, et 44 ne s'appliquent pas", "les articles 38, 41, 42, 43, paragraphe 2, et 44 ne s'appliquent pas")],
    },
    43: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture : est travailleur de nuit celui qui est « susceptible d'accomplir » la part de travail de nuit, afin que l'évaluation de santé intervienne avant l'affectation (dir. 2003/88 art. 2 § 4 b et 9).",
        "remplacements": [("ou qui accomplit au moins deux cent soixante-dix heures de travail de nuit", "ou qui accomplit ou est susceptible d'accomplir au moins deux cent soixante-dix heures de travail de nuit")],
    },
    45: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "Note reformulée : l'allègement est un choix national, non une conséquence de la transposition (clauses de non-régression).",
        "surtranspositions_supprimees": "Choix national : le congé payé légal est limité aux quatre semaines garanties par le droit de l'Union ; la cinquième semaine relève du contrat ou de l'accord ; suppression des jours de fractionnement.",
    },
    48: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture (constat grave) : les enfants de quatorze ans en alternance n'avaient aucune limite de temps de travail, de nuit ni de repos (dir. 94/33 art. 8 § 1 a et § 3, 9 § 1 a et 10).",
        "remplacements": [(
            "2. Les enfants admis à effectuer des travaux légers en application de l'article 6 ne peuvent travailler plus de deux heures par jour d'école et douze heures par semaine en période scolaire, ni plus de sept heures par jour et trente-cinq heures par semaine hors période scolaire ; ils ne travaillent pas",
            "2. Les enfants admis à travailler en application de l'article 6, paragraphe 2, a), ne peuvent travailler plus de huit heures par jour et quarante heures par semaine lorsqu'ils suivent une formation en alternance, le temps de formation étant compté comme temps de travail ; pour des travaux légers, ils ne peuvent travailler plus de deux heures par jour d'école et douze heures par semaine en période scolaire, ni plus de sept heures par jour et trente-cinq heures par semaine hors période scolaire. Les mêmes limites s'appliquent aux enfants autorisés en application de l'article 6, paragraphe 2, b). Ces enfants ne travaillent pas",
        )],
    },
    59: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture : lorsque l'entité transférée perd son autonomie, les salariés transférés doivent continuer à être convenablement représentés (dir. 2001/23 art. 6 § 1, dernier alinéa).",
        "remplacements": [(
            "les représentants dont le mandat expire du fait du transfert conservent la protection prévue à l'article 88.",
            "lorsqu'elle ne la conserve pas, les salariés transférés qui étaient représentés continuent de l'être par leurs représentants jusqu'à l'élection ou la désignation de nouveaux représentants. Les représentants dont le mandat expire du fait du transfert conservent la protection prévue à l'article 88.",
        )],
    },
    84: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture : la catégorie des agents ayant « tout autre effet néfaste chronique » manquait (dir. 94/33 art. 7 § 2 b).",
        "remplacements": [("à des agents toxiques, cancérigènes, mutagènes ou reprotoxiques ou à des radiations,", "à des agents toxiques, cancérigènes, mutagènes ou reprotoxiques ou ayant tout autre effet néfaste chronique sur l'être humain, ou à des radiations,")],
    },
    90: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Seconde relecture : pour la société européenne, les membres désignés comprennent si possible un représentant de chaque société participante employant des salariés en France (dir. 2001/86 art. 3 § 2 b).",
        "remplacements": [(
            "les salariés des établissements dépourvus de représentants participent à cette élection.",
            "les salariés des établissements dépourvus de représentants participent à cette élection. Pour une société européenne, ces membres comprennent, dans la mesure du possible, au moins un représentant de chaque société participante qui emploie des salariés en France.",
        )],
    },
}
