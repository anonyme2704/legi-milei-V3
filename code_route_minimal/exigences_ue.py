# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR), 10 souplesses et 4 risques résiduels — Code de la route minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "ROU-01", "act": "32006L0126", "ref": "Dir. 2006/126/CE, art. 1er & 2", "titre": "Permis de conduire harmonisé et reconnaissance mutuelle UE", "ancre": "permis de conduire", "articles": [13], "mots_code": ["2006/126/CE", "reconnaissance mutuelle"]},
    {"id": "ROU-02", "act": "32006L0126", "ref": "Dir. 2006/126/CE, art. 7", "titre": "Validité administrative de 15 ans pour la catégorie B sans visite médicale imposée", "ancre": "catégorie b", "articles": [13, 16], "mots_code": ["catégorie B", "quinze ans"]},
    {"id": "ROU-03", "act": "32014L0045", "ref": "Dir. 2014/45/UE, art. 5", "titre": "Contrôle technique périodique M1/N1 (4 ans puis tous les 2 ans)", "ancre": "contrôle technique", "articles": [23], "mots_code": ["2014/45/UE", "quatre ans"]},
    {"id": "ROU-04", "act": "32014L0045", "ref": "Dir. 2014/45/UE, art. 2 § 2", "titre": "Faculté d'exemption des deux-roues motorisés (catégorie L) avec mesures alternatives", "ancre": "mesures alternatives de sécurité routière", "articles": [24], "mots_code": ["2014/45/UE", "catégorie L"]},
    {"id": "ROU-05", "act": "32015L0413", "ref": "Dir. (UE) 2015/413, art. 1er & 2", "titre": "Échange transfrontalier d'informations sur les infractions graves de sécurité routière", "ancre": "échange transfrontalier d'informations", "articles": [35], "mots_code": ["2015/413", "échange transfrontière"]},
    {"id": "ROU-06", "act": "32015L0413", "ref": "Dir. (UE) 2015/413, art. 2", "titre": "Périmètre des infractions routières graves couvertes", "ancre": "infractions en matière de sécurité routière", "articles": [35], "mots_code": ["sécurité routière", "alcool"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-ROU-01", "titre": "Abrogation du contrôle technique moto (catégorie L) via Art. 2 § 2 Dir. 2014/45/UE", "articles": [24], "impact": "Suppression immédiate d'une surtransposition coûteuse pour 3 millions de motards, 100 % conforme UE."},
    {"id": "FLEX-ROU-02", "titre": "Fin du monopole des auto-écoles et du plancher obligatoire de 20 heures", "articles": [14, 15, 19], "impact": "Division par deux du coût du permis de conduire et délais d'examen ramenés à 30 jours."},
    {"id": "FLEX-ROU-03", "titre": "Abrogation intégrale des ZFE-m et vignettes Crit'Air", "articles": [4], "impact": "Fin de l'exclusion des véhicules anciens des ménages modestes et artisans."},
    {"id": "FLEX-ROU-04", "titre": "Retour au 90 km/h par défaut sur routes secondaires et modulation locale libre", "articles": [3], "impact": "Restauration de la liberté locale (Art. 72 Const.) et possibilité d'expérimenter 150 km/h sur autoroute."},
    {"id": "FLEX-ROU-05", "titre": "Zéro retrait de point pour excès de vitesse < 10 km/h et récupération en 1 an", "articles": [17], "impact": "Fin de la perte de permis des travailleurs pour des micro-dépassements."},
    {"id": "FLEX-ROU-06", "titre": "Fin des voitures-radars privées banalisées et signalisation obligatoire des radars", "articles": [5], "impact": "Recentrage sur la prévention réelle aux zones dangereuses."},
    {"id": "FLEX-ROU-07", "titre": "Contestation gratuite des amendes sans consignation préalable & fin amendes papier", "articles": [20, 36, 37], "impact": "Droit au recours effectif (Art. 16 DDHC) et vérification numérique par plaque."},
    {"id": "FLEX-ROU-08", "titre": "Permis B valable sans visite médicale systématique liée à l'âge", "articles": [16], "impact": "Préservation de l'autonomie des seniors dans le respect de Dir. 2006/126/CE."},
    {"id": "FLEX-ROU-09", "titre": "Rétrofit, véhicules autonomes et circulation inter-files libéralisés", "articles": [8, 10, 27], "impact": "Modernisation rapide et fluidité du trafic."},
    {"id": "FLEX-ROU-10", "titre": "Tolérance zéro sur alcool, stupéfiants, refus d'obtempérer et rodéos", "articles": [33, 34, 39], "impact": "Dépénalisation de la paperasse mais fermeté absolue sur les comportements mortels."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-ROU-01", "source": "Commission européenne / Dir. 2014/45/UE art. 2 § 2 — Exemption CT moto", "articles": [24], "risque": "L'exemption des deux-roues (L3e) exige de notifier à la Commission des mesures alternatives de sécurité routière fondées sur les statistiques.", "option": "L'article 24 prévoit expressément ces mesures alternatives (aménagements d'infrastructures, glissières moto, sensibilisation), rendant l'exemption 100 % conforme à la directive."},
    {"id": "RISK-ROU-02", "source": "Conseil d'État / Qualité de l'air UE (Dir. 2008/50/CE) — Fin des ZFE", "articles": [4], "risque": "La suppression des ZFE oblige à respecter les seuils UE de qualité de l'air par d'autres leviers (renouvellement naturel du parc, fluidification du trafic).", "option": "Le renouvellement naturel du parc et la fluidification suffisent déjà dans la quasi-totalité des agglomérations françaises à respecter les seuils de NO2."},
    {"id": "RISK-ROU-03", "source": "Art. 8 DDHC — Dépénalisation des contraventions mineures vs sécurité routière", "articles": [17, 37], "risque": "Débat politique sur l'effet du zéro retrait de point sous 10 km/h.", "option": "L'amende proportionnée est maintenue et la fermeté est renforcée sur les causes réelles de mortalité (alcool, stupéfiants, grands excès, téléphone, refus d'obtempérer)."},
    {"id": "RISK-ROU-04", "source": "Sécurité des examens — Ouverture aux examinateurs privés agréés", "articles": [15], "risque": "Risque théorique de fraude aux examens pratiques privatisés.", "option": "Contrôle vidéo embarqué obligatoire, audit aléatoire et retrait immédiat d'agrément + sanction pénale en cas de complaisance."},
]
