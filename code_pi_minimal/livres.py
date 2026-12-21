# -*- coding: utf-8 -*-
"""
Code de la propriété intellectuelle (CPI) minimal (V2.1 — 57 articles, 5 Livres).
Remplace les 1 891 articles (229 820 mots) du CPI en vigueur.
100 % compatible avec le socle UE (2001/29 InfoSoc, 2019/790 DSM, 2009/24 Logiciels,
2015/2436 Marques, 2024/2823 Dessins & modèles, 2004/48 Respect des droits)
et 100 % adoptable par simple loi ordinaire (Art. 2, 4, 11, 14, 16, 17 DDHC ; Art. 34 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — DROIT D'AUTEUR, DROITS VOISINS ET LIBERTÉ D'INNOVATION (1-16)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Principes constitutionnels : propriété, liberté de création et d'innovation",
        "nature": "Constitution + UE",
        "base": "Art. 2, 11 & 17 DDHC (CC 2006-540 DC) ; Dir. 2001/29/CE",
        "texte": (
            "Les droits de propriété intellectuelle constituent des droits de propriété protégés au titre des articles 2 et 17 de la Déclaration des droits de l'homme et du citoyen. "
            "Ils s'exercent dans le respect de la liberté d'expression, de la liberté d'entreprendre, de la concurrence et de la libre circulation des connaissances garanties par les articles 4 et 11 de ladite Déclaration. "
            "Ce qui n'est pas protégé par un droit de propriété intellectuelle prévu par le présent code ou par le droit de l'Union européenne est de libre utilisation, sans préjudice de l'application du droit commun de la responsabilité civile, du droit à l'image, des règles relatives aux secrets d'affaires et du droit de la concurrence."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Objet et naissance du droit d'auteur",
        "nature": "UE",
        "base": "Art. 2 dir. 2001/29/CE ; Convention de Berne",
        "texte": (
            (
                "L'auteur d'une œuvre de l'esprit originale — constituant la création intellectuelle propre à son auteur — jouit sur cette œuvre, du seul fait de sa création et sans formalité, d'un droit de propriété incorporelle exclusif et opposable à tous. "
                "Les idées, méthodes, faits, données brutes et algorithmes en tant que tels ne sont pas protégeables et demeurent librement utilisables. "
                "La qualité d'auteur ou de titulaire d'un droit voisin appartient, sauf preuve contraire, à celui sous le nom duquel l'œuvre ou l'objet protégé est divulgué. "
                "L'œuvre de collaboration est la propriété commune de ses coauteurs, qui exercent leurs droits d'un commun accord ; "
                "l'œuvre collective, créée à l'initiative et sous la direction d'une personne qui la divulgue sous son nom, appartient à cette personne."
            )
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Droits patrimoniaux exclusifs et épuisement européen",
        "nature": "UE",
        "base": "Art. 2, 3 & 4 dir. 2001/29/CE",
        "texte": (
            (
                "L'auteur jouit du droit exclusif d'autoriser ou d'interdire, conformément aux articles 2 à 4 de la directive 2001/29/CE : "
                "1° la reproduction directe ou indirecte, provisoire ou permanente, par quelque moyen et sous quelque forme que ce soit ; "
                "2° la communication au public, y compris la mise à disposition interactive ; "
                "3° la distribution au public de l'original ou de copies ; "
                "4° la traduction, l'adaptation, l'arrangement ou toute autre transformation de l'œuvre. "
                "Le droit de distribution est épuisé dans l'Union européenne dès la première vente de l'exemplaire réalisée par le titulaire ou avec son consentement. "
                "L'auteur jouit en outre du droit exclusif d'autoriser ou d'interdire la location et le prêt public de l'original ou de copies, dans les conditions de la directive 2006/115/CE — le prêt public par les bibliothèques étant libre moyennant une rémunération équitable fixée par décret en Conseil d'État — ainsi que des droits de communication par satellite, de retransmission par câble et de retransmission directe, dans les conditions des directives 93/83/CEE et (UE) 2019/789."
            )
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Durée de protection harmonisée",
        "nature": "UE",
        "base": "Dir. 2006/116/CE (durée 70 ans post mortem)",
        "texte": (
            "Les droits patrimoniaux durent toute la vie de l'auteur et soixante-dix ans après sa mort. "
            "Pour les œuvres de collaboration, la durée court à compter de la mort du dernier survivant des coauteurs ; pour les œuvres audiovisuelles, à compter de la mort du dernier survivant parmi le réalisateur principal, l'auteur du scénario, l'auteur du dialogue et le compositeur de la musique spécialement créée ; pour les compositions musicales comportant des paroles, à compter de la mort du dernier survivant entre l'auteur des paroles et le compositeur ; pour les œuvres anonymes, pseudonymes ou collectives, elle est de soixante-dix ans après que l'œuvre a été licitement rendue accessible au public. "
            "Les délais sont calculés à compter du 1er janvier de l'année civile suivant le fait générateur ; à leur expiration, l'œuvre entre dans le domaine public."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Droit moral proportionné",
        "nature": "Souplesse libérale",
        "base": "Art. 6 bis Convention de Berne ; Suppression des blocages abusifs",
        "texte": (
            "L'auteur jouit du droit au respect de son nom et de sa qualité, ainsi que du droit de s'opposer à toute déformation ou mutilation de son œuvre préjudiciable à son honneur ou à sa réputation. "
            "L'exercice du droit moral ne peut être invoqué de mauvaise foi pour empêcher l'adaptation, la maintenance ou l'exploitation normalement convenue d'une œuvre utilitaire, logicielle ou collective. "
            "Le droit de repentir ou de retrait unilatéral après cession est abrogé. "
            "Le droit moral est perpétuel, inaliénable et imprescriptible ; il est transmissible à cause de mort aux héritiers ou au légataire désigné par l'auteur."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Programmes d'ordinateur : titularité employeur et interopérabilité",
        "nature": "UE",
        "base": "Art. 2, 5 & 6 dir. 2009/24/CE (Logiciels)",
        "texte": (
            (
                "Conformément à la directive 2009/24/CE, lorsqu'un programme d'ordinateur est créé par un salarié dans l'exercice de ses fonctions ou d'après les instructions de son employeur, seul l'employeur est habilité à exercer tous les droits patrimoniaux afférents au programme ainsi créé, sauf stipulation contraire. "
                "L'utilisateur légitime peut, sauf stipulation contraire, accomplir les actes nécessaires à l'utilisation du programme conformément à sa destination, y compris pour corriger des erreurs. "
                "Il peut, nonobstant toute clause contraire, qui est nulle, réaliser une copie de sauvegarde, observer et tester le fonctionnement du programme, et procéder à sa décompilation lorsque celle-ci est indispensable pour obtenir les informations nécessaires à l'interopérabilité avec d'autres programmes."
            )
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Liberté contractuelle des cessions, licences et créations salariées",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Fin du formalisme rigide et du monopole proportionnel",
        "texte": (
            "Tout contrat de cession ou de licence de droits d'auteur est librement négocié par les parties quant à son étendue, sa durée, son territoire et sa rémunération — "
            "forfaitaire, proportionnelle ou mixte — sous réserve d'une rémunération appropriée et proportionnée au sens de l'article 18 de la directive (UE) 2019/790. "
            "Sauf stipulation contraire, les droits patrimoniaux sur une œuvre créée par un salarié dans le cadre de son contrat de travail sont dévolus à l'employeur dans la mesure nécessaire à son activité. "
            "Le formalisme national imposant des mentions détaillées à peine de nullité absolue et l'interdiction générale de cession d'œuvres futures sont abrogés. "
            "Conformément aux articles 19 à 22 de la directive (UE) 2019/790, l'auteur et l'artiste-interprète bénéficient : 1° d'une information au moins annuelle, actualisée, pertinente et complète sur l'exploitation de leur œuvre ou de leur interprétation et sur les revenus générés ; 2° du droit d'obtenir une rémunération supplémentaire appropriée et juste lorsque la rémunération convenue se révèle exagérément faible par rapport aux revenus ultérieurs tirés de l'exploitation ; 3° du droit de résilier, après mise en demeure restée sans effet dans un délai raisonnable, la cession ou la licence exclusive en cas d'absence d'exploitation. "
            "Toute stipulation contraire aux 1° et 2° est inopposable à l'auteur et à l'artiste-interprète ; les 1° à 3° ne s'appliquent pas aux auteurs de programmes d'ordinateur, et les litiges relatifs aux 1° et 2° peuvent être soumis à une procédure volontaire de règlement extrajudiciaire. "
            "Le contrat d'édition est constaté par écrit ; il précise sa durée et la rémunération proportionnelle ou forfaitaire convenue, oblige l'éditeur à une reddition annuelle des comptes et ouvre à l'auteur le droit de résiliation de plein droit, après mise en demeure restée sans effet pendant six mois, en cas de défaut d'exploitation permanente et suivie."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Exceptions d'intérêt général : citation, parodie, panorama et triple test",
        "nature": "UE + Constitution",
        "base": "Art. 5 dir. 2001/29/CE ; Art. 11 DDHC",
        "texte": (
            "Ne peuvent être interdits par le titulaire du droit d'auteur, conformément à l'article 5 de la directive 2001/29/CE : "
            "1° les actes de reproduction provisoires, transitoires ou accessoires faisant partie intégrante d'un procédé technique ; "
            "2° les courtes citations, analyses, revues de presse et comptes rendus d'actualité ; "
            "3° la parodie, le pastiche et la caricature ; "
            "4° l'utilisation d'œuvres architecturales ou de sculptures placées en permanence dans des lieux publics (liberté de panorama) ; "
            "5° les reproductions à des fins d'enseignement, de conservation par les bibliothèques ou au bénéfice des personnes handicapées. "
            "Ces exceptions ne s'appliquent que dans des cas spéciaux qui ne portent pas atteinte à l'exploitation normale de l'œuvre ni ne causent un préjudice injustifié aux intérêts légitimes du titulaire."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Fouille de textes et de données (TDM) et liberté d'entraînement IA",
        "nature": "UE + Souplesse",
        "base": "Art. 3 & 4 dir. (UE) 2019/790 (DSM)",
        "texte": (
            "Conformément aux articles 3 et 4 de la directive (UE) 2019/790, sont libres les reproductions et extractions effectuées aux fins de la fouille de textes et de données (y compris l'entraînement de modèles d'intelligence artificielle) : "
            "1° sans possibilité d'opposition contractuelle pour les organismes de recherche et les institutions du patrimoine culturel sur les œuvres auxquelles ils ont accès de manière licite ; "
            "2° pour tout opérateur économique ou particulier sur les œuvres accessibles de manière licite, sauf lorsque le titulaire a expressément réservé ses droits de manière appropriée et lisible par machine. "
            "La fouille de textes et de données ne donne lieu à aucune rémunération au titre du présent code."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Copie privée libre et suppression de la redevance pour copie privée",
        "nature": "UE + Constitution",
        "base": "Art. 5 § 2 b) et considérant 35 dir. 2001/29/CE ; Art. 14 DDHC & Art. 34 Const.",
        "texte": (
            "La reproduction effectuée par une personne physique pour un usage privé et à des fins non commerciales à partir d'une source licite est libre. "
            "La compensation équitable due aux titulaires de droits au titre de l'article 5, paragraphe 2, point b), de la directive 2001/29/CE est assurée par le prix de l'acquisition licite de l'œuvre ou de la licence d'accès, "
            "qui tient compte de l'usage privé ; le préjudice résiduel causé par ces reproductions est minime et ne donne lieu à aucun paiement spécifique. "
            "La rémunération pour copie privée perçue sur les supports d'enregistrement, les appareils neufs, reconditionnés ou d'occasion et les services de stockage en nuage est supprimée, "
            "de même que l'affectation de 25 % des sommes perçues à des actions culturelles. "
            "Aucune taxe, redevance ou contribution ne peut être instituée au titre de la copie privée autrement que par la loi."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Droits voisins des artistes-interprètes, producteurs et radiodiffuseurs",
        "nature": "UE",
        "base": "Art. 2 & 3 dir. 2001/29/CE ; Dir. 2006/115/CE",
        "texte": (
            (
                "Les artistes-interprètes, les producteurs de phonogrammes et de vidéogrammes ainsi que les organismes de radiodiffusion bénéficient des droits exclusifs prévus par le droit de l'Union européenne, pour les durées fixées à l'article 3 de la directive 2006/116/CE : "
                "cinquante ans, portés à soixante-dix ans à compter de la première publication ou communication au public pour les interprétations fixées sur phonogramme et pour les phonogrammes. "
                "Lorsque, au-delà de cinquante ans après sa publication, le producteur ne met pas le phonogramme à disposition du public en quantité suffisante, l'artiste-interprète peut, après mise en demeure restée sans effet pendant un an, résilier le contrat de cession. "
                "Pendant la prolongation de la durée de protection, l'artiste-interprète rémunéré forfaitairement a droit à une rémunération annuelle supplémentaire égale à 20 % des recettes du producteur, gérée collectivement. "
                "Les exceptions prévues aux articles 8 à 10 et 56 s'appliquent aux droits voisins. "
                "Lorsqu'un phonogramme publié à des fins de commerce est radiodiffusé ou communiqué au public dans un lieu public, les artistes-interprètes et les producteurs ne peuvent s'y opposer mais ont droit à une rémunération équitable, versée par l'utilisateur, gérée collectivement et partagée par moitié. "
                "L'artiste-interprète a droit au respect de son nom, de sa qualité et de son interprétation ; "
                "ce droit est inaliénable, imprescriptible et transmissible à ses héritiers."
            )
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Droit voisin des éditeurs de presse au strict plancher UE",
        "nature": "UE",
        "base": "Art. 15 dir. (UE) 2019/790 (DSM)",
        "texte": (
            "Les éditeurs de publications de presse bénéficient, pendant deux ans à compter du 1er janvier suivant la publication, des droits de reproduction et de mise à disposition "
            "pour l'utilisation en ligne de leurs publications par des prestataires de services de la société de l'information, conformément à l'article 15 de la directive (UE) 2019/790. "
            "Ce droit ne s'applique ni aux utilisations privées ou non commerciales, ni aux actes d'hyperliens, ni à l'utilisation de mots isolés ou de très courts extraits. "
            "Les auteurs des œuvres intégrées dans une publication de presse reçoivent une part appropriée des revenus perçus par l'éditeur au titre du présent article."
        ),
    },
    {
        "num": 13,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Plateformes de partage de contenus et exemption des jeunes PME",
        "nature": "UE + Souplesse",
        "base": "Art. 17 dir. (UE) 2019/790 (DSM)",
        "texte": (
            "Les fournisseurs de services de partage de contenus en ligne obtiennent une autorisation des titulaires de droits ; à défaut, ils ne sont exonérés de responsabilité que s'ils démontrent cumulativement, conformément à l'article 17 § 4 de la directive (UE) 2019/790, avoir fourni leurs meilleurs efforts pour obtenir une autorisation, avoir fourni leurs meilleurs efforts pour empêcher la disponibilité des œuvres signalées et avoir agi promptement, dès réception d'une notification suffisamment motivée, pour bloquer l'accès ou retirer les œuvres concernées. "
            "Aucune obligation générale de surveillance ne peut leur être imposée. "
            "Les nouveaux fournisseurs exerçant depuis moins de trois ans et réalisant un chiffre d'affaires annuel inférieur à dix millions d'euros bénéficient du régime allégé prévu au paragraphe 6 dudit article. "
            "La coopération entre fournisseurs et titulaires de droits n'empêche pas la mise à disposition d'œuvres licites, notamment couvertes par les exceptions de citation, critique, revue, caricature, parodie ou pastiche ; les fournisseurs mettent en place un dispositif rapide et efficace de traitement des plaintes et de recours, soumis à un contrôle humain, sans préjudice de la saisine du juge."
        ),
    },
    {
        "num": 14,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Bases de données (droit sui generis UE)",
        "nature": "UE",
        "base": "Dir. 96/9/CE (Bases de données)",
        "texte": (
            (
                "Le producteur d'une base de données qui justifie d'un investissement financièrement, matériellement ou humainement substantiel bénéficie pendant quinze ans du droit d'interdire l'extraction ou la réutilisation de la totalité ou d'une partie substantielle du contenu de la base, sans préjudice de l'exception de fouille de textes et de données de l'article 9. "
                "Ce délai court du 1er janvier de l'année civile suivant l'achèvement de la base ou, si elle est mise à la disposition du public avant son expiration, suivant cette première mise à disposition. "
                "Un nouvel investissement substantiel ouvre un nouveau délai."
            )
        ),
    },
    {
        "num": 15,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Concurrence libre des organismes de gestion collective (OGC)",
        "nature": "UE + Souplesse",
        "base": "Dir. 2014/26/UE (Gestion collective)",
        "texte": (
            (
                "Tout titulaire de droits est libre de confier la gestion de tout ou partie de ses droits à l'organisme de gestion collective de son choix établi dans l'Union européenne, ou de les gérer individuellement, et d'accorder librement des licences non commerciales (notamment licences libres). "
                "Les organismes de gestion collective respectent les obligations de transparence, de gouvernance et de reversement sous neuf mois prévues par la directive 2014/26/UE. "
                "Toute extension réglementaire obligatoire d'un accord collectif à des non-signataires est abrogée. "
                "Le ministre chargé de la culture contrôle le respect de ces obligations et reçoit les signalements des intéressés ; "
                "après une procédure contradictoire, il peut prononcer un avertissement, une injonction ou une sanction pécuniaire d'au plus 3 % des recettes annuelles, dans la limite de 300 000 euros, sous recours de pleine juridiction. "
                "Il agrée l'organisme chargé de percevoir la rémunération du prêt public prévue à l'article 3."
            )
        ),
    },
    {
        "num": 16,
        "livre": "Livre I — Droit d'auteur, droits voisins et liberté d'innovation",
        "titre": "Suppression des quotas et régimes spéciaux nationaux redondants",
        "nature": "Souplesse libérale",
        "base": "Simplification normative (droit de suite plafonné UE, fin des commissions administratives)",
        "texte": (
            "Le droit de suite sur les reventes d'œuvres graphiques et plastiques s'applique au strict plancher de la directive 2001/84/CE, selon le barème dégressif par tranches et le seuil minimal de prix de vente fixés par décret en Conseil d'État, avec un plafond de 12 500 euros par revente. "
            "Le droit est à la charge du vendeur ; le professionnel du marché de l'art intervenant dans la revente en assure le versement à l'auteur ou à ses ayants droit. "
            "Les commissions administratives paritaires nationales chargées de fixer par voie réglementaire les barèmes de cession ou d'exploitation sont supprimées."
        ),
    },

    # =========================================================================
    # LIVRE II — BREVETS D'INVENTION ET CERTIFICATS D'UTILITÉ (17-26)
    # =========================================================================
    {
        "num": 17,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Conditions de brevetabilité alignées sur la Convention sur le brevet européen",
        "nature": "UE + International",
        "base": "Art. 52 à 57 CBE ; Dir. 98/44/CE (Biotechnologies)",
        "texte": (
            (
                "Est brevetable, dans tous les domaines technologiques, toute invention nouvelle, impliquant une activité inventive et susceptible d'application industrielle. "
                "Ne sont pas considérés comme des inventions les découvertes, théories scientifiques, méthodes mathématiques, créations esthétiques, plans ou méthodes dans l'exercice d'activités intellectuelles ou économiques, ainsi que les programmes d'ordinateur pris en tant que tels. "
                "Ne sont pas brevetables : "
                "1° les méthodes de traitement chirurgical ou thérapeutique et de diagnostic appliquées au corps humain ou animal ; "
                "2° le corps humain, aux différents stades de sa constitution et de son développement, et la simple découverte d'un de ses éléments, y compris la séquence d'un gène, seule l'application technique d'une fonction d'un tel élément pouvant être protégée ; "
                "3° les inventions dont l'exploitation serait contraire à la dignité humaine, à l'ordre public ou aux bonnes mœurs, notamment le clonage humain, la modification de l'identité génétique germinale de l'être humain, l'utilisation d'embryons humains à des fins industrielles ou commerciales et la modification de l'identité génétique des animaux leur causant des souffrances sans utilité médicale substantielle ; "
                "4° les variétés végétales, les races animales, les procédés essentiellement biologiques d'obtention de végétaux ou d'animaux et les produits exclusivement obtenus par ces procédés."
            )
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Dépôt électronique simplifié, examen et durée de 20 ans",
        "nature": "Souplesse libérale",
        "base": "Simplification INPI ; Durée standard ADPIC/CBE",
        "texte": (
            (
                "La demande de brevet est déposée par voie électronique auprès de l'Institut national de la propriété industrielle (INPI), donne lieu à un rapport de recherche d'antériorité et à un examen de nouveauté et d'activité inventive, et confère une protection de vingt ans à compter de la date de dépôt sous réserve du paiement des annuités. "
                "Un certificat d'utilité d'une durée de dix ans peut être délivré selon une procédure allégée. "
                "La demande expose l'invention de façon suffisamment claire et complète pour qu'un homme du métier puisse l'exécuter ; "
                "les revendications, fondées sur la description, déterminent l'étendue de la protection. "
                "La demande est publiée dix-huit mois après son dépôt ou la date de priorité, ou plus tôt à la requête du demandeur."
            )
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Inventions de salariés : règles claires et fin du contentieux CNIS",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Simplification du régime des inventions de salariés",
        "texte": (
            "Les inventions réalisées par un salarié dans l'exécution d'un contrat de travail comportant une mission inventive ou d'études et recherches appartiennent de plein droit à l'employeur ; "
            "la rémunération supplémentaire ou prime d'invention est librement déterminée par le contrat de travail ou l'accord d'entreprise. "
            "Toutes les autres inventions appartiennent au salarié. La Commission nationale des inventions de salariés (CNIS) est supprimée au profit de la médiation libre et du juge judiciaire."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Droits conférés par le brevet et exceptions de recherche",
        "nature": "UE + Souplesse",
        "base": "Accord JUB art. 25 à 27 ; Exemption Bolar (dir. 2001/83/CE)",
        "texte": (
            "Le brevet confère à son titulaire le droit d'interdire la fabrication, l'offre, la mise dans le commerce, l'utilisation ou l'importation du produit ou procédé breveté sans son consentement. "
            "Ces droits ne s'étendent pas aux actes accomplis dans un cadre privé et non commercial, aux actes accomplis à titre expérimental portant sur l'objet de l'invention, "
            "ni aux études et essais nécessaires à l'obtention d'une autorisation de mise sur le marché d'un médicament générique ou biosimilaire (exemption Bolar)."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Épuisement des droits dans l'Espace économique européen",
        "nature": "UE",
        "base": "Art. 34 & 36 TFUE ; Jurisprudence CJUE",
        "texte": (
            "Les droits conférés par le brevet ne s'étendent pas aux actes concernant le produit couvert accomplis sur le territoire français "
            "après que ce produit a été mis dans le commerce dans un État membre de l'Union européenne ou de l'Espace économique européen par le titulaire ou avec son consentement exprès."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Liberté des cessions, licences et copropriété de brevets",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Liberté contractuelle",
        "texte": (
            (
                "Les droits attachés à un brevet ou à une demande de brevet sont librement transmissibles, cessibles, licenciables et nantissables en tout ou partie. "
                "Les actes sont opposables aux tiers dès leur inscription électronique au registre national des brevets. "
                "Le présent article s'applique aux marques et aux dessins ou modèles, dont les actes sont inscrits au registre correspondant ; "
                "la transmission de l'entreprise entière emporte, sauf convention contraire, celle de ses marques. "
                "Sauf convention contraire, chaque copropriétaire d'un brevet peut l'exploiter, agir en contrefaçon à son profit en informant les autres et concéder une licence non exclusive, à charge d'indemniser équitablement les copropriétaires qui n'exploitent pas ; "
                "la licence exclusive requiert l'accord de tous ou l'autorisation du juge."
            )
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Licences obligatoires strictement encadrées et indemnisées",
        "nature": "Constitution + International",
        "base": "Art. 17 DDHC ; Art. 31 Accord ADPIC",
        "texte": (
            (
                "Une licence obligatoire non exclusive ne peut être accordée par décision judiciaire qu'à défaut d'exploitation sérieuse sans excuse légitime, trois ans après la délivrance du brevet et quatre ans après le dépôt de la demande, ou pour permettre l'exploitation d'un brevet dépendant constituant un progrès technique important, et toujours moyennant une indemnité juste et équitable tenant compte de la valeur économique de l'autorisation. "
                "Une telle licence peut aussi être accordée par décret, moyennant la même indemnité et sans ces conditions, en cas d'urgence sanitaire ou de défense nationale avérée."
            )
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Opposition et nullité administrative devant l'INPI",
        "nature": "Souplesse libérale",
        "base": "Procédure rapide inspirée de l'OEB",
        "texte": (
            (
                "Tout tiers peut former opposition à un brevet français devant l'INPI dans un délai de neuf mois suivant sa délivrance. "
                "La nullité d'un brevet est prononcée par le tribunal judiciaire ou, à titre principal sur demande administrative, par l'INPI lorsque les conditions de l'article 17 ne sont pas remplies, que l'invention n'est pas suffisamment exposée ou que l'objet du brevet s'étend au-delà du contenu de la demande initiale."
            )
        ),
    },
    {
        "num": 25,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Brevet européen à effet unitaire et Juridiction unifiée du brevet",
        "nature": "UE",
        "base": "Règlement (UE) n° 1257/2012 ; Accord JUB",
        "texte": (
            (
                "Le brevet européen à effet unitaire régi par le règlement (UE) n° 1257/2012 produit ses effets de plein droit sur le territoire français et relève de la compétence de la Juridiction unifiée du brevet conformément à l'accord international en vigueur. "
                "Le brevet européen délivré par l'Office européen des brevets désignant la France y produit les mêmes effets qu'un brevet national dans les conditions de la Convention sur le brevet européen, le brevet français couvrant la même invention cessant de produire ses effets lorsque le brevet européen, devenu définitif après le délai ou la procédure d'opposition, a fait l'objet d'une dérogation à la compétence de la Juridiction unifiée du brevet, et sous réserve du régime transitoire de dérogation de compétence prévu par l'accord relatif à la Juridiction unifiée du brevet (art. "
                "83)."
            )
        ),
    },
    {
        "num": 26,
        "livre": "Livre II — Brevets d'invention et certificats d'utilité",
        "titre": "Certificats complémentaires de protection (application directe)",
        "nature": "UE",
        "base": "Règlements (CE) n° 469/2009 (médicaments) & n° 1610/96 (phytopharmaceutiques)",
        "texte": (
            "Les certificats complémentaires de protection prolongeant la durée de protection des médicaments et produits phytopharmaceutiques "
            "sont directement régis par les règlements européens en vigueur, sans règle nationale supplémentaire."
        ),
    },

    # =========================================================================
    # LIVRE III — MARQUES ET INDICATIONS GÉOGRAPHIQUES (27-35)
    # =========================================================================
    {
        "num": 27,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Signes susceptibles de constituer une marque",
        "nature": "UE",
        "base": "Art. 3 dir. (UE) 2015/2436",
        "texte": (
            "Peuvent constituer une marque tous les signes — notamment les mots, dessins, lettres, chiffres, couleurs, formes du produit ou sons — "
            "à condition qu'ils soient propres à distinguer les produits ou services d'une entreprise de ceux d'autres entreprises "
            "et à être représentés dans le registre d'une manière claire et précise permettant de déterminer l'objet exact de la protection, conformément à l'article 3 de la directive (UE) 2015/2436."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Motifs absolus et relatifs de refus",
        "nature": "UE",
        "base": "Art. 4 & 5 dir. (UE) 2015/2436",
        "texte": (
            (
                "Ne peut être enregistré comme marque un signe dépourvu de caractère distinctif, exclusivement descriptif ou usuel, contraire à l'ordre public, de nature à tromper le public, constitué exclusivement par une forme ou une autre caractéristique imposée par la nature du produit, nécessaire à l'obtention d'un résultat technique ou lui donnant une valeur substantielle, exclu par le droit de l'Union ou l'article 6 ter de la convention de Paris, déposé de mauvaise foi, ou portant atteinte à un droit antérieur (marque antérieure identique ou générant un risque de confusion, marque renommée, dénomination sociale, indication géographique ou droit d'auteur). "
                "Une marque enregistrée en méconnaissance du présent article est nulle. "
                "Le défaut de caractère distinctif et le caractère descriptif ou usuel ne sont pas opposables au signe qui a acquis un caractère distinctif par l'usage."
            )
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Enregistrement, opposition et renouvellement (10 ans)",
        "nature": "UE",
        "base": "Art. 43, 48 & 49 dir. (UE) 2015/2436",
        "texte": (
            "L'enregistrement de la marque produit ses effets pour une période de dix ans à compter de la date de dépôt et est indéfiniment renouvelable par périodes de dix ans. "
            "Tout titulaire d'un droit antérieur peut former opposition devant l'INPI dans un délai de deux mois à compter de la publication de la demande."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Droits conférés par la marque et limitations loyales",
        "nature": "UE",
        "base": "Art. 10 & 14 dir. (UE) 2015/2436",
        "texte": (
            "L'enregistrement de la marque confère à son titulaire le droit exclusif d'interdire à tout tiers, sans son consentement, tout usage dans la vie des affaires, pour des produits ou services : "
            "1° d'un signe identique à la marque pour des produits ou services identiques à ceux pour lesquels elle est enregistrée ; "
            "2° d'un signe identique ou similaire pour des produits ou services identiques ou similaires, s'il existe dans l'esprit du public un risque de confusion, incluant le risque d'association ; "
            "3° d'un signe identique ou similaire à une marque renommée, pour des produits ou services identiques, similaires ou non similaires, lorsque cet usage sans juste motif tire indûment profit du caractère distinctif ou de la renommée de la marque ou leur porte préjudice. "
            "La marque ne permet pas d'interdire à un tiers l'usage conforme aux usages honnêtes en matière industrielle ou commerciale de son nom, d'indications descriptives, "
            "ou de la marque lorsqu'elle est nécessaire pour indiquer la destination d'un produit ou service, notamment en tant qu'accessoire ou pièce détachée."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Épuisement du droit de marque dans l'EEE",
        "nature": "UE",
        "base": "Art. 15 dir. (UE) 2015/2436",
        "texte": (
            "Le droit conféré par la marque ne permet pas à son titulaire d'interdire l'usage de celle-ci pour des produits qui ont été mis dans le commerce dans l'Espace économique européen "
            "sous cette marque par le titulaire ou avec son consentement, sauf motif légitime tenant notamment à la modification ou l'altération de l'état des produits."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Déchéance pour défaut d'usage sérieux (5 ans) et nullité administrative",
        "nature": "UE",
        "base": "Art. 16, 19 & 45 dir. (UE) 2015/2436",
        "texte": (
            (
                "Encourt la déchéance de ses droits le titulaire d'une marque qui, sans justes motifs, n'en a pas fait un usage sérieux pour les produits ou services visés pendant une période ininterrompue de cinq ans, ou lorsque la marque est devenue, de son fait, la désignation usuelle du produit dans le commerce ou propre à induire le public en erreur. "
                "Les demandes en déchéance ou en nullité sont traitées par procédure administrative rapide devant l'INPI, conformément à l'article 45 de la directive (UE) 2015/2436. "
                "Le tribunal judiciaire en connaît lorsqu'elles sont formées à titre reconventionnel ou de façon connexe à une action relevant de sa compétence. "
                "Le titulaire d'une marque antérieure enregistrée depuis plus de cinq ans qui s'en prévaut dans une opposition, une demande en nullité ou une action en contrefaçon prouve, si le défendeur le demande, son usage sérieux au cours des cinq années précédentes ou de justes motifs de non-usage. "
                "Celui qui a toléré en connaissance de cause pendant cinq années consécutives l'usage d'une marque postérieure enregistrée ne peut plus agir contre elle, sauf dépôt de mauvaise foi."
            )
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Marques collectives et de certification",
        "nature": "UE",
        "base": "Art. 27 à 36 dir. (UE) 2015/2436",
        "texte": (
            "Des marques collectives et des marques de certification peuvent être enregistrées selon les conditions prévues par la directive (UE) 2015/2436, "
            "moyennant le dépôt d'un règlement d'usage objectif et non discriminatoire."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Marque de l'Union européenne (application directe)",
        "nature": "UE",
        "base": "Règlement (UE) 2017/1001",
        "texte": (
            "La marque de l'Union européenne régie par le règlement (UE) 2017/1001 produit ses effets unitaires de plein droit sur l'ensemble du territoire français."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Marques et indications géographiques",
        "titre": "Indications géographiques européennes (application directe)",
        "nature": "UE",
        "base": "Règlements (UE) 2024/1143 (agricoles) & 2023/2411 (artisanales et industrielles)",
        "texte": (
            (
                "La protection des indications géographiques agricoles, viticoles, spiritueuses, artisanales et industrielles est directement régie par les règlements (UE) 2024/1143 et (UE) 2023/2411, sans autre homologation nationale. "
                "La phase nationale prévue par ces règlements est conduite par l'Institut national de l'origine et de la qualité, dans les conditions de l'article 31 du Code rural minimal, pour les produits agricoles, les vins et les boissons spiritueuses, et par l'Institut national de la propriété industrielle pour les produits artisanaux et industriels."
            )
        ),
    },

    # =========================================================================
    # LIVRE IV — DESSINS, MODÈLES ET SECRETS D'AFFAIRES (36-42)
    # =========================================================================
    {
        "num": 36,
        "livre": "Livre IV — Dessins, modèles et secrets d'affaires",
        "titre": "Protection des dessins et modèles (nouveauté et caractère individuel)",
        "nature": "UE",
        "base": "Art. 3 à 6 dir. (UE) 2024/2823",
        "texte": (
            (
                "Peut être protégée à titre de dessin ou modèle l'apparence d'un produit ou d'une partie de produit, y compris numérique ou animée, à condition qu'elle soit nouvelle et présente un caractère individuel produisant sur l'utilisateur averti une impression globale différente de tout dessin ou modèle antérieur, conformément à la directive (UE) 2024/2823. "
                "L'enregistrement confère à son titulaire le droit exclusif d'utiliser le dessin ou modèle et d'interdire à tout tiers, sans son consentement, la fabrication, l'offre, la mise sur le marché, l'importation, l'exportation, l'utilisation ou le stockage à ces fins d'un produit qui l'incorpore, ainsi que la création, la copie et le partage de fichiers permettant de le fabriquer, dans les conditions et limites des articles 16 et 18 de cette directive. "
                "Il est annulé par le tribunal judiciaire pour l'un des motifs énumérés à l'article 14 de la même directive."
            )
        ),
    },
    {
        "num": 37,
        "livre": "Livre IV — Dessins, modèles et secrets d'affaires",
        "titre": "Exclusions techniques et durée maximale de 25 ans",
        "nature": "UE",
        "base": "Art. 7 & 10 dir. (UE) 2024/2823",
        "texte": (
            "Les caractéristiques de l'apparence exclusivement imposées par la fonction technique du produit ne confèrent aucun droit. "
            "L'enregistrement produit ses effets pour cinq ans à compter du dépôt, renouvelable par tranches de cinq ans jusqu'à un maximum de vingt-cinq ans."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Dessins, modèles et secrets d'affaires",
        "titre": "Clause de réparation : libéralisation des pièces détachées visibles",
        "nature": "UE + Souplesse",
        "base": "Art. 19 dir. (UE) 2024/2823",
        "texte": (
            (
                "Conformément à l'article 19 de la directive (UE) 2024/2823, aucune protection au titre d'un dessin ou modèle enregistré n'est conférée à une pièce composant un produit complexe dont l'apparence conditionne celle du produit complexe, lorsque cette pièce est utilisée aux seules fins de permettre la réparation dudit produit complexe de manière à lui rendre son apparence initiale, sous réserve d'informer clairement les consommateurs de l'origine commerciale de la pièce. "
                "Par dérogation à l'article 53, la protection reconnue à ces pièces par le droit antérieur est maintenue, dans les mêmes limites et jusqu'au 9 décembre 2032 au plus tard, pour les dessins ou modèles dont l'enregistrement a été demandé avant le 8 décembre 2024."
            )
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Dessins, modèles et secrets d'affaires",
        "titre": "Épuisement et cumul proportionné avec le droit d'auteur",
        "nature": "UE",
        "base": "Art. 21 & 23 dir. (UE) 2024/2823",
        "texte": (
            "Les droits conférés par un dessin ou modèle sont épuisés dès la mise dans le commerce du produit dans l'Espace économique européen par le titulaire ou avec son consentement. "
            "Un dessin ou modèle enregistré ne bénéficie du droit d'auteur qu'à la stricte condition de satisfaire à l'exigence d'originalité de l'article 2."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Dessins, modèles et secrets d'affaires",
        "titre": "Dessins ou modèles de l'Union européenne (application directe)",
        "nature": "UE",
        "base": "Règlement (UE) 2024/2822",
        "texte": (
            "Les dessins ou modèles enregistrés et non enregistrés de l'Union européenne régis par le règlement (UE) 2024/2822 produisent leurs effets de plein droit sur le territoire français."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Dessins, modèles et secrets d'affaires",
        "titre": "Topographies de semi-conducteurs et obtentions végétales",
        "nature": "UE",
        "base": "Dir. 87/54/CEE ; Règlement (CE) n° 2100/94",
        "texte": (
            "Les topographies originales de produits semi-conducteurs bénéficient d'une protection de dix ans conformément à la directive 87/54/CEE. "
            "La protection des obtentions végétales relève directement du règlement (CE) n° 2100/94, avec dépôt national simplifié facultatif auprès de l'INPI."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Dessins, modèles et secrets d'affaires",
        "titre": "Protection des secrets d'affaires",
        "nature": "UE",
        "base": "Dir. (UE) 2016/943 (renvoi au code de commerce)",
        "texte": (
            (
                "La protection des savoir-faire et informations commerciales non divulgués (secrets d'affaires) contre l'obtention, l'utilisation et la divulgation illicites s'exerce conformément à la directive (UE) 2016/943 telle que transposée aux articles 25 à 27 du Code de commerce minimal."
            )
        ),
    },

    # =========================================================================
    # LIVRE V — RESPECT DES DROITS, GOUVERNANCE ET DISPOSITIONS TRANSITOIRES (43-55)
    # =========================================================================
    {
        "num": 43,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Action en contrefaçon et compétence judiciaire",
        "nature": "UE + Constitution",
        "base": "Art. 3 dir. 2004/48/CE ; Art. 16 DDHC",
        "texte": (
            (
                "Toute atteinte portée aux droits exclusifs définis par le présent code constitue une contrefaçon engageant la responsabilité civile de son auteur. "
                "Les procédures et mesures de respect des droits sont loyales, équitables, proportionnées et évitent de créer des obstacles au commerce légitime, conformément à l'article 3 de la directive 2004/48/CE. "
                "Les actions civiles en contrefaçon relèvent de la compétence exclusive des tribunaux judiciaires spécialisés désignés par voie réglementaire ; "
                "elles peuvent être exercées par le titulaire du droit, par le licencié exclusif après mise en demeure restée sans effet ou par un organisme de gestion collective habilité. "
                "L'action civile se prescrit par cinq ans à compter du jour où le titulaire du droit a connu ou aurait dû connaître le dernier fait lui permettant de l'exercer. "
                "Donnent lieu aux mêmes actions, conformément aux articles 6 et 7 de la directive 2001/29/CE, le contournement en connaissance de cause d'une mesure technique efficace protégeant une œuvre autre qu'un logiciel, un objet de droit voisin ou une base de données, la fabrication, la distribution ou la fourniture de moyens principalement destinés à ce contournement, ainsi que la suppression ou la modification non autorisée, en connaissance de cause, des informations électroniques sur le régime des droits. "
                "Le juge peut ordonner au titulaire de permettre l'exercice effectif des exceptions prévues aux articles 8, 9 et 56."
            )
        ),
    },
    {
        "num": 44,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Preuves, saisie-contrefaçon et droit d'information",
        "nature": "UE",
        "base": "Art. 6, 7 & 8 dir. 2004/48/CE",
        "texte": (
            "Sur requête motivée appuyée d'éléments de preuve raisonnablement accessibles, le juge judiciaire peut ordonner des mesures rapides et proportionnées de conservation des preuves "
            "(saisie-contrefaçon descriptive ou réelle) sous réserve de la protection des informations confidentielles et, le cas échéant, d'une garantie financière. "
            "Il peut également ordonner la communication d'informations sur l'origine et les réseaux de distribution des marchandises ou services contrefaisants, conformément à l'article 8 de la directive 2004/48/CE. "
            "À défaut pour le requérant de s'être pourvu au fond dans le délai fixé par décret en Conseil d'État, au plus vingt jours ouvrables ou trente-et-un jours calendaires, la saisie-contrefaçon est nulle de plein droit."
        ),
    },
    {
        "num": 45,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Mesures provisoires, injonctions et rappel des circuits commerciaux",
        "nature": "UE",
        "base": "Art. 9, 10 & 11 dir. 2004/48/CE",
        "texte": (
            "Le juge peut prononcer en référé toute injonction provisoire destinée à prévenir une atteinte imminente ou à faire cesser une contrefaçon avérée, "
            "et au fond ordonner la cessation de l'atteinte sous astreinte, le rappel ou la destruction des produits contrefaisants aux frais du contrevenant, "
            "ainsi que toute injonction proportionnée à l'encontre des intermédiaires dont les services sont utilisés par un tiers pour porter atteinte à un droit de propriété intellectuelle, conformément à l'article 8 § 3 de la directive 2001/29/CE et à l'article 11 de la directive 2004/48/CE, dans le strict respect de la liberté d'expression. "
            "Les mesures provisoires cessent de produire effet si le demandeur ne saisit pas la juridiction au fond dans le délai fixé par décret en Conseil d'État."
        ),
    },
    {
        "num": 46,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Dommages-intérêts réparant le préjudice réel",
        "nature": "UE",
        "base": "Art. 13 dir. 2004/48/CE",
        "texte": (
            "Pour fixer les dommages-intérêts dus au titulaire lésé, conformément à l'article 13 de la directive 2004/48/CE, la juridiction prend en considération distinctement "
            "les conséquences économiques négatives subies par la partie lésée (manque à gagner et pertes subies), le préjudice moral et les bénéfices réalisés par le contrevenant, "
            "ou alloue, sur demande de la partie lésée, une somme forfaitaire au moins égale au montant des redevances qui auraient été dues si l'autorisation avait été demandée."
        ),
    },
    {
        "num": 47,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Interdiction du blocage administratif et abrogation de la réponse graduée (ex-Hadopi)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 11 & 16 DDHC (CC 2009-580 DC) ; Abrogation réponse graduée ARCOM",
        "texte": (
            "Conformément aux articles 11 et 16 de la Déclaration des droits de l'homme et du citoyen, aucune mesure de blocage d'un site internet, de déréférencement ou de restriction d'accès "
            "pour atteinte à un droit de propriété intellectuelle ne peut être ordonnée sans décision préalable de l'autorité judiciaire. "
            "La procédure administrative de réponse graduée et de collecte d'adresses IP contre les particuliers (ex-Hadopi) est abrogée."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Sanctions pénales recentrées sur la contrefaçon commerciale délibérée",
        "nature": "Souplesse libérale",
        "base": "Art. 8 DDHC (proportionnalité des peines) ; Art. 61 ADPIC",
        "texte": (
            (
                "Est puni de trois ans d'emprisonnement et de 300 000 euros d'amende le fait de reproduire, représenter, fabriquer, importer, détenir en vue de la vente ou mettre en vente, de manière volontaire et à une échelle commerciale, tout bien, œuvre ou service portant atteinte à un droit exclusif protégé par le présent code. "
                "Lorsque l'infraction est commise en bande organisée ou porte sur des marchandises dangereuses pour la santé ou la sécurité, les peines sont celles de l'article 54 du Code pénal minimal, sans préjudice de la responsabilité pénale des personnes morales. "
                "Les infractions pénales attachées aux manquements purement formels, contractuels ou non commerciaux sont abrogées."
            )
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Retenue en douane (application directe UE)",
        "nature": "UE",
        "base": "Règlement (UE) n° 608/2013 (Contrôle douanier PI)",
        "texte": (
            "La retenue et la destruction simplifiée par l'administration des douanes des marchandises soupçonnées de porter atteinte à un droit de propriété intellectuelle "
            "sont directement régies par le règlement (UE) n° 608/2013."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Médiation, arbitrage et libre représentation",
        "nature": "Souplesse libérale",
        "base": "Ouverture de la représentation devant l'INPI ; Liberté d'arbitrage",
        "texte": (
            "Tout litige patrimonial relatif aux droits de propriété intellectuelle peut être réglé librement par médiation, transaction ou arbitrage. "
            "Les dépôts et procédures devant l'INPI peuvent être effectués directement par le déposant ou par tout mandataire librement choisi, sans monopole réglementaire de représentation."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "INPI recentré : guichet numérique unique et open data gratuit",
        "nature": "Souplesse libérale",
        "base": "Modernisation INPI ; Données ouvertes",
        "texte": (
            "L'Institut national de la propriété industrielle (INPI), établissement public administratif de l'État, assure la réception électronique, l'examen, la délivrance et la tenue des registres publics des brevets, marques et dessins ou modèles. "
            "Les procédures administratives d'opposition, de nullité et de déchéance devant l'INPI respectent le principe du contradictoire ; les décisions du directeur général de l'INPI sont susceptibles de recours devant la cour d'appel désignée par voie réglementaire dans un délai d'un mois à compter de leur notification. "
            "À peine de caducité relevée d'office, le requérant remet ses conclusions au greffe dans un délai de trois mois à compter de l'acte de recours ; la cour d'appel peut ordonner le sursis à statuer dans l'intérêt d'une bonne administration de la justice, notamment dans l'attente d'une décision portant sur la validité d'un titre antérieur. "
            "L'intégralité des registres, titres, textes de brevets et décisions de l'INPI est publiée gratuitement en données ouvertes librement réutilisables."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Redevances plafonnées aux coûts et consentement à l'impôt",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Les redevances perçues par l'INPI couvrent le coût effectif du service rendu d'enregistrement, d'examen et de tenue des registres, ainsi que les reversements dus à l'Office européen des brevets en application de la Convention sur le brevet européen (art. 39). "
            "Conformément à l'article 14 de la Déclaration des droits de l'homme et du citoyen et à l'article 34 de la Constitution, "
            "toute taxe parafiscale, redevance obligatoire ou prélèvement sur les œuvres, supports ou modèles d'intelligence artificielle ne peut être institué que par la loi, notamment en loi de finances."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Non-rétroactivité et maintien des titres et contrats en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC (protection des droits acquis)",
        "texte": (
            "Les brevets, marques, dessins et modèles, droits d'auteur et contrats de cession ou de licence valablement acquis ou conclus avant l'entrée en vigueur du présent code "
            "demeurent intégralement protégés et régis par leurs stipulations initiales jusqu'à leur terme."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Abrogation du Code de la propriété intellectuelle antérieur",
        "nature": "Codification",
        "base": "Abrogation des 1 891 articles du CPI en vigueur",
        "texte": (
            (
                "Sont abrogés, à la date d'entrée en vigueur du présent code et sous réserve de l'article 57, l'ensemble des 1 891 articles des parties législative et réglementaire du Code de la propriété intellectuelle en vigueur ainsi que toutes les dispositions réglementaires contraires ou redondantes."
            )
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Entrée en vigueur et décrets d'application",
        "nature": "Codification",
        "base": "Art. 34 & 37 Constitution",
        "texte": (
            "Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation. "
            "Des décrets en Conseil d'État précisent ses modalités d'application, notamment les procédures devant l'INPI, les modalités d'instruction des recours devant les cours d'appel désignées et les juridictions spécialisées."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Exceptions obligatoires du marché unique numérique",
        "nature": "UE",
        "base": "Dir. (UE) 2019/790 (art. 5, 6, 8-11, 14) ; Dir. 2012/28/UE ; Dir. (UE) 2017/1564",
        "texte": (
            "Ne peuvent être interdits, dans les conditions prévues par le droit de l'Union européenne : "
            "1° l'utilisation numérique, y compris transfrontière, d'œuvres à des fins exclusives d'illustration de l'enseignement, sous la responsabilité d'un établissement d'enseignement (art. 5 dir. (UE) 2019/790) ; "
            "2° les copies réalisées par les institutions du patrimoine culturel à des fins de conservation (art. 6 de ladite directive) ; "
            "3° l'utilisation des œuvres indisponibles dans le commerce et des œuvres orphelines (art. 8 à 11 de ladite directive et directive 2012/28/UE) ; "
            "4° la réalisation et la diffusion d'exemplaires en format accessible au profit des personnes aveugles, déficientes visuelles ou ayant d'autres difficultés de lecture des textes imprimés (directive (UE) 2017/1564). "
            "La reproduction d'une œuvre d'art visuel tombée dans le domaine public n'est pas protégée, sauf si elle constitue elle-même une œuvre originale (art. 14 dir. (UE) 2019/790). Toute stipulation contraire aux 1°, 2° et 4° est inopposable."
        ),
    },
    {
        "num": 57,
        "livre": "Livre V — Respect des droits, gouvernance et dispositions transitoires",
        "titre": "Dispositions transitoires et coordination inter-codes",
        "nature": "Constitution",
        "base": "Art. 16 DDHC ; Sécurité juridique et continuité des instances",
        "texte": (
            (
                "Les instances judiciaires, procédures d'opposition, de nullité et de déchéance ainsi que les délais de prescription en cours à la date d'entrée en vigueur du présent code demeurent régis par les dispositions antérieures jusqu'à leur terme. "
                "Les dispositions réglementaires antérieures non contraires au présent code demeurent applicables jusqu'à l'entrée en vigueur des décrets prévus à l'article 55. "
                "Les renvois faits par tout texte à des dispositions abrogées par l'article 54 s'entendent comme faits aux dispositions correspondantes du présent code."
            )
        ),
    },
]
