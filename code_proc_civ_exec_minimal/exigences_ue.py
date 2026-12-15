# -*- coding: utf-8 -*-
"""Matrice UE (2 exigences CELLAR Règl. 655/2014), 8 souplesses et 3 risques résiduels — CPCE Exécution minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "EXEC-01", "act": "32014R0655", "ref": "Règl. (UE) n° 655/2014, art. 1er & 4", "titre": "Ordonnance européenne de saisie conservatoire des comptes bancaires (OESC)", "ancre": "saisie conservatoire des comptes bancaires", "articles": [24], "mots_code": ["655/2014", "saisie conservatoire des comptes bancaires"]},
    {"id": "EXEC-02", "act": "32014R0655", "ref": "Règl. (UE) n° 655/2014, art. 14", "titre": "Droit du créancier à l'obtention d'informations sur les comptes bancaires UE", "ancre": "créancier", "articles": [10, 24], "mots_code": ["655/2014", "créancier"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-EXEC-01", "titre": "Exécution effective des décisions de justice & concours forcé sous 15 jours (indemnisation auto de l'État)", "articles": [4, 5, 31], "impact": "Met fin aux jugements inexécutés : tout refus de concours préfectoral indemnise automatiquement le créancier ou propriétaire."},
    {"id": "FLEX-EXEC-02", "titre": "Expulsion des squatteurs en 48h (hors trêve hivernale) & impayés locatifs encadrés sans abus", "articles": [29, 30, 31], "impact": "Protège efficacement le droit de propriété (Art. 17 DDHC) tout en préservant un secours hivernal ciblé aux seuls locataires de bonne foi."},
    {"id": "FLEX-EXEC-03", "titre": "Saisie-attribution bancaire 100 % numérique en temps réel (FICOBA) & saisie crypto-actifs", "articles": [10, 15, 20], "impact": "Empêche l'organisation d'insolvabilité en 24 heures."},
    {"id": "FLEX-EXEC-04", "titre": "Saisie des rémunérations transférée aux commissaires de justice (fin de l'engorgement judiciaire)", "articles": [17], "impact": "Libère des milliers d'heures de magistrats tout en préservant le solde bancaire insaisissable."},
    {"id": "FLEX-EXEC-05", "titre": "Saisie immobilière simplifiée et enchères numériques ouvertes", "articles": [21, 22], "impact": "Meilleurs prix de vente au bénéfice à la fois du créancier et du débiteur."},
    {"id": "FLEX-EXEC-06", "titre": "Fin des monopoles tarifaires excessifs & concurrence entre commissaires de justice", "articles": [6, 7], "impact": "Transparence et baisse des frais de recouvrement."},
    {"id": "FLEX-EXEC-07", "titre": "Juge de l'exécution (JEX) statuant sous 30 jours sans effet suspensif dilatoire", "articles": [34, 35], "impact": "Empêche les contestations purement dilatoires de paralyser une saisie."},
    {"id": "FLEX-EXEC-08", "titre": "Saisie conservatoire européenne directe des comptes (Règl. UE 655/2014)", "articles": [24], "impact": "Recouvrement transfrontalier instantané dans l'UE."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-EXEC-01", "source": "Art. 16 DDHC & Art. 6 CEDH — Droit à l'exécution effective des décisions de justice", "articles": [1, 4, 5], "risque": "La France est régulièrement condamnée par la CEDH (Hornsby c. Grèce) pour inexécution ou retard excessif d'exécution de décisions définitives.", "option": "L'article 5 rend automatique la responsabilité financière de l'État après 15 jours de refus de concours de la force publique."},
    {"id": "RISK-EXEC-02", "source": "Dignité humaine (CC 94-343 DC) — Solde bancaire et biens de première nécessité insaisissables", "articles": [12, 13], "risque": "L'exécution forcée ne peut priver un débiteur personne physique du minimum vital ni des biens indispensables à sa dignité ou son outil de travail.", "option": "Les articles 12 et 13 sanctuarisent le solde bancaire insaisissable (SBI) et l'insaisissabilité des biens vitaux."},
    {"id": "RISK-EXEC-03", "source": "Art. 12 DDHC — Monopole de la force publique", "articles": [4, 6], "risque": "Les agents privés de recouvrement ne peuvent jamais exercer la contrainte physique.", "option": "Seuls les commissaires de justice, officiers publics ministériels, mettent en œuvre l'exécution forcée avec le concours de la force publique (art. 4, 6)."},
]
