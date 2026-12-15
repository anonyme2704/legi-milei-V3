# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 8 souplesses et 2 risques résiduels — Code de la mutualité minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "MUT-01", "act": "32009L0138", "ref": "Dir. 2009/138/CE (Solvabilité II), art. 1er", "titre": "Règles prudentielles harmonisées Solvabilité II pour mutuelles d'assurance", "ancre": "solvabilité", "articles": [2, 29], "mots_code": ["2009/138/CE", "Solvabilité II"]},
    {"id": "MUT-02", "act": "32009L0138", "ref": "Dir. 2009/138/CE, art. 4", "titre": "Exemption des petites mutuelles sous les seuils européens", "ancre": "exclusion du champ d'application en raison de la taille", "articles": [13], "mots_code": ["2009/138/CE", "petites mutuelles"]},
    {"id": "MUT-03", "act": "32009L0138", "ref": "Dir. 2009/138/CE, art. 132", "titre": "Liberté d'investissement selon le principe de la personne prudente", "ancre": "principe de la personne prudente", "articles": [8], "mots_code": ["principe de la personne prudente", "2009/138/CE"]},
    {"id": "MUT-04", "act": "32009L0138", "ref": "Dir. 2009/138/CE, art. 42", "titre": "Exigences de compétence et d'honorabilité des dirigeants", "ancre": "compétence et d'honorabilité", "articles": [6], "mots_code": ["compétence et d'honorabilité", "2009/138/CE"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-MUT-01", "titre": "Abrogation du carcan des « contrats responsables » & liberté des contrats modulaires", "articles": [15, 16], "impact": "Permet de s'assurer uniquement sur l'hospitalisation à prix divisé par deux, sans optique/dentaire forcé."},
    {"id": "FLEX-MUT-02", "titre": "Suppression de la surtaxe santé (TSA ~13,27 %) en loi de finances", "articles": [18], "impact": "Baisse immédiate d'environ 13 % du prix des mutuelles pour tous les ménages et retraités."},
    {"id": "FLEX-MUT-03", "titre": "Transparence open data obligatoire des frais de gestion et du ratio prestations/cotisations", "articles": [5, 21], "impact": "Met la pression concurrentielle sur les mutuelles aux frais de gestion > 20 %."},
    {"id": "FLEX-MUT-04", "titre": "Égalité prudentielle et fiscale totale avec le Code des assurances minimal", "articles": [2, 11], "impact": "Supprime 500 articles de recopie en triple exemplaire de Solvabilité II."},
    {"id": "FLEX-MUT-05", "titre": "Résiliation libre en 3 clics après 12 mois & remboursement sous 5 jours ouvrés", "articles": [17, 20], "impact": "Pouvoir réel rendu à l'adhérent."},
    {"id": "FLEX-MUT-06", "titre": "Exemption Solvabilité II des petites mutuelles locales (Art. 4 Dir. 2009/138)", "articles": [13, 38], "impact": "Sauvegarde des petites mutuelles d'entraide de proximité."},
    {"id": "FLEX-MUT-07", "titre": "Vote électronique direct des adhérents & adhésion volontaire aux fédérations", "articles": [4, 12], "impact": "Modernisation de la démocratie mutualiste."},
    {"id": "FLEX-MUT-08", "titre": "Suppression du Conseil supérieur de la mutualité théodule", "articles": [9], "impact": "Suppression d'une instance consultative redondante."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-MUT-01", "source": "Financement de la Complémentaire Santé Solidaire — Suppression de la TSA", "articles": [18], "risque": "La TSA finance aujourd'hui la C2S (~4 Md€/an) ; sa suppression doit être financée dans le budget général.", "option": "Refinancement transparent en loi de finances (fin des taxes affectées opaques, Art. 14 DDHC) compensé par la baisse des dépenses administratives."},
    {"id": "RISK-MUT-02", "source": "Mutualisation des risques — Fin du contrat responsable", "articles": [16, 26], "risque": "Débat sur une éventuelle segmentation des garanties.", "option": "L'article 26 interdit strictement toute résiliation pour dégradation de l'état de santé en cours de contrat, tout en rendant le choix libre aux assurés."},
]
