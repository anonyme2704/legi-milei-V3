# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR), 10 souplesses et 3 risques résiduels — Code des douanes minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "DOU-01", "act": "32013R0952", "ref": "Règl. (UE) 952/2013 (CDU), art. 1er & 38", "titre": "Code des douanes de l'Union & statut d'opérateur économique agréé (OEA)", "ancre": "opérateur économique agréé", "articles": [1, 4], "mots_code": ["952/2013", "opérateur économique agréé"]},
    {"id": "DOU-02", "act": "32013R0952", "ref": "Règl. (UE) 952/2013 (CDU), art. 42 & 44", "titre": "Sanctions effectives, proportionnées et droit de recours effectif", "ancre": "effectives, proportionnées et dissuasives", "articles": [29, 32], "mots_code": ["952/2013", "proportionnées", "recours"]},
    {"id": "DOU-03", "act": "32018R1672", "ref": "Règl. (UE) 2018/1672, art. 3", "titre": "Déclaration d'argent liquide >= 10 000 € aux frontières externes de l'Union", "ancre": "argent liquide", "articles": [15], "mots_code": ["2018/1672", "10 000 euros"]},
    {"id": "DOU-04", "act": "32018R1672", "ref": "Règl. (UE) 2018/1672, art. 3", "titre": "Seuil harmonisé de 10 000 EUR", "ancre": "10 000 eur", "articles": [15], "mots_code": ["argent liquide", "10 000 euros"]},
    {"id": "DOU-05", "act": "32013R0608", "ref": "Règl. (UE) 608/2013, art. 1er", "titre": "Contrôle douanier du respect des droits de propriété intellectuelle", "ancre": "droits de propriété intellectuelle", "articles": [16], "mots_code": ["608/2013", "propriété intellectuelle"]},
    {"id": "DOU-06", "act": "32013R0608", "ref": "Règl. (UE) 608/2013, art. 23", "titre": "Destruction simplifiée des marchandises de contrefaçon", "ancre": "destruction", "articles": [16], "mots_code": ["destruction", "contrefaçon"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-DOU-01", "titre": "Application directe du CDU (952/2013) et abrogation de ~1 200 articles nationaux de 1948", "articles": [1, 44], "impact": "Fin du double droit douanier franco-européen illisible pour les PME."},
    {"id": "FLEX-DOU-02", "titre": "Dédouanement numérique 24h/24, circuits verts OEA et mainlevée contre garantie", "articles": [3, 4, 8, 35], "impact": "Relance de la compétitivité des ports français (Le Havre/Marseille) face à Rotterdam/Anvers."},
    {"id": "FLEX-DOU-03", "titre": "Droit à l'erreur douanier et fin de la présomption de culpabilité napoléonienne (Art. 9 DDHC)", "articles": [28, 29], "impact": "Fin des amendes à 200–300 % de la valeur pour une simple erreur de code tarifaire sans fraude."},
    {"id": "FLEX-DOU-04", "titre": "Abrogation de la déclaration d'argent liquide aux frontières intra-UE (strict Règl. 2018/1672)", "articles": [15], "impact": "Fin des contrôles bureaucratiques redondants au sein du marché intérieur."},
    {"id": "FLEX-DOU-05", "titre": "Encadrement constitutionnel strict des visites de véhicules et domiciles (CC 2022-1010 QPC)", "articles": [25, 26, 27], "impact": "Garantie pleine de l'Art. 66 Const. et des droits de la défense (avocat dès la 1re heure)."},
    {"id": "FLEX-DOU-06", "titre": "Fin du monopole corporatiste des commissionnaires en douane (Art. 18 CDU)", "articles": [6], "impact": "Baisse des coûts de dédouanement pour les PME importatrices et exportatrices."},
    {"id": "FLEX-DOU-07", "titre": "Autoliquidation généralisée de la TVA à l'importation et unification fiscale DGFiP", "articles": [7, 12, 38], "impact": "Zéro avance de trésorerie en douane et suppression des petites taxes annexes."},
    {"id": "FLEX-DOU-08", "titre": "Recentrage total des douanes sur narcotrafic, armes et contrefaçon (Règl. 608/2013)", "articles": [14, 16, 19], "impact": "Efficacité régalienne maximale grâce aux scanners et à l'analyse de risques."},
    {"id": "FLEX-DOU-09", "titre": "Indemnisation intégrale en cas de blocage abusif & transaction libre avec avocat", "articles": [31, 32, 36], "impact": "Responsabilisation de l'administration et recours effectif en 60 jours."},
    {"id": "FLEX-DOU-10", "titre": "Open data trimestriel des temps de dédouanement par port et aéroport", "articles": [41, 42], "impact": "Transparence totale sur la performance logistique française."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-DOU-01", "source": "Lutte contre la contrebande — Encadrement de l'ex-article 60 (CC 2022-1010 QPC)", "articles": [25], "risque": "Certains syndicats douaniers pourraient craindre une perte de souplesse lors des contrôles routiers éloignés des frontières.", "option": "L'article 25 préserve intégralement les contrôles aux frontières externes, ports et aéroports, et autorise les contrôles intérieurs sur indices objectifs ou réquisition du procureur, en stricte conformité avec CC 2022-1010 QPC."},
    {"id": "RISK-DOU-02", "source": "Réforme du CDU européen (en cours de négociation à Bruxelles — Autorité douanière UE)", "articles": [1, 3], "risque": "L'entrée en vigueur progressive de la réforme du CDU 2028–2038 créera un pôle de données douanières européen.", "option": "Le renvoi dynamique à l'application directe du règlement européen (art. 1er) assure une compatibilité automatique sans réécriture législative."},
    {"id": "RISK-DOU-03", "source": "Transfert des dernières taxes intérieures à la DGFiP", "articles": [12, 38], "risque": "Transition informatique et RH de 6 à 12 mois entre DGDDI et DGFiP.", "option": "Mouvement déjà largement engagé depuis 2019 (TVA import, accises énergétiques) ; l'article 38 achève proprement l'unification."},
]
