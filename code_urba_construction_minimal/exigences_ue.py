"""
Matrice d'exigences UE ancrées sur CELLAR + facultés d'allègement + risques résiduels
pour le Code minimal de la construction et de l'urbanisme (V1.0).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "INS-01", "act": "32007L0002", "art_ue": "Art. 5, 7, 11", "ancre": "interopérabilité", "articles": [2], "mots_code": ["interopérable", "2007/2/CE"]},
    {"id": "SEA-01", "act": "32001L0042", "art_ue": "Art. 3, 5, 6", "ancre": "évaluation environnementale", "articles": [5], "mots_code": ["évaluation environnementale", "2001/42/CE"]},
    {"id": "HAB-01", "act": "31992L0043", "art_ue": "Art. 6 § 3", "ancre": "évaluation appropriée", "articles": [6], "mots_code": ["évaluation appropriée", "Natura 2000", "92/43/CEE"]},
    {"id": "HAB-02", "act": "31992L0043", "art_ue": "Art. 6 § 4", "ancre": "raisons impératives d'intérêt public majeur", "articles": [6], "mots_code": ["intérêt public majeur", "compensatoires"]},
    {"id": "OIS-01", "act": "32009L0147", "art_ue": "Art. 4", "ancre": "protection spéciale", "articles": [6], "mots_code": ["2009/147/CE"]},
    {"id": "BRU-01", "act": "32002L0049", "art_ue": "Art. 7, 8", "ancre": "cartes de bruit stratégiques", "articles": [8], "mots_code": ["cartes de bruit stratégiques", "2002/49/CE"]},
    {"id": "EIA-01", "act": "32011L0092", "art_ue": "Art. 2, 4, 5", "ancre": "évaluation des incidences", "articles": [18], "mots_code": ["évaluation des incidences", "2011/92/UE"]},
    {"id": "EIA-02", "act": "32011L0092", "art_ue": "Art. 6", "ancre": "participation du public", "articles": [19], "mots_code": ["participation", "électronique"]},
    {"id": "CPR-01", "act": "32024R3110", "art_ue": "Règlement (UE) 2024/3110", "ancre": "marquage CE", "articles": [28], "mots_code": ["2024/3110", "marquage CE"]},
    {"id": "EPBD-01", "act": "32024L1275", "art_ue": "Art. 7", "ancre": "émissions nulles", "articles": [30], "mots_code": ["émissions nulles", "2028", "2030", "2024/1275"]},
    {"id": "EPBD-02", "act": "32024L1275", "art_ue": "Art. 9 § 1", "ancre": "bâtiments non résidentiels", "articles": [31], "mots_code": ["non résidentiels", "16 %", "26 %"]},
    {"id": "EPBD-03", "act": "32024L1275", "art_ue": "Art. 9 § 2", "ancre": "parc immobilier résidentiel", "articles": [31], "mots_code": ["trajectoire globale", "sans aucune obligation individuelle"]},
    {"id": "EPBD-04", "act": "32024L1275", "art_ue": "Art. 19, 20", "ancre": "certificat de performance énergétique", "articles": [32], "mots_code": ["certificat de performance énergétique", "dix ans"]},
    {"id": "EPBD-05", "act": "32024L1275", "art_ue": "Art. 10, 14", "ancre": "énergie solaire", "articles": [33], "mots_code": ["énergie solaire", "points de recharge"]},
    {"id": "ASC-01", "act": "32014L0033", "art_ue": "Art. 4 à 6, annexe I", "ancre": "exigences essentielles", "articles": [34], "mots_code": ["2014/33/UE", "marquage CE"]},
]

SOUPLESSES: list[dict] = [
    {"id": "S-01", "source": "Directive (UE) 2024/1275, art. 9 § 2", "article": 31, "detail": "Trajectoire moyenne nationale résidentielle sans aucune interdiction individuelle de louer par DPE."},
    {"id": "S-02", "source": "Directive (UE) 2024/1275, art. 7", "article": 30, "detail": "Abrogation des seuils carbone anticipés RE2020 2025/2028 au profit du calendrier UE 2028/2030."},
    {"id": "S-03", "source": "Directive (UE) 2024/1275, art. 19", "article": 32, "detail": "DPE strictement informatif (suppression de l'opposabilité contractuelle française)."},
    {"id": "S-04", "source": "Directive 2001/42/CE, art. 3 § 3", "article": 5, "detail": "Dispense d'évaluation environnementale lourde pour les modifications mineures de densification urbaine."},
    {"id": "S-05", "source": "Directive 92/43/CEE, art. 6 § 4", "article": 6, "detail": "Dérogation pour raisons impératives d'intérêt public majeur moyennant compensation."},
    {"id": "S-06", "source": "Directive 2011/92/UE, art. 4 § 2", "article": 18, "detail": "Seuils EIA annexe II alignés sur le plancher européen sans abaissement franco-français."},
    {"id": "S-07", "source": "Règlement (UE) 2024/3110", "article": 28, "detail": "Suppression des certifications nationales redondantes (NF/ATec) pour les produits marqués CE."},
    {"id": "S-08", "source": "Directive Services 2006/123/CE", "article": 49, "detail": "Libéralisation des honoraires et de l'intermédiation immobilière."},
    {"id": "S-09", "source": "Règlement (UE) 2024/1028", "article": 45, "detail": "Simple enregistrement numérique des locations saisonnières sans quotas municipaux ni compensation."},
    {"id": "S-10", "source": "Directive (UE) 2023/2413 RED III", "article": 20, "detail": "Permis accélérés solaire (1 à 3 mois) avec silence vaut accord."},
]

RISQUES: list[dict] = [
    {"id": "RU-01", "source": "Constitution, art. 72 (libre administration des collectivités territoriales)", "articles": [2, 9, 10, 53], "risque": "Imposer la densification/surélévation de plein droit et interdire les sur-normes locales limite les marges des maires en matière de PLU ; le Conseil constitutionnel admet l'encadrement législatif s'il poursuit un objectif d'intérêt général (offre de logements) sans priver les communes de toute compétence d'aménagement.", "option": "Conserver un droit de veto municipal motivé uniquement sur des critères objectifs de saturation avérée des réseaux ou de risque."},
    {"id": "RU-02", "source": "Charte de l'environnement (art. 7) & Convention d'Aarhus (art. 6 et 7)", "articles": [5, 18, 19], "risque": "Le remplacement généralisé des enquêtes publiques papier par une participation électronique de 15 à 30 jours est conforme à Aarhus si le public sans accès numérique dispose d'un point d'accès en mairie et que le délai reste suffisant pour les grands projets EIA.", "option": "Maintenir 30 jours minimum et un poste de consultation en mairie pour les projets soumis à EIA (annexe I)."},
    {"id": "RU-03", "source": "Constitution, art. 16 DDHC (droit au recours effectif)", "articles": [21, 22, 23], "risque": "La réduction du délai de recours à 1 mois et la suppression du double degré de juridiction sont constitutionnellement admises (déjà expérimentées par décret en zone tendue), mais une caution obligatoire systématique sur les recours en annulation risquerait la censure.", "option": "Privilégier la condamnation civile systématique post-jugement pour recours abusif plutôt qu'une caution financière préalable."},
    {"id": "RU-04", "source": "Convention ONU relative aux droits des personnes handicapées (art. 9)", "articles": [35], "risque": "L'allègement des règles d'accessibilité dans le bâti existant et les petits collectifs est politiquement sensible et contrôlé par le Comité ONU (recommandations non contraignantes mais exposées médiatiquement).", "option": "Conserver l'exigence de 20 % accessibles + 80 % évolutifs (déjà introduite par la loi ELAN 2018) dans le neuf."},
    {"id": "RU-05", "source": "Directive (UE) 2024/1275 (EPBD), art. 9 § 2 (trajectoire -16 % en 2030 / -20 à -22 % en 2035)", "articles": [31], "risque": "Supprimer les interdictions individuelles de louer par DPE est juridiquement permis par l'art. 9 § 2 (qui impose une baisse moyenne nationale, pas une interdiction par logement), mais l'État doit tout de même atteindre la trajectoire moyenne nationale par des incitations (fiscales ou rénovation publique).", "option": "Flécher une déduction fiscale simple sur les travaux de rénovation énergétique volontaires."},
    {"id": "RU-06", "source": "Cons. const. (OVC logement décent) & droit au logement", "articles": [3, 40, 41, 44, 47], "risque": "L'abrogation des quotas SRU, de l'encadrement des loyers et l'accélération des expulsions sont constitutionnellement possibles (aucune de ces mesures n'a valeur constitutionnelle), mais nécessitent un accompagnement d'hébergement d'urgence distinct hors code.", "option": "Maintenir un filet d'aide personnalisée au logement (APL) ciblé dans le Code de la sécurité sociale."},
]
