"""
Code du travail minimal — amendements V3.1 (2026-12-13), appliqués après la V3.0.

Origine : relecture juridique indépendante de la V3.0 (22 constats, dont 9 graves), chacun vérifié
contre le texte officiel des directives. Principales corrections :
  - facultés utilisées au-delà de leurs conditions (dérogations au temps de travail, dispense PME de la
    transparence salariale, seuil des lanceurs d'alerte, exclusion des petits contrats) ;
  - protections omises (jeunes travailleurs, cumul d'employeurs, coemploi d'un même lieu de travail,
    danger grave, transfert, détachement, insolvabilité, sous-traitance) ;
  - choix réservés à l'État faits explicitement (secteurs de travail de nuit des adolescents, cadre des
    dérogations par accord d'entreprise, désignation des membres français du comité d'entreprise européen) ;
  - sanctions rendues dissuasives (mise en demeure facultative, indemnité propre aux licenciements collectifs) ;
  - clauses de non-régression : les allègements sont présentés comme des choix nationaux, non comme
    une conséquence de la transposition.
Même format d'opérations que amendements_v3.py.
"""
from __future__ import annotations

AMENDEMENTS_V31: dict[int, dict] = {
    6: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : la directive 94/33 impose une autorisation individuelle préalable pour les enfants dans les activités culturelles, artistiques, sportives ou publicitaires (art. 5 § 1), et la loi doit fixer elle-même les conditions des travaux légers (art. 4 § 2 et 3) ; un simple renvoi ne suffisait pas.",
        "remplacements": [(
            "2. L'admission au travail des enfants de moins de quinze ans ou soumis à l'obligation scolaire à temps plein est interdite, sauf travaux légers ou activités culturelles, artistiques, sportives ou publicitaires autorisés dans les strictes limites prévues aux articles 4 et 5 de la directive 94/33/CE.",
            "2. L'admission au travail des enfants de moins de quinze ans ou soumis à l'obligation scolaire à temps plein est interdite. Toutefois :\na) les enfants d'au moins quatorze ans peuvent effectuer des travaux légers, ou travailler dans le cadre d'une formation en alternance dans les conditions fixées par l'autorité compétente, dans les limites des articles 48 et 84 ;\nb) l'emploi d'un enfant dans une activité culturelle, artistique, sportive ou publicitaire est subordonné à une autorisation individuelle préalable de l'inspection du travail, accordée lorsque l'activité ne porte préjudice ni à sa sécurité, à sa santé ou à son développement, ni à son assiduité scolaire ; l'autorisation fixe la durée du travail et les repos.",
        )],
        "surtranspositions_supprimees": "Choix national : pas de travaux légers avant quatorze ans (faculté des treize ans non utilisée) ; l'autorisation individuelle exigée par la directive est délivrée par l'inspection du travail, sans autre formalité.",
    },
    7: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : l'exception des organisations de tendance (dir. 2000/78 art. 4 § 2) ne vaut que pour la religion ou les convictions, exige une exigence « essentielle, légitime et justifiée » et ne justifie aucune autre discrimination.",
        "remplacements": [(
            "c) dans une organisation dont l'éthique est fondée sur la religion ou les convictions, sur une exigence professionnelle justifiée par cette éthique.",
            "c) dans une organisation dont l'éthique est fondée sur la religion ou les convictions, sur la religion ou les convictions d'une personne lorsque, par la nature de l'activité ou le contexte dans lequel elle s'exerce, elles constituent une exigence professionnelle essentielle, légitime et justifiée eu égard à cette éthique ; cette exception ne justifie aucune discrimination fondée sur un autre motif.",
        )],
    },
    10: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : la dispense des employeurs de moins de 50 salariés ne vise que les critères de progression (dir. 2023/970 art. 6 § 2), non les critères de fixation de la rémunération ; manquaient aussi les stipulations conventionnelles indiquées aux candidats (art. 5 § 1 b) et les offres d'emploi non sexistes (art. 5 § 3).",
        "remplacements": [
            ("1. L'employeur indique aux candidats, dans l'offre d'emploi ou avant l'entretien, la rémunération initiale ou sa fourchette, fondée sur des critères objectifs non sexistes. Il ne peut les interroger sur leur historique de rémunération.",
             "1. L'employeur indique aux candidats, dans l'offre d'emploi ou avant l'entretien, la rémunération initiale ou sa fourchette, fondée sur des critères objectifs non sexistes, et, le cas échéant, les stipulations de la convention collective appliquée au poste. Il ne peut les interroger sur leur historique de rémunération. Les offres d'emploi et les intitulés de poste sont non sexistes."),
            ("2. L'employeur fonde ses structures de rémunération sur des critères objectifs non sexistes. L'employeur d'au moins cinquante salariés rend accessibles à ses salariés les critères de fixation et de progression des rémunérations.",
             "2. L'employeur fonde ses structures de rémunération sur des critères objectifs non sexistes et rend accessibles à ses salariés les critères utilisés pour déterminer leur rémunération et leurs niveaux de rémunération ; l'employeur d'au moins cinquante salariés rend en outre accessibles les critères de progression de la rémunération."),
        ],
        "sources_ue_ajout": ["32023L0970 (art. 5 et 6)"],
    },
    11: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : pour le harcèlement sexuel, l'atteinte à la dignité suffit, l'environnement hostile n'étant qu'un exemple (dir. 2006/54 art. 2 § 1 d) « et, en particulier ») ; la V3 exigeait les deux à la fois.",
        "texte": "1. Constitue un harcèlement, assimilé à une discrimination, tout comportement non désiré lié à l'un des motifs visés à l'article 7, qui a pour objet ou pour effet de porter atteinte à la dignité d'une personne et de créer un environnement intimidant, hostile, dégradant, humiliant ou offensant.\n"
                 "2. Constitue un harcèlement sexuel, assimilé à une discrimination, tout comportement non désiré à connotation sexuelle, s'exprimant physiquement, verbalement ou non verbalement, qui a pour objet ou pour effet de porter atteinte à la dignité d'une personne, en particulier en créant un environnement intimidant, hostile, dégradant, humiliant ou offensant.\n"
                 "3. L'exercice normal et proportionné du pouvoir de direction ou d'évaluation ne constitue pas un harcèlement.\n4. Aucun salarié ne doit subir les agissements répétés de harcèlement moral qui ont pour objet ou pour effet une dégradation de ses conditions de travail susceptible de porter atteinte à ses droits et à sa dignité, d'altérer sa santé physique ou mentale ou de compromettre son avenir professionnel. Nul ne peut subir de mesure défavorable pour les avoir subis, refusés ou relatés de bonne foi. L'employeur les prévient et sanctionne leur auteur. Ils sont punis comme le prévoit l'article 105.",
    },
    12: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : le seuil de 50 salariés ne s'applique pas aux entités relevant des parties I.B et II de l'annexe de la directive 2019/1937 (art. 8 § 4) ; manquaient la personne impartiale, le suivi diligent et l'information sur le signalement externe (art. 9 § 1 c, d et g).",
        "remplacements": [(
            "1. L'entreprise d'au moins cinquante salariés met en place un canal interne confidentiel de signalement des violations du droit de l'Union entrant dans le champ de l'article 2 de la directive (UE) 2019/1937. Elle accuse réception de tout signalement dans les sept jours et informe son auteur des suites données dans un délai de trois mois.",
            "1. L'entreprise d'au moins cinquante salariés, ainsi que, quel que soit son effectif, l'entité relevant des actes de l'Union énumérés aux parties I.B et II de l'annexe de la directive (UE) 2019/1937, met en place un canal interne confidentiel de signalement des violations du droit de l'Union entrant dans le champ de l'article 2 de cette directive. Elle désigne une personne ou un service impartial chargé d'assurer avec diligence le suivi des signalements, accuse réception de tout signalement dans les sept jours, informe son auteur des suites données dans un délai de trois mois et fournit une information claire sur les procédures de signalement externe aux autorités compétentes.",
        )],
        "sources_ue_ajout": ["32019L1937 (art. 8 et 9)"],
    },
    20: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : l'exclusion des contrats d'au plus trois heures par semaine suppose de cumuler les heures accomplies pour tous les employeurs d'une même entreprise ou d'un même groupe (dir. 2019/1152 art. 1 § 3).",
        "remplacements": [(
            "sauf si aucun volume garanti de travail rémunéré n'est prédéterminé.",
            "sauf si aucun volume garanti de travail rémunéré n'est prédéterminé ; le temps de travail accompli pour l'ensemble des employeurs formant une même entreprise ou un même groupe est pris en compte pour cette moyenne.",
        )],
    },
    22: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : une période d'essai de plus de six mois n'est possible qu'« à titre exceptionnel » (dir. 2019/1152 art. 8 § 3).",
        "remplacements": [("Une durée plus longue peut être convenue lorsque", "Une durée plus longue peut être convenue, à titre exceptionnel, lorsque")],
    },
    32: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : en cas de remplacement d'un salarié détaché par un autre pour la même tâche au même endroit, les durées se cumulent pour le seuil de 12/18 mois (dir. 96/71 art. 3 § 1 bis, issu de la dir. 2018/957).",
        "remplacements": [(
            "des clauses de non-concurrence et des régimes complémentaires de retraite professionnels.",
            "des clauses de non-concurrence et des régimes complémentaires de retraite professionnels. Lorsque l'employeur remplace un salarié détaché par un autre effectuant la même tâche au même endroit, la durée du détachement est la durée cumulée des détachements successifs.",
        )],
        "sources_ue_ajout": ["32018L0957 (art. 1 : art. 3 § 1 bis de la directive 96/71/CE)"],
    },
    35: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : la protection contre le licenciement court dès le début de la grossesse (dir. 92/85 art. 10 § 1) ; un mécanisme est prévu pour la salariée qui informe l'employeur après son licenciement.",
        "remplacements": [(
            "4. De la notification de la grossesse jusqu'au terme du congé de maternité,",
            "4. Du début de la grossesse jusqu'au terme du congé de maternité,",
        )],
        "texte_ajout": "6. La salariée licenciée qui, dans les quinze jours suivant la notification du licenciement, informe l'employeur de sa grossesse obtient l'annulation du licenciement, sauf dans les cas exceptionnels prévus au paragraphe 4.",
    },
    36: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : les CDD successifs comptent pour l'ancienneté (dir. 2019/1158 art. 5 § 4) ; l'employeur justifie par écrit le refus d'un congé parental flexible (art. 5 § 6) ; le retour se fait à des conditions non moins favorables, avec les améliorations intervenues (art. 10 § 2).",
        "remplacements": [
            ("il peut demander à prendre ce congé de manière fractionnée ou à temps partiel.",
             "il peut demander à prendre ce congé de manière fractionnée ou à temps partiel ; l'employeur examine cette demande et justifie par écrit tout refus. Les contrats à durée déterminée successifs conclus avec le même employeur sont additionnés pour le calcul de l'ancienneté."),
            ("4. À l'issue de ces congés, le salarié retrouve son emploi ou un emploi équivalent ;",
             "4. À l'issue de ces congés, le salarié retrouve son emploi ou un emploi équivalent à des conditions qui ne lui soient pas moins favorables, et bénéficie de toute amélioration des conditions de travail à laquelle il aurait eu droit pendant son absence ;"),
        ],
    },
    38: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : la période de référence de six mois n'est ouverte qu'aux activités de l'art. 17 § 3 de la directive 2003/88 (art. 19), non au travail posté ou fractionné (art. 17 § 4).",
        "remplacements": [("portée à six mois dans les activités mentionnées à l'article 50 et,", "portée à six mois dans les activités mentionnées à l'article 50, paragraphe 1, et,")],
    },
    40: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : l'art. 17 § 1 de la directive 2003/88 ne permet pas d'écarter l'évaluation de santé des travailleurs de nuit (art. 9) ni l'information de l'autorité (art. 11).",
        "remplacements": [("les articles 38, 41, 42, 43 et 44 ne s'appliquent pas", "les articles 38, 41, 42, 43, paragraphes 1 et 2, et 44 ne s'appliquent pas")],
    },
    43: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : manquait la seconde catégorie de travailleur de nuit (part du temps de travail annuel, dir. 2003/88 art. 2 § 4 b) ; le travail de nuit à risques doit être défini par la loi ou par convention collective, non par l'employeur seul (art. 8).",
        "remplacements": [
            ("durant la période de nuit fixée entre vingt-trois heures et six heures.",
             "durant la période de nuit fixée entre vingt-trois heures et six heures, ou qui accomplit au moins deux cent soixante-dix heures de travail de nuit sur une période de douze mois consécutifs."),
            ("identifiés par l'évaluation des risques,", "définis par accord collectif ou, à défaut, par décret,"),
        ],
    },
    48: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : manquaient la pause et le repos hebdomadaire des enfants (dir. 94/33 art. 10 § 2 et 12), le cumul des heures chez plusieurs employeurs (art. 8 § 4) et l'évaluation de santé des adolescents travaillant de nuit (art. 9 § 3) ; les dérogations au travail de nuit doivent être définies par la loi elle-même (art. 9 § 2).",
        "texte": "1. La durée du travail des adolescents âgés de quinze à dix-huit ans qui ne sont plus soumis à l'obligation scolaire ne peut excéder huit heures par jour et quarante heures par semaine. Ils bénéficient d'un repos quotidien de douze heures consécutives et d'un repos hebdomadaire de deux jours, si possible consécutifs, qui ne peut être réduit à moins de trente-six heures consécutives que pour des raisons techniques ou d'organisation. Le travail entre vingt-deux heures et six heures leur est interdit ; toutefois, dans les secteurs de la culture, du spectacle, du sport, de la publicité, de l'hôtellerie et de la restauration, de l'agriculture et des hôpitaux, il est permis entre vingt-deux heures et minuit et entre quatre et six heures, sous la surveillance d'un adulte lorsque la protection de l'adolescent l'exige. L'adolescent affecté au travail de nuit bénéficie au préalable, puis à intervalles réguliers, d'une évaluation gratuite de sa santé et de ses capacités.\n"
                 "2. Les enfants admis à effectuer des travaux légers en application de l'article 6 ne peuvent travailler plus de deux heures par jour d'école et douze heures par semaine en période scolaire, ni plus de sept heures par jour et trente-cinq heures par semaine hors période scolaire ; ils ne travaillent pas entre vingt heures et six heures et bénéficient d'un repos quotidien de quatorze heures consécutives et d'un repos hebdomadaire de deux jours, si possible consécutifs.\n"
                 "3. Tout jeune bénéficie d'une pause d'au moins trente minutes, si possible consécutives, lorsque son temps de travail journalier dépasse quatre heures et demie.\n"
                 "4. Lorsqu'un jeune travaille pour plusieurs employeurs, les jours et heures de travail effectués sont additionnés.\n"
                 "5. Lorsque des enfants travaillent pendant les vacances scolaires, une période libre de tout travail y est réservée dans toute la mesure du possible.",
        "sources_ue_ajout": ["31994L0033 (art. 8 à 12)"],
    },
    50: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : le travail posté et fractionné ne permet de déroger qu'au repos quotidien et hebdomadaire (dir. 2003/88 art. 17 § 4) ; les autres dérogations ne portent pas sur l'évaluation de santé et l'information des travailleurs de nuit ; les dérogations par accord d'entreprise exigent un cadre législatif avec des limites (art. 18), que le code fixe désormais.",
        "texte": "1. Dans les activités mentionnées à l'article 17, paragraphe 3, de la directive 2003/88/CE (éloignement entre domicile et lieu de travail, garde et surveillance, continuité du service ou de la production, notamment dans la santé, l'énergie, les transports, l'agriculture, la presse et la recherche, surcroît prévisible d'activité dans l'agriculture, le tourisme et les services postaux), il peut être dérogé aux articles 41 et 42, à l'article 43, paragraphe 2, et à la période de référence de l'article 38.\n"
                 "2. En cas de travail posté, lors du changement d'équipe, et dans les activités caractérisées par des périodes de travail fractionnées dans la journée, il peut être dérogé à l'article 41, paragraphe 1, et à l'article 42.\n"
                 "3. Dans toute activité, les dérogations du paragraphe 1 peuvent être prévues par un accord collectif conclu dans les conditions de l'article 3, paragraphe 4, dans les limites suivantes, qui constituent le cadre législatif prévu à l'article 18 de la directive 2003/88/CE : un repos quotidien d'au moins neuf heures consécutives, un repos hebdomadaire d'au moins vingt-quatre heures consécutives et une durée moyenne du travail de nuit d'au plus dix heures par période de vingt-quatre heures.\n"
                 "4. Les salariés concernés bénéficient de périodes équivalentes de repos compensateur ou, dans des cas exceptionnels où cela n'est pas possible pour des raisons objectives, d'une protection appropriée.",
        "sources_ue_ajout": ["32003L0088 (art. 17 § 3 et 4, art. 18 et 19)"],
    },
    55: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : la garantie couvre aussi la fermeture définitive de l'entreprise constatée faute d'actif suffisant pour ouvrir une procédure (dir. 2008/94 art. 2 § 1 b).",
        "remplacements": [(
            "résultant d'une procédure collective d'insolvabilité.",
            "résultant d'une procédure collective d'insolvabilité ou de la fermeture définitive de l'entreprise constatée par le juge lorsque l'actif disponible est insuffisant pour justifier l'ouverture d'une telle procédure.",
        )],
    },
    59: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : le statut et la fonction des représentants subsistent après le transfert, et ceux dont le mandat expire du fait du transfert restent protégés (dir. 2001/23 art. 6).",
        "texte_ajout": "4. Lorsque l'entité transférée conserve son autonomie, le statut et la fonction des représentants des travailleurs subsistent ; les représentants dont le mandat expire du fait du transfert conservent la protection prévue à l'article 88.",
        "sources_ue_ajout": ["32001L0023 (art. 6)"],
    },
    60: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : la réclamation adressée à l'employeur doit suspendre ou interrompre la prescription de l'action en égalité de rémunération (dir. 2023/970 art. 21 § 2).",
        "texte_ajout": "3. La réclamation écrite adressée à l'employeur, ou l'action engagée par le salarié, ses représentants, un syndicat, l'inspection du travail ou l'organisme chargé de l'égalité de traitement, suspend le délai de prescription de l'action relative à l'égalité de rémunération.",
    },
    67: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : le plafond général ne peut rendre non dissuasive la sanction des obligations européennes de consultation et de délai en cas de licenciement collectif (dir. 98/59 art. 6 ; CJUE C-383/92) ; une indemnité propre, cumulable, est prévue.",
        "remplacements": [(
            "plafonnée à six mois de salaire brut, à l'exclusion de tout cumul de dommages et intérêts distincts.",
            "plafonnée à six mois de salaire brut, à l'exclusion de tout autre dommage et intérêt distinct.\n3. Le manquement aux obligations de consultation, d'information, de notification ou de délai des articles 71 à 74 ouvre droit, pour chaque salarié licencié, à une indemnité d'un mois de salaire brut, qui se cumule avec celle du paragraphe 2.",
        )],
        "sources_ue_ajout": ["31998L0059 (art. 6)"],
    },
    72: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : l'employeur communique « tous renseignements utiles » et ne peut s'exonérer en invoquant le défaut d'information de l'entreprise qui le contrôle (dir. 98/59 art. 2 § 3 et 4).",
        "remplacements": [(
            "2. L'employeur leur communique par écrit",
            "2. L'employeur leur communique tous renseignements utiles et, par écrit,",
        )],
        "texte_ajout": "6. L'employeur ne peut se prévaloir de ce que l'entreprise qui le contrôle ne lui a pas fourni les informations nécessaires.",
    },
    77: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : obligation de coopération des employeurs présents sur un même lieu de travail (dir. 89/391 art. 6 § 4) ; l'exonération est rapprochée de l'art. 5 § 4 (mesures raisonnablement praticables).",
        "remplacements": [(
            "lorsqu'il démontre avoir mis en œuvre les mesures de prévention adaptées aux risques connus,",
            "lorsqu'il démontre avoir pris toutes les mesures de prévention raisonnablement praticables au regard des risques connus,",
        )],
        "texte_ajout": "4. Lorsque plusieurs employeurs sont présents sur un même lieu de travail, ils coopèrent pour l'application des règles de sécurité et de santé, coordonnent leurs actions de prévention et s'informent mutuellement, ainsi que leurs salariés, des risques.",
        "sources_ue_ajout": ["31989L0391 (art. 6 § 4)"],
    },
    81: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : manquaient les obligations de l'employeur en cas de danger grave et immédiat (dir. 89/391 art. 8 § 3).",
        "texte_ajout": "3. En cas de danger grave et immédiat, l'employeur informe dès que possible les salariés exposés du risque et des mesures prises, leur donne les instructions leur permettant d'arrêter leur activité et de se mettre en sécurité, et s'abstient, sauf exception dûment motivée, de leur demander de reprendre le travail tant que le danger persiste.",
    },
    84: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : l'interdiction des travaux dangereux pour les jeunes porte sur cinq catégories ouvertes (dir. 94/33 art. 7 § 2), l'annexe n'étant qu'indicative (« notamment »).",
        "texte": "1. Avant d'affecter un jeune de moins de dix-huit ans, l'employeur évalue les risques spécifiques que présente le poste pour lui. Il ne peut l'affecter à des travaux qui vont objectivement au-delà de ses capacités physiques ou psychologiques, qui impliquent une exposition nocive à des agents toxiques, cancérigènes, mutagènes ou reprotoxiques ou à des radiations, qui présentent des risques d'accident qu'un jeune ne peut identifier ou prévenir faute d'expérience ou de formation, ou qui mettent en péril sa santé en raison d'extrêmes de froid ou de chaud, de bruit ou de vibrations, notamment aux travaux énumérés à l'annexe de la directive 94/33/CE, sauf dérogation indispensable à la formation professionnelle d'un adolescent, sous la surveillance d'une personne compétente.\n"
                 "2. Les salariées enceintes ou allaitantes ne peuvent être affectées aux travaux énumérés à l'annexe II de la directive 92/85/CEE.",
    },
    88: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : la confidentialité ne couvre que les informations communiquées expressément à titre confidentiel dans l'intérêt légitime de l'entreprise ; la dispense de l'employeur suppose des critères objectifs ; une voie de recours est requise (dir. 2002/14 art. 6).",
        "remplacements": [(
            "1. Les représentants des travailleurs sont tenus à une obligation stricte de confidentialité pour toutes les informations communiquées à titre confidentiel ; l'employeur est dispensé de communiquer une information dont la divulgation entraverait gravement le fonctionnement de l'entreprise ou lui porterait préjudice, conformément à l'article 6 de la directive 2002/14/CE.",
            "1. Les représentants des travailleurs sont tenus à une obligation de confidentialité : ils ne peuvent révéler les informations qui leur ont été expressément communiquées à titre confidentiel dans l'intérêt légitime de l'entreprise, y compris après l'expiration de leur mandat. Dans des cas spécifiques, l'employeur n'est pas tenu de communiquer une information ou de procéder à une consultation lorsque, selon des critères objectifs, leur nature est telle qu'elles entraveraient gravement le fonctionnement de l'entreprise ou lui porteraient préjudice. Les représentants peuvent contester devant le juge le caractère confidentiel d'une information ou le refus de la communiquer.",
        )],
    },
    90: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : le mode de désignation des membres français du groupe spécial de négociation est un choix réservé à l'État (dir. 2009/38 art. 5 § 2 a ; dir. 2001/86 art. 3 § 2 b), qu'un renvoi ne peut faire.",
        "texte_ajout": "3. Les membres français du groupe spécial de négociation, du comité d'entreprise européen et des organes de représentation des travailleurs des sociétés européennes sont désignés par les représentants élus en application de l'article 85, parmi eux ou, à défaut, élus par les salariés au scrutin secret ; les salariés des établissements dépourvus de représentants participent à cette élection.",
    },
    96: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : une mise en demeure obligatoire avant toute sanction rendait certaines sanctions d'origine européenne non dissuasives (discrimination, représailles, confidentialité) ; elle devient une faculté, exclue pour ces manquements.",
        "remplacements": [(
            "Hors situation de danger grave et imminent ou de fraude intentionnelle, toute sanction est obligatoirement précédée d'une mise en demeure amiable accordant un délai raisonnable de régularisation (droit à l'erreur).",
            "Lorsque le manquement est de faible gravité, commis de bonne foi pour la première fois et susceptible de régularisation, l'inspection peut adresser une mise en demeure accordant un délai raisonnable de régularisation au lieu de proposer une sanction (droit à l'erreur). Cette faculté ne s'applique ni aux discriminations, au harcèlement et aux représailles, ni aux atteintes à la confidentialité des signalements, ni au travail dissimulé, ni aux situations de danger grave et imminent. Tout employeur peut demander à l'administration une réponse écrite sur l'application d'une règle du présent code à sa situation ; la réponse est rendue dans un délai de trente jours. Aucun redressement ni aucune sanction ne peut être prononcé contre l'employeur qui s'est conformé de bonne foi à une telle réponse, ou à une fiche ou un simulateur publié par l'administration sur le portail numérique officiel, lorsque le manquement procède d'une interprétation différente de celle ainsi publiée, tant que la réponse ou la publication n'a pas été rapportée.",
        )],
    },
    99: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : le donneur d'ordre direct répond des sommes et des sanctions financières sans condition de connaissance, sauf vigilance ; l'entrepreneur principal et les sous-traitants intermédiaires en répondent s'ils savaient (dir. 2009/52 art. 8).",
        "remplacements": [
            ("prononcées après respect de l'article 96.", "prononcées, le cas échéant, après la mise en demeure prévue à l'article 96."),
            ("le donneur d'ordre dont cet employeur est le sous-traitant direct en répond solidairement lorsqu'il avait connaissance de cet emploi.",
             "le donneur d'ordre dont cet employeur est le sous-traitant direct répond solidairement de ces sommes et des sanctions financières prononcées, sauf s'il a satisfait à son obligation de vigilance ; l'entrepreneur principal et tout sous-traitant intermédiaire en répondent également lorsqu'ils avaient connaissance de cet emploi."),
        ],
        "sources_ue_ajout": ["32009L0052 (art. 8)"],
    },
    100: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : les clauses de non-régression de huit directives interdisent de justifier une baisse de protection par la transposition (dir. 1999/70 clause 8 § 3 ; CJUE Mangold C-144/04, Angelidaki C-378/07) ; le code affirme que ses allègements sont des choix nationaux autonomes.",
        "texte_ajout": "5. Les choix du présent code qui vont au-delà de la transposition des actes de l'Union, notamment les allègements de la protection antérieure, poursuivent des objectifs propres de politique de l'emploi, de liberté contractuelle et de simplification ; ils ne sont ni imposés ni justifiés par la mise en œuvre de ces actes.",
    },
    101: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Relecture : l'interdiction des obligations prétoriennes ne doit pas empêcher le juge de combler une lacune par une interprétation conforme au droit de l'Union.",
        "remplacements": [(
            "sans préjudice de la responsabilité de l'employeur pour faute.",
            "sans préjudice de la responsabilité de l'employeur pour faute et de l'interprétation conforme au droit de l'Union prévue à l'article 100, y compris pour combler une lacune du présent code.",
        )],
    },
}
