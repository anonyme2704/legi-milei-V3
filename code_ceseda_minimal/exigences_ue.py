# -*- coding: utf-8 -*-
"""Matrice UE (8 exigences CELLAR sur 4 actes), 10 souplesses et 4 risques résiduels — CESEDA minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CES-01", "act": "32016R0399", "ref": "Règl. (UE) 2016/399 (Schengen), art. 1er & 8", "titre": "Contrôle systématique aux frontières extérieures de l'Union", "ancre": "frontières extérieures", "articles": [2], "mots_code": ["2016/399", "frontières extérieures"]},
    {"id": "CES-02", "act": "32016R0399", "ref": "Règl. (UE) 2016/399, art. 25", "titre": "Réintroduction temporaire des contrôles aux frontières intérieures", "ancre": "frontières intérieures", "articles": [2], "mots_code": ["frontières intérieures", "menace grave"]},
    {"id": "CES-03", "act": "32008L0115", "ref": "Dir. 2008/115/CE (Retour), art. 6 & 11", "titre": "Décision de retour et interdiction d'entrée Schengen", "ancre": "décision de retour", "articles": [35], "mots_code": ["2008/115/CE", "décision de retour"]},
    {"id": "CES-04", "act": "32008L0115", "ref": "Dir. 2008/115/CE, art. 15 § 5-6", "titre": "Durée de rétention jusqu'à 6 mois + 12 mois supplémentaires (18 mois max)", "ancre": "douze mois supplémentaires", "articles": [36], "mots_code": ["2008/115/CE", "douze mois supplémentaires"]},
    {"id": "CES-05", "act": "32024R1348", "ref": "Règl. (UE) 2024/1348 (Pacte Asile 2024), art. 43", "titre": "Procédure d'asile à la frontière (délai max 12 semaines)", "ancre": "procédure d'asile à la frontière", "articles": [25], "mots_code": ["2024/1348", "douze semaines"]},
    {"id": "CES-06", "act": "32024R1348", "ref": "Règl. (UE) 2024/1348, art. 55", "titre": "Encadrement strict des demandes ultérieures dilatoires", "ancre": "demande ultérieure", "articles": [29], "mots_code": ["demande ultérieure", "irrecevable"]},
    {"id": "CES-07", "act": "32021L1883", "ref": "Dir. (UE) 2021/1883, art. 1er", "titre": "Carte bleue européenne pour travailleurs hautement qualifiés", "ancre": "carte bleue européenne", "articles": [12], "mots_code": ["2021/1883", "carte bleue européenne"]},
    {"id": "CES-08", "act": "32021L1883", "ref": "Dir. (UE) 2021/1883, art. 5", "titre": "Emploi hautement qualifié sans opposabilité bureaucratique", "ancre": "hautement qualifié", "articles": [12], "mots_code": ["hautement qualifié", "quinze jours"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CES-01", "titre": "Fusion des ~120 titres de séjour actuels en 4 titres lisibles (Travail, Études, Famille, Longue durée)", "articles": [11, 12, 13, 14], "impact": "Fin du maquis préfectoral et visa travail/talents en 15 à 30 jours."},
    {"id": "FLEX-CES-02", "titre": "Renouvellement garanti en 30 jours pour les travailleurs légaux (fin du chaos ANEF)", "articles": [19], "impact": "Récépissé automatique empêchant la perte d'emploi des étrangers en règle."},
    {"id": "FLEX-CES-03", "titre": "Procédure d'asile accélérée à la frontière en 12 semaines (Pacte UE 2024/1348)", "articles": [25, 27, 29], "impact": "Fin des procédures d'asile de 2 à 3 ans et filtrage des demandes ultérieures dilatoires."},
    {"id": "FLEX-CES-04", "titre": "Décision unique rejet d'asile = OQTF immédiate + fin d'hébergement CADA après rejet", "articles": [26, 32], "impact": "Fin du découplage administratif et libération des places pour les vrais réfugiés."},
    {"id": "FLEX-CES-05", "titre": "Alignement de la rétention sur le plafond UE de 18 mois (6 + 12 mois, Dir. 2008/115 art. 15)", "articles": [36], "impact": "Met fin aux remises en liberté automatiques après 90 jours faute de laissez-passer."},
    {"id": "FLEX-CES-06", "titre": "Unification des 12 procédures contentieuses en un recours unique jugé en 30 jours", "articles": [38, 45], "impact": "Désengorgement massif des tribunaux administratifs."},
    {"id": "FLEX-CES-07", "titre": "Levée des protections contre l'expulsion des délinquants étrangers & ITF dès la sortie de prison", "articles": [18, 37, 40], "impact": "Exécution effective des éloignements pour menace grave à l'ordre public."},
    {"id": "FLEX-CES-08", "titre": "Conditionnalité diplomatique des visas et aides aux laissez-passer consulaires", "articles": [5], "impact": "Levier concret pour obtenir le retour effectif des ressortissants."},
    {"id": "FLEX-CES-09", "titre": "Accès au travail dès 3 mois pour les demandeurs d'asile de bonne foi", "articles": [30, 34], "impact": "Autonomie par le travail plutôt que dépendance aux budgets publics."},
    {"id": "FLEX-CES-10", "titre": "Open data trimestriel des flux/OQTF exécutées et subventions associatives > 5 000 €", "articles": [10, 47, 48], "impact": "Transparence démocratique totale et abrogation des 3 rapports sans sanction."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CES-01", "source": "Art. 66 Constitution (CC 2011-631 DC) — Rétention jusqu'à 18 mois", "articles": [36], "risque": "Le Conseil constitutionnel exige que toute privation de liberté prolongée soit strictement nécessaire, proportionnée et contrôlée régulièrement par le juge judiciaire.", "option": "L'article 36 place expressément la rétention (calibrée sur le plafond UE 6+12 mois) sous le contrôle périodique du juge judiciaire et limite la prolongation aux cas de défaut de coopération ou d'attente de laissez-passer."},
    {"id": "RISK-CES-02", "source": "Art. 8 CEDH — Levée des protections contre l'expulsion des délinquants étrangers", "articles": [37], "risque": "La CEDH impose toujours un contrôle in concreto de proportionnalité entre la gravité des infractions et les attaches familiales.", "option": "L'article 37 maintient explicitement le contrôle de proportionnalité du juge, garantissant la conformité CEDH tout en supprimant les immunités législatives automatiques."},
    {"id": "RISK-CES-03", "source": "Alinéa 10 Préambule 1946 — Conditions du regroupement familial (24 mois + ressources)", "articles": [16], "risque": "Le délai de 24 mois et les conditions de ressources doivent rester proportionnés (cf. CC 2023-863 DC).", "option": "La directive 2003/86/CE autorise expressément jusqu'à 2 ans de séjour régulier, des ressources stables, un logement et une assurance maladie."},
    {"id": "RISK-CES-04", "source": "CJUE El Dridi / Achughbabian — Délit de maintien irrégulier", "articles": [41], "risque": "La CJUE interdit d'emprisonner un étranger pour simple séjour irrégulier avant d'avoir épuisé les mesures d'éloignement.", "option": "L'article 41 cible strictement le maintien délibéré APRÈS échec des mesures coercitives de retour ou la violation d'une interdiction de retour, 100 % conforme à la CJUE."},
]
