# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 8 souplesses et 3 risques résiduels — Code forestier minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "FOR-01", "act": "32023R1115", "ref": "Règl. (UE) 2023/1115 (EUDR), art. 1er & 3", "titre": "Diligence raisonnée zéro déforestation sur le bois", "ancre": "diligence raisonnée", "articles": [26], "mots_code": ["2023/1115", "diligence raisonnée"]},
    {"id": "FOR-02", "act": "32023R1115", "ref": "Règl. (UE) 2023/1115 (EUDR), art. 9", "titre": "Exigences de géolocalisation strictement au plancher UE", "ancre": "géolocalisation", "articles": [26], "mots_code": ["géolocalisation", "2023/1115"]},
    {"id": "FOR-03", "act": "32010R0995", "ref": "Règl. (UE) 995/2010 (RBUE), art. 4", "titre": "Interdiction de mise sur le marché de bois issu d'une récolte illégale", "ancre": "récolte illégale", "articles": [27], "mots_code": ["995/2010", "récolte illégale"]},
    {"id": "FOR-04", "act": "32010R0995", "ref": "Règl. (UE) 995/2010 (RBUE), art. 1er", "titre": "Obligations des opérateurs sans surtransposition nationale", "ancre": "mise sur le marché", "articles": [27, 38], "mots_code": ["mise sur le marché", "995/2010"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-FOR-01", "titre": "Relèvement du seuil de PSG obligatoire de 20 ha à 100 ha (libération de 95 % des propriétaires)", "articles": [2, 3], "impact": "Fin de la lourdeur administrative pour la quasi-totalité de la forêt privée française."},
    {"id": "FLEX-FOR-02", "titre": "Fin du monopole légal de l'ONF sur les 11 000 communes forestières", "articles": [14, 15, 16], "impact": "Restauration de la libre administration locale (Art. 72 Const.) et mise en concurrence saine."},
    {"id": "FLEX-FOR-03", "titre": "Coupes sanitaires (scolytes), éclaircies et pare-feux DFCI autorisés de plein droit", "articles": [4, 23, 24, 29], "impact": "Réactivité immédiate contre les incendies et dépérissements climatiques."},
    {"id": "FLEX-FOR-04", "titre": "Fin des droits de préemption/préférence forestiers & responsabilité limitée sur accidents naturels", "articles": [7, 9], "impact": "Fluidité foncière et sécurité juridique des propriétaires privés."},
    {"id": "FLEX-FOR-05", "titre": "Adhésion volontaire au CNPF et abrogation des cotisations parafiscales obligatoires", "articles": [17, 18], "impact": "Fin des taxes affectées et des comités consultatifs redondants."},
    {"id": "FLEX-FOR-06", "titre": "Strict plancher UE EUDR (2023/1115) & RBUE (995/2010) sans surcouche nationale", "articles": [26, 27, 38], "impact": "Protection des petits propriétaires contre la sur-bureaucratie."},
    {"id": "FLEX-FOR-07", "titre": "Marché libre des crédits carbone forestiers & valorisation biomasse", "articles": [10, 28], "impact": "Nouveaux revenus privés pour financer le reboisement et l'adaptation climatique."},
    {"id": "FLEX-FOR-08", "titre": "Dépénalisation des infractions mineures (fin des 59,6 % d'articles sanctionnateurs)", "articles": [25, 32], "impact": "Recentrage pénal sur les incendiaires et vols de bois."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-FOR-01", "source": "EUDR (Règl. UE 2023/1115) — Charge de traçabilité sur la filière bois", "articles": [26], "risque": "Le règlement EUDR impose une déclaration de diligence raisonnée même aux exploitants européens (application reportée/ajustée au niveau UE).", "option": "L'article 26 renvoie dynamiquement au règlement UE en activant toutes ses simplifications et en interdisant toute surcouche nationale."},
    {"id": "RISK-FOR-02", "source": "Syndicats ONF — Fin du monopole sur les forêts communales", "articles": [14, 15], "risque": "Résistance corporatiste de l'ONF à la perte du régime forestier obligatoire communal.", "option": "L'ONF reste pleinement libre de proposer ses services en concurrence aux communes et conserve la gestion des forêts domaniales de l'État."},
    {"id": "RISK-FOR-03", "source": "Charte de l'environnement — Relèvement du seuil PSG à 100 ha", "articles": [2, 6], "risque": "Critique associative sur un risque de coupes rases non encadrées entre 20 et 100 ha.", "option": "La propriété privée forestière a fait croître la forêt française de +50 % en un siècle ; le défrichement > 2 ha reste soumis à autorisation (art. 6)."},
]
