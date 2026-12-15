# -*- coding: utf-8 -*-
"""
Matrice des 9 exigences UE ancrées verbatim dans les 3 directives CELLAR,
11 souplesses libérales activées, et 4 risques résiduels documentés
pour le Code général des collectivités territoriales (CGCT) minimal (V1.0 — 55 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "BUD-01",
        "act": "32011L0085",
        "ref": "Dir. 2011/85/UE, art. 3 § 1",
        "titre": "Systèmes de comptabilité publique complets, cohérents et soumis à audit",
        "ancre": "comptabilité publique",
        "articles": [36],
        "mots_code": ["comptabilité publique", "2011/85/UE"],
    },
    {
        "id": "BUD-02",
        "act": "32011L0085",
        "ref": "Dir. 2011/85/UE, art. 3 § 2",
        "titre": "Publication trimestrielle des données budgétaires des administrations locales",
        "ancre": "fin du trimestre suivant",
        "articles": [36],
        "mots_code": ["trimestriellement", "données ouvertes"],
    },
    {
        "id": "BUD-03",
        "act": "32011L0085",
        "ref": "Dir. 2011/85/UE, art. 5 & 6",
        "titre": "Règles budgétaires chiffrées et mécanismes de correction des déficits",
        "ancre": "règles budgétaires",
        "articles": [35, 39],
        "mots_code": ["équilibre réel", "déficit"],
    },
    {
        "id": "OD-01",
        "act": "32019L1024",
        "ref": "Dir. (UE) 2019/1024, art. 1er",
        "titre": "Données ouvertes et réutilisation des informations du secteur public",
        "ancre": "réutilisation des informations du secteur public",
        "articles": [6],
        "mots_code": ["réutilisation des informations du secteur public", "2019/1024"],
    },
    {
        "id": "OD-02",
        "act": "32019L1024",
        "ref": "Dir. (UE) 2019/1024, art. 5",
        "titre": "Mise à disposition dans des formats ouverts et lisibles par machine",
        "ancre": "lisible par machine",
        "articles": [6],
        "mots_code": ["lisible par machine", "format ouvert"],
    },
    {
        "id": "OD-03",
        "act": "32019L1024",
        "ref": "Dir. (UE) 2019/1024, art. 6",
        "titre": "Principe de gratuité de la réutilisation des données publiques",
        "ancre": "gratuite",
        "articles": [6],
        "mots_code": ["gratuitement"],
    },
    {
        "id": "VOT-01",
        "act": "31994L0080",
        "ref": "Dir. 94/80/CE, art. 1er & 3",
        "titre": "Droit de vote et d'éligibilité aux élections municipales des citoyens UE",
        "ancre": "droit de vote et d'éligibilité aux élections municipales",
        "articles": [3],
        "mots_code": ["droit de vote et d'éligibilité aux élections municipales", "94/80/CE"],
    },
    {
        "id": "VOT-02",
        "act": "31994L0080",
        "ref": "Dir. 94/80/CE, art. 5 § 3",
        "titre": "Réserve des fonctions de maire et d'adjoint aux nationaux (Art. 88-3 Const.)",
        "ancre": "exécutif municipal",
        "articles": [3],
        "mots_code": ["maire", "88-3"],
    },
    {
        "id": "VOT-03",
        "act": "31994L0080",
        "ref": "Dir. 94/80/CE, art. 5 § 4",
        "titre": "Exclusion de la participation à l'élection des sénateurs (Art. 88-3 Const.)",
        "ancre": "assemblée parlementaire",
        "articles": [3],
        "mots_code": ["sénateurs"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-LOC-01",
        "titre": "Abrogation de l'intercommunalité obligatoire (loi NOTRe) & droit de retrait d'un EPCI",
        "articles": [14, 52],
        "impact": "Rend aux communes la liberté de gérer leurs services (eau, déchets, urbanisme) ou de coopérer à la carte sans fusion forcée.",
    },
    {
        "id": "SP-LOC-02",
        "titre": "Spécialisation stricte des compétences & fin des financements croisés obligatoires",
        "articles": [12, 13, 15],
        "impact": "Met fin au mille-feuille de doublons et facilite les fusions volontaires (communes nouvelles, collectivités uniques type Alsace) sans révision constitutionnelle.",
    },
    {
        "id": "SP-LOC-03",
        "titre": "Référendum local décisionnel déclenché par 5 % des électeurs (Art. 72-1 Const.)",
        "articles": [2],
        "impact": "Donne aux contribuables locaux un veto démocratique direct sur les grands projets coûteux et les hausses d'impôts locaux.",
    },
    {
        "id": "SP-LOC-04",
        "titre": "Règle d'or budgétaire, publication trimestrielle open data & plafonnement dette",
        "articles": [6, 35, 36, 37, 39],
        "impact": "Interdit l'emprunt pour les dépenses courantes, bannit les emprunts toxiques et expose toute dérive budgétaire en temps réel.",
    },
    {
        "id": "SP-LOC-05",
        "titre": "Suppression de tous les schémas locaux obligatoires (SRADDET, SRDEII, SCoT, PCAET)",
        "articles": [16, 17, 23],
        "impact": "Supprime la bureaucratie planificatrice locale et rend inopposable toute norme étatique non financée.",
    },
    {
        "id": "SP-LOC-06",
        "titre": "Sobriété des élus : -30 % de conseillers régionaux/départementaux & max 4 VP en EPCI",
        "articles": [9, 18, 46],
        "impact": "Réduit le coût du mille-feuille politique et autorise Paris/Lyon/Marseille à supprimer les mairies d'arrondissement redondantes.",
    },
    {
        "id": "SP-LOC-07",
        "titre": "Libre choix de gestion & privatisation des services publics locaux non régaliens",
        "articles": [24, 25, 29, 30],
        "impact": "Interdit la concurrence déloyale envers le secteur privé et libère les cessions du patrimoine communal sous 1 M€.",
    },
    {
        "num": 26,
        "id": "SP-LOC-08",
        "titre": "Police municipale renforcée librement par le maire",
        "articles": [26],
        "impact": "Liberté d'armement, vidéoprotection et constatation des infractions de proximité sous contrôle du procureur.",
    },
    {
        "id": "SP-LOC-09",
        "titre": "Transparence totale des subventions > 5 000 € & fin du clientélisme associatif",
        "articles": [6, 31],
        "impact": "Convention d'objectif mesurable et publication open data obligatoires sous 15 jours.",
    },
    {
        "id": "SP-LOC-10",
        "titre": "Dotation globale unique simple & liberté de placement de la trésorerie locale",
        "articles": [34, 38, 42],
        "impact": "Supprime les dizaines de dotations opaques et met fin au dépôt obligatoire non rémunéré au Trésor.",
    },
    {
        "id": "SP-LOC-11",
        "titre": "Compression historique du CGCT (6 547 → 55 articles)",
        "articles": [54],
        "impact": "Réduction de -99,16 % du volume normatif (-847 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-LOC-01",
        "source": "Art. 72 Constitution — Maintien des 3 strates constitutionnelles (Art. 1, 12, 15)",
        "articles": [1, 12, 15],
        "risque": (
            "Certains réformateurs souhaitent la suppression totale par la loi des départements ou des régions, ce qui est inconstitutionnel sans révision de l'article 72."
        ),
        "option": (
            "Ce code choisit la voie 100 % loi ordinaire : respect de l'art. 72 + spécialisation stricte anti-doublon (Art. 12) + fusion volontaire département/région facilitée (Art. 15) + fin de l'EPCI obligatoire (Art. 14)."
        ),
    },
    {
        "id": "R-LOC-02",
        "source": "Retrait communal d'un EPCI & continuité des emprunts/services (Art. 14 & 52)",
        "articles": [14, 52],
        "risque": (
            "Le retrait d'une commune riche d'une communauté de communes ou d'une métropole peut déséquilibrer la péréquation intercommunale."
        ),
        "option": (
            "L'art. 52 prévoit un préavis de 12 mois et un partage équitable des emprunts/actifs arbitré par la chambre régionale des comptes, complété par la dotation nationale de péréquation (Art. 38)."
        ),
    },
    {
        "id": "R-LOC-03",
        "source": "Seuil de 5 % pour le référendum local décisionnel (Art. 2)",
        "articles": [2],
        "risque": (
            "La loi organique n° 2003-705 encadre actuellement le référendum local (initiative réservée à l'assemblée) ; le droit de pétition décisionnel à 5 % nécessitera une coordination avec cette loi organique."
        ),
        "option": (
            "Signalé explicitement à l'article 53 : le vote en parallèle d'un article unique de loi organique (majorité simple à l'AN/Sénat, 0 révision constitutionnelle) rend le référendum d'initiative citoyenne locale 100 % effectif."
        ),
    },
    {
        "id": "R-LOC-04",
        "source": "Fin du dépôt obligatoire de trésorerie au Trésor (Art. 42)",
        "articles": [42],
        "risque": (
            "Réduit la trésorerie gratuite de l'Agence France Trésor (environ 60 Md€ d'encours des collectivités)."
        ),
        "option": (
            "Rémunère légitimement l'épargne des contribuables locaux et met fin à un financement caché de l'État central ; une transition sur 3 ans peut être prévue en loi de finances."
        ),
    },
]
