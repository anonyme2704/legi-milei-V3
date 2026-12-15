"""
Risques et points à arbitrer — Code de commerce minimal, livres I et II (art. 1 à 34).
Choix nationaux contestables, incertitudes d'interprétation et points où l'avis d'un juriste est nécessaire.
"""
from __future__ import annotations

RISQUES: list[dict] = [
    {
        "id": "R12-01",
        "source": "Choix national : immatriculation facultative de l'entrepreneur (PLAN, « Entrepreneurs individuels »)",
        "articles": [14, 7],
        "risque": "Aucun acte de l'Union n'impose d'immatriculer les entrepreneurs personnes physiques, mais plusieurs régimes s'appuient en pratique sur leur identification : déclarations fiscales et sociales (répertoire SIRENE, URSSAF, TVA), devoirs de vigilance des entités assujetties à la lutte contre le blanchiment (directive (UE) 2015/849 puis règlement (UE) 2024/1624, qui exigent l'identification du client et s'appuient sur des registres fiables), information des destinataires de services (directive 2006/123, art. 22 ; directive 2000/31, art. 5 : numéro d'inscription « s'il est inscrit »), ouverture et publicité des procédures d'insolvabilité (règlement (UE) 2015/848, art. 24 à 27). Le régime des bénéficiaires effectifs vise les personnes morales et ne s'applique pas à l'entrepreneur lui-même, mais l'absence d'inscription réduit la traçabilité des activités. Risque aussi pour les créanciers, qui perdent un moyen simple de vérifier l'identité et la situation de leur cocontractant.",
        "option": "A) Texte actuel : inscription facultative, déclarations fiscales et sociales maintenues par le guichet unique (article 14, paragraphe 2). B) Déclaration d'activité unique obligatoire au guichet, sans immatriculation ni publicité au registre. C) Immatriculation obligatoire des seuls entrepreneurs dont le chiffre d'affaires dépasse un seuil. Vérifier avec les directions fiscale et sociale et avec Tracfin.",
    },
    {
        "id": "R12-02",
        "source": "Convention de Genève du 7 juin 1930 portant loi uniforme sur les lettres de change et billets à ordre",
        "articles": [31],
        "risque": "Vérifié dans la base des traités des Nations unies (MTDSG, partie II, n° 10) : la France a adhéré le 27 avril 1936 en déclarant faire application des articles 1 à 6, 10, 11, 13, 15 à 20, 22 et 23 de l'annexe II ; la réserve de l'article 5 est devenue sans objet après le décret-loi du 31 août 1937 (communication du 20 octobre 1937). En revanche, le décret de publication de la convention n'a pas été vérifié : le décret-loi du 30 octobre 1935 est le texte qui a introduit la loi uniforme en droit français, l'adhésion étant postérieure. L'article 31 applique la loi uniforme telle quelle et renvoie au droit commun les matières que l'annexe II laisse à la loi nationale ; les variantes nationales que la France s'était réservées (anciens articles L. 511-1 et suivants : provision, taux d'intérêt, jours fériés, action en enrichissement) disparaissent. Ne pas utiliser une réserve est permis, mais la déclaration française subsiste et peut créer un doute sur le droit applicable pour les juges étrangers.",
        "option": "Faire vérifier par la direction des affaires juridiques du ministère des affaires étrangères le décret de publication de la convention et la portée de la déclaration de 1936 ; envisager une notification au Secrétaire général des Nations unies retirant les réserves qui ne sont plus mises en œuvre (article I, paragraphe 3, de la convention), ou à l'inverse reprendre dans l'article 31 les variantes nationales jugées utiles (provision, intérêts au taux légal).",
    },
    {
        "id": "R12-03",
        "source": "Directive 2011/7/UE, art. 3 § 5, 4 et 12 § 3",
        "articles": [16, 17, 18],
        "risque": "Le délai de soixante jours devient dérogeable par stipulation expresse non manifestement abusive, comme le permet la directive ; la suppression du plafond impératif français, du taux BCE + 10 points, du plancher de trois fois l'intérêt légal et des amendes administratives (jusqu'à deux millions d'euros) est permise par l'art. 12 § 3 mais politiquement sensible pour les PME créancières. L'absence de toute sanction publique repose sur l'efficacité de l'action en cessation (art. 7 §§ 4 et 5). Pour les pouvoirs publics débiteurs, le renvoi au code de la commande publique suppose que celui-ci couvre toutes les transactions commerciales avec un pouvoir adjudicateur, y compris hors marchés publics (contrats exclus du code, conventions d'occupation, concessions) : à vérifier.",
        "option": "Conserver le texte ; ou réintroduire une amende administrative plafonnée réservée aux retards répétés des grandes entreprises. Vérifier le champ du code de la commande publique au regard de l'art. 4 de la directive.",
    },
    {
        "id": "R12-04",
        "source": "Directive 86/653/CEE, art. 1, 17 et 22 ; CJCE Honyvem, C-465/04",
        "articles": [20, 24],
        "risque": "Le passage de la réparation du préjudice (usuellement deux années de commissions en jurisprudence) à l'indemnité plafonnée à une année de rémunération moyenne est un choix ouvert par l'art. 17, mais il réduit fortement les droits des agents ; appliqué aux contrats en cours, il pourrait être contesté au regard du maintien de l'économie des conventions. L'article 150, paragraphe 3, maintient l'ancien régime jusqu'au terme ou pendant trois ans : vérifier que ce délai suffit. L'article 20, paragraphe 4, applique les articles 21 à 24 à l'agent actif dans tout État membre (Ingmar, relecture L13-06), y compris lorsque le juge français est saisi pour un agent actif à l'étranger. La CJUE juge que l'indemnité doit être calculée de manière à ne pas priver l'agent de ce que lui garantit l'art. 17 (Honyvem) : l'appréciation en équité doit rester réelle. La limitation du statut aux marchandises fait sortir du statut les agents de services et de location, qui relèveront du droit commun du mandat (articles 146 et 147).",
        "option": "Garder le texte ; ou maintenir pour les contrats conclus avant l'entrée en vigueur le régime de la réparation jusqu'à leur terme, sans limite de trois ans ; ou conserver l'extension aux services par simple renvoi aux articles 21 à 24.",
    },
    {
        "id": "R12-05",
        "source": "Directive (UE) 2019/633, art. 6 ; CEDH, art. 8",
        "articles": [29],
        "risque": "Plafond d'amende porté, après relecture (L13-08), à un million d'euros ou 1 % du chiffre d'affaires réalisé en France si ce montant est plus élevé, doublé en cas de réitération ; le taux de 1 % reste un choix à valider (le droit actuel permet une amende civile de cinq millions d'euros ou 5 % du chiffre d'affaires). Les pouvoirs d'enquête sont écrits dans l'article 29 parce que les articles L. 450-1 et suivants sont abrogés ; l'inspection sans autorisation judiciaire des locaux professionnels suppose un contrôle juridictionnel effectif a posteriori (CEDH, Delta Pekárny, 2014), assuré ici par le premier président de la cour d'appel. Vérifier l'articulation avec les pouvoirs que le livre V (article 111) donnera à l'Autorité de la concurrence.",
        "option": "Texte actuel (1 %) ; ou taux plus bas (0,5 %) ou plus élevé selon l'évaluation de la Commission. Harmoniser la procédure d'inspection avec l'article 111.",
    },
    {
        "id": "R12-06",
        "source": "Règlement (UE) 2019/1150, art. 15",
        "articles": [30],
        "risque": "Les mesures d'application se limitent aux actions en cessation sous astreinte et à la réparation du préjudice prouvé, sans amende administrative ni civile. Le règlement exige des mesures « effectives, proportionnées et dissuasives » : l'absence de sanction pécuniaire pourrait être jugée insuffisante par la Commission lors de l'évaluation.",
        "option": "Conserver ; ou ouvrir à l'autorité administrative chargée de la concurrence et de la consommation une amende administrative plafonnée en cas de non-respect d'une injonction.",
    },
    {
        "id": "R12-07",
        "source": "Directive (UE) 2017/1132, art. 28 et 40 (rédaction 2025/25) ; coordination avec le livre III",
        "articles": [11, 13],
        "risque": "Les sanctions du défaut de publicité, du non-dépôt des modifications dans les quinze jours ouvrables et de l'absence de mentions sont renvoyées à l'article 73, rédigé avec le livre III. Si l'article 73 ne vise pas expressément ces manquements, y compris pour les succursales et les sociétés de personnes, la transposition des art. 28 et 40 sera incomplète.",
        "option": "Le rédacteur du livre III doit viser à l'article 73 les manquements énumérés à l'article 13, paragraphe 5, et à l'article 11, paragraphe 10 (injonction sous astreinte, amende administrative ou civile graduée).",
    },
    {
        "id": "R12-08",
        "source": "Directive (UE) 2017/1132, art. 14 bis (2025/25) ; faculté implicite",
        "articles": [9],
        "risque": "Après relecture (L13-02 et L13-03), les sociétés de personnes déposent leurs statuts, contrôlés par le teneur du registre, ainsi que la dissolution, la nullité, les liquidateurs et la clôture, parce que l'article 36 exige des statuts écrits pour toute société et que l'art. 10 rédaction 2025/25 impose alors leur contrôle. Seule l'inscription des commanditaires reste facultative. Une solution plus légère existe : dispenser la SNC et la SCS de statuts écrits (article 36, livre III), ce qui ramènerait le contrôle aux seules informations déposées (art. 10 § 3 de la directive).",
        "option": "Texte actuel (option B du relecteur) ; ou, en coordination avec le livre III, dispense de statuts écrits pour la SNC et la SCS (option A) et suppression du point g) de l'article 9, paragraphe 2.",
    },
    {
        "id": "R12-09",
        "source": "Directive 2006/123/CE, art. 9 à 16 ; directive (UE) 2015/849 et règlement (UE) 2024/1624 ; code monétaire et financier",
        "articles": [34],
        "risque": "La suppression du régime déclaratif des opérateurs de ventes volontaires et du Conseil des maisons de vente laisse sans autorité de surveillance les obligations de lutte contre le blanchiment des professionnels du marché de l'art (l'actuel article L. 561-36 du code monétaire et financier désigne ce conseil) ; elle doit être compensée par une désignation dans ce code. La suppression de l'autorisation d'exploitation commerciale renvoie l'implantation des surfaces commerciales au seul droit de l'urbanisme, hors champ de la directive (considérant 9) : choix politique sensible. La suppression des déclarations d'activités ambulantes et des ventes au déballage peut gêner les contrôles d'occupation du domaine public.",
        "option": "Désigner dans le code monétaire et financier une autorité de surveillance des opérateurs du marché de l'art (autorité administrative chargée de la concurrence et de la consommation, par exemple) ; vérifier avec le ministère chargé de l'urbanisme que les règles générales suffisent.",
    },
    {
        "id": "R12-10",
        "source": "Choix national : suppression du statut des baux commerciaux, du formalisme du fonds et des sûretés commerciales",
        "articles": [32, 33],
        "risque": "Le droit au renouvellement et l'indemnité d'éviction ont une valeur patrimoniale protégée (art. 1er du protocole n° 1 CEDH ; art. 2 et 17 DDHC) : la clause de sauvegarde de l'article 150, paragraphe 4, les maintient une dernière fois, ce qui paraît nécessaire. La suppression de la procédure d'opposition sur le prix de vente du fonds prive les créanciers du vendeur d'une garantie (seule l'action paulienne demeure) ; la suppression du nantissement spécial et du privilège du vendeur suppose que le gage de meubles incorporels du code civil couvre le fonds et soit publié au registre des sûretés mobilières.",
        "option": "Conserver ; ou maintenir une publicité de la vente du fonds au registre (sans délai d'opposition) pour l'information des créanciers ; vérifier avec la Chancellerie que le registre des sûretés mobilières accueille les nantissements de fonds.",
    },
    {
        "id": "R12-11",
        "source": "Choix national : articles du livre I de l'ancien code non repris (article 150)",
        "articles": [14, 15],
        "risque": "Ne sont pas repris et tombent avec l'abrogation de l'ancien code : coopératives de commerçants détaillants et magasins collectifs (L. 124-1 à L. 125-19), contrat d'appui au projet d'entreprise (L. 127-1 à L. 127-7), tutorat (L. 129-1), vendeurs à domicile indépendants (L. 135-1 à L. 135-3), courtiers assermentés (L. 131-12 à L. 131-35), commissionnaires et transporteurs (L. 132-1 à L. 133-9, dont l'action directe du voiturier), gérants-mandataires (L. 146-1 à L. 146-4). Les coopératives existantes de la grande distribution relèveront de la loi n° 47-1775 du 10 septembre 1947 et du droit des sociétés ; l'action directe du transporteur et le statut des vendeurs à domicile ont des incidences sociales et de transport à vérifier.",
        "option": "Transférer sans changement dans les lois ou codes spécialisés (loi de 1947, code des transports, code de la sécurité sociale) ce qui doit être conservé ; à défaut, abrogation sous la clause de sauvegarde de l'article 150.",
    },
    {
        "id": "R12-12",
        "source": "Directive (UE) 2017/1132, art. 13 ter § 4 et 13 octies § 8 (rédaction 2019/1151)",
        "articles": [4, 8],
        "risque": "Les facultés d'exiger, au cas par cas, la comparution physique en cas de soupçon de fraude à l'identité ou de défaut de capacité ne sont pas exercées : le teneur du registre ne peut que refuser l'inscription si l'identité n'est pas vérifiée. Risque de constitutions frauduleuses ou de sociétés écrans, à mettre en balance avec la vérification électronique de l'identité (eIDAS) et le contrôle de l'interdiction de gérer.",
        "option": "Conserver ; ou permettre au teneur du registre d'exiger la comparution, au cas par cas, sur motifs sérieux de soupçonner une fraude à l'identité (faculté minimale de l'Union).",
    },
    {
        "id": "R12-13",
        "source": "Choix national : séparation des patrimoines de l'entrepreneur conservée (article 14, paragraphe 4)",
        "articles": [14],
        "risque": "Le plan ne tranche pas le sort du statut de l'entrepreneur individuel (L. 526-22 à L. 526-26). L'article 14 le conserve en substance parce que sa suppression aggraverait la situation des entrepreneurs (le patrimoine personnel redeviendrait le gage des créanciers professionnels) ; il simplifie le régime (les créanciers personnels n'ont plus de droit sur le bénéfice du dernier exercice) et absorbe l'insaisissabilité de la résidence principale. C'est une règle nationale non exigée par l'Union, à valider.",
        "option": "Conserver (texte actuel) ; ou supprimer le paragraphe 4 et laisser les entrepreneurs recourir à la société unipersonnelle.",
    },
    {
        "id": "R12-14",
        "source": "Directive (UE) 2017/1132, art. 10 et 15 (rédaction 2025/25) ; choix du teneur du registre",
        "articles": [9, 10],
        "risque": "Le contrôle préventif de légalité confié au seul Institut national de la propriété industrielle suppose qu'il dispose des moyens juridiques pour vérifier les « exigences légales de fond » ; le droit actuel répartit ces contrôles entre greffiers, présidents de chambre consulaire et organismes sociaux. Le délai de dépôt des modifications est fixé à un mois jusqu'au 30 juillet 2028 puis à quinze jours ouvrables (date d'application de la directive 2025/25) : choix de ne pas anticiper la contrainte.",
        "option": "Vérifier les moyens du teneur du registre ; ou appliquer d'emblée le délai de quinze jours ouvrables.",
    },
    {
        "id": "R12-15",
        "source": "Article 3, paragraphe 1 (relecture L13-01) ; CJCE 30 mai 1991, Commission c. Allemagne, C-131/88",
        "articles": [3],
        "risque": "Les dispositions qui transposent un acte de l'Union sont désormais impératives sauf dérogation permise par l'acte. Le juge devra déterminer, disposition par disposition, la marge laissée aux statuts et au contrat ; l'impérativité peut s'étendre à des règles que la directive ne présente que comme supplétives si l'acte n'autorise pas expressément la dérogation.",
        "option": "Conserver ; les articles qui transposent des règles supplétives (ainsi l'article 22, paragraphes 2 et 3) le disent expressément (« sauf stipulation contraire »), ce qui doit être vérifié dans les livres III à VI.",
    },
]
