# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR), 8 souplesses et 3 risques résiduels — Code minier minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "MIN-01", "act": "32024R1252", "ref": "Règl. (UE) 2024/1252 (CRMA), art. 1er & 6", "titre": "Matières premières critiques et projets stratégiques d'intérêt public majeur", "ancre": "matières premières critiques", "articles": [2], "mots_code": ["2024/1252", "matières premières critiques"]},
    {"id": "MIN-02", "act": "32024R1252", "ref": "Règl. (UE) 2024/1252 (CRMA), art. 9", "titre": "Point de contact unique pour les procédures d'octroi de permis", "ancre": "seul point de contact", "articles": [2], "mots_code": ["point de contact unique", "2024/1252"]},
    {"id": "MIN-03", "act": "32024R1252", "ref": "Règl. (UE) 2024/1252 (CRMA), art. 11", "titre": "Plafonds de délais : 27 mois extraction / 15 mois transformation-recyclage", "ancre": "27 mois", "articles": [2], "mots_code": ["vingt-sept mois", "quinze mois"]},
    {"id": "MIN-04", "act": "32006L0021", "ref": "Dir. 2006/21/CE, art. 1er & 5", "titre": "Plan de gestion des déchets d'extraction", "ancre": "plan de gestion des déchets", "articles": [24], "mots_code": ["2006/21/CE", "plan de gestion des déchets"]},
    {"id": "MIN-05", "act": "32006L0021", "ref": "Dir. 2006/21/CE, art. 14", "titre": "Garantie financière proportionnée de remise en état", "ancre": "garantie financière", "articles": [24, 27], "mots_code": ["garantie financière", "remise en état"]},
    {"id": "MIN-06", "act": "32006L0021", "ref": "Dir. 2006/21/CE, art. 1er", "titre": "Industrie extractive sans surtransposition nationale", "ancre": "industrie extractive", "articles": [24, 39], "mots_code": ["2006/21/CE", "déchets d'extraction"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-MIN-01", "titre": "Permis unique minier accéléré (6 mois exploration, 18 mois extraction, plafond CRMA 27 mois)", "articles": [2, 3], "impact": "Divise par 3 à 5 les délais d'ouverture de mines de lithium et métaux critiques en France."},
    {"id": "FLEX-MIN-02", "titre": "Géothermie < 200 m sur déclaration simple & hydrogène naturel libéralisé", "articles": [14, 15, 16], "impact": "Déploiement massif de chaleur renouvelable et d'hydrogène blanc décarboné."},
    {"id": "FLEX-MIN-03", "titre": "Partage >= 50 % de la redevance minière directement avec les communes d'accueil", "articles": [8, 37], "impact": "Transforme l'acceptabilité locale des projets miniers et géothermiques."},
    {"id": "FLEX-MIN-04", "titre": "Fin de la responsabilité perpétuelle après arrêt définitif constaté (garantie financière objective)", "articles": [24, 27], "impact": "Rend les projets miniers français à nouveau finançables par les investisseurs privés."},
    {"id": "FLEX-MIN-05", "titre": "Retraitement simplifié (6 mois) des anciens terrils et haldes miniers", "articles": [13], "impact": "Extraction de métaux stratégiques + dépollution financée par le privé."},
    {"id": "FLEX-MIN-06", "titre": "Open data géologique national gratuit & libre cession/garantie bancaire des titres", "articles": [5, 9, 11], "impact": "Stimule l'exploration privée et l'accès au crédit bancaire."},
    {"id": "FLEX-MIN-07", "titre": "Purge contentieuse en 60 jours & consultation électronique 30j (Art. 7 Charte)", "articles": [25, 31], "impact": "Fin des recours dilatoires bloquant les projets stratégiques pendant 5 ans."},
    {"id": "FLEX-MIN-08", "titre": "Stabilité fiscale 10 ans en loi de finances & maintien des concessions en cours", "articles": [22, 36, 38], "impact": "Visibilité longue indispensable aux investissements industriels lourds."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-MIN-01", "source": "Charte de l'environnement (Art. 1–7) — Accélération des permis et fin responsabilité perpétuelle", "articles": [3, 25, 27], "risque": "Sensibilité environnementale et contentieux associatifs sur les projets miniers.", "option": "Respect intégral de l'Art. 7 Charte (consultation électronique + mairie), garantie financière obligatoire Dir. 2006/21/CE et responsabilité maintenue en cas de fraude ou vice caché."},
    {"id": "RISK-MIN-02", "source": "Loi Hulot 2017 (hydrocarbures) — Maintien des concessions existantes", "articles": [22], "risque": "Débat politique sur le maintien des exploitations existantes jusqu'à épuisement rentable.", "option": "Mesure purement législative protégeant le droit de propriété (Art. 17 DDHC) et évitant des indemnités contentieuses d'État."},
    {"id": "RISK-MIN-03", "source": "Convention d'Aarhus — Purge contentieuse en 60 jours", "articles": [31], "risque": "Critique possible d'ONG sur la brièveté du délai de recours de 2 mois.", "option": "Le délai de 2 mois est le délai de droit commun du recours pour excès de pouvoir en France, parfaitement conforme à Aarhus."},
]
