"""
Amendements V3.3 — Réduction des renvois en bloc (risque R-05) par rédaction in extenso
des règles opérationnelles clés dans les articles 2 (plateformes 2024/2831), 82 (directives
particulières santé-sécurité) et 90 (comité d'entreprise européen 2009/38/CE).
"""
from __future__ import annotations

AMENDEMENTS_V33: dict[int, dict] = {
    2: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "V3.3 — Rédaction in extenso des règles clés de gestion algorithmique et de protection de la directive (UE) 2024/2831 (réduction du renvoi en bloc R-05).",
        "texte_ajout": (
            "5. En application des articles 7 à 14 de la directive (UE) 2024/2831, les plateformes de travail "
            "numériques respectent les règles impératives suivantes à l'égard de toute personne exécutant un travail "
            "par leur intermédiaire, quel que soit son statut :\n"
            "a) interdiction de traiter, au moyen de systèmes automatisés de surveillance ou de prise de décision, "
            "des données relatives à l'état émotionnel ou psychologique, aux conversations privées, aux activités "
            "exercées hors connexion, à la prédiction de l'exercice des droits fondamentaux ou syndicaux, aux données "
            "biométriques d'identification ou aux catégories particulières de données ;\n"
            "b) information écrite, claire et actualisée sur l'existence, le fonctionnement, les paramètres et le poids "
            "des systèmes automatisés de surveillance et de prise de décision affectant l'attribution des tâches, "
            "la rémunération, le temps de travail, l'évaluation ou la suspension du compte ;\n"
            "c) supervision humaine régulière de l'incidence de ces systèmes (au moins tous les deux ans) par des "
            "personnes disposant des compétences, de la formation et de l'autorité nécessaires pour annuler une "
            "décision automatisée ; interdiction de toute décision de restriction, de suspension ou de clôture de "
            "compte ou de licenciement prise exclusivement par un système automatisé ;\n"
            "d) droit pour la personne concernée d'obtenir sans retard injustifié une explication orale ou écrite "
            "de toute décision automatisée ayant une incidence sur ses conditions de travail, d'en demander la "
            "révision motivée par un interlocuteur humain dans un délai de deux semaines, et d'obtenir sa "
            "rectification ou une indemnisation en cas d'atteinte à ses droits.\n"
            "6. Les plateformes déclarent le travail exécuté par leur intermédiaire aux autorités compétentes et "
            "mettent à disposition des personnes concernées des canaux de communication sécurisés ; toute mesure de "
            "représailles à l'encontre d'une personne ayant exercé les droits prévus au présent article est interdite."
        ),
    },
    82: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "V3.3 — Explicitation in extenso des obligations opérationnelles clés des directives particulières santé-sécurité (réduction du renvoi en bloc R-05).",
        "texte_ajout": (
            "3. En particulier, l'employeur assure directement :\n"
            "a) la conformité, la maintenance et la vérification périodique des lieux de travail (issues de secours "
            "dégagées, aération, éclairage, installations sanitaires) et des équipements de travail, ainsi que la "
            "fourniture gratuite et l'entretien des équipements de protection individuelle indispensables ;\n"
            "b) la prévention des risques mécaniques, ergonomiques et physiques : limitation de la manutention "
            "manuelle à risque, aménagement des postes sur écran, respect des valeurs limites d'exposition au bruit, "
            "aux vibrations, aux champs électromagnétiques, aux rayonnements optiques ou ionisants et prévention "
            "des atmosphères explosives ;\n"
            "c) la substitution prioritaire ou, à défaut, le confinement en système clos et le respect strict des "
            "valeurs limites d'exposition pour les agents chimiques, biologiques, cancérigènes, mutagènes ou "
            "reprotoxiques et l'amiante, incluant la notification préalable des travaux exposant à l'amiante, "
            "la tenue des listes d'exposition et leur conservation pendant quarante ans après la fin de l'exposition "
            "conformément aux directives 2004/37/CE et 2009/148/CE ;\n"
            "d) la coordination de la sécurité sur les chantiers temporaires ou mobiles (désignation d'un "
            "coordonnateur et plan de sécurité lorsque plusieurs entreprises interviennent)."
        ),
    },
    90: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "V3.3 — Rédaction in extenso de la procédure du groupe spécial de négociation, du contenu minimal de l'accord et des prescriptions subsidiaires du CEE (directive 2009/38/CE).",
        "texte_ajout": (
            "4. Pour l'application du paragraphe 1, la direction centrale engage la négociation d'un accord instituant "
            "un comité d'entreprise européen de sa propre initiative ou sur demande écrite d'au moins cent salariés "
            "ou de leurs représentants relevant d'au moins deux établissements ou entreprises situés dans au moins "
            "deux États membres différents. Le groupe spécial de négociation est composé en proportion des effectifs "
            "de chaque État membre (un siège par tranche de dix pour cent d'effectif) et peut décider, à la majorité "
            "des deux tiers, de ne pas ouvrir ou de clore les négociations.\n"
            "5. L'accord écrit détermine librement le périmètre, la composition, les attributions, les modalités et "
            "la fréquence de l'information et de la consultation transnationales, les moyens financiers et la durée "
            "de l'accord. À défaut d'accord dans un délai de trois ans à compter de la demande, ou en cas de refus "
            "d'ouverture des négociations dans les six mois, le comité d'entreprise européen subsidiaire se réunit "
            "au moins une fois par an avec la direction centrale pour être informé et consulté sur l'évolution des "
            "activités, la situation économique et financière, l'emploi, les investissements, les transferts de "
            "production, les fusions ou les licenciements collectifs de dimension transnationale, ainsi que lors "
            "de circonstances exceptionnelles affectant considérablement les intérêts des salariés."
        ),
    },
}
