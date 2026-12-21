# -*- coding: utf-8 -*-
"""
Code général de la fonction publique (CGFP) minimal (V2.1 — 51 articles, 5 Livres).
Remplace les 4 239 articles (298 423 mots) du CGFP en vigueur.
100 % compatible avec le socle UE (2003/88 Temps de travail, 1999/70 CDD, 2019/1152 Transparence,
2000/78 Égalité emploi, 2019/1937 Lanceurs d'alerte)
et 100 % adoptable par simple loi ordinaire (Art. 4, 6, 13, 14, 16 DDHC ; Préambule 1946 ; Art. 34 & 72 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — STATUT RÉGALIEN RECENTRÉ ET CONTRAT DE DROIT COMMUN (1-10)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Recentrage du statut de fonctionnaire sur les seules missions régaliennes",
        "nature": "Constitution + Souplesse",
        "base": "Art. 34 Constitution ; Art. 6 DDHC",
        "texte": (
            (
                "Le statut de fonctionnaire titulaire est réservé exclusivement aux emplois participant directement à l'exercice des prérogatives régaliennes de souveraineté : "
                "police nationale, administration pénitentiaire, magistrature et greffes judiciaires, juridictions administratives et financières, diplomatie, douanes, contrôle fiscal régalien, inspection du travail et administration préfectorale (les militaires demeurant régis par le Code de la défense). "
                "Tous les autres emplois de l'État, des collectivités territoriales, des hôpitaux publics et des établissements publics sont pourvus, pour tout nouveau recrutement, par contrat de travail régi par le Code du travail minimal. "
                "Les enseignants-chercheurs, quel que soit leur mode de recrutement, bénéficient de la garantie d'indépendance dans l'exercice de leurs fonctions d'enseignement et de recherche ; "
                "leur évaluation et leur recrutement relèvent d'instances composées majoritairement de pairs. "
                "Le statut des magistrats de l'ordre judiciaire demeure régi par l'ordonnance n° 58-1270 du 22 décembre 1958 portant loi organique. "
                "Les membres des juridictions administratives et financières demeurent régis par leurs statuts particuliers et conservent leurs garanties d'indépendance et d'inamovibilité."
            )
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Égale admissibilité aux emplois publics par recrutement transparent (Art. 6 DDHC)",
        "nature": "Constitution",
        "base": "Art. 6 DDHC (CC 2019-790 DC)",
        "texte": (
            "Conformément à l'article 6 de la Déclaration des droits de l'homme et du citoyen, tout recrutement d'agent public — sous statut régalien ou sous contrat de droit commun — "
            "s'effectue selon une procédure publique, objective et transparente garantissant l'égale admissibilité de tous selon leurs compétences, vertus et talents, "
            "sans autre distinction que celle des capacités requises pour le poste."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Suppression des trois versants et des ~700 corps et cadres d'emplois",
        "nature": "Souplesse libérale",
        "base": "Unification par emplois fonctionnels lisibles",
        "texte": (
            "La séparation bureaucratique en trois versants (État, Territoriale, Hospitalière) et le cloisonnement en corps, cadres d'emplois et grades "
            "sont remplacés pour les nouveaux recrutements par une classification simple par métiers et niveaux de responsabilité, favorisant la mobilité fluide entre secteur public et secteur privé."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Égalité de traitement et non-discrimination (Dir. 2000/78/CE)",
        "nature": "UE + Constitution",
        "base": "Art. 1er & 2 dir. 2000/78/CE ; Art. 6 DDHC",
        "texte": (
            "Conformément à la directive 2000/78/CE, toute discrimination directe ou indirecte fondée sur la religion ou les convictions, le handicap, l'âge, "
            "l'orientation sexuelle, le sexe ou l'origine est interdite dans l'accès à l'emploi public, les conditions de travail, la rémunération et la promotion."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Libre accès des ressortissants européens hors fonctions de souveraineté",
        "nature": "UE",
        "base": "Art. 45 § 4 TFUE ; Jurisprudence CJUE",
        "texte": (
            "Les emplois publics autres que ceux comportant une participation directe à l'exercice de la puissance publique et à la sauvegarde des intérêts généraux de l'État "
            "sont librement ouverts aux ressortissants de tous les États membres de l'Union européenne et de l'Espace économique européen."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Recrutement direct en CDI sur emploi permanent (Dir. 1999/70/CE)",
        "nature": "UE + Souplesse",
        "base": "Clause 5 accord-cadre dir. 1999/70/CE (prévention des abus de CDD)",
        "texte": (
            "Afin de prévenir les abus résultant de l'utilisation de contrats à durée déterminée successifs conformément à la directive 1999/70/CE, "
            "les employeurs publics recrutent directement en contrat à durée indéterminée (CDI) sur les emplois permanents non régaliens. "
            "Les contrats à durée déterminée ne peuvent répondre qu'à un besoin temporaire ou à un projet identifié. "
            "Ils sont requalifiés de plein droit en contrat à durée indéterminée lorsque leur durée cumulée excède trois ans sur le même emploi ou sur des fonctions de même nature auprès du même employeur, "
            "les interruptions de moins de quatre mois n'interrompant pas le décompte."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Information écrite transparente sur le contrat (Dir. 2019/1152)",
        "nature": "UE",
        "base": "Art. 4 & 8 dir. (UE) 2019/1152 (Conditions de travail transparentes)",
        "texte": (
            "Tout agent public reçoit par écrit, dès sa prise de fonctions, les éléments essentiels de sa relation de travail (missions, lieu, durée du travail, rémunération fixe et variable, "
            "période d'essai plafonnée à six mois conformément à la directive (UE) 2019/1152)."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Emplois supérieurs de direction à la décision de l'exécutif",
        "nature": "Souplesse libérale",
        "base": "Responsabilité managériale des directeurs d'administration",
        "texte": (
            "Les emplois de direction générale et d'encadrement supérieur des administrations sont pourvus par contrat à objectifs mesurables "
            "librement ouvert aux candidats issus du secteur privé comme du secteur public, révocables pour non-atteinte des objectifs fixés par écrit lors de la nomination, "
            "après communication des motifs et mise à même de l'intéressé de présenter ses observations. "
            "Le présent article s'applique sans préjudice de l'article 13 de la Constitution et des emplois à la décision du Gouvernement."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Suppression des écoles de la haute fonction publique monopolistiques",
        "nature": "Souplesse libérale",
        "base": "Fin de la rente de corps INSP/grands corps ; Ouverture au mérite",
        "texte": (
            "Tout monopole d'accès aux emplois de direction ou d'inspection générale réservé aux anciens élèves d'une école administrative déterminée est abrogé."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Statut régalien recentré et contrat de droit commun",
        "titre": "Droit d'option volontaire vers le contrat pour les fonctionnaires actuels",
        "nature": "Souplesse libérale",
        "base": "Bascule volontaire incitative",
        "texte": (
            "Tout fonctionnaire titulaire en poste peut librement opter pour la transformation de son statut en contrat à durée indéterminée de droit commun, "
            "ouvrant accès à la négociation salariale au mérite et à une prime de transition transparente."
        ),
    },

    # =========================================================================
    # LIVRE II — DÉONTOLOGIE, CUMUL LIBRE ET LANCEURS D'ALERTE (11-20)
    # =========================================================================
    {
        "num": 11,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Obligations de neutralité, laïcité et probité",
        "nature": "Constitution",
        "base": "Art. 1er Constitution (laïcité) ; Art. 15 DDHC",
        "texte": (
            "Tout agent public exerce ses fonctions avec dignité, impartialité, intégrité, probité et dans le strict respect du principe constitutionnel de laïcité et de neutralité du service public."
        ),
    },
    {
        "num": 12,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Prévention des conflits d'intérêts et secret professionnel",
        "nature": "Constitution",
        "base": "Art. 15 DDHC ; Transparence publique",
        "texte": (
            "L'agent public veille à prévenir et faire cesser immédiatement toute situation de conflit d'intérêts et respecte le secret professionnel "
            "ainsi que la discrétion sur les informations confidentielles dont il a connaissance dans l'exercice de ses fonctions."
        ),
    },
    {
        "num": 13,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Liberté de cumul d'emplois et d'activités accessoires (Dir. 2019/1152)",
        "nature": "UE + Souplesse",
        "base": "Art. 9 dir. (UE) 2019/1152 (Emploi parallèle)",
        "texte": (
            "Conformément à l'article 9 de la directive (UE) 2019/1152, tout agent public est libre d'exercer une activité professionnelle privée accessoire ou d'entreprendre en dehors de son temps de service "
            "sans autorisation administrative préalable, sous réserve d'une déclaration écrite préalable à son employeur, qui ne peut s'y opposer que pour un motif objectif tiré d'un conflit d'intérêts au sens de l'article 2 de la loi n° 2013-907 du 11 octobre 2013, "
            "de la confidentialité, de la santé et la sécurité, ou de l'intégrité du service public, conformément à l'article 9, paragraphe 2, de la directive (UE) 2019/1152, et de respect de son temps de travail principal."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Protection des lanceurs d'alerte dans les administrations (Dir. 2019/1937)",
        "nature": "UE",
        "base": "Art. 8 & 19 dir. (UE) 2019/1937 (Lanceurs d'alerte)",
        "texte": (
            "Les administrations et collectivités employant cinquante agents ou plus (et les communes de 10 000 habitants ou plus) mettent en place un canal de signalement interne sécurisé "
            "conformément à la directive (UE) 2019/1937. Aucun agent signalant de bonne foi une violation du droit de l'Union, une fraude ou un gaspillage grave de deniers publics "
            "ne peut faire l'objet de représailles, sanction ou mise à l'écart. "
            "Les chapitres II et III de la loi n° 2016-1691 du 9 décembre 2016 s'appliquent aux agents publics, notamment l'aménagement de la charge de la preuve, la nullité des mesures de représailles et les sanctions prévues à son article 13."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Droit de grève, retenue stricte et service minimum",
        "nature": "Constitution",
        "base": "Préambule 1946 ; CC 79-105 DC (continuité du service public)",
        "texte": (
            "Le droit de grève s'exerce dans le respect de la continuité des services publics. "
            "L'absence de service fait pour fait de grève entraîne une retenue sur rémunération à due proportion de sa durée, sans compensation. "
            "Dans les seuls services d'accueil des élèves des écoles maternelles et élémentaires, de transport public régulier de voyageurs et de surveillance pénitentiaire non statutaire, "
            "les agents dont la présence conditionne le service déclarent leur participation au moins quarante-huit heures à l'avance. "
            "Dans les établissements de santé, la continuité est assurée par voie d'assignation motivée des agents strictement nécessaires à la sécurité des patients."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Fin des décharges syndicales permanentes et des subventions déguisées",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC (bon usage des deniers publics) ; Indépendance syndicale",
        "texte": (
            "Les organisations syndicales de la fonction publique sont financées exclusivement par les cotisations volontaires de leurs adhérents. "
            "Les décharges permanentes d'activité syndicale à temps plein payées sur crédits publics, les mises à disposition d'agents auprès des syndicats et les subventions de fonctionnement "
            "sont abrogées ; les représentants élus bénéficient d'un crédit d'heures strictement aligné sur le Code du travail minimal."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Protection fonctionnelle des agents régaliens",
        "nature": "Constitution",
        "base": "Soutien de l'État aux agents exposés dans leurs missions",
        "texte": (
            "La collectivité publique protège ses agents contre les menaces, violences, outrages ou poursuites subis à l'occasion de l'exercice régulier de leurs fonctions "
            "et prend en charge leurs frais de défense judiciaire."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Liberté d'opinion et devoir de réserve",
        "nature": "Constitution",
        "base": "Art. 10 & 11 DDHC",
        "texte": (
            "La liberté d'opinion est garantie à tous les agents publics ; hors de leurs fonctions, ils s'expriment librement sous la seule limite du devoir de réserve proportionné à leur niveau hiérarchique."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Responsabilité financière personnelle des gestionnaires publics",
        "nature": "Constitution",
        "base": "Art. 15 DDHC (rendre compte de son administration)",
        "texte": (
            "Tout gestionnaire public qui commet une faute grave causant un préjudice financier significatif à la collectivité engage sa responsabilité devant la Cour des comptes "
            "dans le respect des droits de la défense."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Déontologie, cumul libre et lanceurs d'alerte",
        "titre": "Contrôle déontologique allégé du pantouflage",
        "nature": "Souplesse libérale",
        "base": "Fin de la tutelle bureaucratique hors conflits réels",
        "texte": (
            (
                "Seuls les anciens dirigeants et agents ayant exercé un pouvoir de contrôle, de régulation ou de passation de marchés sur une entreprise privée sont soumis à un délai de carence de trois ans, sous les peines de l'article 65 du Code pénal minimal, avant d'y prendre un intérêt, contrôlé par la Haute Autorité pour la transparence de la vie publique. "
                "L'avis d'incompatibilité de la Haute Autorité lie l'administration ; "
                "sa méconnaissance entraîne la résiliation du contrat irrégulièrement conclu."
            )
        ),
    },

    # =========================================================================
    # LIVRE III — TEMPS DE TRAVAIL, RÉMUNÉRATION AU MÉRITE ET PERFORMANCE (21-31)
    # =========================================================================
    {
        "num": 21,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Temps de travail au socle UE (Dir. 2003/88/CE) et abrogation des régimes infra-35h",
        "nature": "UE + Souplesse",
        "base": "Art. 6 & 7 dir. 2003/88/CE ; Abrogation de tous les régimes dérogatoires pré-2001",
        "texte": (
            (
                "La durée du travail effectif des agents publics est fixée librement par chaque employeur public entre trente-cinq heures et quarante heures hebdomadaires dans le respect du plafond européen moyen de quarante-huit heures par semaine et du droit minimal à quatre semaines de congés annuels payés prévus par la directive 2003/88/CE. "
                "L'ensemble des régimes dérogatoires antérieurs à 2001 accordant une durée inférieure à 1 607 heures annuelles ou des jours de congés extralégaux non justifiés par une sujétion réelle est abrogé. "
                "Tout agent bénéficie d'un repos quotidien de onze heures consécutives, d'un repos hebdomadaire de vingt-quatre heures consécutives s'ajoutant au repos quotidien, et d'une pause dès que le temps de travail quotidien excède six heures. "
                "Le plafond de quarante-huit heures s'apprécie sur une période de référence n'excédant pas quatre mois. "
                "Constitue du temps de travail toute période durant laquelle l'agent est à la disposition de l'employeur et tenu de répondre dans un délai qui restreint significativement la libre gestion de son temps, au sens de la directive 2003/88/CE. "
                "Dans les activités de garde, de surveillance, de soins et de continuité du service, l'employeur public peut déroger au repos quotidien et hebdomadaire sous réserve d'accorder des périodes équivalentes de repos compensateur, conformément à l'article 17 de la directive 2003/88/CE."
            )
        ),
    },
    {
        "num": 22,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Rémunération au mérite et abrogation de l'avancement automatique à l'ancienneté",
        "nature": "Souplesse libérale",
        "base": "Performance publique ; Fin du point d'indice uniforme rigide",
        "texte": (
            "La rémunération des agents publics comprend une part fixe correspondant au niveau de responsabilité du poste et une part variable significative "
            "liée aux résultats individuels et collectifs mesurés lors de l'entretien annuel d'évaluation. "
            "L'avancement automatique d'échelon à la seule ancienneté est abrogé ; les grilles uniformes fondées sur un point d'indice unique sont remplacées par des fourchettes salariales de marché par métier."
        ),
    },
    {
        "num": 23,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Égalité public/privé sur les arrêts maladie (délai de carence de 3 jours)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 13 DDHC ; Cohérence Code de la sécurité sociale minimal",
        "texte": (
            "En cas de congé de maladie ordinaire, les agents publics sont soumis au délai de carence unifié de trois jours prévu au Code de la sécurité sociale minimal, "
            "à l'identique des salariés du secteur privé. L'employeur public organise des contrôles médicaux effectifs de l'absentéisme."
        ),
    },
    {
        "num": 24,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Heures supplémentaires libres et rémunérées",
        "nature": "Souplesse libérale",
        "base": "Pouvoir d'achat des agents qui souhaitent travailler plus",
        "texte": (
            "Les agents publics volontaires peuvent effectuer des heures supplémentaires rémunérées dans la limite du plafond européen de quarante-huit heures hebdomadaires "
            "et monétiser librement leurs jours de congés au-delà des quatre semaines minimales européennes. "
            "Les quatre semaines de congés annuels minimales ne peuvent être remplacées par une indemnité financière, sauf en cas de fin de la relation de travail ; les congés non pris pour cause de maladie sont reportés."
        ),
    },
    {
        "num": 25,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Évaluation annuelle objective sur critères mesurables",
        "nature": "Souplesse libérale",
        "base": "Culture du résultat",
        "texte": (
            "Chaque agent bénéficie d'un entretien annuel d'évaluation portant sur l'atteinte d'objectifs chiffrés et observables fixés à l'avance, "
            "qui détermine directement sa part variable, ses augmentations salariales et ses perspectives de promotion."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Télétravail organisé librement par le chef de service",
        "nature": "Souplesse libérale",
        "base": "Souplesse managériale",
        "texte": (
            "Le recours au télétravail est librement fixé par chaque chef de service en fonction des nécessités de l'accueil du public et de la productivité des équipes."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Santé et sécurité au travail au socle européen",
        "nature": "UE",
        "base": "Dir. 89/391/CEE (Santé-sécurité)",
        "texte": (
            "Les employeurs publics assurent la santé et la sécurité de leurs agents conformément à la directive 89/391/CEE, "
            "les comités d'hygiène bureaucratiques redondants étant supprimés."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Congés familiaux alignés sur le socle européen",
        "nature": "UE",
        "base": "Dir. (UE) 2019/1158 (Équilibre vie pro/perso)",
        "texte": (
            "Les congés de maternité, de paternité, parental et d'aidant des agents publics sont strictement alignés sur ceux du Code du travail minimal et de la directive (UE) 2019/1158."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Fin de la garantie individuelle du pouvoir d'achat (GIPA) et des primes opaques",
        "nature": "Souplesse libérale",
        "base": "Transparence des rémunérations publiques",
        "texte": (
            "L'ensemble des primes catégorielles opaques, indemnités de résidence obsolètes et mécanismes automatiques de garantie du pouvoir d'achat (GIPA) "
            "est fusionné dans la rémunération transparente de l'article 22."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Formation professionnelle dans les conditions du droit commun",
        "nature": "Souplesse libérale",
        "base": "Droit commun CPF",
        "texte": (
            "Les agents publics accèdent à la formation professionnelle dans les mêmes conditions que les salariés, auprès de tout organisme de formation public ou privé."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Temps de travail, rémunération au mérite et performance",
        "titre": "Alignement des retraites publiques sur le système universel",
        "nature": "Constitution",
        "base": "Art. 13 DDHC ; Cohérence Code de la sécurité sociale minimal",
        "texte": (
            (
                "Pour les services accomplis à compter de la date de convergence prévue à l'article 45 du Code des pensions minimal, les agents publics cotisent et acquièrent leurs droits à retraite dans le système universel à deux étages (socle répartition + compte individuel de capitalisation) du Code de la sécurité sociale minimal."
            )
        ),
    },

    # =========================================================================
    # LIVRE IV — LICENCIEMENT POUR INSUFFISANCE, MOBILITÉ ET COLLECTIVITÉS (32-41)
    # =========================================================================
    {
        "num": 32,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Licenciement effectif pour insuffisance professionnelle ou suppression de poste",
        "nature": "Constitution + Souplesse",
        "base": "Art. 16 DDHC (procédure contradictoire) ; Fin de l'inamovibilité non régalienne",
        "texte": (
            (
                "Tout agent contractuel peut être licencié pour insuffisance professionnelle, faute ou suppression de poste selon les règles simples du Code du travail minimal. "
                "Tout fonctionnaire titulaire faisant l'objet de deux évaluations annuelles insuffisantes malgré un accompagnement documenté ou dont l'emploi est supprimé sans reclassement sous six mois peut être licencié par décision motivée après procédure contradictoire, moyennant une indemnité de départ et l'ouverture des droits à l'assurance chômage. "
                "L'indemnité de départ est égale à l'indemnité prévue, à défaut de stipulation contractuelle, par l'article 64 du Code du travail minimal, calculée sur la base du traitement brut des douze derniers mois et de la durée des services effectifs."
            )
        ),
    },
    {
        "num": 33,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Rupture conventionnelle libre et plans de départ volontaire",
        "nature": "Souplesse libérale",
        "base": "Mobilité fluide public → privé",
        "texte": (
            "L'employeur public et tout agent (titulaire ou contractuel) peuvent convenir librement à tout moment d'une rupture conventionnelle "
            "ou d'un départ volontaire dans le cadre d'une réorganisation de service, sans homologation administrative complexe."
        ),
    },
    {
        "num": 34,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Libre administration des collectivités territoriales (Art. 72 Const.)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Liberté RH locale",
        "texte": (
            (
                "Conformément à l'article 72 de la Constitution, chaque collectivité territoriale recrute librement ses personnels sous contrat de droit commun, fixe leurs rémunérations et leur temps de travail dans les limites du présent code, et choisit librement d'externaliser au secteur privé toute mission non régalienne. "
                "En cas d'externalisation d'une activité à un opérateur privé, les contrats des agents affectés à cette activité sont transférés au repreneur avec maintien de leurs droits, dans les conditions de l'article 56 du Code du travail minimal transposant la directive 2001/23/CE."
            )
        ),
    },
    {
        "num": 35,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Dissolution du CNFPT et des Centres de gestion obligatoires",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 72 Const. ; Suppression de la cotisation obligatoire sur masse salariale locale",
        "texte": (
            "Les cotisations obligatoires des collectivités territoriales au Centre national de la fonction publique territoriale (CNFPT) et aux centres de gestion départementaux sont abrogées. "
            "Ces organismes se transforment en prestataires concurrentiels financés exclusivement par les collectivités qui choisissent volontairement leurs services."
        ),
    },
    {
        "num": 36,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Suppression des instances consultatives paritaires lourdes",
        "nature": "Souplesse libérale",
        "base": "Alignement sur le seuil UE 2002/14/CE de 50 agents",
        "texte": (
            "Les commissions administratives paritaires (CAP), comités sociaux territoriaux, conseils supérieurs des trois versants et commissions consultatives redondantes sont supprimés "
            "au profit d'une instance unique d'information-consultation dans les administrations d'au moins cinquante agents, conformément à la directive 2002/14/CE."
        ),
    },
    {
        "num": 37,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Mobilité libre et détachement simplifié",
        "nature": "Souplesse libérale",
        "base": "Fluidité des parcours professionnels",
        "texte": (
            "Tout agent peut librement candidater à tout poste ouvert au sein d'une autre administration, d'une collectivité ou du secteur privé, "
            "l'employeur d'origine ne pouvant s'opposer à son départ au-delà d'un préavis maximal de trois mois."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Suppression des emplois en surnombre payés sans affectation",
        "nature": "Souplesse libérale",
        "base": "Fin des agents maintenus en surnombre pendant des années",
        "texte": (
            "Le maintien indéfini en surnombre ou en prise en charge rémunérée sans affectation effective est abrogé ; "
            "en l'absence de reclassement dans un délai de six mois, il est mis fin aux fonctions conformément à l'article 32."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Recours libre aux prestataires privés et à l'intérim",
        "nature": "Souplesse libérale",
        "base": "Efficacité opérationnelle des services publics",
        "texte": (
            "Les administrations et collectivités recourent librement aux entreprises de travail temporaire et aux prestataires privés "
            "pour répondre aux pics d'activité ou assurer les fonctions support (informatique, entretien, restauration, espaces verts)."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Transparence de la masse salariale et des effectifs en open data",
        "nature": "Constitution",
        "base": "Art. 14 & 15 DDHC",
        "texte": (
            "Chaque ministère, opérateur de l'État, hôpital et collectivité publie chaque année en données ouvertes ses effectifs exacts en équivalents temps plein, "
            "sa masse salariale, son taux d'absentéisme et la liste des cent plus hautes rémunérations."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Licenciement pour insuffisance, mobilité et collectivités",
        "titre": "Interdiction des emplois familiaux de cabinet",
        "nature": "Constitution",
        "base": "Art. 6 DDHC (probité)",
        "texte": (
            "Les membres du gouvernement, parlementaires et exécutifs locaux ne peuvent employer aucun membre de leur famille proche en tant que collaborateur de cabinet."
        ),
    },

    # =========================================================================
    # LIVRE V — DISCIPLINE, RECOURS, FINANCES PUBLIQUES ET TRANSITION (42-50)
    # =========================================================================
    {
        "num": 42,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Procédure disciplinaire rapide et contradictoire",
        "nature": "Constitution",
        "base": "Art. 16 DDHC (droits de la défense)",
        "texte": (
            (
                "Tout manquement aux obligations professionnelles expose l'agent à une sanction proportionnée (avertissement, exclusion temporaire sans traitement, rétrogradation ou révocation/licenciement) prononcée par l'autorité employeur après communication du dossier et entretien contradictoire avec assistance d'un conseil, sans avis préalable obligatoire d'un conseil de discipline paritaire. "
                "Aucune procédure disciplinaire ne peut être engagée au-delà d'un délai de trois ans à compter de la connaissance par l'employeur de la réalité, de la nature et de l'ampleur des faits ; "
                "ce délai est interrompu par l'engagement de poursuites pénales. "
                "Pour les agents soumis au Code du travail minimal, les sanctions, la procédure et le délai sont ceux de l'article 33 de ce code."
            )
        ),
    },
    {
        "num": 43,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Droit au recours juridictionnel effectif",
        "nature": "Constitution",
        "base": "Art. 16 DDHC ; Unification du contentieux",
        "texte": (
            (
                "Les litiges individuels des agents contractuels relèvent de la juridiction du travail compétente en application du Code du travail minimal ; "
                "les litiges des fonctionnaires statutaires relèvent du juge administratif dans un délai de recours de deux mois."
            )
        ),
    },
    {
        "num": 44,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Plafond parlementaire d'emplois et maîtrise de la dépense publique",
        "nature": "Constitution",
        "base": "Art. 34 Constitution ; LOLF",
        "texte": (
            "Le plafond des autorisations d'emplois de l'État et de ses opérateurs est fixé par la loi de finances dans les conditions prévues par la loi organique n° 2001-692 du 1er août 2001."
        ),
    },
    {
        "num": 45,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Neutralité financière des réorganisations administratives",
        "nature": "Constitution",
        "base": "Art. 14 DDHC",
        "texte": (
            "Toute suppression d'agence ou de service public donne lieu à la restitution immédiate au budget général des crédits de personnel libérés."
        ),
    },
    {
        "num": 46,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Clause de fermeture anti-inflation réglementaire",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Aucun décret statutaire particulier ne peut créer de nouveau corps de fonctionnaires en dehors des missions régaliennes énumérées à l'article 1er "
            "ni instaurer de régime dérogatoire de temps de travail inférieur à trente-cinq heures hebdomadaires."
        ),
    },
    {
        "num": 47,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Non-rétroactivité et respect des droits acquis des fonctionnaires en poste",
        "nature": "Constitution",
        "base": "Art. 4 & 16 DDHC",
        "texte": (
            "Les fonctionnaires déjà titularisés antérieurement à l'entrée en vigueur du présent code conservent leur qualité de titulaire et leur traitement indiciaire acquis, "
            "sous réserve des règles de temps de travail, d'évaluation au mérite, de carence maladie et d'insuffisance professionnelle prévues aux articles 21 à 23 et 32."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Transition des organismes dissous (CNFPT / Centres de gestion)",
        "nature": "Codification",
        "base": "Transition sur 12 mois",
        "texte": (
            "Un décret en Conseil d'État organise dans un délai de douze mois la transformation du CNFPT et des centres de gestion dans le respect des droits acquis de leurs personnels."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Abrogation intégrale du Code général de la fonction publique antérieur (4 239 articles)",
        "nature": "Codification",
        "base": "Abrogation des 4 239 articles du CGFP en vigueur",
        "texte": (
            "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 4 239 articles des parties législative et réglementaire "
            "du Code général de la fonction publique en vigueur ainsi que l'ensemble des décrets statutaires particuliers contraires, sous réserve de l'article 51, du maintien du recours subrogatoire des personnes publiques contre les tiers responsables et sans préjudice des dispositions de nature organique."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Entrée en vigueur et renvois inter-codes",
        "nature": "Codification",
        "base": "Art. 34 Constitution ; Sécurité juridique des renvois",
        "texte": (
            "Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation. "
            "Les renvois au « Code du travail minimal » et au « Code de la sécurité sociale minimal » s'entendent du code du travail et du code de la sécurité sociale en vigueur. "
            "Les références au code général de la fonction publique figurant dans d'autres textes s'entendent des dispositions correspondantes du présent code ou, pour les titulaires, de l'article 51."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Discipline, recours, finances publiques et transition",
        "titre": "Régime transitoire des fonctionnaires titulaires",
        "nature": "Constitution",
        "base": "Sécurité juridique ; Survie du régime de gestion et des pensions des titulaires",
        "texte": (
            (
                "I. "
                "Les fonctionnaires titulaires à la date d'entrée en vigueur du présent code demeurent régis, pour les positions statutaires, les congés, la mobilité, le reclassement et la discipline, par les dispositions du code général de la fonction publique et de leurs statuts particuliers dans leur rédaction antérieure, en tant qu'elles ne sont pas contraires aux articles 21 à 23, 32 et 42. "
                "II. "
                "Les droits à pension acquis avant la date de convergence mentionnée à l'article 31 restent liquidés selon le code des pensions civiles et militaires de retraite et les règles de la CNRACL, dont les régimes sont maintenus en extinction. "
                "L'article 31 ne s'applique qu'aux périodes postérieures. "
                "III. "
                "Un décret en Conseil d'État fixe, dans un délai de six mois, la classification par métiers et niveaux prévue à l'article 3 et les équivalences avec les corps et grades antérieurs. "
                "IV. "
                "Le recours subrogatoire des personnes publiques contre le tiers responsable en cas d'accident, de décès, d'infirmité ou d'atteinte causé à leurs agents demeure expressément régi par les dispositions de l'ordonnance n° 59-76 du 7 janvier 1959 et des anciens articles L. "
                "825-1 à L. "
                "825-8 du code général de la fonction publique, y compris pour les instances en cours à la date d'entrée en vigueur du présent code."
            )
        ),
    },
]
