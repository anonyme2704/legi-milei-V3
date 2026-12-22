# -*- coding: utf-8 -*-
"""Matrice UE (2 exigences CELLAR Dir. 2013/48), 8 souplesses et 3 risques résiduels — Justice militaire & Service national minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "JMIL-01", "act": "32013L0048", "ref": "Dir. 2013/48/UE, art. 3", "titre": "Droit d'accès à un avocat pour tout militaire poursuivi", "ancre": "accès à un avocat", "articles": [8], "mots_code": ["2013/48", "avocat"]},
    {"id": "JMIL-02", "act": "32013L0048", "ref": "Dir. 2013/48/UE, art. 4", "titre": "Confidentialité des entretiens entre le militaire poursuivi et son avocat", "ancre": "confidentialité", "articles": [8], "mots_code": ["2013/48", "confidentialité"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-JMIL-01", "titre": "Fusion de 2 codes (1 357 → 40 art., -96,8 %) & abrogation des 600 articles obsolètes de la conscription de 1971", "articles": [21, 39], "impact": "Nettoyage intégral d'un code fantôme suspendu depuis 1997 tout en préservant la capacité souveraine de mobilisation."},
    {"id": "FLEX-JMIL-02", "titre": "Juridictions spécialisées indépendantes en temps de paix & tribunaux aux armées uniquement en temps de guerre", "articles": [2, 3, 4], "impact": "Garantie pleine d'impartialité (Art. 6 CEDH) sans justice d'exception en temps de paix."},
    {"id": "FLEX-JMIL-03", "titre": "Protection juridique opérationnelle des militaires en OPEX et missions intérieures", "articles": [17, 18], "impact": "Sécurise l'usage légitime de la force dans le respect strict des règles d'engagement et du droit international humanitaire."},
    {"id": "FLEX-JMIL-04", "titre": "Recensement citoyen 100 % automatique (zéro démarche en mairie) & JDC numérique", "articles": [22, 23], "impact": "Supprime une formalité administrative archaïque pour 800 000 jeunes par an."},
    {"id": "FLEX-JMIL-05", "titre": "Abrogation du SNU obligatoire coûteux au profit du service militaire volontaire & de la réserve", "articles": [24, 25, 26], "impact": "Économise des milliards d'euros au profit d'engagements volontaires utiles à la défense et aux territoires."},
    {"id": "FLEX-JMIL-06", "titre": "Service civique recentré, sobre et évalué sur résultats", "articles": [27], "impact": "Met fin aux dérives bureaucratiques et aux subventions opaques."},
    {"id": "FLEX-JMIL-07", "titre": "Discipline militaire claire, rapide et fermeté absolue contre la trahison et la désertion", "articles": [11, 12, 13, 14], "impact": "Cohésion des armées préservée avec voies de recours rapides."},
    {"id": "FLEX-JMIL-08", "titre": "Mobilisation générale souveraine activable par la loi en cas d'agression (Art. 35 Const.)", "articles": [28, 29], "impact": "Capacité de défense de la Nation intacte sans bureaucratie permanente."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-JMIL-01", "source": "Art. 6 CEDH (Ergin / Cooper) — Indépendance des juridictions militaires", "articles": [2, 3, 4], "risque": "La CEDH interdit le jugement de civils par des tribunaux militaires et exige l'indépendance statutaire des juges.", "option": "En temps de paix, seules des formations spécialisées de magistrats judiciaires indépendants jugent les militaires (art. 2), et les civils ne sont jamais justiciables des tribunaux aux armées (art. 4)."},
    {"id": "RISK-JMIL-02", "source": "Conventions de Genève & Statut de Rome — Crimes de guerre en OPEX", "articles": [17, 18], "risque": "La protection opérationnelle des soldats ne peut jamais couvrir les crimes de guerre ni les violations graves du droit international humanitaire.", "option": "L'article 17 exclut expressément tout acte manifestement illégal ou contraire aux Conventions de Genève."},
    {"id": "RISK-JMIL-03", "source": "Art. 15 & 35 Constitution — Prérogatives du Président et du Parlement", "articles": [1, 28], "risque": "Le chef des armées et l'autorisation parlementaire de déclaration de guerre relèvent de la Constitution.", "option": "Les articles 1 et 28 s'inscrivent strictement dans le cadre constitutionnel sans aucune modification."},
]
