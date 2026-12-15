# -*- coding: utf-8 -*-
"""Matrice UE (10 exigences CELLAR sur 5 actes), 10 souplesses et 4 risques résiduels — Code de la route minimal (V1.1 — 90 articles)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "ROU-01", "act": "32006L0126", "ref": "Dir. 2006/126/CE, art. 1er & 2", "titre": "Permis de conduire harmonisé et reconnaissance mutuelle UE", "ancre": "permis de conduire", "articles": [37], "mots_code": ["2006/126/CE", "reconnaissance mutuelle"]},
    {"id": "ROU-02", "act": "32006L0126", "ref": "Dir. 2006/126/CE, art. 7 & Annexe III", "titre": "Validité 15 ans catégorie B sans visite médicale imposée + contrôle médical C/D", "ancre": "catégorie b", "articles": [40, 41], "mots_code": ["catégorie B", "quinze ans", "2006/126/CE"]},
    {"id": "ROU-03", "act": "32014L0045", "ref": "Dir. 2014/45/UE, art. 5", "titre": "Contrôle technique périodique M1/N1 (4 ans puis tous les 2 ans)", "ancre": "contrôle technique", "articles": [54], "mots_code": ["2014/45/UE", "quatre ans"]},
    {"id": "ROU-04", "act": "32014L0045", "ref": "Dir. 2014/45/UE, art. 2 § 2", "titre": "Faculté d'exemption des deux-roues motorisés (catégorie L) avec mesures alternatives", "ancre": "mesures alternatives de sécurité routière", "articles": [55], "mots_code": ["2014/45/UE", "catégorie L"]},
    {"id": "ROU-05", "act": "32015L0413", "ref": "Dir. (UE) 2015/413, art. 1er & 2", "titre": "Échange transfrontalier d'informations sur les infractions graves", "ancre": "échange transfrontalier d'informations", "articles": [77], "mots_code": ["2015/413", "échange transfrontalier"]},
    {"id": "ROU-06", "act": "32015L0413", "ref": "Dir. (UE) 2015/413, art. 2", "titre": "Périmètre des infractions graves en matière de sécurité routière", "ancre": "infractions en matière de sécurité routière", "articles": [77], "mots_code": ["sécurité routière", "alcool"]},
    {"id": "ROU-07", "act": "31996L0053", "ref": "Dir. 96/53/CE, art. 1er & Annexe I", "titre": "Dimensions et poids maximaux autorisés des véhicules lourds", "ancre": "dimensions maximales", "articles": [50], "mots_code": ["96/53/CE", "dimensions maximales"]},
    {"id": "ROU-08", "act": "31996L0053", "ref": "Dir. 96/53/CE, art. 4 & Annexe I", "titre": "Poids maximaux autorisés (40t international / 44t national-combiné)", "ancre": "poids maximaux", "articles": [50], "mots_code": ["poids maximaux", "40 tonnes"]},
    {"id": "ROU-09", "act": "32018R0858", "ref": "Règl. (UE) 2018/858, art. 1er", "titre": "Réception par type et surveillance du marché des véhicules à moteur", "ancre": "réception par type", "articles": [49], "mots_code": ["2018/858", "réception par type"]},
    {"id": "ROU-10", "act": "32018R0858", "ref": "Règl. (UE) 2018/858, art. 6", "titre": "Libre circulation et immatriculation des véhicules réceptionnés UE", "ancre": "véhicules à moteur et de leurs remorques", "articles": [49], "mots_code": ["véhicules à moteur", "remorques"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-ROU-01", "titre": "Abrogation du contrôle technique moto (catégorie L) via Art. 2 § 2 Dir. 2014/45/UE", "articles": [55], "impact": "Suppression immédiate d'une surtransposition coûteuse pour 3 millions de motards, 100 % conforme UE."},
    {"id": "FLEX-ROU-02", "titre": "Fin du monopole des auto-écoles et du plancher obligatoire de 20 heures", "articles": [38, 39, 46], "impact": "Division par deux du coût du permis de conduire et délais d'examen ramenés à 30 jours."},
    {"id": "FLEX-ROU-03", "titre": "Abrogation intégrale des ZFE-m et vignettes Crit'Air", "articles": [4], "impact": "Fin de l'exclusion des véhicules anciens des ménages modestes et artisans."},
    {"id": "FLEX-ROU-04", "titre": "Retour au 90 km/h par défaut sur routes secondaires et modulation locale libre", "articles": [13], "impact": "Restauration de la liberté locale (Art. 72 Const.) et possibilité d'expérimenter 150 km/h sur autoroute."},
    {"id": "FLEX-ROU-05", "titre": "Zéro retrait de point pour excès de vitesse < 10 km/h et récupération en 1 an", "articles": [42, 65], "impact": "Fin de la perte de permis des travailleurs pour des micro-dépassements."},
    {"id": "FLEX-ROU-06", "titre": "Fin des voitures-radars privées banalisées et signalisation obligatoire des radars", "articles": [7], "impact": "Recentrage sur la prévention réelle aux zones dangereuses."},
    {"id": "FLEX-ROU-07", "titre": "Contestation gratuite des amendes sans consignation & fin des amendes papier", "articles": [47, 78, 79, 80, 82], "impact": "Droit au recours effectif (Art. 16 DDHC) et vérification numérique par plaque."},
    {"id": "FLEX-ROU-08", "titre": "Homologation directe Règl. 2018/858 (suppression de centaines d'articles R. techniques)", "articles": [49, 50, 58], "impact": "Reconnaissance mutuelle UE sans réception isolée + liberté rétrofit/E85/collection."},
    {"id": "FLEX-ROU-09", "titre": "Barème pénal complet et précis (Art. 63–75) blindé Art. 8 DDHC + Convention de Vienne", "articles": [11, 35, 63, 67, 70, 75], "impact": "Code 100 % opérationnel et opposable devant les tribunaux sans sur-réglementation."},
    {"id": "FLEX-ROU-10", "titre": "Tolérance zéro sur alcool, stupéfiants, refus d'obtempérer, délit de fuite et rodéos", "articles": [70, 71, 72, 73, 74, 75], "impact": "Dépénalisation de la paperasse mais fermeté maximale et confiscations sur les comportements mortels."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-ROU-01", "source": "Commission européenne / Dir. 2014/45/UE art. 2 § 2 — Exemption CT moto", "articles": [55], "risque": "L'exemption des deux-roues (L3e) exige de notifier à la Commission des mesures alternatives de sécurité routière fondées sur les statistiques.", "option": "L'article 55 prévoit expressément ces mesures alternatives (glissières moto, marquages antidérapants, sensibilisation), rendant l'exemption 100 % conforme à la directive."},
    {"id": "RISK-ROU-02", "source": "Conseil d'État / Qualité de l'air UE (Dir. 2008/50/CE) — Fin des ZFE", "articles": [4], "risque": "La suppression des ZFE oblige à respecter les seuils UE de qualité de l'air par d'autres leviers (renouvellement naturel du parc, fluidification).", "option": "Le renouvellement naturel du parc suffit déjà dans la quasi-totalité des agglomérations françaises à respecter les seuils de NO2."},
    {"id": "RISK-ROU-03", "source": "Art. 8 DDHC — Équilibre entre précision pénale et concision", "articles": [63, 64, 65, 66, 67, 68], "risque": "En matière répressive, toute incrimination imprécise encourt la censure constitutionnelle ou la relaxe.", "option": "La V1.1 intègre 26 articles détaillés de règles de circulation (Livre II) et 20 articles de barème précis par classe de contravention et délit (Livre V), rendant le code pleinement opposable."},
    {"id": "RISK-ROU-04", "source": "Sécurité des examens — Ouverture aux examinateurs privés agréés", "articles": [39], "risque": "Risque théorique de fraude aux examens pratiques privatisés.", "option": "Enregistrement vidéo embarqué obligatoire, audit aléatoire et retrait immédiat d'agrément + sanction pénale en cas de complaisance."},
]
