# -*- coding: utf-8 -*-
"""Matrice UE (3 exigences CELLAR), 8 souplesses et 3 risques résiduels — CJF minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CJF-01", "act": "32011L0085", "ref": "Dir. 2011/85/UE, art. 3 § 1", "titre": "Contrôle interne et audit indépendant des comptes des administrations publiques", "ancre": "audit indépendant", "articles": [2], "mots_code": ["2011/85/UE", "audit indépendant"]},
    {"id": "CJF-02", "act": "32011L0085", "ref": "Dir. 2011/85/UE, art. 3", "titre": "Données budgétaires exhaustives et fiables pour tous les sous-secteurs publics", "ancre": "administrations publiques", "articles": [2, 12], "mots_code": ["administrations publiques", "données budgétaires"]},
    {"id": "CJF-03", "act": "32011L0085", "ref": "Dir. 2011/85/UE, art. 4 & 6", "titre": "Évaluation indépendante des prévisions macroéconomiques (HCFP)", "ancre": "prévisions macroéconomiques", "articles": [34], "mots_code": ["prévisions macroéconomiques", "indépendant"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CJF-01", "titre": "Chiffrage obligatoire des économies réalisables + réponse ministérielle publique en 90 jours", "articles": [4, 5, 6], "impact": "Met fin aux rapports sans effet : chaque audit produit un plan d'économies suivi en open data."},
    {"id": "FLEX-CJF-02", "titre": "Responsabilité financière personnelle réelle des gestionnaires publics (amende non assurable jusqu'à 6–12 mois)", "articles": [14, 15, 20, 21], "impact": "Fin de l'impunité face au gaspillage grave et au copinage budgétaire, tout en protégeant l'erreur mineure de bonne foi."},
    {"id": "FLEX-CJF-03", "titre": "Zéro jugement d'opportunité politique des CRC sur les communes (respect Art. 72 Const.)", "articles": [25, 26, 28], "impact": "Recentrer les chambres sur la sincérité des comptes et libérer les petites communes équilibrées."},
    {"id": "FLEX-CJF-04", "titre": "Contrôle de toute association ou agence recevant > 100 000 € publics & vérité sur la dette hors bilan", "articles": [3, 8, 12], "impact": "Transparence totale sur les subventions, opérateurs et engagements de retraite cachés."},
    {"id": "FLEX-CJF-05", "titre": "Droit de saisine citoyenne (50 000 signatures) pour déclencher un audit de gaspillage", "articles": [9], "impact": "Contrôle démocratique direct de l'argent des contribuables (Art. 15 DDHC)."},
    {"id": "FLEX-CJF-06", "titre": "Accès numérique direct aux bases comptables & audit externe de la Cour elle-même tous les 3 ans", "articles": [33, 37], "impact": "Exemplarité budgétaire et zéro papier."},
    {"id": "FLEX-CJF-07", "titre": "Certification annuelle des grandes collectivités (> 50 000 hab.) & fin du pantouflage non encadré", "articles": [7, 10, 29], "impact": "Standard de fiabilité comptable équivalent au secteur privé."},
    {"id": "FLEX-CJF-08", "titre": "Suppression des 2 comités théodules et des 2 rapports sans sanction identifiés par IG 2.0", "articles": [31, 32], "impact": "Économie bureaucratique directe."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CJF-01", "source": "LOLF (Loi organique) — Articulation avec les pouvoirs budgétaires du Parlement", "articles": [1, 34, 42], "risque": "Les règles de procédure budgétaire des lois de finances relèvent de la LOLF (loi organique).", "option": "L'article 42 réserve expressément le domaine de la LOLF, garantissant l'adoption par simple loi ordinaire."},
    {"id": "RISK-CJF-02", "source": "Art. 72 Constitution — Contrôle des collectivités territoriales par les CRC", "articles": [26, 27], "risque": "Un contrôle trop intrusif porterait atteinte à la libre administration des communes.", "option": "L'article 26 interdit explicitement tout jugement d'opportunité politique et recentre les CRC sur la seule sincérité comptable et la règle d'or."},
    {"id": "RISK-CJF-03", "source": "Immunité des ministres et élus locaux — Responsabilité financière devant la Cour", "articles": [14, 15], "risque": "Les membres du Gouvernement relèvent pénalement de la CJR (Art. 68-1 Const.), ce qui ne fait pas obstacle à la responsabilité des ordonnateurs administratifs et dirigeants d'opérateurs.", "option": "La sanction financière administrative (ordonnance 2022-408) s'applique pleinement aux hauts fonctionnaires, directeurs d'agences et gestionnaires publics sans révision constitutionnelle."},
]
