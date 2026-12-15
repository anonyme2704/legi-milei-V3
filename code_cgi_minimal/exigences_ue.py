# -*- coding: utf-8 -*-
"""
Matrice des 15 exigences UE ancrées verbatim dans les 5 directives CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code général des impôts & procédures fiscales minimal (V1.0 — 60 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "TVA-01",
        "act": "32006L0112",
        "ref": "Dir. 2006/112/CE, art. 1er, 2 & 9",
        "titre": "Champ d'application de la TVA (livraisons de biens, prestations de services)",
        "ancre": "livraisons de biens",
        "articles": [25],
        "mots_code": ["livraisons de biens", "prestations de services", "2006/112/CE"],
    },
    {
        "id": "TVA-02",
        "act": "32006L0112",
        "ref": "Dir. 2006/112/CE, art. 97",
        "titre": "Plancher du taux normal de TVA (au moins 15 %)",
        "ancre": "15 %",
        "articles": [26],
        "mots_code": ["taux normal", "15 %"],
    },
    {
        "id": "TVA-03",
        "act": "32006L0112",
        "ref": "Dir. 2006/112/CE, art. 132, 135 & 146",
        "titre": "Exonérations harmonisées (médical, assurance, financier, exportations)",
        "ancre": "opérations d'assurance et de réassurance",
        "articles": [29],
        "mots_code": ["opérations d'assurance et de réassurance", "exportations"],
    },
    {
        "id": "TVA-04",
        "act": "32006L0112",
        "ref": "Dir. 2006/112/CE, art. 168 & 183",
        "titre": "Droit à déduction de la TVA d'amont et remboursement",
        "ancre": "droit à déduction",
        "articles": [28],
        "mots_code": ["déduire", "remboursement"],
    },
    {
        "id": "TVA-05",
        "act": "32006L0112",
        "ref": "Dir. 2006/112/CE, art. 284 (mod. 2020/285)",
        "titre": "Franchise en base PME (plafond 85 000 €)",
        "ancre": "petites entreprises",
        "articles": [27],
        "mots_code": ["franchise en base", "85 000 euros"],
    },
    {
        "id": "ATAD-01",
        "act": "32016L1164",
        "ref": "Dir. (UE) 2016/1164, art. 4",
        "titre": "Limitation des surcoûts d'emprunt (30 % EBITDA ou 3 000 000 €)",
        "ancre": "surcoûts d'emprunt",
        "articles": [19],
        "mots_code": ["surcoûts d'emprunt", "30 %", "3 000 000 euros"],
    },
    {
        "id": "ATAD-02",
        "act": "32016L1164",
        "ref": "Dir. (UE) 2016/1164, art. 5",
        "titre": "Imposition à la sortie des actifs d'entreprises (échelonnement 5 ans EEE)",
        "ancre": "imposition à la sortie",
        "articles": [12],
        "mots_code": ["imposition à la sortie", "cinq ans"],
    },
    {
        "id": "ATAD-03",
        "act": "32016L1164",
        "ref": "Dir. (UE) 2016/1164, art. 6",
        "titre": "Clause anti-abus générale (montage non authentique / motifs commerciaux valables)",
        "ancre": "motifs commerciaux valables",
        "articles": [20],
        "mots_code": ["montage non authentique", "motifs commerciaux valables"],
    },
    {
        "id": "PIL2-01",
        "act": "32022L2523",
        "ref": "Dir. (UE) 2022/2523, art. 2",
        "titre": "Impôt minimal mondial 15 % limité aux groupes >= 750 000 000 €",
        "ancre": "750 000 000",
        "articles": [21],
        "mots_code": ["750 000 000 euros", "15 %", "2022/2523"],
    },
    {
        "id": "PIL2-02",
        "act": "32022L2523",
        "ref": "Dir. (UE) 2022/2523, art. 15",
        "titre": "Imposition effective minimale de 15 % pour les entités constitutives",
        "ancre": "entités constitutives",
        "articles": [21],
        "mots_code": ["entités constitutives", "impôt complémentaire"],
    },
    {
        "id": "MF-01",
        "act": "32011L0096",
        "ref": "Dir. 2011/96/UE, art. 3",
        "titre": "Seuil de participation mère-filiale de 10 %",
        "ancre": "10 %",
        "articles": [17],
        "mots_code": ["10 %", "2011/96/UE"],
    },
    {
        "id": "MF-02",
        "act": "32011L0096",
        "ref": "Dir. 2011/96/UE, art. 4 & 5",
        "titre": "Exonération d'IS et de retenue à la source sur les dividendes mère-filiale",
        "ancre": "retenue à la source",
        "articles": [17],
        "mots_code": ["exonérés à 100 %", "retenue à la source"],
    },
    {
        "id": "DAC-01",
        "act": "32011L0016",
        "ref": "Dir. 2011/16/UE, art. 1er",
        "titre": "Coopération administrative dans le domaine fiscal",
        "ancre": "coopération administrative",
        "articles": [54],
        "mots_code": ["coopération administrative", "2011/16/UE"],
    },
    {
        "id": "DAC-02",
        "act": "32011L0016",
        "ref": "Dir. 2011/16/UE, art. 8",
        "titre": "Échange d'informations fiscales entre États membres",
        "ancre": "échange d'informations",
        "articles": [54],
        "mots_code": ["échange d'informations", "États membres"],
    },
    {
        "id": "TVA-06",
        "act": "32006L0112",
        "ref": "Dir. 2006/112/CE, art. 90",
        "titre": "Récupération de la TVA sur créances impayées",
        "ancre": "non-paiement total ou partiel",
        "articles": [35],
        "mots_code": ["non-paiement total ou partiel", "récupère"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-CGI-01",
        "titre": "Impôt sur le revenu unique 20 % après abattement universel de 15 000 €/part & fin de 450 niches",
        "articles": [3, 4, 9],
        "impact": "Progressivité réelle blindée constitutionnellement (Art. 13 DDHC), lisibilité totale et suppression du labyrinthe des niches fiscales.",
    },
    {
        "id": "SP-CGI-02",
        "titre": "PFU capital à 15 % (0 % après 10 ans), fin de l'IFI et abattement succession 500 000 €/enfant",
        "articles": [5, 6, 7, 8, 12],
        "impact": "Supprime la double imposition du patrimoine, libère l'épargne productive et exonère à 100 % la transmission d'entreprises familiales.",
    },
    {
        "id": "SP-CGI-03",
        "titre": "IS à 20 % (15 % PME <= 100 k€), amortissement immédiat 100 % & report illimité des déficits",
        "articles": [13, 14, 16, 17],
        "impact": "Choc d'investissement productif immédiat (full expensing) et suppression de la quote-part 5 %/1 % mère-filiale.",
    },
    {
        "id": "SP-CGI-04",
        "titre": "Abrogation intégrale des impôts de production (C3S, CVAE, taxe salaires, TASCOM, CFE)",
        "articles": [15, 39],
        "impact": "Restaure immédiatement la compétitivité-coût de l'industrie et du commerce français.",
    },
    {
        "id": "SP-CGI-05",
        "titre": "TVA ultra-lisible à 2 taux (20 % / 5,5 %) & franchise PME relevée à 85 000 €",
        "articles": [26, 27, 28, 34],
        "impact": "Supprime le contentieux des 4 taux, libère les TPE/indépendants jusqu'à 85 000 € et garantit le remboursement de crédit TVA en 30 jours.",
    },
    {
        "id": "SP-CGI-06",
        "titre": "Plafonnement des frais de notaire (DMTO) à 2 % (0 % primo-accédants <= 300 k€)",
        "articles": [40],
        "impact": "Débloque la mobilité résidentielle et professionnelle des ménages.",
    },
    {
        "id": "SP-CGI-07",
        "titre": "Suppression des ~200 petites taxes improductives et taxes affectées hors budget",
        "articles": [42, 46],
        "impact": "Met fin au maquis des taxes comportementales, droits de timbre et prélèvements affectés opaques.",
    },
    {
        "id": "SP-CGI-08",
        "titre": "Autonomie financière locale (Art. 72-2 Const.) par concurrence fiscale transparente",
        "articles": [37, 38, 39],
        "impact": "Taxe foncière actualisée + additionnel local optionnel 0–3 % voté par les élus locaux.",
    },
    {
        "id": "SP-CGI-09",
        "titre": "Rescrit fiscal opposable en 30 jours (silence = accord) & droit à l'erreur",
        "articles": [47, 48, 49],
        "impact": "Donne une sécurité juridique totale aux entrepreneurs et contribuables de bonne foi.",
    },
    {
        "id": "SP-CGI-10",
        "titre": "Bouclier anti-confiscatoire à 50 % & non-rétroactivité fiscale",
        "articles": [2, 58],
        "impact": "Met fin à l'instabilité fiscale rétroactive et aux taux marginaux confiscatoires.",
    },
    {
        "id": "SP-CGI-11",
        "titre": "Contrôle fiscal PME plafonné à 3 mois, sursis de paiement libre & fin du fichage réseaux sociaux",
        "articles": [50, 51, 52, 53],
        "impact": "Rééquilibre les droits du contribuable face à l'administration (Art. 2 & 16 DDHC).",
    },
    {
        "id": "SP-CGI-12",
        "titre": "Fusion et compression historique CGI + 4 Annexes + LPF (5 176 → 60 articles)",
        "articles": [59],
        "impact": "Réduction de -98,84 % du volume normatif fiscal (-1 132 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-CGI-01",
        "source": "Équilibre budgétaire & trajectoire de finances publiques (Art. 3, 7, 8, 13–15, 40)",
        "articles": [3, 7, 8, 13, 14, 15, 40],
        "risque": (
            "La baisse simultanée de l'IR, de l'IS, des impôts de production (C3S/CVAE/CFE), des DMTO et des droits de succession crée un besoin de financement transitoire important."
        ),
        "option": (
            "Doit être couplée en loi de finances avec la suppression des ~450 niches fiscales (Art. 9), l'élargissement de l'assiette TVA (Art. 26) et la baisse des dépenses publiques permise par la simplification de l'État."
        ),
    },
    {
        "id": "R-CGI-02",
        "source": "Autonomie financière locale (Art. 72-2 Constitution — Art. 37–40)",
        "articles": [37, 38, 39, 40],
        "risque": (
            "La suppression de la CFE/CVAE et le plafonnement des DMTO réduisent les recettes départementales et communales et doivent respecter le ratio de ressources propres de l'art. 72-2 Const."
        ),
        "option": (
            "L'art. 39 crée un additionnel local optionnel voté par les collectivités (0–3 %), qui constitue juridiquement une ressource fiscale propre au sens de la LOLF et de l'art. 72-2 Const."
        ),
    },
    {
        "id": "R-CGI-03",
        "source": "Progressivité de l'impôt sur le revenu (Art. 13 DDHC — Art. 3)",
        "articles": [3],
        "risque": (
            "Un taux proportionnel unique peut être attaqué politiquement sur le terrain de la progressivité fiscale."
        ),
        "option": (
            "L'abattement universel de 15 000 €/part crée une progressivité mathématique continue du taux moyen (0 % à 15 k€, 10 % à 30 k€, 15 % à 60 k€, 18 % à 150 k€), 100 % conforme à l'art. 13 DDHC."
        ),
    },
    {
        "id": "R-CGI-04",
        "source": "Suppression des taux réduits TVA intermédiaires 10 % et 2,1 % (Art. 26)",
        "articles": [26],
        "risque": (
            "Le passage de la restauration, des travaux de rénovation et de la presse du taux 10 % / 2,1 % au taux normal ou réduit unique suscite l'opposition sectorielle."
        ),
        "option": (
            "L'élargissement d'assiette TVA finance la baisse massive de l'IR, de l'IS et des impôts de production qui bénéficie directement à ces mêmes secteurs (fin CFE/CVAE/C3S + amortissement 100 %)."
        ),
    },
    {
        "id": "R-CGI-05",
        "source": "Rescrit tacite en 30 jours (Art. 48)",
        "articles": [48],
        "risque": (
            "Un délai de 30 jours pour le silence vaut accord impose une forte réactivité à la DGFiP sur les montages complexes."
        ),
        "option": (
            "L'art. 48 réserve l'opposabilité aux seules demandes présentées de bonne foi et complètes ; l'allègement radical du code (60 articles au lieu de 5 176) divise par 10 la complexité d'instruction."
        ),
    },
]
