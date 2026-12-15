# -*- coding: utf-8 -*-
"""Matrice UE (6 exigences CELLAR), 10 souplesses et 3 risques résiduels — CSI minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "CSI-01", "act": "32021L0555", "ref": "Dir. (UE) 2021/555 (Armes), art. 1er & Annexe I", "titre": "Classement harmonisé des armes à feu (catégories A, B, C)", "ancre": "armes à feu", "articles": [25], "mots_code": ["2021/555", "armes à feu"]},
    {"id": "CSI-02", "act": "32021L0555", "ref": "Dir. (UE) 2021/555, art. 4", "titre": "Fichier de données informatisé de suivi des armes", "ancre": "fichier de données informatisé", "articles": [26], "mots_code": ["système de fichiers", "SIA"]},
    {"id": "CSI-03", "act": "32021L0555", "ref": "Dir. (UE) 2021/555, art. 17", "titre": "Carte européenne d'arme à feu pour chasseurs et tireurs sportifs", "ancre": "carte européenne d'arme à feu", "articles": [26], "mots_code": ["carte européenne d'arme à feu", "quinze jours"]},
    {"id": "CSI-04", "act": "32016L0680", "ref": "Dir. (UE) 2016/680 (Police-Justice), art. 1er", "titre": "Protection des données personnelles traitées à des fins pénales", "ancre": "prévention et de détection des infractions pénales", "articles": [14], "mots_code": ["2016/680", "infractions pénales"]},
    {"id": "CSI-05", "act": "32016L0680", "ref": "Dir. (UE) 2016/680, art. 4", "titre": "Principes de licéité, proportionnalité et durée limitée de conservation", "ancre": "données à caractère personnel", "articles": [14, 17], "mots_code": ["données à caractère personnel", "proportionnalité"]},
    {"id": "CSI-06", "act": "32016L0680", "ref": "Dir. (UE) 2016/680, art. 29", "titre": "Sécurité et audits des traitements policiers", "ancre": "autorités compétentes", "articles": [14, 23], "mots_code": ["autorités compétentes", "audits"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-CSI-01", "titre": "Sécurité privée libérée : carte pro numérique en 15 jours (fin des lenteurs CNAPS)", "articles": [34, 35, 36], "impact": "Décharge police et gendarmerie des tâches statiques non régaliennes tout en respectant Art. 12 DDHC."},
    {"id": "FLEX-CSI-02", "titre": "Police municipale renforcée et librement armée par le maire (Art. 72 Const.)", "articles": [3], "impact": "Fin des blocages préfectoraux et accès direct aux fichiers véhicules/personnes recherchées."},
    {"id": "FLEX-CSI-03", "titre": "Vidéoprotection sur simple déclaration électronique (fin des commissions départementales)", "articles": [15, 16, 17], "impact": "Déploiement rapide pour communes et commerces avec garanties vie privée (floutage + 30 jours)."},
    {"id": "FLEX-CSI-04", "titre": "Armes légales au strict plancher Dir. 2021/555 + tolérance zéro pénale sur armes illégales", "articles": [25, 26, 27, 29], "impact": "Fin de la bureaucratie contre chasseurs/tireurs honnêtes, 5 à 10 ans ferme contre le trafic illégal."},
    {"id": "FLEX-CSI-05", "titre": "Sanctuarisation du volontariat des sapeurs-pompiers (hors directive temps de travail)", "articles": [38, 39], "impact": "Sauvegarde de 80 % des effectifs de secours en France rurale et périurbaine."},
    {"id": "FLEX-CSI-06", "titre": "ERP de 5e catégorie (petits commerces) sur simple déclaration incendie", "articles": [40], "impact": "Ouverture rapide des petits commerces et restaurants sans blocage administratif."},
    {"id": "FLEX-CSI-07", "titre": "Recentrage terrain des forces de l'ordre & open data mensuel de la délinquance", "articles": [2, 6, 11], "impact": "Transparence démocratique totale et caméras-piétons généralisées."},
    {"id": "FLEX-CSI-08", "titre": "Interdiction de la censure administrative de sites web sans juge (CC Avia)", "articles": [22], "impact": "Protection pleine de la liberté d'expression (Art. 11 DDHC)."},
    {"id": "FLEX-CSI-09", "titre": "Réserve opérationnelle accessible en 30 jours & fermeture rapide des bases narcotrafic", "articles": [7, 10], "impact": "Réactivité opérationnelle accrue sous contrôle du juge des référés."},
    {"id": "FLEX-CSI-10", "titre": "Suppression des 4 comités théodules, CLSPD obligatoires et 2 rapports sans sanction", "articles": [13, 44, 45], "impact": "Économie bureaucratique directe."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-CSI-01", "source": "Art. 12 DDHC (CC 2021-817 DC) — Frontière entre police régalienne et sécurité privée", "articles": [1, 34, 35], "risque": "Le Conseil constitutionnel censure toute délégation de pouvoirs de police judiciaire ou de surveillance générale de la voie publique à des personnes privées.", "option": "Les articles 1 et 35 réservent strictement la police judiciaire et la contrainte souveraine à la force publique, tout en libéralisant la sécurité privée préventive."},
    {"id": "RISK-CSI-02", "source": "CJUE Matzak (C-518/15) — Statut des sapeurs-pompiers volontaires", "articles": [38], "risque": "La CJUE peut requalifier certains pompiers volontaires en « travailleurs » si les astreintes sont trop contraignantes.", "option": "L'article 38 sanctuarise le caractère libre et désintéressé de l'engagement citoyen sans obligation d'astreinte impérative, conformément aux critères jurisprudentiels."},
    {"id": "RISK-CSI-03", "source": "Art. 2 DDHC / AI Act UE — Caméras intelligentes et drones", "articles": [16], "risque": "L'AI Act interdit l'identification biométrique en temps réel dans l'espace public hors exceptions strictes (terrorisme, personnes disparues).", "option": "L'article 16 exclut expressément la surveillance biométrique de masse et limite l'analyse aux incidents, armes et véhicules."},
]
