# -*- coding: utf-8 -*-
"""
Matrice des 12 exigences UE ancrées verbatim dans les 5 directives CELLAR,
10 souplesses libérales activées, et 4 risques résiduels documentés
pour le Code général de la fonction publique (CGFP) minimal (V1.0 — 50 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "TT-01",
        "act": "32003L0088",
        "ref": "Dir. 2003/88/CE, art. 6",
        "titre": "Durée maximale hebdomadaire de travail de 48 heures",
        "ancre": "quarante-huit heures",
        "articles": [21, 24],
        "mots_code": ["quarante-huit heures", "2003/88/CE"],
    },
    {
        "id": "TT-02",
        "act": "32003L0088",
        "ref": "Dir. 2003/88/CE, art. 7",
        "titre": "Congé annuel payé d'au moins 4 semaines",
        "ancre": "quatre semaines",
        "articles": [21, 24],
        "mots_code": ["quatre semaines"],
    },
    {
        "id": "CDD-01",
        "act": "31999L0070",
        "ref": "Dir. 1999/70/CE, clause 5",
        "titre": "Prévention des abus résultant de l'utilisation de CDD successifs",
        "ancre": "contrats ou relations de travail à durée déterminée successifs",
        "articles": [6],
        "mots_code": ["1999/70/CE", "abrogé" if False else "contrats à durée déterminée successifs"],
    },
    {
        "id": "CDD-02",
        "act": "31999L0070",
        "ref": "Dir. 1999/70/CE, préambule & clause 1",
        "titre": "Forme générale de la relation de travail : CDI",
        "ancre": "durée indéterminée",
        "articles": [6],
        "mots_code": ["contrat à durée indéterminée"],
    },
    {
        "id": "TR-01",
        "act": "32019L1152",
        "ref": "Dir. (UE) 2019/1152, art. 4 & 8",
        "titre": "Information écrite transparente et période d'essai plafonnée à 6 mois",
        "ancre": "six mois",
        "articles": [7],
        "mots_code": ["six mois", "2019/1152"],
    },
    {
        "id": "TR-02",
        "act": "32019L1152",
        "ref": "Dir. (UE) 2019/1152, art. 9",
        "titre": "Droit à l'emploi parallèle (liberté d'activité accessoire hors conflit d'intérêts)",
        "ancre": "emploi parallèle",
        "articles": [13],
        "mots_code": ["2019/1152", "activité professionnelle privée accessoire"],
    },
    {
        "id": "EG-01",
        "act": "32000L0078",
        "ref": "Dir. 2000/78/CE, art. 1er & 2",
        "titre": "Égalité de traitement et non-discrimination dans l'emploi public",
        "ancre": "égalité de traitement",
        "articles": [4],
        "mots_code": ["2000/78/CE", "discrimination directe ou indirecte"],
    },
    {
        "id": "EG-02",
        "act": "32000L0078",
        "ref": "Dir. 2000/78/CE, art. 3",
        "titre": "Application au secteur public comme au secteur privé",
        "ancre": "secteur public",
        "articles": [3, 4],
        "mots_code": ["emploi public"],
    },
    {
        "id": "LA-01",
        "act": "32019L1937",
        "ref": "Dir. (UE) 2019/1937, art. 8",
        "titre": "Canal de signalement interne dans les administrations >= 50 agents / communes >= 10 000 hab.",
        "ancre": "10 000 habitants",
        "articles": [14],
        "mots_code": ["10 000 habitants", "signalement interne", "2019/1937"],
    },
    {
        "id": "LA-02",
        "act": "32019L1937",
        "ref": "Dir. (UE) 2019/1937, art. 19",
        "titre": "Interdiction de toutes représailles contre les lanceurs d'alerte",
        "ancre": "représailles",
        "articles": [14],
        "mots_code": ["représailles"],
    },
    {
        "id": "LA-03",
        "act": "32019L1937",
        "ref": "Dir. (UE) 2019/1937, art. 8 § 3",
        "titre": "Seuil de 50 travailleurs pour les entités juridiques",
        "ancre": "50 travailleurs",
        "articles": [14],
        "mots_code": ["cinquante agents"],
    },
    {
        "id": "TR-03",
        "act": "32019L1152",
        "ref": "Dir. (UE) 2019/1152, art. 4",
        "titre": "Éléments essentiels de la relation de travail communiqués par écrit",
        "ancre": "éléments essentiels de la relation de travail",
        "articles": [7],
        "mots_code": ["éléments essentiels de sa relation de travail"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-FP-01",
        "titre": "Statut de fonctionnaire réservé au seul régalien strict ; CDI de droit commun ailleurs",
        "articles": [1, 2, 3, 6],
        "impact": "Réserve la garantie d'emploi à vie à la police/justice/diplomatie/douanes/pénitentiaire et aligne tous les autres recrutements sur le Code du travail minimal (conforme CC 2019-790 DC).",
    },
    {
        "id": "SP-FP-02",
        "titre": "Rémunération au mérite & fin de l'avancement automatique à l'ancienneté et du point d'indice",
        "articles": [22, 25, 29],
        "impact": "Permet de mieux payer les agents performants et de supprimer la GIPA et les primes catégorielles opaques.",
    },
    {
        "id": "SP-FP-03",
        "titre": "Fin des régimes infra-35h (pré-2001), temps de travail 35–40h & carence maladie 3 jours",
        "articles": [21, 23, 24],
        "impact": "Alignement strict public/privé sur les 3 jours de carence maladie et abrogation des jours de congés extralégaux non justifiés.",
    },
    {
        "id": "SP-FP-04",
        "titre": "Licenciement effectif pour insuffisance professionnelle ou suppression d'emploi",
        "articles": [32, 33, 38],
        "impact": "Met fin aux agents payés en surnombre sans affectation et permet le licenciement contradictoire après 2 évaluations insuffisantes.",
    },
    {
        "id": "SP-FP-05",
        "titre": "Fin des décharges syndicales permanentes payées par le contribuable",
        "articles": [16, 36],
        "impact": "Les syndicats se financent par les cotisations de leurs membres ; suppression des CAP/CST redondants.",
    },
    {
        "id": "SP-FP-06",
        "titre": "Libre administration locale (Art. 72 Const.) & dissolution du CNFPT / Centres de gestion obligatoires",
        "articles": [34, 35, 39],
        "impact": "Supprime la taxe obligatoire CNFPT sur la masse salariale locale et autorise l'externalisation libre des services support.",
    },
    {
        "id": "SP-FP-07",
        "titre": "Liberté de cumul d'emplois accessoires (Art. 9 dir. 2019/1152)",
        "articles": [13],
        "impact": "Supprime l'autorisation hiérarchique préalable pour exercer une activité privée compatible hors conflit d'intérêts.",
    },
    {
        "id": "SP-FP-08",
        "titre": "Fin du monopole des écoles de la haute fonction publique (INSP / grands corps)",
        "articles": [8, 9],
        "impact": "Ouvre les directions d'administration aux managers du secteur privé sur contrats à objectifs mesurables.",
    },
    {
        "id": "SP-FP-09",
        "titre": "Open data de la masse salariale, de l'absentéisme et des 100 plus hautes rémunérations",
        "articles": [40, 44],
        "impact": "Transparence budgétaire absolue pour le contribuable (Art. 15 DDHC).",
    },
    {
        "id": "SP-FP-10",
        "titre": "Compression historique du CGFP (4 239 → 50 articles)",
        "articles": [49],
        "impact": "Réduction de -98,82 % du volume normatif (-296 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-FP-01",
        "source": "Art. 6 DDHC & recrutement contractuel généralisé (Art. 1 & 2)",
        "articles": [1, 2],
        "risque": (
            "Le Conseil constitutionnel vérifie que le recours au contrat ne conduit pas au favoritisme ou au clientélisme politique."
        ),
        "option": (
            "100 % validé par la décision CC 2019-790 DC dès lors que l'art. 2 impose une procédure publique, objective et transparente fondée sur les compétences (et que l'art. 41 interdit les emplois familiaux)."
        ),
    },
    {
        "id": "R-FP-02",
        "source": "Licenciement des fonctionnaires titulaires pour insuffisance (Art. 32 & 47)",
        "articles": [32, 47],
        "risque": (
            "Contestations contentieuses et syndicales sur l'application aux fonctionnaires déjà titularisés."
        ),
        "option": (
            "Le licenciement pour insuffisance professionnelle existe déjà en droit français (ex-art. L. 553-2 CGFP) ; l'art. 32 le rend simplement opérationnel avec garanties contradictoires (2 évaluations + indemnité + chômage)."
        ),
    },
    {
        "id": "R-FP-03",
        "source": "Fin des décharges syndicales permanentes (Art. 16)",
        "articles": [16],
        "risque": (
            "Opposition forte des syndicats de la fonction publique alléguant une atteinte à la liberté syndicale (Préambule 1946)."
        ),
        "option": (
            "La liberté syndicale est pleinement garantie par l'alignement sur le crédit d'heures du Code du travail minimal (droit commun applicable aux 20 millions de salariés du privé)."
        ),
    },
    {
        "id": "R-FP-04",
        "source": "Recentrage du CNFPT & Centres de gestion (Art. 35 & 48)",
        "articles": [35, 48],
        "risque": (
            "Transition des agents du CNFPT et des 100 centres de gestion départementaux."
        ),
        "option": (
            "Transition encadrée sur 12 mois (Art. 48) ; les collectivités restent libres d'acheter volontairement leurs prestations de formation ou de paie."
        ),
    },
]
