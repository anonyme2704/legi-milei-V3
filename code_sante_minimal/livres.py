# -*- coding: utf-8 -*-
"""
Code de la santé publique minimal (V1.0 — 60 articles, 5 Livres).
Remplace les 13 551 articles (1 777 037 mots) du Code de la santé publique en vigueur.
100 % compatible avec le socle UE (2001/83 Médicaments, Règl. 2017/745 MDR, Règl. 536/2014 Essais cliniques,
2005/36 Diplômes santé, Règl. 2022/2371 Menaces transfrontières)
et 100 % adoptable par simple loi ordinaire (Alinéa 11 Préambule 1946 ; Art. 2, 4, 8, 14, 16, 17 DDHC ; Art. 34 & 66 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — DROITS DES PATIENTS, CONSENTEMENT ET LIBERTÉS SANITAIRES (1-12)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Protection de la santé et liberté du patient",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule 1946 ; Art. 2 & 4 DDHC",
        "texte": (
            "Conformément au onzième alinéa du Préambule de 1946 et aux articles 2 et 4 de la Déclaration des droits de l'homme et du citoyen, "
            "toute personne a droit à la protection de sa santé et choisit librement son professionnel de santé, son établissement de soins et son assureur."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Consentement libre et éclairé obligatoire",
        "nature": "Constitution",
        "base": "Inviolabilité du corps humain ; Liberté individuelle",
        "texte": (
            "Aucun acte médical ni aucun traitement ne peut être pratiqué sans le consentement libre et éclairé de la personne, "
            "lequel peut être retiré à tout moment. Le médecin informe loyalement le patient des bénéfices, risques et alternatives, "
            "et respecte son refus de soins ainsi que ses directives anticipées ou sa personne de confiance."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Secret médical et propriété du dossier médical numérique",
        "nature": "Constitution + UE",
        "base": "Art. 2 DDHC ; RGPD & Espace européen des données de santé (EHDS)",
        "texte": (
            "Toute personne prise en charge par un professionnel ou un établissement de santé bénéficie du secret médical absolu. "
            "Le patient dispose d'un accès numérique direct, gratuit et immédiat à l'intégralité de son dossier médical, "
            "qu'il peut librement partager ou transférer à tout praticien ou application sécurisée conforme au droit européen des données de santé."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Menaces sanitaires graves (Règl. 2022/2371) et verrou constitutionnel anti-confinement",
        "nature": "UE + Constitution",
        "base": "Règlement (UE) 2022/2371 ; Art. 66 Constitution (CC 2021-824 DC)",
        "texte": (
            "La surveillance épidémiologique et la coordination face aux menaces transfrontières graves pour la santé s'exercent conformément au règlement (UE) 2022/2371. "
            "Conformément à l'article 66 de la Constitution, aucune mesure restreignant la liberté d'aller et venir, imposant un confinement, un passe sanitaire "
            "ou la fermeture d'établissements privés ne peut être prise par décret sans autorisation expresse d'une loi limitée à trente jours, strictement proportionnée "
            "et soumise au contrôle immédiat du juge."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Vaccinations : liberté et transparence scientifique",
        "nature": "Constitution + Souplesse",
        "base": "Art. 2 DDHC ; Fin des obligations vaccinales générales par décret",
        "texte": (
            "La vaccination repose prioritairement sur l'information scientifique transparente et le consentement éclairé. "
            "Aucune obligation vaccinale nouvelle ne peut être instituée par voie réglementaire ; les obligations vaccinales pédiatriques strictement nécessaires "
            "relèvent exclusivement de la loi et ouvrent droit à une indemnisation intégrale et rapide en cas d'effet indésirable grave imputable."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Substances d'origine humaine (sang, tissus, cellules — Règl. SoHO)",
        "nature": "UE",
        "base": "Règlement (UE) 2024/1938 (SoHO)",
        "texte": (
            "Le don volontaire et non rémunéré, la collecte, le contrôle, la conservation et la distribution du sang, des tissus, des cellules et des organes humains "
            "sont directement régis par le règlement (UE) 2024/1938 (SoHO) et le principe de non-patrimonialité du corps humain."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Liberté garantie de l'interruption volontaire de grossesse",
        "nature": "Constitution",
        "base": "Art. 34 Constitution (loi constitutionnelle du 8 mars 2024)",
        "texte": (
            "Conformément à l'article 34 de la Constitution, la liberté garantie à la femme d'avoir recours à une interruption volontaire de grossesse "
            "s'exerce jusqu'à la fin de la quatorzième semaine de grossesse, dans le respect de la clause de conscience individuelle des professionnels de santé."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Assistance médicale à la procréation et fin de vie",
        "nature": "Constitution",
        "base": "Dignité humaine et autonomie de la personne",
        "texte": (
            "Les conditions éthiques de l'assistance médicale à la procréation, de la recherche sur l'embryon et de l'accompagnement palliatif en fin de vie "
            "(droit à la sédation profonde et continue contre les souffrances réfractaires) sont fixées exclusivement par la loi dans le respect de la dignité humaine."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Responsabilité médicale fondée sur la faute prouvée",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique des praticiens ; Solidarité nationale sur l'aléa",
        "texte": (
            "Les professionnels et établissements de santé sont responsables des conséquences dommageables d'actes de prévention, de diagnostic ou de soins "
            "exclusivement en cas de faute prouvée. L'aléa thérapeutique grave non fautif relève de l'indemnisation prévue au Code de la sécurité sociale minimal."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Prévention fondée sur la science et protection des mineurs",
        "nature": "Souplesse libérale",
        "base": "Protection des mineurs (alcool/tabac/stupéfiants) ; Fin du paternalisme réglementaire",
        "texte": (
            "La vente d'alcool, de tabac et de produits nicotinés est strictement interdite aux mineurs de moins de dix-huit ans. "
            "L'étiquetage des produits du tabac applique strictement la directive 2014/40/UE sans surtransposition nationale ni restriction disproportionnée sur les produits de réduction des risques."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Salubrité de l'eau potable (strict socle UE)",
        "nature": "UE",
        "base": "Dir. (UE) 2020/2184 (Eau destinée à la consommation humaine)",
        "texte": (
            "Les normes de qualité et de contrôle sanitaire des eaux destinées à la consommation humaine sont strictement alignées sur la directive (UE) 2020/2184."
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Droits des patients, consentement et libertés sanitaires",
        "titre": "Transparence de la qualité des soins en open data",
        "nature": "Souplesse libérale",
        "base": "Information libre des patients",
        "texte": (
            "Les indicateurs objectifs de qualité, taux d'infections nosocomiales, délais d'attente et tarifs pratiqués par tous les établissements publics et privés "
            "sont publiés librement en données ouvertes afin d'éclairer le choix des patients."
        ),
    },

    # =========================================================================
    # LIVRE II — LIBÉRALISATION DES PROFESSIONS DE SANTÉ ET FIN DES PÉNURIES (13-24)
    # =========================================================================
    {
        "num": 13,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Abrogation du numerus clausus et du numerus apertus",
        "nature": "Souplesse libérale",
        "base": "Fin de la pénurie organisée de médecins ; Liberté de formation accréditée",
        "texte": (
            "Tout contingentement administratif du nombre d'étudiants admis en études de médecine, pharmacie, odontologie, maïeutique ou soins infirmiers "
            "(numerus clausus et numerus apertus) est intégralement abrogé. "
            "Les universités publiques et les facultés privées accréditées forment librement les futurs praticiens selon leurs capacités d'encadrement clinique, "
            "la qualification finale étant validée par un examen national anonyme de compétences cliniques."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Reconnaissance automatique des diplômes de santé européens (Dir. 2005/36/CE)",
        "nature": "UE",
        "base": "Art. 21, 24, 31 & 44 dir. 2005/36/CE (Qualifications professionnelles)",
        "texte": (
            "Conformément à l'article 21 de la directive 2005/36/CE, les titres de formation de médecin, médecin spécialiste, infirmier responsable de soins généraux, "
            "praticien de l'art dentaire, sage-femme et pharmacien délivrés dans tout État membre de l'Union européenne bénéficient de la reconnaissance automatique immédiate "
            "pour l'exercice en France, sur simple vérification électronique en quinze jours."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Procédure accélérée pour les praticiens diplômés hors UE (PADHUE)",
        "nature": "Souplesse libérale",
        "base": "Résorption immédiate des déserts médicaux",
        "texte": (
            "Les médecins et soignants titulaires d'un diplôme délivré hors de l'Union européenne obtiennent l'autorisation de plein exercice en France "
            "dans un délai maximal de soixante jours après réussite à une épreuve objective de vérification des connaissances cliniques et de maîtrise de la langue française, "
            "sans quota annuel limitatif."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Liberté totale d'installation et de cumul des praticiens",
        "nature": "Constitution + Souplesse",
        "base": "Art. 4 DDHC (liberté d'entreprendre)",
        "texte": (
            "Tout professionnel de santé régulièrement qualifié s'installe librement sur l'ensemble du territoire national, choisit librement son mode d'exercice "
            "(libéral, salarié, société commerciale de soins ou mixte) et peut librement exercer sur plusieurs sites. "
            "Toute mesure coercitive de régulation d'installation ou de déconventionnement géographique est interdite."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Délégation élargie d'actes et accès direct aux paramédicaux",
        "nature": "Souplesse libérale",
        "base": "Désengorgement des cabinets médicaux et des urgences",
        "texte": (
            "Les infirmiers en pratique avancée, pharmaciens, sages-femmes, masseurs-kinésithérapeutes, opticiens et orthoptistes peuvent recevoir directement les patients sans ordonnance préalable "
            "pour les soins courants, renouvellements d'ordonnances chroniques, vaccinations, bilans visuels et prescriptions de premier recours relevant de leur champ de compétence."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Liberté de la télémédecine et des outils d'aide au diagnostic (IA médicale)",
        "nature": "Souplesse libérale",
        "base": "Abrogation du plafond de 20 % de téléconsultation et de la territorialité rigide",
        "texte": (
            "La pratique de la télémédecine, de la téléconsultation et de la télé-expertise est libre sans plafond de part d'activité, sans obligation de consultation présentielle préalable "
            "et sans restriction territoriale. Les logiciels d'intelligence artificielle médicale certifiés selon le règlement (UE) 2017/745 (MDR) sont librement utilisés par les praticiens."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Fin de la cotisation obligatoire et des monopoles des Ordres de santé",
        "nature": "Constitution + Souplesse",
        "base": "Art. 4 & 14 DDHC ; Dir. 2006/123/CE ; Liberté d'information loyale",
        "texte": (
            "L'affiliation et les cotisations obligatoires aux Ordres nationaux des professions de santé ainsi que leurs restrictions corporatistes à la publicité loyale ou aux formes sociétaires sont abrogées. "
            "L'enregistrement des diplômes est assuré gratuitement sur le répertoire numérique public (RPPS) et la discipline professionnelle relève d'une juridiction disciplinaire indépendante."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Exercice protégé des actes médicaux à haut risque",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule 1946 (sécurité des patients)",
        "texte": (
            "La chirurgie, l'anesthésie, la prescription de médicaments soumis à ordonnance et les actes invasifs à risque élevé demeurent réservés aux praticiens titulaires des titres qualifiants reconnus "
            "conformément aux articles 13 à 15, toute usurpation de titre médical demeurant pénalement réprimée."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Liberté d'ouverture des cabinets de groupe et centres de santé privés",
        "nature": "Souplesse libérale",
        "base": "Fin de l'agrément préalable ARS pour les centres médicaux et dentaires",
        "texte": (
            "Toute société ou association peut librement ouvrir un centre de santé médical, dentaire ou ophtalmologique sur simple déclaration électronique attestant de la qualification des praticiens "
            "et du respect des normes d'hygiène, sans agrément préalable."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Formation continue libre des soignants",
        "nature": "Souplesse libérale",
        "base": "Suppression de l'Agence nationale du DPC obligatoire",
        "texte": (
            "L'Agence nationale du développement professionnel continu (ANDPC) est dissoute ; les professionnels de santé actualisent librement leurs connaissances auprès des organismes de leur choix."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Assurance responsabilité civile professionnelle libre",
        "nature": "Souplesse libérale",
        "base": "Cohérence Code des assurances minimal",
        "texte": (
            "Tout professionnel ou établissement de santé libéral ou privé souscrit librement une assurance de responsabilité civile professionnelle auprès de tout assureur agréé dans l'Union européenne."
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Libéralisation des professions de santé et fin des pénuries",
        "titre": "Liberté des professions de bien-être non médicales",
        "nature": "Souplesse libérale",
        "base": "Clarté entre médecine réglementée et activités de bien-être",
        "texte": (
            "Les activités de bien-être et de conseil non médicales s'exercent librement sous la seule interdiction de poser un diagnostic médical, de prescrire un traitement "
            "ou d'inciter un patient à interrompre des soins médicaux."
        ),
    },

    # =========================================================================
    # LIVRE III — HÔPITAUX AUTONOMES, CLINIQUES ET DISSOLUTION DES ARS (25-35)
    # =========================================================================
    {
        "num": 25,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Dissolution des Agences régionales de santé (ARS)",
        "nature": "Souplesse libérale",
        "base": "Fin de la bureaucratie sanitaire régionale ; Économie de milliards d'euros de gestion",
        "texte": (
            "Les Agences régionales de santé (ARS), les schémas régionaux de santé prescriptifs (PRS), les conférences régionales de santé et les groupements hospitaliers de territoire (GHT) obligatoires sont abrogés. "
            "Les seules missions régaliennes de veille épidémiologique et d'inspection de sécurité sont exercées par l'autorité scientifique nationale visée à l'article 49."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Suppression des autorisations administratives de lits et d'équipements lourds",
        "nature": "Souplesse libérale",
        "base": "Fin de la pénurie organisée d'IRM, scanners, blocs opératoires et lits d'hôpitaux",
        "texte": (
            "Le régime d'autorisation préalable d'activités de soins et d'équipements matériels lourds (IRM, scanners, TEP, chirurgie, maternités) fondé sur des quotas territoriaux est abrogé. "
            "Tout établissement public ou privé peut librement ouvrir des lits, installer des équipements d'imagerie ou exercer des activités de soins "
            "dès lors qu'il satisfait aux normes techniques objectives de sécurité médicale et de radioprotection (directive 2013/59/Euratom), attestées par déclaration et contrôle indépendant."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Autonomie complète de gestion des hôpitaux publics",
        "nature": "Souplesse libérale",
        "base": "Fin de la tutelle ministérielle/ARS ; Gouvernance au plus près des soignants",
        "texte": (
            "Chaque hôpital public est un établissement autonome doté d'un conseil de surveillance associant élus locaux, médecins et représentants des patients. "
            "Sa direction dispose de la pleine autonomie budgétaire, d'investissement, de partenariat public-privé et de gestion des ressources humaines, "
            "pouvant recruter et rémunérer ses soignants au mérite selon le Code du travail minimal hors grilles statutaires rigides."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Permanence des soins et urgences ouvertes au secteur privé",
        "nature": "Souplesse libérale",
        "base": "Désengorgement des urgences ; Contrats transparents",
        "texte": (
            "La permanence des soins et l'accueil des urgences sont assurés indifféremment par les établissements publics, les cliniques privées et les maisons médicales de garde "
            "rémunérés de manière transparente et identique à service égal."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Accréditation indépendante de la sécurité hospitalière",
        "nature": "Souplesse libérale",
        "base": "Qualité par certification concurrentielle (normes ISO / organismes accrédités)",
        "texte": (
            "La qualité et la sécurité des établissements de santé sont vérifiées périodiquement par des organismes d'accréditation indépendants reconnus au niveau européen, "
            "dont les rapports complets sont publiés en données ouvertes."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Soins psychiatriques sans consentement : contrôle judiciaire en 48 heures",
        "nature": "Constitution",
        "base": "Art. 66 Constitution (gardien de la liberté individuelle)",
        "texte": (
            "Conformément à l'article 66 de la Constitution, aucune hospitalisation psychiatrique sans consentement ne peut excéder quarante-huit heures "
            "sans décision motivée du juge des libertés et de la détention statuant après débat contradictoire avec l'assistance d'un avocat."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Libre création des EHPAD et résidences médicalisées",
        "nature": "Souplesse libérale",
        "base": "Fin du contingentement par appel à projets ARS/département",
        "texte": (
            "L'ouverture d'établissements d'hébergement pour personnes âgées dépendantes (EHPAD) et de résidences services médicalisées est libre sans procédure d'appel à projets contingenté, "
            "sous réserve du respect des normes de sécurité, de bientraitance et de transparence tarifaire."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Hospitalisation à domicile (HAD) libre",
        "nature": "Souplesse libérale",
        "base": "Innovation organisationnelle des soins",
        "texte": (
            "Les services d'hospitalisation à domicile et de soins infirmiers à domicile peuvent être créés et développés librement par tout établissement ou réseau de praticiens."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Liberté d'achat et de sous-traitance des hôpitaux",
        "nature": "Souplesse libérale",
        "base": "Cohérence Code de la commande publique minimal",
        "texte": (
            "Les hôpitaux publics recourent librement aux marchés, centrales d'achat européennes et prestations externalisées selon les seules règles du Code de la commande publique minimal."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Suppression des sanctions administratives de fermeture sans urgence avérée",
        "nature": "Constitution",
        "base": "Art. 16 DDHC",
        "texte": (
            "Hors danger grave et imminent pour la vie des patients, aucune suspension d'activité d'un établissement de santé ne peut être prononcée sans mise en demeure préalable "
            "et possibilité de recours suspensif devant le juge des référés."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Hôpitaux autonomes, cliniques et dissolution des ARS",
        "titre": "Coopération transfrontalière libre des hôpitaux",
        "nature": "UE",
        "base": "Dir. 2011/24/UE",
        "texte": (
            "Les établissements de santé situés en zone frontalière concluent librement des conventions de coopération et de partage de plateaux techniques avec les hôpitaux des États membres voisins."
        ),
    },

    # =========================================================================
    # LIVRE IV — MÉDICAMENTS, PHARMACIES LIBÉRÉES, MDR ET RECHERCHE (36-48)
    # =========================================================================
    {
        "num": 36,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Médicaments à usage humain au strict socle UE (Dir. 2001/83/CE)",
        "nature": "UE",
        "base": "Art. 6, 28 & 101 dir. 2001/83/CE ; Règl. (CE) n° 726/2004 (EMA)",
        "texte": (
            "Aucun médicament ne peut être mis sur le marché sans autorisation de mise sur le marché (AMM) délivrée par l'Agence européenne des médicaments (EMA) "
            "ou par l'autorité nationale selon la procédure décentralisée ou de reconnaissance mutuelle de la directive 2001/83/CE. "
            "Toute AMM délivrée au niveau européen est immédiatement valable en France sans réexamen administratif national."
        ),
    },
    {
        "num": 37,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Pharmacovigilance harmonisée UE et accès précoce aux thérapies innovantes",
        "nature": "UE + Souplesse",
        "base": "Art. 101 dir. 2001/83/CE ; Accès rapide aux traitements contre les maladies graves",
        "texte": (
            "La pharmacovigilance s'exerce en liaison directe avec la base européenne EudraVigilance conformément à la directive 2001/83/CE. "
            "Les médicaments innovants destinés aux maladies graves ou rares sans alternative thérapeutique bénéficient d'une autorisation d'accès précoce délivrée en trente jours."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Libéralisation des pharmacies : fin du numerus clausus et ouverture du capital",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Abrogation du seuil de 2 500 habitants et du monopole capitalistique",
        "texte": (
            "Le contingentement démographique d'ouverture et de transfert des pharmacies d'officine (seuil de 2 500 habitants) ainsi que l'interdiction de détention du capital par des non-pharmaciens sont abrogés. "
            "Toute officine ou réseau d'officines peut ouvrir librement dès lors que la dispensation des médicaments soumis à ordonnance est placée sous la responsabilité effective et personnelle d'un pharmacien diplômé."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Vente libre des médicaments sans ordonnance (OTC) et pharmacie en ligne UE",
        "nature": "UE + Souplesse",
        "base": "Art. 85 quater dir. 2001/83/CE (vente à distance)",
        "texte": (
            "Les médicaments non soumis à prescription médicale obligatoire (automédication courante) peuvent être vendus librement en parapharmacie, en grande distribution dans un espace dédié supervisé par un pharmacien, "
            "ainsi qu'en vente à distance au public par voie électronique conformément à l'article 85 quater de la directive 2001/83/CE (logo commun européen), "
            "les restrictions nationales empêchant les plateformes de pharmacie en ligne étant abrogées."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Fin de la régulation administrée des prix des médicaments non remboursés",
        "nature": "Souplesse libérale",
        "base": "Liberté des prix hors panier de base ; Lutte contre les pénuries de médicaments",
        "texte": (
            "Les prix des médicaments non inclus dans le panier de soins de base sont entièrement libres ; pour les médicaments remboursés, "
            "les prix sont négociés par contrat transparent sans clause de sauvegarde rétroactive confiscatoire pénalisant l'approvisionnement du marché français."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Libéralisation des laboratoires de biologie médicale",
        "nature": "Souplesse libérale",
        "base": "Fin des plafonds territoriaux et du monopole d'actionnariat",
        "texte": (
            "L'ouverture et l'exploitation de laboratoires de biologie médicale sont libres sans quota territorial ni restriction d'actionnariat, "
            "sous la seule condition d'accréditation technique (norme ISO 15189) et de validation biologique par un biologiste qualifié."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Dispositifs médicaux et diagnostics in vitro (Règlements MDR & IVDR)",
        "nature": "UE",
        "base": "Règlements (UE) 2017/745 (MDR) & (UE) 2017/746 (IVDR)",
        "texte": (
            "La mise sur le marché, l'évaluation clinique, le marquage CE et la surveillance après commercialisation des dispositifs médicaux et dispositifs médicaux de diagnostic in vitro "
            "sont directement régis par les règlements (UE) 2017/745 (MDR) et (UE) 2017/746 (IVDR), sans autorisation nationale supplémentaire."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Essais cliniques accélérés (Règlement 536/2014 et guichet CTIS)",
        "nature": "UE + Souplesse",
        "base": "Art. 1er, 5 & 6 règlement (UE) n° 536/2014 (Essais cliniques)",
        "texte": (
            "L'autorisation et la conduite des essais cliniques de médicaments à usage humain sont directement régies par le règlement (UE) n° 536/2014 via le portail européen unique (CTIS). "
            "Les délais d'évaluation éthique et scientifique sont strictement plafonnés aux délais européens (quarante-cinq jours), les formalités nationales redondantes étant abrogées."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Produits cosmétiques (Règlement UE direct)",
        "nature": "UE",
        "base": "Règlement (CE) n° 1223/2009 (Cosmétiques)",
        "texte": (
            "La sécurité, l'étiquetage et la mise sur le marché des produits cosmétiques sont directement régis par le règlement (CE) n° 1223/2009."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Stupéfiants et substances vénéneuses : contrôle strict et usage médical encadré",
        "nature": "International",
        "base": "Conventions ONU 1961/1971 ; Usage médical sur prescription",
        "texte": (
            "La fabrication, le commerce et la détention de substances stupéfiantes demeurent interdits hors autorisation médicale ou scientifique stricte "
            "conformément aux conventions internationales, la prescription médicale de médicaments dérivés autorisés par l'EMA étant libre."
        ),
    },
    {
        "num": 46,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Suppression de la loi anti-cadeaux bureaucratique (transparence simple)",
        "nature": "Souplesse libérale",
        "base": "Remplacement des autorisations ordinales préalables par la transparence publique",
        "texte": (
            "Les procédures d'autorisation préalable ordinale relatives aux conventions de recherche ou de formation entre industriels de santé et praticiens sont abrogées "
            "au profit de la seule déclaration publique de transparence des liens d'intérêts en données ouvertes."
        ),
    },
    {
        "num": 47,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Radioprotection au strict socle Euratom",
        "nature": "UE",
        "base": "Dir. 2013/59/Euratom",
        "texte": (
            "La protection contre les rayonnements ionisants lors des expositions médicales (radiologie, radiothérapie) est exclusivement régie par la directive 2013/59/Euratom."
        ),
    },
    {
        "num": 48,
        "livre": "Livre IV — Médicaments, pharmacies libérées, MDR et recherche",
        "titre": "Liberté des opticiens et audioprothésistes",
        "nature": "Souplesse libérale",
        "base": "Concurrence sur les équipements optiques et auditifs",
        "texte": (
            "La vente en magasin et en ligne de lunettes correctrices, lentilles et aides auditives certifiées CE (règlement 2017/745) est libre, "
            "l'opticien pouvant renouveler et adapter directement une ordonnance de moins de cinq ans."
        ),
    },

    # =========================================================================
    # LIVRE V — AUTORITÉ SCIENTIFIQUE UNIQUE, FISCALITÉ ET TRANSITION (49-60)
    # =========================================================================
    {
        "num": 49,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Fusion des agences sanitaires en une Autorité scientifique unique",
        "nature": "Souplesse libérale",
        "base": "Fusion ANSM + HAS + Santé publique France + ABM + INCa",
        "texte": (
            "L'ANSM, la Haute Autorité de santé (HAS), Santé publique France, l'Agence de la biomédecine et l'Institut national du cancer sont fusionnés "
            "au sein d'une Autorité nationale de sécurité sanitaire unique, recentrée sur les seules missions scientifiques d'évaluation, de pharmacovigilance et de veille épidémiologique "
            "exigées par le droit de l'Union européenne."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Financement budgétaire transparent et suppression des taxes affectées santé",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Conformément à l'article 14 de la Déclaration des droits de l'homme et du citoyen et à l'article 34 de la Constitution, "
            "l'Autorité nationale de sécurité sanitaire est financée exclusivement par crédits budgétaires votés en loi de finances ; "
            "les taxes affectées sectorielles sur l'industrie pharmaceutique et les dispositifs médicaux ainsi que les remises obligatoires hors loi de finances sont abrogées."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Droit au recours juridictionnel effectif et référé sanitaire",
        "nature": "Constitution",
        "base": "Art. 16 DDHC",
        "texte": (
            "Toute décision individuelle de refus d'AMM, de suspension d'activité ou de sanction sanitaire est motivée et susceptible d'un recours juridictionnel effectif devant le juge compétent."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Dépénalisation des manquements purement administratifs",
        "nature": "Constitution + Souplesse",
        "base": "Art. 8 DDHC (proportionnalité des peines)",
        "texte": (
            "Les délits pénaux sanctionnant des manquements purement déclaratifs ou administratifs en matière sanitaire sont abrogés. "
            "Seuls demeurent pénalement sanctionnés l'exercice illégal de la médecine à haut risque, la mise en danger délibérée des patients, la falsification de médicaments et le trafic de stupéfiants."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Libre administration locale et santé publique de proximité",
        "nature": "Constitution",
        "base": "Art. 72 Constitution",
        "texte": (
            "Conformément à l'article 72 de la Constitution, les collectivités territoriales restent libres de financer des maisons de santé ou équipements médicaux locaux "
            "sur leur budget propre sans autorisation préalable de l'État."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Accompagnement patrimonial transitoire des officines pharmaceutiques",
        "nature": "Constitution",
        "base": "Art. 17 DDHC (sécurité patrimoniale)",
        "texte": (
            "Une loi de finances organise un mécanisme transitoire d'amortissement fiscal exceptionnel des fonds de commerce d'officine pharmaceutique "
            "acquis à titre onéreux avant la promulgation du présent code afin d'accompagner la suppression du numerus clausus."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Suppression des comités, conseils et plans sanitaires nationaux redondants",
        "nature": "Souplesse libérale",
        "base": "Simplification administrative",
        "texte": (
            "L'ensemble des comités consultatifs, conseils nationaux, plans nationaux réglementaires et observatoires créés par le code abrogé à l'article 59 sont dissous."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Clause de fermeture anti-surtransposition sanitaire",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Aucune circulaire, recommandation de bonne pratique ou arrêté ministériel ne peut rétablir de numerus clausus, de quota d'équipements, "
            "de restriction d'installation ou de formalité excédant le présent code et le droit de l'Union européenne."
        ),
    },
    {
        "num": 57,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Non-rétroactivité et continuité des autorisations en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC",
        "texte": (
            "Les autorisations de mise sur le marché, essais cliniques en cours, agréments d'établissements et droits acquis des praticiens et personnels hospitaliers "
            "antérieurs à l'entrée en vigueur du présent code demeurent pleinement valables."
        ),
    },
    {
        "num": 58,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Transition ordonnée des ARS et agences fusionnées sur dix-huit mois",
        "nature": "Codification",
        "base": "Sécurité opérationnelle et droits acquis des personnels",
        "texte": (
            "Un décret en Conseil d'État organise sur dix-huit mois la dissolution des ARS et la fusion des agences sanitaires dans le strict respect des droits acquis des agents."
        ),
    },
    {
        "num": 59,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Abrogation intégrale du Code de la santé publique antérieur (13 551 articles)",
        "nature": "Codification",
        "base": "Abrogation des 13 551 articles du Code de la santé publique en vigueur",
        "texte": (
            "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des 13 551 articles des parties législative et réglementaire "
            "du Code de la santé publique en vigueur ainsi que toutes les dispositions réglementaires contraires ou redondantes."
        ),
    },
    {
        "num": 60,
        "livre": "Livre V — Autorité scientifique unique, fiscalité et transition",
        "titre": "Entrée en vigueur et caractère de loi ordinaire",
        "nature": "Codification",
        "base": "Art. 34 Constitution (adoption par loi ordinaire sans révision constitutionnelle)",
        "texte": (
            "Le présent code relève intégralement du domaine de la loi ordinaire et entre en vigueur le premier jour du septième mois suivant sa promulgation."
        ),
    },
]
