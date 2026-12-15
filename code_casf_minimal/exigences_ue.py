# -*- coding: utf-8 -*-
"""
Matrice des 8 exigences UE ancrées verbatim dans les 4 actes CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code de l'action sociale et des familles minimal (V1.0 — 55 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "CIR-01",
        "act": "32004L0038",
        "ref": "Dir. 2004/38/CE, art. 24 § 2",
        "titre": "Absence d'obligation d'assistance sociale pendant les 3 premiers mois de séjour UE",
        "ancre": "prestation d'assistance sociale",
        "articles": [6],
        "mots_code": ["2004/38/CE", "trois premiers mois"],
    },
    {
        "id": "CIR-02",
        "act": "32004L0038",
        "ref": "Dir. 2004/38/CE, art. 7 & 14",
        "titre": "Prévention d'une charge déraisonnable pour le système d'assistance sociale",
        "ancre": "charge déraisonnable pour le système d'assistance sociale",
        "articles": [6],
        "mots_code": ["charge déraisonnable", "assistance sociale"],
    },
    {
        "id": "RLD-01",
        "act": "32003L0109",
        "ref": "Dir. 2003/109/CE, art. 11 § 4",
        "titre": "Possibilité de limiter l'assistance sociale des résidents de longue durée aux prestations essentielles",
        "ancre": "prestations essentielles",
        "articles": [6],
        "mots_code": ["2003/109/CE", "prestations essentielles"],
    },
    {
        "id": "RLD-02",
        "act": "32003L0109",
        "ref": "Dir. 2003/109/CE, art. 11 § 1",
        "titre": "Statut des ressortissants de pays tiers résidents de longue durée",
        "ancre": "résident de longue durée",
        "articles": [6],
        "mots_code": ["résidents de longue durée"],
    },
    {
        "id": "ACC-01",
        "act": "32019L0882",
        "ref": "Dir. (UE) 2019/882 (European Accessibility Act), art. 1er",
        "titre": "Exigences d'accessibilité applicables aux produits et services",
        "ancre": "exigences en matière d'accessibilité",
        "articles": [27],
        "mots_code": ["2019/882", "accessibilité"],
    },
    {
        "id": "ACC-02",
        "act": "32019L0882",
        "ref": "Dir. (UE) 2019/882, art. 4 § 5",
        "titre": "Exemption intégrale des microentreprises fournissant des services",
        "ancre": "microentreprises",
        "articles": [27],
        "mots_code": ["microentreprises", "exemptées"],
    },
    {
        "id": "CAR-01",
        "act": "32024L2841",
        "ref": "Dir. (UE) 2024/2841, art. 1er",
        "titre": "Carte européenne du handicap (format physique et numérique gratuit)",
        "ancre": "carte européenne du handicap",
        "articles": [26],
        "mots_code": ["2024/2841", "carte européenne du handicap"],
    },
    {
        "id": "CAR-02",
        "act": "32024L2841",
        "ref": "Dir. (UE) 2024/2841, art. 1er",
        "titre": "Carte européenne de stationnement pour personnes handicapées",
        "ancre": "carte européenne de stationnement pour personnes en situation de handicap",
        "articles": [26],
        "mots_code": ["carte européenne de stationnement"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "FLEX-CASF-01",
        "titre": "Fusion des 14 minima sociaux en une Allocation sociale unique (ASU) plafonnée à 70 % du SMIC",
        "articles": [2, 3, 5],
        "impact": "Fin de l'empilement bureaucratique RSA/ASS/APL/prime d'activité et des trappes à inactivité à 100 %.",
    },
    {
        "id": "FLEX-CASF-02",
        "titre": "Conditionnalité effective de 15 à 20 h d'activité hebdomadaire pour les bénéficiaires valides",
        "articles": [4],
        "impact": "Accélération massive du retour à l'emploi et réduction de la dépense d'assistance chronique.",
    },
    {
        "id": "FLEX-CASF-03",
        "titre": "Activation des garde-fous UE anti-tourisme social (Dir. 2004/38 art. 24 & Dir. 2003/109 art. 11 § 4)",
        "articles": [6],
        "impact": "Condition de résidence régulière de 3 ans ou 12 mois d'activité professionnelle pour l'ASU (hors urgence vitale).",
    },
    {
        "id": "FLEX-CASF-04",
        "titre": "Transfert intégral du financement de l'ASU à l'État (libération des départements)",
        "articles": [7, 48],
        "impact": "Met fin à l'asphyxie budgétaire des conseils départementaux (Art. 72-2 Const.).",
    },
    {
        "id": "FLEX-CASF-05",
        "titre": "Liberté d'ouverture des crèches et micro-crèches sur déclaration + chèque garde universel",
        "articles": [14, 15, 16],
        "impact": "Fin de l'autorisation discrétionnaire PMI et du monopole PSU de la CAF ; résorption de la pénurie de 200 000 places.",
    },
    {
        "id": "FLEX-CASF-06",
        "titre": "Évaluation nationale unifiée et rapide de la minorité (15 jours) financée par l'État",
        "articles": [19],
        "impact": "Recentrer les moyens de l'ASE sur les mineurs réellement en danger et soulager les budgets départementaux.",
    },
    {
        "id": "FLEX-CASF-07",
        "titre": "Attribution à vie des droits handicap irréversibles & délai MDPH plafonné à 30 jours",
        "articles": [25, 28],
        "impact": "Fin des dossiers MDPH absurdes à renouveler tous les 2 ans et des attentes de 6 à 12 mois.",
    },
    {
        "id": "FLEX-CASF-08",
        "titre": "Exemption UE des microentreprises sur l'accessibilité (Dir. 2019/882 art. 4 § 5) & fin Ad'AP",
        "articles": [27],
        "impact": "Économies massives pour les TPE/commerçants de centre-ville sur le bâti ancien.",
    },
    {
        "id": "FLEX-CASF-09",
        "titre": "Fin du numerus clausus EHPAD (appels à projets ARS/Département) et liberté tarifaire transparente",
        "articles": [29, 30, 31, 32],
        "impact": "Création rapide de places grand âge, fin de la rente de rareté, concurrence par la qualité et contrôles inopinés renforcés.",
    },
    {
        "id": "FLEX-CASF-10",
        "titre": "Libéralisation de l'habitat inclusif, des colocations seniors et des services à la personne",
        "articles": [33, 34, 35],
        "impact": "Essor des solutions intermédiaires abordables entre domicile et EHPAD médicalisé.",
    },
    {
        "id": "FLEX-CASF-11",
        "titre": "Abrogation des CPOM, schémas départementaux et de l'agrément ministériel des conventions (L. 314-6)",
        "articles": [37, 44],
        "impact": "Autonomie de gestion et revalorisation libre des personnels soignants et éducatifs.",
    },
    {
        "id": "FLEX-CASF-12",
        "titre": "Dissolution des 7 comités théodules, du HCFEA/CNLE, des 5 rapports sans sanction & CCAS facultatifs",
        "articles": [11, 22, 42, 43],
        "impact": "Suppression des doublons administratifs et recentrage des budgets sur les bénéficiaires réels.",
    },
]

RISQUES_RESIDUELS: list[dict] = [
    {
        "id": "RISK-CASF-01",
        "source": "Conseil constitutionnel (CC 2023-863 DC, CC 90-274 DC) — Condition de résidence pour prestations sociales",
        "articles": [6],
        "risque": "Le Conseil constitutionnel censure les délais de carence jugés excessifs (ex. 5 ans pour des prestations familiales) s'ils privent des résidents réguliers stables de toute ressource.",
        "option": "La condition est calibrée à 3 ans de résidence régulière OU 12 mois d'activité professionnelle, avec préservation de l'hébergement d'urgence vitale, de la protection de l'enfance et des droits UE (Dir. 2004/38 & 2003/109).",
    },
    {
        "id": "RISK-CASF-02",
        "source": "Alinéa 11 Préambule 1946 — Plafonnement & conditionnalité de l'ASU",
        "articles": [3, 4],
        "risque": "Une suspension totale sans gradation pourrait être contestée au regard du droit à des moyens convenables d'existence pour les personnes réellement incapables de travailler.",
        "option": "L'article 4 exempte explicitement les personnes handicapées, malades ou parents isolés sans mode de garde, et prévoit une suspension progressive uniquement en cas de refus répété et injustifié.",
    },
    {
        "id": "RISK-CASF-03",
        "source": "Art. 72-2 Constitution — Transfert financier ASU & compensation départementale",
        "articles": [7, 19, 48],
        "risque": "Toute réorganisation de compétences entre État et départements nécessite une neutralité budgétaire claire en loi de finances.",
        "option": "Le transfert du financement de l'ASU et de l'évaluation MNA à l'État allège fortement les départements (sens favorable aux collectivités) et l'article 48 garantit la compensation intégrale des missions résiduelles.",
    },
    {
        "id": "RISK-CASF-04",
        "source": "Sécurité des enfants et personnes âgées — Passage de l'autorisation préalable à la déclaration",
        "articles": [14, 30, 32],
        "risque": "Critique politique possible sur un risque de dérive qualité dans certaines crèches ou EHPAD privés après suppression des autorisations préalables.",
        "option": "Compensation stricte par vérification obligatoire B2/FIJAIS, publication open data mensuelle des ratios d'encadrement et des inspections, contrôles inopinés renforcés et fermeture immédiate en cas de manquement grave (art. 31–32).",
    },
    {
        "id": "RISK-CASF-05",
        "source": "Convention ONU droits des personnes handicapées (CIDPH) — Accessibilité du bâti ancien",
        "articles": [27],
        "risque": "L'abrogation des agendas Ad'AP sur les petits commerces anciens pourrait susciter un débat associatif au titre de la CIDPH.",
        "option": "Le socle impératif UE (Dir. 2019/882 + Dir. 2024/2841) est intégralement garanti, l'exemption des microentreprises suit verbatim l'art. 4 § 5 de la directive, et l'accessibilité du bâti neuf demeure inchangée dans le Code de la construction minimal.",
    },
]
