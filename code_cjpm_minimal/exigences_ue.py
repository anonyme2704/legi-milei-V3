# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR Dir. 2016/800), 10 souplesses et 3 risques résiduels — CJPM minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CJPM-01", "act": "32016L0800", "ref": "Dir. (UE) 2016/800, art. 4 & 5", "titre": "Droit à l'information du mineur et du titulaire de la responsabilité parentale", "ancre": "titulaire de la responsabilité parentale", "articles": [11, 13], "mots_code": ["2016/800", "responsabilité parentale"]},
    {"id": "CJPM-02", "act": "32016L0800", "ref": "Dir. (UE) 2016/800, art. 6", "titre": "Assistance obligatoire d'un avocat pour tout mineur suspect ou poursuivi", "ancre": "assistance d'un avocat", "articles": [12, 13], "mots_code": ["2016/800", "avocat"]},
    {"id": "CJPM-03", "act": "32016L0800", "ref": "Dir. (UE) 2016/800, art. 10 & 11", "titre": "Privation de liberté encadrée et examinée par un juge", "ancre": "privation de liberté", "articles": [14, 24], "mots_code": ["2016/800", "privation de liberté"]},
    {"id": "CJPM-04", "act": "32016L0800", "ref": "Dir. (UE) 2016/800, art. 12", "titre": "Détention des mineurs strictement séparée des adultes", "ancre": "séparément des adultes", "articles": [25, 34], "mots_code": ["2016/800", "séparément des adultes"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CJPM-01", "titre": "Réponse pénale immédiate en 15 à 30 jours (comparution rapide pour mineurs récidivistes)", "articles": [16, 17, 18], "impact": "Met fin à l'impunité des mineurs accumulant 15 à 30 procédures avant tout jugement."},
    {"id": "FLEX-CJPM-02", "titre": "Écartement par principe de l'excuse de minorité dès 16 ans pour crimes, violences graves, narcotrafic ou récidive", "articles": [4, 21, 22], "impact": "Peines alignées sur les majeurs dès 16 ans, avec faculté de rétablissement spécialement motivé par le juge (PFRLR CC 2002-461 DC)."},
    {"id": "FLEX-CJPM-03", "titre": "Seuil de discernement clarifié à 13 ans & sanctions éducatives fermes dès 10 ans", "articles": [2, 3, 20], "impact": "Plus aucun angle mort judiciaire entre 10 et 13 ans pour les violences graves et le narcotrafic."},
    {"id": "FLEX-CJPM-04", "titre": "Centres éducatifs fermés (CEF) à discipline stricte & encadrement renforcé", "articles": [26, 27, 33], "impact": "Rupture immédiate avec le quartier et les réseaux ; incarcération immédiate en cas de fugue ou violation."},
    {"id": "FLEX-CJPM-05", "titre": "Responsabilité financière et civile effective des parents défaillants (indemnisation, amende civile, tutelle allocations)", "articles": [29, 30, 31], "impact": "Les parents répondent concrètement des dommages causés aux victimes et de la carence éducative grave."},
    {"id": "FLEX-CJPM-06", "titre": "Couvre-feu judiciaire nocturne (21h-6h) et interdiction de paraître sous peine de placement immédiat", "articles": [15, 23], "impact": "Neutralise immédiatement la participation des mineurs aux points de deal et émeutes urbaines."},
    {"id": "FLEX-CJPM-07", "titre": "Scolarisation, formation professionnelle ou travail d'intérêt général obligatoire en CEF et détention", "articles": [27, 34, 35], "impact": "Réinsertion par la discipline, le travail et la réparation des dommages causés à la collectivité."},
    {"id": "FLEX-CJPM-08", "titre": "Jugement en audience unique pour les faits simples ou flagrants (suppression de la césure obligatoire)", "articles": [17, 18], "impact": "Supprime les délais artificiels de 6 à 9 mois entre culpabilité et sanction."},
    {"id": "FLEX-CJPM-09", "titre": "Circonscription stricte des nullités procédurales au grief prouvé", "articles": [19], "impact": "Empêche la libération de mineurs récidivistes pour vice de forme mineur."},
    {"id": "FLEX-CJPM-10", "titre": "Open data annuel des délais de jugement, taux de récidive et exécution des peines mineurs", "articles": [41, 42], "impact": "Pilotage transparent de l'efficacité de la justice des mineurs."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CJPM-01", "source": "PFRLR Justice des mineurs (CC 2002-461 DC & CC 2011-635 DC) — Spécialisation & atténuation de responsabilité", "articles": [1, 4, 7, 21], "risque": "Le Conseil constitutionnel impose (1) des juridictions spécialisées, (2) la recherche du relèvement éducatif et moral, et (3) une atténuation de la responsabilité pénale en fonction de l'âge (sans exclure des exceptions motivées dès 16 ans).", "option": "Le code préserve intégralement les juridictions spécialisées (art. 7), la finalité éducative (art. 1) et laisse au juge la faculté de rétablir l'atténuation par décision spécialement motivée (art. 21), rendant la réforme adoptable par loi ordinaire."},
    {"id": "RISK-CJPM-02", "source": "Art. 8 DDHC & CC 2010-613 DC — Personnalité des peines et responsabilité parentale", "articles": [29, 30, 31], "risque": "Les parents ne peuvent être condamnés pénalement pour l'infraction de leur enfant (principe de personnalité des peines).", "option": "L'article 29 repose sur la responsabilité civile (indemnisation des victimes) et les articles 30-31 sanctionnent un manquement personnel et prouvé des parents à leurs obligations légales (carence éducative grave constatée par le juge)."},
    {"id": "RISK-CJPM-03", "source": "Dir. (UE) 2016/800, art. 6 & 12 — Avocat obligatoire & séparation des adultes", "articles": [12, 25, 34], "risque": "Toute audition sans avocat ou tout mélange avec des majeurs en détention expose à annulation et condamnation UE/CEDH.", "option": "L'assistance d'un avocat dès la première audition (art. 12) et la séparation stricte des adultes en détention (art. 25, 34) sont sanctuarisées sans dérogation."},
]
