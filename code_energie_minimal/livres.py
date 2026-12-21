"""
Code de l'énergie minimal (V2.2 — 51 articles).
Remplace les 3 219 articles (467 086 mots) du Code de l'énergie actuel au strict plancher UE.
"""
from __future__ import annotations

L1 = "Livre I — Liberté énergétique, neutralité technologique et souveraineté"
L2 = "Livre II — Marchés ouverts de l'électricité, du gaz et de l'hydrogène"
L3 = "Livre III — Réseaux ouverts et régulateur indépendant"
L4 = "Livre IV — Renouvelables et efficacité énergétique au strict plancher UE"
L5 = "Livre V — Clauses de fermeture, sanctions et abrogation"


def A(num: int, livre: str, sec: str, titre: str, nature: str, texte: str, *, ue=None, cj=None, old="", surt=""):
    return {
        "num": num,
        "livre": livre,
        "titre_section": sec,
        "titre": titre,
        "nature": nature,
        "texte": texte,
        "sources_ue": ue or [],
        "sources_const_juris": cj or [],
        "replaces_old": old,
        "surtranspositions_supprimees": surt,
    }


ARTICLES: list[dict] = [
    # ============================== LIVRE I ==============================
    A(1, L1, "Titre I — Principes, mix et liberté des prix", "Liberté énergétique et neutralité technologique", "ORDRE_PUBLIC_MINIMAL",
      "La production, le stockage, la fourniture, le partage et la consommation d'énergie s'exercent librement dans le respect de la sécurité physique, de la sûreté nucléaire et des règles de concurrence du marché intérieur européen. La loi respecte une stricte neutralité technologique entre toutes les sources d'énergie décarbonées ou pilotables, sans plafond politique de capacité.",
      ue=["32019L0944 (art. 3 : marché concurrentiel et non discriminatoire)", "Art. 194 § 2 TFUE"],
      cj=["Art. 4 DDHC (liberté d'entreprendre)"],
      old="Art. L100-1 à L100-4 (objectifs chiffrés rigides empilés, plafond légal de 50 % du nucléaire)",
      surt="Abrogation des objectifs dirigistes contradictoires et consécration de la neutralité technologique."),
    A(2, L1, "Titre I — Principes, mix et liberté des prix", "Souveraineté du mix énergétique et programmation purement indicative", "ORDRE_PUBLIC_MINIMAL",
      "Conformément à l'article 194, paragraphe 2, du traité sur le fonctionnement de l'Union européenne, l'État détermine souverainement son bouquet énergétique, y compris le développement de la filière nucléaire. Tout document stratégique ou programmation pluriannuelle de l'énergie revêt un caractère purement indicatif et n'est pas opposable aux projets privés d'investissement ou de production. La programmation pluriannuelle de l'énergie constitue la déclinaison nationale du plan national intégré en matière d'énergie et de climat prévu par le règlement (UE) 2018/1999. Elle est opposable à l'État et à ses établissements publics pour l'exercice de leurs compétences.",
      ue=["Art. 194 § 2 TFUE", "Règl. (UE) 2018/1999"],
      old="Art. L141-1 à L141-6 (PPE opposable, schémas régionaux climat air énergie SRCAE)",
      surt="Fin de l'opposabilité juridique des schémas planificateurs aux projets privés."),
    A(3, L1, "Titre I — Principes, mix et liberté des prix", "Liberté des prix et abrogation des tarifs réglementés (TRVE) et de l'ARENH", "ORDRE_PUBLIC_UE",
      "1. Conformément à l'article 5 de la directive (UE) 2019/944, les fournisseurs sont libres de fixer le prix auquel ils fournissent de l'électricité et du gaz aux clients.\n"
      "2. Les tarifs réglementés de vente d'électricité (TRVE) et le mécanisme administré d'accès régulé à l'électricité nucléaire historique (ARENH) sont abrogés.\n"
      "3. Une intervention publique temporaire sur les prix n'est permise qu'au bénéfice ciblé des clients en situation de précarité énergétique (article 16) ou en cas de crise régionale ou européenne des prix de l'électricité déclarée conformément à l'article 66 bis de la directive (UE) 2019/944 issu de la directive (UE) 2024/1711. Un décret en Conseil d'État, pris après avis de l'autorité de régulation, fixe la procédure, la durée et le ciblage de l'intervention, dans le respect de l'article 5 de la directive (UE) 2019/944 modifiée.",
      ue=["32019L0944 (Directive (UE) 2019/944, art. 5)", "32024L1711 (Directive (UE) 2024/1711, art. 66 bis)"],
      cj=["CJUE C-265/08 (Federutility)", "CJUE C-121/15 (ANODE : encadrement strict des tarifs réglementés)"],
      old="Art. L336-1 à L337-16 (ARENH, TRVE, boucliers tarifaires ad hoc)",
      surt="Retour à la vérité des prix et suppression de la rente bureaucratique ARENH / TRVE."),
    A(4, L1, "Titre I — Principes, mix et liberté des prix", "Abrogation des Certificats d'Économies d'Énergie (CEE)", "ORDRE_PUBLIC_MINIMAL",
      "Le dispositif obligatoire des certificats d'économies d'énergie (CEE) pesant sur les fournisseurs d'énergie et répercuté sur les factures des ménages et des entreprises est abrogé. Les objectifs nationaux d'économies d'énergie requis par l'article 8 de la directive (UE) 2023/1791 sont poursuivis par la fiscalité énergétique transparente et la rénovation des bâtiments publics (article 40).",
      ue=["32023L1791 (Directive (UE) 2023/1791, art. 8 et 10 : liberté de choisir des mesures alternatives aux CEE)"],
      old="Art. L221-1 à L222-9 (~250 articles et milliards d'euros de taxe cachée et fraudes aux CEE)",
      surt="Suppression de la taxe cachée bureaucratique des CEE (~5 Md€/an sur les factures) grâce aux mesures alternatives autorisées par l'art. 10 EED."),
    A(5, L1, "Titre I — Principes, mix et liberté des prix", "Liberté des contrats d'achat direct à long terme (PPA)", "ORDRE_PUBLIC_UE",
      "Les producteurs et les consommateurs professionnels ou agrégateurs peuvent librement conclure des accords d'achat d'énergie à long terme (PPA), quelle que soit la technologie de production (nucléaire, hydraulique, renouvelable ou gaz), sans autorisation administrative préalable, sans durée maximale ni taxe spécifique, conformément au règlement (UE) 2019/943 modifié et à la directive (UE) 2024/1711.",
      ue=["32024L1711 (Directive (UE) 2024/1711)", "Règlement (UE) 2019/943 modifié 2024/1747"],
      old="Art. L333-1 (entraves administratives aux PPA directs)",
      surt="Sécurisation complète des contrats long terme industriels sur le parc nucléaire et renouvelable."),
    A(6, L1, "Titre I — Principes, mix et liberté des prix", "Autoconsommation et partage d'énergie libres", "ORDRE_PUBLIC_UE",
      "Conformément aux articles 15 et 15 bis de la directive (UE) 2019/944 issus de la directive (UE) 2024/1711, tout ménage, entreprise ou collectivité a le droit de produire, consommer, stocker, vendre et partager de l'électricité sur le réseau public sans agrément préalable, sans limite arbitraire de distance géographique et sans taxe ni redevance punitive sur l'énergie autoconsommée sur site.",
      ue=["32019L0944 (art. 15)", "32024L1711 (art. 15 bis : droit au partage d'énergie)"],
      old="Art. L315-1 à L315-8 (périmètre rigide de 2 km / 20 km et formalisme de personne morale organisatrice)",
      surt="Suppression des limites kilométriques arbitraires et du formalisme sur l'autoconsommation collective."),
    A(7, L1, "Titre II — Sûreté nucléaire, stocks et intégrité des marchés", "Sûreté nucléaire et autorité indépendante (plancher Euratom)", "ORDRE_PUBLIC_UE",
      "La sûreté des installations nucléaires civiles, incluant les réacteurs de grande puissance et les petits réacteurs modulaires (SMR), est assurée sous la responsabilité première de l'exploitant et sous le contrôle d'une autorité de sûreté nucléaire indépendante, conformément à la directive 2009/71/Euratom modifiée. Les procédures d'autorisation sont instruites selon un calendrier prévisible et proportionné aux risques réels.",
      ue=["32009L0071 (Directive 2009/71/Euratom, art. 4, 5 et 6)"],
      old="Superposition code de l'énergie / code de l'environnement sur les installations nucléaires",
      surt="Sûreté Euratom intacte avec calendrier d'autorisation lisible pour nouveaux réacteurs et SMR."),
    A(8, L1, "Titre II — Sûreté nucléaire, stocks et intégrité des marchés", "Stocks stratégiques pétroliers (plancher UE)", "ORDRE_PUBLIC_UE",
      "Conformément à la directive 2009/119/CE, les opérateurs mettent à disposition de l'entité centrale de stockage ou maintiennent un niveau minimal de stocks pétroliers d'urgence correspondant à quatre-vingt-dix jours d'importations journalières nettes moyennes. Pour vérifier les stocks déclarés, les agents habilités de l'administration, accompagnés le cas échéant de représentants de l'entité centrale de stockage, peuvent accéder entre 8 heures et 20 heures aux dépôts et locaux professionnels où ils sont détenus, à l'exclusion des locaux affectés au domicile, après en avoir avisé l'exploitant au moins quarante-huit heures à l'avance ; l'exploitant peut assister au contrôle et en reçoit le compte rendu.",
      ue=["32009L0119 (Directive 2009/119/CE, art. 3)"],
      old="Art. L642-1 à L642-10",
      surt="Maintien du seul plancher européen de 90 jours."),
    A(9, L1, "Titre II — Sûreté nucléaire, stocks et intégrité des marchés", "Intégrité et transparence des marchés de gros (REMIT)", "ORDRE_PUBLIC_UE",
      "L'interdiction des opérations d'initiés et des manipulations de marché sur les marchés de gros de l'électricité et du gaz est exclusivement régie par le règlement (UE) n° 1227/2011 (REMIT) modifié et le règlement (UE) 2019/943, d'application directe, sous le contrôle de l'autorité de régulation mentionnée à l'article 27.",
      ue=["Règlement (UE) n° 1227/2011 (REMIT)", "Règlement (UE) 2019/943"],
      old="Art. L131-2 et s. (recopies partielles de REMIT)",
      surt="Application directe sans recopie nationale des règlements UE."),
    A(10, L1, "Titre II — Sûreté nucléaire, stocks et intégrité des marchés", "Sécurité d'approvisionnement et solidarité européenne", "ORDRE_PUBLIC_UE",
      "La préparation aux risques dans le secteur de l'électricité et la sécurité d'approvisionnement en gaz sont régies par les règlements (UE) 2019/941 et (UE) 2017/1938, d'application directe.",
      ue=["Règlement (UE) 2019/941", "Règlement (UE) 2017/1938"],
      old="Art. L143-1 à L143-7",
      surt="Suppression des recopies redondantes des règlements UE."),

    # ============================== LIVRE II ==============================
    A(11, L2, "Titre I — Droits des clients et concurrence", "Libre choix du fournisseur et changement en 24 heures sans frais", "ORDRE_PUBLIC_UE",
      "Conformément à l'article 12 de la directive (UE) 2019/944 et à l'article 12 de la directive (UE) 2024/1788, tout client final est libre de choisir son fournisseur d'électricité ou de gaz et d'en changer dans un délai maximal de trois semaines, le processus technique ne pouvant excéder vingt-quatre heures à compter de 2026. Aucun frais de changement ou de résiliation n'est exigé des ménages et petites entreprises, hormis l'indemnité proportionnée prévue pour la résiliation anticipée d'un contrat à durée déterminée et à prix fixe.",
      ue=["32019L0944 (art. 12)", "32024L1788 (art. 12)"],
      old="Art. L331-1 à L331-4, L441-1 à L441-5",
      surt="Garantie directe du changement en 24h sans frais."),
    A(12, L2, "Titre I — Droits des clients et concurrence", "Droits contractuels, prix fixes et tarification dynamique", "ORDRE_PUBLIC_UE",
      "1. Tout client final dispose des droits contractuels essentiels prévus aux articles 10 et 11 de la directive (UE) 2019/944 et aux articles 11 et 13 de la directive (UE) 2024/1788 : résumé clair des conditions avant signature, facturation exacte et gratuite fondée sur la consommation réelle, notification préalable de toute modification contractuelle avec droit de résiliation sans frais.\n"
      "2. Les fournisseurs comptant plus de deux cent mille clients proposent au moins une offre à durée déterminée et à prix fixe ainsi qu'une offre à tarification dynamique, conformément à la directive (UE) 2024/1711.",
      ue=["32019L0944 (art. 10, 11 et 18)", "32024L1711 (art. 11 modifié)", "32024L1788 (art. 11 et 13)"],
      old="Art. L224-1 à L224-16 du code de la consommation et L332-1 du code de l'énergie",
      surt="Unification des règles contractuelles au strict plancher UE."),
    A(13, L2, "Titre I — Droits des clients et concurrence", "Agrégation indépendante et effacement de consommation", "ORDRE_PUBLIC_UE",
      "Conformément à l'article 17 de la directive (UE) 2019/944, tout consommateur peut participer librement aux marchés de l'électricité par l'intermédiaire d'un agrégateur indépendant de son choix, sans accord préalable de son fournisseur ni pénalité discriminatoire.",
      ue=["32019L0944 (art. 17 : participation active de la demande par agrégation)"],
      old="Art. L271-1 à L271-4 (régime français lourd de versement au fournisseur)",
      surt="Ouverture complète de l'effacement et de la flexibilité."),
    A(14, L2, "Titre I — Droits des clients et concurrence", "Stockage d'énergie et électromobilité concurrentiels", "ORDRE_PUBLIC_UE",
      "Le déploiement, la détention et l'exploitation d'installations de stockage d'énergie et de points de recharge pour véhicules électriques sont ouverts à la libre concurrence. Conformément aux articles 33 et 36 de la directive (UE) 2019/944, les gestionnaires de réseaux ne peuvent détenir, développer ou exploiter de telles installations, sauf carence avérée du marché constatée par appel d'offres ouvert.",
      ue=["32019L0944 (art. 33 et 36)"],
      old="Art. L352-1 à L353-13",
      surt="Interdiction aux monopoles de réseau d'évincer les opérateurs privés de stockage et recharge."),
    A(15, L2, "Titre I — Droits des clients et concurrence", "Compteurs communicants et libre accès aux données", "ORDRE_PUBLIC_UE",
      "Les clients finals disposant d'un compteur communicant accèdent gratuitement, en format ouvert et interopérable, à leurs données de consommation et peuvent autoriser tout tiers de leur choix à y accéder dans le respect du règlement (UE) 2016/679, conformément aux articles 19 à 23 de la directive (UE) 2019/944.",
      ue=["32019L0944 (art. 19 à 23)"],
      old="Art. L341-4 et R341-4 à R341-8",
      surt="Accès ouvert aux données sans surcouche réglementaire."),
    A(16, L2, "Titre I — Droits des clients et concurrence", "Protection ciblée des clients vulnérables", "ORDRE_PUBLIC_UE",
      "Conformément aux articles 28 et 28 bis de la directive (UE) 2019/944 issus de la directive (UE) 2024/1711, la protection des ménages en situation de précarité énergétique est assurée par une aide financière directe et ciblée (chèque énergie) ainsi que par des garanties encadrées contre les coupures brutales, sans recourir à des tarifs réglementés généralisés. Du 1er novembre au 31 mars de l'année suivante, le fournisseur ne peut interrompre, pour non-paiement des factures, la fourniture d'électricité, de gaz ou de chaleur d'une résidence principale ; il peut seulement réduire la puissance électrique, sauf pour les bénéficiaires de l'aide financière mentionnée au présent article.",
      ue=["32019L0944 (art. 28)", "32024L1711 (art. 28 bis)"],
      old="Art. L124-1 à L124-5 et tarifs sociaux multiples",
      surt="Aide directe ciblée plutôt que distorsion des prix pour 100 % des consommateurs."),
    A(17, L2, "Titre I — Droits des clients et concurrence", "Médiation indépendante de l'énergie", "ORDRE_PUBLIC_UE",
      (
          "Les clients résidentiels ont accès à un mécanisme extrajudiciaire indépendant, rapide et gratuit de règlement des litiges avec les fournisseurs et gestionnaires de réseaux, conformément à l'article 26 de la directive (UE) 2019/944 et à l'article 25 de la directive (UE) 2024/1788. "
          "Cette mission est exercée par le médiateur national de l'énergie, régi par les articles L. "
          "122-1 à L. "
          "122-5 du code de l'énergie antérieur, maintenus en vigueur à cette fin."
      ),
      ue=["32019L0944 (art. 26)", "32024L1788 (art. 25)"],
      old="Art. L122-1 à L122-5",
      surt="Maintien du seul socle européen de médiation résidentielle."),
    A(18, L2, "Titre II — Gaz, hydrogène et production concurrentielle", "Marchés ouverts du gaz, du biométhane et de l'hydrogène", "ORDRE_PUBLIC_UE",
      "L'accès des tiers aux réseaux de gaz naturel, de biométhane et d'hydrogène ainsi que la certification des gaz renouvelables et des gaz bas-carbone — incluant l'hydrogène produit à partir d'électricité nucléaire — sont régis par la directive (UE) 2024/1788, sans restriction nationale supplémentaire.",
      ue=["32024L1788 (Directive (UE) 2024/1788, art. 9, 31 et 35)"],
      old="Livre IV et Livre VIII du code de l'énergie (~500 articles gaz et hydrogène)",
      surt="Reconnaissance pleine de l'hydrogène bas-carbone nucléaire et suppression des surcouches nationales."),
    A(19, L2, "Titre II — Gaz, hydrogène et production concurrentielle", "Communautés énergétiques libres", "ORDRE_PUBLIC_UE",
      "Les citoyens, petites entreprises et collectivités peuvent librement constituer une communauté énergétique citoyenne ou renouvelable sous toute forme juridique de droit privé de leur choix, dans les conditions de l'article 16 de la directive (UE) 2019/944 et de l'article 22 de la directive (UE) 2018/2001.",
      ue=["32019L0944 (art. 16)", "32018L2001 (art. 22)"],
      old="Art. L291-1 à L293-4",
      surt="Liberté totale de forme juridique sans agrément préalable."),
    A(20, L2, "Titre II — Gaz, hydrogène et production concurrentielle", "Libre exercice de la fourniture d'énergie et fournisseur de dernier recours", "ORDRE_PUBLIC_UE",
      "L'activité de fourniture d'électricité ou de gaz s'exerce après déclaration auprès de l'autorité de régulation. Le fournisseur y justifie de ses capacités financières et de stratégies de couverture appropriées au sens de l'article 18 bis de la directive (UE) 2019/944 modifiée. En cas de défaillance d'un fournisseur, la continuité de fourniture des clients est assurée par un fournisseur de dernier recours désigné par appel d'offres de l'autorité de régulation, conformément à l'article 27 bis de la directive (UE) 2019/944.",
      old="Art. L333-1, R333-1 à R333-10 (autorisation ministérielle préalable)",
      surt="Remplacement de l'autorisation ministérielle par un enregistrement déclaratif objectif."),
    A(21, L2, "Titre II — Gaz, hydrogène et production concurrentielle", "Fin des subventions et obligations d'achat hors concurrence", "ORDRE_PUBLIC_MINIMAL",
      "Les mécanismes de tarifs d'achat garantis en guichet ouvert financés par prélèvement sur les factures d'énergie sont clos pour tout nouveau projet. Toute aide publique éventuelle à la production ou à la flexibilité prend exclusivement la forme d'appels d'offres ouverts, neutres technologiquement et conformes aux règles européennes sur les aides d'État, financés par le budget général.",
      ue=["Art. 107 et 108 TFUE (aides d'État)", "32018L2001 art. 4 (régimes d'aide fondés sur le marché)"],
      old="Art. L314-1 à L314-30 (obligations d'achat et compléments de rémunération empilés)",
      surt="Fin des subventions automatiques hors marché renchérissant les factures et les impôts."),
    A(22, L2, "Titre II — Gaz, hydrogène et production concurrentielle", "Concessions hydroélectriques transparentes", "ORDRE_PUBLIC_UE",
      "L'exploitation des ouvrages hydroélectriques concédés par l'État fait l'objet soit d'une mise en concurrence transparente conforme à la directive 2014/23/UE, soit d'un modèle d'exploitation publique conforme au droit de l'Union européenne permettant la réalisation immédiate des investissements de suréquipement et de stockage.",
      ue=["Directive 2014/23/UE (concessions)"],
      old="Art. L521-1 à L524-1 (contentieux européen non résolu depuis 2015 gelant les investissements)",
      surt="Déblocage juridique des investissements hydroélectriques."),

    # ============================== LIVRE III ==============================
    A(23, L3, "Titre I — Réseaux et régulateur indépendant", "Accès non discriminatoire des tiers aux réseaux", "ORDRE_PUBLIC_UE",
      "Les gestionnaires de réseaux de transport et de distribution d'électricité, de gaz et d'hydrogène assurent un accès ouvert, transparent et non discriminatoire à tous les utilisateurs sur la base de tarifs publiés, conformément à l'article 6 de la directive (UE) 2019/944 et à l'article 31 de la directive (UE) 2024/1788.",
      ue=["32019L0944 (art. 6)", "32024L1788 (art. 31)"],
      old="Art. L111-91 à L111-97",
      surt="Formulation unifiée des droits d'accès aux réseaux."),
    A(24, L3, "Titre I — Réseaux et régulateur indépendant", "Séparation des gestionnaires de réseaux (TSO et DSO)", "ORDRE_PUBLIC_UE",
      "Les gestionnaires de réseaux de transport et de distribution sont indépendants, sur le plan juridique, fonctionnel et comptable, des activités de production et de fourniture d'énergie, conformément aux articles 35 et 43 de la directive (UE) 2019/944 et aux chapitres VI et VII de la directive (UE) 2024/1788. Le gestionnaire du réseau de transport d'électricité peut être certifié selon le modèle de gestionnaire de transport indépendant prévu au chapitre VI de la directive (UE) 2019/944. La certification est délivrée par l'autorité de régulation. Les distributeurs desservant moins de 100 000 clients bénéficient de l'exemption prévue à l'article 35, paragraphe 4, de la directive (UE) 2019/944.",
      ue=["32019L0944 (art. 35 et 43)", "32024L1788 (chap. VI et VII)"],
      old="Art. L111-7 à L111-83 (~120 articles)",
      surt="Condensation au strict plancher UE d'indépendance des réseaux."),
    A(25, L3, "Titre I — Réseaux et régulateur indépendant", "Raccordement accéléré et délais garantis", "ORDRE_PUBLIC_MINIMAL",
      "Les gestionnaires de réseaux publient en ligne et en temps réel la capacité d'accueil disponible par poste et délivrent toute proposition technique et financière de raccordement dans un délai maximal de trente jours pour la basse tension et de quatre-vingt-dix jours pour la haute tension. Tout retard injustifié ouvre droit à une pénalité forfaitaire automatique au profit du demandeur. La pénalité, due par le gestionnaire de réseau concerné et non répercutable dans les tarifs, est fixée selon un barème publié par l'autorité de régulation.",
      ue=["32024L1711 (transparence des capacités d'accueil et raccordements flexibles)"],
      old="Art. L342-1 à L342-13 (délais opaques et goulots d'étranglement)",
      surt="Transparence temps réel et délais opposables de raccordement."),
    A(26, L3, "Titre I — Réseaux et régulateur indépendant", "Tarifs d'utilisation des réseaux fondés sur les coûts efficaces", "ORDRE_PUBLIC_UE",
      "Les tarifs d'utilisation des réseaux publics sont fixés par l'autorité de régulation selon des méthodologies transparentes et non discriminatoires. Ils reflètent les coûts supportés dans la mesure où ils correspondent à ceux d'un opérateur efficace, y compris une rémunération appropriée des investissements, conformément à l'article 18 du règlement (UE) 2019/943. Ils ne peuvent inclure aucun prélèvement fiscal étranger à l'exploitation du réseau.",
      ue=["32019L0944 (art. 59)", "Règlement (UE) 2019/943 art. 18"],
      old="Art. L341-2 à L341-4",
      surt="Purge des charges extra-réseau dans le TURPE."),
    A(27, L3, "Titre I — Réseaux et régulateur indépendant", "Autorité nationale de régulation indépendante (CRE)", "ORDRE_PUBLIC_UE",
      (
          "Une autorité nationale de régulation unique, juridiquement distincte et fonctionnellement indépendante de toute entité publique ou privée, exerce les missions de régulation des marchés de l'électricité, du gaz et de l'hydrogène, fixe les tarifs de réseau et coopère avec l'Agence de coopération des régulateurs de l'énergie (ACER), conformément aux articles 57 à 60 de la directive (UE) 2019/944 et aux articles 76 à 79 de la directive (UE) 2024/1788. "
          "Le collège comprend cinq membres nommés pour un mandat de six ans non renouvelable : "
          "le président, nommé par décret du Président de la République selon la procédure de l'article 13, cinquième alinéa, de la Constitution, deux membres nommés par décret, un membre nommé par le président de l'Assemblée nationale et un membre nommé par le président du Sénat. "
          "Ils ne peuvent être révoqués qu'en cas de manquement grave constaté par le collège. "
          "L'autorité dispose de dotations budgétaires annuelles distinctes, qu'elle exécute de manière autonome."
      ),
      ue=["32019L0944 (art. 57 à 60)", "32024L1788 (art. 76 à 79)"],
      old="Art. L131-1 à L135-16 (~100 articles)",
      surt="Maintien de la CRE indépendante dans son strict périmètre UE."),
    A(28, L3, "Titre I — Réseaux et régulateur indépendant", "Liberté des lignes directes et réseaux fermés industriels", "ORDRE_PUBLIC_UE",
      "Conformément aux articles 7 et 38 de la directive (UE) 2019/944, tout producteur et tout client industriel, site portuaire, zone d'activité ou centre de données peut librement construire et exploiter une ligne directe ou un réseau fermé de distribution pour s'approvisionner directement sans monopole du réseau public.",
      ue=["32019L0944 (art. 7 et 38)"],
      old="Art. L343-1 à L344-13 (verrouillage restrictif des lignes directes)",
      surt="Activation pleine de la liberté des lignes directes pour l'industrie et les datacenters."),
    A(29, L3, "Titre I — Réseaux et régulateur indépendant", "Déploiement accéléré des ouvrages de réseau", "ORDRE_PUBLIC_MINIMAL",
      (
          "Les travaux de renforcement et de création d'ouvrages de transport d'électricité nécessaires à la sécurité d'approvisionnement et au raccordement des moyens de production décarbonés bénéficient d'une procédure unique d'autorisation qui intègre la déclaration d'utilité publique, l'autorisation environnementale et, le cas échéant, la dérogation prévue à l'article 37 du Code de l'environnement minimal. "
          "Cette procédure est instruite dans un délai maximal de douze mois, évaluation environnementale incluse."
      ),
      old="Procédures cumulatives longues sur les lignes THT",
      surt="Accélération du raccordement industriel et nucléaire."),
    A(30, L3, "Titre I — Réseaux et régulateur indépendant", "Continuité et qualité de l'alimentation", "ORDRE_PUBLIC_MINIMAL",
      "Les gestionnaires de réseaux garantissent la continuité et la qualité de l'alimentation électrique et gazière selon des indicateurs publics. Toute coupure prolongée imputable à une défaillance du gestionnaire ouvre droit à une indemnisation forfaitaire automatique sur la facture.",
      old="Cahiers des charges hétérogènes",
      surt="Responsabilisation directe des gestionnaires de réseaux."),
    A(31, L3, "Titre I — Réseaux et régulateur indépendant", "Liberté de raccordement aux réseaux de chaleur et de froid", "SUPPLETIF",
      "Le raccordement d'un bâtiment neuf ou existant à un réseau public de chaleur ou de froid est strictement volontaire. La procédure de classement obligatoire contraignant les propriétaires à se raccorder à un réseau de chaleur est abrogée.",
      old="Art. L712-1 à L712-5 (classement automatique des réseaux de chaleur imposant le raccordement)",
      surt="Fin du monopole forcé des réseaux de chaleur urbains."),
    A(32, L3, "Titre I — Réseaux et régulateur indépendant", "Zones non interconnectées (outre-mer et îles)", "ORDRE_PUBLIC_UE",
      "Dans les territoires insulaires et d'outre-mer non interconnectés au réseau continental, les dérogations permises par l'article 66 de la directive (UE) 2019/944 s'appliquent. La solidarité nationale visant à limiter le surcoût de production y est financée de manière transparente par le budget de l'État.",
      ue=["32019L0944 (art. 66 : dérogations petits systèmes isolés)"],
      old="Art. L121-7 (compensation opaque via CSPE/TURPE)",
      surt="Transparence budgétaire de la solidarité outre-mer."),

    # ============================== LIVRE IV ==============================
    A(33, L4, "Titre I — Renouvelables au strict plancher UE", "Permis accélérés pour les énergies renouvelables (plancher RED III)", "ORDRE_PUBLIC_UE",
      "Conformément aux articles 16 bis à 16 quinquies de la directive (UE) 2018/2001 modifiée par la directive (UE) 2023/2413, les procédures d'autorisation sont instruites par un point de contact unique dans un délai maximal d'un mois pour les équipements solaires d'une capacité inférieure ou égale à 100 kW (avec silence vaut accord), de trois mois pour les équipements solaires sur structures artificielles, de douze mois dans les zones d'accélération et de vingt-quatre mois hors de ces zones. Le silence vaut accord ne s'applique pas dans les espaces protégés au titre du code du patrimoine, ni aux projets soumis à évaluation environnementale.",
      ue=["32023L2413 (Directive (UE) 2023/2413 RED III, art. 16 bis à 16 quinquies)"],
      old="Art. L141-5-3 et procédures fragmentées",
      surt="Application directe des plafonds de délais RED III."),
    A(34, L4, "Titre I — Renouvelables au strict plancher UE", "Garanties d'origine négociables", "ORDRE_PUBLIC_UE",
      "Un registre numérique unique, ouvert et négociable délivre, transfère et annule les garanties d'origine de l'énergie produite à partir de sources renouvelables ou nucléaires, conformément à l'article 19 de la directive (UE) 2018/2001.",
      ue=["32018L2001 (Directive (UE) 2018/2001, art. 19)"],
      old="Art. L314-14 à L314-17",
      surt="Ouverture aux garanties d'origine nucléaires et simplification du registre."),
    A(35, L4, "Titre I — Renouvelables au strict plancher UE", "Durabilité des biocarburants et biogaz (plancher RED II/III)", "ORDRE_PUBLIC_UE",
      "Les critères de durabilité et de réduction des émissions de gaz à effet de serre applicables aux biocarburants, bioliquides et combustibles issus de la biomasse sont exclusivement ceux fixés à l'article 29 de la directive (UE) 2018/2001 modifiée par la directive (UE) 2023/2413, sans sur-critères nationaux.",
      ue=["32018L2001 (art. 29)", "32023L2413"],
      old="Art. L281-1 à L283-6",
      surt="Alignement strict sur l'art. 29 UE sans surtransposition."),
    A(36, L4, "Titre I — Renouvelables au strict plancher UE", "Géothermie et chaleur renouvelable simplifiées", "ORDRE_PUBLIC_MINIMAL",
      "Les installations de géothermie de minime importance au sens du code minier et les installations de récupération de chaleur fatale relèvent d'une déclaration numérique préalable unique. Cette déclaration vaut déclaration au titre du code minier et du code de l'environnement, sans préjudice de l'évaluation environnementale requise par la directive 2011/92/UE.",
      old="Art. L112-1 et s. du code minier / code de l'énergie",
      surt="Déblocage de la géothermie de surface et de la chaleur fatale."),
    A(37, L4, "Titre II — Efficacité énergétique au strict plancher EED 2023/1791", "Audits énergétiques et systèmes de management (seuils exacts EED : 10 TJ et 85 TJ)", "ORDRE_PUBLIC_UE",
      "1. Conformément à l'article 11 de la directive (UE) 2023/1791, seules les entreprises dont la consommation annuelle moyenne d'énergie dépasse quatre-vingt-cinq térajoules mettent en œuvre un système de management de l'énergie, et seules celles dont la consommation annuelle moyenne dépasse dix térajoules sans disposer d'un tel système réalisent un audit énergétique tous les quatre ans.\n"
      "2. Toute obligation d'audit énergétique fondée sur le nombre de salariés (seuil de 250 salariés) ou sur le chiffre d'affaires est abrogée.",
      ue=["32023L1791 (Directive (UE) 2023/1791 EED, art. 11 § 1 et § 2)"],
      old="Art. L233-1 à L233-4 (audit obligatoire pour toute entreprise > 250 salariés même peu consommatrice d'énergie !)",
      surt="Exemption immédiate des milliers d'ETI de services (> 250 salariés mais < 10 TJ/an) grâce aux seuils purement énergétiques de l'EED 2023."),
    A(38, L4, "Titre II — Efficacité énergétique au strict plancher EED 2023/1791", "Centres de données : transparence au strict seuil UE de 500 kW", "ORDRE_PUBLIC_UE",
      "Conformément à l'article 12 de la directive (UE) 2023/1791, seuls les exploitants de centres de données disposant d'une puissance électrique installée pour les technologies de l'information d'au moins cinq cents kilowatts publient annuellement dans la base de données européenne les indicateurs de performance énergétique prévus par cette directive, sans taxe ni restriction nationale d'implantation.",
      ue=["32023L1791 (Directive (UE) 2023/1791 EED, art. 12)"],
      old="Surcouches réglementaires locales sur les datacenters",
      surt="Sécurisation de l'accueil des datacenters IA en France au strict plancher UE."),
    A(39, L4, "Titre II — Efficacité énergétique au strict plancher EED 2023/1791", "Sobriété énergétique libre et fin des arrêtés prescriptifs", "ORDRE_PUBLIC_MINIMAL",
      "Les obligations réglementaires prescriptives d'extinction des enseignes ou vitrines, de plafonnement légal des températures de chauffage ou de climatisation dans les locaux privés et de plans de sobriété imposés aux entreprises sont abrogées. L'économie d'énergie repose sur le signal-prix libre (article 3) et l'initiative volontaire.",
      old="Art. R241-26 à R241-30 et décrets sobriété 2022",
      surt="Suppression du micro-management étatique des thermostats et vitrines privées."),
    A(40, L4, "Titre II — Efficacité énergétique au strict plancher EED 2023/1791", "Exemplarité énergétique des bâtiments publics (plancher EED)", "ORDRE_PUBLIC_UE",
      "Conformément aux articles 5 et 6 de la directive (UE) 2023/1791, l'État et les organismes publics assurent la réduction de leur consommation finale d'énergie d'au moins 1,9 % par an et la rénovation annuelle de 3 % de la surface au sol des bâtiments publics chauffés ou refroidis, sans transfert de cette charge sur les personnes privées.",
      ue=["32023L1791 (Directive (UE) 2023/1791 EED, art. 5 et 6)"],
      old="Décret tertiaire étendu aux acteurs privés dès 1 000 m²",
      surt="L'effort contraint porte sur le patrimoine public, conformément au cœur des art. 5 et 6 EED."),
    A(41, L4, "Titre II — Efficacité énergétique au strict plancher EED 2023/1791", "Comptage individuel de chaleur uniquement si rentable", "ORDRE_PUBLIC_UE",
      "Conformément aux articles 13 à 15 de la directive (UE) 2023/1791, l'installation de compteurs individuels de chauffage ou de refroidissement dans les immeubles collectifs n'est requise que lorsqu'elle est techniquement faisable et économiquement rentable par rapport aux économies potentielles à long terme.",
      ue=["32023L1791 (art. 13 à 15)"],
      old="Art. R174-2 et s. (individualisation imposée même non rentable)",
      surt="Condition stricte de rentabilité économique prévue par la directive."),
    A(42, L4, "Titre II — Efficacité énergétique au strict plancher EED 2023/1791", "Captage, transport et stockage géologique de CO2", "ORDRE_PUBLIC_UE",
      "Le stockage géologique du dioxyde de carbone s'exerce dans les conditions de sécurité et de responsabilité de la directive 2009/31/CE, avec accès ouvert et non discriminatoire aux réseaux de transport et sites de stockage.",
      ue=["32009L0031 (Directive 2009/31/CE)"],
      old="Art. L229-32 et s. du code de l'environnement",
      surt="Cadre clair pour la décarbonation industrielle."),

    # ============================== LIVRE V ==============================
    A(43, L5, "Titre I — Fermeture, sanctions et abrogation", "Interprétation stricte et non-exercice des facultés de durcissement UE", "ORDRE_PUBLIC_MINIMAL",
      "Les dispositions du présent code qui transposent un acte de l'Union européenne s'interprètent conformément à cet acte. Toute restriction nationale à la liberté de produire, fournir ou consommer de l'énergie est d'interprétation stricte, et les facultés de durcissement ouvertes aux États membres par les directives européennes mentionnées au présent code sont réputées non exercées.",
      cj=["Art. 4 DDHC", "CJUE Marleasing C-106/89"],
      old="—",
      surt="Clause de fermeture contre toute recréation prétorienne ou réglementaire de surtranspositions."),
    A(44, L5, "Titre I — Fermeture, sanctions et abrogation", "Interdiction des taxes énergétiques extra-législatives", "ORDRE_PUBLIC_CONSTITUTION",
      "Aucune contribution, obligation d'achat, certificat obligatoire ou prélèvement parafiscal ne peut être mis à la charge des fournisseurs ou consommateurs d'énergie en dehors d'une loi de finances.",
      cj=["Art. 34 Constitution (consentement à l'impôt)"],
      old="Contributions parafiscales opaques (CSPE historique, CEE, fonds de péréquation)",
      surt="Fin des taxes cachées sur les factures d'énergie."),
    A(45, L5, "Titre I — Fermeture, sanctions et abrogation", "Droit à l'erreur et mise en demeure préalable", "ORDRE_PUBLIC_MINIMAL",
      "Toute sanction prononcée par l'autorité de régulation ou l'administration est précédée d'une mise en demeure accordant un délai raisonnable de régularisation. Cette règle ne s'applique pas aux manquements suivants : les manquements au règlement (UE) n° 1227/2011, les manquements aux obligations de séparation, les manquements relatifs à la sûreté nucléaire, les manquements compromettant la sécurité d'approvisionnement et les manquements déjà sanctionnés dans les cinq années précédentes.",
      old="Sanctions administratives directes",
      surt="Droit à l'erreur généralisé."),
    A(46, L5, "Titre I — Fermeture, sanctions et abrogation", "Sanctions proportionnées, comité des sanctions et plafonds", "ORDRE_PUBLIC_UE",
      (
          "1. "
          "Tout manquement aux obligations résultant du présent code, des actes de l'Union européenne qu'il met en œuvre ou des décisions de l'autorité de régulation est passible d'une amende. "
          "Les sanctions sont prononcées, sous réserve d'un recours de pleine juridiction devant le Conseil d'État, par un comité des sanctions de l'autorité de régulation, distinct des services d'instruction, après une procédure contradictoire.\n"
          "2. "
          "L'amende ne peut excéder 3 % du chiffre d'affaires hors taxes du dernier exercice clos, ou 5 % en cas de récidive. "
          "Pour les manquements au règlement (UE) n° 1227/2011, les plafonds applicables sont ceux de l'article 18 du règlement (UE) n° 1227/2011.\n"
          "3. "
          "Les infractions pénales relatives à la sûreté nucléaire et aux infrastructures critiques demeurent régies par le code de l'environnement, le code de la défense et le code pénal."
      ),
      ue=["32019L0944 art. 59 § 3 (sanctions effectives, proportionnées et dissuasives)"],
      cj=["Art. 8 DDHC", "CC 2012-280 QPC"],
      old="Délits pénaux administratifs dispersés dans les 8 livres du code de l'énergie",
      surt="Dépénalisation des manquements formels."),
    A(47, L5, "Titre I — Fermeture, sanctions et abrogation", "Règlement rapide des différends d'accès aux réseaux (2 mois)", "ORDRE_PUBLIC_UE",
      (
          "En cas de différend relatif à l'accès ou au raccordement aux réseaux publics, le comité indépendant de règlement des différends de l'autorité de régulation statue dans un délai maximal de deux mois à compter de sa saisine, conformément à l'article 60 de la directive (UE) 2019/944. "
          "Sa décision peut faire l'objet d'un recours devant la cour d'appel de Paris."
      ),
      ue=["32019L0944 (art. 60 § 2 : délai de deux mois)"],
      old="Art. L134-19 à L134-24",
      surt="Délai garanti de 2 mois conforme au droit UE."),
    A(48, L5, "Titre I — Fermeture, sanctions et abrogation", "Transparence open data sur les prix, réseaux et aides", "ORDRE_PUBLIC_MINIMAL",
      "L'autorité de régulation publie en open data les prix moyens de détail, les coûts complets de réseau, les délais réels de raccordement et le montant détaillé de toute subvention publique accordée par filière énergétique.",
      old="Rapports fragmentés",
      surt="Transparence totale sur le coût réel de chaque filière."),
    A(49, L5, "Titre I — Fermeture, sanctions et abrogation", "Maintien transitoire daté et codification par ordonnance", "ORDRE_PUBLIC_UE",
      "Les dispositions de l'ancien code de l'énergie relatives aux définitions, à la police des installations, aux servitudes, aux expropriations, aux concessions de distribution, aux missions des gestionnaires de réseaux de distribution — y compris le déploiement et la gestion des dispositifs de comptage communicants —, aux obligations de service public et aux mesures de transposition du droit de l'Union européenne non reprises dans le présent code demeurent en vigueur jusqu'au 31 décembre 2028. Les délibérations et décisions réglementaires adoptées par la Commission de régulation de l'énergie avant l'entrée en vigueur du présent code demeurent en vigueur jusqu'à leur abrogation ou modification par cette autorité. Le Gouvernement est autorisé, dans les conditions de l'article 38 de la Constitution, à codifier ces dispositions législatives par ordonnance avant le 31 décembre 2028, à droit constant, sous réserve des seules modifications nécessaires pour assurer le respect de la hiérarchie des normes, la cohérence rédactionnelle et l'harmonisation de l'état du droit avec le présent code, sans régression de la protection de l'environnement. Un projet de loi de ratification est déposé devant le Parlement dans un délai de trois mois à compter de la publication de chaque ordonnance.",
      old="—",
      surt="Garantie anti-infraction UE et sécurité juridique transitoire."),
    A(50, L5, "Titre I — Fermeture, sanctions et abrogation", "Abrogation de l'ancien code de l'énergie et entrée en vigueur", "ORDRE_PUBLIC_MINIMAL",
      (
          "1. "
          "À l'entrée en vigueur du présent code, l'ensemble des parties législative et réglementaire de l'ancien code de l'énergie (3 219 articles) est abrogé, sous réserve des articles 17 et 49.\n"
          "2. "
          "Le présent code entre en vigueur douze mois après sa promulgation. "
          "Les contrats d'achat ou de complément de rémunération régulièrement conclus, ainsi que les lauréats désignés d'appels d'offres, demeurent régis par les dispositions antérieures jusqu'à leur terme, sans reconduction. "
          "Les clients aux tarifs réglementés de vente sont basculés de plein droit vers une offre de marché de leur fournisseur, résiliable sans frais. "
          "Ils sont informés au moins six mois avant l'échéance.\n"
          "3. "
          "Les contrats de fourniture d'énergie en cours à la date d'entrée en vigueur du présent code, y compris ceux conclus avec des consommateurs non domestiques, demeurent régis jusqu'à leur terme par les stipulations contractuelles et les dispositions légales en vigueur à la date de leur conclusion, notamment en matière d'information précontractuelle, de modification tarifaire et d'indemnités de résiliation anticipée. "
          "Les litiges et instances nés de faits, d'actes, de délibérations de la Commission de régulation de l'énergie ou de manquements antérieurs à l'entrée en vigueur du présent code sont instruits et jugés selon les dispositions légales et réglementaires applicables à la date des faits. "
          "Les demandes d'autorisation, de déclaration ou de raccordement déposées avant l'entrée en vigueur du présent code sont instruites selon les règles applicables à la date de leur dépôt, sauf si le demandeur opte pour celles du présent code."
      ),
      old="Intégralité du Code de l'énergie actuel (3 219 articles, 467 086 mots, 31 renvois UE abrogés, 108 défauts linter)",
      surt="Abrogation intégrale de 3 219 articles (dont 31 renvois à des textes UE abrogés) au profit d'un code unifié de 51 articles."),
    A(51, L5, "Titre I — Fermeture, sanctions et abrogation", "Obligations de résultat européennes (RED III et EED)", "ORDRE_PUBLIC_UE",
      (
          (
              "1. "
              "L'État prend les mesures nécessaires pour atteindre la contribution nationale à l'objectif contraignant de l'Union en matière d'énergie renouvelable, ainsi que les objectifs sectoriels de la directive (UE) 2018/2001 modifiée (art. "
              "15 bis, 22 bis, 23 et 25) et les objectifs d'efficacité énergétique prévus aux articles 4 et 8 de la directive (UE) 2023/1791.\n"
              "2. "
              "Les fournisseurs de carburants incorporent la part d'énergie renouvelable, fixée par décret, strictement nécessaire au respect de l'article 25 de la directive (UE) 2018/2001 modifiée. "
              "Par dérogation au 1 de l'article 46, le ministre chargé de l'énergie est seul compétent pour sanctionner tout manquement à cette obligation, après procédure contradictoire, dans la limite du plafond prévu à l'article 46.\n"
              "3. "
              "Les mesures alternatives prévues à l'article 10 de la directive (UE) 2023/1791 sont notifiées à la Commission européenne."
          )
      ),
      ue=["32018L2001 (RED III)", "32023L1791 (EED, art. 4, 8 et 10)"],
      old="Objectifs dispersés",
      surt="Conformité stricte aux obligations de résultat RED III et EED."),
]
