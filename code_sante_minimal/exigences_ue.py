# -*- coding: utf-8 -*-
"""
Matrice des 14 exigences UE ancrées verbatim dans les 5 actes CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code de la santé publique minimal (V1.0 — 60 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "MED-01",
        "act": "32001L0083",
        "ref": "Dir. 2001/83/CE, art. 6 & 28",
        "titre": "Autorisation de mise sur le marché (AMM) et reconnaissance mutuelle",
        "ancre": "autorisation de mise sur le marché",
        "articles": [36],
        "mots_code": ["autorisation de mise sur le marché", "2001/83/CE"],
    },
    {
        "id": "MED-02",
        "act": "32001L0083",
        "ref": "Dir. 2001/83/CE, art. 101",
        "titre": "Système européen de pharmacovigilance",
        "ancre": "pharmacovigilance",
        "articles": [37],
        "mots_code": ["pharmacovigilance", "2001/83/CE"],
    },
    {
        "id": "MED-03",
        "act": "32001L0083",
        "ref": "Dir. 2001/83/CE, art. 85 quater (vente en ligne)",
        "titre": "Vente à distance au public de médicaments sans ordonnance",
        "ancre": "prescription médicale",
        "articles": [39],
        "mots_code": ["prescription médicale", "vente à distance"],
    },
    {
        "id": "MDR-01",
        "act": "32017R0745",
        "ref": "Règl. (UE) 2017/745 (MDR), art. 1er & 20",
        "titre": "Dispositifs médicaux : marquage CE et évaluation clinique",
        "ancre": "dispositifs médicaux",
        "articles": [42, 48],
        "mots_code": ["dispositifs médicaux", "marquage CE", "2017/745"],
    },
    {
        "id": "MDR-02",
        "act": "32017R0745",
        "ref": "Règl. (UE) 2017/745 (MDR), art. 61 & 83",
        "titre": "Évaluation clinique et surveillance après commercialisation",
        "ancre": "surveillance après commercialisation",
        "articles": [42],
        "mots_code": ["évaluation clinique", "surveillance après commercialisation"],
    },
    {
        "id": "ESS-01",
        "act": "32014R0536",
        "ref": "Règl. (UE) n° 536/2014, art. 1er & 5",
        "titre": "Essais cliniques de médicaments à usage humain (portail unique UE)",
        "ancre": "essais cliniques",
        "articles": [43],
        "mots_code": ["essais cliniques", "536/2014"],
    },
    {
        "id": "ESS-02",
        "act": "32014R0536",
        "ref": "Règl. (UE) n° 536/2014, art. 6",
        "titre": "Délai maximal d'évaluation scientifique de 45 jours",
        "ancre": "quarante-cinq jours",
        "articles": [43],
        "mots_code": ["quarante-cinq jours"],
    },
    {
        "id": "DIP-01",
        "act": "32005L0036",
        "ref": "Dir. 2005/36/CE, art. 21",
        "titre": "Principe de reconnaissance automatique des diplômes médicaux UE",
        "ancre": "reconnaissance automatique",
        "articles": [14],
        "mots_code": ["reconnaissance automatique", "2005/36/CE"],
    },
    {
        "id": "DIP-02",
        "act": "32005L0036",
        "ref": "Dir. 2005/36/CE, art. 31",
        "titre": "Reconnaissance automatique des infirmiers responsables de soins généraux",
        "ancre": "infirmier responsable de soins généraux",
        "articles": [14],
        "mots_code": ["infirmier responsable de soins généraux"],
    },
    {
        "id": "DIP-03",
        "act": "32005L0036",
        "ref": "Dir. 2005/36/CE, art. 34 & 44",
        "titre": "Reconnaissance automatique des dentistes, sages-femmes et pharmaciens",
        "ancre": "praticien de l'art dentaire",
        "articles": [14],
        "mots_code": ["praticien de l'art dentaire", "sage-femme", "pharmacien"],
    },
    {
        "id": "MEN-01",
        "act": "32022R2371",
        "ref": "Règl. (UE) 2022/2371, art. 1er",
        "titre": "Coordination européenne face aux menaces transfrontières graves pour la santé",
        "ancre": "menaces transfrontières graves pour la santé",
        "articles": [4],
        "mots_code": ["menaces transfrontières graves pour la santé", "2022/2371"],
    },
    {
        "id": "MEN-02",
        "act": "32022R2371",
        "ref": "Règl. (UE) 2022/2371, art. 13",
        "titre": "Surveillance épidémiologique coordonnée",
        "ancre": "surveillance épidémiologique",
        "articles": [4],
        "mots_code": ["surveillance épidémiologique"],
    },
    {
        "id": "MED-04",
        "act": "32001L0083",
        "ref": "Dir. 2001/83/CE, art. 28",
        "titre": "Procédure décentralisée et reconnaissance mutuelle des médicaments",
        "ancre": "reconnaissance mutuelle",
        "articles": [36],
        "mots_code": ["reconnaissance mutuelle"],
    },
    {
        "id": "MDR-03",
        "act": "32017R0745",
        "ref": "Règl. (UE) 2017/745 (MDR), art. 20",
        "titre": "Libre circulation des dispositifs médicaux et optiques certifiés CE",
        "ancre": "marquage ce",
        "articles": [42, 48],
        "mots_code": ["marquage CE", "certifiées CE"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-SAN-01",
        "titre": "Abrogation intégrale du numerus clausus / apertus & procédure PADHUE en 60 jours",
        "articles": [13, 14, 15],
        "impact": "Met fin à la pénurie organisée de médecins en ouvrant la formation universitaire/privée accréditée et l'intégration rapide des praticiens diplômés.",
    },
    {
        "id": "SP-SAN-02",
        "titre": "Dissolution des ARS & fin des quotas de lits, IRM, scanners et blocs opératoires",
        "articles": [25, 26, 31],
        "impact": "Supprime la bureaucratie sanitaire régionale et libère l'investissement en équipements lourds, lits et EHPAD sous normes objectives de sécurité.",
    },
    {
        "id": "SP-SAN-03",
        "titre": "Autonomie complète des hôpitaux publics (recrutement & rémunération libres au mérite)",
        "articles": [27, 28, 33],
        "impact": "Rend le pouvoir de gestion aux hôpitaux et aux soignants, met fin aux GHT obligatoires et ouvre la permanence des soins aux cliniques.",
    },
    {
        "id": "SP-SAN-04",
        "titre": "Libéralisation des pharmacies (fin du seuil 2 500 hab., capital ouvert, OTC libre & en ligne)",
        "articles": [38, 39, 54],
        "impact": "Baisse du prix des médicaments sans ordonnance, développement de la pharmacie en ligne UE (art. 85 quater) et accompagnement fiscal transitoire des officines.",
    },
    {
        "id": "SP-SAN-05",
        "titre": "Délégation élargie d'actes aux paramédicaux & liberté totale de la télémédecine / IA",
        "articles": [17, 18],
        "impact": "Accès direct aux infirmiers IPA, pharmaciens, kinés et opticiens ; fin du plafond de 20 % de téléconsultation.",
    },
    {
        "id": "SP-SAN-06",
        "titre": "Verrou constitutionnel anti-confinement et anti-passe sanitaire (Art. 66 Const.)",
        "articles": [2, 4, 5],
        "impact": "Aucune mesure sanitaire privative de liberté par décret ; loi expresse limitée à 30 jours et contrôle immédiat du juge.",
    },
    {
        "id": "SP-SAN-07",
        "titre": "Fusion des 5 agences sanitaires (ANSM, HAS, SpF, ABM, INCa) en une Autorité unique",
        "articles": [49, 50, 58],
        "impact": "Met fin au mille-feuille des agences sanitaires et aux taxes affectées hors loi de finances.",
    },
    {
        "id": "SP-SAN-08",
        "titre": "Fin de l'affiliation obligatoire aux Ordres de santé & suppression de l'ANDPC",
        "articles": [19, 22, 46],
        "impact": "Supprime les cotisations ordinales forcées et les blocages corporatistes à l'information loyale et aux centres de santé.",
    },
    {
        "id": "SP-SAN-09",
        "titre": "Libéralisation des laboratoires de biologie médicale et des opticiens/audioprothésistes",
        "articles": [41, 48],
        "impact": "Supprime les quotas territoriaux en biologie (ISO 15189 suffit) et permet le renouvellement optique sur 5 ans.",
    },
    {
        "id": "SP-SAN-10",
        "titre": "Essais cliniques accélérés en 45 jours (CTIS) & accès précoce en 30 jours",
        "articles": [36, 37, 43],
        "impact": "Supprime les retards français dans la recherche biomédicale et l'accès aux thérapies innovantes.",
    },
    {
        "id": "SP-SAN-11",
        "titre": "Propriété du dossier médical numérique & open data qualité des hôpitaux",
        "articles": [3, 12, 29],
        "impact": "Donne au patient le contrôle total de ses données de santé et la transparence sur la qualité réelle des établissements.",
    },
    {
        "id": "SP-SAN-12",
        "titre": "Compression historique du Code de la santé publique (13 668 → 60 articles)",
        "articles": [55, 59],
        "impact": "Réduction de -99,56 % du volume normatif (-1 774 000+ mots supprimés — plus gros code français !).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-SAN-01",
        "source": "Officines pharmaceutiques existantes & fin du numerus clausus (Art. 38 & 54)",
        "articles": [38, 54],
        "risque": (
            "L'abrogation du seuil de 2 500 habitants et l'ouverture du capital déprécient la valeur patrimoniale des fonds de commerce achetés par les pharmaciens titulaires."
        ),
        "option": (
            "L'art. 54 prévoit expressément un amortissement fiscal exceptionnel transitoire en loi de finances (sécurité Art. 17 DDHC), et l'art. 38 maintient le monopole de responsabilité du pharmacien diplômé sur la dispensation."
        ),
    },
    {
        "id": "R-SAN-02",
        "source": "Déserts médicaux & liberté totale d'installation (Art. 16)",
        "articles": [16],
        "risque": (
            "Certains élus ruraux réclament une coercition à l'installation des médecins dans les zones sous-dotées."
        ),
        "option": (
            "La pénurie est résolue par l'offre et non par la contrainte : fin du numerus apertus (Art. 13), PADHUE 60j (Art. 15), délégation élargie paramédicaux (Art. 17) et télémédecine libre (Art. 18)."
        ),
    },
    {
        "id": "R-SAN-03",
        "source": "Contrôle de la sécurité des équipements lourds & cliniques (Art. 26)",
        "articles": [26, 29],
        "risque": (
            "Crainte d'une multiplication de centres non sécurisés ou d'actes redondants après la suppression des autorisations ARS."
        ),
        "option": (
            "L'art. 26 maintient intégralement les normes techniques objectives de sécurité médicale et radioprotection (Euratom), couplées à l'accréditation indépendante publiée en open data (Art. 29)."
        ),
    },
    {
        "id": "R-SAN-04",
        "source": "Vente de médicaments sans ordonnance hors pharmacie (Art. 39)",
        "articles": [39],
        "risque": (
            "Inquiétude sur le risque de mésusage (paracétamol, anti-inflammatoires) en vente libre."
        ),
        "option": (
            "L'art. 39 impose un espace dédié supervisé par un pharmacien diplômé (modèle italien/britannique) et maintient le strict monopole d'ordonnance pour tous les médicaments à risque."
        ),
    },
    {
        "id": "R-SAN-05",
        "source": "Dissolution des ARS & fusion des 5 agences sanitaires (Art. 25, 49, 58)",
        "articles": [25, 49, 58],
        "risque": (
            "Transition administrative complexe impliquant environ 12 000 agents des ARS et agences nationales."
        ),
        "option": (
            "L'art. 58 organise la transition sur 18 mois avec garantie intégrale des droits acquis des agents et redéploiement vers les fonctions cliniques et d'inspection."
        ),
    },
]
