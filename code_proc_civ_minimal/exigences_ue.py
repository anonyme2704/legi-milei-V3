# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 10 souplesses et 3 risques résiduels — Code de procédure civile minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CPC-01", "act": "32020R1784", "ref": "Règl. (UE) 2020/1784, art. 1er & 5", "titre": "Signification et notification transfrontalières des actes judiciaires", "ancre": "signification et à la notification", "articles": [16], "mots_code": ["2020/1784", "signification"]},
    {"id": "CPC-02", "act": "32020R1784", "ref": "Règl. (UE) 2020/1784, art. 19", "titre": "Transmission par voie électronique des actes judiciaires UE", "ancre": "voie électronique", "articles": [16], "mots_code": ["2020/1784", "voie électronique"]},
    {"id": "CPC-03", "act": "32007R0861", "ref": "Règl. (CE) n° 861/2007, art. 1er & 2", "titre": "Procédure européenne de règlement des petits litiges (<= 5 000 €)", "ancre": "petits litiges", "articles": [29], "mots_code": ["861/2007", "petits litiges"]},
    {"id": "CPC-04", "act": "32007R0861", "ref": "Règl. (CE) n° 861/2007, art. 5", "titre": "Procédure écrite rapide et numérisée des petits litiges", "ancre": "procédure écrite", "articles": [29], "mots_code": ["861/2007", "procédure écrite"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CPC-01", "titre": "Fin de la postulation territoriale des avocats & procédure 100 % numérique", "articles": [8, 12, 14], "impact": "Tout avocat plaide partout en France sans double avocat postulant ; portail numérique unique."},
    {"id": "FLEX-CPC-02", "titre": "Zéro nullité de procédure sans grief concret et démontré", "articles": [19], "impact": "Élimine les incidents de procédure purement dilatoires."},
    {"id": "FLEX-CPC-03", "titre": "Calendrier impératif de mise en état (jugement sous 6 mois, petits litiges 60j)", "articles": [22, 28, 29], "impact": "Met fin aux procédures civiles de 3 à 5 ans."},
    {"id": "FLEX-CPC-04", "titre": "Exécution provisoire de plein droit & sanction sévère des appels dilatoires", "articles": [36, 40, 44], "impact": "Décourage les appels purement destinés à gagner du temps."},
    {"id": "FLEX-CPC-05", "titre": "Expertises judiciaires plafonnées à 4 mois & concurrence libre des experts", "articles": [25], "impact": "Supprime le principal goulot d'étranglement des procès civils."},
    {"id": "FLEX-CPC-06", "titre": "Arbitrage interne et international ultra-attractif (exequatur en 15 jours)", "articles": [48, 49, 50], "impact": "Fait de Paris la première place mondiale d'arbitrage."},
    {"id": "FLEX-CPC-07", "titre": "Remboursement réel des frais d'avocat au gagnant (fin de l'art. 700 symbolique)", "articles": [37], "impact": "Dissuade les procédures abusives et protège les justiciables honnêtes."},
    {"id": "FLEX-CPC-08", "titre": "Injonction de payer 100 % numérique en 15 jours", "articles": [31], "impact": "Recouvrement express des factures impayées des PME."},
    {"id": "FLEX-CPC-09", "titre": "Médiation et conciliation homologuées en 15 jours sans audience", "articles": [46, 47], "impact": "Résolution amiable rapide et à faible coût."},
    {"id": "FLEX-CPC-10", "titre": "Open data intégral des jugements et délais par juridiction", "articles": [56], "impact": "Transparence complète sur la qualité de la justice civile."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CPC-01", "source": "Art. 16 DDHC & Art. 6 CEDH — Principe du contradictoire et accès au juge", "articles": [3, 4, 36], "risque": "La rapidité procédurale et l'exécution provisoire de principe ne doivent pas priver une partie de son droit d'être entendue ni créer de conséquences irréversibles.", "option": "Le contradictoire est sanctuarisé (art. 4) et l'arrêt de l'exécution provisoire reste ouvert en cas de moyen sérieux et de risque de conséquences manifestement excessives (art. 36)."},
    {"id": "RISK-CPC-02", "source": "Art. 34 vs 37 Constitution — Partage loi / règlement en procédure civile", "articles": [1, 59], "risque": "En droit constitutionnel français, la procédure civile relève largement du domaine réglementaire (Art. 37), hors droits de la défense et création d'ordres de juridiction.", "option": "Les 60 articles fixent le socle législatif des garanties et renvoient les formulaires matériels à un décret unique minimal (art. 60)."},
    {"id": "RISK-CPC-03", "source": "Règl. (UE) 2020/1784 — Langue et refus de réception d'actes transfrontaliers", "articles": [16], "risque": "Le destinataire dans un autre État membre peut refuser un acte non traduit dans une langue qu'il comprend.", "option": "L'article 16 renvoie directement à l'application intégrale du règlement (UE) 2020/1784."},
]
