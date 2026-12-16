"""
Prototype de Partie réglementaire minimale du Code de l'urbanisme et de la construction (R. 1 à R. 40).
Remplace les 4 064 articles réglementaires (R, D et A) du Code de l'urbanisme et du Code de la
construction et de l'habitation LEGI (-99,02 %), en application stricte de la partie législative
minimale (Art. 1 à Art. 62) et du plancher du droit de l'Union européenne.
"""
from __future__ import annotations

ARTICLES_R: list[dict] = [
    # =========================================================================
    # LIVRE I — DISPOSITIONS GÉNÉRALES ET VERROU ANTI-REBUREAUCRATISATION
    # =========================================================================
    {
        "num": 1,
        "code_num": "R. 1",
        "livre": "Livre I — Dispositions générales et verrou anti-rebureaucratisation",
        "titre": "Verrou anti-rebureaucratisation, règle « 1 pour 0 » et caducité à douze mois",
        "art_leg": "Art. 52, Art. 53, Art. 60",
        "base_ue": "Anti-surtransposition (EPBD 2024/1275, RPC 305/2011 & 2024/3110)",
        "texte": (
            "En application des articles 52 et 53, aucun décret, arrêté ministériel ou municipal, "
            "plan local d'urbanisme ou règlement local ne peut instituer une autorisation préalable, "
            "une commission d'architecture, un formulaire CERFA supplémentaire, ni une norme "
            "thermique, environnementale ou de matériaux excédant la partie législative du présent "
            "code ou les exigences strictes des directives et règlements de l'Union européenne, "
            "notamment la directive (UE) 2024/1275 (EPBD) et les règlements (UE) n° 305/2011 et "
            "(UE) 2024/3110. Toute disposition réglementaire nouvelle respecte la règle « 1 pour 0 » "
            "imposant l'abrogation préalable d'au moins une norme équivalente. Tout arrêté technique "
            "non consolidé dans le répertoire de l'article R. 2 devient caduc de plein droit à "
            "l'expiration d'un délai de douze mois."
        ),
    },
    {
        "num": 2,
        "code_num": "R. 2",
        "livre": "Livre I — Dispositions générales et verrou anti-rebureaucratisation",
        "titre": "Répertoire numérique unique et inopposabilité des chartes et circulaires",
        "art_leg": "Art. 2, Art. 52, Art. 53",
        "base_ue": "Sécurité juridique et interopérabilité (Dir. 2007/2/CE)",
        "texte": (
            "L'État publie et tient à jour en accès libre, gratuit et interopérable un répertoire "
            "numérique unique consolidant l'intégralité des dispositions réglementaires applicables "
            "à l'urbanisme et à la construction. Toute circulaire, instruction ministérielle, "
            "doctrine administrative, guide méthodologique, charte promoteur municipale ou tout "
            "formulaire CERFA qui n'y est pas expressément consolidé est réputé inexistant et "
            "inopposable aux pétitionnaires, constructeurs, propriétaires et bailleurs. Les "
            "renvois aux normes techniques harmonisées européennes publiées au Journal officiel de "
            "l'Union européenne valent publication suffisante sans réécriture nationale. Aucune "
            "collectivité ne peut subordonner l'instruction d'une demande à l'adhésion à une charte "
            "locale non prévue par le présent code."
        ),
    },
    {
        "num": 3,
        "code_num": "R. 3",
        "livre": "Livre I — Dispositions générales et verrou anti-rebureaucratisation",
        "titre": "Transparence publique en données ouvertes sur les délais et les logements",
        "art_leg": "Art. 16, Art. 58",
        "base_ue": "Open data et redevabilité publique",
        "texte": (
            "En application de l'article 58, le guichet numérique unique prévu à l'article R. 11 "
            "publie automatiquement, au plus tard le 31 janvier de chaque année et dans un format "
            "ouvert réutilisable, les indicateurs de chaque commune ou établissement public "
            "compétent : nombre de demandes d'autorisation déposées, délai médian et délai maximal "
            "d'instruction, taux de demandes de pièces complémentaires, taux d'autorisations "
            "tacites intervenues en application de l'article 16 et de l'article R. 13, ainsi que "
            "nombre de logements autorisés, mis en chantier et achevés. Cette publication "
            "automatisée dispense les communes de toute déclaration statistique manuelle "
            "supplémentaire auprès des services de l'État."
        ),
    },
    # =========================================================================
    # LIVRE II — PLANIFICATION SIMPLIFIÉE ET FONCIER
    # =========================================================================
    {
        "num": 4,
        "code_num": "R. 4",
        "livre": "Livre II — Planification simplifiée et foncier",
        "titre": "Plan parcellaire numérique unique limité à trois zones (INSPIRE)",
        "art_leg": "Art. 1, Art. 2, Art. 3, Art. 4",
        "base_ue": "Dir. 2007/2/CE INSPIRE (art. 5, 7, 11)",
        "texte": (
            "Le plan parcellaire numérique unique prévu à l'article 2 est publié en format "
            "géographique ouvert conforme à la directive 2007/2/CE (INSPIRE) et classe chaque "
            "parcelle dans l'une des trois zones exclusives suivantes : zone urbaine constructible, "
            "zone agricole ou naturelle, ou zone de risques. Il comporte uniquement les règles "
            "objectives de gabarit, d'implantation par rapport aux voies et limites séparatives, "
            "de prévention des risques et de protection environnementale requise par le droit de "
            "l'Union européenne. Conformément aux articles 2, 3 et 4, aucun schéma régional ou "
            "supracommunal, aucun plafond d'artificialisation ZAN ni aucun quota de logements "
            "sociaux SRU ne peut être opposé au plan parcellaire ou aux autorisations individuelles."
        ),
    },
    {
        "num": 5,
        "code_num": "R. 5",
        "livre": "Livre II — Planification simplifiée et foncier",
        "titre": "Interdiction des règles esthétiques arbitraires et des ratios de stationnement",
        "art_leg": "Art. 9, Art. 12, Art. 53",
        "base_ue": "Liberté architecturale et suppression des surcoûts locaux",
        "texte": (
            "Hors du périmètre d'un monument historique classé défini à l'article 12 et à "
            "l'article R. 15, le plan parcellaire ne peut imposer aucune prescription esthétique "
            "arbitraire relative à la couleur des enduits, à la pente ou au matériau des toitures, "
            "à la forme des ouvertures, aux matériaux de façade ou à l'aspect architectural des "
            "constructions. En application de l'article 9, toute obligation minimale de création "
            "de places de stationnement automobile ou deux-roues par logement ou par mètre carré "
            "de surface de plancher est supprimée dans l'ensemble des documents d'urbanisme. Les "
            "constructeurs déterminent librement le nombre de places de stationnement en fonction "
            "de la demande du marché et de la configuration du terrain."
        ),
    },
    {
        "num": 6,
        "code_num": "R. 6",
        "livre": "Livre II — Planification simplifiée et foncier",
        "titre": "Densification, surélévation de plein droit et règles littoral et montagne",
        "art_leg": "Art. 9, Art. 13",
        "base_ue": "Art. 72 Constitution (critères objectifs de réseaux)",
        "texte": (
            "En zone urbaine constructible, la surélévation d'un bâtiment existant dans la limite "
            "d'un niveau supplémentaire ou de la hauteur des constructions mitoyennes et la division "
            "d'un bâtiment en plusieurs logements s'exercent de plein droit dans les conditions de "
            "l'article 9, sous réserve des servitudes privées, du règlement de copropriété et des "
            "zones de risques. Dans les communes littorales et de montagne mentionnées à l'article "
            "13, la bande littorale inconstructible de cent mètres est délimitée par cartographie "
            "numérique opposable sur le plan parcellaire ; au sein des bourgs, villages et hameaux "
            "existants identifiés, le comblement des dents creuses et la réhabilitation du bâti "
            "s'effectuent de plein droit sans exigence de continuité supplémentaire."
        ),
    },
    {
        "num": 7,
        "code_num": "R. 7",
        "livre": "Livre II — Planification simplifiée et foncier",
        "titre": "Évaluation environnementale des plans (SEA) et sites Natura 2000",
        "art_leg": "Art. 5, Art. 6",
        "base_ue": "Dir. 2001/42/CE (SEA), Dir. 92/43/CEE & Dir. 2009/147/CE",
        "texte": (
            "L'évaluation environnementale prévue à l'article 5 s'applique exclusivement à "
            "l'élaboration et aux révisions substantielles du plan parcellaire répondant aux "
            "critères de la directive 2001/42/CE. Les modifications mineures ou de densification "
            "en zone déjà urbanisée font l'objet d'un examen simplifié au cas par cas dont "
            "l'absence de réponse sous trente jours vaut dispense. Pour les plans ou projets "
            "susceptibles d'affecter significativement un site Natura 2000 mentionné à l'article 6, "
            "l'évaluation appropriée est strictement limitée aux objectifs de conservation du site "
            "au titre des directives 92/43/CEE et 2009/147/CE ; la dérogation pour raisons "
            "impératives d'intérêt public majeur est instruite en priorité avec compensation "
            "proportionnée."
        ),
    },
    {
        "num": 8,
        "code_num": "R. 8",
        "livre": "Livre II — Planification simplifiée et foncier",
        "titre": "Prévention des risques majeurs (Seveso III) et cartes de bruit",
        "art_leg": "Art. 7, Art. 8",
        "base_ue": "Dir. 2012/18/UE (Seveso III, art. 13) & Dir. 2002/49/CE (Bruit)",
        "texte": (
            "Les zones de risques reportées au plan parcellaire en application de l'article 7 "
            "reposent exclusivement sur les distances de sécurité issues des études de dangers "
            "des établissements relevant de la directive 2012/18/UE et sur la cartographie "
            "scientifique objective des risques naturels graves et avérés. Toute restriction "
            "d'inconstructibilité est révisée tous les cinq ans au vu des ouvrages de protection "
            "réalisés. Conformément à l'article 8 et à la directive 2002/49/CE, les cartes de "
            "bruit stratégiques sont publiées sur le plan parcellaire numérique ; elles entraînent "
            "une exigence proportionnée d'isolement acoustique de façade pour les bâtiments neufs "
            "sans interdiction générale de construire en zone urbaine."
        ),
    },
    {
        "num": 9,
        "code_num": "R. 9",
        "livre": "Livre II — Planification simplifiée et foncier",
        "titre": "Fiscalité unique de l'aménagement plafonnée à cinq pour cent",
        "art_leg": "Art. 14",
        "base_ue": "Prévisibilité fiscale et suppression des taxes empilées",
        "texte": (
            "La taxe d'aménagement unique prévue à l'article 14 est liquidée automatiquement par "
            "le guichet numérique unique dès le dépôt de la demande d'autorisation, sur la base "
            "d'une valeur forfaitaire nationale unique par mètre carré de surface de plancher "
            "actualisée chaque année selon l'indice du coût de la construction. Le taux global "
            "cumulé, toutes collectivités confondues, ne peut excéder cinq pour cent. Aucune "
            "majoration sectorielle, taxe pour création de bureaux, redevance d'archéologie "
            "préventive additionnelle ou participation contractuelle d'urbanisme ne peut être "
            "exigée. Le paiement intervient par fraction unique douze mois après la délivrance de "
            "l'autorisation ou à l'achèvement si celui-ci est antérieur."
        ),
    },
    {
        "num": 10,
        "code_num": "R. 10",
        "livre": "Livre II — Planification simplifiée et foncier",
        "titre": "Suppression des déclarations d'intention d'aliéner et expropriation encadrée",
        "art_leg": "Art. 11",
        "base_ue": "Art. 17 DDHC (juste et préalable indemnité)",
        "texte": (
            "Conformément à l'article 11, toute vente ou cession d'un bien immobilier intervient "
            "librement sans dépôt préalable d'une déclaration d'intention d'aliéner auprès de la "
            "commune ou d'un établissement public. Les notaires et officiers publics ne peuvent "
            "subordonner la signature d'un acte de vente à la purge d'un droit de préemption "
            "urbain, commercial ou de zone d'aménagement différé. Lorsqu'une personne publique "
            "recourt à l'expropriation pour nécessité publique légalement constatée, l'indemnité "
            "juste et préalable est évaluée à la valeur vénale libre de marché au jour de la "
            "décision, sur la base des transactions comparables publiées en données ouvertes, "
            "majorée des frais de remploi."
        ),
    },
    # =========================================================================
    # LIVRE III — PERMIS DE CONSTRUIRE UNIQUE NUMÉRIQUE ET DÉLAIS PLAFONNÉS
    # =========================================================================
    {
        "num": 11,
        "code_num": "R. 11",
        "livre": "Livre III — Permis de construire unique numérique et délais plafonnés",
        "titre": "Guichet numérique unique, dossier réduit à quatre pièces et seuil architecte",
        "art_leg": "Art. 15, Art. 26",
        "base_ue": "Principe « dites-le-nous une fois » et simplification",
        "texte": (
            "En application de l'article 15, toute demande de permis de construire unique est "
            "déposée par voie dématérialisée sur un guichet numérique unique national interconnecté "
            "avec le plan parcellaire de l'article R. 4. Le dossier est strictement limité à "
            "quatre pièces essentielles : un plan de situation généré automatiquement à partir du "
            "cadastre, un plan de masse coté, les plans des façades et toitures, et une "
            "attestation numérique de conformité aux règles de gabarit et d'implantation du plan "
            "parcellaire. Conformément à l'article 26, la signature d'un architecte est facultative "
            "pour les personnes physiques jusqu'à deux cent cinquante mètres carrés de surface de "
            "plancher ainsi que pour les constructions modulaires certifiées."
        ),
    },
    {
        "num": 12,
        "code_num": "R. 12",
        "livre": "Livre III — Permis de construire unique numérique et délais plafonnés",
        "titre": "Complétude du dossier sous quinze jours et demande unique motivée",
        "art_leg": "Art. 15, Art. 16",
        "base_ue": "Sécurité des délais d'instruction",
        "texte": (
            "Dès l'enregistrement du dossier sur le guichet numérique unique de l'article R. 11, "
            "un récépissé horodaté mentionnant la date limite d'instruction et la date d'accord "
            "tacite est délivré instantanément au demandeur. L'autorité compétente dispose d'un "
            "délai impératif de quinze jours calendaires pour vérifier la complétude du dossier "
            "au regard des quatre pièces de l'article R. 11. Elle ne peut adresser qu'une seule "
            "demande motivée de pièces manquantes durant ce délai. À défaut de notification dans "
            "les quinze jours, le dossier est définitivement réputé complet ; aucune pièce "
            "complémentaire ne peut plus être réclamée ni interrompre le délai d'instruction "
            "fixé à l'article R. 13."
        ),
    },
    {
        "num": 13,
        "code_num": "R. 13",
        "livre": "Livre III — Permis de construire unique numérique et délais plafonnés",
        "titre": "Délais plafonnés, silence vaut accord impératif et attestation automatique",
        "art_leg": "Art. 10, Art. 16",
        "base_ue": "Silence vaut accord et prévisibilité",
        "texte": (
            "Conformément à l'article 16, le délai d'instruction est de trente jours calendaires "
            "pour une maison individuelle, une extension ou une transformation de locaux en "
            "logements, et de soixante jours calendaires pour un immeuble collectif ou un bâtiment "
            "d'activité. Même en cas de consultation obligatoire d'un service de sécurité ou "
            "patrimonial, ce délai demeure impérativement plafonné à deux mois pour une maison ou "
            "un logement individuel et à trois mois pour un immeuble collectif ou un établissement "
            "recevant du public. Hors projets soumis aux articles 6 ou 18, le silence à l'échéance "
            "vaut accord impératif : le guichet numérique délivre automatiquement, le lendemain "
            "à zéro heure, une attestation d'accord tacite immédiatement exécutoire."
        ),
    },
    {
        "num": 14,
        "code_num": "R. 14",
        "livre": "Livre III — Permis de construire unique numérique et délais plafonnés",
        "titre": "Dispense totale jusqu'à 40 m² et libre transformation de bureaux en logements",
        "art_leg": "Art. 10, Art. 17",
        "base_ue": "Fin des déclarations préalables bureaucratiques",
        "texte": (
            "En application de l'article 17, sont dispensés de toute autorisation d'urbanisme et "
            "de toute déclaration préalable : les aménagements intérieurs sans atteinte à la "
            "structure portante, les ravalements courants, l'installation de panneaux solaires en "
            "toiture, de pompes à chaleur ou de bornes de recharge, ainsi que les extensions ou "
            "annexes jusqu'à quarante mètres carrés de surface de plancher conformes au plan "
            "parcellaire, dans la limite de ce plafond cumulé sur dix ans et hors zones des "
            "articles 6, 7 et 12. Conformément à l'article 10, la transformation de bureaux ou "
            "locaux vacants en logements s'opère de plein droit sur simple déclaration numérique "
            "instruite sous trente jours, sans changement d'usage ni stationnement."
        ),
    },
    {
        "num": 15,
        "code_num": "R. 15",
        "livre": "Livre III — Permis de construire unique numérique et délais plafonnés",
        "titre": "Encadrement des avis patrimoniaux (ABF) à cent mètres et quinze jours",
        "art_leg": "Art. 12, Art. 15",
        "base_ue": "Proportionnalité de la protection patrimoniale",
        "texte": (
            "L'avis conforme de l'architecte des Bâtiments de France mentionné à l'article 12 est "
            "strictement limité aux travaux portant sur un monument historique classé ou situés "
            "dans son champ de visibilité immédiat dans un rayon maximal de cent mètres tracé sur "
            "le plan parcellaire numérique de l'article R. 4. La saisine est transmise "
            "automatiquement par le guichet unique dès le dépôt. L'architecte dispose d'un délai "
            "de quinze jours calendaires pour émettre un avis motivé, fondé sur des critères "
            "objectifs de préservation du monument ; son silence vaut avis favorable. Au-delà du "
            "rayon de cent mètres, son avis est purement consultatif et ne peut fonder un refus."
        ),
    },
    {
        "num": 16,
        "code_num": "R. 16",
        "livre": "Livre III — Permis de construire unique numérique et délais plafonnés",
        "titre": "Évaluation des incidences (EIA), participation électronique et permis ENR",
        "art_leg": "Art. 18, Art. 19, Art. 20",
        "base_ue": "Dir. 2011/92/UE (EIA), Aarhus & Dir. (UE) 2023/2413 (RED III)",
        "texte": (
            "Les seuils d'évaluation des incidences sur l'environnement mentionnés à l'article 18 "
            "reproduisent exclusivement les annexes I et II de la directive 2011/92/UE modifiée "
            "sans abaissement national ; l'examen au cas par cas est tranché dans un délai maximal "
            "de trente-cinq jours. Conformément à l'article 19, la participation du public "
            "s'effectue par voie électronique pendant quinze à trente jours, et trente jours au "
            "moins pour les projets soumis à l'article 18, avec poste d'accès gratuit en mairie, "
            "sans enquête publique papier. En application de l'article 20 et de la directive (UE) "
            "2023/2413, les permis solaires sur structures artificielles sont délivrés sous un à "
            "trois mois, avec silence vaut accord en dessous de cent kilowatts."
        ),
    },
    {
        "num": 17,
        "code_num": "R. 17",
        "livre": "Livre III — Permis de construire unique numérique et délais plafonnés",
        "titre": "Déclaration numérique d'achèvement et conformité acquise sous trente jours",
        "art_leg": "Art. 25, Art. 62",
        "base_ue": "Sécurisation rapide post-travaux",
        "texte": (
            "À l'achèvement des travaux autorisés, le bénéficiaire ou son maître d'œuvre dépose "
            "sur le guichet numérique unique de l'article R. 11 une attestation simplifiée "
            "d'achèvement et de conformité accompagnée d'une photographie horodatée des façades. "
            "Conformément à l'article 25, la conformité des travaux est définitivement acquise à "
            "défaut de contestation motivée et notifiée par l'administration dans un délai de "
            "trente jours calendaires, matérialisée par une attestation automatique générée par "
            "le guichet. En application de l'article 62, toute déclaration sciemment inexacte ou "
            "frauduleuse prive le bénéficiaire de cette acquisition et expose son auteur à "
            "l'amende administrative pouvant atteindre cinquante mille euros."
        ),
    },
    {
        "num": 18,
        "code_num": "R. 18",
        "livre": "Livre III — Permis de construire unique numérique et délais plafonnés",
        "titre": "Coordination interne des réseaux et justification de saturation avérée",
        "art_leg": "Art. 9, Art. 15",
        "base_ue": "Coordination administrative unique",
        "texte": (
            "Conformément à l'article 15, le service instructeur consulte directement les "
            "gestionnaires de réseaux publics d'eau potable, d'assainissement et d'électricité via "
            "le guichet numérique unique ; le silence d'un gestionnaire sous dix jours vaut avis "
            "favorable de raccordement. L'opposition motivée de la commune à une densification ou "
            "surélévation prévue à l'article 9 ne peut être prononcée que sur production d'un "
            "constat technique daté de moins de douze mois, publié sur le plan parcellaire de "
            "l'article R. 4, démontrant la saturation physique avérée de la capacité de la "
            "canalisation ou du poste de transformation desservant la parcelle et précisant "
            "l'échéancier programmé de renforcement."
        ),
    },
    # =========================================================================
    # LIVRE IV — NORMES DE CONSTRUCTION, PRODUITS ET PERFORMANCE ÉNERGÉTIQUE
    # =========================================================================
    {
        "num": 19,
        "code_num": "R. 19",
        "livre": "Livre IV — Normes de construction, produits et performance énergétique (plancher UE)",
        "titre": "Produits de construction et libre circulation du marquage CE (RPC)",
        "art_leg": "Art. 28, Art. 53",
        "base_ue": "Règl. (UE) 2024/3110 & Règl. (UE) n° 305/2011 (RPC)",
        "texte": (
            "En application de l'article 28, la mise sur le marché, la déclaration des performances "
            "et la mise en œuvre des produits de construction relèvent directement du règlement "
            "(UE) 2024/3110 et, à titre transitoire, du règlement (UE) n° 305/2011. Tout produit "
            "régulièrement revêtu du marquage CE circule et est mis en œuvre librement sur le "
            "territoire national. Aucun arrêté, marché public, cahier des charges ou contrôleur "
            "technique ne peut exiger une certification nationale redondante, une marque NF, un "
            "avis technique ATec ou un essai complémentaire sur les caractéristiques essentielles "
            "déjà couvertes par une spécification technique harmonisée européenne, sous peine de "
            "nullité de la clause."
        ),
    },
    {
        "num": 20,
        "code_num": "R. 20",
        "livre": "Livre IV — Normes de construction, produits et performance énergétique (plancher UE)",
        "titre": "Solidité structurelle, Eurocodes et liberté d'innovation constructive",
        "art_leg": "Art. 27, Art. 29",
        "base_ue": "Eurocodes harmonisés et équivalence de résultat",
        "texte": (
            "La conformité aux exigences essentielles de stabilité mécanique et structurelle de "
            "l'article 27 est présumée établie lorsque l'ouvrage est dimensionné selon les normes "
            "européennes harmonisées Eurocodes. Conformément à l'article 29, tout procédé "
            "constructif innovant, notamment la construction bois, hors site, modulaire, "
            "biosourcée ou par impression tridimensionnelle, est admis de plein droit sans dossier "
            "administratif d'expérimentation dès lors qu'une note de calcul, un essai ou un "
            "rapport d'un organisme accrédité européen démontre un niveau équivalent de sécurité "
            "et de solidité. Les normes professionnelles DTU conservent un caractère strictement "
            "volontaire et contractuel."
        ),
    },
    {
        "num": 21,
        "code_num": "R. 21",
        "livre": "Livre IV — Normes de construction, produits et performance énergétique (plancher UE)",
        "titre": "Sécurité incendie, sécurité sismique et salubrité par objectifs de résultat",
        "art_leg": "Art. 27, Art. 36",
        "base_ue": "Normes EN 13501, Eurocode 8 et objectifs de résultat",
        "texte": (
            "Les exigences de sécurité incendie, de résistance sismique et de salubrité des "
            "articles 27 et 36 sont exprimées par objectifs de résultat portant sur l'évacuation "
            "des occupants, la stabilité au feu, la limitation de propagation et la qualité de "
            "l'air et de l'eau. Toute solution technique démontrant une équivalence de résultat "
            "par ingénierie de sécurité ou calcul Eurocode 8 est admise de plein droit. Le "
            "classement au feu des matériaux suit exclusivement les euroclasses de la norme "
            "EN 13501. Les établissements recevant du public de cinquième catégorie relèvent "
            "d'une déclaration numérique d'ouverture sur l'honneur, sans passage préalable devant "
            "une commission de sécurité."
        ),
    },
    {
        "num": 22,
        "code_num": "R. 22",
        "livre": "Livre IV — Normes de construction, produits et performance énergétique (plancher UE)",
        "titre": "Accessibilité pragmatique par objectifs de résultat et logements évolutifs",
        "art_leg": "Art. 35",
        "base_ue": "Convention ONU art. 9 et équivalence de solution",
        "texte": (
            "En application de l'article 35, l'accessibilité aux personnes à mobilité réduite "
            "des établissements recevant du public neufs et des parties communes d'immeubles "
            "collectifs neufs dotés d'un ascenseur s'apprécie par objectifs de résultat, toute "
            "solution d'effet équivalent étant admise sans dérogation préfectorale préalable. "
            "Dans les bâtiments d'habitation collectifs neufs, vingt pour cent des logements sont "
            "accessibles dès la livraison et quatre-vingts pour cent sont conçus comme évolutifs "
            "par travaux simples sans atteinte aux éléments porteurs. Dans le bâti existant, "
            "l'adaptation n'est exigée que lorsqu'elle est techniquement réalisable et que son "
            "coût demeure proportionné à la valeur des travaux."
        ),
    },
    {
        "num": 23,
        "code_num": "R. 23",
        "livre": "Livre IV — Normes de construction, produits et performance énergétique (plancher UE)",
        "titre": "Performance énergétique des bâtiments neufs au strict plancher EPBD",
        "art_leg": "Art. 30, Art. 53",
        "base_ue": "Dir. (UE) 2024/1275 (EPBD, art. 7)",
        "texte": (
            "Conformément à l'article 30, la performance énergétique des bâtiments neufs est "
            "alignée strictement sur le plancher de l'article 7 de la directive (UE) 2024/1275 "
            "(EPBD) : les exigences de bâtiment à émissions nulles s'appliquent à compter du "
            "1er janvier 2028 pour les bâtiments neufs occupés par des organismes publics et du "
            "1er janvier 2030 pour tous les autres bâtiments neufs, avec calcul du potentiel de "
            "réchauffement global sur le cycle de vie selon le seul calendrier européen. Toute "
            "surtransposition nationale issue de la réglementation RE2020, notamment les seuils "
            "carbone anticipés, les indicateurs d'inconfort d'été franco-français et les "
            "interdictions anticipées de systèmes de chauffage, est abrogée."
        ),
    },
    {
        "num": 24,
        "code_num": "R. 24",
        "livre": "Livre IV — Normes de construction, produits et performance énergétique (plancher UE)",
        "titre": "Plan national de rénovation, passeport facultatif et solaire/IRVE (EPBD)",
        "art_leg": "Art. 31, Art. 33, Art. 61",
        "base_ue": "Dir. (UE) 2024/1275 (EPBD, art. 3, 9, 10, 12, 14)",
        "texte": (
            "En application des articles 31 et 61, le plan national de rénovation des bâtiments "
            "est publié et transmis à la Commission européenne selon le calendrier de l'article 3 "
            "de la directive (UE) 2024/1275 ; il mobilise des incitations fiscales, la rénovation "
            "du parc public et un passeport de rénovation numérique strictement facultatif, sans "
            "obligation individuelle de travaux pour les propriétaires résidentiels. Pour les "
            "bâtiments non résidentiels, seuls s'appliquent les seuils de seize pour cent en 2030 "
            "et vingt-six pour cent en 2033 assortis de l'ensemble des exemptions européennes. "
            "Conformément à l'article 33, les obligations d'énergie solaire et de pré-câblage "
            "pour véhicules électriques suivent exclusivement les seuils et dérogations des "
            "articles 10 et 14 de la directive."
        ),
    },
    {
        "num": 25,
        "code_num": "R. 25",
        "livre": "Livre IV — Normes de construction, produits et performance énergétique (plancher UE)",
        "titre": "DPE simplifié sans interdiction nationale de louer et dossier de diagnostic réduit",
        "art_leg": "Art. 31, Art. 32, Art. 39",
        "base_ue": "Dir. (UE) 2024/1275 (EPBD, art. 19 et 20)",
        "texte": (
            "Le certificat de performance énergétique (DPE) mentionné à l'article 32 est établi "
            "selon une méthode de calcul simplifiée conforme aux articles 19 et 20 de la directive "
            "(UE) 2024/1275 et demeure valable dix ans. Strictement informatif, il ne peut fonder "
            "aucune interdiction nationale de louer, aucun gel de loyer ni aucune nullité de "
            "contrat excédant le droit de l'Union européenne. Conformément à l'article 39, le "
            "dossier de diagnostic technique numérique annexé à la vente est limité à quatre "
            "documents : le certificat de performance énergétique, le constat amiante avant "
            "juillet 1997, le constat plomb avant 1949 et l'état des risques de l'article R. 8."
        ),
    },
    {
        "num": 26,
        "code_num": "R. 26",
        "livre": "Livre IV — Normes de construction, produits et performance énergétique (plancher UE)",
        "titre": "Ascenseurs conformes au marquage CE et contrôle technique quinquennal",
        "art_leg": "Art. 34",
        "base_ue": "Dir. 2014/33/UE (Ascenseurs, art. 4 à 6, annexe I)",
        "texte": (
            "En application de l'article 34, la mise sur le marché, l'installation et la mise en "
            "service des ascenseurs et de leurs composants de sécurité obéissent exclusivement "
            "aux exigences essentielles de sécurité et de santé de l'annexe I de la directive "
            "2014/33/UE attestées par le marquage CE. Les propriétaires d'ascenseurs en service "
            "font réaliser tous les cinq ans un contrôle technique par un contrôleur indépendant "
            "accrédité, portant sur le bon état de fonctionnement des dispositifs de sécurité "
            "essentiels et consigné dans un carnet d'entretien numérique. Toute prescription "
            "nationale supplémentaire de mise aux normes rétroactive excédant la sécurité "
            "essentielle d'utilisation est supprimée."
        ),
    },
    # =========================================================================
    # LIVRE V — GARANTIES, VEFA, LOCATION, COPROPRIÉTÉ ET LOGEMENT
    # =========================================================================
    {
        "num": 27,
        "code_num": "R. 27",
        "livre": "Livre V — Garanties, VEFA, location, copropriété et logement",
        "titre": "Assurance décennale des constructeurs et liberté d'assurance dommages-ouvrage",
        "art_leg": "Art. 37",
        "base_ue": "Art. 1792 Code civil et allègement des coûts ménages",
        "texte": (
            "Conformément à l'article 37, tout constructeur professionnel justifie, avant "
            "l'ouverture du chantier, de son attestation numérique d'assurance de responsabilité "
            "décennale couvrant les dommages de nature à compromettre la solidité de l'ouvrage "
            "ou à le rendre impropre à sa destination. L'obligation de souscrire une assurance "
            "dommages-ouvrage est supprimée pour les personnes physiques faisant construire un "
            "logement pour elles-mêmes, leur conjoint, leurs ascendants ou leurs descendants ; "
            "elle demeure facultative. En cas de revente du bien dans les dix ans suivant "
            "l'achèvement, l'acte authentique mentionne de manière apparente l'absence "
            "d'assurance dommages-ouvrage, permettant à l'acquéreur informé d'en tenir compte "
            "dans le prix."
        ),
    },
    {
        "num": 28,
        "code_num": "R. 28",
        "livre": "Livre V — Garanties, VEFA, location, copropriété et logement",
        "titre": "Vente en l'état futur d'achèvement (VEFA) simplifiée et formes d'accession",
        "art_leg": "Art. 38, Art. 48",
        "base_ue": "Liberté contractuelle et garantie financière d'achèvement",
        "texte": (
            "En application de l'article 38, le contrat de vente en l'état futur d'achèvement "
            "comporte en annexe l'attestation numérique d'une garantie financière d'achèvement "
            "ou de remboursement délivrée par un établissement de crédit ou un assureur agréé. "
            "Les parties conviennent librement de l'échéancier des appels de fonds, des "
            "tolérances de surface, des modalités de réception et des pénalités de retard, sans "
            "plafonds réglementaires impératifs. Conformément à l'article 48, les contrats de "
            "location-accession, de bail réel, de démembrement, de coliving ou d'habitat "
            "modulaire réversible sont conclus librement par acte écrit ou électronique, sans "
            "agrément administratif, plafond de ressources ni cahier des charges imposé."
        ),
    },
    {
        "num": 29,
        "code_num": "R. 29",
        "livre": "Livre V — Garanties, VEFA, location, copropriété et logement",
        "titre": "Bail d'habitation libre, fin de l'encadrement des loyers et décence minimale",
        "art_leg": "Art. 40, Art. 41, Art. 42, Art. 43",
        "base_ue": "Art. 4 et 17 DDHC et OVC logement décent",
        "texte": (
            "En application des articles 40 et 41, les parties fixent librement au contrat de "
            "bail la durée, le loyer initial, son indexation, le dépôt de garantie, la "
            "répartition des charges et les conditions de congé, sans encadrement ni plafonnement "
            "local des loyers. À défaut de stipulation contraire, le régime supplétif de l'article "
            "43 s'applique de plein droit avec un état des lieux contradictoire numérique établi "
            "à l'entrée et à la sortie. La décence minimale de l'article 42 s'entend uniquement "
            "du clos et couvert, de l'eau potable, de l'évacuation, de la sécurité électrique "
            "et gazière et d'un chauffage fonctionnel, indépendamment de toute classe énergétique "
            "du DPE de l'article R. 25."
        ),
    },
    {
        "num": 30,
        "code_num": "R. 30",
        "livre": "Livre V — Garanties, VEFA, location, copropriété et logement",
        "titre": "Procédure d'expulsion rapide en cas de squat ou d'impayé",
        "art_leg": "Art. 44",
        "base_ue": "Art. 16 et 17 DDHC (Cons. const. 2023-853 DC)",
        "texte": (
            "Pour l'application de l'article 44, la demande d'évacuation forcée en cas de squat "
            "est déposée par voie numérique auprès du préfet avec la plainte, la preuve de "
            "propriété ou de domicile et le constat d'officier de police judiciaire. Le préfet "
            "statue sous quarante-huit heures et notifie une mise en demeure de quitter les "
            "lieux d'au moins vingt-quatre heures, suivie d'évacuation forcée sauf référé "
            "administratif suspensif jugé sous quarante-huit heures. En cas d'impayé de deux "
            "mois, le juge des référés saisi après commandement d'un mois statue sous trente "
            "jours. La responsabilité de l'État pour refus de concours de la force publique "
            "ouvre droit à indemnisation automatique des loyers échus au-delà de deux mois."
        ),
    },
    {
        "num": 31,
        "code_num": "R. 31",
        "livre": "Livre V — Garanties, VEFA, location, copropriété et logement",
        "titre": "Enregistrement numérique des locations saisonnières et protection RGPD",
        "art_leg": "Art. 45, Art. 51",
        "base_ue": "Règl. (UE) 2024/1028 & Règl. (UE) 2016/679 (RGPD)",
        "texte": (
            "Conformément à l'article 45, la mise en location de courte durée d'un logement "
            "s'effectue librement après attribution instantanée d'un numéro d'enregistrement sur "
            "le portail numérique national conforme au règlement (UE) 2024/1028, qui assure seul "
            "la collecte et le partage mensuel des données d'activité avec les communes. Toute "
            "autorisation préalable de changement d'usage, obligation de compensation commerciale "
            "ou limite locale de nuitées est supprimée. En application de l'article 51, le "
            "traitement des données personnelles des candidats à la location ou à l'achat obéit "
            "directement au règlement (UE) 2016/679 (RGPD), sans liste réglementaire française "
            "limitative de pièces justificatives."
        ),
    },
    {
        "num": 32,
        "code_num": "R. 32",
        "livre": "Livre V — Garanties, VEFA, location, copropriété et logement",
        "titre": "Assemblée générale de copropriété numérique simplifiée et liberté du syndic",
        "art_leg": "Art. 46",
        "base_ue": "Simplification de la gouvernance des copropriétés",
        "texte": (
            "En application de l'article 46, la convocation, la transmission des pièces, la "
            "tenue de l'assemblée générale de copropriété et la notification du procès-verbal "
            "s'effectuent valablement par voie électronique, par visioconférence ou par vote "
            "numérique horodaté ouvert pendant un délai minimal de sept jours, sans formalisme "
            "postal recommandé obligatoire. L'assemblée statue à la majorité simple des voix "
            "exprimées des copropriétaires présents, représentés ou votant à distance pour tout "
            "acte d'administration, d'entretien courant, de travaux d'amélioration ou de "
            "rénovation énergétique. Les copropriétaires choisissent librement leur syndic, "
            "professionnel ou bénévole, ainsi que la durée et la rémunération de son mandat."
        ),
    },
    {
        "num": 33,
        "code_num": "R. 33",
        "livre": "Livre V — Garanties, VEFA, location, copropriété et logement",
        "titre": "Intermédiation immobilière libre, logement social recentré et police du péril",
        "art_leg": "Art. 47, Art. 49, Art. 50",
        "base_ue": "Dir. 2006/123/CE (Services) et sécurité publique",
        "texte": (
            "Conformément à l'article 49 et à la directive 2006/123/CE, l'activité "
            "d'intermédiation et de gestion immobilière s'exerce librement sans carte "
            "professionnelle ni plafond d'honoraires, sur simple justification d'une assurance "
            "de responsabilité civile professionnelle et, en cas de maniement de fonds tiers, "
            "d'une garantie financière. En application de l'article 47, les organismes de "
            "logement social procèdent tous les trois ans à la vérification numérique des "
            "ressources pour les baux nouveaux et vendent librement leurs logements aux occupants "
            "sans autorisation préfectorale. Au titre de l'article 50, l'arrêté municipal de "
            "mise en sécurité d'un immeuble menaçant ruine intervient après expertise "
            "contradictoire strictement ciblée sur le danger physique."
        ),
    },
    # =========================================================================
    # LIVRE VI — CONTENTIEUX PURGÉ, CONTRÔLES, SANCTIONS ET ABROGATION
    # =========================================================================
    {
        "num": 34,
        "code_num": "R. 34",
        "livre": "Livre VI — Contentieux purgé, contrôles, sanctions et abrogation",
        "titre": "Intérêt à agir du voisin lésé et délai de recours contentieux d'un mois",
        "art_leg": "Art. 21, Art. 22",
        "base_ue": "Art. 16 DDHC & Convention d'Aarhus art. 9",
        "texte": (
            "En application de l'article 21, le requérant autre que l'État ou la commune joint "
            "à sa requête les justificatifs établissant que la construction autorisée affecte "
            "directement, personnellement et matériellement les conditions d'occupation ou de "
            "jouissance de son bien dans le voisinage immédiat. Hors associations agréées "
            "agissant au titre de la convention d'Aarhus contre une autorisation relevant des "
            "articles 6 ou 18, toute association produit ses statuts déposés au moins un an avant "
            "l'affichage. Conformément à l'article 22, le délai de recours contentieux est "
            "d'un mois à compter de l'affichage continu sur le terrain et sur le guichet unique "
            "de l'article R. 11, sans prorogation par recours gracieux."
        ),
    },
    {
        "num": 35,
        "code_num": "R. 35",
        "livre": "Livre VI — Contentieux purgé, contrôles, sanctions et abrogation",
        "titre": "Cristallisation automatique des moyens à deux mois et jugement sous six mois",
        "art_leg": "Art. 22, Art. 24",
        "base_ue": "Célérité juridictionnelle et sécurisation des chantiers",
        "texte": (
            "Conformément à l'article 22, aucun moyen nouveau ne peut être invoqué après "
            "l'expiration d'un délai de deux mois à compter de la communication aux parties du "
            "premier mémoire en défense ; cette cristallisation des moyens produit effet de "
            "plein droit sans ordonnance préalable du juge. La juridiction administrative statue "
            "dans un délai maximal de six mois à compter de l'enregistrement de la requête, en "
            "premier et dernier ressort pour les opérations de logements en zone tendue. En "
            "application de l'article 24, le juge sursoit à statuer pour permettre la "
            "régularisation de tout vice régularisable et privilégie l'annulation partielle "
            "lorsque le vice porte sur une partie divisible du projet."
        ),
    },
    {
        "num": 36,
        "code_num": "R. 36",
        "livre": "Livre VI — Contentieux purgé, contrôles, sanctions et abrogation",
        "titre": "Amende pour recours abusif, médiation rapide et prescription biennale",
        "art_leg": "Art. 23, Art. 56, Art. 57",
        "base_ue": "Dir. 2008/52/CE (Médiation) et lutte contre les recours dilatoires",
        "texte": (
            "En application de l'article 23, la juridiction saisie par le bénéficiaire d'un "
            "permis d'une demande reconventionnelle pour recours manifestement abusif condamne "
            "le requérant à réparer le préjudice direct de retard et peut prononcer une amende "
            "civile pouvant atteindre dix mille euros ; à l'égard d'une association agréée "
            "mentionnée à l'article R. 34, seule l'intention de nuire justifie cette condamnation. "
            "Toute transaction monnayant le désistement d'un recours infondé est nulle et "
            "restituable. Conformément aux articles 56 et 57, les parties peuvent recourir à une "
            "médiation conforme à la directive 2008/52/CE, et l'action fondée sur une "
            "irrégularité formelle se prescrit par deux ans après l'achèvement."
        ),
    },
    {
        "num": 37,
        "code_num": "R. 37",
        "livre": "Livre VI — Contentieux purgé, contrôles, sanctions et abrogation",
        "titre": "Droit à l'erreur, mise en demeure amiable et astreinte contradictoire",
        "art_leg": "Art. 54, Art. 55",
        "base_ue": "Art. 8 DDHC (proportionnalité) et recours de plein contentieux",
        "texte": (
            "Hors danger grave pour la sécurité publique ou fraude délibérée dans une zone des "
            "articles 6 ou 7, l'autorité compétente adresse préalablement une mise en demeure "
            "amiable accordant un délai minimal de trente jours pour régulariser toute "
            "irrégularité formelle, conformément à l'article 54. À défaut de régularisation, "
            "l'amende administrative et l'astreinte journalière prévues à l'article 55, "
            "plafonnées respectivement à mille deux cents euros par mètre carré ou cinquante "
            "mille euros et à cinq cents euros par jour, sont prononcées au terme d'une procédure "
            "contradictoire écrite de quinze jours. L'astreinte est levée ou révisée en cas de "
            "régularisation et relève du recours de plein contentieux."
        ),
    },
    {
        "num": 38,
        "code_num": "R. 38",
        "livre": "Livre VI — Contentieux purgé, contrôles, sanctions et abrogation",
        "titre": "Constatation des infractions et visite domiciliaire sur ordonnance du JLD",
        "art_leg": "Art. 55, Art. 62",
        "base_ue": "Art. 66 Constitution (inviolabilité du domicile)",
        "texte": (
            "Conformément aux articles 55 et 62, les manquements sont constatés par procès-verbal "
            "contradictoire dressé par des agents commissionnés et assermentés, remis sur place "
            "ou notifié par voie électronique à l'intéressé qui dispose de quinze jours pour "
            "présenter ses observations. Dans le respect de l'article 66 de la Constitution, "
            "toute visite de locaux à usage d'habitation sans l'assentiment exprès et écrit de "
            "l'occupant requiert une ordonnance préalable motivée du juge des libertés et de la "
            "détention. Cette ordonnance désigne nominativement les agents habilités, précise "
            "l'objet, la plage horaire et la durée maximale de la visite, et peut faire l'objet "
            "d'un appel devant le premier président de la cour d'appel."
        ),
    },
    {
        "num": 39,
        "code_num": "R. 39",
        "livre": "Livre VI — Contentieux purgé, contrôles, sanctions et abrogation",
        "titre": "Abrogation des 4 064 articles réglementaires et extinction des arrêtés à douze mois",
        "art_leg": "Art. 53, Art. 59, Art. 60",
        "base_ue": "Abrogation intégrale R/D/A (clause de sauvegarde UE art. 59)",
        "texte": (
            "En application de l'article 60, l'intégralité des 4 064 articles réglementaires "
            "(parties R, D et A) de l'ancien code de l'urbanisme et de l'ancien code de la "
            "construction et de l'habitation est abrogée à la date d'entrée en vigueur fixée à "
            "l'article R. 40, à la seule exception des dispositions strictement nécessaires à la "
            "transposition d'un acte de l'Union européenne couvertes par la clause de sauvegarde "
            "de l'article 59. L'ensemble des arrêtés techniques ministériels, circulaires, "
            "annexes réglementaires et formulaires CERFA non consolidés dans le répertoire unique "
            "de l'article R. 2 s'éteint de plein droit à l'expiration d'un délai de douze mois "
            "à compter de cette même date."
        ),
    },
    {
        "num": 40,
        "code_num": "R. 40",
        "livre": "Livre VI — Contentieux purgé, contrôles, sanctions et abrogation",
        "titre": "Entrée en vigueur et régime transitoire des plans et autorisations",
        "art_leg": "Art. 59, Art. 60",
        "base_ue": "Sécurité juridique transitoire",
        "texte": (
            "La présente partie réglementaire entre en vigueur simultanément avec la partie "
            "législative du présent code, douze mois après sa promulgation, conformément à "
            "l'article 60. Par exception, les dispositions relatives à la fin des interdictions "
            "de location par DPE (article 31 et article R. 25) et à la procédure rapide "
            "d'expulsion en cas de squat ou d'impayé (article 44 et article R. 30) s'appliquent "
            "dès la publication du présent décret. Les demandes d'autorisation déposées "
            "antérieurement demeurent régies par les règles en vigueur à leur dépôt, sauf option "
            "du demandeur pour le présent code. Les plans locaux d'urbanisme existants demeurent "
            "applicables vingt-quatre mois au plus sur leurs seules règles de gabarit, "
            "d'implantation, de risques et de protection européenne."
        ),
    },
]
