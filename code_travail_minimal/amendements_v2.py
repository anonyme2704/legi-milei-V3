"""
Code du travail minimal — amendements V2.0 (2026-12-12).

La V1.0 (livres_1_3.py, livres_4_6.py) est conservée telle quelle ; ce module la corrige article par article.
Chaque amendement indique son type :
  - CONFORMITE_UE    : la V1 était en deçà d'une obligation du droit de l'Union (risque de manquement) ;
  - SOUPLESSE_UE     : la V2 exploite une faculté de dérogation ou d'allègement que le droit de l'Union laisse
                       aux États membres et que la V1 n'utilisait pas (moins de contraintes, toujours conforme) ;
  - CORRECTION       : erreur de fait ou de référence dans la V1 (date, numéro d'article, formulation).
Le compilateur (scripts/compile_code_travail_minimal.py) fusionne V1 + amendements et publie la table
des corrections. Les champs absents d'un amendement reprennent la valeur V1.
"""
from __future__ import annotations

AMENDEMENTS: dict[int, dict] = {
    2: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 présumait non salariés les travailleurs des plateformes, à rebours de l'article 5 de la directive (UE) 2024/2831 (présomption réfragable de relation de travail, transposition au 2 décembre 2026). Le mot « permanente » restreignait aussi la notion de travailleur en deçà de la jurisprudence de la CJUE (Lawrie-Blum).",
        "titre": "Définition du contrat de travail, travailleurs indépendants et plateformes",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Le contrat de travail est la convention par laquelle une personne physique s'engage à exécuter "
            "une prestation de travail pour le compte et sous la subordination juridique d'un employeur, moyennant "
            "une rémunération.\n"
            "2. Les personnes immatriculées en qualité de travailleur indépendant sont présumées ne pas être liées "
            "par un contrat de travail. Cette présomption simple cède devant la preuve d'une subordination juridique.\n"
            "3. Par exception au paragraphe 2, la relation entre une plateforme de travail numérique et une personne "
            "exécutant un travail via cette plateforme est présumée être une relation de travail lorsque sont constatés "
            "des faits témoignant d'une direction et d'un contrôle. Il incombe à la plateforme qui conteste cette "
            "qualification de prouver que la relation n'est pas une relation de travail. Cette présomption s'applique "
            "dans toute procédure civile ou administrative portant sur le statut professionnel, à l'exclusion des "
            "procédures fiscales, pénales et de sécurité sociale ; pour les relations en cours au 2 décembre 2026, "
            "elle ne vaut que pour la période postérieure à cette date.\n"
            "4. Les plateformes de travail numériques respectent, dans le champ personnel que celle-ci détermine, "
            "les obligations de la directive (UE) 2024/2831 relatives à la gestion algorithmique, à la déclaration du "
            "travail via une plateforme et à l'accès aux informations, qui sont applicables comme dispositions du "
            "présent code."
        ),
        "sources_ue": [
            "32024L2831 (Directive (UE) 2024/2831, art. 4, 5, 7 à 17 et 29 — transposition au 2 déc. 2026)",
            "CJUE 3 juill. 1986, Lawrie-Blum, 66/85 (notion de travailleur)",
        ],
        "sources_const_juris": ["Cass. soc. 13 nov. 1996 (Société Générale) ; présomption simple de l'ex-art. L8221-6 maintenue hors plateformes"],
        "surtranspositions_supprimees": "Présomption de non-salariat conservée pour les indépendants immatriculés hors plateformes ; aucune règle française ajoutée aux exigences de la directive plateformes (pas de liste nationale de critères, pas d'ARPE).",
    },
    3: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Les dérogations que le droit de l'Union réserve aux « conventions collectives » ou aux « partenaires sociaux » (dir. 2003/88 art. 18 et 19, dir. 2008/104 art. 5 § 3, dir. 2019/1152 art. 14) ne peuvent pas résulter d'un simple contrat individuel ni d'un référendum sans représentant : la V1 les ouvrait parfois « par contrat ».",
        "texte": (
            "1. Les dispositions du présent code expressément qualifiées d'ordre public s'imposent à tout contrat et à "
            "tout accord collectif.\n"
            "2. Toutes les autres dispositions du présent code ont un caractère supplétif : elles ne s'appliquent qu'à "
            "défaut de stipulation contraire du contrat individuel de travail ou d'un accord d'entreprise.\n"
            "3. En cas de concours entre un accord d'entreprise et une convention de branche volontairement applicable "
            "au sens de l'article 93, l'accord d'entreprise prévaut en toutes matières.\n"
            "4. Lorsque le présent code permet, conformément au droit de l'Union, de déroger par accord collectif à une "
            "disposition d'ordre public (articles 22 à 25, 29, 38 et 50), cet accord est conclu avec des représentants "
            "élus du personnel ou avec un ou plusieurs syndicats ; il respecte la protection globale des salariés et, "
            "en matière de temps de travail, leur accorde des périodes équivalentes de repos compensateur."
        ),
        "sources_ue": [
            "32003L0088 (Directive 2003/88/CE, art. 18 et 19)",
            "32008L0104 (Directive 2008/104/CE, art. 5 § 3)",
            "32019L1152 (Directive (UE) 2019/1152, art. 14)",
        ],
    },
    6: {
        "type_v2": ["CORRECTION"],
        "motif_v2": "La V1 annonçait un « alignement sur 15 ans au lieu de 16 ». Or la directive 94/33/CE (art. 1er) fixe l'âge minimal à la fin de la scolarité obligatoire à temps plein et à 15 ans au moins : tant que l'instruction est obligatoire jusqu'à 16 ans (code de l'éducation), l'âge effectif reste 16 ans.",
        "surtranspositions_supprimees": "Suppression des autorisations préfectorales redondantes. L'âge effectif d'admission reste lié à la fin de l'instruction obligatoire (16 ans aujourd'hui) : l'abaisser à 15 ans supposerait de modifier le code de l'éducation.",
    },
    7: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "Il manquait : la nationalité pour les ressortissants de l'UE (art. 45 TFUE, règl. 492/2011, d'application directe), l'injonction de discriminer, la protection contre les rétorsions (dir. 2000/43 art. 9, 2000/78 art. 11, 2006/54 art. 24), ainsi que les opinions et l'activité syndicale (Préambule de 1946, al. 5 et 6). La V2 utilise en contrepartie les dérogations UE pour l'âge (art. 6) et pour les organisations de tendance (art. 4 § 2 de la directive 2000/78).",
        "texte": (
            "1. Toute discrimination directe ou indirecte, y compris l'injonction de discriminer, fondée sur le sexe "
            "(y compris la grossesse, la maternité et le changement de sexe), l'origine raciale ou ethnique, la religion "
            "ou les convictions, les opinions, l'activité syndicale, le handicap, l'âge, l'orientation sexuelle ou, pour "
            "les ressortissants des États membres de l'Union européenne et de l'Espace économique européen, la "
            "nationalité, est interdite en matière d'accès à l'emploi, de formation, de conditions de travail, de "
            "rémunération, de promotion et de rupture du contrat.\n"
            "2. Ne constitue pas une discrimination une différence de traitement fondée : a) sur une exigence "
            "professionnelle essentielle et déterminante, pour autant que l'objectif soit légitime et l'exigence "
            "proportionnée ; b) sur l'âge, lorsqu'elle est objectivement et raisonnablement justifiée par un objectif "
            "légitime de politique de l'emploi, du marché du travail ou de la formation et que les moyens sont "
            "appropriés et nécessaires ; c) dans une organisation dont l'éthique est fondée sur la religion ou les "
            "convictions, sur une exigence professionnelle justifiée par cette éthique.\n"
            "3. Aucun salarié ne peut faire l'objet d'une mesure défavorable pour avoir subi ou refusé de subir une "
            "discrimination ou un harcèlement, ni pour avoir agi en justice ou témoigné à ce sujet."
        ),
        "sources_ue": [
            "32000L0078 (Directive 2000/78/CE, art. 1, 2, 4, 6 et 11)",
            "32000L0043 (Directive 2000/43/CE, art. 2, 4 et 9)",
            "32006L0054 (Directive 2006/54/CE, art. 2, 14 et 24)",
            "32011R0492 (Règlement (UE) n° 492/2011, art. 7) ; Art. 45 TFUE",
        ],
        "sources_const_juris": ["Préambule 1946 al. 5 et 6 ; Charte DFUE art. 21 ; CJUE C-13/94 (P. c/ S.) ; CJUE C-177/88 (Dekker)"],
        "surtranspositions_supprimees": "Liste limitée aux critères exigés par le droit de l'UE et la Constitution (au lieu des 25 critères de l'ex-L1132-1 : apparence physique, patronyme, lieu de résidence, domiciliation bancaire, vulnérabilité économique, etc.) ; dérogations UE pour l'âge et les organisations de tendance utilisées.",
    },
    10: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "Il manquait plusieurs obligations de la directive (UE) 2023/970 (transposition au 7 juin 2026) : l'interdiction de demander aux candidats leur historique de rémunération (art. 5 § 2), des structures de rémunération fondées sur des critères non sexistes (art. 4), la réponse sous deux mois et l'information annuelle des salariés (art. 7 § 3 et 4), la nullité des clauses de confidentialité salariale (art. 7 § 5). La V2 use de la dispense ouverte aux employeurs de moins de 50 salariés (art. 6 § 2).",
        "texte": (
            "1. L'employeur indique aux candidats, dans l'offre d'emploi ou avant l'entretien, la rémunération initiale "
            "ou sa fourchette, fondée sur des critères objectifs non sexistes. Il ne peut les interroger sur leur "
            "historique de rémunération.\n"
            "2. L'employeur fonde ses structures de rémunération sur des critères objectifs non sexistes. L'employeur "
            "d'au moins cinquante salariés rend accessibles à ses salariés les critères de fixation et de progression des "
            "rémunérations.\n"
            "3. Tout salarié peut obtenir par écrit, dans un délai de deux mois, son niveau de rémunération et les "
            "niveaux moyens, ventilés par sexe, des salariés accomplissant le même travail ou un travail de même valeur ; "
            "l'employeur informe chaque année les salariés de ce droit. Toute clause interdisant au salarié de divulguer "
            "sa rémunération est réputée non écrite.\n"
            "4. L'employeur d'au moins cent salariés communique les indicateurs d'écart de rémunération selon la "
            "périodicité et le calendrier prévus à l'article 9 de la directive (UE) 2023/970 : chaque année à partir de "
            "deux cent cinquante salariés, tous les trois ans en deçà. Une évaluation conjointe avec les représentants "
            "des travailleurs n'est requise que si un écart d'au moins 5 % dans une catégorie de travailleurs n'est ni "
            "justifié par des critères objectifs non sexistes ni corrigé dans les six mois."
        ),
        "sources_ue": ["32023L0970 (Directive (UE) 2023/970, art. 4, 5, 6, 7, 9 et 10)"],
        "surtranspositions_supprimees": "Suppression de l'Index Pénicaud (seuil 50) et des quotas de cadres dirigeants ; seuils et périodicités UE exacts ; dispense des critères de progression sous 50 salariés (art. 6 § 2).",
    },
    12: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 ne protégeait que le signalement « de bonne foi » et seulement en interne. La directive 2019/1937 exige : le critère des « motifs raisonnables de croire » (art. 6), la protection des signalements externes et des divulgations publiques (art. 10 et 15), un accusé de réception sous 7 jours et un retour sous 3 mois (art. 9), et le renversement de la charge de la preuve (art. 21 § 5).",
        "texte": (
            "1. L'entreprise d'au moins cinquante salariés met en place un canal interne confidentiel de signalement des "
            "violations du droit de l'Union entrant dans le champ de l'article 2 de la directive (UE) 2019/1937. Elle "
            "accuse réception de tout signalement dans les sept jours et informe son auteur des suites données dans un "
            "délai de trois mois. Les entreprises de cinquante à deux cent quarante-neuf salariés peuvent mutualiser ce "
            "canal.\n"
            "2. Aucune mesure de représailles ne peut être prise contre la personne qui, ayant des motifs raisonnables "
            "de croire que les informations signalées étaient véridiques, a effectué un signalement interne, un "
            "signalement externe auprès d'une autorité compétente ou, dans les conditions de l'article 15 de la directive "
            "précitée, une divulgation publique. Il incombe à l'employeur de prouver que la mesure contestée repose sur "
            "des motifs dûment justifiés, étrangers au signalement."
        ),
        "sources_ue": ["32019L1937 (Directive (UE) 2019/1937, art. 2, 6, 8, 9, 10, 15, 19 et 21)"],
        "surtranspositions_supprimees": "Dispense totale sous 50 salariés, mutualisation jusqu'à 249, champ limité à l'article 2 de la directive (sans l'extension française « loi Waserman » à toute menace pour l'intérêt général).",
    },
    13: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Le renversement de la charge de la preuve vaut aussi pour l'égalité salariale (dir. 2023/970 art. 18), pour les rétorsions (dir. 2019/1937 art. 21 § 5) et pour le licenciement lié à l'exercice des droits des directives 2019/1152 (art. 18 § 3) et 2019/1158 (art. 12 § 3). La V1 le limitait aux articles 7, 9 et 11.",
        "texte": (
            "Lorsque le salarié ou le candidat présente devant le juge des faits laissant présumer une discrimination, "
            "un harcèlement, une inégalité de rémunération ou une mesure prise en raison de l'exercice d'un droit dont la "
            "violation est sanctionnée de nullité par l'article 66, il incombe à l'employeur de prouver que sa décision "
            "est justifiée par des éléments objectifs étrangers à ces motifs."
        ),
        "sources_ue": [
            "32000L0078 (Directive 2000/78/CE, art. 10)",
            "32006L0054 (Directive 2006/54/CE, art. 19)",
            "32023L0970 (Directive (UE) 2023/970, art. 18)",
            "32019L1152 (Directive (UE) 2019/1152, art. 18 § 3)",
            "32019L1158 (Directive (UE) 2019/1158, art. 12 § 3)",
        ],
        "surtranspositions_supprimees": "Limité aux régimes de preuve exigés par le droit de l'UE ; droit commun de la preuve pour tout autre litige.",
    },
    15: {
        "type_v2": ["CORRECTION"],
        "motif_v2": "Qualifier de faute grave toute entrave, sans viser la participation personnelle du salarié, exposerait la règle à une censure au titre de l'article 11 de la CEDH (sanction collective de grévistes). La faute est désormais limitée à celui qui y participe personnellement.",
        "texte": (
            "1. Le droit de grève s'exerce par la cessation collective, concertée et totale du travail en vue d'appuyer "
            "des revendications professionnelles. Il suspend le contrat de travail et la rémunération à due proportion de "
            "la durée d'absence ; son exercice licite ne peut motiver aucune sanction ni licenciement.\n"
            "2. L'occupation des locaux, le blocage des accès ou toute entrave à la liberté du travail des salariés non "
            "grévistes sont illicites et constituent une faute grave du salarié qui y participe personnellement. Dans les "
            "services publics et activités essentielles à la sécurité ou à la continuité de la vie nationale, un préavis "
            "individuel de quarante-huit heures et un service minimal sont assurés."
        ),
    },
    16: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Le règlement (UE) 2024/1689 sur l'IA, d'application directe, impose à l'employeur qui déploie un système d'IA à haut risque sur le lieu de travail d'en informer au préalable les représentants et les salariés concernés (art. 26 § 7). La V1 l'omettait.",
        "texte": (
            "Le traitement des données à caractère personnel des candidats et des salariés est régi par le règlement "
            "(UE) 2016/679. Avant de mettre en service ou d'utiliser sur le lieu de travail un système d'intelligence "
            "artificielle à haut risque, l'employeur en informe les représentants des travailleurs, s'il en existe, et "
            "les salariés concernés, conformément à l'article 26, paragraphe 7, du règlement (UE) 2024/1689. Aucune "
            "formalité ou consultation préalable supplémentaire n'est exigée par le présent code."
        ),
        "sources_ue": ["32016R0679 (RGPD, art. 6 et 88)", "32024R1689 (Règlement (UE) 2024/1689 sur l'IA, art. 26 § 7)"],
        "surtranspositions_supprimees": "Aucune surcouche nationale au-delà du RGPD et du règlement IA (application directe des règlements UE).",
    },
    18: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 neutralisait pendant trois ans le franchissement de tous les seuils, y compris ceux fixés par des directives (50 pour 2002/14 et 2019/1937, 100 pour 2023/970). Cela retarde des obligations UE (CJUE C-385/05 CGT) et contredit la règle de calcul sur deux ans de la directive 2009/38 (art. 2 § 2). Le lissage sur trois ans est désormais réservé aux seuils purement nationaux.",
        "texte": (
            "1. Les effectifs sont calculés en équivalent temps plein sur la moyenne des douze mois civils précédents, en "
            "comptant tous les salariés quel que soit leur contrat ; pour l'article 71, l'effectif est celui que "
            "l'établissement emploie habituellement et, pour l'article 90, la moyenne des deux années précédentes.\n"
            "2. Le franchissement à la hausse d'un seuil fixé par le droit de l'Union produit effet le 1er janvier "
            "suivant. Le franchissement à la hausse d'un seuil qui ne découle pas du droit de l'Union (articles 78, 79 et "
            "87) ne produit effet qu'après trois années civiles consécutives au-dessus du seuil.\n"
            "3. Sauf disposition contraire, les délais prévus par le présent code sont calculés conformément au règlement "
            "(CEE, Euratom) n° 1182/71 du Conseil."
        ),
        "sources_ue": [
            "Règlement (CEE, Euratom) n° 1182/71",
            "32002L0014 (Directive 2002/14/CE, art. 3 § 1 : méthode de calcul laissée aux États)",
            "32009L0038 (Directive 2009/38/CE, art. 2 § 2 : moyenne des deux années précédentes)",
        ],
        "sources_const_juris": ["CJUE 18 janv. 2007, CGT, C-385/05 (aucune catégorie de salariés exclue du calcul)", "Loi PACTE (lissage des seuils nationaux)"],
        "surtranspositions_supprimees": "Règle unique de calcul ; lissage sur trois ans conservé pour les seuils nationaux ; suppression des seuils sociaux intermédiaires (11, 20, 25, 300...).",
    },
    19: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 abrogeait sans les remplacer les obligations de l'employeur prévues par l'article 4 de la directive 2009/52/CE (vérifier le titre de séjour d'un ressortissant de pays tiers, en garder copie, déclarer l'embauche).",
        "texte": (
            "1. L'employeur choisit librement ses collaborateurs dans le respect de l'article 7. Le contrat de travail est "
            "formé par le simple échange des consentements, sur support papier ou électronique, dans la langue convenue "
            "par les parties dès lors que le salarié la comprend, sous réserve de l'information écrite prévue à "
            "l'article 20.\n"
            "2. Avant d'employer un ressortissant d'un pays tiers, l'employeur vérifie qu'il dispose d'un titre "
            "l'autorisant à séjourner et à travailler en France, en conserve une copie pendant toute la durée de l'emploi "
            "et déclare l'embauche à l'autorité compétente. La déclaration n'est pas requise pour un résident de longue "
            "durée. L'employeur qui a satisfait à ces obligations n'est pas responsable de l'utilisation d'un faux titre "
            "dont il ne pouvait connaître la fausseté.\n"
            "3. L'employeur déclare toute embauche d'un salarié, au plus tard au moment où commence l'exécution du "
            "contrat, à l'organisme de recouvrement des cotisations sociales, par voie électronique. La déclaration "
            "mentionne l'identité de l'employeur et du salarié, la date d'embauche et la nature du contrat ; elle vaut "
            "demande d'immatriculation du salarié auprès des organismes de sécurité sociale."
        ),
        "sources_ue": [
            "32019L1152 (Directive (UE) 2019/1152, art. 3)",
            "32009L0052 (Directive 2009/52/CE, art. 3 et 4)",
            "CJUE 16 avr. 2013, Las, C-202/11 (langue du contrat et libre circulation)",
        ],
        "surtranspositions_supprimees": "Suppression des formalités d'embauche multiples et de l'obligation de traduction française lorsque le salarié comprend la langue du contrat ; formalités « étrangers » réduites aux trois obligations de l'article 4 de la directive 2009/52/CE.",
    },
    20: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "Manquaient : les heures supplémentaires et leur rémunération, les informations propres aux horaires imprévisibles, la formation, la procédure de rupture et le délai de recours (art. 4 § 2), les informations dues au salarié envoyé à l'étranger (art. 7), et une voie de recours en cas de défaut d'information (art. 15, obligatoire). En contrepartie, la V2 exclut les salariés travaillant au plus 3 heures par semaine en moyenne (art. 1er § 3).",
        "texte": (
            "1. Au plus tard le septième jour calendaire suivant le début de l'exécution du travail, l'employeur remet au "
            "salarié, sur support papier ou électronique : l'identité des parties ; le lieu de travail ; l'intitulé ou la "
            "description sommaire de l'emploi ; la date de début et, pour un contrat à durée déterminée, la date de fin ou "
            "la durée prévisible ; la durée et les conditions de la période d'essai ; la rémunération (montant de base, "
            "autres éléments, périodicité et mode de paiement) ; la durée normale du travail ainsi que les modalités et la "
            "rémunération des heures supplémentaires ou, si l'horaire est entièrement ou majoritairement imprévisible, les "
            "informations prévues à l'article 24.\n"
            "2. Au plus tard un mois après ce début, il communique : la formation éventuellement assurée ; la durée du "
            "congé payé ; la procédure, le préavis et le délai de recours applicables à la rupture ; les accords "
            "collectifs applicables ; les organismes de sécurité sociale destinataires des cotisations ; pour un "
            "intérimaire, l'identité de l'entreprise utilisatrice dès qu'elle est connue.\n"
            "3. Le salarié envoyé dans un autre État pour plus de quatre semaines consécutives reçoit en outre, avant "
            "son départ, les informations prévues à l'article 7 de la directive (UE) 2019/1152.\n"
            "4. Un contrat écrit comportant ces mentions vaut remise de l'information. Le présent article ne s'applique "
            "pas au salarié dont le temps de travail prédéterminé et réel n'excède pas une moyenne de trois heures par "
            "semaine sur quatre semaines consécutives, sauf si aucun volume garanti de travail rémunéré n'est "
            "prédéterminé.\n"
            "5. À défaut de remise dans les délais et quinze jours après une mise en demeure restée sans effet, le "
            "salarié peut saisir le juge des référés, qui ordonne la remise et peut allouer une réparation adéquate."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 1 § 3, 4, 5, 7 et 15)"],
        "surtranspositions_supprimees": "Transposition exacte des 7 jours / 1 mois ; exclusion des « petits contrats » de 3 h/semaine ou moins ; recours limité au référé après mise en demeure (art. 15 § 2).",
    },
    22: {
        "type_v2": ["CORRECTION"],
        "motif_v2": "La directive autorise une période d'essai plus longue « lorsque la nature de l'emploi le justifie ou dans l'intérêt du travailleur » (art. 8 § 3), et non pour les « fonctions d'encadrement » en tant que telles. La V2 reprend la formule exacte. Un accord collectif peut aussi aménager la période d'essai (art. 14).",
        "texte": (
            "1. Le contrat à durée indéterminée peut prévoir une période d'essai librement fixée par les parties dans la "
            "limite de six mois. Elle est prolongée d'une durée équivalente en cas d'absence du salarié. Une durée plus "
            "longue peut être convenue lorsque la nature de l'emploi le justifie ou dans l'intérêt du salarié.\n"
            "2. Pour un contrat à durée déterminée, la période d'essai est proportionnée à la durée prévue et ne peut être "
            "réitérée lors d'un renouvellement sur la même fonction.\n"
            "3. Pendant la période d'essai, chaque partie peut rompre librement le contrat par écrit, sans motif ni "
            "indemnité. À défaut de délai convenu au contrat, un délai de prévenance supplétif de quarante-huit heures "
            "(moins d'un mois de présence) ou de sept jours (au-delà) s'applique."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 8 et 14)"],
    },
    23: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Selon l'article 9 de la directive 2019/1152, l'employeur ne peut ni interdire un autre emploi ni désavantager le salarié qui l'exerce, sauf motif objectif. La V1 n'interdisait que l'interdiction « générale et absolue », ce qui laissait passer des interdictions partielles injustifiées.",
        "texte": (
            "L'employeur ne peut ni interdire au salarié d'exercer un autre emploi en dehors de l'horaire de travail "
            "convenu, ni lui réserver un traitement défavorable pour ce motif. Il peut restreindre ce cumul pour des motifs "
            "objectifs tels que la santé et la sécurité, la protection du secret des affaires, la prévention des conflits "
            "d'intérêts ou le respect des durées maximales prévues au Livre III."
        ),
    },
    24: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "Manquaient trois obligations de la directive 2019/1152 : l'indemnisation des missions annulées tardivement (art. 10 § 3), une mesure contre l'abus des contrats « à la demande » (art. 11, une mesure au choix ; la V2 retient la plus légère, une présomption réfragable d'heures minimales) et le droit de demander un emploi plus prévisible (art. 12). La V2 retient aussi la réponse sous trois mois et la réponse orale pour les PME (art. 12 § 2).",
        "titre": "Horaires imprévisibles, contrats à la demande et demande d'emploi plus prévisible",
        "texte": (
            "1. Lorsque le rythme de travail est entièrement ou majoritairement imprévisible, le contrat précise le "
            "principe de variabilité de l'horaire, le nombre d'heures rémunérées garanties, les jours et heures de "
            "référence et le délai de prévenance minimal. Le salarié n'est tenu de travailler que dans ces jours et heures "
            "de référence et s'il a été prévenu dans ce délai, qui est à défaut de vingt-quatre heures ; il peut refuser "
            "une mission ne respectant pas ces conditions sans subir de préjudice.\n"
            "2. L'employeur qui annule une mission convenue moins de vingt-quatre heures avant son début, ou dans le délai "
            "contractuel s'il est plus long, verse au salarié une indemnité égale à la moitié de la rémunération des heures "
            "annulées.\n"
            "3. Lorsqu'aucun volume de travail rémunéré n'est garanti, le salarié est présumé, sauf preuve contraire, "
            "avoir droit à un nombre d'heures rémunérées égal à la moyenne des heures effectuées au cours des douze "
            "semaines précédentes.\n"
            "4. Le salarié ayant au moins six mois d'ancienneté et ayant achevé sa période d'essai peut demander, une fois "
            "par an au plus, une forme d'emploi plus prévisible et plus sûre lorsqu'elle existe. L'employeur répond par "
            "écrit et de façon motivée dans un délai d'un mois, porté à trois mois pour les employeurs de moins de deux "
            "cent cinquante salariés, lesquels peuvent répondre oralement à une demande similaire réitérée si la "
            "justification demeure inchangée."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 10, 11, 12 et 14)"],
        "surtranspositions_supprimees": "Horaires variables et contrats à la demande autorisés ; une seule mesure anti-abus (présomption réfragable, art. 11 b) au lieu d'une interdiction ; facilités PME de l'art. 12 § 2 utilisées.",
    },
    25: {
        "type_v2": ["CORRECTION"],
        "motif_v2": "L'article 13 de la directive 2019/1152 vise aussi la formation rendue obligatoire par une convention collective. La V1 l'omettait.",
        "texte": (
            "Lorsqu'une formation est rendue obligatoire par le droit de l'Union européenne, par la loi ou par une "
            "convention collective applicable pour l'exercice du travail convenu, elle est fournie gratuitement au "
            "salarié, compte comme temps de travail et, dans la mesure du possible, a lieu pendant les heures de travail. "
            "Aucune autre obligation générale de formation, d'entretien professionnel ou de contribution administrative "
            "aux opérateurs de compétences n'est imposée par le présent code."
        ),
    },
    27: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "Le critère « sur un même poste » permettait de contourner la limite en changeant d'intitulé de poste (CJUE Adeneler, C-212/04). La V2 définit aussi les contrats « successifs » (clause 5 § 2 a) et ajoute l'information sur les postes vacants (clause 6). La directive ne fixe aucune durée maximale : la V2 la porte à 48 mois, comme le droit britannique sous la directive.",
        "texte": (
            "1. Conformément à la clause 5 de l'accord-cadre annexé à la directive 1999/70/CE, la durée totale cumulée des "
            "contrats à durée déterminée successifs conclus entre un même employeur et un même salarié ne peut excéder "
            "quarante-huit mois, sauf raison objective tenant notamment à un remplacement, à un projet déterminé ou à une "
            "activité saisonnière. Sont successifs les contrats séparés par moins de trois mois. Au-delà, la relation se "
            "poursuit à durée indéterminée.\n"
            "2. Les salariés en contrat à durée déterminée ne peuvent être traités de manière moins favorable que les "
            "salariés comparables à durée indéterminée du seul fait de la durée de leur contrat, selon le principe du "
            "prorata temporis.\n"
            "3. L'employeur informe les salariés en contrat à durée déterminée des postes vacants à durée indéterminée dans "
            "l'entreprise, par une information générale affichée ou diffusée par voie électronique."
        ),
        "sources_ue": ["31999L0070 (Directive 1999/70/CE, clauses 4, 5 et 6)", "CJUE 4 juill. 2006, Adeneler, C-212/04"],
        "surtranspositions_supprimees": "Un seul garde-fou (48 mois cumulés, sans limite du nombre de renouvellements) au lieu des trois verrous français ; suppression du délai de carence.",
    },
    28: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La clause 5 § 2 de la directive 97/81/CE est impérative : le refus d'un salarié de passer d'un temps plein à un temps partiel, ou inversement, ne peut à lui seul justifier son licenciement. La V1 l'omettait.",
        "texte": (
            "1. Les parties fixent librement toute durée du travail inférieure à la durée pratiquée dans l'entreprise, sans "
            "durée hebdomadaire minimale imposée ni majoration légale obligatoire des heures complémentaires.\n"
            "2. Les salariés à temps partiel bénéficient des mêmes conditions d'emploi que les salariés comparables à temps "
            "plein, selon le principe du prorata temporis.\n"
            "3. Le refus d'un salarié d'être transféré d'un travail à temps plein à un travail à temps partiel, ou "
            "inversement, ne constitue pas en soi un motif valable de licenciement."
        ),
        "sources_ue": ["31997L0081 (Directive 97/81/CE, clauses 4 et 5)"],
    },
    29: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "La V1 omettait plusieurs obligations : la liste complète des conditions essentielles (heures supplémentaires, pauses, travail de nuit, jours fériés : art. 3 § 1 f), les règles de l'entreprise utilisatrice sur la maternité, les jeunes et la non-discrimination (art. 5 § 1), une mesure contre les missions successives (art. 5 § 5, CJUE C-681/18), l'information sur les postes vacants, l'accès aux équipements collectifs, la gratuité du placement (art. 6), et l'information-formation sécurité des intérimaires (dir. 91/383). La V2 utilise en contrepartie la dérogation salariale pour les intérimaires en CDI (art. 5 § 2).",
        "texte": (
            "1. Le recours au travail intérimaire est libre, sans liste limitative de motifs ni indemnité légale de fin de "
            "mission. Les missions successives d'un même intérimaire auprès d'une même entreprise utilisatrice sont "
            "soumises à la durée maximale de l'article 27 ; au-delà, la relation est réputée à durée indéterminée avec "
            "l'entreprise utilisatrice.\n"
            "2. Pendant la mission, l'intérimaire bénéficie au moins des conditions essentielles de travail et d'emploi "
            "(durée du travail, heures supplémentaires, pauses, repos, travail de nuit, congés, jours fériés et "
            "rémunération) qui lui seraient applicables s'il avait été recruté directement par l'entreprise utilisatrice "
            "pour le même poste, ainsi que des règles de celle-ci relatives à la protection de la maternité et des jeunes "
            "et à l'égalité de traitement. L'égalité de rémunération ne s'applique pas à l'intérimaire lié à l'entreprise "
            "de travail temporaire par un contrat à durée indéterminée et rémunéré entre deux missions.\n"
            "3. L'entreprise utilisatrice informe les intérimaires des postes vacants, leur donne accès à ses équipements "
            "collectifs dans les mêmes conditions qu'à ses salariés sauf raison objective, les informe avant la prise de "
            "poste des risques et de la formation à la sécurité requise, et répond des conditions d'exécution du travail en "
            "matière de santé et de sécurité. Aucun frais ne peut être réclamé à l'intérimaire pour sa mise à disposition "
            "ou pour son embauche par l'entreprise utilisatrice.\n"
            "4. Toute clause interdisant ou empêchant l'embauche de l'intérimaire par l'entreprise utilisatrice à l'issue "
            "de la mission est nulle."
        ),
        "sources_ue": [
            "32008L0104 (Directive 2008/104/CE, art. 3, 5 et 6)",
            "31991L0383 (Directive 91/383/CEE, art. 3, 7 et 8)",
            "CJUE 14 oct. 2020, JH c/ KG, C-681/18 (missions successives)",
        ],
        "surtranspositions_supprimees": "Suppression des motifs de recours, des délais de carence et de la prime de fin de mission de 10 % ; dérogation salariale UE pour l'intérim en CDI.",
    },
    30: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "Le droit de demander une formule souple de travail, avec réponse motivée et retour au régime initial (dir. 2019/1158 art. 9), est impératif et manquait. La V2 retient la condition d'ancienneté de six mois autorisée par l'art. 9 § 4.",
        "titre": "Télétravail et formules souples de travail",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Le télétravail, régulier ou occasionnel, est librement convenu par accord individuel ou d'entreprise, sans "
            "formalisme particulier ni obligation légale d'indemnité forfaitaire. Sauf stipulation contraire, le salarié en "
            "télétravail bénéficie des mêmes droits et obligations que le salarié travaillant dans les locaux de "
            "l'entreprise.\n"
            "2. Le salarié ayant au moins six mois d'ancienneté, parent d'un enfant de moins de huit ans ou aidant d'un "
            "proche, peut demander pour une durée limitée une formule souple de travail (télétravail, horaires aménagés ou "
            "temps partiel) afin de s'occuper de sa famille. L'employeur examine la demande et y répond dans un délai d'un "
            "mois, en motivant tout refus ou report. À l'issue de la durée convenue, le salarié retrouve son régime de "
            "travail initial ; il peut demander à le retrouver plus tôt si un changement de circonstances le justifie."
        ),
        "sources_ue": ["Accord-cadre européen sur le télétravail 2002 (non contraignant)", "32019L1158 (Directive (UE) 2019/1158, art. 9)"],
        "surtranspositions_supprimees": "Télétravail entièrement contractuel ; droit de demande UE réduit à son strict contenu (aucun droit à obtenir la formule).",
    },
    32: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 ne transposait pas tout le « noyau dur » de la directive 96/71/CE révisée par la directive 2018/957 : manquaient la rémunération, les mesures protectrices des femmes enceintes et des jeunes, l'hébergement, les frais de voyage, le détachement de longue durée au-delà de 12/18 mois (art. 3 § 1 bis) et la responsabilité du donneur d'ordre dans la construction (dir. 2014/67 art. 12 § 2, obligatoire).",
        "texte": (
            "1. L'entreprise établie hors de France qui détache temporairement un salarié en France lui applique, quelle "
            "que soit la loi du contrat, les dispositions du présent code relatives aux durées maximales de travail et aux "
            "repos ; au congé annuel payé ; à la rémunération, y compris les majorations pour heures supplémentaires, "
            "lorsqu'elle est rendue obligatoire par la loi ou par une convention collective d'application générale ; aux "
            "conditions de mise à disposition des intérimaires ; à la santé et à la sécurité ; à la protection des femmes "
            "enceintes, des accouchées et des jeunes ; à l'égalité de traitement et à la non-discrimination ; aux "
            "conditions d'hébergement fournies par l'employeur ; aux allocations ou remboursements de frais de voyage, de "
            "logement et de nourriture.\n"
            "2. Lorsque la durée effective du détachement dépasse douze mois, ou dix-huit mois sur notification motivée, "
            "toutes les conditions de travail applicables en France s'appliquent, à l'exception des règles de conclusion et "
            "de rupture du contrat, des clauses de non-concurrence et des régimes complémentaires de retraite "
            "professionnels.\n"
            "3. Les formalités se limitent à une déclaration préalable simple et à la désignation d'une personne de "
            "contact, dans les limites de l'article 9 de la directive 2014/67/UE. Dans le secteur de la construction, le "
            "donneur d'ordre dont l'employeur est le sous-traitant direct est solidairement responsable de la rémunération "
            "nette due au salarié détaché, sauf s'il a satisfait à son obligation de vigilance."
        ),
        "sources_ue": [
            "31996L0071 (Directive 96/71/CE, art. 3)",
            "32018L0957 (Directive (UE) 2018/957, art. 1 : art. 3 § 1 et § 1 bis révisés)",
            "32014L0067 (Directive 2014/67/UE, art. 9 et 12)",
        ],
        "surtranspositions_supprimees": "Formalités réduites au plafond de l'art. 9 de la directive 2014/67 ; responsabilité du donneur d'ordre limitée au cas obligatoire (construction) avec exonération par la vigilance (art. 12 § 5).",
    },
    34: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Licencier pour absences répétées une personne handicapée sans avoir examiné d'aménagement raisonnable constitue une discrimination indirecte (CJUE HK Danmark C-335/11, Ruiz Conejero C-270/16). Le paragraphe 3 renvoie désormais à l'article 8.",
        "texte": (
            "1. La maladie ou l'accident médicalement constaté suspend le contrat de travail. Le salarié ne peut être "
            "licencié en raison de son état de santé.\n"
            "2. L'indemnisation des arrêts de travail relève du régime de sécurité sociale ou, à titre facultatif, du "
            "contrat ou d'un accord d'entreprise.\n"
            "3. Une absence prolongée ou répétée perturbant objectivement le fonctionnement de l'entreprise et nécessitant "
            "le remplacement définitif du salarié constitue un motif objectif de résiliation au sens de l'article 65, "
            "après examen, lorsque le salarié est handicapé, des aménagements raisonnables prévus à l'article 8."
        ),
        "sources_ue": ["32000L0078 (Directive 2000/78/CE, art. 2 et 5)", "CJUE 18 janv. 2018, Ruiz Conejero, C-270/16"],
    },
    35: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Manquaient plusieurs obligations de la directive 92/85/CEE : les autorisations d'absence rémunérées pour examens prénataux (art. 9), la dispense de travail de nuit sur certificat médical (art. 7), le maintien d'une rémunération ou prestation adéquate pendant les dispenses (art. 11), l'interdiction des actes préparatoires au licenciement et sa motivation écrite (art. 10, CJUE Paquay C-460/06). Manquait aussi le droit de retrouver son emploi après le congé (dir. 2006/54 art. 15).",
        "texte": (
            "1. La salariée bénéficie d'un congé de maternité d'au moins quatorze semaines continues, réparties avant et "
            "après l'accouchement, dont deux semaines obligatoires, assorti d'une prestation de sécurité sociale au moins "
            "égale à l'indemnité versée en cas de maladie.\n"
            "2. La salariée enceinte bénéficie d'une dispense de travail rémunérée pour se rendre aux examens prénataux "
            "lorsqu'ils doivent avoir lieu pendant le temps de travail.\n"
            "3. Lorsque l'évaluation des risques révèle un risque pour la sécurité ou la santé de la salariée enceinte, "
            "accouchée ou allaitante, ou lorsque celle-ci travaille de nuit et produit un certificat médical en ce sens, "
            "l'employeur aménage ses conditions de travail ou, à défaut, l'affecte à un autre poste (de jour s'il s'agit "
            "du travail de nuit) ou, à défaut, la dispense de travail avec maintien d'une rémunération ou d'une prestation "
            "adéquate.\n"
            "4. De la notification de la grossesse jusqu'au terme du congé de maternité, le licenciement et tout acte "
            "préparatoire à celui-ci sont interdits, sauf cas exceptionnel non lié à l'état de la salariée, tenant à une "
            "faute grave ou à une impossibilité de maintenir le contrat étrangère à la grossesse, dont les motifs sont "
            "dûment justifiés par écrit.\n"
            "5. À l'issue du congé de maternité, la salariée retrouve son emploi ou un emploi équivalent à des conditions "
            "qui ne lui soient pas moins favorables, et bénéficie de toute amélioration des conditions de travail à "
            "laquelle elle aurait eu droit durant son absence."
        ),
        "sources_ue": [
            "31992L0085 (Directive 92/85/CEE, art. 4 à 11)",
            "32006L0054 (Directive 2006/54/CE, art. 15)",
            "CJUE 11 oct. 2007, Paquay, C-460/06",
        ],
    },
    36: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "La V1 ne garantissait pas d'indemnisation pour les deux mois non transférables du congé parental (« le cas échéant »), contrairement à l'art. 8 § 3. Manquaient aussi la demande de congé parental en formule souple (art. 5 § 6), le préavis (art. 5 § 3) et le maintien de l'emploi et des droits acquis (art. 10). En contrepartie, la V2 utilise les facultés de la directive : un an d'ancienneté pour le congé parental (art. 5 § 4), le report motivé par l'employeur (art. 5 § 5) et six mois d'activité pour l'indemnisation du congé de paternité (art. 8 § 2).",
        "texte": (
            "1. À l'occasion de la naissance d'un enfant, le père ou le second parent reconnu bénéficie d'un congé de "
            "paternité de dix jours ouvrables, indemnisé par la sécurité sociale au moins au niveau de l'indemnité maladie ; "
            "l'indemnisation peut être subordonnée à six mois d'activité antérieure à la naissance.\n"
            "2. Chaque parent ayant au moins un an d'ancienneté a un droit individuel à un congé parental de quatre mois, "
            "à prendre avant les huit ans de l'enfant, dont deux mois non transférables indemnisés par la sécurité sociale "
            "à un niveau qui en facilite la prise par les deux parents. Le salarié informe l'employeur au moins un mois à "
            "l'avance des dates de début et de fin ; il peut demander à prendre ce congé de manière fractionnée ou à temps "
            "partiel. Après avoir consulté le salarié, l'employeur peut reporter le congé, par décision écrite et motivée, "
            "pour une durée raisonnable n'excédant pas six mois lorsque sa prise à la date demandée perturberait "
            "gravement le fonctionnement de l'entreprise.\n"
            "3. Tout salarié bénéficie de cinq jours ouvrables par an de congé d'aidant non rémunéré pour apporter des "
            "soins personnels à un proche souffrant d'une affection médicale grave, ainsi que d'un droit d'absence non "
            "rémunéré pour force majeure familiale urgente.\n"
            "4. À l'issue de ces congés, le salarié retrouve son emploi ou un emploi équivalent ; les droits acquis ou en "
            "cours d'acquisition au début du congé sont maintenus jusqu'à son terme.\n"
            "5. Tout autre congé pour événement familial ou convenance personnelle relève librement du contrat ou d'un "
            "accord d'entreprise."
        ),
        "sources_ue": ["32019L1158 (Directive (UE) 2019/1158, art. 4, 5, 6, 7, 8 et 10)"],
        "surtranspositions_supprimees": "Retour au plancher exact de la directive 2019/1158 avec toutes ses facultés d'allègement (ancienneté d'un an, report motivé, condition d'activité pour l'indemnisation) ; suppression des congés spéciaux nationaux.",
    },
    38: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 permettait de porter la période de référence à 12 mois « par accord d'entreprise OU pour des raisons objectives ». Or l'article 19 de la directive 2003/88 réserve ces 12 mois aux conventions collectives ou accords entre partenaires sociaux.",
        "texte": (
            "1. Sous réserve des articles 39 et 40, la durée moyenne du travail ne peut excéder quarante-huit heures par "
            "période de sept jours, heures supplémentaires comprises.\n"
            "2. Cette moyenne est calculée sur une période de référence de quatre mois, portée à six mois dans les activités "
            "mentionnées à l'article 50 et, par accord collectif conclu dans les conditions de l'article 3, paragraphe 4, "
            "à douze mois au plus pour des raisons objectives, techniques ou d'organisation du travail."
        ),
    },
    39: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Une dérogation individuelle (opt-out) n'est valable que si les conditions de l'article 22 § 1 c) à e) de la directive 2003/88 sont remplies : registre des intéressés à disposition des autorités, pouvoir de ces autorités de l'interdire ou de la limiter, transmission d'informations sur demande. La V1 ne prévoyait qu'une « liste simple ».",
        "texte": (
            "1. Conformément à l'article 22, paragraphe 1, de la directive 2003/88/CE, tout salarié majeur peut consentir par "
            "écrit, de manière libre et individuelle, à travailler au-delà de la moyenne de quarante-huit heures "
            "hebdomadaires, dans le respect des principes généraux de santé et de sécurité et des repos prévus aux "
            "articles 41 et 42.\n"
            "2. Aucun salarié ne peut subir de préjudice du fait qu'il refuse de donner son accord ou qu'il le révoque par "
            "écrit moyennant un préavis d'un mois.\n"
            "3. L'employeur tient à jour un registre des salariés ayant donné cet accord et des heures qu'ils accomplissent ; "
            "il le tient à la disposition de l'inspection du travail, qui peut, pour des raisons de sécurité ou de santé, "
            "interdire ou limiter le dépassement, et lui fournit sur demande toute information sur ces cas."
        ),
    },
    40: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La CJUE interprète strictement l'article 17 § 1 (Hälvä, C-175/16) : la dérogation suppose que le temps de travail ne soit ni mesuré ni prédéterminé, ou soit déterminé par le salarié lui-même, et elle doit respecter les principes généraux de santé et de sécurité. Une simple mention dans le contrat ne suffit pas. L'article 44 (décompte du temps) est logiquement exclu pour ces salariés.",
        "texte": (
            "Conformément à l'article 17, paragraphe 1, de la directive 2003/88/CE et dans le respect des principes généraux "
            "de protection de la sécurité et de la santé, les articles 38, 41, 42, 43 et 44 ne s'appliquent pas aux cadres "
            "dirigeants et autres personnes ayant un pouvoir de décision autonome, ni aux salariés dont la durée du temps "
            "de travail, en raison des caractéristiques de l'activité, n'est pas mesurée ou prédéterminée ou peut être "
            "déterminée par eux-mêmes. La qualification stipulée au contrat ne vaut que si elle correspond aux fonctions "
            "réellement exercées. Leur rémunération forfaitaire est librement convenue sans accord collectif préalable."
        ),
        "sources_const_juris": ["CJUE 26 juill. 2017, Hälvä, C-175/16 ; CJUE 14 oct. 2010, Union syndicale Solidaires Isère, C-428/09"],
    },
    43: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Il manquait l'article 8 b) de la directive 2003/88 : les travailleurs de nuit exposés à des risques particuliers ou à de fortes tensions physiques ou mentales ne travaillent pas plus de 8 heures sur 24 heures. Il s'agit d'un plafond absolu, et non d'une moyenne.",
        "texte": (
            "1. Est travailleur de nuit le salarié qui accomplit habituellement au moins trois heures de son temps de travail "
            "quotidien durant la période de nuit fixée entre vingt-trois heures et six heures.\n"
            "2. La durée normale du travail des travailleurs de nuit ne dépasse pas huit heures en moyenne par période de "
            "vingt-quatre heures, calculée sur une période de référence de quatre mois. Les travailleurs de nuit dont le "
            "travail comporte des risques particuliers ou des tensions physiques ou mentales importantes, identifiés par "
            "l'évaluation des risques, ne travaillent pas plus de huit heures au cours d'une période de vingt-quatre heures "
            "durant laquelle ils effectuent un travail de nuit.\n"
            "3. Les travailleurs de nuit bénéficient d'une évaluation gratuite de leur santé avant leur affectation puis à "
            "intervalles réguliers, et sont transférés sur un poste de jour disponible et approprié en cas de problème de "
            "santé lié au travail de nuit. Les contreparties éventuelles au travail de nuit sont librement fixées par le "
            "contrat ou par accord."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 2, 8, 9, 12 et 16 c))"],
    },
    44: {
        "type_v2": ["CORRECTION"],
        "motif_v2": "Le salarié qui a signé un opt-out (art. 39) reste soumis aux repos quotidien et hebdomadaire : son temps de travail doit donc être mesuré. La V1 ne visait que les salariés « soumis aux plafonds ».",
        "texte": (
            "Pour tout salarié auquel s'appliquent les articles 38 à 43, y compris celui qui a donné l'accord prévu à "
            "l'article 39, l'employeur met en place un moyen objectif, fiable et accessible permettant de mesurer le temps "
            "de travail journalier. Ce suivi peut être numérique, déclaratif ou auto-enregistré par le salarié, selon des "
            "modalités adaptées à la taille et à l'activité de l'entreprise."
        ),
    },
    45: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Une acquisition « au prorata du temps de présence » méconnaît la jurisprudence : le congé s'acquiert aussi pendant la maladie et la maternité (Schultz-Hoff, Merino Gómez), sans durée minimale d'emploi (BECTU), et il est payé à la rémunération normale (Williams). Le droit ne s'éteint en fin de période que si l'employeur a mis le salarié en mesure de prendre ses congés (Kreuziger C-619/16, Max-Planck C-684/16). L'indemnité compensatrice est aussi due en cas de décès (Bauer C-569/16).",
        "texte": (
            "1. Tout salarié bénéficie d'un congé annuel payé d'au moins quatre semaines par année de travail, acquis dès "
            "le début de la relation de travail au prorata de sa durée ; les périodes de congé de maternité ou de paternité "
            "et d'arrêt pour maladie ou accident sont assimilées à du travail pour cette acquisition, dans la limite de "
            "l'article 46. Pendant le congé, le salarié perçoit sa rémunération normale. Ce congé minimal ne peut être "
            "remplacé par une indemnité financière, sauf en cas de fin de la relation de travail, y compris par décès du "
            "salarié.\n"
            "2. Le droit au congé de l'année ne s'éteint à la fin de la période de prise que si l'employeur a mis le salarié "
            "en mesure de l'exercer, en l'informant en temps utile et avec précision du solde de ses congés et du risque de "
            "les perdre.\n"
            "3. Tout droit à congé supplémentaire au-delà de quatre semaines est librement fixé par le contrat de travail "
            "ou par accord d'entreprise, y compris quant à sa monétisation éventuelle."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 7) ; Charte DFUE art. 31 § 2"],
        "sources_const_juris": [
            "CJUE C-173/99 (BECTU) ; C-342/01 (Merino Gómez) ; C-155/10 (Williams)",
            "CJUE C-619/16 (Kreuziger) ; C-684/16 (Max-Planck) ; C-569/16 (Bauer)",
        ],
    },
    48: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Les limites applicables aux enfants autorisés à effectuer des travaux légers (dir. 94/33 art. 8 § 1, 9 § 1 a) et 10 § 1 a)) manquaient : la V1 ne traitait que des adolescents de 15 à 18 ans.",
        "texte": (
            "1. La durée du travail des adolescents âgés de quinze à dix-huit ans qui ne sont plus soumis à l'obligation "
            "scolaire ne peut excéder huit heures par jour et quarante heures par semaine. Ils bénéficient d'une pause de "
            "trente minutes au-delà de quatre heures trente de travail, d'un repos quotidien de douze heures consécutives et "
            "d'un repos hebdomadaire de deux jours, si possible consécutifs. Le travail entre vingt-deux heures et six "
            "heures leur est interdit, sous réserve des dérogations prévues aux articles 9 et 10 de la directive 94/33/CE.\n"
            "2. Les enfants admis à effectuer des travaux légers en application de l'article 6 ne peuvent travailler plus de "
            "deux heures par jour d'école et douze heures par semaine en période scolaire, ni plus de sept heures par jour "
            "et trente-cinq heures par semaine hors période scolaire ; ils ne travaillent pas entre vingt heures et six "
            "heures et bénéficient d'un repos quotidien de quatorze heures consécutives."
        ),
        "sources_ue": ["31994L0033 (Directive 94/33/CE, art. 8, 9, 10 et 12)"],
    },
    49: {
        "type_v2": ["CORRECTION"],
        "motif_v2": "Le critère de la CJUE (C-344/19 et C-580/19) est que les contraintes de l'astreinte n'affectent pas « objectivement et très significativement » la faculté de gérer librement son temps. La V2 reprend cette formule exacte, plus sûre devant le juge que « liberté réelle ».",
        "texte": (
            "Les périodes d'astreinte durant lesquelles les contraintes imposées au salarié n'affectent pas objectivement et "
            "très significativement sa faculté de gérer librement son temps et de se consacrer à ses propres intérêts ne "
            "constituent pas du temps de travail, hormis les temps d'intervention. Leur contrepartie financière ou en repos "
            "est librement fixée par le contrat ou par accord."
        ),
        "sources_const_juris": ["CJUE 9 mars 2021, Radiotelevizija Slovenija, C-344/19 ; CJUE 9 mars 2021, Stadt Offenbach am Main, C-580/19"],
    },
    50: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "L'article 17 § 3 de la directive 2003/88 permet de déroger par la loi ou par convention collective, et non « par contrat ». La V2 précise aussi les activités visées et l'alternative de la « protection appropriée » (art. 17 § 2). L'article 18 permet en outre de déroger dans toute activité par accord collectif.",
        "texte": (
            "1. Dans les activités mentionnées à l'article 17, paragraphes 3 et 4, de la directive 2003/88/CE (éloignement "
            "entre domicile et lieu de travail, garde et surveillance, continuité du service ou de la production, notamment "
            "dans la santé, l'énergie, les transports, l'agriculture, la presse et la recherche, surcroît prévisible "
            "d'activité dans l'agriculture, le tourisme et les services postaux, travail posté et fractionné), il peut être "
            "dérogé aux articles 41, 42 et 43 et à la période de référence de l'article 38.\n"
            "2. Dans toute activité, les mêmes dérogations peuvent être prévues par un accord collectif conclu dans les "
            "conditions de l'article 3, paragraphe 4.\n"
            "3. Les salariés concernés bénéficient de périodes équivalentes de repos compensateur ou, dans des cas "
            "exceptionnels où cela n'est pas possible pour des raisons objectives, d'une protection appropriée."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 17 § 2, 3 et 4, et art. 18)"],
        "surtranspositions_supprimees": "Dérogations UE activées directement par la loi dans les secteurs visés, sans décret ni autorisation DREETS ; ailleurs par simple accord collectif.",
    },
    51: {
        "type_v2": ["CONFORMITE_UE", "CORRECTION"],
        "motif_v2": "La V1 se fondait sur l'article 1er § 3 de la directive 2022/2041 ; la dispense de salaire minimum légal figure en réalité au § 4 a), et seulement « lorsque la formation des salaires est assurée exclusivement par voie de conventions collectives ». Si le taux de couverture conventionnelle passe sous 80 % (ce qui est probable après la fin de l'extension des branches, art. 93), l'article 4 § 2 oblige l'État à adopter un cadre et un plan d'action. Cet article 4 a été maintenu par l'arrêt CJUE C-19/23 du 11 novembre 2025, qui n'a annulé qu'une partie de l'article 5.",
        "texte": (
            "1. Conformément à l'article 153, paragraphe 5, du traité sur le fonctionnement de l'Union européenne et à "
            "l'article 1er, paragraphe 4, de la directive (UE) 2022/2041, le montant, la structure et l'évolution de la "
            "rémunération sont librement fixés par le contrat de travail ou par accord collectif, dans le seul respect des "
            "articles 7, 9 et 10.\n"
            "2. Il n'existe aucun salaire minimum légal ni aucune indexation légale automatique des salaires : la formation "
            "des salaires minimaux relève exclusivement des conventions collectives.\n"
            "3. Lorsque le taux de couverture des négociations collectives est inférieur à 80 %, l'État établit, après "
            "consultation des partenaires sociaux, un cadre propice à la négociation collective et un plan d'action pour la "
            "promouvoir, réexaminé au moins tous les cinq ans et notifié à la Commission européenne."
        ),
        "sources_ue": [
            "32022L2041 (Directive (UE) 2022/2041, art. 1 § 4 a) et art. 4 § 2) ; Art. 153 § 5 TFUE",
            "CJUE gde ch. 11 nov. 2025, Danemark c/ Parlement et Conseil, C-19/23 (annulation partielle limitée à l'art. 5)",
        ],
        "sources_const_juris": ["Modèles danois, suédois, autrichien, italien et finlandais (aucun salaire minimum légal)"],
        "surtranspositions_supprimees": "Suppression du SMIC légal ; seule subsiste l'obligation, à la charge de l'État et non des employeurs, de promouvoir la négociation collective si la couverture est inférieure à 80 %.",
    },
    55: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 omettait deux obligations de la directive 2008/94/CE : le financement de l'institution de garantie par les employeurs, sauf prise en charge publique (art. 5), et la protection des droits à retraite professionnelle complémentaire en cas d'insolvabilité (art. 8, CJUE Hampshire C-17/17).",
        "texte": (
            "1. Conformément à la directive 2008/94/CE, une institution de garantie, financée par les employeurs sauf prise "
            "en charge publique et dont le patrimoine est indépendant de celui des employeurs, assure le paiement des "
            "créances salariales impayées résultant d'une procédure collective d'insolvabilité. La garantie couvre au "
            "minimum la rémunération des trois derniers mois de la relation de travail précédant ou suivant la date de "
            "survenance de l'insolvabilité, dans la limite d'un plafond socialement compatible fixé par décret.\n"
            "2. Les droits acquis ou en cours d'acquisition des salariés et anciens salariés au titre des régimes "
            "complémentaires de retraite professionnels sont protégés en cas d'insolvabilité de l'employeur dans les "
            "conditions de l'article 8 de la directive précitée."
        ),
        "sources_ue": ["32008L0094 (Directive 2008/94/CE, art. 3, 4, 5 et 8)", "CJUE 6 sept. 2018, Hampshire, C-17/17"],
    },
    57: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Il manquait l'article 4 § 2 de la directive 2001/23/CE : lorsque le contrat est rompu parce que le transfert entraîne une modification substantielle des conditions de travail au détriment du salarié, la rupture est imputée à l'employeur.",
        "texte": (
            "1. Après le transfert, le cessionnaire maintient les conditions convenues par accord collectif jusqu'à la date "
            "de résiliation ou d'expiration dudit accord, ou jusqu'à l'entrée en vigueur d'un nouvel accord, sans que cette "
            "durée de maintien puisse être inférieure à un an.\n"
            "2. Le transfert ne constitue pas en lui-même un motif de licenciement ; il ne fait pas obstacle aux licenciements "
            "pouvant intervenir pour des raisons économiques, techniques ou d'organisation impliquant des changements sur le "
            "plan de l'emploi.\n"
            "3. Si le contrat est rompu parce que le transfert entraîne une modification substantielle des conditions de "
            "travail au détriment du salarié, la rupture est considérée comme intervenue du fait de l'employeur."
        ),
        "sources_ue": ["32001L0023 (Directive 2001/23/CE, art. 3 § 3 et art. 4 § 1 et 2)"],
    },
    58: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "Selon l'article 5 § 2 de la directive 2001/23, les conditions de travail ne peuvent être modifiées dans une procédure d'insolvabilité que par accord avec les représentants des travailleurs ; les dettes ne sont écartées que si elles sont couvertes par une garantie au moins équivalente à celle de la directive 2008/94. La V2 exploite en revanche pleinement l'article 5 § 1 : en liquidation, les articles 56 et 57 ne s'appliquent pas.",
        "texte": (
            "1. Lorsque le cédant fait l'objet d'une procédure de liquidation judiciaire ouverte sous le contrôle d'une "
            "autorité publique, les articles 56 et 57 ne s'appliquent pas, sauf accord du cessionnaire.\n"
            "2. Dans les autres procédures collectives d'insolvabilité ouvertes sous le contrôle d'une autorité publique, "
            "les dettes du cédant nées avant le transfert et couvertes par la garantie de l'article 55 ne sont pas "
            "transférées au cessionnaire, et les conditions de travail peuvent être modifiées par accord entre le "
            "cessionnaire ou le cédant et les représentants des travailleurs, en vue de préserver l'emploi en assurant la "
            "survie de l'entreprise."
        ),
        "sources_ue": ["32001L0023 (Directive 2001/23/CE, art. 5 § 1 et § 2)"],
    },
    59: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "L'article 7 de la directive 2001/23 impose d'informer sur les conséquences sociales et les mesures envisagées, et de consulter les représentants sur ces mesures en vue d'aboutir à un accord (art. 7 § 2). La V1 se limitait à l'information.",
        "texte": (
            "1. Le cédant et le cessionnaire informent en temps utile avant la réalisation du transfert les représentants des "
            "travailleurs ou, à défaut, directement les salariés concernés, de la date, des motifs et des conséquences "
            "juridiques, économiques et sociales du transfert ainsi que des mesures envisagées à leur égard.\n"
            "2. Lorsque des mesures sont envisagées à l'égard des salariés, le cédant ou le cessionnaire qui les envisage "
            "consulte en temps utile les représentants des travailleurs, s'il en existe, sur ces mesures en vue d'aboutir à "
            "un accord."
        ),
        "sources_ue": ["32001L0023 (Directive 2001/23/CE, art. 7 § 1, 2, 5 et 6)"],
    },
    60: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "L'article 21 de la directive 2023/970 impose un délai de prescription d'au moins trois ans pour les actions en égalité de rémunération. Par ailleurs, un délai relatif aux congés payés ne peut courir tant que l'employeur n'a pas mis le salarié en mesure de les prendre (CJUE C-120/21, 22 sept. 2022).",
        "texte": (
            "1. Toute action portant sur l'exécution du contrat de travail se prescrit par deux ans à compter du jour où le titulaire du droit a connu ou aurait dû connaître les faits lui permettant de l'exercer. L'action en paiement ou en répétition du salaire se prescrit par trois ans à compter du même jour. Elle peut porter sur les sommes dues au titre des trois dernières années ou, si le contrat est rompu, des trois années précédant la rupture.\n"
            "2. Par exception, l'action relative à l'égalité de rémunération se prescrit par trois ans à compter du même "
            "jour, et le délai relatif au congé annuel payé ne court qu'à compter de l'information prévue à l'article 45, "
            "paragraphe 2."
        ),
        "sources_ue": ["32023L0970 (Directive (UE) 2023/970, art. 21)", "CJUE 22 sept. 2022, LB, C-120/21"],
        "surtranspositions_supprimees": "Délai court unique de deux ans, sauf les deux exceptions imposées par le droit de l'UE.",
    },
    65: {
        "type_v2": ["CORRECTION", "CONFORMITE_UE"],
        "motif_v2": "Erreur de date : la fenêtre de dénonciation de la convention OIT n° 158 se calcule à partir de son entrée en vigueur initiale (23 novembre 1985), pas de la ratification française. La fenêtre 2025-2026 s'est fermée le 23 novembre 2026 ; la prochaine court du 23 novembre 2035 au 23 novembre 2036. Par ailleurs, même sans obligation générale de motiver, les directives 2019/1152 (art. 18 § 2), 2019/1158 (art. 12 § 2) et 92/85 (art. 10) obligent l'employeur à justifier par écrit le licenciement lorsque le salarié se prévaut d'un droit protégé.",
        "texte": (
            "1. Tant que la convention n° 158 de l'Organisation internationale du travail demeure en vigueur à l'égard de la "
            "République française, la lettre de résiliation émanant de l'employeur énonce de manière sommaire un motif "
            "objectif lié à l'aptitude, à la conduite du salarié ou aux nécessités de fonctionnement ou de réorganisation de "
            "l'entreprise. Le juge vérifie la réalité et le caractère objectif de ce motif, sans pouvoir apprécier "
            "l'opportunité des choix de gestion de l'employeur.\n"
            "2. À compter de la prise d'effet d'une éventuelle dénonciation de ladite convention, possible au cours de la "
            "période du 23 novembre 2035 au 23 novembre 2036 en vertu de l'article 17 de ladite convention et "
            "effective un an après son enregistrement, la résiliation unilatérale s'exerce sans obligation de motif, sous la réserve des nullités de "
            "l'article 66.\n"
            "3. En toute hypothèse, le salarié qui estime avoir été licencié en raison de l'exercice d'un droit dont la "
            "violation est sanctionnée de nullité par l'article 66 peut demander à l'employeur les motifs du licenciement, "
            "que celui-ci lui fournit par écrit dans un délai de quinze jours."
        ),
        "sources_ue": [
            "CJUE 5 févr. 2015, Poclava, C-117/14",
            "32019L1152 (Directive (UE) 2019/1152, art. 18 § 2)",
            "32019L1158 (Directive (UE) 2019/1158, art. 12 § 2)",
        ],
        "sources_const_juris": [
            "Convention OIT n° 158 (entrée en vigueur le 23 nov. 1985 ; ratifiée par la France le 16 mars 1989), art. 4, 9, 10 et 17",
            "Cass. Ass. plén. 11 mai 2022 (conventionnalité du barème)",
        ],
        "surtranspositions_supprimees": "Suppression du contrôle d'opportunité économique ; motivation à la demande limitée aux cas exigés par le droit de l'UE ; transition vers la résiliation sans motif après la prochaine fenêtre de dénonciation de la C158 (2035-2036).",
    },
    66: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La liste « fermée » de la V1 omettait des protections imposées par le droit de l'Union : le licenciement pour exercice des droits des directives 2019/1152 (art. 18), 2019/1158 (art. 12) et 2024/2831 (art. 23) ; le refus d'un passage à temps partiel (dir. 97/81 cl. 5 § 2) ; le refus d'un opt-out (dir. 2003/88 art. 22 § 1 b) ; le droit de retrait et les fonctions de sécurité (dir. 89/391 art. 7 § 2, 8 § 4 et 11 § 4) ; les mandats de représentant (dir. 2002/14 art. 7, 2009/38 art. 10) ; les rétorsions en matière d'égalité (dir. 2023/970 art. 25). Le renvoi à l'article 88 était ainsi incomplet.",
        "texte": (
            "Est nul tout licenciement prononcé en violation :\n"
            "a) de l'interdiction des discriminations, du harcèlement et des rétorsions, ou de l'égalité de rémunération "
            "(articles 7, 9, 10 et 11) ;\n"
            "b) de la protection de la grossesse et de la maternité (article 35), ou en raison de la demande ou de la prise "
            "d'un congé familial ou d'une formule souple de travail (articles 30 et 36) ;\n"
            "c) de la protection des lanceurs d'alerte (article 12) ;\n"
            "d) de l'article 57, paragraphe 2, lorsque le licenciement est motivé par le transfert lui-même ;\n"
            "e) de l'exercice licite du droit de grève, de la liberté syndicale ou d'un mandat de représentant des "
            "travailleurs (articles 14, 15 et 85 à 90) ;\n"
            "f) en raison de l'exercice des droits prévus aux articles 2, 20 à 24 et 39, du refus d'un passage à temps "
            "partiel ou à temps plein (article 28) ou de l'exercice de fonctions de sécurité ou du droit de retrait "
            "(articles 79 et 81)."
        ),
        "sources_ue": [
            "32000L0078 ; 32000L0043 ; 32006L0054 ; 32023L0970 (art. 25)",
            "31992L0085 (art. 10) ; 32019L1158 (art. 12) ; 32019L1152 (art. 18) ; 32024L2831 (art. 23)",
            "32019L1937 (art. 19) ; 32001L0023 (art. 4) ; 32002L0014 (art. 7) ; 32009L0038 (art. 10)",
            "31997L0081 (clause 5 § 2) ; 32003L0088 (art. 22 § 1 b)) ; 31989L0391 (art. 7, 8 et 11)",
        ],
        "surtranspositions_supprimees": "Liste fermée et prévisible correspondant exactement aux protections exigées par le droit de l'UE et la Constitution, rien de plus.",
    },
    67: {
        "type_v2": ["CONFORMITE_UE"],
        "titre": "Réparation des litiges de rupture (intégrale en cas de nullité, barème plafonné sinon)",
        "motif_v2": "Le plafond de 12 mois appliqué aux nullités pour discrimination est contraire à l'article 18 de la directive 2006/54 et à l'article 16 § 4 de la directive 2023/970, qui interdisent tout plafond fixé a priori (CJUE Marshall II, C-271/91). En cas de nullité, la réparation devient intégrale et sans plafond. Le plancher de 3 mois de la V1 est supprimé, la directive n'en exigeant aucun (CJUE Arjona Camacho, C-407/14).",
        "texte": (
            "1. En cas de nullité prononcée sur le fondement de l'article 66, le salarié obtient, à son choix, sa "
            "réintégration ou la réparation intégrale de son préjudice, sans plafond, comprenant le cas échéant les "
            "rémunérations perdues.\n"
            "2. Hors les cas de nullité de l'article 66, tout litige relatif à la régularité ou au motif d'une résiliation "
            "relevant de l'article 65, paragraphe 1, ne peut donner lieu qu'à une indemnité maximale d'un demi-mois de "
            "salaire par année d'ancienneté, plafonnée à six mois de salaire brut, à l'exclusion de tout cumul de dommages "
            "et intérêts distincts."
        ),
        "sources_ue": [
            "32006L0054 (Directive 2006/54/CE, art. 18) ; 32023L0970 (Directive (UE) 2023/970, art. 16 § 4)",
            "32000L0078 (art. 17) ; 32000L0043 (art. 15)",
            "CJUE 2 août 1993, Marshall II, C-271/91 ; CJUE 17 déc. 2015, Arjona Camacho, C-407/14",
        ],
        "surtranspositions_supprimees": "Barème plafonné à 6 mois hors nullité ; suppression du plancher de 6 mois de l'ex-L1235-3-1 en cas de nullité.",
    },
    69: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Pour que la mise à la retraite d'office soit admise au titre de l'article 6 de la directive 2000/78, le législateur doit énoncer l'objectif légitime de politique de l'emploi qu'elle poursuit (CJUE Palacios de la Villa, Rosenbladt C-45/09). La V1 ne le faisait pas.",
        "texte": (
            "Le salarié peut librement quitter l'entreprise pour faire valoir ses droits à la retraite moyennant le préavis "
            "de l'article 62. L'employeur peut mettre fin au contrat du salarié qui a atteint l'âge lui ouvrant droit à une "
            "pension de retraite à taux plein. Cette faculté, qui poursuit l'objectif de politique de l'emploi consistant à "
            "favoriser l'accès des jeunes à l'emploi et une répartition équilibrée des emplois entre les générations, ne "
            "constitue pas une discrimination au sens de l'article 7."
        ),
        "sources_ue": ["32000L0078 (Directive 2000/78/CE, art. 6 § 1)", "CJUE C-411/05 (Palacios de la Villa) ; CJUE C-45/09 (Rosenbladt)"],
    },
    71: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Il manquait la règle d'assimilation du dernier alinéa de l'article 1er § 1 de la directive 98/59 : les autres cessations du contrat à l'initiative de l'employeur pour motif non inhérent à la personne comptent dans le seuil dès lors qu'il y a au moins cinq licenciements (CJUE Pujante Rivera, C-422/14). Sans cette règle, les seuils seraient contournés.",
        "texte": (
            "1. Les dispositions du présent Titre s'appliquent exclusivement aux licenciements envisagés pour un ou plusieurs "
            "motifs non inhérents à la personne des salariés lorsque le nombre de licenciements sur une période de trente "
            "jours est au moins égal à : a) dix salariés dans les établissements employant habituellement de vingt et un à "
            "quatre-vingt-dix-neuf salariés ; b) dix pour cent de l'effectif dans les établissements employant de cent à "
            "deux cent quatre-vingt-dix-neuf salariés ; c) trente salariés dans les établissements employant au moins trois "
            "cents salariés.\n"
            "2. Pour ce calcul, sont assimilées aux licenciements les cessations du contrat intervenues à l'initiative de "
            "l'employeur pour un ou plusieurs motifs non inhérents à la personne du salarié, à condition que les "
            "licenciements soient au moins au nombre de cinq. Le présent Titre ne s'applique pas aux contrats à durée "
            "déterminée arrivant à leur terme.\n"
            "3. Tout licenciement en deçà de ces seuils relève exclusivement des règles simples du Titre I."
        ),
        "sources_ue": ["31998L0059 (Directive 98/59/CE, art. 1 § 1 et § 2 a))", "CJUE 11 nov. 2015, Pujante Rivera, C-422/14"],
    },
    72: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Trois obligations de l'article 2 de la directive 98/59 manquaient : consulter « en vue d'aboutir à un accord », porter la consultation au moins sur les moyens d'éviter ou de réduire les licenciements et d'en atténuer les conséquences, communiquer la méthode de calcul des indemnités extra-légales. Surtout, faute de représentants (cas fréquent sous 50 salariés), la V1 ne permettait aucune consultation : or l'État doit organiser la désignation de représentants (CJUE Commission c/ Royaume-Uni, C-383/92).",
        "texte": (
            "1. Lorsque les seuils de l'article 71 sont atteints, l'employeur consulte en temps utile les représentants des "
            "travailleurs en vue d'aboutir à un accord. La consultation porte au moins sur les possibilités d'éviter ou de "
            "réduire les licenciements et d'en atténuer les conséquences par des mesures sociales d'accompagnement visant "
            "notamment le reclassement ou la reconversion des salariés licenciés.\n"
            "2. L'employeur leur communique par écrit les motifs du projet, le nombre et les catégories de salariés à "
            "licencier, le nombre et les catégories de salariés habituellement employés, la période envisagée, les critères "
            "de choix des salariés et la méthode de calcul de toute indemnité de licenciement non prévue par la loi.\n"
            "3. À défaut de représentants des travailleurs dans l'établissement, l'employeur invite les salariés à désigner, "
            "par un vote simple, des représentants pour la seule durée de cette consultation.\n"
            "4. Aucun plan de sauvegarde de l'emploi, aucune expertise financée obligatoirement par l'employeur, aucune "
            "obligation de recherche de repreneur ni aucun congé de reclassement légal ne sont imposés."
        ),
        "sources_ue": ["31998L0059 (Directive 98/59/CE, art. 2)", "CJUE 8 juin 1994, Commission c/ Royaume-Uni, C-383/92"],
    },
    73: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "L'article 3 de la directive 98/59 exige que la notification contienne les informations utiles et que les représentants puissent adresser leurs observations à l'autorité.",
        "texte": (
            "L'employeur notifie par voie électronique tout projet de licenciement collectif relevant de l'article 71 à "
            "l'autorité administrative compétente, avec les informations prévues à l'article 72, paragraphe 2, et un état de "
            "la consultation ; il en adresse copie aux représentants des travailleurs, qui peuvent faire part de leurs "
            "observations à l'autorité. Les licenciements prennent effet au plus tôt trente jours après cette notification, "
            "conformément à l'article 4 de la directive 98/59/CE. Aucune décision d'homologation ou de validation "
            "administrative n'est requise."
        ),
    },
    74: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "L'article 4 § 2 de la directive 98/59 oblige l'autorité à mettre à profit le délai de 30 jours pour rechercher des solutions. La V1 la cantonnait à « s'assurer de la réception ». Elle reste dépourvue de tout pouvoir d'autorisation ou de veto.",
        "texte": (
            "L'autorité administrative destinataire de la notification prévue à l'article 73 met à profit le délai de trente "
            "jours pour rechercher des solutions aux problèmes posés par les licenciements envisagés. Elle ne peut ni "
            "apprécier la légitimité économique du projet, ni suspendre, interdire ou annuler la réorganisation de "
            "l'entreprise."
        ),
        "sources_ue": ["31998L0059 (Directive 98/59/CE, art. 4 § 2 — recherche de solutions, aucun pouvoir d'autorisation)"],
    },
    77: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 limitait l'obligation de prévention à la « santé physique ». La directive 89/391 vise « la sécurité et la santé » dans tous les aspects liés au travail, y compris l'organisation du travail et les relations sociales (art. 6 § 2 g) : la santé mentale est donc couverte. Les principes généraux de prévention de l'article 6 § 2 manquaient aussi. L'exonération reprend désormais exactement les termes de l'article 5 § 4.",
        "texte": (
            "1. Conformément aux articles 5 et 6 de la directive-cadre 89/391/CEE, l'employeur prend les mesures "
            "raisonnables et proportionnées nécessaires pour assurer la sécurité et protéger la santé physique et mentale des "
            "travailleurs dans tous les aspects liés au travail, selon les principes suivants : éviter les risques ; évaluer "
            "ceux qui ne peuvent être évités ; les combattre à la source ; adapter le travail à l'homme ; tenir compte de "
            "l'évolution de la technique ; remplacer ce qui est dangereux par ce qui l'est moins ; planifier la prévention en "
            "y intégrant l'organisation du travail et les relations sociales ; donner la priorité aux mesures de protection "
            "collective ; donner les instructions appropriées.\n"
            "2. Cette obligation est une obligation de moyens : la responsabilité de l'employeur est exclue lorsqu'il "
            "démontre avoir mis en œuvre les mesures de prévention adaptées aux risques connus, ou lorsque le dommage résulte "
            "de circonstances étrangères à l'employeur, anormales et imprévisibles, ou d'événements exceptionnels dont les "
            "conséquences n'auraient pu être évitées malgré toute la diligence déployée."
        ),
        "sources_ue": [
            "31989L0391 (Directive 89/391/CEE, art. 5 § 1, art. 5 § 4 et art. 6 § 2)",
            "CJUE 14 juin 2007, Commission c/ Royaume-Uni, C-127/05 (clause « raisonnablement praticable » admise)",
        ],
    },
    78: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La V1 abrogeait toute conservation pendant 40 ans. Or les listes et dossiers d'exposition aux agents cancérigènes et à l'amiante doivent être conservés au moins 40 ans (dir. 2004/37 art. 12 et 15, dir. 2009/148 art. 18 et 19), et ceux relatifs aux agents biologiques selon la directive 2000/54. Il manquait aussi la liste des accidents du travail de plus de trois jours (dir. 89/391 art. 9 § 1 c)). Seule l'obligation française de dépôt sur un portail est abrogée.",
        "texte": (
            "1. L'employeur dispose d'une évaluation écrite des risques, y compris ceux concernant les groupes de travailleurs "
            "exposés à des risques particuliers, et détermine les mesures de protection à prendre ; il la met à jour lors de "
            "tout changement important des procédés, des équipements ou de l'organisation. Dans les entreprises de moins de "
            "cinquante salariés, une fiche sommaire suffit.\n"
            "2. Il tient la liste des accidents du travail ayant entraîné une incapacité de travail de plus de trois jours.\n"
            "3. Seuls les listes et dossiers d'exposition exigés par le droit de l'Union pour les agents cancérigènes, "
            "mutagènes ou reprotoxiques, l'amiante et les agents biologiques sont conservés, pendant la durée qu'il prescrit, "
            "soit au moins quarante ans après la fin de l'exposition pour les deux premières catégories. L'obligation "
            "générale de dépôt et d'archivage de l'évaluation des risques sur un portail administratif est abrogée."
        ),
        "sources_ue": [
            "31989L0391 (Directive 89/391/CEE, art. 9 § 1 et § 2)",
            "32004L0037 (Directive 2004/37/CE, art. 12 et 15)",
            "32009L0148 (Directive 2009/148/CE, art. 18 et 19)",
            "Directive 2000/54/CE (agents biologiques), art. 11",
        ],
        "surtranspositions_supprimees": "Fin du DUERP sur portail et du PAPRIPACT ; fiche sommaire sous 50 salariés (art. 9 § 2) ; archivage de 40 ans limité aux expositions exigées par les directives.",
    },
    79: {
        "type_v2": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v2": "La V1 omettait trois obligations de la directive 89/391 : désigner des salariés compétents ou faire appel à des services extérieurs (art. 7), organiser les premiers secours, la lutte contre l'incendie et l'évacuation (art. 8), consulter les travailleurs sur la sécurité (art. 11, applicable aussi sous 50 salariés). Elle omettait aussi l'information préalable des salariés en CDD et des intérimaires (dir. 91/383). En contrepartie, la V2 utilise l'article 7 § 7 : sous 50 salariés, l'employeur compétent peut assurer lui-même la prévention, sans service extérieur obligatoire.",
        "texte": (
            "1. L'employeur désigne un ou plusieurs salariés compétents pour s'occuper des activités de protection et de "
            "prévention des risques ou, à défaut de compétences suffisantes dans l'entreprise, fait appel à des personnes ou "
            "services extérieurs compétents de son choix ; dans les entreprises de moins de cinquante salariés, il peut "
            "assurer lui-même ces fonctions s'il en a les capacités. Il prend les mesures de premiers secours, de lutte contre "
            "l'incendie et d'évacuation adaptées à l'entreprise et désigne les salariés chargés de les mettre en œuvre.\n"
            "2. L'employeur informe les salariés, y compris ceux en contrat à durée déterminée et les intérimaires avant leur "
            "prise de poste, des risques de leur poste et des mesures de prévention ; il leur dispense une formation pratique "
            "à la sécurité lors de l'embauche, d'un changement de poste ou de l'introduction d'un nouvel équipement ou d'une "
            "nouvelle technologie, pendant le temps de travail et sans frais pour eux, et fournit gratuitement les "
            "équipements de protection individuelle nécessaires.\n"
            "3. L'employeur consulte les salariés ou, lorsqu'il en existe, leurs représentants, sur les mesures pouvant "
            "affecter sensiblement la sécurité et la santé, sur la désignation des salariés compétents et des services "
            "extérieurs et sur la formation à la sécurité. Les salariés et représentants exerçant des fonctions en matière "
            "de sécurité disposent d'un temps suffisant rémunéré et ne peuvent subir de préjudice de ce fait."
        ),
        "titre": "Organisation de la prévention, information, formation, équipements et consultation",
        "sources_ue": [
            "31989L0391 (Directive 89/391/CEE, art. 6 § 5, 7, 8, 10, 11 et 12)",
            "31991L0383 (Directive 91/383/CEE, art. 3 et 4)",
        ],
        "surtranspositions_supprimees": "Pas d'adhésion obligatoire à un service extérieur : l'employeur compétent assure lui-même la prévention sous 50 salariés ; consultation directe des salariés sans instance dans les PME.",
    },
    81: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Il manquait l'article 8 § 5 de la directive 89/391 : le salarié qui prend des mesures appropriées face à un danger grave et immédiat, en l'absence de sa hiérarchie, ne peut subir de préjudice, sauf imprudence ou négligence grave.",
        "texte": (
            "1. Un salarié qui, en présence d'un danger grave, immédiat et ne pouvant être évité, s'éloigne de son poste de "
            "travail ne peut en subir aucun préjudice et doit être protégé contre toute conséquence dommageable et "
            "injustifiée, sauf négligence grave ou exercice manifestement abusif.\n"
            "2. Le salarié qui, en cas de danger grave et immédiat pour sa sécurité ou celle d'autrui et en l'absence de son "
            "supérieur hiérarchique, prend les mesures appropriées pour en éviter les conséquences ne peut subir de "
            "préjudice de ce fait, sauf imprudence ou négligence grave."
        ),
        "sources_ue": ["31989L0391 (Directive 89/391/CEE, art. 8 § 4 et § 5)"],
    },
    82: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Une directive ne crée pas par elle-même d'obligation à la charge des particuliers (CJUE Marshall, Faccini Dori). La loi doit donc rendre applicables les obligations des directives particulières et fixer les choix nationaux qu'elles laissent ouverts. Par ailleurs, la « présomption de conformité » attachée aux normes harmonisées relève du droit des produits (machines, EPI) et non des obligations de l'employeur : la V2 la ramène à une présomption simple. Elle ajoute les rayonnements ionisants (dir. 2013/59/Euratom), qui manquaient.",
        "texte": (
            "1. Les obligations que les directives particulières adoptées en vertu de l'article 16 de la directive "
            "89/391/CEE et la directive 2013/59/Euratom mettent à la charge des employeurs (lieux de travail, équipements de "
            "travail, équipements de protection individuelle, manutention de charges, écrans de visualisation, signalisation, "
            "agents chimiques, cancérigènes, mutagènes ou reprotoxiques, agents biologiques, amiante, bruit, vibrations, "
            "champs électromagnétiques, rayonnements optiques et ionisants, atmosphères explosives, chantiers temporaires ou "
            "mobiles, industries extractives, navires de pêche, prévention des blessures par objets tranchants) "
            "s'appliquent comme dispositions du présent code dans leur rédaction en vigueur. Un décret fixe les valeurs "
            "limites et les choix que ces directives laissent aux États membres, sans pouvoir ajouter d'obligation qu'elles "
            "n'imposent pas.\n"
            "2. Le respect d'une norme européenne harmonisée ou d'une norme internationale pertinente est présumé, sauf "
            "preuve contraire, satisfaire aux exigences techniques qu'elle couvre."
        ),
        "sources_ue": [
            "31989L0391 (Directive 89/391/CEE, art. 16 et directives particulières)",
            "32004L0037 ; 32009L0148 ; Directive 2013/59/Euratom",
            "CJUE 26 févr. 1986, Marshall, 152/84 ; CJUE 14 juill. 1994, Faccini Dori, C-91/92",
        ],
        "surtranspositions_supprimees": "Suppression de plus de 2 200 articles réglementaires français ; le décret ne peut que reprendre les choix laissés aux États membres, sans rien ajouter (interdiction de surtransposer).",
    },
    83: {
        "type_v2": ["CORRECTION"],
        "motif_v2": "La V2 reprend la formule exacte de l'article 14 § 2 de la directive 89/391 : tout salarié qui le souhaite peut bénéficier d'une surveillance de santé à intervalles réguliers.",
        "texte": (
            "Conformément à l'article 14 de la directive 89/391/CEE, une surveillance de santé appropriée n'est obligatoire "
            "que pour les travailleurs exposés à des risques spécifiques identifiés par l'évaluation des risques ou visés par "
            "les directives particulières, et pour les travailleurs de nuit dans les conditions de l'article 43 ; tout "
            "salarié qui le souhaite peut en outre en bénéficier à intervalles réguliers. Elle peut être assurée par tout "
            "médecin agréé. L'affiliation obligatoire et les cotisations forfaitaires aux services de prévention et de santé "
            "au travail interentreprises pour les postes sans risque particulier sont supprimées."
        ),
    },
    84: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "L'article 6 § 2 de la directive 94/33 impose une évaluation des risques spécifiques aux jeunes avant leur prise de poste. La V1 l'omettait.",
        "texte": (
            "Avant d'affecter un jeune de moins de dix-huit ans, l'employeur évalue les risques spécifiques que présente le "
            "poste pour lui. Les jeunes de moins de dix-huit ans et les salariées enceintes ou allaitantes ne peuvent être "
            "affectés aux travaux objectivement dangereux listés aux annexes des directives 94/33/CE et 92/85/CEE, sauf "
            "dérogation encadrée indispensable à la formation professionnelle des adolescents sous la surveillance d'une "
            "personne compétente."
        ),
        "sources_ue": ["31994L0033 (Directive 94/33/CE, art. 6 et 7)", "31992L0085 (Directive 92/85/CEE, art. 6)"],
    },
    86: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Pour les décisions susceptibles de modifier substantiellement l'organisation du travail ou les contrats, l'article 4 § 4 e) de la directive 2002/14 impose une consultation « en vue d'aboutir à un accord ». La V1 l'omettait.",
        "texte": (
            "1. Dans les entreprises d'au moins cinquante salariés, les représentants élus sont informés et consultés, dans le "
            "seul périmètre de l'article 4 de la directive 2002/14/CE, sur l'évolution récente et probable des activités et "
            "de la situation économique, sur la situation et l'évolution prévisible de l'emploi et, en vue d'aboutir à un "
            "accord, sur les décisions susceptibles d'entraîner des modifications importantes dans l'organisation du travail "
            "ou dans les contrats de travail.\n"
            "2. L'obligation de tenir une base de données économiques, sociales et environnementales, de financer des "
            "expertises externes décidées unilatéralement par les représentants et de verser des budgets obligatoires de "
            "fonctionnement ou d'activités sociales et culturelles est abrogée."
        ),
    },
    90: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Abroger l'ancien code supprimait la transposition des directives sur l'implication des travailleurs dans la société européenne (2001/86/CE), la société coopérative européenne (2003/72/CE) et les opérations transfrontalières (dir. 2017/1132 modifiée par 2019/2121), ainsi que les prescriptions subsidiaires et la protection des membres du comité d'entreprise européen (dir. 2009/38 annexe I et art. 10).",
        "titre": "Comité d'entreprise européen et implication des travailleurs dans les sociétés européennes",
        "texte": (
            "1. Les entreprises et groupes d'entreprises de dimension communautaire employant au moins mille salariés dans "
            "l'Espace économique européen, dont au moins cent cinquante salariés dans au moins deux États membres, instituent "
            "un comité d'entreprise européen ou une procédure d'information et de consultation transnationale dans les "
            "conditions de la directive 2009/38/CE ; à défaut d'accord, les prescriptions subsidiaires de son annexe I "
            "s'appliquent. Les membres de ce comité bénéficient de la même protection que les représentants des travailleurs "
            "élus en application de l'article 85.\n"
            "2. L'implication des travailleurs dans la société européenne, la société coopérative européenne et les sociétés "
            "issues d'une transformation, d'une fusion ou d'une scission transfrontalière est régie par les directives "
            "2001/86/CE et 2003/72/CE et par les dispositions de la directive (UE) 2017/1132, modifiée par la directive (UE) "
            "2019/2121, relatives à la participation des travailleurs, dont les dispositions de référence s'appliquent à "
            "défaut d'accord."
        ),
        "sources_ue": [
            "32009L0038 (Directive 2009/38/CE, art. 2, 5, 7, 10 et annexe I)",
            "32001L0086 (Directive 2001/86/CE) ; Directive 2003/72/CE",
            "Directive (UE) 2017/1132 modifiée par la directive (UE) 2019/2121",
        ],
        "surtranspositions_supprimees": "Renvoi direct aux directives et à leurs dispositions de référence, sans surcouche nationale.",
    },
    92: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Un accord ratifié par simple référendum, sans représentant des travailleurs, ne constitue pas une « convention collective entre partenaires sociaux » au sens des directives 2003/88 (art. 18) et 2008/104 (art. 5 § 3). Il ne peut donc pas porter les dérogations que ces directives réservent à ce type d'accord.",
        "texte": (
            "Dans toute entreprise, quelle que soit sa taille, un accord d'entreprise peut être librement conclu entre "
            "l'employeur et, au choix : soit les représentants élus visés à l'article 85, soit un ou plusieurs syndicats "
            "présents dans l'entreprise, soit directement par approbation à la majorité simple des salariés consultés par "
            "référendum électronique ou secret. Cet accord peut déroger à toute disposition supplétive du présent code et à "
            "toute convention de branche. Seul un accord conclu avec des représentants élus ou des syndicats peut mettre en "
            "œuvre les dérogations mentionnées à l'article 3, paragraphe 4."
        ),
    },
    97: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "Les directives anti-discrimination, égalité salariale et lanceurs d'alerte exigent des procédures judiciaires accessibles (2000/78 art. 9, 2006/54 art. 17, 2023/970 art. 14, 2019/1937 art. 21). Une clause compromissoire signée dès l'embauche ne peut donc pas en priver le salarié. Pour les autres litiges, l'arbitrage reste libre.",
        "texte": (
            "Les parties au contrat de travail peuvent convenir, lors de la conclusion du contrat ou après la naissance du "
            "différend, de recourir à une médiation ou à un arbitrage indépendant, rapide et confidentiel pour trancher tout "
            "litige individuel relatif à l'exécution ou à la rupture du contrat. Toutefois, les actions en nullité fondées "
            "sur l'article 66 et les actions fondées sur les articles 7 à 13 restent de la compétence du juge judiciaire, "
            "sauf compromis conclu après la naissance du litige. La prescription des actions mentionnées aux articles 60 "
            "et 76 est suspendue à compter du jour où, après la survenance du différend, les parties conviennent par écrit "
            "de recourir à une médiation, jusqu'au jour où l'une d'elles ou le médiateur déclare par écrit la médiation "
            "terminée ; le délai recommence alors à courir pour une durée qui ne peut être inférieure à trois mois."
        ),
        "sources_ue": [
            "Directive 2008/52/CE (médiation)",
            "32000L0078 (art. 9) ; 32006L0054 (art. 17) ; 32023L0970 (art. 14) ; 32019L1937 (art. 21) ; Charte DFUE art. 47",
        ],
    },
    99: {
        "type_v2": ["CONFORMITE_UE"],
        "motif_v2": "La directive 2009/52/CE exige des sanctions pénales pour l'emploi intentionnel de ressortissants de pays tiers en séjour irrégulier dans cinq circonstances aggravantes (art. 9), le paiement des arriérés de salaire avec une présomption de trois mois de travail (art. 6) et la responsabilité du donneur d'ordre (art. 8). La V1 réservait le pénal au travail forcé, au travail dissimulé et au danger mortel.",
        "texte": (
            "1. Les infractions aux dispositions d'ordre public du présent code sont sanctionnées par des amendes civiles ou "
            "administratives effectives, proportionnées et dissuasives, prononcées après respect de l'article 96. Les "
            "sanctions pénales sont exclusivement réservées au travail forcé (article 6), au travail dissimulé frauduleux, "
            "aux manquements délibérés ayant directement exposé un salarié à un danger mortel ou à une atteinte grave à son "
            "intégrité physique et à l'emploi intentionnel de ressortissants de pays tiers en séjour irrégulier dans les "
            "circonstances énumérées à l'article 9 de la directive 2009/52/CE.\n"
            "2. L'employeur d'un ressortissant de pays tiers en séjour irrégulier lui verse les rémunérations dues, la "
            "relation de travail étant présumée, sauf preuve contraire, avoir duré au moins trois mois, ainsi que les "
            "cotisations sociales afférentes ; le donneur d'ordre dont cet employeur est le sous-traitant direct en répond "
            "solidairement lorsqu'il avait connaissance de cet emploi."
        ),
        "sources_ue": [
            "Clause standard UE : sanctions effectives, proportionnées et dissuasives",
            "32009L0052 (Directive 2009/52/CE, art. 5, 6, 8 et 9)",
        ],
        "surtranspositions_supprimees": "Dépénalisation des manquements administratifs (fin du délit d'entrave et des contraventions bureaucratiques) ; seules subsistent les incriminations exigées par le droit de l'UE ou justifiées par la protection de l'intégrité physique.",
    },
}
