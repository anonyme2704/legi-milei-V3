"""
Risques résiduels du livre VII (interprétation, fermeture, dispositions finales).
"""
from __future__ import annotations

RISQUES: list[dict] = [
    {
        "id": "R7-01",
        "source": "Clauses de fermeture (art. 146 à 148)",
        "articles": [146, 147, 148],
        "risque": "Le juge reste tenu par l'interprétation conforme au droit de l'Union et par les principes constitutionnels. Il pourra donc continuer à combler une lacune dans le champ d'une directive. La fermeture ne joue que pour les contraintes d'origine purement nationale ou prétorienne. L'interdiction de créer des devoirs de conseil ou de mise en garde entre professionnels, et de contrôler l'équilibre des prix, rompt avec une jurisprudence ancienne. Elle laisse subsister le dol, la violence (y compris l'abus de dépendance de l'article 1143 du code civil) et la responsabilité pour faute.",
        "option": "Garder les trois articles (choix retenu), ou limiter la fermeture aux devoirs d'origine purement prétorienne (§ 1) en conservant l'extension de procédure pour confusion des patrimoines (§ 4).",
    },
    {
        "id": "R7-02",
        "source": "Statut des baux commerciaux (art. 33 et 150 § 4)",
        "articles": [33, 150],
        "risque": "La suppression du statut, qui comprend le droit au renouvellement et l'indemnité d'éviction, touche une valeur patrimoniale des commerçants : le « droit au bail », élément du fonds de commerce. La clause de sauvegarde maintient une dernière fois ce droit aux baux en cours. Une application plus brutale serait exposée au grief tiré de l'article 1er du protocole n° 1 à la Convention européenne des droits de l'homme et au principe du maintien des conventions légalement conclues.",
        "option": "A) clause de sauvegarde actuelle ; B) maintien du statut pour les seuls baux en cours et leurs renouvellements successifs (transition très longue) ; C) régime minimal de droit commun avec un préavis de sortie d'un an.",
    },
    {
        "id": "R7-03",
        "source": "Infractions pénales supprimées (art. 74, 143, 150 § 7)",
        "articles": [74, 150],
        "risque": "La suppression de l'abus de biens sociaux, de la banqueroute et des autres délits spéciaux s'applique immédiatement aux poursuites en cours, en vertu de la rétroactivité de la loi pénale plus douce. Le droit pénal commun (abus de confiance, escroquerie, organisation frauduleuse d'insolvabilité, faux) ne couvre pas tous les cas. Il ne couvre pas notamment l'usage des biens sociaux contraire à l'intérêt de la société sans détournement d'un bien remis à charge de le rendre. La prescription des faits occultés est aussi différente.",
        "option": "Supprimer les délits spéciaux (choix retenu) ; ou conserver le seul abus de biens sociaux dans le code pénal.",
    },
    {
        "id": "R7-04",
        "source": "Renvois statiques aux directives (art. 146 § 5)",
        "articles": [146],
        "risque": "Les renvois aux directives sont figés à la date de publication. Chaque modification d'une directive exigera donc une loi : c'est la contrepartie de la sécurité constitutionnelle (article 34 de la Constitution). Les renvois aux règlements sont dynamiques, ce qui est sans difficulté puisque ces règlements sont d'application directe.",
        "option": "Renvois statiques (choix retenu) ou dynamiques avec habilitation à légiférer par ordonnance.",
    },
    {
        "id": "R7-05",
        "source": "Organisation judiciaire et chambres consulaires (art. 5 et 150 § 1)",
        "articles": [5, 150],
        "risque": "Les règles d'organisation des juridictions commerciales, des greffes et des chambres de commerce et d'industrie sont transférées sans changement : le présent code n'allège pas ces structures. Leur réforme (par exemple la mise en concurrence des greffes ou la suppression de la taxe pour frais de chambre) relève d'autres textes.",
        "option": "Transfert à droit constant (choix retenu) ou réforme distincte.",
    },
]
