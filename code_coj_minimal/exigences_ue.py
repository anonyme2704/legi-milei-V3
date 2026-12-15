# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 8 souplesses et 3 risques résiduels — COJ minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "COJ-01", "act": "32023R2844", "ref": "Règl. (UE) 2023/2844, art. 1er", "titre": "Numérisation de la coopération judiciaire et portail électronique", "ancre": "numérisation de la coopération judiciaire", "articles": [4], "mots_code": ["2023/2844", "portail numérique"]},
    {"id": "COJ-02", "act": "32023R2844", "ref": "Règl. (UE) 2023/2844, art. 5", "titre": "Audiences par visioconférence sécurisée", "ancre": "visioconférence", "articles": [4], "mots_code": ["visioconférence", "2023/2844"]},
    {"id": "COJ-03", "act": "32012R1215", "ref": "Règl. (UE) 1215/2012 (Bruxelles I bis), art. 36 & 39", "titre": "Reconnaissance et exécution directes des jugements civils et commerciaux sans exequatur", "ancre": "matière civile et commerciale", "articles": [5], "mots_code": ["1215/2012", "matière civile et commerciale"]},
    {"id": "COJ-04", "act": "32012R1215", "ref": "Règl. (UE) 1215/2012, art. 39", "titre": "Force exécutoire directe dans tout État membre", "ancre": "exécutoire", "articles": [5], "mots_code": ["exécutoires", "exequatur"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-COJ-01", "titre": "Architecture judiciaire lisible à 3 niveaux (TJ, Cour d'appel, Cassation) + TAE compétitifs", "articles": [13, 14, 15, 21, 22], "impact": "Fin de l'émiettement juridictionnel et chambres internationales en anglais pour la place de Paris."},
    {"id": "FLEX-COJ-02", "titre": "Justice de proximité en 60 jours (< 10 000 €) & délais civils ciblés à 6 mois", "articles": [2, 14, 26], "impact": "Indemnisation forfaitaire rapide en cas de lenteur anormale de l'État."},
    {"id": "FLEX-COJ-03", "titre": "Autonomie budgétaire des tribunaux & recrutement d'assistants juridiques autour du juge", "articles": [9, 12, 31], "impact": "Les magistrats jugent au lieu de faire de l'administration ; délais publiés en open data."},
    {"id": "FLEX-COJ-04", "titre": "Justice 100 % numérique (Règl. 2023/2844) & open data gratuit des décisions et Kbis/greffes", "articles": [4, 6, 29], "impact": "Fin des rentes opaques sur les registres légaux et transparence jurisprudentielle."},
    {"id": "FLEX-COJ-05", "titre": "Médiation et arbitrage encouragés (homologation numérique en 15 jours)", "articles": [8], "impact": "Désengorgement massif des tribunaux civils et commerciaux."},
    {"id": "FLEX-COJ-06", "titre": "Expertises judiciaires plafonnées à 4 mois & sanction des appels dilatoires", "articles": [27, 28, 32], "impact": "Fin des procès bloqués 3 ans par des expertises ou des appels abusifs."},
    {"id": "FLEX-COJ-07", "titre": "Reconnaissance directe des jugements UE sans exequatur (Bruxelles I bis 1215/2012)", "articles": [5, 35], "impact": "Fluidité juridique pour les PME exportatrices en Europe."},
    {"id": "FLEX-COJ-08", "titre": "Respect strict du domaine organique (Art. 64 Const.) et PFRLR mineurs (CC 2002-461 DC)", "articles": [1, 17, 19, 43], "impact": "100 % adoptable par loi ordinaire sans risque de censure constitutionnelle."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-COJ-01", "source": "Art. 64 Constitution — Frontière loi ordinaire / loi organique sur le statut des magistrats", "articles": [11, 31, 43], "risque": "Le statut des magistrats judiciaires relève de la loi organique.", "option": "L'article 43 renvoie explicitement à la loi organique pour le statut, garantissant que le COJ minimal est 100 % adoptable par simple loi ordinaire."},
    {"id": "RISK-COJ-02", "source": "Greffiers des tribunaux de commerce — Gratuité API des données publiques légales", "articles": [29], "risque": "Remise en cause de la rente tarifaire sur les extraits Kbis payants.", "option": "Conforme à la directive Open Data (2019/1024, High-Value Datasets « entreprises ») qui impose déjà la mise à disposition gratuite par API."},
    {"id": "RISK-COJ-03", "source": "PFRLR Justice des mineurs (CC 2002-461 DC)", "articles": [19], "risque": "Toute suppression de juridictions spécialisées pour les mineurs serait censurée.", "option": "L'article 19 préserve explicitement le juge des enfants et le tribunal pour enfants."},
]
