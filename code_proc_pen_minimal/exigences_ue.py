# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR sur 3 directives), 10 souplesses et 3 risques résiduels — CPP minimal (V1.0 — 80 articles)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CPP-01", "act": "32013L0048", "ref": "Dir. 2013/48/UE, art. 1er & 3", "titre": "Droit d'accès à un avocat dès la garde à vue et lors des auditions", "ancre": "droit d'accès à un avocat", "articles": [21], "mots_code": ["2013/48/UE", "avocat"]},
    {"id": "CPP-02", "act": "32013L0048", "ref": "Dir. 2013/48/UE, art. 5", "titre": "Droit d'informer un tiers / proche lors de la privation de liberté", "ancre": "privation de liberté", "articles": [20, 21], "mots_code": ["proche", "2013/48/UE"]},
    {"id": "CPP-03", "act": "32012L0013", "ref": "Dir. 2012/13/UE, art. 3 & 4", "titre": "Déclaration des droits écrite et droit de garder le silence", "ancre": "déclaration de droits", "articles": [20], "mots_code": ["2012/13/UE", "garder le silence"]},
    {"id": "CPP-04", "act": "32012L0013", "ref": "Dir. 2012/13/UE, art. 6 & 7", "titre": "Information sur l'accusation et accès au dossier", "ancre": "droit à l'information", "articles": [20, 39], "mots_code": ["2012/13/UE", "accès numérique complet"]},
    {"id": "CPP-05", "act": "32012L0029", "ref": "Dir. 2012/29/UE, art. 1er & 4", "titre": "Droits, information et protection des victimes de la criminalité", "ancre": "victimes de la criminalité", "articles": [3], "mots_code": ["2012/29/UE", "indemnisée"]},
    {"id": "CPP-06", "act": "32012L0029", "ref": "Dir. 2012/29/UE, art. 18", "titre": "Protection des victimes contre les représailles et intimidations", "ancre": "représailles", "articles": [3, 5], "mots_code": ["représailles", "adresse personnelle"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CPP-01", "titre": "Fin des vices de forme absurdes : nulle nullité sans grief substantiel prouvé aux droits de la défense", "articles": [50, 51], "impact": "Met fin aux remises en liberté scandaleuses de criminels sur des erreurs matérielles sans conséquence."},
    {"id": "FLEX-CPP-02", "titre": "Comparution immédiate généralisée en 48–72h & mandat de dépôt à l'audience par défaut", "articles": [56, 57, 70], "impact": "Réponse pénale immédiate pour flagrance, violences, narcotrafic, armes et récidive."},
    {"id": "FLEX-CPP-03", "titre": "Arsenal anti-gangs & anti-narcos (perquisitions nocturnes JLD, IMSI, infiltration, gel crypto, repentis)", "articles": [11, 13, 23, 24, 25, 26, 27, 33], "impact": "Outils d'investigation d'efficacité maximale inspirés anti-mafia, 100 % sous contrôle du JLD (Art. 66)."},
    {"id": "FLEX-CPP-04", "titre": "Cour d'assises spéciale professionnelle anti-narcos/anti-gangs & témoins/enquêteurs protégés", "articles": [28, 35, 60, 68], "impact": "Zéro intimidation des jurés, témoins ou policiers ; visioconférence pour extractions à haut risque."},
    {"id": "FLEX-CPP-05", "titre": "Garde à vue 96h criminalité organisée / 144h terrorisme avec garanties UE (Dir. 2013/48 & 2012/13)", "articles": [19, 20, 21], "impact": "Temps d'enquête suffisant pour démanteler les réseaux structurés."},
    {"id": "FLEX-CPP-06", "titre": "Dossier pénal 100 % numérique police-justice-prison (fin de la paperasse policière)", "articles": [6, 34, 71], "impact": "Libère des millions d'heures de policiers et gendarmes pour le terrain."},
    {"id": "FLEX-CPP-07", "titre": "Plaider coupable (CRPC) étendu jusqu'à 5 ans & saisie immédiate des avoirs criminels", "articles": [13, 58, 65], "impact": "Désengorgement massif des audiences correctionnelles et indemnisation prioritaire des victimes."},
    {"id": "FLEX-CPP-08", "titre": "Droits pleins des victimes (Dir. 2012/29) : plainte 100 % numérique, adresse protégée, indemnisation 60j", "articles": [3, 4, 5, 67], "impact": "La victime redevient la priorité centrale du procès pénal."},
    {"id": "FLEX-CPP-09", "titre": "Instruction recentrée sur les crimes/affaires complexes (18m/30m) & expertises plafonnées 4 mois", "articles": [37, 38, 44, 48], "impact": "Purge unique des nullités en 60 jours et fin des instructions qui durent 6 ans."},
    {"id": "FLEX-CPP-10", "titre": "Open data mensuel de la réponse pénale, mandats de dépôt et classements sans suite par parquet", "articles": [2, 72, 73], "impact": "Responsabilisation démocratique de chaque juridiction."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CPP-01", "source": "Art. 66 Constitution & Art. 5 CEDH — Mandat de dépôt par défaut et détention provisoire", "articles": [41, 42, 57], "risque": "Toute incarcération automatique sans appréciation du juge serait censurée.", "option": "Les articles 41 et 57 prévoient expressément l'appréciation du juge (avec dérogation spécialement motivée) et le contrôle périodique du JLD, 100 % conforme à l'Art. 66 Const."},
    {"id": "RISK-CPP-02", "source": "Art. 6 § 3 CEDH — Témoins anonymes et repentis", "articles": [27, 28], "risque": "La CEDH interdit qu'une condamnation repose uniquement ou de manière déterminante sur un témoignage anonyme non corroboré.", "option": "L'article 28 intègre expressément cette réserve CEDH (la condamnation ne peut reposer uniquement sur ce seul témoignage anonyme)."},
    {"id": "RISK-CPP-03", "source": "Art. 16 DDHC — Restriction des nullités de forme", "articles": [50], "risque": "Les atteintes aux droits fondamentaux (absence d'avocat, torture, perquisition illégale sans titre) doivent rester sanctionnées par la nullité.", "option": "L'article 50 maintient pleinement la nullité pour toute atteinte substantielle aux droits essentiels de la défense, tout en supprimant les libérations sur pure erreur de plume."},
]
