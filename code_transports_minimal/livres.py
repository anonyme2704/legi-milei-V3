# -*- coding: utf-8 -*-
"""
Code des transports minimal (V1.0 — 60 articles, 5 Livres).
Remplace les 9 178 articles (1 050 370 mots) du Code des transports en vigueur.
100 % compatible avec le socle UE (2012/34, 2016/2370 4e paquet, 2016/798 sécurité ferroviaire,
2009/12 aéroports, 2009/16 ports, règlements 1370/2007, 1071/2009, 1072/2009, 561/2006, 1008/2008, 2017/352)
et 100 % adoptable par simple loi ordinaire (Art. 2, 4, 8, 14, 16, 17 DDHC ; Préambule 1946 ; Art. 34, 72 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — LIBERTÉ DE CIRCULATION, MOBILITÉS ET CONTINUITÉ (1-12)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Liberté d'aller et venir et liberté d'entreprise dans les transports",
        "nature": "Constitution + UE",
        "base": "Art. 2 & 4 DDHC ; Art. 90 à 100 TFUE",
        "texte": (
            "La liberté d'aller et venir et la liberté d'entreprendre garantissent à chacun le libre choix de son mode de déplacement et de transport de marchandises, "
            "conformément aux articles 2 et 4 de la Déclaration des droits de l'homme et du citoyen et au marché intérieur de l'Union européenne. "
            "L'exercice d'une activité de transport est libre sous les seules conditions de sécurité, d'assurance et de concurrence loyale prévues par le présent code et les règlements européens."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Abrogation des zones à faibles émissions (ZFE) obligatoires",
        "nature": "Souplesse libérale",
        "base": "Art. 2 & 4 DDHC ; Fin de l'interdiction nationale automatique des véhicules Crit'Air",
        "texte": (
            "L'obligation légale imposant aux collectivités territoriales d'instaurer des zones à faibles émissions mobilité (ZFE-m) "
            "et les interdictions nationales automatiques de circulation fondées sur les vignettes Crit'Air sont abrogées. "
            "Le respect des valeurs limites européennes de qualité de l'air est assuré par des mesures proportionnées et non confiscatoires qui ne privent pas les ménages de l'usage de leur véhicule légalement immatriculé."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Libre administration des autorités organisatrices de la mobilité (AOM)",
        "nature": "Constitution + UE",
        "base": "Art. 72 Constitution ; Règlement (CE) n° 1370/2007 (OSP)",
        "texte": (
            "Conformément à l'article 72 de la Constitution, les régions et collectivités territoriales organisent librement leurs services publics de transport de voyageurs "
            "dans le cadre du règlement (CE) n° 1370/2007. Elles attribuent leurs contrats de service public par appel d'offres ouvert et concurrentiel, "
            "sans aucune obligation de recourir à un opérateur historique ni de planification bureaucratique nationale (plans de mobilité obligatoires abrogés)."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Fin des monopoles historiques RATP et SNCF sur les transports publics",
        "nature": "UE + Souplesse",
        "base": "Règlement (CE) n° 1370/2007 modifié par (UE) 2016/2338",
        "texte": (
            "Tout monopole légal d'exploitation des réseaux de transport urbain, suburbain ou régional (notamment en Île-de-France et sur les trains régionaux) est abrogé. "
            "Les contrats de service public sont attribués par mise en concurrence transparente ouverte à tout opérateur établi dans l'Union européenne."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Service minimum garanti en heures de pointe (conciliation constitutionnelle)",
        "nature": "Constitution",
        "base": "Principe constitutionnel de continuité du service public (CC 79-105 DC & 2007-556 DC) ; Préambule 1946",
        "texte": (
            "Dans les services publics de transport terrestre et aérien de voyageurs, l'exercice du droit de grève est concilié avec la continuité du service public "
            "et la liberté d'aller et venir par une déclaration individuelle obligatoire de participation au moins quarante-huit heures à l'avance. "
            "L'opérateur organise un plan de transport adapté garantissant au minimum 50 % du trafic aux heures de pointe ; en cas d'insuffisance, "
            "des réquisitions strictement proportionnées aux postes indispensables à la sécurité et au service minimum peuvent être prononcées sous contrôle du juge des référés."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Droits des passagers (application directe des règlements européens)",
        "nature": "UE",
        "base": "Règlements (CE) 261/2004 (air), (UE) 2021/782 (rail), (UE) 181/2011 (bus), (UE) 1177/2010 (mer)",
        "texte": (
            "Les droits des passagers en matière d'information, d'assistance, de remboursement, de réacheminement et d'indemnisation en cas de retard, d'annulation ou de refus d'embarquement, "
            "ainsi que les droits des personnes à mobilité réduite, sont directement régis par les règlements européens en vigueur pour chaque mode de transport, sans surcouche nationale."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Ouverture des données de mobilité et billettique multimodale (MaaS)",
        "nature": "UE + Souplesse",
        "base": "Règlement délégué (UE) 2017/1926 ; Open data mobilités",
        "texte": (
            "Tous les opérateurs de transport public et gestionnaires d'infrastructures publient gratuitement et en temps réel leurs horaires, tarifs, disponibilités et perturbations "
            "sur le point d'accès national en données ouvertes conformément au règlement délégué (UE) 2017/1926, et ouvrent leurs interfaces de vente de titres aux plateformes numériques tierces à des conditions non discriminatoires."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Liberté des mobilités partagées et du covoiturage",
        "nature": "Souplesse libérale",
        "base": "Liberté contractuelle ; Suppression des autorisations locales redondantes",
        "texte": (
            "Le covoiturage avec partage de frais, l'autopartage et les services privés de mobilités douces sont libres. "
            "L'occupation du domaine public pour le stationnement de flottes en libre-service fait l'objet d'une procédure transparente et non discriminatoire sans monopole."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Enquêtes techniques indépendantes sur les accidents",
        "nature": "UE",
        "base": "Règl. (UE) 996/2010 (air) ; Dir. (UE) 2016/798 (rail) ; Dir. 2009/18/CE (mer)",
        "texte": (
            "Les enquêtes techniques indépendantes à la suite d'accidents graves de transport aérien, ferroviaire ou maritime sont conduites à seule fin d'améliorer la sécurité, "
            "indépendamment de toute enquête judiciaire, conformément aux textes européens applicables."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Transport de marchandises dangereuses (alignement strict UE)",
        "nature": "UE",
        "base": "Dir. 2008/68/CE (ADR/RID/ADN)",
        "texte": (
            "Le transport intérieur de marchandises dangereuses par route, rail et voie navigable est exclusivement régi par la directive 2008/68/CE et les accords internationaux ADR, RID et ADN, "
            "sans prescription nationale supplémentaire."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Liberté tarifaire et suppression des obligations de bilans carbone transport",
        "nature": "Souplesse libérale",
        "base": "Fin des obligations nationales d'affichage GES sur chaque titre/facture transport",
        "texte": (
            "Hors contrats de service public, les prix des prestations de transport de voyageurs et de marchandises sont entièrement libres. "
            "L'obligation nationale d'afficher un calcul réglementaire d'émissions de gaz à effet de serre sur chaque billet ou facture de transport est abrogée."
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Liberté de circulation, mobilités et continuité",
        "titre": "Application directe du droit européen des aides d'État et infrastructures RTE-T",
        "nature": "UE",
        "base": "Règlement (UE) 2024/1679 (RTE-T) ; Art. 93 & 107 TFUE",
        "texte": (
            "Les normes techniques du réseau transeuropéen de transport (RTE-T) et la compatibilité des aides publiques aux infrastructures s'appliquent directement "
            "selon le droit de l'Union européenne."
        ),
    },

    # =========================================================================
    # LIVRE II — TRANSPORTS FERROVIAIRES OUVERTS À LA CONCURRENCE (13-24)
    # =========================================================================
    {
        "num": 13,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Espace ferroviaire unique et libre accès (open access)",
        "nature": "UE",
        "base": "Art. 10 dir. 2012/34/UE modifiée par dir. (UE) 2016/2370 (4e paquet)",
        "texte": (
            "Conformément à la directive 2012/34/UE modifiée par la directive (UE) 2016/2370, toute entreprise ferroviaire titulaire d'une licence européenne "
            "bénéficie d'un droit d'accès équitable, non discriminatoire et transparent à l'infrastructure ferroviaire française pour exploiter tous types de services de fret "
            "et de services intérieurs ou internationaux de transport ferroviaire de voyageurs, y compris à grande vitesse."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Indépendance stricte du gestionnaire d'infrastructure",
        "nature": "UE",
        "base": "Art. 7 & 7 bis dir. 2012/34/UE modifiée par dir. (UE) 2016/2370",
        "texte": (
            "Le gestionnaire de l'infrastructure ferroviaire est juridiquement et financièrement indépendant de toute entreprise ferroviaire exploitante. "
            "Ses fonctions essentielles — notamment la répartition des capacités (sillons) et la tarification de l'infrastructure — sont exercées en totale indépendance décisionnelle, "
            "toute subvention croisée ou partage d'informations confidentielles avec un opérateur historique étant strictement interdit."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Accès non discriminatoire aux gares et installations de service",
        "nature": "UE",
        "base": "Art. 13 dir. 2012/34/UE",
        "texte": (
            "Les exploitants de gares de voyageurs, terminaux de marchandises, voies de garage, installations d'entretien et de ravitaillement "
            "fournissent à toutes les entreprises ferroviaires un accès non discriminatoire aux installations de service et aux prestations associées, "
            "à des tarifs transparents orientés sur les coûts majorés d'un bénéfice raisonnable."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Redevances ferroviaires transparentes et pro-concurrence",
        "nature": "UE + Souplesse",
        "base": "Art. 29 à 32 dir. 2012/34/UE",
        "texte": (
            "Les redevances d'utilisation de l'infrastructure ferroviaire pour l'ensemble des prestations minimales sont fixées au coût directement imputable à l'exploitation du service ferroviaire, "
            "conformément à l'article 31 de la directive 2012/34/UE. Toute majoration de marché est soumise à l'approbation préalable de l'Autorité de régulation des transports "
            "et ne peut exclure des segments de marché ni dissuader l'entrée de nouveaux concurrents."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Licence d'entreprise ferroviaire européenne",
        "nature": "UE",
        "base": "Art. 17 à 25 dir. 2012/34/UE",
        "texte": (
            "Une licence d'entreprise ferroviaire délivrée par tout État membre de l'Union européenne est valable de plein droit sur l'ensemble du réseau français "
            "dès lors que l'entreprise remplit les conditions harmonisées d'honorabilité, de capacité financière, de capacité professionnelle et de couverture de responsabilité civile."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Sécurité ferroviaire et certificat de sécurité unique européen",
        "nature": "UE",
        "base": "Art. 10 & 16 dir. (UE) 2016/798",
        "texte": (
            "L'accès au réseau est subordonné à la détention d'un certificat de sécurité unique délivré par l'Agence de l'Union européenne pour les chemins de fer (ERA) "
            "ou, pour les opérations strictement nationales, par l'autorité nationale de sécurité conformément à l'article 10 de la directive (UE) 2016/798. "
            "L'autorisation de mise sur le marché du matériel roulant relève directement des spécifications techniques d'interopérabilité européennes (dir. 2016/797), les règles techniques nationales redondantes étant abrogées."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Mise en concurrence des TER et transfert du matériel roulant",
        "nature": "UE + Souplesse",
        "base": "Règlement (CE) n° 1370/2007 ; Art. 72 Const.",
        "texte": (
            "Lors de l'attribution concurrentielle d'un service régional ou national de transport ferroviaire, les matériels roulants financés par l'autorité organisatrice "
            "sont mis à disposition du nouvel exploitant dans des conditions transparentes et neutres, sans surcoût ni blocage de l'opérateur sortant."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Concession libre des petites lignes ferroviaires locales",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Ouverture à la gestion privée ou locale",
        "texte": (
            "Les régions peuvent librement reprendre la gestion, concéder à un opérateur privé ou convertir en voie dédiée tout tronçon ferroviaire d'intérêt local "
            "afin de réduire les coûts d'entretien et d'adapter l'offre aux besoins réels des usagers."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Droit commun du travail dans le secteur ferroviaire",
        "nature": "Souplesse libérale",
        "base": "Fin des décrets statutaires ferroviaires dérogatoires ; Renvoi Code du travail minimal",
        "texte": (
            "Les personnels des entreprises ferroviaires et du gestionnaire d'infrastructure relèvent exclusivement du Code du travail minimal et des contrats librement négociés, "
            "sans régime statutaire réglementaire dérogatoire pour les recrutements intervenant après l'entrée en vigueur du présent code."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Conducteurs de trains : licence européenne harmonisée",
        "nature": "UE",
        "base": "Dir. 2007/59/CE",
        "texte": (
            "La certification des conducteurs de trains est exclusivement régie par la directive 2007/59/CE (licence européenne reconnue dans toute l'Union et attestation complémentaire d'infrastructure)."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Ouverture de la distribution de billets ferroviaires",
        "nature": "Souplesse libérale",
        "base": "Concurrence sur la billetterie ferroviaire",
        "texte": (
            "Toute entreprise ferroviaire commercialisant des billets au public donne un accès technique et commercial non discriminatoire à son inventaire et à ses tarifs "
            "aux agences de voyages et plateformes numériques tierces, sans exclusivité au profit de sa propre plateforme."
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Transports ferroviaires ouverts à la concurrence",
        "titre": "Liberté du fret ferroviaire et des embranchements particuliers",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) n° 913/2010 (corridors de fret)",
        "texte": (
            "L'exploitation des services de fret ferroviaire et le raccordement des embranchements industriels particuliers bénéficient d'une allocation transparente des sillons "
            "et des corridors européens de fret, sans obligation de recourir à un opérateur public."
        ),
    },

    # =========================================================================
    # LIVRE III — TRANSPORT ROUTIER, TAXIS, VTC ET AUTOCARS LIBÉRÉS (25-36)
    # =========================================================================
    {
        "num": 25,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Libéralisation intégrale des taxis et VTC (statut unique)",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Abrogation du numerus clausus ADS, de la maraude réservée et des quotas",
        "texte": (
            "La distinction réglementaire entre taxi et voiture de transport avec chauffeur (VTC), le contingentement des autorisations de stationnement (licences ADS), "
            "le monopole de la maraude, les quotas locaux et les délais d'attente imposés sont abrogés. "
            "L'activité de transport particulier de personnes est libre sur simple enregistrement électronique justifiant du permis de conduire B, "
            "d'une assurance responsabilité civile professionnelle, d'un contrôle technique à jour et d'un bulletin n° 2 du casier judiciaire vierge d'infractions incompatibles."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Liberté tarifaire et transparence du transport particulier",
        "nature": "Souplesse libérale",
        "base": "Fin des tarifs préfectoraux imposés",
        "texte": (
            "Les tarifs des courses de transport particulier de personnes sont librement fixés par le conducteur ou la plateforme, "
            "sous la seule obligation d'afficher le prix forfaitaire ou le barème kilométrique de manière claire avant la prise en charge."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Accompagnement patrimonial transitoire des licences de taxi acquises à titre onéreux",
        "nature": "Constitution",
        "base": "Art. 17 DDHC (sécurité patrimoniale)",
        "texte": (
            "Une loi de finances organise un mécanisme transitoire d'amortissement fiscal exceptionnel ou de compensation plafonnée au bénéfice des artisans taxis "
            "ayant acquis à titre onéreux une autorisation de stationnement avant la promulgation du présent code et ne l'ayant pas encore amortie."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Liberté totale des autocars librement organisés (fin du seuil de 100 km)",
        "nature": "Souplesse libérale",
        "base": "Suppression du seuil de 100 km et du droit de veto régional/ART",
        "texte": (
            "Tout transporteur routier titulaire d'une licence communautaire peut librement créer et exploiter toute ligne régulière d'autocar sur le territoire national, "
            "quelle que soit la distance parcourue, sans déclaration préalable à l'Autorité de régulation des transports ni possibilité de limitation ou d'interdiction par une région. "
            "L'accès aux gares routières est garanti de manière transparente et non discriminatoire."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Transport routier de marchandises : application directe des règlements UE",
        "nature": "UE",
        "base": "Règlements (CE) n° 1071/2009 & n° 1072/2009 (Paquet Mobilité)",
        "texte": (
            "L'accès à la profession de transporteur routier, la licence communautaire, le cabotage et les transports internationaux de marchandises par route "
            "sont directement régis par les règlements (CE) n° 1071/2009 et n° 1072/2009, sans registre ou formalité nationale redondante."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Temps de conduite, repos et tachygraphe (strict socle UE)",
        "nature": "UE",
        "base": "Règlements (CE) n° 561/2006 & (UE) n° 165/2014",
        "texte": (
            "Les durées maximales de conduite, pauses, temps de repos et règles d'utilisation du tachygraphe dans les transports routiers "
            "sont exclusivement régis par les règlements européens en vigueur."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Liberté de circulation du fret routier et fin des interdictions arbitraires",
        "nature": "Souplesse libérale",
        "base": "Art. 34 TFUE (libre circulation des marchandises)",
        "texte": (
            "Les interdictions générales de circulation des véhicules de transport de marchandises le samedi soir, le dimanche et les jours fériés sont abrogées, "
            "sauf restrictions ponctuelles strictement justifiées par la sécurité routière lors de pics exceptionnels de trafic."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Contrats de transport routier libres (fin des contrats types réglementaires)",
        "nature": "Souplesse libérale",
        "base": "Liberté contractuelle ; Suppression des contrats types par décret",
        "texte": (
            "Les conditions commerciales, délais d'attente, indexation carburant et plafonds d'indemnisation des contrats de transport routier de marchandises "
            "sont librement négociés par les parties dans le respect de la convention CMR pour les transports internationaux. Les contrats types réglementaires supplétifs sont abrogés."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Commissionnaires de transport : liberté d'exercice",
        "nature": "Souplesse libérale",
        "base": "Dir. 2006/123/CE ; Fin du registre spécifique des commissionnaires",
        "texte": (
            "L'activité de commissionnaire de transport et d'organisateur logistique s'exerce librement sans condition de diplôme ni inscription sur un registre professionnel spécifique."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Concessions autoroutières et péages (Eurovignette UE)",
        "nature": "UE",
        "base": "Dir. 1999/62/CE modifiée par (UE) 2022/362 ; Code de la commande publique minimal",
        "texte": (
            "La construction, l'exploitation et la tarification des infrastructures autoroutières concédées relèvent du Code de la commande publique minimal "
            "et des plafonds de transparence de la directive 1999/62/CE. Les concessions en cours sont respectées jusqu'à leur terme."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Circulation et déploiement des véhicules autonomes",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2019/2144 ; Innovation mobilités",
        "texte": (
            "Tout véhicule à délégation de conduite homologué selon les normes techniques de l'Union européenne ou de la CEE-ONU peut circuler librement sur les voies ouvertes à la circulation publique, "
            "la responsabilité civile du fabricant ou de l'exploitant du système automatisé s'appliquant pendant l'activation du mode autonome."
        ),
    },
    {
        "num": 36,
        "livre": "Livre III — Transport routier, taxis, VTC et autocars libérés",
        "titre": "Véhicules de transport sanitaire : ouverture concurrentielle",
        "nature": "Souplesse libérale",
        "base": "Fin des quotas départementaux d'ambulances/VSL",
        "texte": (
            "Les quotas administratifs départementaux limitant le nombre d'ambulances et de véhicules sanitaires légers (VSL) sont abrogés ; "
            "tout opérateur satisfaisant aux normes sanitaires et de sécurité d'équipement peut exercer librement."
        ),
    },

    # =========================================================================
    # LIVRE IV — AVIATION CIVILE, NAVIGATION MARITIME ET FLUVIALE (37-49)
    # =========================================================================
    {
        "num": 37,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Liberté des liaisons aériennes et abrogation de l'interdiction des vols courts",
        "nature": "UE + Souplesse",
        "base": "Règlement (CE) n° 1008/2008 ; Abrogation art. L. 6412-3 (Loi Climat 2021)",
        "texte": (
            "Conformément au règlement (CE) n° 1008/2008, tout transporteur aérien titulaire d'une licence d'exploitation européenne exploite librement toute liaison aérienne intérieure ou intra-européenne "
            "et fixe librement ses tarifs. L'interdiction nationale des vols intérieurs en cas d'alternative ferroviaire inférieure à deux heures trente est abrogée."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Sécurité aérienne et drones : application directe du règlement AESA",
        "nature": "UE",
        "base": "Règlement (UE) 2018/1139 (AESA) & Règlement d'exécution (UE) 2019/947 (drones)",
        "texte": (
            "La navigabilité des aéronefs, les licences de pilotes, l'exploitation aérienne, la gestion du trafic aérien et l'utilisation des aéronefs sans équipage à bord (drones) "
            "sont directement régis par les règlements européens de l'Agence de l'Union européenne pour la sécurité aérienne (AESA), sans surcouche réglementaire nationale."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Redevances aéroportuaires transparentes et non discriminatoires",
        "nature": "UE",
        "base": "Art. 3, 6 & 7 dir. 2009/12/CE",
        "texte": (
            "Conformément à la directive 2009/12/CE, les redevances aéroportuaires des aéroports dépassant cinq millions de passagers par an ou du principal aéroport national "
            "ne créent aucune discrimination entre usagers, font l'objet d'une consultation annuelle transparente avec les compagnies aériennes "
            "et sont contrôlées par l'Autorité de régulation des transports."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Ouverture de l'assistance en escale et des créneaux horaires",
        "nature": "UE",
        "base": "Dir. 96/67/CE (assistance en escale) ; Règl. (CEE) n° 95/93 (créneaux)",
        "texte": (
            "Les services d'assistance en escale dans les aéroports sont ouverts à la concurrence conformément à la directive 96/67/CE, "
            "et l'attribution des créneaux horaires dans les aéroports coordonnés est assurée par un coordonnateur indépendant conformément au règlement (CEE) n° 95/93."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Continuité du contrôle aérien et des survols européens",
        "nature": "Constitution + UE",
        "base": "Ciel unique européen ; CC 2007-556 DC",
        "texte": (
            "La déclaration individuelle de participation à une grève quarante-huit heures à l'avance prévue à l'article 5 s'applique aux personnels du contrôle de la navigation aérienne. "
            "Le service minimum garantit en toutes circonstances la sécurité des vols et la continuité des survols de l'espace aérien français."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Ouverture à la concurrence des services portuaires (fin des monopoles dockers)",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2017/352 (Services portuaires)",
        "texte": (
            "Conformément au règlement (UE) 2017/352, l'accès au marché des services portuaires — manutention de cargaisons, remorquage, lamanage, soutage et pilotage — "
            "est ouvert à la concurrence dans tous les ports maritimes français. "
            "Toute priorité d'embauche corporatiste ou monopole de manutention portuaire est abrogé, les opérateurs recrutant librement leurs personnels selon le Code du travail minimal."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Contrôle maritime par l'État du port et sécurité maritime",
        "nature": "UE",
        "base": "Dir. 2009/16/CE (contrôle par l'État du port) ; Conventions OMI (SOLAS, MARPOL)",
        "texte": (
            "Les navires faisant escale dans un port français sont soumis au régime harmonisé d'inspection, d'immobilisation et de transparence du contrôle par l'État du port "
            "prévu par la directive 2009/16/CE et les conventions internationales de l'Organisation maritime internationale."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Pavillon français et Registre international français (RIF) compétitif",
        "nature": "UE + Souplesse",
        "base": "Convention du travail maritime (MLC 2006) ; Compétitivité maritime",
        "texte": (
            "L'immatriculation sous pavillon français et au Registre international français (RIF) est simplifiée par voie électronique en quarante-huit heures "
            "et alignée sur les seules normes sociales et techniques de la Convention du travail maritime (MLC 2006) et du droit de l'Union européenne, "
            "sans quota national d'équipage au-delà des exigences de sûreté du commandement."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Libre prestation des services maritimes et cabotage UE",
        "nature": "UE",
        "base": "Règlements (CEE) n° 4055/86 & n° 3577/92 (cabotage maritime)",
        "texte": (
            "Les transports maritimes internationaux et le cabotage maritime sont libres pour tout armateur communautaire conformément aux règlements européens en vigueur."
        ),
    },
    {
        "num": 46,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Gestion autonome et ouverture du capital des ports et aéroports",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Const. ; Gestion concurrentielle des infrastructures",
        "texte": (
            "L'État et les collectivités territoriales peuvent librement concéder l'exploitation des terminaux portuaires et aéroports ou ouvrir le capital des sociétés gestionnaires "
            "selon le Code de la commande publique minimal, sans obligation de statut d'établissement public."
        ),
    },
    {
        "num": 47,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Liberté de la navigation fluviale et recentrage de VNF",
        "nature": "UE + Souplesse",
        "base": "Dir. (UE) 2016/1629 (bateaux de navigation intérieure)",
        "texte": (
            "Le transport fluvial de marchandises et de passagers est libre dans le respect des prescriptions techniques européennes (dir. 2016/1629). "
            "Voies navigables de France (VNF) est recentré sur l'entretien et l'exploitation technique du réseau, les péages étant strictement orientés sur les coûts d'entretien."
        ),
    },
    {
        "num": 48,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Navigation de plaisance simplifiée",
        "nature": "Souplesse libérale",
        "base": "Dir. 2013/53/UE (bateaux de plaisance)",
        "texte": (
            "La mise sur le marché des bateaux de plaisance relève exclusivement de la directive 2013/53/UE. "
            "L'enregistrement des navires de plaisance s'effectue gratuitement en ligne, sans acte de francisation redondant."
        ),
    },
    {
        "num": 49,
        "livre": "Livre IV — Aviation civile, navigation maritime et fluviale",
        "titre": "Sûreté des transports (alignement strict UE)",
        "nature": "UE",
        "base": "Règlements (CE) n° 300/2008 (sûreté aviation) & n° 725/2004 (sûreté maritime)",
        "texte": (
            "Les mesures de sûreté aéroportuaire et portuaire contre les actes illicites sont directement régies par les règlements européens en vigueur."
        ),
    },

    # =========================================================================
    # LIVRE V — RÉGULATEUR, FISCALITÉ TRANSPARENTE ET TRANSITION (50-60)
    # =========================================================================
    {
        "num": 50,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Autorité de régulation des transports (ART) indépendante et recentrée",
        "nature": "UE",
        "base": "Art. 55 & 56 dir. 2012/34/UE ; Art. 11 dir. 2009/12/CE",
        "texte": (
            "L'Autorité de régulation des transports (ART) est une autorité administrative indépendante exerçant les seules missions de contrôle de la concurrence et d'accès équitable "
            "prévues par le droit de l'Union européenne en matière ferroviaire (art. 55 et 56 de la directive 2012/34/UE), aéroportuaire (art. 11 de la directive 2009/12/CE), "
            "portuaire et de concessions autoroutières. Les comités et observatoires sectoriels redondants sont supprimés."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Règlement rapide des différends et contrôle juridictionnel",
        "nature": "UE + Constitution",
        "base": "Art. 56 § 9 dir. 2012/34/UE ; Art. 16 DDHC",
        "texte": (
            "Saisie d'un recours d'un opérateur sur l'accès à une infrastructure, la répartition des sillons ou le niveau des redevances, "
            "l'Autorité de régulation des transports statue dans un délai maximal de six semaines après réception de toutes les informations utiles. "
            "Ses décisions sont susceptibles d'un recours juridictionnel effectif garanti par l'article 16 de la Déclaration des droits de l'homme et du citoyen."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Sanctions proportionnées et dépénalisation des manquements formels",
        "nature": "Constitution + Souplesse",
        "base": "Art. 8 DDHC (nécessité et proportionnalité des peines)",
        "texte": (
            "Les manquements aux obligations d'accès non discriminatoire ou de transparence sont passibles d'une sanction administrative proportionnée plafonnée à 3 % du chiffre d'affaires national hors taxes "
            "après procédure contradictoire. Les délits pénaux sanctionnant des manquements purement administratifs ou déclaratifs (hors mise en danger de la vie d'autrui et sécurité des transports) sont abrogés."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Consentement à l'impôt et fin des taxes affectées hors loi de finances",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Conformément à l'article 14 de la Déclaration des droits de l'homme et du citoyen et à l'article 34 de la Constitution, "
            "aucune taxe affectée sur les billets d'avion, le fret, les carburants ou la mobilité ne peut être instituée ou majorée hors d'une loi de finances. "
            "Les redevances d'infrastructures couvrent exclusivement les coûts réels du service rendu."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Responsabilité des transporteurs alignée sur les conventions internationales",
        "nature": "International",
        "base": "Conventions de Montréal (air), COTIF/CIV-CIM (rail), CMR (route), Athènes/Bruxelles (mer)",
        "texte": (
            "La responsabilité civile des transporteurs de voyageurs et de marchandises est exclusivement régie par les conventions internationales ratifiées par la France "
            "et, à titre supplétif, par le droit commun des contrats du Code civil."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Règlement amiable et arbitrage libre",
        "nature": "Souplesse libérale",
        "base": "Liberté contractuelle",
        "texte": (
            "Tout différend commercial ou d'exécution contractuelle relatif aux transports ou concessions d'infrastructures peut être librement soumis à la médiation ou à l'arbitrage."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Clause de fermeture anti-inflation réglementaire",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Aucune disposition réglementaire ne peut rétablir un numerus clausus, une interdiction de ligne, une ZFE obligatoire, un tarif imposé ou une formalité non prévue par le présent code ou le droit de l'Union européenne."
        ),
    },
    {
        "num": 57,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Non-rétroactivité et maintien des concessions et contrats en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC (sécurité juridique)",
        "texte": (
            "Les concessions autoroutières, aéroportuaires et portuaires, les contrats de service public de transport et les droits acquis des personnels en poste "
            "avant l'entrée en vigueur du présent code demeurent intégralement régis par leurs stipulations initiales jusqu'à leur terme."
        ),
    },
    {
        "num": 58,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Suppression des instances consultatives et observatoires redondants",
        "nature": "Souplesse libérale",
        "base": "Simplification administrative",
        "texte": (
            "Les commissions nationales et locales consultatives des transports, comités de suivi sectoriels et observatoires créés par le code abrogé à l'article 59 sont dissous."
        ),
    },
    {
        "num": 59,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Abrogation intégrale du Code des transports antérieur (9 178 articles)",
        "nature": "Codification",
        "base": "Abrogation des 9 178 articles du Code des transports en vigueur",
        "texte": (
            "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 9 178 articles des parties législative et réglementaire "
            "du Code des transports en vigueur ainsi que toutes les dispositions réglementaires contraires ou redondantes."
        ),
    },
    {
        "num": 60,
        "livre": "Livre V — Régulateur, fiscalité transparente et transition",
        "titre": "Entrée en vigueur et caractère de loi ordinaire",
        "nature": "Codification",
        "base": "Art. 34 Constitution (adoption par loi ordinaire sans révision constitutionnelle)",
        "texte": (
            "Le présent code relève intégralement du domaine de la loi ordinaire et entre en vigueur le premier jour du septième mois suivant sa promulgation."
        ),
    },
]
