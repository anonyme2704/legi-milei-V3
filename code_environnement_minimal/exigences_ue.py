# -*- coding: utf-8 -*-
"""
Matrice des 16 exigences UE ancrées verbatim dans les 6 directives CELLAR,
12 souplesses libérales activées, et 5 risques résiduels documentés
pour le Code de l'environnement minimal (V1.0 — 60 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "IED-01",
        "act": "32010L0075",
        "ref": "Dir. 2010/75/UE, art. 4 & 10",
        "titre": "Autorisation environnementale pour les installations atteignant les seuils IED",
        "ancre": "émissions industrielles",
        "articles": [13, 14],
        "mots_code": ["émissions industrielles", "2010/75/UE"],
    },
    {
        "id": "IED-02",
        "act": "32010L0075",
        "ref": "Dir. 2010/75/UE, art. 14 & 15",
        "titre": "Meilleures techniques disponibles (MTD) et dérogation coût disproportionné",
        "ancre": "meilleures techniques disponibles",
        "articles": [15],
        "mots_code": ["meilleures techniques disponibles", "disproportionné"],
    },
    {
        "id": "IED-03",
        "act": "32010L0075",
        "ref": "Dir. 2010/75/UE, art. 22 & 23",
        "titre": "Rapport de base (remise en état) et inspections environnementales (1 à 3 ans)",
        "ancre": "rapport de base",
        "articles": [17, 24],
        "mots_code": ["rapport de base", "inspections environnementales"],
    },
    {
        "id": "EIE-01",
        "act": "32014L0052",
        "ref": "Dir. 2014/52/UE (mod. 2011/92), art. 4",
        "titre": "Évaluation des incidences (Annexe I obligatoire, Annexe II cas par cas)",
        "ancre": "évaluation des incidences sur l'environnement",
        "articles": [5],
        "mots_code": ["évaluation des incidences sur l'environnement", "cas par cas"],
    },
    {
        "id": "EIE-02",
        "act": "32014L0052",
        "ref": "Dir. 2014/52/UE (mod. 2011/92), art. 6",
        "titre": "Consultation du public d'au moins 30 jours sur le rapport EIE",
        "ancre": "30 jours",
        "articles": [6],
        "mots_code": ["trente jours", "consultation du public"],
    },
    {
        "id": "HAB-01",
        "act": "31992L0043",
        "ref": "Dir. 92/43/CEE, art. 6 § 1 à 3",
        "titre": "Conservation des sites Natura 2000 et gestion contractuelle",
        "ancre": "habitats naturels",
        "articles": [36],
        "mots_code": ["habitats naturels", "Natura 2000"],
    },
    {
        "id": "HAB-02",
        "act": "31992L0043",
        "ref": "Dir. 92/43/CEE, art. 6 § 4",
        "titre": "Dérogation pour raisons impératives d'intérêt public majeur (RIIPM)",
        "ancre": "raisons impératives d'intérêt public majeur",
        "articles": [37],
        "mots_code": ["raisons impératives d'intérêt public majeur", "compensatoires"],
    },
    {
        "id": "HAB-03",
        "act": "31992L0043",
        "ref": "Dir. 92/43/CEE, art. 16",
        "titre": "Dérogations espèces protégées et dommages importants à l'élevage",
        "ancre": "dommages importants",
        "articles": [38, 39],
        "mots_code": ["dommages importants", "état de conservation"],
    },
    {
        "id": "EAU-01",
        "act": "32000L0060",
        "ref": "Dir. 2000/60/CE, art. 4 & 13",
        "titre": "Bon état des masses d'eau et plans de gestion de district hydrographique",
        "ancre": "district hydrographique",
        "articles": [25],
        "mots_code": ["bon état", "district hydrographique"],
    },
    {
        "id": "EAU-02",
        "act": "32000L0060",
        "ref": "Dir. 2000/60/CE, art. 4 § 7",
        "titre": "Dérogation d'intérêt général majeur (stockage d'eau, hydroélectricité)",
        "ancre": "intérêt général majeur",
        "articles": [26],
        "mots_code": ["intérêt général majeur", "2000/60/CE"],
    },
    {
        "id": "EAU-03",
        "act": "32000L0060",
        "ref": "Dir. 2000/60/CE, art. 9",
        "titre": "Principe de récupération des coûts des services liés à l'utilisation de l'eau",
        "ancre": "récupération des coûts des services liés à l'utilisation de l'eau",
        "articles": [30],
        "mots_code": ["récupération des coûts des services liés à l'utilisation de l'eau"],
    },
    {
        "id": "DEC-01",
        "act": "32008L0098",
        "ref": "Dir. 2008/98/CE, art. 4 & 13",
        "titre": "Hiérarchie des déchets et protection de la santé humaine",
        "ancre": "hiérarchie des déchets",
        "articles": [43],
        "mots_code": ["hiérarchie", "santé humaine"],
    },
    {
        "id": "DEC-02",
        "act": "32008L0098",
        "ref": "Dir. 2008/98/CE, art. 5 & 6",
        "titre": "Sous-produits et sortie du statut de déchet (économie circulaire)",
        "ancre": "fin du statut de déchet",
        "articles": [44],
        "mots_code": ["sous-produit", "cesse de plein droit d'être un déchet"],
    },
    {
        "id": "DEC-03",
        "act": "32008L0098",
        "ref": "Dir. 2008/98/CE, art. 8 & 22",
        "titre": "Responsabilité élargie du producteur (strict socle UE) et biodéchets",
        "ancre": "responsabilité élargie du producteur",
        "articles": [45, 48],
        "mots_code": ["responsabilité élargie du producteur", "biodéchets"],
    },
    {
        "id": "RESP-01",
        "act": "32004L0035",
        "ref": "Dir. 2004/35/CE, art. 1er, 5 & 6",
        "titre": "Responsabilité environnementale : prévention et réparation (pollueur-payeur)",
        "ancre": "dommage environnemental",
        "articles": [50],
        "mots_code": ["dommage environnemental", "prévention et de réparation"],
    },
    {
        "id": "RESP-02",
        "act": "32004L0035",
        "ref": "Dir. 2004/35/CE, art. 8 § 4",
        "titre": "Exonération permis et état des connaissances scientifiques",
        "ancre": "connaissances scientifiques",
        "articles": [51],
        "mots_code": ["connaissances scientifiques", "permis"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-ENV-01",
        "titre": "Fin du mille-feuille ICPE sous les seuils européens IED & permis unique en 6 mois",
        "articles": [13, 14, 15],
        "impact": "Libère des dizaines de milliers de PME et d'élevages du régime d'autorisation/enregistrement franco-français et réduit à 6 mois l'autorisation des grandes usines.",
    },
    {
        "id": "SP-ENV-02",
        "titre": "Abrogation du principe législatif de non-régression & recadrage strict du principe de précaution",
        "articles": [1, 2, 4],
        "impact": "100 % conforme à la Charte (CC 2016-737 DC) : met fin au blocage perpétuel des réformes et recadre la précaution sur les seuls dommages graves et irréversibles.",
    },
    {
        "id": "SP-ENV-03",
        "titre": "Abrogation des ~15 filières REP franco-françaises (loi AGEC) et du logo Triman",
        "articles": [45, 47],
        "impact": "Supprime des centaines de millions d'euros d'éco-contributions nationales non exigées par l'UE et rétablit la libre circulation des produits/emballages.",
    },
    {
        "id": "SP-ENV-04",
        "titre": "Activation pleine des dérogations UE RIIPM (Natura 2000) & Art. 4 § 7 (Eau / bassines)",
        "articles": [26, 37, 38, 39],
        "impact": "Débloque l'industrie stratégique, le nucléaire, les retenues d'eau agricoles et la protection des troupeaux tout en respectant exactement les directives Habitats et DCE.",
    },
    {
        "id": "SP-ENV-05",
        "titre": "Consultation électronique 30j/15j (+ accès mairie Art. 7 Charte) & dissolution de la CNDP",
        "articles": [6, 9, 10],
        "impact": "Supprime les enquêtes publiques papier interminables et la CNDP, tout en blindant la participation constitutionnelle (Art. 7 Charte).",
    },
    {
        "id": "SP-ENV-06",
        "titre": "Dissolution de la police autonome de l'OFB et de l'ADEME (taxes intégrées au budget)",
        "articles": [30, 42, 53],
        "impact": "Met fin aux contrôles armés intrusifs de l'OFB (retour à la gendarmerie sous procureur) et aux budgets parafiscaux opaques hors loi de finances.",
    },
    {
        "id": "SP-ENV-07",
        "titre": "Sortie automatique du statut de déchet pour l'industrie circulaire",
        "articles": [44],
        "impact": "Supprime l'autorisation préalable freinant le recyclage et la valorisation des sous-produits industriels.",
    },
    {
        "id": "SP-ENV-08",
        "titre": "Simplification de la police de l'eau (IOTA) et réutilisation libre des eaux traitées",
        "articles": [27, 29],
        "impact": "Libère l'entretien courant des fossés/drainages et l'irrigation par eaux usées traitées conforme au règlement UE 2020/741.",
    },
    {
        "id": "SP-ENV-09",
        "titre": "Suppression des BEGES nationaux, PCAET obligatoires et ZFE",
        "articles": [22, 31],
        "impact": "Allège drastiquement les obligations climat-bureaucratiques des PME et intercommunalités.",
    },
    {
        "id": "SP-ENV-10",
        "titre": "Défense permis & état des connaissances en responsabilité environnementale (Art. 8 § 4 UE)",
        "articles": [51],
        "impact": "Active l'option d'exonération de la directive 2004/35/CE que la France n'avait pas pleinement utilisée pour sécuriser les industriels de bonne foi.",
    },
    {
        "id": "SP-ENV-11",
        "titre": "Alignement strict sur l'EFSA pour les biotechnologies / NGT & REACH direct",
        "articles": [18, 21],
        "impact": "Met fin aux surtranspositions franco-françaises pénalisant la chimie et l'agriculture françaises.",
    },
    {
        "id": "SP-ENV-12",
        "titre": "Compression historique du Code de l'environnement (7 277 → 60 articles)",
        "articles": [56, 59],
        "impact": "Réduction de -99,17 % du volume normatif (-1 090 000+ mots supprimés).",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-ENV-01",
        "source": "Charte de l'environnement (Art. 1 à 7) — Contrôle du Conseil constitutionnel",
        "articles": [1, 2, 6, 13],
        "risque": (
            "Bien que le principe de non-régression n'ait pas valeur constitutionnelle (CC 2016-737 DC), le Conseil constitutionnel censure toute loi qui priverait de garanties légales les articles 1 à 7 de la Charte."
        ),
        "option": (
            "Le code blinde chaque article de la Charte : socle UE complet (IED, SEVESO, DCE, Déchets, REACH), précaution exacte Art. 5 (Art. 2), pollueur-payeur Art. 4 (Art. 50) et participation + mairie Art. 7 (Art. 6)."
        ),
    },
    {
        "id": "R-ENV-02",
        "source": "Présomption RIIPM & Directive Habitats (Art. 37 — CJUE)",
        "articles": [37],
        "risque": (
            "La CJUE exige que la dérogation RIIPM soit vérifiée au cas par cas quant à l'absence de solution alternative et aux mesures compensatoires."
        ),
        "option": (
            "L'art. 37 limite la présomption au seul critère d'intérêt public majeur (comme le règlement UE 2022/2577 pour les EnR et le Net-Zero Industry Act) tout en maintenant l'examen des alternatives et compensations."
        ),
    },
    {
        "id": "R-ENV-03",
        "source": "Abrogation des filières REP nationales AGEC (Art. 45)",
        "articles": [45],
        "risque": (
            "Les éco-organismes privés agréés créés depuis 2020 (bricolage, jouets, sport, bâtiment) devront liquider leurs contrats en cours."
        ),
        "option": (
            "Prévoir une période de clôture de 12 mois pour les contrats d'éco-organismes (Art. 57) ; zéro risque juridique UE car ces filières sont 100 % franco-françaises."
        ),
    },
    {
        "id": "R-ENV-04",
        "source": "Convention d'Aarhus & intérêt à agir des associations (Art. 10)",
        "articles": [9, 10],
        "risque": (
            "Un verrouillage trop strict de l'accès au juge des associations environnementales peut être attaqué sur le fondement de l'art. 9 § 3 de la Convention d'Aarhus."
        ),
        "option": (
            "L'art. 10 retient un seuil d'ancienneté modéré d'un an (validé par CC 2018-772 DC) et un lien territorial objectif, garantissant un accès large au juge tout en sanctionnant les seuls recours abusifs."
        ),
    },
    {
        "id": "R-ENV-05",
        "source": "Dissolution OFB / ADEME / CNDP & réorganisation administrative (Art. 42, 53, 58)",
        "articles": [42, 53, 58],
        "risque": (
            "Résistance institutionnelle et administrative lors du transfert des missions et des effectifs."
        ),
        "option": (
            "Transition encadrée sur 12 mois par décret en Conseil d'État (Art. 58) garantissant les droits acquis des agents."
        ),
    },
]
