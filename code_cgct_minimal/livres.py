# -*- coding: utf-8 -*-
"""
Code général des collectivités territoriales (CGCT) minimal (V3.3 — 57 articles, 5 Livres).
Remplace les 6 547 articles (849 996 mots) du CGCT en vigueur.
100 % compatible avec le socle UE (2011/85 Cadres budgétaires, 2019/1024 Open Data, 94/80 Vote municipal UE)
et 100 % adoptable par simple loi ordinaire sans révision constitutionnelle
(Art. 72, 72-1, 72-2, 73, 88-3 Const. ; Art. 4, 14, 15, 16, 17 DDHC).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — LIBRE ADMINISTRATION, SUBSIDIARITÉ ET DÉMOCRATIE DIRECTE (1-11)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Libre administration et principe constitutionnel de subsidiarité",
        "nature": "Constitution",
        "base": "Art. 72 Constitution (communes, départements, régions, outre-mer)",
        "texte": (
            "Conformément à l'article 72 de la Constitution, les communes, les départements, les régions et les collectivités à statut particulier ou d'outre-mer "
            "s'administrent librement par des conseils élus et disposent d'un pouvoir réglementaire pour l'exercice de leurs compétences. "
            "Les décisions sont prises au niveau le plus proche du citoyen (principe de subsidiarité), aucune collectivité ne peut exercer une tutelle sur une autre, "
            "sous réserve de la désignation par la loi d'une collectivité chef de file pour l'exercice d'une compétence nécessitant le concours de plusieurs collectivités, conformément au cinquième alinéa de l'article 72 de la Constitution."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Référendum local décisionnel et droit de pétition citoyenne",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72-1 Constitution ; Contrôle direct des contribuables locaux",
        "texte": (
            "Conformément à l'article 72-1 de la Constitution, toute collectivité peut soumettre à référendum local tout projet relevant de ses compétences. "
            "Une pétition signée par 5 % des électeurs inscrits inscrit de plein droit l'organisation d'un référendum décisionnel sur tout projet d'investissement dont le coût dépasse 10 % des dépenses réelles de la section d'investissement du dernier budget voté, "
            "ou sur toute hausse de taux d'imposition locale. Le rejet d'une hausse de taux ne dispense pas la collectivité de l'obligation d'équilibre prévue à l'article 35."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Droit de vote et d'éligibilité des citoyens européens aux municipales (Dir. 94/80/CE)",
        "nature": "UE + Constitution",
        "base": "Art. 88-3 Constitution ; Dir. 94/80/CE",
        "texte": (
            "Conformément à l'article 88-3 de la Constitution et à la directive 94/80/CE, tout citoyen de l'Union européenne résidant en France "
            "dispose du droit de vote et d'éligibilité aux élections municipales dans les conditions fixées par la loi organique prise en application de l'article 88-3 de la Constitution, "
            "sans pouvoir exercer les fonctions de maire ou d'adjoint ni participer à la désignation des électeurs sénatoriaux ou à l'élection des sénateurs."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Droit élargi d'expérimentation locale",
        "nature": "Constitution",
        "base": "Art. 72 al. 4 Constitution",
        "texte": (
            "Dans les conditions prévues au quatrième alinéa de l'article 72 de la Constitution, les collectivités territoriales peuvent librement déroger, "
            "à titre expérimental et pour une durée maximale de cinq ans, aux dispositions réglementaires régissant l'exercice de leurs compétences afin d'innover et de réduire leurs coûts."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Contrôle de légalité exclusivement a posteriori",
        "nature": "Constitution",
        "base": "Art. 72 al. 6 Constitution ; Suppression de toute tutelle d'opportunité",
        "texte": (
            (
                "Les actes des collectivités territoriales sont exécutoires dès leur publication électronique ou, pour les décisions individuelles, dès leur notification à l'intéressé. "
                "Les actes énumérés par décret en Conseil d'État, notamment les budgets, les actes de police, les marchés et concessions ainsi que les actes d'urbanisme, ne le deviennent qu'après transmission électronique au représentant de l'État. "
                "Celui-ci assure le contrôle administratif a posteriori prévu au sixième alinéa de l'article 72 de la Constitution par voie de déféré au tribunal administratif, formé dans un délai de deux mois à compter de la transmission de l'acte ou, pour les actes non transmis, de leur publication, et assorti le cas échéant d'une demande de suspension. "
                "Il est fait droit à cette demande, dans un délai d'un mois, si l'un des moyens invoqués fait naître un doute sérieux sur la légalité de l'acte ; "
                "ce délai est de quarante-huit heures lorsque l'acte est de nature à compromettre l'exercice d'une liberté publique ou individuelle. "
                "Toute tutelle d'opportunité est interdite. "
                "Les titres exécutoires de recettes émis par les collectivités territoriales et leurs établissements publics sont notifiés au débiteur par voie électronique sécurisée ou postale et comportent, à peine de nullité, les bases de liquidation de la créance, l'identification de l'ordonnateur ainsi que les voies et délais de recours ; "
                "ils peuvent être contestés devant la juridiction compétente dans un délai de deux mois à compter de leur notification, l'action en contestation suspendant le recouvrement forcé."
            )
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Transparence absolue et Open Data local (Dir. 2019/1024)",
        "nature": "UE + Constitution",
        "base": "Art. 1er, 5 & 6 dir. (UE) 2019/1024 (Open Data) ; Art. 15 DDHC",
        "texte": (
            "Conformément à la directive (UE) 2019/1024 relative aux données ouvertes et à la réutilisation des informations du secteur public, "
            "chaque collectivité publie gratuitement, dans un format ouvert et lisible par machine, sous quinze jours : l'intégralité de ses délibérations, "
            "ses budgets et comptes détaillés, ses effectifs, ses marchés publics et toutes les subventions et factures supérieures à 5 000 euros. "
            "Les données à caractère personnel en sont occultées, conformément au règlement (UE) 2016/679, sauf les noms des personnes morales bénéficiaires et les indemnités des élus mentionnées à l'article 9."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Fonctionnement simplifié des assemblées locales",
        "nature": "Souplesse libérale",
        "base": "Liberté d'organisation interne des conseils élus",
        "texte": (
            (
                "Les conseils municipaux, départementaux et régionaux fixent librement leur règlement intérieur, peuvent se réunir en visioconférence et délèguent librement à leur exécutif la gestion courante dans la limite des crédits budgétaires votés. "
                "L'assemblée délibérante règle par ses délibérations les affaires de la collectivité. "
                "Elle élit en son sein, au scrutin secret, le maire ou le président, à la majorité absolue aux deux premiers tours et à la majorité relative au troisième, le plus âgé l'emportant en cas d'égalité. "
                "Elle ne délibère valablement que si la majorité de ses membres en exercice est présente ; "
                "à défaut, elle est convoquée de nouveau à trois jours au moins d'intervalle et délibère sans condition de quorum. "
                "Ses délibérations sont prises à la majorité absolue des suffrages exprimés, la voix du président de séance étant prépondérante en cas de partage. "
                "Le maire ou le président prépare et exécute les délibérations, ordonne les dépenses, dirige les services, représente la collectivité, notamment en justice, et peut déléguer une partie de ses fonctions, sous sa surveillance et sa responsabilité, aux adjoints, vice-présidents et membres de l'assemblée."
            )
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Dématérialisation intégrale des actes et registres locaux",
        "nature": "Souplesse libérale",
        "base": "Fin du papier obligatoire en mairie",
        "texte": (
            "Les convocations, procès-verbaux, registres des délibérations et démarches administratives locales sont tenus sous forme électronique sécurisée, "
            "avec accueil physique assuré en mairie pour les usagers qui le souhaitent."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Statut simple et responsable des élus locaux",
        "nature": "Souplesse libérale",
        "base": "Transparence des indemnités et cumul encadré",
        "texte": (
            "Les indemnités de fonction des élus locaux sont fixées par la loi en pourcentage de l'indice brut terminal de la fonction publique et publiées nominativement en données ouvertes ; jusqu'à l'intervention d'une loi nouvelle, ces taux sont ceux que fixent les articles L. 2123-23, L. 2123-24, L. 3123-16, L. 4135-16 et L. 5211-12 du code antérieur, qui demeurent en vigueur à cette fin. "
            "Le cumul des indemnités perçues au titre de mandats locaux et de fonctions dans des EPCI, syndicats mixtes, SEM ou SPL est plafonné à une fois et demie le montant de l'indemnité parlementaire de base. "
            "Les fonctions exécutives locales de maire, d'adjoint au maire, de président ou vice-président d'un conseil départemental, d'un conseil régional ou d'un EPCI à fiscalité propre sont incompatibles avec le mandat de représentant au Parlement européen ainsi qu'avec les mandats de député ou de sénateur dans les conditions prévues par le code électoral et la loi organique."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Protection et régime disciplinaire des élus locaux",
        "nature": "Constitution",
        "base": "Sécurité des maires et élus locaux ; Procédure contradictoire suspension/révocation (ex-L. 2122-16)",
        "texte": (
            "La collectivité protège ses élus contre les violences, menaces et outrages subis à raison de leurs fonctions "
            "et prend en charge leurs frais de défense judiciaire. "
            "En cas de faute grave commise dans l'exercice de ses fonctions, le maire ou un adjoint, après avoir été entendu ou invité à fournir des explications écrites dans le cadre d'une procédure contradictoire, "
            "peut être suspendu par arrêté ministériel motivé pour une durée maximale d'un mois, ou révoqué par décret motivé en conseil des ministres, emportant inéligibilité aux fonctions de maire et d'adjoint pendant un an ; "
            "ces décisions sont soumises au contrôle du juge administratif, y compris en référé."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Libre administration, subsidiarité et démocratie directe",
        "titre": "Neutralité et interdiction de la propagande municipale financée par l'impôt",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Sincérité du scrutin",
        "texte": (
            "Les bulletins d'information locaux se limitent à l'information factuelle sur les services publics et garantissent un espace d'expression équitable à l'opposition ; "
            "toute campagne de communication politique financée par l'impôt local est interdite."
        ),
    },

    # =========================================================================
    # LIVRE II — FIN DU MILLE-FEUILLE : COMPÉTENCES SPÉCIALISÉES ET EPCI LIBRES (12-23)
    # =========================================================================
    {
        "num": 12,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Spécialisation stricte des compétences et fin des doublons",
        "nature": "Souplesse libérale",
        "base": "Abrogation de la clause de compétence générale redondante et des cofinancements croisés",
        "texte": (
            (
                "Chaque niveau de collectivité exerce des compétences exclusives clairement identifiées afin d'éliminer tout doublon administratif : "
                "1° la commune exerce les compétences de proximité (état civil, police municipale, voirie communale, écoles primaires, urbanisme local, cimetière) ; "
                "2° le département exerce les compétences de voirie départementale, collèges, services d'incendie et de secours (SDIS), solidarité territoriale, aide sociale et action sociale, notamment l'aide sociale à l'enfance et l'aide sociale à l'hébergement ainsi que, jusqu'à leur remplacement dans les conditions de l'article 55 du Code de l'action sociale et des familles minimal, le revenu de solidarité active, l'allocation personnalisée d'autonomie et la prestation de compensation du handicap ; "
                "3° la région exerce les compétences de lycées, transports ferroviaires et interurbains régionaux (par appel d'offres) et infrastructures stratégiques régionales. "
                "La culture, le sport, le tourisme, la promotion des langues régionales et l'éducation populaire demeurent des compétences partagées."
            )
        ),
    },
    {
        "num": 13,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Interdiction des financements croisés obligatoires",
        "nature": "Souplesse libérale",
        "base": "Responsabilité fiscale : qui décide paie",
        "texte": (
            "Nulle collectivité ne peut être contrainte de cofinancer un projet relevant de la compétence d'un autre niveau de collectivité ou de l'État. "
            "Les participations financières volontaires entre collectivités sont limitées à des conventions d'investissement ponctuelles publiées en données ouvertes."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Abrogation de l'intercommunalité obligatoire (fin de la loi NOTRe)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Liberté d'adhésion et de retrait des EPCI",
        "texte": (
            "L'obligation faite aux communes d'appartenir à un établissement public de coopération intercommunale (EPCI) à fiscalité propre "
            "et les transferts forcés de compétences (notamment eau, assainissement, urbanisme et déchets issus de la loi NOTRe) sont abrogés. "
            "Toute commune choisit librement, par délibération de son conseil municipal, d'exercer ses compétences en propre, de coopérer à la carte avec des communes voisines "
            "ou de se retirer d'un EPCI existant moyennant un préavis de douze mois et un partage équitable des actifs et emprunts."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Fusions volontaires facilitées (communes nouvelles et collectivités uniques)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Modèle Collectivité européenne d'Alsace",
        "texte": (
            (
                "Des communes limitrophes peuvent fusionner en commune nouvelle par délibérations concordantes de leurs conseils municipaux ; "
                "à défaut d'unanimité, la fusion est soumise à la consultation des électeurs. "
                "La fusion de départements entre eux ou avec leur région en une collectivité à statut particulier, décidée par délibérations concordantes suivies d'une consultation des électeurs concernés, est prononcée par la loi. "
                "Dans les collectivités régies par l'article 73 de la Constitution, le septième alinéa de l'article 73 de la Constitution est applicable."
            )
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Suppression des schémas territoriaux bureaucratiques obligatoires",
        "nature": "Souplesse libérale",
        "base": "Abrogation SRADDET, SRDEII, SCoT prescriptifs, PCAET et schémas imposés",
        "texte": (
            "Sont abrogées les obligations d'élaborer des schémas prescriptifs prévues par le présent code, notamment les SRADDET et SRDEII. "
            "Les documents exigés par le droit de l'Union européenne ou par d'autres codes — code de l'urbanisme, de l'environnement, de l'énergie, de la construction et de l'habitation — n'ont qu'un caractère d'orientation, sauf disposition expresse de ces codes."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Dissolution des syndicats mixtes et organismes satellites redondants",
        "nature": "Souplesse libérale",
        "base": "Rationalisation de la carte des ~10 000 syndicats locaux",
        "texte": (
            (
                "Le représentant de l'État constate, après procédure contradictoire et avis de la chambre régionale des comptes, l'absence de toute dépense d'exploitation ou d'investissement et de toute délibération d'un syndicat intercommunal ou mixte au cours des deux derniers exercices. "
                "Il en prononce alors la dissolution par arrêté. "
                "Cet arrêté règle la dévolution de l'actif, du passif, des contrats et des agents aux membres, au prorata de leurs contributions, sous réserve de l'article 51. "
                "Les sociétés d'économie mixte (SEM) et sociétés publiques locales (SPL) ne peuvent exercer une activité concurrentielle déjà assurée par le secteur privé que dans les conditions prévues à l'article 25."
            )
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Réduction du nombre d'élus indemnisés en EPCI et conseils territoriaux",
        "nature": "Souplesse libérale",
        "base": "Sobriété institutionnelle ; Fin des vice-présidences pléthoriques",
        "texte": (
            "Le nombre de vice-présidents indemnisés d'un EPCI volontaire est plafonné à quatre ; "
            "les effectifs des conseils départementaux et régionaux sont réduits de 30 % à compter du prochain renouvellement général."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Coopération transfrontalière libre des collectivités",
        "nature": "UE",
        "base": "Règlement (CE) n° 1082/2006 (GECT)",
        "texte": (
            "Les collectivités frontalières concluent librement des conventions de coopération et groupements européens de coopération territoriale (GECT) "
            "avec les collectivités des États membres voisins."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Aides locales aux entreprises alignées sur le droit européen de la concurrence",
        "nature": "UE",
        "base": "Art. 107 & 108 TFUE (Aides d'État)",
        "texte": (
            "Les collectivités s'abstiennent d'accorder des subventions de fonctionnement faussant la concurrence locale ; "
            "toute aide économique locale respecte strictement les plafonds européens de minimis et les règles sur les aides d'État, "
            "dans le respect du règlement (UE) 2023/2831 (de minimis), du règlement (UE) n° 651/2014 et de l'obligation de notification prévue à l'article 108, paragraphe 3, du TFUE."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Services d'incendie et de secours (SDIS) autonomes et soutenus",
        "nature": "Souplesse libérale",
        "base": "Sécurité civile efficace",
        "texte": (
            "Les services départementaux d'incendie et de secours (SDIS) disposent d'une gestion autonome favorisant l'engagement des sapeurs-pompiers volontaires "
            "dans le respect des règles européennes de sécurité."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Mutualisation libre de services entre collectivités",
        "nature": "Souplesse libérale",
        "base": "Économies d'échelle sans nouvelle strate administrative",
        "texte": (
            "Plusieurs collectivités peuvent librement mutualiser leurs fonctions support (paie, informatique, voirie, achats) par simple convention bilatérale "
            "sans créer de structure juridique nouvelle."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Fin du mille-feuille : compétences spécialisées et EPCI libres",
        "titre": "Fin des normes nationales non compensées imposées aux élus locaux",
        "nature": "Constitution",
        "base": "Art. 72-2 Constitution ; Moratoire normatif local",
        "texte": (
            "Toute création, extension ou transfert de compétence est accompagné des ressources prévues au quatrième alinéa de l'article 72-2 de la Constitution. "
            "Tout projet de décret ou d'arrêté créant une charge pour les collectivités territoriales est soumis, à peine d'illégalité, à une évaluation chiffrée et à l'avis préalable du Conseil national d'évaluation des normes ; "
            "un avis défavorable impose une seconde délibération motivée du Gouvernement."
        ),
    },

    # =========================================================================
    # LIVRE III — SERVICES PUBLICS LOCAUX LIBRES ET POLICE DE PROXIMITÉ (24-33)
    # =========================================================================
    {
        "num": 24,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Libre choix du mode de gestion des services publics locaux",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Liberté d'externalisation et de privatisation",
        "texte": (
            "Chaque collectivité choisit librement de gérer ses services locaux (eau, assainissement, déchets, cantines, transports, équipements sportifs ou culturels, stationnement) "
            "en régie directe, par marché public, délégation de service public ou concession, ou de les céder au secteur privé lorsque le marché assure un service satisfaisant. "
            "Les délégations de service public et concessions locales sont passées, exécutées et modifiées selon les règles du Code de la commande publique minimal ; "
            "les contrats en cours à la date d'entrée en vigueur du présent code demeurent régis par leurs stipulations jusqu'à leur terme dans les conditions prévues à l'article 51."
        ),
    },
    {
        "num": 25,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Principe de non-concurrence déloyale envers le secteur privé",
        "nature": "Constitution + Souplesse",
        "base": "Art. 4 DDHC (liberté du commerce et de l'industrie)",
        "texte": (
            "Une collectivité ne peut créer un service public à caractère industriel ou commercial ouvert à la concurrence que si un intérêt public local le justifie, notamment en cas de carence de l'initiative privée. "
            "Elle le fait dans des conditions comptables excluant toute subvention croisée et dans le respect de l'article 106 du TFUE. "
            "Cette condition ne s'applique ni aux prestations intégrées (« in house ») ni aux SPL agissant pour leurs seuls actionnaires."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Police municipale renforcée sous l'autorité du maire",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Const. ; Sécurité de proximité",
        "texte": (
            (
                "Le maire assure la tranquillité, la sécurité et la salubrité publiques sur le territoire de sa commune. "
                "Il décide librement de créer une police municipale, d'en fixer les effectifs, l'armement dans les conditions prévues à l'article 3 du Code de la sécurité intérieure minimal et le déploiement de systèmes de vidéoprotection dans le respect des libertés publiques, les agents, qui ont la qualité d'agents de police judiciaire adjoints, secondant les officiers de police judiciaire, leur rendant compte des infractions dont ils ont connaissance et pouvant constater par procès-verbal les contraventions de proximité sous l'autorité du procureur de la République."
            )
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Fin de la tarification sociale arbitraire et compétence juridictionnelle des SPIC",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Vérité des prix des services locaux ; Répartition juge judiciaire / juge administratif",
        "texte": (
            "Les collectivités fixent librement les tarifs de leurs services publics locaux (eau, assainissement, déchets, stationnement, cantines, équipements), "
            "les services publics industriels et commerciaux devant être équilibrés en recettes et en dépenses par la redevance des usagers. "
            "Pour les services publics industriels et commerciaux, notamment d'eau potable et d'assainissement, les tarifs, redevances, délais de paiement, réductions et majorations de retard "
            "sont fixés par délibération de l'assemblée délibérante dans le respect du règlement de service publié ; les titres exécutoires émis pour leur recouvrement obéissent aux règles de notification, de mentions obligatoires et de recours prévues à l'article 5. "
            "Les litiges individuels entre un service public industriel et commercial (eau, assainissement, redevance d'enlèvement des ordures ménagères) et ses usagers, y compris ceux portant sur la facturation, les délais, réductions ou majorations, relèvent du juge judiciaire ; "
            "les litiges relatifs à l'organisation du service, aux actes réglementaires et aux taxes fiscales relèvent du juge administratif."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "État civil simplifié et numérique",
        "nature": "Souplesse libérale",
        "base": "Modernisation des démarches en mairie",
        "texte": (
            "Les actes de l'état civil sont établis par l'officier de l'état civil dans les conditions du code civil. "
            "Ils sont conservés dans un registre électronique national sécurisé et délivrés gratuitement en ligne aux intéressés."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Liberté et concurrence des services funéraires",
        "nature": "Souplesse libérale",
        "base": "Fin des monopoles locaux de pompes funèbres et crématoriums",
        "texte": (
            "Les prestations funéraires, la gestion de chambres funéraires et la création de crématoriums sont ouverts à la libre concurrence des opérateurs "
            "dans le respect des normes sanitaires et de la dignité des défunts."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Valorisation et cession libres du patrimoine immobilier local",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Gestion dynamique du patrimoine communal",
        "texte": (
            (
                "Les collectivités gèrent, louent et cèdent librement leur domaine privé immobilier. "
                "Une cession ne peut intervenir à un prix inférieur à la valeur vénale que pour un motif d'intérêt général et moyennant des contreparties suffisantes. "
                "L'avis du service du domaine est requis dans les conditions de l'article 6 du Code général de la propriété des personnes publiques minimal. "
                "Le domaine public demeure inaliénable dans les conditions du code général de la propriété des personnes publiques. "
                "Les biens des sections de commune existantes sont gérés par le conseil municipal dans l'intérêt des membres de la section, après consultation de la commission syndicale lorsqu'elle est constituée. "
                "Leur vente, leur changement d'usage ou leur transfert dans le patrimoine de la commune sont décidés par délibération motivée du conseil municipal, approuvée par le représentant de l'État après information publique et, le cas échéant, indemnisation des ayants droit ; "
                "aucune nouvelle section de commune ne peut être créée."
            )
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Subventions locales conditionnées à un objectif mesurable et publiées",
        "nature": "Constitution",
        "base": "Art. 14 & 15 DDHC ; Fin du clientélisme associatif",
        "texte": (
            "Toute subvention locale supérieure à 5 000 euros fait l'objet d'une convention publique précisant l'objectif d'intérêt général mesurable "
            "et donnant lieu à un compte rendu financier publié en données ouvertes. "
            "Toute subvention à un parti ou groupement politique, ou à une association n'ayant pas souscrit le contrat d'engagement républicain prévu à l'article 10-1 de la loi n° 2000-321 du 12 avril 2000, est interdite."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Voirie communale et liberté de circulation locale",
        "nature": "Constitution",
        "base": "Art. 2 DDHC ; Proportionnalité des restrictions de circulation",
        "texte": (
            "Les mesures locales de police de la circulation et du stationnement respectent la liberté d'aller et venir et la desserte des riverains et commerces, "
            "sans interdiction générale confiscatoire de type zone à faibles émissions, sous réserve des mesures proportionnées nécessaires au respect des valeurs limites de qualité de l'air fixées par le droit de l'Union européenne."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Services publics locaux libres et police de proximité",
        "titre": "Liberté des marchés forains et halles",
        "nature": "UE + Souplesse",
        "base": "Dir. 2006/123/CE (Services)",
        "texte": (
            "L'attribution des emplacements sur les marchés communaux s'effectue de manière transparente et non discriminatoire sans rente perpétuelle."
        ),
    },

    # =========================================================================
    # LIVRE IV — AUTONOMIE FINANCIÈRE ET RÈGLE D'OR BUDGÉTAIRE (34-44)
    # =========================================================================
    {
        "num": 34,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Autonomie financière locale et ressources propres (Art. 72-2 Const.)",
        "nature": "Constitution",
        "base": "Art. 72-2 Constitution ; Cohérence CGI minimal",
        "texte": (
            "Conformément à l'article 72-2 de la Constitution, les recettes fiscales et autres ressources propres des collectivités territoriales représentent une part déterminante de l'ensemble de leurs ressources "
            "(taxe foncière simplifiée et additionnel local optionnel 0–3 % prévus au Code général des impôts minimal). "
            "Toute création ou extension de compétence décidée par l'État est accompagnée de ressources équivalentes."
        ),
    },
    {
        "num": 35,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Règle d'or budgétaire et équilibre réel obligatoire (Dir. 2011/85/UE)",
        "nature": "UE + Constitution",
        "base": "Art. 3 & 5 dir. 2011/85/UE (Cadres budgétaires)",
        "texte": (
            "Le budget de chaque collectivité territoriale est voté en équilibre réel. "
            "Les dépenses de fonctionnement sont intégralement couvertes par les recettes propres et dotations de fonctionnement ; "
            "le recours à l'emprunt est strictement réservé au financement d'investissements durables et ne peut jamais financer des salaires ou dépenses courantes."
        ),
    },
    {
        "num": 36,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Comptabilité publique transparente et publication trimestrielle (Dir. 2011/85/UE)",
        "nature": "UE",
        "base": "Art. 3 § 2 dir. 2011/85/UE",
        "texte": (
            "Conformément à l'article 3 de la directive 2011/85/UE, chaque collectivité tient une comptabilité publique complète, sincère et soumise à audit interne, "
            "et publie trimestriellement en données ouvertes ses recettes, ses dépenses, sa capacité de désendettement et sa dette par habitant."
        ),
    },
    {
        "num": 37,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Plafond prudentiel d'endettement local et interdiction des emprunts toxiques",
        "nature": "Souplesse libérale",
        "base": "Protection des contribuables locaux contre la faillite municipale",
        "texte": (
            "Tout emprunt structuré complexe comportant un risque de taux illimité est interdit. "
            "Lorsque la capacité de désendettement d'une collectivité dépasse douze années, aucun nouvel emprunt ne peut être souscrit sans plan de retour à l'équilibre "
            "validé par la chambre régionale des comptes."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Dotation globale unique simple et péréquation transparente",
        "nature": "Constitution",
        "base": "Art. 72-2 al. 5 Constitution ; Fin des dizaines de dotations opaques",
        "texte": (
            "L'ensemble des dotations sectorielles et fonds de concours de l'État est fusionné en une dotation globale unique de péréquation "
            "calculée sur des critères objectifs et publics (population et potentiel fiscal par habitant) afin de compenser les inégalités de ressources sans tutelle ministérielle. "
            "Les critères intègrent également les charges, notamment la population à faibles revenus, la densité et l'insularité, et la dotation a pour objet la réduction mesurable des inégalités de ressources, conformément au cinquième alinéa de l'article 72-2 de la Constitution."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Redressement rapide en cas de déficit avéré",
        "nature": "UE",
        "base": "Art. 6 dir. 2011/85/UE (mécanismes de correction)",
        "texte": (
            "En cas de vote d'un budget en déséquilibre ou de déficit constaté dépassant 5 % des recettes de fonctionnement, "
            "la chambre régionale des comptes, saisie par le représentant de l'État, propose dans un délai de trente jours les mesures nécessaires au rétablissement de l'équilibre. "
            "À défaut d'adoption par l'assemblée délibérante dans un délai d'un mois, le représentant de l'État règle et rend exécutoire le budget."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Délai de paiement garanti de trente jours aux entreprises",
        "nature": "UE",
        "base": "Dir. 2011/7/UE ; Cohérence Code de la commande publique",
        "texte": (
            (
                "Les collectivités territoriales règlent leurs fournisseurs dans le délai prévu à l'article 32 du Code de la commande publique minimal. "
                "Les intérêts moratoires, au taux fixé par décret, et l'indemnité forfaitaire pour frais de recouvrement prévue par la directive 2011/7/UE sont dus de plein droit."
            )
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Interdiction des garanties d'emprunt abusives",
        "nature": "Souplesse libérale",
        "base": "Maîtrise des engagements hors bilan",
        "texte": (
            "Les garanties d'emprunt accordées par une collectivité à des tiers sont strictement plafonnées à 30 % de ses recettes réelles de fonctionnement "
            "et intégralement publiées en annexe du budget."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Libre choix de la trésorerie et fin du dépôt obligatoire non rémunéré",
        "nature": "Souplesse libérale",
        "base": "Fin de la centralisation forcée de la trésorerie locale au Trésor",
        "texte": (
            (
                "Dans les conditions fixées par une loi de finances, conformément au 3° de l'article 26 de la loi organique n° 2001-692 du 1er août 2001, les collectivités territoriales peuvent librement placer leurs excédents de trésorerie en titres souverains sûrs ou comptes rémunérés auprès d'établissements de crédit agréés dans l'Union européenne."
            )
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Responsabilité financière des ordonnateurs locaux",
        "nature": "Constitution",
        "base": "Art. 15 DDHC",
        "texte": (
            (
                (
                    "Les ordonnateurs locaux élus sont justiciables de la chambre du contentieux de la Cour des comptes dans les seuls cas prévus à l'article 20 du Code des juridictions financières minimal et, lorsqu'ils ont engagé leur responsabilité propre par un ordre de réquisition, à l'article 21 du même code. "
                    "Ils le sont également, comme toute personne, lorsqu'ils s'ingèrent sciemment dans le recouvrement ou le maniement de deniers publics, dans les conditions prévues à ce dernier article. "
                    "La chambre prononce les amendes prévues par ce code. "
                    "L'inéligibilité ne peut être prononcée qu'à titre de peine complémentaire par le juge pénal."
                )
            )
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Autonomie financière et règle d'or budgétaire",
        "titre": "Suppression des taxes locales affectées redondantes",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Aucune taxe locale ne peut être levée en dehors des impôts prévus par le Code général des impôts minimal, un autre code minimal ou la loi de finances."
        ),
    },

    # =========================================================================
    # LIVRE V — OUTRE-MER, STATUTS PARTICULIERS ET TRANSITION (45-55)
    # =========================================================================
    {
        "num": 45,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Adaptation et libertés des collectivités d'outre-mer (Art. 73 & 74 Const.)",
        "nature": "Constitution",
        "base": "Art. 73 & 74 Constitution ; Respect des lois organiques COM",
        "texte": (
            (
                "Les départements et régions d'outre-mer (article 73 de la Constitution) peuvent être habilités, dans les conditions fixées par cet article et par la loi organique, à adapter localement les lois et règlements pour tenir compte de leurs contraintes géographiques, économiques et insulaires. "
                "Les collectivités d'outre-mer et la Nouvelle-Calédonie demeurent régies par leurs lois organiques statutaires."
            )
        ),
    },
    {
        "num": 46,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Alignement de Paris, Lyon, Marseille et Corse sur le droit commun allégé",
        "nature": "Souplesse libérale",
        "base": "Suppression des strates redondantes d'arrondissements coûteux",
        "texte": (
            "Les villes de Paris, Lyon et Marseille ainsi que la Collectivité de Corse relèvent du droit commun du présent code. "
            "Les conseils municipaux de Paris, Lyon et Marseille peuvent librement décider par délibération de supprimer ou fusionner leurs mairies d'arrondissement ou de secteur "
            "afin de réduire leurs coûts de fonctionnement."
        ),
    },
    {
        "num": 47,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Droit au recours effectif des citoyens et contribuables locaux",
        "nature": "Constitution",
        "base": "Art. 16 DDHC",
        "texte": (
            "Tout contribuable inscrit au rôle d'une collectivité territoriale a intérêt à agir devant le juge administratif contre toute délibération "
            "engageant irrégulièrement les finances locales."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Suppression des commissions et conseils nationaux territoriaux redondants",
        "nature": "Souplesse libérale",
        "base": "Simplification administrative (CNEN, CFL consultatifs pléthoriques)",
        "texte": (
            "Les commissions nationales consultatives redondantes créées par le code abrogé à l'article 54 sont dissoutes ; "
            "le Conseil national d'évaluation des normes (CNEN) est recentré sur le contrôle contraignant de la règle de l'article 23."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Coopération numérique et identité électronique locale",
        "nature": "UE",
        "base": "Règlement eIDAS 2.0",
        "texte": (
            "Les téléservices des collectivités territoriales acceptent les moyens d'identification électronique reconnus au niveau européen."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Clause de fermeture anti-inflation normative locale",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique des élus",
        "texte": (
            "Aucune circulaire préfectorale ou ministérielle ne peut imposer aux collectivités territoriales une obligation, un schéma ou une dépense non expressément prévu par la loi."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Non-rétroactivité et continuité des contrats et emprunts locaux en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC",
        "texte": (
            "Les marchés publics, délégations de service public, concessions locales, emprunts et conventions pluriannuelles légalement conclus par les collectivités territoriales "
            "et EPCI avant l'entrée en vigueur du présent code demeurent intégralement régis par leurs stipulations initiales jusqu'à leur terme."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Modalités ordonnées de retrait d'un EPCI",
        "nature": "Codification",
        "base": "Sécurité financière de la sortie d'intercommunalité",
        "texte": (
            "Lorsqu'une commune se retire d'un EPCI en application de l'article 14, la répartition des biens, emprunts et personnels affectés aux compétences reprises "
            "est arrêtée par accord amiable ou, à défaut, par arbitrage de la chambre régionale des comptes dans un délai de six mois."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Respect des lois organiques relatives aux collectivités",
        "nature": "Constitution",
        "base": "Art. 34, 72-2 & 74 Constitution",
        "texte": (
            "Le présent code s'applique dans le strict respect des lois organiques en vigueur relatives à l'autonomie financière des collectivités territoriales, "
            "au référendum local et aux statuts des collectivités d'outre-mer."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Abrogation intégrale du Code général des collectivités territoriales antérieur (6 547 articles)",
        "nature": "Codification",
        "base": "Abrogation des 6 547 articles du CGCT en vigueur",
        "texte": (
            (
                "Les 6 547 articles du code général des collectivités territoriales antérieur sont abrogés, à l'exception des dispositions maintenues par l'article 57 et des dispositions de nature organique, qui demeurent en vigueur jusqu'à leur modification par la loi organique."
            )
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Répartition organique et ordinaire et entrée en vigueur",
        "nature": "Codification",
        "base": "Art. 34, 46 & 72 Constitution",
        "texte": (
            (
                "Les dispositions relevant de la loi organique, figurant aux articles 2, 4, 34, première phrase, et 56, font l'objet d'un projet de loi organique distinct, adopté selon la procédure de l'article 46 de la Constitution et soumis au Conseil constitutionnel avant sa promulgation. "
                "Les autres dispositions ont valeur de loi ordinaire. "
                "Le présent code entre en vigueur dans les conditions prévues à l'article 57."
            )
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Dispositions organiques",
        "nature": "Constitution",
        "base": "Art. 46, 72 & 72-1 Constitution ; LO 2003-704 et 2003-705",
        "texte": (
            "Dans le cadre de la loi organique distincte mentionnée à l'article 55 : "
            "I. Le code général des collectivités territoriales, dans sa rédaction issue de la loi organique n° 2003-705 du 1er août 2003, est modifié comme suit. "
            "L'initiative d'un référendum local décisionnel appartient à l'assemblée délibérante ou à 5 % des électeurs inscrits dans les cas prévus à l'article 2 du présent code. "
            "Le résultat lie l'assemblée si la participation atteint le quart des électeurs inscrits. "
            "II. L'expérimentation prévue à l'article 4 est autorisée dans les conditions fixées par la loi organique n° 2003-704 du 1er août 2003. "
            "Elle fait l'objet d'une déclaration préalable au représentant de l'État et d'une évaluation publiée avant son terme."
        ),
    },
    {
        "num": 57,
        "livre": "Livre V — Outre-mer, statuts particuliers et transition",
        "titre": "Maintien, renvois et transition",
        "nature": "Codification",
        "base": "Art. 38 Constitution ; Continuité juridique et entrée en vigueur",
        "texte": (
            (
                "I. "
                "Demeurent en vigueur, jusqu'à leur recodification à droit constant, que le Gouvernement est autorisé à opérer par ordonnance, dans les conditions de l'article 38 de la Constitution, dans un délai de dix-huit mois à compter de la promulgation de la présente loi, le projet de loi de ratification étant déposé dans les trois mois de la publication de l'ordonnance, les dispositions du code antérieur relatives aux pouvoirs de police du maire et du représentant de l'État, à l'effectif, à la suppléance et à la dissolution des organes des collectivités, aux établissements publics de coopération intercommunale, syndicats et communes nouvelles, aux sociétés d'économie mixte et sociétés publiques locales, aux collectivités et communes d'outre-mer, aux dotations de l'État jusqu'à leur remplacement par la loi de finances, au domaine et aux biens, aux procédures budgétaires et comptables, au contrôle budgétaire, aux opérations funéraires, aux SDIS, au statut de Paris, Lyon et Marseille, de la métropole de Lyon et de la collectivité de Corse sous réserve de l'article 46, et au Conseil national d'évaluation des normes, en tant qu'elles ne sont pas contraires au présent code. "
                "II. "
                "Les renvois d'autres codes ou textes au code général des collectivités territoriales s'entendent des dispositions maintenues ou de leurs équivalents dans le présent code. "
                "III. "
                "Le présent code entre en vigueur le 1er janvier de l'année suivant l'expiration d'un délai de douze mois après sa promulgation. "
                "Les mandats, budgets et préavis en cours sont poursuivis selon les règles antérieures jusqu'à leur terme."
            )
        ),
    },
]
