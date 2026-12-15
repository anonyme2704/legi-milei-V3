# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR), 10 souplesses et 4 risques résiduels — Code du patrimoine minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "PAT-01", "act": "32014L0060", "ref": "Dir. 2014/60/UE, art. 1er & 8", "titre": "Restitution des biens culturels ayant quitté illicitement un État membre (délai 3 ans)", "ancre": "restitution de biens culturels", "articles": [22], "mots_code": ["2014/60/UE", "trois ans"]},
    {"id": "PAT-02", "act": "32014L0060", "ref": "Dir. 2014/60/UE, art. 10", "titre": "Indemnité équitable au possesseur ayant exercé la diligence requise", "ancre": "diligence requise", "articles": [22], "mots_code": ["indemnité équitable", "diligence requise"]},
    {"id": "PAT-03", "act": "32009R0116", "ref": "Règl. (CE) 116/2009, art. 2", "titre": "Autorisation d'exportation hors UE selon l'annexe I", "ancre": "autorisation d'exportation", "articles": [23, 26], "mots_code": ["116/2009", "autorisation d'exportation"]},
    {"id": "PAT-04", "act": "32009R0116", "ref": "Règl. (CE) 116/2009, art. 2", "titre": "Exportation hors du territoire douanier de l'Union", "ancre": "territoire douanier", "articles": [23], "mots_code": ["territoire douanier", "annexe I"]},
    {"id": "PAT-05", "act": "32019R0880", "ref": "Règl. (UE) 2019/880, art. 1er", "titre": "Introduction et importation de biens culturels depuis les pays tiers", "ancre": "introduction et l'importation de biens culturels", "articles": [24], "mots_code": ["2019/880", "importation"]},
    {"id": "PAT-06", "act": "32019R0880", "ref": "Règl. (UE) 2019/880, art. 3", "titre": "Lutte contre le trafic illicite sans surtransposition nationale", "ancre": "biens culturels", "articles": [24, 46], "mots_code": ["2019/880", "biens culturels"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-PAT-01", "titre": "Transformation de l'avis conforme (veto) ABF en avis simple consultatif", "articles": [2], "impact": "Déblocage immédiat de milliers de permis de construire et rénovations ; décision rendue au maire élu."},
    {"id": "FLEX-PAT-02", "titre": "Abrogation du rayon arbitraire de 500 m (réduit à < 100 m en covisibilité directe)", "articles": [3], "impact": "Libération foncière massive autour des 45 000 monuments historiques."},
    {"id": "FLEX-PAT-03", "titre": "Autorisation de plein droit pour isolation, pompes à chaleur et panneaux solaires", "articles": [4], "impact": "Fin des blocages absurdes de la transition énergétique et du pouvoir d'achat."},
    {"id": "FLEX-PAT-04", "titre": "Délai max 30 jours et silence = accord ; fin des SPR/PSMV bloquants", "articles": [5, 10, 11], "impact": "Réduction de 4 à 6 mois des délais de travaux et libération des vitrines commerciales."},
    {"id": "FLEX-PAT-05", "titre": "Fin du monopole INRAP, délais couperets 45j/90j et abrogation de la taxe RAP", "articles": [13, 14, 15, 16], "impact": "Baisse drastique du coût et des délais de construction des logements et usines."},
    {"id": "FLEX-PAT-06", "titre": "Alignement strict sur les seuils UE 116/2009 (fin des certificats d'exportation sur œuvres courantes)", "articles": [23, 26], "impact": "Relance de la compétitivité du marché de l'art français."},
    {"id": "FLEX-PAT-07", "titre": "Trésors nationaux limités à 12 mois avec achat au prix du marché", "articles": [25, 27], "impact": "Protection effective du droit de propriété (Art. 17 DDHC)."},
    {"id": "FLEX-PAT-08", "titre": "Gestion dynamique des réserves muséales inutilisées (> 30 ans) & open data domaine public", "articles": [29, 30], "impact": "Financement de la restauration des monuments en péril et accès libre au domaine public."},
    {"id": "FLEX-PAT-09", "titre": "Fin du monopole ACMH et du dépôt légal papier pour petits tirages", "articles": [8, 33], "impact": "Baisse des coûts de restauration privée et allègement pour les petits éditeurs."},
    {"id": "FLEX-PAT-10", "titre": "Suppression CNPA, CRPA, CTRA et fin de la tutelle normative des DRAC", "articles": [20, 36, 37, 38], "impact": "Réallocation des crédits vers la sauvegarde matérielle des églises et monuments en péril."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-PAT-01", "source": "Qualité architecturale des centres historiques — Fin de l'avis conforme ABF", "articles": [2, 3, 10], "risque": "Débat politique sur la préservation esthétique de certains centres anciens si l'avis ABF devient purement consultatif.", "option": "Le maire élu conserve pleinement la faculté de suivre l'avis consultatif de l'ABF et d'édicter un guide local, sous contrôle démocratique des habitants."},
    {"id": "RISK-PAT-02", "source": "Convention de Malte (1992) — Archéologie préventive", "articles": [13, 14, 15], "risque": "Critique possible de la communauté archéologique sur les délais couperets 45j/90j et l'exemption des zones déjà urbanisées.", "option": "L'article 16 maintient la possibilité de fouilles approfondies sur découverte majeure financées par le budget de l'État, conformément à la Convention de Malte."},
    {"id": "RISK-PAT-03", "source": "Principe législatif d'inaliénabilité des collections publiques (CG3P)", "articles": [29], "risque": "L'assouplissement ciblé pour les œuvres mineures en réserve depuis 30 ans est de niveau purement législatif (non constitutionnel), mais sensible politiquement.", "option": "Encadrement strict : œuvres mineures non exposées > 30 ans, publicité transparente et affectation exclusive du produit à la restauration du patrimoine."},
    {"id": "RISK-PAT-04", "source": "Art. 17 DDHC — Indemnisation des fouilles prolongées et classements d'office", "articles": [6, 16, 25], "risque": "Impact budgétaire pour l'État s'il abuse des classements d'office ou fouilles longues.", "option": "Effet vertueux voulu : responsabilisation financière de l'administration, qui ne bloque plus gratuitement les propriétaires privés."},
]
