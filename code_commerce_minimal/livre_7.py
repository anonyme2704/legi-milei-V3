"""
Code de commerce minimal — Livre VII : interprétation, articulation avec le droit commun et dispositions finales (art. 146 à 151).
Reprend les clauses de fermeture éprouvées dans le Code du travail minimal (art. 100 à 103, V3.2)
et le Code de la consommation minimal (art. 74 à 77, V1.3).
"""
from __future__ import annotations

from code_commerce_minimal._base import A, L7

T71 = "Titre I — Interprétation et articulation avec le droit commun"
T72 = "Titre II — Dispositions finales"

ARTICLES: list[dict] = [
    A(146, L7, T71, "Interprétation", "ORDRE_PUBLIC_MINIMAL",
      "1. Les dispositions du présent code, et les autres règles de droit appliquées en relation avec elles, s'interprètent, dans toute la mesure du possible, à la lumière du texte et de la finalité des actes de l'Union applicables et de la jurisprudence de la Cour de justice de l'Union européenne, y compris lorsqu'elles ne transposent pas ces actes.\n"
      "2. Les autres dispositions qui restreignent la liberté contractuelle, la liberté statutaire ou la liberté d'entreprendre sont d'interprétation stricte. Elles ne peuvent être étendues par analogie à des personnes, des sociétés ou des situations qu'elles ne visent pas. Le présent paragraphe s'applique sous réserve du paragraphe 1 et de l'effectivité des droits conférés par le droit de l'Union.\n"
      "3. Lorsqu'un acte de l'Union auquel renvoie le présent code permet aux États membres d'imposer des obligations supplémentaires ou plus strictes, cette faculté n'est pas exercée par le présent code, sauf disposition expresse de celui-ci ; le présent paragraphe est sans effet sur les dispositions d'autres codes et lois qui exercent ces facultés dans les matières qu'ils régissent. Lorsqu'il leur permet d'alléger une obligation ou d'accorder une exemption, la faculté est exercée dans la mesure prévue par le présent code.\n"
      "4. Lorsque le présent code rend applicables des dispositions d'un acte de l'Union comme dispositions du présent code, les obligations que ces dispositions demandent aux États membres de mettre à la charge des entreprises, des sociétés, de leurs dirigeants ou des contrôleurs légaux s'imposent directement à ceux-ci, et les droits qu'elles demandent de reconnaître aux associés, aux créanciers et aux tiers leur sont directement reconnus. Une telle disposition ne peut toutefois pas tenir lieu d'un choix que l'acte réserve aux États membres : à défaut de choix exprès du présent code, la faculté n'est pas exercée. En cas de divergence entre un article du présent code et la disposition de l'Union qu'il transpose, celle-ci prévaut.\n"
      "5. Les renvois aux directives visent celles-ci dans leur rédaction en vigueur à la date de publication du présent code ; les renvois aux règlements de l'Union visent ceux-ci dans leur rédaction en vigueur.\n"
      "6. Les choix du présent code qui vont au-delà de la transposition des actes de l'Union, notamment les allègements de la réglementation antérieure, poursuivent des objectifs propres de liberté d'entreprendre, de liberté contractuelle et de simplification ; ils ne sont ni imposés ni justifiés par la mise en œuvre de ces actes.",
      cj=["CJUE 13 nov. 1990, Marleasing, C-106/89 (interprétation conforme)", "Art. 4 DDHC ; Cons. const. 81-132 DC (liberté d'entreprendre)",
          "Art. 34 de la Constitution (incompétence négative : renvois statiques aux directives)"],
      old="Principe de spécialité des régimes du code de commerce ; jurisprudence étendant par analogie les règles protectrices (pratiques restrictives, statut des baux, agents commerciaux)",
      surt="Fermeture du code : le juge ne peut ni étendre une contrainte nationale par analogie, ni présumer l'exercice d'une faculté de durcissement ; les choix d'allègement sont assumés comme des choix nationaux (clauses de non-régression des directives)."),
    A(147, L7, T71, "Articulation avec le droit commun et la jurisprudence", "ORDRE_PUBLIC_MINIMAL",
      (
          "1. "
          "Les obligations d'une entreprise, d'une société ou de ses dirigeants envers ses cocontractants, ses associés, ses créanciers et les tiers sont celles que prévoient la loi, le droit de l'Union, les statuts et le contrat. "
          "Le juge ne peut en créer aucune autre en l'absence de texte, notamment aucun devoir de conseil ou de mise en garde envers un professionnel, aucune obligation de maintenir une relation commerciale ou d'en indemniser la cessation au-delà du préavis convenu ou, à défaut, d'un préavis raisonnable, et aucun contrôle du prix ou de l'équilibre des prestations entre entreprises autre que celui de la violence par abus d'un état de dépendance mentionnée à l'article 118. "
          "Pour l'application du droit commun de la responsabilité contractuelle et extracontractuelle, constitue une faute la violation d'une obligation prévue par la loi, le droit de l'Union, les statuts ou le contrat, ou un fait intentionnel ou d'imprudence caractérisée ; "
          "le manquement à un devoir que le présent paragraphe exclut ne peut être qualifié de faute. "
          "Le présent paragraphe s'applique sans préjudice du dol, de la violence et de l'interprétation conforme prévue à l'article 146, y compris pour combler une lacune du présent code.\n"
          "2. "
          "Le créancier qui consent des concours à une entreprise n'est responsable des préjudices subis du fait de ces concours qu'en cas de fraude, d'immixtion caractérisée dans la gestion du débiteur ou si les garanties prises en contrepartie sont disproportionnées à ces concours.\n"
          "3. "
          "Le préjudice n'est jamais présumé : "
          "sa réparation suppose la preuve d'un dommage et de son lien avec le manquement, sous réserve des présomptions, des indemnités forfaitaires et du pouvoir d'estimation du juge prévus par le présent code ou par le droit de l'Union, ou requis par l'effectivité des droits que celui-ci confère.\n"
          "4. "
          "La personnalité morale d'une société et la séparation de son patrimoine d'avec celui de ses associés ou d'une autre société du même groupe ne peuvent être écartées, notamment par l'extension d'une procédure collective, qu'en cas de fictivité ou de fraude, sans préjudice de l'application de la notion d'entreprise au sens des articles 101 et 102 du traité sur le fonctionnement de l'Union européenne pour l'imputation des amendes et de la responsabilité civile prévues aux articles 113, 116 et 117.\n"
          "5. "
          "Les recommandations d'organismes professionnels ou d'autorités ne créent d'obligations que si le contrat ou les statuts y renvoient, ou si la loi, un engagement international ou un acte de l'Union leur donne cet effet. "
          "Les usages n'obligent que si les parties s'y sont référées ou n'ont pas écarté un usage constant de leur activité, ou si le présent code ou un engagement international de la France le prévoit."
      ),
      cj=["Cons. const. 82-144 DC (principe de responsabilité pour faute, réservé)", "Art. 1211 du code civil (préavis raisonnable dans les contrats à durée indéterminée)",
          "Cass. com. 6 févr. 2007 et jurisprudence sur le devoir de mise en garde ; ancien art. L. 650-1 (soutien abusif)", "Art. 2 et 17 DDHC (propriété des associés et des créanciers)"],
      old="Ancien art. L. 650-1 (repris au § 2) ; ancien art. L. 621-2, al. 2 (extension pour confusion des patrimoines) ; jurisprudence sur la rupture brutale, le devoir de mise en garde, le préjudice « nécessairement » causé par un acte de concurrence déloyale",
      surt="Choix national : le juge ne peut plus créer de devoirs, d'obligations de maintien des relations ni de contrôle des prix entre entreprises ; l'extension de procédure pour simple confusion des patrimoines est supprimée ; le préjudice n'est jamais présumé hors les cas prévus par le droit de l'Union."),
    A(148, L7, T71, "Conséquences civiles des manquements", "ORDRE_PUBLIC_MINIMAL",
      "1. Sauf disposition contraire du présent code ou d'un acte de l'Union, le manquement à une obligation du présent code n'entraîne que : a) l'exécution de l'obligation, l'injonction de l'exécuter, le cas échéant sous astreinte, ou la régularisation ; b) les conséquences propres prévues par l'article méconnu, telles que l'inopposabilité, la déchéance d'un droit ou la nullité ; c) la réparation du préjudice prouvé.\n"
      "2. Sous réserve de l'article 39, qui fixe limitativement les causes de nullité d'une société, la nullité des actes et délibérations d'une société n'est encourue que si une disposition du présent code ou du droit de l'Union la prévoit, ou en cas de fraude, de vice du consentement ou d'incapacité. Elle est écartée lorsque la cause en a disparu au jour où le juge statue, et le juge peut accorder un délai pour régulariser. L'action se prescrit par trois ans à compter du jour où la nullité est encourue ou, en cas de fraude ou de vice du consentement, du jour où le titulaire de l'action a connu ou aurait dû connaître la cause de nullité.\n"
      "3. Une irrégularité de forme ou de procédure n'entraîne la nullité que si elle porte sur une formalité exigée par un acte de l'Union ou si elle a privé un associé ou un créancier d'un droit que le présent code lui reconnaît.\n"
      "4. Il ne peut être alloué de dommages et intérêts punitifs ou multiples excédant le préjudice réparable. Le présent paragraphe ne fait obstacle ni à l'astreinte, ni à la clause pénale, ni aux amendes civiles et indemnités forfaitaires prévues par le présent code ou par un acte de l'Union.",
      ue=["32017L1132 (art. 11 et 12 : causes limitatives de nullité des sociétés)"],
      cj=["Art. 8 DDHC ; principe de sécurité juridique", "Anciens art. L. 235-1 à L. 235-14 (nullités des sociétés)"],
      old="L. 235-1 à L. 235-14 ; nullités et sanctions civiles dispersées dans le code",
      surt="Choix national : liste fermée des conséquences civiles ; nullités réservées aux cas prévus, à la fraude et aux vices du consentement ; régularisation toujours possible."),
    A(149, L7, T72, "Outre-mer", "ORDRE_PUBLIC_CONSTITUTION",
      "1. Le présent code est applicable en Guadeloupe, en Guyane, en Martinique, à La Réunion, à Mayotte, à Saint-Martin, à Saint-Barthélemy, à Saint-Pierre-et-Miquelon et dans les îles Wallis et Futuna, sous réserve des compétences reconnues à ces collectivités par leur statut.\n"
      "2. Le présent code n'est pas applicable en Nouvelle-Calédonie ni en Polynésie française ; les dispositions de l'ancien code de commerce qui y étaient applicables y demeurent en vigueur dans leur rédaction antérieure au présent code.\n"
      "3. À Saint-Barthélemy, à Saint-Pierre-et-Miquelon et dans les îles Wallis et Futuna, les dispositions du présent code qui transposent un acte de l'Union s'appliquent comme règles nationales, à l'exception de celles qui organisent la coopération avec les institutions et autorités de l'Union ou des autres États membres et de celles qui renvoient au règlement (UE) 2015/848, sous réserve des actes pris par la collectivité dans les matières de sa compétence.",
      ue=["Traité sur le fonctionnement de l'Union européenne (art. 349 et 355 : régions ultrapériphériques et pays et territoires d'outre-mer)"],
      cj=["Art. 72-3, 73, 74 et 77 de la Constitution", "Loi organique n° 99-209 du 19 mars 1999 (Nouvelle-Calédonie) ; loi organique n° 2004-192 du 27 février 2004 (Polynésie française)"],
      old="Livre IX (L. 910-1 à L. 960-5 ; 458 articles d'adaptation)",
      surt="Choix national : une seule règle d'application outre-mer au lieu de 458 articles d'adaptation."),
    A(150, L7, T72, "Abrogation et clause de sauvegarde", "ORDRE_PUBLIC_CONSTITUTION",
      (
          (
              "1. "
              "À l'entrée en vigueur du présent code, les parties législative et réglementaire de l'ancien code de commerce sont abrogées, sous réserve de l'article 101, paragraphe 2, de l'article 149, paragraphe 2, de l'article 151, paragraphe 3, et du présent paragraphe. "
              "Les articles L. "
              "444-1 à L. "
              "444-7 (tarifs réglementés des professions du droit) et les textes pris pour leur application demeurent en vigueur, sauf pour la rémunération des praticiens de l'insolvabilité. "
              "Les articles L. "
              "710-1 à L. "
              "713-18 (chambres de commerce et d'industrie), L. "
              "721-1 à L. "
              "732-8 (tribunaux des activités économiques et juridictions commerciales particulières) et L. "
              "741-1 à L. "
              "743-15 (greffes), ainsi que les dispositions réglementaires prises pour leur application, sont transférés sans modification de leur rédaction : "
              "les premiers dans une loi relative aux chambres consulaires, les autres dans le code de l'organisation judiciaire. "
              "Les tribunaux de commerce exercent les attributions que le présent code confie au tribunal des activités économiques ; "
              "ils prennent cette dénomination à l'entrée en vigueur du Code de l'organisation judiciaire minimal et toute mention du tribunal de commerce s'entend alors de ce tribunal.\n"
              "2. "
              "Les sociétés et groupements existants conservent leur personnalité morale et ne sont pas tenus de modifier leurs statuts. "
              "Les stipulations statutaires contraires à une disposition impérative du présent code sont remplacées de plein droit par celle-ci ; "
              "les stipulations qui renvoient à une disposition abrogée gardent leur effet comme stipulations statutaires. "
              "Les immatriculations, inscriptions, dépôts et publicités régulièrement effectués avant l'entrée en vigueur du présent code valent au registre prévu à l'article 7, sans formalité ni frais ; "
              "les greffes en transfèrent les dossiers au teneur du registre.\n"
              "3. "
              "Les contrats en cours à l'entrée en vigueur du présent code demeurent régis par les dispositions applicables lors de leur conclusion jusqu'à leur terme ou, pour les contrats à durée indéterminée, pendant trois ans, sauf accord contraire des parties. "
              "Les dispositions qui transposent un acte de l'Union s'appliquent à ces contrats dans les conditions prévues par cet acte.\n"
              "4. "
              "Les baux commerciaux en cours demeurent régis par les dispositions abrogées jusqu'à leur terme ; "
              "le droit au renouvellement ou, à défaut, à l'indemnité d'éviction ouvert à ce terme est maintenu une dernière fois. "
              "Le bail renouvelé relève du droit commun. "
              "Le bail qui se poursuit par tacite prolongation à l'entrée en vigueur du présent code est réputé venir à terme trois ans après cette date. "
              "Le paragraphe 3 ne s'applique pas aux baux commerciaux.\n"
              "5. "
              "Les sûretés conventionnelles et judiciaires constituées, les privilèges et sûretés légales nés et les inscriptions prises avant l'entrée en vigueur du présent code conservent leurs effets et leur rang selon les dispositions sous l'empire desquelles ils sont nés, y compris dans les procédures ouvertes après cette date, par dérogation au paragraphe 3 de l'article 140. "
              "Toutefois, les privilèges généraux du Trésor public et des organismes de sécurité sociale ne sont opposables que s'ils ont été inscrits à cette date.\n"
              "6. "
              "Les procédures collectives ouvertes avant l'entrée en vigueur du présent code se poursuivent selon les dispositions antérieures. "
              "Les administrateurs judiciaires et les mandataires judiciaires en exercice à cette date sont inscrits de plein droit sur la liste prévue à l'article 121. "
              "Les réserves de réévaluation comptables régulièrement constituées avant cette date conservent leur régime comptable et fiscal antérieur. "
              "Les mandats de commissaire aux comptes en cours se poursuivent jusqu'à leur terme ; "
              "la société qui n'est plus tenue de faire contrôler ses comptes peut y mettre fin lors de l'approbation des comptes de l'exercice suivant. "
              "Les mandats en cours des membres de la Haute autorité de l'audit et de l'Autorité de la concurrence se poursuivent jusqu'à leur terme.\n"
              "7. "
              "Les faits constitutifs d'infractions supprimées par le présent code ne peuvent plus être poursuivis ni punis sous ces qualifications ; "
              "les poursuites en cours se poursuivent, le cas échéant, sous la qualification d'une infraction maintenue dont les éléments constitutifs sont réunis, sans que la peine prononcée puisse excéder celle qu'encourait l'auteur sous la qualification initiale. "
              "Les peines prononcées pour ces seules infractions cessent de recevoir exécution. "
              "La juridiction pénale saisie demeure compétente pour statuer sur l'action civile. "
              "Les autorisations et déclarations préalables supprimées par le présent code deviennent sans objet.\n"
              "8. "
              "Les articles 147 et 148 ne s'appliquent qu'aux faits générateurs et aux actes postérieurs à l'entrée en vigueur du présent code. "
              "Les actions fondées sur des faits antérieurs, y compris les instances en cours, demeurent régies par les règles légales et jurisprudentielles applicables à la date de ces faits."
          )
      ),
      cj=["Cons. const. 98-401 DC et 2002-465 DC (maintien de l'économie des conventions légalement conclues)", "Cons. const. 80-127 DC (rétroactivité de la loi pénale plus douce)",
          "Art. 1er du protocole n° 1 à la Convention européenne des droits de l'homme (droit au renouvellement du bail en cours)"],
      old="Code de commerce : 7 283 articles (L, R, D, A)",
      surt="Choix national : abrogation de l'ancien code avec une clause de sauvegarde pour les contrats, les baux, les sûretés, les procédures et les mandats en cours ; les règles d'organisation des juridictions et des chambres consulaires quittent le code sans être modifiées."),
    A(151, L7, T72, "Entrée en vigueur et dates d'application différées", "ORDRE_PUBLIC_MINIMAL",
      (
          "1. "
          "Le présent code entre en vigueur le premier jour du septième mois suivant sa publication.\n"
          "2. "
          "L'article 58, qui transpose la directive (UE) 2024/2810 dont le délai de transposition est expiré, entre en vigueur le lendemain de la publication du présent code ; "
          "les dispositions de l'ancien code qui lui sont contraires sont abrogées à la même date.\n"
          "3. "
          "Les dispositions qui fixent elles-mêmes leur date d'application s'appliquent à cette date ; "
          "jusqu'à celle-ci, les dispositions antérieures qu'elles remplacent ne demeurent applicables que si elles transposent un acte de l'Union déjà applicable. "
          "Il en va notamment ainsi : "
          "a) des dispositions du livre II issues de la directive (UE) 2025/25, applicables à compter du 31 juillet 2028, et de l'information sur les groupes, applicable à compter du 1er août 2029 ; "
          "b) du titre II du livre IV relatif à l'information en matière de durabilité, qui entre en vigueur au plus tard le 19 mars 2027 et s'applique aux exercices ouverts à compter du 1er janvier 2027, et à compter du 1er janvier 2028 pour les groupes de pays tiers ; "
          "c) du devoir de vigilance, applicable à compter du 26 juillet 2029 ; "
          "d) des articles 123, paragraphe 2, 137, 138, 139 et 143, paragraphe 2, applicables à compter du 22 janvier 2029 ; "
          "jusqu'à cette date, le débiteur en cessation des paiements ou, s'il est une personne morale, ses dirigeants demandent l'ouverture d'un redressement ou d'une liquidation judiciaire dans les quarante-cinq jours qui suivent cette cessation, et les anciens articles L. 631-8 et L. 632-1 à L. 632-4 demeurent applicables aux actes devenus parfaits avant cette date, y compris dans les procédures ouvertes après celle-ci.\n"
          "4. "
          "Le Gouvernement présente au Parlement, tous les trois ans, un rapport qui recense les dispositions du présent code allant au-delà d'un acte de l'Union et les facultés d'allègement non encore exercées."
      ),
      cj=["Principe de sécurité juridique (délai d'adaptation)"],
      old="—",
      surt="Choix national : délai d'adaptation de six mois ; réexamen périodique tourné vers l'allègement."),
]
