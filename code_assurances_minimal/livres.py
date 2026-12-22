"""
Code des assurances minimal (V2.1 — 52 articles).
Remplace les 2 389 articles (423 464 mots, 815 contraintes privées) du Code des assurances actuel,
100 % conforme au droit de l'UE (Solvabilité II, IDD, Auto, IRRD) et au bloc de constitutionnalité
(adoptable par simple loi ordinaire sans révision constitutionnelle).
"""
from __future__ import annotations

L1 = "Livre I — Liberté du contrat d'assurance"
L2 = "Livre II — Assurances obligatoires réduites au strict minimum"
L3 = "Livre III — Entreprises d'assurance et surveillance (Solvabilité II & IRRD)"
L4 = "Livre IV — Distribution d'assurances au strict plancher IDD"
L5 = "Livre V — Clauses de fermeture, sanctions et abrogation"


def A(num: int, livre: str, sec: str, titre: str, nature: str, texte: str, *, ue=None, cj=None, old="", surt=""):
    return {
        "num": num,
        "livre": livre,
        "titre_section": sec,
        "titre": titre,
        "nature": nature,
        "texte": texte,
        "sources_ue": ue or [],
        "sources_const_juris": cj or [],
        "replaces_old": old,
        "surtranspositions_supprimees": surt,
    }


ARTICLES: list[dict] = [
    # ============================== LIVRE I ==============================
    A(1, L1, "Titre I — Formation, tarification et exécution du contrat", "Principe de liberté contractuelle en assurance", "ORDRE_PUBLIC_CONSTITUTION",
      "Le contrat d'assurance est librement conclu entre l'assureur et le souscripteur. L'objet de la garantie, les plafonds, les franchises, les exclusions, la durée, les modalités de résiliation et le montant de la prime sont librement convenus par les parties, sous la seule réserve des dispositions d'ordre public du présent code.",
      cj=["Art. 4 DDHC (liberté contractuelle et liberté d'entreprendre)"],
      old="Art. L111-1 à L112-10 (ordre public quasi général de l'art. L111-2 interdisant presque toute dérogation)",
      surt="Renversement de l'art. L111-2 : la liberté contractuelle redevient le principe."),
    A(2, L1, "Titre I — Formation, tarification et exécution du contrat", "Liberté tarifaire et vérité actuarielle (Solvabilité II)", "ORDRE_PUBLIC_UE",
      "1. Conformément aux articles 21 et 181 de la directive 2009/138/CE (Solvabilité II), les entreprises d'assurance fixent librement leurs tarifs et conditions contractuelles, sans approbation préalable ni communication systématique à l'autorité de contrôle.\n"
      "2. Toute différenciation tarifaire fondée sur le sexe est interdite conformément à la directive 2004/113/CE. La clause réglementaire obligatoire de réduction-majoration (bonus-malus) et tout gel administratif des primes sont abrogés.",
      ue=["32009L0138 (Directive 2009/138/CE Solvabilité II, art. 21 et 181)", "Directive 2004/113/CE"],
      cj=["CJUE 1er mars 2011, Test-Achats, C-236/09"],
      old="Art. A121-1 annexe (barème légal unique de bonus-malus imposé à tous les assureurs)",
      surt="Fin du barème étatique uniforme de bonus-malus : concurrence tarifaire libre sur l'historique réel."),
    A(3, L1, "Titre I — Formation, tarification et exécution du contrat", "Déclaration du risque et bonne foi", "SUPPLETIF",
      "Le souscripteur répond exactement aux questions posées par l'assureur avant la conclusion du contrat. La fausse déclaration intentionnelle qui change l'objet du risque entraîne la nullité du contrat ; l'omission ou l'inexactitude non intentionnelle donne lieu, à défaut de stipulation contraire, à une réduction proportionnelle de l'indemnité. En assurance responsabilité civile automobile obligatoire (article 16), conformément aux articles 3 et 13 de la directive 2009/103/CE, la nullité du contrat pour fausse déclaration intentionnelle et la réduction proportionnelle d'indemnité sont inopposables aux tiers lésés et à leurs ayants droit, sans préjudice de l'action récursoire de l'assureur contre le souscripteur ou l'assuré fautif.",
      ue=["32009L0103 (Directive 2009/103/CE, art. 3 et 13 : inopposabilité aux tiers lésés)"],
      old="Art. L113-2, L113-8 et L113-9",
      surt="Règle claire et concise sans formalisme papier piège."),
    A(4, L1, "Titre I — Formation, tarification et exécution du contrat", "Information précontractuelle standardisée (IPID et PRIIPs)", "ORDRE_PUBLIC_UE",
      "Avant la conclusion d'un contrat d'assurance non-vie avec un consommateur, le distributeur fournit gratuitement le document d'information normalisé sur le produit d'assurance (IPID) prévu à l'article 20 de la directive (UE) 2016/97. Pour les produits d'investissement fondés sur l'assurance, le document d'informations clés est exclusivement régi par le règlement (UE) n° 1286/2014 (PRIIPs), d'application directe.",
      ue=["32016L0097 (Directive (UE) 2016/97 IDD, art. 20 § 5 à 8)", "Règlement (UE) n° 1286/2014 (PRIIPs)"],
      old="Art. L112-2 et fiches d'information nationales redondantes",
      surt="Un seul document européen (IPID / KID), suppression des surcouches documentaires françaises."),
    A(5, L1, "Titre I — Formation, tarification et exécution du contrat", "Durée et résiliation libres", "SUPPLETIF",
      "La durée du contrat, sa reconduction et ses modalités de résiliation sont librement fixées par les parties. À défaut de stipulation contraire, tout contrat à reconduction tacite peut être résilié par voie électronique à chaque échéance annuelle moyennant un préavis d'un mois. Les obligations légales imposant une résiliation infra-annuelle à tout moment sont abrogées.",
      old="Art. L113-15-2 (loi Hamon résiliation à tout moment), loi Chatel formaliste",
      surt="Retour à la liberté contractuelle sur la durée et les engagements pluriannuels."),
    A(6, L1, "Titre I — Formation, tarification et exécution du contrat", "Paiement de la prime et suspension de garantie", "SUPPLETIF",
      "À défaut de paiement d'une prime à son échéance et sauf stipulation contraire du contrat, la garantie est suspendue quinze jours après une mise en demeure adressée par voie électronique ou postale, et le contrat peut être résilié dix jours après l'expiration de ce délai. En assurance responsabilité civile automobile obligatoire (article 16), conformément aux articles 3 et 13 de la directive 2009/103/CE, la suspension de garantie pour non-paiement de prime est inopposable aux tiers lésés, l'assureur demeurant tenu d'indemniser la victime sauf recours ultérieur contre l'assuré.",
      ue=["32009L0103 (Directive 2009/103/CE, art. 3 et 13 : inopposabilité de la suspension aux tiers lésés)"],
      old="Art. L113-3 (délai rigide de 30 + 10 jours par lettre recommandée papier)",
      surt="Modernisation électronique et raccourcissement des délais en cas d'impayé."),
    A(7, L1, "Titre I — Formation, tarification et exécution du contrat", "Déclaration, déclenchement de la garantie et règlement des sinistres", "SUPPLETIF",
      "Les délais et modalités de déclaration et de règlement des sinistres sont librement fixés au contrat. En assurance de dommages, l'indemnité ne peut excéder le montant du préjudice réel prouvé (principe indemnitaire) et l'assureur qui a payé l'indemnité est subrogé dans les droits et actions de l'assuré contre les tiers responsables. En assurance de responsabilité, le contrat précise expressément si le déclenchement de la garantie repose sur le fait dommageable ou sur la réclamation ; lorsque la garantie est déclenchée par la réclamation, elle couvre les réclamations formulées pendant la période de validité du contrat ainsi que durant une période subséquente minimale de cinq ans à compter de sa résiliation ou expiration pour les faits dommageables antérieurs, sauf stipulation plus favorable.",
      old="Art. L113-2, L121-1, L121-12 et L124-5",
      surt="Codification concise du principe indemnitaire, de la subrogation et du déclenchement en RC."),
    A(8, L1, "Titre I — Formation, tarification et exécution du contrat", "Clauses d'exclusion et faute intentionnelle ou dolosive", "ORDRE_PUBLIC_MINIMAL",
      (
          "Toute clause d'exclusion de garantie est valable dès lors qu'elle est formulée en termes clairs, précis et lisibles dans le contrat remis au souscripteur. "
          "Elle est inopposable à l'assuré si elle est ambiguë ou si elle n'a pas été portée à sa connaissance avant la conclusion du contrat. "
          "Elle demeure soumise, dans les contrats conclus avec un consommateur, à l'article 33 du Code de la consommation minimal. "
          "L'assureur ne répond pas, nonobstant toute convention contraire, des pertes et dommages provenant d'une faute intentionnelle ou dolosive de l'assuré, sans préjudice de l'inopposabilité aux tiers lésés prévue en assurance responsabilité civile automobile obligatoire."
      ),
      old="Art. L112-4 et L113-1 (jurisprudence tatillonne annulant les exclusions pour absence de caractères « très apparents »)",
      surt="Fin du contentieux formaliste sur la police d'écriture des exclusions."),
    A(9, L1, "Titre I — Formation, tarification et exécution du contrat", "Assurance de responsabilité et action directe", "ORDRE_PUBLIC_MINIMAL",
      "Dans les assurances de responsabilité rendues obligatoires par le Livre II, le tiers lésé dispose d'un droit d'action directe à l'encontre de l'assureur garantissant la responsabilité civile de la personne responsable, conformément à l'article 18 de la directive 2009/103/CE.",
      ue=["32009L0103 (Directive 2009/103/CE, art. 18 : droit d'action directe)"],
      old="Art. L124-3",
      surt="Action directe garantie au plancher UE."),
    A(10, L1, "Titre II — Assurance-vie, épargne et grands risques", "Assurance-vie, capitalisation et épargne retraite libres", "ORDRE_PUBLIC_UE",
      (
          "1. "
          "Les contrats d'assurance sur la vie, de capitalisation et d'épargne retraite sont librement structurés (fonds en euros, unités de compte, actifs cotés ou non cotés), sans quota étatique d'allocation ni obligation de fléchage vers des fonds publics ou sectoriels.\n"
          "2. "
          "Conformément à l'article 186 de la directive 2009/138/CE, le preneur d'un contrat individuel d'assurance sur la vie dispose d'un délai de renonciation de trente jours calendaires à compter du moment où il est informé que le contrat est conclu. "
          "3. "
          "Le preneur d'un contrat comportant une valeur de rachat peut en demander à tout moment le rachat total ou partiel ; "
          "la somme lui est versée dans un délai de deux mois, au-delà duquel elle porte intérêt au taux légal. "
          "Les assurances temporaires en cas de décès, les rentes en cours de service et les contrats dont les prestations sont liées à la cessation d'activité professionnelle ne sont pas rachetables, sauf stipulation contraire pour ces derniers. "
          "Si le preneur cesse de payer les primes, les garanties sont réduites selon les modalités prévues au contrat.\n"
          "4. "
          "Le capital ou la rente payable au décès de l'assuré à un bénéficiaire déterminé ne fait pas partie de sa succession."
      ),
      ue=["32009L0138 (Directive 2009/138/CE, art. 186 : délai de renonciation)"],
      old="Art. L132-1 à L132-31, loi Industrie verte (quotas obligatoires de non-coté)",
      surt="Suppression des quotas étatiques d'investissement sur l'épargne des Français."),
    A(11, L1, "Titre II — Assurance-vie, épargne et grands risques", "Liberté de choix de l'assurance emprunteur", "ORDRE_PUBLIC_UE",
      "Lorsque le prêteur exige une assurance en garantie d'un crédit immobilier, il accepte, en application de l'article 12, paragraphe 4, de la directive 2014/17/UE, tout contrat d'un autre assureur présentant un niveau de garantie équivalent. Il ne peut, à ce titre, ni modifier le taux d'intérêt du prêt ni percevoir de frais.",
      ue=["32014L0017 (Directive 2014/17/UE, art. 12 § 4)"],
      old="Lois Lagarde, Hamon, Bourquin, Lemoine superposées",
      surt="Principe clair et direct d'équivalence de garanties conforme au droit UE."),
    A(12, L1, "Titre II — Assurance-vie, épargne et grands risques", "Grands risques professionnels et coassurance", "ORDRE_PUBLIC_UE",
      "Les contrats portant sur des grands risques au sens de l'article 13, point 27, de la directive 2009/138/CE (transports maritimes/aériens, crédit-caution professionnelle et entreprises dépassant deux des seuils : 6,2 millions d'euros de bilan, 12,8 millions de chiffre d'affaires, 250 salariés) relèvent de la liberté contractuelle intégrale et sont dispensés des obligations d'information et de conseil destinées aux particuliers.",
      ue=["32009L0138 (art. 13 § 27)", "32016L0097 (art. 22 § 1 : dispense grands risques)"],
      old="Art. L111-6",
      surt="Activation pleine de la dispense européenne grands risques."),
    A(13, L1, "Titre II — Assurance-vie, épargne et grands risques", "Prescription", "ORDRE_PUBLIC_MINIMAL",
      "Toutes actions dérivant d'un contrat d'assurance se prescrivent par deux ans à compter de l'événement qui y donne naissance, et par cinq ans pour les contrats d'assurance sur la vie à l'égard du bénéficiaire distinct du souscripteur. Outre les causes ordinaires d'interruption, la prescription est interrompue par toute demande d'indemnisation adressée par écrit, y compris par voie électronique, à l'assureur ou à son intermédiaire.",
      old="Art. L114-1 à L114-3 (nullité jurisprudentielle de la prescription si non recopiée mot pour mot dans la police)",
      surt="Fin du piège contentieux de l'inopposabilité de la prescription."),
    A(14, L1, "Titre II — Assurance-vie, épargne et grands risques", "Assurances collectives et de groupe", "SUPPLETIF",
      "Les entreprises, associations et mutuelles peuvent librement souscrire des contrats d'assurance de groupe au profit de leurs membres ou salariés selon les modalités convenues avec l'assureur.",
      old="Art. L141-1 à L141-7",
      surt="Simplification du régime des assurances collectives."),

    # ============================== LIVRE II ==============================
    A(15, L2, "Titre I — Réduction au strict socle obligatoire", "Principe de liberté de s'assurer et abrogation des obligations nationales", "ORDRE_PUBLIC_MINIMAL",
      "Nul n'est tenu de souscrire un contrat d'assurance, hormis l'assurance responsabilité civile automobile exigée par le droit de l'Union européenne (article 16), l'assurance responsabilité décennale des constructeurs professionnels (article 21) et les assurances internationales maritimes ou aériennes (article 23). Toutes les autres obligations légales nationales d'assurance (notamment dommages-ouvrage pour les particuliers, assurance habitation locataire, assurance scolaire et obligations corporatistes non exigées par l'Union) sont abrogées. Le présent article ne s'applique pas aux obligations d'assurance prévues par d'autres codes ou lois, notamment celles imposées aux professionnels de santé, ni à celles qui résultent du droit de l'Union européenne, y compris l'article 38.",
      cj=["Art. 4 DDHC (liberté contractuelle)"],
      old="Plus de 100 obligations légales d'assurance dispersées dans le code des assurances et 20 autres codes",
      surt="Suppression d'environ 100 obligations d'assurance franco-françaises."),
    A(16, L2, "Titre I — Réduction au strict socle obligatoire", "Assurance responsabilité civile automobile obligatoire (plancher UE)", "ORDRE_PUBLIC_UE",
      "1. Conformément aux articles 3 et 9 de la directive 2009/103/CE modifiée par la directive (UE) 2021/2118, tout véhicule automoteur mis en circulation en France fait l'objet d'une assurance couvrant la responsabilité civile pour les dommages corporels et matériels causés aux tiers.\n"
      "2. Les montants minimaux de couverture sont ceux fixés à l'article 9 de la directive précitée (6 450 000 euros par sinistre ou 1 300 000 euros par victime pour les dommages corporels, et 1 300 000 euros par sinistre pour les dommages matériels, révisés automatiquement selon les indices publiés par la Commission européenne).\n"
      "3. L'assurance couvre toute utilisation d'un véhicule conforme à sa fonction de moyen de transport au moment de l'accident, quels que soient le terrain et l'état de mouvement, au sens de l'article 1er, point 1 bis, de la directive 2009/103/CE. Elle couvre les dommages corporels des passagers, y compris le conducteur pour ses seuls ayants droit, ainsi que ceux des piétons, cyclistes et autres usagers non motorisés de la route, conformément à l'article 12 de ladite directive.",
      ue=["32009L0103 (Directive 2009/103/CE, art. 1er, 3, 9 et 12)", "32021L2118 (Directive (UE) 2021/2118)"],
      old="Art. L211-1 à L211-27",
      surt="Alignement strict sur le champ et les montants de la directive automobile."),
    A(17, L2, "Titre I — Réduction au strict socle obligatoire", "Relevé d'informations harmonisé et offre motivée sous 3 mois (Auto UE)", "ORDRE_PUBLIC_UE",
      "1. Conformément à l'article 16 de la directive 2009/103/CE modifié par la directive (UE) 2021/2118, l'assureur délivre à tout preneur, dans les quinze jours de sa demande, un relevé des sinistres des cinq dernières années au format harmonisé européen ; aucun assureur ne peut traiter ce relevé de manière discriminatoire selon l'État membre d'origine.\n"
      "2. L'assureur présente à la victime une offre d'indemnisation motivée dans un délai maximal de trois mois à compter de la demande lorsque la responsabilité n'est pas contestée et le dommage quantifié, conformément à l'article 22 de la directive précitée.\n"
      "3. Le paragraphe 2 s'applique à toute victime d'un accident de la circulation survenu en France. À défaut d'offre dans le délai, ou en cas d'offre manifestement insuffisante, le montant de l'indemnité allouée produit de plein droit intérêt au double du taux de l'intérêt légal. Ces intérêts courent de l'expiration du délai jusqu'au jour de l'offre ou du jugement devenu définitif.",
      ue=["32009L0103 (art. 16 et 22)", "32021L2118"],
      old="Art. L211-9 à L211-13 et A121-1",
      surt="Format unique européen sans surcouche nationale."),
    A(18, L2, "Titre I — Réduction au strict socle obligatoire", "Fonds de garantie automobile et insolvabilité (plancher UE 2021/2118)", "ORDRE_PUBLIC_UE",
      (
          "Un organisme indépendant garantit l'indemnisation des victimes d'accidents de la circulation causés par un véhicule non identifié ou non assuré (article 10 de la directive 2009/103/CE) ainsi que l'indemnisation des personnes lésées en cas d'insolvabilité de l'assureur automobile (articles 10 bis et 25 bis issus de la directive (UE) 2021/2118). "
          "Le fonds de garantie des assurances obligatoires de dommages (FGAO) intervient à titre subsidiaire pour les dommages corporels et, dans les conditions de l'article 10 de la directive 2009/103/CE, pour les dommages matériels résultant d'accidents de la circulation survenus en France. "
          "Toute victime ou ses ayants droit peuvent saisir directement le fonds par voie électronique ou postale, celui-ci étant subrogé dans les droits de la victime contre le responsable de l'accident. "
          "Le fonds indemnise en outre les victimes d'accidents du travail et de maladies professionnelles dans les cas prévus à l'article 37 du Code de la sécurité sociale minimal."
      ),
      ue=["32009L0103 (art. 10)", "32021L2118 (art. 10 bis et 25 bis)"],
      old="Art. L421-1 à L421-17 (FGAO)",
      surt="Recentré sur le strict mandat européen d'indemnisation."),
    A(19, L2, "Titre I — Réduction au strict socle obligatoire", "Accès de dernier recours pour l'assurance automobile obligatoire", "ORDRE_PUBLIC_MINIMAL",
      "Tout conducteur essuyant deux refus d'assurance pour la seule garantie obligatoire prévue à l'article 16 peut saisir un bureau de tarification indépendant qui fixe une prime reflétant objectivement le niveau actuariel du risque présenté.",
      old="Art. L212-1 à L212-3 (BCT étendu à plusieurs assurances nationales)",
      surt="Limité à la seule assurance RC automobile obligatoire, à tarif actuariel."),
    A(20, L2, "Titre I — Réduction au strict socle obligatoire", "Liberté de couverture des catastrophes naturelles (fin de la surprime CatNat forcée)", "SUPPLETIF",
      "La garantie des dommages causés par les catastrophes naturelles et événements climatiques est librement proposée, tarifée et réassurée par les assureurs selon l'exposition réelle des biens au risque. L'extension obligatoire uniforme, la surprime légale forfaitaire de 12 % ou 20 % et le monopole public de réassurance de la Caisse centrale de réassurance sont abrogés.",
      old="Art. L125-1 à L125-6 (surprime uniforme 20 % pénalisant les zones peu exposées et subventionnant les constructions en zone inondable)",
      surt="Fin de la taxe CatNat uniforme : vérité des prix et incitation réelle à la prévention."),
    A(21, L2, "Titre I — Réduction au strict socle obligatoire", "Assurance responsabilité décennale des constructeurs professionnels", "ORDRE_PUBLIC_MINIMAL",
      (
          "Tout constructeur professionnel soumis à la responsabilité décennale prévue à l'article 37 du Code de la construction et de l'urbanisme minimal justifie, à l'ouverture du chantier, d'une assurance couvrant cette responsabilité. "
          "L'assurance dommages-ouvrage est strictement facultative pour les particuliers."
      ),
      cj=["Art. 1792 Code civil"],
      old="Art. L241-1 à L243-9 (assurance dommages-ouvrage obligatoire et bureau de tarification lourd)",
      surt="Maintien de la sécurité décennale pro et suppression de la dommages-ouvrage obligatoire particuliers."),
    A(22, L2, "Titre I — Réduction au strict socle obligatoire", "Financement du fonds de garantie automobile", "ORDRE_PUBLIC_CONSTITUTION",
      (
          (
              "L'organisme mentionné à l'article 18 est financé par une contribution assise sur les primes d'assurance automobile obligatoire, à la charge des entreprises d'assurance. "
              "Elle est assise sur le montant des primes ou cotisations d'assurance de responsabilité civile automobile obligatoire émises, nettes d'annulations ; "
              "son taux, fixé chaque année par arrêté du ministre chargé de l'économie en fonction des besoins de l'organisme, ne peut excéder 1,5 %. "
              "Elle est déclarée et versée trimestriellement à l'organisme par chaque entreprise d'assurance ; "
              "les sommes non versées à l'échéance portent intérêt au taux légal et sont recouvrées par l'organisme comme une créance civile. "
              "La mission prévue à la dernière phrase de l'article 18 est financée par une contribution distincte assise, dans les mêmes conditions et limites de taux, sur les primes d'assurance contre les accidents du travail et les maladies professionnelles."
          )
      ),
      cj=["Art. 34 Constitution (consentement à l'impôt)"],
      old="Empilement de contributions FGTI, FGAO, Fonds Barnier (12 %), taxe attentats",
      surt="Financement dédié au seul fonds de garantie exigé par l'Union."),
    A(23, L2, "Titre I — Réduction au strict socle obligatoire", "Assurances aériennes et maritimes", "ORDRE_PUBLIC_UE",
      "Les obligations d'assurance des transporteurs aériens et exploitants d'aéronefs sont exclusivement régies par le règlement (CE) n° 785/2004, d'application directe, et celles des navires par la directive 2009/20/CE et les conventions maritimes internationales ratifiées par la France.",
      ue=["Règlement (CE) n° 785/2004", "Directive 2009/20/CE"],
      old="Livre I titre VII (assurances maritimes et aériennes, ~120 articles)",
      surt="Renvoi direct aux textes UE et internationaux sans recopie."),
    A(24, L2, "Titre I — Réduction au strict socle obligatoire", "Protection juridique et libre choix de l'avocat (Solvabilité II)", "ORDRE_PUBLIC_UE",
      "Conformément aux articles 200 et 201 de la directive 2009/138/CE, tout contrat d'assurance de protection juridique reconnaît expressément à l'assuré le libre choix de son avocat dès lors qu'il est fait appel à un avocat pour défendre ses intérêts dans une procédure judiciaire ou administrative ou en cas de conflit d'intérêts.",
      ue=["32009L0138 (art. 200 et 201)"],
      old="Art. L127-1 à L127-8",
      surt="Transposition concise et exacte des art. 200–201 Solvabilité II."),

    # ============================== LIVRE III ==============================
    A(25, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Agrément unique et passeport européen (Solvabilité II)", "ORDRE_PUBLIC_UE",
      "L'accès aux activités d'assurance et de réassurance est subordonné à un agrément administratif unique délivré par l'autorité de contrôle dans les conditions des articles 14 à 25 de la directive 2009/138/CE. Toute entreprise agréée dans un autre État membre de l'Espace économique européen exerce librement son activité en France en libre établissement ou en libre prestation de services sans agrément national supplémentaire.",
      ue=["32009L0138 (art. 14 à 25, 145 à 149)"],
      old="Art. L321-1 à L321-11, L361-1 à L364-1",
      surt="Ouverture totale au marché unique européen de l'assurance."),
    A(26, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Application directe du règlement délégué Solvabilité II (2015/35)", "ORDRE_PUBLIC_UE",
      "Les règles techniques relatives à l'évaluation des actifs et passifs, aux provisions techniques, aux fonds propres, à la formule standard du capital de solvabilité requis et au reporting prudentiel sont exclusivement régies par le règlement délégué (UE) 2015/35, d'application directe, sans aucune exigence prudentielle nationale supplémentaire.",
      ue=["Règlement délégué (UE) 2015/35 (d'application directe)", "32009L0138"],
      old="Plus de 600 articles réglementaires R et A du Livre III recopiant ou sur-interprétant Solvabilité II",
      surt="Remplacement de ~600 articles réglementaires par l'application directe du règlement délégué UE."),
    A(27, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Provisions techniques, SCR et MCR (plancher Solvabilité II)", "ORDRE_PUBLIC_UE",
      "Toute entreprise d'assurance ou de réassurance constitue des provisions techniques suffisantes (article 76 de la directive 2009/138/CE) et détient en permanence des fonds propres éligibles couvrant le capital de solvabilité requis (SCR, article 100 de ladite directive) ainsi que le minimum de capital requis (MCR, article 128 de ladite directive).",
      ue=["32009L0138 (art. 76, 100 et 128)"],
      old="Art. L351-1 à L352-9",
      surt="Strict plancher prudentiel européen, zéro coussin national supplémentaire."),
    A(28, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Gouvernance, ORSA et liberté d'investissement (principe de la personne prudente)", "ORDRE_PUBLIC_UE",
      "1. Les entreprises d'assurance mettent en place un système de gouvernance proportionné et réalisent une évaluation interne des risques et de la solvabilité (ORSA), conformément aux articles 41 et 45 de la directive 2009/138/CE.\n"
      "2. Conformément à l'article 132 de la directive précitée, elles investissent librement l'ensemble de leurs actifs selon le seul principe de la personne prudente, sans liste réglementaire limitative d'actifs admissibles ni obligation nationale de placement.",
      ue=["32009L0138 (art. 41, 45 et 132 : principe de la personne prudente)"],
      old="Art. L354-1 à L354-3 et plafonds nationaux historiques d'actifs",
      surt="Liberté complète d'allocation d'actifs conforme à l'art. 132 Solvabilité II."),
    A(29, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Proportionnalité pour les petits assureurs et captives", "ORDRE_PUBLIC_UE",
      "Conformément à l'article 29, paragraphe 3, de la directive 2009/138/CE, les exigences de gouvernance, d'audit interne et de reporting s'appliquent de manière proportionnée à la nature, à l'ampleur et à la complexité des risques. Les petites entreprises d'assurance et les captives de réassurance bénéficient de l'ensemble des allègements et exemptions prévus par la directive.",
      ue=["32009L0138 (art. 4 et art. 29 § 3)"],
      old="Sur-application uniforme aux petites mutuelles et captives",
      surt="Activation pleine de la proportionnalité UE pour les acteurs de taille modeste."),
    A(30, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Libre recours à la réassurance internationale", "ORDRE_PUBLIC_UE",
      "Les entreprises d'assurance sont libres de céder tout ou partie de leurs risques à tout réassureur agréé dans l'Union européenne ou établi dans un pays tiers reconnu équivalent conformément à l'article 172 de la directive 2009/138/CE, sans exigence nationale de nantissement ou de localisation d'actifs en France.",
      ue=["32009L0138 (art. 172 et 173)"],
      old="Restrictions historiques sur les cessions en réassurance",
      surt="Accès libre au marché mondial de la réassurance."),
    A(31, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Autorité de contrôle prudentiel indépendante (ACPR)", "ORDRE_PUBLIC_UE",
      "L'Autorité de contrôle prudentiel et de résolution (ACPR) exerce de manière indépendante la surveillance prudentielle des entreprises d'assurance et coopère avec l'Autorité européenne des assurances et des pensions professionnelles (AEAPP), conformément aux articles 27 à 36 de la directive 2009/138/CE.",
      ue=["32009L0138 (art. 27 à 36)"],
      old="Art. L310-12 et s.",
      surt="Recentrage sur la mission prudentielle UE."),
    A(32, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Résilience opérationnelle numérique (DORA)", "ORDRE_PUBLIC_UE",
      "La gestion des risques liés aux technologies de l'information et de la communication des entreprises d'assurance est exclusivement régie par le règlement (UE) 2022/2554 (DORA), d'application directe.",
      ue=["Règlement (UE) 2022/2554 (DORA, d'application directe)"],
      old="Surcouches nationales cybersécurité ACPR",
      surt="Zéro surcouche au-delà du règlement DORA."),
    A(33, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Redressement et résolution des assureurs (strict plancher IRRD 2025/1)", "ORDRE_PUBLIC_UE",
      "Conformément à la directive (UE) 2025/1 (IRRD), les entreprises établissent des plans préventifs de redressement, sur demande de l'autorité de contrôle, et l'autorité de résolution établit des plans de résolution, uniquement pour les entreprises présentant une importance systémique ou atteignant les seuils minimaux de couverture de marché fixés par la directive (60 % pour le redressement, 40 % pour la résolution), en exemptant les petites entreprises et en privilégiant la cession d'activités sans renflouement automatique par le contribuable.",
      ue=["32025L0001 (Directive (UE) 2025/1 IRRD, art. 5, 9 et 26)"],
      old="Art. L311-1 à L311-59 (régime national anticipé)",
      surt="Activation des seuils exacts de couverture (60 % / 40 %) exemptant les petits assureurs."),
    A(34, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Liquidation et privilège absolu des assurés", "ORDRE_PUBLIC_UE",
      "En cas de liquidation d'une entreprise d'assurance, les créances d'assurance bénéficient d'un privilège absolu sur les actifs représentatifs des provisions techniques, conformément aux articles 267 à 296 de la directive 2009/138/CE.",
      ue=["32009L0138 (Titre IV, art. 267 à 296)"],
      old="Art. L326-2 à L327-6",
      surt="Protection maximale des assurés sans bureaucratie superflue."),
    A(35, L3, "Titre I — Agrément, Solvabilité II et IRRD", "Comptes annuels et rapport sur la solvabilité (SFCR)", "ORDRE_PUBLIC_UE",
      "Les entreprises d'assurance établissent leurs comptes annuels conformément à la directive 91/674/CEE et publient annuellement un rapport sur leur solvabilité et leur situation financière conformément à l'article 51 de la directive 2009/138/CE.",
      ue=["32009L0138 (art. 51)", "Directive 91/674/CEE"],
      old="Art. L341-1 à L345-2 et états nationaux redondants",
      surt="Suppression des états comptables nationaux redondants avec Solvabilité II."),

    # ============================== LIVRE IV ==============================
    A(36, L4, "Titre I — Distribution d'assurances (IDD 2016/97/UE)", "Immatriculation unique des intermédiaires et fin des associations obligatoires", "ORDRE_PUBLIC_UE",
      "1. Conformément aux articles 3 et 4 de la directive (UE) 2016/97 (IDD), les intermédiaires d'assurance et de réassurance sont immatriculés sur un registre électronique unique (ORIAS) donnant accès au passeport européen en libre établissement et libre prestation de services.\n"
      "2. L'obligation franco-française d'adhérer et de cotiser à une association professionnelle agréée pour exercer l'activité de courtage en assurance est abrogée.",
      ue=["32016L0097 (Directive (UE) 2016/97 IDD, art. 3 et 4)"],
      old="Loi du 8 avril 2021 (art. L513-3 : adhésion payante obligatoire des courtiers à une association agréée ACPR)",
      surt="Suppression de la cotisation corporatiste obligatoire aux associations de courtiers (100 % franco-français)."),
    A(37, L4, "Titre I — Distribution d'assurances (IDD 2016/97/UE)", "Exemption des intermédiaires à titre accessoire (seuil UE 600 €)", "ORDRE_PUBLIC_UE",
      "Conformément à l'article 1er, paragraphe 3, de la directive (UE) 2016/97, le présent Livre ne s'applique pas aux intermédiaires d'assurance à titre accessoire proposant une assurance complémentaire à un bien ou un service dont la prime annuelle proratisée n'excède pas six cents euros (ou deux cents euros pour une durée inférieure ou égale à trois mois).",
      ue=["32016L0097 (art. 1 § 3 : exemption 600 € / 200 €)"],
      old="Art. L513-1",
      surt="Activation intégrale du seuil européen d'exemption de 600 €/an."),
    A(38, L4, "Titre I — Distribution d'assurances (IDD 2016/97/UE)", "Compétence, formation 15h et assurance RC professionnelle (plancher IDD)", "ORDRE_PUBLIC_UE",
      "Les distributeurs d'assurances satisfont aux conditions d'honorabilité, de connaissances appropriées, de formation professionnelle continue d'au moins quinze heures par an et d'assurance de responsabilité civile professionnelle aux montants minimaux fixés par l'article 10 de la directive (UE) 2016/97 (révisés par l'AEAPP), sans exigence supplémentaire. Les intermédiaires qui encaissent des primes ou des sommes destinées aux clients justifient d'une garantie financière spéciale ou d'un cantonnement de ces fonds, conformément à l'article 10, paragraphe 6, de la directive (UE) 2016/97.",
      ue=["32016L0097 (art. 10 : 15 heures/an, RC professionnelle et garantie financière)"],
      old="Art. L512-5 à L512-7 et arrêtés détaillés",
      surt="Plancher exact de 15h/an IDD sans formalisme national."),
    A(39, L4, "Titre I — Distribution d'assurances (IDD 2016/97/UE)", "Transparence et liberté des commissions", "ORDRE_PUBLIC_UE",
      "Les distributeurs agissent de manière honnête, impartiale et professionnelle et informent le client, avant la conclusion du contrat, de la nature de leur rémunération (honoraire, commission ou combinaison) conformément aux articles 17 à 19 de la directive (UE) 2016/97. La rémunération par commission demeure entièrement libre.",
      ue=["32016L0097 (art. 17, 18 et 19)"],
      old="Art. L521-1 à L521-3",
      surt="Faculté d'interdiction des commissions (art. 22 § 3 IDD) non exercée : liberté totale de rémunération."),
    A(40, L4, "Titre I — Distribution d'assurances (IDD 2016/97/UE)", "Devoir de conseil proportionné", "ORDRE_PUBLIC_UE",
      "Avant la conclusion d'un contrat, le distributeur précise les exigences et les besoins du client sur la base des informations obtenues de celui-ci et lui fournit des informations objectives sur le produit d'une manière proportionnée à sa complexité, conformément à l'article 20 de la directive (UE) 2016/97. Les contrats portant sur des grands risques (article 12) en sont dispensés.",
      ue=["32016L0097 (art. 20 et 22 § 1)"],
      old="Art. L521-4 (formalisme lourd et contentieux extensif du devoir de conseil)",
      surt="Conseil strictement proportionné et plafonné aux exigences de l'art. 20 IDD."),
    A(41, L4, "Titre I — Distribution d'assurances (IDD 2016/97/UE)", "Ventes croisées libres", "ORDRE_PUBLIC_UE",
      "Lorsqu'un produit d'assurance est proposé conjointement avec un bien ou un service accessoire, le distributeur informe le client de la possibilité d'acheter les différents composants séparément et en précise les coûts respectifs, conformément à l'article 24 de la directive (UE) 2016/97, sans interdiction générale des offres groupées.",
      ue=["32016L0097 (art. 24)"],
      old="Art. L521-5",
      surt="Liberté des offres couplées moyennant simple transparence UE."),
    A(42, L4, "Titre I — Distribution d'assurances (IDD 2016/97/UE)", "Gouvernance produits et produits d'investissement (IBIP)", "ORDRE_PUBLIC_UE",
      "La gouvernance des produits d'assurance et la distribution des produits d'investissement fondés sur l'assurance sont exclusivement régies par les articles 25 à 30 de la directive (UE) 2016/97 et ses règlements délégués européens, sans surcouche réglementaire nationale.",
      ue=["32016L0097 (art. 25 à 30)"],
      old="Art. L522-1 à L522-7",
      surt="Alignement strict sur IDD et ses règlements délégués."),
    A(43, L4, "Titre I — Distribution d'assurances (IDD 2016/97/UE)", "Médiation des litiges d'assurance", "ORDRE_PUBLIC_UE",
      "Conformément à l'article 15 de la directive (UE) 2016/97, les consommateurs ont accès à une procédure extrajudiciaire indépendante de règlement des litiges d'assurance.",
      ue=["32016L0097 (art. 15)"],
      old="Art. L152-1 et s.",
      surt="Maintien du socle UE sans lourdeur procédurale."),

    # ============================== LIVRE V ==============================
    A(44, L5, "Titre I — Fermeture, sanctions et abrogation", "Interprétation stricte et conformité européenne", "ORDRE_PUBLIC_MINIMAL",
      "Les dispositions du présent code qui transposent un acte de l'Union européenne s'interprètent conformément à cet acte. Toute restriction nationale à la liberté contractuelle ou tarifaire en assurance est d'interprétation stricte.",
      cj=["Art. 4 DDHC", "CJUE Marleasing C-106/89"],
      old="—",
      surt="Clause de fermeture empêchant la recréation prétorienne ou réglementaire de surtranspositions."),
    A(45, L5, "Titre I — Fermeture, sanctions et abrogation", "Sécurité juridique et non-rétroactivité des contrats en cours", "ORDRE_PUBLIC_CONSTITUTION",
      (
          "Les contrats en cours à la date d'entrée en vigueur du présent code demeurent régis par leurs stipulations initiales et par les dispositions législatives et réglementaires antérieures, qui leur restent applicables jusqu'à leur première échéance annuelle suivant cette date. "
          "Au-delà de cette échéance, la loi nouvelle s'applique. "
          "Les sinistres survenus avant l'échéance restent régis par la loi antérieure jusqu'à leur règlement définitif. "
          "Lorsque le présent code réduit un délai de prescription en cours, le nouveau délai court à compter de son entrée en vigueur, sans que la durée totale puisse excéder celle prévue par la loi antérieure."
      ),
      cj=["Art. 4 et 16 DDHC (Cons. const. : respect des situations légalement acquises et de l'économie des contrats légalement conclus)"],
      old="—",
      surt="Blindage constitutionnel contre toute atteinte rétroactive aux contrats en cours."),
    A(46, L5, "Titre I — Fermeture, sanctions et abrogation", "Consentement à l'impôt et fin des taxes cachées sur les primes", "ORDRE_PUBLIC_CONSTITUTION",
      "Aucune imposition, surprime obligatoire ou contribution ne peut être perçue sur les primes d'assurance si elle n'a pas été établie par la loi, dans le respect de l'article 34 de la Constitution et des lois organiques relatives aux lois de finances et aux lois de financement de la sécurité sociale.",
      cj=["Art. 34 Constitution"],
      old="Contributions diverses sur primes d'assurance",
      surt="Fin des taxes parafiscales opaques sur les assurés."),
    A(47, L5, "Titre I — Fermeture, sanctions et abrogation", "Droit à l'erreur et mise en demeure préalable", "ORDRE_PUBLIC_MINIMAL",
      "Hors insuffisance de couverture du capital de solvabilité requis (article 27) ou fraude intentionnelle, toute sanction de l'autorité de contrôle est précédée d'une mise en demeure accordant un délai raisonnable de régularisation.",
      old="Procédures de sanction directes",
      surt="Droit à l'erreur généralisé."),
    A(48, L5, "Titre I — Fermeture, sanctions et abrogation", "Sanctions proportionnées et dépénalisation", "ORDRE_PUBLIC_UE",
      "1. Les manquements aux obligations du présent code et des actes de l'Union qu'il mentionne sont sanctionnés par l'ACPR, après procédure contradictoire et sous réserve de l'article 47. Les sanctions possibles sont l'avertissement, le blâme, l'interdiction temporaire ou définitive d'exercer, le retrait d'agrément ou de l'immatriculation et une sanction pécuniaire.\n"
      "2. La sanction pécuniaire ne peut excéder : pour une personne morale, 5 000 000 euros ou 5 % du chiffre d'affaires annuel ; pour une personne physique, 700 000 euros ; ou, dans tous les cas, le double de l'avantage retiré du manquement, conformément à l'article 33 de la directive (UE) 2016/97.\n"
      "3. La sanction est proportionnée à la gravité du manquement. Elle est susceptible d'un recours de pleine juridiction devant le Conseil d'État.\n"
      "4. Les manquements purement formels ne sont pas pénalement sanctionnés.",
      ue=["32016L0097 (art. 33)", "32009L0138 (art. 34)"],
      cj=["Art. 8 DDHC (proportionnalité des peines)"],
      old="Délits pénaux formels dispersés dans le code des assurances",
      surt="Dépénalisation des manquements administratifs."),
    A(49, L5, "Titre I — Fermeture, sanctions et abrogation", "Clause de sauvegarde européenne", "ORDRE_PUBLIC_UE",
      "Aucune disposition transposant un acte de l'Union européenne non reprise au présent code ne cesse de produire effet avant sa reprise ou sa codification dédiée.",
      old="—",
      surt="Garantie anti-infraction UE."),
    A(50, L5, "Titre I — Fermeture, sanctions et abrogation", "Abrogation de l'ancien code des assurances et entrée en vigueur", "ORDRE_PUBLIC_MINIMAL",
      "1. À l'entrée en vigueur du présent code, l'ancien code des assurances est abrogé, sous réserve des articles 45, 49 et 51.\n"
      "2. Le présent code entre en vigueur douze mois après sa promulgation.",
      old="Intégralité du Code des assurances actuel (2 389 articles, 423 464 mots, 815 contraintes privées, 72 défauts linter)",
      surt="Abrogation intégrale de 2 389 articles au profit d'un code unifié de 52 articles."),
    A(51, L5, "Titre I — Fermeture, sanctions et abrogation", "Continuité inter-codes et organismes", "ORDRE_PUBLIC_MINIMAL",
      (
          "1. "
          "Les références faites par d'autres codes ou lois à des dispositions de l'ancien code des assurances s'entendent des dispositions correspondantes du présent code. "
          "À défaut de disposition correspondante, la disposition visée demeure en vigueur pour les besoins de ce renvoi jusqu'à sa codification dédiée. "
          "Les renvois faits par d'autres textes aux dispositions abrogées s'entendent comme faits aux dispositions du présent code qui ont le même objet. "
          "Le ministre chargé de l'économie publie, à la date d'entrée en vigueur du présent code, une table de concordance indicative en données ouvertes.\n"
          "2. "
          "Le bureau central de tarification exerce la mission prévue à l'article 19. "
          "Le registre unique des intermédiaires (ORIAS) tient le registre prévu à l'article 36. "
          "Ces deux organismes ainsi que le fonds de garantie des assurances obligatoires de dommages, chargé de la mission prévue à l'article 18, sont maintenus dans leur statut actuel. "
          "Il en va de même du fonds de garantie des assurances de personnes et du fonds de garantie des victimes des actes de terrorisme et d'autres infractions, qui demeurent régis, y compris pour leurs ressources, par les dispositions antérieures.\n"
          "3. "
          "Les sommes dues au titre des contrats d'assurance sur la vie non réclamées sont, à l'issue d'un délai de dix ans à compter de la connaissance du décès, déposées à la Caisse des dépôts et consignations. "
          "Elles y sont tenues à la disposition des bénéficiaires pendant vingt ans."
      ),
      cj=["Principe de continuité des services publics", "Loi Eckert 2014-617"],
      old="Renvois inter-codes, BCT, ORIAS, FGAO, contrats en déshérence",
      surt="Continuité opérationnelle sans rupture inter-codes."),
    A(52, L5, "Titre I — Fermeture, sanctions et abrogation", "Contrats conclus à distance", "ORDRE_PUBLIC_UE",
      "Le consommateur qui conclut un contrat d'assurance à distance dispose d'un délai de renonciation de quatorze jours calendaires révolus, sans motif ni pénalité. Ce délai est de trente jours pour l'assurance sur la vie (article 10). Les informations précontractuelles lui sont fournies sur support durable, conformément à la directive 2002/65/CE, puis aux dispositions de la directive (UE) 2023/2673 à compter de leur date d'application.",
      ue=["Directive 2002/65/CE", "Directive (UE) 2023/2673"],
      old="Art. L112-2-1",
      surt="Transposition stricte de la vente à distance de services financiers."),
]
