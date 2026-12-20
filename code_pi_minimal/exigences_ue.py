# -*- coding: utf-8 -*-
"""
Matrice des 16 exigences UE ancrées verbatim dans les 6 directives CELLAR,
10 souplesses libérales activées, et 4 risques résiduels documentés
pour le Code de la propriété intellectuelle (CPI) minimal (V1.0 — 55 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "DA-01",
        "act": "32001L0029",
        "ref": "Dir. 2001/29/CE, art. 2, 3 & 4",
        "titre": "Droits exclusifs de reproduction, communication au public et distribution (épuisement UE)",
        "ancre": "reproduction directe ou indirecte, provisoire ou permanente",
        "articles": [3, 11],
        "mots_code": ["reproduction directe ou indirecte", "communication au public", "épuisé"],
    },
    {
        "id": "DA-02",
        "act": "32001L0029",
        "ref": "Dir. 2001/29/CE, art. 5 § 1 & § 5",
        "titre": "Exceptions (reproduction provisoire, parodie, citation) et triple test",
        "ancre": "ne portent pas atteinte à l'exploitation normale",
        "articles": [8],
        "mots_code": ["parodie", "exploitation normale", "préjudice injustifié"],
    },
    {
        "id": "DA-03",
        "act": "32001L0029",
        "ref": "Dir. 2001/29/CE, art. 5 § 2 b)",
        "titre": "Copie privée et compensation équitable proportionnée",
        "ancre": "compensation équitable",
        "articles": [10],
        "mots_code": ["compensation équitable", "usage privé"],
    },
    {
        "id": "DSM-01",
        "act": "32019L0790",
        "ref": "Dir. (UE) 2019/790, art. 3 & 4",
        "titre": "Fouille de textes et de données (TDM / IA) recherche et opt-out",
        "ancre": "fouille de textes et de données",
        "articles": [9],
        "mots_code": ["fouille de textes et de données", "lisible par machine"],
    },
    {
        "id": "DSM-02",
        "act": "32019L0790",
        "ref": "Dir. (UE) 2019/790, art. 15",
        "titre": "Droit voisin des éditeurs de presse (2 ans, hors hyperliens et courts extraits)",
        "ancre": "publications de presse",
        "articles": [12],
        "mots_code": ["publications de presse", "hyperliens", "très courts extraits"],
    },
    {
        "id": "DSM-03",
        "act": "32019L0790",
        "ref": "Dir. (UE) 2019/790, art. 17 & 18",
        "titre": "Plateformes (exemption PME < 3 ans / 10 M€, 0 surveillance générale) & rémunération",
        "ancre": "partage de contenus en ligne",
        "articles": [7, 13],
        "mots_code": ["partage de contenus en ligne", "dix millions d'euros", "surveillance"],
    },
    {
        "id": "LOG-01",
        "act": "32009L0024",
        "ref": "Dir. 2009/24/CE, art. 2 § 3",
        "titre": "Logiciels : dévolution automatique des droits patrimoniaux à l'employeur",
        "ancre": "instructions de son employeur",
        "articles": [6],
        "mots_code": ["employeur", "programme d'ordinateur"],
    },
    {
        "id": "LOG-02",
        "act": "32009L0024",
        "ref": "Dir. 2009/24/CE, art. 5 & 6",
        "titre": "Logiciels : copie de sauvegarde et décompilation pour interopérabilité",
        "ancre": "interopérabilité",
        "articles": [6],
        "mots_code": ["copie de sauvegarde", "décompilation", "interopérabilité"],
    },
    {
        "id": "MRQ-01",
        "act": "32015L2436",
        "ref": "Dir. (UE) 2015/2436, art. 3 & 10",
        "titre": "Signes constituant une marque et droits conférés",
        "ancre": "distinguer les produits ou les services",
        "articles": [27, 30],
        "mots_code": ["distinguer", "risque de confusion"],
    },
    {
        "id": "MRQ-02",
        "act": "32015L2436",
        "ref": "Dir. (UE) 2015/2436, art. 14 & 15",
        "titre": "Limitations loyales (pièces détachées) et épuisement EEE",
        "ancre": "usages honnêtes en matière industrielle ou commerciale",
        "articles": [30, 31],
        "mots_code": ["usages honnêtes", "mis dans le commerce"],
    },
    {
        "id": "MRQ-03",
        "act": "32015L2436",
        "ref": "Dir. (UE) 2015/2436, art. 16, 19 & 45",
        "titre": "Déchéance pour non-usage sérieux (5 ans) et procédure administrative",
        "ancre": "usage sérieux",
        "articles": [32],
        "mots_code": ["usage sérieux", "cinq ans", "procédure administrative"],
    },
    {
        "id": "DM-01",
        "act": "32024L2823",
        "ref": "Dir. (UE) 2024/2823, art. 3 à 6 & 10",
        "titre": "Dessins et modèles : nouveauté, caractère individuel, durée 25 ans",
        "ancre": "caractère individuel",
        "articles": [36, 37],
        "mots_code": ["caractère individuel", "vingt-cinq ans"],
    },
    {
        "id": "DM-02",
        "act": "32024L2823",
        "ref": "Dir. (UE) 2024/2823, art. 19",
        "titre": "Clause de réparation : libéralisation des pièces détachées visibles",
        "ancre": "apparence initiale",
        "articles": [38],
        "mots_code": ["apparence initiale", "réparation"],
    },
    {
        "id": "ENF-01",
        "act": "32004L0048",
        "ref": "Dir. 2004/48/CE, art. 3 & 7",
        "titre": "Procédures loyales, proportionnées et conservation des preuves (saisie)",
        "ancre": "conservation des preuves",
        "articles": [43, 44],
        "mots_code": ["proportionnées", "conservation des preuves"],
    },
    {
        "id": "ENF-02",
        "act": "32004L0048",
        "ref": "Dir. 2004/48/CE, art. 8 & 9",
        "titre": "Droit d'information et mesures provisoires/injonctions",
        "ancre": "droit d'information",
        "articles": [44, 45],
        "mots_code": ["informations", "injonction provisoire"],
    },
    {
        "id": "ENF-03",
        "act": "32004L0048",
        "ref": "Dir. 2004/48/CE, art. 13",
        "titre": "Dommages-intérêts réparant le préjudice réel (ou redevance forfaitaire)",
        "ancre": "conséquences économiques négatives",
        "articles": [46],
        "mots_code": ["conséquences économiques négatives", "somme forfaitaire"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-PI-01",
        "titre": "Suppression de la redevance pour copie privée (supports, appareils, cloud) + fin des 25 % parafiscaux",
        "articles": [10, 52],
        "impact": "Baisse immédiate du prix des smartphones, ordinateurs, clés et disques (neufs ou reconditionnés) ; la copie privée est rémunérée par le prix d'acquisition ou de licence, sans taxe sur les supports.",
    },
    {
        "id": "SP-PI-02",
        "titre": "Liberté d'entraînement IA (TDM art. 4 dir. 2019/790) sans taxe IA nationale",
        "articles": [9, 52],
        "impact": "Place la France au niveau le plus compétitif d'Europe pour la recherche et les startups IA, tout en respectant l'opt-out lisible par machine.",
    },
    {
        "id": "SP-PI-03",
        "titre": "Clause de réparation intégrale : libéralisation des pièces détachées automobiles visibles",
        "articles": [38],
        "impact": "Met fin aux rentes de monopole sur les pièces de carrosserie/optiques (directive 2024/2823) : baisse directe du coût des réparations et assurances auto.",
    },
    {
        "id": "SP-PI-04",
        "titre": "Liberté contractuelle des cessions d'auteur et dévolution claire des créations salariées",
        "articles": [5, 7],
        "impact": "Supprime les nullités formelles pièges, autorise le forfait librement négocié et sécurise la propriété intellectuelle des startups et entreprises.",
    },
    {
        "id": "SP-PI-05",
        "titre": "Abrogation de la réponse graduée administrative (ex-Hadopi / ARCOM)",
        "articles": [47],
        "impact": "Supprime une bureaucratie de surveillance des adresses IP coûteuse et rétablit la garantie constitutionnelle du juge judiciaire (CC 2009-580 DC).",
    },
    {
        "id": "SP-PI-06",
        "titre": "Concurrence libre des OGC et fin des extensions forcées d'accords",
        "articles": [15, 16],
        "impact": "Permet aux créateurs de choisir librement leur OGC dans l'UE ou les licences libres, et supprime les commissions administratives paritaires.",
    },
    {
        "id": "SP-PI-07",
        "titre": "Simplification des inventions de salariés et suppression de la CNIS",
        "articles": [19],
        "impact": "Clarifie la titularité employeur des inventions de mission avec rémunération librement convenue.",
    },
    {
        "id": "SP-PI-08",
        "titre": "Liberté de panorama intégrale",
        "articles": [8],
        "impact": "Supprime l'absurdité française interdisant l'usage commercial de photos d'édifices contemporains situés dans l'espace public.",
    },
    {
        "id": "SP-PI-09",
        "titre": "Fin du monopole réglementaire de représentation devant l'INPI & open data gratuit",
        "articles": [50, 51],
        "impact": "Réduit le coût d'accès aux brevets/marques pour les PME et ouvre gratuitement toutes les données de propriété industrielle.",
    },
    {
        "id": "SP-PI-10",
        "titre": "Dépénalisation des manquements formels et non-commerciaux",
        "articles": [48],
        "impact": "Recentré le droit pénal sur la vraie contrefaçon commerciale délibérée (art. 61 ADPIC) et désengorge les parquets.",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-PI-01",
        "source": "Secteur culturel & OGC (Art. 10 — Suppression de la redevance pour copie privée)",
        "articles": [10, 52],
        "risque": (
            "La suppression de la redevance pour copie privée prive les sociétés de gestion collective de leurs perceptions sur les supports et appareils, et la CJUE exige une compensation équitable lorsque le préjudice n'est pas minime."
        ),
        "option": (
            "Le considérant 35 de la directive 2001/29/CE admet l'absence de paiement lorsque le préjudice est minime ou déjà rémunéré par le prix de licence ; si une étude d'usage démontrait un préjudice significatif, le Parlement pourrait voter une compensation budgétaire transparente en loi de finances (CJUE EGEDA, C-470/14, sous réserve d'en exclure la charge des personnes morales)."
        ),
    },
    {
        "id": "R-PI-02",
        "source": "Auteurs salariés & droit moral (Art. 5 & 7)",
        "articles": [5, 7],
        "risque": (
            "La présomption de dévolution à l'employeur pour les créations salariées rompt avec la tradition française personnaliste (hors logiciels) et suscite l'opposition des syndicats d'auteurs."
        ),
        "option": (
            "L'art. 7 prévoit expressément la clause « sauf stipulation contraire » et maintient la rémunération appropriée et proportionnée (art. 18 dir. 2019/790)."
        ),
    },
    {
        "id": "R-PI-03",
        "source": "Industrie automobile & clause de réparation (Art. 38)",
        "articles": [38],
        "risque": (
            "Les constructeurs automobiles perdront leur rente sur les pièces de carrosserie visibles."
        ),
        "option": (
            "Obligation européenne impérative de la directive (UE) 2024/2823 (art. 19), simplement anticipée sans période transitoire de 8 ans au profit immédiat des automobilistes."
        ),
    },
    {
        "id": "R-PI-04",
        "source": "Ayants droit & entraînement IA (Art. 9)",
        "articles": [9],
        "risque": (
            "L'absence de taxe IA et l'application stricte de l'opt-out (art. 4 dir. 2019/790) peuvent être contestées par certains éditeurs souhaitant un régime d'opt-in préalable."
        ),
        "option": (
            "L'art. 9 applique exactement l'équilibre voté par l'UE dans la directive 2019/790 et l'AI Act (respect de l'opt-out lisible par machine)."
        ),
    },
]
