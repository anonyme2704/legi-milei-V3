# -*- coding: utf-8 -*-
"""
Code de l'environnement minimal (V1.0 — 60 articles, 5 Livres).
Remplace les 7 232 articles (1 094 189 mots) du Code de l'environnement en vigueur.
100 % compatible avec le socle UE (2010/75 IED, 2014/52 EIE, 92/43 Habitats/Natura 2000,
2000/60 DCE Eau, 2008/98 Déchets/REP, 2004/35 Responsabilité environnementale)
et 100 % adoptable par simple loi ordinaire dans le respect intégral de la Charte de l'environnement
(Art. 1 à 7 Charte ; CC 2016-737 DC ; CC 2011-183/184 QPC ; Art. 4, 14, 16, 17 DDHC ; Art. 34 & 72 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — CHARTE CONSTITUTIONNELLE, PRÉCAUTION ET PARTICIPATION (1-12)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Principes constitutionnels de la Charte de l'environnement et liberté économique",
        "nature": "Constitution + UE",
        "base": "Art. 1 à 6 Charte de l'environnement ; Art. 4 & 17 DDHC",
        "texte": (
            "Conformément à la Charte de l'environnement de 2004, chacun a le droit de vivre dans un environnement équilibré et respectueux de la santé "
            "et le devoir de prendre part à sa préservation. Les politiques publiques concilient la protection de l'environnement, le développement économique, "
            "la réindustrialisation, la souveraineté énergétique et le progrès social. "
            "Le principe législatif de non-régression est abrogé ; toute norme environnementale repose sur des données scientifiques vérifiables et un bilan coûts-avantages proportionné."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Principe de précaution strictement recadré sur l'article 5 de la Charte",
        "nature": "Constitution",
        "base": "Art. 5 Charte de l'environnement",
        "texte": (
            "Conformément à l'article 5 de la Charte de l'environnement, lorsque la réalisation d'un dommage, bien qu'incertaine en l'état des connaissances scientifiques, "
            "pourrait affecter de manière grave et irréversible l'environnement, les autorités publiques veillent à la mise en œuvre de procédures d'évaluation des risques "
            "et à l'adoption de mesures provisoires et proportionnées afin de parer à la réalisation du dommage. "
            "Le principe de précaution ne peut fonder une interdiction définitive ni s'appliquer à un risque hypothétique dépourvu d'indice scientifique sérieux."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Principe de prévention et principe pollueur-payeur",
        "nature": "Constitution + UE",
        "base": "Art. 3 & 4 Charte de l'environnement ; Dir. 2004/35/CE",
        "texte": (
            "Toute personne prévient les atteintes graves qu'elle est susceptible de porter à l'environnement ou, à défaut, en limite les conséquences, "
            "et contribue à la réparation des dommages écologiques graves qu'elle cause de manière directe et avérée, conformément aux articles 3 et 4 de la Charte de l'environnement."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Interdiction des surtranspositions environnementales nationales",
        "nature": "Souplesse libérale",
        "base": "Principe de transposition stricte du droit de l'UE",
        "texte": (
            "Aucune disposition réglementaire ne peut fixer de seuil d'émission, d'interdiction de substance, de délai d'instruction ou d'obligation de déclaration "
            "plus contraignant que le droit de l'Union européenne en vigueur, sauf disposition législative expresse motivée par une étude d'impact économique et scientifique."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Évaluation des incidences sur l'environnement (strict plancher EIE)",
        "nature": "UE",
        "base": "Art. 4 & 5 dir. 2011/92/UE modifiée par dir. 2014/52/UE (EIE)",
        "texte": (
            "Les projets susceptibles d'avoir des incidences notables sur l'environnement font l'objet d'une évaluation des incidences sur l'environnement "
            "exclusivement dans les cas prévus par la directive 2011/92/UE modifiée par la directive 2014/52/UE : "
            "de plein droit pour les projets de l'annexe I de ladite directive, et après examen au cas par cas rapide (trente jours maximum) pour les projets de l'annexe II. "
            "Le rapport d'évaluation est proportionné et réutilise les données environnementales publiques existantes."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Participation du public dématérialisée et accès en mairie (Art. 7 Charte)",
        "nature": "Constitution + UE",
        "base": "Art. 7 Charte de l'environnement (CC 2011-183/184 QPC) ; Art. 6 dir. 2014/52/UE",
        "texte": (
            "Conformément à l'article 7 de la Charte de l'environnement et à l'article 6 de la directive 2014/52/UE, toute décision publique ayant une incidence directe et significative sur l'environnement "
            "fait l'objet d'une consultation du public par voie électronique d'une durée de trente jours pour les projets soumis à évaluation environnementale et de quinze jours dans les autres cas, "
            "avec mise à disposition gratuite d'un dossier papier consultable en mairie pour garantir l'accès effectif de tous les citoyens. "
            "L'enquête publique papier lourde, le commissaire enquêteur obligatoire et la Commission nationale du débat public (CNDP) sont abrogés."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Évaluation environnementale des plans et programmes (strict plancher UE)",
        "nature": "UE",
        "base": "Dir. 2001/42/CE (Plans et programmes)",
        "texte": (
            "L'évaluation environnementale des plans et programmes est strictement limitée au champ obligatoire de la directive 2001/42/CE "
            "et est menée conjointement avec la procédure d'adoption du plan afin d'éviter toute redondance."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Accès libre à l'information environnementale",
        "nature": "Constitution + UE",
        "base": "Art. 7 Charte ; Dir. 2003/4/CE (Convention d'Aarhus)",
        "texte": (
            "Toute personne a le droit d'accéder gratuitement aux informations relatives à l'environnement détenues par les autorités publiques, "
            "publiées proactivement en données ouvertes conformément à la directive 2003/4/CE, sous réserve des secrets protégés par la loi (défense nationale, secret des affaires, vie privée)."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Sécurisation et célérité du contentieux environnemental",
        "nature": "Constitution + UE",
        "base": "Art. 16 DDHC ; Art. 11 dir. 2011/92/UE (Aarhus)",
        "texte": (
            "Le délai de recours contentieux contre toute autorisation environnementale est unifié à deux mois à compter de sa publication électronique. "
            "Lorsqu'il constate un vice susceptible de régularisation, le juge sursoit à statuer pour permettre la régularisation sans annuler l'ensemble du projet. "
            "Le juge statue dans un délai cible de dix mois sur les projets industriels, énergétiques et d'infrastructures."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Intérêt à agir objectif et sanction des recours abusifs",
        "nature": "Constitution + Souplesse",
        "base": "Art. 16 DDHC ; CC 2018-772 DC (condition d'ancienneté objective)",
        "texte": (
            "L'intérêt à agir contre une autorisation environnementale appartient aux personnes directement lésées dans leurs conditions de vie ou de propriété "
            "et aux associations de protection de l'environnement régulièrement déclarées depuis au moins un an avant l'affichage de la demande et justifiant d'un objet et d'un ressort territorial en lien direct avec le projet. "
            "Tout recours exercé de manière dilatoire ou abusive engage la responsabilité civile de son auteur à hauteur du préjudice économique causé au porteur de projet."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Liberté d'affichage et fin de la police bureaucratique de la publicité extérieure",
        "nature": "Constitution + Souplesse",
        "base": "Art. 11 DDHC ; Art. 72 Const.",
        "texte": (
            "L'affichage et les enseignes commerciales sont libres hors monuments historiques classés et sites naturels inscrits, "
            "dans le respect des règles de sécurité routière et des règlements locaux éventuellement adoptés par les communes."
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Charte constitutionnelle, précaution et participation",
        "titre": "Prévention des risques naturels majeurs par l'information transparente",
        "nature": "UE + Souplesse",
        "base": "Dir. 2007/60/CE (Inondations)",
        "texte": (
            "L'État publie en données ouvertes la cartographie scientifique des zones inondables (directive 2007/60/CE) et des risques sismiques ou littoraux avérés, "
            "sans interdiction de construire dépourvue de justification technique mesurable ni confiscation sans indemnité."
        ),
    },

    # =========================================================================
    # LIVRE II — INDUSTRIE, INSTALLATIONS IED ET RÉINDUSTRIALISATION (13-24)
    # =========================================================================
    {
        "num": 13,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Autorisation environnementale unique alignée sur les seuils européens IED",
        "nature": "UE + Souplesse",
        "base": "Art. 4 & 10 dir. 2010/75/UE (IED) ; Fin du mille-feuille ICPE sous les seuils UE",
        "texte": (
            "Seules les installations industrielles et d'élevage atteignant les seuils de l'annexe I de la directive 2010/75/UE relative aux émissions industrielles (IED) "
            "ou relevant de la directive 2012/18/UE (SEVESO III) sont soumises à une autorisation environnementale unique. "
            "L'ensemble des petites installations industrielles, artisanales ou agricoles situées en dessous des seuils européens relève d'une simple déclaration électronique gratuite "
            "emportant droit immédiat d'exploitation dans le respect de prescriptions générales standards."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Guichet unique et délai maximal d'instruction de six mois",
        "nature": "Souplesse libérale",
        "base": "Réindustrialisation rapide ; Instruction parallèle",
        "texte": (
            "L'autorisation environnementale unique mentionnée à l'article 13 intègre l'ensemble des décisions environnementales requises pour le projet "
            "(IED, eau, dérogation espèces protégées, défrichement). Elle est instruite par un guichet unique préfectoral en parallèle du permis de construire "
            "et délivrée dans un délai maximal de six mois (neuf mois pour les sites SEVESO seuil haut)."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Meilleures techniques disponibles (MTD) sans surcouche préfectorale",
        "nature": "UE",
        "base": "Art. 14 & 15 dir. 2010/75/UE (IED)",
        "texte": (
            "Les valeurs limites d'émission des installations soumises à autorisation sont fixées par référence directe aux conclusions sur les meilleures techniques disponibles (MTD) "
            "adoptées par la Commission européenne en application de la directive 2010/75/UE. "
            "Le préfet ne peut imposer de valeurs plus sévères que si une norme de qualité environnementale européenne l'exige localement, "
            "et accorde les dérogations techniques prévues à l'article 15 paragraphe 4 de ladite directive lorsque le coût est disproportionné au bénéfice environnemental."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Sécurité des sites SEVESO III (application stricte UE)",
        "nature": "UE",
        "base": "Dir. 2012/18/UE (SEVESO III)",
        "texte": (
            "Les établissements présentant des dangers d'accidents majeurs impliquant des substances dangereuses sont régis exclusivement par la directive 2012/18/UE "
            "(politique de prévention, rapport de sécurité, plan d'opération interne et information des riverains)."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Remise en état des friches industrielles proportionnée à l'usage futur",
        "nature": "Souplesse libérale",
        "base": "Art. 22 dir. 2010/75/UE ; Réindustrialisation des friches",
        "texte": (
            "Lors de la cessation définitive d'une installation IED, la remise en état du site vise uniquement à le rendre compatible avec son usage futur industriel ou commercial convenu "
            "et à supprimer les risques graves pour la santé humaine, conformément au rapport de base prévu à l'article 22 de la directive 2010/75/UE. "
            "Un tiers aménageur peut librement se substituer à l'exploitant pour réhabiliter une friche industrielle."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Substances chimiques REACH, CLP et biocides (application directe UE)",
        "nature": "UE",
        "base": "Règlements (CE) 1907/2006 (REACH), 1272/2008 (CLP) & (UE) 528/2012",
        "texte": (
            "La fabrication, l'importation, l'utilisation et la mise sur le marché des substances chimiques, mélanges et produits biocides "
            "sont directement régies par les règlements européens REACH, CLP et Biocides, sans interdiction nationale unilatérale ni double déclaration."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Sûreté nucléaire indépendante et souveraineté bas-carbone",
        "nature": "UE",
        "base": "Dir. 2009/71/Euratom modifiée par 2014/87/Euratom ; Dir. 2011/70/Euratom",
        "texte": (
            "La sûreté des installations nucléaires civiles et la gestion responsable des combustibles usés et déchets radioactifs sont contrôlées "
            "par une autorité de sûreté nucléaire indépendante sur des critères exclusivement scientifiques et techniques conformément aux directives Euratom en vigueur, "
            "sans plafond politique de puissance ni fermeture administrative d'un réacteur jugé sûr."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Système européen d'échange de quotas d'émission (ETS) et MACF",
        "nature": "UE",
        "base": "Dir. 2003/87/CE (EU ETS) ; Règlement (UE) 2023/956 (MACF/CBAM)",
        "texte": (
            "La tarification du carbone pour l'industrie, l'énergie et les transports couverts relève exclusivement du système européen d'échange de quotas d'émission (EU ETS) "
            "et du mécanisme d'ajustement carbone aux frontières (MACF), sans taxe carbone nationale redondante sur les secteurs déjà couverts par l'ETS."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Organismes génétiquement modifiés et nouvelles techniques génomiques (NGT)",
        "nature": "UE",
        "base": "Dir. 2001/18/CE ; Règlement (CE) 1829/2003",
        "texte": (
            "La recherche, la culture et la mise sur le marché d'organismes issus de biotechnologies modernes ou de nouvelles techniques génomiques "
            "sont exclusivement régies par les autorisations scientifiques de l'Autorité européenne de sécurité des aliments (EFSA) et le droit de l'Union européenne, "
            "toute clause de sauvegarde nationale non fondée sur un danger scientifique nouveau avéré étant abrogée."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Suppression des bilans GES obligatoires et du reporting extra-financier national",
        "nature": "Souplesse libérale",
        "base": "Fin des obligations nationales BEGES / plans de transition hors CSRD UE",
        "texte": (
            "L'obligation nationale d'établir des bilans d'émissions de gaz à effet de serre (BEGES) ou des plans de transition climatique "
            "pour les entreprises situées en dessous des seuils européens applicables est abrogée."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Carrières et matières premières critiques (Critical Raw Materials Act)",
        "nature": "UE",
        "base": "Règlement (UE) 2024/1252 (CRMA)",
        "texte": (
            "L'extraction et le raffinage de matières premières critiques et minéraux stratégiques bénéficient des délais accélérés et du statut de projet stratégique "
            "prévus par le règlement (UE) 2024/1252."
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Industrie, installations IED et réindustrialisation",
        "titre": "Auto-contrôle et inspections proportionnées",
        "nature": "UE",
        "base": "Art. 23 dir. 2010/75/UE (IED)",
        "texte": (
            "Les inspections environnementales des installations autorisées sont proportionnées au niveau de risque réel (tous les un à trois ans selon l'article 23 de la directive 2010/75/UE), "
            "privilégiant la mise en conformité rapide avant toute sanction."
        ),
    },

    # =========================================================================
    # LIVRE III — EAU, AIR ET INFRASTRUCTURES HYDRAULIQUES (25-35)
    # =========================================================================
    {
        "num": 25,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Gestion de l'eau au strict socle de la directive-cadre (DCE)",
        "nature": "UE",
        "base": "Art. 1er, 4 & 13 dir. 2000/60/CE (DCE)",
        "texte": (
            "La politique de l'eau vise la prévention de la détérioration et l'atteinte du bon état des masses d'eau de surface et souterraines "
            "au moyen des seuls plans de gestion de district hydrographique prévus à l'article 13 de la directive 2000/60/CE. "
            "Les schémas locaux redondants opposables aux projets (SAGE prescriptifs) sont supprimés."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Stockage de l'eau, hydroélectricité et dérogation d'intérêt général majeur (Art. 4 § 7 DCE)",
        "nature": "UE + Souplesse",
        "base": "Art. 4 § 7 dir. 2000/60/CE (DCE)",
        "texte": (
            "Conformément à l'article 4 paragraphe 7 de la directive 2000/60/CE, les projets d'infrastructures hydrauliques, de stockage hivernal de l'eau pour l'agriculture ou l'eau potable, "
            "de navigation et d'hydroélectricité peuvent être autorisés pour des motifs d'intérêt général majeur ou lorsque leurs bénéfices pour la santé humaine, la sécurité ou le développement durable "
            "l'emportent sur les atteintes locales, sous réserve du maintien d'un débit biologique minimal et de mesures d'atténuation pratiques."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Simplification de la police de l'eau (IOTA) et libre entretien des cours d'eau",
        "nature": "Souplesse libérale",
        "base": "Suppression des dossiers lourds pour l'entretien courant des fossés et rivières",
        "texte": (
            "L'entretien courant des fossés, drainages agricoles existants, berges et embâcles par les propriétaires riverains ou collectivités est libre sans autorisation préalable. "
            "Seuls les prélèvements ou rejets susceptibles d'altérer significativement une masse d'eau au sens de la directive 2000/60/CE relèvent d'une déclaration ou de l'autorisation unique de l'article 14."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Assainissement urbain et eaux de baignade (strict socle UE)",
        "nature": "UE",
        "base": "Dir. 91/271/CEE (ERU) ; Dir. 2006/7/CE (Eaux de baignade)",
        "texte": (
            "La collecte et le traitement des eaux résiduaires urbaines ainsi que la surveillance de la qualité des eaux de baignade sont régis exclusivement par les directives européennes en vigueur."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Réutilisation libre des eaux usées traitées",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2020/741 (REUT)",
        "texte": (
            "La réutilisation des eaux usées traitées pour l'irrigation agricole, l'industrie, le lavage urbain ou l'arrosage est libre dès lors que les normes sanitaires "
            "du règlement (UE) 2020/741 sont respectées, sans autorisation préfectorale complexe."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Fin de la parafiscalité des Agences de l'eau (consentement à l'impôt)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const. ; Art. 9 dir. 2000/60/CE (récupération des coûts)",
        "texte": (
            "Les redevances liées aux services de l'eau respectent le principe de récupération des coûts des services liés à l'utilisation de l'eau prévu à l'article 9 de la directive 2000/60/CE. "
            "Tout prélèvement fiscal sur l'eau excédant le coût réel du service rendu est voté exclusivement en loi de finances ; les budgets des agences de l'eau sont intégrés au budget général de l'État."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Qualité de l'air ambiant (strict socle UE sans ZFE ni PCAET imposés)",
        "nature": "UE + Souplesse",
        "base": "Dir. 2008/50/CE & (UE) 2024/2881 (Qualité de l'air) ; Art. 72 Const.",
        "texte": (
            "La surveillance et le respect des valeurs limites de qualité de l'air ambiant s'exercent conformément au droit de l'Union européenne. "
            "L'obligation faite aux intercommunalités d'adopter des plans climat-air-énergie territoriaux (PCAET) et d'instaurer des zones à faibles émissions (ZFE) est abrogée."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Lutte contre les nuisances sonores (strict socle UE)",
        "nature": "UE",
        "base": "Dir. 2002/49/CE (Bruit dans l'environnement)",
        "texte": (
            "La cartographie du bruit des grandes infrastructures de transport et agglomérations est strictement alignée sur les seuils de la directive 2002/49/CE."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Protection du littoral et liberté d'aménagement équilibrée",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Const. ; Art. 17 DDHC ; Fin du verrouillage absolu loi Littoral",
        "texte": (
            "La bande littorale des cent mètres hors zones urbanisées demeure protégée contre l'urbanisation diffuse, "
            "mais les communes littorales peuvent librement densifier les bourgs et hameaux existants et implanter des infrastructures portuaires, énergétiques ou économiques "
            "dans le cadre du Code Construction & Urbanisme minimal."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Stratégie pour le milieu marin (strict socle UE)",
        "nature": "UE",
        "base": "Dir. 2008/56/CE (DCSMM)",
        "texte": (
            "La protection du milieu marin s'exerce dans le strict cadre de la directive 2008/56/CE, sans interdiction nationale unilatérale des activités de pêche ou d'énergie en mer autorisées par l'Union."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Eau, air et infrastructures hydrauliques",
        "titre": "Gestion des sécheresses transparente et priorisée",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique des usages économiques",
        "texte": (
            "Les mesures temporaires de restriction des prélèvements en cas de sécheresse avérée reposent sur des seuils hydrologiques scientifiques publiés en temps réel, "
            "sont strictement proportionnées et préservent l'eau potable, la sûreté industrielle et les cultures stratégiques."
        ),
    },

    # =========================================================================
    # LIVRE IV — BIODIVERSITÉ, NATURA 2000 ET DÉCHETS (36-49)
    # =========================================================================
    {
        "num": 36,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Réseau Natura 2000 et gestion contractuelle libre",
        "nature": "UE + Souplesse",
        "base": "Art. 6 dir. 92/43/CEE (Habitats) ; Dir. 2009/147/CE (Oiseaux)",
        "texte": (
            "La conservation des habitats naturels et espèces d'intérêt communautaire des sites Natura 2000 désignés en application des directives 92/43/CEE et 2009/147/CE "
            "est assurée en priorité par des contrats librement négociés et rémunérés avec les propriétaires, exploitants agricoles et forestiers, "
            "dans le respect du droit de propriété garanti par l'article 17 de la Déclaration des droits de l'homme et du citoyen."
        ),
    },
    {
        "num": 37,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Dérogation RIIPM pour les projets industriels, énergétiques et d'infrastructures",
        "nature": "UE + Souplesse",
        "base": "Art. 6 § 4 & Art. 16 dir. 92/43/CEE (Habitats)",
        "texte": (
            "Conformément aux articles 6 paragraphe 4 et 16 de la directive 92/43/CEE, lorsqu'un projet affecte un site Natura 2000 ou une espèce protégée, "
            "il peut être autorisé pour des raisons impératives d'intérêt public majeur (RIIPM), y compris de nature sociale ou économique, en l'absence de solution alternative raisonnable "
            "et moyennant des mesures compensatoires proportionnées. Les projets d'industrie stratégique, d'énergie décarbonée, de logement en zone tendue et d'infrastructures essentielles "
            "bénéficient d'une présomption légale de raison impérative d'intérêt public majeur."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Espèces protégées : liste strictement alignée sur l'Union européenne",
        "nature": "UE + Souplesse",
        "base": "Annexe IV dir. 92/43/CEE ; Fin des extensions nationales abusives",
        "texte": (
            "La liste des espèces animales et végétales strictement protégées est alignée sur les annexes des directives 92/43/CEE et 2009/147/CE. "
            "L'atteinte involontaire et mineure dans le cadre d'une activité agricole, forestière ou de construction légalement autorisée ne constitue pas une infraction "
            "dès lors que l'état de conservation de la population concernée n'est pas menacé."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Régulation proportionnée des grands prédateurs (loup, ours)",
        "nature": "UE + Souplesse",
        "base": "Art. 16 § 1 b) dir. 92/43/CEE (prévention dommages importants à l'élevage)",
        "texte": (
            "Conformément à l'article 16 de la directive 92/43/CEE, la défense immédiate des troupeaux et les prélèvements de régulation des grands prédateurs (loup, ours) "
            "sont autorisés sur simple déclaration lorsque des dommages importants à l'élevage sont constatés, dans le respect de l'état de conservation favorable de l'espèce."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Parcs nationaux, réserves et respect du droit de propriété",
        "nature": "Constitution",
        "base": "Art. 17 DDHC ; Art. 72 Const.",
        "texte": (
            "Aucune création ou extension de réserve naturelle ou de parc national ne peut restreindre l'usage d'une propriété privée sans l'accord du propriétaire "
            "ou une indemnisation juste et préalable. Les droits de préemption environnementaux abusifs sont abrogés."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Chasse et pêche de loisir : règles scientifiques stables",
        "nature": "UE + Souplesse",
        "base": "Dir. 2009/147/CE (Oiseaux) ; Fin de l'instabilité contentieuse annuelle",
        "texte": (
            "L'exercice de la chasse et de la pêche de loisir est libre sur les propriétés privées avec l'accord du propriétaire, "
            "dans le respect des périodes de reproduction et de migration fixées sur base scientifique conformément à la directive 2009/147/CE."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Dissolution de la police autonome de l'OFB",
        "nature": "Souplesse libérale",
        "base": "Recentrage régalien (gendarmerie/police) ; Fin des contrôles armés intrusifs",
        "texte": (
            "L'Office français de la biodiversité (OFB) est dissous en tant que corps de police environnementale autonome. "
            "Ses missions de police judiciaire sont transférées à la gendarmerie nationale et à la police nationale sous l'autorité exclusive du procureur de la République, "
            "et ses missions scientifiques aux instituts publics de recherche."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Gestion des déchets et hiérarchie européenne",
        "nature": "UE",
        "base": "Art. 4 & 13 dir. 2008/98/CE (Déchets)",
        "texte": (
            "La gestion des déchets respecte la hiérarchie européenne (prévention, réemploi, recyclage, valorisation énergétique, élimination) "
            "sans mettre en danger la santé humaine ni nuire à l'environnement, conformément à la directive 2008/98/CE."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Sortie automatique du statut de déchet (économie circulaire industrielle)",
        "nature": "UE + Souplesse",
        "base": "Art. 5 & 6 dir. 2008/98/CE (Sous-produits et sortie du statut de déchet)",
        "texte": (
            "Conformément aux articles 5 et 6 de la directive 2008/98/CE, tout sous-produit industriel ou toute matière ayant subi une opération de recyclage ou de valorisation "
            "cesse de plein droit d'être un déchet dès lors qu'il répond à un marché ou à une demande et satisfait aux normes techniques applicables aux produits, "
            "sans autorisation administrative préalable."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "REP strictement ramenée au plancher UE et abrogation des surcouches AGEC",
        "nature": "UE + Souplesse",
        "base": "Art. 8 & 8 bis dir. 2008/98/CE ; Abrogation des ~15 filières REP purement nationales (loi AGEC)",
        "texte": (
            "La responsabilité élargie du producteur (REP) est strictement limitée aux seules filières obligatoires en vertu du droit de l'Union européenne "
            "(emballages, équipements électriques et électroniques, piles et batteries, véhicules hors d'usage et produits plastique à usage unique visés par la directive 2019/904). "
            "Les filières REP purement nationales issues de la loi AGEC (jouets, articles de sport, bricolage, mobilier, textiles sanitaires, gommes) ainsi que la signalétique nationale obligatoire Triman/info-tri sont abrogées."
        ),
    },
    {
        "num": 46,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Transferts transfrontaliers de déchets et recyclage libre",
        "nature": "UE",
        "base": "Règlement (UE) 2024/1157 (Transferts de déchets)",
        "texte": (
            "Les transferts de déchets au sein de l'Union européenne et vers les pays tiers sont directement régis par le règlement (UE) 2024/1157. "
            "Les entreprises choisissent librement leur prestataire de collecte et de recyclage sans monopole territorial."
        ),
    },
    {
        "num": 47,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Fin des interdictions nationales unilatérales d'emballages et de produits",
        "nature": "UE + Souplesse",
        "base": "Art. 34 TFUE ; Règlement (UE) 2025/40 (PPWR Emballages)",
        "texte": (
            "Les exigences relatives aux emballages, au réemploi et aux plastiques à usage unique sont exclusivement celles des règlements et directives de l'Union européenne ; "
            "les interdictions nationales unilatérales entravant la libre circulation des marchandises (notamment sur les emballages fruits et légumes ou la vaisselle jetable hors socle UE) sont abrogées."
        ),
    },
    {
        "num": 48,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Biodéchets : collecte incitative libre sans obligation punitive",
        "nature": "UE + Souplesse",
        "base": "Art. 22 dir. 2008/98/CE ; Art. 72 Const.",
        "texte": (
            "Les collectivités territoriales organisent librement le tri à la source ou le compostage volontaire des biodéchets conformément à l'article 22 de la directive 2008/98/CE, "
            "sans sanction administrative contre les particuliers."
        ),
    },
    {
        "num": 49,
        "livre": "Livre IV — Biodiversité, Natura 2000 et déchets",
        "titre": "Bien-être animal et élevages (alignement strict UE)",
        "nature": "UE",
        "base": "Dir. 98/58/CE (animaux dans les élevages)",
        "texte": (
            "Les normes de protection des animaux dans les élevages et lors du transport sont strictement alignées sur les directives et règlements de l'Union européenne, "
            "sans distorsion de concurrence nationale."
        ),
    },

    # =========================================================================
    # LIVRE V — RESPONSABILITÉ, AGENCES ET TRANSITION (50-60)
    # =========================================================================
    {
        "num": 50,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Responsabilité environnementale (Directive 2004/35/CE)",
        "nature": "UE + Constitution",
        "base": "Art. 1er, 5 & 6 dir. 2004/35/CE ; Art. 4 Charte de l'environnement",
        "texte": (
            "Conformément à la directive 2004/35/CE et à l'article 4 de la Charte de l'environnement, l'exploitant dont l'activité professionnelle cause un dommage environnemental grave et avéré "
            "aux espèces et habitats protégés, aux eaux ou aux sols (risque grave pour la santé humaine), ou une menace imminente d'un tel dommage, "
            "prend sans délai les mesures de prévention et de réparation primaires nécessaires et en supporte le coût réel."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Exonérations et proportionnalité de la responsabilité environnementale",
        "nature": "UE",
        "base": "Art. 8 § 4 dir. 2004/35/CE (défense permis et état des connaissances)",
        "texte": (
            "Conformément à l'article 8 paragraphe 4 de la directive 2004/35/CE, l'exploitant n'est pas tenu de supporter le coût des actions de réparation "
            "lorsqu'il apporte la preuve qu'il n'a commis aucune faute ni négligence et que le dommage résulte d'une émission expressément autorisée par son permis "
            "ou d'une activité qui n'était pas considérée comme susceptible de causer un dommage en l'état des connaissances scientifiques au moment des faits."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Sanctions pénales recentrées sur les pollutions graves intentionnelles",
        "nature": "UE + Constitution",
        "base": "Dir. (UE) 2024/1203 (Criminalité environnementale) ; Art. 8 DDHC",
        "texte": (
            "Seules les pollutions graves, les trafics illicites de déchets dangereux ou d'espèces protégées et les atteintes majeures commis intentionnellement ou par négligence grave "
            "sont passibles de sanctions pénales proportionnées conformément à la directive (UE) 2024/1203. "
            "Les délits pénaux sanctionnant des manquements purement formels, déclaratifs ou involontaires mineurs sont abrogés."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Suppression des taxes affectées et dissolution des agences redondantes (ADEME)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const.",
        "texte": (
            "Conformément à l'article 14 de la Déclaration des droits de l'homme et du citoyen et à l'article 34 de la Constitution, "
            "toute taxe environnementale ou redevance affectée (notamment TGAP majorée hors loi de finances ou éco-contributions nationales) relève exclusivement de la loi de finances. "
            "L'Agence de la transition écologique (ADEME) et les conseils consultatifs environnementaux redondants sont dissous, les crédits de recherche éventuellement maintenus étant gérés directement en loi de finances."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Libre administration des collectivités territoriales",
        "nature": "Constitution",
        "base": "Art. 72 Constitution",
        "texte": (
            "Conformément à l'article 72 de la Constitution, les collectivités territoriales gèrent librement leurs espaces verts, déchets et politiques locales de cadre de vie, "
            "sans planification climatique ou environnementale nationale obligatoire."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Droit au recours juridictionnel et médiation",
        "nature": "Constitution",
        "base": "Art. 16 DDHC",
        "texte": (
            "Toute décision individuelle de refus, de mise en demeure ou de sanction prise en application du présent code est motivée et susceptible d'un recours juridictionnel effectif, "
            "les parties pouvant librement recourir à la médiation environnementale."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Clause de fermeture anti-surtransposition",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Aucune circulaire, instruction ministérielle, doctrine administrative ou arrêté préfectoral ne peut opposer aux entreprises, agriculteurs ou citoyens "
            "une exigence environnementale plus stricte que le texte du présent code ou des actes européens directement applicables."
        ),
    },
    {
        "num": 57,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Non-rétroactivité et maintien des autorisations en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC (sécurité juridique)",
        "texte": (
            "Les autorisations environnementales, contrats Natura 2000 et agréments valablement délivrés avant l'entrée en vigueur du présent code demeurent valables, "
            "les exploitants situés sous les seuils européens de l'article 13 pouvant demander immédiatement leur bascule au régime déclaratif simplifié."
        ),
    },
    {
        "num": 58,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Liquidation ordonnée des organismes dissous",
        "nature": "Codification",
        "base": "Transition budgétaire transparente",
        "texte": (
            "Un décret en Conseil d'État organise dans un délai de douze mois le transfert des personnels et missions régaliennes ou scientifiques de la CNDP, de l'OFB et de l'ADEME "
            "dans le strict respect des droits acquis des agents."
        ),
    },
    {
        "num": 59,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Abrogation intégrale du Code de l'environnement antérieur (7 232 articles)",
        "nature": "Codification",
        "base": "Abrogation des 7 232 articles du Code de l'environnement en vigueur",
        "texte": (
            "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 7 232 articles des parties législative et réglementaire "
            "du Code de l'environnement en vigueur ainsi que toutes les dispositions réglementaires contraires ou redondantes."
        ),
    },
    {
        "num": 60,
        "livre": "Livre V — Responsabilité, agences et transition",
        "titre": "Entrée en vigueur et caractère de loi ordinaire",
        "nature": "Codification",
        "base": "Art. 34 Constitution (adoption par loi ordinaire sans révision constitutionnelle)",
        "texte": (
            "Le présent code relève intégralement du domaine de la loi ordinaire et entre en vigueur le premier jour du septième mois suivant sa promulgation."
        ),
    },
]
