# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 8 souplesses et 3 risques résiduels — CG3P minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CG3P-01", "act": "32006L0123", "ref": "Dir. 2006/123/CE (Services), art. 12 § 1", "titre": "Sélection impartiale et transparente pour autorisations limitées sur domaine public", "ancre": "procédure de sélection", "articles": [14], "mots_code": ["2006/123/CE", "impartiale et transparente"]},
    {"id": "CG3P-02", "act": "32006L0123", "ref": "Dir. 2006/123/CE (Services), art. 12 § 2", "titre": "Absence de renouvellement automatique sur les occupations économiques limitées", "ancre": "renouvellement automatique", "articles": [14], "mots_code": ["renouvellement automatique", "2006/123/CE"]},
    {"id": "CG3P-03", "act": "32014L0023", "ref": "Dir. 2014/23/UE (Concessions), art. 1er & 3", "titre": "Attribution transparente des concessions emportant occupation domaniale", "ancre": "attribution de contrats de concession", "articles": [15], "mots_code": ["2014/23/UE", "concession"]},
    {"id": "CG3P-04", "act": "32014L0023", "ref": "Dir. 2014/23/UE, art. 3", "titre": "Principes d'égalité de traitement et de transparence", "ancre": "égalité de traitement", "articles": [15], "mots_code": ["égalité de traitement", "transparence"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CG3P-01", "titre": "Mise en vente obligatoire aux enchères au prix du marché des biens publics vacants > 18 mois", "articles": [2, 4, 37], "impact": "Mobilisation de milliards d'euros de patrimoine vacant pour désendetter l'État et créer des logements."},
    {"id": "FLEX-CG3P-02", "titre": "Recentrage du domaine public inaliénable aux seuls biens affectés au public ou au régalien", "articles": [3, 5], "impact": "Fin du gel des bureaux, casernes et friches administratives."},
    {"id": "FLEX-CG3P-03", "titre": "Droit de proposition privée/citoyenne sur tout bien public vacant en open data (réponse 60j)", "articles": [2, 7], "impact": "Transformation rapide des friches publiques en logements, commerces ou usines."},
    {"id": "FLEX-CG3P-04", "titre": "Fin de l'avis obligatoire des Domaines sous 500 000 € & préemption limitée à 1 mois", "articles": [6, 11], "impact": "Accélération massive des transactions immobilières locales."},
    {"id": "FLEX-CG3P-05", "titre": "Fin des rentes domaniales (plages, kiosques, ports) via Dir. 2006/123 art. 12 & Dir. 2014/23", "articles": [14, 15, 16], "impact": "Égalité d'accès pour les nouveaux entrepreneurs et justes recettes pour les contribuables."},
    {"id": "FLEX-CG3P-06", "titre": "Droits réels et baux emphytéotiques jusqu'à 70 ans hypothécables + indemnisation résiliation", "articles": [17, 18], "impact": "Attraction des capitaux privés sur le foncier public."},
    {"id": "FLEX-CG3P-07", "titre": "Terrasses commerciales en 15j (silence = accord) & permissions de voirie réseaux en 30j", "articles": [19, 20], "impact": "Soutien direct aux commerçants et au déploiement fibre/énergie."},
    {"id": "FLEX-CG3P-08", "titre": "Fin des logements de fonction de complaisance & évacuation rapide des squats publics en 48h", "articles": [24, 26, 31], "impact": "Exemplarité de l'État et protection effective du patrimoine des contribuables."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CG3P-01", "source": "Conseil constitutionnel (CC 86-207 DC) — Interdiction de cession à vil prix", "articles": [1, 4, 6], "risque": "Toute vente accélérée de biens publics à un prix inférieur à leur valeur réelle encourt la censure constitutionnelle.", "option": "Les articles 1, 4 et 6 imposent explicitement la vente aux enchères publiques transparentes au prix du marché, 100 % conforme à CC 86-207 DC."},
    {"id": "RISK-CG3P-02", "source": "CJUE Promoimpresa (C-458/14) — Occupations économiques du domaine public", "articles": [14], "risque": "Les renouvellements automatiques de concessions de plages ou emplacements commerciaux sont systématiquement condamnés par la CJUE.", "option": "L'article 14 applique directement l'art. 12 de la directive Services (sélection impartiale, zéro renouvellement automatique)."},
    {"id": "RISK-CG3P-03", "source": "Droits des occupants historiques — Logements de fonction et zone des 50 pas géométriques", "articles": [30, 31, 39], "risque": "Transition sociale nécessaire pour les occupants de bonne foi.", "option": "Continuité des titres en cours jusqu'à leur terme (art. 39) et régularisation accélérée en pleine propriété outre-mer (art. 30)."},
]
