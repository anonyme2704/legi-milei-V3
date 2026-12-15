# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 8 souplesses et 2 risques résiduels — Code de la voirie routière minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "VOI-01", "act": "32008L0096", "ref": "Dir. 2008/96/CE, art. 1er & 4", "titre": "Gestion de la sécurité des infrastructures routières (audits & inspections)", "ancre": "sécurité des infrastructures routières", "articles": [2], "mots_code": ["2008/96/CE", "audits de sécurité routière"]},
    {"id": "VOI-02", "act": "32008L0096", "ref": "Dir. 2008/96/CE, art. 1er", "titre": "Couverture du réseau routier transeuropéen", "ancre": "réseau routier transeuropéen", "articles": [2], "mots_code": ["réseau routier transeuropéen", "inspections"]},
    {"id": "VOI-03", "act": "31999L0062", "ref": "Dir. 1999/62/CE (Eurovignette), art. 7", "titre": "Péages fondés sur les coûts réels d'infrastructure sans discrimination", "ancre": "péages", "articles": [15], "mots_code": ["1999/62/CE", "coûts réels"]},
    {"id": "VOI-04", "act": "31999L0062", "ref": "Dir. 1999/62/CE, art. 7 § 9", "titre": "Coûts de construction, d'exploitation et d'entretien", "ancre": "construction", "articles": [15], "mots_code": ["construction", "entretien"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-VOI-01", "titre": "Fin des prolongations opaques d'autoroutes & mise en concurrence obligatoire (2031–2036)", "articles": [15, 16, 17], "impact": "Open data intégral des contrats et marges autoroutières ; fin des rentes de monopole."},
    {"id": "FLEX-VOI-02", "titre": "Permissions de voirie en 30 jours (silence = accord) pour fibre, 5G, énergie & bornes", "articles": [7, 8], "impact": "Déploiement accéléré des infrastructures numériques et énergétiques."},
    {"id": "FLEX-VOI-03", "titre": "Péage en flux libre sans pièges à amendes (15j de paiement loyal + alerte)", "articles": [18, 23], "impact": "Fluidité autoroutière sans harcèlement des automobilistes."},
    {"id": "FLEX-VOI-04", "titre": "Concurrence ouverte sur les aires d'autoroutes (carburants, bornes, restauration)", "articles": [19, 25], "impact": "Baisse directe des prix sur autoroute."},
    {"id": "FLEX-VOI-05", "titre": "Audit open data des ponts & ouvrages d'art + priorisation sécurité réelle (Dir. 2008/96)", "articles": [2, 3, 29], "impact": "Prévention des effondrements et transparence de l'entretien routier."},
    {"id": "FLEX-VOI-06", "titre": "Libre administration locale de la voirie (Art. 72) & zéro piste cyclable forcée non financée", "articles": [1, 4, 13], "impact": "Respect total de l'autonomie des maires et départements."},
    {"id": "FLEX-VOI-07", "titre": "Solarisation libre des délaissés et parkings routiers", "articles": [27], "impact": "Énergie décarbonée sans artificialisation."},
    {"id": "FLEX-VOI-08", "titre": "Fin des surtaxes sectorielles hors budget & du rapport sans sanction", "articles": [20, 26, 28], "impact": "Transparence budgétaire en loi de finances."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-VOI-01", "source": "Art. 4 & 16 DDHC — Sécurité des concessions autoroutières en cours jusqu'en 2031–2036", "articles": [16, 30], "risque": "Une nationalisation anticipée sans indemnisation complète serait censurée et coûterait des dizaines de milliards.", "option": "Les articles 16 et 30 respectent les contrats jusqu'à leur échéance naturelle tout en interdisant toute prolongation sans appel d'offres et en imposant l'open data total."},
    {"id": "RISK-VOI-02", "source": "Dir. (UE) 2022/362 modifiant Dir. 1999/62 (Eurovignette CO2 poids lourds)", "articles": [15, 20], "risque": "La révision Eurovignette prévoit une modulation CO2 des péages poids lourds sur les autoroutes déjà à péage.", "option": "Le renvoi direct à la directive 1999/62 (telle que modifiée) assure la conformité UE sur les axes concédés tout en refusant toute écotaxe nationale nouvelle sur les routes gratuites."},
]
