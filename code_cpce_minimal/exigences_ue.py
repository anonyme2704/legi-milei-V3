# -*- coding: utf-8 -*-
"""
Matrice des 15 exigences UE ancrées verbatim dans les 4 directives CELLAR,
9 souplesses libérales activées, et 4 risques résiduels documentés
pour le Code des postes et des communications électroniques (CPCE) minimal (V1.0 — 50 articles).
"""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {
        "id": "TEL-01",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 12",
        "titre": "Régime de l'autorisation générale (fin des licences préalables)",
        "ancre": "autorisation générale",
        "articles": [1, 3],
        "mots_code": ["autorisation générale", "notification"],
    },
    {
        "id": "TEL-02",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 49 & 51",
        "titre": "Spectre : durée minimale 15-20 ans et cession/location libre",
        "ancre": "quinze ans",
        "articles": [4, 5],
        "mots_code": ["quinze ans", "vingt ans", "céder ou louer"],
    },
    {
        "id": "TEL-03",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 57",
        "titre": "Déploiement sans permis des points d'accès sans fil à portée limitée (5G)",
        "ancre": "points d'accès sans fil à portée limitée",
        "articles": [6],
        "mots_code": ["points d'accès sans fil à portée limitée", "dispensé"],
    },
    {
        "id": "TEL-04",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 60, 61 & 67",
        "titre": "Interconnexion et régulation asymétrique limitée aux opérateurs PSM",
        "ancre": "entreprises puissantes sur le marché",
        "articles": [13, 14],
        "mots_code": ["interconnexion", "puissance significative"],
    },
    {
        "id": "TEL-05",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 76",
        "titre": "Exemption réglementaire des co-investissements très haute capacité",
        "ancre": "co-investissement",
        "articles": [15],
        "mots_code": ["co-investissement", "très haute capacité"],
    },
    {
        "id": "TEL-06",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 84 & 85",
        "titre": "Service universel minimal : haut débit abordable et voix",
        "ancre": "service d'accès adéquat à l'internet à haut débit",
        "articles": [19],
        "mots_code": ["service d'accès adéquat à l'internet à haut débit", "prix abordable"],
    },
    {
        "id": "TEL-07",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 102 & 105",
        "titre": "Récapitulatif contractuel UE et durée maximale 24 mois",
        "ancre": "récapitulatif contractuel",
        "articles": [25, 26],
        "mots_code": ["récapitulatif contractuel", "vingt-quatre mois"],
    },
    {
        "id": "TEL-08",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 106",
        "titre": "Portabilité gratuite des numéros et changement FAI en 1 jour ouvrable",
        "ancre": "un jour ouvrable",
        "articles": [18, 27],
        "mots_code": ["un jour ouvrable", "sans frais"],
    },
    {
        "id": "TEL-09",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 109 & 110",
        "titre": "Appels d'urgence 112 gratuits, localisation et alerte publique",
        "ancre": "numéro d'urgence unique européen",
        "articles": [20, 21],
        "mots_code": ["112", "localisation de l'appelant", "alertes publiques"],
    },
    {
        "id": "TEL-10",
        "act": "32018L1972",
        "ref": "Dir. (UE) 2018/1972, art. 5, 26 & 31",
        "titre": "Régulateur indépendant (ARCEP), règlement de différends 4 mois et recours",
        "ancre": "quatre mois",
        "articles": [42, 43, 44],
        "mots_code": ["quatre mois", "indépendante", "recours effectif"],
    },
    {
        "id": "EPRIV-01",
        "act": "32002L0058",
        "ref": "Dir. 2002/58/CE, art. 5 & 6",
        "titre": "Confidentialité des communications et effacement/anonymisation du trafic",
        "ancre": "confidentialité des communications",
        "articles": [28, 29, 30],
        "mots_code": ["confidentialité des communications", "données relatives au trafic"],
    },
    {
        "id": "EPRIV-02",
        "act": "32002L0058",
        "ref": "Dir. 2002/58/CE, art. 13",
        "titre": "Prospection directe électronique (consentement préalable / exception clients)",
        "ancre": "prospection directe",
        "articles": [31],
        "mots_code": ["prospection directe", "consentement préalable"],
    },
    {
        "id": "POST-01",
        "act": "31997L0067",
        "ref": "Dir. 97/67/CE, art. 3",
        "titre": "Service universel postal 5 jours ouvrables/semaine (2 kg / colis 10 kg)",
        "ancre": "pas moins de cinq jours par semaine",
        "articles": [35],
        "mots_code": ["cinq jours ouvrables par semaine", "deux kilogrammes", "dix kilogrammes"],
    },
    {
        "id": "POST-02",
        "act": "32008L0006",
        "ref": "Dir. 2008/6/CE (mod. 97/67), art. 7",
        "titre": "Fin de tout droit exclusif ou spécial postal (ouverture totale)",
        "ancre": "droits exclusifs ou spéciaux",
        "articles": [34, 36],
        "mots_code": ["aucun droit exclusif ou spécial", "appel d'offres"],
    },
    {
        "id": "POST-03",
        "act": "32008L0006",
        "ref": "Dir. 2008/6/CE (mod. 97/67), art. 11 bis & 12",
        "titre": "Accès aux infrastructures postales et tarifs orientés sur les coûts",
        "ancre": "orientés sur les coûts",
        "articles": [37, 38, 39],
        "mots_code": ["orientés sur les coûts", "infrastructure postale"],
    },
]

SOUPLESSES: list[dict] = [
    {
        "id": "SP-CPCE-01",
        "titre": "Service universel postal ramené de 6 à 5 jours/semaine (strict plancher UE)",
        "articles": [35],
        "impact": "Supprime la surtransposition française de distribution le samedi, réduisant fortement le déficit du service universel postal.",
    },
    {
        "id": "SP-CPCE-02",
        "titre": "Fin du monopole légal de La Poste et du maillage imposé de 17 000 points",
        "articles": [36, 40],
        "impact": "Ouverture par appel d'offres concurrentiel et contractualisation transparente des missions locales d'aménagement du territoire.",
    },
    {
        "id": "SP-CPCE-03",
        "titre": "Exemption réglementaire des co-investissements fibre (Art. 76 CCEE)",
        "articles": [15],
        "impact": "Sécurise le retour sur investissement privé dans la fibre optique sans encadrement tarifaire supplémentaire.",
    },
    {
        "id": "SP-CPCE-04",
        "titre": "Déploiement sans permis des petites cellules 5G et application directe du GIA",
        "articles": [6, 7, 11],
        "impact": "Accélère le déploiement 5G/fibre, interdit les moratoires locaux illégaux et supprime les doublons nationaux avec le règlement GIA 2024/1309.",
    },
    {
        "id": "SP-CPCE-05",
        "titre": "Marché secondaire libre des fréquences (cession & location)",
        "articles": [5, 8],
        "impact": "Optimise l'allocation du spectre radioélectrique et autorise le partage libre de réseaux sans autorisation préalable.",
    },
    {
        "id": "SP-CPCE-06",
        "titre": "Suppression du fonds parafiscal de service universel et des cabines/annuaires",
        "articles": [19, 46],
        "impact": "Remplace les prélèvements sectoriels opaques par une aide sociale budgétaire ciblée et plafonne les taxes télécoms aux seuls coûts administratifs UE.",
    },
    {
        "id": "SP-CPCE-07",
        "titre": "Suppression de Bloctel au profit des règles ePrivacy et du filtrage natif",
        "articles": [31],
        "impact": "Supprime un dispositif étatique coûteux et peu efficace au profit de la directive 2002/58/CE et des filtres opérateurs.",
    },
    {
        "id": "SP-CPCE-08",
        "titre": "Garantie constitutionnelle de liberté de communication et de chiffrement",
        "articles": [24, 33],
        "impact": "Interdit tout blocage administratif sans juge (CC Hadopi/Avia) et protège le chiffrement de bout en bout.",
    },
    {
        "id": "SP-CPCE-09",
        "titre": "Mise en conformité CJUE (La Quadrature du Net) sur la conservation des données",
        "articles": [30],
        "impact": "Met fin à l'insécurité juridique permanente des procédures pénales liée à la conservation généralisée illégale.",
    },
]

RISQUES: list[dict] = [
    {
        "id": "R-CPCE-01",
        "source": "Aménagement du territoire & La Poste (Art. 35, 36, 40)",
        "articles": [35, 36, 40],
        "risque": (
            "La fin de la distribution obligatoire le samedi (passage à 5j/7) et du seuil légal de 17 000 points de contact peut susciter une opposition politique des élus ruraux."
        ),
        "option": (
            "100 % conforme à la directive 97/67/CE (5j/7) et à l'art. 72 Const. ; les collectivités restent libres de cofinancer localement des relais multi-services par contrat transparent."
        ),
    },
    {
        "id": "R-CPCE-02",
        "source": "Enquêtes pénales & renseignement (CJUE La Quadrature du Net, Art. 30)",
        "articles": [30],
        "risque": (
            "L'interdiction de la conservation généralisée permanente réduit les données historiques disponibles pour les enquêtes de délinquance moyenne."
        ),
        "option": (
            "Obligation incontournable du droit de l'UE (CJUE) et du Conseil d'État (French Data Network) : l'art. 30 maintient la conservation des identités/IP, le gel rapide (quick freeze) et l'injonction sécurité nationale."
        ),
    },
    {
        "id": "R-CPCE-03",
        "source": "Transition cuivre → fibre (Art. 16)",
        "articles": [16],
        "risque": (
            "L'accélération de l'extinction du réseau cuivre peut exposer les derniers abonnés ruraux ou seniors sans solution de raccordement final."
        ),
        "option": (
            "L'art. 16 conditionne l'extinction par zone à la disponibilité effective d'un réseau très haute capacité et au préavis UE de l'art. 81 CCEE."
        ),
    },
    {
        "id": "R-CPCE-04",
        "source": "Suppression de Bloctel (Art. 31)",
        "articles": [31],
        "risque": (
            "La suppression de la liste étatique Bloctel peut être perçue comme un relâchement face au démarchage téléphonique abusif."
        ),
        "option": (
            "Compensée par le maintien de l'opt-in ePrivacy pour les appels automatisés/SMS et l'authentification des numéros/filtrage natif par les opérateurs."
        ),
    },
]
