# -*- coding: utf-8 -*-
"""
Matrice des 14 exigences UE ancrées verbatim dans les 5 directives CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code des transports minimal (V1.0 — 60 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "FER-01",
        "act": "32012L0034",
        "ref": "Dir. 2012/34/UE, art. 10 & 13",
        "titre": "Espace ferroviaire unique : accès équitable à l'infrastructure et aux installations de service",
        "ancre": "installations de service",
        "articles": [13, 15],
        "mots_code": ["installations de service", "non discriminatoire"],
    },
    {
        "id": "FER-02",
        "act": "32012L0034",
        "ref": "Dir. 2012/34/UE, art. 7",
        "titre": "Indépendance des fonctions essentielles du gestionnaire d'infrastructure",
        "ancre": "fonctions essentielles",
        "articles": [14],
        "mots_code": ["fonctions essentielles", "indépendant"],
    },
    {
        "id": "FER-03",
        "act": "32012L0034",
        "ref": "Dir. 2012/34/UE, art. 17 à 25",
        "titre": "Licence d'entreprise ferroviaire (honorabilité, capacité financière, RC)",
        "ancre": "capacité financière",
        "articles": [17],
        "mots_code": ["licence d'entreprise ferroviaire", "capacité financière"],
    },
    {
        "id": "FER-04",
        "act": "32012L0034",
        "ref": "Dir. 2012/34/UE, art. 31",
        "titre": "Redevances d'infrastructure fixées au coût directement imputable",
        "ancre": "coût directement imputable",
        "articles": [16],
        "mots_code": ["coût directement imputable", "redevances"],
    },
    {
        "id": "FER-05",
        "act": "32012L0034",
        "ref": "Dir. 2012/34/UE, art. 55 & 56",
        "titre": "Organisme de contrôle ferroviaire indépendant (ART) et délai de 6 semaines",
        "ancre": "six semaines",
        "articles": [50, 51],
        "mots_code": ["six semaines", "indépendante"],
    },
    {
        "id": "PAQ4-01",
        "act": "32016L2370",
        "ref": "Dir. (UE) 2016/2370, art. 1er (mod. art. 10 dir. 2012/34)",
        "titre": "Ouverture du marché des services intérieurs de transport ferroviaire de voyageurs",
        "ancre": "services de transport ferroviaire de voyageurs",
        "articles": [13],
        "mots_code": ["transport ferroviaire de voyageurs", "2016/2370"],
    },
    {
        "id": "PAQ4-02",
        "act": "32016L2370",
        "ref": "Dir. (UE) 2016/2370, art. 1er (indépendance gestionnaire)",
        "titre": "Indépendance financière et décisionnelle du gestionnaire d'infrastructure",
        "ancre": "gestionnaire de l'infrastructure",
        "articles": [14],
        "mots_code": ["gestionnaire de l'infrastructure", "subvention croisée"],
    },
    {
        "id": "SEC-01",
        "act": "32016L0798",
        "ref": "Dir. (UE) 2016/798, art. 10",
        "titre": "Certificat de sécurité unique ferroviaire (ERA / autorité nationale)",
        "ancre": "certificat de sécurité unique",
        "articles": [18],
        "mots_code": ["certificat de sécurité unique", "2016/798"],
    },
    {
        "id": "SEC-02",
        "act": "32016L0798",
        "ref": "Dir. (UE) 2016/798, art. 20 & 22",
        "titre": "Enquêtes techniques indépendantes sur les accidents ferroviaires",
        "ancre": "enquêtes",
        "articles": [9],
        "mots_code": ["enquêtes techniques indépendantes", "améliorer la sécurité"],
    },
    {
        "id": "AIR-01",
        "act": "32009L0012",
        "ref": "Dir. 2009/12/CE, art. 3 & 6",
        "titre": "Redevances aéroportuaires : non-discrimination et consultation annuelle",
        "ancre": "redevances aéroportuaires",
        "articles": [39],
        "mots_code": ["redevances aéroportuaires", "discrimination", "consultation"],
    },
    {
        "id": "AIR-02",
        "act": "32009L0012",
        "ref": "Dir. 2009/12/CE, art. 1er & 11",
        "titre": "Seuil 5 millions de passagers et autorité de supervision indépendante",
        "ancre": "cinq millions",
        "articles": [39, 50],
        "mots_code": ["cinq millions", "2009/12/CE"],
    },
    {
        "id": "MAR-01",
        "act": "32009L0016",
        "ref": "Dir. 2009/16/CE, art. 1er & 3",
        "titre": "Contrôle par l'État du port sur les navires faisant escale",
        "ancre": "contrôle par l'État du port",
        "articles": [43],
        "mots_code": ["contrôle par l'État du port", "2009/16/CE"],
    },
    {
        "id": "MAR-02",
        "act": "32009L0016",
        "ref": "Dir. 2009/16/CE, art. 19",
        "titre": "Inspection et immobilisation des navires non conformes",
        "ancre": "immobilisation",
        "articles": [43],
        "mots_code": ["inspection", "immobilisation"],
    },
    {
        "id": "MAR-03",
        "act": "32009L0016",
        "ref": "Dir. 2009/16/CE, art. 20",
        "titre": "Droit de recours effectif contre les décisions d'immobilisation/régulation",
        "ancre": "droit de recours",
        "articles": [51],
        "mots_code": ["recours juridictionnel effectif"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-TR-01",
        "titre": "Libéralisation intégrale des taxis et VTC (fin du numerus clausus ADS & maraude monopolistique)",
        "articles": [25, 26, 27],
        "impact": "Statut unique sur simple enregistrement (permis, assurance, casier B2), liberté tarifaire affichée et dispositif fiscal transitoire pour les licences achetées.",
    },
    {
        "id": "SP-TR-02",
        "titre": "Abrogation des ZFE obligatoires (Crit'Air) et de l'interdiction des vols intérieurs courts",
        "articles": [2, 37],
        "impact": "Met fin aux interdictions punitives de véhicules Crit'Air et rétablit la pleine liberté des liaisons aériennes (règlement 1008/2008).",
    },
    {
        "id": "SP-TR-03",
        "titre": "Service minimum garanti en heures de pointe (50 % trafic + contrôle aérien)",
        "articles": [5, 41],
        "impact": "Concilie droit de grève et continuité du service public (CC 2007-556 DC) par déclaration 48h et réquisitions proportionnées sous contrôle du juge.",
    },
    {
        "id": "SP-TR-04",
        "titre": "Concurrence totale ferroviaire : open access, péages plafonnés et fin des monopoles SNCF/RATP",
        "articles": [4, 13, 14, 16, 19, 21, 23],
        "impact": "Baisse du prix des billets de train, ouverture de la billetterie tierce, concession libre des petites lignes et retour au droit commun du travail.",
    },
    {
        "id": "SP-TR-05",
        "titre": "Liberté totale des autocars longue et courte distance (fin du seuil de 100 km)",
        "articles": [28],
        "impact": "Supprime le droit de veto des régions et de l'ART sur les liaisons par autocar de moins de 100 km.",
    },
    {
        "id": "SP-TR-06",
        "titre": "Ouverture des services portuaires (Règl. 2017/352) et fin des monopoles dockers",
        "articles": [42, 44, 46],
        "impact": "Restaure la compétitivité des ports français (Le Havre, Marseille) face à Anvers et Rotterdam et simplifie le pavillon RIF.",
    },
    {
        "id": "SP-TR-07",
        "titre": "Fin des interdictions week-end du fret routier et des contrats types par décret",
        "articles": [31, 32, 33],
        "impact": "Fluidifie la logistique nationale et supprime la réglementation des commissionnaires de transport.",
    },
    {
        "id": "SP-TR-08",
        "titre": "Suppression des quotas départementaux d'ambulances / VSL",
        "articles": [36],
        "impact": "Met fin à la pénurie artificielle de transports sanitaires tout en maintenant les normes de sécurité.",
    },
    {
        "id": "SP-TR-09",
        "titre": "Ouverture des données multimodales (MaaS) et fin de l'affichage GES obligatoire",
        "articles": [7, 11],
        "impact": "Favorise les applications privées de mobilité multimodale et supprime la paperasse réglementaire.",
    },
    {
        "id": "SP-TR-10",
        "titre": "Déploiement facilité des véhicules autonomes et drones (strict socle UE)",
        "articles": [35, 38],
        "impact": "Application directe des règlements AESA/CEE-ONU sans surcouche française.",
    },
    {
        "id": "SP-TR-11",
        "titre": "Fin des taxes affectées hors loi de finances (billets d'avion, écotaxes)",
        "articles": [53],
        "impact": "Restaure le consentement à l'impôt (Art. 14 DDHC & Art. 34 Const.).",
    },
    {
        "id": "SP-TR-12",
        "titre": "Compression massive du Code des transports (9 273 articles → 60 articles)",
        "articles": [58, 59],
        "impact": "Réduction de -99,35 % du volume normatif (-1 046 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-TR-01",
        "source": "Artisans taxis & licences ADS achetées (Art. 25 & 27)",
        "articles": [25, 27],
        "risque": (
            "L'abrogation du numerus clausus annule la valeur marchande des licences de taxi acquises à titre onéreux (jusqu'à 100 000–200 000 € dans certaines métropoles)."
        ),
        "option": (
            "L'art. 27 prévoit expressément un dispositif transitoire d'amortissement fiscal ou de compensation plafonnée en loi de finances pour sécuriser le droit de propriété (Art. 17 DDHC)."
        ),
    },
    {
        "id": "R-TR-02",
        "source": "Service minimum & droit de grève (Art. 5 & 41 — CC 2007-556 DC)",
        "articles": [5, 41],
        "risque": (
            "Le Conseil constitutionnel contrôle strictement que les réquisitions en cas de grève ne vident pas le droit de grève de sa substance."
        ),
        "option": (
            "L'art. 5 limite les réquisitions aux seuls postes indispensables à la sécurité et au plan de 50 % aux heures de pointe, sous contrôle immédiat du juge des référés."
        ),
    },
    {
        "id": "R-TR-03",
        "source": "Qualité de l'air & contentieux UE (Art. 2 — Abrogation des ZFE)",
        "articles": [2],
        "risque": (
            "La France a déjà été condamnée par la CJUE pour dépassement des seuils NO2/PM10 (dir. 2008/50/CE) dans quelques agglomérations."
        ),
        "option": (
            "La directive UE impose un résultat de qualité de l'air, pas l'outil ZFE : le renouvellement naturel du parc et la fluidification du trafic permettent d'atteindre les seuils sans interdiction confiscatoire."
        ),
    },
    {
        "id": "R-TR-04",
        "source": "Dette ferroviaire & niveau des péages (Art. 16)",
        "articles": [16],
        "risque": (
            "La baisse des péages ferroviaires au coût directement imputable réduit les recettes propres de SNCF Réseau."
        ),
        "option": (
            "Compensée par la hausse du nombre de trains circulants (effet volume observé en Italie et en Espagne) et par la transparence budgétaire de l'entretien du réseau."
        ),
    },
    {
        "id": "R-TR-05",
        "source": "Fin du monopole dockers dans les grands ports (Art. 42)",
        "articles": [42],
        "risque": (
            "Forte conflictualité sociale attendue dans les ports maritimes lors de l'application pleine du règlement (UE) 2017/352."
        ),
        "option": (
            "La liberté d'embauche est 100 % conforme au droit UE ; l'art. 57 garantit le maintien intégral des droits acquis des salariés en poste."
        ),
    },
]
