"""
Code du travail minimal (V1.0) — Livres IV à VI (Articles 51 à 100).
Suite et fin du Code du travail minimal en 100 articles pile :
  - Livre IV : Rémunération, garantie des salaires et transfert d'entreprise (Art. 51 à 60)
  - Livre V  : Rupture individuelle et licenciements collectifs (Art. 61 à 76)
  - Livre VI : Santé-sécurité, représentation collective (>= 50), négociation libre et contentieux (Art. 77 à 100)
"""
from __future__ import annotations

LIVRES_4_6: list[dict] = [
    # =========================================================================
    # LIVRE IV — RÉMUNÉRATION, GARANTIE DES SALAIRES ET TRANSFERT (Art. 51 à 60)
    # =========================================================================
    {
        "num": 51,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre I — Liberté de fixation de la rémunération",
        "titre": "Liberté de fixation du salaire (suppression du SMIC légal uniforme)",
        "nature": "SUPPLETIF",
        "texte": (
            "1. Conformément à l'article 153, paragraphe 5, du traité sur le fonctionnement de l'Union européenne "
            "et à l'article 1er, paragraphe 3, de la directive (UE) 2022/2041, le montant, la structure et les "
            "modalités d'évolution de la rémunération sont librement fixés par le contrat de travail ou par accord "
            "collectif volontaire, dans le seul respect du principe d'égalité salariale prévu à l'article 9.\n"
            "2. Il n'existe aucun salaire minimum légal uniforme ni aucune indexation légale automatique des salaires."
        ),
        "sources_ue": ["32022L2041 (Directive (UE) 2022/2041, art. 1 § 3 — aucune obligation de salaire minimum légal)", "Art. 153 § 5 TFUE"],
        "sources_const_juris": ["Modèles danois, suédois, autrichien et italien (0 SMIC légal dans l'UE)", "CJUE C-19/23"],
        "replaces_old": "Art. L3231-1 à L3232-9 (SMIC national unique, revalorisation automatique sur inflation, commissions SMIC)",
        "surtranspositions_supprimees": "Suppression du SMIC légal uniforme et de ses effets de trappe à bas salaires (100 % compatible avec le droit UE).",
    },
    {
        "num": 52,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre I — Liberté de fixation de la rémunération",
        "titre": "Paiement du salaire et justificatif simplifié",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. Le salaire est payé selon la périodicité convenue au contrat ou, à défaut, mensuellement.\n"
            "2. Lors de chaque paiement, l'employeur met à disposition du salarié, par voie électronique par défaut, "
            "un relevé de paie simplifié mentionnant uniquement l'identité des parties, la période, le salaire brut, "
            "les cotisations sociales globales, l'impôt retenu à la source et le montant net versé."
        ),
        "sources_ue": ["32019L1152 (Directive (UE) 2019/1152, art. 4 § 2 k))"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3241-1 à L3243-5, R3243-1 à R3243-9 (bulletin de paie à 55 lignes réglementaires, montant net social obligatoire)",
        "surtranspositions_supprimees": "Division par dix des mentions obligatoires du bulletin de paie et passage au numérique par défaut.",
    },
    {
        "num": 53,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre I — Liberté de fixation de la rémunération",
        "titre": "Primes, intéressement, participation et actionnariat salarié",
        "nature": "SUPPLETIF",
        "texte": (
            "Tout dispositif de rémunération variable, d'intéressement, de participation aux bénéfices, d'épargne "
            "salariale ou d'actionnariat salarié est strictement facultatif et librement conçu par l'employeur ou "
            "par accord d'entreprise, sans formule légale imposée ni obligation de partage de la valeur liée à "
            "un seuil d'effectif."
        ),
        "sources_ue": [],
        "sources_const_juris": [],
        "replaces_old": "Art. L3311-1 à L3346-1 (~350 articles : participation obligatoire dès 50 salariés, loi partage de la valeur dès 11 salariés, blocages PEE/PERCO)",
        "surtranspositions_supprimees": "Suppression des ~350 articles sur l'épargne salariale contrainte et la participation obligatoire dès 50 salariés.",
    },
    {
        "num": 54,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre I — Liberté de fixation de la rémunération",
        "titre": "Retenues, compensation et saisies sur salaire",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Les retenues sur salaire ne peuvent excéder la fraction saisissable déterminée par le code des procédures "
            "civiles d'exécution, sauf accord écrit du salarié ou restitution d'avances et acomptes."
        ),
        "sources_ue": [],
        "sources_const_juris": [],
        "replaces_old": "Art. L3251-1 à L3252-13 (procédure spéciale redondante de saisie des rémunérations)",
        "surtranspositions_supprimees": "Renvoi unique au droit commun des procédures civiles d'exécution.",
    },
    {
        "num": 55,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre II — Garantie des salaires en cas d'insolvabilité (plancher UE)",
        "titre": "Assurance garantie des salaires (AGS)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Conformément à la directive 2008/94/CE, tout employeur assure ses salariés auprès d'une institution "
            "de garantie contre le risque de non-paiement des créances salariales résultant d'une procédure collective "
            "d'insolvabilité. La garantie couvre au minimum les rémunérations impayées correspondant aux trois derniers "
            "mois d'activité, dans la limite d'un plafond socialement compatible fixé par décret."
        ),
        "sources_ue": ["32008L0094 (Directive 2008/94/CE, art. 3 et 4)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L3253-1 à L3253-23",
        "surtranspositions_supprimees": "Plafonnement clair au plancher de 3 mois prévu à l'art. 4 § 2 de la directive 2008/94/CE.",
    },
    {
        "num": 56,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre III — Transfert d'entreprise (strict plancher UE 2001/23/CE)",
        "titre": "Maintien des contrats de travail en cas de transfert d'entreprise",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "En cas de transfert légal ou conventionnel d'une entreprise, d'un établissement ou d'une entité "
            "économique autonome qui maintient son identité au sens de l'article 1er de la directive 2001/23/CE, "
            "les droits et obligations résultant des contrats de travail en cours à la date du transfert sont "
            "automatiquement transférés au cessionnaire."
        ),
        "sources_ue": ["32001L0023 (Directive 2001/23/CE, art. 1 et 3 § 1)"],
        "sources_const_juris": ["CJUE C-24/85 (Spijkers)"],
        "replaces_old": "Art. L1224-1 à L1224-4",
        "surtranspositions_supprimees": "Alignement strict sur la définition UE (fin des extensions conventionnelles forcées type propreté/sécurité).",
    },
    {
        "num": 57,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre III — Transfert d'entreprise (strict plancher UE 2001/23/CE)",
        "titre": "Accords collectifs et réorganisation lors d'un transfert",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Après le transfert, le cessionnaire maintient les conditions convenues par accord collectif jusqu'à "
            "la date de résiliation ou d'expiration dudit accord, ou jusqu'à l'entrée en vigueur d'un nouvel accord, "
            "sans que cette durée de maintien puisse être inférieure à un an.\n"
            "2. Si le transfert ne constitue pas en lui-même un motif de licenciement, il ne fait pas obstacle aux "
            "licenciements pouvant intervenir pour des raisons économiques, techniques ou d'organisation impliquant "
            "des changements sur le plan de l'emploi."
        ),
        "sources_ue": ["32001L0023 (Directive 2001/23/CE, art. 3 § 3 et art. 4 § 1)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L2261-14 (survie de 15 mois + maintien à vie de la rémunération perçue / avantages individuels acquis)",
        "surtranspositions_supprimees": "Retour au délai strict d'1 an UE (vs 15 mois + survie indéfinie française).",
    },
    {
        "num": 58,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre III — Transfert d'entreprise (strict plancher UE 2001/23/CE)",
        "titre": "Souplesse maximale de reprise en procédure d'insolvabilité",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Conformément à l'article 5 de la directive 2001/23/CE, lorsque le cédant fait l'objet d'une procédure "
            "de faillite ou d'insolvabilité analogue sous le contrôle d'une autorité publique, les dettes antérieures "
            "au transfert ne sont pas transférées au cessionnaire et les conditions de travail peuvent être librement "
            "renégociées par accord afin d'assurer la survie de l'entreprise et de préserver l'emploi."
        ),
        "sources_ue": ["32001L0023 (Directive 2001/23/CE, art. 5 § 1 et § 2)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1224-2 (partiellement rigide)",
        "surtranspositions_supprimees": "Activation intégrale de la clause de sauvetage de l'art. 5 de la directive 2001/23/CE.",
    },
    {
        "num": 59,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre III — Transfert d'entreprise (strict plancher UE 2001/23/CE)",
        "titre": "Information préalable lors d'un transfert",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Le cédant et le cessionnaire informent en temps utile avant la réalisation du transfert les représentants "
            "des travailleurs s'il en existe en application de l'article 85, ou à défaut directement les salariés "
            "concernés, de la date, des motifs et des conséquences juridiques et économiques du transfert."
        ),
        "sources_ue": ["32001L0023 (Directive 2001/23/CE, art. 7)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L2312-8, loi Hamon 2014 (droit d'information préalable de 2 mois sur la cession de PME sous peine d'amende de 2 % du prix)",
        "surtranspositions_supprimees": "Abrogation définitive de la loi Hamon (délai de 2 mois sur la vente de PME) au profit de la simple information UE.",
    },
    {
        "num": 60,
        "livre": "Livre IV — Rémunération, garantie des salaires et transfert",
        "titre_section": "Titre III — Transfert d'entreprise (strict plancher UE 2001/23/CE)",
        "titre": "Prescription des créances salariales",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Toute action portant sur l'exécution du contrat de travail se prescrit par deux ans à compter du jour où le titulaire du droit a connu ou aurait dû connaître les faits lui permettant de l'exercer. L'action en paiement ou en répétition du salaire se prescrit par trois ans à compter du même jour. Elle peut porter sur les sommes dues au titre des trois dernières années ou, si le contrat est rompu, des trois années précédant la rupture."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Principe de sécurité juridique (délai raisonnable et équivalent au sens CJUE)"],
        "replaces_old": "Art. L3245-1 (3 ans) et L1471-1 (2 ans / 1 an / 5 ans / 10 ans : maquis de délais)",
        "surtranspositions_supprimees": "Unification sur un délai court de 2 ans au lieu de 3 ans (salaires) et 5 ans.",
    },

    # =========================================================================
    # LIVRE V — RUPTURE DU CONTRAT ET LICENCIEMENTS COLLECTIFS (Art. 61 à 76)
    # =========================================================================
    {
        "num": 61,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Principe de résiliation unilatérale simplifiée",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. Le contrat à durée indéterminée peut être résilié à tout moment par l'une ou l'autre des parties, "
            "par notification écrite (papier ou électronique avec accusé de réception) et moyennant le respect "
            "du préavis prévu à l'article 62.\n"
            "2. Aucun entretien préalable obligatoire, aucun délai d'attente administratif ni aucune autorisation "
            "administrative préalable ne conditionnent la validité de la rupture."
        ),
        "sources_ue": ["Le droit de l'UE n'impose aucune procédure préalable pour un licenciement individuel (CJUE C-117/14 Poclava)"],
        "sources_const_juris": ["Inspiration directe du Code des obligations suisse (art. 335)"],
        "replaces_old": "Art. L1232-1 à L1232-14 (convocation 5 jours ouvrables, entretien préalable, conseiller du salarié, délai de réflexion 2 jours, vices de forme)",
        "surtranspositions_supprimees": "Suppression complète du formalisme piège de l'entretien préalable et des nullités/indemnités pour vice de procédure.",
    },
    {
        "num": 62,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Préavis de résiliation",
        "nature": "SUPPLETIF",
        "texte": (
            "1. La durée du préavis est librement fixée par le contrat de travail ou par accord d'entreprise. Toutefois, lorsque la résiliation vient de l'employeur, elle ne peut être inférieure à un mois entre six mois et deux ans d'ancienneté, ni à deux mois à compter de deux ans.\n"
            "2. À défaut de stipulation contractuelle, le préavis réciproque est de quinze jours calendaires pour "
            "une ancienneté inférieure à six mois, d'un mois entre six mois et deux ans, et de deux mois à compter "
            "de deux ans d'ancienneté.\n"
            "3. L'employeur peut dispenser le salarié d'exécuter son préavis moyennant le versement du salaire "
            "correspondant. Aucun préavis n'est dû en cas de faute grave ou lourde."
        ),
        "sources_ue": [],
        "sources_const_juris": [],
        "replaces_old": "Art. L1234-1 à L1234-8 et dizaines de préavis divergents dans les 308 conventions KALI",
        "surtranspositions_supprimees": "Règle supplétive simple et réciproque ; liberté totale par contrat.",
    },
    {
        "num": 63,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Rupture d'un commun accord (sans homologation administrative)",
        "nature": "SUPPLETIF",
        "texte": (
            "L'employeur et le salarié peuvent à tout moment mettre fin au contrat d'un commun accord par un écrit "
            "signé fixant librement la date de cessation et, le cas échéant, le montant de toute indemnité. "
            "Cet accord prend effet immédiatement à la date convenue sans délai de rétractation imposé ni homologation "
            "de l'administration."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Art. 1193 Code civil (mutuus dissensus)"],
        "replaces_old": "Art. L1237-11 à L1237-16 (rupture conventionnelle : entretien obligatoire, délai de rétractation 15j, homologation DREETS 15j, forfait social 30 %)",
        "surtranspositions_supprimees": "Suppression des 30 jours de délai bureaucratique et de l'homologation DREETS sur les ruptures amiables.",
    },
    {
        "num": 64,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Indemnité de résiliation (règle supplétive)",
        "nature": "SUPPLETIF",
        "texte": (
            "En cas de résiliation à l'initiative de l'employeur hors faute grave ou lourde, le montant de l'indemnité "
            "de résiliation est librement fixé par le contrat ou par accord d'entreprise. À défaut de stipulation "
            "contractuelle, elle est égale à un quart de mois de salaire brut par année complète d'ancienneté "
            "à compter de douze mois d'ancienneté ininterrompue."
        ),
        "sources_ue": ["Aucune directive UE n'impose d'indemnité légale de licenciement"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1234-9, R1234-2 (dès 8 mois, 1/3 de mois après 10 ans + surcouches KALI)",
        "surtranspositions_supprimees": "Règle purement supplétive et linéaire (0,25 mois/an à défaut de contrat).",
    },
    {
        "num": 65,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Clause de transparence internationale (Convention OIT n° 158)",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. Tant que la convention n° 158 de l'Organisation internationale du travail demeure en vigueur à "
            "l'égard de la République française, la lettre de résiliation émanant de l'employeur énonce de manière "
            "sommaire un motif objectif lié à l'aptitude, à la conduite du salarié ou aux nécessités de fonctionnement "
            "ou de réorganisation de l'entreprise. Conformément à l'article 4, le juge vérifie uniquement l'existence "
            "matérielle de ce motif sans pouvoir apprécier l'opportunité de la gestion de l'employeur.\n"
            "2. À compter de la prise d'effet d'une éventuelle dénonciation de ladite convention (fenêtre ouverte "
            "du 16 mars 2030 au 16 mars 2031 en vertu de son article 17), la résiliation unilatérale s'exerce sans "
            "obligation de motif, sous la seule réserve des nullités impératives de l'article 66."
        ),
        "sources_ue": ["CJUE C-117/14 (Poclava : l'art. 30 Charte DFUE ne régit pas le licenciement individuel hors droit UE)"],
        "sources_const_juris": ["Convention OIT n° 158 (ratifiée par la France le 16 mars 1989, art. 4 et art. 17)", "Cass. Ass. plén. 11 mai 2022 (conventionnalité du barème)"],
        "replaces_old": "Art. L1232-1, L1233-3 (définition ultra-restrictive des difficultés économiques sur 1 à 4 trimestres consécutifs, obligation de reclassement mondial/national)",
        "surtranspositions_supprimees": "Sécurité juridique absolue face au droit international (OIT C158) tout en supprimant le contrôle d'opportunité économique et en préparant la transition vers la liberté totale dès 2030-2031.",
    },
    {
        "num": 66,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Nullités impératives de licenciement (strict plancher UE + Constitution)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Est nul tout licenciement prononcé en violation :\n"
            "a) de l'interdiction des discriminations et du harcèlement (articles 7, 9 et 11) ;\n"
            "b) de la protection de la grossesse et du congé de maternité (article 35) ou de l'exercice d'un congé "
            "familial européen (article 36) ;\n"
            "c) de la protection des lanceurs d'alerte (article 12) ;\n"
            "d) du maintien des contrats en cas de transfert d'entreprise en soi (article 57) ;\n"
            "e) de l'exercice licite du droit de grève ou de la liberté syndicale (articles 14 et 15)."
        ),
        "sources_ue": [
            "32000L0078",
            "32006L0054",
            "31992L0085",
            "32019L1158",
            "32019L1937",
            "32001L0023",
        ],
        "sources_const_juris": ["Préambule 1946 al. 6 et 7"],
        "replaces_old": "Art. L1235-3-1 et cas de nullité dispersés dans tout le code",
        "surtranspositions_supprimees": "Liste fermée, exhaustive et prévisible correspondant exactement au bloc UE + Constitution.",
    },
    {
        "num": 67,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Réparation plafonnée et prévisible des litiges de rupture",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. En cas de nullité prononcée sur le fondement de l'article 66, le salarié obtient, à son choix, sa "
            "réintégration ou une indemnité forfaitaire comprise entre trois et douze mois de salaire brut, "
            "conformément à l'exigence européenne de réparation effective et dissuasive.\n"
            "2. Hors les cas de nullité de l'article 66, tout litige relatif à la régularité ou au motif d'une "
            "résiliation relevant de l'article 65, paragraphe 1, ne peut donner lieu qu'à une indemnité maximale "
            "d'un demi-mois de salaire par année d'ancienneté, plafonnée à six mois de salaire brut, à l'exclusion "
            "de tout cumul de dommages et intérêts distincts."
        ),
        "sources_ue": ["32000L0078 art. 17", "32006L0054 art. 18 (réparation effective en cas de discrimination)"],
        "sources_const_juris": ["Cons. const. DC 2018-761", "Cass. Ass. plén. 11 mai 2022"],
        "replaces_old": "Art. L1235-3 (barème jusqu'à 20 mois contourné par des demandes annexes : exécution déloyale, harcèlement, préjudice moral distinct)",
        "surtranspositions_supprimees": "Plafonnement net à 6 mois (et 12 mois en cas de nullité UE) avec interdiction des dommages-intérêts cumulés.",
    },
    {
        "num": 68,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Rupture anticipée du contrat à durée déterminée",
        "nature": "SUPPLETIF",
        "texte": (
            "Le contrat à durée déterminée peut être rompu avant son terme par accord écrit des parties, pour faute "
            "grave, force majeure, embauche du salarié en contrat à durée indéterminée, ou selon toute clause de "
            "résiliation anticipée moyennant préavis librement stipulée au contrat."
        ),
        "sources_ue": ["31999L0070 (aucune interdiction UE de stipuler une clause de rupture anticipée en CDD)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1243-1 à L1243-4 (impossibilité quasi absolue de rompre un CDD avant terme sauf faute grave)",
        "surtranspositions_supprimees": "Autorisation des clauses contractuelles de rupture anticipée sur les CDD.",
    },
    {
        "num": 69,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Départ et mise à la retraite",
        "nature": "SUPPLETIF",
        "texte": (
            "Le salarié peut librement quitter l'entreprise pour faire valoir ses droits à la retraite moyennant le "
            "préavis de l'article 62. L'employeur peut mettre fin au contrat à compter de l'âge légal d'obtention "
            "d'une retraite à taux plein sans que cette mesure constitue une discrimination au sens de l'article 7, "
            "conformément à l'article 6 de la directive 2000/78/CE."
        ),
        "sources_ue": ["32000L0078 (Directive 2000/78/CE, art. 6 § 1)", "CJUE C-411/05 (Palacios de la Villa)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1237-5 à L1237-10 (procédure d'interrogation annuelle jusqu'à 70 ans + contribution patronale spécifique de 30 %)",
        "surtranspositions_supprimees": "Suppression de l'interdiction de mise à la retraite avant 70 ans et de la taxe patronale spécifique.",
    },
    {
        "num": 70,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre I — Rupture individuelle libre et prévisible",
        "titre": "Documents de fin de contrat",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "À la cessation du contrat, l'employeur met à disposition du salarié, par voie électronique par défaut, "
            "un certificat de travail indiquant les dates d'entrée et de sortie et l'emploi occupé, ainsi que "
            "l'attestation destinée à l'organisme d'assurance chômage."
        ),
        "sources_ue": [],
        "sources_const_juris": [],
        "replaces_old": "Art. L1234-19 à L1234-20 (reçu pour solde de tout compte formaliste et contentieux de remise tardive)",
        "surtranspositions_supprimees": "Suppression du reçu pour solde de tout compte et passage au 100 % numérique.",
    },
    {
        "num": 71,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre II — Licenciements collectifs (strict plancher UE 98/59/CE)",
        "titre": "Seuils strictement européens du licenciement collectif",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Les dispositions du présent Titre s'appliquent exclusivement aux licenciements envisagés pour un ou "
            "plusieurs motifs non inhérents à la personne des salariés lorsque le nombre de licenciements sur une "
            "période de trente jours est au moins égal à :\n"
            "a) dix salariés dans les établissements employant habituellement de vingt et un à quatre-vingt-dix-neuf salariés ;\n"
            "b) dix pour cent de l'effectif dans les établissements employant de cent à deux cent quatre-vingt-dix-neuf salariés ;\n"
            "c) trente salariés dans les établissements employant au moins trois cents salariés.\n"
            "Tout licenciement en deçà de ces seuils relève exclusivement des règles simples du Titre I."
        ),
        "sources_ue": ["31998L0059 (Directive 98/59/CE, art. 1 § 1 a) i))"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1233-8 à L1233-64 (procédures collectives dès 2 salariés, petit licenciement collectif 2-9, grand licenciement >= 10, PSE dès 50 salariés)",
        "surtranspositions_supprimees": "Alignement millimétré sur les seuils exacts de l'art. 1 de la directive 98/59/CE (aucune procédure collective sous 21 salariés ni pour 2 à 9 ruptures).",
    },
    {
        "num": 72,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre II — Licenciements collectifs (strict plancher UE 98/59/CE)",
        "titre": "Information et consultation simplifiées (abrogation du PSE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Lorsque les seuils de l'article 71 sont atteints, l'employeur engage en temps utile une consultation "
            "avec les représentants des travailleurs s'il en existe en vertu de l'article 85, en leur communiquant "
            "par écrit les motifs du projet, le nombre et les catégories de salariés concernés, le nombre habituel "
            "de salariés employés, la période envisagée et les critères retenus pour le choix des salariés.\n"
            "2. Aucun plan de sauvegarde de l'emploi (PSE), aucune expertise financée obligatoirement par l'employeur, "
            "aucune obligation de recherche de repreneur ni aucun congé de reclassement légal ne sont imposés."
        ),
        "sources_ue": ["31998L0059 (Directive 98/59/CE, art. 2)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1233-61 à L1233-90 (PSE obligatoire, congé de reclassement 4–12 mois, loi Florange recherche de repreneur, expertises CSE facturées à l'entreprise)",
        "surtranspositions_supprimees": "Abrogation intégrale du PSE, de la loi Florange, des expertises imposées et du congé de reclassement obligatoire.",
    },
    {
        "num": 73,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre II — Licenciements collectifs (strict plancher UE 98/59/CE)",
        "titre": "Notification électronique simple et délai de 30 jours (suppression de l'homologation DREETS)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "L'employeur notifie par voie électronique tout projet de licenciement collectif relevant de l'article 71 "
            "à l'autorité administrative compétente, avec copie aux représentants des travailleurs s'il en existe. "
            "Les licenciements prennent effet au plus tôt trente jours après cette notification, conformément à "
            "l'article 4 de la directive 98/59/CE. Aucune décision d'homologation ou de validation administrative "
            "n'est requise."
        ),
        "sources_ue": ["31998L0059 (Directive 98/59/CE, art. 3 et 4)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1233-57-1 à L1233-57-8 (validation/homologation DREETS + recours devant le tribunal administratif + nullité complète du plan)",
        "surtranspositions_supprimees": "Suppression complète du pouvoir de veto/homologation de la DREETS et du contentieux administratif paralysant.",
    },
    {
        "num": 74,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre II — Licenciements collectifs (strict plancher UE 98/59/CE)",
        "titre": "Absence de contrôle administratif sur le bien-fondé économique",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "L'autorité administrative destinataire de la notification prévue à l'article 73 s'assure exclusivement "
            "de la réception des informations prévues par la directive 98/59/CE et ne peut ni apprécier la légitimité "
            "économique du projet, ni suspendre ou annuler la réorganisation de l'entreprise."
        ),
        "sources_ue": ["31998L0059 (Directive 98/59/CE — simple notification, aucun pouvoir d'autorisation)"],
        "sources_const_juris": ["Art. 4 DDHC (liberté d'entreprendre)"],
        "replaces_old": "Pouvoir d'injonction et de refus d'homologation DREETS",
        "surtranspositions_supprimees": "Garantie légale contre toute reconstitution d'une autorisation administrative de licenciement.",
    },
    {
        "num": 75,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre II — Licenciements collectifs (strict plancher UE 98/59/CE)",
        "titre": "Inaptitude médicale constatée",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Lorsqu'un médecin constate l'inaptitude définitive d'un salarié à son poste et qu'aucun poste disponible "
            "et compatible n'existe dans l'entreprise — après examen d'un aménagement raisonnable au sens de "
            "l'article 8 le cas échéant —, l'employeur peut résilier le contrat selon les modalités simples du Titre I, "
            "sans obligation de recherche de reclassement au sein d'un groupe de sociétés ni consultation d'instances."
        ),
        "sources_ue": ["32000L0078 art. 5 (aménagement raisonnable si handicap)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1226-2 à L1226-12 (obligation de reclassement tentaculaire dans tout le groupe + consultation CSE obligatoire + reprise de salaire forcée au bout d'1 mois)",
        "surtranspositions_supprimees": "Suppression de l'obligation de reclassement de groupe et de la consultation CSE sur l'inaptitude individuelle.",
    },
    {
        "num": 76,
        "livre": "Livre V — Rupture du contrat et licenciements collectifs",
        "titre_section": "Titre II — Licenciements collectifs (strict plancher UE 98/59/CE)",
        "titre": "Prescription courte des litiges de rupture",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Toute action judiciaire portant sur la rupture du contrat de travail, y compris pour nullité au titre "
            "de l'article 66, se prescrit par six mois à compter de la notification écrite de la rupture."
        ),
        "sources_ue": ["Délai de 6 mois jugé effectif et conforme au droit UE (comparable au délai allemand KSchG de 3 semaines et suisse de 180 jours)"],
        "sources_const_juris": ["Sécurité juridique des entreprises et des salariés"],
        "replaces_old": "Art. L1471-1 (12 mois pour licenciement ordinaire, 5 ans pour nullité/discrimination)",
        "surtranspositions_supprimees": "Division par deux à dix des délais de recours post-rupture (vs 3 semaines en Allemagne !).",
    },

    # =========================================================================
    # LIVRE VI — SANTÉ-SÉCURITÉ, REPRÉSENTATION (>= 50), NÉGOCIATION ET CONTENTIEUX (Art. 77 à 100)
    # =========================================================================
    {
        "num": 77,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre I — Santé et sécurité au travail (strict plancher UE 89/391/CEE)",
        "titre": "Obligation générale de prévention proportionnée (obligation de moyens)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Conformément aux articles 5 et 6 de la directive-cadre 89/391/CEE, l'employeur prend les mesures "
            "raisonnables et proportionnées nécessaires pour assurer la sécurité et protéger la santé physique des "
            "travailleurs dans les aspects liés au travail, en privilégiant la prévention des risques à la source.\n"
            "2. Cette obligation est une obligation de moyens : la responsabilité de l'employeur est exclue lorsqu'il "
            "démontre avoir mis en œuvre les mesures de prévention objectivement adaptées aux risques connus ou "
            "lorsque le dommage résulte de circonstances étrangères, anormales ou imprévisibles, conformément à "
            "l'article 5, paragraphe 4, de la directive 89/391/CEE."
        ),
        "sources_ue": ["31989L0391 (Directive 89/391/CEE, art. 5 § 1, art. 5 § 4 et art. 6)"],
        "sources_const_juris": ["Préambule 1946 al. 11", "Cass. soc. 25 nov. 2015 (Air France : fin de l'obligation de résultat absolue)"],
        "replaces_old": "Art. L4121-1 à L4121-5 et jurisprudence extensive sur les risques psychosociaux (RPS)",
        "surtranspositions_supprimees": "Activation explicite de la clause d'exonération de l'art. 5 § 4 de la directive 89/391/CEE et sécurisation en obligation de moyens.",
    },
    {
        "num": 78,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre I — Santé et sécurité au travail (strict plancher UE 89/391/CEE)",
        "titre": "Évaluation simplifiée des risques (dispense de formalisme sous 50 salariés)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "L'employeur dispose d'une évaluation simple des risques réels liés à l'activité de l'entreprise, "
            "actualisée en cas de changement majeur des procédés ou équipements. Pour les entreprises de moins de "
            "cinquante salariés, une fiche numérique sommaire d'une page suffit à satisfaire à l'article 9 de la "
            "directive 89/391/CEE ; l'obligation d'archivage de quarante ans sur portail administratif est abrogée."
        ),
        "sources_ue": ["31989L0391 (Directive 89/391/CEE, art. 9 § 1 et § 2 — allègement explicite pour les PME)"],
        "sources_const_juris": [],
        "replaces_old": "Art. R4121-1 à R4121-4 (DUERP annuel + PAPRIPACT obligatoire + dépôt portail numérique conservé 40 ans)",
        "surtranspositions_supprimees": "Suppression du DUERP bureaucratique annuel, du PAPRIPACT et de la conservation 40 ans.",
    },
    {
        "num": 79,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre I — Santé et sécurité au travail (strict plancher UE 89/391/CEE)",
        "titre": "Information, formation sécurité et équipements de protection",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "L'employeur informe les salariés des risques spécifiques à leur poste, leur dispense une formation "
            "pratique à la sécurité lors de l'embauche ou d'un changement de poste à risque, et fournit gratuitement "
            "les équipements de protection individuelle rendus nécessaires par l'évaluation des risques."
        ),
        "sources_ue": ["31989L0391 (Directive 89/391/CEE, art. 6 § 5, art. 10 et art. 12)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L4141-1 à L4143-1, R4323-91 à R4323-106",
        "surtranspositions_supprimees": "Condensation en 1 article clair des obligations opérationnelles utiles.",
    },
    {
        "num": 80,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre I — Santé et sécurité au travail (strict plancher UE 89/391/CEE)",
        "titre": "Obligations de sécurité des travailleurs",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Conformément à l'article 13 de la directive 89/391/CEE, il incombe à chaque travailleur de prendre soin "
            "de sa sécurité et de sa santé ainsi que de celles des autres personnes concernées, d'utiliser correctement "
            "les machines et équipements de protection fournis et de signaler immédiatement toute situation de danger "
            "grave. Le manquement délibéré à ces consignes constitue une faute grave."
        ),
        "sources_ue": ["31989L0391 (Directive 89/391/CEE, art. 13)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L4122-1",
        "surtranspositions_supprimees": "Responsabilisation effective du salarié en cas de violation délibérée des consignes de sécurité.",
    },
    {
        "num": 81,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre I — Santé et sécurité au travail (strict plancher UE 89/391/CEE)",
        "titre": "Danger grave et imminent (droit de retrait)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Un salarié qui, en présence d'un danger grave, immédiat et ne pouvant être évité, s'éloigne de son poste "
            "de travail ne peut en subir aucun préjudice et doit être protégé contre toute conséquence dommageable "
            "et injustifiée, sauf négligence grave ou exercice manifestement abusif."
        ),
        "sources_ue": ["31989L0391 (Directive 89/391/CEE, art. 8 § 4)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L4131-1 à L4132-5 (procédure lourde de registre spécial et saisine inspecteur)",
        "surtranspositions_supprimees": "Transposition exacte de l'art. 8 § 4 UE avec garde-fou anti-abus explicite.",
    },
    {
        "num": 82,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre I — Santé et sécurité au travail (strict plancher UE 89/391/CEE)",
        "titre": "Renvoi dynamique direct aux normes techniques européennes (abrogation de la Partie IV réglementaire)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Les exigences techniques relatives aux lieux de travail, équipements de travail, agents chimiques, "
            "biologiques ou cancérogènes, bruit, vibrations, amiante, chantiers temporaires et manutentions sont "
            "exclusivement celles figurant aux annexes des directives particulières adoptées en vertu de l'article 16 "
            "de la directive 89/391/CEE et des normes européennes harmonisées (CEN/CENELEC/ISO) correspondantes. "
            "Le respect d'une norme européenne harmonisée vaut présomption de conformité."
        ),
        "sources_ue": ["31989L0391 (Directive 89/391/CEE, art. 16 et directives particulières)"],
        "sources_const_juris": [],
        "replaces_old": "Partie 4 réglementaire (~2 200 articles R et D : dimensions de vestiaires, chaises, éclairage, écrans, vérifications périodiques multiples)",
        "surtranspositions_supprimees": "Supprime d'un seul trait plus de 2 200 articles réglementaires français de micro-management technique au profit des normes harmonisées UE.",
    },
    {
        "num": 83,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre I — Santé et sécurité au travail (strict plancher UE 89/391/CEE)",
        "titre": "Suivi médical ciblé sur les seuls postes à risques",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Conformément à l'article 14 de la directive 89/391/CEE, une surveillance médicale appropriée n'est "
            "obligatoire que pour les travailleurs exposés à des risques spécifiques avérés (agents dangereux, "
            "travail de nuit, postes de sécurité) ou qui en font expressément la demande. Elle peut être assurée par "
            "tout médecin agréé de ville. L'affiliation obligatoire et les cotisations forfaitaires aux services de "
            "prévention et de santé au travail interentreprises (SPSTI) pour les postes sans risque sont supprimées."
        ),
        "sources_ue": ["31989L0391 (Directive 89/391/CEE, art. 14)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L4622-1 à L4626-1 (monopole des SPSTI, cotisation par salarié pour chaque emploi de bureau, visites d'embauche universelles)",
        "surtranspositions_supprimees": "Fin de la taxe/cotisation obligatoire médecine du travail pour les postes sans risque et libre choix du médecin de ville.",
    },
    {
        "num": 84,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre I — Santé et sécurité au travail (strict plancher UE 89/391/CEE)",
        "titre": "Travaux dangereux interdits aux jeunes et femmes enceintes",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Les jeunes de moins de dix-huit ans et les salariées enceintes ou allaitantes ne peuvent être affectés "
            "aux travaux objectivement dangereux listés aux annexes des directives 94/33/CE et 92/85/CEE, sauf "
            "dérogation encadrée indispensable à la formation professionnelle des adolescents sous surveillance "
            "d'une personne compétente."
        ),
        "sources_ue": ["31994L0033 (Directive 94/33/CE, art. 7)", "31992L0085 (Directive 92/85/CEE, art. 6)"],
        "sources_const_juris": [],
        "replaces_old": "Art. D4152-1 à D4153-52 (déclarations de dérogation inspecteur du travail pour apprentis)",
        "surtranspositions_supprimees": "Suppression des déclarations administratives préalables pour les apprentis.",
    },
    {
        "num": 85,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre II — Représentation collective (seuil unique UE de 50 salariés)",
        "titre": "Seuil unique d'information et de consultation : 50 salariés (plancher UE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Conformément à l'article 3, paragraphe 1, point a), de la directive 2002/14/CE, une instance "
            "d'information et de consultation des travailleurs n'est obligatoire que dans les entreprises employant "
            "au moins cinquante salariés au sens de l'article 18.\n"
            "2. Les entreprises de moins de cinquante salariés sont totalement dispensées de toute élection "
            "professionnelle et de toute instance représentative du personnel obligatoire."
        ),
        "sources_ue": ["32002L0014 (Directive 2002/14/CE, art. 3 § 1 a))"],
        "sources_const_juris": ["Préambule 1946 al. 8 (participation par l'intermédiaire de délégués — le législateur fixe librement les seuils, Cons. const.)"],
        "replaces_old": "Art. L2311-2 (CSE obligatoire dès 11 salariés + procès-verbal de carence + délit d'entrave pénal)",
        "surtranspositions_supprimees": "Suppression complète du CSE obligatoire entre 11 et 49 salariés (allègement majeur pour ~200 000 PME françaises !).",
    },
    {
        "num": 86,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre II — Représentation collective (seuil unique UE de 50 salariés)",
        "titre": "Objet strict de l'information et de la consultation (suppression BDESE et budgets imposés)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Dans les entreprises d'au moins cinquante salariés, les représentants élus sont informés et consultés, "
            "dans le seul périmètre de l'article 4 de la directive 2002/14/CE, sur l'évolution récente et probable "
            "des activités économiques, sur la situation et l'évolution prévisible de l'emploi ainsi que sur les "
            "décisions susceptibles d'entraîner des modifications importantes dans l'organisation du travail ou les "
            "contrats.\n"
            "2. L'obligation de tenir une base de données économiques, sociales et environnementales (BDESE), "
            "de financer des expertises externes décidées unilatéralement par les représentants et de verser des "
            "budgets obligatoires de fonctionnement ou d'activités sociales et culturelles est abrogée."
        ),
        "sources_ue": ["32002L0014 (Directive 2002/14/CE, art. 4)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L2312-1 à L2315-94 (BDESE 300 indicateurs, budget fonctionnement 0,20 %/0,22 % masse salariale, expertises payées de force, CSSCT, consultations récurrentes)",
        "surtranspositions_supprimees": "Suppression de la BDESE, des taxes/subventions obligatoires CSE et des expertises externes imposées à l'employeur.",
    },
    {
        "num": 87,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre II — Représentation collective (seuil unique UE de 50 salariés)",
        "titre": "Élection libre, ouverte et sans monopole syndical",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Dans les entreprises d'au moins cinquante salariés, les représentants (de deux à neuf membres selon "
            "l'effectif, sauf accord d'entreprise) sont élus tous les quatre ans par vote électronique ou secret "
            "à un seul tour. Tout salarié majeur disposant de six mois d'ancienneté peut librement se porter candidat "
            "sans présentation syndicale ; le monopole syndical de présentation au premier tour est aboli."
        ),
        "sources_ue": ["32002L0014 (aucun monopole syndical requis par la directive)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L2314-1 à L2314-37 (protocole préélectoral, 2 tours avec monopole syndical au 1er tour, collèges multiples, parité rigide, listes bloquées)",
        "surtranspositions_supprimees": "Abolition du monopole syndical au 1er tour, scrutin simple à 1 tour et vote électronique de droit.",
    },
    {
        "num": 88,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre II — Représentation collective (seuil unique UE de 50 salariés)",
        "titre": "Confidentialité et protection judiciaire des représentants (fin de l'autorisation administrative)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "1. Les représentants des travailleurs sont tenus à une obligation stricte de confidentialité pour toutes "
            "les informations communiquées à titre confidentiel ; l'employeur est dispensé de communiquer une "
            "information dont la divulgation entraverait gravement le fonctionnement de l'entreprise ou lui porterait "
            "préjudice, conformément à l'article 6 de la directive 2002/14/CE.\n"
            "2. Tout licenciement motivé par l'exercice licite du mandat représentatif est nul au sens de l'article 66. "
            "L'obligation d'obtenir une autorisation administrative préalable de l'inspecteur du travail est abrogée."
        ),
        "sources_ue": ["32002L0014 (Directive 2002/14/CE, art. 6 et 7 — protection judiciaire suffisante, aucune autorisation administrative imposée)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L2411-1 à L2437-1 (statut de « salarié protégé », autorisation préalable de l'inspecteur du travail + recours hiérarchique ministre + TA)",
        "surtranspositions_supprimees": "Suppression de l'autorisation administrative préalable de licenciement des représentants (remplacée par la protection judiciaire UE).",
    },
    {
        "num": 89,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre II — Représentation collective (seuil unique UE de 50 salariés)",
        "titre": "Temps de délégation (règle supplétive)",
        "nature": "SUPPLETIF",
        "texte": (
            "Les moyens et le temps consacré aux réunions d'information et de consultation sont librement fixés "
            "par accord d'entreprise. À défaut d'accord, le temps passé en réunion avec l'employeur est payé comme "
            "temps de travail et chaque représentant dispose d'un crédit supplétif de cinq heures par mois."
        ),
        "sources_ue": ["32002L0014 art. 7"],
        "sources_const_juris": [],
        "replaces_old": "Art. R2314-1 (10 à 34 heures par mois par élu, report sur 12 mois, mutualisation, bons de délégation)",
        "surtranspositions_supprimees": "Réduction drastique des heures de délégation supplétives et liberté totale par accord d'entreprise.",
    },
    {
        "num": 90,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre II — Représentation collective (seuil unique UE de 50 salariés)",
        "titre": "Comité d'entreprise européen (CEE — plancher UE 2009/38/CE)",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Les entreprises et groupes d'entreprises de dimension communautaire employant au moins mille salariés "
            "dans l'Espace économique européen, dont au moins cent cinquante salariés dans au moins deux États "
            "membres, instituent un comité d'entreprise européen ou une procédure d'information et de consultation "
            "transnationale dans les strictes conditions de la directive 2009/38/CE."
        ),
        "sources_ue": ["32009L0038 (Directive 2009/38/CE, art. 2 et 5)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L2341-1 à L2346-2",
        "surtranspositions_supprimees": "Renvoi direct aux seuils et prescriptions de la directive 2009/38/CE sans surcouche nationale.",
    },
    {
        "num": 91,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre II — Représentation collective (seuil unique UE de 50 salariés)",
        "titre": "Dialogue social libre dans les PME de moins de 50 salariés",
        "nature": "SUPPLETIF",
        "texte": (
            "Dans les entreprises de moins de cinquante salariés, l'employeur et les salariés organisent librement "
            "leurs échanges directs, consultations ou accords collectifs sans aucun formalisme imposé."
        ),
        "sources_ue": ["32002L0014 art. 3 (hors champ obligatoire)"],
        "sources_const_juris": [],
        "replaces_old": "CSE 11–49 salariés et commissions paritaires régionales interprofessionnelles (CPRI)",
        "surtranspositions_supprimees": "Suppression des CPRI et liberté totale de dialogue dans les TPE/PME.",
    },
    {
        "num": 92,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre III — Négociation collective libre et fin de l'extension des branches",
        "titre": "Liberté et conclusion de l'accord d'entreprise (référendum direct autorisé en toute taille)",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Dans toute entreprise, quelle que soit sa taille, un accord d'entreprise peut être librement conclu "
            "entre l'employeur et, au choix : soit les représentants élus visés à l'article 85, soit un ou plusieurs "
            "syndicats présents dans l'entreprise, soit directement par approbation à la majorité simple des salariés "
            "consultés par référendum électronique ou secret. Cet accord peut déroger à toute disposition supplétive "
            "du présent code et à toute convention de branche."
        ),
        "sources_ue": ["Charte DFUE art. 28"],
        "sources_const_juris": ["Préambule 1946 al. 8"],
        "replaces_old": "Art. L2232-11 à L2232-29 (monopole syndical de signature au-delà de 20 salariés, majorité de 50 % + référendum verrouillé, mandatement syndical externe)",
        "surtranspositions_supprimees": "Référendum d'entreprise libre et direct autorisé dans 100 % des entreprises sans veto syndical externe.",
    },
    {
        "num": 93,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre III — Négociation collective libre et fin de l'extension des branches",
        "titre": "Conventions de branche strictement volontaires (abrogation de l'extension obligatoire KALI)",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. Les conventions et accords collectifs de branche constituent des contrats de droit privé qui "
            "n'engagent exclusivement que les employeurs volontairement adhérents à une organisation patronale "
            "signataire ou ayant choisi d'y adhérer.\n"
            "2. La procédure ministérielle d'extension et d'élargissement obligatoire des conventions collectives "
            "de branche est abrogée. Les arrêtés d'extension antérieurs cessent de produire effet à l'égard des "
            "employeurs non adhérents à l'issue de la période transitoire prévue à l'article 100."
        ),
        "sources_ue": ["Aucune directive UE n'impose l'extension erga omnes des conventions de branche (cf. Royaume-Uni, Allemagne quasi sans extension, Danemark)"],
        "sources_const_juris": ["Liberté contractuelle et d'association (art. 4 DDHC)"],
        "replaces_old": "Art. L2261-15 à L2261-31 et 308 conventions collectives étendues KALI (148 514 articles étendus de force !)",
        "surtranspositions_supprimees": "Fin de la cartellisation réglementaire par les 308 conventions KALI étendues de force (dont notre audit a révélé 12 119 liens cassés !).",
    },
    {
        "num": 94,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre III — Négociation collective libre et fin de l'extension des branches",
        "titre": "Fin des obligations périodiques de négocier (NAO)",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "La négociation collective est strictement volontaire. Toutes les obligations légales périodiques de "
            "négocier en entreprise ou en branche (salaires, égalité, qualité de vie au travail, GEPP, seniors, "
            "pénibilité, droit à la déconnexion) ainsi que les pénalités financières afférentes sont abrogées."
        ),
        "sources_ue": ["Aucune directive UE n'impose de NAO périodiques"],
        "sources_const_juris": [],
        "replaces_old": "Art. L2241-1 à L2242-21 (obligations annuelles/triennales/quadriennales de négocier sous peine de sanctions URSSAF)",
        "surtranspositions_supprimees": "Suppression de toutes les négociations annuelles obligatoires (NAO) et de leurs sanctions.",
    },
    {
        "num": 95,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre III — Négociation collective libre et fin de l'extension des branches",
        "titre": "Dépôt numérique simplifié et libre dénonciation des accords",
        "nature": "SUPPLETIF",
        "texte": (
            "Tout accord d'entreprise entre en vigueur dès sa signature et son dépôt numérique simple sur un portail "
            "public. Il est conclu pour une durée déterminée ou indéterminée ; tout accord à durée indéterminée peut "
            "être dénoncé à tout moment par l'une des parties moyennant un préavis de trois mois, sans survie "
            "automatique au-delà du préavis sauf clause contraire."
        ),
        "sources_ue": [],
        "sources_const_juris": [],
        "replaces_old": "Art. L2261-9 à L2261-13 (survie forcée 15 mois après dénonciation + maintien des avantages)",
        "surtranspositions_supprimees": "Suppression de la survie forcée de 15 mois des accords dénoncés.",
    },
    {
        "num": 96,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre IV — Contrôle, médiation, justice et dispositions finales",
        "titre": "Inspection du travail : conseil, sécurité et droit à l'erreur",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "L'inspection du travail assure une mission prioritaire de conseil et contrôle le respect des seules "
            "dispositions d'ordre public du présent code relatives à la sécurité physique, au travail forcé ou "
            "dissimulé et aux planchers impératifs du droit de l'Union européenne. Hors situation de danger grave "
            "et imminent ou de fraude intentionnelle, toute sanction est obligatoirement précédée d'une mise en "
            "demeure amiable accordant un délai raisonnable de régularisation (droit à l'erreur)."
        ),
        "sources_ue": ["31989L0391 art. 4 § 2 (contrôle adéquat santé-sécurité)"],
        "sources_const_juris": [],
        "replaces_old": "Partie 8 du Code du travail (377 articles : contrôles formels multiples, amendes administratives DREETS directes)",
        "surtranspositions_supprimees": "Recentrage sur la sécurité physique et la fraude réelle avec droit à l'erreur impératif.",
    },
    {
        "num": 97,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre IV — Contrôle, médiation, justice et dispositions finales",
        "titre": "Médiation et arbitrage conventionnels",
        "nature": "SUPPLETIF",
        "texte": (
            "Les parties au contrat de travail peuvent convenir, lors de la conclusion du contrat ou après naissance "
            "du différend, de recourir à une médiation ou à un arbitrage indépendant, rapide et confidentiel pour "
            "trancher tout litige individuel relatif à l'exécution ou à la rupture du contrat, à l'exception des "
            "actions en nullité fondées sur l'article 66 qui demeurent de la compétence du juge judiciaire."
        ),
        "sources_ue": ["Directive 2008/52/CE (médiation civile et commerciale)"],
        "sources_const_juris": [],
        "replaces_old": "Art. L1411-4 (prohibition quasi totale de la clause compromissoire en droit du travail interne)",
        "surtranspositions_supprimees": "Ouverture de la médiation et de l'arbitrage rapide pour désengorger la justice du travail.",
    },
    {
        "num": 98,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre IV — Contrôle, médiation, justice et dispositions finales",
        "titre": "Juridiction du travail professionnalisée et jugement rapide",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "Les litiges individuels du travail sont jugés en première instance par une chambre sociale du tribunal "
            "judiciaire présidée dès l'origine par un magistrat professionnel, le cas échéant assisté d'assesseurs "
            "échevins. La procédure est écrite, dématérialisée et orientée vers une décision au fond dans un délai "
            "cible de six mois."
        ),
        "sources_ue": ["Charte DFUE art. 47 (droit à un tribunal impartial dans un délai raisonnable)"],
        "sources_const_juris": ["CEDH art. 6 § 1 (condamnations répétées de la France pour délais excessifs des prud'hommes)"],
        "replaces_old": "Art. L1411-1 à L1458-1 (conseils de prud'hommes paritaires non professionnels, départages lents, taux d'appel > 60 %)",
        "surtranspositions_supprimees": "Échevinage dès la première instance (comme en Alsace-Moselle et en Allemagne) pour diviser par quatre les délais.",
    },
    {
        "num": 99,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre IV — Contrôle, médiation, justice et dispositions finales",
        "titre": "Dépénalisation des manquements administratifs et sanctions proportionnées",
        "nature": "ORDRE_PUBLIC_UE",
        "texte": (
            "Les infractions aux dispositions d'ordre public du présent code sont sanctionnées par des amendes "
            "civiles ou administratives effectives, proportionnées et dissuasives prononcées après respect de "
            "l'article 96. Les sanctions pénales privatives de liberté sont exclusivement réservées au travail forcé "
            "(article 6), au travail dissimulé frauduleux et aux manquements délibérés ayant directement exposé un "
            "salarié à un danger mortel ou à une atteinte grave à son intégrité physique."
        ),
        "sources_ue": ["Clause standard UE : sanctions effectives, proportionnées et dissuasives (sans imposer le pénal)"],
        "sources_const_juris": ["Art. 8 DDHC (nécessité et proportionnalité des peines)"],
        "replaces_old": "Centaines de délits pénaux (délit d'entrave, contraventions de 4e/5e classe sur affichages, registres, CSE, temps de travail)",
        "surtranspositions_supprimees": "Dépénalisation massive du droit du travail (fin du délit d'entrave pénal et des contraventions bureaucratiques).",
    },
    {
        "num": 100,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre IV — Contrôle, médiation, justice et dispositions finales",
        "titre": "Abrogation de l'ancien code, transferts hors code et entrée en vigueur",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "texte": (
            "1. À l'entrée en vigueur du présent code, l'ensemble des huit parties législative et réglementaire "
            "de l'ancien code du travail (11 594 articles) est abrogé.\n"
            "2. Les dispositions relatives à l'assurance chômage, à l'indemnisation des demandeurs d'emploi, aux "
            "services publics de l'emploi et à l'enseignement professionnel initial relèvent des régimes propres "
            "de protection sociale et d'éducation.\n"
            "3. Le présent code entre en vigueur douze mois après sa promulgation afin de permettre aux entreprises "
            "et aux salariés d'adapter librement leurs contrats et accords collectifs."
        ),
        "sources_ue": [],
        "sources_const_juris": ["Principe de sécurité juridique (période transitoire d'adaptation de 12 mois)"],
        "replaces_old": "Intégralité des Parties 1 à 8 (11 594 articles, 1 064 774 mots) dont Parties 5 (Emploi), 6 (Formation) et 7 (Statuts spéciaux : journalistes, VRP, artistes, concierges, mannequins...)",
        "surtranspositions_supprimees": "Abrogation propre et intégrale des 11 594 articles actuels et suppression des régimes corporatistes de la Partie 7.",
    },
]
