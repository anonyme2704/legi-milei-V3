"""
Code de la consommation minimal (V3.2) — 78 articles.
Rédigé APRÈS la matrice exigences_ue.py (124 exigences, 22 facultés), selon la méthode issue du
Code du travail minimal : tout le droit de l'Union, rien que le droit de l'Union (plus les garanties
constitutionnelles et quelques choix nationaux signalés), chaque faculté d'allègement exploitée.
"""
from __future__ import annotations

L1 = "Livre I — Dispositions générales"
L2 = "Livre II — Information et pratiques commerciales"
L3 = "Livre III — Contrats"
L4 = "Livre IV — Crédit"
L5 = "Livre V — Sécurité et conformité des produits"
L6 = "Livre VI — Contrôle, sanctions et règlement des litiges"


def A(num, livre, section, titre, nature, texte, ue=(), cj=(), old="", surt=""):
    return {"num": num, "livre": livre, "titre_section": section, "titre": titre, "nature": nature,
            "texte": texte, "sources_ue": list(ue), "sources_const_juris": list(cj), "replaces_old": old,
            "surtranspositions_supprimees": surt}


T11 = "Titre unique — Principes"
T21, T22, T23 = "Titre I — Information du consommateur et prix", "Titre II — Pratiques commerciales", "Titre III — Publicité, sollicitations et accès"
T31, T32, T33, T34, T35, T36 = ("Titre I — Contrats à distance et hors établissement", "Titre II — Règles communes aux contrats",
                                "Titre III — Conformité des biens", "Titre IV — Contenus et services numériques",
                                "Titre V — Réparation des biens", "Titre VI — Contrats particuliers")
T41, T42, T43 = "Titre I — Crédit à la consommation", "Titre II — Crédit immobilier", "Titre III — Difficultés de remboursement"
T51 = "Titre unique — Sécurité et conformité"
T61, T62, T63 = "Titre I — Contrôle et sanctions", "Titre II — Règlement des litiges", "Titre III — Interprétation, articulation avec le droit commun et dispositions finales"

ARTICLES: list[dict] = [
    # ============================== LIVRE I ==============================
    A(1, L1, T11, "Objet et liberté contractuelle", "ORDRE_PUBLIC_MINIMAL",
      "Le présent code fixe les seules règles impératives qui protègent le consommateur dans ses relations avec les professionnels. "
      "Tout ce qu'il ne rend pas impératif relève de la liberté contractuelle et du droit commun des contrats.",
      cj=["Art. 4 DDHC (liberté contractuelle et liberté d'entreprendre)"],
      old="Article liminaire et principe d'accumulation de régimes spéciaux",
      surt="Fin du code « catalogue » : le droit commun du code civil s'applique à tout ce que le présent code ne régit pas."),
    A(2, L1, T11, "Définitions", "ORDRE_PUBLIC_UE",
      "Pour l'application du présent code :\n"
      "1° est consommateur toute personne physique qui agit à des fins qui n'entrent pas dans le cadre de son activité commerciale, industrielle, artisanale, libérale ou agricole, c'est-à-dire hors de son activité professionnelle ;\n"
      "2° est professionnel toute personne physique ou morale qui agit, y compris par l'intermédiaire d'une autre personne, dans le cadre de son activité professionnelle ;\n"
      "3° le contrat à distance, le contrat hors établissement, le support durable, la place de marché en ligne, le bien, le contenu numérique et le service numérique s'entendent au sens de l'article 2 de la directive 2011/83/UE et de l'article 2 de la directive (UE) 2019/771.",
      ue=["32011L0083 (Directive 2011/83/UE, art. 2)", "32019L0771 (Directive (UE) 2019/771, art. 2)", "32019L0770 (Directive (UE) 2019/770, art. 2)", "32005L0029 (Directive 2005/29/CE, art. 2)", "32024L1799 (Directive (UE) 2024/1799, art. 2)"],
      old="Article liminaire ; définition du « non-professionnel »",
      surt="Suppression de la catégorie franco-française du « non-professionnel » (personnes morales assimilées aux consommateurs) : seules les personnes physiques visées par le droit de l'UE sont protégées."),
    A(3, L1, T11, "Caractère impératif des droits d'origine européenne", "ORDRE_PUBLIC_UE",
      "Le consommateur ne peut renoncer aux droits que lui confèrent les dispositions du présent code qui transposent le droit de l'Union européenne. "
      "Toute clause qui écarte ou restreint directement ou indirectement ces droits ne le lie pas. Les autres dispositions sont supplétives.",
      ue=["32011L0083 (art. 25)", "32019L0771 (art. 21)", "32019L0770 (art. 22)", "32014L0017 (art. 41)", "32024L1799 (art. 14)"],
      old="L. 221-29, L. 217-32, L. 314-26 et dispositions éparses « d'ordre public »",
      surt="Un seul article d'ordre public au lieu d'une vingtaine de sections « Dispositions d'ordre public »."),
    A(4, L1, T11, "Choix de la loi d'un pays tiers", "ORDRE_PUBLIC_UE",
      "Lorsque le contrat présente un lien étroit avec le territoire d'un État membre de l'Union européenne, le choix de la loi d'un pays tiers ne peut priver le consommateur de la protection que lui assurent les dispositions du présent code transposant le droit de l'Union.",
      ue=["31993L0013 (Directive 93/13/CEE, art. 6 § 2)", "32008L0122 (Directive 2008/122/CE, art. 12 § 2)", "32023L2225 (Directive (UE) 2023/2225, art. 42)"],
      old="L. 232-1 à L. 232-3"),
    A(5, L1, T11, "Clarté de l'information", "ORDRE_PUBLIC_UE",
      "Les informations dues au consommateur sont fournies de manière claire et compréhensible, sur un support adapté à la technique de communication employée. "
      "Le présent code n'ajoute aucune exigence linguistique à celles qui résultent d'autres lois.",
      ue=["32011L0083 (art. 5, 6 et 6 § 7)"],
      surt="Pas d'exigence linguistique propre au code de la consommation (faculté de l'art. 6 § 7 de la directive 2011/83 non utilisée)."),
    A(6, L1, T11, "Computation des délais", "ORDRE_PUBLIC_MINIMAL",
      "Sauf disposition contraire, les délais prévus par le présent code sont calculés conformément au règlement (CEE, Euratom) n° 1182/71 du Conseil.",
      ue=["Règlement (CEE, Euratom) n° 1182/71"]),
    # ============================== LIVRE II ==============================
    A(7, L2, T21, "Information précontractuelle", "ORDRE_PUBLIC_UE",
      "1. Avant que le consommateur ne soit lié par un contrat autre qu'un contrat à distance ou hors établissement, le professionnel lui fournit, lorsqu'elles ne ressortent pas du contexte, les informations énumérées à l'article 5, paragraphe 1, de la directive 2011/83/UE dans sa rédaction issue de la directive (UE) 2024/825, qui s'applique comme disposition du présent code, notamment : les principales caractéristiques du bien ou du service ; l'identité et les coordonnées du professionnel ; le prix total toutes taxes comprises et, le cas échéant, les frais de livraison ; la date de livraison ou d'exécution et les modalités de traitement des réclamations ; l'existence et les principaux éléments de la garantie légale de conformité, dont sa durée minimale de deux ans, au moyen de la notice harmonisée prévue par cette directive ; l'existence et les conditions du service après-vente et des garanties commerciales ; la durée du contrat et les conditions de résiliation ; la fonctionnalité, la compatibilité et l'interopérabilité des éléments numériques.\n"
      "2. Le cas échéant, il informe aussi sur la garantie commerciale de durabilité du producteur, sur la période minimale pendant laquelle des mises à jour logicielles sont fournies et sur l'indice de réparabilité applicable ou, à défaut, sur la disponibilité des pièces détachées et des instructions de réparation.\n"
      "3. Le paragraphe 1 ne s'applique pas aux transactions intéressant la vie quotidienne qui sont exécutées dès leur conclusion.\n"
      "4. Le prestataire de services met en outre à la disposition du destinataire les informations prévues à l'article 22 de la directive 2006/123/CE.",
      ue=["32011L0083 (art. 5)", "32024L0825 (art. 2 : art. 5 et 22 bis de la directive 2011/83/UE)", "32006L0123 (Directive 2006/123/CE, art. 22)"],
      old="L. 111-1 à L. 111-8, R. 111-1 à R. 111-4",
      surt="Information calée sur la liste de la directive ; dispense pour les achats courants (art. 5 § 3) ; aucune obligation nationale additionnelle."),
    A(8, L2, T21, "Indication des prix", "ORDRE_PUBLIC_UE",
      "1. Le professionnel qui offre des produits au consommateur indique le prix de vente, toutes taxes comprises, et, pour les produits vendus au poids, au volume ou à l'unité de mesure, le prix à l'unité de mesure, y compris dans toute publicité qui mentionne le prix de vente. Ces prix sont non équivoques, facilement identifiables et aisément lisibles.\n"
      "2. L'indication du prix à l'unité de mesure n'est pas exigée lorsqu'elle est identique au prix de vente, ni pour les produits pour lesquels elle ne serait pas utile en raison de leur nature ou de leur destination ou serait de nature à créer la confusion.",
      ue=["31998L0006 (Directive 98/6/CE, art. 2, 3, 4 et 5)"],
      old="L. 112-1 à L. 112-4 et arrêtés d'application",
      surt="Fin des arrêtés sectoriels d'affichage des prix ; exemption des produits pour lesquels le prix unitaire est inutile (art. 5). La dispense des petits commerces (art. 6) n'est pas utilisée : elle n'était que transitoire."),
    A(9, L2, T21, "Annonces de réduction de prix", "ORDRE_PUBLIC_UE",
      "1. Toute annonce d'une réduction de prix indique le prix antérieur, qui est le prix le plus bas pratiqué par le professionnel au cours des trente jours précédant la réduction.\n"
      "2. Pour les biens qui se détériorent ou expirent rapidement, le prix antérieur peut être tout prix antérieur ; pour un produit commercialisé depuis moins de trente jours, la période de référence est la durée de commercialisation ; en cas de réduction progressive et ininterrompue, le prix antérieur est le prix sans réduction précédant la première application de la réduction.",
      ue=["31998L0006 (art. 6 bis, issu de la directive (UE) 2019/2161)"],
      old="L. 112-1-1 ; réglementation des soldes et des « prix barrés »",
      surt="Toutes les facultés d'assouplissement de l'art. 6 bis § 3 à 5 utilisées ; pas d'encadrement national supplémentaire des annonces promotionnelles."),
    A(10, L2, T22, "Interdiction des pratiques commerciales déloyales", "ORDRE_PUBLIC_UE",
      "1. Les pratiques commerciales déloyales sont interdites.\n"
      "2. Une pratique commerciale est déloyale lorsqu'elle est contraire aux exigences de la diligence professionnelle et qu'elle altère ou est susceptible d'altérer de manière substantielle le comportement économique du consommateur moyen qu'elle touche ou auquel elle s'adresse.\n"
      "3. Lorsqu'une pratique ne vise qu'un groupe de consommateurs particulièrement vulnérables en raison d'une infirmité, de leur âge ou de leur crédulité, d'une manière que le professionnel pouvait raisonnablement prévoir, elle est appréciée du point de vue du membre moyen de ce groupe.\n"
      "4. Sont notamment déloyales les pratiques trompeuses et agressives définies aux articles 11 à 14.",
      ue=["32005L0029 (Directive 2005/29/CE, art. 3 et 5)"],
      old="L. 121-1",
      surt="Reprise littérale de la clause générale européenne."),
    A(11, L2, T22, "Pratiques trompeuses par action", "ORDRE_PUBLIC_UE",
      "1. Est trompeuse la pratique commerciale qui contient des informations fausses ou qui, d'une manière quelconque, y compris par sa présentation générale, induit ou est susceptible d'induire en erreur le consommateur moyen sur l'un des éléments énumérés à l'article 6, paragraphe 1, de la directive 2005/29/CE, et l'amène ou est susceptible de l'amener à prendre une décision commerciale qu'il n'aurait pas prise autrement.\n"
      "2. Est également trompeuse, lorsque, compte tenu de toutes ses caractéristiques et des circonstances, elle amène ou est susceptible d'amener le consommateur moyen à prendre une décision commerciale qu'il n'aurait pas prise autrement :\n"
      "a) toute activité de commercialisation créant une confusion avec un autre produit, une marque, un nom commercial ou un autre signe distinctif d'un concurrent ;\n"
      "b) le non-respect par le professionnel d'un engagement ferme et vérifiable figurant dans un code de conduite par lequel il indique être lié ;\n"
      "c) la commercialisation d'un bien présenté comme identique à un bien commercialisé dans d'autres États membres alors que sa composition ou ses caractéristiques sont sensiblement différentes, sauf justification par des facteurs légitimes et objectifs ;\n"
      "d) une allégation relative à des performances environnementales futures sans engagements clairs, objectifs, accessibles au public et vérifiables, inscrits dans un plan de mise en œuvre détaillé et réaliste comportant des objectifs mesurables et assortis d'échéances, régulièrement vérifié par un tiers expert indépendant dont les conclusions sont mises à la disposition des consommateurs ;\n"
      "e) la publicité d'avantages pour les consommateurs qui ne sont pas pertinents et ne résultent d'aucune caractéristique du produit ou de l'entreprise.",
      ue=["32005L0029 (art. 6)", "32019L2161 (art. 1 : art. 6 § 2 c))", "32024L0825 (art. 1 : art. 6 § 2 d) et e))"],
      old="L. 121-2, L. 121-4, L. 121-5",
      surt="Chaque cas de l'article 6 § 2 reste soumis au critère de la décision commerciale : aucune interdiction « per se » en dehors de l'annexe I."),
    A(12, L2, T22, "Omissions trompeuses", "ORDRE_PUBLIC_UE",
      "1. Est trompeuse la pratique commerciale qui, dans son contexte factuel, compte tenu de toutes ses caractéristiques et des circonstances ainsi que des limites propres au moyen de communication utilisé, omet une information substantielle dont le consommateur moyen a besoin pour prendre une décision commerciale en connaissance de cause, la dissimule ou la fournit de façon peu claire, inintelligible, ambiguë ou à contretemps, ou n'indique pas sa véritable intention commerciale lorsque celle-ci ne ressort pas du contexte, et qui, par conséquent, l'amène ou est susceptible de l'amener à prendre une décision commerciale qu'il n'aurait pas prise autrement.\n"
      "2. Sont substantielles, en cas d'invitation à l'achat, les informations énumérées à l'article 7, paragraphe 4, de la directive 2005/29/CE, ainsi que les informations relatives aux communications commerciales exigées par le droit de l'Union, dont la liste non exhaustive figure à l'annexe II de cette directive.\n"
      "3. Lorsque le professionnel permet de rechercher des produits proposés par différents professionnels ou par des consommateurs, sont substantielles les informations sur les principaux paramètres déterminant le classement des résultats et leur importance relative.\n"
      "4. Lorsque le professionnel donne accès à des avis de consommateurs, est substantielle l'information indiquant s'il vérifie, et comment, que ces avis émanent de consommateurs ayant effectivement utilisé ou acheté le produit.",
      ue=["32005L0029 (art. 7 et annexe II)", "32019L2161 (art. 1 : art. 7 § 4 bis et § 6)"],
      old="L. 121-3, L. 111-7 et L. 111-7-2 (pour partie)"),
    A(13, L2, T22, "Pratiques agressives", "ORDRE_PUBLIC_UE",
      "Est agressive la pratique qui, du fait du harcèlement, de la contrainte, y compris le recours à la force physique, ou d'une influence injustifiée, altère ou est susceptible d'altérer de manière significative la liberté de choix ou de conduite du consommateur moyen et l'amène ou est susceptible de l'amener à prendre une décision commerciale qu'il n'aurait pas prise autrement, appréciée selon les critères de l'article 9 de la directive 2005/29/CE.",
      ue=["32005L0029 (art. 8 et 9)"],
      old="L. 121-6, L. 121-7 ; abus de faiblesse (L. 121-8 à L. 121-10)",
      surt="L'abus de faiblesse est absorbé par la notion européenne de pratique agressive et de consommateur vulnérable (art. 10 § 3)."),
    A(14, L2, T22, "Pratiques déloyales en toutes circonstances", "ORDRE_PUBLIC_UE",
      "1. Sont réputées déloyales en toutes circonstances les pratiques énumérées à l'annexe I de la directive 2005/29/CE, dans sa rédaction issue de la directive (UE) 2024/825, qui s'applique comme disposition du présent code.\n"
      "2. Constituent notamment des pratiques commerciales trompeuses en toutes circonstances : la fausse affirmation d'être signataire d'un code de conduite ou d'avoir reçu un agrément public ; l'affichage d'un certificat, label de qualité ou label de développement durable qui n'est pas fondé sur un système de certification ou établi par une autorité publique ; toute allégation environnementale générique sans performance environnementale excellente reconnue ; l'allégation, fondée sur la compensation des émissions, d'un impact neutre, réduit ou positif du produit sur l'environnement ; l'affirmation fausse qu'un produit ne sera disponible que pendant une période très limitée ; la publicité appât sans stocks raisonnables ; la création ou la promotion d'un système pyramidal ; la présentation comme gratuits de biens ou services impliquant des frais autres que les coûts inévitables ; la fausse présentation d'un professionnel comme consommateur ; le classement payant non signalé dans des résultats de recherche ; la présentation de faux avis de consommateurs ou l'achat de faux avis ; la revente de billets acquis par des moyens automatisés ; l'omission d'informer qu'une mise à jour logicielle nuit à la fonctionnalité du bien ou la présentation comme nécessaire d'une mise à jour qui ne vise qu'à améliorer des fonctionnalités.\n"
      "3. Constituent notamment des pratiques commerciales agressives en toutes circonstances : donner l'impression au consommateur qu'il ne pourra quitter les lieux avant d'avoir conclu un contrat ; effectuer des visites personnelles à son domicile en ignorant sa demande de quitter les lieux ; se livrer à des sollicitations répétées et non souhaitées par téléphone, télécopieur ou courrier électronique ; inciter directement les enfants, dans une publicité, à acheter ou à persuader leurs parents d'acheter ; exiger le paiement immédiat ou différé de produits non demandés (vente forcée) ; créer la fausse impression que le consommateur a déjà gagné ou gagnera un prix alors qu'aucun prix n'existe ou que son obtention suppose un versement.",
      ue=["32005L0029 (annexe I)", "32019L2161 (points 11 bis et 23 bis à 23 quater)", "32024L0825 (points 2 bis, 4 bis à 4 quater, 10 bis, 23 quinquies à 23 decies)"],
      old="L. 121-4 et L. 121-7 (listes noires)"),
    A(15, L2, T22, "Allégations environnementales", "ORDRE_PUBLIC_UE",
      "Les allégations environnementales, les labels de développement durable et les comparaisons environnementales ne sont soumis qu'aux articles 11 à 14, qui reprennent les règles de la directive 2005/29/CE issues de la directive (UE) 2024/825 : interdiction en toutes circonstances de tout label de développement durable non fondé sur un système de certification ou établi par une autorité publique, de toute allégation environnementale générique sans performance environnementale excellente reconnue et des allégations de neutralité fondées sur la compensation ; caractère trompeur, dans les conditions de l'article 11, paragraphe 2, d), d'une allégation sur des performances environnementales futures non vérifiée par un tiers expert indépendant. Aucune autre restriction nationale des allégations environnementales n'est imposée par le présent code.",
      ue=["32024L0825 (Directive (UE) 2024/825)"],
      old="L. 541-9-1 du code de l'environnement et dispositions nationales sur la « neutralité carbone » (pour la partie consumériste)",
      surt="Seules les règles harmonisées de la directive « transition verte » ; pas de régime national d'allégations environnementales en plus."),
    A(16, L2, T22, "Recours individuels des victimes", "ORDRE_PUBLIC_UE",
      "Le consommateur victime d'une pratique commerciale déloyale dispose de recours proportionnés et effectifs : indemnisation du dommage subi et, le cas échéant, réduction du prix ou résiliation du contrat.",
      ue=["32005L0029 (art. 11 bis, issu de la directive (UE) 2019/2161)"],
      old="L. 132-1 à L. 132-9 (sanctions civiles et pénales des pratiques)"),
    A(17, L2, T23, "Publicité trompeuse et publicité comparative à l'égard des professionnels", "ORDRE_PUBLIC_UE",
      "1. Est trompeuse à l'égard des professionnels, et interdite, la publicité qui, d'une manière quelconque, y compris par sa présentation, induit en erreur ou est susceptible d'induire en erreur les personnes auxquelles elle s'adresse ou qu'elle touche et qui, en raison de son caractère trompeur, est susceptible d'affecter leur comportement économique ou porte préjudice ou est susceptible de porter préjudice à un concurrent ; elle s'apprécie au regard des éléments énumérés à l'article 3 de la directive 2006/114/CE.\n"
      "2. La publicité comparative est licite lorsqu'elle n'est pas trompeuse, compare objectivement des caractéristiques essentielles, pertinentes, vérifiables et représentatives de biens ou services répondant aux mêmes besoins, et remplit les autres conditions de l'article 4 de la directive 2006/114/CE.\n"
      "3. Les concurrents et toute personne ayant un intérêt légitime peuvent agir en cessation, devant le juge et y compris en référé, contre une publicité trompeuse, une publicité comparative illicite ou une pratique commerciale déloyale.",
      ue=["32006L0114 (Directive 2006/114/CE, art. 2, 3, 4 et 5)", "32005L0029 (art. 11 § 1)"],
      old="L. 122-1 à L. 122-7"),
    A(18, L2, T23, "Prospection non sollicitée", "ORDRE_PUBLIC_UE",
      (
          (
              "1. "
              "La prospection directe par automate d'appel, télécopieur ou courrier électronique n'est permise qu'avec le consentement préalable du destinataire. "
              "Toutefois, le professionnel qui a obtenu d'un client ses coordonnées de courrier électronique dans le cadre d'une vente peut lui adresser, par courrier électronique, de la prospection pour ses propres produits ou services analogues, si le client peut s'y opposer gratuitement et simplement lors de la collecte et à chaque message.\n"
              "2. "
              "La prospection téléphonique par une personne est libre, sous réserve du droit d'opposition du consommateur, exercé gratuitement et à tout moment auprès du professionnel, qui ne peut plus l'appeler.\n"
              "3. "
              "Il est interdit d'émettre des messages électroniques de prospection directe en camouflant ou en dissimulant l'identité de l'émetteur, ou sans indiquer d'adresse valable à laquelle le destinataire peut demander la fin de ces communications.\n"
              "4. "
              "Le présent article s'applique sans préjudice de l'article 31 du Code des postes et des communications électroniques minimal.\n"
              "5. "
              "Lorsque des faits identiques de prospection non sollicitée sont susceptibles de donner lieu à des poursuites ou sanctions cumulées au titre du présent code et d'une autre autorité administrative ou pénale, le principe non bis in idem s'applique et, en cas de cumul légalement admis, le montant global des sanctions prononcées ne peut excéder le plafond légal le plus élevé de l'une des sanctions encourues."
          )
      ),
      ue=["32002L0058 (Directive 2002/58/CE, art. 13)"],
      old="L. 223-1 à L. 223-7 (Bloctel)",
      surt="Droit d'opposition (faculté de l'art. 13 § 3) plutôt que consentement préalable pour les appels par une personne ; suppression des plages horaires et quotas d'appels réglementaires."),
    A(19, L2, T23, "Fourniture non demandée", "ORDRE_PUBLIC_UE",
      "Le consommateur n'est tenu à aucune contrepartie en cas de fourniture non demandée d'un bien, d'eau, de gaz, d'électricité, de chauffage urbain, de contenu numérique ou d'un service. Son absence de réponse ne vaut pas consentement.",
      ue=["32011L0083 (art. 27)", "32005L0029 (annexe I, point 29)"],
      old="L. 121-12"),
    A(20, L2, T23, "Blocage géographique injustifié", "ORDRE_PUBLIC_UE",
      "L'autorité mentionnée à l'article 66 veille au respect du règlement (UE) 2018/302 et applique aux manquements les sanctions de l'article 68. Les centres européens des consommateurs assurent l'assistance aux consommateurs en cas de litige.",
      ue=["32018R0302 (Règlement (UE) 2018/302, art. 7 et 8)"],
      old="L. 121-23 et L. 132-24-1"),
    A(21, L2, T23, "Liberté des pratiques commerciales", "ORDRE_PUBLIC_UE",
      "Aucune autre pratique commerciale que celles de l'article 14 ne peut être interdite en toutes circonstances : les offres conjointes, ventes avec primes, loteries promotionnelles, ventes en liquidation, démarchage à domicile et excursions commerciales sont licites sauf si elles sont déloyales au sens des articles 10 à 13.",
      ue=["32005L0029 (art. 4 : harmonisation complète)"],
      cj=["CJUE 23 avr. 2009, VTB-VAB, C-261/07 et C-299/07", "CJUE 14 janv. 2010, Plus Warenhandelsgesellschaft, C-304/08", "CJUE 15 déc. 2011, Wamo, C-288/10"],
      old="L. 121-11, L. 121-19 et L. 121-20 (interdictions per se) ; L. 221-10",
      surt="Fin des interdictions nationales « per se » déjà jugées contraires à la directive par la CJUE ; facultés nationales de restriction du démarchage (art. 3 § 5) non utilisées."),
    # ============================== LIVRE III ==============================
    A(22, L3, T31, "Champ d'application", "ORDRE_PUBLIC_UE",
      "Le présent titre s'applique aux contrats à distance et hors établissement conclus entre un professionnel et un consommateur, à l'exception des contrats hors établissement dont le prix n'excède pas cinquante euros et des contrats exclus par l'article 3 de la directive 2011/83/UE.",
      ue=["32011L0083 (art. 3 § 3 et § 4)"],
      old="L. 221-1 à L. 221-4",
      surt="Seuil de 50 € (faculté de l'art. 3 § 4) utilisé."),
    A(23, L3, T31, "Information précontractuelle à distance et hors établissement", "ORDRE_PUBLIC_UE",
      "1. Avant que le consommateur ne soit lié par un contrat à distance ou hors établissement, le professionnel lui fournit les informations prévues à l'article 6 de la directive 2011/83/UE, dont l'existence, les conditions et les modalités d'exercice du droit de rétractation, au moyen s'il le souhaite du modèle de l'annexe I de cette directive, et les informations sur la durabilité, les mises à jour logicielles et la réparabilité mentionnées à l'article 7.\n"
      "2. Il indique, le cas échéant, que le prix a été personnalisé sur la base d'une décision automatisée.\n"
      "3. La place de marché en ligne indique si le tiers qui propose le bien ou le service est un professionnel, selon la déclaration de ce tiers, et, s'il n'est pas un professionnel, que les droits issus du présent code ne s'appliquent pas au contrat ; elle indique comment se répartissent les obligations entre ce tiers et elle-même.\n"
      "4. La charge de la preuve du respect des obligations d'information du présent article incombe au professionnel.",
      ue=["32011L0083 (art. 6 et annexe I)", "32019L2161 (art. 6 § 1 e bis) et art. 6 bis)", "32024L0825 (art. 6 modifié)"],
      old="L. 221-5 à L. 221-7, R. 221-1 et R. 221-2"),
    A(24, L3, T31, "Exigences formelles des contrats hors établissement", "ORDRE_PUBLIC_UE",
      "1. Pour les contrats hors établissement, le professionnel fournit les informations de l'article 23 sur papier ou, avec l'accord du consommateur, sur un autre support durable, de manière lisible et compréhensible ; il remet une copie du contrat signé ou la confirmation du contrat sur le même support.\n"
      "2. Lorsque le consommateur souhaite que l'exécution d'un service ou la fourniture d'eau, de gaz, d'électricité ou de chauffage urbain commence pendant le délai de rétractation, le professionnel exige qu'il en présente la demande expresse sur un support durable.\n"
      "3. Lorsque le consommateur a sollicité une réparation ou un entretien urgent à domicile, exécuté immédiatement, d'un montant n'excédant pas deux cents euros, le professionnel peut se limiter aux informations allégées prévues à l'article 7, paragraphe 4, de la directive 2011/83/UE.\n"
      "4. L'article 7 de la directive 2011/83/UE s'applique comme disposition du présent code.",
      ue=["32011L0083 (art. 7)", "32019L2161 (art. 4 : art. 7 § 3)"],
      old="L. 221-8 à L. 221-10",
      surt="Régime allégé des réparations urgentes (art. 7 § 4) utilisé."),
    A(25, L3, T31, "Exigences formelles des contrats à distance", "ORDRE_PUBLIC_UE",
      "1. Juste avant que le consommateur ne passe une commande en ligne qui l'oblige à payer, le professionnel lui présente de manière claire et apparente les informations prévues à l'article 8, paragraphe 2, de la directive 2011/83/UE, dont les principales caractéristiques, le prix total et la durée du contrat. La fonction de commande porte la mention « commande avec obligation de paiement » ou une formule analogue dénuée d'ambiguïté ; à défaut, le consommateur n'est pas lié.\n"
      "2. Les sites de commerce en ligne indiquent clairement et lisiblement, au plus tard au début du processus de commande, si des restrictions de livraison s'appliquent et quels moyens de paiement sont acceptés.\n"
      "3. Le professionnel qui contacte le consommateur par téléphone en vue de conclure un contrat à distance décline, au début de la conversation, son identité et, le cas échéant, celle de la personne pour le compte de laquelle il appelle, et précise la nature commerciale de l'appel. Le contrat conclu par téléphone n'est soumis à aucune confirmation écrite préalable du consommateur.\n"
      "4. Le professionnel adresse au consommateur sur un support durable, dans un délai raisonnable après la conclusion et au plus tard lors de la livraison ou avant le début de l'exécution du service, la confirmation du contrat, comprenant les informations de l'article 23 si elles n'ont pas déjà été fournies sur un support durable et, le cas échéant, la confirmation de l'accord exprès du consommateur pour la fourniture d'un contenu numérique pendant le délai de rétractation.\n"
      "5. Lorsque le consommateur souhaite que l'exécution d'un service ou la fourniture d'eau, de gaz, d'électricité ou de chauffage urbain commence pendant le délai de rétractation, le professionnel exige qu'il en présente la demande expresse. L'article 8 de la directive 2011/83/UE s'applique comme disposition du présent code.",
      ue=["32011L0083 (art. 8)", "32024L0825 (art. 2 : art. 8 § 2)"],
      old="L. 221-11 à L. 221-17",
      surt="Faculté de l'art. 8 § 6 (signature obligatoire des contrats conclus par téléphone) non utilisée."),
    A(26, L3, T31, "Droit de rétractation", "ORDRE_PUBLIC_UE",
      "1. Le consommateur dispose d'un délai de quatorze jours pour se rétracter d'un contrat à distance ou hors établissement, sans avoir à motiver sa décision et sans autres coûts que ceux prévus à l'article 28.\n"
      "2. Le délai court à compter de la conclusion du contrat de service ou de la prise de possession du bien, dans les conditions de l'article 9, paragraphe 2, de la directive 2011/83/UE. Si le professionnel n'a pas informé le consommateur de son droit, le délai expire douze mois après le terme du délai initial ; si l'information est fournie avant l'expiration de ces douze mois, le délai expire quatorze jours après sa réception.\n"
      "3. Les parties peuvent exécuter leurs obligations pendant le délai de rétractation, y compris le paiement.\n"
      "4. Les articles 9 à 16 de la directive 2011/83/UE s'appliquent comme dispositions du présent code ; les articles 26 à 29 en reprennent les principales règles.",
      ue=["32011L0083 (art. 9 et 10)"],
      old="L. 221-18 à L. 221-20 ; interdiction de paiement pendant sept jours (L. 221-10)",
      surt="Faculté de l'art. 9 § 3 (interdiction de tout paiement pendant un délai hors établissement) non utilisée."),
    A(27, L3, T31, "Exercice de la rétractation et fonction de rétractation", "ORDRE_PUBLIC_UE",
      "1. Le consommateur exerce son droit par toute déclaration dénuée d'ambiguïté ou au moyen du formulaire type.\n"
      "2. Pour les contrats conclus au moyen d'une interface en ligne, le professionnel met à disposition, pendant tout le délai, une fonction de rétractation bien visible portant la mention « renoncer au contrat ici » ou une formule analogue dénuée d'ambiguïté, suivie d'une fonction de confirmation, et accuse réception de la rétractation sur un support durable.",
      ue=["32011L0083 (art. 11)", "32023L2673 (art. 11 bis inséré dans la directive 2011/83/UE)"],
      old="L. 221-21 et L. 221-21-1"),
    A(28, L3, T31, "Effets de la rétractation", "ORDRE_PUBLIC_UE",
      "1. Le professionnel rembourse tous les paiements reçus, y compris les frais de livraison standard, au plus tard quatorze jours après avoir été informé de la rétractation, en utilisant le même moyen de paiement que le consommateur, sauf accord exprès de celui-ci et sans frais pour lui ; il peut différer le remboursement jusqu'à la récupération des biens ou la preuve de leur expédition.\n"
      "2. Le consommateur renvoie les biens au plus tard quatorze jours après sa rétractation ; il supporte les frais directs de renvoi si le professionnel l'en a informé et n'a pas accepté de les prendre en charge. Pour un contrat hors établissement, le professionnel récupère à ses frais les biens livrés au domicile du consommateur qui ne peuvent normalement être renvoyés par la poste. Le consommateur ne répond que de la dépréciation due à des manipulations excédant ce qui est nécessaire pour établir la nature, les caractéristiques et le bon fonctionnement du bien, et d'aucune dépréciation si le professionnel ne l'a pas informé de son droit de rétractation.\n"
      "3. Le consommateur qui a demandé expressément que l'exécution d'un service ou la fourniture d'eau, de gaz, d'électricité ou de chauffage urbain commence pendant le délai de rétractation paie un montant proportionnel à ce qui a été fourni jusqu'à la rétractation. Il ne doit rien si le professionnel ne l'a pas informé de l'existence et des modalités du droit de rétractation ni du montant à payer en cas de rétractation, comme l'exige l'article 6, paragraphe 1, points h) et j), de la directive 2011/83/UE, ou s'il n'a pas présenté cette demande expresse, ni pour un contenu numérique fourni sans son accord exprès et sa reconnaissance de la perte du droit de rétractation.\n"
      "4. La rétractation met fin aux contrats accessoires sans frais pour le consommateur.",
      ue=["32011L0083 (art. 12 à 15)"],
      old="L. 221-22 à L. 221-27"),
    A(29, L3, T31, "Exceptions au droit de rétractation", "ORDRE_PUBLIC_UE",
      "Le droit de rétractation ne s'applique pas dans les cas énumérés limitativement à l'article 16 de la directive 2011/83/UE, qui comprennent notamment les exceptions relatives aux biens confectionnés selon les spécifications du consommateur, aux biens susceptibles de se détériorer ou de se périmer rapidement, aux contenus numériques fournis avec l'accord du consommateur et aux services pleinement exécutés.",
      ue=["32011L0083 (art. 16)"],
      old="L. 221-28"),
    A(30, L3, T31, "Services financiers conclus à distance", "ORDRE_PUBLIC_UE",
      "1. Les articles 16 bis à 16 sexies de la directive 2011/83/UE, issus de la directive (UE) 2023/2673, s'appliquent comme dispositions du présent code aux contrats à distance portant sur des services financiers.\n"
      "2. Le consommateur dispose d'un délai de quatorze jours pour se rétracter, porté à trente jours pour les retraites individuelles ; il ne doit que le prix du service effectivement fourni avant la rétractation, y compris en matière d'assurance. Lorsque le contrat est conclu au moyen d'une interface en ligne, la fonction de rétractation prévue à l'article 27 est mise à disposition pendant tout le délai.\n"
      "3. Le professionnel fournit en temps utile les informations précontractuelles essentielles et des explications adéquates sur le contrat proposé ; lorsqu'il utilise des outils en ligne, le consommateur peut obtenir une intervention humaine. Il est interdit de concevoir ou d'exploiter l'interface en ligne de manière à tromper, manipuler ou altérer sensiblement la capacité du consommateur à prendre une décision libre et éclairée.",
      ue=["32023L2673 (Directive (UE) 2023/2673)"],
      old="L. 222-1 à L. 222-18",
      surt="Faculté de dispenser de tout paiement en cas de rétractation d'une assurance (art. 16 quater § 2) non utilisée."),
    A(31, L3, T32, "Livraison et transfert des risques", "ORDRE_PUBLIC_UE",
      "1. Sauf convention contraire, le professionnel livre le bien sans retard injustifié et au plus tard trente jours après la conclusion du contrat. À défaut de livraison dans un délai supplémentaire adapté, ou immédiatement lorsque le délai était essentiel, le consommateur peut résoudre le contrat.\n"
      "2. Le risque de perte ou d'endommagement des biens est transféré au consommateur lorsque celui-ci, ou un tiers désigné par lui autre que le transporteur, prend physiquement possession des biens. Toutefois, il est transféré lors de la livraison au transporteur lorsque celui-ci a été chargé du transport par le consommateur et que ce choix n'a pas été proposé par le professionnel.\n"
      "3. Les articles 17 à 22 de la directive 2011/83/UE s'appliquent comme dispositions du présent code.",
      ue=["32011L0083 (art. 17, 18 et 20)"],
      old="L. 216-1 à L. 216-7"),
    A(32, L3, T32, "Frais de paiement, lignes téléphoniques et paiements supplémentaires", "ORDRE_PUBLIC_UE",
      "1. Le professionnel ne peut facturer, pour l'utilisation d'un moyen de paiement, des frais supérieurs au coût qu'il supporte pour ce moyen.\n"
      "2. Le numéro de téléphone mis à disposition pour joindre le professionnel au sujet d'un contrat conclu ne coûte pas plus que le tarif de base.\n"
      "3. Tout paiement supplémentaire à la rémunération principale requiert le consentement exprès du consommateur ; il ne peut résulter d'options précochées.",
      ue=["32011L0083 (art. 19, 21 et 22)"],
      old="L. 112-12, L. 113-5 et L. 121-17"),
    A(33, L3, T32, "Clauses abusives", "ORDRE_PUBLIC_UE",
      "1. Est abusive la clause qui n'a pas fait l'objet d'une négociation individuelle et qui, en dépit de l'exigence de bonne foi, crée au détriment du consommateur un déséquilibre significatif entre les droits et obligations des parties. Le caractère abusif s'apprécie au moment de la conclusion, au regard de toutes les circonstances ; il ne porte ni sur l'objet principal du contrat ni sur l'adéquation du prix, pourvu que les clauses soient rédigées de façon claire et compréhensible.\n"
      "2. Une clause rédigée préalablement, notamment dans un contrat d'adhésion, est toujours considérée comme n'ayant pas fait l'objet d'une négociation individuelle ; le professionnel qui prétend le contraire en supporte la preuve. Les clauses proposées par écrit sont toujours rédigées de façon claire et compréhensible.\n"
      "3. Les clauses abusives ne lient pas le consommateur ; le contrat reste applicable s'il peut subsister sans elles. L'action en constatation du caractère abusif d'une clause est imprescriptible ; le délai de prescription de l'action en restitution des sommes indûment versées sur le fondement d'une clause abusive ne commence à courir qu'à compter de la décision de justice constatant le caractère abusif de cette clause, conformément à la jurisprudence de la Cour de justice de l'Union européenne.\n"
      "4. En cas de doute sur le sens d'une clause, l'interprétation la plus favorable au consommateur prévaut ; la directive 93/13/CEE comporte une liste indicative de clauses susceptibles d'être abusives, qui ne crée aucune présomption.\n"
      "5. N'est pas soumise au présent article la clause qui reflète une disposition législative ou réglementaire, impérative ou supplétive, applicable au contrat.",
      ue=["31993L0013 (Directive 93/13/CEE, art. 1 à 6 et annexe)"],
      old="L. 212-1 à L. 212-3, R. 212-1 et R. 212-2 (listes « noire » et « grise »)",
      surt="Suppression des listes réglementaires « noire » et « grise » : seule la liste indicative de la directive subsiste."),
    A(34, L3, T32, "Office du juge", "ORDRE_PUBLIC_UE",
      "Le juge examine d'office, dès qu'il dispose des éléments de droit et de fait nécessaires et après avoir mis les parties en mesure de présenter leurs observations, le caractère abusif d'une clause et, dans la mesure exigée par le droit de l'Union, le respect des autres dispositions du présent code qui le transposent. Il ne peut relever d'office aucune règle protectrice d'origine purement nationale, sauf disposition expresse du présent code. Lorsqu'il constate le caractère abusif d'une clause, il tire toutes les conséquences restitutives qui en découlent dans les conditions prévues à l'article 33.",
      cj=["CJUE 27 juin 2000, Océano Grupo, C-240/98", "CJUE 4 juin 2009, Pannon GSM, C-243/08", "CJUE 4 oct. 2007, Rampion, C-429/05"],
      old="R. 632-1"),
    A(35, L3, T33, "Conformité des biens", "ORDRE_PUBLIC_UE",
      "1. Le vendeur livre un bien conforme au contrat et aux critères objectifs de l'article 7 de la directive (UE) 2019/771 : il est propre à l'usage habituel, présente la quantité, les qualités et les caractéristiques, y compris en termes de durabilité, de réparabilité, de fonctionnalité, de compatibilité et de sécurité, normales pour un bien de même type, compte tenu de toute déclaration publique faite par le vendeur ou en amont dans la chaîne de transactions ; il est livré avec les accessoires, instructions et mises à jour convenus ou attendus.\n"
      "2. Tout défaut résultant d'une installation incorrecte effectuée par le vendeur ou sous sa responsabilité, ou par le consommateur en raison d'instructions incomplètes, est assimilé à un défaut de conformité, de même que toute restriction résultant d'un droit d'un tiers, notamment de propriété intellectuelle, qui empêche ou limite l'utilisation du bien.\n"
      "3. Le présent titre ne s'applique pas à la vente d'animaux vivants, ni à la vente de biens d'occasion aux enchères publiques lorsque le consommateur a été clairement informé que ces droits ne s'appliquent pas.\n"
      "4. Les articles 5 à 18 de la directive (UE) 2019/771 s'appliquent comme dispositions du présent code ; les articles 35 à 41 en reprennent les principales règles et exercent les facultés qu'elle ouvre.",
      ue=["32019L0771 (Directive (UE) 2019/771, art. 3, 5 à 9)", "32024L1799 (art. 16, critère de réparabilité)"],
      old="L. 217-1 à L. 217-7"),
    A(36, L3, T33, "Délai de responsabilité du vendeur", "ORDRE_PUBLIC_UE",
      "1. Le vendeur répond des défauts de conformité qui existent lors de la livraison et apparaissent dans un délai de deux ans. Lorsque la réparation est le recours retenu, ce délai est prolongé une fois de douze mois.\n"
      "2. Pour les biens comportant des éléments numériques dont le contrat prévoit la fourniture continue, le vendeur répond des défauts de conformité de ces éléments qui surviennent ou apparaissent pendant deux ans ou, si la fourniture est prévue pour plus de deux ans, pendant toute la durée de fourniture.\n"
      "3. Pour les biens d'occasion, les parties peuvent convenir d'un délai d'un an au moins.\n"
      "4. Le consommateur informe le vendeur du défaut dans les deux mois suivant sa constatation.\n"
      "5. Aucun délai plus long que ceux du présent article n'est imposé.",
      ue=["32019L0771 (art. 10 et 12)", "32024L1799 (art. 16, art. 10 § 2 bis de la directive 2019/771)"],
      old="L. 217-3, L. 217-13 ; prolongation de six mois (L. 217-13) ; extension française à 2 ans pour l'occasion",
      surt="Délai réduit à un an possible pour l'occasion (art. 10 § 6) ; obligation de signalement sous deux mois (art. 12) ; pas de délai national plus long (art. 10 § 3 non utilisé)."),
    A(37, L3, T33, "Charge de la preuve", "ORDRE_PUBLIC_UE",
      "Le défaut de conformité qui apparaît dans un délai d'un an à compter de la livraison est présumé avoir existé lors de celle-ci, sauf preuve contraire ou incompatibilité avec la nature du bien ou du défaut. Pour les éléments numériques fournis de manière continue, la charge de la preuve de leur conformité pendant toute la durée de fourniture prévue à l'article 36, paragraphe 2, incombe au vendeur.",
      ue=["32019L0771 (art. 11)"],
      old="L. 217-7 (présomption de 24 mois)",
      surt="Présomption d'un an (la prolongation à deux ans, simple faculté de l'art. 11 § 2, est abandonnée)."),
    A(38, L3, T33, "Recours du consommateur", "ORDRE_PUBLIC_UE",
      "1. En cas de défaut de conformité, le consommateur a droit à la mise en conformité du bien par la réparation ou le remplacement, à son choix sauf impossibilité ou coût disproportionné, ou, à défaut, à une réduction du prix ou à la résolution du contrat dans les cas prévus à l'article 13, paragraphe 4, de la directive (UE) 2019/771.\n"
      "2. Avant de mettre le bien en conformité, le vendeur informe le consommateur de son droit de choisir entre réparation et remplacement et de la prolongation prévue à l'article 36.\n"
      "3. Le consommateur peut suspendre le paiement du solde du prix jusqu'à la mise en conformité.",
      ue=["32019L0771 (art. 13)", "32024L1799 (art. 16, art. 13 § 2 bis de la directive 2019/771)"],
      old="L. 217-8 à L. 217-10"),
    A(39, L3, T33, "Modalités des recours", "ORDRE_PUBLIC_UE",
      "1. La réparation ou le remplacement est effectué sans frais, dans un délai raisonnable et sans inconvénient majeur pour le consommateur ; un délai de trente jours à compter du moment où le vendeur a été informé du défaut de conformité est présumé raisonnable, sauf preuve contraire tenant à la nature du bien ou à l'usage recherché par le consommateur. Le vendeur reprend le bien remplacé à ses frais. Lorsque le bien avait été installé conformément à sa nature et à son usage avant l'apparition du défaut, le vendeur enlève le bien non conforme et installe le bien réparé ou de remplacement, ou en supporte les frais. Le consommateur ne doit rien pour l'utilisation normale du bien remplacé pendant la période antérieure au remplacement.\n"
      "2. La réduction du prix est proportionnelle à la diminution de valeur. La résolution n'est pas ouverte si le défaut est mineur, la charge de la preuve du caractère mineur du défaut incombant au vendeur ; elle entraîne la restitution du bien aux frais du vendeur et le remboursement du prix.",
      ue=["32019L0771 (art. 13 § 5, 14, 15 et 16)"],
      old="L. 217-11 à L. 217-17"),
    A(40, L3, T33, "Garanties commerciales", "ORDRE_PUBLIC_UE",
      "1. Toute garantie commerciale lie celui qui l'offre aux conditions de sa déclaration et de la publicité qui l'accompagne ; si la déclaration est moins avantageuse que la publicité, la garantie lie aux conditions de la publicité, sauf si celle-ci a été corrigée avant la conclusion du contrat de la même manière ou d'une manière comparable.\n"
      "2. La déclaration de garantie, rédigée en termes simples et intelligibles, est remise au consommateur sur un support durable au plus tard lors de la livraison. Elle mentionne clairement l'existence de la garantie légale de conformité, qui n'est pas affectée, le nom et l'adresse du garant, la procédure à suivre pour mettre en œuvre la garantie, la désignation des biens couverts et les conditions de la garantie.\n"
      "3. Le producteur qui offre une garantie commerciale de durabilité en répond directement envers le consommateur pendant toute sa durée.",
      ue=["32019L0771 (art. 17)", "32024L0825 (notice harmonisée de garantie de durabilité)"],
      old="L. 217-21 à L. 217-24"),
    A(41, L3, T33, "Action récursoire du vendeur", "SUPPLETIF",
      "Le vendeur qui a répondu d'un défaut de conformité résultant d'un acte ou d'une omission d'une personne située en amont dans la chaîne de transactions dispose d'un recours contre celle-ci, dans les conditions convenues entre eux ou, à défaut, selon le droit commun.",
      ue=["32019L0771 (art. 18)"],
      old="L. 217-6"),
    A(42, L3, T34, "Fourniture et conformité des contenus et services numériques", "ORDRE_PUBLIC_UE",
      "1. Le présent titre s'applique aux contrats par lesquels un professionnel fournit un contenu ou un service numérique au consommateur contre un prix ou contre la fourniture de données à caractère personnel.\n"
      "2. Le professionnel fournit le contenu ou le service sans retard injustifié après la conclusion du contrat, sauf convention contraire.\n"
      "3. Il le fournit conforme au contrat et aux critères des articles 6 à 10 de la directive (UE) 2019/770, qui s'appliquent comme dispositions du présent code, y compris les mises à jour, notamment de sécurité, nécessaires au maintien de la conformité pendant la durée attendue ; l'intégration incorrecte imputable au professionnel et toute restriction résultant d'un droit d'un tiers constituent un défaut de conformité.",
      ue=["32019L0770 (Directive (UE) 2019/770, art. 3, 5 à 10)"],
      old="L. 224-25-1 à L. 224-25-11"),
    A(43, L3, T34, "Responsabilité, recours et action récursoire", "ORDRE_PUBLIC_UE",
      "1. Le professionnel répond de tout défaut de fourniture ainsi que de tout défaut de conformité existant au moment de la fourniture unique et apparaissant dans un délai de deux ans, ou apparaissant pendant toute la période contractuelle en cas de fourniture continue, dans les conditions des articles 11 à 18 de la directive (UE) 2019/770, qui s'appliquent comme dispositions du présent code.\n"
      "2. Il supporte la charge de la preuve de la conformité pendant un an à compter de la fourniture unique et pendant toute la durée de la fourniture continue, dans les conditions de l'article 12 de cette directive.\n"
      "3. Le consommateur a droit à la mise en conformité sans frais, dans un délai raisonnable et sans inconvénient majeur ; lorsque la mise en conformité est impossible, disproportionnée, non effectuée ou échoue, il a droit à une réduction proportionnelle du prix ou à la résolution du contrat (sauf défaut mineur lorsque le prix a été payé). En cas de résolution, le professionnel rembourse le consommateur dans les quatorze jours et met à sa disposition tout contenu non personnel fourni ou créé par le consommateur.\n"
      "4. Le professionnel qui a répondu d'un défaut imputable à une personne située en amont dans la chaîne de transactions dispose d'un recours contre elle, dans les conditions convenues ou, à défaut, selon le droit commun.",
      ue=["32019L0770 (art. 11 à 18 et 20)"],
      old="L. 224-25-12 à L. 224-25-31"),
    A(44, L3, T34, "Modification du contenu ou du service numérique", "ORDRE_PUBLIC_UE",
      "1. Lorsque le contrat prévoit la fourniture d'un contenu ou d'un service numérique pendant une certaine période, le professionnel ne peut le modifier au-delà de ce qui est nécessaire au maintien de la conformité que si le contrat le permet et en donne une raison valable, sans coût supplémentaire pour le consommateur, et après l'avoir informé raisonnablement à l'avance et sur un support durable des caractéristiques et du calendrier de la modification ainsi que, le cas échéant, de son droit de résoudre le contrat.\n"
      "2. Si la modification a une incidence négative non mineure sur l'accès au contenu ou au service ou sur son utilisation, le consommateur peut résoudre le contrat sans frais dans les trente jours suivant l'information ou la modification, sauf si le professionnel lui permet de conserver sans coût supplémentaire le contenu ou le service non modifié et conforme.",
      ue=["32019L0770 (art. 19)"],
      old="L. 224-25-25 à L. 224-25-29"),
    A(45, L3, T35, "Obligation de réparation du fabricant", "ORDRE_PUBLIC_UE",
      "1. À la demande du consommateur, le fabricant répare, sauf impossibilité, les biens pour lesquels des exigences de réparabilité sont prévues par les actes de l'Union énumérés à l'annexe II de la directive (UE) 2024/1799, gratuitement ou à un prix raisonnable et dans un délai raisonnable. Lorsque le fabricant est établi hors de l'Union, l'obligation incombe à son mandataire, à défaut à l'importateur, à défaut au distributeur.\n"
      "2. Les pièces détachées et outils proposés pour ces biens le sont à un prix raisonnable qui ne dissuade pas de procéder à la réparation. Aucune clause ni technique matérielle ou logicielle ne peut entraver la réparation, sauf justification légitime et objective ; les fabricants n'empêchent pas les réparateurs indépendants d'utiliser des pièces de rechange originales ou de seconde main, compatibles ou issues de l'impression 3D, et ne refusent pas de réparer un bien au seul motif qu'il a été réparé auparavant par d'autres réparateurs ou par d'autres personnes.\n"
      "3. Le fabricant met gratuitement à disposition une information claire sur ses services de réparation et sur les prix indicatifs.\n"
      "4. Les articles 4 à 6 de la directive (UE) 2024/1799 s'appliquent comme dispositions du présent code.",
      ue=["32024L1799 (Directive (UE) 2024/1799, art. 2, 5 et 6)"],
      old="L. 111-4 et L. 441-3 (pièces détachées, obsolescence) pour partie",
      surt="Obligations nationales de disponibilité des pièces et de délit d'obsolescence programmée remplacées par le régime européen de réparation."),
    A(46, L3, T35, "Formulaire européen d'information sur la réparation", "ORDRE_PUBLIC_UE",
      "Tout réparateur peut remettre au consommateur le formulaire européen d'information sur la réparation prévu à l'article 4 de la directive (UE) 2024/1799 ; les conditions qui y figurent l'engagent pendant trente jours.",
      ue=["32024L1799 (art. 4)"],
      surt="Formulaire facultatif, comme le prévoit la directive."),
    A(47, L3, T35, "Promotion de la réparation", "ORDRE_PUBLIC_UE",
      "L'État prend au moins une mesure de promotion de la réparation au sens de l'article 13 de la directive (UE) 2024/1799 et la notifie à la Commission européenne. Cette obligation ne crée aucune charge pour les professionnels.",
      ue=["32024L1799 (art. 13)"],
      old="Fonds de réparation (L. 541-10-4 du code de l'environnement), pour la partie consumériste"),
    A(48, L3, T36, "Contrats d'utilisation de biens à temps partagé", "ORDRE_PUBLIC_UE",
      "1. Les contrats d'utilisation de biens à temps partagé, de produits de vacances à long terme, de revente et d'échange sont régis par les articles 3 à 12 de la directive 2008/122/CE, qui s'appliquent comme dispositions du présent code.\n"
      "2. En temps utile avant que le consommateur ne soit lié, le professionnel lui fournit gratuitement, sur papier ou sur un autre support durable, le formulaire d'information standardisé correspondant au type de contrat ainsi que le formulaire de rétractation.\n"
      "3. Le consommateur dispose d'un délai de quatorze jours pour se rétracter sans frais ; tout paiement d'avance, garantie ou reconnaissance de dette est interdit pendant ce délai et, pour les contrats de revente, jusqu'à ce que la vente ait effectivement eu lieu ou qu'il ait été mis fin au contrat. Pour un produit de vacances à long terme, le paiement s'effectue exclusivement par annuités égales, et le consommateur peut résilier le contrat sans pénalité dans les quatorze jours suivant chaque demande de paiement à compter de la deuxième annuité.",
      ue=["32008L0122 (Directive 2008/122/CE)"],
      old="L. 224-69 à L. 224-97"),
    A(49, L3, T36, "Contrats de communications électroniques", "ORDRE_PUBLIC_UE",
      "Les droits des utilisateurs finaux prévus aux articles 102 à 107 de la directive (UE) 2018/1972 s'appliquent comme dispositions du présent code : informations et récapitulatif contractuel, contrôle de la consommation, durée d'engagement de vingt-quatre mois au plus, résiliation après prolongation tacite avec un préavis d'un mois, changement de fournisseur et portabilité du numéro, offres groupées. En cas de retard ou d'abus dans le portage du numéro ou le changement de fournisseur, ou de rendez-vous de service ou d'installation manqué, le fournisseur responsable verse à l'abonné, sans démarche particulière de sa part, une indemnité forfaitaire égale à un trentième du prix mensuel de l'abonnement par jour de retard ou par rendez-vous manqué.",
      ue=["32018L1972 (Directive (UE) 2018/1972, art. 101 à 107)"],
      old="L. 224-26 à L. 224-42-4",
      surt="Durée maximale d'engagement de 24 mois maintenue (pas de durée plus courte, faculté de l'art. 105 § 1 non utilisée)."),
    A(50, L3, T36, "Contrats de fourniture d'électricité et de gaz", "ORDRE_PUBLIC_UE",
      "1. Les droits contractuels des clients finals prévus aux articles 10 à 12 et 18 de la directive (UE) 2019/944 pour l'électricité et aux articles 11 à 13 et 16 de la directive (UE) 2024/1788 pour le gaz naturel s'appliquent comme dispositions du présent code.\n"
      "2. Le client résidentiel reçoit un résumé clair des principales conditions contractuelles avant la conclusion, une facturation exacte, gratuite et compréhensible fondée sur la consommation réelle, ainsi que toute notification de modification des conditions contractuelles ou des prix au moins deux semaines à l'avance (un mois pour les ménages) avec faculté de résilier sans frais.\n"
      "3. Le droit de changer de fournisseur est exercé dans un délai maximal de trois semaines (le processus technique ne dépassant pas vingt-quatre heures à compter de 2026) et sans frais de résiliation, sous réserve des indemnités proportionnées permises pour la résiliation anticipée d'un contrat à durée déterminée et à prix fixe.",
      ue=["32019L0944 (Directive (UE) 2019/944, art. 10 à 12 et 18)", "32024L1788 (Directive (UE) 2024/1788, art. 11 à 13 et 16)"],
      old="L. 224-1 à L. 224-16"),
    # ============================== LIVRE IV ==============================
    A(51, L4, T41, "Champ et régime du crédit à la consommation", "ORDRE_PUBLIC_UE",
      "Les contrats de crédit conclus avec un consommateur pour un montant n'excédant pas 100 000 euros, y compris le paiement fractionné et les découverts, sont régis par la directive (UE) 2023/2225, dont les dispositions s'appliquent comme dispositions du présent code dans les limites de l'article 2 de cette directive. Les actions en paiement engagées à l'occasion de la défaillance de l'emprunteur doivent être formées dans les deux ans de l'événement qui leur a donné naissance, à peine de forclusion. Ce délai de forclusion biennal est d'ordre public et est relevé d'office par le juge, après avoir mis les parties en mesure de présenter leurs observations. La décision de recevabilité d'une demande de surendettement ou de rétablissement personnel prévue à l'article 61 suspend le cours du délai de forclusion biennal jusqu'à l'issue de la procédure ; en cas de défaillance de l'emprunteur dans l'exécution d'un plan ou d'un rééchelonnement judiciaire, un nouveau délai biennal court à compter du premier incident non régularisé postérieur à l'adoption de ces mesures.",
      ue=["32023L2225 (Directive (UE) 2023/2225, art. 2)"],
      old="L. 311-1 à L. 312-94",
      surt="Renvoi direct à la directive (harmonisation complète pour l'essentiel) au lieu de plus de 200 articles de transposition."),
    A(52, L4, T41, "Publicité du crédit", "ORDRE_PUBLIC_UE",
      "Toute publicité relative à un crédit à la consommation comporte les informations de base prévues à l'article 8 de la directive (UE) 2023/2225 et l'avertissement « Attention ! Emprunter de l'argent coûte de l'argent » ou une formule équivalente. Elle ne peut inciter les consommateurs en difficulté à emprunter ni présenter le crédit comme améliorant la situation financière.",
      ue=["32023L2225 (art. 7 et 8)"],
      old="L. 312-5 à L. 312-10"),
    A(53, L4, T41, "Information précontractuelle et explications", "ORDRE_PUBLIC_UE",
      "Le prêteur et l'intermédiaire fournissent en temps utile les informations européennes normalisées en matière de crédit aux consommateurs et des explications adéquates permettant au consommateur d'évaluer si le contrat proposé est adapté à ses besoins et à sa situation financière.",
      ue=["32023L2225 (art. 10 à 12)"],
      old="L. 312-12 à L. 312-15"),
    A(54, L4, T41, "Évaluation de la solvabilité", "ORDRE_PUBLIC_UE",
      "Avant la conclusion du contrat ou toute augmentation significative du montant, le prêteur évalue la solvabilité du consommateur dans les conditions de l'article 18 de la directive (UE) 2023/2225. Il n'accorde le crédit que si l'évaluation est positive, sauf cas prévus par cette directive.",
      ue=["32023L2225 (art. 18 et 19)"],
      old="L. 312-16 et L. 751-1 et suivants (fichier national des incidents)",
      surt="Pas de consultation obligatoire d'un fichier national au-delà des bases de données prévues par la directive."),
    A(55, L4, T41, "Rétractation et crédit lié", "ORDRE_PUBLIC_UE",
      "1. Le consommateur dispose d'un délai de quatorze jours pour se rétracter du contrat de crédit sans indiquer de motif.\n"
      "2. Lorsqu'un contrat de crédit lié finance un bien ou un service, la rétractation du contrat de vente ou de service met fin au crédit lié, et le consommateur peut opposer au prêteur les manquements du vendeur dans les conditions des articles 27 et 28 de la directive (UE) 2023/2225.",
      ue=["32023L2225 (art. 26 à 28)"],
      old="L. 312-19 à L. 312-28, L. 312-44 à L. 312-56"),
    A(56, L4, T41, "Remboursement anticipé", "ORDRE_PUBLIC_UE",
      "1. Le consommateur peut rembourser à tout moment tout ou partie du crédit. En cas de remboursement anticipé, il a droit à une réduction du coût total du crédit pour la durée restant à courir.\n"
      "2. Pendant une période à taux fixe, le prêteur peut réclamer une indemnité équitable et objectivement justifiée, qui n'excède pas 1 % du montant remboursé par anticipation si plus d'un an reste à courir, et 0,5 % dans le cas contraire. Aucune indemnité n'est due pour un remboursement effectué par une assurance garantissant le crédit, pour une facilité de découvert ou pendant une période à taux variable.\n"
      "3. Le prêteur peut exceptionnellement réclamer une indemnité supérieure s'il prouve que son préjudice dépasse ces montants ; ce préjudice est calculé selon l'article 29, paragraphe 4, b), de la directive (UE) 2023/2225.",
      ue=["32023L2225 (art. 29)"],
      old="L. 312-34", surt="Faculté de l'art. 29 § 4 b) (indemnité supérieure sur preuve du préjudice) utilisée ; faculté de seuil en faveur du consommateur (art. 29 § 4 a)) non utilisée."),
    A(57, L4, T41, "Prévention des taux excessifs", "ORDRE_PUBLIC_UE",
      "Constitue un prêt usuraire tout crédit à la consommation dont le taux annuel effectif global excède de plus d'un tiers le taux effectif moyen pratiqué au cours du trimestre précédent pour des opérations de même nature, publié par la Banque de France. Ce plafond constitue la mesure exigée par l'article 31 de la directive (UE) 2023/2225. Les frais supplémentaires pour défaut de paiement, y compris l'indemnité de défaillance, ne peuvent excéder 8 % du capital restant dû. Les perceptions excessives excédant ces plafonds sont imputées de plein droit sur les intérêts normaux échus et, subsidiairement, sur le capital de la créance, le surplus étant restitué à l'emprunteur, sans préjudice de l'amende administrative prévue à l'article 68. Le présent code n'impose aucune autre interdiction ou limitation de frais.",
      ue=["32023L2225 (art. 31 et 35 § 4)"],
      old="L. 314-6 à L. 314-9 (usure) ; L. 312-39 et D. 312-16 (indemnité de défaillance)",
      surt="Plafond unique de taux pour satisfaire l'art. 31 ; pas d'interdiction nationale supplémentaire de frais (faculté de l'art. 31 § 2 non utilisée)."),
    A(58, L4, T43, "Renégociation et conseil aux personnes endettées", "ORDRE_PUBLIC_UE",
      "1. Avant toute procédure d'exécution, le prêteur applique, s'il y a lieu, des mesures de renégociation raisonnables tenant compte de la situation du consommateur, sans être tenu de les proposer de manière répétée, sauf dans des cas justifiés.\n"
      "2. L'État veille à ce que des services indépendants de conseil aux personnes endettées soient accessibles moyennant des frais limités ; le prêteur dispose de procédures de détection précoce et oriente les consommateurs en difficulté vers ces services.",
      ue=["32023L2225 (art. 35 et 36)"],
      old="L. 312-36 ; points conseil budget",
      surt="Seules les obligations européennes de renégociation et de conseil."),
    A(59, L4, T42, "Crédit immobilier", "ORDRE_PUBLIC_UE",
      "1. Les contrats de crédit relatifs aux biens immobiliers à usage résidentiel sont régis par la directive 2014/17/UE, dont les dispositions s'appliquent comme dispositions du présent code : publicité comportant un exemple représentatif et le taux annuel effectif global, remise sans délai de la fiche d'information standardisée européenne (FISE), explications adéquates, évaluation rigoureuse de la solvabilité fondée sur les revenus et dépenses vérifiés, interdiction des ventes liées hors exceptions de l'article 12 de cette directive, prêts en devise, droit au remboursement anticipé à tout moment avec indemnité limitée au préjudice objectif du prêteur, retards de paiement et saisie. L'autorité chargée du contrôle des prêteurs les encourage à faire preuve d'une tolérance raisonnable avant d'engager une saisie.\n"
      "2. Le consommateur dispose d'un délai de réflexion de sept jours, pendant lequel l'offre engage le prêteur ; il peut l'accepter à tout moment pendant ce délai.\n"
      "3. Lorsque le crédit est libellé dans une monnaie autre que celle dans laquelle l'emprunteur perçoit ses revenus ou détient les actifs servant au remboursement, ou que celle de l'État membre où il résidait lors de la conclusion ou réside actuellement, l'emprunteur peut à tout moment le convertir dans l'une de ces monnaies, au choix du prêteur indiqué au contrat, au taux de change du marché applicable le jour de la demande. Le prêteur l'avertit sur un support durable au moins lorsque le montant restant dû ou les échéances varient de plus de 20 % par rapport à l'application du taux de change en vigueur lors de la conclusion.\n4. Lorsque l'acte de vente indique que le prix est payé à l'aide d'un prêt, il est conclu sous la condition suspensive de l'obtention de ce prêt, dont la durée ne peut être inférieure à un mois. Si le prêt n'est pas obtenu, les sommes versées d'avance sont remboursées immédiatement et intégralement. Les articles L. 313-40 à L. 313-45 du code de la consommation antérieur demeurent en vigueur.",
      ue=["32014L0017 (Directive 2014/17/UE, art. 11 à 28)"],
      old="L. 313-1 à L. 313-64 ; délai de réflexion de dix jours (L. 313-34)",
      surt="Délai de réflexion ramené au minimum européen de sept jours, avec acceptation possible à tout moment (art. 14 § 6) ; fin du droit national de résiliation annuelle de l'assurance emprunteur au-delà du droit UE."),
    A(60, L4, T42, "Prêteurs et intermédiaires de crédit", "ORDRE_PUBLIC_UE",
      "Les prêteurs et intermédiaires de crédit sont soumis à une procédure d'admission, à un enregistrement et à une surveillance par une autorité indépendante, ainsi qu'à des exigences de connaissances et de compétences, dans les conditions du code monétaire et financier et des directives (UE) 2023/2225 et 2014/17/UE.",
      ue=["32023L2225 (art. 33 et 37)", "32014L0017 (art. 9 et 29)"],
      old="L. 314-25 et dispositions éparses"),
    A(61, L4, T43, "Rétablissement personnel judiciaire", "ORDRE_PUBLIC_MINIMAL",
      (
          "1. "
          "Le consommateur personne physique de bonne foi, manifestement incapable de faire face à l'ensemble de ses dettes non professionnelles exigibles et à échoir, ainsi qu'à ses dettes professionnelles dans les conditions de la loi n° 2022-172 du 14 février 2022, peut saisir le juge des contentieux de la protection. "
          "La bonne foi s'apprécie au regard du comportement du débiteur lors de la souscription des dettes et de la demande, indépendamment de l'existence d'un plan antérieur ou de l'évolution de la situation matrimoniale de codébiteurs.\n"
          "2. "
          "Le juge vérifie la recevabilité de la demande. "
          "Dès le dépôt de celle-ci, il peut, à la demande du débiteur, suspendre les procédures d'exécution portant sur des dettes autres qu'alimentaires. "
          "La décision de recevabilité emporte de plein droit suspension et interdiction des procédures d'exécution ainsi que des cessions de rémunération en cours, interrompt la prescription et suspend le délai de forclusion biennal prévu à l'article 51 ; "
          "sans pouvoir ordonner la vente forcée d'un bien immobilier au seul stade de l'examen de la recevabilité, le juge peut accorder un rééchelonnement ou un différé de paiement, réduire ou supprimer les intérêts, prononcer un effacement partiel des créances ou accorder priorité aux créances de logement sur les autres créances chirographaires.\n"
          "3. "
          "Lorsque la situation du débiteur est irrémédiablement compromise, le juge prononce l'ouverture d'une procédure de rétablissement personnel, qui emporte, selon l'existence d'un actif réalisable, la liquidation de ses biens saisissables ou l'effacement direct de ses dettes non professionnelles, à l'exception des dettes alimentaires, des réparations pécuniaires dues aux victimes d'infractions et des dettes issues de manœuvres frauduleuses commises au préjudice des organismes de protection sociale. "
          "En cas de liquidation judiciaire, les créanciers qui n'ont pas déclaré leur créance dans le délai imparti peuvent demander au juge un relevé de forclusion dans un délai de six mois à compter de la publicité du jugement d'ouverture s'ils établissent que leur défaillance n'est pas due à leur fait. "
          "4. "
          "Le présent article ne s'applique pas au débiteur qui relève de la liquidation judiciaire prévue au livre VI du Code de commerce minimal."
      ),
      cj=["Choix national (aucune exigence du droit de l'UE) ; cohérence avec l'effacement des dettes des entrepreneurs prévu par la directive (UE) 2019/1023, art. 20 et 21"],
      old="Livre VII (L. 711-1 et suivants, R. 711-1 et suivants), soit 302 articles",
      surt="Suppression des commissions administratives de surendettement, des plans conventionnels et des mesures imposées : une seule procédure judiciaire d'effacement (à arbitrer, voir le registre des risques)."),
    # ============================== LIVRE V ==============================
    A(62, L5, T51, "Sécurité générale des produits", "ORDRE_PUBLIC_UE",
      "La sécurité des produits de consommation est régie par le règlement (UE) 2023/988, d'application directe, et par la législation d'harmonisation de l'Union. Le présent code n'ajoute aucune obligation de sécurité à la charge des opérateurs économiques.",
      ue=["32023R0988 (Règlement (UE) 2023/988)"],
      old="L. 421-1 à L. 423-4",
      surt="Suppression de l'obligation générale de sécurité nationale, devenue redondante avec le règlement."),
    A(63, L5, T51, "Surveillance du marché", "ORDRE_PUBLIC_UE",
      "L'autorité mentionnée à l'article 66 est l'autorité de surveillance du marché au sens du règlement (UE) 2019/1020 pour les produits relevant du présent code ; elle dispose des pouvoirs prévus par ce règlement.",
      ue=["32019R1020 (Règlement (UE) 2019/1020, art. 10 et 14)"],
      old="L. 521-1 à L. 521-25 (pour partie)"),
    A(64, L5, T51, "Rappels et sanctions", "ORDRE_PUBLIC_UE",
      "1. En cas de rappel d'un produit, l'opérateur responsable offre au consommateur le recours prévu à l'article 37 du règlement (UE) 2023/988 : réparation, remplacement ou remboursement.\n"
      "2. Les violations du règlement (UE) 2023/988 donnent lieu aux sanctions effectives, proportionnées et dissuasives prévues à l'article 68.",
      ue=["32023R0988 (art. 35 à 37 et 44)"],
      old="L. 423-2 à L. 423-4 ; L. 452-1 à L. 452-5"),
    A(65, L5, T51, "Composition, dénomination et étiquetage des produits", "ORDRE_PUBLIC_UE",
      "La composition, la dénomination et l'étiquetage des produits sont régis par les actes de l'Union qui leur sont applicables, notamment le règlement (UE) n° 1169/2011 pour les denrées alimentaires. Aucune exigence nationale d'étiquetage ou de composition ne s'y ajoute, sauf lorsqu'un acte de l'Union l'autorise expressément et qu'une loi l'a prévue.",
      ue=["Règlement (UE) n° 1169/2011 ; législation d'harmonisation de l'Union"],
      old="L. 412-1 à L. 413-10 et partie réglementaire du livre IV (près de 80 articles R. de composition et d'étiquetage)",
      surt="Fin des décrets nationaux de composition et d'étiquetage non exigés par le droit de l'UE."),
    # ============================== LIVRE VI ==============================
    A(66, L6, T61, "Autorité de protection des consommateurs et pouvoirs", "ORDRE_PUBLIC_UE",
      "1. L'autorité administrative chargée de la protection des consommateurs est l'autorité compétente au sens du règlement (UE) 2017/2394.\n"
      "2. Elle dispose des pouvoirs d'enquête prévus à l'article 9, paragraphe 3, de ce règlement : accès aux documents, données et informations, demandes d'information à toute personne, inspections sur place, achats tests et achats mystères, y compris sous une identité d'emprunt.\n"
      "3. Elle dispose des pouvoirs d'exécution prévus à l'article 9, paragraphes 4 et 6, de ce règlement : mesures provisoires, acceptation d'engagements, y compris de réparation des consommateurs, injonction de cessation, retrait de contenus ou restriction d'accès à une interface en ligne, publication des décisions et amendes administratives.\n"
      "4. Les visites dans des locaux à usage d'habitation et les saisies de documents contre le gré de l'occupant requièrent l'autorisation préalable motivée du juge des libertés et de la détention ; le secret professionnel de l'avocat est préservé. Toute mesure de retrait de contenu ou de restriction d'accès à une interface en ligne est motivée, proportionnée et susceptible d'un recours de pleine juridiction, y compris en référé.",
      ue=["32017R2394 (Règlement (UE) 2017/2394, art. 9)"],
      old="Livre V (L. 511-1 à L. 532-5 et R.), soit 240 articles"),
    A(67, L6, T61, "Mise en conformité préalable", "ORDRE_PUBLIC_MINIMAL",
      "Lorsque le manquement est de faible gravité, commis de bonne foi pour la première fois et n'a pas causé de préjudice significatif aux consommateurs, l'autorité peut adresser au professionnel une mise en demeure de se mettre en conformité dans un délai raisonnable au lieu de prononcer une sanction ; le défaut de mise en conformité dans ce délai expose aux sanctions de l'article 68.",
      cj=["Art. 8 DDHC (nécessité et proportionnalité des peines) ; droit à l'erreur (loi n° 2018-727)"],
      old="L. 521-1 (injonctions)",
      surt="Droit à l'erreur, laissé à l'appréciation de l'autorité pour préserver le caractère dissuasif exigé par le droit de l'UE."),
    A(68, L6, T61, "Amendes administratives", "ORDRE_PUBLIC_UE",
      "1. Les manquements aux dispositions du présent code et aux règlements de l'Union dont l'application est confiée à l'autorité mentionnée à l'article 66 sont punis d'amendes administratives effectives, proportionnées et dissuasives. Hors le cas prévu au paragraphe 3, le montant maximal de l'amende est de 15 000 euros pour une personne physique et de 75 000 euros pour une personne morale ; en cas de manquement grave ou répété, ce plafond peut être porté à 2 % du chiffre d'affaires annuel réalisé en France.\n"
      "2. L'amende est fixée après une procédure contradictoire garantissant les droits de la défense, en tenant compte notamment de la nature, la gravité, l'ampleur et la durée de l'infraction, des mesures prises pour atténuer ou réparer le dommage, des infractions antérieures et des avantages financiers obtenus. Toute personne faisant l'objet d'une procédure de sanction administrative est préalablement informée de son droit de se taire sur les faits qui lui sont reprochés ; à défaut, les déclarations recueillies ne peuvent fonder la sanction. La décision de sanction est motivée et susceptible d'un recours de pleine juridiction devant le juge administratif.\n"
      "3. Pour une infraction de grande ampleur faisant l'objet d'une action coordonnée au titre du règlement (UE) 2017/2394, le montant maximal de l'amende est de 4 % du chiffre d'affaires annuel réalisé dans les États membres concernés ou, à défaut d'information sur ce chiffre d'affaires, de 2 millions d'euros.",
      ue=["32019L2161 (art. 13 UCPD, 24 CRD, 8 ter UCTD, 8 PID)", "32011L0083 (art. 24)", "32005L0029 (art. 13)", "31993L0013 (art. 8 ter)", "31998L0006 (art. 8)", "32024L1799 (art. 15)", "32013L0011 (art. 21)", "32023R0988 (art. 44)"],
      old="L. 522-1 à L. 522-10 ; sanctions des titres de chaque livre",
      surt="Un seul régime d'amendes, au lieu de sanctions dispersées dans chaque livre."),
    A(69, L6, T61, "Sanctions pénales", "ORDRE_PUBLIC_MINIMAL",
      "1. Seule constitue un délit la tromperie intentionnelle sur un produit ou un service ayant rendu son utilisation dangereuse pour la santé de l'homme ou de l'animal ; ce délit est puni de cinq ans d'emprisonnement et de 300 000 euros d'amende, ce montant pouvant être porté à 10 % du chiffre d'affaires moyen annuel lorsque l'avantage tiré du manquement est supérieur, sans préjudice de la responsabilité pénale des personnes morales prévue par le code pénal. Les autres manquements relèvent de l'article 68.\n"
      "2. Pour les pratiques frauduleuses ou trompeuses relevant du règlement (UE) 2017/625, l'amende tient compte au moins de l'avantage économique retiré par l'opérateur ou d'un pourcentage de son chiffre d'affaires.",
      ue=["32017R0625 (Règlement (UE) 2017/625, art. 139)"],
      cj=["Art. 8 DDHC"],
      old="L. 441-1 à L. 454-8 (tromperies, falsifications et leurs sanctions pénales) ; sanctions pénales des livres I et II",
      surt="Dépénalisation des manquements formels ; l'escroquerie relève du code pénal."),
    A(70, L6, T62, "Règlement extrajudiciaire des litiges", "ORDRE_PUBLIC_UE",
      (
          "1. "
          "L'État veille à ce que tout litige de consommation puisse être soumis à une entité de règlement extrajudiciaire des litiges satisfaisant aux exigences des articles 5 à 12 de la directive 2013/11/UE. "
          "L'autorité mentionnée à l'article 66 est l'autorité compétente au sens de l'article 18 de cette directive ; "
          "elle évalue ces entités, en établit la liste et la notifie à la Commission européenne.\n"
          "2. "
          "Sous réserve de l'obligation de participation des entreprises d'électricité et de gaz naturel au règlement extrajudiciaire des litiges avec les clients résidentiels, assurée par le médiateur national de l'énergie, aucun professionnel n'est tenu d'adhérer à une entité de règlement extrajudiciaire.\n"
          "3. "
          "Le professionnel qui s'est engagé ou est tenu d'y recourir en informe le consommateur sur son site internet et dans ses conditions générales. "
          "Lorsqu'une réclamation n'a pu être réglée directement, tout professionnel informe le consommateur, sur un support durable, de l'entité ou des entités de règlement extrajudiciaire compétentes et lui indique s'il y aura recours."
      ),
      ue=["32013L0011 (Directive 2013/11/UE, art. 2, 5 à 13)", "32019L0944 (art. 26 § 3)", "32024L1788 (art. 25 § 3)"],
      old="L. 611-1 à L. 616-3 (médiation obligatoire et gratuite)",
      surt="Fin de l'obligation française pour chaque professionnel de garantir l'accès gratuit à un médiateur, sauf dans l'énergie où le droit de l'UE l'impose."),
    A(71, L6, T62, "Actions en cessation et justification des allégations", "ORDRE_PUBLIC_UE",
      "1. Les entités qualifiées, l'autorité mentionnée à l'article 66, les concurrents et toute personne ayant un intérêt légitime peuvent demander au juge, y compris en référé, la cessation ou l'interdiction de toute pratique contraire aux dispositions du présent code, la suppression des clauses abusives dans les modèles de contrats et la cessation de toute publicité trompeuse ou comparative illicite.\n"
      "2. Dans ces procédures, le juge ou l'autorité peut exiger du professionnel qu'il prouve l'exactitude de ses allégations factuelles relatives à une pratique commerciale, et considérer ces allégations comme inexactes si la preuve n'est pas apportée ou est insuffisante.",
      ue=["32020L1828 (Directive (UE) 2020/1828, art. 8)", "31993L0013 (art. 7)", "32006L0114 (art. 5 et 7)", "32005L0029 (art. 11 et 12)"],
      old="L. 621-7 à L. 621-11, L. 524-1"),
    A(72, L6, T62, "Actions représentatives en réparation", "ORDRE_PUBLIC_UE",
      "1. Les entités qualifiées peuvent intenter une action représentative visant à obtenir des mesures de réparation au profit de consommateurs lésés par une infraction aux actes de l'annexe I de la directive (UE) 2020/1828.\n"
      "2. Les consommateurs concernés expriment expressément leur volonté d'être représentés et d'être liés par l'issue de l'action dans le délai fixé par le juge. Ils ne paient pas les frais de procédure et bénéficient de la mesure de réparation sans devoir intenter une action séparée.\n"
      "3. La partie succombante paie les frais de procédure de l'autre partie ; le juge contrôle le financement de l'action par des tiers afin de prévenir les conflits d'intérêts.\n"
      "4. L'entité qualifiée et le professionnel peuvent proposer au juge un accord de réparation, que le juge homologue s'il n'est pas contraire à des dispositions impératives et s'il est exécutable ; l'accord homologué lie les parties et les consommateurs représentés.\n"
      "5. À la demande d'une partie qui a fourni des éléments de preuve raisonnablement disponibles, le juge peut ordonner la production d'éléments de preuve détenus par l'autre partie ou par un tiers, dans le respect de la confidentialité et de la proportionnalité.\n"
      "6. L'entité qualifiée informe en temps utile et par des moyens appropriés les consommateurs concernés de l'action en cours afin qu'ils puissent y adhérer, et publie sur son site internet les actions qu'elle intente, leur état d'avancement et leur issue. Le juge ordonne au professionnel d'informer à ses frais les consommateurs concernés de la décision définitive. La décision définitive d'une juridiction ou d'une autorité de tout État membre constatant l'infraction peut être utilisée comme preuve dans toute autre action en réparation contre le même professionnel pour la même pratique.\n"
      "7. L'introduction de l'action suspend les délais de prescription applicables aux consommateurs concernés.",
      ue=["32020L1828 (art. 2, 4, 7, 9 à 13, 15, 16 et 18)"],
      old="L. 623-1 à L. 623-32 (action de groupe)",
      surt="Système d'adhésion expresse (opt-in), le moins contraignant pour les défendeurs parmi les choix ouverts par l'art. 9 § 2."),
    A(73, L6, T62, "Associations de consommateurs et entités qualifiées", "ORDRE_PUBLIC_MINIMAL",
      "Les associations de consommateurs se constituent librement. Sont entités qualifiées celles qui satisfont aux critères de l'article 4 de la directive (UE) 2020/1828 et sont désignées à ce titre par l'autorité administrative ; aucun autre agrément n'est exigé. Les entités qualifiées désignées dans un autre État membre peuvent intenter devant les juridictions françaises les actions transfrontières prévues à l'article 6 de cette directive ; la liste publiée par la Commission européenne vaut preuve de leur qualité pour agir.",
      ue=["32020L1828 (art. 4, 5 et 6)"],
      cj=["Loi du 1er juillet 1901 ; liberté d'association (Cons. const. 71-44 DC)"],
      old="Livre VIII (L. 811-1 à L. 822-7 et R.), soit 64 articles",
      surt="Fin de l'agrément national général, de l'Institut national de la consommation et du Conseil national de la consommation en tant qu'institutions du code."),
    A(74, L6, T63, "Interprétation", "ORDRE_PUBLIC_MINIMAL",
      "1. Les dispositions du présent code qui transposent un acte de l'Union s'interprètent conformément à cet acte et à la jurisprudence de la Cour de justice de l'Union européenne.\n"
      "2. Les autres dispositions qui restreignent la liberté contractuelle ou la liberté d'entreprendre sont d'interprétation stricte. Elles ne peuvent être étendues par analogie à des situations qu'elles ne visent pas, notamment à des personnes qui ne sont pas des consommateurs.\n"
      "3. Lorsqu'un acte de l'Union auquel renvoie le présent code permet aux États membres d'imposer des obligations supplémentaires ou plus strictes, cette faculté n'est pas exercée, sauf disposition expresse du présent code. Lorsqu'il leur permet d'alléger une obligation, la faculté est exercée dans la mesure prévue par le présent code.\n"
      "4. Lorsque le présent code rend applicables des dispositions d'un acte de l'Union comme dispositions du présent code, les obligations que ces dispositions demandent aux États membres de mettre à la charge des professionnels s'imposent directement à ceux-ci, et les droits qu'elles demandent de reconnaître aux consommateurs leur sont directement reconnus. En cas de divergence entre un article du présent code et une directive qu'il transpose, le juge interprète le présent code conformément à cette directive ; lorsqu'une disposition d'un règlement de l'Union ou d'un acte rendu applicable par le présent code s'applique directement, celle-ci prévaut.",
      ue=["31993L0013 (art. 8 : faculté de dispositions plus strictes, non exercée)"],
      cj=["CJUE 13 nov. 1990, Marleasing, C-106/89 (interprétation conforme)", "Art. 4 DDHC"],
      old="—",
      surt="Fermeture du code : le juge ne peut ni étendre une contrainte nationale par analogie, ni présumer l'exercice d'une faculté de durcissement laissée aux États."),
    A(75, L6, T63, "Articulation avec le droit commun", "ORDRE_PUBLIC_MINIMAL",
      (
          "1. "
          "Les obligations d'information, de conseil et de mise en garde du professionnel envers le consommateur sont celles que prévoient la loi, le droit de l'Union et le contrat. "
          "Le juge ne peut en créer aucune autre en l'absence de texte, sauf en cas de dol.\n"
          "2. "
          "Pour les contrats régis par le présent code, le contrôle du déséquilibre entre les droits et obligations des parties résulte exclusivement de l'article 33.\n"
          "3. "
          "Pour les biens et les contenus ou services numériques régis par les titres III et IV du livre III, les recours de ces titres sont exclusifs des actions en garantie des vices cachés et en délivrance conforme du code civil, sauf en cas de dol, et sans préjudice de la réparation du préjudice prévue à l'article 76.\n"
          "4. "
          "Aucune obligation de sécurité ou de résultat autre que celles prévues par la loi, par un acte de l'Union ou par le contrat ne peut être mise à la charge du professionnel, sans préjudice de sa responsabilité pour faute et de la responsabilité du fait des produits défectueux."
      ),
      ue=["32019L0771 (art. 3 § 6 et 7 : liberté des États quant aux recours de droit commun)", "31993L0013 (art. 8 : harmonisation minimale)"],
      cj=["Cass. ch. mixte 29 juin 2007, n° 05-21.104 (devoir de mise en garde, d'origine prétorienne)", "Cons. const. 82-144 DC (principe de responsabilité pour faute)"],
      old="Articles 1104, 1112-1, 1171, 1604 et 1641 du code civil dans leur application aux consommateurs ; devoirs de conseil, de mise en garde et obligations de sécurité d'origine jurisprudentielle",
      surt="Le juge ne peut plus créer de devoirs d'information, de conseil ou de mise en garde, ni d'obligations de résultat, au-delà des textes ; les régimes spéciaux du code excluent les régimes généraux concurrents."),
    A(76, L6, T63, "Conséquences civiles des manquements", "ORDRE_PUBLIC_MINIMAL",
      "1. Sauf disposition contraire du présent code ou d'un acte de l'Union, le manquement du professionnel à une obligation du présent code n'entraîne que : a) l'inopposabilité au consommateur de la clause, des frais ou des coûts illicites ou non indiqués, le consommateur ne supportant pas ces frais ; b) les conséquences propres prévues par l'article méconnu, telles que la prolongation du délai de rétractation, la mise en conformité, la réduction du prix ou la résolution ; c) la réparation du préjudice dont le consommateur prouve l'existence et le lien avec le manquement. Le contrat n'est nul que si la loi le prévoit expressément ou si le consentement a été vicié.\n"
      "2. En matière de crédit, le défaut d'informations européennes normalisées, d'évaluation de la solvabilité ou de délai de rétractation entraîne la déchéance totale du droit aux intérêts et aux frais ; les autres manquements aux articles 52 à 56 et 59 entraînent la déchéance du droit aux intérêts dans la proportion fixée par le juge selon la gravité du manquement. Les sommes restant dues ne produisent pas d'intérêts, même au taux légal.\n"
      "3. Aucune peine privée ni aucun dommage et intérêt punitif ne peut être prononcé, sous réserve des indemnités forfaitaires prévues par le présent code.",
      ue=["32011L0083 (art. 6 § 6)", "32023L2225 (art. 44)", "32014L0017 (art. 38)"],
      cj=["CJUE 27 mars 2014, LCL Le Crédit Lyonnais, C-565/12 (caractère dissuasif de la déchéance des intérêts)", "CJUE 9 nov. 2016, Home Credit Slovakia, C-42/15 (proportionnalité de la sanction)"],
      old="L. 241-1 et suivants, L. 341-1 et suivants (sanctions civiles dispersées dans chaque livre)",
      surt="Liste fermée des conséquences civiles : le juge ne peut plus inventer de nullité ou de sanction faute de texte ; déchéance des intérêts graduée et bornée par la loi."),
    A(77, L6, T63, "Abrogation et entrée en vigueur", "ORDRE_PUBLIC_MINIMAL",
      "1. Les parties législative et réglementaire de l'ancien code de la consommation sont abrogées, à l'exception des dispositions qui transposent un acte de l'Union non repris par le présent code, qui demeurent en vigueur jusqu'à leur reprise. Les renvois faits par d'autres textes aux dispositions abrogées s'entendent comme faits aux dispositions du présent code qui ont le même objet. Le ministre chargé de l'économie publie, à la date d'entrée en vigueur du présent code, une table de concordance indicative en données ouvertes, qui signale les dispositions maintenues en vigueur.\n"
      "2. Le présent code entre en vigueur six mois après sa publication ; les contrats en cours restent soumis à la loi sous l'empire de laquelle ils ont été conclus, sauf pour les dispositions d'ordre public d'origine européenne.",
      cj=["Principe de sécurité juridique"],
      old="Ensemble du code (2 092 articles en vigueur)",
      surt="Clause de sauvegarde : aucune transposition ne peut disparaître par l'effet de l'abrogation."),
    A(78, L6, T63, "Dispositions transitoires et application outre-mer", "ORDRE_PUBLIC_MINIMAL",
      "1. Les plans conventionnels de redressement, les mesures imposées et les procédures de rétablissement personnel engagés avant l'entrée en vigueur du présent code poursuivent leurs effets jusqu'à leur terme selon les règles antérieures ; les dossiers en cours d'instruction devant les commissions de surendettement sont achevés dans un délai maximal de douze mois ou transférés, à la demande du débiteur, au juge des contentieux de la protection au titre de l'article 61.\n"
      "2. Les enquêtes, procédures de sanction administrative, médiations et actions de groupe engagées avant l'entrée en vigueur du présent code se poursuivent jusqu'à leur terme devant les autorités et juridictions compétentes.\n"
      "3. Le présent code s'applique de plein droit dans les collectivités régies par l'article 73 de la Constitution et, dans le respect de leurs compétences statutaires, dans les collectivités régies par les articles 74 et 77 de la Constitution.",
      cj=["Art. 16 DDHC (sécurité juridique)", "Art. 73, 74 et 77 de la Constitution"],
      old="Livre VII (dispositions transitoires) et dispositions outre-mer",
      surt="Sécurisation de la transition du surendettement, des procédures pendantes et de l'application outre-mer."),
]
