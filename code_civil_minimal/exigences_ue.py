# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR), 10 souplesses et 3 risques résiduels — Code civil minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CIV-01", "act": "32012R0650", "ref": "Règl. (UE) n° 650/2012, art. 21 & 22", "titre": "Loi applicable aux successions transfrontalières (résidence habituelle ou choix de loi)", "ancre": "résidence habituelle", "articles": [49], "mots_code": ["650/2012", "résidence habituelle"]},
    {"id": "CIV-02", "act": "32012R0650", "ref": "Règl. (UE) n° 650/2012, art. 62", "titre": "Reconnaissance directe du certificat successoral européen", "ancre": "certificat successoral européen", "articles": [49], "mots_code": ["650/2012", "certificat successoral européen"]},
    {"id": "CIV-03", "act": "32019R1111", "ref": "Règl. (UE) 2019/1111 (Bruxelles II ter), art. 1er & 3", "titre": "Compétence et reconnaissance en matière matrimoniale", "ancre": "matière matrimoniale", "articles": [20], "mots_code": ["2019/1111", "matière matrimoniale"]},
    {"id": "CIV-04", "act": "32019R1111", "ref": "Règl. (UE) 2019/1111 (Bruxelles II ter), art. 7", "titre": "Reconnaissance et exécution des décisions de responsabilité parentale", "ancre": "responsabilité parentale", "articles": [20], "mots_code": ["2019/1111", "responsabilité parentale"]},
    {"id": "CIV-05", "act": "32008R0593", "ref": "Règl. (CE) n° 593/2008 (Rome I), art. 3", "titre": "Liberté de choix de la loi applicable aux contrats internationaux", "ancre": "liberté de choix", "articles": [65], "mots_code": ["593/2008", "liberté de choix"]},
    {"id": "CIV-06", "act": "32008R0593", "ref": "Règl. (CE) n° 593/2008 (Rome I), art. 1er", "titre": "Cadre européen des obligations contractuelles transfrontalières", "ancre": "obligations contractuelles", "articles": [65], "mots_code": ["593/2008", "obligations contractuelles"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CIV-01", "titre": "Liberté testamentaire étendue (réserve héréditaire réduite à 1/3 global, 2/3 libres)", "articles": [41, 42, 43], "impact": "Permet de transmettre librement une entreprise ou un patrimoine sans morcellement forcé (la réserve n'a pas valeur constitutionnelle, CC 2011-159 QPC)."},
    {"id": "FLEX-CIV-02", "titre": "Suppression de la révision judiciaire pour imprévision (sécurité absolue des contrats)", "articles": [56, 57], "impact": "Le contrat fait la loi des parties ; le juge ne peut plus réécrire unilatéralement un contrat commercial ou civil."},
    {"id": "FLEX-CIV-03", "titre": "Liberté totale des baux civils (fin de l'encadrement des loyers & expulsion rapide)", "articles": [77, 78, 79], "impact": "Relance massive de l'investissement locatif et fin de la pénurie de logements."},
    {"id": "FLEX-CIV-04", "titre": "Propriété privée sanctuarisée (Art. 17 DDHC) & expulsion des squats en 48h", "articles": [25, 26, 27], "impact": "Protection effective contre l'occupation illicite et les servitudes administratives abusives."},
    {"id": "FLEX-CIV-05", "titre": "Indivision débloquée (majorité des 2/3 pour vendre) & copropriété simplifiée", "articles": [31, 32, 33], "impact": "Met fin aux blocages perpétuels de biens familiaux et immeubles en indivision."},
    {"id": "FLEX-CIV-06", "titre": "Pacte successoral libre, fiducie ouverte aux particuliers & donation sécurisée", "articles": [36, 44, 46], "impact": "Outils patrimoniaux modernes comparables au trust anglo-saxon."},
    {"id": "FLEX-CIV-07", "titre": "Reconnaissance pleine de la signature électronique, de la blockchain et des contrats intelligents", "articles": [55, 62], "impact": "Zéro formalisme papier superflu pour les actes civils et commerciaux."},
    {"id": "FLEX-CIV-08", "titre": "Divorce par consentement mutuel simplifié & priorité au mandat de protection future", "articles": [13, 18, 22], "impact": "Désengorgement massif des tribunaux familiaux et tutelles."},
    {"id": "FLEX-CIV-09", "titre": "Sûretés modernes unifiées & registre numérique unique open data", "articles": [81, 82, 83], "impact": "Réduit le coût du crédit pour les ménages et les PME."},
    {"id": "FLEX-CIV-10", "titre": "Prescription civile unifiée à 5 ans (sécurité juridique)", "articles": [75], "impact": "Supprime le maquis des prescriptions spéciales contradictoires."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CIV-01", "source": "Art. 2 & 16 DDHC — Stabilité des contrats et successions en cours", "articles": [41, 77, 87], "risque": "Toute modification de la réserve héréditaire ou des baux ne peut remettre en cause les contrats en cours ni les successions déjà ouvertes.", "option": "L'article 87 garantit la non-rétroactivité intégrale : les nouveaux régimes s'appliquent uniquement aux contrats conclus et successions ouvertes après l'entrée en vigueur."},
    {"id": "RISK-CIV-02", "source": "Alinéa 10 Préambule 1946 & Art. 8 CEDH — Vie familiale et protection des enfants", "articles": [11, 16, 41], "risque": "L'assouplissement de la réserve héréditaire doit préserver l'obligation alimentaire envers les enfants mineurs ou en situation de handicap.", "option": "L'article 41 maintient une créance alimentaire prioritaire pour tout enfant mineur ou handicapé et une réserve plancher d'un tiers."},
    {"id": "RISK-CIV-03", "source": "Art. 17 DDHC — Expulsion des occupants sans droit ni titre & Art. 8 CEDH", "articles": [27, 79], "risque": "La CEDH impose un contrôle de proportionnalité sur l'expulsion du domicile d'un locataire de bonne foi, distinct d'un squatteur entré illégalement.", "option": "L'article 27 vise l'occupation sans droit ni titre (squat) et l'article 79 encadre la résiliation de bail pour impayé sous contrôle rapide du juge."},
]
