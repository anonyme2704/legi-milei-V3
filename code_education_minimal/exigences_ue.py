# -*- coding: utf-8 -*-
"""
Matrice des 9 exigences UE ancrées verbatim dans les 3 actes CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code de l'éducation minimal (V1.0 — 55 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "ERA-01",
        "act": "32021R0817",
        "ref": "Règl. (UE) 2021/817 (Erasmus+), art. 1er & 4",
        "titre": "Programme Erasmus+ : mobilité des étudiants et reconnaissance des apprentissages",
        "ancre": "mobilité à des fins d'éducation et de formation",
        "articles": [28],
        "mots_code": ["2021/817", "Erasmus+"],
    },
    {
        "id": "ERA-02",
        "act": "32021R0817",
        "ref": "Règl. (UE) 2021/817 (Erasmus+), cons. 15",
        "titre": "Reconnaissance automatique des qualifications et périodes d'études à l'étranger",
        "ancre": "transfert de crédits",
        "articles": [28],
        "mots_code": ["reconnaissance automatique", "ECTS"],
    },
    {
        "id": "ERA-03",
        "act": "32021R0817",
        "ref": "Règl. (UE) 2021/817 (Erasmus+), art. 2",
        "titre": "Système européen de transfert et d'accumulation de crédits (ECTS)",
        "ancre": "enseignement supérieur",
        "articles": [28],
        "mots_code": ["enseignement supérieur", "crédits"],
    },
    {
        "id": "ETU-01",
        "act": "32016L0801",
        "ref": "Dir. (UE) 2016/801, art. 1er",
        "titre": "Conditions d'entrée et de séjour des chercheurs et étudiants de pays tiers",
        "ancre": "chercheurs",
        "articles": [29],
        "mots_code": ["chercheurs", "2016/801"],
    },
    {
        "id": "ETU-02",
        "act": "32016L0801",
        "ref": "Dir. (UE) 2016/801, art. 10",
        "titre": "Convention d'accueil pour les chercheurs internationaux",
        "ancre": "convention d'accueil",
        "articles": [29],
        "mots_code": ["convention d'accueil"],
    },
    {
        "id": "ETU-03",
        "act": "32016L0801",
        "ref": "Dir. (UE) 2016/801, art. 25",
        "titre": "Séjour après diplôme pour recherche d'emploi ou création d'entreprise",
        "ancre": "création d'entreprise",
        "articles": [29],
        "mots_code": ["création d'entreprise", "recherche d'emploi"],
    },
    {
        "id": "QUA-01",
        "act": "32005L0036",
        "ref": "Dir. 2005/36/CE, art. 11",
        "titre": "Niveaux de qualification de l'enseignement supérieur UE",
        "ancre": "niveaux de qualification",
        "articles": [30],
        "mots_code": ["niveaux de qualification", "2005/36/CE"],
    },
    {
        "id": "QUA-02",
        "act": "32005L0036",
        "ref": "Dir. 2005/36/CE, art. 13",
        "titre": "Reconnaissance des titres de formation délivrés dans un autre État membre",
        "ancre": "titres de formation",
        "articles": [30],
        "mots_code": ["titres de formation"],
    },
    {
        "id": "ETU-04",
        "act": "32016L0801",
        "ref": "Dir. (UE) 2016/801, art. 27",
        "titre": "Mobilité intra-européenne des étudiants et chercheurs",
        "ancre": "mobilité",
        "articles": [29],
        "mots_code": ["mobilité intra-européenne"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-EDU-01",
        "titre": "Chèque éducation universel (l'argent suit l'élève) & abrogation de la carte scolaire",
        "articles": [1, 2, 3, 7],
        "impact": "Donne à toutes les familles — y compris modestes — le libre choix réel entre école publique autonome et école privée accréditée (conforme Préambule 1946 + CC 77-87 DC).",
    },
    {
        "id": "SP-EDU-02",
        "titre": "Autonomie complète des écoles, collèges et lycées & recrutement direct des professeurs",
        "articles": [13, 14, 15, 18],
        "impact": "Abroge l'algorithme national de mutations, réaffecte les économies bureaucratiques vers la paie des enseignants et restaure l'autorité disciplinaire.",
    },
    {
        "id": "SP-EDU-03",
        "titre": "Liberté de l'instruction en famille (déclaration simple) & fin de la loi Gatel",
        "articles": [4, 5, 6],
        "impact": "Rétablit la pleine liberté constitutionnelle d'enseignement (PFRLR) sur simple déclaration et contrôle bienveillant.",
    },
    {
        "id": "SP-EDU-04",
        "titre": "Savoirs fondamentaux, examens nationaux exigeants & open data complet des écoles",
        "articles": [10, 11, 16, 17],
        "impact": "Recentré sur lire/écrire/compter/sciences, 25 % d'initiative locale et publication transparente des résultats de chaque école.",
    },
    {
        "id": "SP-EDU-05",
        "titre": "Autonomie totale des universités, sélection libre & abrogation du monopole Parcoursup",
        "articles": [25, 26, 31, 32],
        "impact": "Met fin au tirage au sort/Parcoursup unique, dissout le HCERES et supprime le filtre corporatiste du CNU.",
    },
    {
        "id": "SP-EDU-06",
        "titre": "Frais universitaires modulés, gratuité boursiers & prêts contingents au revenu (CC 2019-809 QPC)",
        "articles": [27, 34, 35],
        "impact": "Finance l'excellence des universités tout en garantissant l'accès gratuit aux boursiers et le remboursement uniquement en cas de succès salarial.",
    },
    {
        "id": "SP-EDU-07",
        "titre": "Suppression de la tutelle des 30 rectorats & dissolution Canopé/ONISEP/INSPE/CNED monopole",
        "articles": [21, 23, 41, 45, 46, 47],
        "impact": "Redirige des milliards d'euros de gestion administrative centrale directement vers les classes et les enseignants.",
    },
    {
        "id": "SP-EDU-08",
        "titre": "Apprentissage libre dès 14–15 ans, fin de Qualiopi & dissolution de France Compétences/OPCO",
        "articles": [38, 39, 40, 43],
        "impact": "Libère les écoles d'entreprises et les CFA et supprime les taxes affectées aux OPCO.",
    },
    {
        "id": "SP-EDU-09",
        "titre": "Majoration directe du chèque éducation pour les enfants en situation de handicap",
        "articles": [8],
        "impact": "Permet le recrutement immédiat d'accompagnants par l'établissement sans attendre des mois de dossiers MDPH/rectorat.",
    },
    {
        "id": "SP-EDU-10",
        "titre": "Liberté de valorisation des brevets universitaires (fin des SATT obligatoires)",
        "articles": [33],
        "impact": "Accélère la création de startups deeptech issues des laboratoires français.",
    },
    {
        "id": "SP-EDU-11",
        "titre": "Fin de la CVEC & open data de l'insertion professionnelle par filière",
        "articles": [35, 37],
        "impact": "Supprime une taxe étudiante affectée et éclaire les choix d'orientation par les salaires et taux d'emploi réels.",
    },
    {
        "id": "SP-EDU-12",
        "titre": "Compression historique du Code de l'éducation (5 017 → 55 articles)",
        "articles": [54],
        "impact": "Réduction de -98,90 % du volume normatif (-641 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-EDU-01",
        "source": "Alinéa 13 Préambule 1946 — Chèque éducation & gratuité du public (Art. 1 & 2)",
        "articles": [1, 2],
        "risque": (
            "Le Conseil constitutionnel vérifie que le chèque éducation ne compromet pas l'existence et la gratuité d'un enseignement public laïque accessible sur tout le territoire."
        ),
        "option": (
            "100 % blindé par l'art. 1 (maintien de l'enseignement public gratuit et laïque autonome) et par la jurisprudence Debré (CC 77-87 DC) autorisant le financement public de l'enseignement privé accrédité."
        ),
    },
    {
        "id": "R-EDU-02",
        "source": "Frais d'inscription modulés à l'université (CC 2019-809 QPC — Art. 27)",
        "articles": [27],
        "risque": (
            "Dans sa décision 2019-809 QPC, le Conseil constitutionnel a exigé que les droits d'inscription dans le supérieur public restent « modiques » ou accompagnés d'aides garantissant l'égal accès."
        ),
        "option": (
            "L'art. 27 garantit la gratuité intégrale pour les boursiers et un prêt garanti à remboursement contingent au revenu futur ; un plafond national modulable peut être voté en loi de finances pour écarter tout risque de censure."
        ),
    },
    {
        "id": "R-EDU-03",
        "source": "Ségrégation scolaire potentielle après abrogation de la carte scolaire (Art. 3)",
        "articles": [2, 3],
        "risque": (
            "Crainte d'une concentration des meilleurs élèves dans les établissements les plus attractifs."
        ),
        "option": (
            "Contrebalancé par la majoration sociale du chèque éducation (Art. 2) qui rend les élèves modestes financièrement attractifs pour toutes les écoles, et par l'autonomie des écoles publiques en quartiers populaires."
        ),
    },
    {
        "id": "R-EDU-04",
        "source": "Recentrage des 30 rectorats & transition des personnels administratifs (Art. 46 & 53)",
        "articles": [46, 53],
        "risque": (
            "Réorganisation majeure touchant les services administratifs déconcentrés de l'Éducation nationale."
        ),
        "option": (
            "Déploiement sur deux rentrées scolaires (24 mois, Art. 53) avec redéploiement vers les établissements autonomes et respect intégral des droits acquis."
        ),
    },
    {
        "id": "R-EDU-05",
        "source": "Contrôle des dérives séparatistes dans les écoles privées ou IEF (Art. 5 & 6)",
        "articles": [5, 6],
        "risque": (
            "Inquiétude sur d'éventuelles écoles hors contrat ou familles ne respectant pas les valeurs républicaines."
        ),
        "option": (
            "L'art. 5 maintient le contrôle pédagogique annuel de l'acquisition des savoirs, et l'art. 6 maintient la vérification du casier B2 et la faculté d'opposition/fermeture pour atteinte à l'ordre public sous contrôle du juge."
        ),
    },
]
