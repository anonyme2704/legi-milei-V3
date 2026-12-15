# -*- coding: utf-8 -*-
"""Matrice UE (4 exigences CELLAR), 10 souplesses et 3 risques résiduels — Code électoral minimal (V1.0)."""
from __future__ import annotations

EXIGENCES: list[dict] = [
    {"id": "ELE-01", "act": "31993L0109", "ref": "Dir. 93/109/CE, art. 1er & 3", "titre": "Droit de vote et d'éligibilité des citoyens UE au Parlement européen", "ancre": "parlement européen", "articles": [2, 39], "mots_code": ["93/109/CE", "Parlement européen"]},
    {"id": "ELE-02", "act": "31993L0109", "ref": "Dir. 93/109/CE, art. 4", "titre": "Interdiction du double vote aux élections européennes", "ancre": "double vote", "articles": [2], "mots_code": ["double vote", "93/109/CE"]},
    {"id": "ELE-03", "act": "31994L0080", "ref": "Dir. 94/80/CE, art. 1er & 3", "titre": "Droit de vote et d'éligibilité des citoyens UE aux élections municipales", "ancre": "élections municipales", "articles": [3], "mots_code": ["94/80/CE", "conseiller municipal"]},
    {"id": "ELE-04", "act": "31994L0080", "ref": "Dir. 94/80/CE, art. 5 § 3 (Art. 88-3 Const.)", "titre": "Réserve des fonctions exécutives (maire/adjoint) aux nationaux", "ancre": "exécutif municipal", "articles": [3], "mots_code": ["88-3", "maire"]},
]

SOUPLESSES: list[dict] = [
    {"id": "FLEX-ELE-01", "titre": "Fin du gaspillage de propagande papier obligatoire (~150 M€ économisés par cycle)", "articles": [18, 19], "impact": "Portail officiel neutre + envoi papier gratuit sur demande uniquement."},
    {"id": "FLEX-ELE-02", "titre": "Procuration 100 % numérique certifiée & vote anticipé 3 jours en mairie sous urne scellée", "articles": [15, 16], "impact": "Réduit massivement l'abstention sans compromettre la sincérité du scrutin."},
    {"id": "FLEX-ELE-03", "titre": "Open data bureau par bureau dès le soir du scrutin & comptabilisation du vote blanc", "articles": [14, 17], "impact": "Vérifiabilité citoyenne totale des résultats et reconnaissance pleine du vote blanc."},
    {"id": "FLEX-ELE-04", "titre": "Casier judiciaire B2 vierge exigé pour corruption/crimes & non-cumul strict des exécutifs", "articles": [7, 10], "impact": "Exemplarité et disponibilité réelle des élus."},
    {"id": "FLEX-ELE-05", "titre": "Open data temps réel des comptes de campagne (> 1 000 €) & droit à l'erreur comptable mineure", "articles": [27, 28, 30], "impact": "Fin du formalisme piège CNCCFP tout en renforçant la transparence citoyenne."},
    {"id": "FLEX-ELE-06", "titre": "Inscription automatique REU jusqu'à 15j avant le vote & pièce d'identité obligatoire partout", "articles": [4, 5, 13], "impact": "Simplicité pour l'électeur et sécurité maximale contre la fraude."},
    {"id": "FLEX-ELE-07", "titre": "Liberté d'expression politique (Art. 11 DDHC) & transparence open data des sondages", "articles": [20, 21, 22], "impact": "Fin du minutage bureaucratique permanent hors campagne officielle."},
    {"id": "FLEX-ELE-08", "titre": "Contentieux électoral local tranché en 60 jours maximum", "articles": [42, 43], "impact": "Fin des annulations tardives 18 mois après l'élection."},
    {"id": "FLEX-ELE-09", "titre": "Règle de loyauté démocratique : zéro changement de mode de scrutin dans l'année du vote", "articles": [45, 51], "impact": "Fin des manipulations électorales opportunistes de dernière minute."},
    {"id": "FLEX-ELE-10", "titre": "Suppression des 3 commissions électorales consultatives redondantes & sobriété (-30 % élus)", "articles": [34, 38], "impact": "Économie budgétaire et cohérence complète avec le CGCT minimal."},
]

RISQUES_RESIDUELS: list[dict] = [
    {"id": "RISK-ELE-01", "source": "Art. 6 & 25 Constitution — Domaine de la loi organique", "articles": [12, 35, 36], "risque": "L'élection présidentielle et le régime organique des parlementaires relèvent de la loi organique.", "option": "L'article 12 réserve expressément le domaine organique, rendant le Code électoral minimal 100 % adoptable par simple loi ordinaire."},
    {"id": "RISK-ELE-02", "source": "Art. 6 DDHC (CC 2017-752 DC) — Exigence de casier B2 vierge pour les candidats", "articles": [7], "risque": "Le Conseil constitutionnel censure une inéligibilité automatique non prononcée par un juge pénal.", "option": "L'article 7 vise précisément les condamnations pénales définitives assorties d'une peine d'inéligibilité prononcée par le juge, 100 % conforme à la jurisprudence constitutionnelle."},
    {"id": "RISK-ELE-03", "source": "Fracture numérique — Fin de l'envoi papier massif de propagande", "articles": [18], "risque": "Critique possible concernant l'accès à l'information des électeurs âgés sans internet.", "option": "L'envoi papier reste 100 % gratuit sur simple demande et les professions de foi sont librement disponibles en mairie et dans chaque bureau de vote."},
]
