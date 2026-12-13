"""
Risques résiduels et décisions à arbitrer — Code de la consommation minimal V1.0.
Points qui ne relèvent pas d'une obligation du droit de l'Union, ou qui dépendent d'un choix de mise en œuvre.
"""
from __future__ import annotations

RISQUES: list[dict] = [
    {
        "id": "R-01",
        "source": "Choix national : surendettement (livre VII actuel, 302 articles)",
        "articles": [61],
        "risque": "Le droit de l'UE n'impose aucune procédure de surendettement des particuliers (seulement la renégociation et le conseil aux personnes endettées, repris à l'article 58). La classification V3 du projet avait pourtant jugé « indispensables » plusieurs sections du livre VII. L'article 61 conserve une seule procédure judiciaire d'effacement des dettes ; il pourrait être supprimé (liberté maximale des créanciers) ou au contraire étoffé (plans de remboursement).",
        "option": "Trois options : A) suppression totale ; B) article 61 tel quel (effacement judiciaire, cohérent avec la directive 2019/1023 pour les entrepreneurs) ; C) maintien d'un plan amiable devant le juge. Le texte retient B.",
    },
    {
        "id": "R-02",
        "source": "Directive (UE) 2023/2225, art. 31",
        "articles": [57],
        "risque": "Le taux d'usure est conservé, sous une forme simplifiée, parce que l'article 31 impose des mesures effectives contre les taux excessifs « telles que des plafonds ». Le supprimer sans mesure équivalente exposerait la France à un manquement.",
        "option": "Garder le plafond (choix retenu) ou le remplacer par une autre mesure effective (contrôle des prix par l'autorité), plus incertaine au regard de la directive.",
    },
    {
        "id": "R-03",
        "source": "Transposition par renvoi (art. 14, 30, 43, 48 à 51, 59)",
        "articles": [14, 30, 43, 48, 49, 50, 51, 59],
        "risque": "Les directives longues et d'harmonisation complète (annexe I des pratiques déloyales, crédit, crédit immobilier, temps partagé, communications électroniques, énergie) sont rendues applicables par renvoi « comme dispositions du présent code ». La CJUE exige une transposition claire et précise ; le renvoi est admis lorsque les dispositions sont inconditionnelles, mais la Commission pourrait contester les points où la directive laisse des choix aux États.",
        "option": "Joindre au code une annexe reproduisant les dispositions visées et un décret fixant les choix nationaux (même méthode que l'article 82 du Code du travail minimal).",
    },
    {
        "id": "R-04",
        "source": "Loi n° 94-665 du 4 août 1994 (loi Toubon) et art. 2 de la Constitution",
        "articles": [5],
        "risque": "Le code n'ajoute aucune exigence linguistique, mais la loi Toubon continue d'imposer le français dans la présentation des biens et services ; le code minimal ne peut l'abroger seul.",
        "option": "Laisser la loi Toubon hors du champ ou la réformer séparément.",
    },
    {
        "id": "R-05",
        "source": "Directive 2002/58/CE, art. 13 § 3, et loi récente sur le démarchage téléphonique",
        "articles": [18],
        "risque": "Le code retient le droit d'opposition (liste d'opposition) pour les appels de prospection par une personne, faculté ouverte par la directive. Une évolution du droit français vers le consentement préalable a été engagée (à vérifier dans le snapshot LEGI le plus récent) ; maintenir le droit d'opposition est un choix politique.",
        "option": "Droit d'opposition (texte) ou consentement préalable, tous deux conformes à la directive.",
    },
    {
        "id": "R-06",
        "source": "Suppression de la notion de « non-professionnel » et des listes de clauses abusives",
        "articles": [2, 33],
        "risque": "Les personnes morales non professionnelles (syndicats de copropriétaires, associations) et les petites entreprises perdent la protection contre les clauses abusives que le droit français leur étendait. Le droit commun (art. 1171 du code civil, contrats d'adhésion) continue de s'appliquer à elles.",
        "option": "Accepter (droit commun) ou rétablir une extension limitée aux micro-entreprises.",
    },
    {
        "id": "R-07",
        "source": "Calendrier de transposition",
        "articles": [27, 30, 45, 51],
        "risque": "Plusieurs directives viennent d'entrer en application (contrats financiers à distance et fonction de rétractation : 19 juin 2026 ; réparation : 31 juillet 2026 ; crédit à la consommation : 20 novembre 2026 ; transition verte : 27 septembre 2026). Il faut vérifier que l'ancien code les transpose déjà, faute de quoi le code minimal devient urgent sur ces points.",
        "option": "Vérifier l'état de transposition dans le snapshot LEGI le plus récent avant toute publication.",
    },
    {
        "id": "R-08",
        "source": "Abrogation globale (art. 77) et actes hors du code",
        "articles": [77],
        "risque": "Certaines transpositions consuméristes figurent ailleurs (voyages à forfait dans le code du tourisme, services de paiement et comptes dans le code monétaire et financier, responsabilité du fait des produits dans le code civil, accessibilité des produits et services). L'article 77 maintient en vigueur toute transposition non reprise, mais un croisement article par article avec les mesures nationales d'exécution reste nécessaire.",
        "option": "Croiser l'abrogation avec la liste des mesures françaises déclarées (scripts/fetch_nim_france.py).",
    },
    {
        "id": "R-09",
        "source": "Contrôle croisé avec la classification V3 du projet (142 sections « indispensables »)",
        "articles": [],
        "risque": "Sur les 142 sections jugées « indispensables » par la V3, 5 ne sont pas reprises, faute d'exigence européenne : la prescription biennale des actions des professionnels contre les consommateurs (L. 218-2), le plafonnement de la dette du prêt viager hypothécaire, la protection judiciaire des appellations d'origine (régie par le droit de l'UE sur les indications géographiques, d'application directe), les remises annulant l'effet du malus automobile et le fichier national des incidents de remboursement (FICP). Le surendettement est réduit à l'article 61 (risque R-01). Voir l'annexe F.",
        "option": "Confirmer leur suppression (liberté contractuelle, droit commun) ou en rétablir certains comme choix nationaux explicites.",
    },
    {
        "id": "R-10",
        "source": "Clauses de fermeture (art. 74 à 76) : primauté du droit de l'UE et Constitution",
        "articles": [34, 74, 75, 76],
        "risque": "Les clauses de fermeture empêchent le juge d'ajouter des devoirs ou des sanctions d'origine nationale, mais elles ne peuvent pas l'empêcher d'appliquer le droit de l'Union tel qu'interprété par la CJUE (primauté, interprétation conforme, effet utile) : c'est pourquoi elles réservent expressément les actes de l'Union. Côté constitutionnel, l'exclusion des devoirs prétoriens et des recours de droit commun (vices cachés) est une réduction de protection assumée ; elle respecte le principe de responsabilité pour faute (Cons. const. 82-144 DC), expressément réservé.",
        "option": "Garder la fermeture complète (texte) ou maintenir la garantie des vices cachés à côté de la garantie légale de conformité, comme le permet l'art. 3 § 7 de la directive 2019/771.",
    },
]
