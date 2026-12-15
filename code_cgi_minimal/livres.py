# -*- coding: utf-8 -*-
"""
Code général des impôts et des procédures fiscales minimal (V1.0 — 60 articles, 5 Livres).
Remplace les 5 176 articles (1 135 691 mots) du CGI (2 030), des Annexes I à IV (2 331)
et du Livre des procédures fiscales (815).
100 % compatible avec le socle UE (2006/112 TVA, 2016/1164 ATAD, 2022/2523 Pilier 2,
2011/96 Mère-Filiale, 2011/16 DAC) et 100 % adoptable par loi ordinaire / loi de finances
(Art. 2, 4, 8, 13, 14, 16, 17 DDHC ; Art. 34 & 72-2 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — PRINCIPES CONSTITUTIONNELS ET IMPÔT SUR LE REVENU (1-12)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Légalité fiscale, consentement à l'impôt et clarté de la loi",
        "nature": "Constitution",
        "base": "Art. 13 & 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Conformément aux articles 13 et 14 de la Déclaration des droits de l'homme et du citoyen et à l'article 34 de la Constitution, "
            "seule la loi fixe l'assiette, le taux et les modalités de recouvrement des impositions de toutes natures. "
            "Nul impôt, taxe affectée ou contribution parafiscale ne peut être perçu en dehors des impôts limitativement énumérés par le présent code et autorisés annuellement par la loi de finances."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Non-rétroactivité fiscale et bouclier anti-confiscatoire",
        "nature": "Constitution",
        "base": "Art. 13, 16 & 17 DDHC (CC 2012-662 DC)",
        "texte": (
            "Toute création d'impôt, hausse de taux ou suppression d'avantage fiscal s'applique exclusivement aux revenus perçus et aux opérations réalisées postérieurement à la promulgation de la loi. "
            "Afin de garantir le caractère non confiscatoire de l'impôt au sens des articles 13 et 17 de la Déclaration des droits de l'homme et du citoyen, "
            "le montant cumulé des impôts directs sur le revenu dus par un foyer fiscal ne peut jamais excéder 50 % des revenus réels perçus au titre de l'année."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Impôt sur le revenu unique, lisible et progressif par abattement",
        "nature": "Constitution + Souplesse",
        "base": "Art. 13 DDHC (facultés contributives) ; Abrogation des ~450 niches fiscales",
        "texte": (
            "Il est établi un impôt annuel unique sur le revenu net global des personnes physiques domiciliées fiscalement en France. "
            "Le revenu imposable bénéficie d'un abattement universel à la base de 15 000 euros par part de quotient familial (une part par adulte, une demi-part par enfant à charge). "
            "La fraction du revenu net global excédant cet abattement est imposée au taux proportionnel unique de 20 %, ajustable chaque année par la loi de finances, "
            "assurant une progressivité continue du taux effectif selon les facultés contributives sans effet de seuil."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Détermination simple du revenu net et déduction des frais professionnels",
        "nature": "Souplesse libérale",
        "base": "Suppression des règles catégorielles complexes (BIC/BNC/BA unifiés)",
        "texte": (
            "Les traitements, salaires, pensions et bénéfices professionnels individuels (commerciaux, non commerciaux et agricoles) sont déterminés selon une règle comptable unique de recettes encaissées diminuées des dépenses professionnelles justifiées, "
            "ou, sur option simplifiée des salariés et micro-entrepreneurs, après un abattement forfaitaire de 10 % pour frais professionnels."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Prélèvement forfaitaire unique (15 %) sur les revenus du capital",
        "nature": "Souplesse libérale",
        "base": "Incitation à l'épargne productive et à l'investissement",
        "texte": (
            "Les dividendes, intérêts et plus-values mobilières réalisés par les personnes physiques sont soumis à un prélèvement forfaitaire unique libératoire de 15 %, "
            "ou sur option au barème de l'article 3. Les plus-values de cession de titres de sociétés détenus depuis plus de dix ans sont intégralement exonérées afin d'encourager l'investissement de long terme."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Exonération de la résidence principale et des plus-values immobilières longues",
        "nature": "Souplesse libérale",
        "base": "Art. 17 DDHC ; Fluidité du marché du logement",
        "texte": (
            "La plus-value réalisée lors de la cession de la résidence principale est intégralement exonérée d'impôt. "
            "Les plus-values immobilières portant sur d'autres biens sont imposées au taux unique de 15 % après indexation du prix d'acquisition sur l'inflation, "
            "et totalement exonérées au-delà de quinze ans de détention."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Abrogation de l'impôt sur la fortune immobilière (IFI)",
        "nature": "Souplesse libérale",
        "base": "Fin de la double imposition du patrimoine déjà taxé",
        "texte": (
            "L'impôt sur la fortune immobilière (IFI) ainsi que toute contribution exceptionnelle sur les hauts revenus sont abrogés."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Allègement des droits de succession et transmission libre d'entreprise",
        "nature": "Souplesse libérale",
        "base": "Protection de l'épargne familiale et des ETI/PME familiales",
        "texte": (
            "Les transmissions par succession ou donation entre époux ou partenaires liés par un pacte civil de solidarité sont intégralement exonérées. "
            "En ligne directe, chaque enfant bénéficie d'un abattement de 500 000 euros par parent renouvelable tous les dix ans, la fraction excédentaire étant taxée au taux unique de 15 %. "
            "La transmission à titre gratuit d'entreprises ou de titres de sociétés opérationnelles est exonérée à 100 % sous la seule condition de poursuite d'une activité économique pendant quatre ans."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Abrogation des niches fiscales opaques",
        "nature": "Souplesse libérale",
        "base": "Lisibilité fiscale et baisse générale des taux",
        "texte": (
            "L'ensemble des réductions d'impôt, crédits d'impôt sectoriels, régimes de défiscalisation immobilière et abattements catégoriels dérogatoires "
            "non expressément prévus par le présent code sont abrogés au profit de l'abattement universel et du taux unique de l'article 3."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Prélèvement à la source simple et déclaration pré-remplie",
        "nature": "Souplesse libérale",
        "base": "Simplification déclarative",
        "texte": (
            "L'impôt sur le revenu est recouvré par prélèvement à la source contemporain ou acompte mensuel librement modulable en ligne par le contribuable, "
            "les foyers ne percevant que des revenus connus de l'administration bénéficiant de la déclaration automatique tacite."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Domicile fiscal et prévention des doubles impositions",
        "nature": "International + UE",
        "base": "Conventions fiscales bilatérales OCDE ; Libre circulation UE",
        "texte": (
            "Sont domiciliées fiscalement en France les personnes qui y ont leur foyer ou leur lieu de séjour principal (plus de 183 jours par an). "
            "Les conventions fiscales internationales ratifiées par la France prévalent pour éliminer toute double imposition."
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Principes constitutionnels et impôt sur le revenu",
        "titre": "Exit tax limitée au strict socle européen ATAD",
        "nature": "UE + Souplesse",
        "base": "Art. 5 dir. (UE) 2016/1164 (ATAD) ; Fin de l'exit tax sur les personnes physiques",
        "texte": (
            "L'imposition des plus-values latentes lors du transfert de domicile fiscal hors de France des personnes physiques (exit tax particuliers) est abrogée. "
            "Seul subsiste le dispositif d'imposition à la sortie des actifs d'entreprises prévu à l'article 5 de la directive (UE) 2016/1164, assorti du paiement échelonné sur cinq ans au sein de l'Espace économique européen."
        ),
    },

    # =========================================================================
    # LIVRE II — IMPÔT SUR LES SOCIÉTÉS ET FIN DES IMPÔTS DE PRODUCTION (13-24)
    # =========================================================================
    {
        "num": 13,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Impôt sur les sociétés (IS) simple et compétitif à 20 %",
        "nature": "Souplesse libérale",
        "base": "Compétitivité industrielle ; Taux unique lisible",
        "texte": (
            "Les bénéfices nets réalisés en France par les sociétés de capitaux sont soumis à l'impôt sur les sociétés au taux normal unique de 20 %. "
            "Les petites et moyennes entreprises indépendantes bénéficient d'un taux réduit de 15 % sur la fraction de bénéfice inférieure ou égale à 100 000 euros. "
            "Toute contribution sociale additionnelle ou surtaxe exceptionnelle sur l'impôt sur les sociétés est abrogée."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Amortissement immédiat intégral des investissements productifs",
        "nature": "Souplesse libérale",
        "base": "Full expensing : choc d'investissement industriel et numérique",
        "texte": (
            "Les entreprises peuvent librement déduire intégralement, dès l'exercice d'acquisition (amortissement immédiat à 100 %), "
            "le coût des machines, équipements industriels, logiciels, matériels de recherche et investissements productifs neufs affectés à leur exploitation."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Abrogation intégrale des impôts de production",
        "nature": "Souplesse libérale",
        "base": "Suppression C3S, CVAE, taxe sur les salaires, TASCOM et contributions sur le chiffre d'affaires",
        "texte": (
            "Sont intégralement abrogés la contribution sociale de solidarité des sociétés (C3S), la cotisation sur la valeur ajoutée des entreprises (CVAE), "
            "la taxe sur les salaires, la taxe sur les surfaces commerciales (TASCOM) et toute imposition assise sur le chiffre d'affaires ou les équipements productifs indépendamment du bénéfice réel."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Report illimité des déficits fiscaux",
        "nature": "Souplesse libérale",
        "base": "Suppression du plafonnement à 1 M€ + 50 % ; Soutien aux startups et cycles industriels",
        "texte": (
            "Le déficit constaté au titre d'un exercice constitue une charge déductible sans limitation de durée ni de montant des bénéfices des exercices ultérieurs, "
            "ou peut être reporté en arrière sur les bénéfices des trois exercices précédents (carry-back)."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Régime mère-filiale UE sans quote-part de frais et charges",
        "nature": "UE + Souplesse",
        "base": "Art. 3 & 4 dir. 2011/96/UE (Mère-Filiale)",
        "texte": (
            "Conformément à la directive 2011/96/UE, les dividendes distribués par une filiale établie en France ou dans l'Union européenne "
            "à une société mère détenant au moins 10 % de son capital (ou 5 % en droit interne) sont exonérés à 100 % d'impôt sur les sociétés et de retenue à la source. "
            "La réintégration d'une quote-part forfaitaire de frais et charges de 5 % ou 1 % est abrogée."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Intégration fiscale simplifiée et fusions neutres UE",
        "nature": "UE + Souplesse",
        "base": "Dir. 2009/133/CE (Fusions) ; Consolidation des groupes dès 75 %",
        "texte": (
            "Les groupes de sociétés détenues directement ou indirectement à au moins 75 % peuvent librement opter pour la consolidation de leurs résultats fiscaux. "
            "Les opérations de fusion, scission, apport partiel d'actifs et échange d'actions bénéficient de la neutralité fiscale prévue par la directive 2009/133/CE."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Limitation des intérêts nets au strict socle UE (ATAD)",
        "nature": "UE",
        "base": "Art. 4 dir. (UE) 2016/1164 (ATAD)",
        "texte": (
            "Conformément à l'article 4 de la directive (UE) 2016/1164, les surcoûts d'emprunt nets d'une société sont déductibles jusqu'au plus élevé des deux montants suivants : "
            "30 % de son résultat avant intérêts, impôts, dépréciations et amortissements (EBITDA fiscal) ou 3 000 000 euros. "
            "Les entreprises autonomes qui ne font pas partie d'un groupe consolidé sont intégralement exemptées de cette limitation."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Clause anti-abus générale (GAAR) et dispositifs hybrides UE",
        "nature": "UE",
        "base": "Art. 6, 7 & 9 dir. (UE) 2016/1164 (ATAD)",
        "texte": (
            "Conformément à l'article 6 de la directive (UE) 2016/1164, un montage non authentique mis en place dans le but principal d'obtenir un avantage fiscal contraire à l'objet de la loi "
            "n'est pas pris en compte pour le calcul de l'impôt sur les sociétés ; un montage ayant des motifs commerciaux valables reflétant la réalité économique est toujours opposable à l'administration. "
            "Les règles sur les sociétés étrangères contrôlées et les dispositifs hybrides s'appliquent au strict minimum de ladite directive."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Impôt minimal mondial 15 % (Pilier 2) limité aux groupes >= 750 M€",
        "nature": "UE",
        "base": "Art. 2 & 15 dir. (UE) 2022/2523 (Pilier 2)",
        "texte": (
            "Conformément à la directive (UE) 2022/2523, un impôt complémentaire garantissant un niveau minimal mondial d'imposition effective de 15 % "
            "s'applique exclusivement aux entités constitutives de groupes d'entreprises multinationales ou nationaux de grande envergure "
            "dont le chiffre d'affaires consolidé atteint au moins 750 000 000 euros au cours d'au moins deux des quatre exercices précédents, sans aucune extension aux PME ou ETI."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Intérêts et redevances intra-UE exonérés de retenue à la source",
        "nature": "UE",
        "base": "Dir. 2003/49/CE (Intérêts et redevances)",
        "texte": (
            "Les paiements d'intérêts et de redevances effectués entre sociétés associées établies dans des États membres différents de l'Union européenne "
            "sont exonérés de toute retenue à la source conformément à la directive 2003/49/CE."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Prix de transfert alignés sur le principe de pleine concurrence OCDE",
        "nature": "International",
        "base": "Principes OCDE ; Sécurité des accords préalables",
        "texte": (
            "Les transactions entre entreprises liées sont valorisées selon le principe de pleine concurrence défini par les principes directeurs de l'OCDE. "
            "Les accords préalables de prix de transfert sollicités par les entreprises sont instruits dans un délai maximal de six mois."
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Impôt sur les sociétés et fin des impôts de production",
        "titre": "Transparence fiscale optionnelle des PME",
        "nature": "Souplesse libérale",
        "base": "Liberté de choix IS / IR pour les petites sociétés",
        "texte": (
            "Les sociétés employant moins de cinquante salariés peuvent librement opter pour la transparence fiscale (imposition directe des associés à l'impôt sur le revenu) "
            "ou pour l'impôt sur les sociétés sans condition de durée restrictive."
        ),
    },

    # =========================================================================
    # LIVRE III — TVA AU STRICT PLANCHER EUROPÉEN (25-36)
    # =========================================================================
    {
        "num": 25,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Système commun de taxe sur la valeur ajoutée (Directive 2006/112/CE)",
        "nature": "UE",
        "base": "Art. 1er, 2 & 9 dir. 2006/112/CE (TVA)",
        "texte": (
            "Sont soumises à la taxe sur la valeur ajoutée (TVA) les livraisons de biens et les prestations de services effectuées à titre onéreux sur le territoire français par un assujetti agissant en tant que tel, "
            "ainsi que les acquisitions intracommunautaires et les importations de biens, conformément à la directive 2006/112/CE."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Structure simplifiée à deux taux de TVA (20 % et 5,5 %)",
        "nature": "UE + Souplesse",
        "base": "Art. 96 à 99 dir. 2006/112/CE ; Fin du labyrinthe des 4 taux",
        "texte": (
            "Le taux normal de la TVA est fixé à 20 % (conformément au plancher minimal de 15 % de l'article 97 de la directive 2006/112/CE). "
            "Un taux réduit unique de 5,5 % s'applique exclusivement aux produits alimentaires de première nécessité, à l'eau, aux médicaments, aux livres et aux équipements pour personnes handicapées, "
            "les taux intermédiaires et super-réduits sectoriels étant supprimés pour éliminer tout contentieux de qualification."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Franchise en base PME relevée au plafond européen (85 000 €)",
        "nature": "UE + Souplesse",
        "base": "Art. 284 dir. 2006/112/CE modifiée par dir. (UE) 2020/285",
        "texte": (
            "Les petites entreprises et travailleurs indépendants dont le chiffre d'affaires annuel hors taxes n'excède pas 85 000 euros "
            "bénéficient de plein droit de la franchise en base de TVA (dispense de facturation et de déclaration de TVA), conformément au plafond européen de l'article 284 de la directive 2006/112/CE, "
            "tout en conservant la faculté d'opter pour le paiement de la TVA."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Droit à déduction intégrale et remboursement garanti en 30 jours",
        "nature": "UE + Souplesse",
        "base": "Art. 167, 168 & 183 dir. 2006/112/CE",
        "texte": (
            "Tout assujetti a le droit de déduire intégralement et immédiatement la TVA grevant les biens et services acquis pour les besoins de ses opérations taxées, "
            "conformément à l'article 168 de la directive 2006/112/CE. "
            "Tout crédit de TVA dont le remboursement est demandé est versé dans un délai maximal de trente jours, au-delà duquel des intérêts moratoires courent automatiquement au profit de l'entreprise."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Exonérations harmonisées de l'Union européenne",
        "nature": "UE",
        "base": "Art. 132, 135 & 146 dir. 2006/112/CE",
        "texte": (
            "Sont exonérés de TVA, conformément aux articles 132, 135 et 146 de la directive 2006/112/CE : les prestations médicales et paramédicales, l'enseignement, "
            "les opérations d'assurance et de réassurance, les opérations financières et bancaires, la location d'immeubles à usage d'habitation, "
            "ainsi que les livraisons intracommunautaires et les exportations hors de l'Union européenne."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Territorialité et guichet unique européen (OSS / IOSS)",
        "nature": "UE",
        "base": "Art. 44 & 358 bis dir. 2006/112/CE",
        "texte": (
            "Le lieu des prestations de services entre assujettis (B2B) est le lieu d'établissement du preneur. "
            "Les ventes à distance de biens et services aux consommateurs dans l'Union européenne sont déclarées simplement via le guichet unique européen (OSS / IOSS)."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Auto-liquidation B2B anti-fraude",
        "nature": "UE",
        "base": "Art. 199 & 199 bis dir. 2006/112/CE",
        "texte": (
            "Dans les secteurs sensibles à la fraude carrousel autorisés par la directive 2006/112/CE (sous-traitance bâtiment, déchets industriels, quotas CO2, télécommunications, électronique de gros), "
            "la TVA est auto-liquidée directement par l'acheteur assujetti."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "TVA sur la marge pour les biens d'occasion",
        "nature": "UE",
        "base": "Art. 313 dir. 2006/112/CE",
        "texte": (
            "Les ventes de biens d'occasion, objets d'art et véhicules d'occasion par un assujetti revendeur sont soumises à la TVA sur la seule marge bénéficiaire, "
            "afin d'éviter toute double imposition."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Facturation électronique interopérable (alignement ViDA)",
        "nature": "UE",
        "base": "Art. 218 dir. 2006/112/CE ; Paquet ViDA UE",
        "texte": (
            "La facturation électronique entre entreprises s'effectue selon la norme européenne EN 16931 via des plateformes librement choisies ou un portail public gratuit, "
            "sans obligation nationale anticipée ni coût administratif supplémentaire pour les TPE."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Option de paiement de la TVA sur les encaissements pour les PME",
        "nature": "UE + Souplesse",
        "base": "Art. 167 bis dir. 2006/112/CE (comptabilité de caisse)",
        "texte": (
            "Les entreprises dont le chiffre d'affaires annuel n'excède pas deux millions d'euros peuvent opter pour la comptabilité de caisse (TVA exigible uniquement à l'encaissement effectif de la facture), "
            "afin de protéger leur trésorerie contre les retards de paiement."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Récupération automatique de la TVA sur créances impayées",
        "nature": "UE",
        "base": "Art. 90 dir. 2006/112/CE",
        "texte": (
            "En cas de non-paiement total ou partiel d'une facture demeurée impayée plus de six mois après son échéance, "
            "l'entreprise récupère de plein droit la TVA correspondante sur sa déclaration suivante."
        ),
    },
    {
        "num": 36,
        "livre": "Livre III — TVA au strict plancher européen",
        "titre": "Groupe TVA optionnel",
        "nature": "UE",
        "base": "Art. 11 dir. 2006/112/CE",
        "texte": (
            "Les entreprises liées financièrement, économiquement et organisationnellement peuvent librement former un assujetti unique (groupe TVA) neutralisant la TVA sur leurs opérations internes."
        ),
    },

    # =========================================================================
    # LIVRE IV — FISCALITÉ LOCALE AUTONOME ET FIN DES PETITES TAXES (37-46)
    # =========================================================================
    {
        "num": 37,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Autonomie financière locale (Art. 72-2 Constitution)",
        "nature": "Constitution",
        "base": "Art. 72-2 Constitution (ressources propres des collectivités)",
        "texte": (
            "Conformément à l'article 72-2 de la Constitution, les collectivités territoriales bénéficient de ressources fiscales propres dont elles votent librement les taux dans les limites fixées par la loi, "
            "exclusivement constituées par la taxe foncière simplifiée et la fraction additionnelle locale définies aux articles 38 et 39."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Taxe foncière simplifiée",
        "nature": "Constitution + Souplesse",
        "base": "Fin des valeurs locatives cadastrales de 1970 ; Assiette claire",
        "texte": (
            "La taxe foncière sur les propriétés bâties et non bâties est assise sur une valeur locative simplifiée actualisée à partir des prix de marché observés par secteur, "
            "dont le taux communal est voté librement chaque année dans un plafond fixé par la loi de finances."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Additionnel local optionnel plafonné et suppression de la CFE",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72-2 Const. ; Abrogation CFE et surcouches économiques locales",
        "texte": (
            "La cotisation foncière des entreprises (CFE), la taxe sur les bureaux et la taxe d'aménagement sont abrogées. "
            "En contrepartie, les collectivités peuvent voter un additionnel local optionnel plafonné entre 0 % et 3 % sur le revenu imposable de leurs résidents ou les bénéfices localisés, "
            "créant une saine concurrence fiscale locale au profit des contribuables."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Plafonnement des droits de mutation immobiliers (frais de notaire) à 2 %",
        "nature": "Souplesse libérale",
        "base": "Déblocage de la mobilité résidentielle et professionnelle",
        "texte": (
            "Les droits d'enregistrement et taxes de publicité foncière sur les acquisitions immobilières (DMTO) sont plafonnés à 2 % du prix de vente "
            "(0 % pour la première acquisition de résidence principale jusqu'à 300 000 euros), afin de lever le frein fiscal à la mobilité."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Accises harmonisées au strict socle européen (énergie, alcool, tabac)",
        "nature": "UE",
        "base": "Dir. (UE) 2020/262 (Régime général d'accise) ; Dir. 2003/96/CE (Énergie)",
        "texte": (
            "Les droits d'accise sur les produits énergétiques, l'électricité, les alcools et les tabacs manufacturés respectent les taux minimaux et règles de circulation "
            "de la directive (UE) 2020/262, les surtaxes comportementales nationales non prévues par le droit de l'Union étant abrogées."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Suppression des ~200 petites taxes improductives et comportementales",
        "nature": "Souplesse libérale",
        "base": "Choc de simplification fiscale (rapport IGF/Cour des comptes)",
        "texte": (
            "Sont intégralement abrogées toutes les taxes sectorielles, comportementales, droits de timbre et taxes à faible rendement "
            "(notamment taxes sur les boissons sucrées, taxes sur les véhicules de société, taxe sur les conventions d'assurance hors loi de finances, "
            "droits de timbre administratifs et judiciaires, redevances affectées à des opérateurs ou fonds divers)."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Code des douanes de l'Union (application directe)",
        "nature": "UE",
        "base": "Règlement (UE) n° 952/2013 (CDU)",
        "texte": (
            "Les droits de douane et formalités douanières aux frontières extérieures de l'Union européenne sont directement régis par le Code des douanes de l'Union."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Liberté des dons et mécénat sans tutelle fiscale",
        "nature": "Souplesse libérale",
        "base": "Encouragement simple à la philanthropie privée",
        "texte": (
            "Les dons consentis par les particuliers ou les entreprises à des organismes d'intérêt général reconnus ouvrent droit à une déduction simple de l'assiette imposable "
            "dans la limite de 10 % du revenu ou bénéfice imposable."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Transparence absolue de la dépense fiscale",
        "nature": "Constitution",
        "base": "Art. 14 & 15 DDHC",
        "texte": (
            "L'État publie chaque année en données ouvertes la liste exhaustive de tous les impôts perçus, leur rendement exact, leur coût de collecte et leur affectation budgétaire."
        ),
    },
    {
        "num": 46,
        "livre": "Livre IV — Fiscalité locale autonome et fin des petites taxes",
        "titre": "Interdiction des taxes affectées hors budget général",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution ; LOLF",
        "texte": (
            "Toute recette fiscale est versée au budget général de l'État ou aux budgets des collectivités territoriales ; "
            "l'affectation directe de taxes à des agences, fonds ou organismes tiers est interdite."
        ),
    },

    # =========================================================================
    # LIVRE V — PROCÉDURES FISCALES, GARANTIES DU CONTRIBUABLE ET TRANSITION (47-60)
    # =========================================================================
    {
        "num": 47,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Présomption de bonne foi et droit à l'erreur",
        "nature": "Constitution + Souplesse",
        "base": "Art. 16 DDHC ; Relation de confiance contribuable / administration",
        "texte": (
            "Le contribuable est présumé de bonne foi. Toute première erreur déclarative commise de bonne foi et régularisée spontanément ou dans les trente jours d'une demande "
            "n'entraîne aucune pénalité ni majoration, et les intérêts de retard sont réduits de moitié."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Rescrit fiscal opposable en trente jours (silence vaut accord)",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique maximale pour les entreprises et particuliers",
        "texte": (
            "Tout contribuable peut interroger l'administration fiscale par voie électronique sur l'application d'une règle fiscale à sa situation précise. "
            "L'administration répond dans un délai maximal de trente jours ; à défaut de réponse dans ce délai, l'interprétation exposée de bonne foi par le contribuable est réputée approuvée "
            "et pleinement opposable à l'administration, qui ne peut procéder à aucun rehaussement ultérieur."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Opposabilité unilatérale de la doctrine administrative",
        "nature": "Constitution",
        "base": "Art. 16 DDHC (garantie contre les changements de doctrine)",
        "texte": (
            "Le contribuable peut toujours opposer à l'administration la doctrine fiscale publiée en vigueur au jour de l'opération ; "
            "en revanche, aucune circulaire ou instruction fiscale (BOFiP) ne peut créer une obligation ou une imposition non expressément prévue par la loi."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Prescription fiscale unifiée à trois ans",
        "nature": "Souplesse libérale",
        "base": "Fin des délais de reprise dérogatoires jusqu'à 10 ans",
        "texte": (
            "Le droit de reprise de l'administration fiscale s'exerce jusqu'à la fin de la troisième année suivant celle au titre de laquelle l'imposition est due, "
            "sauf en cas d'activité occulte ou de fraude pénale caractérisée où le délai est porté à six ans."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Contrôle fiscal contradictoire et plafonné à trois mois pour les PME",
        "nature": "Constitution + Souplesse",
        "base": "Art. 16 DDHC (droits de la défense)",
        "texte": (
            "Toute vérification de comptabilité ou examen fiscal fait l'objet d'un avis préalable précisant les années contrôlées et le droit de se faire assister d'un conseil. "
            "La vérification sur place des entreprises réalisant moins de dix millions d'euros de chiffre d'affaires ne peut excéder trois mois. "
            "La charge de la preuve de toute rectification incombe à l'administration fiscale."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Sursis de paiement de plein droit et encadrement des saisies (SATD)",
        "nature": "Constitution",
        "base": "Art. 16 & 17 DDHC (droit au recours effectif et propriété)",
        "texte": (
            "La réclamation contentieuse assortie d'une demande de sursis de paiement suspend de plein droit le recouvrement des impositions contestées jusqu'à la décision du juge, "
            "sans obligation de constituer une garantie financière confiscatoire en dessous de 100 000 euros. "
            "Aucune saisie administrative à tiers détenteur (SATD) sur un compte bancaire ne peut intervenir sans mise en demeure préalable restée infructueuse pendant quinze jours."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Protection de la vie privée et interdiction de la surveillance fiscale généralisée",
        "nature": "Constitution",
        "base": "Art. 2 DDHC (vie privée) ; Fin du fichage généralisé des réseaux sociaux",
        "texte": (
            "Toute visite domiciliaire ou saisie informatique fiscale requiert une autorisation préalable motivée du juge des libertés et de la détention. "
            "La collecte automatisée et indifférenciée des données publiées sur les réseaux sociaux ou des relevés bancaires de contribuables ne faisant l'objet d'aucun indice de fraude est interdite."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Coopération administrative fiscale européenne (Directive DAC)",
        "nature": "UE",
        "base": "Art. 1er & 8 dir. 2011/16/UE (DAC)",
        "texte": (
            "L'administration fiscale assure l'échange d'informations et la coopération administrative avec les autres États membres de l'Union européenne "
            "dans le strict périmètre obligatoire de la directive 2011/16/UE et de ses modifications en vigueur, sans obligation déclarative nationale excédant le droit de l'Union."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Sanctions fiscales proportionnées et fin du cumul disproportionné",
        "nature": "Constitution",
        "base": "Art. 8 DDHC (proportionnalité des peines)",
        "texte": (
            "Tout retard de paiement non excusé donne lieu à un intérêt de retard égal au taux légal et à une majoration de 10 %. "
            "La majoration de 40 % ne s'applique qu'en cas de manquement délibéré prouvé par l'administration, et de 80 % uniquement pour manœuvres frauduleuses caractérisées. "
            "Le cumul des sanctions fiscales et pénales ne peut jamais excéder le maximum légal le plus élevé."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Unification du juge de l'impôt et délai de jugement",
        "nature": "Constitution",
        "base": "Art. 16 DDHC",
        "texte": (
            "Le contribuable dispose d'un recours juridictionnel effectif contre toute décision de rejet de réclamation ou de sanction fiscale ; "
            "les frais d'avocat et d'expertise du contribuable ayant obtenu gain de cause sont intégralement remboursés par l'État."
        ),
    },
    {
        "num": 57,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Médiation fiscale et transaction ouverte",
        "nature": "Souplesse libérale",
        "base": "Règlement rapide des litiges",
        "texte": (
            "L'administration et le contribuable peuvent à tout moment conclure une transaction sur les pénalités ou recourir à un médiateur indépendant."
        ),
    },
    {
        "num": 58,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Non-rétroactivité et sécurité des régimes pluriannuels en cours",
        "nature": "Constitution",
        "base": "Art. 4 & 16 DDHC",
        "texte": (
            "Les rescrits, agréments, déficits reportables et engagements pluriannuels valablement souscrits avant l'entrée en vigueur du présent code "
            "produisent intégralement leurs effets jusqu'à leur terme."
        ),
    },
    {
        "num": 59,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Abrogation intégrale du CGI, de ses 4 Annexes et du LPF (5 176 articles)",
        "nature": "Codification",
        "base": "Abrogation CGI (2 030) + Annexes I-IV (2 331) + LPF (815) = 5 176 articles",
        "texte": (
            "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 5 176 articles du Code général des impôts (2 030 articles), "
            "de ses annexes I à IV (2 331 articles) et du Livre des procédures fiscales (815 articles), ainsi que toutes dispositions réglementaires contraires."
        ),
    },
    {
        "num": 60,
        "livre": "Livre V — Procédures fiscales, garanties du contribuable et transition",
        "titre": "Entrée en vigueur en loi de finances",
        "nature": "Codification",
        "base": "Art. 34 Constitution (adoption par loi de finances sans révision constitutionnelle)",
        "texte": (
            "Le présent code relève intégralement du domaine de la loi ordinaire et des lois de finances et entre en vigueur au 1er janvier suivant sa promulgation."
        ),
    },
]
