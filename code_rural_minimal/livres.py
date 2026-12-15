# -*- coding: utf-8 -*-
"""
Code rural et de la pêche maritime (CRPM) minimal (V1.0 — 55 articles, 5 Livres).
Remplace les 9 736 articles (1 230 711 mots) du CRPM en vigueur.
100 % compatible avec le socle UE (2021/2115 PAC, 1107/2009 Phyto/EFSA, 178/2002 Sécurité alimentaire,
2016/429 Santé animale, 1380/2013 Pêche PCP) et 100 % adoptable par simple loi ordinaire
(Art. 2, 4, 8, 14, 16, 17 DDHC ; Art. 34 & 72 Const. ; Charte env. Art. 1–5).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — LIBERTÉ FONCIÈRE, FIN DE LA SAFER ET BAUX RURAUX LIBRES (1-11)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Liberté d'entreprendre agricole et principe de zéro surtransposition",
        "nature": "Constitution + UE",
        "base": "Art. 2, 4 & 17 DDHC ; Art. 39 TFUE",
        "texte": (
            "L'exercice des activités agricoles, d'élevage, forestières, aquacoles et de pêche maritime est libre, "
            "conformément aux articles 2, 4 et 17 de la Déclaration des droits de l'homme et du citoyen. "
            "Aucune norme réglementaire nationale ne peut imposer aux producteurs français des interdictions d'intrants, des seuils environnementaux ou des formalités "
            "plus contraignants que le droit de l'Union européenne en vigueur."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Abrogation du droit de préemption des SAFER",
        "nature": "Constitution + Souplesse",
        "base": "Art. 17 DDHC (droit de propriété) ; Fin du monopole foncier SAFER",
        "texte": (
            "Tout droit de préemption légal des sociétés d'aménagement foncier et d'établissement rural (SAFER) sur les ventes de terres agricoles, bâtiments ruraux ou parts de sociétés agricoles est abrogé. "
            "Les propriétaires fonciers vendent librement leurs biens au prix et à l'acquéreur de leur choix. "
            "Les SAFER peuvent poursuivre une activité privée de conseil ou d'intermédiation foncière en libre concurrence, sans prérogative de puissance publique."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Suppression du contrôle administratif des structures (autorisation d'exploiter)",
        "nature": "Souplesse libérale",
        "base": "Abrogation des schémas directeurs régionaux d'exploitation et de la loi Sempastous",
        "texte": (
            "Le régime d'autorisation préalable d'exploiter (contrôle des structures), les seuils administratifs d'agrandissement, "
            "le contrôle des cessions de parts sociales agricoles (loi Sempastous) et les commissions départementales d'orientation de l'agriculture (CDOA) sont abrogés."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Liberté contractuelle du bail rural",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Retour au droit commun contractuel pour les nouveaux baux",
        "texte": (
            "Les baux portant sur des terres ou bâtiments agricoles conclus après l'entrée en vigueur du présent code sont librement négociés par les parties "
            "quant à leur durée, leur loyer (l'encadrement préfectoral des fermages étant abrogé), leur renouvellement, leur cession et leurs clauses d'amélioration. "
            "À défaut de stipulation, le bail est conclu pour cinq ans et renouvelable par tacite reconduction ; les tribunaux paritaires des baux ruraux sont remplacés par le tribunal judiciaire."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Liberté des sociétés agricoles et ouverture au capital",
        "nature": "Souplesse libérale",
        "base": "Droit commun du Code de commerce minimal ; Fin des plafonds GAEC/EARL",
        "texte": (
            "Les exploitants agricoles choisissent librement toute forme sociale du Code de commerce minimal ou du Code civil "
            "sans plafond d'associés, sans obligation de détention majoritaire par des exploitants ni restriction d'apport de capitaux privés pour financer la modernisation ou la transmission."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Liberté d'installation et de transmission des exploitations",
        "nature": "Souplesse libérale",
        "base": "Fin des parcours administratifs obligatoires d'installation",
        "texte": (
            "L'installation en tant qu'agriculteur est libre sur simple déclaration électronique au Registre national des entreprises, "
            "sans condition obligatoire de diplôme agricole ou de stage préalable."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Liberté de la vente directe, des circuits courts et de l'agritourisme",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Diversification des revenus agricoles",
        "texte": (
            "Tout exploitant agricole peut librement transformer et vendre directement sa production à la ferme, sur les marchés ou en ligne, "
            "et développer des activités d'accueil ou d'agritourisme sur son exploitation dans le seul respect des règles d'hygiène alimentaire européennes."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Protection des terres agricoles par le droit de propriété et les contrats",
        "nature": "Constitution",
        "base": "Art. 17 DDHC ; Art. 72 Const.",
        "texte": (
            "Toute expropriation de terres agricoles pour cause d'utilité publique donne lieu à une indemnisation juste et préalable couvrant la valeur vénale et le préjudice économique d'exploitation. "
            "Les associations syndicales de propriétaires pour le drainage ou l'irrigation s'organisent librement."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Liberté de la sylviculture et de la gestion forestière privée",
        "nature": "Constitution + Souplesse",
        "base": "Art. 17 DDHC ; Simplification du régime forestier privé",
        "texte": (
            "Les propriétaires forestiers privés gèrent et récoltent librement leurs bois dans le respect des règles de sécurité contre les incendies et du règlement européen contre la déforestation, "
            "les plans simples de gestion obligatoires pour les petites propriétés inférieures à cent hectares étant supprimés."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Bâtiments agricoles et agrivoltaïsme",
        "nature": "Souplesse libérale",
        "base": "Cohérence Code Construction & Urbanisme minimal et Code de l'énergie minimal",
        "texte": (
            "La construction de bâtiments d'exploitation, serres, unités de méthanisation agricole et installations agrivoltaïques "
            "bénéficie du permis unique tacite prévu par le Code Construction & Urbanisme minimal et de la liberté de raccordement du Code de l'énergie minimal."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Liberté foncière, fin de la SAFER et baux ruraux libres",
        "titre": "Chemins ruraux et servitudes d'exploitation",
        "nature": "Souplesse libérale",
        "base": "Code civil ; Clarté des accès agricoles",
        "texte": (
            "Les chemins ruraux et servitudes de passage nécessaires à l'exploitation des parcelles enclavées sont régis par le droit commun du Code civil et la libre gestion des communes."
        ),
    },

    # =========================================================================
    # LIVRE II — PAC, INTRANTS EFSA ET FIN DES SURTRANSPOSITIONS (12-23)
    # =========================================================================
    {
        "num": 12,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Application stricte du règlement PAC 2021/2115 sans surcouche",
        "nature": "UE",
        "base": "Art. 1er, 12 & 16 règlement (UE) 2021/2115 (PAC)",
        "texte": (
            "Les aides directes aux agriculteurs, les programmes sectoriels et les aides au développement rural sont mis en œuvre conformément au règlement (UE) 2021/2115 "
            "établissant les plans stratégiques relevant de la politique agricole commune (PAC). "
            "La conditionnalité (bonnes conditions agricoles et environnementales — BCAE) est strictement alignée sur les normes minimales de l'annexe III dudit règlement, "
            "toute exigence française additionnelle sur les haies, prairies permanentes ou jachères étant abrogée."
        ),
    },
    {
        "num": 13,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Versement rapide des aides PAC et droit à l'erreur de bonne foi",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2021/2116 (financement PAC) ; Simplification contrôles",
        "texte": (
            "L'organisme payeur unique verse les avances et soldes des aides de la PAC aux dates les plus précoces autorisées par le droit de l'Union européenne. "
            "Les contrôles sont coordonnés sur une visite annuelle unique ; toute erreur déclarative de bonne foi peut être corrigée sans pénalité financière."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Produits phytopharmaceutiques : alignement intégral sur l'EFSA (Règl. 1107/2009)",
        "nature": "UE + Souplesse",
        "base": "Art. 4 & 40 règlement (CE) n° 1107/2009 ; Fin des interdictions françaises isolées",
        "texte": (
            "La mise sur le marché et l'utilisation des produits phytopharmaceutiques sont régies exclusivement par le règlement (CE) n° 1107/2009 et les évaluations scientifiques de l'Autorité européenne de sécurité des aliments (EFSA). "
            "Toute interdiction nationale isolée d'une substance active régulièrement approuvée au niveau de l'Union européenne est abrogée. "
            "Les produits autorisés dans un autre État membre de la même zone bénéficient de la procédure de reconnaissance mutuelle accélérée prévue à l'article 40 dudit règlement."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Suppression de la séparation vente/conseil et des taxes phyto nationales",
        "nature": "Souplesse libérale",
        "base": "Abrogation séparation vente/conseil (Egalim) & redevance pollutions diffuses",
        "texte": (
            "L'obligation de séparation capitalistique et fonctionnelle entre les activités de vente et de conseil en produits phytopharmaceutiques, "
            "les certificats d'économie de produits phytopharmaceutiques (CEPP), le registre national de traçabilité redondant et la redevance nationale pour pollutions diffuses "
            "sur les produits autorisés par l'Union européenne sont abrogés."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Zones de non-traitement (ZNT) fondées sur la seule science EFSA",
        "nature": "UE + Souplesse",
        "base": "Règlement (CE) n° 1107/2009 ; Fin des chartes préfectorales divergentes",
        "texte": (
            "Les distances de sécurité lors de l'application de produits phytopharmaceutiques correspondent exclusivement aux prescriptions scientifiques fixées dans l'autorisation de mise sur le marché de chaque produit "
            "en fonction du matériel anti-dérive utilisé, les arrêtés locaux divergents et chartes départementales imposées étant abrogés."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Directive Nitrates au strict socle européen",
        "nature": "UE + Souplesse",
        "base": "Dir. 91/676/CEE (Nitrates)",
        "texte": (
            "La protection des eaux contre la pollution par les nitrates d'origine agricole s'applique au strict périmètre de la directive 91/676/CEE (plafond de 170 kg d'azote/ha/an en zone vulnérable avérée), "
            "avec adaptation souple des périodes d'épandage aux conditions météorologiques et agronomiques réelles."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Matières fertilisantes et semences (application directe UE)",
        "nature": "UE",
        "base": "Règlement (UE) 2019/1009 (Fertilisants UE) ; Directives semences UE",
        "texte": (
            "Les fertilisants portant le marquage CE (règlement 2019/1009), les biostimulants et les semences inscrites au catalogue commun européen circulent et sont commercialisés librement, "
            "les agriculteurs pouvant librement utiliser leurs semences de ferme dans le respect du règlement sur les obtentions végétales."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Assurance récolte libre et concurrentielle",
        "nature": "Souplesse libérale",
        "base": "Cohérence Code des assurances minimal",
        "texte": (
            "La couverture des aléas climatiques repose sur des contrats d'assurance récolte librement conçus et tarifés par les assureurs agréés dans l'Union européenne, "
            "pouvant bénéficier des aides à la prime autorisées par le règlement PAC (UE) 2021/2115."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Stockage d'eau agricole et irrigation sécurisée",
        "nature": "Souplesse libérale",
        "base": "Renvoi Art. 26 Code de l'environnement minimal (Art. 4 § 7 DCE)",
        "texte": (
            "Les ouvrages de stockage hivernal d'eau agricole et les réseaux d'irrigation bénéficient de la dérogation d'intérêt général majeur prévue à l'article 26 du Code de l'environnement minimal "
            "dès lors qu'ils respectent le débit biologique minimal des cours d'eau."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Travail saisonnier agricole simplifié",
        "nature": "Souplesse libérale",
        "base": "Cohérence Code du travail minimal (TESE / contrats libres)",
        "texte": (
            "L'embauche de travailleurs saisonniers agricoles s'effectue par déclaration électronique simplifiée dans le cadre du Code du travail minimal, "
            "sans formalité administrative sectorielle additionnelle."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Agriculture biologique (règlement UE direct sans surcouche)",
        "nature": "UE",
        "base": "Règlement (UE) 2018/848 (Production biologique)",
        "texte": (
            "La production et l'étiquetage des produits biologiques sont directement régis par le règlement (UE) 2018/848, "
            "tout organisme certificateur accrédité dans l'Union européenne pouvant certifier les exploitations françaises."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — PAC, intrants EFSA et fin des surtranspositions",
        "titre": "Égalité de concurrence aux frontières (clauses miroirs UE)",
        "nature": "UE",
        "base": "Règlement (CE) n° 396/2005 (LMR pesticides importations)",
        "texte": (
            "Les denrées agricoles et alimentaires importées de pays tiers sont contrôlées aux frontières quant au strict respect des limites maximales applicables aux résidus de pesticides (règlement 396/2005) "
            "et des normes sanitaires européennes."
        ),
    },

    # =========================================================================
    # LIVRE III — SÉCURITÉ ALIMENTAIRE, SANTÉ ANIMALE ET MARCHÉS LIBRES (24-34)
    # =========================================================================
    {
        "num": 24,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Sécurité alimentaire et traçabilité (Paquet Hygiène UE)",
        "nature": "UE",
        "base": "Art. 14 & 18 règlement (CE) n° 178/2002 ; Règlement (CE) n° 852/2004",
        "texte": (
            "Aucune denrée alimentaire dangereuse ne peut être mise sur le marché. "
            "Les exploitants du secteur alimentaire et de l'alimentation animale assurent la traçabilité de leurs produits et le retrait rapide en cas de risque avéré "
            "conformément aux articles 14 et 18 du règlement (CE) n° 178/2002 et aux règlements du Paquet Hygiène, sans exigence administrative nationale supplémentaire."
        ),
    },
    {
        "num": 25,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Contrôles officiels proportionnés et droit à l'erreur",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2017/625 (Contrôles officiels)",
        "texte": (
            "Les contrôles sanitaires officiels sont effectués sur la base d'une analyse objective des risques conformément au règlement (UE) 2017/625. "
            "Hors danger sanitaire immédiat, tout manquement mineur donne lieu à une mise en conformité accompagnée avant toute sanction."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Santé animale et lutte proportionnée contre les épizooties",
        "nature": "UE + Constitution",
        "base": "Art. 1er & 18 règlement (UE) 2016/429 (Loi santé animale) ; Art. 17 DDHC",
        "texte": (
            "La prévention, la surveillance et l'éradication des maladies animales transmissibles répertoriées sont directement régies par le règlement (UE) 2016/429. "
            "La vaccination préventive est privilégiée chaque fois qu'elle est autorisée par l'Union européenne ; "
            "tout abattage sanitaire ordonné par l'administration ouvre droit à une indemnisation intégrale et rapide de la valeur marchande des animaux et des pertes d'exploitation, conformément à l'article 17 de la Déclaration des droits de l'homme et du citoyen."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Identification animale simplifiée",
        "nature": "UE",
        "base": "Art. 108 à 120 règlement (UE) 2016/429",
        "texte": (
            "L'identification et l'enregistrement des animaux d'élevage s'effectuent par voie électronique unique selon les seules exigences du règlement (UE) 2016/429, "
            "les doublons administratifs départementaux étant supprimés."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Médicaments vétérinaires (Règl. 2019/6) et ouverture de la profession",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) 2019/6 ; Dir. 2005/36/CE",
        "texte": (
            "La mise sur le marché, la prescription et la vente à distance de médicaments vétérinaires sont directement régies par le règlement (UE) 2019/6, "
            "les médicaments non soumis à ordonnance pouvant être vendus librement. "
            "Les vétérinaires qualifiés dans tout État membre exercent librement en France (dir. 2005/36/CE), et l'adhésion ordinale ne peut restreindre la liberté d'installation ou de forme sociétaire."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Liberté des contrats agricoles et abrogation des surcouches Egalim",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) n° 1308/2013 (OCM unique) ; Abrogation SRP+10 et encadrement promos",
        "texte": (
            "L'organisation commune des marchés des produits agricoles est directement régie par le règlement (UE) n° 1308/2013. "
            "Les contrats entre producteurs, coopératives, transformateurs et distributeurs sont librement négociés quant aux prix, volumes et durées. "
            "Les dispositions nationales imposant le relèvement du seuil de revente à perte (SRP+10), l'encadrement des promotions, la sanctuarisation obligatoire de la matière première agricole et les indicateurs de coûts imposés (lois Egalim) sont abrogées."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Interprofessions volontaires et abrogation des CVO obligatoires",
        "nature": "Constitution + Souplesse",
        "base": "Art. 4 & 14 DDHC ; Art. 34 Const. ; Fin des cotisations volontaires obligatoires (CVO)",
        "texte": (
            "Les organisations de producteurs et organisations interprofessionnelles agricoles sont des associations privées à adhésion strictement volontaire. "
            "Toute extension par arrêté ministériel d'accords interprofessionnels et de cotisations volontaires obligatoires (CVO) à des producteurs ou opérateurs non membres est abrogée."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Appellations d'origine, IGP et vins (application directe UE)",
        "nature": "UE",
        "base": "Règlement (UE) 2024/1143 (IG agricoles et vins)",
        "texte": (
            "Les appellations d'origine protégées (AOP), indications géographiques protégées (IGP), spécialités traditionnelles garanties et l'étiquetage vitivinicole "
            "sont directement régis par le règlement (UE) 2024/1143, les procédures administratives nationales redondantes étant supprimées."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Liberté des coopératives agricoles",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Liberté d'adhésion et de retrait",
        "texte": (
            "Les statuts des coopératives agricoles garantissent la transparence financière et le droit de retrait libre de tout associé coopérateur à l'échéance de son engagement contractuel, "
            "sans pénalité confiscatoire."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Bien-être animal dans les élevages et abattoirs (strict socle UE)",
        "nature": "UE",
        "base": "Règlements (CE) n° 1/2005 (transport) & n° 1099/2009 (abattage)",
        "texte": (
            "La protection des animaux pendant le transport et au moment de leur mise à mort est exclusivement régie par les règlements européens en vigueur."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Sécurité alimentaire, santé animale et marchés libres",
        "titre": "Suppression des quotas de restauration collective (loi Egalim)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Liberté d'achat public local",
        "texte": (
            "L'obligation nationale imposant aux cantines et services de restauration collective des quotas minimaux de produits biologiques ou labellisés et des menus imposés est abrogée ; "
            "chaque collectivité ou établissement choisit librement ses approvisionnements."
        ),
    },

    # =========================================================================
    # LIVRE IV — POLITIQUE COMMUNE DE LA PÊCHE (PCP) ET AQUACULTURE (35-43)
    # =========================================================================
    {
        "num": 35,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Politique commune de la pêche (application directe Règl. 1380/2013)",
        "nature": "UE",
        "base": "Art. 2 & 16 règlement (UE) n° 1380/2013 (PCP)",
        "texte": (
            "La conservation des ressources biologiques marines, l'exploitation durable au niveau du rendement maximal durable (RMD), "
            "l'obligation de débarquement et l'accès aux eaux de l'Union sont directement régis par le règlement (UE) n° 1380/2013 relatif à la politique commune de la pêche."
        ),
    },
    {
        "num": 36,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Quotas de pêche transparents et transférables",
        "nature": "UE + Souplesse",
        "base": "Art. 17 & 21 règlement (UE) n° 1380/2013",
        "texte": (
            "Les possibilités de pêche (quotas) attribuées à la France sont réparties entre les navires sur la base de critères transparents et objectifs conformément à l'article 17 du règlement (UE) n° 1380/2013. "
            "Les armateurs peuvent librement échanger ou transférer temporairement ou définitivement leurs quotas de pêche sur un registre numérique ouvert afin d'optimiser la rentabilité de leur flotte."
        ),
    },
    {
        "num": 37,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Contrôle des pêches et sécurité sanitaire des produits de la mer",
        "nature": "UE",
        "base": "Règlement (CE) n° 1224/2009 modifié par (UE) 2023/2842",
        "texte": (
            "Les obligations de journal de pêche électronique, de géolocalisation et de traçabilité des produits de la pêche "
            "sont exclusivement celles du règlement européen de contrôle des pêches, sans surtransposition nationale."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Liberté de commercialisation des produits de la pêche",
        "nature": "UE + Souplesse",
        "base": "Règlement (UE) n° 1379/2013 (OCM pêche) ; Fin du passage obligatoire en criée",
        "texte": (
            "Les pêcheurs professionnels peuvent librement commercialiser leurs captures en criée, en vente directe au consommateur ou par contrat de gré à gré avec tout acheteur, "
            "dans le respect des normes de traçabilité et d'hygiène européennes."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Concessions de cultures marines et aquaculture simplifiées",
        "nature": "Souplesse libérale",
        "base": "Sécurité des investissements conchylicoles et aquacoles",
        "texte": (
            "Les concessions d'exploitation de cultures marines (ostréiculture, mytiliculture, aquaculture) sur le domaine public maritime sont accordées pour une durée minimale de trente-cinq ans, "
            "librement cessibles et instruites en soixante jours via le guichet unique numérique."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Fin de l'adhésion et des cotisations obligatoires aux comités des pêches",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const. ; Liberté d'association",
        "texte": (
            "L'affiliation obligatoire et les cotisations professionnelles obligatoires aux comités national, régionaux et départementaux des pêches maritimes et de la conchyliculture "
            "sont abrogées ; ces organismes se transforment en syndicats ou associations professionnelles libres à adhésion volontaire."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Pêche maritime de loisir libre",
        "nature": "Souplesse libérale",
        "base": "Art. 2 DDHC ; Respect des tailles minimales biologiques UE",
        "texte": (
            "La pêche maritime de loisir est libre sans permis payant, dans le respect des tailles minimales de capture et de l'interdiction de vente des prises."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Fonds européen FEAMPA (gestion directe et simplifiée)",
        "nature": "UE",
        "base": "Règlement (UE) 2021/1139 (FEAMPA)",
        "texte": (
            "Les aides européennes à la modernisation de la flotte et à l'aquaculture (FEAMPA) sont attribuées selon les seuls critères du règlement (UE) 2021/1139."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Politique commune de la pêche (PCP) et aquaculture",
        "titre": "Enseignement agricole et maritime ouvert",
        "nature": "Souplesse libérale",
        "base": "Liberté de formation professionnelle",
        "texte": (
            "Tout établissement public ou privé peut librement dispenser des formations agricoles, forestières ou maritimes sans monopole de réseau."
        ),
    },

    # =========================================================================
    # LIVRE V — CHAMBRES VOLONTAIRES, PROTECTION SOCIALE ET TRANSITION (44-55)
    # =========================================================================
    {
        "num": 44,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Fin de la taxe et de l'adhésion obligatoires aux Chambres d'agriculture",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const. ; Fin de la taxe foncière additionnelle CMA/CA",
        "texte": (
            "La taxe additionnelle à la taxe foncière sur les propriétés non bâties affectée aux Chambres d'agriculture est abrogée. "
            "Les Chambres d'agriculture deviennent des organismes privés de conseil agronomique et technique financés librement par les adhésions volontaires et la vente de prestations concurrentielles."
        ),
    },
    {
        "num": 45,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Dissolution de FranceAgriMer et opérateur payeur unique PAC",
        "nature": "Souplesse libérale",
        "base": "Rationalisation des agences agricoles",
        "texte": (
            "L'établissement FranceAgriMer, l'Agence Bio et les offices agricoles sectoriels redondants sont dissous ; "
            "l'organisme payeur unique (ASP) assure exclusivement le paiement rapide des aides européennes PAC et FEAMPA."
        ),
    },
    {
        "num": 46,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Simplification de la protection sociale agricole et fin du monopole complémentaire MSA",
        "nature": "Constitution + Souplesse",
        "base": "Art. 34 Constitution (LFSS) ; Concurrence en prévoyance/santé complémentaire",
        "texte": (
            "Les taux et assiettes des cotisations sociales de base des exploitants et salariés agricoles relèvent exclusivement des lois de financement de la sécurité sociale. "
            "La protection sociale complémentaire (santé, prévoyance, retraite par capitalisation) est entièrement ouverte à la concurrence des assureurs agréés dans l'Union européenne."
        ),
    },
    {
        "num": 47,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Consentement à l'impôt et suppression des taxes affectées agricoles",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Conformément à l'article 14 de la Déclaration des droits de l'homme et du citoyen et à l'article 34 de la Constitution, "
            "aucune taxe affectée, redevance interprofessionnelle obligatoire ou cotisation consulaire ne peut être prélevée sur les agriculteurs ou pêcheurs hors d'une loi de finances."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Droit au recours juridictionnel effectif et médiation",
        "nature": "Constitution",
        "base": "Art. 16 DDHC",
        "texte": (
            "Toute décision administrative individuelle de refus d'aide, d'abattage sanitaire ou de sanction est motivée et susceptible d'un recours juridictionnel effectif devant le juge compétent."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Dépénalisation des manquements purement administratifs agricoles",
        "nature": "Constitution + Souplesse",
        "base": "Art. 8 DDHC (proportionnalité des peines)",
        "texte": (
            "Les délits pénaux sanctionnant des manquements purement déclaratifs ou administratifs en matière agricole ou halieutique sont abrogés. "
            "Seuls demeurent pénalement sanctionnés la fraude alimentaire délibérée, la mise en danger sanitaire grave, la cruauté envers les animaux et la pêche illégale commerciale."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Libre administration des collectivités rurales",
        "nature": "Constitution",
        "base": "Art. 72 Constitution",
        "texte": (
            "Conformément à l'article 72 de la Constitution, les régions et collectivités locales gèrent librement les aides agricoles cofinancées par l'Union européenne dans le respect du droit des aides d'État."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Clause de fermeture anti-surtransposition agricole",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Aucune circulaire, note de service ou arrêté préfectoral ne peut imposer aux agriculteurs ou pêcheurs une norme technique, environnementale ou sanitaire "
            "non expressément prévue par le présent code ou un règlement européen directement applicable."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Non-rétroactivité et respect intégral des baux ruraux en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC (sécurité juridique)",
        "texte": (
            "Les baux ruraux, concessions de cultures marines et contrats pluriannuels conclus avant l'entrée en vigueur du présent code "
            "demeurent intégralement régis par leurs stipulations et le statut antérieur jusqu'à leur terme, sauf accord exprès des parties."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Transition ordonnée des organismes réformés",
        "nature": "Codification",
        "base": "Transition budgétaire et sociale sur 12 mois",
        "texte": (
            "Un décret en Conseil d'État organise dans un délai de douze mois la transformation des Chambres d'agriculture et comités des pêches ainsi que le transfert des missions de FranceAgriMer, "
            "dans le strict respect des droits acquis des personnels."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Abrogation intégrale du Code rural et de la pêche maritime antérieur (9 736 articles)",
        "nature": "Codification",
        "base": "Abrogation des 9 736 articles du CRPM en vigueur",
        "texte": (
            "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 9 736 articles des parties législative et réglementaire "
            "du Code rural et de la pêche maritime en vigueur ainsi que toutes les dispositions réglementaires contraires ou redondantes."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Chambres volontaires, protection sociale et transition",
        "titre": "Entrée en vigueur et caractère de loi ordinaire",
        "nature": "Codification",
        "base": "Art. 34 Constitution (adoption par loi ordinaire sans révision constitutionnelle)",
        "texte": (
            "Le présent code relève intégralement du domaine de la loi ordinaire et entre en vigueur le premier jour du septième mois suivant sa promulgation."
        ),
    },
]
