# -*- coding: utf-8 -*-
"""Matrice UE (2 exigences CELLAR), 10 souplesses et 3 risques résiduels — Code pénitentiaire minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "PENIT-01", "act": "32008F0909", "ref": "Décision-cadre 2008/909/JAI, art. 1er & 4", "titre": "Transfert des personnes condamnées vers leur État membre d'origine", "ancre": "personnes condamnées", "articles": [13], "mots_code": ["2008/909/JAI", "transfèrement"]},
    {"id": "PENIT-02", "act": "32008F0909", "ref": "Décision-cadre 2008/909/JAI, art. 3", "titre": "Exécution des peines privatives de liberté dans l'État d'origine", "ancre": "exécution", "articles": [13, 44], "mots_code": ["2008/909/JAI", "pays d'origine"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-PENIT-01", "titre": "Quartiers haute sécurité anti-narcos/anti-gangs (inspiration 41-bis italien validé par la CEDH)", "articles": [4, 5, 6], "impact": "Coupe totalement les chefs de gangs de leurs réseaux extérieurs (cellule isolée, hygiaphone enregistré, brouillage total)."},
    {"id": "FLEX-PENIT-02", "titre": "Construction accélérée de 30 000 places (permis 3 mois, PPP, modulaire) + centres courtes peines", "articles": [2, 3, 12, 42], "impact": "Permet 100 % d'exécution réelle des peines tout en mettant fin à la surpopulation (Art. 3 CEDH)."},
    {"id": "FLEX-PENIT-03", "titre": "Travail pénitentiaire systématique (Art. 4 § 3 a) CEDH) affecté en priorité aux victimes", "articles": [15, 16, 17, 19], "impact": "Ouverture des ateliers au secteur privé, indemnisation des victimes et réinsertion par le travail réel."},
    {"id": "FLEX-PENIT-04", "titre": "Suppression des crédits automatiques de réduction de peine & de la sortie auto aux 2/3", "articles": [27, 28, 33], "impact": "La peine prononcée est purgée ; appel suspensif du parquet en 24h."},
    {"id": "FLEX-PENIT-05", "titre": "Tolérance zéro téléphones/drones en prison & sécurité renforcée des surveillants (ERIS)", "articles": [6, 7, 9, 10, 40], "impact": "Brouillage intégral, filets anti-drones, visioconférence pour éviter les attaques de fourgons."},
    {"id": "FLEX-PENIT-06", "titre": "Transfert systématique des détenus étrangers (2008/909/JAI) & reconduite directe à la levée d'écrou", "articles": [13, 34], "impact": "Libère immédiatement des milliers de places de prison en France."},
    {"id": "FLEX-PENIT-07", "titre": "Rétention de sûreté et bracelet GPS pour criminels extrêmement dangereux (CC 2008-562 DC)", "articles": [29, 30, 31], "impact": "Protection maximale contre la récidive criminelle et information des victimes avant toute sortie."},
    {"id": "FLEX-PENIT-08", "titre": "Location transitoire de places de prison dans des États membres de l'UE", "articles": [42], "impact": "Résorption immédiate de la surpopulation le temps de construire les nouvelles prisons."},
    {"id": "FLEX-PENIT-09", "titre": "TIG exécuté sous 60 jours au profit des communes (prison ferme immédiate en cas de refus)", "articles": [20, 39], "impact": "Crédibilité restaurée des peines alternatives."},
    {"id": "FLEX-PENIT-10", "titre": "Open data trimestriel du taux d'occupation, téléphones saisis et récidive par prison", "articles": [36, 38], "impact": "Transparence démocratique totale."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-PENIT-01", "source": "Art. 3 CEDH (Enea / Provenzano c. Italie) — Régime carcéral haute sécurité 41-bis", "articles": [5], "risque": "La CEDH valide le régime 41-bis uniquement s'il est motivé individuellement, proportionné au risque réel de liens mafieux/terroristes et soumis à un contrôle juridictionnel périodique.", "option": "L'article 5 réserve ce régime aux dirigeants/membres de gangs, narcotrafic organisé et terrorisme, sous contrôle périodique du juge, avec confidentialité avocat intacte (art. 23)."},
    {"id": "RISK-PENIT-02", "source": "Art. 3 CEDH (J.M.B. c. France) — Surpopulation carcérale & exécution des courtes peines", "articles": [2, 3, 8, 35], "risque": "Augmenter le taux d'incarcération sans créer de places aggraverait les condamnations CEDH pour surpopulation.", "option": "D'où le couplage indissociable avec la construction accélérée (art. 2), le transfert des détenus étrangers (art. 13) et la location transitoire de places UE (art. 42)."},
    {"id": "RISK-PENIT-03", "source": "Art. 8 DDHC — Non-rétroactivité de la suppression des réductions automatiques", "articles": [27, 43], "risque": "Le durcissement du régime de réduction de peine ne peut s'appliquer rétroactivement aux faits antérieurs (CC 2021-830 DC).", "option": "L'article 43 garantit expressément la non-rétroactivité sur les infractions antérieures."},
]
