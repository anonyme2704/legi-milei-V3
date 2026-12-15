# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 10 souplesses et 3 risques résiduels — Code pénal minimal (V1.0 — 80 articles)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "PEN-UE-01", "act": "32017L0541", "ref": "Dir. (UE) 2017/541, art. 3 & 4", "titre": "Incrimination complète des infractions terroristes et groupes terroristes", "ancre": "infractions terroristes", "articles": [57], "mots_code": ["2017/541", "terrorisme"]},
    {"id": "PEN-UE-02", "act": "32017L0541", "ref": "Dir. (UE) 2017/541, art. 5 & 11", "titre": "Provocation publique, recrutement et financement du terrorisme", "ancre": "financement du terrorisme", "articles": [57], "mots_code": ["financement", "recrutement"]},
    {"id": "PEN-UE-03", "act": "32011L0093", "ref": "Dir. 2011/93/UE, art. 3 & 5", "titre": "Abus sexuels et exploitation sexuelle des enfants et pédopornographie", "ancre": "exploitation sexuelle", "articles": [32], "mots_code": ["2011/93/UE", "exploitation sexuelle"]},
    {"id": "PEN-UE-04", "act": "32011L0093", "ref": "Dir. 2011/93/UE, art. 6", "titre": "Sollicitation d'enfants à des fins sexuelles en ligne (grooming)", "ancre": "pédopornographie", "articles": [32], "mots_code": ["pédopornographie", "FIJAIS"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CP-01", "titre": "Calibre réaliste de 80 articles (tous crimes et délits précisément définis, blindé Art. 8 DDHC)", "articles": [1, 21, 43, 57, 79], "impact": "Code pénal 100 % lisible, enseignable et directement opposable devant chaque tribunal."},
    {"id": "FLEX-CP-02", "titre": "Légitime défense clarifiée avec présomption renforcée contre l'intrusion au domicile/commerce", "articles": [9], "impact": "Sécurité juridique réelle pour les citoyens et commerçants agressés."},
    {"id": "FLEX-CP-03", "titre": "Exclusion de l'irresponsabilité pénale en cas d'intoxication volontaire drogue/alcool", "articles": [8], "impact": "Fin de l'impunité des crimes commis sous emprise volontaire de stupéfiants."},
    {"id": "FLEX-CP-04", "titre": "Exécution réelle des peines, peines planchers individualisées en récidive grave (CC 2007-554 DC)", "articles": [14, 15, 16], "impact": "Fin des remises de peine automatiques et révocation effective du sursis."},
    {"id": "FLEX-CP-05", "titre": "Confiscation systématique des avoirs criminels affectée en priorité aux victimes & ITF", "articles": [13, 18, 33], "impact": "Frappe financière directe sur le narcotrafic et indemnisation réelle des victimes."},
    {"id": "FLEX-CP-06", "titre": "Protection absolue du domicile (squat 3 ans + évacuation) & tolérance zéro violences/émeutes", "articles": [27, 38, 61, 62], "impact": "Réponse pénale ferme sur les atteintes concrètes aux personnes et aux biens."},
    {"id": "FLEX-CP-07", "titre": "Dépénalisation des délits bureaucratiques sans victime (Art. 8 DDHC)", "articles": [73, 74], "impact": "Suppression des centaines de délits administratifs absurdes dispersés dans le droit français."},
    {"id": "FLEX-CP-08", "titre": "Liberté d'expression (Art. 11 DDHC) : diffamation renvoyée au civil hors appel à la violence", "articles": [42], "impact": "Désengorgement pénal et protection du débat démocratique."},
    {"id": "FLEX-CP-09", "titre": "Fermeté maximale contre la corruption, le détournement de fonds publics et les abus d'autorité", "articles": [63, 64, 65, 66], "impact": "Exemplarité absolue des élus et agents publics (10 ans, 1 M€, inéligibilité)."},
    {"id": "FLEX-CP-10", "titre": "Open data annuel des peines prononcées vs réellement exécutées par tribunal", "articles": [75], "impact": "Transparence démocratique totale sur l'effectivité de la justice pénale."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CP-01", "source": "Conseil constitutionnel (CC 2007-554 DC) — Peines planchers en récidive", "articles": [14], "risque": "Une peine minimale automatique sans faculté d'individualisation par le juge serait censurée (Art. 8 DDHC).", "option": "L'article 14 autorise expressément le juge à y déroger par décision spécialement motivée, exactement dans le cadre validé par CC 2007-554 DC."},
    {"id": "RISK-CP-02", "source": "Art. 66-1 Constitution — Abolition constitutionnelle de la peine de mort", "articles": [11], "risque": "Toute référence contraire serait inconstitutionnelle.", "option": "L'article 11 respecte intégralement l'Art. 66-1 Const. et prévoit la perpétuité incompressible pour les crimes atroces."},
    {"id": "RISK-CP-03", "source": "Art. 11 DDHC — Dépénalisation partielle de la diffamation", "articles": [42], "risque": "Débat sur la protection de l'honneur des personnes face aux fausses accusations en ligne.", "option": "La dénonciation calomnieuse reste un délit lourd (5 ans, art. 68) et la diffamation ouvre droit à des dommages-intérêts civils rapides et dissuasifs."},
]
