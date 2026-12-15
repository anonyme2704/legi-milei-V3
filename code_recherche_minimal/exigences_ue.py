# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR), 10 souplesses et 3 risques résiduels — Code de la recherche minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "REC-01", "act": "32021R0695", "ref": "Règl. (UE) 2021/695 (Horizon Europe), art. 1er", "titre": "Programme-cadre Horizon Europe pour la recherche et l'innovation", "ancre": "horizon europe", "articles": [6], "mots_code": ["2021/695", "Horizon Europe"]},
    {"id": "REC-02", "act": "32021R0695", "ref": "Règl. (UE) 2021/695, art. 14", "titre": "Science ouverte et accès ouvert aux publications financées", "ancre": "accès ouvert", "articles": [25], "mots_code": ["accès ouvert", "2021/695"]},
    {"id": "REC-03", "act": "32010L0063", "ref": "Dir. 2010/63/UE, art. 4", "titre": "Principe de remplacement, de réduction et de raffinement (3R)", "ancre": "remplacement, de réduction et de raffinement", "articles": [27], "mots_code": ["2010/63/UE", "remplacement"]},
    {"id": "REC-04", "act": "32010L0063", "ref": "Dir. 2010/63/UE, art. 41", "titre": "Délai maximal de 40 jours ouvrables pour l'autorisation de projet", "ancre": "quarante jours ouvrables", "articles": [27], "mots_code": ["quarante jours ouvrables", "2010/63/UE"]},
    {"id": "REC-05", "act": "32022R0868", "ref": "Règl. (UE) 2022/868 (DGA), art. 1er", "titre": "Gouvernance européenne des données et réutilisation sécurisée", "ancre": "gouvernance européenne des données", "articles": [26], "mots_code": ["2022/868", "gouvernance européenne des données"]},
    {"id": "REC-06", "act": "32022R0868", "ref": "Règl. (UE) 2022/868 (DGA), art. 16", "titre": "Altruisme des données à des fins de recherche scientifique", "ancre": "altruisme", "articles": [26], "mots_code": ["altruisme des données", "recherche scientifique"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-REC-01", "titre": "Fin de la bureaucratie ANR : dotations directes pluriannuelles + appels 2 pages / 45 jours", "articles": [2], "impact": "Restitue jusqu'à 30 % de leur temps de recherche aux scientifiques français."},
    {"id": "FLEX-REC-02", "titre": "Autonomie comptable des labos et fin des doubles/triples tutelles UMR", "articles": [3, 7], "impact": "Fin des blocages administratifs sur les achats scientifiques et contrats."},
    {"id": "FLEX-REC-03", "titre": "Recrutement international libre et rémunérations sans plafond indiciaire", "articles": [4, 5], "impact": "Stoppe la fuite des cerveaux et attire les meilleurs chercheurs mondiaux."},
    {"id": "FLEX-REC-04", "titre": "Fin du monopole des SATT et part ≥ 50 % des revenus de brevets au chercheur-inventeur", "articles": [14, 15, 18], "impact": "Débloque le transfert technologique et met fin aux brevets dormant dans les tiroirs."},
    {"id": "FLEX-REC-05", "titre": "Création libre de startups deep-tech par les chercheurs sur déclaration simple", "articles": [16, 17], "impact": "Explosion de la création d'entreprises issues des laboratoires français."},
    {"id": "FLEX-REC-06", "titre": "Rescrit scientifique CIR opposable en 30 jours (silence = accord)", "articles": [19], "impact": "Sécurisation fiscale totale de la R&D des PME et startups innovantes."},
    {"id": "FLEX-REC-07", "titre": "Zéro moratoire national isolé sur IA, quantique, nucléaire et biotechnologies", "articles": [10, 20, 32], "impact": "Compétitivité technologique restaurée au strict plancher UE."},
    {"id": "FLEX-REC-08", "titre": "Expérimentation animale au strict plancher Dir. 2010/63/UE (3R + 40j) sans surcouche", "articles": [27, 30], "impact": "Reconnaissance mutuelle des avis éthiques UE et fin des retards de recherche biomédicale."},
    {"id": "FLEX-REC-09", "titre": "Science ouverte gratuite (Horizon Europe) & Data Governance Act sans surcouche", "articles": [23, 25, 26, 31], "impact": "Accélération de la reproductibilité et de l'innovation ouverte."},
    {"id": "FLEX-REC-10", "titre": "Suppression du HCERES, du Conseil stratégique et des rapports sans sanction", "articles": [8, 33, 34], "impact": "Économie de structure réallouée directement aux équipes de recherche."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-REC-01", "source": "Prévention des conflits d'intérêts — Création libre de startups par chercheurs publics", "articles": [13, 16], "risque": "Critique potentielle sur l'utilisation de moyens publics au profit d'une entreprise privée dirigée par un chercheur.", "option": "Déclaration obligatoire de transparence, facturation au coût marginal des plateformes (art. 11) et partage clair des revenus de licence (art. 15)."},
    {"id": "RISK-REC-02", "source": "Règles UE des aides d'État (Encadrement RDI) — Licences et CIR", "articles": [17, 19], "risque": "Toute cession de PI publique à une entreprise privée doit éviter une aide d'État illégale au sens de l'art. 107 TFUE.", "option": "L'encadrement UE RDI autorise la répartition libre dès lors que l'entreprise finance le projet ou paie un prix de marché / redevance équitable."},
    {"id": "RISK-REC-03", "source": "Droit statutaire — Transition des chercheurs titulaires", "articles": [4, 37], "risque": "Inquiétude des chercheurs titulaires actuels face à la libéralisation des contrats.", "option": "Sanctuarisation intégrale des droits acquis (art. 37) avec option purement volontaire vers les chaires revalorisées."},
]
