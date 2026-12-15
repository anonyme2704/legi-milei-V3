# -*- coding: utf-8 -*-
"""Matrice UE (2 exigences CELLAR), 8 souplesses et 2 risques résiduels — Code de l'expropriation minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "EXP-01", "act": "32011L0092", "ref": "Dir. 2011/92/UE, art. 1er & 2", "titre": "Évaluation des incidences des grands projets sur l'environnement", "ancre": "évaluation des incidences sur l'environnement", "articles": [5], "mots_code": ["2011/92/UE", "évaluation des incidences sur l'environnement"]},
    {"id": "EXP-02", "act": "32011L0092", "ref": "Dir. 2011/92/UE, art. 6", "titre": "Consultation publique unique (30 jours électronique + mairie) sans doublons", "ancre": "public concerné", "articles": [5, 29], "mots_code": ["2011/92/UE", "trente jours"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-EXP-01", "titre": "Interdiction d'exproprier pour transfert à un promoteur privé ou réserve foncière", "articles": [1, 2, 3], "impact": "Fin des expropriations abusives et restauration de la vraie nécessité publique (Art. 17 DDHC)."},
    {"id": "FLEX-EXP-02", "titre": "Indemnisation au prix réel du marché majorée de 15 % + exonération fiscale + frais d'avocat remboursés", "articles": [14, 18, 20], "impact": "Aucun citoyen exproprié n'est appauvri ; incite fortement l'État à négocier à l'amiable."},
    {"id": "FLEX-EXP-03", "titre": "Enquête publique unique numérique 30j (Dir. 2011/92) & purge contentieuse 60j", "articles": [5, 9, 24], "impact": "Débloque la construction des infrastructures vitales (nucléaire, rail, défense, hôpitaux)."},
    {"id": "FLEX-EXP-04", "titre": "Caducité de la DUP à 3 ans et droit de rétrocession automatique après 3 ans d'inaction", "articles": [7, 21], "impact": "Fin des terrains gelés pendant 10 ans sans travaux."},
    {"id": "FLEX-EXP-05", "titre": "Paiement strictement préalable sous 30 jours avec intérêts dissuasifs (+5 points)", "articles": [15, 19], "impact": "Garantie effective du paiement immédiat."},
    {"id": "FLEX-EXP-06", "titre": "Fin du privilège procédural de l'administration fiscale & accès gratuit DVF", "articles": [16], "impact": "Égalité des armes devant le juge judiciaire (Art. 16 DDHC)."},
    {"id": "FLEX-EXP-07", "titre": "Indemnisation directe des commerçants, agriculteurs & expropriations déguisées", "articles": [8, 17, 25], "impact": "Protection complète du patrimoine économique des particuliers et PME."},
    {"id": "FLEX-EXP-08", "titre": "Attestation budgétaire obligatoire avant DUP & registre open data des expropriations", "articles": [10, 11, 31], "impact": "Discipline budgétaire et contrôle citoyen total."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-EXP-01", "source": "Budget public — Majoration forfaitaire de 15 % & remboursement des frais d'avocat", "articles": [14, 20], "risque": "Légère hausse du coût unitaire des acquisitions forcées pour les maîtres d'ouvrage publics.", "option": "Effet économique vertueux recherché : l'État privilégie l'accord amiable et évite des années de contentieux coûteux."},
    {"id": "RISK-EXP-02", "source": "Art. 66 Constitution (CC 89-256 DC) — Procédure d'extrême urgence infrastructures vitales", "articles": [24], "risque": "Le Conseil constitutionnel n'admet la prise de possession rapide qu'avec versement préalable d'une indemnité provisionnelle sérieuse.", "option": "L'article 24 exige le versement préalable de 100 % de l'estimation du marché avant toute entrée sur le terrain, 100 % conforme à CC 89-256 DC."},
]
