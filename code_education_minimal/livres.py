# -*- coding: utf-8 -*-
"""
Code de l'éducation minimal (V1.0 — 55 articles, 5 Livres).
Remplace les 5 017 articles (643 566 mots) du Code de l'éducation en vigueur.
100 % compatible avec le socle UE (Règl. 2021/817 Erasmus+, Dir. 2016/801 Étudiants/Chercheurs,
Dir. 2005/36 Qualifications) et 100 % adoptable par simple loi ordinaire
(Alinéa 13 Préambule 1946 ; PFRLR liberté d'enseignement CC 77-87 DC ; PFRLR enseignants-chercheurs CC 83-165 DC ;
CC 2019-809 QPC ; Art. 4, 6, 14, 16 DDHC ; Art. 34 & 72 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — LIBERTÉ D'ENSEIGNEMENT, CHÈQUE ÉDUCATION ET LIBRE CHOIX (1-12)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Égal accès à l'instruction, enseignement public gratuit et liberté d'enseignement",
        "nature": "Constitution",
        "base": "Alinéa 13 Préambule 1946 ; PFRLR Liberté de l'enseignement (CC 77-87 DC)",
        "texte": (
            "Conformément au treizième alinéa du Préambule de 1946 et au principe constitutionnel de liberté de l'enseignement, "
            "la Nation garantit l'égal accès de chaque enfant à l'instruction. "
            "L'État organise un enseignement public gratuit, laïque et autonome à tous les degrés, et garantit à chaque famille "
            "la liberté pleine et effective de choisir un établissement public, un établissement privé ou l'instruction en famille."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Chèque éducation universel (l'argent suit l'élève)",
        "nature": "Constitution + Souplesse",
        "base": "Alinéa 13 Préambule 1946 ; Libre choix effectif pour toutes les familles",
        "texte": (
            "Pour tout élève soumis à l'obligation d'instruction, l'État finance un chèque éducation universel d'un montant égal au coût moyen de scolarisation dans l'enseignement public, "
            "majoré pour les élèves en situation de handicap ou issus de familles modestes. "
            "Ce financement suit directement l'élève dans l'établissement public autonome ou l'établissement privé accrédité librement choisi par sa famille."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Abrogation intégrale de la carte scolaire",
        "nature": "Souplesse libérale",
        "base": "Fin de l'assignation géographique des élèves",
        "texte": (
            "La sectorisation géographique obligatoire (carte scolaire) est intégralement abrogée. "
            "Les familles inscrivent librement leur enfant dans l'établissement public ou privé de leur choix sur l'ensemble du territoire, "
            "dans la limite des capacités d'accueil et selon des critères transparents et non discriminatoires."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Instruction obligatoire de six à seize ans et accueil gratuit dès trois ans",
        "nature": "Constitution + Souplesse",
        "base": "Retour à l'âge obligatoire de 6 ans ; Maternelle gratuite garantie dès 3 ans",
        "texte": (
            "L'instruction est obligatoire pour chaque enfant âgé de six à seize ans révolus. "
            "Tout enfant âgé de trois à six ans bénéficie, si sa famille le souhaite, d'un accueil gratuit en école maternelle publique ou financé par le chèque éducation."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Liberté de l'instruction en famille sur simple déclaration",
        "nature": "Constitution + Souplesse",
        "base": "PFRLR Liberté d'enseignement ; Abrogation du régime d'autorisation préalable (2021)",
        "texte": (
            "L'instruction au sein de la famille est libre sur simple déclaration électronique annuelle au maire et à l'autorité académique, "
            "le régime d'autorisation préalable étant abrogé. L'acquisition progressive du socle des savoirs fondamentaux fait l'objet d'une évaluation annuelle bienveillante et objective."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Liberté d'ouverture des établissements d'enseignement privés",
        "nature": "Constitution + Souplesse",
        "base": "PFRLR Liberté d'enseignement ; Abrogation du verrouillage administratif (loi Gatel 2018)",
        "texte": (
            "Toute personne, association, fondation ou société peut librement ouvrir un établissement d'enseignement privé sur simple déclaration électronique "
            "attestant de la sécurité incendie des locaux, de l'absence de condamnation incompatible des dirigeants et enseignants (casier judiciaire B2) et du respect des lois de la République. "
            "L'administration ne peut s'opposer à l'ouverture que pour un motif objectif de sécurité ou d'ordre public, sous contrôle du juge des référés."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Accréditation simple des écoles privées éligibles au chèque éducation",
        "nature": "Souplesse libérale",
        "base": "Fin de la lourdeur des contrats d'association / plafonds de postes privés",
        "texte": (
            "Tout établissement privé ouvert depuis au moins un an respectant le socle des savoirs fondamentaux, la transparence financière et les principes républicains "
            "est accrédité de plein droit pour recevoir le chèque éducation de l'article 2, sans quota national de classes ni plafond d'effectifs."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Scolarisation inclusive et accompagnement du handicap",
        "nature": "Constitution",
        "base": "Alinéa 13 Préambule 1946 ; Majoration dédiée du chèque éducation",
        "texte": (
            "Tout enfant en situation de handicap bénéficie d'une majoration dédiée de son chèque éducation permettant à l'établissement choisi (ordinaire ou spécialisé) "
            "de financer directement son accompagnant individuel et ses adaptations pédagogiques sans délai bureaucratique."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Laïcité et neutralité dans l'enseignement public",
        "nature": "Constitution",
        "base": "Art. 1er Constitution (laïcité) ; Loi du 15 mars 2004",
        "texte": (
            "Dans les écoles, collèges et lycées publics, la neutralité politique, philosophique et religieuse des personnels est absolue, "
            "et le port de signes ou tenues manifestant ostensiblement une appartenance religieuse par les élèves demeure interdit."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Liberté pédagogique et diversité des méthodes",
        "nature": "Souplesse libérale",
        "base": "Innovation pédagogique ; Fin du dogmatisme ministériel",
        "texte": (
            "Chaque établissement public ou privé choisit librement ses méthodes pédagogiques, ses manuels, ses outils numériques et son organisation du temps scolaire "
            "pour atteindre la maîtrise des savoirs fondamentaux."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Transparence complète des résultats en open data",
        "nature": "Souplesse libérale",
        "base": "Information objective des familles",
        "texte": (
            "Les résultats aux évaluations nationales standardisées (CP, 6e, 3e), aux examens nationaux, la valeur ajoutée pédagogique, le taux d'heures de cours non remplacées "
            "et le climat scolaire de chaque établissement public ou privé sont publiés chaque année en données ouvertes."
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Liberté d'enseignement, chèque éducation et libre choix",
        "titre": "Lutte contre le harcèlement et protection de l'enfance",
        "nature": "Constitution",
        "base": "Sécurité des élèves",
        "texte": (
            "Chaque chef d'établissement garantit la sécurité physique et morale des élèves et peut prononcer sans délai le changement d'établissement de tout élève auteur de harcèlement grave ou de violence."
        ),
    },

    # =========================================================================
    # LIVRE II — AUTONOMIE DES ÉTABLISSEMENTS ET SAVOIRS FONDAMENTAUX (13-24)
    # =========================================================================
    {
        "num": 13,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Autonomie juridique, budgétaire et managériale des écoles, collèges et lycées",
        "nature": "Souplesse libérale",
        "base": "Personnalité juridique de l'école ; Fin de la gestion centralisée",
        "texte": (
            "Chaque école primaire, collège et lycée public est doté de la personnalité juridique, d'un budget autonome alimenté par les chèques éducation de ses élèves "
            "et dirigé par un directeur ou proviseur pleinement responsable de son projet éducatif, de son budget et de son équipe."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Recrutement direct des enseignants par le chef d'établissement",
        "nature": "Souplesse libérale",
        "base": "Abrogation de l'algorithme national de mutations ; Fin des affectations aveugles",
        "texte": (
            "Les chefs d'établissement publics recrutent directement leurs enseignants et personnels parmi tout candidat justifiant d'un diplôme universitaire ou d'une expérience professionnelle pertinente, "
            "sous contrat de droit commun régi par le Code du travail minimal (les titulaires en poste conservant leurs droits acquis conformément au Code général de la fonction publique minimal). "
            "L'algorithme national d'affectation et de mutation à points est abrogé."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Revalorisation des enseignants au mérite et fin des heures perdues",
        "nature": "Souplesse libérale",
        "base": "Réaffectation des économies bureaucratiques vers les professeurs devant élèves",
        "texte": (
            "La rémunération des enseignants comprend une part fixe compétitive et une part variable liée à l'engagement pédagogique, aux résultats de progression des élèves "
            "et aux remplacements effectués. Les économies issues de la suppression des strates administratives sont prioritairement affectées à la revalorisation des enseignants en classe."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Socle national concis des savoirs fondamentaux",
        "nature": "Souplesse libérale",
        "base": "Recentré sur lire, écrire, compter, sciences, histoire et langues",
        "texte": (
            "L'État définit un socle national clair, concis et exigeant centré sur la maîtrise de la langue française (lecture, orthographe, expression), les mathématiques, "
            "les sciences, l'histoire-géographie et les langues vivantes, laissant au moins 25 % du temps scolaire à l'initiative de chaque établissement."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Examens nationaux anonymes et exigeants (Brevet et Baccalauréat)",
        "nature": "Souplesse libérale",
        "base": "Restauration de la valeur réelle des diplômes nationaux",
        "texte": (
            "Le diplôme national du brevet et le baccalauréat reposent sur des épreuves nationales terminales anonymes notées sans consigne de relèvement artificiel des moyennes. "
            "L'admission en classe supérieure repose sur la maîtrise effective des savoirs fondamentaux."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Autorité disciplinaire rapide du chef d'établissement",
        "nature": "Souplesse libérale",
        "base": "Restauration de l'ordre en classe",
        "texte": (
            "Le chef d'établissement dispose d'un pouvoir disciplinaire effectif permettant, après échange contradictoire avec la famille, "
            "d'exclure temporairement ou définitivement tout élève perturbant gravement les cours ou portant atteinte aux enseignants, sans conseil de discipline bureaucratique."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Conseil d'école et d'établissement recentré sur les parents et enseignants",
        "nature": "Souplesse libérale",
        "base": "Gouvernance de proximité",
        "texte": (
            "Chaque établissement public dispose d'un conseil restreint composé de représentants des parents d'élèves, des enseignants et de la collectivité propriétaire des locaux, "
            "qui approuve le budget et évalue le projet d'établissement."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Liberté d'organisation des rythmes scolaires et du calendrier",
        "nature": "Souplesse libérale",
        "base": "Adaptation aux besoins des élèves et des territoires",
        "texte": (
            "Chaque établissement fixe librement son organisation hebdomadaire des cours (quatre ou quatre jours et demi) et ses activités périscolaires "
            "dans le respect d'un volume annuel minimal d'enseignement."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Liberté des manuels scolaires et suppression du monopole éditorial public",
        "nature": "Souplesse libérale",
        "base": "Dissolution de Réseau Canopé",
        "texte": (
            "L'établissement Réseau Canopé est dissous ; les écoles et enseignants choisissent librement leurs manuels et ressources pédagogiques numériques en libre concurrence."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Continuité du service public d'accueil scolaire",
        "nature": "Constitution",
        "base": "CC 79-105 DC ; Cohérence CGFP minimal",
        "texte": (
            "En cas de grève, la déclaration individuelle quarante-huit heures à l'avance permet au chef d'établissement et à la commune d'assurer un service minimum d'accueil effectif "
            "pour les enfants des familles qui travaillent."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Fin de la tutelle des INSPE sur la formation des enseignants",
        "nature": "Souplesse libérale",
        "base": "Formation pratique en classe ouverte à la concurrence",
        "texte": (
            "Le monopole des instituts nationaux supérieurs du professorat et de l'éducation (INSPE) est abrogé ; "
            "la formation pratique des futurs enseignants s'effectue librement en immersion dans les établissements ou auprès d'organismes accrédités."
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Autonomie des établissements et savoirs fondamentaux",
        "titre": "Propriété et entretien locaux des bâtiments scolaires",
        "nature": "Constitution",
        "base": "Art. 72 Constitution ; Cohérence CGCT minimal",
        "texte": (
            "Les communes (écoles), départements (collèges) et régions (lycées) entretiennent librement leurs bâtiments scolaires et peuvent les mettre à disposition "
            "de tout établissement public ou privé accrédité par convention transparente."
        ),
    },

    # =========================================================================
    # LIVRE III — UNIVERSITÉS AUTONOMES, RECHERCHE ET MOBILITÉ UE (25-37)
    # =========================================================================
    {
        "num": 25,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Autonomie complète des universités et liberté académique",
        "nature": "Constitution + Souplesse",
        "base": "PFRLR Indépendance des enseignants-chercheurs (CC 83-165 DC)",
        "texte": (
            "Les universités et établissements d'enseignement supérieur sont des personnes morales pleinement autonomes en matière de gouvernance, de budget, de patrimoine, "
            "de recrutement, de rémunération et d'offre de formation. "
            "Conformément au principe constitutionnel d'indépendance des enseignants-chercheurs, la liberté académique d'enseignement et de recherche est garantie de manière absolue."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Liberté de sélection à l'entrée et abrogation du monopole Parcoursup",
        "nature": "Souplesse libérale",
        "base": "Adéquation formation / projet étudiant ; Fin du tirage au sort et de l'algorithme unique",
        "texte": (
            "Chaque université et établissement d'enseignement supérieur fixe librement ses critères objectifs de sélection à l'entrée en licence, master ou doctorat "
            "et organise librement ses candidatures, le monopole étatique de la plateforme Parcoursup étant abrogé au profit de portails ouverts et interopérables."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Frais d'inscription modulés, gratuité boursiers et prêts contingents au revenu",
        "nature": "Constitution + Souplesse",
        "base": "Art. 6 DDHC & Alinéa 13 Préambule 1946 (CC 2019-809 QPC)",
        "texte": (
            "Chaque université publique fixe librement le montant de ses droits d'inscription en fonction de la qualité et du coût de ses formations, "
            "afin de financer l'excellence académique et l'encadrement des étudiants. "
            "Conformément à l'exigence constitutionnelle d'égal accès à l'instruction, les étudiants issus de familles modestes (boursiers sur critères sociaux) bénéficient de la gratuité intégrale, "
            "et tout étudiant accède à un prêt garanti par l'État à remboursement strictement contingent au revenu futur perçu après diplomation."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Système européen LMD, crédits ECTS et mobilité Erasmus+ (Règl. 2021/817)",
        "nature": "UE",
        "base": "Règlement (UE) 2021/817 (Erasmus+) ; Processus de Bologne",
        "texte": (
            "L'enseignement supérieur s'organise selon l'architecture européenne Licence-Master-Doctorat (LMD) et le système européen de transfert et d'accumulation de crédits (ECTS). "
            "Conformément au règlement (UE) 2021/817 (Erasmus+), les périodes d'études, crédits ECTS et stages effectués dans un établissement d'un autre État membre "
            "bénéficient de la reconnaissance automatique sans obstacle administratif."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Accueil accéléré des étudiants et chercheurs internationaux (Dir. 2016/801)",
        "nature": "UE",
        "base": "Art. 1er, 7 & 27 dir. (UE) 2016/801 (Chercheurs et étudiants)",
        "texte": (
            "L'entrée, le séjour, la mobilité intra-européenne et le droit de recherche d'emploi ou de création d'entreprise après diplôme des étudiants et chercheurs ressortissants de pays tiers "
            "sont régis par la directive (UE) 2016/801, avec instruction rapide des demandes et convention d'accueil simplifiée."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Reconnaissance des diplômes et titres professionnels européens (Dir. 2005/36/CE)",
        "nature": "UE",
        "base": "Art. 11 & 13 dir. 2005/36/CE",
        "texte": (
            "Les diplômes et titres de formation de l'enseignement supérieur délivrés dans tout État membre de l'Union européenne sont reconnus conformément aux niveaux de qualification de la directive 2005/36/CE."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Liberté de création d'universités privées et fin du monopole du grade de diplôme",
        "nature": "Constitution + Souplesse",
        "base": "PFRLR Liberté d'enseignement supérieur ; Suppression de l'accréditation lourde HCERES",
        "texte": (
            "Toute fondation, association ou entreprise peut librement créer une université ou une grande école privée et délivrer des diplômes reconnus "
            "dès lors qu'elle satisfait à une accréditation indépendante européenne de qualité (standards ESG). Le Haut Conseil de l'évaluation de la recherche et de l'enseignement supérieur (HCERES) est dissous."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Suppression du CNU et recrutement libre des professeurs et chercheurs",
        "nature": "Souplesse libérale",
        "base": "Fin du filtre corporatiste du Conseil national des universités",
        "texte": (
            "La qualification nationale préalable par le Conseil national des universités (CNU) est abrogée. "
            "Les universités recrutent, promeuvent et rémunèrent librement leurs professeurs et chercheurs internationaux sur la seule base de l'excellence scientifique et pédagogique, "
            "avec évaluation par les pairs."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Liberté de la recherche, fondations universitaires et valorisation des brevets",
        "nature": "Souplesse libérale",
        "base": "Fin des lourdeurs SATT ; Transfert technologique rapide",
        "texte": (
            "Les universités et chercheurs peuvent librement créer des fondations, conclure des contrats de recherche industrielle, déposer et licencier leurs brevets "
            "et fonder des startups issues de la recherche sans autorisation ministérielle ni passage obligatoire par une société d'accélération du transfert de technologies (SATT)."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Dévolution de plein droit du patrimoine immobilier aux universités",
        "nature": "Souplesse libérale",
        "base": "Autonomie patrimoniale réelle des campus",
        "texte": (
            "Les universités qui en font la demande reçoivent en pleine propriété les biens immobiliers de l'État affectés à leurs campus, "
            "qu'elles peuvent librement gérer, rénover, louer ou valoriser."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Fin de la contribution vie étudiante et de campus (CVEC) et des monopoles CROUS",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const. ; Ouverture du logement et de la restauration étudiante",
        "texte": (
            "La contribution de vie étudiante et de campus (CVEC) est abrogée. "
            "Les aides directes au logement et à la restauration étudiante sont versées directement aux étudiants boursiers, utilisables librement auprès des résidences et restaurants publics ou privés."
        ),
    },
    {
        "num": 36,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Protection de la liberté d'expression sur les campus",
        "nature": "Constitution",
        "base": "Art. 11 DDHC (liberté d'expression et débat contradictoire)",
        "texte": (
            "Les établissements d'enseignement supérieur garantissent le pluralisme, la liberté d'expression et le débat contradictoire ; "
            "tout blocage illicite d'amphithéâtre ou d'examen engage la responsabilité disciplinaire immédiate de ses auteurs."
        ),
    },
    {
        "num": 37,
        "livre": "Livre III — Universités autonomes, recherche et mobilité UE",
        "titre": "Transparence de l'insertion professionnelle des diplômés",
        "nature": "Souplesse libérale",
        "base": "Open data taux d'emploi et salaires à 6 et 18 mois",
        "texte": (
            "Chaque filière d'enseignement supérieur publie gratuitement en données ouvertes le taux d'insertion professionnelle et le salaire médian de ses diplômés "
            "à six et dix-huit mois, issus du croisement anonymisé des données fiscales."
        ),
    },

    # =========================================================================
    # LIVRE IV — APPRENTISSAGE, FORMATION PROFESSIONNELLE ET ÉCOLES LIBRES (38-45)
    # =========================================================================
    {
        "num": 38,
        "livre": "Livre IV — Apprentissage, formation professionnelle et écoles libres",
        "titre": "Liberté totale de l'apprentissage et de l'alternance dès quinze ans",
        "nature": "Souplesse libérale",
        "base": "Modèle dual allemand/suisse ; Insertion immédiate des jeunes",
        "texte": (
            "Tout jeune âgé de quinze ans révolus (ou quatorze ans en pré-apprentissage) peut librement conclure un contrat d'apprentissage ou d'alternance avec toute entreprise, "
            "artisan ou association, les modalités d'organisation pédagogique entre entreprise et centre de formation étant librement convenues."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Apprentissage, formation professionnelle et écoles libres",
        "titre": "Liberté d'ouverture des centres de formation (CFA) et écoles d'entreprises",
        "nature": "Souplesse libérale",
        "base": "Fin de la certification bureaucratique Qualiopi obligatoire",
        "texte": (
            "Toute entreprise, branche professionnelle ou organisme privé peut librement ouvrir un centre de formation d'apprentis (CFA) ou une école d'entreprise "
            "sur simple déclaration électronique, l'obligation de certification administrative Qualiopi étant abrogée au profit de la publication des taux d'insertion réels."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Apprentissage, formation professionnelle et écoles libres",
        "titre": "Dissolution de France Compétences et fin des cotisations obligatoires aux OPCO",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const. ; Suppression de la taxe d'apprentissage/formation affectée",
        "texte": (
            "L'établissement France Compétences et l'obligation de verser des contributions de formation professionnelle et taxe d'apprentissage à des opérateurs de compétences (OPCO) sont abrogés. "
            "Les entreprises financent librement la formation de leurs salariés et apprentis en déduisant intégralement ces dépenses de leur bénéfice imposable."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Apprentissage, formation professionnelle et écoles libres",
        "titre": "Liberté de l'enseignement à distance et des plateformes numériques",
        "nature": "Souplesse libérale",
        "base": "Fin du monopole CNED ; Innovation EdTech",
        "texte": (
            "L'enseignement à distance, les cours en ligne ouverts et les plateformes éducatives numériques s'exercent librement en concurrence, "
            "le Centre national d'enseignement à distance (CNED) étant privatisé ou ouvert à la concurrence sans subvention monopolistique."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Apprentissage, formation professionnelle et écoles libres",
        "titre": "Validation des acquis de l'expérience (VAE) simplifiée",
        "nature": "Souplesse libérale",
        "base": "Reconnaissance rapide des compétences réelles",
        "texte": (
            "Toute personne justifiant d'au moins un an d'expérience professionnelle ou bénévole peut faire valider ses compétences auprès de tout établissement accrédité "
            "par une procédure simplifiée de trois mois maximum."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Apprentissage, formation professionnelle et écoles libres",
        "titre": "Lycées professionnels ouverts sur les entreprises",
        "nature": "Souplesse libérale",
        "base": "Fin du pilotage bureaucratique des filières pro",
        "texte": (
            "Les lycées professionnels autonomes adaptent librement leurs filières et stages en partenariat direct avec les entreprises locales "
            "afin de garantir l'emploi immédiat des diplômés."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Apprentissage, formation professionnelle et écoles libres",
        "titre": "Enseignement artistique, musical et sportif libre",
        "nature": "Souplesse libérale",
        "base": "Cohérence Code unique des activités réglementées",
        "texte": (
            "L'enseignement de la musique, de la danse, du théâtre et des arts plastiques est libre sans condition de diplôme d'État obligatoire."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — Apprentissage, formation professionnelle et écoles libres",
        "titre": "Dissolution de l'ONISEP et open data de l'orientation",
        "nature": "Souplesse libérale",
        "base": "Orientation fondée sur les données réelles d'emploi",
        "texte": (
            "L'Office national d'information sur les enseignements et les professions (ONISEP) est dissous ; "
            "toutes les données d'orientation et d'insertion professionnelle sont publiées en données ouvertes pour être exploitées librement par les établissements et acteurs privés."
        ),
    },

    # =========================================================================
    # LIVRE V — FIN DES RECTORATS PRESCRIPTIFS, TRANSPARENCE ET TRANSITION (46-55)
    # =========================================================================
    {
        "num": 46,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Recentrage du ministère et suppression de la tutelle des trente rectorats",
        "nature": "Souplesse libérale",
        "base": "Choc de débureaucratisation éducative : les moyens dans les classes",
        "texte": (
            "Les trente rectorats d'académie et inspections académiques départementales cessent toute gestion quotidienne des établissements et des carrières. "
            "Le ministère de l'Éducation est recentré sur trois missions nationales uniques : la définition du socle des savoirs fondamentaux, "
            "l'organisation des examens nationaux anonymes et le versement automatisé du chèque éducation."
        ),
    },
    {
        "num": 47,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Suppression des conseils consultatifs nationaux redondants",
        "nature": "Souplesse libérale",
        "base": "Dissolution CSE, CSP, CNESER, CNESCO et comités redondants",
        "texte": (
            "Les conseils consultatifs nationaux redondants créés par le code abrogé à l'article 54 (Conseil supérieur de l'éducation, CNESER, Conseil supérieur des programmes) sont dissous."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Consentement à l'impôt et transparence des budgets éducatifs",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Le montant annuel du chèque éducation, des bourses sociales et des dotations de recherche est voté chaque année en loi de finances ; "
            "toute taxe affectée éducative hors loi de finances est interdite."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Droit au recours juridictionnel effectif",
        "nature": "Constitution",
        "base": "Art. 16 DDHC",
        "texte": (
            "Toute décision individuelle de refus d'accréditation, d'opposition à ouverture d'école ou de sanction disciplinaire est motivée "
            "et susceptible d'un recours juridictionnel effectif devant le juge compétent."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Dépénalisation des infractions purement administratives",
        "nature": "Constitution + Souplesse",
        "base": "Art. 8 DDHC (proportionnalité des peines)",
        "texte": (
            "Les sanctions pénales attachées à des manquements purement déclaratifs en matière d'enseignement privé ou d'instruction en famille sont abrogées, "
            "seuls demeurant pénalement sanctionnés la mise en danger des mineurs, la fraude aux examens et l'escroquerie."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Clause de fermeture anti-inflation réglementaire éducative",
        "nature": "Souplesse libérale",
        "base": "Fin du flot annuel de circulaires ministérielles",
        "texte": (
            "Aucune circulaire ministérielle ou instruction administrative ne peut imposer aux établissements autonomes ou aux familles "
            "de contrainte pédagogique, d'affectation ou de formalité non expressément prévue par la loi."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Non-rétroactivité et droits acquis des enseignants titulaires",
        "nature": "Constitution",
        "base": "Art. 4 & 16 DDHC",
        "texte": (
            "Les enseignants et personnels déjà titularisés avant l'entrée en vigueur du présent code conservent leur statut et leurs droits acquis, "
            "et peuvent librement candidater auprès des établissements autonomes ou opter pour le contrat de droit commun revalorisé."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Déploiement ordonné sur vingt-quatre mois",
        "nature": "Codification",
        "base": "Transition fluide sur deux rentrées scolaires",
        "texte": (
            "Un décret en Conseil d'État organise sur vingt-quatre mois (deux rentrées scolaires) la mise en place du chèque éducation, "
            "l'autonomisation juridique des établissements et le redéploiement des personnels administratifs des rectorats et organismes dissous dans le respect de leurs droits acquis."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Abrogation intégrale du Code de l'éducation antérieur (5 017 articles)",
        "nature": "Codification",
        "base": "Abrogation des 5 017 articles du Code de l'éducation en vigueur",
        "texte": (
            "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 5 017 articles des parties législative et réglementaire "
            "du Code de l'éducation en vigueur ainsi que toutes les dispositions réglementaires contraires ou redondantes."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Fin des rectorats prescriptifs, transparence et transition",
        "titre": "Entrée en vigueur et caractère de loi ordinaire",
        "nature": "Codification",
        "base": "Art. 34 Constitution (adoption par loi ordinaire sans révision constitutionnelle)",
        "texte": (
            "Le présent code relève intégralement du domaine de la loi ordinaire et entre en vigueur à la rentrée scolaire suivant le douzième mois après sa promulgation."
        ),
    },
]
