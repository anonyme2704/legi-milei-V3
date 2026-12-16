# -*- coding: utf-8 -*-
"""
Amendements V4.2 — Stress-test massif de jurisprudence Round 4 (DeepSeek R4 10K).

Colmate trois clusters de lacunes réelles sans créer aucun nouvel article :
- Art. 45 / 46 : précision du calcul de l'indemnité de congés payés acquis pendant
  l'arrêt maladie (règle du dixième ou du maintien, dans la limite de 80 % de la
  rémunération pour les arrêts hors accident du travail ou maladie professionnelle).
- Art. 56 : reprise des contrats de travail en cas de transfert d'une activité à une
  personne publique gérant un service public administratif (proposition d'un contrat
  de droit public reprenant les clauses substantielles).
- Art. 75 / 83 / 98 : procédure accélérée au fond de contestation de l'avis d'inaptitude
  ou des avis du médecin du travail devant le conseil de prud'hommes ou la chambre sociale
  du tribunal judiciaire (délai de 15 jours, désignation possible d'un médecin inspecteur
  du travail).
"""
from __future__ import annotations

AMENDEMENTS_V42: dict[int, dict] = {
    45: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "V4.2 (Stress-test R4) — Précision de la règle de calcul de l'indemnité de congés payés (dixième ou maintien de salaire) et renvoi à l'article 46 pour les périodes d'arrêt maladie.",
        "remplacements": [
            (
                "Pendant le congé, le salarié perçoit sa rémunération normale.",
                "Pendant le congé, le salarié perçoit sa rémunération normale. L'indemnité de congé payé est égale au dixième de la rémunération brute totale perçue au cours de la période de référence, sans pouvoir être inférieure à la rémunération qu'il aurait perçue s'il avait continué à travailler (règle du maintien), sous réserve des modalités prévues à l'article 46 pour les périodes d'arrêt maladie.",
            ),
        ],
    },
    46: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "V4.2 (Stress-test R4) — Précision du calcul de l'indemnité de congés payés acquis pendant l'arrêt maladie (règle du dixième / maintien dans la limite de 80 % de la rémunération hors accident du travail ou maladie professionnelle).",
        "texte_ajout": "3. Pour le calcul de l'indemnité de congé payé selon la règle du dixième ou du maintien prévue à l'article 45, la rémunération afférente aux périodes d'arrêt de travail pour maladie ou accident d'origine non professionnelle est prise en compte dans la limite de 80 % de la rémunération correspondant à ces périodes ; les arrêts pour accident du travail ou maladie professionnelle sont pris en compte sans réduction.",
    },
    56: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "V4.2 (Stress-test R4) — Reprise des contrats de travail en cas de transfert d'une entité économique à une personne publique gérant un service public administratif (proposition d'un contrat de droit public reprenant les clauses substantielles).",
        "texte_ajout": "Lorsque l'activité d'une entité économique employant des salariés de droit privé est transférée à une personne publique gérant un service public administratif, celle-ci propose aux salariés concernés un contrat de droit public, à durée déterminée ou indéterminée selon la nature du contrat dont ils sont titulaires, reprenant les clauses substantielles de leur contrat antérieur, notamment celles relatives à la rémunération. En cas de refus du salarié d'accepter le contrat proposé, son contrat prend fin de plein droit et la personne publique applique les dispositions relatives aux agents licenciés prévues par le droit du travail et par leur contrat.",
    },
    75: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "V4.2 (Stress-test R4) — Procédure accélérée de contestation de l'avis d'inaptitude du médecin du travail dans un délai de quinze jours avec désignation possible d'un médecin inspecteur du travail.",
        "texte_ajout": "L'employeur ou le salarié peut contester l'avis d'inaptitude, les propositions ou les conclusions écrites du médecin du travail ou du médecin agréé dans un délai de quinze jours à compter de leur notification, selon la procédure accélérée au fond devant le conseil de prud'hommes ou la chambre sociale du tribunal judiciaire mentionnée à l'article 98. Le juge peut désigner un médecin inspecteur du travail pour procéder à toute mesure d'instruction ; sa décision se substitue aux éléments contestés.",
    },
    83: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "V4.2 (Stress-test R4) — Articulation du suivi médical avec la contestation accélérée des avis du médecin du travail (délai de quinze jours, médecin inspecteur du travail).",
        "texte_ajout": "Les avis, propositions ou conclusions écrits émis par le médecin du travail ou le médecin agréé peuvent être contestés dans un délai de quinze jours selon la procédure accélérée prévue aux articles 75 et 98, le juge pouvant désigner un médecin inspecteur du travail.",
    },
    98: {
        "type_v3": ["CORRECTION"],
        "motif_v3": "V4.2 (Stress-test R4) — Compétence et procédure accélérée au fond en quinze jours pour la contestation des avis du médecin du travail, avec désignation possible d'un médecin inspecteur du travail.",
        "texte_ajout": "Les contestations portant sur les avis, propositions ou conclusions du médecin du travail, notamment en matière d'inaptitude, sont jugées selon la procédure accélérée au fond sur saisine formée dans un délai de quinze jours devant le conseil de prud'hommes ou la chambre sociale du tribunal judiciaire ; le juge peut désigner un médecin inspecteur du travail.",
    },
}
