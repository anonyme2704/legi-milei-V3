# -*- coding: utf-8 -*-
"""
Matrice des 15 exigences UE ancrées verbatim dans les 5 directives CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code unique des activités réglementées (Artisanat, Tourisme, Sport & Cinéma — V1.0, 55 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "SRV-01",
        "act": "32006L0123",
        "ref": "Dir. 2006/123/CE, art. 9 & 16",
        "titre": "Liberté d'établissement et libre prestation de services",
        "ancre": "raison impérieuse d'intérêt général",
        "articles": [1, 4],
        "mots_code": ["raison impérieuse d'intérêt général", "2006/123/CE"],
    },
    {
        "id": "SRV-02",
        "act": "32006L0123",
        "ref": "Dir. 2006/123/CE, art. 14 & 15",
        "titre": "Interdiction des tests de besoins économiques et tarifs imposés",
        "ancre": "besoin économique",
        "articles": [2, 40],
        "mots_code": ["besoin économique", "tarif minimal"],
    },
    {
        "id": "SRV-03",
        "act": "32006L0123",
        "ref": "Dir. 2006/123/CE, art. 6 & 13 § 4",
        "titre": "Guichet unique électronique et autorisation réputée octroyée (silence = accord)",
        "ancre": "autorisation est considérée comme octroyée",
        "articles": [3],
        "mots_code": ["guichet unique", "réputée octroyée"],
    },
    {
        "id": "SRV-04",
        "act": "32006L0123",
        "ref": "Dir. 2006/123/CE, art. 20 & 22",
        "titre": "Non-discrimination résidence/nationalité et information des destinataires",
        "ancre": "nationalité ou du lieu de résidence",
        "articles": [11, 12],
        "mots_code": ["nationalité ou le lieu de résidence", "conditions générales"],
    },
    {
        "id": "SRV-05",
        "act": "32006L0123",
        "ref": "Dir. 2006/123/CE, art. 24",
        "titre": "Suppression des interdictions totales de communications commerciales",
        "ancre": "communications commerciales",
        "articles": [7],
        "mots_code": ["communication commerciale", "publicité"],
    },
    {
        "id": "QUAL-01",
        "act": "32005L0036",
        "ref": "Dir. 2005/36/CE, art. 5",
        "titre": "Libre prestation de services temporaire et occasionnelle",
        "ancre": "temporaire et occasionnelle",
        "articles": [4, 27],
        "mots_code": ["temporaire ou occasionnelle", "2005/36/CE"],
    },
    {
        "id": "QUAL-02",
        "act": "32005L0036",
        "ref": "Dir. 2005/36/CE, art. 13 & 14",
        "titre": "Reconnaissance mutuelle des qualifications (stage d'adaptation ou épreuve d'aptitude)",
        "ancre": "stage d'adaptation",
        "articles": [5],
        "mots_code": ["stage d'adaptation", "épreuve d'aptitude"],
    },
    {
        "id": "PROP-01",
        "act": "32018L0958",
        "ref": "Dir. (UE) 2018/958, art. 4 & 7",
        "titre": "Évaluation préalable de proportionnalité avant toute réglementation de profession",
        "ancre": "contrôle de proportionnalité",
        "articles": [6],
        "mots_code": ["proportionnalité", "2018/958"],
    },
    {
        "id": "VOY-01",
        "act": "32015L2302",
        "ref": "Dir. (UE) 2015/2302, art. 5",
        "titre": "Voyages à forfait : information précontractuelle normalisée",
        "ancre": "voyages à forfait",
        "articles": [14],
        "mots_code": ["voyage à forfait", "formulaire d'information"],
    },
    {
        "id": "VOY-02",
        "act": "32015L2302",
        "ref": "Dir. (UE) 2015/2302, art. 12 & 13",
        "titre": "Résiliation sans frais (circonstances exceptionnelles et inévitables) et remboursement 14j",
        "ancre": "circonstances exceptionnelles et inévitables",
        "articles": [15],
        "mots_code": ["circonstances exceptionnelles et inévitables", "quatorze jours"],
    },
    {
        "id": "VOY-03",
        "act": "32015L2302",
        "ref": "Dir. (UE) 2015/2302, art. 17 & 19",
        "titre": "Protection contre l'insolvabilité (remboursement et rapatriement)",
        "ancre": "protection contre l'insolvabilité",
        "articles": [16],
        "mots_code": ["insolvabilité", "rapatriement"],
    },
    {
        "id": "SMA-01",
        "act": "32018L1808",
        "ref": "Dir. (UE) 2018/1808, art. 6 bis & 28 ter",
        "titre": "Protection des mineurs (signalétique, contrôle parental, plateformes vidéo)",
        "ancre": "protection des mineurs",
        "articles": [38],
        "mots_code": ["protection des mineurs", "contrôle parental"],
    },
    {
        "id": "SMA-02",
        "act": "32018L1808",
        "ref": "Dir. (UE) 2018/1808, art. 13 § 1",
        "titre": "Quota minimal de 30 % d'œuvres européennes en VOD (strict plancher UE)",
        "ancre": "au moins 30 % d'œuvres européennes",
        "articles": [39],
        "mots_code": ["30 % d'œuvres européennes", "mise en valeur"],
    },
    {
        "id": "SMA-03",
        "act": "32018L1808",
        "ref": "Dir. (UE) 2018/1808, art. 23",
        "titre": "Publicité télévisée au plafond UE de 20 % (fin des interdictions presse/édition/cinéma)",
        "ancre": "20 %",
        "articles": [42],
        "mots_code": ["20 %", "2018/1808"],
    },
    {
        "id": "SMA-04",
        "act": "32018L1808",
        "ref": "Dir. (UE) 2018/1808, art. 30",
        "titre": "Autorité nationale de régulation audiovisuelle indépendante et ERGA",
        "ancre": "indépendante",
        "articles": [44],
        "mots_code": ["indépendante", "ERGA"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-ACT-01",
        "titre": "Libéralisation des métiers artisanaux sans risque grave & fin des cotisations CMA obligatoires",
        "articles": [8, 9, 10],
        "impact": "Supprime les barrières de diplômes pour coiffure/esthétique/boulangerie et met fin à la taxe obligatoire pour frais de chambre de métiers.",
    },
    {
        "id": "SP-ACT-02",
        "titre": "Abrogation de la chronologie des médias et des quotas francophones/indépendants",
        "articles": [36, 39],
        "impact": "Liberté totale des fenêtres d'exploitation cinéma/VOD au strict plancher UE de 30 % d'œuvres européennes.",
    },
    {
        "id": "SP-ACT-03",
        "titre": "Suppression des taxes CNC (TSA, TV, VOD) et des obligations de financement 20-25 %",
        "articles": [37, 43, 45],
        "impact": "Supprime ~700 M€/an de prélèvements parafiscaux affectés hors budget de l'État et baisse mécaniquement le prix des places de cinéma et abonnements.",
    },
    {
        "id": "SP-ACT-04",
        "titre": "Abrogation du visa de censure préalable pour les adultes & fin de la CDACi",
        "articles": [38, 40, 41],
        "impact": "Rétablit la pleine liberté d'expression (art. 11 DDHC) et supprime le blocage administratif à l'ouverture de salles de cinéma.",
    },
    {
        "id": "SP-ACT-05",
        "titre": "Fin du monopole fédéral sportif unique (CJUE Superleague) et liberté des droits TV",
        "articles": [24, 25, 26],
        "impact": "Ouvre la concurrence entre ligues/compétitions et rend aux clubs la propriété pleine de leurs droits audiovisuels.",
    },
    {
        "id": "SP-ACT-06",
        "titre": "Fin du monopole BPJEPS/DEJEPS (hors haut risque) et du certificat médical obligatoire",
        "articles": [27, 28, 31],
        "impact": "Libère le coaching sportif/fitness, supprime des millions de consultations médicales inutiles et ouvre l'activité d'agent sportif.",
    },
    {
        "id": "SP-ACT-07",
        "titre": "Liberté de la location courte durée (fin de la loi Le Meur) et des licences III/IV",
        "articles": [17, 18, 19],
        "impact": "Supprime les plafonds arbitraires de nuitées et les licences contingentées de débits de boissons tout en protégeant strictement les mineurs.",
    },
    {
        "id": "SP-ACT-08",
        "titre": "Fin d'Atout France, du monopole ANCV (chèques-vacances) et de la taxe Buffet",
        "articles": [13, 16, 20, 33],
        "impact": "Supprime les monopoles parapublics et les taxes affectées sectorielles au profit de la concurrence.",
    },
    {
        "id": "SP-ACT-09",
        "titre": "Silence = accord en 30 jours et interdiction des tests de besoins économiques",
        "articles": [2, 3, 6],
        "impact": "Applique intégralement la directive Services 2006/123/CE contre le corporatisme réglementaire.",
    },
    {
        "id": "SP-ACT-10",
        "titre": "Dépénalisation des infractions purement administratives",
        "articles": [48],
        "impact": "Supprime la pénalisation des manquements formels (chronologie, visa, immatriculation) au profit du seul droit commun pénal.",
    },
    {
        "id": "SP-ACT-11",
        "titre": "Fin des interdictions nationales de publicité TV pour le cinéma, la presse et l'édition",
        "articles": [42],
        "impact": "Aligne la publicité télévisée sur le strict plafond UE (20 %) sans discrimination sectorielle française.",
    },
    {
        "id": "SP-ACT-12",
        "titre": "Fusion et abrogation de 4 codes entiers (5 019 articles → 55 articles)",
        "articles": [50, 54],
        "impact": "Réduction de -98,9 % du volume normatif sur quatre secteurs économiques majeurs.",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-ACT-01",
        "source": "Filière cinéma française & CNC (Art. 36, 37, 43)",
        "articles": [36, 37, 43],
        "risque": (
            "La suppression des taxes affectées CNC (~700 M€/an) et de la chronologie des médias transforme radicalement le financement du cinéma d'auteur français."
        ),
        "option": (
            "100 % conforme au droit UE (seul le quota VOD 30 % est imposé) et à l'art. 34 Const. ; le Parlement reste libre de voter une ligne budgétaire transparente en loi de finances pour le cinéma d'art et essai."
        ),
    },
    {
        "id": "R-ACT-02",
        "source": "Fédérations sportives & sport amateur (Art. 24, 25, 33)",
        "articles": [24, 25, 33],
        "risque": (
            "La fin du monopole fédéral et de la taxe Buffet modifie la redistribution des droits TV vers le sport amateur."
        ),
        "option": (
            "La jurisprudence CJUE (Superleague) condamne déjà les monopoles abusifs ; les collectivités (Art. 46) et le budget de l'État peuvent soutenir directement les infrastructures locales."
        ),
    },
    {
        "id": "R-ACT-03",
        "source": "Tensions locatives en zones très touristiques (Art. 17)",
        "articles": [17],
        "risque": (
            "La suppression des plafonds nationaux de nuitées (Airbnb / loi Le Meur) peut être contestée par certaines municipalités touristiques."
        ),
        "option": (
            "L'équilibre est assuré par le droit de propriété (Art. 17 DDHC), le règlement de copropriété contractuel et la libéralisation massive de la construction dans le Code Construction & Urbanisme minimal."
        ),
    },
    {
        "id": "R-ACT-04",
        "source": "Détenteurs actuels de licences IV de débits de boissons (Art. 18 & 52)",
        "articles": [18, 52],
        "risque": (
            "L'abrogation des licences IV contingentées fait disparaître la valeur patrimoniale de revente des licences achetées par les cafetiers actuels."
        ),
        "option": (
            "Prévoir en loi de finances un mécanisme transitoire d'amortissement fiscal exceptionnel ou d'indemnisation partielle pour les licences acquises à titre onéreux (sécurité art. 17 DDHC)."
        ),
    },
    {
        "id": "R-ACT-05",
        "source": "Liquidation des chambres consulaires & organismes dissous (Art. 9 & 53)",
        "articles": [9, 53],
        "risque": (
            "La transition statutaire des personnels des CMA, d'Atout France, de l'ANCV et du CNC nécessite un accompagnement social rigoureux."
        ),
        "option": (
            "L'art. 53 prévoit une transition ordonnée sur 12 mois dans le strict respect des droits acquis des salariés."
        ),
    },
]
