"""
Prototype de Partie réglementaire minimale du Code de l'environnement (R. 1 à R. 40).
Remplace les 5 020 articles réglementaires (R, D et A) du Code de l'environnement LEGI (-99,20 %).
Conçu comme verrou anti-rebureaucratisation opérationnel de la partie législative minimale (63 articles).
"""
from __future__ import annotations

ARTICLES_R: list[dict] = [
    # =========================================================================
    # LIVRE I — VERROU ANTI-REBUREAUCRATISATION, GUICHET UNIQUE ET EIE
    # =========================================================================
    {
        "num": 1,
        "code_num": "R. 1",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Verrou anti-rebureaucratisation et règle « 1 pour 0 »",
        "art_leg": "Art. 1, Art. 4, Art. 56",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "Conformément aux articles 4 et 56 du présent code, aucun décret, arrêté ministériel, "
            "arrêté préfectoral, instruction ou circulaire ne peut instituer une autorisation préalable, "
            "un comité consultatif, un formulaire CERFA supplémentaire, un seuil technique plus strict "
            "ou un délai d'instruction excédant ceux fixés par le code législatif ou le droit de l'Union "
            "européenne. Selon la règle « 1 pour 0 », toute prescription nouvelle strictement exigée par "
            "un acte européen entraîne l'abrogation d'une disposition nationale équivalente. Les arrêtés "
            "techniques non consolidés dans le répertoire numérique unique prévu à l'article R. 2 sont "
            "abrogés de plein droit à l'issue d'un délai de douze mois. Les circulaires rappelant "
            "l'interdiction de toute surtransposition sont opposables à l'administration."
        ),
    },
    {
        "num": 2,
        "code_num": "R. 2",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Répertoire numérique unique des prescriptions techniques et droit à l'erreur",
        "art_leg": "Art. 4, Art. 8, Art. 56",
        "base_ue": "Anti-bureaucratie ; Dir. 2003/4/CE",
        "texte": (
            "Le ministre chargé de l'environnement publie gratuitement en données ouvertes un répertoire "
            "numérique unique consolidant l'intégralité des décrets, prescriptions générales et annexes "
            "techniques européennes applicables sur le territoire national. Ce répertoire est mis à jour "
            "en temps réel. Toute norme technique, fiche de doctrine, guide méthodologique ou arrêté "
            "n'y figurant pas est inopposable aux entreprises, aux collectivités, aux agriculteurs et "
            "aux particuliers. En cas de première méconnaissance involontaire d'une règle de forme, "
            "l'exploitant de bonne foi bénéficie d'un droit à régularisation sans sanction dans le délai "
            "fixé par l'autorité compétente, hors atteinte grave à la santé humaine ou à l'environnement."
        ),
    },
    {
        "num": 3,
        "code_num": "R. 3",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Guichet numérique unique environnemental et complétude en quinze jours",
        "art_leg": "Art. 13, Art. 14, Art. 61",
        "base_ue": "Anti-bureaucratie ; Dématérialisation intégrale",
        "texte": (
            "Toutes les déclarations, demandes d'examen au cas par cas, dossiers d'autorisation "
            "environnementale unique et transmissions d'autocontrôle s'effectuent exclusivement via un "
            "guichet numérique unique national rattaché à chaque préfecture, sans dépôt papier ni double "
            "saisie entre administrations. Le dépôt génère immédiatement un accusé de réception daté "
            "comportant le calendrier maximal d'instruction. L'autorité compétente vérifie la complétude "
            "formelle du dossier dans un délai maximal de quinze jours calendaires. Elle ne peut adresser "
            "qu'une seule demande de pièces complémentaires, strictement limitée aux éléments exigés par "
            "le présent code. À défaut de réponse dans ce délai de quinze jours, le dossier est réputé "
            "complet de plein droit."
        ),
    },
    {
        "num": 4,
        "code_num": "R. 4",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Silence vaut accord à deux mois et instruction unique plafonnée à six mois",
        "art_leg": "Art. 14, Art. 55, Art. 61",
        "base_ue": "Anti-bureaucratie ; Simplification des délais",
        "texte": (
            "Pour toute demande individuelle prévue par le présent code ne relevant pas d'une obligation "
            "européenne de décision expresse, notamment hors évaluation environnementale, installations "
            "IED, sites SEVESO et sites Natura 2000, le silence gardé par l'administration pendant deux "
            "mois à compter du dépôt complet vaut accord. L'autorisation environnementale unique visée à "
            "l'article 14 est instruite en parallèle du permis de construire et délivrée dans un délai "
            "maximal de six mois, porté à neuf mois pour les établissements SEVESO seuil haut. Les avis "
            "administratifs internes non rendus dans un délai de trente jours sont réputés favorables "
            "sans pouvoir suspendre le délai global d'instruction."
        ),
    },
    {
        "num": 5,
        "code_num": "R. 5",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Champ de l'évaluation environnementale par renvoi direct aux annexes I et II UE",
        "art_leg": "Art. 4, Art. 5",
        "base_ue": "Dir. 2011/92/UE mod. 2014/52/UE, ann. I-II",
        "texte": (
            "L'évaluation des incidences sur l'environnement prévue à l'article 5 s'applique par renvoi "
            "direct et exclusif aux catégories et seuils des annexes I et II de la directive 2011/92/UE "
            "modifiée par la directive 2014/52/UE, publiées au répertoire de l'article R. 2. Les projets "
            "de l'annexe I sont soumis de plein droit à évaluation ; ceux de l'annexe II relèvent de "
            "l'examen au cas par cas régi par l'article R. 6. Toute nomenclature nationale abaissant "
            "ces seuils ou ajoutant des catégories de projets est abrogée. Les modifications mineures "
            "d'installations existantes sans accroissement notable des incidences sont dispensées "
            "d'évaluation environnementale."
        ),
    },
    {
        "num": 6,
        "code_num": "R. 6",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Examen au cas par cas sous trente-cinq jours et clause filet",
        "art_leg": "Art. 5, Art. 13",
        "base_ue": "Dir. 2011/92/UE mod. 2014/52/UE, art. 4 & ann. III",
        "texte": (
            "La demande d'examen au cas par cas est déposée sur le guichet de l'article R. 3 au moyen "
            "d'un formulaire électronique unique strictement limité aux informations de l'annexe II bis "
            "de la directive 2011/92/UE. L'autorité compétente se prononce au regard des seuls critères "
            "de l'annexe III, incluant les effets cumulés avec les projets existants ou approuvés, par "
            "décision motivée publiée sous trente jours à compter du dépôt complet. Ce délai est plafonné "
            "à trente-cinq jours lorsque la clause filet est activée pour un projet sous seuil présentant "
            "des risques notables avérés. Conformément à l'article 5, le silence de l'autorité ne vaut "
            "pas dispense d'évaluation."
        ),
    },
    {
        "num": 7,
        "code_num": "R. 7",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Contenu strict de l'étude d'impact et réutilisation des données ouvertes",
        "art_leg": "Art. 5, Art. 7, Art. 8",
        "base_ue": "Dir. 2011/92/UE, ann. IV ; Dir. 2001/42/CE, ann. I",
        "texte": (
            "Le rapport d'évaluation des incidences sur l'environnement comprend exclusivement les "
            "éléments énumérés à l'annexe IV de la directive 2011/92/UE, proportionnés aux enjeux réels "
            "du projet et présentés avec un résumé non technique clair. Pour les plans et programmes "
            "visés à l'article 7, le rapport est strictement limité à l'annexe I de la directive "
            "2001/42/CE et fusionné avec le rapport de présentation. Le maître d'ouvrage réutilise de "
            "plein droit les données environnementales publiques ouvertes disponibles sur le portail "
            "national ; l'administration ne peut exiger d'inventaires de terrain redondants lorsque des "
            "données scientifiques de moins de cinq ans existent."
        ),
    },
    {
        "num": 8,
        "code_num": "R. 8",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Consultation électronique du public en trente jours et accès gratuit en mairie",
        "art_leg": "Art. 6, Art. 8",
        "base_ue": "Art. 7 Charte ; Dir. 2011/92/UE, art. 6",
        "texte": (
            "La participation du public prévue à l'article 6 s'effectue exclusivement par consultation "
            "électronique sur le guichet de l'article R. 3, remplaçant définitivement l'enquête publique "
            "papier, le commissaire enquêteur et les procédures de la CNDP. Sa durée est fixée à trente "
            "jours pour les projets soumis à évaluation environnementale et pour les plans et programmes, "
            "et à quinze jours dans les autres cas. Un exemplaire papier complet est mis gratuitement à "
            "disposition en mairie pendant toute la durée de la consultation. L'autorité compétente publie "
            "dans les quinze jours suivant la clôture une synthèse des observations et les motifs de sa "
            "décision."
        ),
    },
    {
        "num": 9,
        "code_num": "R. 9",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Publicité des autorisations, intérêt à agir et régularisation contentieuse",
        "art_leg": "Art. 9, Art. 10, Art. 55",
        "base_ue": "Dir. 2011/92/UE, art. 11 ; Convention d'Aarhus",
        "texte": (
            "La publication intégrale de l'autorisation environnementale sur le site internet de la "
            "préfecture et l'affichage visible sur le terrain d'assiette pendant deux mois font courir "
            "le délai de recours contentieux de deux mois prévu à l'article 9. L'association requérante "
            "joint à sa requête ses statuts déposés depuis au moins un an avant l'affichage de la demande "
            "et la justification de son lien territorial direct au sens de l'article 10. En cas de sursis "
            "à statuer prononcé par le juge pour régularisation d'un vice, l'autorité compétente statue "
            "sur la mesure corrective dans un délai maximal de deux mois, sans reprendre les phases "
            "procédurales demeurées régulières."
        ),
    },
    {
        "num": 10,
        "code_num": "R. 10",
        "livre": "Livre I — Verrou anti-rebureaucratisation, guichet unique, EIE et information",
        "titre": "Portail numérique unique des risques majeurs, IAL gratuit et libre affichage",
        "art_leg": "Art. 11, Art. 12",
        "base_ue": "Dir. 2007/60/CE (Inondations)",
        "texte": (
            "L'État maintient un portail numérique unique publiant en données ouvertes les cartes des "
            "surfaces inondables établies en application de la directive 2007/60/CE ainsi que les zonages "
            "scientifiques des risques sismiques, miniers, technologiques et littoraux avérés. Ce portail "
            "délivre gratuitement et instantanément, par référence cadastrale, l'état numérique unique "
            "d'information des acquéreurs et locataires (IAL), qui satisfait intégralement aux obligations "
            "d'information précontractuelle sans formulaire papier additionnel. Hors abords de monuments "
            "historiques et sites patrimoniaux protégés visés à l'article 11, l'installation d'enseignes "
            "et dispositifs d'affichage commercial ne requiert aucune autorisation environnementale."
        ),
    },
    # =========================================================================
    # LIVRE II — INDUSTRIE, ICPE / IED, SEVESO III, CHIMIE ET CONTRÔLES
    # =========================================================================
    {
        "num": 11,
        "code_num": "R. 11",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Nomenclature réduite aux seuls seuils européens IED, Seveso III et déchets",
        "art_leg": "Art. 13, Art. 57",
        "base_ue": "Dir. 2010/75/UE, ann. I ; Dir. 2012/18/UE, ann. I ; Dir. 2008/98/CE, art. 23",
        "texte": (
            "La nomenclature des installations soumises à autorisation environnementale unique est "
            "strictement réduite aux seules rubriques et capacités fixées par l'annexe I de la directive "
            "2010/75/UE (IED), l'annexe I de la directive 2012/18/UE (Seveso III) et l'article 23 de la "
            "directive 2008/98/CE pour le traitement de déchets. L'ancienne nomenclature ICPE nationale et "
            "le régime intermédiaire d'enregistrement franco-français sont abrogés. Tout exploitant "
            "titulaire d'une autorisation antérieure située sous ces seuils européens peut notifier sa "
            "bascule immédiate au régime déclaratif de l'article R. 12 sur le guichet unique ; cette "
            "bascule prend effet de plein droit dans un délai de quinze jours."
        ),
    },
    {
        "num": 12,
        "code_num": "R. 12",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Régime déclaratif électronique et prescriptions générales standardisées",
        "art_leg": "Art. 13, Art. 22",
        "base_ue": "Dir. (UE) 2015/2193 (MCP) ; Dir. 2010/75/UE, chap. V",
        "texte": (
            "Les installations industrielles, artisanales ou agricoles ne relevant pas de l'article R. 11 "
            "font l'objet d'une télédéclaration gratuite sur le guichet de l'article R. 3, délivrant "
            "immédiatement un récépissé valant droit d'exploiter et enregistrement au sens de la "
            "directive (UE) 2015/2193 ou du chapitre V de la directive 2010/75/UE lorsqu'ils sont "
            "applicables. Les prescriptions générales applicables à chaque catégorie sont limitées aux "
            "seules exigences techniques du droit de l'Union et publiées au répertoire de l'article R. 2. "
            "Conformément à l'article 22, aucune déclaration de bilan d'émissions de gaz à effet de serre "
            "(BEGES) ne peut être exigée sous les seuils européens."
        ),
    },
    {
        "num": 13,
        "code_num": "R. 13",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Application directe des conclusions MTD et BREF publiées au JOUE",
        "art_leg": "Art. 15",
        "base_ue": "Dir. 2010/75/UE, art. 14 & 15 (MTD/BREF)",
        "texte": (
            "Les valeurs limites d'émission, paramètres de surveillance et conditions d'exploitation des "
            "installations IED sont directement régis par les conclusions sur les meilleures techniques "
            "disponibles (MTD) et documents de référence BREF adoptés par la Commission européenne et "
            "publiés au Journal officiel de l'Union européenne (JOUE), accessibles depuis le répertoire "
            "de l'article R. 2. Leur recopie ou surtransposition dans des arrêtés ministériels nationaux "
            "est interdite. L'exploitant dispose du délai de quatre ans prévu à l'article 21 de la "
            "directive 2010/75/UE à compter de la publication au JOUE des conclusions MTD principales "
            "pour assurer la mise en conformité de son installation."
        ),
    },
    {
        "num": 14,
        "code_num": "R. 14",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Dérogation technique aux niveaux MTD pour coût disproportionné",
        "art_leg": "Art. 15",
        "base_ue": "Dir. 2010/75/UE, art. 15 § 4",
        "texte": (
            "Lorsqu'un exploitant démontre que le respect des niveaux d'émission associés aux conclusions "
            "MTD entraînerait des coûts disproportionnés par rapport aux bénéfices environnementaux en "
            "raison de la localisation géographique, des conditions environnementales locales ou des "
            "caractéristiques techniques de l'installation, il sollicite sur le guichet unique la "
            "dérogation prévue à l'article 15 paragraphe 4 de la directive 2010/75/UE. La demande "
            "s'appuie sur une évaluation technico-économique proportionnée. Le préfet statue par décision "
            "motivée dans un délai maximal de deux mois, sans pouvoir refuser la dérogation lorsque le "
            "critère de disproportion est objectivement établi et qu'aucune pollution importante n'est "
            "causée."
        ),
    },
    {
        "num": 15,
        "code_num": "R. 15",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Établissements Seveso III : sécurité industrielle et information des riverains",
        "art_leg": "Art. 16",
        "base_ue": "Dir. 2012/18/UE (SEVESO III), art. 8 à 14",
        "texte": (
            "Les exploitants d'établissements relevant de la directive 2012/18/UE transmettent par le "
            "guichet de l'article R. 3 la notification, la politique de prévention des accidents majeurs "
            "et, pour les sites seuil haut, le rapport de sécurité et le plan d'opération interne établis "
            "strictement selon les annexes II à IV de cette directive. Le rapport de sécurité est réexaminé "
            "tous les cinq ans ou en cas de modification substantielle. Le préfet établit le plan "
            "particulier d'intervention et assure l'information périodique des riverains par voie "
            "électronique et affichage communal, sans étude de dangers redondante ni prescription "
            "excédant la directive."
        ),
    },
    {
        "num": 16,
        "code_num": "R. 16",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Remise en état simplifiée des friches industrielles et tiers aménageur",
        "art_leg": "Art. 17",
        "base_ue": "Dir. 2010/75/UE, art. 22 (Rapport de base)",
        "texte": (
            "Lors de la cessation définitive d'une installation IED, l'exploitant notifie la mise à "
            "l'arrêt sur le guichet unique et évalue l'état du sol et des eaux souterraines par rapport "
            "au rapport de base prévu à l'article 22 de la directive 2010/75/UE. La remise en état est "
            "attestée par un bureau d'études certifié confirmant l'absence de risque grave pour la santé "
            "humaine et la compatibilité avec l'usage futur industriel ou commercial convenu. Conformément "
            "à l'article 17, un tiers aménageur peut se substituer à l'exploitant par simple convention "
            "notifiée au préfet, qui dispose de trente jours pour vérifier ses garanties financières "
            "proportionnées ; son silence vaut acceptation."
        ),
    },
    {
        "num": 17,
        "code_num": "R. 17",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Autocontrôle numérisé et inspections environnementales proportionnées",
        "art_leg": "Art. 24, Art. 42",
        "base_ue": "Dir. 2010/75/UE, art. 23",
        "texte": (
            "Les exploitants d'installations autorisées transmettent leurs résultats d'autocontrôle par "
            "flux numérique automatisé unique sur le guichet de l'article R. 3, supprimant toute double "
            "déclaration annuelle. Conformément à l'article 23 de la directive 2010/75/UE, l'inspection "
            "établit un programme de visites périodiques fondé sur une évaluation systématique des risques "
            "environnementaux, dont l'intervalle est compris entre un an pour les sites présentant les "
            "risques les plus élevés et trois ans pour les autres. Chaque inspection donne lieu à un "
            "projet de rapport contradictoire communiqué à l'exploitant sous trente jours et publié "
            "sous deux mois, privilégiant la mise en conformité rapide avant sanction."
        ),
    },
    {
        "num": 18,
        "code_num": "R. 18",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Application directe REACH, EFSA, EU ETS et carrières stratégiques CRMA",
        "art_leg": "Art. 18, Art. 20, Art. 21, Art. 23",
        "base_ue": "Règl. (CE) 1907/2006 ; (CE) 1829/2003 ; Dir. 2003/87/CE ; Règl. (UE) 2024/1252",
        "texte": (
            "Les formalités d'exécution des règlements européens REACH, CLP et Biocides, des autorisations "
            "scientifiques délivrées par l'EFSA pour les biotechnologies et nouvelles techniques génomiques, "
            "ainsi que les déclarations d'émissions du système EU ETS et du MACF s'opèrent directement "
            "via les registres européens sans déclaration nationale parallèle ni restriction unilatérale. "
            "Les projets d'extraction, de transformation ou de recyclage reconnus stratégiques au titre "
            "du règlement (UE) 2024/1252 (CRMA) bénéficient d'un point de contact unique préfectoral "
            "garantissant le respect strict des délais accélérés européens et l'instruction prioritaire "
            "de l'autorisation unique de l'article R. 4."
        ),
    },
    {
        "num": 19,
        "code_num": "R. 19",
        "livre": "Livre II — Industrie, installations IED, Seveso III et contrôles",
        "titre": "Maintien des prescriptions réglementaires de sûreté nucléaire",
        "art_leg": "Art. 19, Art. 59",
        "base_ue": "Dir. 2009/71/Euratom mod. 2014/87/Euratom ; Dir. 2011/70/Euratom",
        "texte": (
            "Par dérogation à l'article R. 39 et conformément à l'article 19 du présent code, demeurent "
            "en vigueur les dispositions réglementaires régissant l'Autorité de sûreté nucléaire et de "
            "radioprotection, les installations nucléaires de base, le transport de substances radioactives, "
            "la radioprotection, le plan national de gestion des matières et déchets radioactifs et la "
            "responsabilité civile nucléaire. Les décisions individuelles de sûreté sont rendues sur des "
            "critères exclusivement scientifiques et techniques conformes aux directives Euratom en "
            "vigueur, sans plafond administratif de capacité de production électrique d'origine nucléaire "
            "ni limitation de durée d'exploitation d'un réacteur jugé sûr."
        ),
    },
    # =========================================================================
    # LIVRE III — EAU, AIR, BRUIT, LITTORAL ET SÉCHERESSE
    # =========================================================================
    {
        "num": 20,
        "code_num": "R. 20",
        "livre": "Livre III — Eau, air, bruit, littoral et gestion des sécheresses",
        "titre": "Plans de gestion de district hydrographique et normes DCE directes",
        "art_leg": "Art. 25, Art. 30",
        "base_ue": "Dir. 2000/60/CE (DCE), art. 4, 9 & 13, ann. VII",
        "texte": (
            "Un plan de gestion de district hydrographique est établi et révisé tous les six ans par "
            "grand bassin, selon le contenu exclusif de l'annexe VII de la directive 2000/60/CE et après "
            "consultation électronique de six mois prévue par son article 14. Les normes de qualité "
            "environnementale des masses d'eau sont celles fixées par le droit de l'Union européenne et "
            "publiées au répertoire de l'article R. 2. Les procédures réglementaires relatives aux "
            "schémas d'aménagement et de gestion des eaux (SAGE) prescriptifs sont abrogées. Les tarifs "
            "des services de l'eau retracent de façon transparente la récupération des coûts conformément "
            "à l'article 30."
        ),
    },
    {
        "num": 21,
        "code_num": "R. 21",
        "livre": "Livre III — Eau, air, bruit, littoral et gestion des sécheresses",
        "titre": "Police de l'eau simplifiée et libre entretien courant des fossés et cours d'eau",
        "art_leg": "Art. 27",
        "base_ue": "Dir. 2000/60/CE ; Simplification IOTA",
        "texte": (
            "Seuls les prélèvements permanents, ouvrages transversaux ou rejets directs susceptibles "
            "d'altérer significativement l'état d'une masse d'eau au sens de la directive 2000/60/CE "
            "relèvent de la télédéclaration de l'article R. 12 ou de l'autorisation unique de l'article "
            "R. 4, selon les seuils techniques uniques publiés au répertoire de l'article R. 2. Sont "
            "dispensés de toute déclaration ou autorisation préalable l'entretien courant des fossés, "
            "le curage d'entretien des drainages agricoles existants, l'enlèvement des embâcles et la "
            "taille sélective des berges réalisés par les propriétaires riverains ou les collectivités "
            "sans modification du profil naturel du cours d'eau."
        ),
    },
    {
        "num": 22,
        "code_num": "R. 22",
        "livre": "Livre III — Eau, air, bruit, littoral et gestion des sécheresses",
        "titre": "Dérogation d'intérêt général majeur pour le stockage d'eau et l'hydroélectricité",
        "art_leg": "Art. 26, Art. 14",
        "base_ue": "Dir. 2000/60/CE, art. 4 § 7",
        "texte": (
            "L'autorisation d'un projet de stockage hivernal d'eau agricole ou potable, d'infrastructure "
            "hydraulique, de navigation ou d'hydroélectricité sollicitant la dérogation prévue à "
            "l'article 26 est instruite dans le cadre unique de l'article R. 4. Le dossier démontre de "
            "façon concise les bénéfices d'intérêt général majeur pour la santé humaine, la sécurité ou "
            "le développement durable, l'absence d'alternative techniquement et économiquement raisonnable "
            "et les mesures pratiques d'atténuation retenues. Le débit biologique minimal est fixé sur "
            "base hydrologique locale vérifiable sans surcontrainte uniforme, et mentionné dans le plan "
            "de gestion de l'article R. 20."
        ),
    },
    {
        "num": 23,
        "code_num": "R. 23",
        "livre": "Livre III — Eau, air, bruit, littoral et gestion des sécheresses",
        "titre": "Assainissement urbain, eaux de baignade et réutilisation libre des eaux traitées",
        "art_leg": "Art. 28, Art. 29",
        "base_ue": "Dir. 91/271/CEE ; Dir. 2006/7/CE ; Règl. (UE) 2020/741 (REUT)",
        "texte": (
            "Les normes de collecte et de traitement des eaux résiduaires urbaines et les protocoles de "
            "contrôle sanitaire des eaux de baignade sont directement ceux des directives 91/271/CEE et "
            "2006/7/CE publiés au répertoire de l'article R. 2, les résultats de baignade étant mis en "
            "ligne en temps réel. La réutilisation des eaux usées traitées pour l'irrigation agricole, "
            "l'industrie, le lavage urbain ou l'arrosage s'exerce librement après simple télédéclaration "
            "sur le guichet de l'article R. 3 attestant le respect des classes de qualité et du plan "
            "de gestion des risques du règlement (UE) 2020/741, sans autorisation préfectorale préalable."
        ),
    },
    {
        "num": 24,
        "code_num": "R. 24",
        "livre": "Livre III — Eau, air, bruit, littoral et gestion des sécheresses",
        "titre": "Qualité de l'air ambiant (Dir. 2024/2881) et plans préfectoraux en cas de dépassement",
        "art_leg": "Art. 31",
        "base_ue": "Dir. 2008/50/CE & Dir. (UE) 2024/2881 (Qualité de l'air)",
        "texte": (
            "Les valeurs limites, valeurs cibles, seuils d'alerte et critères d'implantation des stations "
            "de mesure de la qualité de l'air ambiant sont directement ceux des directives 2008/50/CE et "
            "(UE) 2024/2881. Les données de mesure sont publiées quotidiennement en données ouvertes. "
            "Conformément à l'article 31, les décrets imposant des PCAET ou des zones à faibles émissions "
            "(ZFE) aux collectivités sont abrogés. En cas de dépassement avéré d'une valeur limite "
            "européenne, le préfet arrête dans un délai maximal de neuf mois, après consultation de "
            "l'article R. 8, un plan de qualité de l'air proportionné contenant les mesures nécessaires "
            "pour rendre la période de dépassement la plus courte possible."
        ),
    },
    {
        "num": 25,
        "code_num": "R. 25",
        "livre": "Livre III — Eau, air, bruit, littoral et gestion des sécheresses",
        "titre": "Cartographie du bruit, milieu marin et bande littorale des cent mètres",
        "art_leg": "Art. 32, Art. 33, Art. 34",
        "base_ue": "Dir. 2002/49/CE (Bruit) ; Dir. 2008/56/CE (DCSMM)",
        "texte": (
            "Les cartes stratégiques de bruit et plans d'action sont établis exclusivement pour les "
            "agglomérations et grandes infrastructures atteignant les seuils de la directive 2002/49/CE, "
            "publiés sur le portail national de l'article R. 10. Les programmes de surveillance et de "
            "mesures du milieu marin respectent strictement le champ de la directive 2008/56/CE sans "
            "restreindre les activités de pêche ou d'énergie marine autorisées par l'Union. La limite "
            "technique de la bande littorale des cent mètres hors zones urbanisées visée à l'article 33 "
            "est publiée en données géographiques ouvertes, la densification des bourgs et hameaux "
            "existants relevant librement des communes."
        ),
    },
    {
        "num": 26,
        "code_num": "R. 26",
        "livre": "Livre III — Eau, air, bruit, littoral et gestion des sécheresses",
        "titre": "Seuils hydrologiques ouverts et gestion proportionnée des sécheresses",
        "art_leg": "Art. 35",
        "base_ue": "Transparence hydrologique et sécurité juridique",
        "texte": (
            "Les arrêtés temporaires de restriction des prélèvements d'eau en période de sécheresse "
            "s'appuient exclusivement sur quatre niveaux progressifs — vigilance, alerte, alerte "
            "renforcée et crise — déclenchés par des seuils hydrologiques et piézométriques objectifs "
            "publiés en temps réel sur un portail national unique. Toute restriction est territorialisée "
            "à l'échelle du sous-bassin concerné, limitée dans le temps et levée automatiquement dès le "
            "retour durable au-dessus du seuil pendant quinze jours. Les mesures préservent en priorité "
            "l'alimentation en eau potable, la sûreté industrielle, l'abreuvement des animaux et les "
            "cultures stratégiques."
        ),
    },
    # =========================================================================
    # LIVRE IV — BIODIVERSITÉ, NATURA 2000, ESPÈCES PROTÉGÉES ET DÉCHETS
    # =========================================================================
    {
        "num": 27,
        "code_num": "R. 27",
        "livre": "Livre IV — Biodiversité, Natura 2000, chasse, pêche et déchets",
        "titre": "Gestion contractuelle Natura 2000 et évaluation d'incidences fusionnée",
        "art_leg": "Art. 36",
        "base_ue": "Dir. 92/43/CEE, art. 6 § 1-3 ; Dir. 2009/147/CE",
        "texte": (
            "La gestion des sites Natura 2000 désignés en application des directives 92/43/CEE et "
            "2009/147/CE repose prioritairement sur un contrat type pluriannuel librement conclu entre "
            "l'État et les propriétaires ou exploitants agricoles et forestiers, prévoyant une "
            "rémunération transparente des engagements de gestion. L'évaluation appropriée des incidences "
            "exigée par l'article 6 paragraphe 3 de la directive 92/43/CEE est limitée aux seuls projets "
            "et plans susceptibles d'affecter de manière significative un site Natura 2000 ; elle est "
            "intégrée au rapport de l'article R. 7 afin d'éviter toute procédure ou étude redondante."
        ),
    },
    {
        "num": 28,
        "code_num": "R. 28",
        "livre": "Livre IV — Biodiversité, Natura 2000, chasse, pêche et déchets",
        "titre": "Dérogation espèces protégées et Natura 2000 avec instruction prioritaire RIIPM",
        "art_leg": "Art. 37, Art. 38, Art. 14",
        "base_ue": "Dir. 92/43/CEE, art. 6 § 4 & art. 16 ; Règl. (UE) 2022/2577",
        "texte": (
            "Les demandes de dérogation relatives aux espèces protégées ou aux sites Natura 2000 sont "
            "instruites dans le cadre de l'autorisation environnementale unique de l'article R. 4. "
            "Les projets d'industrie stratégique, d'énergie décarbonée, de logement en zone tendue et "
            "d'infrastructures essentielles bénéficient d'une instruction prioritaire et de la présomption "
            "simple de raison impérative d'intérêt public majeur (RIIPM) prévue à l'article 37, soumise "
            "à l'examen concret au cas par cas des alternatives raisonnables, des mesures compensatoires "
            "proportionnées et du maintien dans un état de conservation favorable. Tout avis scientifique "
            "consultatif non émis sous trente jours est réputé favorable."
        ),
    },
    {
        "num": 29,
        "code_num": "R. 29",
        "livre": "Livre IV — Biodiversité, Natura 2000, chasse, pêche et déchets",
        "titre": "Liste européenne des espèces protégées et régulation des grands prédateurs",
        "art_leg": "Art. 38, Art. 39",
        "base_ue": "Dir. 92/43/CEE, ann. IV & art. 14-16 ; Dir. 2009/147/CE, art. 1er",
        "texte": (
            "La liste des espèces protégées sur le territoire national est exclusivement constituée des "
            "espèces figurant à l'annexe IV de la directive 92/43/CEE et des oiseaux visés à l'article "
            "1er de la directive 2009/147/CE, publiée au répertoire de l'article R. 2. Les arrêtés "
            "nationaux d'extension au-delà de ce socle européen sont abrogés. Un arrêté annuel fixe, "
            "sur base scientifique et dans le respect de l'état de conservation favorable, le plafond "
            "national de prélèvement du loup exercé sur simple déclaration numérique en défense des "
            "troupeaux. Les prélèvements dérogatoires de l'ours en cas de dommages importants sont "
            "autorisés par décision motivée du préfet sous sept jours."
        ),
    },
    {
        "num": 30,
        "code_num": "R. 30",
        "livre": "Livre IV — Biodiversité, Natura 2000, chasse, pêche et déchets",
        "titre": "Calendriers scientifiques de chasse et de pêche et protection de la propriété",
        "art_leg": "Art. 40, Art. 41",
        "base_ue": "Dir. 2009/147/CE (Oiseaux) ; Art. 17 DDHC",
        "texte": (
            "Les dates d'ouverture et de fermeture de la chasse et de la pêche de loisir sont arrêtées "
            "pour une durée pluriannuelle de cinq ans sur la base exclusive des données scientifiques "
            "européennes relatives aux périodes de reproduction et de migration au sens de la directive "
            "2009/147/CE, mettant fin aux révisions contentieuses annuelles. Conformément à l'article 40, "
            "toute création ou extension de réserve naturelle ou de parc national restreignant l'usage "
            "d'une propriété privée est subordonnée soit à l'accord écrit du propriétaire, soit au "
            "versement préalable d'une indemnité fixée amiablement ou par le juge de l'expropriation."
        ),
    },
    {
        "num": 31,
        "code_num": "R. 31",
        "livre": "Livre IV — Biodiversité, Natura 2000, chasse, pêche et déchets",
        "titre": "Gestion des déchets, registre unique et sortie automatique du statut de déchet",
        "art_leg": "Art. 43, Art. 44",
        "base_ue": "Dir. 2008/98/CE, art. 4, 5, 6 & 35",
        "texte": (
            "Les producteurs et opérateurs de déchets dangereux tiennent un registre chronologique "
            "dématérialisé unique sur le guichet de l'article R. 3, limité aux informations exigées par "
            "l'article 35 de la directive 2008/98/CE. Conformément à l'article 44, la qualification de "
            "sous-produit ou la sortie de plein droit du statut de déchet après valorisation ne requiert "
            "aucune autorisation administrative préalable : l'opérateur établit et conserve pendant cinq "
            "ans une attestation numérique standardisée d'une page justifiant le respect des critères "
            "cumulatifs des articles 5 ou 6 de la directive 2008/98/CE, tenue à disposition lors des "
            "inspections de l'article R. 17."
        ),
    },
    {
        "num": 32,
        "code_num": "R. 32",
        "livre": "Livre IV — Biodiversité, Natura 2000, chasse, pêche et déchets",
        "titre": "Filières REP au strict socle UE, fin du Triman et clôture des filières AGEC",
        "art_leg": "Art. 45, Art. 47, Art. 57",
        "base_ue": "Dir. 2008/98/CE, art. 8 bis ; Dir. (UE) 2019/904 ; Règl. (UE) 2025/40",
        "texte": (
            "Les cahiers des charges réglementaires de responsabilité élargie du producteur (REP) sont "
            "strictement limités aux cinq périmètres exigés par le droit de l'Union européenne visés à "
            "l'article 45 (emballages, équipements électriques et électroniques, piles et batteries, "
            "véhicules hors d'usage et plastiques à usage unique). Les décrets relatifs à la signalétique "
            "Triman, à l'info-tri nationale et aux interdictions unilatérales d'emballages hors règlement "
            "(UE) 2025/40 sont abrogés. Les éco-organismes agréés au titre des filières nationales "
            "abrogées disposent d'un délai de douze mois pour clôturer leurs contrats et restituer les "
            "provisions excédentaires aux metteurs sur le marché."
        ),
    },
    {
        "num": 33,
        "code_num": "R. 33",
        "livre": "Livre IV — Biodiversité, Natura 2000, chasse, pêche et déchets",
        "titre": "Transferts de déchets, biodéchets incitatifs et bien-être animal UE",
        "art_leg": "Art. 46, Art. 48, Art. 49",
        "base_ue": "Règl. (UE) 2024/1157 ; Dir. 2008/98/CE, art. 22 ; Dir. 98/58/CE",
        "texte": (
            "Les notifications et documents de mouvement relatifs aux transferts transfrontaliers de "
            "déchets sont déposés exclusivement via le système numérique européen prévu par le règlement "
            "(UE) 2024/1157, sans formalité nationale additionnelle. Les collectivités territoriales "
            "définissent librement les solutions de tri à la source ou de compostage volontaire des "
            "biodéchets offertes aux habitants en application de l'article 48, toute amende administrative "
            "contre les particuliers étant exclue. Les normes techniques de protection des animaux dans "
            "les élevages et durant le transport renvoient directement aux annexes de la directive "
            "98/58/CE et des règlements européens en vigueur."
        ),
    },
    {
        "num": 34,
        "code_num": "R. 34",
        "livre": "Livre IV — Biodiversité, Natura 2000, chasse, pêche et déchets",
        "titre": "Libre administration locale et médiation environnementale amiable",
        "art_leg": "Art. 54, Art. 55",
        "base_ue": "Art. 72 Constitution ; Art. 16 DDHC",
        "texte": (
            "Les collectivités territoriales exercent librement leurs compétences en matière de collecte "
            "des déchets ménagers, de gestion des espaces verts et d'amélioration du cadre de vie sans "
            "planification environnementale nationale contraignante ni rapportage climatique annuel. "
            "En cas de différend portant sur une décision individuelle prise en application du présent "
            "code, l'exploitant, le riverain ou l'association remplissant les conditions de l'article 10 "
            "peut saisir un médiateur inscrit sur la liste des cours administratives d'appel. La demande "
            "de médiation interrompt le délai de recours de l'article R. 9 pour une durée maximale "
            "de deux mois."
        ),
    },
    # =========================================================================
    # LIVRE V — RESPONSABILITÉ, POLICE, SANCTIONS, ABROGATION ET TRANSITION
    # =========================================================================
    {
        "num": 35,
        "code_num": "R. 35",
        "livre": "Livre V — Responsabilité, police, sanctions, abrogation et entrée en vigueur",
        "titre": "Procédure de responsabilité environnementale et preuve des exonérations",
        "art_leg": "Art. 50, Art. 51",
        "base_ue": "Dir. 2004/35/CE, art. 5, 6 & 8 § 4",
        "texte": (
            "En cas de dommage environnemental grave ou de menace imminente au sens de l'article 50, "
            "l'exploitant informe le préfet sans délai via le guichet unique et soumet un programme "
            "proportionné de mesures de prévention ou de réparation primaire conforme à l'annexe II de "
            "la directive 2004/35/CE, approuvé dans un délai de trente jours. Pour bénéficier des "
            "exonérations de coûts prévues à l'article 51, l'exploitant produit son autorisation ou "
            "récépissé valide et les données scientifiques contemporaines des faits ; le préfet statue "
            "sur cette exonération par décision motivée susceptible de recours de pleine juridiction."
        ),
    },
    {
        "num": 36,
        "code_num": "R. 36",
        "livre": "Livre V — Responsabilité, police, sanctions, abrogation et entrée en vigueur",
        "titre": "Police judiciaire environnementale exercée sous le procureur de la République",
        "art_leg": "Art. 42, Art. 52, Art. 61",
        "base_ue": "Dir. (UE) 2024/1203 ; Recentrage régalien",
        "texte": (
            "Les infractions pénales graves visées à l'article 52, correspondant aux incriminations de "
            "la directive (UE) 2024/1203, sont recherchées et constatées par les officiers et agents "
            "de police judiciaire de la gendarmerie nationale et de la police nationale sous la direction "
            "exclusive du procureur de la République. Les contrôles dans les exploitations agricoles et "
            "entreprises s'effectuent dans le strict respect de l'inviolabilité du domicile, des heures "
            "légales et du contradictoire, sans port d'arme ostentatoire hors réquisition judiciaire. "
            "Les inspecteurs spécialisés visés à l'article 42 transmettent leurs constats techniques "
            "au parquet lorsqu'ils relèvent une infraction intentionnelle grave."
        ),
    },
    {
        "num": 37,
        "code_num": "R. 37",
        "livre": "Livre V — Responsabilité, police, sanctions, abrogation et entrée en vigueur",
        "titre": "Police administrative, sanctions proportionnées et transactions simplifiées",
        "art_leg": "Art. 52, Art. 55, Art. 61, Art. 62",
        "base_ue": "Art. 8 & 16 DDHC ; Proportionnalité des sanctions",
        "texte": (
            "Hors urgence caractérisée pour la santé ou la sécurité, toute mise en demeure ou sanction "
            "administrative prise en application des articles 61 et 62 est précédée d'une procédure "
            "contradictoire laissant à l'intéressé un délai minimal de quinze jours pour présenter ses "
            "observations. L'amende administrative, plafonnée à quinze mille euros par manquement avéré "
            "non régularisé, et l'astreinte journalière, plafonnée à cinq cents euros, tiennent compte "
            "de la gravité réelle, de la bonne foi et de la capacité contributive. Pour les manquements "
            "sans préjudice grave, le préfet ou le procureur peut proposer une transaction simplifiée "
            "éteignant l'action moyennant mise en conformité rapide."
        ),
    },
    {
        "num": 38,
        "code_num": "R. 38",
        "livre": "Livre V — Responsabilité, police, sanctions, abrogation et entrée en vigueur",
        "titre": "Liquidation des organismes dissous, intégration budgétaire et table de concordance",
        "art_leg": "Art. 30, Art. 53, Art. 58, Art. 63",
        "base_ue": "Transition budgétaire et sécurité juridique",
        "texte": (
            "Un arrêté conjoint des ministres chargés du budget et de l'environnement fixe dans les trois "
            "mois le calendrier de transfert, sur une durée maximale de douze mois, des personnels, "
            "crédits et missions régaliennes ou scientifiques de la CNDP, de l'OFB et de l'ADEME vers "
            "les ministères, la gendarmerie et les instituts publics de recherche, garantissant "
            "intégralement le statut et les droits acquis des agents. Les budgets des agences de l'eau "
            "sont intégrés au budget général de l'État dès la prochaine loi de finances. La table de "
            "concordance inter-codes prévue à l'article 63 est publiée au répertoire de l'article R. 2 "
            "sous douze mois."
        ),
    },
    {
        "num": 39,
        "code_num": "R. 39",
        "livre": "Livre V — Responsabilité, police, sanctions, abrogation et entrée en vigueur",
        "titre": "Abrogation des 5 011 articles réglementaires antérieurs et extinction des arrêtés non consolidés",
        "art_leg": "Art. 59, Art. 63",
        "base_ue": "Abrogation des 5 011 articles R/D/A LEGI (-99,20 %)",
        "texte": (
            "À la date d'entrée en vigueur du présent code, sont intégralement abrogés les 5 011 articles "
            "des parties réglementaires (R, D et A) du Code de l'environnement antérieur, sous réserve "
            "des seules dispositions relatives à la sûreté nucléaire maintenues par les articles 19 et "
            "R. 19. Les mesures réglementaires antérieures strictement nécessaires à la mise en œuvre "
            "d'une obligation européenne non encore consolidée demeurent applicables à titre transitoire "
            "pour une durée maximale de douze mois. À l'expiration de ce délai, tout arrêté ministériel, "
            "arrêté préfectoral type ou circulaire technique non consolidé dans le répertoire numérique "
            "unique de l'article R. 2 est caduc et abrogé de plein droit."
        ),
    },
    {
        "num": 40,
        "code_num": "R. 40",
        "livre": "Livre V — Responsabilité, police, sanctions, abrogation et entrée en vigueur",
        "titre": "Entrée en vigueur, continuité des titres et audit quinquennal anti-inflation",
        "art_leg": "Art. 57, Art. 59, Art. 60",
        "base_ue": "Anti-bureaucratie ; Sécurité juridique",
        "texte": (
            "La présente partie réglementaire entre en vigueur simultanément avec la partie législative "
            "du présent code, le premier jour du septième mois suivant sa promulgation. Les autorisations, "
            "récépissés, contrats Natura 2000 et agréments européens valablement délivrés antérieurement "
            "demeurent en vigueur sans nouvelle formalité, les exploitants sous seuils pouvant exercer "
            "immédiatement leur droit de bascule au régime déclaratif prévu à l'article R. 11. Tous les "
            "cinq ans, un audit indépendant public vérifie le respect du plafond de quarante articles "
            "réglementaires, la conformité au droit de l'Union et l'effectivité du verrou "
            "anti-rebureaucratisation institué par l'article R. 1."
        ),
    },
]
