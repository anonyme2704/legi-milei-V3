"""
Matrice d'exigences UE ancrées sur CELLAR + facultés d'allègement + risques résiduels
pour le Code de l'énergie minimal (V1.0).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "EL-01", "act": "32019L0944", "art_ue": "Art. 5", "ancre": "libres de déterminer le prix", "articles": [3], "mots_code": ["libres de fixer le prix", "2019/944"]},
    {"id": "EL-02", "act": "32019L0944", "art_ue": "Art. 6", "ancre": "accès des tiers", "articles": [23], "mots_code": ["non discriminatoire", "2019/944"]},
    {"id": "EL-03", "act": "32019L0944", "art_ue": "Art. 12", "ancre": "24 heures", "articles": [11], "mots_code": ["vingt-quatre heures", "trois semaines"]},
    {"id": "EL-04", "act": "32019L0944", "art_ue": "Art. 17", "ancre": "agrégation", "articles": [13], "mots_code": ["agrégateur indépendant", "2019/944"]},
    {"id": "EL-05", "act": "32019L0944", "art_ue": "Art. 26", "ancre": "règlement extrajudiciaire des litiges", "articles": [17], "mots_code": ["extrajudiciaire", "2019/944"]},
    {"id": "EL-06", "act": "32019L0944", "art_ue": "Art. 33, 36", "ancre": "installations de stockage d’énergie", "articles": [14], "mots_code": ["stockage d'énergie", "points de recharge"]},
    {"id": "EL-07", "act": "32019L0944", "art_ue": "Art. 57 à 60", "ancre": "autorité de régulation", "articles": [27, 47], "mots_code": ["autorité nationale de régulation", "deux mois"]},
    {"id": "EL-08", "act": "32024L1711", "art_ue": "Art. 15 bis, 66 bis", "ancre": "partage d’énergie", "articles": [3, 6], "mots_code": ["partager", "66 bis", "2024/1711"]},
    {"id": "GAZ-01", "act": "32024L1788", "art_ue": "Art. 12, 31, 76", "ancre": "hydrogène", "articles": [11, 18, 23, 27], "mots_code": ["hydrogène", "2024/1788"]},
    {"id": "RED-01", "act": "32018L2001", "art_ue": "Art. 19, 29", "ancre": "garanties d'origine", "articles": [34, 35], "mots_code": ["garanties d'origine", "durabilité"]},
    {"id": "RED-02", "act": "32023L2413", "art_ue": "Art. 16 bis à 16 quinquies", "ancre": "zones d’accélération", "articles": [33], "mots_code": ["zones d'accélération", "trois mois", "douze mois"]},
    {"id": "EED-01", "act": "32023L1791", "art_ue": "Art. 5, 6", "ancre": "organismes publics", "articles": [40], "mots_code": ["1,9 %", "3 %", "2023/1791"]},
    {"id": "EED-02", "act": "32023L1791", "art_ue": "Art. 11", "ancre": "85 TJ", "articles": [37], "mots_code": ["quatre-vingt-cinq térajoules", "dix térajoules"]},
    {"id": "EED-03", "act": "32023L1791", "art_ue": "Art. 12", "ancre": "500 kW", "articles": [38], "mots_code": ["cinq cents kilowatts", "centres de données"]},
    {"id": "NUC-01", "act": "32009L0071", "art_ue": "Art. 4, 5, 6", "ancre": "sûreté nucléaire", "articles": [7], "mots_code": ["sûreté nucléaire", "2009/71/Euratom"]},
]

SOUPLESSES: list[dict] = [
    {"id": "SE-01", "source": "Directive (UE) 2019/944 art. 5 & CJUE ANODE C-121/15", "article": 3, "detail": "Liberté totale des prix : abrogation des TRVE et de l'ARENH."},
    {"id": "SE-02", "source": "Directive (UE) 2023/1791 art. 8 & 10", "article": 4, "detail": "Abrogation des CEE (taxe cachée) au profit de mesures alternatives transparentes."},
    {"id": "SE-03", "source": "Directive (UE) 2023/1791 art. 11", "article": 37, "detail": "Seuils d'audit énergétique purement énergétiques (10 TJ / 85 TJ) — exemption de milliers d'ETI de services."},
    {"id": "SE-04", "source": "Directive (UE) 2019/944 art. 7 & 38", "article": 28, "detail": "Liberté totale des lignes directes et réseaux fermés industriels / datacenters."},
    {"id": "SE-05", "source": "Directive (UE) 2024/1711 art. 15 bis", "article": 6, "detail": "Partage d'énergie et autoconsommation libres sans limite kilométrique arbitraire."},
    {"id": "SE-06", "source": "Directive (UE) 2023/1791 art. 13–15", "article": 41, "detail": "Comptage individuel de chaleur exigé uniquement s'il est économiquement rentable."},
    {"id": "SE-07", "source": "Art. 194 § 2 TFUE", "article": 2, "detail": "Souveraineté pleine sur le mix nucléaire et neutralité technologique (hydrogène nucléaire inclus)."},
    {"id": "SE-08", "source": "Directive (UE) 2019/944 art. 66", "article": 32, "detail": "Dérogation petits systèmes isolés pour l'outre-mer et les îles."},
]

RISQUES: list[dict] = [
    {"id": "RE-01", "source": "Directive (UE) 2023/1791 (EED), art. 8 (obligation cumulée d'économies d'énergie)", "articles": [4, 40], "risque": "La suppression des CEE est juridiquement permise par l'art. 10 de l'EED (mesures alternatives), mais l'État doit démontrer à la Commission que la fiscalité énergétique et la rénovation publique atteignent le volume d'économies cumulées requis d'ici 2030.", "option": "Notifier à Bruxelles la fiscalité carbone/énergétique existante et les incitations fiscales rénovation comme mesures alternatives art. 10."},
    {"id": "RE-02", "source": "Directive 2014/23/UE & mises en demeure Commission (concessions hydroélectriques)", "articles": [22], "risque": "La France fait l'objet d'une procédure d'infraction ouverte depuis 2015 sur le renouvellement des concessions hydrauliques ; un choix clair (mise en concurrence ou quasi-régie validée par Bruxelles) est nécessaire pour débloquer les investissements.", "option": "Trancher par décret d'application le modèle retenu avec accord de la Commission européenne."},
    {"id": "RE-03", "source": "Art. 34 Constitution & péréquation tarifaire outre-mer (ZNI)", "articles": [3, 32], "risque": "La suppression des TRVE exige une transition lisible pour les ménages en zones non interconnectées (outre-mer, Corse) où le coût de production est 2 à 3 fois supérieur au continent.", "option": "Financer explicitement le différentiel ZNI sur le budget général de l'État (article 32) plutôt que par une taxe cachée sur les factures."},
    {"id": "RE-04", "source": "Règlement (UE) 2019/943 & aides d'État (art. 107 TFUE)", "articles": [5, 21], "risque": "Tout mécanisme public de financement de nouveaux réacteurs nucléaires (type contrat pour différence CfD) reste soumis à notification préalable auprès de la Commission européenne au titre des aides d'État.", "option": "Recourir aux contrats pour différence bidirectionnels désormais explicitement reconnus par la réforme 2024/1747 du marché de l'électricité."},
]
