# -*- coding: utf-8 -*-
"""
Code des postes et des communications électroniques (CPCE) minimal (V3.2 — 51 articles, 5 Livres).
Remplace les 733 articles (148 759 mots) du CPCE en vigueur.
100 % compatible avec le socle UE (2018/1972 CCEE, 2002/58 ePrivacy, 97/67 & 2008/6 Postes,
règlements 2024/1309 GIA, 2015/2120 Internet ouvert, 2022/612 Roaming)
et 100 % adoptable par simple loi ordinaire (Art. 2, 4, 11, 14, 16, 17 DDHC ; Art. 34, 72 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — LIBERTÉ DES RÉSEAUX, AUTORISATION GÉNÉRALE ET SPECTRE (1-12)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Principe de liberté et autorisation générale",
        "nature": "UE + Liberté",
        "base": "Art. 12 dir. (UE) 2018/1972 (CCEE)",
        "texte": (
            "L'établissement et l'exploitation de réseaux de communications électroniques ainsi que la fourniture de services de communications électroniques "
            "sont libres sous le régime de l'autorisation générale prévu à l'article 12 de la directive (UE) 2018/1972. "
            "Aucune décision administrative préalable ou licence individuelle n'est requise pour exercer cette activité, hormis l'attribution de fréquences radioélectriques ou de ressources de numérotation rares. "
            "Une simple notification électronique à l'autorité de régulation suffit."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Définitions harmonisées de l'Union européenne",
        "nature": "UE",
        "base": "Art. 2 dir. (UE) 2018/1972",
        "texte": (
            "Les notions de réseau de communications électroniques, réseau à très haute capacité, service de communications électroniques, "
            "service d'accès à l'internet, service de communications interpersonnelles, interconnexion, accès et utilisateur final "
            "s'entendent au sens exact de l'article 2 de la directive (UE) 2018/1972, sans définition nationale divergente."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Gestion concurrentielle et neutralité du spectre radioélectrique",
        "nature": "UE + Souplesse",
        "base": "Art. 45 & 46 dir. (UE) 2018/1972",
        "texte": (
            "L'utilisation du spectre radioélectrique est régie par les principes de neutralité technologique, de neutralité de services et de priorité à l'autorisation générale "
            "partout où le risque de brouillage préjudiciable est négligeable. "
            "Lorsque des droits individuels d'utilisation sont nécessaires, ils sont attribués selon des procédures ouvertes, objectives, transparentes, non discriminatoires et proportionnées, "
            "sans imposer d'engagements de couverture non compensés ou de critères industriels protectionnistes."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Durée longue des fréquences et prévisibilité de renouvellement",
        "nature": "UE",
        "base": "Art. 49 & 50 dir. (UE) 2018/1972",
        "texte": (
            "Les droits individuels d'utilisation du spectre radioélectrique pour les services de communications électroniques à haut débit sans fil sont accordés "
            "pour une durée minimale de quinze ans, assurant une prévisibilité réglementaire d'au moins vingt ans pour amortir les investissements, "
            "conformément à l'article 49 de la directive (UE) 2018/1972. "
            "Leur renouvellement est examiné en temps utile sur la base de critères objectifs et transparents publiés à l'avance."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Liberté de cession et de location des fréquences (marché secondaire)",
        "nature": "UE + Souplesse",
        "base": "Art. 51 dir. (UE) 2018/1972",
        "texte": (
            "Tout titulaire de droits individuels d'utilisation du spectre radioélectrique peut librement céder ou louer tout ou partie de ces droits à une autre entreprise, "
            "après simple notification à l'autorité de régulation qui ne peut s'y opposer que pour un motif motivé d'atteinte avérée à la concurrence ou de brouillage technique."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Déploiement sans permis des petites cellules 5G",
        "nature": "UE + Souplesse",
        "base": "Art. 57 dir. (UE) 2018/1972",
        "texte": (
            "Conformément à l'article 57 de la directive (UE) 2018/1972, le déploiement de points d'accès sans fil à portée limitée (petites cellules) conformes aux caractéristiques physiques et techniques "
            "fixées par la Commission européenne est dispensé de tout permis d'urbanisme ou autorisation individuelle préalable, "
            "sous réserve des autorisations requises, en application de l'article 57, paragraphe 1er, de la directive (UE) 2018/1972, pour les immeubles et espaces protégés au titre du code du patrimoine, les sites classés ou inscrits et les sites Natura 2000 au titre du code de l'environnement, ou pour des motifs de sécurité publique. "
            "Les opérateurs disposent d'un droit d'accès non discriminatoire aux mobiliers urbains publics pour ce déploiement moyennant une redevance strictement limitée aux coûts."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Application directe du règlement Gigabit Infrastructure Act (GIA)",
        "nature": "UE",
        "base": "Règlement (UE) 2024/1309 (GIA)",
        "texte": (
            "Le déploiement des réseaux à très haute capacité, l'accès aux infrastructures physiques existantes, la coordination des travaux de génie civil, "
            "le guichet unique numérique, l'octroi tacite des autorisations de voirie et le pré-câblage fibre des immeubles neufs ou rénovés "
            "sont directement régis par le règlement (UE) 2024/1309, sans surcouche réglementaire nationale."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Partage libre d'infrastructures et de réseaux",
        "nature": "Souplesse libérale",
        "base": "Art. 61 dir. (UE) 2018/1972 ; Liberté contractuelle",
        "texte": (
            "Les opérateurs peuvent librement conclure des accords de partage passif ou actif d'infrastructures, de pylônes, de fourreaux, de fibres ou de spectre radioélectrique, "
            "dans le seul respect du droit général de la concurrence, sans autorisation préalable de l'autorité de régulation."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Droits de passage et indemnisation équitable des propriétaires",
        "nature": "Constitution + UE",
        "base": "Art. 17 DDHC ; Art. 43 dir. (UE) 2018/1972",
        "texte": (
            "Les opérateurs bénéficient d'un droit de passage sur le domaine public routier et non routier dans le respect des délais et de la non-discrimination prévus à l'article 43 de la directive (UE) 2018/1972. "
            "Conformément à l'article 17 de la Déclaration des droits de l'homme et du citoyen, toute servitude établie sur une propriété privée pour le passage ou l'ancrage d'un réseau est instituée par arrêté du représentant de l'État, après notification individuelle préalable au propriétaire, procédure contradictoire lui permettant de présenter ses observations et enquête publique dans les conditions fixées par décret en Conseil d'État. "
            "Elle ouvre droit à une indemnité couvrant le préjudice direct, matériel et certain. À défaut d'accord amiable, l'indemnité est fixée par le juge de l'expropriation."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Réseaux d'initiative publique (RIP) et libre administration locale",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Principe de subsidiarité économique",
        "texte": (
            "Conformément à l'article 72 de la Constitution, les collectivités territoriales peuvent établir et exploiter des infrastructures passives de communications électroniques "
            "en cas de carence constatée de l'initiative privée après consultation publique transparente. "
            "L'exploitation commerciale de services de détail aux utilisateurs finals par une collectivité est interdite dès lors qu'un opérateur privé est prêt à fournir le service sur le réseau ouvert."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Liberté des équipements radioélectriques et fin des blocages locaux",
        "nature": "UE",
        "base": "Dir. 2014/53/UE (RED) ; Recommandation 1999/519/CE",
        "texte": (
            "Les équipements radioélectriques conformes aux exigences essentielles de l'Union européenne circulent et sont mis en service librement. "
            "Les valeurs limites d'exposition du public aux champs électromagnétiques sont fixées par décret, sur la base de la recommandation 1999/519/CE et de ses mises à jour. "
            "Leur contrôle relève de la police spéciale de l'État ; aucune autorité locale ne peut imposer de moratoire ou de seuil distinct. "
            "Le contentieux de la police spéciale des fréquences et des implantations radioélectriques, des autorisations publiques et du respect des valeurs limites d'exposition relève exclusivement de la juridiction administrative. "
            "La juridiction judiciaire demeure seule compétente pour connaître des actions en responsabilité et en indemnisation fondées sur un trouble anormal de voisinage ou un dommage privé causé par une installation, sans pouvoir ordonner son démontage ou son interruption lorsque l'implantation est régulièrement autorisée."
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Liberté des réseaux, autorisation générale et spectre",
        "titre": "Droit à la fibre et fin du monopole interne d'immeuble",
        "nature": "Souplesse libérale",
        "base": "Art. 61 dir. (UE) 2018/1972 ; Règlement (UE) 2024/1309",
        "texte": (
            "Par dérogation à la loi n° 65-557 du 10 juillet 1965, et sans vote préalable de l'assemblée générale, le propriétaire ou le syndicat de copropriétaires ne peut s'opposer sans motif sérieux et légitime au raccordement d'un occupant à un réseau à très haute capacité aux frais de l'opérateur demandeur. "
            "L'infrastructure interne déployée est ouverte de manière transparente et non discriminatoire à tout opérateur commercial."
        ),
    },

    # =========================================================================
    # LIVRE II — ACCÈS, INTERCONNEXION, CONCURRENCE ET SERVICE UNIVERSEL (13-22)
    # =========================================================================
    {
        "num": 13,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Liberté de négociation d'accès et d'interconnexion",
        "nature": "UE",
        "base": "Art. 60 & 61 dir. (UE) 2018/1972",
        "texte": (
            "Les opérateurs de réseaux publics de communications électroniques ont le droit et, lorsque d'autres entreprises autorisées le demandent, "
            "l'obligation de négocier l'interconnexion de bonne foi afin d'assurer la fourniture et l'interopérabilité des services dans toute l'Union européenne. "
            "Les conditions techniques et tarifaires sont librement convenues entre les parties, sauf obligation asymétrique prononcée en application de l'article 14."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Régulation asymétrique strictement limitée aux opérateurs PSM",
        "nature": "UE",
        "base": "Art. 63, 67 & 68 dir. (UE) 2018/1972",
        "texte": (
            "L'autorité de régulation ne peut imposer d'obligations ex ante de transparence, de non-discrimination, de séparation comptable, d'accès ou d'encadrement tarifaire "
            "qu'aux seuls opérateurs désignés comme disposant d'une puissance significative sur un marché pertinent (PSM) à l'issue d'une analyse de marché conforme aux lignes directrices de la Commission européenne. "
            "Lorsque le marché est effectivement concurrentiel, toute obligation ex ante est immédiatement levée. "
            "Le présent article ne fait pas obstacle aux obligations symétriques d'accès au câblage interne et aux éléments de réseau jusqu'au premier point de concentration ou de distribution, imposées à toute entreprise en application de l'article 61, paragraphes 3 et 4, de la directive (UE) 2018/1972."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Exemption réglementaire des co-investissements fibre (Art. 76 CCEE)",
        "nature": "UE + Souplesse",
        "base": "Art. 76 dir. (UE) 2018/1972",
        "texte": (
            "Conformément à l'article 76 de la directive (UE) 2018/1972, lorsqu'un opérateur disposant d'une puissance significative sur le marché s'engage à ouvrir un nouveau réseau à très haute capacité "
            "au co-investissement dans des conditions équitables, raisonnables et non discriminatoires, l'autorité de régulation s'abstient d'imposer toute obligation tarifaire ou d'accès supplémentaire "
            "sur les éléments faisant l'objet du co-investissement."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Transition cuivre vers fibre sans blocage réglementaire",
        "nature": "UE + Souplesse",
        "base": "Art. 81 dir. (UE) 2018/1972",
        "texte": (
            "L'opérateur propriétaire du réseau historique en cuivre peut librement planifier son extinction progressive par zone dès lors qu'un réseau alternatif à très haute capacité "
            "est disponible et que les opérateurs tiers et utilisateurs finals bénéficient d'un préavis transparent conforme à l'article 81 de la directive (UE) 2018/1972."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Ressources de numérotation",
        "nature": "UE",
        "base": "Art. 93 & 94 dir. (UE) 2018/1972",
        "texte": (
            "L'autorité de régulation gère le plan national de numérotation de manière objective, transparente et non discriminatoire, "
            "en garantissant l'attribution des ressources dans un délai maximal de trois semaines, y compris pour l'utilisation extraterritoriale au sein de l'Union européenne."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Portabilité gratuite des numéros en un jour ouvrable",
        "nature": "UE",
        "base": "Art. 106 dir. (UE) 2018/1972",
        "texte": (
            "Tout utilisateur final a le droit de conserver son numéro fixe ou mobile lors d'un changement d'opérateur, sans frais directs pour l'utilisateur. "
            "Le portage et l'activation du numéro sont effectués dans un délai maximal d'un jour ouvrable à compter de la date convenue, avec une interruption de service ne pouvant excéder un jour ouvrable."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Service universel minimal : haut débit abordable par aide ciblée",
        "nature": "UE + Souplesse",
        "base": "Art. 84, 85 & 90 dir. (UE) 2018/1972",
        "texte": (
            "Le service universel des communications électroniques garantit à tous les consommateurs l'accès, à un prix abordable et en position déterminée, "
            "à un service d'accès adéquat à l'internet à haut débit et à des services de communications vocales, conformément à l'article 84 de la directive (UE) 2018/1972. "
            "Le caractère abordable pour les ménages à faibles revenus est assuré par des aides budgétaires directes ciblées financées sur le budget général de l'État ; "
            "les fonds sectoriels parafiscaux de service universel et les obligations obsolètes de cabines téléphoniques ou d'annuaires imprimés sont abrogés."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Appels d'urgence gratuits (112) et localisation de l'appelant",
        "nature": "UE",
        "base": "Art. 109 dir. (UE) 2018/1972",
        "texte": (
            "Tous les utilisateurs finals disposent d'un accès gratuit et ininterrompu aux services d'urgence via le numéro d'appel d'urgence unique européen 112 et les numéros d'urgence nationaux. "
            "Les opérateurs transmettent gratuitement aux centres de réception des appels d'urgence les informations de localisation de l'appelant (réseau et terminal) dès réception de l'appel."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Système d'alerte du public par réseau mobile",
        "nature": "UE",
        "base": "Art. 110 dir. (UE) 2018/1972",
        "texte": (
            "Les fournisseurs de services mobiles de communications interpersonnelles fondés sur la numérotation transmettent gratuitement aux utilisateurs finals situés dans une zone menacée "
            "les alertes publiques émises par les autorités compétentes en cas d'urgence majeure ou de catastrophe imminente, conformément à l'article 110 de la directive (UE) 2018/1972."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Accès, interconnexion, concurrence et service universel",
        "titre": "Tarifs de terminaison d'appel européens (Eurorates)",
        "nature": "UE",
        "base": "Art. 75 dir. (UE) 2018/1972 ; Règlement délégué (UE) 2021/654",
        "texte": (
            "Les tarifs maximaux uniques de terminaison d'appel vocal mobile et fixe à l'échelle de l'Union fixés par la Commission européenne en application de l'article 75 de la directive (UE) 2018/1972 "
            "s'appliquent directement sans décision tarifaire nationale supplémentaire."
        ),
    },

    # =========================================================================
    # LIVRE III — DROITS DES UTILISATEURS, INTERNET OUVERT ET VIE PRIVÉE (23-33)
    # =========================================================================
    {
        "num": 23,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Internet ouvert et itinérance européenne (application directe)",
        "nature": "UE",
        "base": "Règlements (UE) 2015/2120 (Internet ouvert) & 2022/612 (Roaming)",
        "texte": (
            "Les droits d'accès à un internet ouvert (neutralité du net) prévus par le règlement (UE) 2015/2120 et la suppression des frais d'itinérance dans l'Union européenne "
            "prévue par le règlement (UE) 2022/612 s'appliquent directement sur le territoire national sans restriction supplémentaire."
        ),
    },
    {
        "num": 24,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Liberté de communication et interdiction de la censure administrative",
        "nature": "Constitution",
        "base": "Art. 11 DDHC ; CC 2009-580 DC (Hadopi) & 2020-801 DC (Avia)",
        "texte": (
            (
                "Conformément à l'article 11 de la Déclaration des droits de l'homme et du citoyen, le blocage, le déréférencement ou le filtrage d'un service ou contenu illicite en ligne, ainsi que la suspension de l'accès d'un utilisateur, ne peuvent être ordonnés que par l'autorité judiciaire, dont les opérateurs exécutent sans délai les décisions et réquisitions. "
                "Hors procédure pénale, la mesure est ordonnée, à la demande de toute personne justifiant d'un intérêt ou du ministère public, par le président du tribunal judiciaire statuant selon la procédure accélérée au fond ou, en cas d'urgence, en référé ; "
                "elle est proportionnée, limitée à ce qui est strictement nécessaire pour faire cesser le dommage et prononcée pour une durée déterminée. "
                "Par exception, l'autorité administrative désignée par décret peut adresser les injonctions de retrait ou de blocage prévues par le règlement (UE) 2021/784 et par la loi pour les seuls contenus à caractère terroriste ou pédopornographique. "
                "Ces injonctions sont transmises sans délai à une personnalité qualifiée indépendante, désignée au sein de l'Autorité de régulation de la communication audiovisuelle et numérique. "
                "Celle-ci peut en saisir le juge administratif, qui statue en urgence. "
                "Le présent article s'applique sans préjudice des mesures prévues à l'article 66 du Code de la consommation minimal en application du règlement (UE) 2017/2394."
            )
        ),
    },
    {
        "num": 25,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Transparence contractuelle et fiche récapitulative UE",
        "nature": "UE",
        "base": "Art. 102 & 103 dir. (UE) 2018/1972",
        "texte": (
            "Avant qu'un consommateur ne soit lié par un contrat, le fournisseur lui remet gratuitement un récapitulatif contractuel concis et aisément lisible "
            "conforme au modèle unique de l'Union européenne (caractéristiques principales, prix, durée, conditions de renouvellement et de résiliation), "
            "sans qu'aucune mention ou formalité nationale supplémentaire ne puisse être exigée."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Durée maximale d'engagement (24 mois) et résiliation libre",
        "nature": "UE",
        "base": "Art. 105 dir. (UE) 2018/1972",
        "texte": (
            "La période d'engagement initial d'un contrat conclu avec un consommateur ne peut excéder vingt-quatre mois. "
            "En cas de reconduction tacite, le consommateur peut résilier le contrat à tout moment moyennant un préavis maximal d'un mois et sans frais. "
            "Toute modification unilatérale des conditions contractuelles non exclusivement favorable au consommateur lui ouvre un droit de résiliation sans frais dans un délai d'un mois."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Changement de fournisseur d'accès à internet",
        "nature": "UE",
        "base": "Art. 106 § 1 dir. (UE) 2018/1972",
        "texte": (
            "Lors d'un changement de fournisseur d'accès à l'internet, les fournisseurs cédant et receveur assurent la continuité du service et pilotent la migration "
            "de sorte que l'interruption de service ne dépasse pas un jour ouvrable."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Confidentialité des communications électroniques",
        "nature": "UE + Constitution",
        "base": "Art. 5 dir. 2002/58/CE (ePrivacy) ; Art. 2 DDHC",
        "texte": (
            (
                "La confidentialité des communications effectuées au moyen d'un réseau public de communications électroniques ainsi que des données relatives au trafic y afférentes est garantie. "
                "Il est interdit à toute personne autre que les utilisateurs concernés d'écouter, d'intercepter, de stocker ou de surveiller ces communications sans le consentement des utilisateurs, sauf autorisation légale strictement nécessaire et proportionnée prévue à l'article 30, par le Code de procédure pénale minimal ou par le Code de la sécurité intérieure minimal."
            )
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Données de trafic et de localisation",
        "nature": "UE",
        "base": "Art. 6 & 9 dir. 2002/58/CE",
        "texte": (
            "Les données relatives au trafic concernant les abonnés et les utilisateurs sont effacées ou rendues anonymes lorsqu'elles ne sont plus nécessaires "
            "à la transmission d'une communication, à la facturation ou aux paiements d'interconnexion. "
            "Les données de localisation autres que les données relatives au trafic ne peuvent être traitées qu'anonymisées ou avec le consentement révocable de l'utilisateur."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Conservation des données de connexion conforme à la Constitution et à la CJUE",
        "nature": "Constitution + UE",
        "base": "Art. 15 dir. 2002/58/CE ; CJUE La Quadrature du Net (2020) ; Art. 2 DDHC",
        "texte": (
            (
                "La conservation généralisée et indifférenciée permanente des données de trafic et de localisation est interdite. "
                "Seules peuvent être imposées : "
                "1° la conservation des données d'identité civile et des adresses IP attribuées à la source d'une connexion ; "
                "2° par décret du Premier ministre, une injonction temporaire et révisable de conservation généralisée en cas de menace grave, réelle et actuelle pour la sécurité nationale, d'une durée maximale d'un an renouvelable uniquement si la menace persiste, limitée au strict nécessaire et soumise au contrôle effectif et contraignant du Conseil d'État, saisi par tout intéressé ; "
                "3° la conservation rapide (gel) ou ciblée sur autorisation judiciaire pour la lutte contre la criminalité grave. "
                "Sur réquisition judiciaire prise dans le cadre d'une enquête ou d'une instruction pour la lutte contre la criminalité ou pour l'exécution d'une décision judiciaire de blocage de contenus illicites, les opérateurs communiquent sans délai, et au plus tard dans le délai fixé par l'autorité judiciaire, les données d'identification des abonnés et les données de connexion légalement conservées."
            )
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Prospection électronique (ePrivacy) et suppression de Bloctel",
        "nature": "UE + Souplesse",
        "base": "Art. 13 dir. 2002/58/CE ; Abrogation du dispositif Bloctel redondant",
        "texte": (
            "L'utilisation de systèmes automatisés d'appel ou de courrier électronique à des fins de prospection directe requiert le consentement préalable de l'abonné personne physique, "
            "sauf lorsque les coordonnées ont été recueillies directement dans le cadre d'une vente pour des produits ou services analogues avec faculté simple et gratuite d'opposition. "
            "La liste nationale étatique d'opposition au démarchage téléphonique (Bloctel) est abrogée au profit des outils de filtrage natifs et du droit d'opposition direct."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Sécurité des réseaux alignée sur NIS 2",
        "nature": "UE",
        "base": "Dir. (UE) 2022/2555 (NIS 2) ; Art. 4 dir. 2002/58/CE",
        "texte": (
            "Les opérateurs prennent les mesures techniques et organisationnelles proportionnées pour gérer les risques pesant sur la sécurité de leurs réseaux et services "
            "et notifient les incidents significatifs via le guichet unique national prévu par la directive (UE) 2022/2555, sans double déclaration réglementaire."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Droits des utilisateurs, internet ouvert et vie privée",
        "titre": "Liberté de chiffrement",
        "nature": "Liberté + Constitution",
        "base": "Art. 2 & 11 DDHC ; Fin des restrictions administratives à la cryptologie",
        "texte": (
            "L'utilisation, la fourniture, l'importation et l'exportation de moyens de cryptologie et de chiffrement de bout en bout sont libres. "
            "Aucune obligation d'affaiblissement du chiffrement ou de porte dérobée (backdoor) ne peut être imposée aux fournisseurs de réseaux ou de services."
        ),
    },

    # =========================================================================
    # LIVRE IV — SERVICES POSTAUX OUVERTS À LA CONCURRENCE (34-41)
    # =========================================================================
    {
        "num": 34,
        "livre": "Livre IV — Services postaux ouverts à la concurrence",
        "titre": "Ouverture intégrale du marché postal et fin de tout monopole",
        "nature": "UE + Souplesse",
        "base": "Art. 7 dir. 97/67/CE modifiée par dir. 2008/6/CE",
        "texte": (
            "Le marché intérieur des services postaux est intégralement ouvert à la concurrence. "
            "Conformément à l'article 7 de la directive 97/67/CE modifiée par la directive 2008/6/CE, aucun droit exclusif ou spécial ne peut être accordé ou maintenu "
            "pour l'établissement et la prestation de services postaux. "
            "La prestation de services postaux hors service universel est libre sur simple déclaration."
        ),
    },
    {
        "num": 35,
        "livre": "Livre IV — Services postaux ouverts à la concurrence",
        "titre": "Service universel postal au strict plancher UE (5 jours/semaine)",
        "nature": "UE + Souplesse",
        "base": "Art. 3 dir. 97/67/CE ; Suppression de l'obligation française de 6 jours/semaine",
        "texte": (
            "Le service universel postal garantit sur l'ensemble du territoire une levée et une distribution au moins cinq jours ouvrables par semaine — "
            "sauf circonstances ou conditions géographiques exceptionnelles — pour les envois postaux jusqu'à deux kilogrammes, les colis postaux jusqu'à dix kilogrammes "
            "ainsi que les envois recommandés et à valeur déclarée, conformément à l'article 3 de la directive 97/67/CE. "
            "L'obligation nationale de distribution six jours par semaine est abrogée. "
            "Les points de contact et d'accès sont répartis selon une densité tenant compte des besoins des utilisateurs, conformément à l'article 3, paragraphe 2, de la directive 97/67/CE. Cette densité est appréciée selon des critères de distance et de temps d'accès fixés par décret."
        ),
    },
    {
        "num": 36,
        "livre": "Livre IV — Services postaux ouverts à la concurrence",
        "titre": "Désignation concurrentielle du prestataire et fin du monopole de La Poste",
        "nature": "UE + Souplesse",
        "base": "Art. 4 dir. 97/67/CE modifiée par dir. 2008/6/CE",
        "texte": (
            (
                "Le monopole légal de désignation de La Poste pour le service universel postal est abrogé. "
                "L'État assure la fourniture du service universel soit par le libre jeu du marché, soit en désignant une ou plusieurs entreprises par appel d'offres ouvert, transparent et non discriminatoire pour tout ou partie du territoire ou des éléments du service universel. "
                "La Poste continue d'assurer le service universel, dans les conditions des articles 35 à 41, jusqu'à la prise de fonctions du prestataire désigné ou jusqu'à la décision constatant que le marché y pourvoit, et au plus tard trois ans après l'entrée en vigueur du présent code."
            )
        ),
    },
    {
        "num": 37,
        "livre": "Livre IV — Services postaux ouverts à la concurrence",
        "titre": "Liberté tarifaire postale et orientation vers les coûts",
        "nature": "UE + Souplesse",
        "base": "Art. 12 dir. 97/67/CE modifiée par dir. 2008/6/CE",
        "texte": (
            "Les tarifs des services postaux hors service universel sont entièrement libres. "
            "Les tarifs de chacun des services faisant partie du service universel sont abordables, transparents, non discriminatoires et orientés sur les coûts "
            "afin d'inciter à une prestation efficace, conformément à l'article 12 de la directive 97/67/CE."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Services postaux ouverts à la concurrence",
        "titre": "Accès non discriminatoire aux infrastructures postales",
        "nature": "UE",
        "base": "Art. 11 bis dir. 97/67/CE modifiée par dir. 2008/6/CE",
        "texte": (
            "Tout prestataire postal bénéficie, dans des conditions transparentes et non discriminatoires, de l'accès aux éléments d'infrastructure postale essentiels "
            "(code postal, base de données d'adresses, boîtes postales, boîtes aux lettres normalisées, informations de réexpédition et de retour) "
            "lorsque cet accès est nécessaire pour protéger les intérêts des utilisateurs ou promouvoir une concurrence effective."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Services postaux ouverts à la concurrence",
        "titre": "Séparation comptable et financement budgétaire transparent",
        "nature": "UE + Constitution",
        "base": "Art. 7 & 14 dir. 97/67/CE ; Art. 34 Constitution",
        "texte": (
            "Tout prestataire du service universel tient une comptabilité séparée distinguant clairement les services relevant du service universel de ceux qui n'en relèvent pas, "
            "afin d'exclure toute subvention croisée. "
            "Si le service universel génère une charge financière nette inéquitable vérifiée, sa compensation est assurée par des ressources prévues en loi de finances, dans le respect des règles de l'Union européenne relatives aux aides d'État."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Services postaux ouverts à la concurrence",
        "titre": "Suppression des charges d'aménagement du territoire non financées",
        "nature": "Souplesse libérale",
        "base": "Fin du maillage obligatoire de 17 000 points de contact imposé par la loi",
        "texte": (
            "L'obligation légale imposant à La Poste de maintenir un nombre minimal national de points de contact postaux est abrogée. "
            "Toute mission locale d'accueil ou de présence territoriale souhaitée par l'État ou une collectivité fait l'objet d'un contrat librement négocié et intégralement financé."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Services postaux ouverts à la concurrence",
        "titre": "Normes de qualité et traitement des réclamations postales",
        "nature": "UE",
        "base": "Art. 16 à 19 dir. 97/67/CE",
        "texte": (
            "Les prestataires de services postaux mettent à disposition des utilisateurs des procédures transparentes, simples et peu onéreuses de traitement des réclamations "
            "en cas de perte, vol, détérioration ou non-respect des normes de qualité du service universel, publiées annuellement. "
            "Les normes de qualité du service universel sont fixées par l'autorité de régulation. Leur respect fait l'objet d'un contrôle annuel par un organisme indépendant, dont les résultats sont publiés, conformément aux articles 16 et 17 de la directive 97/67/CE."
        ),
    },

    # =========================================================================
    # LIVRE V — RÉGULATEUR, RECOURS, FISCALITÉ ET DISPOSITIONS TRANSITOIRES (42-50)
    # =========================================================================
    {
        "num": 42,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Autorité de régulation nationale indépendante (ARCEP)",
        "nature": "UE",
        "base": "Art. 5 à 8 dir. (UE) 2018/1972 ; Art. 22 dir. 97/67/CE",
        "texte": (
            "L'Autorité de régulation des communications électroniques et des postes (ARCEP) est une autorité administrative indépendante dotée de la personnalité morale, "
            "juridiquement distincte et fonctionnellement indépendante de tout opérateur et de toute instruction politique dans l'exercice de ses missions prévues par le droit de l'Union européenne. "
            "Elle coopère avec la Commission européenne et l'Organe des régulateurs européens des communications électroniques (ORECE). "
            "Les comités consultatifs, observatoires et instances sectorielles redondants sont supprimés."
        ),
    },
    {
        "num": 43,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Règlement rapide des différends entre opérateurs (4 mois)",
        "nature": "UE",
        "base": "Art. 26 dir. (UE) 2018/1972",
        "texte": (
            "En cas de différend entre entreprises relatif aux obligations découlant du présent code, l'autorité de régulation rend une décision contraignante "
            "dans les plus brefs délais et en tout état de cause dans un délai maximal de quatre mois, sauf circonstances exceptionnelles, conformément à l'article 26 de la directive (UE) 2018/1972."
        ),
    },
    {
        "num": 44,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Droit au recours juridictionnel effectif",
        "nature": "Constitution + UE",
        "base": "Art. 16 DDHC ; Art. 31 dir. (UE) 2018/1972",
        "texte": (
            "Toute entreprise ou utilisateur affecté par une décision de l'autorité de régulation dispose d'un droit de recours effectif devant un organe juridictionnel indépendant "
            "statuant en fait et en droit, conformément à l'article 31 de la directive (UE) 2018/1972 et à l'article 16 de la Déclaration des droits de l'homme et du citoyen. "
            "Les recours contre les actes réglementaires, autorisations d'utilisation de fréquences, sanctions et décisions de police spéciale relèvent de la juridiction administrative ; "
            "les litiges relatifs aux contrats d'abonnement, aux dommages privés et aux troubles anormaux de voisinage relèvent de la juridiction judiciaire, les décisions de règlement de différends de l'article 43 relevant de la cour d'appel de Paris. "
            "Cette répartition de compétence s'applique dans les départements, régions et collectivités d'outre-mer ainsi qu'en Nouvelle-Calédonie, sous réserve des compétences propres attribuées à leurs institutions par leurs statuts organiques."
        ),
    },
    {
        "num": 45,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Sanctions proportionnées et dépénalisation formelle",
        "nature": "UE + Souplesse",
        "base": "Art. 29 dir. (UE) 2018/1972 ; Art. 8 DDHC",
        "texte": (
            (
                "Après mise en demeure restée infructueuse, la formation restreinte de l'autorité de régulation peut prononcer une sanction pécuniaire, à l'issue d'une procédure contradictoire. "
                "Cette formation est composée de membres n'ayant pris part ni à la mise en demeure ni aux poursuites. "
                "La sanction tient compte de la gravité et de la durée du manquement, des avantages qui en ont été tirés et de la situation de l'entreprise. "
                "Elle est plafonnée à 3 % du chiffre d'affaires hors taxes du dernier exercice clos, ou à 5 % en cas de récidive. "
                "Il y a récidive lorsqu'un manquement à la même obligation est commis dans les cinq ans suivant une sanction devenue définitive. "
                "Les dispositions pénales relatives aux défauts de déclaration ou de notification sont abrogées. "
                "Demeurent punis, outre les infractions prévues par le code pénal, le fait de méconnaître les obligations des articles 24, 28, 29 et 30 — notamment le refus ou le retard injustifié d'exécuter une réquisition judiciaire de communication de données d'identification ou une décision judiciaire de blocage de contenus illicites — ou des 2° et 3° de l'article 49, dans les conditions prévues par les dispositions pénales que maintient le 4° de cet article. "
                "Est puni de six mois d'emprisonnement et de 30 000 € d'amende le fait d'utiliser une fréquence sans l'autorisation requise, de brouiller un service autorisé, ou de céder ou d'utiliser un dispositif conçu à cette fin, hors les besoins de l'ordre public, de la défense et de la sécurité nationales et du service public de la justice."
            )
        ),
    },
    {
        "num": 46,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Taxes administratives plafonnées aux coûts et consentement à l'impôt",
        "nature": "UE + Constitution",
        "base": "Art. 16 & 42 dir. (UE) 2018/1972 ; Art. 14 DDHC & Art. 34 Const.",
        "texte": (
            "Conformément aux articles 16 et 42 de la directive (UE) 2018/1972, les taxes administratives imposées aux opérateurs couvrent exclusivement les coûts administratifs globaux "
            "de gestion, de contrôle et d'exécution du régime d'autorisation générale, et les redevances d'utilisation du spectre ou de numérotation visent uniquement à assurer l'utilisation optimale de ces ressources. "
            "Conformément à l'article 14 de la Déclaration des droits de l'homme et du citoyen et à l'article 34 de la Constitution, aucune imposition ne peut être établie sur les opérateurs sans loi. L'affectation d'une ressource à un tiers relève de la loi de finances, conformément à la loi organique relative aux lois de finances."
        ),
    },
    {
        "num": 47,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Non-rétroactivité et respect des droits d'usage acquis",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC (sécurité juridique)",
        "texte": (
            "Les autorisations d'utilisation de fréquences radioélectriques, les conventions d'interconnexion, les délégations de service public de réseaux d'initiative publique "
            "et les contrats d'abonnement conclus avant l'entrée en vigueur du présent code demeurent régis par leurs stipulations initiales jusqu'à leur échéance, "
            "sauf accord exprès des parties pour appliquer les dispositions plus favorables du présent code. "
            "Par dérogation, les articles 18, 20, 21, 26 (deuxième et troisième phrases) et 27 s'appliquent aux contrats en cours dès l'entrée en vigueur du présent code."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Suppression de la surcouche réglementaire et des arrêtés techniques obsolètes",
        "nature": "Souplesse libérale",
        "base": "Simplification normative",
        "texte": (
            "Aucune disposition réglementaire ne peut ajouter de formalité déclarative, de taxe, de norme technique nationale ou de restriction commerciale "
            "aux exigences directement issues du présent code et des actes européens visés, sauf lorsque cette mesure est nécessaire à la transposition ou à la mise en œuvre du droit de l'Union européenne, à la défense nationale ou à la sécurité publique."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Abrogation du Code des postes et des communications électroniques antérieur et clauses de survie",
        "nature": "Codification",
        "base": "Abrogation des 733 articles du CPCE en vigueur sous réserve de survie ANFR/sécurité",
        "texte": (
            (
                (
                    "Sont abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 733 articles des parties législative et réglementaire du Code des postes et des communications électroniques en vigueur ainsi que toutes les dispositions réglementaires contraires ou redondantes. "
                    "Demeurent en vigueur, jusqu'à leur recodification, les dispositions relatives : "
                    "1° à l'Agence nationale des fréquences, à la répartition des bandes entre administrations et aux fréquences de défense et de sécurité ; "
                    "2° aux servitudes radioélectriques et à la protection des câbles sous-marins ; "
                    "3° à l'autorisation préalable des équipements de réseaux mobiles au titre de la défense et de la sécurité nationale, ainsi qu'aux obligations des opérateurs relatives à la défense, à la sécurité publique et aux interceptions légales ; "
                    "4° aux sanctions pénales mentionnées à l'article 45 ; "
                    "5° au régime d'attribution, de gestion, de suppression ou de transfert des noms de domaine des extensions nationales ainsi qu'à l'action en revendication y afférente (articles L. "
                    "45 à L. "
                    "45-8 du code abrogé) et à la procédure contradictoire d'enquête applicable aux servitudes prévues à l'article 9. "
                    "Une table de concordance est publiée au Journal officiel. "
                    "Demeurent également en vigueur les articles L. "
                    "130 à L. "
                    "135 du code antérieur relatifs à la composition, à la formation restreinte, aux garanties d'indépendance et au fonctionnement de l'Autorité de régulation."
                )
            )
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Entrée en vigueur",
        "nature": "Codification",
        "base": "Art. 34 Constitution",
        "texte": (
            "Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Régulateur, recours, fiscalité et dispositions transitoires",
        "titre": "Coordination inter-codes",
        "nature": "Codification",
        "base": "Sécurité juridique — Urbanisme, copropriété & missions de La Poste",
        "texte": (
            "Les dispenses et droits prévus aux articles 6, 9 et 12 s'appliquent par dérogation au code de l'urbanisme, au code de la voirie routière et à la loi n° 65-557 du 10 juillet 1965, dans la limite des réserves qu'ils prévoient. "
            "Les missions de service public de La Poste prévues par la loi n° 90-568 du 2 juillet 1990, ainsi que par l'article L. 518-25 du code monétaire et financier, ne sont pas affectées par l'article 36."
        ),
    },
]
