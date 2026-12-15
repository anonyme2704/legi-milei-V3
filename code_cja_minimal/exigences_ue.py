# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 8 souplesses et 3 risques résiduels — CJA minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CJA-01", "act": "32007L0066", "ref": "Dir. 2007/66/CE (Recours), art. 1er", "titre": "Efficacité des procédures de recours en matière de marchés publics", "ancre": "procédures de recours", "articles": [19], "mots_code": ["2007/66/CE", "référé précontractuel"]},
    {"id": "CJA-02", "act": "32007L0066", "ref": "Dir. 2007/66/CE, art. 2 bis", "titre": "Respect du délai de suspension (standstill) avant signature", "ancre": "délai de suspension", "articles": [19], "mots_code": ["délai de suspension", "référé contractuel"]},
    {"id": "CJA-03", "act": "32023R2844", "ref": "Règl. (UE) 2023/2844, art. 1er", "titre": "Numérisation de la coopération judiciaire et de l'accès à la justice", "ancre": "numérisation de la coopération judiciaire", "articles": [10], "mots_code": ["2023/2844", "voie électronique"]},
    {"id": "CJA-04", "act": "32023R2844", "ref": "Règl. (UE) 2023/2844, art. 5", "titre": "Tenue d'audiences par visioconférence sécurisée", "ancre": "visioconférence", "articles": [10], "mots_code": ["visioconférence", "2023/2844"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CJA-01", "titre": "Séparation organique stricte conseil / contentieux au Conseil d'État (Art. 6 § 1 CEDH)", "articles": [2], "impact": "Fin du conflit d'intérêts structurel entre conseiller du Gouvernement et juge de ses décrets."},
    {"id": "FLEX-CJA-02", "titre": "Délais de jugement impératifs : 6 mois au fond, 60 jours sur projets stratégiques, 48h référé-liberté", "articles": [13, 17, 18], "impact": "Divise par 3 les délais de justice administrative et débloque les investissements."},
    {"id": "FLEX-CJA-03", "titre": "Intérêt à agir strict & sanctions lourdes (50 000 € + dommages-intérêts) des recours abusifs", "articles": [14, 15, 16], "impact": "Met fin aux recours militants dilatoires qui paralysent logements et usines."},
    {"id": "FLEX-CJA-04", "titre": "Injonction & astreinte automatiques contre l'administration + paiement en 30 jours", "articles": [23, 27, 28, 31], "impact": "Remboursement réel des frais d'avocat du citoyen gagnant et fin de l'impunité administrative."},
    {"id": "FLEX-CJA-05", "titre": "Juge unique spécialisé, suppression du rapporteur public sur affaires simples & fin RAPO pièges", "articles": [5, 7, 26], "impact": "Réallocation des magistrats vers le jugement effectif."},
    {"id": "FLEX-CJA-06", "titre": "Procédure 100 % numérique (Règl. 2023/2844) & open data intégral en 15 jours", "articles": [10, 11, 41], "impact": "Transparence totale de la jurisprudence et des délais par tribunal."},
    {"id": "FLEX-CJA-07", "titre": "Référé-communication en 15 jours (remplacement du filtre CADA) & référé-provision PME", "articles": [20, 21], "impact": "Protection directe de la trésorerie des PME et de l'accès aux documents publics."},
    {"id": "FLEX-CJA-08", "titre": "Expertises plafonnées à 4 mois & arbitrage ouvert dans les litiges économiques publics", "articles": [12, 36, 37], "impact": "Fin des procédures enlisées pendant 4 à 6 ans."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CJA-01", "source": "PFRLR (CC 80-119 DC & CC 86-224 DC) — Préservation de l'ordre administratif", "articles": [1, 2], "risque": "La suppression totale de la juridiction administrative nécessiterait une révision constitutionnelle.", "option": "Le CJA minimal conserve l'ordre administratif (100 % loi ordinaire) tout en imposant la séparation stricte conseil/juge et des délais rapides."},
    {"id": "RISK-CJA-02", "source": "Art. 16 DDHC — Sanction des recours abusifs et intérêt à agir", "articles": [14, 15], "risque": "Une restriction excessive de l'accès au juge pourrait être censurée au titre de l'Art. 16 DDHC.", "option": "Les articles 14 et 15 ciblent exclusivement les tiers sans intérêt matériel direct et les recours manifestement abusifs, sous le contrôle du juge."},
    {"id": "RISK-CJA-03", "source": "Moyens humains — Tenue du délai cible de 6 mois au fond", "articles": [13, 32], "risque": "Exige un basculement effectif vers le juge unique et l'allègement du contentieux des étrangers (CESEDA minimal).", "option": "La fusion des 12 contentieux étrangers (CESEDA minimal) et la fin des 40 000 recours permis/urbanisme dilatoires libèrent plus de 40 % de la charge actuelle."},
]
