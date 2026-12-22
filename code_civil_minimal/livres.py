# -*- coding: utf-8 -*-
"""Code civil minimal — V3.1 (92 articles, enrichi Red Team / Blue Team & Stress-Test Jurisprudence R4)."""
from __future__ import annotations

ARTICLES: list[dict] = [
    {"num": 1, "livre": "Livre I — Personnes, état civil & famille", "titre": "Application de la loi et non-rétroactivité", "nature": "Constitutionnel", "base": "Art. 2 & 16 DDHC", "texte": "La loi entre en vigueur à la date qu'elle fixe ou le lendemain de sa publication électronique officielle. Elle ne dispose que pour l'avenir et n'a point d'effet rétroactif."},
    {"num": 2, "livre": "Livre I — Personnes, état civil & famille", "titre": "Égalité civile et primauté de la liberté", "nature": "Constitutionnel", "base": "Art. 1er, 4 & 5 DDHC", "texte": (
        "Tout être humain jouit des droits civils dès sa naissance. "
        "Tout ce qui n'est pas expressément défendu par la loi est permis, et les dispositions du présent code relatives aux contrats et aux biens sont supplétives de la volonté des parties, sauf mention contraire. "
        "Nul ne peut déroger par convention à celles qui régissent l'état, la capacité et la protection des personnes, le corps humain, la filiation, l'autorité parentale, les obligations alimentaires, la réserve héréditaire ou les droits des tiers."
    )},
    {"num": 3, "livre": "Livre I — Personnes, état civil & famille", "titre": "Respect de la vie privée et de la présomption d'innocence", "nature": "Constitutionnel", "base": "Art. 2 & 9 DDHC — Art. 8 CEDH", "texte": (
        "Chacun a droit au respect de sa vie privée, de son intégrité corporelle et de la présomption d'innocence. "
        "Le juge peut prescrire en référé toute mesure proportionnée pour faire cesser une atteinte illicite. "
        "Lorsque des violences commises au sein du couple ou par un ancien conjoint, partenaire ou concubin sont vraisemblables et mettent en danger la victime ou un enfant, ou lorsqu'une personne est menacée de mariage forcé, le juge aux affaires familiales délivre, dans les six jours de la fixation de l'audience, une ordonnance de protection. "
        "Il peut interdire tout contact, l'accès à certains lieux et la détention d'une arme, attribuer le logement et fixer les modalités d'exercice de l'autorité parentale, pour douze mois au plus, prolongés si une demande en divorce ou relative à l'autorité parentale est formée. "
        "La violation de ces mesures est punie par l'article 40 du Code pénal minimal."
    )},
    {"num": 4, "livre": "Livre I — Personnes, état civil & famille", "titre": "Inviolabilité du corps humain et non-patrimonialité", "nature": "Constitutionnel", "base": "Dignité humaine (CC 94-343 DC)", "texte": (
        "Le corps humain est inviolable. "
        "Il ne peut être porté atteinte à son intégrité qu'en cas de nécessité médicale pour la personne ou, dans les cas prévus par la loi, dans l'intérêt thérapeutique d'autrui ou pour la recherche, et avec son consentement libre et éclairé, sauf urgence la mettant hors d'état de consentir. "
        "Le corps humain, ses éléments et ses produits ne peuvent faire l'objet d'un droit patrimonial. "
        "Toute convention portant sur la procréation ou la gestation pour le compte d'autrui, ou conférant une valeur patrimoniale au corps humain, à ses éléments ou à ses produits, est nulle de nullité absolue."
    )},
    {"num": 5, "livre": "Livre I — Personnes, état civil & famille", "titre": "Nationalité française", "nature": "Souverain", "base": "Socle clair de la nationalité", "texte": (
        "Est français l'enfant dont l'un des parents au moins est français. "
        "La nationalité peut également s'acquérir par déclaration à raison du mariage avec un conjoint français après quatre ans de communauté de vie effective et maîtrise suffisante de la langue française, ou par naturalisation accordée par décret et fondée sur la résidence régulière continue de cinq ans, la maîtrise de la langue française, l'adhésion aux principes républicains et l'absence de condamnation pénale grave. "
        "Le ministère public peut contester l'enregistrement de la déclaration de nationalité par mariage devant le tribunal judiciaire dans un délai de deux ans à compter de son enregistrement, ou à compter de la découverte de la fraude ou de la cessation de la communauté de vie dans les douze mois suivant cet enregistrement, par assignation régulièrement notifiée à l'intéressé. "
        "Hors fraude, l'action en négation de la nationalité française se prescrit par dix ans à compter de la délivrance du titre ou de la possession d'état de Français. "
        "Toute décision constatant ou prononçant la perte, le retrait ou la déchéance de la nationalité française qui emporte la perte de la citoyenneté de l'Union européenne est précédée d'un examen individuel de proportionnalité appréciant ses conséquences, au regard du droit de l'Union, sur la situation personnelle et familiale de l'intéressé. "
        "Est également français l'enfant né en France de parents inconnus ou apatrides, ou auquel les lois étrangères ne permettent en aucune façon la transmission de la nationalité de l'un de ses parents. "
        "La nationalité française se perd par décret, à la demande de l'intéressé qui possède une autre nationalité. "
        "La déchéance ne peut être prononcée que par décret pris après avis conforme du Conseil d'État, contre une personne ayant acquis la nationalité française et condamnée pour un acte de terrorisme ou une atteinte aux intérêts fondamentaux de la Nation, et si elle ne la rend pas apatride."
    )},
    {"num": 6, "livre": "Livre I — Personnes, état civil & famille", "titre": "État civil numérique unique", "nature": "Souverain", "base": "Modernisation de l'état civil", "texte": (
        "Les actes de naissance, de mariage et de décès sont établis et conservés dans un registre national numérique sécurisé accessible gratuitement en ligne par chaque citoyen pour ses propres actes. "
        "Les administrations ne peuvent réclamer d'extrait papier. "
        "Une copie ou un extrait certifié, revêtu le cas échéant du formulaire multilingue prévu par le règlement (UE) 2016/1191, est délivré sur demande pour usage à l'étranger. "
        "Lorsqu'une personne résidant en France est dépourvue d'acte de naissance étranger exploitable ou se trouve dans l'impossibilité matérielle ou juridique de se le procurer, le juge judiciaire peut, sur requête et au vu de tout élément de preuve probant, rendre un jugement supplétif d'acte de naissance transcrit au registre national numérique. "
        "Toute personne majeure ou mineure émancipée qui établit par un ensemble de faits que la mention de son sexe ne correspond pas à celui dans lequel elle se présente et est connue en obtient la modification du tribunal judiciaire, sans qu'un traitement médical puisse être exigé."
    )},
    {"num": 7, "livre": "Livre I — Personnes, état civil & famille", "titre": "Nom, prénom et domicile", "nature": "Souverain", "base": "Liberté civile", "texte": (
        "Les parents choisissent librement le prénom et le nom de famille de leur enfant parmi leurs propres noms ; "
        "en cas de désaccord, l'enfant prend leurs deux noms accolés dans l'ordre alphabétique. "
        "Tout majeur peut changer de nom une fois par simple déclaration numérique. "
        "Le domicile est le lieu du principal établissement."
    )},
    {"num": 8, "livre": "Livre I — Personnes, état civil & famille", "titre": "Absence et disparition", "nature": "Souverain", "base": "Sécurité patrimoniale", "texte": "Lorsqu'une personne a cessé de paraître à son domicile sans nouvelles, le juge peut constater la présomption d'absence et désigner un administrateur de ses biens. Après cinq ans, ou immédiatement en cas de disparition dans des circonstances mettant la vie en danger, le juge déclare le décès."},
    {"num": 9, "livre": "Livre I — Personnes, état civil & famille", "titre": "Mariage civil", "nature": "Constitutionnel", "base": "Liberté du mariage (CC 93-325 DC)", "texte": (
        "Le mariage est contracté librement par deux personnes majeures de sexe différent ou de même sexe, sur consentement libre et personnel devant l'officier d'état civil. "
        "La bigamie et le mariage forcé sont prohibés et frappés de nullité absolue. "
        "Le mariage est prohibé, sous la même sanction, entre ascendants et descendants, entre frères et sœurs et entre oncle ou tante et neveu ou nièce ; "
        "il en va de même du pacte civil de solidarité. "
        "En présence d'indices sérieux d'une cause de nullité, l'officier de l'état civil saisit le procureur de la République, qui, dans les quinze jours, laisse célébrer le mariage, s'y oppose ou y fait surseoir pour un mois, renouvelable une fois. "
        "Les futurs époux peuvent contester sa décision devant le tribunal judiciaire."
    )},
    {"num": 10, "livre": "Livre I — Personnes, état civil & famille", "titre": "Devoirs des époux et autonomie bancaire", "nature": "Souverain", "base": "Égalité conjugale", "texte": "Les époux se doivent mutuellement respect, fidélité, secours et assistance. Ils contribuent aux charges du mariage selon leurs facultés. Chaque époux conserve la libre disposition de ses gains, salaires et comptes bancaires personnels."},
    {"num": 11, "livre": "Livre I — Personnes, état civil & famille", "titre": "Liberté totale des conventions matrimoniales", "nature": "Souverain", "base": "Liberté contractuelle", "texte": (
        "Les époux choisissent librement leur régime matrimonial avant ou pendant le mariage (séparation de biens, communauté réduite aux acquêts, communauté universelle ou régime sur mesure). "
        "À défaut de contrat, le régime légal supplétif est la séparation de biens avec société d'acquêts sur le logement familial. "
        "Le contrat de mariage et tout changement de régime sont reçus par acte notarié et opposables aux tiers à compter de leur mention au registre de l'état civil. "
        "Les créanciers peuvent s'opposer au changement devant le juge dans les trois mois de cette mention."
    )},
    {"num": 12, "livre": "Livre I — Personnes, état civil & famille", "titre": "Pacte civil de solidarité (PACS) et concubinage", "nature": "Souverain", "base": "Souplesse des unions", "texte": "Deux personnes majeures peuvent conclure un PACS par enregistrement numérique simple ou devant notaire pour organiser leur vie commune et leur patrimoine en séparation de biens ou indivision. Le concubinage est une union de fait libre."},
    {"num": 13, "livre": "Livre I — Personnes, état civil & famille", "titre": "Divorce simplifié par consentement mutuel ou judiciaire", "nature": "Souverain", "base": "Désengorgement familial", "texte": (
        "Le divorce par consentement mutuel s'opère par convention signée par les époux et leurs avocats, déposée au registre numérique des notaires ; "
        "ce dépôt lui donne date certaine et force exécutoire. "
        "À défaut d'accord, le juge prononce le divorce pour altération définitive du lien conjugal après six mois de séparation ou pour faute grave. "
        "La voie conventionnelle est fermée lorsqu'un enfant mineur capable de discernement demande à être entendu par le juge, ou en cas de violences conjugales alléguées."
    )},
    {"num": 14, "livre": "Livre I — Personnes, état civil & famille", "titre": "Prestation compensatoire prévisible", "nature": "Souverain", "base": "Fin de l'aléa judiciaire", "texte": "Lors du divorce, le juge peut accorder une prestation compensatoire en capital destinée à compenser une disparité manifeste créée par la rupture dans les conditions de vie respectives, fixée selon un barème indicatif transparent tenant compte de la durée du mariage et des patrimoines."},
    {"num": 15, "livre": "Livre I — Personnes, état civil & famille", "titre": "Filiation par naissance, reconnaissance ou adoption", "nature": "Souverain", "base": "Sécurité de la filiation", "texte": (
        "La filiation s'établit par l'acte de naissance, la reconnaissance volontaire, la possession d'état ou le jugement. "
        "L'adoption plénière ou simple est prononcée par le juge dans l'intérêt exclusif de l'enfant selon une procédure simplifiée de six mois. "
        "Lorsque l'adopté est âgé de plus de treize ans, son consentement personnel à l'adoption est requis et peut être rétracté jusqu'au prononcé du jugement. "
        "En cas d'assistance médicale à la procréation avec tiers donneur, aucun lien de filiation ne peut être établi entre l'auteur du don et l'enfant issu de la procréation, et aucune action en responsabilité ne peut être exercée contre le donneur. "
        "À sa majorité, la personne née d'un tel don peut accéder aux données non identifiantes et à l'identité du tiers donneur, sous réserve du consentement de celui-ci pour les dons antérieurs à l'ouverture de ce droit. "
        "L'enfant conçu ou né pendant le mariage a pour père le mari. "
        "En cas d'assistance médicale à la procréation avec tiers donneur, la filiation est établie à l'égard de l'autre membre du couple par la reconnaissance conjointe souscrite lors du consentement au don. "
        "La filiation peut être recherchée ou contestée en justice, au besoin par expertise biologique, dans un délai de dix ans, suspendu à l'égard de l'enfant pendant sa minorité ; "
        "elle ne peut plus être contestée lorsque la possession d'état conforme au titre a duré cinq ans, sauf par le ministère public. "
        "Peuvent adopter une personne seule de plus de vingt-six ans ou un couple justifiant d'un an de vie commune, ayant sauf justes motifs quinze ans de plus que l'adopté. "
        "L'adoption d'un mineur suppose le consentement libre de ses parents ou, à défaut, de son tuteur, sauf s'il a été judiciairement déclaré délaissé."
    )},
    {"num": 16, "livre": "Livre I — Personnes, état civil & famille", "titre": "Autorité parentale conjointe", "nature": "Constitutionnel", "base": "Intérêt supérieur de l'enfant", "texte": (
        "L'autorité parentale appartient conjointement aux père et mère jusqu'à la majorité ou l'émancipation de l'enfant, afin de le protéger, l'éduquer et subvenir à ses besoins. "
        "La séparation des parents est sans incidence sur son exercice conjoint, avec priorité à la résidence alternée lorsque l'intérêt de l'enfant le permet. "
        "Si la santé, la sécurité ou la moralité d'un mineur non émancipé sont en danger, ou si les conditions de son éducation ou de son développement sont gravement compromises, le juge des enfants, saisi par l'un des parents, la personne ou le service à qui l'enfant est confié, le tuteur, le mineur ou le ministère public, ordonne une mesure d'assistance éducative : "
        "aide à la famille, aide à la gestion du budget familial ou, si le maintien au domicile est impossible, accueil par l'autre parent, un proche, un tiers digne de confiance ou un service habilité. "
        "La mesure est motivée, prise après audition de l'enfant capable de discernement et limitée à deux ans renouvelables. "
        "En cas d'urgence, le procureur de la République peut ordonner l'accueil, à charge de saisir le juge dans les huit jours. "
        "Les parents conservent l'autorité parentale pour tout ce qui n'est pas inconciliable avec la mesure. "
        "Le tribunal judiciaire peut retirer tout ou partie de l'autorité parentale au parent qui met manifestement en danger la santé, la sécurité ou la moralité de l'enfant."
    )},
    {"num": 17, "livre": "Livre I — Personnes, état civil & famille", "titre": "Contribution alimentaire et recouvrement direct", "nature": "Souverain", "base": "Protection des familles", "texte": "Chaque parent contribue à l'entretien et à l'éducation des enfants à proportion de ses ressources et des besoins de l'enfant, y compris durant les études supérieures raisonnables. En cas d'impayé, le recouvrement s'exerce directement sur les revenus du débiteur."},
    {"num": 18, "livre": "Livre I — Personnes, état civil & famille", "titre": "Médiation familiale préalable", "nature": "Souverain", "base": "Apaisement des litiges", "texte": (
        "En dehors des situations de violences conjugales ou familiales alléguées, les différends relatifs aux modalités d'exercice de l'autorité parentale sont soumis prioritairement à une médiation familiale dont l'accord est homologué sous quinze jours."
    )},
    {"num": 19, "livre": "Livre I — Personnes, état civil & famille", "titre": "Obligation alimentaire entre ascendants et descendants", "nature": "Souverain", "base": "Solidarité familiale", "texte": "Les enfants doivent des aliments à leurs père et mère ou autres ascendants qui sont dans le besoin, et réciproquement, dans la proportion du besoin de celui qui réclame et des ressources de celui qui les doit. Le juge en décharge le débiteur lorsque le créancier a gravement manqué à ses obligations."},
    {"num": 20, "livre": "Livre I — Personnes, état civil & famille", "titre": "Reconnaissance européenne familiale (Règl. UE 2019/1111)", "nature": "UE", "base": "Règl. (UE) 2019/1111 (Bruxelles II ter), art. 1er & 7", "texte": "Conformément au règlement (UE) 2019/1111, les décisions rendues dans un État membre de l'Union européenne en matière matrimoniale et en matière de responsabilité parentale, y compris pour le retour rapide d'enfants illicitement déplacés, sont reconnues et exécutées en France sans procédure d'exequatur, sous réserve des motifs de refus prévus par ce règlement. Les régimes matrimoniaux et les effets patrimoniaux des partenariats enregistrés sont régis par les règlements (UE) 2016/1103 et 2016/1104."},
    {"num": 21, "livre": "Livre I — Personnes, état civil & famille", "titre": "Majorité civile et émancipation", "nature": "Souverain", "base": "Capacité juridique", "texte": (
        "La majorité est fixée à dix-huit ans accomplis ; "
        "à cet âge, chacun est capable d'exercer tous les droits de la vie civile. "
        "Le mineur de seize ans peut être émancipé par le juge sur demande de ses parents pour de justes motifs. "
        "Le mineur ne peut accomplir seul que les actes courants autorisés par la loi ou l'usage, à des conditions normales. "
        "Les parents qui exercent l'autorité parentale administrent ses biens ; "
        "la vente d'un immeuble, l'emprunt et la renonciation à un droit en son nom sont autorisés par le juge. "
        "Lorsque les deux parents sont décédés ou privés de l'autorité parentale, le juge ouvre une tutelle et désigne un tuteur, choisi en priorité parmi les proches ou, à défaut, confie la tutelle au service départemental de l'aide sociale à l'enfance. "
        "En l'absence de documents d'identité valables et lorsque l'âge allégué n'est pas vraisemblable, un examen radiologique osseux ne peut être réalisé que sur décision de l'autorité judiciaire et avec l'accord de l'intéressé ; "
        "ses conclusions mentionnent la marge d'erreur et ne suffisent pas à établir la majorité ; "
        "le doute profite à l'intéressé."
    )},
    {"num": 22, "livre": "Livre I — Personnes, état civil & famille", "titre": "Primauté du mandat de protection future", "nature": "Souverain", "base": "Liberté d'anticipation", "texte": (
        "Toute personne majeure peut désigner à l'avance, par mandat de protection future sous seing privé ou notarié enregistré en ligne, un ou plusieurs mandataires chargés de la représenter si elle ne peut plus pourvoir seule à ses intérêts. "
        "Le mandat prend effet sur présentation d'un certificat médical circonstancié établissant cette impossibilité ; "
        "le mandant en est informé. "
        "Il prévaut sur toute mesure judiciaire. "
        "Tout intéressé peut saisir le juge pour contester la mise en œuvre du mandat, son exécution ou l'aptitude du mandataire. "
        "Le juge peut le révoquer en cas d'abus ou d'insuffisance de protection."
    )},
    {"num": 23, "livre": "Livre I — Personnes, état civil & famille", "titre": "Habilitation familiale, curatelle et tutelle subsidiaires", "nature": "Constitutionnel", "base": "Protection proportionnée des vulnérables", "texte": (
        "À défaut de mandat de protection future, le juge prononce la mesure la moins contraignante nécessaire (sauvegarde de justice, habilitation familiale, curatelle ou tutelle) sur certificat médical circonstancié, pour une durée limitée et révisable, qui ne peut excéder cinq ans ; "
        "elle peut être renouvelée pour la même durée par une décision motivée du juge après réexamen. "
        "La personne est entendue, sauf avis médical contraire. "
        "La curatelle emporte assistance pour les actes importants, la tutelle représentation ; "
        "l'acte accompli en méconnaissance de la mesure peut être annulé. "
        "La personne chargée de la protection est choisie en priorité parmi les proches, à défaut sur une liste de professionnels tenue par le tribunal judiciaire. "
        "Pour faire un acte valable, il faut être sain d'esprit. "
        "Du vivant de l'intéressé, l'action en nullité d'un acte pour insanité d'esprit n'appartient qu'à lui-même ou à son tuteur ou curateur autorisé par le juge. "
        "Après son décès, les actes autres que les donations entre vifs et les testaments ne peuvent être attaqués par ses héritiers que si l'acte porte en lui-même la preuve d'un trouble mental, si l'intéressé était placé sous sauvegarde de justice ou si une demande d'ouverture de protection judiciaire ou de prise d'effet d'un mandat de protection future avait été introduite avant le décès."
    )},
    {"num": 24, "livre": "Livre I — Personnes, état civil & famille", "titre": "Personnalité morale des associations et fondations", "nature": "Constitutionnel", "base": "Liberté d'association (CC 71-44 DC)", "texte": "Toute association ou fondation licite acquiert librement la pleine personnalité morale et la capacité patrimoniale par simple déclaration électronique, sans autorisation préalable de l'État. Le tribunal judiciaire prononce, à la demande du ministère public ou de tout intéressé, la dissolution de la personne morale dont l'objet ou l'activité est illicite. La dissolution par décret des groupements violents ou portant atteinte à la République est régie par l'article 4 du Code de la sécurité intérieure minimal."},
    {"num": 25, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Droit de propriété inviolable et sacré", "nature": "Constitutionnel", "base": "Art. 2 & 17 DDHC", "texte": "La propriété est le droit de jouir et disposer des choses de la manière la plus absolue, pourvu qu'on n'en fasse pas un usage prohibé par la loi. Nul ne peut en être privé si ce n'est pour une nécessité publique légalement constatée et sous condition d'une juste et préalable indemnité."},
    {"num": 26, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Distinction des biens meubles, immeubles et numériques", "nature": "Souverain", "base": "Modernisation du droit des biens", "texte": "Les biens sont immeubles par nature ou destination, meubles corporels, créances, actifs numériques ou droits de propriété intellectuelle. Les actifs numériques régulièrement inscrits sur un registre distribué constituent des biens meubles pleinement appropriables."},
    {"num": 27, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Protection absolue contre l'occupation illicite (squat)", "nature": "Constitutionnel", "base": "Art. 17 DDHC — Expulsion 48h", "texte": (
        "L'introduction et le maintien dans l'immeuble d'autrui à l'aide de manœuvres, menaces, voies de fait ou contrainte constituent une voie de fait. "
        "Le propriétaire ou le titulaire du droit de jouissance obtient l'évacuation ou l'expulsion de l'occupant dans les conditions de l'article 29 du Code des procédures civiles d'exécution minimal. "
        "L'occupant entré dans les lieux en vertu d'un titre, même expiré ou résilié, relève des articles 28 et 30 à 32 du même code."
    )},
    {"num": 28, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Accession et bornage", "nature": "Souverain", "base": "Sécurité foncière", "texte": "La propriété du sol emporte la propriété du dessus et du dessous dans les limites légales. Tout propriétaire peut obliger son voisin au bornage de leurs propriétés contiguës à frais communs."},
    {"num": 29, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Usufruit, usage et habitation", "nature": "Souverain", "base": "Souplesse patrimoniale", "texte": "L'usufruit confère le droit de jouir des choses dont un autre a la propriété, à charge d'en conserver la substance. Les parties aménagent librement par convention la répartition des charges, travaux et pouvoirs de gestion entre usufruitier et nu-propriétaire."},
    {"num": 30, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Servitudes conventionnelles et passage", "nature": "Souverain", "base": "Liberté foncière", "texte": "Les propriétaires peuvent établir librement sur leurs fonds toutes servitudes utiles qui ne sont pas contraires à l'ordre public. Le propriétaire d'un fonds enclavé dispose d'un droit de passage suffisant contre indemnité proportionnée au dommage."},
    {"num": 31, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Indivision débloquée par la majorité des deux tiers", "nature": "Souverain", "base": "Fin des blocages perpétuels d'indivision", "texte": (
        "Nul ne peut être contraint à demeurer dans l'indivision. "
        "Les actes d'administration se prennent à la majorité simple des droits indivis ; "
        "la vente d'un bien indivis peut être décidée à la majorité des deux tiers des droits indivis après information des autres indivisaires, qui disposent d'un droit de préemption au même prix pendant un mois à compter de la notification du projet."
    )},
    {"num": 32, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Copropriété simplifiée et libre", "nature": "Souverain", "base": "Fin du carcan bureaucratique des copropriétés", "texte": (
        "Les copropriétaires fixent librement dans le règlement de copropriété les règles de majorité, la répartition des charges et le mode de gestion (syndic professionnel, coopératif ou bénévole). "
        "Les assemblées générales peuvent se tenir par voie électronique. "
        "Le syndicat des copropriétaires a la personnalité morale. "
        "À défaut de clause du règlement, l'article 46 du Code de la construction et de l'urbanisme minimal s'applique et les actes de disposition sur les parties communes sont décidés à la majorité des deux tiers des voix. "
        "Aucune majorité ne peut modifier sans son accord la destination ou la jouissance du lot d'un copropriétaire. "
        "La contestation d'une décision est portée devant le tribunal judiciaire dans les deux mois de sa notification. "
        "Les dispositions contraires de la loi n° 65-557 du 10 juillet 1965 cessent de s'appliquer."
    )},
    {"num": 33, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Troubles anormaux de voisinage et antériorité", "nature": "Souverain", "base": "Protection des activités préexistantes", "texte": "Celui qui cause à autrui un trouble excédant les inconvénients normaux du voisinage en doit réparation. Aucune responsabilité n'est encourue lorsque l'activité agricole, artisanale, industrielle ou culturelle préexistait à l'installation du plaignant et respecte les lois en vigueur."},
    {"num": 34, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Possession et prescription acquisitive", "nature": "Souverain", "base": "Consolidation des titres", "texte": "En fait de meubles, la possession de bonne foi vaut titre. Pour les immeubles, la propriété s'acquiert par une possession continue, paisible, publique et non équivoque de trente ans, réduite à dix ans pour le possesseur de bonne foi muni d'un juste titre."},
    {"num": 35, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Publicité foncière numérique ouverte", "nature": "Souverain", "base": "Transparence immobilière", "texte": "Tout transfert de propriété immobilière ou constitution de droit réel est inscrit dans un registre foncier national numérique consultable instantanément par voie électronique, rendant l'acte immédiatement opposable aux tiers."},
    {"num": 36, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Fiducie libérale ouverte aux particuliers", "nature": "Souverain", "base": "Équivalent français moderne du trust", "texte": "Toute personne physique ou morale peut transférer tout ou partie de ses biens, droits ou sûretés dans un patrimoine fiduciaire autonome géré par un fiduciaire agréé (avocat, notaire, établissement financier ou société de gestion) dans un but déterminé, y compris de gestion patrimoniale ou de transmission familiale. La fiducie est déclarée au registre des bénéficiaires effectifs et soumise aux obligations de lutte contre le blanchiment de capitaux et le financement du terrorisme du code monétaire et financier."},
    {"num": 37, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Propriété publique et biens sans maître", "nature": "Souverain", "base": "Articulation CG3P", "texte": (
        "Les biens des personnes publiques sont régis par le code général de la propriété des personnes publiques. "
        "Les biens sans maître reviennent à la commune de leur situation ou, si elle y renonce, à l'État, dans les conditions prévues à l'article 12 du Code général de la propriété des personnes publiques minimal."
    )},
    {"num": 38, "livre": "Livre II — Biens, propriété privée & indivision", "titre": "Respect des animaux en tant qu'êtres sensibles", "nature": "Souverain", "base": "Équilibre civil", "texte": "Les animaux sont des êtres vivants doués de sensibilité. Sous réserve des lois qui les protègent contre les sévices et la cruauté, ils demeurent soumis au régime juridique des biens."},
    {"num": 39, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Ouverture des successions et saisine immédiate", "nature": "Souverain", "base": "Continuité patrimoniale", "texte": "Les successions s'ouvrent par le décès au dernier domicile du défunt. Les héritiers désignés par la loi ou par testament sont saisis de plein droit des biens, droits et actions du défunt."},
    {"num": 40, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Dévolution légale supplétive ab intestat", "nature": "Souverain", "base": "Clarté en l'absence de testament", "texte": (
        "En l'absence de testament, la succession revient aux descendants, au conjoint survivant (qui recueille au choix l'usufruit du tout ou la pleine propriété du quart, et la totalité à défaut de descendants), puis aux père, mère et collatéraux privilégiés, puis aux autres ascendants et collatéraux jusqu'au sixième degré et, à défaut, à l'État."
    )},
    {"num": 41, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Liberté testamentaire étendue et réserve plancher d'un tiers", "nature": "Souverain", "base": "CC 2011-159 QPC — 2/3 de quotité disponible", "texte": (
        "Tout propriétaire dispose librement de son patrimoine par donation ou testament. "
        "En présence d'un ou plusieurs descendants, la réserve héréditaire globale est limitée au tiers de la succession, laissant deux tiers entièrement libres. "
        "Tout enfant mineur ou en situation de handicap dispose en outre d'une créance alimentaire prioritaire sur la succession. "
        "La libéralité qui excède la quotité disponible est réduite en valeur, à la demande d'un héritier réservataire formée dans les cinq ans de l'ouverture de la succession."
    )},
    {"num": 42, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Libre transmission d'entreprise par testament", "nature": "Souverain", "base": "Prévention du dépeçage des PME familiales", "texte": "Le chef d'entreprise peut attribuer librement l'intégralité des titres ou actifs professionnels à l'héritier ou au tiers repreneur de son choix, les éventuelles soultes dues au titre de la réserve de l'article 41 pouvant être étalées sur dix ans."},
    {"num": 43, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Indignité successorale", "nature": "Souverain", "base": "Moralité civile", "texte": "Est indigne de succéder celui qui a été condamné pour homicide, tentative d'homicide, violences graves ou abus de faiblesse à l'encontre du défunt."},
    {"num": 44, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Pacte successoral et renonciation anticipée libres", "nature": "Souverain", "base": "Souplesse de transmission", "texte": "Toute personne majeure peut conclure un pacte successoral avec ses héritiers présomptifs afin d'organiser à l'avance le partage de ses biens ou de consentir une renonciation anticipée à l'action en réduction, par acte authentique ou contresigné par avocat."},
    {"num": 45, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Option successorale et protection contre les dettes", "nature": "Souverain", "base": "Sécurité des héritiers", "texte": (
        "L'héritier peut accepter purement et simplement, accepter à concurrence de l'actif net sans jamais être tenu des dettes au-delà des biens recueillis, ou renoncer par simple déclaration numérique au registre des successions. "
        "En cas d'acceptation à concurrence de l'actif net, les créanciers de la succession déclarent leurs créances dans un délai de quinze mois à compter de la publication de la déclaration au registre ; "
        "à défaut, les créances non assorties de sûreté sur les biens de la succession sont éteintes à l'égard de celle-ci. "
        "L'héritier ne peut être contraint d'opter avant quatre mois. "
        "Passé ce délai, un créancier, un cohéritier ou un héritier de rang subséquent peut le sommer de prendre parti ; "
        "à défaut de réponse dans les deux mois, sauf prorogation par le juge, il est réputé acceptant pur et simple. "
        "L'héritier qui n'a pas opté dans les dix ans de l'ouverture de la succession est réputé renonçant."
    )},
    {"num": 46, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Donations simples, graduelles et résiduelles", "nature": "Souverain", "base": "Liberté de donner", "texte": (
        "La donation entre vifs transfère irrévocablement la propriété d'un bien au donataire qui l'accepte. "
        "Les donations-partages, donations avec réserve d'usufruit, donations graduelles et donations résiduelles sont pleinement licites. "
        "Sauf don manuel, la donation est constatée par écrit à peine de nullité ; "
        "celle d'un immeuble l'est par acte authentique."
    )},
    {"num": 47, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Testament olographe, authentique ou électronique certifié", "nature": "Souverain", "base": "Modernisation du testament", "texte": "Le testament peut être établi sous forme olographe (écrit, daté et signé de la main du testateur), par acte authentique ou par acte électronique muni d'une signature électronique qualifiée et horodaté au fichier central des dispositions de dernières volontés."},
    {"num": 48, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Assurance-vie et fiducie hors succession", "nature": "Souverain", "base": "Sécurité de l'épargne", "texte": "Les capitaux versés au bénéficiaire d'un contrat d'assurance-vie ou d'une fiducie-libéralité échappent aux règles du rapport et de la réduction successorale, sauf primes manifestement exagérées au regard du patrimoine global du souscripteur."},
    {"num": 49, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Successions européennes et certificat successoral (Règl. UE 650/2012)", "nature": "UE", "base": "Règl. (UE) n° 650/2012, art. 21, 22 & 62", "texte": "Conformément au règlement (UE) n° 650/2012, la succession internationale est régie par la loi de l'État de la résidence habituelle du défunt au moment du décès, sauf choix de la loi de sa nationalité formulé dans les conditions de l'article 22 de ce règlement. Le certificat successoral européen produit directement ses effets en France sans formalité supplémentaire."},
    {"num": 50, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Partage amiable rapide et règlement en six mois", "nature": "Souverain", "base": "Accélération des successions", "texte": "Le partage amiable s'effectue librement dans les formes convenues par les cohéritiers. En cas de désaccord persistant au-delà de six mois, le juge ordonne le partage ou la licitation dans un délai maximal de quatre mois."},
    {"num": 51, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Droit au logement du conjoint survivant", "nature": "Souverain", "base": "Protection conjugale", "texte": "Le conjoint survivant qui occupait effectivement le logement familial au décès dispose de plein droit d'un droit temporaire de jouissance gratuite d'un an, et d'un droit viager d'habitation sauf volonté contraire exprimée par testament."},
    {"num": 52, "livre": "Livre III — Successions, libéralités & liberté testamentaire", "titre": "Mandat à effet posthume", "nature": "Souverain", "base": "Continuité des affaires", "texte": "Toute personne peut désigner un mandataire à effet posthume chargé d'administrer tout ou partie de sa succession, notamment une entreprise ou un portefeuille d'actifs, pour le compte d'héritiers mineurs, vulnérables ou le temps du règlement."},
    {"num": 53, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Liberté contractuelle fondamentale", "nature": "Constitutionnel", "base": "Art. 4 DDHC — CC 2000-437 DC", "texte": "Chacun est libre de contracter ou de ne pas contracter, de choisir son cocontractant et de déterminer librement le contenu et la forme du contrat dans les seules limites de l'ordre public."},
    {"num": 54, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Formation du contrat et vices du consentement", "nature": "Souverain", "base": "Clarté contractuelle", "texte": (
        "Le contrat se forme par la rencontre d'une offre et d'une acceptation exprimant la volonté des parties de s'engager. "
        "Seuls l'erreur sur les qualités essentielles, le dol intentionnel ou la violence, y compris l'abus d'un état de dépendance en vue d'obtenir un avantage manifestement excessif, vicient le consentement et ouvrent droit à annulation. "
        "Est également nul le contrat conclu par une personne incapable ou dont l'objet est contraire à l'ordre public. "
        "L'annulation oblige à restitution."
    )},
    {"num": 55, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Consensualisme, écrit électronique et contrats intelligents", "nature": "Souverain", "base": "Zéro formalisme inutile", "texte": "Les contrats sont valablement conclus par le seul échange des consentements, quel qu'en soit le support. L'écrit électronique, la signature électronique qualifiée et l'exécution automatisée par contrat intelligent sur registre distribué ont la même force juridique que l'écrit papier."},
    {"num": 56, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Force obligatoire absolue du contrat", "nature": "Constitutionnel", "base": "Pacta sunt servanda — Art. 4 DDHC", "texte": "Les contrats légalement formés tiennent lieu de loi à ceux qui les ont faits. Ils ne peuvent être modifiés ou révoqués que du consentement mutuel des parties ou pour les causes que la loi autorise."},
    {"num": 57, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Exclusion de la révision judiciaire pour imprévision", "nature": "Souverain", "base": "Sécurité juridique — Fin de l'art. 1195 ancien", "texte": "Le juge ne peut réviser ni résilier un contrat en raison d'un changement de circonstances économiques, même imprévisible, sauf clause d'indexation, de renégociation ou de sortie expressément stipulée par les parties."},
    {"num": 58, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Exécution de bonne foi et interprétation littérale", "nature": "Souverain", "base": "Prévisibilité contractuelle", "texte": (
        "Les contrats doivent être exécutés de bonne foi ; "
        "ils obligent aussi aux suites que leur donnent l'usage ou la loi. "
        "Les clauses claires et précises ne s'interprètent pas ; "
        "le juge recherche la commune intention des parties sans jamais dénaturer les termes convenus."
    )},
    {"num": 59, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Effet relatif des contrats et stipulation pour autrui", "nature": "Souverain", "base": "Liberté des tiers", "texte": "Le contrat ne crée d'obligations qu'entre les parties. Les tiers ne peuvent ni demander l'exécution du contrat ni se voir contraints de l'exécuter, sous réserve de la stipulation pour autrui."},
    {"num": 60, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Sanctions de l'inexécution et résolution unilatérale", "nature": "Souverain", "base": "Efficacité économique", "texte": (
        "La partie envers laquelle l'engagement n'a pas été exécuté peut suspendre son exécution, poursuivre l'exécution forcée en nature sauf coût manifestement disproportionné, obtenir une réduction du prix, notifier la résolution unilatérale à ses risques et périls après mise en demeure, ou demander des dommages-intérêts. "
        "Le retard dans le paiement d'une somme d'argent ouvre droit, sans preuve d'un préjudice, à l'intérêt au taux légal à compter de la mise en demeure."
    )},
    {"num": 61, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Clauses pénales et clauses limitatives respectées", "nature": "Souverain", "base": "Respect de l'équilibre négocié", "texte": "Les clauses fixant forfaitairement l'indemnité due en cas d'inexécution ou limitant la responsabilité contractuelle s'appliquent pleinement entre parties, hors dol ou faute lourde, et sauf si elles privent de sa substance l'obligation essentielle du débiteur. Elles sont soumises à l'article 91."},
    {"num": 62, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Force majeure", "nature": "Souverain", "base": "Définition stricte", "texte": (
        "Il y a force majeure en matière contractuelle lorsqu'un événement échappant au contrôle du débiteur, qui ne pouvait être raisonnablement prévu lors de la conclusion du contrat et dont les effets ne peuvent être évités par des mesures appropriées, empêche l'exécution de son obligation. "
        "Si l'empêchement est temporaire, l'exécution est suspendue, à moins que le retard ne justifie la résolution ; "
        "s'il est définitif, le contrat est résolu de plein droit et les parties sont libérées."
    )},
    {"num": 63, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Cession de créance, cession de contrat et paiement", "nature": "Souverain", "base": "Circulation fluide des créances", "texte": (
        "Toute créance peut être librement cédée par simple écrit, opposable au débiteur dès sa notification. "
        "La cession d'une dette ou d'un contrat requiert un écrit et l'accord, donné au besoin par avance, du créancier ou du cocontractant. "
        "Le paiement libère le débiteur ; "
        "la compensation entre dettes réciproques liquides et exigibles s'opère de plein droit. "
        "Le juge peut, compte tenu de la situation du débiteur et des besoins du créancier, reporter ou échelonner le paiement des sommes dues, autres qu'alimentaires, dans la limite de deux ans. "
        "Sa décision suspend les procédures d'exécution engagées et les majorations de retard. "
        "Toute clause contraire est réputée non écrite."
    )},
    {"num": 64, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Preuve libre et charge de la preuve", "nature": "Souverain", "base": "Modernisation probatoire", "texte": "Celui qui réclame l'exécution d'une obligation doit la prouver. La preuve est libre en matière commerciale et jusqu'à dix mille euros en matière civile ; au-delà, un écrit papier ou électronique est requis sauf commencement de preuve par écrit ou impossibilité morale."},
    {"num": 65, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Contrats internationaux et liberté de choix (Règl. Rome I)", "nature": "UE", "base": "Règl. (CE) n° 593/2008 (Rome I), art. 1er & 3", "texte": "Conformément au règlement (CE) n° 593/2008 relatif à la loi applicable aux obligations contractuelles, le contrat international est régi par la loi choisie par les parties en vertu du principe de liberté de choix, dans les limites prévues par ce règlement, notamment en faveur des consommateurs et des travailleurs et au titre des lois de police. Les obligations non contractuelles sont régies par le règlement (CE) n° 864/2007."},
    {"num": 66, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Vente et transfert immédiat de propriété", "nature": "Souverain", "base": "Simplicité de la vente", "texte": "La vente est parfaite dès l'accord sur la chose et sur le prix ; la propriété est acquise de droit à l'acheteur sauf clause de réserve de propriété. Le vendeur garantit la délivrance conforme et l'absence de vices cachés. Entre professionnels, cette garantie peut être exclue ou limitée par une clause licite, sauf vices connus du vendeur."},
    {"num": 67, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Mandat, entreprise, prêt et dépôt", "nature": "Souverain", "base": "Contrats spéciaux unifiés", "texte": "Les contrats de mandat, de prestation de services, de prêt, de dépôt et de transaction sont librement aménagés par les parties quant à leur durée, leur rémunération et leurs modalités de résiliation."},
    {"num": 68, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Transaction et arbitrage civil", "nature": "Souverain", "base": "Règlement amiable privilégié", "texte": (
        "La transaction par laquelle les parties terminent une contestation née ou préviennent une contestation à naître a, entre elles, l'autorité de la chose jugée en dernier ressort. "
        "Les parties peuvent compromettre par clause d'arbitrage en toutes matières patrimoniales disponibles. "
        "Les personnes publiques ne peuvent compromettre que si la loi les y autorise."
    )},
    {"num": 69, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Responsabilité civile pour faute prouvée", "nature": "Constitutionnel", "base": "Art. 4 DDHC — CC 82-144 DC", "texte": "Tout fait quelconque de l'homme qui cause à autrui un dommage oblige celui par la faute duquel il est arrivé à le réparer intégralement, à condition que la victime établisse la faute, le dommage certain et le lien de causalité direct."},
    {"num": 70, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Responsabilité du fait des choses et des personnes", "nature": "Souverain", "base": "Responsabilité ciblée", "texte": (
        "On est responsable du dommage causé par les choses que l'on a sous sa garde lorsqu'elles ont joué un rôle actif et anormal, ainsi que du dommage causé par ses préposés dans l'exercice de leurs fonctions. "
        "Les parents qui exercent l'autorité parentale sont solidairement responsables, de plein droit, du dommage causé par leur enfant mineur, sauf s'il a été confié à un tiers par une décision administrative ou judiciaire."
    )},
    {"num": 71, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Responsabilité du fait des produits défectueux", "nature": "Souverain", "base": "Socle sécurité produits", "texte": (
        "Le producteur est responsable du dommage causé par un défaut de sécurité de son produit, sauf exonération pour risque de développement scientifique et technique non décelable lors de la mise en circulation. "
        "Cette responsabilité est de plein droit et ne peut être exclue par contrat. "
        "Les articles 5 à 17 de la directive (UE) 2024/2853 s'appliquent comme dispositions du présent code, notamment pour la définition du défaut, les opérateurs responsables, la preuve et, par dérogation à l'article 75, la prescription de trois ans et l'extinction de la responsabilité au bout de dix ans, ou de vingt-cinq ans pour les lésions corporelles d'apparition tardive. "
        "Les produits mis sur le marché ou en service jusqu'au 9 décembre 2026 demeurent régis par les dispositions antérieures."
    )},
    {"num": 72, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Réparation intégrale sans enrichissement ni peine privée", "nature": "Souverain", "base": "Équilibre indemnitaire", "texte": (
        "La réparation civile couvre intégralement le préjudice corporel, matériel et moral prouvé, sans perte ni profit pour la victime. "
        "La faute de la victime réduit son droit à réparation à proportion de sa contribution au dommage. "
        "Le responsable d'un préjudice écologique, consistant en une atteinte non négligeable aux éléments ou aux fonctions des écosystèmes ou aux bénéfices collectifs tirés de l'environnement, est tenu de le réparer, par priorité en nature et, à défaut, par des dommages-intérêts affectés à la réparation de l'environnement. "
        "L'action, qui se prescrit par dix ans à compter de la connaissance du préjudice, est ouverte à l'État, à l'Office français de la biodiversité, aux collectivités territoriales concernées et aux associations de protection de l'environnement agréées ou déclarées depuis cinq ans ; "
        "le juge peut aussi prescrire les mesures propres à prévenir ou faire cesser le dommage."
    )},
    {"num": 73, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Enrichissement injustifié et gestion d'affaires", "nature": "Souverain", "base": "Quasi-contrats clairs", "texte": "Celui qui s'enrichit sans cause légitime aux dépens d'autrui ou reçoit par erreur ce qui ne lui est pas dû doit restitution. Celui qui gère utilement et spontanément l'affaire d'autrui a droit au remboursement de ses dépenses utiles."},
    {"num": 74, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Sociétés civiles et indivisions contractuelles", "nature": "Souverain", "base": "Liberté statutaire SCI", "texte": (
        "Les associés d'une société civile déterminent librement dans les statuts l'objet, le capital, la gérance, les droits de vote et les règles de cession des parts, sans autre formalité que l'immatriculation électronique unique. "
        "À l'égard des tiers, les associés répondent indéfiniment des dettes sociales, à proportion de leur part dans le capital, après vaine poursuite de la société. "
        "Est réputée non écrite la clause qui attribue à un associé la totalité du profit, l'exonère de toute perte, l'exclut de tout profit ou lui impose toutes les pertes."
    )},
    {"num": 75, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Prescription civile unifiée à cinq ans", "nature": "Souverain", "base": "Sécurité juridique", "texte": (
        "Les actions personnelles ou mobilières se prescrivent par cinq ans à compter du jour où le titulaire du droit a connu ou aurait dû connaître les faits lui permettant de l'exercer, avec un délai butoir de vingt ans. "
        "Les actions réelles immobilières se prescrivent par trente ans et le dommage corporel par dix ans après consolidation. "
        "La prescription est interrompue par la demande en justice, même en référé, jusqu'à l'extinction de l'instance, par un acte d'exécution forcée et par la reconnaissance que le débiteur fait du droit du créancier ; "
        "un nouveau délai de même durée court alors. "
        "Elle est suspendue contre celui qui est dans l'impossibilité d'agir par suite d'un empêchement résultant de la loi, de la convention ou de la force majeure, pendant une médiation ou une conciliation convenue après la naissance du litige, entre époux ou partenaires liés par un pacte civil de solidarité, et à l'égard des mineurs non émancipés et des majeurs en tutelle. "
        "La loi qui allonge un délai de prescription est sans effet sur une prescription acquise ; "
        "celle qui le réduit fait courir le nouveau délai à compter de son entrée en vigueur, sans que la durée totale excède celle de la loi antérieure."
    )},
    {"num": 76, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Aménagement conventionnel de la prescription", "nature": "Souverain", "base": "Liberté des affaires", "texte": "Les parties peuvent librement abréger ou allonger par contrat la durée de la prescription civile entre un an et dix ans, sauf en matière de dommage corporel et de droits indisponibles."},
    {"num": 77, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Liberté totale des baux civils et d'habitation", "nature": "Souverain", "base": "Relance du marché locatif — Fin encadrement loyers", "texte": (
        "Le bailleur et le locataire fixent librement le loyer, le dépôt de garantie, la durée, l'indexation et les modalités de renouvellement du bail d'habitation ou professionnel. "
        "Tout encadrement administratif des loyers est prohibé. "
        "À défaut de stipulation, le bail d'habitation est soumis au régime supplétif de l'article 43 du Code de la construction et de l'urbanisme minimal."
    )},
    {"num": 78, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Obligations réciproques du bailleur et du locataire", "nature": "Souverain", "base": "Équilibre locatif", "texte": (
        "Le bailleur délivre un logement décent au sens de l'article 42 du Code de la construction et de l'urbanisme minimal et en assure la jouissance paisible. "
        "Le locataire paie le loyer aux termes convenus, entretient les lieux et répond des dégradations imputables à son fait."
    )},
    {"num": 79, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Résiliation rapide en cas d'impayé de loyer", "nature": "Souverain", "base": "Sécurisation des bailleurs", "texte": (
        "À défaut de paiement de sommes représentant deux mois de loyer ou de charges, après commandement resté infructueux pendant trente jours, la clause résolutoire acquiert plein effet. "
        "Le juge statue en référé sous trente jours ; "
        "il peut, au vu de la situation de l'occupant de bonne foi, accorder, par dérogation à l'article 63, un délai de paiement n'excédant pas trois mois, qui suspend les effets de la clause. "
        "L'expulsion et le concours de la force publique sont régis par les articles 4, 5, 28 et 30 à 32 du Code des procédures civiles d'exécution minimal."
    )},
    {"num": 80, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Cautionnement simplifié et proportionné", "nature": "Souverain", "base": "Fin du formalisme manuscrit piégeux", "texte": "Le cautionnement est constaté par un écrit papier ou électronique exprimant clairement la nature et le montant maximal de l'engagement. La mention manuscrite sacramentelle est abrogée. Le cautionnement manifestement disproportionné aux biens et revenus d'une caution personne physique est réduit à la mesure de ses facultés."},
    {"num": 81, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Sûretés mobilières unifiées (gage, nantissement, propriété-sûreté)", "nature": "Souverain", "base": "Modernisation du crédit", "texte": "Tout bien meuble corporel, créance, stock ou actif numérique peut être affecté en garantie d'une obligation par simple convention électronique inscrite au registre national unique des sûretés. La réalisation amiable ou par pacte commissoire s'opère librement à valeur d'expert ou de marché. Le pacte commissoire est sans effet lorsque le constituant est un consommateur."},
    {"num": 82, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Hypothèque simplifiée et rechargeable", "nature": "Souverain", "base": "Coût réduit du crédit immobilier", "texte": "L'hypothèque conventionnelle est constituée par acte authentique ou acte électronique certifié et inscrite au registre foncier numérique. Elle peut être rechargée pour garantir de nouvelles créances sans frais de mainlevée ni de nouvelle inscription."},
    {"num": 83, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Registre national numérique unique des sûretés", "nature": "Souverain", "base": "Transparence du crédit", "texte": "Un registre national unique, interopérable et accessible en données ouvertes recense toutes les sûretés mobilières sans dépossession et les privilèges légaux, déterminant immédiatement leur rang d'opposabilité."},
    {"num": 84, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Privilèges légaux limités", "nature": "Souverain", "base": "Égalité des créanciers", "texte": (
        "Sous réserve des privilèges et garanties des créances salariales prévus par le code du travail et des règles des procédures collectives du code de commerce, les privilèges généraux de l'État et des organismes sociaux ne priment pas les sûretés réelles régulièrement publiées antérieurement. "
        "Les biens présents et à venir du débiteur sont le gage commun de ses créanciers ; "
        "à défaut de cause légitime de préférence, le prix s'en distribue entre eux à proportion de leurs créances."
    )},
    {"num": 85, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Droit international privé civil", "nature": "Souverain", "base": "Clarté transfrontalière", "texte": (
        "Sous réserve des règlements européens directement applicables, l'état et la capacité des personnes sont régis par leur loi nationale ou, pour les réfugiés et les apatrides, par la loi de leur domicile, les biens par la loi de leur situation, et les faits juridiques par la loi du lieu du dommage."
    )},
    {"num": 86, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Ordre public international", "nature": "Constitutionnel", "base": "Valeurs constitutionnelles", "texte": "L'application d'une loi étrangère est écartée lorsqu'elle est manifestement incompatible avec l'ordre public international français, notamment l'égalité entre les femmes et les hommes, la prohibition de la polygamie, de la répudiation unilatérale et des mariages forcés."},
    {"num": 87, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Protection intégrale des situations et contrats en cours", "nature": "Constitutionnel", "base": "Art. 2 & 16 DDHC", "texte": (
        "Les contrats conclus, les régimes matrimoniaux des époux mariés et les successions ouvertes antérieurement à l'entrée en vigueur du présent code et, dans la limite prévue à l'article 92, les baux signés avant cette date demeurent régis par la loi ancienne, sauf accord exprès des parties pour se soumettre immédiatement au présent code."
    )},
    {"num": 88, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Open data de la jurisprudence civile", "nature": "Souverain", "base": "Prévisibilité juridique", "texte": "Les décisions civiles des juridictions judiciaires sont mises gratuitement à la disposition du public dans les conditions prévues à l'article 6 du Code de l'organisation judiciaire minimal."},
    {"num": 89, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Abrogation de l'ancien Code civil", "nature": "Souverain", "base": "Abrogation intégrale (2 900 articles)", "texte": "L'ancien Code civil ainsi que les lois non codifiées sur l'encadrement des loyers et les baux civils contraires au présent code, sont abrogés à la date d'entrée en vigueur du présent code. Les dispositions légales et réglementaires faisant référence aux articles abrogés s'entendent comme visant les articles correspondants du présent code, selon la table de concordance prévue à l'article 92."},
    {"num": 90, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Entrée en vigueur et sobriété réglementaire", "nature": "Souverain", "base": "Simplicité durable", "texte": (
        "Le présent code entre en vigueur six mois après sa promulgation. "
        "Les articles 6, 35, 47, 81, 82 et 83, ainsi que les formalités numériques prévues aux articles 7, 9, 12, 13, 15, 22, 30 et 45, entrent en vigueur à la date d'ouverture des registres numériques fixée par décret en Conseil d'État, et au plus tard vingt-quatre mois après la promulgation. "
        "Jusqu'à cette date, par dérogation à l'article 89, les dispositions antérieures ayant le même objet et les registres existants demeurent applicables."
    )},
    {"num": 91, "livre": "Livre IV — Contrats, obligations & responsabilité civile", "titre": "Protection impérative du consommateur", "nature": "UE", "base": "V2.0 Red/Blue Team", "texte": (
        "Les dispositions du présent code s'appliquent sans préjudice des règles impératives du code de la consommation. "
        "Ces règles transposent notamment les directives 93/13/CEE, 2011/83/UE, (UE) 2019/770 et (UE) 2019/771 et portent sur les clauses abusives, relevées d'office par le juge, et sur la garantie légale de conformité. "
        "La responsabilité du fait des produits défectueux est régie par l'article 71. "
        "Aucune clause ne peut y déroger au détriment du consommateur."
    )},
    {"num": 92, "livre": "Livre V — Baux libres, sûretés modernes & dispositions finales", "titre": "Concordance et transition", "nature": "Souverain", "base": "V2.0 Red/Blue Team", "texte": "Une table de concordance entre les articles abrogés et ceux du présent code est annexée à la loi de promulgation et publiée en données ouvertes. Les baux en cours demeurent régis par la loi ancienne jusqu'à leur prochain renouvellement ou tacite reconduction."},
]
