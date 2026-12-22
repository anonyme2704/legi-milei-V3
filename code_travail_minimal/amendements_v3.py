"""
Code du travail minimal — amendements V3.0 (2026-12-12), appliqués après la V2.0.

Origine : leçons du pilote « Code de la consommation minimal » :
  1. table de concordance article par article : 314 articles des directives n'étaient rattachés à rien ;
     une quarantaine portaient des obligations réelles (recours, nullité des clauses contraires,
     confidentialité des lanceurs d'alerte, intérim, insolvabilité, plateformes, emploi irrégulier…) ;
  2. clauses de fermeture : le juge ne doit pas pouvoir créer de contraintes sans texte
     (articles 100 à 102), l'abrogation devenant l'article 103 avec une clause de sauvegarde.

Opérations possibles par article :
  - champs complets (nouvel article ou remplacement d'un champ) ;
  - "remplacements" : liste de (ancien, nouveau) appliqués au texte ;
  - "texte_ajout" : paragraphe(s) ajouté(s) à la fin du texte ;
  - "sources_ue_ajout" : sources ajoutées.
"""
from __future__ import annotations

L6 = "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux"
T5 = "Titre V — Interprétation, articulation avec le droit commun et dispositions finales"

AMENDEMENTS_V3: dict[int, dict] = {
    2: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Concordance : l'article 3 (intermédiaires) et les articles 18 à 23 (recours, preuves, représailles, licenciement) de la directive (UE) 2024/2831 n'étaient pas repris.",
        "remplacements": [(
            "4. Les plateformes de travail numériques respectent, dans le champ personnel que celle-ci détermine, les obligations de la directive (UE) 2024/2831 relatives à la gestion algorithmique, à la déclaration du travail via une plateforme et à l'accès aux informations, qui sont applicables comme dispositions du présent code.",
            "4. Les articles 3 et 7 à 23 de la directive (UE) 2024/2831, relatifs notamment aux intermédiaires, à la gestion algorithmique, à la déclaration du travail via une plateforme, à l'accès aux informations, aux voies de recours et à la protection contre les représailles, s'appliquent comme dispositions du présent code dans le champ personnel que cette directive détermine. Lorsque la plateforme recourt à un intermédiaire, les personnes concernées bénéficient du même niveau de protection, et la plateforme et l'intermédiaire en répondent solidairement.",
        )],
        "sources_ue_ajout": ["32024L2831 (art. 1, 2, 3 et 18 à 23)"],
    },
    6: {"type_v3": ["CONCORDANCE"], "motif_v3": "Rattachement des articles 1 à 3 de la directive 94/33/CE.", "sources_ue_ajout": ["31994L0033 (art. 1, 2 et 3)"]},
    7: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Les clauses contraires au principe d'égalité de traitement dans les contrats, accords collectifs et règlements doivent être nulles ou pouvoir être déclarées nulles (dir. 2000/78 art. 16, 2000/43 art. 14, 2006/54 art. 23).",
        "texte_ajout": "4. Toute stipulation d'un contrat, d'un accord collectif, d'un règlement intérieur ou des statuts d'une organisation professionnelle contraire au principe d'égalité de traitement est nulle.",
        "sources_ue_ajout": ["32000L0078 (art. 3 et 16)", "32000L0043 (art. 1, 3 et 14)", "32006L0054 (art. 1 et 23)"],
    },
    9: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Manquaient : la comparaison par « source unique » et le comparateur hypothétique (dir. 2023/970 art. 19) ; l'égalité dans les régimes professionnels de sécurité sociale (dir. 2006/54, art. 5 à 13).",
        "texte_ajout": "2. La comparaison n'est pas limitée aux salariés d'un même employeur lorsque les conditions de rémunération sont établies par une source unique, ni aux salariés employés en même temps ; à défaut de comparateur réel, l'inégalité peut être établie par tout autre moyen, y compris des statistiques ou une comparaison avec la manière dont un salarié serait traité dans une situation comparable.\n"
                       "3. L'égalité de traitement entre femmes et hommes s'applique aux régimes professionnels de sécurité sociale dans les conditions des articles 5 à 13 de la directive 2006/54/CE, qui s'appliquent comme dispositions du présent code.",
        "sources_ue_ajout": ["32023L0970 (art. 19)", "32006L0054 (art. 5 à 13)"],
    },
    10: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Manquaient : l'accessibilité des informations aux salariés handicapés (dir. 2023/970 art. 8) et l'injonction judiciaire de faire cesser l'inégalité (art. 17).",
        "texte_ajout": "5. Les informations fournies en application du présent article sont accessibles aux salariés handicapés. Le juge peut ordonner, au besoin sous astreinte, la cessation de toute inégalité de rémunération et les mesures nécessaires pour y mettre fin.",
        "sources_ue_ajout": ["32023L0970 (art. 2, 3, 8 et 17)"],
    },
    12: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Manquaient : la confidentialité de l'identité de l'auteur du signalement (dir. 2019/1937 art. 16), l'archivage (art. 18) et l'interdiction d'y renoncer, y compris par convention d'arbitrage (art. 24).",
        "texte_ajout": "3. L'identité de l'auteur du signalement, ou toute information permettant de l'identifier, n'est divulguée sans son consentement exprès qu'aux personnes compétentes pour traiter le signalement, sauf obligation nécessaire et proportionnée imposée par la loi dans le cadre d'une enquête ou d'une procédure judiciaire. Les signalements sont archivés dans le respect de cette confidentialité et ne sont pas conservés plus longtemps que nécessaire.\n"
                       "4. Les droits et recours prévus au présent article ne peuvent faire l'objet d'aucune renonciation ni être limités par un contrat, un accord, une politique interne ou une convention d'arbitrage.\n"
                       "5. La protection contre les représailles bénéficie aussi aux candidats, stagiaires, bénévoles, anciens salariés et travailleurs indépendants qui ont obtenu les informations dans un contexte professionnel, aux personnes qui ont aidé l'auteur du signalement, aux tiers en lien avec lui, tels que ses collègues ou ses proches, et aux entités juridiques qu'il détient ou pour lesquelles il travaille.",
        "sources_ue_ajout": ["32019L1937 (art. 4, 5, 16, 18 et 24)"],
    },
    13: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Manquaient : l'action des associations, syndicats et représentants pour le compte ou à l'appui du salarié (dir. 2000/78 art. 9, 2000/43 art. 7, 2006/54 art. 17, 2023/970 art. 15, 2009/52 art. 13, 2014/67 art. 11), l'accès aux preuves et l'allègement des frais en matière d'égalité salariale (dir. 2023/970 art. 20 et 22).",
        "texte_ajout": "2. Les syndicats, les représentants des travailleurs et les associations déclarées depuis au moins cinq ans dont l'objet comprend la lutte contre les discriminations ou la défense des salariés peuvent, avec l'accord du salarié, agir en justice en son nom ou à l'appui de sa demande pour faire respecter les articles 7 à 12, 32 et 99.\n"
                       "3. Dans les litiges relatifs à l'égalité de rémunération, le juge peut ordonner à l'employeur la production des éléments de preuve pertinents qu'il détient, dans le respect de la confidentialité, et dispenser le salarié qui succombe de supporter les frais de l'employeur lorsqu'il avait des motifs raisonnables d'agir.",
        "sources_ue_ajout": ["32000L0078 (art. 9)", "32000L0043 (art. 7 et 8)", "32006L0054 (art. 17)", "32023L0970 (art. 14, 15, 20 et 22)", "32009L0052 (art. 13)", "32014L0067 (art. 11)"],
    },
    18: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Les intérimaires doivent être comptés dans l'effectif de l'entreprise de travail temporaire pour les seuils de représentation (dir. 2008/104 art. 7 § 1) ; la faculté de les compter aussi chez l'utilisateur (§ 2) n'est pas utilisée.",
        "texte_ajout": "4. Les intérimaires sont pris en compte dans l'effectif de l'entreprise de travail temporaire.",
        "sources_ue_ajout": ["32008L0104 (art. 7)"],
    },
    19: {"type_v3": ["CONCORDANCE"], "motif_v3": "Rattachement des articles 1 et 2 de la directive 2009/52/CE.", "sources_ue_ajout": ["32009L0052 (art. 1 et 2)"]},
    20: {"type_v3": ["CONCORDANCE"], "motif_v3": "Rattachement de l'article 2 (définitions) de la directive 2019/1152.", "sources_ue_ajout": ["32019L1152 (art. 2)"]},
    29: {"type_v3": ["CONCORDANCE"], "motif_v3": "Rattachement des articles 1 et 2 des directives 2008/104 et 91/383.", "sources_ue_ajout": ["32008L0104 (art. 1 et 2)", "31991L0383 (art. 1 et 2)"]},
    32: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Manquaient : la compétence des juridictions de l'État de détachement (dir. 96/71 art. 6) et les mécanismes de plainte des travailleurs détachés (dir. 2014/67 art. 11).",
        "texte_ajout": "4. Le salarié détaché peut porter plainte auprès de l'inspection du travail et agir devant les juridictions françaises pour faire valoir les droits que lui garantit le présent article, même après la fin du détachement.",
        "sources_ue_ajout": ["31996L0071 (art. 1, 2, 5 et 6)", "32014L0067 (art. 1, 2 et 11)"],
    },
    35: {"type_v3": ["CONCORDANCE"], "motif_v3": "Rattachement des articles 1 et 2 de la directive 92/85/CEE.", "sources_ue_ajout": ["31992L0085 (art. 1 et 2)"]},
    36: {"type_v3": ["CONCORDANCE"], "motif_v3": "Rattachement des articles 1 à 3 de la directive 2019/1158.", "sources_ue_ajout": ["32019L1158 (art. 1, 2 et 3)"]},
    43: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "L'employeur qui recourt régulièrement à des travailleurs de nuit en informe l'autorité compétente à sa demande (dir. 2003/88 art. 11).",
        "texte_ajout": "4. L'employeur qui recourt régulièrement à des travailleurs de nuit en informe l'inspection du travail à sa demande.",
        "sources_ue_ajout": ["32003L0088 (art. 11)"],
    },
    48: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Les enfants autorisés à travailler pendant les vacances scolaires doivent y conserver une période libre de tout travail (dir. 94/33 art. 11).",
        "texte_ajout": "3. Lorsque des enfants travaillent pendant les vacances scolaires, une période libre de tout travail y est réservée dans toute la mesure du possible.",
        "sources_ue_ajout": ["31994L0033 (art. 11)"],
    },
    51: {"type_v3": ["CONCORDANCE"], "motif_v3": "Rattachement des articles 2 et 3 de la directive 2022/2041.", "sources_ue_ajout": ["32022L2041 (art. 2 et 3)"]},
    55: {
        "type_v3": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v3": "Manquaient : la protection des droits sociaux du salarié malgré le non-versement des cotisations par l'employeur (dir. 2008/94 art. 7) et la règle de compétence en cas d'insolvabilité transnationale (art. 9 et 10). La V3 utilise la faculté de l'art. 6 : la garantie ne couvre pas les cotisations sociales.",
        "texte_ajout": "3. Le défaut de versement par l'employeur des cotisations sociales obligatoires dues avant son insolvabilité ne prive pas le salarié de ses droits aux prestations, dans la mesure où les cotisations salariales ont été précomptées. La garantie ne couvre pas les cotisations dues aux régimes de sécurité sociale.\n"
                       "4. Lorsque l'employeur insolvable exerce dans plusieurs États membres, l'institution compétente est celle de l'État où le salarié travaille ou travaillait habituellement.",
        "sources_ue_ajout": ["32008L0094 (art. 1, 2, 6, 7, 9 et 10)"],
    },
    59: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Les salariés et représentants doivent pouvoir faire valoir en justice les droits issus de la directive 2001/23 (art. 9).",
        "texte_ajout": "3. Les salariés et les représentants des travailleurs qui s'estiment lésés par le non-respect des articles 56 à 59 peuvent saisir le juge.",
        "sources_ue_ajout": ["32001L0023 (art. 9)"],
    },
    66: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "La protection ne couvrait que le licenciement. Les directives interdisent aussi toute autre mesure défavorable liée à l'exercice d'un droit ou à une réclamation (dir. 2019/1152 art. 17, 2019/1158 art. 11 et 14, 2022/2041 art. 12).",
        "texte_ajout": "Aucune autre mesure défavorable ne peut être prise à l'encontre d'un salarié pour l'un des motifs énumérés au présent article, ni pour avoir présenté une réclamation, engagé une action ou témoigné en vue de faire respecter les droits correspondants ; une telle mesure est nulle.",
        "sources_ue_ajout": ["32019L1152 (art. 17)", "32019L1158 (art. 11 et 14)", "32022L2041 (art. 12)", "32006L0054 (art. 16)"],
    },
    72: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Les représentants et les salariés doivent disposer de procédures pour faire respecter les obligations de la directive 98/59 (art. 6).",
        "texte_ajout": "5. Les représentants des travailleurs et les salariés peuvent saisir le juge pour faire respecter les obligations du présent titre.",
        "sources_ue_ajout": ["31998L0059 (art. 6)"],
    },
    77: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Manquaient : l'adaptation du rythme de travail (dir. 2003/88 art. 13) et la protection des groupes à risques particulièrement sensibles (dir. 89/391 art. 15).",
        "texte_ajout": "3. L'employeur qui organise le travail selon un certain rythme tient compte de l'adaptation du travail à l'homme, notamment pour atténuer le travail monotone et cadencé, en particulier par les pauses. Les groupes à risques particulièrement sensibles sont protégés contre les dangers qui les affectent spécifiquement.",
        "sources_ue_ajout": ["32003L0088 (art. 13)", "31989L0391 (art. 2, 3 et 15)"],
    },
    79: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Les salariés ou services chargés de la prévention doivent être informés de l'affectation des salariés en CDD et des intérimaires (dir. 91/383 art. 6).",
        "texte_ajout": "4. Les salariés ou services chargés de la prévention sont informés de l'affectation de salariés en contrat à durée déterminée ou intérimaires dans la mesure nécessaire à leur mission.",
        "sources_ue_ajout": ["31991L0383 (art. 6)"],
    },
    83: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Les salariés en CDD et les intérimaires affectés à des travaux sous surveillance médicale spéciale doivent en bénéficier (dir. 91/383 art. 5 § 2), la France n'utilisant pas la faculté d'interdire ces affectations.",
        "texte_ajout": "Les salariés en contrat à durée déterminée et les intérimaires affectés à des travaux soumis à une surveillance médicale spéciale en bénéficient dans les mêmes conditions.",
        "sources_ue_ajout": ["31991L0383 (art. 5)"],
    },
    85: {"type_v3": ["CONCORDANCE"], "motif_v3": "Rattachement des articles 1 et 2 de la directive 2002/14.", "sources_ue_ajout": ["32002L0014 (art. 1 et 2)"]},
    86: {
        "type_v3": ["CONFORMITE_UE", "SOUPLESSE_UE"],
        "motif_v3": "Manquait l'information des représentants sur le recours à l'intérim (dir. 2008/104 art. 8). La V3 utilise la faculté de l'art. 5 de la directive 2002/14 : modalités d'information-consultation définies par accord.",
        "texte_ajout": "3. L'entreprise utilisatrice fournit aux représentants, lorsqu'elle les informe sur la situation de l'emploi, des informations appropriées sur son recours à des travailleurs intérimaires.\n"
                       "4. Un accord d'entreprise conclu avec les représentants peut définir d'autres modalités d'information et de consultation, dans le respect des principes de l'article 1er de la directive 2002/14/CE.",
        "sources_ue_ajout": ["32008L0104 (art. 8)", "32002L0014 (art. 5)"],
    },
    90: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Le renvoi « dans les conditions de la directive 2009/38/CE » laissait sans base claire les articles 1 à 14 (responsabilité de la direction centrale, contenu de l'accord, confidentialité, fonctionnement, accords existants).",
        "remplacements": [(
            "dans les conditions de la directive 2009/38/CE ; à défaut d'accord, les prescriptions subsidiaires de son annexe I s'appliquent.",
            "conformément aux articles 1 à 14 de la directive 2009/38/CE, qui s'appliquent comme dispositions du présent code ; à défaut d'accord, les prescriptions subsidiaires de son annexe I s'appliquent.",
        )],
    },
    93: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "Renumérotation : la période transitoire figure désormais à l'article 103.",
        "remplacements": [("prévue à l'article 100.", "prévue à l'article 103.")],
    },
    98: {
        "type_v3": ["CONCORDANCE"],
        "motif_v3": "Rattachement du droit à un recours effectif des directives 2019/1152 (art. 16), 2000/78 (art. 9 § 1) et 2023/970 (art. 14).",
        "sources_ue_ajout": ["32019L1152 (art. 16)", "32023L0970 (art. 14)", "31992L0085 (art. 12)"],
    },
    99: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "Manquaient : les sanctions spécifiques aux lanceurs d'alerte (dir. 2019/1937 art. 23), les amendes en matière d'égalité salariale (dir. 2023/970 art. 23), les mesures complémentaires contre l'emploi irrégulier (exclusion des aides et marchés, art. 7), la responsabilité des personnes morales (art. 11 et 12) et la facilitation des plaintes (art. 13) de la directive 2009/52.",
        "texte_ajout": "3. Sont également passibles d'amendes la personne qui entrave ou tente d'entraver un signalement, exerce des représailles, intente une procédure abusive contre un lanceur d'alerte ou manque à l'obligation de confidentialité de l'article 12, ainsi que l'auteur d'un signalement sciemment faux, qui répare en outre le dommage causé. Les manquements à l'égalité de rémunération sont punis d'amendes dissuasives.\n"
                       "4. L'employeur de ressortissants de pays tiers en séjour irrégulier peut en outre être exclu, pour une durée pouvant aller jusqu'à cinq ans, des aides publiques et des marchés publics, et tenu de rembourser les aides perçues au cours des douze mois précédents ; la personne morale répond des infractions commises pour son compte par ses dirigeants. Le salarié concerné peut porter plainte et agir pour obtenir les sommes dues, directement ou, avec son accord, par un syndicat ou une association.",
        "sources_ue_ajout": ["32019L1937 (art. 23)", "32023L0970 (art. 23)", "32009L0052 (art. 7, 10, 11, 12 et 13)", "32002L0014 (art. 8)",
                             "32008L0104 (art. 10)", "32019L1152 (art. 19)", "32019L1158 (art. 13)", "32000L0043 (art. 15)", "32006L0054 (art. 25)",
                             "31994L0033 (art. 14)", "32014L0067 (art. 20)", "32022L2041 (art. 13)"],
    },
    100: {
        "type_v3": ["FERMETURE"],
        "motif_v3": "Clause de fermeture (pilote consommation) : le juge ne peut étendre une contrainte nationale par analogie ni présumer l'exercice d'une faculté de durcissement ; règle de lecture des renvois aux directives. L'ancien article 100 (abrogation) devient l'article 103.",
        "livre": L6, "titre_section": T5,
        "titre": "Interprétation",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": "1. Les dispositions du présent code qui transposent un acte de l'Union s'interprètent conformément à cet acte et à la jurisprudence de la Cour de justice de l'Union européenne.\n"
                 "2. Les autres dispositions qui restreignent la liberté contractuelle ou la liberté d'entreprendre sont d'interprétation stricte. Elles ne peuvent être étendues par analogie à des situations qu'elles ne visent pas.\n"
                 "3. Lorsqu'un acte de l'Union auquel renvoie le présent code permet aux États membres d'imposer des obligations supplémentaires ou plus strictes, cette faculté n'est pas exercée, sauf disposition expresse du présent code.\n"
                 "4. Lorsque le présent code rend applicables des dispositions d'un acte de l'Union comme dispositions du présent code, les obligations que ces dispositions demandent aux États membres de mettre à la charge des employeurs s'imposent directement à ceux-ci, et les droits qu'elles demandent de reconnaître aux salariés leur sont directement reconnus. En cas de divergence entre un article du présent code et la disposition de l'Union qu'il transpose, celle-ci prévaut.",
        "sources_ue": [],
        "sources_const_juris": ["CJUE 13 nov. 1990, Marleasing, C-106/89 (interprétation conforme)", "Art. 4 DDHC"],
        "replaces_old": "—",
        "surtranspositions_supprimees": "Fermeture du code : interprétation stricte des contraintes nationales, facultés de durcissement réputées non exercées.",
    },
    101: {
        "type_v3": ["FERMETURE"],
        "motif_v3": "Le droit du travail est le domaine où le juge a le plus créé d'obligations sans texte (obligation de sécurité de résultat, reclassement, préjudice « nécessaire », requalifications) : cet article les ferme, sous réserve du droit de l'Union et de la responsabilité pour faute.",
        "livre": L6, "titre_section": T5,
        "titre": "Articulation avec le droit commun et la jurisprudence",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": "1. Les obligations de l'employeur envers le salarié sont celles que prévoient la loi, le droit de l'Union, les conventions et accords collectifs applicables et le contrat de travail. Le juge ne peut en créer aucune autre en l'absence de texte, notamment aucune obligation de sécurité de résultat, de reclassement, d'adaptation ou de maintien dans l'emploi, sans préjudice de la responsabilité de l'employeur pour faute.\n"
                 "2. Le préjudice n'est jamais présumé : sa réparation suppose la preuve d'un dommage certain et de son lien avec le manquement, sous réserve des indemnités forfaitaires prévues par le présent code.\n"
                 "3. Hors la qualification de la relation de travail prévue à l'article 2, la transformation d'un contrat à durée déterminée ou d'une mission d'intérim en contrat à durée indéterminée, ou la reconnaissance d'un nombre d'heures de travail non convenu, n'est encourue que dans les cas prévus aux articles 24, 27 et 29.",
        "sources_ue": [],
        "sources_const_juris": ["Cons. const. 82-144 DC (principe de responsabilité pour faute, réservé)", "Cass. soc. 28 févr. 2002 (obligation de sécurité de résultat, d'origine prétorienne)", "Cass. soc. 13 avr. 2016, n° 14-28.293 (fin du préjudice nécessaire)"],
        "replaces_old": "Obligations d'origine jurisprudentielle (sécurité de résultat, reclassement élargi, préjudice nécessaire, requalifications non prévues par la loi)",
        "surtranspositions_supprimees": "Le juge ne peut plus créer d'obligations ni de requalifications sans texte ; tout préjudice doit être prouvé.",
    },
    102: {
        "type_v3": ["FERMETURE"],
        "motif_v3": "Liste fermée des conséquences civiles des manquements, pour que le juge ne fixe pas lui-même nullités et indemnités faute de texte.",
        "livre": L6, "titre_section": T5,
        "titre": "Conséquences civiles des manquements",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": "1. Sauf disposition contraire du présent code ou d'un acte de l'Union, le manquement de l'employeur à une obligation du présent code n'entraîne que : a) l'exécution de l'obligation ou le paiement des sommes dues ; b) les conséquences propres prévues par l'article méconnu, telles que la nullité de l'article 66, la transformation du contrat prévue aux articles 24, 27 et 29 ou les indemnités des articles 24, 64 et 67 ; c) la réparation du préjudice prouvé.\n"
                 "2. Une irrégularité de forme ou de procédure n'entraîne ni la nullité de l'acte ni d'autre indemnité que la réparation du préjudice prouvé, dans la limite d'un mois de salaire, sauf lorsqu'elle porte sur une formalité exigée par le droit de l'Union.\n"
                 "3. Aucune peine privée ni aucun dommage et intérêt punitif ne peut être prononcé.",
        "sources_ue": [],
        "sources_const_juris": ["Art. 8 DDHC ; principe de sécurité juridique"],
        "replaces_old": "Sanctions civiles d'origine jurisprudentielle et indemnités pour irrégularité de procédure (ex-L1235-2)",
        "surtranspositions_supprimees": "Pas de nullité ni d'indemnité sans texte ; irrégularités de procédure plafonnées à un mois de salaire.",
    },
    103: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "Ancien article 100, renuméroté. Ajout d'une clause de sauvegarde : l'abrogation globale ne peut faire disparaître une transposition non reprise (risque R-08).",
        "livre": L6, "titre_section": T5,
        "titre": "Abrogation de l'ancien code, transferts hors code et entrée en vigueur",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": "1. À l'entrée en vigueur du présent code, l'ensemble des huit parties législative et réglementaire de l'ancien code du travail est abrogé, à l'exception des dispositions qui transposent un acte de l'Union non repris par le présent code, qui demeurent en vigueur jusqu'à leur reprise.\n"
                 "2. Les dispositions relatives à l'assurance chômage, à l'indemnisation des demandeurs d'emploi, aux services publics de l'emploi et à l'enseignement professionnel initial relèvent des régimes propres de protection sociale et d'éducation. Par exception au paragraphe 1, les dispositions législatives et réglementaires de l'ancien code relatives à ces matières ne sont pas abrogées : elles sont transférées à droit constant, sous réserve des modifications de forme rendues nécessaires, dans le code de la sécurité sociale pour les trois premières et dans le code de l'éducation pour la dernière.\n"
                 "3. Le présent code entre en vigueur douze mois après sa promulgation afin de permettre aux entreprises et aux salariés d'adapter librement leurs contrats et accords collectifs.",
        "sources_ue": [],
        "sources_const_juris": ["Principe de sécurité juridique (période transitoire d'adaptation de 12 mois)"],
        "replaces_old": "Ensemble de l'ancien code (11 594 articles en vigueur)",
        "surtranspositions_supprimees": "Abrogation des 11 594 articles actuels, avec clause de sauvegarde des transpositions non reprises.",
    },
}
