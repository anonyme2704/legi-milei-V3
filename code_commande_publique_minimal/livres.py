# -*- coding: utf-8 -*-
"""
Code de la commande publique minimal (V2.1 — 56 articles, 5 Livres).
Remplace les 1 790 articles (148 890 mots) du Code de la commande publique en vigueur.
100 % compatible avec le socle UE (2014/24, 2014/25, 2014/23, 2009/81, 2007/66, 2014/55)
et 100 % adoptable par simple loi ordinaire (Art. 6, 14, 16 DDHC ; Art. 34, 72 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — PRINCIPES CONSTITUTIONNELS, CHAMP ET LIBERTÉS DES ACHETEURS (1-11)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Principes constitutionnels et finalité économique",
        "nature": "Constitution + UE",
        "base": "Art. 6 & 14 DDHC (CC 2003-473 DC, 2020-807 DC) ; Art. 18 dir. 2014/24/UE",
        "texte": (
            "La commande publique respecte, dès le premier euro, les principes constitutionnels de liberté d'accès à la commande publique, "
            "d'égalité de traitement des candidats et de transparence des procédures. "
            "Ces principes garantissent l'efficacité de l'achat public et la bonne utilisation des deniers publics au sens de l'article 14 de la Déclaration des droits de l'homme et du citoyen. "
            "La transparence est assurée par des mesures de publicité adaptées à l'objet et au montant du contrat, préalables à l'attribution lorsque le droit de l'Union européenne l'exige. "
            "Aucune formalité qui n'est pas expressément exigée par le présent code ou par le droit de l'Union européenne ne peut être imposée aux acheteurs ou aux opérateurs économiques."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Définitions des marchés publics et des contrats de concession",
        "nature": "UE",
        "base": "Art. 1 & 2 dir. 2014/24/UE ; Art. 5 dir. 2014/23/UE",
        "texte": (
            "Un marché public est un contrat conclu à titre onéreux entre un ou plusieurs acheteurs et un ou plusieurs opérateurs économiques "
            "pour répondre à leurs besoins en matière de travaux, de fournitures ou de services. "
            "Un contrat de concession est un contrat conclu à titre onéreux par lequel une autorité concédante confie l'exécution de travaux ou la gestion d'un service "
            "à un ou plusieurs opérateurs économiques, dont la contrepartie consiste soit uniquement dans le droit d'exploiter l'ouvrage ou le service, soit dans ce droit assorti d'un prix, "
            "avec transfert au concessionnaire d'un risque d'exploitation lié à la demande ou à l'offre."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Pouvoirs adjudicateurs et entités adjudicatrices",
        "nature": "UE",
        "base": "Art. 2 § 1 dir. 2014/24/UE ; Art. 4 dir. 2014/25/UE",
        "texte": (
            "Sont pouvoirs adjudicateurs l'État, les collectivités territoriales, les organismes de droit public créés pour satisfaire des besoins d'intérêt général "
            "autres qu'industriels ou commerciaux et financés ou contrôlés majoritairement par eux, ainsi que leurs associations. "
            "Sont entités adjudicatrices les pouvoirs adjudicateurs, entreprises publiques ou titulaires de droits spéciaux ou exclusifs exerçant une activité d'opérateur de réseaux "
            "dans les secteurs de l'eau, de l'énergie, des transports ou des services postaux au sens de la directive 2014/25/UE."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Exclusions du champ d'application",
        "nature": "UE + Souplesse",
        "base": "Art. 7 à 12 dir. 2014/24/UE ; Art. 10 à 17 dir. 2014/23/UE",
        "texte": (
            "Sont exclus du présent code, dans les limites strictes des directives 2014/24/UE, 2014/25/UE et 2014/23/UE : "
            "les contrats de travail, les acquisitions ou locations de terrains ou d'immeubles existants, les services d'arbitrage et de conciliation, "
            "les services juridiques de représentation en justice, les emprunts et services financiers liés à l'émission de titres, les contrats de recherche et développement non entièrement rémunérés par l'acheteur, "
            "les relations de quasi-régie (in-house) remplissant le double critère du contrôle analogue et de 80 % d'activité dédiée, ainsi que la coopération entre pouvoirs adjudicateurs. "
            "Les acheteurs recourent librement aux centrales d'achat établies dans tout État membre de l'Union européenne."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Libre administration des collectivités et liberté d'organisation",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Suppression CAO obligatoire",
        "texte": (
            "Conformément à l'article 72 de la Constitution, chaque collectivité territoriale choisit librement son mode de gestion — régie, marché public ou concession — ainsi que son organisation interne d'attribution. "
            "Les autres acheteurs disposent de la même liberté dans le respect de leurs statuts. La constitution d'une commission d'appel d'offres est facultative. "
            "L'organe délibérant peut déléguer à l'exécutif la passation et la signature de tout marché ou concession dans la limite des crédits budgétaires ouverts. "
            "Ces actes ne sont soumis à aucun contrôle d'opportunité de l'État, sans préjudice du contrôle de légalité exercé par le représentant de l'État en application du sixième alinéa de l'article 72 de la Constitution."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Libre choix du marché global et abrogation de la loi MOP",
        "nature": "Souplesse libérale",
        "base": "Suppression Livre IV CCP (ex-loi MOP 1985) ; Art. 2 dir. 2014/24/UE",
        "texte": (
            "Tout acheteur peut librement conclure un marché global portant simultanément sur la conception, la réalisation, l'aménagement, l'exploitation ou la maintenance d'un ouvrage, "
            "sans avoir à justifier de motifs techniques ou d'engagements de performance particuliers. "
            "La séparation obligatoire entre maîtrise d'ouvrage et maîtrise d'œuvre ainsi que l'obligation légale de recourir au concours d'architecture sont abrogées. "
            "L'acheteur reste libre d'organiser un concours lorsqu'il le juge utile."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Liberté d'allotissement",
        "nature": "UE + Souplesse",
        "base": "Art. 46 dir. 2014/24/UE",
        "texte": (
            "L'acheteur décide librement de passer un marché en un seul lot ou sous la forme de lots distincts dont il détermine la taille et l'objet. "
            "Au-dessus des seuils européens, s'il décide de ne pas procéder à la division des marchés en lots, il en indique brièvement les raisons principales dans les documents de la consultation ou le rapport visé à l'article 28. "
            "Il peut librement autoriser les candidats à présenter des offres variables selon le nombre de lots susceptibles d'être obtenus."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Neutralité économique et suppression des clauses idéologiques obligatoires",
        "nature": "Souplesse libérale",
        "base": "Art. 67 dir. 2014/24/UE ; Abrogation surtranspositions Climat 2021 & Industrie verte 2023",
        "texte": (
            "Sous réserve des obligations résultant du droit de l'Union européenne ou de la loi, aucune disposition réglementaire ne peut imposer l'insertion de clauses ou critères environnementaux, sociaux ou territoriaux, "
            "ni l'adoption de schémas de promotion des achats socialement et écologiquement responsables (SPASER). "
            "L'acheteur reste libre d'inclure, lorsqu'il le juge pertinent et en lien avec l'objet du contrat, des considérations environnementales ou sociales non discriminatoires. "
            "Les opérateurs économiques et leurs sous-traitants respectent, dans l'exécution du contrat, les obligations applicables en matière environnementale, sociale et de droit du travail. "
            "Ces obligations sont établies par le droit de l'Union, le droit national, les conventions collectives et les conventions internationales énumérées à l'annexe X de la directive 2014/24/UE. "
            "Lorsque des exigences d'accessibilité obligatoires sont fixées par un acte de l'Union, les spécifications techniques y renvoient."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Neutralité des spécifications techniques et équivalences",
        "nature": "UE",
        "base": "Art. 42 & 43 dir. 2014/24/UE",
        "texte": (
            "Les spécifications techniques sont formulées en termes de performances ou d'exigences fonctionnelles, ou par référence à des normes européennes ou internationales, "
            "sans créer d'obstacles injustifiés à la concurrence. "
            "Toute mention d'une marque, d'une origine ou d'un procédé particulier est interdite sauf justification liée à l'objet du marché, et toujours accompagnée de la mention « ou équivalent ». "
            "Un candidat peut prouver par tout moyen approprié que sa solution satisfait de manière équivalente aux exigences définies."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Prévention des conflits d'intérêts et confidentialité",
        "nature": "UE",
        "base": "Art. 21 & 24 dir. 2014/24/UE",
        "texte": (
            "L'acheteur prend les mesures appropriées pour prévenir, détecter et corriger efficacement tout conflit d'intérêts susceptible de fausser la concurrence. "
            "Il ne divulgue pas les renseignements communiqués à titre confidentiel par les opérateurs économiques, notamment les secrets techniques ou commerciaux et les aspects confidentiels des offres."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Principes constitutionnels, champ et libertés des acheteurs",
        "titre": "Dématérialisation et transparence open data",
        "nature": "UE + Constitution",
        "base": "Art. 22 & 53 dir. 2014/24/UE ; Art. 14 DDHC",
        "texte": (
            "Au-dessus des seuils européens, les communications, la mise à disposition gratuite des documents de la consultation et la transmission des offres s'effectuent par voie électronique. "
            "Tout acheteur publie en données ouvertes librement réutilisables, dans les quinze jours suivant la notification, les données essentielles (objet, titulaire, montant, durée et avenants) "
            "de tout marché ou concession d'un montant égal ou supérieur à 25 000 euros hors taxes."
        ),
    },

    # =========================================================================
    # LIVRE II — PASSATION DES MARCHÉS PUBLICS (12-28)
    # =========================================================================
    {
        "num": 12,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Seuils de procédure formalisée de l'Union européenne",
        "nature": "UE",
        "base": "Art. 4 & 6 dir. 2014/24/UE",
        "texte": (
            "Les procédures formalisées du présent livre s'appliquent aux marchés publics dont la valeur estimée hors taxe est égale ou supérieure aux seuils européens en vigueur "
            "fixés et révisés tous les deux ans par la Commission européenne en application de l'article 6 de la directive 2014/24/UE "
            "(travaux, fournitures et services des autorités centrales, fournitures et services des autorités sous-centrales, et services sociaux spécifiques). "
            "Ces seuils sont directement applicables en France dès leur publication au Journal officiel de l'Union européenne."
        ),
    },
    {
        "num": 13,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Calcul de la valeur estimée et interdiction du fractionnement",
        "nature": "UE + Constitution",
        "base": "Art. 5 dir. 2014/24/UE",
        "texte": (
            "La valeur estimée d'un marché est fondée sur le montant total payable hors taxe estimé par l'acheteur, incluant toute option ou reconduction prévue. "
            "Un marché ne peut être scindé artificiellement dans le but de le soustraire aux seuils européens ou au plafond fixé à l'article 14. "
            "Lorsque le marché est alloti, la valeur globale de l'ensemble des lots est prise en compte. L'acheteur peut néanmoins attribuer selon les modalités de l'article 14 des lots d'une valeur inférieure à 80 000 € HT pour les fournitures et services et à 1 000 000 € HT pour les travaux, dans la limite de 20 % de la valeur totale de l'ensemble des lots."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Marchés sous les seuils européens et dispense plafonnée à 100 000 € HT",
        "nature": "Constitution + Souplesse",
        "base": "Art. 6 & 14 DDHC (CC 2020-807 DC) ; Procédure libre sous seuils UE",
        "texte": (
            "En dessous des seuils européens mentionnés à l'article 12, l'acheteur définit librement les modalités de publicité et de mise en concurrence "
            "adaptées à la nature et au montant du besoin, dans le respect des principes de l'article 1er, sans aucune obligation de publication payante sur un support spécifique. "
            "Les marchés de travaux, fournitures ou services dont la valeur estimée est inférieure à 100 000 euros hors taxes peuvent être conclus sans publicité ni mise en concurrence préalables ; "
            "dans ce cas, l'acheteur veille à choisir une offre pertinente, à faire une bonne utilisation des deniers publics et à ne pas contracter systématiquement avec un même opérateur lorsqu'il existe une offre plurielle, "
            "et assure la transparence ex post prévue à l'article 11. Cette dispense ne s'applique pas lorsque le marché présente un intérêt transfrontalier certain, apprécié notamment au regard de son montant, de son objet, de son lieu d'exécution et des caractéristiques du secteur concerné. "
            "Dans ce cas, l'acheteur assure une publicité préalable adéquate, accessible aux opérateurs des autres États membres, et une mise en concurrence impartiale."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Procédures formalisées européennes",
        "nature": "UE",
        "base": "Art. 26 à 31 dir. 2014/24/UE",
        "texte": (
            (
                "Au-dessus des seuils européens, l'acheteur attribue le marché selon l'une des procédures suivantes, publiée au Journal officiel de l'Union européenne : "
                "1° la procédure ouverte, dans laquelle tout opérateur économique intéressé peut soumettre une offre ; "
                "2° la procédure restreinte, dans laquelle seuls les candidats sélectionnés après avis d'appel à la concurrence sont invités à soumettre une offre ; "
                "3° la procédure concurrentielle avec négociation ou le dialogue compétitif, lorsque le besoin comporte des solutions d'adaptation, de conception, d'innovation ou une complexité technique, juridique ou financière ; "
                "4° le partenariat d'innovation pour le développement et l'acquisition de produits, services ou travaux innovants. "
                "Par exception, les marchés de services sociaux et d'autres services spécifiques énumérés à l'annexe XIV de la directive 2014/24/UE sont passés, au-dessus du seuil qui leur est propre, selon une procédure librement définie par l'acheteur dans le respect de la transparence et de l'égalité de traitement, après publication d'un avis de marché ou de préinformation et suivie d'un avis d'attribution."
            )
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Délais minimaux de réception des candidatures et des offres",
        "nature": "UE + Souplesse",
        "base": "Art. 27 à 29 & 47 dir. 2014/24/UE",
        "texte": (
            "Au-dessus des seuils européens, l'acheteur applique les délais minimaux réduits autorisés par la directive 2014/24/UE en cas de transmission électronique : "
            "trente jours en procédure ouverte (ramenés à quinze jours en cas d'avis de préinformation ou d'urgence dûment justifiée), "
            "et trente jours pour les candidatures puis vingt-cinq jours pour les offres en procédure restreinte (ramenés à quinze et dix jours en cas d'urgence dûment justifiée). "
            "Les autorités sous-centrales peuvent fixer le délai de réception des offres en procédure restreinte d'un commun accord avec les candidats sélectionnés."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Procédure négociée sans publication préalable",
        "nature": "UE",
        "base": "Art. 32 dir. 2014/24/UE",
        "texte": (
            "Un marché peut être attribué par procédure négociée sans publication préalable d'un avis de marché dans les cas limitativement énumérés à l'article 32 de la directive 2014/24/UE, "
            "notamment lorsqu'aucune offre appropriée n'a été déposée, lorsque les prestations ne peuvent être fournies que par un opérateur unique pour des raisons techniques, artistiques ou de droits d'exclusivité, "
            "ou en cas d'urgence impérieuse résultant d'événements imprévisibles non imputables à l'acheteur."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Accords-cadres et systèmes d'acquisition dynamiques",
        "nature": "UE",
        "base": "Art. 33 à 35 dir. 2014/24/UE",
        "texte": (
            "L'acheteur peut conclure des accords-cadres d'une durée maximale de quatre ans sauf cas exceptionnels dûment justifiés, "
            "ainsi que mettre en place des systèmes d'acquisition dynamiques entièrement électroniques ouverts pendant toute leur durée à tout opérateur satisfaisant aux critères de sélection, "
            "et recourir aux enchères électroniques et catalogues électroniques."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Simplification des candidatures : DUME et attestation unique",
        "nature": "UE + Souplesse",
        "base": "Art. 59 & 60 dir. 2014/24/UE ; Suppression DC1/DC2/DC4",
        "texte": (
            "Au stade de la candidature, l'acheteur accepte le document unique de marché européen (DUME) ou, sous les seuils européens, une simple attestation sur l'honneur d'une page "
            "certifiant que le candidat ne relève d'aucun motif d'exclusion et dispose des capacités requises. "
            "Les formulaires nationaux obligatoires sont supprimés. Seul l'attributaire pressenti fournit les justificatifs avant signature, "
            "l'acheteur ne pouvant exiger aucun document déjà accessible gratuitement dans une base de données publique nationale ou européenne."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Motifs d'exclusion obligatoires et facultatifs",
        "nature": "UE",
        "base": "Art. 57 dir. 2014/24/UE (renvoi corrigé de la coquille art. 55 JOUE FR)",
        "texte": (
            (
                (
                    "Est exclu de la participation à un marché public tout opérateur ayant fait l'objet d'une condamnation définitive pour participation à une organisation criminelle, corruption, fraude portant atteinte aux intérêts financiers de l'Union, infraction terroriste, blanchiment de capitaux, financement du terrorisme, travail des enfants ou traite des êtres humains, ou manquant à ses obligations définitivement constatées de paiement d'impôts ou de cotisations sociales, conformément aux motifs d'exclusion de l'article 57 de la directive 2014/24/UE. "
                    "L'acheteur peut en outre exclure un opérateur en état d'insolvabilité non autorisé à poursuivre son activité, coupable de faute professionnelle grave, d'entente anticoncurrentielle, de conflit d'intérêts non remédiable, de défaillance majeure et persistante dans l'exécution d'un marché antérieur, ou de manquement, démontré par tout moyen approprié, aux obligations environnementales, sociales et de droit du travail mentionnées à l'article 8. "
                    "Lorsque sa durée n'est pas fixée par un jugement définitif, l'exclusion ne peut excéder cinq ans à compter de la condamnation définitive ni, dans les cas prévus à la deuxième phrase, trois ans à compter de l'événement qui la motive."
                )
            )
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Mécanisme d'auto-apurement (self-cleaning)",
        "nature": "UE",
        "base": "Art. 57 § 6 dir. 2014/24/UE",
        "texte": (
            "Tout opérateur économique placé dans une situation d'exclusion visée à l'article 20, à l'exception d'une peine d'exclusion prononcée par jugement définitif en cours, "
            "peut fournir la preuve qu'il a pris des mesures suffisantes pour démontrer sa fiabilité (indemnisation des préjudices, collaboration active avec les autorités, mesures techniques et organisationnelles). "
            "Si ces mesures sont jugées suffisantes par l'acheteur, l'opérateur n'est pas exclu de la procédure."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Critères de sélection proportionnés et accès des PME",
        "nature": "UE + Souplesse",
        "base": "Art. 58 & 63 dir. 2014/24/UE",
        "texte": (
            "Les conditions de participation relatives à la capacité économique, financière et technique sont strictement liées et proportionnées à l'objet du marché. "
            "Le chiffre d'affaires annuel minimal exigé ne peut excéder le double de la valeur estimée du marché, sauf circonstances dûment justifiées liées aux risques particuliers du contrat. "
            "Tout opérateur peut librement s'appuyer sur les capacités d'autres entités ou se porter candidat en groupement momentané d'entreprises sans qu'aucune forme juridique particulière ne puisse être exigée pour la remise de l'offre."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Attribution : offre économiquement la plus avantageuse et liberté du critère unique du prix",
        "nature": "UE + Souplesse",
        "base": "Art. 67 dir. 2014/24/UE",
        "texte": (
            "Le marché est attribué sur la base de l'offre économiquement la plus avantageuse. "
            "Conformément à l'article 67 de la directive 2014/24/UE, l'acheteur choisit librement de fonder cette attribution : "
            "soit sur le critère unique du prix le plus bas, soit sur le coût (y compris le coût du cycle de vie), soit sur le meilleur rapport qualité-prix apprécié selon des critères objectifs, "
            "liés à l'objet du marché et pondérés à l'avance dans les documents de la consultation."
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Offres anormalement basses",
        "nature": "UE",
        "base": "Art. 69 dir. 2014/24/UE",
        "texte": (
            (
                "Lorsque des offres apparaissent anormalement basses par rapport aux prestations, l'acheteur exige de l'opérateur économique qu'il explique le prix ou les coûts proposés. "
                "Il ne peut rejeter l'offre que si les éléments fournis n'expliquent pas de manière satisfaisante le bas niveau du prix ou des coûts, ou s'il établit qu'elle résulte d'une aide d'État illégale. "
                "Il la rejette lorsqu'il établit que le prix anormalement bas résulte d'un manquement aux obligations environnementales, sociales et de droit du travail mentionnées à l'article 8."
            )
        ),
    },
    {
        "num": 25,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Variantes et négociation",
        "nature": "UE + Souplesse",
        "base": "Art. 45 dir. 2014/24/UE",
        "texte": (
            "L'acheteur peut librement autoriser ou exiger la présentation de variantes indiquées dans l'avis de marché ou le règlement de consultation. "
            "En dessous des seuils européens, l'acheteur peut toujours négocier librement avec tout ou partie des candidats ayant remis une offre, dans le respect de l'égalité de traitement."
        ),
    },
    {
        "num": 26,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Marchés réservés facultatifs",
        "nature": "UE",
        "base": "Art. 20 dir. 2014/24/UE",
        "texte": (
            "L'acheteur a la faculté, sans jamais y être contraint, de réserver l'accès à un marché ou à un lot à des ateliers protégés et opérateurs économiques dont l'objectif principal "
            "est l'intégration sociale et professionnelle de personnes handicapées ou défavorisées, dès lors qu'au moins 30 % du personnel appartient à ces catégories."
        ),
    },
    {
        "num": 27,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Information des candidats et soumissionnaires",
        "nature": "UE",
        "base": "Art. 55 dir. 2014/24/UE",
        "texte": (
            "L'acheteur informe dans les meilleurs délais chaque candidat et soumissionnaire des décisions prises concernant l'attribution du marché ou la déclaration sans suite. "
            "Au-dessus des seuils européens, sur demande écrite d'un soumissionnaire ayant présenté une offre recevable, l'acheteur communique dans un délai maximal de quinze jours "
            "les motifs du rejet, les caractéristiques et avantages relatifs de l'offre retenue ainsi que le nom de l'attributaire."
        ),
    },
    {
        "num": 28,
        "livre": "Livre II — Passation des marchés publics",
        "titre": "Rapport de présentation et conservation des pièces",
        "nature": "UE",
        "base": "Art. 84 dir. 2014/24/UE",
        "texte": (
            "Pour chaque marché d'un montant égal ou supérieur aux seuils européens, l'acheteur établit un rapport succinct comportant les éléments prévus à l'article 84 de la directive 2014/24/UE "
            "(objet, valeur, motifs de sélection et d'attribution, conflits d'intérêts détectés) et conserve une copie du contrat pendant toute sa durée, et au minimum trois ans à compter de l'attribution."
        ),
    },

    # =========================================================================
    # LIVRE III — EXÉCUTION, MODIFICATION, PAIEMENT ET RÉSILIATION (29-36)
    # =========================================================================
    {
        "num": 29,
        "livre": "Livre III — Exécution, modification, paiement et résiliation",
        "titre": "Liberté contractuelle d'exécution et fin des CCAG impératifs",
        "nature": "Souplesse libérale",
        "base": "Art. 1102 Code civil ; Suppression des contraintes réglementaires d'exécution",
        "texte": (
            "Les conditions d'exécution, garanties, pénalités, avances, acomptes et clauses de révision de prix sont librement fixées par le contrat, sous réserve des règles générales applicables aux contrats administratifs. "
            "Ces règles comprennent le pouvoir de contrôle, de sanction et de résiliation unilatérale de l'acheteur, le pouvoir de modification unilatérale dans les limites de l'article 33, le droit du cocontractant au maintien de l'équilibre financier et le droit du cocontractant à une indemnité d'imprévision en cas de bouleversement temporaire de l'économie du contrat résultant d'un événement imprévisible et extérieur aux parties. "
            "Les cahiers des clauses administratives générales sont indicatifs et ne s'appliquent que sur référence expresse. Le droit commun des contrats s'applique à titre supplétif, dans la mesure où il est compatible avec ces règles."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Exécution, modification, paiement et résiliation",
        "titre": "Sous-traitance libre",
        "nature": "UE + Souplesse",
        "base": "Art. 71 dir. 2014/24/UE ; Fin du paiement direct obligatoire dès 600 €",
        "texte": (
            "Le titulaire peut librement sous-traiter une partie du marché sous sa pleine responsabilité, en communiquant à l'acheteur le nom, les coordonnées et les représentants légaux des sous-traitants "
            "au plus tard au début de l'exécution, conformément à l'article 71 de la directive 2014/24/UE. "
            "Le paiement direct obligatoire des sous-traitants par l'acheteur public est abrogé ; les parties peuvent toutefois convenir d'un paiement direct sur demande du sous-traitant lorsque la nature du contrat s'y prête."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Exécution, modification, paiement et résiliation",
        "titre": "Facturation électronique norme européenne EN 16931",
        "nature": "UE",
        "base": "Art. 7 dir. 2014/55/UE",
        "texte": (
            "Tous les pouvoirs adjudicateurs et entités adjudicatrices sont tenus de recevoir et de traiter les factures électroniques conformes à la norme européenne sur la facturation électronique "
            "et aux syntaxes publiées en application de la directive 2014/55/UE. "
            "Les opérateurs économiques transmettent leurs factures par voie électronique via tout portail ou plateforme interopérable compatible avec cette norme."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Exécution, modification, paiement et résiliation",
        "titre": "Délai maximal de paiement de trente jours et intérêts automatiques",
        "nature": "UE",
        "base": "Art. 4 dir. 2011/7/UE (retards de paiement)",
        "texte": (
            "Le délai de paiement des sommes dues en exécution d'un marché public ne peut excéder trente jours calendaires à compter de la réception de la facture, "
            "portés à soixante jours uniquement pour les entreprises publiques et les établissements publics de santé. "
            "Tout dépassement ouvre droit de plein droit et sans formalité au versement d'intérêts moratoires au taux directeur de la Banque centrale européenne majoré de huit points de pourcentage "
            "et à une indemnité forfaitaire minimale de quarante euros pour frais de recouvrement. "
            "Le taux de la Banque centrale européenne retenu est celui en vigueur au premier jour du semestre au cours duquel les intérêts ont commencé à courir."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Exécution, modification, paiement et résiliation",
        "titre": "Modification des marchés en cours d'exécution",
        "nature": "UE",
        "base": "Art. 72 dir. 2014/24/UE",
        "texte": (
            "Un marché en cours d'exécution peut être modifié sans nouvelle procédure de mise en concurrence dans les cas prévus à l'article 72 de la directive 2014/24/UE : "
            "1° clauses de réexamen claires, précises et univoques prévues dans les documents initiaux ; "
            "2° travaux, fournitures ou services supplémentaires devenus nécessaires dans la limite de 50 % du montant initial ; "
            "3° circonstances qu'un acheteur diligent ne pouvait prévoir, dans la limite de 50 % du montant initial sans changer la nature globale du marché ; "
            "4° remplacement du titulaire à la suite d'une restructuration de société (fusion, acquisition, insolvabilité) ; "
            "5° modifications non substantielles ou de faible montant inférieures aux seuils européens et à 10 % du montant initial (15 % pour les travaux)."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Exécution, modification, paiement et résiliation",
        "titre": "Résiliation obligatoire prévue par le droit de l'Union",
        "nature": "UE",
        "base": "Art. 73 dir. 2014/24/UE",
        "texte": (
            "L'acheteur dispose du pouvoir de résilier un marché en cours d'exécution lorsque : "
            "1° le marché a fait l'objet d'une modification substantielle qui aurait requis une nouvelle procédure de passation au sens de l'article 33 ; "
            "2° le titulaire se trouvait, lors de l'attribution, dans l'un des cas d'exclusion obligatoire visés à l'article 20 ; "
            "3° le marché n'aurait pas dû être attribué en raison d'un manquement grave aux obligations résultant des traités et des directives constaté par la Cour de justice de l'Union européenne."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Exécution, modification, paiement et résiliation",
        "titre": "Résiliation pour motif d'intérêt général et indemnisation intégrale",
        "nature": "Constitution + Souplesse",
        "base": "Art. 4 & 16 DDHC ; Sécurité contractuelle",
        "texte": (
            "L'acheteur public peut résilier unilatéralement le contrat pour un motif d'intérêt général dûment justifié, sous réserve d'indemniser intégralement le titulaire "
            "du préjudice subi, incluant les dépenses engagées et le manque à gagner raisonnablement établi, sauf stipulation contractuelle différente librement acceptée par les parties."
        ),
    },
    {
        "num": 36,
        "livre": "Livre III — Exécution, modification, paiement et résiliation",
        "titre": "Règlement amiable et liberté de recourir à l'arbitrage",
        "nature": "Souplesse libérale",
        "base": "Suppression des restrictions nationales à l'arbitrage public",
        "texte": (
            (
                "Par dérogation à l'article 68 du Code civil minimal, les parties à un marché public ou à un contrat de concession, y compris les personnes publiques, peuvent recourir à la conciliation, à la médiation, à la transaction ou à l'arbitrage pour régler tout différend relatif à l'exécution ou au règlement financier du contrat, sans autorisation préalable ; "
                "elles peuvent stipuler à cette fin une clause compromissoire dans le contrat. "
                "La sentence rendue sur un contrat administratif demeure soumise, pour son exécution en France, au contrôle de la juridiction administrative quant au respect des règles impératives du droit public."
            )
        ),
    },

    # =========================================================================
    # LIVRE IV — SECTEURS SPÉCIAUX, CONCESSIONS ET DÉFENSE (37-45)
    # =========================================================================
    {
        "num": 37,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Marchés des entités adjudicatrices (secteurs spéciaux)",
        "nature": "UE",
        "base": "Art. 1 à 15 dir. 2014/25/UE",
        "texte": (
            "Les marchés passés par les entités adjudicatrices pour les besoins de leurs activités dans les secteurs du gaz et de la chaleur, de l'électricité, de l'eau, "
            "des services de transport, des ports et aéroports, des services postaux et de l'extraction de combustibles relèvent des seuils et règles souples de la directive 2014/25/UE. "
            "Les activités directement exposées à la concurrence sur des marchés dont l'accès n'est pas limité sont exemptées conformément à l'article 34 de ladite directive."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Liberté de la procédure négociée et systèmes de qualification",
        "nature": "UE + Souplesse",
        "base": "Art. 44, 47 & 77 dir. 2014/25/UE",
        "texte": (
            "Les entités adjudicatrices choisissent librement entre la procédure ouverte, la procédure restreinte et la procédure négociée avec mise en concurrence préalable, sans condition restrictive. "
            "Elles peuvent gérer un système de qualification permanent d'opérateurs économiques servant directement de moyen de mise en concurrence, "
            "et conclure des accords-cadres jusqu'à huit ans."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Contrats de concession et risque d'exploitation",
        "nature": "UE",
        "base": "Art. 5 & 8 dir. 2014/23/UE",
        "texte": (
            "Les contrats de concession de travaux ou de services dont la valeur estimée (chiffre d'affaires total du concessionnaire généré pendant la durée du contrat) "
            "est égale ou supérieure au seuil européen fixé par l'article 8 de la directive 2014/23/UE sont soumis aux dispositions des articles 40 à 42. "
            "Le concessionnaire est réputé assumer le risque d'exploitation lorsque, dans des conditions d'exploitation normales, il n'est pas assuré d'amortir les investissements ou les coûts qu'il a supportés."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Liberté d'organisation de la passation des concessions",
        "nature": "UE + Souplesse",
        "base": "Art. 30, 31 & 41 dir. 2014/23/UE ; Fin des lourdeurs Sapin 1993",
        "texte": (
            "L'autorité concédante est libre d'organiser la procédure conduisant au choix du concessionnaire, dans le respect des principes de l'article 1er et des garanties procédurales "
            "de la directive 2014/23/UE (publication d'un avis de concession au Journal officiel de l'Union européenne au-dessus du seuil, délai minimal de trente jours, négociation libre). "
            "Les critères d'attribution sont objectifs, liés à l'objet de la concession et classés par ordre décroissant d'importance. "
            "En dessous du seuil européen, la procédure est librement organisée. Elle comporte une publicité préalable adaptée lorsque la concession présente un intérêt transfrontalier certain au sens de l'article 14, et donne lieu à la transparence ex post prévue à l'article 11."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Durée des concessions",
        "nature": "UE",
        "base": "Art. 18 dir. 2014/23/UE",
        "texte": (
            "La durée d'une concession est limitée. Pour les concessions d'une durée supérieure à cinq ans, la durée maximale n'excède pas le temps raisonnablement escompté "
            "par le concessionnaire pour qu'il amortisse les investissements réalisés pour l'exploitation des ouvrages ou services avec un retour sur les capitaux investis, "
            "compte tenu des investissements nécessaires pour réaliser les objectifs contractuels spécifiques."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Modification et résiliation des concessions",
        "nature": "UE",
        "base": "Art. 43 & 44 dir. 2014/23/UE",
        "texte": (
            "Les concessions peuvent être modifiées sans nouvelle mise en concurrence dans les conditions prévues à l'article 43 de la directive 2014/23/UE "
            "(clauses de réexamen, prestations supplémentaires ou circonstances imprévisibles jusqu'à 50 %, restructuration du concessionnaire, ou modifications inférieures au seuil européen et à 10 % de la valeur initiale). "
            "L'autorité concédante peut résilier la concession dans les cas visés à l'article 44 de ladite directive ou pour motif d'intérêt général moyennant indemnisation intégrale."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Marchés de défense et de sécurité",
        "nature": "UE",
        "base": "Art. 1, 2, 22 & 23 dir. 2009/81/CE",
        "texte": (
            "Les marchés de fournitures militaires, d'équipements sensibles et de travaux ou services directement liés relèvent de la directive 2009/81/CE dans les domaines de la défense et de la sécurité. "
            "L'acheteur choisit librement la procédure restreinte, la procédure négociée avec publication d'un avis ou le dialogue compétitif, "
            "et peut fixer des exigences strictes de sécurité de l'information et de sécurité d'approvisionnement. "
            "Au-dessus des seuils de la directive 2009/81/CE, l'avis de marché est publié au Journal officiel de l'Union européenne. "
            "L'acheteur peut exiger du titulaire qu'il sous-traite une part du marché n'excédant pas 30 % de sa valeur ou qu'il mette en concurrence ses sous-traitants, conformément aux articles 21 et 50 à 54 de la directive 2009/81/CE."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Exclusions de souveraineté et intérêts essentiels de sécurité",
        "nature": "UE + Souveraineté",
        "base": "Art. 346 TFUE ; Art. 12 & 13 dir. 2009/81/CE",
        "texte": (
            "Sont exclus du présent code les marchés nécessitant la protection des intérêts essentiels de la sécurité nationale conformément à l'article 346 du traité sur le fonctionnement de l'Union européenne, "
            "les marchés destinés à des activités de renseignement au sens de l'article 13, point b), de la directive 2009/81/CE, les programmes menés en coopération sur la base de la recherche et du développement entre États membres "
            "et les contrats passés de gouvernement à gouvernement relatifs à des équipements militaires ou sensibles."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — Secteurs spéciaux, concessions et défense",
        "titre": "Règlements européens d'application directe (IPI et subventions étrangères)",
        "nature": "UE",
        "base": "Règlements (UE) 2022/1031 (IPI) & 2022/2560 (FSR)",
        "texte": (
            "Les mesures d'accès réciproque aux marchés publics prises en application du règlement (UE) 2022/1031 relatif à l'instrument concernant les marchés publics internationaux (IPI) "
            "et les obligations de notification des contributions financières étrangères prévues par le règlement (UE) 2022/2560 relatif aux subventions étrangères faussant le marché intérieur "
            "s'appliquent directement sans mesure nationale supplémentaire."
        ),
    },

    # =========================================================================
    # LIVRE V — RECOURS, GOUVERNANCE ET DISPOSITIONS TRANSITOIRES (46-55)
    # =========================================================================
    {
        "num": 46,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Délai de suspension (standstill) avant signature",
        "nature": "UE",
        "base": "Art. 2 bis dir. 89/665/CEE modifiée par dir. 2007/66/CE",
        "texte": (
            "Au-dessus des seuils européens, la conclusion du marché ou de la concession ne peut intervenir avant l'expiration d'un délai de suspension "
            "d'au moins dix jours calendaires à compter du lendemain de l'envoi de la décision d'attribution par voie électronique, "
            "ou de quinze jours calendaires en cas d'envoi par un autre moyen. "
            "Ce délai ne s'applique pas lorsque l'avis de marché n'était pas requis, lorsqu'un seul candidat a présenté une offre, ou pour les marchés subséquents d'un accord-cadre."
        ),
    },
    {
        "num": 47,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Référé précontractuel",
        "nature": "UE + Constitution",
        "base": "Art. 2 dir. 89/665/CEE modifiée par dir. 2007/66/CE ; Art. 16 DDHC",
        "texte": (
            "Avant la signature du contrat, tout opérateur ayant intérêt à conclure le contrat et susceptible d'être lésé par un manquement aux obligations de publicité et de mise en concurrence "
            "peut saisir le juge des référés compétent. "
            "La saisine suspend automatiquement la signature du contrat jusqu'à la décision du juge, qui statue dans un délai de vingt jours et peut ordonner la suspension, la reprise ou l'annulation de la procédure. "
            "Le présent article s'applique aux marchés publics et aux contrats de concession. Les recours prévus aux articles 47 à 49 relèvent de la juridiction administrative pour les contrats administratifs et de la juridiction judiciaire pour les contrats de droit privé. "
            "La signature intervenue en méconnaissance de la suspension prévue au présent article est sanctionnée dans les conditions de l'article 48."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Référé contractuel et absence d'effets",
        "nature": "UE",
        "base": "Art. 2 quinquies dir. 89/665/CEE modifiée par dir. 2007/66/CE",
        "texte": (
            "Après la signature d'un contrat soumis aux seuils européens, le juge prononce l'absence d'effets du contrat — ou, lorsque des raisons impérieuses d'intérêt général s'y opposent, "
            "une sanction alternative de réduction de durée ou de pénalité financière — en cas d'attribution sans publicité préalable requise au Journal officiel de l'Union européenne "
            "ou de signature en violation du délai de suspension de l'article 46 ayant privé le requérant d'exercer son recours précontractuel. "
            "Le recours est introduit dans un délai de trente jours à compter de la publication de l'avis d'attribution, ou de six mois à défaut de publication."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Recours en contestation de validité et indemnisation",
        "nature": "Constitution",
        "base": "Art. 16 DDHC ; Jurisprudence CE Tarn-et-Garonne (2014)",
        "texte": (
            "Tout tiers susceptible d'être lésé dans ses intérêts de façon suffisamment directe et certaine par la passation ou les clauses d'un contrat public peut former devant le juge du contrat "
            "un recours de pleine juridiction en contestation de validité dans un délai de deux mois à compter des mesures de publicité appropriées, "
            "ainsi qu'une action en indemnisation du préjudice résultant d'une éviction irrégulière."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Suppression des organes consultatifs et obligations administratives nationales",
        "nature": "Souplesse libérale",
        "base": "Simplification administrative & finances publiques",
        "texte": (
            "Sont supprimés toutes les obligations nationales de plans d'achats obligatoires, les comités consultatifs réglementaires non requis par le droit de l'Union européenne "
            "ainsi que les régimes dérogatoires sectoriels redondants (marchés de partenariat complexes, autorisations préalables d'évaluation préalable de la mode de réalisation). "
            "Les acheteurs recourent librement aux outils d'achat de leur choix."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Suivi statistique européen minimal",
        "nature": "UE",
        "base": "Art. 83 & 85 dir. 2014/24/UE",
        "texte": (
            "L'État assure la transmission triennale à la Commission européenne du rapport de suivi statistique prévu à l'article 83 de la directive 2014/24/UE "
            "exclusivement à partir des données ouvertes publiées en application de l'article 11 et des avis publiés au Journal officiel de l'Union européenne, "
            "sans imposer de déclaration supplémentaire aux acheteurs ou aux entreprises."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Non-rétroactivité et sécurité des contrats en cours",
        "nature": "Constitution",
        "base": "Art. 4 & 16 DDHC (non-rétroactivité & liberté contractuelle)",
        "texte": (
            "Les marchés publics et contrats de concession conclus avant l'entrée en vigueur du présent code, ainsi que les consultations pour lesquelles un avis d'appel à la concurrence "
            "a été envoyé à la publication ou une consultation engagée avant cette date, demeurent intégralement régis par les stipulations et dispositions antérieures jusqu'à leur terme."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Consentement à l'impôt et interdiction des surcoûts réglementaires cachés",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Conformément à l'article 14 de la Déclaration des droits de l'homme et du citoyen et à l'article 34 de la Constitution, "
            "aucune norme réglementaire prise pour l'application du présent code ne peut instituer d'imposition de toutes natures, laquelle relève de la loi, ni de redevance ou fonds obligatoire assis sur les contrats publics, ni imposer aux candidats des charges financières étrangères à l'objet économique du contrat."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Abrogation du Code de la commande publique antérieur",
        "nature": "Codification",
        "base": "Abrogation des 1 790 articles du CCP (ord. 2018-1074 & décret 2018-1075)",
        "texte": (
            "Sont abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 1 790 articles des parties législative et réglementaire du Code de la commande publique "
            "issu de l'ordonnance n° 2018-1074 et du décret n° 2018-1075, ainsi que toutes les dispositions réglementaires contraires ou redondantes."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Entrée en vigueur et décrets d'application",
        "nature": "Codification",
        "base": "Art. 34 & 37 Constitution",
        "texte": (
            "Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation. "
            "Celles de ses dispositions qui relèvent du domaine réglementaire peuvent être modifiées par décret en Conseil d'État dans les conditions prévues au second alinéa de l'article 37 de la Constitution. "
            "Un décret en Conseil d'État précise les formats techniques ouverts de publication mentionnés à l'article 11."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Recours, gouvernance et dispositions transitoires",
        "titre": "Coordination inter-codes et sous-traitance",
        "nature": "Codification",
        "base": "Sécurité juridique — Coordination inter-codes & loi n° 75-1334",
        "texte": (
            "I. — Dans toutes les dispositions législatives et réglementaires en vigueur, les références au code de la commande publique issu de l'ordonnance n° 2018-1074 s'entendent comme faites aux dispositions correspondantes du présent code. "
            "II. — Le titre II de la loi n° 75-1334 du 31 décembre 1975 relative à la sous-traitance est abrogé pour les contrats régis par le présent code. Le titre Ier et le titre III de cette loi demeurent applicables. "
            "III. — Dans les conditions prévues à l'article 38 de la Constitution, le Gouvernement est autorisé à prendre par ordonnance, dans un délai de douze mois, les mesures de coordination rendues nécessaires par le présent code, concernant notamment le code général des collectivités territoriales (articles L. 1414-1 et suivants), le code général de la propriété des personnes publiques, le code de la construction et de l'habitation, le code de l'énergie, le code de la défense, le code du travail et le code de commerce. Un projet de loi de ratification est déposé dans les trois mois suivant sa publication. "
            "IV. — Les marchés de partenariat et contrats mentionnés au III, conclus ou engagés avant l'entrée en vigueur du présent code, demeurent régis par l'article 52."
        ),
    },
]
