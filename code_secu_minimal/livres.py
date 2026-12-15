# -*- coding: utf-8 -*-
"""
Code de la sécurité sociale minimal (V1.0 — 60 articles, 5 Livres).
Remplace les 7 338 articles (1 167 435 mots) du Code de la sécurité sociale en vigueur.
100 % compatible avec le socle UE (Règl. 883/2004 coordination, Dir. 2011/24 soins transfrontaliers,
Dir. 2016/2341 IORP II fonds de pension, Règl. 2019/1238 PEPP, Dir. 79/7 égalité)
et 100 % adoptable par simple loi ordinaire / LFSS (Alinéa 11 Préambule 1946 ; Art. 4, 13, 14, 16, 17 DDHC ; Art. 34 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — SOCLE CONSTITUTIONNEL, UNIVERSALITÉ ET COORDINATION UE (1-11)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Garantie constitutionnelle de solidarité sans monopole d'État",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule de 1946 ; Art. 4 & 13 DDHC",
        "texte": (
            "Conformément au onzième alinéa du Préambule de la Constitution de 1946, la Nation garantit à tous l'accès à la protection de la santé, "
            "à la sécurité matérielle face à la vieillesse, au handicap et à l'incapacité de travail. "
            "Cette garantie repose sur la libre concurrence d'organismes assureurs régulés, la responsabilité individuelle par capitalisation "
            "et une solidarité nationale ciblée financée de manière transparente par l'impôt, à l'exclusion de tout monopole légal de gestion."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Universalité et abrogation des 42 régimes spéciaux pour l'avenir",
        "nature": "Constitution + Souplesse",
        "base": "Art. 13 DDHC (égalité devant les charges publiques) ; Fin des régimes spéciaux",
        "texte": (
            "Le présent code s'applique uniformément à l'ensemble des actifs — salariés du secteur privé, travailleurs indépendants, professions libérales, "
            "exploitants agricoles et agents publics — selon une règle unique où un euro cotisé ouvre les mêmes droits pour tous. "
            "Les 42 régimes spéciaux et autonomes de retraite et de sécurité sociale sont fermés à toute nouvelle affiliation à la date d'entrée en vigueur du présent code."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Séparation stricte entre assurance et solidarité nationale",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Les prestations d'assurance (maladie, retraite capitalisée, accidents du travail) sont financées exclusivement par des primes ou cotisations ouvrant des droits personnels directs. "
            "Les prestations de solidarité nationale non contributives (minimum vieillesse, handicap, aide médicale ciblée, allocation unique de solidarité) "
            "sont financées exclusivement par le budget général de l'État voté en loi de finances."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Égalité de traitement entre les hommes et les femmes",
        "nature": "UE + Constitution",
        "base": "Art. 4 dir. 79/7/CEE ; Préambule 1946",
        "texte": (
            "Conformément à la directive 79/7/CEE, le principe de l'égalité de traitement implique l'absence de toute discrimination directe ou indirecte fondée sur le sexe "
            "dans le champ d'application, les conditions d'accès, le calcul des cotisations et le calcul des prestations des régimes légaux de sécurité sociale."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Coordination européenne des systèmes de sécurité sociale (Règl. 883/2004)",
        "nature": "UE",
        "base": "Art. 4, 6, 7 & 11 règlement (CE) n° 883/2004",
        "texte": (
            "L'unicité de la législation applicable aux travailleurs mobiles et détachés, l'égalité de traitement des ressortissants européens, "
            "la totalisation des périodes d'assurance accomplies dans plusieurs États membres et l'exportation sans réduction des prestations en espèces (levée des clauses de résidence) "
            "sont directement régies par le règlement (CE) n° 883/2004 et son règlement d'application (CE) n° 987/2009."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Carte européenne d'assurance maladie (CEAM)",
        "nature": "UE",
        "base": "Art. 19 règlement (CE) n° 883/2004",
        "texte": (
            "Tout assuré affilié auprès d'un organisme agréé en application du présent code dispose gratuitement de la carte européenne d'assurance maladie (CEAM) "
            "lui garantissant la prise en charge des soins médicalement nécessaires lors de ses séjours temporaires dans l'Union européenne et l'Espace économique européen."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Condition de résidence régulière et effective",
        "nature": "Souplesse libérale",
        "base": "Lutte contre la fraude sociale ; Clarté des critères d'ouverture",
        "texte": (
            "Le bénéfice des prestations non contributives de solidarité nationale est subordonné à une résidence régulière, stable et effective en France "
            "d'au moins deux ans, hors ressortissants européens exerçant une activité économique conformément au droit de l'Union européenne."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Compétence exclusive du Parlement en loi de financement (LFSS)",
        "nature": "Constitution",
        "base": "Art. 34 Constitution (LFSS)",
        "texte": (
            "Chaque année, la loi de financement de la sécurité sociale détermine l'équilibre financier des régimes obligatoires subsistants, "
            "plafonne les cotisations et valide la trajectoire d'extinction de la dette sociale."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Fin de la gestion paritaire opaque et des conseils d'administration pléthoriques",
        "nature": "Souplesse libérale",
        "base": "Simplification de la gouvernance sociale",
        "texte": (
            "Les conseils d'administration paritaires des caisses nationales et locales (CNAM, CNAV, CNAF, ACOSS, CPAM, CARSAT, CAF) sont supprimés "
            "au profit d'une gouvernance publique légère, auditée annuellement par la Cour des comptes, et de la libre concurrence des opérateurs privés agréés."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Interopérabilité et identifiant numérique sécurisé anti-fraude",
        "nature": "Souplesse libérale",
        "base": "Sécurisation biométrique / eIDAS 2.0 contre la fraude aux prestations",
        "texte": (
            "Les droits sociaux sont vérifiés en temps réel au moyen d'une carte numérique sécurisée conforme au règlement européen eIDAS, "
            "reliée aux registres d'état civil et fiscaux afin d'éliminer les paiements indus et les usurpations d'identité."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Socle constitutionnel, universalité et coordination UE",
        "titre": "Transparence intégrale des comptes sociaux en open data",
        "nature": "Constitution",
        "base": "Art. 14 & 15 DDHC",
        "texte": (
            "Les comptes détaillés, frais de gestion, délais de traitement et taux de rendement actuariel de l'ensemble des organismes publics et privés "
            "intervenant dans la protection sociale sont publiés chaque année en données ouvertes."
        ),
    },

    # =========================================================================
    # LIVRE II — ASSURANCE MALADIE OUVERTE À LA CONCURRENCE (12-23)
    # =========================================================================
    {
        "num": 12,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Fin du monopole d'assurance maladie et libre choix de l'assureur",
        "nature": "UE + Souplesse",
        "base": "Concurrence Solvabilité II (Code des assurances minimal) ; Modèle suisse/néerlandais",
        "texte": (
            "Le monopole légal de l'assurance maladie obligatoire est abrogé. "
            "Toute personne résidant régulièrement en France souscrit librement un contrat d'assurance maladie couvrant le panier de soins essentiels défini à l'article 13 "
            "auprès de tout assureur, mutuelle ou institution de prévoyance agréé dans l'Union européenne, ou auprès de la caisse publique mise en concurrence sans subvention cachée."
        ),
    },
    {
        "num": 13,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Panier de soins essentiels universel et zéro sélection médicale",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule 1946 (garantie effective de protection de la santé)",
        "texte": (
            "Tout assureur proposant l'assurance maladie de base est tenu d'accepter sans sélection médicale, sans questionnaire de santé et sans délai de carence "
            "toute personne qui en fait la demande pour la couverture du panier de soins essentiels (hospitalisation, médecine de ville, médicaments essentiels et affections de longue durée). "
            "Un mécanisme actuariel neutre de péréquation des risques lourds compense entre assureurs les écarts objectifs de morbidité liés à l'âge et aux pathologies chroniques."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Aide budgétaire ciblée pour les ménages modestes",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule 1946 ; Solidarité ciblée transparente",
        "texte": (
            "Afin qu'aucun résident ne soit privé d'assurance santé en raison de ses revenus, l'État verse un chèque santé dégressif financé en loi de finances "
            "aux ménages modestes, plafonnant le reste à charge de leur prime d'assurance de base à 8 % de leur revenu disponible."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Suppression de la double gestion Sécu + Mutuelle et libre choix de franchise",
        "nature": "Souplesse libérale",
        "base": "Abrogation ANI 2013 (mutuelle obligatoire rigide) & contrats responsables ; Économie ~7 Md€/an de frais de gestion",
        "texte": (
            "L'obligation de double affiliation Sécurité sociale et complémentaire santé d'entreprise ainsi que le cahier des charges réglementaire des contrats dits responsables sont abrogés. "
            "L'assuré traite avec un interlocuteur unique et choisit librement son niveau de franchise annuelle (de 0 à 2 500 euros) et ses options de couverture afin d'ajuster le montant de sa prime."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Soins de santé transfrontaliers dans l'Union européenne (Dir. 2011/24/UE)",
        "nature": "UE",
        "base": "Art. 4 & 7 dir. 2011/24/UE",
        "texte": (
            "Conformément à la directive 2011/24/UE, tout assuré peut librement se faire soigner auprès de tout prestataire de soins établi dans un autre État membre de l'Union européenne "
            "et obtient de son assureur le remboursement des soins à hauteur du tarif applicable en France, sans autorisation préalable hors hospitalisation d'au moins une nuit ou équipements lourds."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Liberté tarifaire, d'installation et de conventionnement des soignants",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Fin du monopole des conventions médicales nationales",
        "texte": (
            "Les médecins, professionnels de santé et cliniques privées s'installent librement, fixent librement leurs honoraires avec transparence préalable "
            "et peuvent librement contracter des réseaux de soins ou tarifs négociés avec un ou plusieurs assureurs. Les pénalités financières liées au parcours de soins imposé sont abrogées."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Égalité hôpital public / cliniques privées (tarification à l'activité neutre)",
        "nature": "Souplesse libérale",
        "base": "Concurrence neutre et efficacité de la dépense hospitalière",
        "texte": (
            "Les établissements de santé publics et privés sont rémunérés sur la base de tarifs identiques à qualité égale, sans subvention d'équilibre occulte, "
            "les missions de permanence des urgences étant financées par contrat transparent."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Accès rapide aux médicaments et dispositifs médicaux autorisés par l'EMA",
        "nature": "UE + Souplesse",
        "base": "Dir. 89/105/CEE (Transparence prix médicaments) ; Fin des retards d'accès nationaux",
        "texte": (
            "Tout médicament disposant d'une autorisation de mise sur le marché délivrée par l'Agence européenne des médicaments (EMA) est commercialisable immédiatement en France. "
            "La décision de prise en charge dans le panier de base intervient dans le délai strict de quatre-vingt-dix jours fixé par la directive 89/105/CEE."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Indemnités journalières : délai de carence unifié à trois jours",
        "nature": "Constitution + Souplesse",
        "base": "Art. 13 DDHC (égalité public / privé)",
        "texte": (
            "L'indemnisation des arrêts de travail pour maladie non professionnelle comporte un délai de carence unifié de trois jours pour tous les salariés du secteur privé et les agents publics. "
            "Les employeurs et salariés assurent librement le maintien de salaire complémentaire auprès de l'assureur de leur choix."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Congé de maternité et de paternité (socle UE)",
        "nature": "UE",
        "base": "Dir. 92/85/CEE (Maternité) & Dir. (UE) 2019/1158 (Paternité)",
        "texte": (
            "L'indemnisation du congé de maternité (quatorze semaines minimum) et du congé de paternité (dix jours ouvrables) est garantie au titre du socle universel "
            "conformément aux directives européennes en vigueur."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Changement annuel libre d'assureur maladie",
        "nature": "Souplesse libérale",
        "base": "Pression concurrentielle sur les primes et la qualité de service",
        "texte": (
            "Tout assuré peut changer librement d'assureur maladie à chaque échéance annuelle, sans frais ni interruption de couverture, par simple notification électronique."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Assurance maladie ouverte à la concurrence",
        "titre": "Aide médicale d'urgence ciblée",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule 1946 ; Maîtrise budgétaire",
        "texte": (
            "Les personnes étrangères en situation irrégulière bénéficient exclusivement d'une aide médicale d'urgence couvrant les soins vitaux, les maladies contagieuses graves et la maternité, "
            "financée sur crédits budgétaires votés en loi de finances."
        ),
    },

    # =========================================================================
    # LIVRE III — RETRAITES : CAPITALISATION ET DROITS ACQUIS SANCTUARISÉS (24-36)
    # =========================================================================
    {
        "num": 24,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Sanctuarisation intégrale des droits acquis (non-rétroactivité)",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC ; Art. 1er Protocole 1 CEDH",
        "texte": (
            "L'intégralité des pensions de retraite déjà liquidées ainsi que tous les trimestres et points acquis dans les régimes de base et complémentaires "
            "antérieurement à l'entrée en vigueur du présent code sont pleinement sanctuarisés et garantis par l'État. "
            "Les droits acquis antérieurement sont convertis de manière transparente en un capital de droits garantis revalorisé chaque année sur l'inflation."
        ),
    },
    {
        "num": 25,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Architecture pérenne à deux étages : socle universel + capitalisation individuelle",
        "nature": "Constitution + Souplesse",
        "base": "Alinéa 11 Préambule 1946 ; Fin du système exclusivement à crédit",
        "texte": (
            "Pour les périodes cotisées à compter de l'entrée en vigueur du présent code, le système français de retraite repose sur deux étages complémentaires : "
            "1° un socle universel de solidarité par répartition plafonnée garantissant une pension de base forfaitaire équilibrée ; "
            "2° un compte individuel de retraite par capitalisation nominatif, propriété pleine et entière de chaque actif."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Socle universel de répartition plafonnée et âge libre à la carte",
        "nature": "Constitution + Souplesse",
        "base": "Équilibre actuariel automatique ; Liberté de choix de l'âge de départ",
        "texte": (
            "Le socle universel de répartition ouvre droit, à compter d'un âge d'équilibre de référence de soixante-cinq ans indexé sur l'espérance de vie, "
            "à une pension forfaitaire uniforme financée par une cotisation plafonnée. "
            "Chaque actif choisit librement son âge de départ dès soixante-deux ans moyennant un coefficient de neutralité actuarielle (décote en cas de départ anticipé, surcote en cas de départ différé)."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Compte individuel de retraite par capitalisation (patrimonial et transmissible)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 17 DDHC (propriété du capital retraite)",
        "texte": (
            "Chaque actif dispose d'un compte individuel de retraite alimenté par une cotisation obligatoire affectée (part salariale et employeur) ainsi que par des versements volontaires libres déductibles de l'impôt sur le revenu. "
            "Les sommes inscrites sur ce compte constituent la propriété privée incessible et insaisissable du titulaire ; en cas de décès avant liquidation totale, "
            "le capital accumulé est intégralement transmis aux héritiers ou bénéficiaires désignés."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Fonds de pension européens (Directive IORP II — 2016/2341)",
        "nature": "UE",
        "base": "Art. 19 & 21 dir. (UE) 2016/2341 (IORP II)",
        "texte": (
            "La gestion des comptes de retraite par capitalisation est ouverte en libre concurrence aux institutions de retraite professionnelle (fonds de pension) agréées en France ou dans tout État membre "
            "conformément à la directive (UE) 2016/2341 (IORP II), aux assureurs Solvabilité II et aux gestionnaires d'actifs réglementés. "
            "Conformément au principe de la personne prudente de l'article 19 de ladite directive, les actifs sont investis dans le seul intérêt à long terme des épargnants, sans quota obligatoire de dette publique."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Produit paneuropéen d'épargne-retraite individuelle (PEPP — Règl. 2019/1238)",
        "nature": "UE",
        "base": "Art. 1er & 17 règlement (UE) 2019/1238 (PEPP)",
        "texte": (
            "Tout actif peut librement loger son épargne retraite dans un produit paneuropéen d'épargne-retraite individuelle (PEPP) régi directement par le règlement (UE) 2019/1238, "
            "bénéficiant de la portabilité intégrale en cas de changement d'État membre de résidence et d'un plafond de frais de gestion sur le PEPP de base."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Portabilité totale et liberté de sortie en capital ou en rente",
        "nature": "Souplesse libérale",
        "base": "Liberté patrimoniale des retraités",
        "texte": (
            "L'épargnant peut transférer gratuitement son compte individuel de retraite d'un gestionnaire à un autre à tout moment. "
            "Lors de son départ en retraite, il choisit librement une sortie en rente viagère, en retraits programmés ou en capital (sous réserve que sa pension totale couvre le minimum vieillesse)."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Financement transparent de la transition sans déficit caché",
        "nature": "Constitution",
        "base": "Art. 34 Constitution (LFSS) ; Sincérité budgétaire",
        "texte": (
            "La bascule des cotisations de la répartition vers les comptes individuels de capitalisation s'opère de manière progressive sur quinze ans par génération. "
            "Le besoin de financement transitoire des droits acquis est couvert de manière transparente en loi de finances par un fonds de transition doté du produit de cessions d'actifs publics non stratégiques, "
            "des économies de gestion issues de la fusion des 42 régimes et d'une contribution de transition dégressive plafonnée."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Cumul emploi-retraite intégralement libre et créateur de droits",
        "nature": "Souplesse libérale",
        "base": "Fin des plafonds et pénalités pénalisant les seniors actifs",
        "texte": (
            "Tout retraité peut librement reprendre ou poursuivre une activité salariée ou indépendante sans plafond de revenus ni délai de carence ; "
            "les cotisations versées au titre de cette activité alimentent intégralement son compte individuel de capitalisation."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Fermeture des régimes complémentaires obligatoires par répartition (Agirc-Arrco)",
        "nature": "Souplesse libérale",
        "base": "Bascule des cotisations complémentaires vers la capitalisation individuelle",
        "texte": (
            "Les réserves financières des régimes complémentaires obligatoires par répartition sont cantonnées au paiement exclusif des points déjà acquis avant l'entrée en vigueur du présent code ; "
            "les cotisations futures des actifs sont intégralement orientées vers leur compte individuel de capitalisation."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Départ anticipé pour pénibilité avérée ou incapacité",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule 1946",
        "texte": (
            "Les actifs justifiant d'une incapacité permanente reconnue médicalement bénéficient d'une liquidation anticipée à taux plein du socle universel et de leur compte individuel dès soixante ans."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Épargne retraite d'entreprise (PER collectif libre)",
        "nature": "Souplesse libérale",
        "base": "Incitation à l'abondement employeur sans forfait social punitif",
        "texte": (
            "Les employeurs peuvent librement abonder les comptes individuels de retraite de leurs salariés dans un cadre fiscal neutre ; "
            "le forfait social sur l'épargne retraite et salariale est abrogé."
        ),
    },
    {
        "num": 36,
        "livre": "Livre III — Retraites : capitalisation et droits acquis sanctuarisés",
        "titre": "Information actuarielle annuelle claire",
        "nature": "UE",
        "base": "Art. 38 dir. (UE) 2016/2341 (relevé des droits à retraite)",
        "texte": (
            "Chaque actif reçoit chaque année par voie électronique un relevé unique et lisible présentant la valeur exacte de son capital retraite, ses rendements nets de frais, "
            "ses droits acquis garantis et son estimation de pension selon l'âge de départ."
        ),
    },

    # =========================================================================
    # LIVRE IV — AT-MP CONCURRENTIELS, FAMILLE ET SOLIDARITÉ CIBLÉE (37-46)
    # =========================================================================
    {
        "num": 37,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Ouverture à la concurrence de l'assurance Accidents du Travail (AT-MP)",
        "nature": "Souplesse libérale",
        "base": "Tarification réelle incitant à la prévention ; Fin du monopole branche AT-MP",
        "texte": (
            "Tout employeur assure obligatoirement ses salariés contre les accidents du travail et maladies professionnelles auprès de l'assureur agréé Solvabilité II de son choix, "
            "mettant fin au monopole public de la branche AT-MP. La tarification reflète la sinistralité réelle de l'entreprise afin d'inciter directement à la prévention."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Allocation familiale universelle unique",
        "nature": "Constitution + Souplesse",
        "base": "Alinéa 10 & 11 Préambule 1946 ; Fusion des aides familiales complexes",
        "texte": (
            "Les aides familiales dispersées sont fusionnées en une allocation familiale universelle mensuelle simple par enfant à charge, "
            "versée automatiquement par l'administration fiscale sans démarche bureaucratique ni condition de ressources confiscatoire."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Allocation unique de solidarité (travailler paie toujours plus)",
        "nature": "Constitution + Souplesse",
        "base": "Alinéa 11 Préambule 1946 ; Fusion RSA + Prime d'activité + APL + ASPA",
        "texte": (
            "Le revenu de solidarité active (RSA), la prime d'activité, les aides personnelles au logement (APL) et l'allocation de solidarité aux personnes âgées (ASPA) "
            "sont fusionnés en une allocation unique de solidarité différentielle, calculée automatiquement sur les revenus réels du foyer. "
            "Son montant est strictement plafonné afin que tout revenu d'activité procure toujours un gain net supérieur à l'inactivité."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Protection du handicap et de la perte d'autonomie",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule 1946",
        "texte": (
            "Les personnes en situation de handicap lourd ou de perte d'autonomie avérée bénéficient d'une allocation dédiée financée par l'impôt en loi de finances, "
            "libre d'utilisation pour financer leurs aides techniques, humaines ou leur accueil, sans récupération confiscatoire sur la résidence principale."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Assurance dépendance volontaire encouragée",
        "nature": "Souplesse libérale",
        "base": "Prévoyance individuelle libre",
        "texte": (
            "Les cotisations versées sur un contrat d'assurance dépendance ou prévoyance longue durée souscrit librement sont déductibles de l'assiette de l'impôt sur le revenu."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Suppression des 101 caisses d'allocations familiales (CAF) redondantes",
        "nature": "Souplesse libérale",
        "base": "Versement automatisé à la source via la DGFiP",
        "texte": (
            "Les caisses d'allocations familiales locales sont dissoutes ; le versement automatique de l'allocation familiale unique et de l'allocation unique de solidarité "
            "est assuré directement par le guichet fiscal et social unique sur la base des déclarations de revenus en temps réel."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Libre choix des modes de garde d'enfants",
        "nature": "Souplesse libérale",
        "base": "Neutralité financière crèche publique / crèche privée / assistante maternelle",
        "texte": (
            "L'aide publique à la garde d'enfants prend la forme d'un crédit ou chèque garde neutre utilisable librement auprès de tout mode d'accueil agréé public ou privé."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Protection des victimes d'accidents médicaux graves",
        "nature": "Constitution",
        "base": "Solidarité nationale ciblée",
        "texte": (
            "L'indemnisation des accidents médicaux graves non fautifs (aléa thérapeutique) demeure assurée par un fonds budgétaire transparent de solidarité nationale."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Lutte effective contre la fraude aux prestations sociales",
        "nature": "Souplesse libérale",
        "base": "Croisement automatisé des fichiers fiscaux, bancaires et d'état civil",
        "texte": (
            "Toute fraude délibérée aux prestations sociales entraîne la restitution intégrale des sommes indûment perçues, une pénalité de 50 % et la suspension temporaire des aides non vitales."
        ),
    },
    {
        "num": 46,
        "livre": "Livre IV — AT-MP concurrentiels, famille et solidarité ciblée",
        "titre": "Libre administration locale en matière d'action sociale",
        "nature": "Constitution",
        "base": "Art. 72 Constitution",
        "texte": (
            "Conformément à l'article 72 de la Constitution, les départements et communes restent libres de compléter l'action sociale sur leur budget propre, "
            "sans transfert de charges nationales non compensées."
        ),
    },

    # =========================================================================
    # LIVRE V — FINANCEMENT ALLÉGÉ, DROITS FACE À L'URSSAF ET TRANSITION (47-60)
    # =========================================================================
    {
        "num": 47,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Allègement de la fiche de paie et plafonnement de la CSG salariale à 6,6 %",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const. ; Travailler doit payer",
        "texte": (
            "La contribution sociale généralisée (CSG) applicable aux revenus d'activité salariée et indépendante est abaissée et plafonnée à 6,6 %. "
            "La contribution pour le remboursement de la dette sociale (CRDS) s'éteint de plein droit dès l'amortissement complet de la dette transférée à la CADES. "
            "L'ensemble des taxes comportementales et contributions sociales sectorielles affectées à la Sécurité sociale est abrogé."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Fusion du recouvrement URSSAF avec l'administration fiscale",
        "nature": "Souplesse libérale",
        "base": "Guichet unique fiscal et social (fin du double contrôle DGFiP + URSSAF)",
        "texte": (
            "Le recouvrement des cotisations obligatoires résiduelles est unifié au sein du guichet unique fiscal et social (DGFiP), "
            "mettant fin à la dualité administrative entre l'impôt et les URSSAF."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Droit à l'erreur social et rescrit social opposable en trente jours",
        "nature": "Constitution + Souplesse",
        "base": "Art. 16 DDHC ; Sécurité juridique des employeurs et indépendants",
        "texte": (
            "Tout employeur ou travailleur indépendant est présumé de bonne foi ; aucune majoration ni pénalité ne peut être appliquée lors d'une première erreur déclarative régularisée dans les trente jours. "
            "Tout rescrit social électronique demeuré sans réponse pendant trente jours vaut approbation tacite opposable à l'organisme de recouvrement."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Contrôle social plafonné à trois mois et prescription unifiée à trois ans",
        "nature": "Constitution + Souplesse",
        "base": "Art. 16 DDHC (droits de la défense)",
        "texte": (
            "Le contrôle social sur place des entreprises de moins de cinquante salariés ne peut excéder trois mois ; la prescription des cotisations est unifiée à trois ans. "
            "La charge de la preuve de tout redressement incombe à l'organisme de contrôle."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Sursis de paiement de plein droit et recours effectif",
        "nature": "Constitution",
        "base": "Art. 16 DDHC ; Fin de l'obligation de payer avant de contester",
        "texte": (
            "Tout recours contentieux contre un redressement de cotisations suspend de plein droit le recouvrement forcé des sommes contestées jusqu'à la décision du tribunal judiciaire. "
            "Les commissions de recours amiable (CRA) internes et obligatoires sont supprimées."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Simplification radicale du bulletin de paie (cinq lignes lisibles)",
        "nature": "Souplesse libérale",
        "base": "Transparence du salaire complet (coût employeur → net payé)",
        "texte": (
            "Le bulletin de paie mentionne de manière claire et synthétique en cinq lignes maximum le salaire super-brut total versé par l'employeur, "
            "la cotisation au socle universel, l'épargne retraite capitalisée sur le compte individuel du salarié, la CSG/impôt sur le revenu et le salaire net versé."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Indépendants et micro-entrepreneurs : cotisation proportionnelle unique en temps réel",
        "nature": "Souplesse libérale",
        "base": "Fin des appels provisionnels décalés de 2 ans qui étouffent les indépendants",
        "texte": (
            "Les travailleurs indépendants acquittent leurs cotisations sociales en temps réel sur leur revenu mensuel ou trimestriel effectivement encaissé, "
            "les appels provisionnels fondés sur les revenus d'années antérieures étant abrogés."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Exonération de cotisations sur les heures supplémentaires et primes de performance",
        "nature": "Souplesse libérale",
        "base": "Incitation directe au travail",
        "texte": (
            "Les heures supplémentaires et primes d'intéressement ou de performance librement versées sont exonérées de toute cotisation sociale au-delà de l'alimentation volontaire du compte retraite."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Dépénalisation des manquements purement déclaratifs sociaux",
        "nature": "Constitution + Souplesse",
        "base": "Art. 8 DDHC (proportionnalité des peines)",
        "texte": (
            "Seuls le travail dissimulé délibéré à grande échelle et la fraude organisée aux prestations sont passibles de sanctions pénales ; "
            "les retards ou erreurs purement déclaratifs relèvent exclusivement de pénalités civiles proportionnées."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Clause de fermeture anti-inflation réglementaire sociale",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Aucune circulaire, lettre ministérielle ou instruction de caisse ne peut créer d'assiette de cotisation ou de condition d'ouverture de droit non expressément prévue par la loi."
        ),
    },
    {
        "num": 57,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Non-rétroactivité intégrale sur les droits et pensions en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC",
        "texte": (
            "Les pensions liquidées, rentes d'incapacité, prestations en cours et droits à retraite acquis avant l'entrée en vigueur du présent code "
            "sont intégralement maintenus et honorés sans diminution."
        ),
    },
    {
        "num": 58,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Transition ordonnée des organismes sociaux sur vingt-quatre mois",
        "nature": "Codification",
        "base": "Sécurité opérationnelle de la transition santé & retraite",
        "texte": (
            "Un décret en Conseil d'État organise sur vingt-quatre mois la bascule informatique des comptes individuels de retraite, "
            "la mise en concurrence des assureurs maladie et le reclassement ou transfert des personnels des caisses réformées dans le respect de leurs droits acquis."
        ),
    },
    {
        "num": 59,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Abrogation intégrale du Code de la sécurité sociale antérieur (7 338 articles)",
        "nature": "Codification",
        "base": "Abrogation des 7 338 articles du Code de la sécurité sociale en vigueur",
        "texte": (
            "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 7 338 articles des parties législative et réglementaire "
            "du Code de la sécurité sociale en vigueur ainsi que toutes les dispositions réglementaires contraires ou redondantes."
        ),
    },
    {
        "num": 60,
        "livre": "Livre V — Financement allégé, droits face à l'URSSAF et transition",
        "titre": "Entrée en vigueur et caractère de loi ordinaire / LFSS",
        "nature": "Codification",
        "base": "Art. 34 Constitution (adoption par loi ordinaire et LFSS sans révision constitutionnelle)",
        "texte": (
            "Le présent code relève intégralement du domaine de la loi ordinaire et des lois de financement de la sécurité sociale et entre en vigueur le 1er janvier de la deuxième année suivant sa promulgation."
        ),
    },
]
