# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR), 10 souplesses et 3 risques résiduels — Code de la défense minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "DEF-01", "act": "32009L0081", "ref": "Dir. 2009/81/CE, art. 1er & 25", "titre": "Procédure négociée avec publication d'avis pour marchés de défense", "ancre": "procédure négociée", "articles": [12], "mots_code": ["2009/81/CE", "procédure négociée"]},
    {"id": "DEF-02", "act": "32009L0081", "ref": "Dir. 2009/81/CE, art. 2 & Art. 346 TFUE", "titre": "Sauvegarde des intérêts essentiels de sécurité nationale", "ancre": "intérêts essentiels de sécurité", "articles": [12], "mots_code": ["intérêts essentiels de sécurité", "346"]},
    {"id": "DEF-03", "act": "32009L0081", "ref": "Dir. 2009/81/CE, art. 28", "titre": "Procédure négociée sans publication en cas d'urgence opérationnelle", "ancre": "urgence", "articles": [12], "mots_code": ["urgence opérationnelle", "2009/81/CE"]},
    {"id": "DEF-04", "act": "32009L0043", "ref": "Dir. 2009/43/CE, art. 1er", "titre": "Transferts de produits liés à la défense au sein de l'Union", "ancre": "produits liés à la défense", "articles": [14], "mots_code": ["2009/43/CE", "produits liés à la défense"]},
    {"id": "DEF-05", "act": "32009L0043", "ref": "Dir. 2009/43/CE, art. 5", "titre": "Licences générales de transfert intra-UE", "ancre": "licences générales", "articles": [14], "mots_code": ["licences générales", "2009/43/CE"]},
    {"id": "DEF-06", "act": "32009L0043", "ref": "Dir. 2009/43/CE, art. 6", "titre": "Licences globales de transfert intra-UE", "ancre": "licences globales", "articles": [14], "mots_code": ["globales", "quinze jours"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-DEF-01", "titre": "Achats d'armement express : procédure négociée (2009/81), Art. 346 TFUE & contrats PME en 60j", "articles": [12, 13, 17], "impact": "Met fin aux cycles d'acquisition de 5 à 10 ans sur les drones, munitions et IA tactique."},
    {"id": "FLEX-DEF-02", "titre": "Fin de la discrimination bancaire/ESG publique contre la BITD française", "articles": [15], "impact": "Débloque l'accès au crédit et à l'assurance pour les 4 000 PME de défense."},
    {"id": "FLEX-DEF-03", "titre": "Économie de guerre : permis industriel unique en 3 mois pour usines de munitions/drones", "articles": [18, 24], "impact": "Montée en cadence industrielle rapide sans blocage bureaucratique."},
    {"id": "FLEX-DEF-04", "titre": "Licences générales/globales intra-UE en 15 jours (Dir. 2009/43/CE)", "articles": [14, 16], "impact": "Fluidité maximale des chaînes logistiques de défense européennes."},
    {"id": "FLEX-DEF-05", "titre": "Autonomie budgétaire des commandants de base/régiment & externalisation soutien", "articles": [19, 40, 41], "impact": "Fin de la hyper-centralisation paralysant les petits achats et réparations en base."},
    {"id": "FLEX-DEF-06", "titre": "Spécificité militaire protégée (CJUE C-742/19), soldes revalorisées & recrutement cyber/IA au prix du marché", "articles": [26, 27, 28], "impact": "Attractivité restaurée sur les spécialités critiques et préservation de la disponibilité opérationnelle."},
    {"id": "FLEX-DEF-07", "titre": "Réserve opérationnelle massive (30j, solde exonérée, incitation fiscale employeurs)", "articles": [31, 32], "impact": "Doublement rapide de la réserve opérationnelle sans conscription coûteuse."},
    {"id": "FLEX-DEF-08", "titre": "Reconversion libre des anciens militaires & cessions d'emprises réaffectées aux armées", "articles": [30, 42], "impact": "Financement direct de la modernisation et des logements militaires."},
    {"id": "FLEX-DEF-09", "titre": "Indemnisation immédiate des brevets privés mis au secret (Art. 17 DDHC)", "articles": [9, 20], "impact": "Sécurité juridique pour les startups duales travaillant avec les armées."},
    {"id": "FLEX-DEF-10", "titre": "Suppression des 3 conseils consultatifs théodules & open data coûts/délais programmes", "articles": [11, 39, 46], "impact": "Transparence devant le Parlement et recentrage sur les unités combattantes."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-DEF-01", "source": "CJUE C-742/19 (Ministrstvo za obrambo) — Temps de travail des militaires", "articles": [26], "risque": "La CJUE distingue les activités opérationnelles/d'entraînement (exclues de la directive 2003/88) des activités purement administratives courantes.", "option": "L'article 26 cible précisément les activités opérationnelles, d'entraînement, de garde et d'embarquement, en parfaite cohérence avec l'arrêt CJUE C-742/19."},
    {"id": "RISK-DEF-02", "source": "Commission européenne / Art. 346 TFUE — Recours aux achats directs souverains", "articles": [12], "risque": "La CJUE contrôle que l'art. 346 TFUE n'est pas invoqué pour des fournitures purement civiles (ex. bureaux, véhicules standards).", "option": "L'article 12 réserve l'art. 346 TFUE aux intérêts essentiels de sécurité (armement, munitions, dissuasion) et renvoie les achats courants au Code de la commande publique minimal (art. 52)."},
    {"id": "RISK-DEF-03", "source": "Traités internationaux sur les armes (TCA) — Exportations rapides hors UE", "articles": [16], "risque": "Les exportations d'armement restent soumises au Traité sur le commerce des armes et aux embargos ONU/UE.", "option": "L'article 16 raccourcit le délai administratif (30j) tout en maintenant expressément le respect des engagements internationaux de la France."},
]
