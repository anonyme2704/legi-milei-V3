# -*- coding: utf-8 -*-
"""Matrice UE (2 exigences CELLAR Règl. 2018/1139 EASA), 8 souplesses et 3 risques résiduels — Code de clôture 7 codes (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CLOT-01", "act": "32018R1139", "ref": "Règl. (UE) 2018/1139 (EASA), art. 1er", "titre": "Règles communes dans le domaine de la sécurité de l'aviation civile", "ancre": "sécurité de l'aviation civile", "articles": [22], "mots_code": ["2018/1139", "sécurité de l'aviation civile"]},
    {"id": "CLOT-02", "act": "32018R1139", "ref": "Règl. (UE) 2018/1139 (EASA), art. 9 & 14", "titre": "Exigences essentielles de navigabilité et certification aéronautique", "ancre": "navigabilité", "articles": [22], "mots_code": ["2018/1139", "navigabilité"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CLOT-01", "titre": "Clôture à 100 % des 68 codes de LEGI (fusion des 7 derniers codes : 1 108 → 35 art., -96,8 %)", "articles": [34, 35], "impact": "Met fin aux micro-codes fantômes de 1 à 48 articles et aux doublons obsolètes."},
    {"id": "FLEX-CLOT-02", "titre": "Communes de Nouvelle-Calédonie modernisées dans le strict respect du Titre XIII Constitution", "articles": [1, 2, 3, 6], "impact": "Remplace 808 articles datés de 1977 par la libre administration, la règle d'or et l'open data."},
    {"id": "FLEX-CLOT-03", "titre": "Légion d'honneur & Ordre du Mérite : fin des décorations de complaisance & open data des nominations", "articles": [9, 10, 11, 13], "impact": "Réserve les distinctions aux mérites exceptionnels, interdit de décorer les responsables politiques en exercice."},
    {"id": "FLEX-CLOT-04", "titre": "Architecture libéralisée : fin des restrictions anticoncurrentielles de déontologie corporatiste", "articles": [16, 17, 18], "impact": "Libre publicité loyale, honoraires libres, reconnaissance automatique des diplômes UE (2005/36)."},
    {"id": "FLEX-CLOT-05", "titre": "Aviation civile alignée directement sur le règlement EASA (2018/1139) sans surcouche", "articles": [22, 23], "impact": "Suppression des 12 articles résiduels faisant doublon avec le Code des transports et l'EASA."},
    {"id": "FLEX-CLOT-06", "titre": "Liberté numismatique & fin du monopole bureaucratique sur les médailles privées", "articles": [25, 26], "impact": "Maintien du seul monopole régalien de frappe des monnaies ayant cours légal (euro)."},
    {"id": "FLEX-CLOT-07", "titre": "Domaine public à Mayotte unifié avec le CG3P minimal & sécurisation foncière", "articles": [28, 29], "impact": "Accélère la régularisation des titres fonciers et la lutte contre l'habitat illégal."},
    {"id": "FLEX-CLOT-08", "titre": "Marine marchande unifiée avec le Code des transports et le Code pénal minimaux", "articles": [31], "impact": "Abrogation du dernier micro-code historique à 1 seul article."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CLOT-01", "source": "Titre XIII Constitution (Art. 76 & 77) — Statut organique de la Nouvelle-Calédonie", "articles": [1, 2, 7], "risque": "Les compétences transférées à la Nouvelle-Calédonie relèvent de la loi organique du 19 mars 1999 et ne peuvent être réduites par loi ordinaire.", "option": "Les articles 1 à 8 régissent uniquement le droit communal relevant de la compétence nationale résiduelle et réservent expressément le Titre XIII et les lois du pays."},
    {"id": "RISK-CLOT-02", "source": "Art. 13 Constitution — Pouvoir de nomination et distinctions nationales", "articles": [9, 10], "risque": "La qualité de grand maître de l'ordre de la Légion d'honneur appartient traditionnellement au Président de la République.", "option": "L'article 10 préserve la compétence présidentielle de nomination tout en encadrant légalement la transparence et les incompatibilités."},
    {"id": "RISK-CLOT-03", "source": "Art. 128 TFUE — Privilège d'émission de la monnaie (BCE / zone euro)", "articles": [25], "risque": "La frappe des pièces en euros est encadrée par le droit monétaire de l'Union européenne.", "option": "L'article 25 réserve strictement le monopole de frappe de la monnaie légale conformément aux traités européens."},
]
