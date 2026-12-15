# -*- coding: utf-8 -*-
"""
Matrice des 14 exigences UE ancrées verbatim dans les 5 actes CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code de la sécurité sociale minimal (V1.0 — 60 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "COO-01",
        "act": "32004R0883",
        "ref": "Règl. (CE) n° 883/2004, art. 4 & 11",
        "titre": "Égalité de traitement et unicité de la législation applicable",
        "ancre": "législation d'un seul État membre",
        "articles": [5],
        "mots_code": ["883/2004", "égalité de traitement", "unicité"],
    },
    {
        "id": "COO-02",
        "act": "32004R0883",
        "ref": "Règl. (CE) n° 883/2004, art. 6",
        "titre": "Totalisation des périodes d'assurance accomplies dans plusieurs États membres",
        "ancre": "totalisation des périodes",
        "articles": [5],
        "mots_code": ["totalisation des périodes"],
    },
    {
        "id": "COO-03",
        "act": "32004R0883",
        "ref": "Règl. (CE) n° 883/2004, art. 7",
        "titre": "Levée des clauses de résidence (exportation des prestations en espèces)",
        "ancre": "levée des clauses de résidence",
        "articles": [5],
        "mots_code": ["levée des clauses de résidence", "prestations en espèces"],
    },
    {
        "id": "COO-04",
        "act": "32004R0883",
        "ref": "Règl. (CE) n° 883/2004, art. 19",
        "titre": "Soins médicalement nécessaires en séjour temporaire (CEAM)",
        "ancre": "nécessaires du point de vue médical",
        "articles": [6],
        "mots_code": ["médicalement nécessaires", "carte européenne d'assurance maladie"],
    },
    {
        "id": "SAN-01",
        "act": "32011L0024",
        "ref": "Dir. 2011/24/UE, art. 1er & 7",
        "titre": "Soins de santé transfrontaliers et remboursement au tarif national",
        "ancre": "soins de santé transfrontaliers",
        "articles": [16],
        "mots_code": ["2011/24/UE", "remboursement"],
    },
    {
        "id": "SAN-02",
        "act": "32011L0024",
        "ref": "Dir. 2011/24/UE, art. 8",
        "titre": "Autorisation préalable limitée aux hospitalisations d'au moins une nuit ou équipements lourds",
        "ancre": "au moins une nuit",
        "articles": [16],
        "mots_code": ["au moins une nuit", "autorisation préalable"],
    },
    {
        "id": "IORP-01",
        "act": "32016L2341",
        "ref": "Dir. (UE) 2016/2341 (IORP II), art. 1er & 11",
        "titre": "Institutions de retraite professionnelle (fonds de pension) transfrontalières",
        "ancre": "institutions de retraite professionnelle",
        "articles": [28],
        "mots_code": ["institutions de retraite professionnelle", "2016/2341"],
    },
    {
        "id": "IORP-02",
        "act": "32016L2341",
        "ref": "Dir. (UE) 2016/2341 (IORP II), art. 19",
        "titre": "Règle de placement selon le principe de la personne prudente",
        "ancre": "principe de prudence",
        "articles": [28],
        "mots_code": ["principe de la personne prudente"],
    },
    {
        "id": "IORP-03",
        "act": "32016L2341",
        "ref": "Dir. (UE) 2016/2341 (IORP II), art. 38",
        "titre": "Relevé annuel des droits à retraite",
        "ancre": "relevé des droits à retraite",
        "articles": [36],
        "mots_code": ["relevé", "capital retraite"],
    },
    {
        "id": "PEPP-01",
        "act": "32019R1238",
        "ref": "Règl. (UE) 2019/1238 (PEPP), art. 1er",
        "titre": "Produit paneuropéen d'épargne-retraite individuelle (PEPP)",
        "ancre": "produit paneuropéen d'épargne-retraite individuelle",
        "articles": [29],
        "mots_code": ["produit paneuropéen d'épargne-retraite individuelle", "2019/1238"],
    },
    {
        "id": "PEPP-02",
        "act": "32019R1238",
        "ref": "Règl. (UE) 2019/1238 (PEPP), art. 17 & 45",
        "titre": "Portabilité européenne et PEPP de base à frais plafonnés",
        "ancre": "PEPP de base",
        "articles": [29],
        "mots_code": ["PEPP de base", "portabilité"],
    },
    {
        "id": "EG-01",
        "act": "31979L0007",
        "ref": "Dir. 79/7/CEE, art. 4",
        "titre": "Égalité de traitement hommes/femmes (absence de discrimination directe ou indirecte)",
        "ancre": "toute discrimination fondée sur le sexe",
        "articles": [4],
        "mots_code": ["égalité de traitement", "79/7/CEE"],
    },
    {
        "id": "EG-02",
        "act": "31979L0007",
        "ref": "Dir. 79/7/CEE, art. 3",
        "titre": "Application aux régimes légaux (maladie, invalidité, vieillesse, AT-MP)",
        "ancre": "régimes légaux",
        "articles": [4],
        "mots_code": ["régimes légaux"],
    },
    {
        "id": "IORP-04",
        "act": "32016L2341",
        "ref": "Dir. (UE) 2016/2341, art. 19 § 5",
        "titre": "Interdiction d'imposer des quotas d'investissement en dette publique",
        "ancre": "investir",
        "articles": [28],
        "mots_code": ["dette publique"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-SECU-01",
        "titre": "Bascule progressive vers la capitalisation retraite + 100 % des droits acquis sanctuarisés",
        "articles": [24, 25, 26, 27, 31],
        "impact": "Compte individuel patrimonial et transmissible (fonds IORP II / PEPP) + socle répartition universel + transition financée de façon transparente.",
    },
    {
        "id": "SP-SECU-02",
        "titre": "Fin du monopole d'assurance maladie & de la double gestion Sécu + Mutuelle",
        "articles": [12, 13, 14, 15, 22],
        "impact": "Modèle suisse/néerlandais blindé Préambule 1946 (zéro sélection médicale, péréquation des risques, chèque santé modeste <= 8 % revenu) économisant ~7 Md€/an de frais de gestion.",
    },
    {
        "id": "SP-SECU-03",
        "titre": "Fermeture des 42 régimes spéciaux & égalité public/privé (carence 3 jours)",
        "articles": [2, 20],
        "impact": "1 € cotisé = mêmes droits pour tous ; délai de carence maladie unifié à 3 jours dans le public et le privé.",
    },
    {
        "id": "SP-SECU-04",
        "titre": "CSG salariale plafonnée à 6,6 %, fin du forfait social & bulletin de paie en 5 lignes",
        "articles": [35, 47, 52, 54],
        "impact": "Augmente immédiatement le salaire net et rend 100 % lisible le coût du travail.",
    },
    {
        "id": "SP-SECU-05",
        "titre": "Allocation unique de solidarité (travailler paie toujours plus) & fusion des 101 CAF",
        "articles": [38, 39, 42],
        "impact": "Fusionne RSA, Prime d'activité, APL et ASPA en un versement fiscal automatisé plafonné sous le revenu du travail.",
    },
    {
        "id": "SP-SECU-06",
        "titre": "Fusion URSSAF/DGFiP, rescrit social 30j, contrôle PME 3 mois & sursis de paiement",
        "articles": [48, 49, 50, 51, 53],
        "impact": "Met fin au double contrôle fiscal/social, aux appels provisionnels décalés des indépendants et aux CRA internes.",
    },
    {
        "id": "SP-SECU-07",
        "titre": "Ouverture à la concurrence de l'assurance AT-MP",
        "articles": [37],
        "impact": "Tarification réelle au risque incitant directement à la prévention des accidents du travail.",
    },
    {
        "id": "SP-SECU-08",
        "titre": "Liberté tarifaire/installation des médecins & égalité hôpital public / clinique privée",
        "articles": [17, 18, 19],
        "impact": "Lève les blocages conventionnels et accélère l'accès aux médicaments autorisés par l'EMA (délai strict 90 jours).",
    },
    {
        "id": "SP-SECU-09",
        "titre": "Cumul emploi-retraite 100 % libre & sortie libre en capital ou rente",
        "articles": [30, 32],
        "impact": "Permet aux seniors qui le souhaitent de travailler sans plafond ni pénalité tout en capitalisant.",
    },
    {
        "id": "SP-SECU-10",
        "titre": "Fin de la gestion paritaire opaque des caisses (CNAM/CNAV/CNAF/CPAM)",
        "articles": [9, 11],
        "impact": "Supprime des milliers de mandats paritaires et rend les comptes sociaux 100 % transparents en open data.",
    },
    {
        "id": "SP-SECU-11",
        "titre": "Aide médicale d'urgence ciblée & résidence régulière 2 ans pour aides non contributives",
        "articles": [7, 23, 45],
        "impact": "Maîtrise budgétaire transparente tout en respectant l'alinéa 11 du Préambule de 1946.",
    },
    {
        "id": "SP-SECU-12",
        "titre": "Compression historique du Code de la sécurité sociale (7 338 → 60 articles)",
        "articles": [59],
        "impact": "Réduction de -99,18 % du volume normatif (-1 164 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-SECU-01",
        "source": "Financement de la double génération (transition répartition → capitalisation, Art. 24 & 31)",
        "articles": [24, 31],
        "risque": (
            "Le maintien à 100 % des pensions en cours pendant la bascule des cotisations des actifs vers la capitalisation crée un besoin de financement transitoire de plusieurs dizaines de milliards d'euros par an."
        ),
        "option": (
            "L'art. 31 étale la bascule sur 15 ans par génération et crée un fonds de transition doté par cessions d'actifs publics, économies de gestion des 42 régimes et contribution transitoire plafonnée."
        ),
    },
    {
        "id": "R-SECU-02",
        "source": "Alinéa 11 du Préambule de 1946 — Contrôle du Conseil constitutionnel (Art. 1, 13, 14, 25)",
        "articles": [1, 13, 14, 25],
        "risque": (
            "Le Conseil constitutionnel vérifie que la fin du monopole public ne prive pas les personnes modestes ou malades d'une garantie effective de protection de la santé et de la vieillesse."
        ),
        "option": (
            "Blindé par 4 verrous : obligation d'assurance sans sélection médicale (Art. 13), péréquation des risques lourds (Art. 13), chèque santé plafonnant la prime à 8 % du revenu (Art. 14) et socle universel retraite (Art. 26)."
        ),
    },
    {
        "id": "R-SECU-03",
        "source": "Fermeture des 42 régimes spéciaux & Agirc-Arrco (Art. 2 & 33)",
        "articles": [2, 33],
        "risque": (
            "Forte mobilisation syndicale attendue dans les entreprises à statut et les caisses paritaires."
        ),
        "option": (
            "Clause du grand-père totale (Art. 24 & 57) : zéro perte sur les droits déjà acquis ; les réserves Agirc-Arrco sont cantonnées au paiement exclusif des points passés."
        ),
    },
    {
        "id": "R-SECU-04",
        "source": "Risque de marché sur les comptes retraite capitalisés (Art. 27–29)",
        "articles": [27, 28, 29],
        "risque": (
            "Une crise financière majeure à l'approche de la retraite pourrait réduire temporairement un portefeuille mal diversifié."
        ),
        "option": (
            "Le cadre européen IORP II (principe de la personne prudente) et PEPP (sécurisation automatique par cycle de vie / gestion pilotée à l'approche de la retraite) mitige structurellement ce risque."
        ),
    },
    {
        "id": "R-SECU-05",
        "source": "Transition des personnels CPAM / CAF / URSSAF / CARSAT (Art. 9, 42, 48, 58)",
        "articles": [9, 42, 48, 58],
        "risque": (
            "Réorganisation administrative majeure touchant plus de 140 000 agents de droit privé et public."
        ),
        "option": (
            "L'art. 58 prévoit une transition sur 24 mois avec garantie des droits acquis, reclassements vers les opérateurs privés concurrents et la DGFiP."
        ),
    },
]
