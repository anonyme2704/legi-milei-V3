# -*- coding: utf-8 -*-
"""
Matrice des 14 exigences UE ancrées verbatim dans les 5 règlements CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code rural et de la pêche maritime (CRPM) minimal (V1.0 — 55 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "PAC-01",
        "act": "32021R2115",
        "ref": "Règl. (UE) 2021/2115, art. 1er & 12",
        "titre": "Plans stratégiques PAC et bonnes conditions agricoles et environnementales (BCAE)",
        "ancre": "bonnes conditions agricoles et environnementales",
        "articles": [12],
        "mots_code": ["bonnes conditions agricoles et environnementales", "2021/2115"],
    },
    {
        "id": "PAC-02",
        "act": "32021R2115",
        "ref": "Règl. (UE) 2021/2115, art. 16",
        "titre": "Paiements directs et soutien au développement rural",
        "ancre": "développement rural",
        "articles": [12, 19],
        "mots_code": ["développement rural", "aides directes"],
    },
    {
        "id": "PHY-01",
        "act": "32009R1107",
        "ref": "Règl. (CE) n° 1107/2009, art. 4",
        "titre": "Approbation scientifique des substances actives phytopharmaceutiques",
        "ancre": "produits phytopharmaceutiques",
        "articles": [14, 16],
        "mots_code": ["produits phytopharmaceutiques", "1107/2009"],
    },
    {
        "id": "PHY-02",
        "act": "32009R1107",
        "ref": "Règl. (CE) n° 1107/2009, art. 40",
        "titre": "Reconnaissance mutuelle des autorisations dans la même zone",
        "ancre": "reconnaissance mutuelle",
        "articles": [14],
        "mots_code": ["reconnaissance mutuelle", "même zone"],
    },
    {
        "id": "ALI-01",
        "act": "32002R0178",
        "ref": "Règl. (CE) n° 178/2002, art. 14",
        "titre": "Interdiction de mise sur le marché de denrées alimentaires dangereuses",
        "ancre": "denrée alimentaire",
        "articles": [24],
        "mots_code": ["denrée alimentaire", "178/2002"],
    },
    {
        "id": "ALI-02",
        "act": "32002R0178",
        "ref": "Règl. (CE) n° 178/2002, art. 18",
        "titre": "Traçabilité des denrées alimentaires et aliments pour animaux",
        "ancre": "traçabilité",
        "articles": [24],
        "mots_code": ["traçabilité", "alimentation animale"],
    },
    {
        "id": "ALI-03",
        "act": "32002R0178",
        "ref": "Règl. (CE) n° 178/2002, art. 22",
        "titre": "Autorité européenne de sécurité des aliments (EFSA)",
        "ancre": "Autorité européenne de sécurité des aliments",
        "articles": [14],
        "mots_code": ["Autorité européenne de sécurité des aliments"],
    },
    {
        "id": "SAN-01",
        "act": "32016R0429",
        "ref": "Règl. (UE) 2016/429, art. 1er",
        "titre": "Prévention et lutte contre les maladies animales transmissibles",
        "ancre": "maladies animales transmissibles",
        "articles": [26],
        "mots_code": ["maladies animales transmissibles", "2016/429"],
    },
    {
        "id": "SAN-02",
        "act": "32016R0429",
        "ref": "Règl. (UE) 2016/429, art. 108",
        "titre": "Identification et enregistrement des animaux d'élevage",
        "ancre": "d'identification et d'enregistrement",
        "articles": [27],
        "mots_code": ["identification et l'enregistrement", "2016/429"],
    },
    {
        "id": "SAN-03",
        "act": "32016R0429",
        "ref": "Règl. (UE) 2016/429, art. 46",
        "titre": "Vaccination préventive autorisée contre les épizooties",
        "ancre": "vaccination",
        "articles": [26],
        "mots_code": ["vaccination"],
    },
    {
        "id": "PCP-01",
        "act": "32013R1380",
        "ref": "Règl. (UE) n° 1380/2013, art. 2",
        "titre": "Politique commune de la pêche et rendement maximal durable (RMD)",
        "ancre": "rendement maximal durable",
        "articles": [35],
        "mots_code": ["rendement maximal durable", "1380/2013"],
    },
    {
        "id": "PCP-02",
        "act": "32013R1380",
        "ref": "Règl. (UE) n° 1380/2013, art. 15",
        "titre": "Obligation de débarquement des captures",
        "ancre": "obligation de débarquement",
        "articles": [35],
        "mots_code": ["obligation de débarquement"],
    },
    {
        "id": "PCP-03",
        "act": "32013R1380",
        "ref": "Règl. (UE) n° 1380/2013, art. 17",
        "titre": "Répartition transparente et objective des possibilités de pêche (quotas)",
        "ancre": "critères transparents et objectifs",
        "articles": [36],
        "mots_code": ["critères transparents et objectifs", "possibilités de pêche"],
    },
    {
        "id": "PCP-04",
        "act": "32013R1380",
        "ref": "Règl. (UE) n° 1380/2013, art. 21",
        "titre": "Concessions de pêche transférables",
        "ancre": "transférables",
        "articles": [36],
        "mots_code": ["transférer", "quotas de pêche"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-RUR-01",
        "titre": "Zéro surtransposition phyto : reconnaissance mutuelle EFSA & fin des interdictions isolées",
        "articles": [1, 14, 15, 16],
        "impact": "Met fin au handicap compétitif franco-français (interdictions sans solution, séparation vente/conseil, CEPP, taxe pollutions diffuses).",
    },
    {
        "id": "SP-RUR-02",
        "titre": "Abrogation du droit de préemption SAFER & du contrôle des structures (loi Sempastous)",
        "articles": [2, 3],
        "impact": "Rétablit le plein droit de propriété foncière (Art. 17 DDHC) et supprime les CDOA et autorisations préalables d'exploiter.",
    },
    {
        "id": "SP-RUR-03",
        "titre": "Liberté contractuelle des nouveaux baux ruraux & sociétés agricoles",
        "articles": [4, 5, 52],
        "impact": "Libère le foncier locatif et l'investissement tout en préservant intégralement les baux ruraux en cours (non-rétroactivité).",
    },
    {
        "id": "SP-RUR-04",
        "titre": "PAC au strict plancher BCAE UE, versement accéléré et droit à l'erreur",
        "articles": [12, 13],
        "impact": "Supprime les surcouches françaises sur les haies/jachères et met fin aux pénalités pour erreur déclarative de bonne foi.",
    },
    {
        "id": "SP-RUR-05",
        "titre": "Fin de la taxe obligatoire aux Chambres d'agriculture, CVO & comités des pêches",
        "articles": [30, 40, 44, 47],
        "impact": "Supprime des centaines de millions d'euros de taxes affectées et cotisations forcées hors loi de finances (Art. 14 DDHC & Art. 34 Const.).",
    },
    {
        "id": "SP-RUR-06",
        "titre": "Abrogation des surcouches Egalim (SRP+10, promos, quotas cantines)",
        "articles": [29, 34],
        "impact": "Rend aux producteurs, transformateurs et communes leur liberté commerciale et fait baisser l'inflation alimentaire.",
    },
    {
        "id": "SP-RUR-07",
        "titre": "Dissolution de FranceAgriMer & Agence Bio ; opérateur payeur unique PAC",
        "articles": [45, 53],
        "impact": "Supprime les doublons administratifs et recentre les moyens sur le paiement rapide aux agriculteurs.",
    },
    {
        "id": "SP-RUR-08",
        "titre": "Quotas de pêche transférables, fin du passage obligatoire en criée & concessions 35 ans",
        "articles": [36, 38, 39],
        "impact": "Sécurise la rentabilité des armateurs et conchyliculteurs français.",
    },
    {
        "id": "SP-RUR-09",
        "titre": "Indemnisation intégrale des abattages sanitaires & liberté des médicaments vétérinaires sans ordonnance",
        "articles": [26, 28],
        "impact": "Protège la trésorerie des éleveurs face aux épizooties et ouvre la concurrence vétérinaire.",
    },
    {
        "id": "SP-RUR-10",
        "titre": "Liberté de la sylviculture privée (< 100 ha) et de la vente directe",
        "articles": [7, 9],
        "impact": "Supprime les plans simples de gestion obligatoires pour les petites forêts privées.",
    },
    {
        "id": "SP-RUR-11",
        "titre": "Ouverture à la concurrence de la protection sociale complémentaire agricole",
        "articles": [46],
        "impact": "Met fin au monopole de fait en santé/prévoyance complémentaire agricole.",
    },
    {
        "id": "SP-RUR-12",
        "titre": "Compression historique du Code rural et de la pêche maritime (9 736 → 55 articles)",
        "articles": [51, 54],
        "impact": "Réduction de -99,44 % du volume normatif (-1 227 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-RUR-01",
        "source": "Foncier agricole & fin de la SAFER (Art. 2 & 3)",
        "articles": [2, 3],
        "risque": (
            "La suppression de la préemption SAFER et du contrôle des structures peut susciter la crainte d'une concentration foncière au profit de grands fonds d'investissement."
        ),
        "option": (
            "L'ouverture du foncier facilite l'installation des jeunes et la capitalisation des exploitations ; le droit fiscal (LFI) peut cibler des incitations à la transmission familiale sans bloquer la propriété (Art. 17 DDHC)."
        ),
    },
    {
        "id": "R-RUR-02",
        "source": "Alignement phyto EFSA & Charte de l'environnement (Art. 14)",
        "articles": [14],
        "risque": (
            "Des associations peuvent attaquer la levée d'interdictions nationales de pesticides sur le fondement de la Charte de l'environnement (Art. 5 précaution)."
        ),
        "option": (
            "Le règlement (CE) 1107/2009 et l'évaluation scientifique rigoureuse de l'EFSA constituent le standard européen le plus strict au monde, garantissant pleinement l'exigence constitutionnelle de protection de la santé."
        ),
    },
    {
        "id": "R-RUR-03",
        "source": "Fin des CVO interprofessionnelles et Chambres d'agriculture (Art. 30 & 44)",
        "articles": [30, 44],
        "risque": (
            "Réduction des budgets collectifs de promotion générique et de recherche appliquée financés par les CVO et la taxe additionnelle foncière."
        ),
        "option": (
            "Les filières performantes financent volontairement leurs instituts techniques par cotisation contractuelle, et les missions d'intérêt général peuvent être financées en LFI."
        ),
    },
    {
        "id": "R-RUR-04",
        "source": "Quotas de pêche transférables (Art. 36)",
        "articles": [36],
        "risque": (
            "La transférabilité des quotas peut inquiéter la petite pêche côtière artisanale face aux grands armements."
        ),
        "option": (
            "Autorisée expressément par l'art. 21 du règlement PCP 1380/2013 ; un plafond de concentration par armement peut être fixé si le Parlement le souhaite."
        ),
    },
    {
        "id": "R-RUR-05",
        "source": "Abrogation des baux ruraux encadrés pour l'avenir (Art. 4 & 52)",
        "articles": [4, 52],
        "risque": (
            "Inquiétude des fermiers sur la stabilité à long terme de leurs investissements."
        ),
        "option": (
            "L'art. 52 garantit 100 % de non-rétroactivité sur tous les baux en cours, et l'art. 4 laisse les parties totalement libres de conclure des baux de 9, 18 ou 25 ans."
        ),
    },
]
