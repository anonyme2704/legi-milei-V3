"""
Risques résiduels du livre III (sociétés, art. 35 à 74).
"""
from __future__ import annotations

RISQUES: list[dict] = [
    {
        "id": "R3-01",
        "source": "SCA hors du régime du capital (art. 48 et 56 § 5)",
        "articles": [48, 56],
        "risque": "Pour la France, l'annexe I de la directive 2017/1132 ne vise que la société anonyme. La SCA échappe donc, par choix national, au capital minimum, à l'expertise des apports, aux règles de distribution et de réduction du capital, alors qu'elle peut faire admettre ses actions sur un marché réglementé. Les actionnaires et créanciers d'une SCA cotée ne sont alors protégés que par le droit des marchés et la responsabilité indéfinie des commandités.",
        "option": "Laisser la SCA hors du régime (choix retenu, conforme à l'annexe I) ; ou lui appliquer les articles 48 à 55 lorsque ses actions sont admises sur un marché réglementé.",
    },
    {
        "id": "R3-02",
        "source": "Nullité des sociétés (art. 39) et clause générale de l'art. 148 § 2",
        "articles": [39],
        "risque": "L'article 148 § 2 (livre VII) admet la nullité pour fraude, vice du consentement ou incapacité. Pour les sociétés, l'article 11 de la directive 2017/1132 interdit toute cause de nullité hors de sa liste fermée (CJCE Marleasing). L'article 39 déroge donc expressément à l'article 148 et ne retient que deux causes. Si l'article 148 n'est pas ajusté, un juge pourrait lire les deux textes comme cumulatifs.",
        "option": "Ajouter à l'article 148 § 2 la réserve « sous réserve de l'article 39 » (coordination avec le livre VII) ; ou conserver la seule dérogation expresse de l'article 39.",
    },
    {
        "id": "R3-03",
        "source": "Suppression des infractions pénales du droit des sociétés (art. 74 § 5)",
        "articles": [74],
        "risque": "La suppression de l'abus de biens sociaux, de la présentation de comptes infidèles et des autres délits spéciaux (L. 241-1 à L. 249-1) laisse sans répression pénale certains usages des biens sociaux contraires à l'intérêt social. Ce sont ceux qui ne constituent ni un abus de confiance ni une escroquerie. La rétroactivité in mitius éteint en outre les poursuites en cours (art. 150 § 7). Le risque est analysé au risque R7-03 du livre VII. Le droit de l'Union n'impose aucune sanction pénale (l'article 2 de la directive 2019/2121 la permet seulement ; aucune n'est exigée par les directives 2007/36 et 2004/109).",
        "option": "Voir R7-03 : supprimer (choix retenu) ou conserver le seul abus de biens sociaux dans le code pénal.",
    },
    {
        "id": "R3-04",
        "source": "Majorités : fusions internes et opérations transfrontalières (art. 44 § 7 et 45 § 7)",
        "articles": [44, 45, 56],
        "risque": "Les fusions internes de SA sont approuvées à la majorité simple lorsque la moitié du capital est représentée (faculté des articles 83 et 93 de la directive). L'article 86 nonies § 3 interdit toutefois que la majorité des transformations et des scissions transfrontalières (deux tiers au moins) excède celle des fusions transfrontalières. Celles-ci sont donc soumises par dérogation à la même majorité des deux tiers, et les statuts ne peuvent relever ce seuil que de façon uniforme et dans la limite de quatre-vingt-dix pour cent. Une fusion transfrontalière exige ainsi une majorité plus forte qu'une fusion interne.",
        "option": "Maintenir la dérogation (choix retenu) ; ou renoncer à la majorité simple pour les fusions internes afin d'unifier les règles.",
    },
    {
        "id": "R3-05",
        "source": "Rachat d'actions propres (art. 52 § 2) — plan : « plafond 10 % (si option) »",
        "articles": [52],
        "risque": "Le plan mentionne un plafond de dix pour cent « si option ». L'article 60 § 1, deuxième alinéa, de la directive 2017/1132 permet aux États d'imposer un plafond qui ne peut être inférieur à dix pour cent : c'est une faculté de durcissement, et dix pour cent en est le niveau le plus strict. Conformément à la consigne de conditions les plus légères, l'option n'est pas exercée (aucun plafond, autorisation de cinq ans au plus). Le seuil de dix pour cent subsiste seulement pour la cession des actions acquises par dérogation (article 61 § 2).",
        "option": "Aucun plafond (choix retenu) ; ou plafond de dix pour cent si le plan doit être lu comme imposant l'option.",
    },
    {
        "id": "R3-06",
        "source": "Représentation équilibrée : suspension (art. 65 § 2 et 3 ; dir. 2022/2381, art. 12)",
        "articles": [65],
        "risque": "La suspension repose sur une condition de fait : au moins trente pour cent de femmes ou d'hommes parmi les non-exécutifs, ou vingt-cinq pour cent de l'ensemble des administrateurs, dans les sociétés cotées. Elle doit rester remplie (art. 12 § 3) et être notifiée à la Commission (art. 11 § 2). L'AMF vérifie la condition chaque année ; si elle cesse, l'objectif de trente-trois pour cent et les règles de sélection s'appliquent au plus tard six mois après. La suppression du quota national de quarante pour cent peut faire tomber la condition. Une amende administrative de cent mille euros au plus sanctionne les obligations de sélection et d'information : son caractère dissuasif pour les grandes sociétés reste à apprécier.",
        "option": "Suspension avec objectif de repli à trente-trois pour cent (choix retenu) ; ou maintien transitoire du quota de quarante pour cent pour les seules sociétés cotées, afin de sécuriser la condition.",
    },
    {
        "id": "R3-07",
        "source": "Experts « désignés ou agréés par une autorité » (art. 44 § 5, 45 § 5, 49 § 1)",
        "articles": [44, 45, 49],
        "risque": "L'agrément est assuré par l'inscription préalable sur une liste : registre public des contrôleurs légaux (art. 95) ou listes des cours d'appel. La société choisit ensuite l'expert sur cette liste, sans désignation judiciaire au cas par cas. L'expert commun à plusieurs sociétés est désigné par le président du tribunal sur demande conjointe, comme l'exige l'article 96 § 1 de la directive. La lecture « inscription sur une liste = agrément » reste à confirmer.",
        "option": "Choix sur liste (choix retenu) ; ou désignation judiciaire de chaque expert.",
    },
    {
        "id": "R3-08",
        "source": "Certificat préalable et contrôle des abus par le teneur du registre (art. 46)",
        "articles": [46],
        "risque": "Le plan confie le certificat préalable au teneur du registre (l'INPI), autorité administrative. Celui-ci doit apprécier au cas par cas si l'opération est abusive, frauduleuse ou criminelle, en trois mois et sans prorogation. Cela suppose un accès effectif aux administrations fiscales et sociales et des moyens d'instruction nouveaux. Un refus fondé sur l'abus touche au droit d'établissement (arrêt Polbud) et doit être solidement motivé.",
        "option": "Teneur du registre avec recours devant le tribunal, sans prorogation ni expert (choix retenu : les facultés de l'article 86 quaterdecies § 10 et 12 sont des facultés de l'autorité, non des exigences) ; ou ouverture de la prorogation de trois mois et du recours à un expert en cas de doutes sérieux.",
    },
    {
        "id": "R3-09",
        "source": "Délai unique d'inscription de points à l'ordre du jour (art. 60 § 5)",
        "articles": [60],
        "risque": "Faute d'avis préalable au BALO, les demandes d'inscription sont reçues au plus tard le dixième jour précédant l'assemblée annuelle, convoquée vingt et un jours à l'avance. Ce délai unique est fixé, comme l'exige l'article 6 § 3 de la directive 2007/36, par rapport à la date de l'assemblée. Il laisse le temps de publier l'ordre du jour révisé avant la date d'enregistrement, mais réduit la fenêtre des actionnaires à onze jours. Il doit être notifié à la Commission (article 15).",
        "option": "Dixième jour précédant l'assemblée (choix retenu) ; ou avis de réunion facultatif ouvrant un délai de vingt-cinq jours.",
    },
    {
        "id": "R3-10",
        "source": "Investisseurs institutionnels, gestionnaires d'actifs, conseillers en vote (art. 62)",
        "articles": [62],
        "risque": "Ces obligations figurent aujourd'hui dans le code monétaire et financier et dans le code des assurances. Le plan les place dans le présent code ; sans abrogation coordonnée, les deux régimes coexisteront.",
        "option": "Abroger les dispositions correspondantes des autres codes dans la loi de codification ; ou réduire l'article 62 à un renvoi.",
    },
    {
        "id": "R3-11",
        "source": "Franchissements de seuils (art. 66 ; dir. 2004/109 modifiée par 2013/50)",
        "articles": [66],
        "risque": "Le texte consolidé de la directive 2013/50 ne figure pas dans le corpus. Elle régit les instruments à effet économique similaire (art. 13 et 13 bis), les limites aux exigences plus strictes (art. 3 § 1 bis) et le régime des sanctions (art. 28 à 28 quater : amendes minimales, suspension des droits de vote). L'article 66 reprend la substance de ces règles, mais le calcul, l'agrégation et les montants d'amende relèvent du code monétaire et financier. Ils doivent y être vérifiés.",
        "option": "Vérifier l'article 66 sur le texte consolidé de la directive 2004/109 avant adoption.",
    },
    {
        "id": "R3-12",
        "source": "Bulletin officiel du GEIE (art. 72 § 3 ; règl. 2137/85, art. 8 et 39)",
        "articles": [72],
        "risque": "Le règlement exige une publication dans un « bulletin officiel approprié ». Le livre II supprime le BODACC. L'article 72 maintient donc, pour les seuls GEIE, un bulletin officiel électronique tenu par le teneur du registre. Si la seule mise en ligne au registre n'est pas admise comme bulletin officiel, ce bulletin doit avoir une existence juridique distincte.",
        "option": "Bulletin électronique du teneur du registre (choix retenu), à coordonner avec l'article 9.",
    },
    {
        "id": "R3-13",
        "source": "Distributions des sociétés fermées (art. 42) et transmission universelle de patrimoine (art. 43 § 3)",
        "articles": [42, 43],
        "risque": "Hors de la SA, aucune règle d'actif net ne limite les distributions : la protection des créanciers repose sur la fraude et sur le livre VI. Une distribution excessive peu avant la cessation des paiements n'est atteinte que par les actions révocatoires et la responsabilité des dirigeants.",
        "option": "Liberté sous réserve de la fraude (choix retenu, conforme au plan) ; ou test de solvabilité simple pour la SARL et la SAS.",
    },
    {
        "id": "R3-14",
        "source": "Votes multiples et droit de vote double (art. 55 § 3 et 58)",
        "articles": [55, 58],
        "risque": "Le plafond de vingt-cinq voix ne vise que les sociétés négociées sur un système multilatéral (champ de la directive 2024/2810). Les sociétés cotées sur un marché réglementé fixent librement le nombre de voix par action, sous réserve de la neutralisation statutaire (art. 67). Le droit de vote double automatique (loi Florange) est supprimé. Ces choix relèvent de la seule politique nationale et peuvent heurter des attentes d'investisseurs. Le délai de transposition de la directive 2024/2810 est expiré (5 décembre 2026).",
        "option": "Liberté hors du champ de la directive (choix retenu) ; ou extension du plafond de vingt-cinq voix aux sociétés cotées sur un marché réglementé.",
    },
    {
        "id": "R3-15",
        "source": "Responsabilité des dirigeants (art. 74 § 1 et 4)",
        "articles": [74],
        "risque": "L'article codifie l'exigence d'une faute séparable des fonctions pour engager la responsabilité personnelle des dirigeants envers les tiers. Il unifie aussi la prescription à trois ans à compter du fait ou de sa révélation, sans le délai de dix ans propre aux faits qualifiés de crimes. Une définition jurisprudentielle devient ainsi légale. L'article ne prévoit pas de règle de jugement d'affaires (business judgment rule).",
        "option": "Rédaction retenue ; ou ajout d'une règle de jugement d'affaires excluant la faute pour une décision de bonne foi, informée et désintéressée.",
    },
    {
        "id": "R3-16",
        "source": "Coordination avec les livres I, II et VI (art. 35, 40, 73)",
        "articles": [35, 40, 73],
        "risque": "Coordination entre livres. 1) L'article 2 § 3 (livre I) ne range pas la SE parmi les sociétés de capitaux, alors que l'article 35 l'y inclut, comme le fait l'article 10 du règlement 2157/2001. 2) L'article 40 confie au teneur du registre la conservation des interdictions de gérer (fin du fichier national tenu par les greffes) : l'article 6 § 1 a) et l'article 144 doivent le prévoir. 3) L'article 73 porte les sanctions des articles 9, 11 et 13 (directive 2017/1132, articles 28 et 40). Son amende administrative est plafonnée à quinze mille euros par manquement : il faut vérifier son caractère dissuasif pour les grandes sociétés.",
        "option": "Aligner l'article 2 § 3 sur l'article 35 ; mentionner à l'article 6 la conservation des interdictions ; moduler le plafond de l'amende en pourcentage du chiffre d'affaires si nécessaire.",
    },
]
