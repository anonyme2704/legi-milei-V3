# -*- coding: utf-8 -*-
"""
Amendements V4.0 — Issus du pilote Stress-Test Cas Réels + Red Team / Blue Team (Anthropic Sonnet 5.5 / Opus 5.5).

Colmate 4 failles critiques identifiées en audit adversarial :
- T-01 : Textualisation normative exhaustive de la liste d'ordre public (art. 3) + neutralisation des intitulés (CJUE C-361/88).
- T-02 : Légalité constitutionnelle des sanctions (art. 8 DDHC / art. 34 Const.) via plafonds, contradictoire et incriminations pénales strictes (art. 99, 104, 105) + réserve Von Colson / Marshall II (art. 101 § 2, 102 § 3).
- T-03 : Valeurs techniques de référence (art. 106) pour éviter la rupture des législations externes indexées sur le SMIC/35h (Sécu, trimestres, allègements) sans rétablir ni SMIC ni 35h dans la relation de travail.
- R-12 : Articulation de la prescription de 6 mois (art. 76) avec le plancher UE de 3 ans en égalité de rémunération (Dir. 2023/970, art. 60 § 2).
"""
from __future__ import annotations

AMENDEMENTS_V4: dict[int, dict] = {
    3: {
        "type_v3": ["CONFORMITE_UE", "SECURITE_JURIDIQUE"],
        "motif_v3": "V4.0 (T-01) — Liste textuelle exhaustive des articles d'ordre public, clause d'ordre public partiel, réserve de faveur et neutralisation normative des intitulés (CJUE C-361/88).",
        "remplacements": [
            (
                "1. Les dispositions du présent code expressément qualifiées d'ordre public s'imposent à tout contrat et à tout accord collectif.\n"
                "2. Toutes les autres dispositions du présent code ont un caractère supplétif : elles ne s'appliquent qu'à défaut de stipulation contraire du contrat individuel de travail ou d'un accord d'entreprise.",
                "1. Sont d'ordre public et s'imposent à tout contrat et à tout accord collectif les articles 1er à 18, le paragraphe 2 de l'article 19, les articles 20 à 25, 27 à 36, 38 à 46, 48 à 50, 52, 54 à 61, 65 à 67, 70 à 88, 90, 92 à 94, 96 et 98 à 106.\n"
                "2. Les autres dispositions du présent code ont un caractère supplétif : elles ne s'appliquent qu'à défaut de stipulation contraire du contrat individuel de travail ou d'un accord d'entreprise. Lorsqu'un article d'ordre public renvoie lui-même au contrat ou à l'accord la fixation d'un élément, seul cet élément est librement convenu, dans les limites que l'article fixe.\n"
                "2 bis. Les dispositions d'ordre public ne font pas obstacle aux stipulations plus favorables aux salariés. Les intitulés des livres, titres et articles du présent code sont dépourvus de portée normative.",
            ),
        ],
    },
    76: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "V4.0 (R-12) — Réserve de la prescription triennale (art. 60 § 2) pour les nullités rattachées à l'égalité de rémunération (Dir. 2023/970, art. 21).",
        "texte_ajout": "Par exception, l'action en nullité fondée sur l'article 66, a), lorsqu'elle se rattache à l'égalité de rémunération, est soumise aux paragraphes 2 et 3 de l'article 60.",
    },
    99: {
        "type_v3": ["CONSTITUTIONNEL", "CONFORMITE_UE"],
        "motif_v3": "V4.0 (T-02) — Renvoi explicite aux barèmes légaux d'amendes administratives et civiles (art. 104) et aux incriminations pénales strictes (art. 105) pour satisfaire Art. 8 DDHC, Art. 34 Const. et 8 directives UE.",
        "remplacements": [
            (
                "1. Les infractions aux dispositions d'ordre public du présent code sont sanctionnées par des amendes civiles ou administratives effectives, proportionnées et dissuasives, prononcées, le cas échéant, après la mise en demeure prévue à l'article 96. Les sanctions pénales sont exclusivement réservées au travail forcé (article 6), au travail dissimulé frauduleux, aux manquements délibérés ayant directement exposé un salarié à un danger mortel ou à une atteinte grave à son intégrité physique et à l'emploi intentionnel de ressortissants de pays tiers en séjour irrégulier dans les circonstances énumérées à l'article 9 de la directive 2009/52/CE.",
                "1. Les manquements aux dispositions d'ordre public du présent code, y compris en matière d'égalité de rémunération, sont passibles des amendes administratives et civiles prévues à l'article 104, prononcées le cas échéant après la mise en demeure prévue à l'article 96. Seuls les faits énumérés à l'article 105, notamment ceux visés à l'article 9 de la directive 2009/52/CE, constituent des infractions pénales.",
            ),
            (
                "3. Sont également passibles d'amendes la personne qui entrave ou tente d'entraver un signalement, exerce des représailles, intente une procédure abusive contre un lanceur d'alerte ou manque à l'obligation de confidentialité de l'article 12, ainsi que l'auteur d'un signalement sciemment faux, qui répare en outre le dommage causé. Les manquements à l'égalité de rémunération sont punis d'amendes dissuasives.",
                "3. Est passible de l'amende civile prévue au paragraphe 4 de l'article 104 toute personne qui entrave ou tente d'entraver un signalement, exerce des représailles, intente une procédure abusive contre un lanceur d'alerte ou méconnaît l'obligation de confidentialité de l'article 12. L'est également l'auteur d'un signalement sciemment faux, qui répare en outre le dommage causé.",
            ),
        ],
    },
    101: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "V4.0 (T-02) — Réserve Von Colson / Marshall II / Dir. 2023/970 art. 16 : réparation intégrale du préjudice moral sans plafond a priori en discrimination, harcèlement, inégalité salariale et représailles.",
        "remplacements": [
            (
                "2. Le préjudice n'est jamais présumé : sa réparation suppose la preuve d'un dommage certain et de son lien avec le manquement, sous réserve des indemnités forfaitaires prévues par le présent code.",
                "2. Le préjudice n'est jamais présumé : sa réparation suppose la preuve d'un dommage certain et de son lien avec le manquement, sous réserve des indemnités forfaitaires prévues par le présent code. Toutefois, la seule constatation d'une discrimination, d'un harcèlement, d'une inégalité de rémunération ou de représailles au sens des articles 7 à 13 ouvre droit à la réparation du préjudice moral ; la réparation de ces atteintes est intégrale et ne peut être limitée par un plafond fixé à l'avance.",
            ),
        ],
    },
    102: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "V4.0 (T-02) — Articulation de la prohibition des peines privées avec les amendes légales de l'article 104 et la réparation intégrale de l'article 101 § 2.",
        "remplacements": [
            (
                "3. Aucune peine privée ni aucun dommage et intérêt punitif ne peut être prononcé.",
                "3. Aucune peine privée ni aucun dommage et intérêt punitif ne peut être prononcé, sans préjudice des amendes prévues à l'article 104 et de la réparation intégrale prévue au paragraphe 2 de l'article 101.",
            ),
        ],
    },
    104: {
        "type_v3": ["CONSTITUTIONNEL", "CONFORMITE_UE"],
        "motif_v3": "V4.0 (T-02) — Création de l'article 104 fixant autorité compétente, plafonds, contradictoire, prescription, recours et non-cumul des amendes administratives et civiles (Art. 8 DDHC, Art. 34 Const., 8 directives UE).",
        "num": 104,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre V — Interprétation, articulation avec le droit commun et dispositions finales",
        "titre": "Amendes administratives et civiles",
        "nature": "ORDRE_PUBLIC_CONSTITUTION",
        "sources_ue": [
            "Dir. 2000/78/CE art. 17 ; Dir. 2000/43/CE art. 15 ; Dir. 2006/54/CE art. 25 ; Dir. 2023/970 art. 23 ; Dir. 2019/1937 art. 23 ; Dir. 2009/52/CE art. 5 ; Dir. 2014/67 art. 20 ; Dir. 2019/1152 art. 19",
        ],
        "sources_const_juris": ["Art. 8 DDHC (légalité des sanctions)", "Art. 34 Const. (compétence législative)", "CC 88-248 DC"],
        "replaces_old": "L. 8115-1 à L. 8115-8 et sanctions administratives dispersées",
        "surtranspositions_supprimees": "Unification en un seul barème lisible avec contradictoire garanti",
        "texte": (
            "1. L'autorité administrative compétente peut, sur le rapport d'un agent de contrôle de l'inspection du travail, prononcer à l'encontre de l'employeur une amende administrative en cas de manquement aux articles 2, 6 à 10, 12, 16, au paragraphe 2 de l'article 19, aux articles 20, 22 à 25, 27 à 32, 35, 36, 38 à 46, 48 à 50, 55 à 59, 72, 73, 77 à 84, 86 et 90.\n"
            "2. Le montant maximal de l'amende est de 4 000 euros par salarié concerné, et de 10 000 euros par salarié concerné pour les manquements aux articles 7, 9, 10 et 12. Il est doublé en cas de nouveau manquement de même nature dans un délai de deux ans. Pour les manquements qui ne concernent pas des salariés déterminés, le maximum est de 50 000 euros.\n"
            "3. Pour fixer le montant, l'autorité tient compte des circonstances et de la gravité du manquement, du comportement de son auteur, notamment sa bonne foi, ainsi que de ses ressources et de ses charges. Elle informe préalablement l'intéressé, par écrit, du manquement retenu et de la sanction envisagée, et l'invite à présenter ses observations dans un délai de quinze jours. L'action se prescrit par deux ans à compter du manquement. La décision, motivée, est susceptible d'un recours de pleine juridiction devant le juge administratif.\n"
            "4. Lorsqu'une disposition du présent code prévoit une amende civile, celle-ci est prononcée par le juge judiciaire saisi du litige, à la demande d'une partie ou du ministère public. Son montant ne peut excéder 60 000 euros pour une personne physique et 300 000 euros pour une personne morale.\n"
            "5. Lorsqu'un même manquement est susceptible de plusieurs sanctions, le montant global prononcé ne peut dépasser le montant le plus élevé de l'une des sanctions encourues."
        ),
    },
    105: {
        "type_v3": ["CONSTITUTIONNEL", "CONFORMITE_UE"],
        "motif_v3": "V4.0 (T-02) — Incriminations pénales strictes (travail forcé, travail dissimulé, emploi illégal d'étrangers Dir. 2009/52, exposition délibérée à un danger mortel) évitant toute abrogation pénale accidentelle.",
        "num": 105,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre V — Interprétation, articulation avec le droit commun et dispositions finales",
        "titre": "Infractions pénales strictes",
        "nature": "ORDRE_PUBLIC_UE",
        "sources_ue": ["Dir. 2009/52/CE art. 9 (sanctions pénales emploi irrégulier)"],
        "sources_const_juris": ["Art. 8 DDHC (légalité des délits et des peines)"],
        "replaces_old": "L. 8224-1, L. 8256-2 et ~300 incriminations pénales bureaucratiques supprimées",
        "surtranspositions_supprimees": "Dépénalisation des infractions purement administratives",
        "texte": (
            "1. Le travail forcé (article 6) est réprimé dans les conditions du code pénal minimal.\n"
            "2. Est puni de trois ans d'emprisonnement et de 45 000 euros d'amende le travail dissimulé. Constitue un travail dissimulé le fait de se soustraire intentionnellement à la déclaration préalable à l'embauche d'un salarié, à la déclaration des salaires et cotisations aux organismes de recouvrement, ou aux obligations d'immatriculation pour une activité à but lucratif.\n"
            "3. Est puni de cinq ans d'emprisonnement et de 15 000 euros d'amende, appliquée autant de fois qu'il y a d'étrangers concernés, l'emploi intentionnel d'un ressortissant de pays tiers en séjour irrégulier dans l'une des circonstances énumérées à l'article 9 de la directive 2009/52/CE.\n"
            "4. Les manquements délibérés ayant directement exposé un salarié à un danger mortel ou ayant porté gravement atteinte à son intégrité physique sont réprimés conformément au code pénal minimal.\n"
            "5. Les personnes morales encourent la responsabilité pénale prévue par le code pénal minimal ainsi que les peines d'exclusion prévues au paragraphe 4 de l'article 99.\n6. Le harcèlement moral au travail est puni de deux ans d'emprisonnement et de 30 000 euros d'amende."
        ),
    },
    106: {
        "type_v3": ["SECURITE_JURIDIQUE"],
        "motif_v3": "V4.0 (T-03) — Valeurs techniques de référence pour les législations externes (Sécu, cotisations, trimestres retraite, apprentissage) afin d'éviter tout effet de bord sans rétablir ni SMIC ni 35h dans la relation de travail.",
        "num": 106,
        "livre": "Livre VI — Santé-sécurité, représentation (>= 50), négociation et contentieux",
        "titre_section": "Titre V — Interprétation, articulation avec le droit commun et dispositions finales",
        "titre": "Valeurs de référence pour les autres législations",
        "nature": "ORDRE_PUBLIC_MINIMAL",
        "sources_ue": [],
        "sources_const_juris": ["Sécurité juridique et continuité de la protection sociale"],
        "replaces_old": "Coordination inter-codes (cotisations, trimestres, IJ, aides)",
        "surtranspositions_supprimees": "Découplage propre entre relation de travail libre et seuils techniques sociaux/fiscaux",
        "texte": (
            "1. Pour l'application des dispositions législatives et réglementaires autres que celles du présent code qui se réfèrent au salaire minimum de croissance ou à la durée légale du travail, il est substitué : "
            "a) au salaire minimum de croissance, une valeur horaire de référence égale à son montant en vigueur à la veille de l'entrée en vigueur du présent code, revalorisée le 1er janvier de chaque année selon l'évolution de l'indice des prix à la consommation hors tabac ; "
            "b) à la durée légale du travail, une durée de référence de trente-cinq heures par semaine et de mille six cent sept heures par an.\n"
            "2. Ces valeurs ne servent qu'au calcul des prestations, cotisations, exonérations, aides et seuils prévus par ces autres législations. Elles ne créent aucune obligation de rémunération minimale ni de durée du travail dans les relations entre employeurs et salariés.\n"
            "3. Les renvois faits par d'autres textes aux dispositions abrogées de l'ancien code du travail s'entendent comme faits aux dispositions du présent code qui ont le même objet. Le ministre chargé du travail publie, à la date d'entrée en vigueur du présent code, une table de concordance indicative en données ouvertes."
        ),
    },
}
