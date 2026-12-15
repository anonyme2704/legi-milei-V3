# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 8 souplesses et 3 risques résiduels — CRPA minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CRPA-01", "act": "32019L1024", "ref": "Dir. (UE) 2019/1024 (Open Data), art. 1er & 5", "titre": "Données ouvertes et réutilisation gratuite des informations du secteur public", "ancre": "informations du secteur public", "articles": [15, 23], "mots_code": ["2019/1024", "informations du secteur public"]},
    {"id": "CRPA-02", "act": "32019L1024", "ref": "Dir. (UE) 2019/1024, art. 14", "titre": "Mise à disposition gratuite par API des ensembles de données de forte valeur", "ancre": "ensembles de données de forte valeur", "articles": [15, 24], "mots_code": ["ensembles de données de forte valeur", "API"]},
    {"id": "CRPA-03", "act": "32018R1724", "ref": "Règl. (UE) 2018/1724, art. 1er", "titre": "Portail numérique unique (Single Digital Gateway)", "ancre": "portail numérique unique", "articles": [3, 6], "mots_code": ["2018/1724", "portail numérique unique"]},
    {"id": "CRPA-04", "act": "32018R1724", "ref": "Règl. (UE) 2018/1724, art. 14", "titre": "Principe « une fois pour toutes » (Once-Only)", "ancre": "une fois pour toutes", "articles": [3], "mots_code": ["une fois pour toutes", "2018/1724"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CRPA-01", "titre": "Silence vaut accord (SVA) généralisé en 30 jours et abrogation des 1 200 exceptions par décret", "articles": [2, 7], "impact": "Fin des blocages administratifs silencieux ; attestation d'accord tacite générée automatiquement."},
    {"id": "FLEX-CRPA-02", "titre": "Principe « une fois pour toutes » (Règl. 2018/1724) juridiquement opposable", "articles": [3, 8, 11], "impact": "Toute demande de pièce déjà détenue par une administration est nulle et ne suspend pas le délai de 30 jours."},
    {"id": "FLEX-CRPA-03", "titre": "Droit à l'erreur généralisé & rescrit administratif opposable en 30 jours", "articles": [4, 5], "impact": "Sécurité juridique universelle pour les particuliers et PME."},
    {"id": "FLEX-CRPA-04", "titre": "Open data intégral (Dir. 2019/1024), codes sources publics libres & suppression du filtre CADA", "articles": [15, 16, 17, 18, 21], "impact": "Accès aux documents en 10 jours, injonction judiciaire en 15 jours et transparence totale des algorithmes et contrats."},
    {"id": "FLEX-CRPA-05", "titre": "Inopposabilité absolue des circulaires non publiées (fin du droit caché)", "articles": [19, 20, 36], "impact": "Protection directe de l'Art. 5 DDHC contre les exigences administratives inventées."},
    {"id": "FLEX-CRPA-06", "titre": "Règle « 1 nouvelle norme = 2 abrogées » et clauses crépusculaires 5 ans sur décrets/circulaires", "articles": [26, 27, 28, 29], "impact": "Mécanisme automatique anti-inflation normative et fin de la comitologie."},
    {"id": "FLEX-CRPA-07", "titre": "Dates groupées d'entrée en vigueur (1er janvier / 1er juillet) & fin des RAPO pièges", "articles": [31, 32, 33], "impact": "Visibilité pour les PME et accès direct au juge administratif."},
    {"id": "FLEX-CRPA-08", "titre": "Paiement automatique des condamnations publiques en 30 jours & droit à l'interlocuteur humain", "articles": [6, 14, 34], "impact": "Égalité réelle entre le citoyen et l'État."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CRPA-01", "source": "Conseil d'État / Sécurité juridique — Silence vaut accord généralisé en 30 jours", "articles": [2], "risque": "Un délai unique de 30 jours exige que les administrations disposent d'outils numériques réactifs pour éviter des accords tacites involontaires sur des dossiers complexes.", "option": "La loi peut maintenir des délais spécifiques motivés dans les codes sectoriels (ex. permis unique industriel 6 mois) ; pour toutes les demandes courantes, 30 jours est la norme moderne."},
    {"id": "RISK-CRPA-02", "source": "Juridictions administratives — Suppression du filtre préalable CADA", "articles": [18], "risque": "Transfert d'une partie du flux de demandes d'accès aux documents vers le référé administratif.", "option": "La publication par défaut en open data (art. 15 et 21) et l'astreinte dissuasive tarissent à la source 90 % des refus abusifs de communication."},
    {"id": "RISK-CRPA-03", "source": "Art. 37 Constitution — Règle « 1 pour 2 » et clauses crépusculaires sur les décrets", "articles": [26, 27], "risque": "Le pouvoir réglementaire autonome (Art. 37) ne peut être ligoté par une loi ordinaire hors domaine de la loi.", "option": "La règle s'applique pleinement à tous les décrets d'application des lois (Art. 34, 98 % du stock réglementaire) et comme norme de gouvernance budgétaire/administrative."},
]
