# -*- coding: utf-8 -*-
"""Matrice UE (3 exigences CELLAR), 8 souplesses et 3 risques résiduels — Code unique des pensions minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "PEN-01", "act": "32004R0883", "ref": "Règl. (CE) 883/2004, art. 6", "titre": "Totalisation des périodes d'assurance accomplies dans plusieurs États membres", "ancre": "totalisation des périodes", "articles": [5], "mots_code": ["883/2004", "totalisées"]},
    {"id": "PEN-02", "act": "32004R0883", "ref": "Règl. (CE) 883/2004, art. 7", "titre": "Levée des clauses de résidence et exportabilité des pensions dans l'UE", "ancre": "levée des clauses de résidence", "articles": [5, 41], "mots_code": ["exportables", "883/2004"]},
    {"id": "PEN-03", "act": "32004R0883", "ref": "Règl. (CE) 883/2004, art. 3", "titre": "Coordination des régimes légaux de prestations de vieillesse et d'invalidité", "ancre": "prestations de vieillesse", "articles": [5], "mots_code": ["883/2004", "pensions"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-PEN-01", "titre": "Fusion de 3 codes LEGI (1 472 -> 45 art.) & fin de la règle des 6 derniers mois pour les droits futurs", "articles": [1, 2, 11, 44], "impact": "Égalité privé/public sur l'ensemble de la carrière (primes incluses) tout en sanctuarisant 100 % des droits passés."},
    {"id": "FLEX-PEN-02", "titre": "Compte individuel de capitalisation portable (PEPP/IORP II) ouvert à tous les agents publics", "articles": [3, 7], "impact": "Fin du monopole RAFP et portabilité complète entre public et privé."},
    {"id": "FLEX-PEN-03", "titre": "Vérité budgétaire : fin de la cotisation employeur fictive de 74 % de l'État", "articles": [4, 32], "impact": "Transparence actuarielle totale en loi de finances."},
    {"id": "FLEX-PEN-04", "titre": "Cumul emploi-retraite 100 % libre sans plafond & liquidation automatisée en 30 jours", "articles": [6, 8], "impact": "Incitation directe au travail des seniors et zéro rupture de revenu."},
    {"id": "FLEX-PEN-05", "titre": "Spécificité militaire et pensions militaires d'invalidité (PMI) 100 % sanctuarisées & instruites en 30j", "articles": [15, 16, 17, 18, 19], "impact": "Présomption d'imputabilité, soins gratuits à vie, fin des délais de 18 mois pour les blessés."},
    {"id": "FLEX-PEN-06", "titre": "Protection absolue des pupilles de la Nation, victimes de terrorisme & jurisprudence Brugnot", "articles": [20, 21, 26], "impact": "Réparation intégrale et rapide des familles endeuillées et blessés."},
    {"id": "FLEX-PEN-07", "titre": "Vérification biométrique simple des pensions versées à l'étranger & guichet unique", "articles": [12, 31, 33], "impact": "Lutte efficace contre les paiements indus et réduction des frais de gestion des caisses spéciales."},
    {"id": "FLEX-PEN-08", "titre": "Exportabilité & totalisation européennes directes (Règl. 883/2004)", "articles": [5, 41], "impact": "Mobilité européenne sécurisée pour les agents publics et marins."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-PEN-01", "source": "Art. 4 & 16 DDHC — Transition de la règle des 6 derniers mois vers la carrière complète", "articles": [1, 2, 40], "risque": "Une modification rétroactive des droits déjà acquis encourrait la censure constitutionnelle.", "option": "Cristallisation intégrale de 100 % des droits passés (art. 2 & 40) : la réforme ne s'applique qu'aux droits futurs, avec compensation par l'intégration des primes et le compte de capitalisation."},
    {"id": "RISK-PEN-02", "source": "Transition financière — Coût de double transition vers la capitalisation", "articles": [3, 4], "risque": "Pendant la transition, l'État continue de payer les pensions passées tout en alimentant la capitalisation des nouveaux entrants.", "option": "Transition progressive financée de manière transparente en loi de finances (art. 4) et par la baisse des dépenses administratives et la cession d'actifs publics (CG3P minimal)."},
    {"id": "RISK-PEN-03", "source": "Marins professionnels — Pénibilité embarquée", "articles": [11], "risque": "Sensibilité sociale forte sur la suppression du régime spécial ENIM.", "option": "Sanctuarisation des droits acquis et prise en compte objective de la pénibilité embarquée dans le régime universel (art. 11)."},
]
