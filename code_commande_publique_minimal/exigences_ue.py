# -*- coding: utf-8 -*-
"""
Matrice des 16 exigences UE ancrées verbatim dans les 6 directives CELLAR,
10 souplesses libérales activées, et 4 risques résiduels documentés
pour le Code de la commande publique minimal (V1.0 — 55 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "MP-01",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 18",
        "titre": "Principes de passation : égalité, non-discrimination, transparence",
        "ancre": "sur un pied d'égalité et sans discrimination",
        "articles": [1, 10],
        "mots_code": ["égalité de traitement", "transparence"],
    },
    {
        "id": "MP-02",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 4 & 5",
        "titre": "Seuils européens et interdiction du fractionnement",
        "ancre": "calcul de la valeur estimée",
        "articles": [12, 13],
        "mots_code": ["valeur estimée", "seuils européens"],
    },
    {
        "id": "MP-03",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 26 à 31",
        "titre": "Procédures formalisées (ouverte, restreinte, négociée, dialogue, innovation)",
        "ancre": "procédure ouverte",
        "articles": [15, 16, 17],
        "mots_code": ["procédure ouverte", "procédure restreinte", "partenariat d'innovation"],
    },
    {
        "id": "MP-04",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 42",
        "titre": "Spécifications techniques neutres et mention « ou équivalent »",
        "ancre": "spécifications techniques",
        "articles": [9],
        "mots_code": ["spécifications techniques", "ou équivalent"],
    },
    {
        "id": "MP-05",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 46",
        "titre": "Division en lots facultative (motivation simple si non-allotissement)",
        "ancre": "division des marchés en lots",
        "articles": [7],
        "mots_code": ["division des marchés en lots", "raisons principales"],
    },
    {
        "id": "MP-06",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 57 & 59",
        "titre": "Motifs d'exclusion, self-cleaning et DUME",
        "ancre": "document unique de marché européen",
        "articles": [19, 20, 21],
        "mots_code": ["document unique de marché européen", "motifs d'exclusion", "fiabilité"],
    },
    {
        "id": "MP-07",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 58",
        "titre": "Critères de sélection proportionnés (CA plafonné au double du marché)",
        "ancre": "critères de sélection",
        "articles": [22],
        "mots_code": ["double de la valeur estimée", "proportionnées"],
    },
    {
        "id": "MP-08",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 67",
        "titre": "Offre économiquement la plus avantageuse (prix unique autorisé)",
        "ancre": "offre économiquement la plus avantageuse",
        "articles": [8, 23],
        "mots_code": ["offre économiquement la plus avantageuse", "critère unique du prix"],
    },
    {
        "id": "MP-09",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 69 & 71",
        "titre": "Offres anormalement basses et transparence de la sous-traitance",
        "ancre": "offres anormalement basses",
        "articles": [24, 30],
        "mots_code": ["anormalement basses", "sous-traitants"],
    },
    {
        "id": "MP-10",
        "act": "32014L0024",
        "ref": "Dir. 2014/24/UE, art. 72 & 73",
        "titre": "Modifications en cours d'exécution (10%/15%/50%) et résiliation UE",
        "ancre": "modification de marchés en cours",
        "articles": [33, 34],
        "mots_code": ["50 %", "10 %", "15 %", "résilier"],
    },
    {
        "id": "SS-01",
        "act": "32014L0025",
        "ref": "Dir. 2014/25/UE, art. 4 & 77",
        "titre": "Entités adjudicatrices et systèmes de qualification (secteurs spéciaux)",
        "ancre": "entités adjudicatrices",
        "articles": [3, 37, 38],
        "mots_code": ["entités adjudicatrices", "système de qualification"],
    },
    {
        "id": "CONC-01",
        "act": "32014L0023",
        "ref": "Dir. 2014/23/UE, art. 5 & 30",
        "titre": "Concessions : transfert du risque d'exploitation et procédure libre",
        "ancre": "risque d'exploitation",
        "articles": [2, 39, 40],
        "mots_code": ["risque d'exploitation", "libre d'organiser"],
    },
    {
        "id": "CONC-02",
        "act": "32014L0023",
        "ref": "Dir. 2014/23/UE, art. 18, 43 & 44",
        "titre": "Durée des concessions (> 5 ans liée à l'amortissement) et modifications",
        "ancre": "durée de la concession",
        "articles": [41, 42],
        "mots_code": ["cinq ans", "amortisse les investissements"],
    },
    {
        "id": "DEF-01",
        "act": "32009L0081",
        "ref": "Dir. 2009/81/CE, art. 2, 22 & 23",
        "titre": "Marchés de défense et de sécurité (sécurité de l'information et d'approvisionnement)",
        "ancre": "sécurité d'approvisionnement",
        "articles": [43, 44],
        "mots_code": ["sécurité de l'information", "sécurité d'approvisionnement"],
    },
    {
        "id": "REC-01",
        "act": "32007L0066",
        "ref": "Dir. 2007/66/CE (mod. 89/665), art. 2 bis & 2 quinquies",
        "titre": "Délai de standstill (10/15 jours), référé précontractuel et absence d'effets",
        "ancre": "délai de suspension",
        "articles": [46, 47, 48],
        "mots_code": ["délai de suspension", "dix jours calendaires", "absence d'effets"],
    },
    {
        "id": "FACT-01",
        "act": "32014L0055",
        "ref": "Dir. 2014/55/UE, art. 7",
        "titre": "Facturation électronique norme européenne EN 16931",
        "ancre": "recevoir et de traiter",
        "articles": [31],
        "mots_code": ["recevoir et de traiter", "factures électroniques", "norme européenne"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-01",
        "titre": "Suppression des clauses écologiques/sociales obligatoires et SPASER (Climat 2021 / Industrie verte 2023)",
        "articles": [8, 23],
        "impact": "Rétablit le critère unique du prix autorisé par l'art. 67 dir. 2014/24/UE ; baisse immédiate des coûts d'achat public et réouverture aux PME.",
    },
    {
        "id": "SP-02",
        "titre": "Abrogation intégrale de la loi MOP (Livre IV CCP, ~130 articles)",
        "articles": [6],
        "impact": "Liberté totale du marché global (conception-réalisation) et fin du concours d'architecture obligatoire : chantiers plus rapides et moins coûteux.",
    },
    {
        "id": "SP-03",
        "titre": "Seuil de dispense relevé et unifié à 100 000 € HT (blindé CC 2020-807 DC)",
        "articles": [11, 14],
        "impact": "Dispense de publicité préalable jusqu'à 100 000 € HT (travaux, fournitures, services) contrebalancée par l'open data ex post obligatoire dès 25 000 € HT.",
    },
    {
        "id": "SP-04",
        "titre": "Fin de l'allotissement obligatoire par principe",
        "articles": [7],
        "impact": "Retour au strict art. 46 dir. 2014/24/UE : l'acheteur choisit librement lots ou marché unique et peut accepter des offres variables.",
    },
    {
        "id": "SP-05",
        "titre": "Suppression de la commission d'appel d'offres (CAO) obligatoire",
        "articles": [5],
        "impact": "Pleine libre administration locale (art. 72 Const.) : délégation directe à l'exécutif sans réunions collégiales imposées par l'État.",
    },
    {
        "id": "SP-06",
        "titre": "Fin des formulaires DC1/DC2/DC4 : DUME ou attestation d'une page",
        "articles": [19],
        "impact": "Divise par 5 le coût administratif de réponse aux appels d'offres pour les TPE/PME ; justificatifs fournis uniquement par le gagnant.",
    },
    {
        "id": "SP-07",
        "titre": "Fin des CCAG impératifs et du paiement direct bureaucratique dès 600 €",
        "articles": [29, 30],
        "impact": "Retour à la liberté contractuelle d'exécution tout en conservant le délai maximal UE de 30 jours et les intérêts moratoires automatiques.",
    },
    {
        "id": "SP-08",
        "titre": "Fin du monopole BOAMP sous les seuils UE",
        "articles": [11, 14],
        "impact": "Publication libre sur tout profil d'acheteur ouvert et gratuit sous les seuils européens.",
    },
    {
        "id": "SP-09",
        "titre": "Liberté de recourir à l'arbitrage et à la médiation",
        "articles": [36],
        "impact": "Désengorge les tribunaux administratifs et accélère le règlement des litiges financiers sur les grands chantiers.",
    },
    {
        "id": "SP-10",
        "titre": "Simplification radicale des concessions (fin des lourdeurs Sapin 1993)",
        "articles": [40, 41],
        "impact": "Retour au strict socle de la directive 2014/23/UE : procédure libre et durée proportionnée à l'amortissement des investissements.",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-CP-01",
        "source": "Conseil constitutionnel (déc. 2020-807 DC, art. 6 & 14 DDHC)",
        "articles": [11, 14],
        "risque": (
            "Le Conseil constitutionnel censure les dispenses de publicité sans plafond ni garde-fou. "
            "Le seuil de 100 000 € HT unifié pourrait être débattu pour les prestations de services."
        ),
        "option": (
            "Déjà blindé par un plafond fixe, l'interdiction du fractionnement (Art. 13), la règle de non-contractualisation systématique "
            "et la publication open data obligatoire dès 25 000 € HT (Art. 11). Un ajustement à 60 000 € HT pour les services reste possible en loi ordinaire."
        ),
    },
    {
        "id": "R-CP-02",
        "source": "Loi n° 75-1334 du 31 décembre 1975 (sous-traitance BTP)",
        "articles": [30],
        "risque": (
            "La suppression du paiement direct obligatoire dès 600 € peut inquiéter les petits sous-traitants du BTP sur leur trésorerie."
        ),
        "option": (
            "L'article 30 maintient la faculté contractuelle du paiement direct ; une coordination législative avec la loi de 1975 "
            "et le délai maximal de paiement de 30 jours (Art. 32) sécurisent la trésorerie."
        ),
    },
    {
        "id": "R-CP-03",
        "source": "Abrogation de la loi MOP (ex-Livre IV CCP)",
        "articles": [6],
        "risque": (
            "L'ouverture générale du marché global (conception-réalisation) et la fin du concours d'architecture obligatoire suscitent l'opposition corporative de l'Ordre des architectes."
        ),
        "option": (
            "100 % conforme à la directive 2014/24/UE (qui n'impose aucune séparation conception/réalisation) ; "
            "l'acheteur reste libre d'organiser un concours lorsqu'il le juge utile."
        ),
    },
    {
        "id": "R-CP-04",
        "source": "Directive 2014/24/UE art. 60 § 3 FR (coquille JOUE détectée par audit-droit-ue V4.1)",
        "articles": [20],
        "risque": (
            "La version française consolidée du JOUE renvoie encore par erreur à l'article 55 au lieu de l'article 57 pour les motifs d'exclusion."
        ),
        "option": (
            "L'article 20 corrige proprement ce renvoi vers l'article 57 (aligné sur les versions EN/DE et la jurisprudence CJUE)."
        ),
    },
]
