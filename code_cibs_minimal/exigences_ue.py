# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 8 souplesses et 3 risques résiduels — CIBS minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CIBS-01", "act": "32020L0262", "ref": "Dir. (UE) 2020/262, art. 1er & 6", "titre": "Régime général d'accise harmonisé (énergie, alcools, tabacs)", "ancre": "régime général d'accise", "articles": [12, 14], "mots_code": ["2020/262", "mise à la consommation"]},
    {"id": "CIBS-02", "act": "32020L0262", "ref": "Dir. (UE) 2020/262, art. 15 & 32", "titre": "Entrepositaire agréé & acquisitions libres des particuliers dans l'UE", "ancre": "entrepositaire agréé", "articles": [13, 22], "mots_code": ["entrepositaire agréé", "besoins propres"]},
    {"id": "CIBS-03", "act": "32003L0096", "ref": "Dir. 2003/96/CE, art. 1er & 4", "titre": "Taxation des produits énergétiques et de l'électricité aux niveaux minima UE", "ancre": "niveaux minima de taxation", "articles": [15], "mots_code": ["2003/96/CE", "niveaux minima de taxation"]},
    {"id": "CIBS-04", "act": "32003L0096", "ref": "Dir. 2003/96/CE, art. 14, 15 & 17", "titre": "Exonérations maximales industrie, électrolyse, agriculture & autoconsommation", "ancre": "procédés métallurgiques", "articles": [16, 18, 19], "mots_code": ["procédés métallurgiques", "2003/96/CE"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CIBS-01", "titre": "Abrogation du malus automobile CO2/poids (jusqu'à 70 000 €) & surtaxes billets d'avion", "articles": [2, 3], "impact": "Gain massif de pouvoir d'achat et fin de la punition fiscale sur la mobilité."},
    {"id": "FLEX-CIBS-02", "titre": "Abrogation d'environ 50 petites taxes comportementales et sectorielles non UE", "articles": [1, 4, 5], "impact": "Fin des taxes soda, farines, huiles, publicité, spectacles et taxes affectées hors budget."},
    {"id": "FLEX-CIBS-03", "titre": "Électricité et carburants ramenés aux stricts planchers UE (Dir. 2003/96) & fin TICPE carbone", "articles": [15, 16, 17, 21], "impact": "Choc de compétitivité industrielle et baisse directe de la facture énergétique des ménages."},
    {"id": "FLEX-CIBS-04", "titre": "Exonération maximale industrie électro-intensive, data centers, agriculture & autoconsommation", "articles": [16, 18, 19], "impact": "Application directe à la pompe sans avance de trésorerie."},
    {"id": "FLEX-CIBS-05", "titre": "Fin des capsules CRD archaïques & réduction maximale 50 % petits brasseurs/distillateurs", "articles": [24, 26, 27, 33], "impact": "Soutien direct aux vignerons et brasseurs artisanaux français."},
    {"id": "FLEX-CIBS-06", "titre": "Fin des hausses automatiques par arrêté d'inflation & unification DGFiP", "articles": [6, 38], "impact": "Vote exprès du Parlement obligatoire (Art. 14 DDHC) et guichet fiscal unique."},
    {"id": "FLEX-CIBS-07", "titre": "Rescrit accise 30j (silence = accord) & droit à l'erreur de bonne foi", "articles": [9, 10, 23], "impact": "Sécurité juridique et remboursement en 30 jours."},
    {"id": "FLEX-CIBS-08", "titre": "Exonération des biens de première nécessité outre-mer (lutte contre la vie chère)", "articles": [37], "impact": "Baisse immédiate des prix en outre-mer dans le respect de l'Art. 72-2 Const."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CIBS-01", "source": "Équilibre budgétaire (LFI) — Baisse des accises énergie/carburants et fin des petites taxes", "articles": [2, 4, 15, 17], "risque": "Moindre recette fiscale brute estimée entre 15 et 25 Md€/an si non compensée par la baisse de dépense publique.", "option": "S'inscrit dans la trajectoire globale de baisse de la dépense publique des codes minimaux (ASU, fin agences/comités, cessions CG3P, fin subventions opaques)."},
    {"id": "RISK-CIBS-02", "source": "Révision en cours de la Directive Énergie (ETD — projet UE)", "articles": [15, 16], "risque": "Une éventuelle révision unanime à 27 de la directive 2003/96 pourrait relever certains minima UE.", "option": "Le renvoi dynamique aux niveaux minima de la directive (art. 15) assure une conformité permanente."},
    {"id": "RISK-CIBS-03", "source": "Art. 72-2 Constitution — Suppression des taxes locales additionnelles électricité et réforme octroi de mer", "articles": [21, 37], "risque": "Toute suppression de ressource locale doit préserver l'autonomie financière des collectivités.", "option": "Compensation transparente intégrée dans la dotation globale unique du CGCT minimal."},
]
