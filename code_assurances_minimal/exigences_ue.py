"""
Matrice d'exigences UE ancrées sur CELLAR + facultés d'allègement + risques résiduels
pour le Code des assurances minimal (V1.0).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "SOL-01", "act": "32009L0138", "art_ue": "Art. 14, 145–149", "ancre": "agrément", "articles": [25], "mots_code": ["agrément", "2009/138/CE", "libre prestation de services"]},
    {"id": "SOL-02", "act": "32009L0138", "art_ue": "Art. 21, 181", "ancre": "approbation préalable", "articles": [2], "mots_code": ["approbation préalable", "2009/138/CE"]},
    {"id": "SOL-03", "act": "32009L0138", "art_ue": "Art. 76, 100, 128", "ancre": "capital de solvabilité requis", "articles": [27], "mots_code": ["provisions techniques", "capital de solvabilité requis", "minimum de capital requis"]},
    {"id": "SOL-04", "act": "32009L0138", "art_ue": "Art. 41, 45, 132", "ancre": "principe de la personne prudente", "articles": [28], "mots_code": ["principe de la personne prudente", "ORSA"]},
    {"id": "SOL-05", "act": "32009L0138", "art_ue": "Art. 186", "ancre": "délai de renonciation", "articles": [10], "mots_code": ["renonciation", "trente jours"]},
    {"id": "SOL-06", "act": "32009L0138", "art_ue": "Art. 200, 201", "ancre": "protection juridique", "articles": [24], "mots_code": ["protection juridique", "libre choix de son avocat"]},
    {"id": "SOL-07", "act": "32009L0138", "art_ue": "Art. 267–296", "ancre": "créances d’assurance", "articles": [34], "mots_code": ["privilège absolu", "provisions techniques"]},
    {"id": "IDD-01", "act": "32016L0097", "art_ue": "Art. 1 § 3", "ancre": "600 EUR", "articles": [37], "mots_code": ["six cents euros", "titre accessoire"]},
    {"id": "IDD-02", "act": "32016L0097", "art_ue": "Art. 3, 4", "ancre": "immatriculation", "articles": [36], "mots_code": ["immatriculés", "2016/97"]},
    {"id": "IDD-03", "act": "32016L0097", "art_ue": "Art. 10", "ancre": "quinze heures", "articles": [38], "mots_code": ["quinze heures", "responsabilité civile professionnelle"]},
    {"id": "IDD-04", "act": "32016L0097", "art_ue": "Art. 17–20", "ancre": "exigences et les besoins", "articles": [4, 39, 40], "mots_code": ["IPID", "exigences et les besoins", "rémunération"]},
    {"id": "AUTO-01", "act": "32009L0103", "art_ue": "Art. 3, 9, 18", "ancre": "action directe", "articles": [9, 16], "mots_code": ["action directe", "6 450 000", "1 300 000"]},
    {"id": "AUTO-02", "act": "32021L2118", "art_ue": "Art. 10 bis, 16, 25 bis", "ancre": "insolvabilité", "articles": [17, 18], "mots_code": ["relevé des sinistres", "insolvabilité", "2021/2118"]},
    {"id": "IRRD-01", "act": "32025L0001", "art_ue": "Art. 5, 9, 26", "ancre": "plans préventifs de redressement", "articles": [33], "mots_code": ["2025/1", "60 %", "40 %"]},
]

SOUPLESSES: list[dict] = [
    {"id": "SA-01", "source": "Directive 2009/138/CE art. 21 & 181", "article": 2, "detail": "Liberté tarifaire complète et abrogation du bonus-malus réglementaire uniforme."},
    {"id": "SA-02", "source": "Directive 2009/138/CE art. 132", "article": 28, "detail": "Liberté totale d'investissement selon le principe de la personne prudente (fin des quotas étatiques)."},
    {"id": "SA-03", "source": "Directive 2009/138/CE art. 29 § 3", "article": 29, "detail": "Proportionnalité maximale pour petits assureurs et captives."},
    {"id": "SA-04", "source": "Directive (UE) 2016/97 art. 1 § 3", "article": 37, "detail": "Exemption complète des intermédiaires accessoires jusqu'à 600 €/an."},
    {"id": "SA-05", "source": "Directive (UE) 2016/97 art. 22 § 1 & § 3", "article": 12, "detail": "Dispense grands risques et maintien de la liberté totale des commissions."},
    {"id": "SA-06", "source": "Directive (UE) 2025/1 (IRRD) art. 5 & 9", "article": 33, "detail": "Seuils de couverture 60 % / 40 % exemptant les petits assureurs des plans IRRD."},
    {"id": "SA-07", "source": "Règlement délégué (UE) 2015/35", "article": 26, "detail": "Application directe remplaçant ~600 articles réglementaires nationaux."},
    {"id": "SA-08", "source": "Art. 4 DDHC (hors obligations UE)", "article": 15, "detail": "Abrogation d'environ 100 assurances obligatoires nationales et de la surprime CatNat uniforme."},
]

RISQUES: list[dict] = [
    {"id": "RA-01", "source": "Politique publique des risques climatiques (fin du régime CatNat uniforme)", "articles": [20], "risque": "Aucune règle européenne ni constitutionnelle n'impose le régime CatNat à surprime uniforme, mais sa suppression exposerait certains propriétaires situés en zones très inondables ou argileuses à des primes actuarielles élevées ou à des refus d'assurance.", "option": "Prévoir une transition progressive sur 5 ans et une aide budgétaire ciblée pour le rachat ou la protection des habitations existantes en zone rouge."},
    {"id": "RA-02", "source": "Directive 2009/138/CE (art. 132) & révision Solvabilité II 2024", "articles": [26, 27, 29], "risque": "Le renvoi au règlement délégué (UE) 2015/35 couvre l'essentiel du pilier 1, mais certains paramètres de transposition de la révision Solvabilité II (2025) nécessiteront un décret technique minimal d'actualisation.", "option": "Publier un décret technique d'exécution strictement calé sur les paramètres UE sans ajout national."},
    {"id": "RA-03", "source": "Art. 4 et 16 DDHC (non-rétroactivité & économie des contrats)", "articles": [5, 10, 45], "risque": "La suppression des facultés légales de résiliation infra-annuelle ne peut s'appliquer rétroactivement aux contrats en cours sans porter atteinte aux situations légalement acquises.", "option": "Garanti par l'article 45 : le nouveau régime s'applique uniquement aux contrats conclus ou renouvelés après l'entrée en vigueur."},
]
