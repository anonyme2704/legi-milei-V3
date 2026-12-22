"""
Code du travail minimal (V1.0) — Livres I à III (Articles 1 à 50).
Principe directeur : liberté maximale des acteurs, strict plancher impératif du droit de l'UE
et du bloc de constitutionnalité, zéro surtransposition, primauté du contrat et de l'accord d'entreprise.
"""
from __future__ import annotations

LIVRES_1_3: list[dict] = [
    # =========================================================================
    # LIVRE I — PRINCIPES GÉNÉRAUX, LIBERTÉS ET ÉGALITÉ (Art. 1 à 18)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre I — Liberté contractuelle et hiérarchie des normes",
        "titre": "Principe de liberté contractuelle et de subsidiarité",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Les relations individuelles et collectives de travail reposent sur la liberté contractuelle "
            "et la liberté d'entreprendre. Tout ce qui n'est pas expressément interdit ou rendu impératif "
            "par une disposition d'ordre public du présent code est librement convenu par les parties au contrat "
            "de travail ou par accord d'entreprise."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Art. 4 DDHC (liberté contractuelle et liberté d'entreprendre, Cons. const. DC 81-132)"],
        "replaces_old": "Art. L1111-1 à L1121-1 (et principe général d'ordre public social absolu)",
        "surtranspositions_supprimees": "Fin de la présomption de contrainte légale exhaustive : renversement de la charge normative en faveur de la liberté des acteurs.",
    },
    {
        "num": 2,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre I — Liberté contractuelle et hiérarchie des normes",
        "titre": "Définition du contrat de travail et présomption d'indépendance",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. Le contrat de travail est la convention par laquelle une personne physique s'engage à exécuter "
            "une prestation de travail pour le compte et sous le lien de subordination juridique permanente "
            "d'un employeur, moyennant une rémunération.\n"
            "2. Les personnes physiques immatriculées en qualité de travailleurs indépendants, y compris lorsqu'elles "
            "recourent à une plateforme numérique d'intermédiation, sont présumées ne pas être liées par un contrat "
            "de travail. Cette présomption ne peut être renversée que par la preuve d'une subordination juridique "
            "effective et permanente caractérisée par le pouvoir de donner des ordres, d'en contrôler l'exécution "
            "et d'en sanctionner les manquements."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Cass. soc. 13 nov. 1996 (Société Générale)", "Sécurisation contre la requalification systématique des travailleurs indépendants"],
        "replaces_old": "Art. L8221-6, L7341-1 à L7345-6 (statut complexe des plateformes)",
        "surtranspositions_supprimees": "Suppression des régimes bureaucratiques spécifiques (ARPE, chartes sociales homologuées) et sécurisation juridique du travail indépendant.",
    },
    {
        "num": 3,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre I — Liberté contractuelle et hiérarchie des normes",
        "titre": "Hiérarchie des normes et caractère supplétif",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. Les dispositions du présent code expressément qualifiées d'ordre public s'imposent à tout contrat "
            "et à tout accord collectif.\n"
            "2. Toutes les autres dispositions du présent code ont un caractère supplétif : elles ne s'appliquent "
            "qu'à défaut de stipulation contraire du contrat individuel de travail ou d'un accord d'entreprise.\n"
            "3. En cas de concours entre un accord d'entreprise et une convention de branche volontairement applicable "
            "au sens de l'article 93, l'accord d'entreprise prévaut en toutes matières."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Inspiration directe du Code des obligations suisse (art. 319–362)"],
        "replaces_old": "Art. L2251-1 à L2253-3 (blocs de branche verrouillés 1, 2 et 3)",
        "surtranspositions_supprimees": "Suppression définitive des 13 matières verrouillées au niveau de la branche (bloc 1) et du principe de faveur asymétrique.",
    },
    {
        "num": 4,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre I — Liberté contractuelle et hiérarchie des normes",
        "titre": "Liberté d'entreprendre et pouvoir d'organisation",
        "nature": "ORDRE_PUBLIC_CONSTITUTION",
        "texte": (
            "L'employeur détermine librement l'organisation, la stratégie économique, la localisation, "
            "les effectifs et les méthodes de production de l'entreprise. Le juge ne peut en aucun cas "
            "substituer son appréciation de l'opportunité économique ou managériale à celle de l'employeur."
        ),
        "sources_ue": ["Charte DFUE art. 16 (liberté d'entreprise)"],
        "sources_const_juris": ["Art. 4 DDHC", "Cass. Ass. plén. 8 déc. 2000 (SAT)"],
        "replaces_old": "Jurisprudence éparse et contrôles intrusifs sur les choix de gestion",
        "surtranspositions_supprimees": "Interdiction expresse du contrôle judiciaire d'opportunité économique.",
    },
    {
        "num": 5,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre I — Liberté contractuelle et hiérarchie des normes",
        "titre": "Exécution de bonne foi et libertés individuelles",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Le contrat de travail est exécuté de bonne foi par chacune des parties. Nul ne peut apporter "
            "aux droits et libertés individuelles des restrictions qui ne seraient ni justifiées par la nature "
            "de la tâche à accomplir ni proportionnées au but recherché."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Art. 1104 Code civil", "CEDH art. 8"],
        "replaces_old": "Art. L1121-1, L1222-1",
        "surtranspositions_supprimees": "Formulation concise unique remplaçant des dizaines d'articles redondants.",
    },
    {
        "num": 6,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre II — Droits fondamentaux, égalité et non-discrimination",
        "titre": "Interdiction du travail forcé et âge minimal d'admission (15 ans)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Le travail forcé ou obligatoire est interdit.\n"
            "2. L'admission au travail des enfants de moins de quinze ans ou soumis à l'obligation scolaire "
            "à temps plein est interdite, sauf travaux légers ou activités culturelles, artistiques, sportives "
            "ou publicitaires autorisés dans les strictes limites prévues aux articles 4 et 5 de la directive 94/33/CE."
        ),
        "sources_ue": ["31994L0033 (Directive 94/33/CE, art. 4 et 5)"],
        "sources_const_juris": ["CEDH art. 4", "Charte DFUE art. 5 et 32"],
        "replaces_old": "Art. L4153-1 à L4153-9, L7124-1 à L7124-35",
        "surtranspositions_supprimees": "Alignement strict sur le seuil UE de 15 ans (vs 16 ans français) et suppression des autorisations préfectorales redondantes.",
    },
    {
        "num": 7,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre II — Droits fondamentaux, égalité et non-discrimination",
        "titre": "Interdiction générale des discriminations",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Toute discrimination directe ou indirecte en matière d'accès à l'emploi, de conditions de travail, "
            "de rémunération, de promotion ou de rupture du contrat fondée sur le sexe, l'origine raciale ou ethnique, "
            "la religion ou les convictions, le handicap, l'âge ou l'orientation sexuelle est interdite.\n"
            "2. Ne constitue pas une discrimination une différence de traitement fondée sur une exigence "
            "professionnelle essentielle et déterminante ou sur un objectif légitime servi par des moyens "
            "appropriés et nécessaires, conformément au droit de l'Union européenne."
        ),
        "sources_ue": [
            "32000L0078 (Directive 2000/78/CE, art. 1, 2, 4, 6)",
            "32006L0054 (Directive 2006/54/CE, art. 14)",
            "Directive 2000/43/CE",
        ],
        "sources_const_juris": ["Préambule 1946 al. 5", "Charte DFUE art. 21"],
        "replaces_old": "Art. L1132-1 à L1134-10 (liste française hypertrophiée à 26 critères)",
        "surtranspositions_supprimees": "Recentré sur les seuls critères impératifs du droit de l'UE (6 critères fondamentaux) au lieu des 26 critères extensifs source d'insécurité juridique.",
    },
    {
        "num": 8,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre II — Droits fondamentaux, égalité et non-discrimination",
        "titre": "Aménagements raisonnables en faveur des personnes handicapées",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "L'employeur prend, en fonction des besoins dans une situation concrète, les mesures appropriées "
            "pour permettre à un travailleur handicapé d'accéder à un emploi, de l'exercer ou d'y progresser, "
            "sauf si ces mesures imposent à l'employeur une charge disproportionnée. Aucun quota obligatoire "
            "d'emploi ni contribution fiscale punitive spécifique n'est imposé par le présent code."
        ),
        "sources_ue": ["32000L0078 (Directive 2000/78/CE, art. 5)"],
        "sources_const_juris": ["CJUE C-335/11 (HK Danmark)"],
        "replaces_old": "Art. L5212-1 à L5213-23 (OETH 6 % et taxe AGEFIPH obligatoire dès 20 salariés)",
        "surtranspositions_supprimees": "Suppression du quota administratif de 6 % et de la contribution punitive AGEFIPH (100 % franco-français), remplacement par l'aménagement raisonnable UE.",
    },
    {
        "num": 9,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre II — Droits fondamentaux, égalité et non-discrimination",
        "titre": "Égalité de rémunération entre femmes et hommes",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Pour un même travail ou un travail auquel est attribuée une valeur égale selon des critères objectifs "
            "non sexistes, toute discrimination directe ou indirecte fondée sur le sexe dans l'ensemble des éléments "
            "et conditions de rémunération est interdite."
        ),
        "sources_ue": ["32006L0054 (Directive 2006/54/CE, art. 4)", "Art. 157 TFUE"],
        "sources_const_juris": ["Préambule 1946 al. 3"],
        "replaces_old": "Art. L3221-1 à L3221-10, L1142-1 à L1146-3",
        "surtranspositions_supprimees": "Suppression des plans d'action annuels imposés et des pénalités administratives de 1 % de la masse salariale.",
    },
    {
        "num": 10,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre II — Droits fondamentaux, égalité et non-discrimination",
        "titre": "Transparence des rémunérations (strict plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Les candidats à un emploi reçoivent, avant l'entretien ou dans l'offre, une information sur la "
            "rémunération initiale ou sa fourchette fondée sur des critères objectifs.\n"
            "2. Tout salarié a droit de demander par écrit les informations relatives à son niveau de rémunération "
            "et aux niveaux moyens, ventilés par sexe, des catégories de salariés accomplissant un travail identique "
            "ou de valeur égale.\n"
            "3. Les employeurs comptant au moins cent salariés communiquent les indicateurs d'écart de rémunération "
            "selon la périodicité minimale fixée à l'article 9 de la directive (UE) 2023/970 (annuelle dès 250 salariés, "
            "triennale entre 100 et 249 salariés). Une évaluation conjointe n'est requise que si un écart d'au moins "
            "5 % dans une catégorie n'est ni justifié par des critères objectifs ni corrigé dans les six mois."
        ),
        "sources_ue": ["32023L0970 (Directive (UE) 2023/970, art. 5, 7, 9 et 10)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1142-8 à L1142-10 (Index égalité Pénicaud dès 50 salariés + quotas Rixain)",
        "surtranspositions_supprimees": "Suppression de l'Index Pénicaud (seuil 50 salariés) et des quotas de cadres dirigeants ; alignement strict sur le seuil UE de 100 salariés.",
    },
    {
        "num": 11,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre II — Droits fondamentaux, égalité et non-discrimination",
        "titre": "Interdiction du harcèlement moral, sexuel et discriminatoire",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Est interdit et assimilé à une discrimination tout comportement non désiré, verbal, non verbal ou physique, "
            "à connotation sexuelle ou lié à l'un des motifs visés à l'article 7, ayant pour objet ou pour effet de porter "
            "atteinte à la dignité d'une personne et de créer un environnement intimidant, hostile, dégradant, humiliant "
            "ou offensant. L'exercice normal et proportionné du pouvoir de direction ou d'évaluation ne constitue pas un harcèlement.\n4. Aucun salarié ne doit subir les agissements répétés de harcèlement moral qui ont pour objet ou pour effet une dégradation de ses conditions de travail susceptible de porter atteinte à ses droits et à sa dignité, d'altérer sa santé physique ou mentale ou de compromettre son avenir professionnel. Nul ne peut subir de mesure défavorable pour les avoir subis, refusés ou relatés de bonne foi. L'employeur les prévient et sanctionne leur auteur. Ils sont punis comme le prévoit l'article 105."
        ),
        "sources_ue": ["32000L0078 (Directive 2000/78/CE, art. 2 § 3)", "32006L0054 (Directive 2006/54/CE, art. 2 § 1 c-d)"],
        "sources_const_juris": ["Définition exacte des directives UE mettant fin à la dérive contentieuse sur le management"],
        "replaces_old": "Art. L1152-1 à L1155-2 (référent harcèlement obligatoire dès 250 salariés, affichages)",
        "surtranspositions_supprimees": "Suppression des référents harcèlement obligatoires et sécurisation explicite de l'exercice normal du pouvoir de direction.",
    },
    {
        "num": 12,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre II — Droits fondamentaux, égalité et non-discrimination",
        "titre": "Protection des lanceurs d'alerte (seuil unique UE de 50 salariés)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Les entreprises employant au moins cinquante salariés mettent en place un canal interne confidentiel "
            "de réception et de suivi des signalements relatifs aux violations du droit de l'Union européenne visées "
            "à l'article 2 de la directive (UE) 2019/1937. Les entreprises de cinquante à deux cent quarante-neuf "
            "salariés peuvent mutualiser ce canal.\n"
            "2. Aucune mesure de représailles, y compris le licenciement, ne peut être prise contre un salarié ayant "
            "effectué de bonne foi un signalement conforme à la directive précitée."
        ),
        "sources_ue": ["32019L1937 (Directive (UE) 2019/1937, art. 2, 8 et 19)"],
        "sources_const_juris": [],
        "replaces_old": "Loi Waserman 2022 (surtransposition élargissant le périmètre au-delà du droit UE)",
        "surtranspositions_supprimees": "Dispense totale sous 50 salariés, mutualisation autorisée jusqu'à 249 salariés, périmètre recentré sur l'art. 2 de la directive.",
    },
    {
        "num": 13,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre II — Droits fondamentaux, égalité et non-discrimination",
        "titre": "Charge de la preuve en matière de discrimination",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Lorsque le salarié ou le candidat présente devant le juge des faits précis et concordants permettant "
            "de présumer l'existence d'une discrimination au sens des articles 7, 9 ou 11, il incombe à l'employeur "
            "de prouver que sa décision est justifiée par des éléments objectifs étrangers à toute discrimination."
        ),
        "sources_ue": ["32000L0078 (Directive 2000/78/CE, art. 10)", "32006L0054 (Directive 2006/54/CE, art. 19)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1134-1",
        "surtranspositions_supprimees": "Limité strictement au champ des discriminations UE (droit commun de la preuve applicable à tout autre litige).",
    },
    {
        "num": 14,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre III — Liberté syndicale, droit de grève et règles transversales",
        "titre": "Liberté syndicale",
        "nature": "ORDRE_PUBLIC_CONSTITUTION",
        "texte": (
            "Tout salarié peut librement adhérer au syndicat de son choix, ne pas se syndiquer ou se retirer à tout "
            "moment. Les syndicats se constituent et s'administrent librement sans autorisation préalable. Ils se "
            "financent par les cotisations de leurs adhérents ; aucune contribution financière obligatoire à la charge "
            "des employeurs ou de l'État n'est instituée par le présent code."
        ),
        "sources_ue": ["Charte DFUE art. 12 et 28"],
        "sources_const_juris": ["Préambule 1946 al. 6", "CEDH art. 11 (liberté syndicale négative)"],
        "replaces_old": "Art. L2111-1 à L2146-2 (contribution fonds paritaire 0,016 %, critères lourds de représentativité, locaux et crédits d'heures syndicaux imposés)",
        "surtranspositions_supprimees": "Suppression de la taxe syndicale patronale (AGFPN), des seuils bureaucratiques de représentativité et des moyens syndicaux imposés à l'entreprise.",
    },
    {
        "num": 15,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre III — Liberté syndicale, droit de grève et règles transversales",
        "titre": "Droit de grève et liberté du travail",
        "nature": "ORDRE_PUBLIC_CONSTITUTION",
        "texte": (
            "1. Le droit de grève s'exerce par la cessation collective, concertée et totale du travail en vue d'appuyer "
            "des revendications professionnelles. Il suspend le contrat de travail et la rémunération à due proportion "
            "de la durée d'absence ; son exercice licite ne peut motiver aucune sanction ni licenciement.\n"
            "2. L'occupation des locaux, le blocage des accès ou toute entrave à la liberté du travail des salariés "
            "non grévistes sont illicites et constituent une faute grave. Dans les services publics et activités "
            "essentielles à la sécurité ou à la continuité de la vie nationale, un préavis individuel de quarante-huit "
            "heures et un service minimal sont assurés."
        ),
        "sources_ue": ["Charte DFUE art. 28"],
        "sources_const_juris": ["Préambule 1946 al. 7", "Cons. const. DC 79-105 (conciliation droit de grève / continuité)"],
        "replaces_old": "Art. L2511-1 à L2526-1",
        "surtranspositions_supprimees": "Codification claire de la liberté du travail des non-grévistes et interdiction explicite des blocages.",
    },
    {
        "num": 16,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre III — Liberté syndicale, droit de grève et règles transversales",
        "titre": "Protection des données personnelles au travail",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Le traitement des données à caractère personnel des candidats et des salariés est exclusivement régi "
            "par le règlement (UE) 2016/679 (RGPD). Aucune formalité ou consultation préalable supplémentaire n'est "
            "exigée par le présent code."
        ),
        "sources_ue": ["32016R0679 (RGPD, art. 6 et 88)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1222-4, L2312-38 (consultation préalable CSE sur chaque outil numérique)",
        "surtranspositions_supprimees": "Zéro surcouche nationale au-delà du RGPD (application directe du règlement UE).",
    },
    {
        "num": 17,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre III — Liberté syndicale, droit de grève et règles transversales",
        "titre": "Loyauté et recevabilité de la preuve",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Dans un litige du travail, une preuve obtenue sans respect préalable de l'ensemble des formalités "
            "d'information demeure recevable lorsqu'elle est indispensable à l'exercice du droit à la preuve et que "
            "l'atteinte portée aux droits antinomiques demeure strictement proportionnée au but poursuivi."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Cass. Ass. plén. 22 déc. 2023, n° 20-20.648", "CEDH art. 6 § 1"],
        "replaces_old": "Jurisprudence ancienne rigide sur l'irrecevabilité automatique des preuves",
        "surtranspositions_supprimees": "Codification directe de l'arrêt d'Assemblée plénière 2023 pour sécuriser la preuve de la fraude ou de la faute.",
    },
    {
        "num": 18,
        "livre": "Livre I — Principes généraux, libertés et égalité",
        "titre_section": "Titre III — Liberté syndicale, droit de grève et règles transversales",
        "titre": "Décompte des effectifs et calcul des délais",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. Les effectifs mentionnés aux articles 10, 12, 71 et 85 sont calculés en équivalent temps plein sur la "
            "moyenne des douze derniers mois civils. Le franchissement à la hausse d'un seuil d'effectif ne produit "
            "effet qu'après trois années civiles consécutives au-dessus du seuil.\n"
            "2. Sauf disposition contraire, les délais prévus par le présent code sont calculés conformément au "
            "règlement (CEE, Euratom) n° 1182/71 du Conseil."
        ),
        "sources_ue": ["Règlement (CEE, Euratom) n° 1182/71"],
        "sources_const_juris": ["Loi PACTE (principe de neutralisation des effets de seuil)"],
        "replaces_old": "Art. L1111-2, L1111-3 et multiples modes de décompte contradictoires entre codes",
        "surtranspositions_supprimees": "Règle unique de calcul des effectifs et suppression des 15 seuils sociaux intermédiaires (11, 20, 25, 300, etc.).",
    },

    # =========================================================================
    # LIVRE II — FORMATION, EXÉCUTION ET FORMES DU CONTRAT (Art. 19 à 36)
    # =========================================================================
    {
        "num": 19,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre I — Conclusion, information et période d'essai",
        "titre": "Liberté de recrutement et de forme du contrat",
        "nature": "SUPPLETIF",
        "texte": (
            "L'employeur choisit librement ses collaborateurs dans le respect de l'article 7. Le contrat de travail "
            "est formé par le simple échange des consentements, sur support papier ou électronique, dans la langue "
            "convenue par les parties dès lors que le salarié la comprend, sous réserve de l'information écrite "
            "prévue à l'article 20."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 3)"],
        "sources_const_juris": ["Liberté contractuelle"],
        "replaces_old": "Art. L1221-1 à L1221-18 (obligation de rédaction en français même entre anglophones, DPAE complexe, registres papier)",
        "surtranspositions_supprimees": "Suppression des formalités d'embauche multiples et de l'obligation de traduction française lorsque le salarié maîtrise la langue du contrat.",
    },
    {
        "num": 20,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre I — Conclusion, information et période d'essai",
        "titre": "Information écrite sur les conditions essentielles (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Au plus tard le septième jour calendaire suivant le début de la relation de travail, l'employeur remet "
            "au salarié, sur support papier ou électronique, les informations essentielles suivantes : identité des "
            "parties, lieu de travail, intitulé ou description sommaire de l'emploi, date de début, durée et fin "
            "prévisible en cas de contrat à durée déterminée, durée de la période d'essai, rémunération et périodicité "
            "de versement, durée normale ou organisation prévisible du travail.\n"
            "2. Au plus tard dans le délai d'un mois, l'employeur communique les informations relatives au congé annuel "
            "payé, au préavis de rupture, aux accords collectifs éventuellement applicables et à l'organisme de "
            "sécurité sociale destinataire des cotisations.\n"
            "3. Le contrat de travail écrit comportant ces mentions vaut remise intégrale de cette information."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 4 et 5)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1221-5-1, R1221-34 à R1221-41",
        "surtranspositions_supprimees": "Transposition exacte des 7 jours / 1 mois de la directive 2019/1152 sans mentions superflues.",
    },
    {
        "num": 21,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre I — Conclusion, information et période d'essai",
        "titre": "Modification des conditions de travail",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Toute modification portant sur les éléments visés à l'article 20 est notifiée par écrit au salarié "
            "au plus tard le jour de sa prise d'effet.\n"
            "2. Sauf stipulation contraire du contrat ou accord d'entreprise, la baisse de la rémunération fixe et "
            "le changement de qualification requièrent l'accord exprès du salarié ; les aménagements de lieu de travail "
            "dans un même bassin d'emploi, d'horaires ou de tâches relèvent du pouvoir d'organisation de l'employeur."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 6)"],
        "sources_const_juris": ["Clarification de la distinction modification du contrat / changement des conditions de travail"],
        "replaces_old": "Art. L1222-6 (délai rigide d'1 mois LRAR), jurisprudence complexe sur les clauses de mobilité",
        "surtranspositions_supprimees": "Fin du formalisme rigide d'un mois par LRAR et clarification nette du pouvoir d'adaptation de l'employeur.",
    },
    {
        "num": 22,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre I — Conclusion, information et période d'essai",
        "titre": "Période d'essai (plafond strict UE de 6 mois)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Le contrat à durée indéterminée peut prévoir une période d'essai librement fixée par les parties "
            "dans la limite de six mois. Elle est prolongée d'une durée équivalente en cas d'absence du salarié. "
            "Pour les fonctions d'encadrement ou lorsque l'intérêt du salarié le justifie, une prolongation peut être "
            "convenue dans les conditions de l'article 8, paragraphe 2, de la directive (UE) 2019/1152.\n"
            "2. Pour un contrat à durée déterminée, la période d'essai est proportionnée à la durée prévue et ne "
            "peut être réitérée lors d'un renouvellement sur la même fonction.\n"
            "3. Pendant la période d'essai, chaque partie peut rompre librement le contrat par écrit, sans motif ni "
            "indemnité. À défaut de délai convenu au contrat, un délai de prévenance supplétif de quarante-huit heures "
            "(moins d'un mois de présence) ou de sept jours (au-delà) s'applique."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 8)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1221-19 à L1221-26 (durées différenciées 2/3/4 mois selon catégories ouvriers/TAM/cadres + renouvellement verrouillé par accord de branche)",
        "surtranspositions_supprimees": "Unification à 6 mois maximum pour tous les salariés (plafond exact de la directive 2019/1152) sans dépendre d'un accord de branche.",
    },
    {
        "num": 23,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre I — Conclusion, information et période d'essai",
        "titre": "Emploi parallèle et cumul d'activités",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "L'employeur ne peut interdire de manière générale et absolue à un salarié d'exercer un autre emploi "
            "en dehors de son horaire de travail, sauf incompatibilité fondée sur des motifs objectifs tels que "
            "la santé et la sécurité, la protection de la confidentialité des affaires, la prévention des conflits "
            "d'intérêts ou le respect des plafonds horaires prévus au Livre III."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 9)"],
        "sources_const_juris": [],
        "replaces_old": "Jurisprudence restrictive sur les clauses d'exclusivité + art. L8261-1",
        "surtranspositions_supprimees": "Règle unique transparente conforme à l'art. 9 de la directive 2019/1152.",
    },
    {
        "num": 24,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre I — Conclusion, information et période d'essai",
        "titre": "Prévisibilité minimale des horaires variables",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Lorsque le rythme de travail est entièrement ou majoritairement imprévisible, le salarié ne peut être tenu "
            "de travailler que dans les jours et heures de référence convenus au contrat et moyennant un délai de "
            "prévenance raisonnable fixé par le contrat ou, à défaut, de vingt-quatre heures."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 10)"],
        "sources_const_juris": [],
        "replaces_old": "Régimes complexes de modulation / astreintes / temps partiel modulé",
        "surtranspositions_supprimees": "Autorisation claire des horaires flexibles/variables dans le strict respect de l'art. 10 UE.",
    },
    {
        "num": 25,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre I — Conclusion, information et période d'essai",
        "titre": "Formation légalement obligatoire (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Lorsqu'une formation est rendue obligatoire par le droit de l'Union européenne ou la loi pour l'exercice "
            "du travail convenu, elle est fournie gratuitement au salarié, compte comme temps de travail et, dans "
            "la mesure du possible, a lieu pendant les heures de travail. Aucune autre obligation générale de formation, "
            "d'entretien professionnel ou de contribution administrative aux opérateurs de compétences n'est imposée "
            "par le présent code."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 13)"],
        "sources_const_juris": [],
        "replaces_old": "Toute la Partie 6 du Code du travail (~1 500 articles : OPCO, CPF, Qualiopi, entretiens professionnels tous les 2/6 ans, abondements punitifs)",
        "surtranspositions_supprimees": "Suppression complète des ~1 500 articles bureaucratiques de la Partie 6 et des entretiens professionnels sanctionnés.",
    },
    {
        "num": 26,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre II — Contrats à durée déterminée, temps partiel et intérim",
        "titre": "Liberté de conclusion du contrat à durée déterminée (CDD)",
        "nature": "SUPPLETIF",
        "texte": (
            "1. Les parties peuvent librement conclure un contrat à durée déterminée, quel que soit l'objet ou la "
            "nature de l'activité, sans avoir à justifier d'un cas légal limitatif de recours.\n"
            "2. À l'échéance du terme convenu, le contrat cesse de plein droit sans indemnité légale de précarité, "
            "sauf stipulation contraire du contrat ou d'un accord d'entreprise."
        ),
        "sources_ue": ["31999L0070 (Directive 1999/70/CE — ne réglemente QUE les CDD successifs, jamais le 1er CDD !)", "CJUE C-144/04 (Mangold)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1242-1 à L1243-13 (liste limitative des motifs de CDD, requalification automatique en CDI, prime de précarité de 10 %)",
        "surtranspositions_supprimees": "Suppression intégrale de la liste restrictive française des motifs de CDD, du délai de carence et de la taxe/prime de précarité obligatoire de 10 %.",
    },
    {
        "num": 27,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre II — Contrats à durée déterminée, temps partiel et intérim",
        "titre": "Prévention de l'abus de CDD successifs et égalité de traitement (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Conformément à la clause 5 de l'accord-cadre annexé à la directive 1999/70/CE, la durée totale "
            "cumulée de contrats à durée déterminée successifs conclus entre un même employeur et un même salarié "
            "sur un même poste ne peut excéder trente-six mois, sauf raison objective tenant notamment à un "
            "remplacement, à un projet déterminé ou à une activité saisonnière. Au-delà, la relation se poursuit à "
            "durée indéterminée.\n"
            "2. Les salariés en contrat à durée déterminée ne peuvent être traités de manière moins favorable que "
            "les salariés comparables à durée indéterminée du seul fait de la durée de leur contrat, selon le "
            "principe du prorata temporis."
        ),
        "sources_ue": ["31999L0070 (Directive 1999/70/CE, clauses 4 et 5)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1242-8 à L1244-4 (plafond 18 mois, 2 renouvellements, délai de carence au tiers/moitié, taxe bonus-malus chômage)",
        "surtranspositions_supprimees": "Activation d'un seul garde-fou minimal UE (36 mois sur CDD successifs) au lieu des 3 verrous cumulatifs français + suppression du délai de carence.",
    },
    {
        "num": 28,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre II — Contrats à durée déterminée, temps partiel et intérim",
        "titre": "Travail à temps partiel (liberté de durée)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Les parties fixent librement toute durée du travail inférieure à la durée pratiquée dans l'entreprise, "
            "sans durée hebdomadaire minimale imposée ni majoration légale obligatoire des heures complémentaires.\n"
            "2. Les salariés à temps partiel bénéficient des mêmes conditions d'emploi que les salariés comparables "
            "à temps plein, selon le principe du prorata temporis."
        ),
        "sources_ue": ["31997L0081 (Directive 97/81/CE, clause 4)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3123-1 à L3123-38 (plancher français de 24 h/semaine, plafonnement des heures complémentaires au 1/10e, majoration 10 %/25 %, coupures quotidiennes)",
        "surtranspositions_supprimees": "Suppression totale du plancher de 24 h/semaine et de l'usine à gaz des heures complémentaires.",
    },
    {
        "num": 29,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre II — Contrats à durée déterminée, temps partiel et intérim",
        "titre": "Travail intérimaire (strict plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Le recours au travail intérimaire par l'intermédiaire d'une entreprise de travail temporaire est libre, "
            "sans liste limitative de motifs ni indemnité légale obligatoire de fin de mission.\n"
            "2. Pendant la durée de leur mission, les travailleurs intérimaires bénéficient au moins des conditions "
            "essentielles de travail et d'emploi (durée, repos, congés, rémunération de base et santé-sécurité) "
            "applicables s'ils avaient été recrutés directement par l'entreprise utilisatrice pour le même poste.\n"
            "3. Toute clause interdisant ou empêchant l'embauche du travailleur intérimaire par l'entreprise "
            "utilisatrice à l'issue de la mission est nulle."
        ),
        "sources_ue": ["32008L0104 (Directive 2008/104/CE, art. 4, 5 et 6)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1251-1 à L1251-64 (motifs restrictifs, prime précarité 10 %, délais de carence, plafonds 18 mois)",
        "surtranspositions_supprimees": "Suppression des motifs restrictifs, des délais de carence et de la prime obligatoire de 10 %.",
    },
    {
        "num": 30,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre III — Exécution, discipline et suspension du contrat",
        "titre": "Télétravail et travail à distance",
        "nature": "SUPPLETIF",
        "texte": (
            "Le télétravail, régulier ou occasionnel, est librement convenu par accord individuel ou d'entreprise, "
            "sans formalisme particulier ni obligation légale d'indemnité forfaitaire. Sauf stipulation contraire, "
            "le salarié en télétravail bénéficie des mêmes droits et obligations que le salarié travaillant dans les "
            "locaux de l'entreprise."
        ),
        "sources_ue": ["Accord-cadre européen 2002 (non contraignant)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1222-9 à L1222-11 (obligation de motiver le refus, charte soumise au CSE)",
        "surtranspositions_supprimees": "100 % contractuel, aucune obligation de charte ni de consultation CSE.",
    },
    {
        "num": 31,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre III — Exécution, discipline et suspension du contrat",
        "titre": "Clauses de confidentialité et de non-concurrence",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. Le salarié est tenu à la confidentialité sur les secrets d'affaires de l'entreprise pendant le contrat "
            "et après sa rupture.\n"
            "2. Une clause de non-concurrence post-contractuelle n'est valable que si elle est écrite, limitée dans "
            "le temps (au plus vingt-quatre mois), dans l'espace et aux fonctions exercées, indispensable à la "
            "protection des intérêts légitimes de l'entreprise, et assortie d'une contrepartie financière convenue. "
            "L'employeur peut y renoncer par écrit lors de la rupture."
        ),
        "sources_ue": ["Directive (UE) 2016/943 (secrets d'affaires)"],
        "sources_const_juris": ["Cass. soc. 10 juill. 2002 (conditions cumulatives de validité)"],
        "replaces_old": "Jurisprudence non codifiée dans le Code du travail actuel (source majeure de litiges)",
        "surtranspositions_supprimees": "Codification claire avec plafond légal de 24 mois et faculté de renonciation sécurisée.",
    },
    {
        "num": 32,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre III — Exécution, discipline et suspension du contrat",
        "titre": "Détachement transnational de travailleurs (strict noyau dur UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "L'entreprise établie hors de France qui détache temporairement un salarié sur le territoire français "
            "applique exclusivement les dispositions d'ordre public du présent code relatives aux durées maximales "
            "de travail, repos, congé annuel payé de quatre semaines, égalité de traitement et santé-sécurité, "
            "conformément à la directive 96/71/CE modifiée par la directive (UE) 2018/957. Les formalités déclaratives "
            "sont limitées au strict nécessaire permis par l'article 9 de la directive 2014/67/UE."
        ),
        "sources_ue": ["31996L0071 (Directive 96/71/CE modifiée 2018/957/UE)", "Directive 2014/67/UE art. 9"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1261-1 à L1265-8 (SIPSI, représentant en France obligatoire, carte BTP, sanctions administratives lourdes)",
        "surtranspositions_supprimees": "Suppression des surcouches déclaratives françaises sanctionnées par la Commission et la CJUE.",
    },
    {
        "num": 33,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre III — Exécution, discipline et suspension du contrat",
        "titre": "Pouvoir disciplinaire",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "L'employeur peut prononcer une sanction proportionnée à tout manquement fautif du salarié, après lui "
            "avoir permis de présenter ses observations écrites ou orales. Aucun fait fautif ne peut donner lieu à "
            "sanction au-delà de deux mois à compter du jour où l'employeur en a eu connaissance. L'établissement "
            "d'un règlement intérieur n'est pas obligatoire."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Droits de la défense et proportionnalité"],
        "replaces_old": "Art. L1311-1 à L1334-1 (règlement intérieur obligatoire dès 50 salariés, contrôle DREETS, procédure disciplinaire rigide)",
        "surtranspositions_supprimees": "Suppression du règlement intérieur obligatoire et du contrôle administratif de l'inspecteur du travail.",
    },
    {
        "num": 34,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre III — Exécution, discipline et suspension du contrat",
        "titre": "Maladie et accident",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. La maladie ou l'accident médicalement constaté suspend le contrat de travail. Le salarié ne peut "
            "être licencié en raison de son état de santé.\n"
            "2. L'indemnisation des arrêts de travail relève du régime de sécurité sociale ou, à titre facultatif, "
            "du contrat ou d'un accord d'entreprise.\n"
            "3. Une absence prolongée ou répétée perturbant objectivement le fonctionnement de l'entreprise et "
            "nécessitant le remplacement définitif du salarié constitue un motif objectif de résiliation au sens de "
            "l'article 65."
        ),
        "sources_ue": ["32000L0078 (non-discrimination liée au handicap)"],
        "sources_const_juris": ["Cass. soc. 13 mars 2001 (perturbation objective du fonctionnement de l'entreprise)"],
        "replaces_old": "Art. L1226-1 à L1226-24 (maintien de salaire patronal obligatoire, visites de reprise rigides, reclassement tentaculaire)",
        "surtranspositions_supprimees": "Clarification du remplacement définitif et suppression du complément employeur obligatoire imposé par la loi.",
    },
    {
        "num": 35,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre III — Exécution, discipline et suspension du contrat",
        "titre": "Maternité et protection de la grossesse (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. La salariée enceinte bénéficie d'un congé de maternité continu d'au moins quatorze semaines, "
            "réparties avant et après l'accouchement et incluant au moins deux semaines obligatoires, indemnisé "
            "par la sécurité sociale.\n"
            "2. Pendant la grossesse médicalement notifiée et jusqu'au terme du congé de maternité, le licenciement "
            "est interdit, sauf cas exceptionnel non lié à l'état de grossesse (faute grave ou impossibilité de "
            "maintenir le contrat pour un motif étranger à la grossesse).\n"
            "3. Lorsque le poste présente un risque spécifique avéré pour la grossesse ou l'allaitement au sens "
            "des annexes de la directive 92/85/CEE, l'employeur procède à un aménagement ou à une dispense de travail."
        ),
        "sources_ue": ["31992L0085 (Directive 92/85/CEE, art. 5, 8 et 10)"],
        "sources_const_juris": ["Préambule 1946 al. 11"],
        "replaces_old": "Art. L1225-1 à L1225-34 (16 à 26 semaines + 10 semaines de protection post-congé supplémentaires)",
        "surtranspositions_supprimees": "Alignement strict sur le plancher UE de 14 semaines (les durées supérieures relèvent du contrat ou de la sécurité sociale).",
    },
    {
        "num": 36,
        "livre": "Livre II — Formation, exécution et formes du contrat",
        "titre_section": "Titre III — Exécution, discipline et suspension du contrat",
        "titre": "Congés familiaux (strict plancher UE 2019/1158)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. À l'occasion de la naissance d'un enfant, le père ou second parent bénéficie d'un congé de paternité "
            "de dix jours ouvrables indemnisé par la sécurité sociale au moins au niveau de l'indemnité maladie.\n"
            "2. Chaque parent dispose d'un droit individuel à un congé parental de quatre mois jusqu'aux huit ans "
            "de l'enfant, dont deux mois non transférables, indemnisé le cas échéant par la sécurité sociale et "
            "sans charge salariale obligatoire pour l'employeur.\n"
            "3. Tout salarié bénéficie de cinq jours ouvrables par an de congé d'aidant non rémunéré pour apporter "
            "des soins personnels à un proche souffrant d'une affection médicale grave, ainsi que d'un droit d'absence "
            "non rémunéré pour force majeure familiale urgente.\n"
            "4. Tout autre congé pour événement familial ou convenance personnelle relève librement du contrat ou "
            "d'un accord d'entreprise."
        ),
        "sources_ue": ["32019L1158 (Directive (UE) 2019/1158, art. 4, 5, 6 et 7)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1225-35 à L1225-72, L3142-1 à L3142-130 (25 jours paternité, 3 ans congé parental, congés mariage/PACS/déménagement/sabbatique/création d'entreprise/solidarité/formation syndicale)",
        "surtranspositions_supprimees": "Suppression des dizaines de congés spéciaux franco-français et retour au plancher exact de la directive 2019/1158.",
    },

    # =========================================================================
    # LIVRE III — TEMPS DE TRAVAIL, REPOS ET CONGÉS (Art. 37 à 50)
    # =========================================================================
    {
        "num": 37,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre I — Durée libre du travail et plafonds UE",
        "titre": "Liberté de fixation de la durée du travail (abrogation des 35 heures)",
        "nature": "SUPPLETIF",
        "texte": (
            "1. Il n'existe aucune durée légale uniforme hebdomadaire du travail. La durée du travail — hebdomadaire, "
            "mensuelle ou annuelle — ainsi que les modalités de rémunération ou de majoration éventuelle des heures "
            "accomplies au-delà de la durée convenue sont librement fixées par le contrat de travail ou par accord "
            "d'entreprise, dans le seul respect des plafonds impératifs du présent Livre.\n"
            "2. À défaut de stipulation contractuelle, toute heure effectuée à la demande de l'employeur au-delà de "
            "la durée convenue est rémunérée au taux horaire normal convenu au contrat."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE — aucune durée légale de 35h ni majoration légale d'heures supplémentaires)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3121-27 à L3121-66 (35 heures, contingent annuel 220h, majorations obligatoires 25 %/50 %, contrepartie obligatoire en repos, RTT)",
        "surtranspositions_supprimees": "Abrogation complète des 35 heures, du contingent d'heures supplémentaires et des majorations légales obligatoires.",
    },
    {
        "num": 38,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre I — Durée libre du travail et plafonds UE",
        "titre": "Durée maximale hebdomadaire moyenne de 48 heures (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Sous réserve des articles 39 et 40, la durée moyenne du travail ne peut excéder quarante-huit heures "
            "par période de sept jours, heures supplémentaires comprises.\n"
            "2. Cette moyenne est calculée sur une période de référence de quatre mois. Elle peut être portée jusqu'à "
            "six mois pour les activités mentionnées à l'article 50 et jusqu'à douze mois par accord d'entreprise "
            "ou pour des raisons objectives ou techniques d'organisation du travail, conformément aux articles 16 "
            "à 19 de la directive 2003/88/CE."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 6, 16, 17 et 19)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3121-18 à L3121-26 (plafond 10h/jour, 44h sur 12 semaines, autorisation DREETS pour dépasser)",
        "surtranspositions_supprimees": "Suppression des plafonds franco-français de 10h/jour et 44h sur 12 semaines ainsi que des autorisations DREETS.",
    },
    {
        "num": 39,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre I — Durée libre du travail et plafonds UE",
        "titre": "Faculté individuelle de dérogation au plafond de 48 heures (Opt-out UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Conformément à l'article 22, paragraphe 1, de la directive 2003/88/CE, tout salarié majeur peut "
            "consentir par écrit, de manière libre et individuelle, à travailler au-delà de la moyenne de quarante-huit "
            "heures hebdomadaires, dans le respect des principes généraux de santé et de sécurité et des repos prévus "
            "aux articles 41 et 42.\n"
            "2. Aucun salarié ne peut subir de préjudice du fait qu'il refuse de donner son accord ou qu'il le révoque "
            "par écrit moyennant un préavis d'un mois. L'employeur tient à jour la liste simple des salariés ayant "
            "exercé cette faculté."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 22 § 1)"],
        "sources_const_juris": [],
        "replaces_old": "Interdiction française totale de l'opt-out individuel (surtransposition majeure)",
        "surtranspositions_supprimees": "Activation pleine et entière de l'opt-out individuel volontaire de l'article 22 de la directive 2003/88/CE.",
    },
    {
        "num": 40,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre I — Durée libre du travail et plafonds UE",
        "titre": "Cadres dirigeants et travailleurs autonomes (dérogation UE art. 17 § 1)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Conformément à l'article 17, paragraphe 1, de la directive 2003/88/CE, les articles 38, 41, 42 et 43 "
            "ne s'appliquent pas aux cadres dirigeants ni aux salariés disposant d'une autonomie réelle dans la "
            "détermination de la durée et de l'organisation de leur temps de travail, lorsque cette autonomie est "
            "constatée dans leur contrat de travail. Leur rémunération forfaitaire est librement convenue sans "
            "nécessité d'accord collectif préalable."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 17 § 1)"],
        "sources_const_juris": ["Met fin au contentieux massif d'annulation des conventions de forfait jours"],
        "replaces_old": "Art. L3121-53 à L3121-66 (forfait jours plafonné à 218 jours, subordonné à un accord collectif détaillé + entretiens charge de travail sous peine de nullité rétroactive)",
        "surtranspositions_supprimees": "Suppression de l'usine à gaz du forfait jours (218 jours, accord collectif obligatoire) et activation directe de l'art. 17 § 1 UE.",
    },
    {
        "num": 41,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre II — Repos quotidien, hebdomadaire et travail de nuit",
        "titre": "Repos quotidien de 11 heures et temps de pause (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Tout salarié bénéficie, au cours de chaque période de vingt-quatre heures, d'une période minimale "
            "de repos de onze heures consécutives.\n"
            "2. Lorsque le temps de travail quotidien est supérieur à six heures, le salarié bénéficie d'une pause "
            "d'une durée minimale de vingt minutes, dont les modalités et la rémunération éventuelle sont librement "
            "fixées par contrat ou accord."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 3 et 4)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3131-1 à L3131-3, L3121-16",
        "surtranspositions_supprimees": "Formulation directe des seuls planchers 11h et pause > 6h.",
    },
    {
        "num": 42,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre II — Repos quotidien, hebdomadaire et travail de nuit",
        "titre": "Repos hebdomadaire et liberté d'ouverture le dimanche",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Tout salarié bénéficie, par période de sept jours, d'une période minimale de repos sans interruption "
            "de vingt-quatre heures à laquelle s'ajoutent les onze heures de repos quotidien prévues à l'article 41 "
            "(soit trente-cinq heures), pouvant être ramenée à vingt-quatre heures si des raisons objectives ou "
            "d'organisation du travail le justifient, avec une période de référence de quatorze jours.\n"
            "2. Le jour de repos hebdomadaire est librement fixé par le contrat ou l'organisation de l'entreprise. "
            "Le travail du dimanche est libre en tout secteur, sans autorisation préfectorale ou municipale ni "
            "majoration légale obligatoire."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 5 et 16 a))"],
        "sources_const_juris": ["CJUE 12 nov. 1996, C-84/94 (Royaume-Uni c/ Conseil : annulation de l'obligation du repos dominical en droit UE)"],
        "replaces_old": "Art. L3132-1 à L3132-31 (interdiction du travail dominical, zones touristiques internationales ZTI, dimanches du maire, dérogations préfectorales)",
        "surtranspositions_supprimees": "Libéralisation totale du travail du dimanche en conformité exacte avec la CJUE C-84/94.",
    },
    {
        "num": 43,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre II — Repos quotidien, hebdomadaire et travail de nuit",
        "titre": "Travail de nuit (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Est travailleur de nuit le salarié qui accomplit habituellement au moins trois heures de son temps "
            "de travail quotidien durant la période de nuit fixée entre vingt-trois heures et six heures.\n"
            "2. La durée normale du travail des travailleurs de nuit ne dépasse pas huit heures en moyenne par période "
            "de vingt-quatre heures, calculée sur une période de référence de quatre mois. Les travailleurs de nuit "
            "bénéficient d'une évaluation gratuite de leur santé avant affectation puis périodiquement, et d'un "
            "transfert vers un poste de jour disponible en cas de contre-indication médicale.\n"
            "3. Les contreparties éventuelles au travail de nuit sont librement fixées par le contrat ou par accord."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 2, 8, 9 et 16 c))"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3122-1 à L3122-24 (recours « exceptionnel » subordonné à un accord collectif obligatoire ou autorisation de l'inspecteur du travail, contrepartie obligatoire en repos)",
        "surtranspositions_supprimees": "Suppression de l'obligation d'accord collectif ou d'autorisation administrative pour recourir au travail de nuit.",
    },
    {
        "num": 44,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre II — Repos quotidien, hebdomadaire et travail de nuit",
        "titre": "Suivi simplifié du temps de travail (CJUE CCOO)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Pour les salariés soumis aux plafonds horaires du présent Livre, l'employeur met en place un moyen "
            "objectif, fiable et accessible permettant de mesurer le temps de travail journalier. Ce suivi peut être "
            "numérique, déclaratif ou auto-enregistré par le salarié, selon des modalités adaptées à la taille et "
            "à l'activité de l'entreprise."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 3, 5 et 6)"],
        "sources_const_juris": ["CJUE 14 mai 2019, C-55/18 (CCOO : système objectif mais modalités librement adaptées à la taille de l'entreprise)"],
        "replaces_old": "Art. D3171-1 à D3171-16 (affichages papier, double exemplaire, registres inspecteur du travail)",
        "surtranspositions_supprimees": "Autorisation explicite du suivi déclaratif numérique léger, suppression des affichages papier.",
    },
    {
        "num": 45,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre III — Congé annuel payé, jours fériés et jeunes",
        "titre": "Congé annuel payé de quatre semaines (strict plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Tout salarié bénéficie d'un congé annuel payé minimal de quatre semaines par année complète de "
            "travail, acquis au prorata du temps de présence. Ce congé minimal ne peut être remplacé par une "
            "indemnité financière, sauf en cas de fin de la relation de travail.\n"
            "2. Tout droit à congé supplémentaire au-delà de quatre semaines est librement fixé par le contrat "
            "de travail ou par accord d'entreprise, y compris quant à sa monétisation éventuelle."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 7)", "Charte DFUE art. 31 § 2"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3141-1 à L3141-33 (5 semaines / 30 jours ouvrables, règle du 10e vs maintien, jours de fractionnement obligatoires)",
        "surtranspositions_supprimees": "Retour au plancher exact de 4 semaines UE (la 5e semaine devenant contractuelle/monétisable) et suppression des jours de fractionnement.",
    },
    {
        "num": 46,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre III — Congé annuel payé, jours fériés et jeunes",
        "titre": "Congés payés pendant la maladie et plafond de report de 15 mois (CJUE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Les périodes d'arrêt de travail pour maladie ou accident ouvrent droit à l'acquisition du congé "
            "annuel payé dans la stricte limite du plancher européen de quatre semaines par an.\n"
            "2. Les droits à congés qui n'ont pu être pris en raison d'une maladie sont reportés pendant une période "
            "maximale de quinze mois à compter de la fin de la période de référence, au terme de laquelle ils "
            "s'éteignent de plein droit dès lors que l'employeur a informé le salarié du solde et de la date limite."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 7)"],
        "sources_const_juris": [
            "CJUE C-350/06 (Schultz-Hoff)",
            "CJUE C-214/10 (KHS : report plafonné à 15 mois)",
            "CJUE C-684/16 (Max-Planck : extinction si information)",
            "Cass. soc. 13 sept. 2023",
        ],
        "replaces_old": "Art. L3141-5 et L3141-19-1 (règles complexes à 2 vitesses maladie pro / non pro)",
        "surtranspositions_supprimees": "Règle unifiée et verrouillée à 4 semaines + report 15 mois exact CJUE, tuant le risque de cumul illimité.",
    },
    {
        "num": 47,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre III — Congé annuel payé, jours fériés et jeunes",
        "titre": "Prise des congés et régime libre des jours fériés",
        "nature": "SUPPLETIF",
        "texte": (
            "1. Les dates de prise des congés payés sont fixées d'un commun accord ou, à défaut, par l'employeur "
            "moyennant un délai de prévenance raisonnable.\n"
            "2. Les jours fériés légaux ne comportent aucune interdiction de travailler ni majoration obligatoire "
            "de salaire. Leur chômage et leur rémunération sont librement déterminés par le contrat ou par accord "
            "d'entreprise."
        ),
        "sources_ue": ["Aucune directive UE n'impose le chômage ou la majoration des jours fériés"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3133-1 à L3133-12 (11 jours fériés, régime pénal du 1er mai, journée de solidarité bureaucratique)",
        "surtranspositions_supprimees": "Suppression des restrictions sur le 1er mai et les jours fériés + suppression de la journée de solidarité administrative.",
    },
    {
        "num": 48,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre III — Congé annuel payé, jours fériés et jeunes",
        "titre": "Temps de travail des jeunes de moins de 18 ans (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "La durée du travail des adolescents âgés de quinze à dix-huit ans ne peut excéder huit heures par jour "
            "et quarante heures par semaine. Ils bénéficient d'une pause de trente minutes au-delà de quatre heures "
            "trente de travail, d'un repos quotidien de douze heures consécutives et d'un repos hebdomadaire de deux "
            "jours. Le travail entre vingt-deux heures et six heures leur est interdit, sous réserve des dérogations "
            "prévues aux articles 8 à 12 de la directive 94/33/CE."
        ),
        "sources_ue": ["31994L0033 (Directive 94/33/CE, art. 8, 9, 10 et 12)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3162-1 à L3164-8 (plafond 35h pour mineurs + autorisation inspecteur du travail pour passer à 40h)",
        "surtranspositions_supprimees": "Relèvement direct au plafond UE de 40h/semaine (vs 35h français) sans autorisation administrative.",
    },
    {
        "num": 49,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre III — Congé annuel payé, jours fériés et jeunes",
        "titre": "Régime des astreintes (codification CJUE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Les périodes d'astreinte durant lesquelles le salarié n'est pas tenu de demeurer sur son lieu de travail "
            "et conserve une liberté réelle de vaquer à ses occupations personnelles ne constituent pas du temps de "
            "travail effectif, hormis les temps d'intervention. Leur contrepartie financière ou en repos est librement "
            "fixée par le contrat ou par accord."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 2)"],
        "sources_const_juris": ["CJUE 9 mars 2021, C-344/19 (Radiotelevizija Slovenija)"],
        "replaces_old": "Art. L3121-9 à L3121-12",
        "surtranspositions_supprimees": "Codification exacte de la jurisprudence CJUE sécurisant les astreintes contre la requalification en temps de travail.",
    },
    {
        "num": 50,
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre_section": "Titre III — Congé annuel payé, jours fériés et jeunes",
        "titre": "Dérogations sectorielles et continues (art. 17 directive 2003/88/CE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Il peut être dérogé aux articles 41, 42 et 43, par accord d'entreprise ou par contrat, dans les activités "
            "caractérisées par la continuité du service ou de la production, l'éloignement, la garde et surveillance, "
            "la santé, l'agriculture, le tourisme, les transports ou les surcroîts prévisibles d'activité, à la seule "
            "condition d'accorder aux salariés concernés des périodes équivalentes de repos compensateur conformément "
            "à l'article 17, paragraphes 2 et 3, de la directive 2003/88/CE."
        ),
        "sources_ue": ["32003L0088 (Directive 2003/88/CE, art. 17 § 2 et § 3)"],
        "sources_const_juris": [],
        "replaces_old": "Centaines de décrets sectoriels dérogatoires et demandes d'autorisation préfectorale / DREETS",
        "surtranspositions_supprimees": "Activation directe par contrat ou accord d'entreprise des dérogations UE art. 17 sans décret ni autorisation DREETS.",
    },
]
