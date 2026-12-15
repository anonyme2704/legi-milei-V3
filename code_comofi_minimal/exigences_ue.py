# -*- coding: utf-8 -*-
"""
Matrice des 15 exigences UE ancrées verbatim dans les 6 actes CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code monétaire et financier (COMOFI) minimal (V1.0 — 60 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "CRD-01",
        "act": "32013L0036",
        "ref": "Dir. 2013/36/UE (CRD), art. 8 & 17",
        "titre": "Agrément des établissements de crédit et passeport européen",
        "ancre": "établissement de crédit",
        "articles": [13],
        "mots_code": ["établissement de crédit", "2013/36/UE"],
    },
    {
        "id": "CRD-02",
        "act": "32013L0036",
        "ref": "Dir. 2013/36/UE (CRD), art. 53",
        "titre": "Surveillance prudentielle et secret professionnel des superviseurs",
        "ancre": "secret professionnel",
        "articles": [13, 54],
        "mots_code": ["surveillance prudentielle", "secret professionnel"],
    },
    {
        "id": "MIF-01",
        "act": "32014L0065",
        "ref": "Dir. 2014/65/UE (MiFID II), art. 5",
        "titre": "Services d'investissement et marchés réglementés",
        "ancre": "services d'investissement",
        "articles": [25],
        "mots_code": ["services d'investissement", "2014/65/UE"],
    },
    {
        "id": "MIF-02",
        "act": "32014L0065",
        "ref": "Dir. 2014/65/UE (MiFID II), art. 27",
        "titre": "Obligation de meilleure exécution des ordres",
        "ancre": "meilleure exécution",
        "articles": [25],
        "mots_code": ["meilleure exécution"],
    },
    {
        "id": "DSP-01",
        "act": "32015L2366",
        "ref": "Dir. (UE) 2015/2366 (DSP2), art. 1er & 11",
        "titre": "Concurrence des établissements de paiement",
        "ancre": "services de paiement",
        "articles": [3],
        "mots_code": ["services de paiement", "2015/2366"],
    },
    {
        "id": "DSP-02",
        "act": "32015L2366",
        "ref": "Dir. (UE) 2015/2366 (DSP2), art. 66 & 67",
        "titre": "Open banking : initiation de paiement et information sur les comptes",
        "ancre": "initiation de paiement",
        "articles": [4],
        "mots_code": ["initiation de paiement", "information sur les comptes"],
    },
    {
        "id": "DSP-03",
        "act": "32015L2366",
        "ref": "Dir. (UE) 2015/2366 (DSP2), art. 73 & 97",
        "titre": "Authentification forte et remboursement des opérations non autorisées",
        "ancre": "authentification forte du client",
        "articles": [5],
        "mots_code": ["authentification forte du client", "non autorisée"],
    },
    {
        "id": "DEP-01",
        "act": "32014L0049",
        "ref": "Dir. 2014/49/UE (DGSD), art. 6",
        "titre": "Garantie harmonisée des dépôts à 100 000 EUR par déposant",
        "ancre": "100 000",
        "articles": [14],
        "mots_code": ["100 000 euros", "2014/49/UE"],
    },
    {
        "id": "DEP-02",
        "act": "32014L0049",
        "ref": "Dir. 2014/49/UE (DGSD), art. 8",
        "titre": "Délai maximal de remboursement de 7 jours ouvrables",
        "ancre": "sept jours ouvrables",
        "articles": [14],
        "mots_code": ["sept jours ouvrables"],
    },
    {
        "id": "MICA-01",
        "act": "32023R1114",
        "ref": "Règl. (UE) 2023/1114 (MiCA), art. 1er",
        "titre": "Régime européen unique des crypto-actifs (PSCA)",
        "ancre": "prestataires de services sur crypto-actifs",
        "articles": [29],
        "mots_code": ["prestataires de services sur crypto-actifs", "2023/1114"],
    },
    {
        "id": "MICA-02",
        "act": "32023R1114",
        "ref": "Règl. (UE) 2023/1114 (MiCA), art. 3",
        "titre": "Jetons de monnaie électronique et jetons se référant à un actif",
        "ancre": "jetons de monnaie électronique",
        "articles": [29],
        "mots_code": ["jetons de monnaie électronique"],
    },
    {
        "id": "MICA-03",
        "act": "32023R1114",
        "ref": "Règl. (UE) 2023/1114 (MiCA), cons. 22",
        "titre": "Exemption des protocoles entièrement décentralisés sans intermédiaire",
        "ancre": "entièrement décentralisée",
        "articles": [30],
        "mots_code": ["entièrement décentralisés", "auto-hébergé"],
    },
    {
        "id": "AMLR-01",
        "act": "32024R1624",
        "ref": "Règl. (UE) 2024/1624 (AMLR), art. 80",
        "titre": "Plafond européen unique de 10 000 € pour les paiements en espèces",
        "ancre": "10 000",
        "articles": [2],
        "mots_code": ["10 000 euros", "2024/1624"],
    },
    {
        "id": "AMLR-02",
        "act": "32024R1624",
        "ref": "Règl. (UE) 2024/1624 (AMLR), art. 20",
        "titre": "Vigilance à l'égard de la clientèle fondée sur les risques",
        "ancre": "vigilance à l'égard de la clientèle",
        "articles": [37],
        "mots_code": ["vigilance à l'égard de la clientèle", "2024/1624"],
    },
    {
        "id": "AMLR-03",
        "act": "32024R1624",
        "ref": "Règl. (UE) 2024/1624 (AMLR), art. 69",
        "titre": "Déclaration d'opérations suspectes auprès de la cellule de renseignement financier",
        "ancre": "cellule de renseignement financier",
        "articles": [37],
        "mots_code": ["cellule de renseignement financier", "TRACFIN"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-FIN-01",
        "titre": "Abrogation du plafond espèces à 1 000 € (alignement strict UE 10 000 €) & garantie du cash",
        "articles": [2, 12],
        "impact": "Rétablit la liberté d'usage des espèces jusqu'à 10 000 € (Règl. AMLR) et interdit toute suppression du cash par un euro numérique.",
    },
    {
        "id": "SP-FIN-02",
        "titre": "Abrogation du taux d'usure administratif & des normes contraignantes HCSF (35 % / 25 ans)",
        "articles": [17, 18],
        "impact": "Débloque le crédit immobilier et PME en remplaçant les plafonds bureaucratiques par la transparence TAEG et la prudence CRR.",
    },
    {
        "id": "SP-FIN-03",
        "titre": "Fin du monopole bancaire absolu sur le crédit aux entreprises",
        "articles": [16, 22],
        "impact": "Ouvre largement le financement des PME aux fonds de dette privée, au crowdfunding et aux prêts inter-entreprises sans limite.",
    },
    {
        "id": "SP-FIN-04",
        "titre": "Fin du monopole de centralisation du Livret A à la Caisse des Dépôts",
        "articles": [19, 57],
        "impact": "Liberté des taux d'épargne et concurrence bancaire sur la collecte, avec restitution ordonnée des encours sur 5 ans.",
    },
    {
        "id": "SP-FIN-05",
        "titre": "Crypto-actifs au strict plancher MiCA, fin du PSAN renforcé & garantie self-custody / DeFi",
        "articles": [29, 30, 33],
        "impact": "Fait de la France un hub crypto/blockchain compétitif sans surcouche nationale et protège l'auto-conservation.",
    },
    {
        "id": "SP-FIN-06",
        "titre": "Abrogation de la taxe française sur les transactions financières (TTF)",
        "articles": [31],
        "impact": "Supprime un impôt unilatéral qui pénalise la liquidité de la Bourse de Paris.",
    },
    {
        "id": "SP-FIN-07",
        "titre": "Interdiction de la débancarisation idéologique & protection du secret bancaire",
        "articles": [8, 38, 39, 40],
        "impact": "Protège les citoyens et entreprises contre les fermetures de comptes arbitraires et soumet tout gel d'avoirs au juge sous 48h.",
    },
    {
        "id": "SP-FIN-08",
        "titre": "Fin de l'adhésion payante obligatoire des IOBSP/CIF aux associations agréées",
        "articles": [20],
        "impact": "Supprime une rente corporatiste créée en 2021 ; le registre ORIAS unique suffit.",
    },
    {
        "id": "SP-FIN-09",
        "titre": "Rescrit ACPR/AMF en 30 jours (silence = accord) & fin de la doctrine contraignante",
        "articles": [48, 49, 53],
        "impact": "Donne une sécurité juridique immédiate aux fintechs et supprime l'inflation de positions/recommandations.",
    },
    {
        "id": "SP-FIN-10",
        "titre": "Filtrage des investissements étrangers recentré sur la seule défense/sécurité (30j tacite)",
        "articles": [41],
        "impact": "Attire les capitaux productifs en France tout en protégeant strictement les secteurs régaliens.",
    },
    {
        "id": "SP-FIN-11",
        "titre": "Contributions ACPR/AMF plafonnées aux coûts réels & principe ne bis in idem",
        "articles": [50, 51, 52],
        "impact": "Met fin au cumul disproportionné pénal/administratif et aux prélèvements hors loi de finances.",
    },
    {
        "id": "SP-FIN-12",
        "titre": "Compression historique du COMOFI (5 171 → 60 articles)",
        "articles": [58, 59],
        "impact": "Réduction de -98,84 % du volume normatif (-906 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-FIN-01",
        "source": "Financement du logement social & décentralisation du Livret A (Art. 19 & 57)",
        "articles": [19, 57],
        "risque": (
            "La fin de la centralisation obligatoire du Livret A à la Caisse des Dépôts réduit la ressource bonifiée dédiée aux bailleurs sociaux."
        ),
        "option": (
            "L'art. 57 étale la transition sur 5 ans pour sécuriser les prêts en cours ; tout financement public du logement très social relève de crédits transparents en loi de finances ou d'emprunts de marché."
        ),
    },
    {
        "id": "R-FIN-02",
        "source": "Abrogation du taux d'usure administratif (Art. 17)",
        "articles": [17],
        "risque": (
            "Crainte de crédits à la consommation à taux excessifs pour les ménages fragiles."
        ),
        "option": (
            "L'art. 17 maintient la transparence intégrale du TAEG et le contrôle judiciaire de l'abus de faiblesse / taux manifestement abusif (modèle britannique et allemand, sans blocage du crédit immobilier)."
        ),
    },
    {
        "id": "R-FIN-03",
        "source": "Abrogation de la TTF nationale (Art. 31)",
        "articles": [31],
        "risque": (
            "Perte de recette fiscale d'environ 1,8 Md€/an affectée notamment à l'aide au développement."
        ),
        "option": (
            "Largement compensée par l'attractivité de la place de Paris (IS/volumes de marché) et la fin des taxes affectées hors budget général (Art. 52)."
        ),
    },
    {
        "id": "R-FIN-04",
        "source": "Abrogation du plafond espèces à 1 000 € (Art. 2)",
        "articles": [2],
        "risque": (
            "Critique potentielle de Bercy sur le risque de fraude fiscale en espèces entre 1 000 € et 10 000 €."
        ),
        "option": (
            "Strictement conforme au règlement européen AMLR 2024/1624 (art. 80), qui a fixé 10 000 € comme standard harmonisé pour toute l'UE (comme en Allemagne et en Autriche)."
        ),
    },
    {
        "id": "R-FIN-05",
        "source": "Recentrage du filtrage IEF sur défense/sécurité (Art. 41)",
        "articles": [41],
        "risque": (
            "Sensibilité politique sur les rachats d'entreprises agroalimentaires ou technologiques par des fonds étrangers."
        ),
        "option": (
            "Les technologies critiques (IA, semi-conducteurs, défense, nucléaire) restent couvertes par la notion d'infrastructures critiques du règlement (UE) 2019/452."
        ),
    },
]
