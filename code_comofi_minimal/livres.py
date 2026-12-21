# -*- coding: utf-8 -*-
"""
Code monétaire et financier (COMOFI) minimal (V2.2 — 62 articles, 5 Livres).
Remplace les 5 171 articles (909 380 mots) du COMOFI en vigueur.
100 % compatible avec le socle UE (2013/36 CRD, 2014/65 MiFID II, 2015/2366 DSP2,
2014/49 DGSD, Règl. 2023/1114 MiCA, Règl. 2024/1624 AMLR)
et 100 % adoptable par simple loi ordinaire (Art. 2, 4, 8, 14, 16, 17 DDHC ; Art. 34 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — MONNAIE, LIBERTÉ DES PAIEMENTS ET DROIT AU COMPTE (1-12)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Unité monétaire et liberté financière",
        "nature": "Constitution + UE",
        "base": "Art. 128 TFUE ; Art. 4 & 17 DDHC",
        "texte": (
            "La monnaie de la France est l'euro, conformément aux traités de l'Union européenne. "
            "L'accès aux services bancaires, de paiement, d'épargne, de financement et d'investissement ainsi que la libre circulation des capitaux "
            "s'exercent librement dans le strict cadre du droit de l'Union européenne et des articles 4 et 17 de la Déclaration des droits de l'homme et du citoyen."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Liberté des paiements en espèces jusqu'au plafond européen de 10 000 €",
        "nature": "UE + Souplesse",
        "base": "Art. 80 règlement (UE) 2024/1624 (AMLR) ; Abrogation du plafond national de 1 000 €",
        "texte": (
            (
                "Conformément au règlement (UE) 2024/1624, les paiements en espèces effectués dans le cadre de transactions commerciales sont libres jusqu'au plafond européen unique de 10 000 euros (sans limitation entre particuliers agissant hors activité professionnelle). "
                "Les plafonds nationaux antérieurs de 1 000 euros et 3 000 euros ainsi que les restrictions nationales sur le paiement des salaires en espèces sont abrogés. "
                "Le professionnel qui effectue ou accepte un paiement en espèces au-delà de ce plafond est passible d'une amende administrative dont le montant ne peut excéder 5 % des sommes payées en méconnaissance du plafond, prononcée, après une procédure contradictoire, par l'administration des douanes ou par l'autorité administrative chargée de la concurrence et de la consommation, dont les agents habilités constatent les manquements. "
                "Jusqu'à la date d'application du règlement (UE) 2024/1624, le plafond de 10 000 euros s'applique en vertu du présent article."
            )
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Services de paiement et concurrence des fintechs (DSP2)",
        "nature": "UE",
        "base": "Art. 1er, 5 & 11 dir. (UE) 2015/2366 (DSP2)",
        "texte": (
            "La fourniture de services de paiement et de monnaie électronique est ouverte en libre concurrence aux établissements de crédit, établissements de paiement "
            "et établissements de monnaie électronique agréés en France ou dans tout État membre de l'Union européenne en application de la directive (UE) 2015/2366 (DSP2), "
            "sans exigence nationale supplémentaire."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Open banking : accès libre aux comptes et initiation de paiement",
        "nature": "UE",
        "base": "Art. 66 & 67 dir. (UE) 2015/2366 (DSP2)",
        "texte": (
            "Tout utilisateur de services de paiement a le droit de recourir à un prestataire de services d'initiation de paiement ou d'information sur les comptes agréé. "
            "Les banques gestionnaires de comptes fournissent un accès technique sécurisé, gratuit et non discriminatoire à ces prestataires conformément aux articles 66 et 67 de la directive (UE) 2015/2366."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Authentification forte et remboursement des opérations non autorisées",
        "nature": "UE",
        "base": "Art. 73 & 97 dir. (UE) 2015/2366 (DSP2)",
        "texte": (
            "Les prestataires appliquent une authentification forte du client pour les opérations électroniques sensibles et remboursent immédiatement "
            "toute opération de paiement non autorisée, sauf fraude ou négligence grave prouvée du payeur, conformément à la directive (UE) 2015/2366."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Virements instantanés SEPA sans surcoût (application directe)",
        "nature": "UE",
        "base": "Règlement (UE) 2024/886 (Virements instantanés SEPA)",
        "texte": (
            "Les virements instantanés en euros sont fournis en temps réel vingt-quatre heures sur vingt-quatre à un tarif n'excédant pas celui d'un virement ordinaire, "
            "en application directe du règlement (UE) 2024/886."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Droit au compte de base (Dir. 2014/92/UE)",
        "nature": "UE",
        "base": "Art. 16 dir. 2014/92/UE (Comptes de paiement)",
        "texte": (
            "Tout résident régulier de l'Union européenne a droit à l'ouverture et à l'utilisation d'un compte de paiement assorti de prestations de base, "
            "la Banque de France désignant dans les vingt-quatre heures un établissement en cas de refus, conformément à la directive 2014/92/UE."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Interdiction de la débancarisation arbitraire ou idéologique",
        "nature": "Constitution + Souplesse",
        "base": "Art. 4 & 11 DDHC ; Sécurité des particuliers et entreprises",
        "texte": (
            "Un établissement bancaire ne peut résilier une convention de compte bancaire sans respecter un préavis écrit de deux mois "
            "ni fonder un refus ou une clôture sur les opinions politiques, religieuses ou l'activité économique licite du titulaire."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Mobilité bancaire gratuite et rapide",
        "nature": "UE",
        "base": "Art. 10 dir. 2014/92/UE",
        "texte": (
            "Tout client peut changer gratuitement d'établissement bancaire ; la nouvelle banque assure le transfert automatisé des domiciliations de virements et prélèvements "
            "dans un délai maximal de dix jours ouvrables."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Liberté tarifaire bancaire et transparence des frais",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Fin du plafonnement réglementaire des commissions hors compte de base",
        "texte": (
            "Les tarifs des services bancaires sont librement fixés par chaque établissement, sous réserve d'une publication claire et comparable en données ouvertes "
            "et d'un relevé annuel récapitulatif gratuit."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Instruments de paiement contractuels et chèques simplifiés",
        "nature": "Souplesse libérale",
        "base": "Dépénalisation des incidents de paiement de bonne foi",
        "texte": (
            (
                "Nul n'est tenu d'émettre ou d'accepter un chèque ou un effet de commerce. "
                "La lettre de change et le billet à ordre sont régis par l'article 31 du Code de commerce minimal ; "
                "le chèque demeure régi par les dispositions prises pour l'application de la convention de Genève du 19 mars 1931. "
                "Les sanctions pénales automatiques et fichiers administratifs punitifs d'interdiction bancaire pour incident involontaire régularisé sont abrogés."
            )
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Monnaie, liberté des paiements et droit au compte",
        "titre": "Cours légal et garantie du libre usage des espèces",
        "nature": "Constitution",
        "base": "Art. 128 TFUE ; Règl. (CE) n° 974/98 ; Art. 2 & 17 DDHC",
        "texte": (
            "Les billets et pièces en euros ont cours légal conformément à l'article 128 du traité sur le fonctionnement de l'Union européenne et au règlement (CE) n° 974/98. "
            "Nul ne peut être contraint par la loi ou le règlement national d'utiliser un moyen de paiement numérique. "
            "Tout professionnel vendant des biens ou services à des consommateurs accepte le paiement en espèces dans la limite de l'article 2, sauf motif légitime tiré de la sécurité."
        ),
    },

    # =========================================================================
    # LIVRE II — BANQUES, CRÉDIT LIBRE ET FIN DES MONOPOLES D'ÉPARGNE (13-24)
    # =========================================================================
    {
        "num": 13,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Agrément bancaire, passeport européen et règles prudentielles (CRD/CRR)",
        "nature": "UE",
        "base": "Art. 8, 17 & 33 dir. 2013/36/UE (CRD) ; Règlement (UE) n° 575/2013 (CRR)",
        "texte": (
            "L'accès à l'activité d'établissement de crédit (réception de dépôts du public et octroi de crédits), le passeport européen en libre établissement ou libre prestation de services, "
            "la gouvernance et la surveillance prudentielle sont régis par la directive 2013/36/UE (CRD) et, en application directe, par le règlement (UE) n° 575/2013 (CRR), "
            "sans exigence de fonds propres ou ratio national supplémentaire."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Garantie harmonisée des dépôts bancaires de 100 000 € (DGSD)",
        "nature": "UE",
        "base": "Art. 6 & 8 dir. 2014/49/UE (DGSD)",
        "texte": (
            "Conformément à la directive 2014/49/UE, les dépôts bancaires sont garantis à hauteur de 100 000 euros par déposant et par établissement de crédit "
            "par un système de garantie des dépôts financé par les banques, assurant le remboursement effectif dans un délai maximal de sept jours ouvrables en cas de défaillance."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Redressement et résolution bancaires (BRRD / MRU)",
        "nature": "UE",
        "base": "Dir. 2014/59/UE (BRRD) ; Règlement (UE) n° 806/2014 (MRU)",
        "texte": (
            "La prévention et la résolution des défaillances bancaires s'effectuent conformément à la directive 2014/59/UE et au règlement (UE) n° 806/2014, "
            "en appliquant le renflouement interne (bail-in) afin de protéger les contribuables contre tout sauvetage public."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Fin du monopole bancaire absolu sur le crédit aux entreprises",
        "nature": "Souplesse libérale",
        "base": "Financement de l'économie réelle ; Ouverture au crédit privé et prêts inter-entreprises",
        "texte": (
            "Le monopole bancaire porte exclusivement sur la réception de dépôts remboursables du public au sens de la directive 2013/36/UE. "
            "L'octroi de prêts aux entreprises par des fonds de dette privée, des investisseurs professionnels, des plateformes de financement participatif (règlement 2020/1503) "
            "ou d'autres entreprises (prêts inter-entreprises) est libre sans plafond de durée ni condition de lien économique étroit."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Liberté des taux d'intérêt et encadrement du crédit à la consommation (CCD2)",
        "nature": "UE + Souplesse",
        "base": "Dir. (UE) 2023/2225 (CCD2) ; Art. 4 DDHC",
        "texte": (
            (
                "I. "
                "— Les taux d'intérêt sont librement convenus, sous réserve de l'indication du TAEG et du contrôle judiciaire de l'abus de faiblesse et du taux manifestement abusif. "
                "II. "
                "— Pour les contrats relevant de la directive (UE) 2023/2225, le TAEG ne peut excéder de plus d'un tiers le taux effectif moyen pratiqué au trimestre précédent pour la même catégorie de crédit, publié par la Banque de France. "
                "Les perceptions excessives sont imputées ou restituées dans les conditions de l'article 57 du Code de la consommation minimal. "
                "III. "
                "— Le plafonnement prévu au II ne s'applique ni aux crédits aux personnes morales ou aux professionnels, ni aux crédits immobiliers."
            )
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Suppression des normes HCSF sur le crédit immobilier et autorité macroprudentielle UE",
        "nature": "UE + Souplesse",
        "base": "Art. 136 dir. 2013/36/UE ; Art. 458 règl. (UE) n° 575/2013 ; Rec. CERS/2011/3",
        "texte": (
            "Les décisions du Haut Conseil de stabilité financière plafonnant le taux d'effort et la durée des crédits immobiliers sont abrogées. "
            "Le Haut Conseil demeure l'autorité macroprudentielle désignée au sens de l'article 136 de la directive 2013/36/UE, de l'article 458 du règlement (UE) n° 575/2013 et de la recommandation CERS/2011/3. "
            "Il peut adopter, par décision motivée, temporaire, proportionnée et révisée au moins annuellement, les seules mesures prévues par ces actes."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Fin du monopole de centralisation du Livret A à la Caisse des Dépôts",
        "nature": "Souplesse libérale",
        "base": "Liberté de l'épargne bancaire ; Fin de la fixation ministérielle des taux d'épargne",
        "texte": (
            "L'obligation de centralisation des encours du Livret A, du LDDS et du LEP auprès de la Caisse des dépôts et consignations ainsi que la fixation administrative de leur taux de rémunération sont abrogées. "
            "Chaque banque propose librement des comptes d'épargne liquides au taux de marché, l'exonération fiscale éventuelle d'un plafond d'épargne populaire relevant exclusivement de la loi de finances."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Fin de la détention obligatoire d'associations agréées pour les IOBSP et CIF",
        "nature": "Souplesse libérale",
        "base": "Cohérence Code des assurances minimal ; Suppression surtransposition 2021",
        "texte": (
            "L'obligation d'adhésion payante des intermédiaires en opérations de banque (IOBSP) et conseillers en investissements financiers (CIF) à une association professionnelle agréée est abrogée. "
            "L'immatriculation électronique unique auprès de l'ORIAS suffit."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Banques publiques : recentrage et fin des distorsions de concurrence",
        "nature": "UE + Souplesse",
        "base": "Art. 107 TFUE (aides d'État) ; Transparence Bpifrance / CDC",
        "texte": (
            "Les interventions financières de Bpifrance et de la Caisse des dépôts et consignations s'exercent aux conditions de l'investisseur privé avisé en économie de marché, "
            "toute aide publique ou garantie d'État devant être explicitement votée en loi de finances et publiée en données ouvertes."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Financement participatif (crowdfunding) : règlement UE direct",
        "nature": "UE",
        "base": "Règlement (UE) 2020/1503 (ECSP)",
        "texte": (
            "Les prestataires européens de services de financement participatif (prêt et investissement en titres) sont directement régis par le règlement (UE) 2020/1503."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Titrisation et mobilisation de créances (Règl. UE direct)",
        "nature": "UE",
        "base": "Règlement (UE) 2017/2402 (Titrisation STS)",
        "texte": (
            "Les opérations de titrisation et de cession de créances professionnelles sont régies directement par le règlement (UE) 2017/2402 et par la liberté contractuelle, "
            "avec opposabilité immédiate par bordereau électronique."
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Banques, crédit libre et fin des monopoles d'épargne",
        "titre": "Surendettement simplifié",
        "nature": "Souplesse libérale",
        "base": "Effacement rapide et responsabilisation",
        "texte": (
            "Le traitement du surendettement des particuliers de bonne foi privilégie la renégociation amiable ou, en cas de situation irrémédiablement compromise, "
            "un rétablissement personnel judiciaire rapide sans tutelle administrative prolongée."
        ),
    },

    # =========================================================================
    # LIVRE III — MARCHÉS FINANCIERS, ÉPARGNE ET CRYPTO-ACTIFS (25-36)
    # =========================================================================
    {
        "num": 25,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Marchés d'instruments financiers et services d'investissement (MiFID II)",
        "nature": "UE",
        "base": "Art. 5, 24 & 27 dir. 2014/65/UE (MiFID II) ; Règlement MiFIR (UE) n° 600/2014",
        "texte": (
            "La fourniture de services d'investissement, l'exploitation de marchés réglementés et de systèmes multilatéraux de négociation, "
            "la transparence pré- et post-négociation ainsi que l'obligation de meilleure exécution sont régies exclusivement par la directive 2014/65/UE (MiFID II) "
            "et le règlement (UE) n° 600/2014 (MiFIR), sans règle nationale additionnelle."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Offres au public, prospectus et abus de marché (règlements UE directs)",
        "nature": "UE",
        "base": "Règlements (UE) 2017/1129 (Prospectus / Listing Act) & n° 596/2014 (MAR)",
        "texte": (
            "Les offres au public de titres financiers, les exemptions de prospectus pour les PME (Listing Act) et la prévention des abus de marché "
            "(opérations d'initiés et manipulations de marché) sont directement régis par les règlements européens en vigueur."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Gestion d'actifs : OPCVM, AIFM et fonds européens (ELTIF)",
        "nature": "UE",
        "base": "Dir. 2009/65/CE (OPCVM) ; Dir. 2011/61/UE (AIFM) ; Règl. (UE) 2015/760 (ELTIF 2.0)",
        "texte": (
            "Les organismes de placement collectif en valeurs mobilières (OPCVM), les fonds d'investissement alternatifs (FIA) et les fonds européens d'investissement à long terme (ELTIF) "
            "sont régis exclusivement par les directives et règlements européens applicables, avec passeport de commercialisation libre dans toute l'Union."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Infrastructures de marché et résilience numérique (EMIR, CSDR, DORA)",
        "nature": "UE",
        "base": "Règlements (UE) 648/2012 (EMIR), 909/2014 (CSDR) & 2022/2554 (DORA)",
        "texte": (
            "La compensation des dérivés, le règlement-livraison des titres (y compris sur technologie de registre distribué — règlement pilote DLT 2022/858) "
            "et la résilience opérationnelle numérique du secteur financier sont directement régis par les règlements EMIR, CSDR et DORA."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Crypto-actifs au strict socle MiCA et abrogation du PSAN renforcé",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2023/1114 (MiCA) ; Fin de la surtransposition française PSAN",
        "texte": (
            "L'émission, l'offre au public, l'admission à la négociation de crypto-actifs (jetons se référant à un ou des actifs, jetons de monnaie électronique et autres crypto-actifs) "
            "ainsi que l'agrément des prestataires de services sur crypto-actifs (PSCA) sont exclusivement régis par le règlement (UE) 2023/1114 (MiCA). "
            "Le régime national antérieur de PSAN renforcé et toute restriction nationale spécifique sur la publicité ou la détention de crypto-actifs sont abrogés."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Garantie de l'auto-conservation (self-custody) et de la finance décentralisée",
        "nature": "Constitution + UE",
        "base": "Art. 17 DDHC ; Considérant 22 & 83 Règl. (UE) 2023/1114 (MiCA)",
        "texte": (
            "Conformément à l'article 17 de la Déclaration des droits de l'homme et du citoyen et au champ du règlement (UE) 2023/1114, "
            "toute personne est libre de détenir, transférer et conserver directement ses crypto-actifs sur un portefeuille auto-hébergé (self-custody) "
            "et d'utiliser des protocoles logiciels entièrement décentralisés sans intermédiaire, sans autorisation ni déclaration préalable."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Abrogation de la taxe française sur les transactions financières (TTF)",
        "nature": "Souplesse libérale",
        "base": "Compétitivité de la place financière de Paris",
        "texte": (
            "La taxe nationale sur les acquisitions de titres de capital (taxe sur les transactions financières) et la taxe sur les opérations à haute fréquence sont abrogées."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Plan d'épargne en actions (PEA) sans plafond rigide et ouvert au monde",
        "nature": "Souplesse libérale",
        "base": "Démocratisation de l'actionnariat individuel",
        "texte": (
            (
                "Les particuliers peuvent investir librement en actions, ETF et obligations d'entreprises dans le cadre fiscal simplifié du Code général des impôts minimal, sans limitation géographique artificielle au seul territoire national. "
                "Les plans d'épargne en actions ouverts avant l'entrée en vigueur du présent code conservent leur régime jusqu'à leur clôture."
            )
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Dématérialisation et tokenisation des titres financiers",
        "nature": "Souplesse libérale",
        "base": "Innovation financière ; Inscription libre sur registre distribué (blockchain)",
        "texte": (
            "Tout titre financier (actions, obligations, parts de fonds) peut librement être émis, inscrit et transféré sur un dispositif d'enregistrement électronique partagé (blockchain) "
            "avec la même valeur juridique qu'une inscription en compte-titres classique."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Offres publiques d'acquisition (OPA) au strict socle UE",
        "nature": "UE",
        "base": "Dir. 2004/25/CE (OPA)",
        "texte": (
            "Les offres publiques d'acquisition sont régies par la directive 2004/25/CE (seuil de déclenchement de 30 %, protection des minoritaires et retrait obligatoire à 90 %), "
            "les dispositifs anti-OPA protectionnistes imposés par décret étant abrogés."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Finance durable : strict périmètre UE (SFDR) sans labels nationaux obligatoires",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2019/2088 (SFDR) ; Suppression des obligations nationales ISR/Greenfin",
        "texte": (
            "Les obligations de transparence en matière de durabilité relèvent exclusivement du règlement (UE) 2019/2088, "
            "aucune contrainte d'allocation sectorielle ou d'exclusion idéologique (notamment défense ou nucléaire) ne pouvant être imposée par l'État."
        ),
    },
    {
        "num": 36,
        "livre": "Livre III — Marchés financiers, épargne et crypto-actifs",
        "titre": "Arbitrage et médiation financière libres",
        "nature": "Souplesse libérale",
        "base": "Résolution rapide des litiges financiers",
        "texte": (
            "Les litiges entre investisseurs professionnels et établissements financiers peuvent être librement soumis à l'arbitrage ou à la médiation."
        ),
    },

    # =========================================================================
    # LIVRE IV — LCB-FT (AMLR) PROPORTIONNÉE ET PROTECTION DES LIBERTÉS (37-46)
    # =========================================================================
    {
        "num": 37,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Lutte anti-blanchiment au strict socle européen (Règl. AMLR 2024/1624)",
        "nature": "UE",
        "base": "Art. 1er, 20 & 69 règlement (UE) 2024/1624 (AMLR) ; Règl. AMLA (UE) 2024/1620",
        "texte": (
            (
                "Les obligations de vigilance à l'égard de la clientèle fondées sur une approche par les risques, l'identification des bénéficiaires effectifs, la déclaration des opérations suspectes auprès de la cellule de renseignement financier (TRACFIN) et la coopération avec l'Autorité européenne AMLA sont directement régies par le règlement (UE) 2024/1624 (AMLR), sans surcouche administrative nationale. "
                "Toute société ou entité tenue de déclarer ses bénéficiaires effectifs au registre national en application du règlement (UE) 2024/1624, y compris les sociétés civiles immobilières, qui omet cette déclaration ou fournit des informations inexactes ou incomplètes peut faire l'objet d'une injonction sous astreinte prononcée par le président du tribunal compétent, ainsi que d'une amende administrative plafonnée à 7 500 euros pour une personne physique et à 37 500 euros pour une personne morale, prononcée par le représentant de l'État dans le département après mise en demeure restée sans effet et susceptible de recours de pleine juridiction. "
                "Jusqu'à la date d'application du règlement (UE) 2024/1624, les dispositions antérieures de lutte contre le blanchiment et le financement du terrorisme demeurent applicables."
            )
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Protection du secret bancaire et de la vie privée financière",
        "nature": "Constitution",
        "base": "Art. 2 & 16 DDHC ; CJUE registre bénéficiaires effectifs (C-37/20)",
        "texte": (
            (
                (
                    "Les données bancaires et patrimoniales sont couvertes par le secret professionnel. "
                    "Hors le strict périmètre du règlement (UE) 2024/1624, de la directive 2011/16/UE et des conventions fiscales internationales, les contrôles de l'ACPR et de l'AMF, et les demandes portant sur une personne ou une opération identifiée prévues par le Code général des impôts minimal ou par un autre code minimal, aucune communication de données bancaires ne peut être exigée sans réquisition motivée de l'autorité judiciaire. "
                    "L'accès au registre des bénéficiaires effectifs est limité aux autorités compétentes et aux personnes justifiant d'un intérêt légitime conformément à la jurisprudence de la CJUE."
                )
            )
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Encadrement du gel des avoirs",
        "nature": "Constitution + UE",
        "base": "Art. 215 TFUE ; Art. 16 & 17 DDHC",
        "texte": (
            "I. — Les gels résultant d'actes de l'Union adoptés sur le fondement de l'article 215 du traité sur le fonctionnement de l'Union européenne s'appliquent directement. "
            "Les dérogations humanitaires et pour besoins essentiels sont accordées par l'autorité nationale compétente dans les conditions prévues par ces actes. "
            "II. — Toute mesure nationale de gel est motivée et notifiée, sauf si la notification compromet l'objectif de la mesure ; elle l'est alors dans les plus brefs délais. "
            "Elle est prise pour six mois au plus, renouvelables, et peut faire l'objet d'un référé-liberté devant le juge administratif. Elle préserve les sommes nécessaires aux besoins courants et aux frais de défense."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Vigilance proportionnée et fin des blocages bancaires abusifs",
        "nature": "Souplesse libérale",
        "base": "Approche par les risques AMLR ; Protection des PME et particuliers",
        "texte": (
            "Hors suspension décidée par TRACFIN en application du droit de l'Union, mesure de gel ou décision judiciaire, "
            "un établissement ne peut retenir des fonds au-delà de cinq jours ouvrables au seul titre de ses obligations de vigilance."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Liberté des investissements étrangers hors défense et sécurité nationale",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2019/452 (Filtrage IDE) ; Art. 63 TFUE",
        "texte": (
            (
                "Les relations financières entre la France et l'étranger sont libres. "
                "Le filtrage préalable porte sur les secteurs et facteurs mentionnés à l'article 4 du règlement (UE) 2019/452. "
                "L'instruction s'achève dans un délai de trente jours, suspendu pendant la mise en œuvre du mécanisme de coopération prévu aux articles 6 et 7 dudit règlement. "
                "À l'expiration de ce délai, le silence vaut accord, sauf pour les entreprises relevant de l'article 23 du Code de la défense minimal."
            )
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Traçabilité des transferts de fonds (application directe UE)",
        "nature": "UE",
        "base": "Règlement (UE) 2023/1113 (TFR)",
        "texte": (
            "Les informations accompagnant les transferts de fonds et de crypto-actifs entre prestataires réglementés sont directement régies par le règlement (UE) 2023/1113."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Déclaration d'argent liquide aux frontières extérieures de l'UE",
        "nature": "UE",
        "base": "Règlement (UE) 2018/1672 (10 000 € aux frontières extérieures)",
        "texte": (
            (
                "Les déclarations douanières d'argent liquide égal ou supérieur à 10 000 euros aux frontières extérieures de l'Union européenne sont directement régies par le règlement (UE) 2018/1672. "
                "La retenue temporaire d'argent liquide et les recours contre celle-ci sont régis par l'article 15 du Code des douanes minimal."
            )
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Lutte contre la fraude aux paiements et coopération judiciaire",
        "nature": "UE",
        "base": "Dir. (UE) 2019/713 (Fraude moyens de paiement)",
        "texte": (
            "La contrefaçon de monnaie, la fraude informatique aux moyens de paiement et le blanchiment caractérisé sont poursuivis par l'autorité judiciaire conformément au droit pénal et à la directive (UE) 2019/713."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Responsabilité proportionnée des prestataires en cas de fraude",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique des opérateurs conformes",
        "texte": (
            "Un établissement financier ayant respecté les diligences objectives du règlement (UE) 2024/1624 ne peut être sanctionné pour ne pas avoir détecté une fraude dissimulée par des tiers, "
            "sans préjudice des obligations de remboursement et de responsabilité envers l'utilisateur de services de paiement prévues par le droit de l'Union."
        ),
    },
    {
        "num": 46,
        "livre": "Livre IV — LCB-FT (AMLR) proportionnée et protection des libertés",
        "titre": "Suppression des fichiers bancaires redondants",
        "nature": "Constitution + Souplesse",
        "base": "Art. 2 DDHC (minimisation des données / RGPD)",
        "texte": (
            "Les fichiers centralisés nationaux non exigés par le droit de l'Union européenne sont supprimés ou fusionnés dans le strict respect du RGPD."
        ),
    },

    # =========================================================================
    # LIVRE V — RÉGULATEURS RECENTRÉS, BANQUE DE FRANCE ET TRANSITION (47-60)
    # =========================================================================
    {
        "num": 47,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Indépendance de la Banque de France au sein du SEBC",
        "nature": "UE",
        "base": "Art. 130 TFUE (indépendance des banques centrales)",
        "texte": (
            "La Banque de France participe à l'accomplissement des missions du Système européen de banques centrales dans le respect absolu de son indépendance "
            "garantie par l'article 130 du traité sur le fonctionnement de l'Union européenne."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "ACPR et AMF recentrées sur leurs seules missions européennes",
        "nature": "UE + Souplesse",
        "base": "Dir. 2013/36/UE (CRD) ; Dir. 2014/65/UE (MiFID II) ; Règl. MiCA",
        "texte": (
            (
                "L'Autorité de contrôle prudentiel et de résolution (ACPR) et l'Autorité des marchés financiers (AMF) exercent de manière indépendante les seules missions d'agrément, de supervision prudentielle et de surveillance des marchés requises par le droit de l'Union européenne ou expressément confiées par la loi, en coopération avec la BCE (MSU), l'ABE et l'AEMF (ESMA). "
                "Les comités consultatifs redondants (CCSF, CCLR) sont supprimés."
            )
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Rescrit réglementaire ACPR/AMF en trente jours et bac à sable fintech",
        "nature": "Souplesse libérale",
        "base": "Compétitivité fintech & sécurité juridique",
        "texte": (
            "Le rescrit est rendu dans un délai de trente jours. À défaut de réponse, aucune sanction ne peut être prononcée pour les faits antérieurs conformes à la qualification exposée de bonne foi. "
            "Le silence ne vaut pas délivrance d'un agrément ou d'une autorisation requis par le droit de l'Union."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Séparation stricte poursuite / jugement et droit au recours effectif",
        "nature": "Constitution",
        "base": "Art. 16 DDHC (impartialité et recours juridictionnel)",
        "texte": (
            "Toute procédure de sanction devant l'ACPR ou l'AMF respecte la séparation stricte entre les fonctions d'enquête/poursuite et la commission des sanctions, "
            "le principe du contradictoire et le droit au recours de pleine juridiction devant le juge compétent."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Sanctions proportionnées et dépénalisation des manquements formels",
        "nature": "Constitution + Souplesse",
        "base": "Art. 8 DDHC ; Fin du cumul pénal/administratif disproportionné",
        "texte": (
            (
                "Les sanctions de l'ACPR et de l'AMF sont proportionnées à la gravité du manquement, au profit tiré et au préjudice causé, dans la limite des maxima fixés par les règlements de l'Union et par les dispositions nationales que l'article 62 maintient en vigueur, le cumul de poursuites pénales et administratives pour les mêmes faits étant exclu conformément au principe ne bis in idem. "
                "Les délits pénaux attachés aux manquements purement formels ou déclaratifs sont abrogés."
            )
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Contributions de supervision plafonnées aux coûts réels et consentement à l'impôt",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Les contributions perçues par l'ACPR et l'AMF couvrent exclusivement leurs coûts administratifs effectifs de supervision, "
            "publiés annuellement en données ouvertes. Leur assiette, leurs taux et leurs modalités de recouvrement demeurent ceux des articles L. 612-20 et L. 621-5-3 du code monétaire et financier antérieur, dans leur rédaction en vigueur à la date d'entrée en vigueur du présent code ; ces taux ne peuvent être relevés que par une loi de finances. Aucune taxe financière ou prélèvement parafiscal ne peut être levé hors d'une loi de finances."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Fin de la surcouche doctrinale (positions/recommandations non contraignantes)",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Les positions, recommandations et guides de l'ACPR ou de l'AMF sont purement indicatifs et ne peuvent jamais créer d'obligation nouvelle "
            "ni fonder une sanction en l'absence de violation directe de la loi ou d'un règlement européen. "
            "Le présent article ne fait pas obstacle à la mise en œuvre des orientations et recommandations des autorités européennes de surveillance selon le mécanisme « se conformer ou s'expliquer »."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Secret professionnel des superviseurs et coopération européenne",
        "nature": "UE",
        "base": "Art. 53 dir. 2013/36/UE (CRD)",
        "texte": (
            "Les personnels des autorités de supervision sont soumis au secret professionnel dans les conditions prévues par le droit de l'Union européenne."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Interdiction des restrictions nationales à la libre prestation financière UE",
        "nature": "UE",
        "base": "Art. 56 & 63 TFUE",
        "texte": (
            "Tout établissement bancaire, prestataire de paiement, fonds ou PSCA régulièrement agréé dans un autre État membre exerce librement en France "
            "sur simple notification de son autorité d'origine."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Non-rétroactivité et sécurité des contrats financiers en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC",
        "texte": (
            "Les contrats de prêt, livrets d'épargne, émissions obligataires et agréments bancaires ou financiers en cours à la date d'entrée en vigueur du présent code "
            "demeurent régis par leurs stipulations initiales jusqu'à leur échéance. "
            "Il en va de même des agréments, immatriculations, procédures de sanction, d'exécution et de surendettement en cours, ainsi que des droits acquis au titre de la garantie des dépôts et du droit au compte."
        ),
    },
    {
        "num": 57,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Décentralisation progressive des encours Livret A / CDC",
        "nature": "Codification",
        "base": "Stabilité financière de la transition",
        "texte": (
            "La restitution aux établissements collecteurs des encours antérieurement centralisés auprès de la Caisse des dépôts et consignations "
            "s'échelonne de manière ordonnée sur cinq ans afin de préserver la stabilité du financement des prêts en cours. "
            "Les droits des épargnants et la garantie de l'État attachée aux prêts antérieurement accordés par le fonds d'épargne sont intégralement maintenus jusqu'à leur extinction, toute nouvelle garantie de l'État relevant de la loi de finances. "
            "Un décret en Conseil d'État fixe le calendrier annuel de restitution et les modalités techniques de transfert des actifs et passifs du fonds d'épargne."
        ),
    },
    {
        "num": 58,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Clause de fermeture anti-surtransposition financière",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Aucun arrêté ministériel ou règlement général d'autorité administrative ne peut rétablir de plafonnement de taux, de quota d'épargne, "
            "de restriction aux espèces sous 10 000 euros ou de formalité excédant le présent code et le droit de l'Union européenne, sous réserve des mesures prises en application du II de l'article 17 et de l'article 18."
        ),
    },
    {
        "num": 59,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Abrogation ciblée du Code monétaire et financier antérieur",
        "nature": "Codification",
        "base": "Abrogation coordonnée du COMOFI antérieur",
        "texte": (
            "Sous réserve de l'article 62, les dispositions législatives et réglementaires du Code monétaire et financier contraires au présent code sont abrogées à la date de son entrée en vigueur."
        ),
    },
    {
        "num": 60,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Entrée en vigueur",
        "nature": "Codification",
        "base": "Art. 34 Constitution",
        "texte": (
            "Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation."
        ),
    },
    {
        "num": 61,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Transposition des directives et autorités compétentes",
        "nature": "UE",
        "base": "Art. 288 TFUE — Transposition, autorités compétentes & sanctions effectives",
        "texte": (
            "I. — Lorsque le présent code se réfère à une directive, celle-ci s'applique dans les termes des dispositions nationales qui la transposent, ainsi que de tout acte qui la modifie ou la remplace. "
            "II. — L'interdiction de toute exigence nationale additionnelle, prévue aux articles 3, 13, 25, 37 et 58, ne fait pas obstacle aux mesures strictement nécessaires à la transposition, à l'exercice des options et pouvoirs prévus par le droit de l'Union et aux exigences prudentielles individuelles décidées par l'autorité compétente. "
            "III. — L'ACPR, l'AMF, la Banque de France et le Haut Conseil de stabilité financière sont les autorités compétentes désignées dans leurs domaines respectifs. Elles prononcent des sanctions effectives, proportionnées et dissuasives."
        ),
    },
    {
        "num": 62,
        "livre": "Livre V — Régulateurs recentrés, Banque de France et transition",
        "titre": "Continuité normative, transition MiCA et codification",
        "nature": "Constitution + UE",
        "base": "Sécurité juridique — Continuité transposition, pénal financier & MiCA art. 143",
        "texte": (
            "I. — Demeurent en vigueur jusqu'à leur remplacement, dans la mesure où elles sont compatibles avec le présent code : "
            "1° les dispositions assurant la transposition des directives de l'Union ; "
            "2° les dispositions désignant les autorités compétentes et fixant leurs pouvoirs, procédures et sanctions ; "
            "3° les incriminations et peines, notamment en matière d'abus de marché et d'exercice illégal, à l'exclusion des délits abrogés par l'article 51 et des opérations de crédit libéralisées par l'article 16 ; "
            "4° les dispositions relatives à l'ORIAS, à l'inscription en DEEP et au fichier des incidents de remboursement des crédits aux particuliers. "
            "II. — Les prestataires de services sur actifs numériques enregistrés ou agréés avant l'entrée en vigueur du présent code peuvent poursuivre leurs services jusqu'au terme de la période transitoire fixée en application de l'article 143 du règlement (UE) 2023/1114. "
            "III. — Dans les conditions de l'article 38 de la Constitution, le Gouvernement est autorisé à procéder par ordonnance, dans un délai de dix-huit mois, à la codification à droit constant des dispositions mentionnées au I. Un projet de loi de ratification est déposé dans les trois mois suivant sa publication."
        ),
    },
]
