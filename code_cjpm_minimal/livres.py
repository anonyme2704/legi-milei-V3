# -*- coding: utf-8 -*-
"""Code de la justice pénale des mineurs minimal — 45 articles répartis en 4 Livres."""
from __future__ import annotations

ARTICLES: list[dict] = [
    # === LIVRE I : PRINCIPES, RESPONSABILITE PENALE & JURIDICTIONS SPECIALISEES (Art. 1 à 10) ===
    {
        "num": 1,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Finalité protectrice, éducative et répressive",
        "nature": "Constitutionnel",
        "base": "PFRLR Justice des mineurs (CC 2002-461 DC)",
        "texte": "La justice pénale des mineurs a pour objet de protéger la société, de réparer le préjudice des victimes et de rechercher le relèvement éducatif et moral des mineurs délinquants par des mesures et sanctions adaptées à leur âge, à leur personnalité et à la gravité des faits.",
    },
    {
        "num": 2,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Seuil de discernement pénal à treize ans",
        "nature": "Souverain",
        "base": "Clarification du seuil de responsabilité pénale",
        "texte": "Les mineurs de moins de treize ans sont présumés ne pas être capables de discernement. Est capable de discernement le mineur qui a compris et voulu son acte et qui est apte à comprendre le sens de la procédure pénale dont il fait l'objet. Cette présomption simple ne peut être renversée que par décision motivée du juge des enfants ou de la juridiction de jugement, au vu des éléments de l'enquête et du recueil de personnalité, la charge de la preuve incombant au ministère public. À compter de treize ans révolus, le mineur est présumé capable de discernement.",
    },
    {
        "num": 3,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Mesures éducatives applicables de dix à treize ans",
        "nature": "Souverain",
        "base": "Fin de l'angle mort judiciaire 10-13 ans",
        "texte": (
            "Le mineur âgé de dix à treize ans dont le discernement a été établi conformément à l'article 2 et qui a commis un crime, des violences ayant entraîné une incapacité totale de travail supérieure à huit jours, un trafic de stupéfiants ou des dégradations réitérées ne peut faire l'objet que de mesures éducatives. "
            "Le juge des enfants peut ordonner, par décision motivée au regard de la nécessité et de la proportionnalité, une mesure éducative judiciaire comportant réparation, interdiction de paraître ou interdiction d'aller et venir entre vingt-deux heures et six heures, pour une durée maximale d'un an, ou un placement en établissement éducatif non fermé pour une durée maximale de six mois renouvelable une fois. "
            "Hors la retenue prévue à l'article 13, aucune mesure privative de liberté ni placement en centre éducatif fermé ne peut être prononcé avant treize ans."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Principe d'atténuation de la peine et exceptions dès seize ans",
        "nature": "Constitutionnel",
        "base": "PFRLR CC 2002-461 DC — Fermeté encadrée",
        "texte": (
            "La responsabilité pénale des mineurs fait l'objet d'une atténuation en fonction de l'âge : "
            "la peine privative de liberté encourue est réduite de moitié pour les mineurs de treize à dix-huit ans ; "
            "la réclusion criminelle à perpétuité est ramenée à vingt ans. "
            "L'amende ne peut excéder la moitié de l'amende encourue ni 7 500 euros. "
            "Pour les mineurs de plus de seize ans, cette atténuation est susceptible d'être écartée dans les conditions de l'article 21."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Détermination de l'âge et fraude à la minorité",
        "nature": "Souverain",
        "base": "Lutte contre la fraude à la minorité",
        "texte": (
            "La minorité s'apprécie au jour des faits. "
            "En cas de doute sérieux sur l'âge d'une personne se déclarant mineure, le procureur ou le juge peut ordonner tout examen d'état civil et vérification biométrique européenne ; "
            "les examens radiologiques osseux ne peuvent être ordonnés qu'en l'absence de documents d'identité valables et lorsque l'âge allégué n'est pas vraisemblable, sur décision de l'autorité judiciaire et avec le consentement de l'intéressé, dans les conditions de l'article 21 du Code civil minimal. "
            "Leurs conclusions précisent la marge d'erreur et ne peuvent à elles seules établir la majorité ; "
            "le doute profite à l'intéressé. "
            "Le refus de s'y soumettre ne peut à lui seul fonder la majorité."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Droits des victimes devant la justice des mineurs",
        "nature": "UE",
        "base": "Dir. 2012/29/UE — Protection des victimes",
        "texte": "Toute victime d'une infraction commise par un mineur bénéficie du droit de se constituer partie civile, d'être informée de la date d'audience et des décisions rendues, et d'obtenir une indemnisation rapide mise à la charge solidaire du mineur et de ses représentants légaux dans les conditions de l'article 29.",
    },
    {
        "num": 7,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Juridictions spécialisées pour les mineurs",
        "nature": "Constitutionnel",
        "base": "PFRLR CC 2002-461 DC — Spécialisation",
        "texte": "Les mineurs sont jugés exclusivement par des juridictions spécialisées : le juge des enfants pour les contraventions de cinquième classe et les délits simples, le tribunal pour enfants pour les délits graves, la récidive et les crimes commis par les moins de seize ans, et la cour d'assises des mineurs pour les crimes commis par les mineurs de seize à dix-huit ans. Le juge des enfants qui a renvoyé l'affaire devant le tribunal pour enfants ou instruit celle-ci ne peut présider cette juridiction.",
    },
    {
        "num": 8,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Composition du tribunal pour enfants et de la cour d'assises",
        "nature": "Souverain",
        "base": "Simplification organique",
        "texte": (
            (
                "Le tribunal pour enfants est présidé par un juge des enfants assisté de deux assesseurs désignés dans les conditions législatives maintenues par l'article 44 du Code de l'organisation judiciaire minimal et récusables dans les conditions de l'article 10 du même code. "
                "La cour d'assises des mineurs comprend trois magistrats professionnels dont au moins deux juges des enfants et six jurés, ou neuf en appel ; "
                "elle statue sans jurés pour les crimes mentionnés à l'article 60 du Code de procédure pénale minimal."
            )
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Publicité restreinte et protection de l'identité",
        "nature": "Constitutionnel",
        "base": "Protection du mineur — CEDH",
        "texte": "Les audiences des juridictions pour mineurs se tiennent en publicité restreinte. La diffusion de l'identité ou de l'image d'un mineur poursuivi est interdite. Seules des données agrégées, ne permettant aucune réidentification directe ou indirecte, peuvent être publiées.",
    },
    {
        "num": 10,
        "livre": "Livre I — Principes, responsabilité pénale & juridictions spécialisées",
        "titre": "Articulation avec le Code pénal et la procédure pénale",
        "nature": "Souverain",
        "base": "Unité du bloc pénal",
        "texte": (
            "Sous réserve des règles propres au présent code, le code pénal, le code de procédure pénale et le code pénitentiaire, dans leur rédaction en vigueur, s'appliquent aux mineurs. Toutefois, aucun mineur ne peut être poursuivi par citation directe, par comparution immédiate ou différée, ni par comparution sur reconnaissance préalable de culpabilité ; l'article 18 est seul applicable à sa comparution rapide. Les mesures d'assistance éducative demeurent régies par l'article 16 du Code civil minimal."
        ),
    },

    # === LIVRE II : ENQUETE, GARANTIES UE 2016/800 & JUGEMENT RAPIDE (Art. 11 à 19) ===
    {
        "num": 11,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Droit à l'information du mineur et des parents",
        "nature": "UE",
        "base": "Dir. (UE) 2016/800, art. 4 & 5",
        "texte": (
            "Conformément à la directive (UE) 2016/800, tout mineur suspecté ou poursuivi ainsi que le titulaire de la responsabilité parentale sont immédiatement informés, dans un langage simple et accessible, des faits reprochés, du droit au silence, du droit à l'assistance d'un avocat et des garanties procédurales applicables. "
            "Le mineur a le droit d'être accompagné du titulaire de la responsabilité parentale, ou à défaut d'un adulte approprié désigné par le juge, durant les audiences et, sauf intérêt contraire de l'enfant ou atteinte à la procédure, lors des auditions. "
            "Il comparaît en personne à son procès ; "
            "en cas d'absence, il bénéficie d'un nouveau procès dans les conditions de l'article 70 du Code de procédure pénale minimal."
        ),
    },
    {
        "num": 12,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Assistance obligatoire d'un avocat dès la première audition",
        "nature": "UE",
        "base": "Dir. (UE) 2016/800, art. 6 — Art. 16 DDHC",
        "texte": "En application de la directive (UE) 2016/800, tout mineur entendu comme suspect, placé en retenue ou en garde à vue, ou poursuivi devant une juridiction bénéficie obligatoirement de l'assistance d'un avocat dès la première audition. Lorsque le mineur ou ses représentants légaux n'ont pas choisi d'avocat, le procureur de la République, le juge des enfants ou la juridiction saisie demande sans délai au bâtonnier la désignation d'office d'un avocat. Tout acte d'audition, de mise en examen ou de jugement accompli en méconnaissance de cette assistance obligatoire est entaché de nullité.",
    },
    {
        "num": 13,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Retenue et garde à vue du mineur",
        "nature": "UE",
        "base": "Dir. (UE) 2016/800, art. 4 à 9",
        "texte": (
            "Le mineur de treize ans et plus peut être placé en garde à vue pour vingt-quatre heures, renouvelable une fois sur autorisation du parquet pour les infractions punies d'au moins cinq ans d'emprisonnement. "
            "Conformément à la directive (UE) 2016/800, les auditions de tout mineur suspect, y compris hors garde à vue lorsque l'infraction est punie d'emprisonnement, font l'objet d'un enregistrement audiovisuel. "
            "Un examen médical est de droit et le titulaire de la responsabilité parentale ainsi que l'avocat sont avisés sans délai. "
            "Le mineur de dix à treize ans soupçonné, sur indices graves ou concordants, d'un crime ou d'un délit puni d'au moins cinq ans d'emprisonnement peut, à titre exceptionnel, être retenu par un officier de police judiciaire avec l'accord préalable et sous le contrôle d'un magistrat, pour le temps strictement nécessaire à son audition et à sa remise à ses représentants légaux, sans excéder douze heures ; "
            "les droits prévus au présent article et à l'article 12 lui sont applicables."
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Évaluation individuelle et contrôle de la privation de liberté",
        "nature": "UE",
        "base": "Dir. (UE) 2016/800, art. 7, 10 & 11",
        "texte": "Avant l'engagement des poursuites devant la juridiction de jugement, et au plus tard avant le prononcé de la sanction, le mineur fait l'objet d'une évaluation individuelle de sa situation familiale, scolaire, sanitaire et personnelle, actualisée en cas de changement significatif. Conformément à la directive (UE) 2016/800, toute privation de liberté avant jugement est une mesure de dernier recours, décidée par un juge pour la durée la plus brève possible et réexaminée d'office au moins tous les mois.",
    },
    {
        "num": 15,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Contrôle judiciaire strict et couvre-feu immédiat",
        "nature": "Souverain",
        "base": "Neutralisation préventive",
        "texte": "Dès la mise en cause, le juge peut placer le mineur sous contrôle judiciaire strict comportant interdiction de sortie nocturne entre vingt et une heures et six heures, interdiction de paraître sur le lieu des faits ou dans un quartier désigné, obligation de scolarité ou de formation. En cas de manquement, le juge des enfants ou le juge des libertés et de la détention, saisi sans délai, peut, après débat contradictoire en présence de l'avocat, ordonner le placement en centre éducatif fermé du mineur d'au moins treize ans pour une durée de six mois au plus, renouvelable une fois par décision motivée.",
    },
    {
        "num": 16,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Réponse pénale immédiate sous quinze à trente jours",
        "nature": "Souverain",
        "base": "Fin de la lenteur et des dossiers empilés",
        "texte": "Tout mineur interpellé pour un délit est convoqué devant le juge des enfants ou le tribunal pour enfants dans un délai maximal de trente jours, ramené à quinze jours en cas de flagrance ou de récidive. Aucun mineur ne peut faire l'objet de plus de deux rappels à la loi ou alternatives sans poursuite judiciaire. Le dépassement de ces délais n'entache pas la régularité de la procédure.",
    },
    {
        "num": 17,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Audience unique de jugement (fin de la césure obligatoire)",
        "nature": "Souverain",
        "base": "Suppression de la césure systématique de 6-9 mois",
        "texte": "La juridiction pour mineurs statue en audience unique sur la culpabilité et sur la sanction dès lors que les éléments de personnalité sont suffisants. La césure avec mise à l'épreuve éducative demeure facultative pour les primo-délinquants n'ayant pas commis de violences graves ; l'audience sur la sanction se tient alors au plus tard six mois après la décision sur la culpabilité.",
    },
    {
        "num": 18,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Comparution rapide des mineurs de seize ans et plus",
        "nature": "Souverain",
        "base": "Comparution immédiate adaptée aux mineurs",
        "texte": "Le mineur âgé d'au moins seize ans interpellé en flagrant délit ou en état de récidive pour des violences, un port d'arme, des dégradations graves ou un trafic de stupéfiants peut être déféré devant le tribunal pour enfants dans un délai de soixante-douze heures, avec assistance obligatoire d'un avocat et recueil socio-éducatif immédiat.",
    },
    {
        "num": 19,
        "livre": "Livre II — Enquête, garanties UE 2016/800 & jugement rapide",
        "titre": "Nullités procédurales subordonnées à un grief prouvé",
        "nature": "Souverain",
        "base": "Circonscription stricte des vices de forme",
        "texte": "Hors la violation des garanties essentielles de la directive (UE) 2016/800 relatives à l'assistance de l'avocat, à l'information des droits, à l'avis au titulaire de la responsabilité parentale, à l'examen médical, à l'enregistrement audiovisuel, à l'évaluation individuelle et à la séparation des adultes, dont la méconnaissance entraîne de plein droit la nullité des actes accomplis, aucune nullité de procédure ne peut être prononcée si l'irrégularité n'a pas porté une atteinte concrète et démontrée aux droits de la défense du mineur.",
    },

    # === LIVRE III : SANCTIONS FERMES, CEF, DETENTION & PARENTS DEFAILLANTS (Art. 20 à 35) ===
    {
        "num": 20,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Échelle claire des mesures éducatives et des peines",
        "nature": "Souverain",
        "base": "Lisibilité et progressivité ferme",
        "texte": "La juridiction prononce, selon l'âge, la gravité des faits et les antécédents : une mesure éducative judiciaire assortie d'obligations strictes, un stage de citoyenneté ou de réparation, un travail d'intérêt général dès seize ans, un placement en centre éducatif fermé, une amende, ou une peine d'emprisonnement ferme ou assortie d'un sursis probatoire.",
    },
    {
        "num": 21,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Écartement de l'excuse de minorité dès seize ans",
        "nature": "Constitutionnel",
        "base": "Fermeté constitutionnelle (CC 2002-461 DC)",
        "texte": (
            "Pour le mineur âgé de seize ans révolus au moment des faits, la juridiction peut, par décision spécialement motivée au regard des circonstances de l'infraction, de la personnalité du mineur et de sa situation, écarter l'atténuation de peine lorsqu'il est déclaré coupable d'un crime, d'une atteinte volontaire à l'intégrité physique punie d'au moins cinq ans d'emprisonnement, d'un délit commis en bande organisée ou prévu à l'article 33 du Code pénal minimal, d'un port d'arme de catégorie A ou B, ou d'un délit commis en état de récidive légale. "
            "Le tribunal pour enfants statue en formation collégiale."
        ),
    },
    {
        "num": 22,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Peines minimales en cas de récidive des mineurs de seize ans et plus",
        "nature": "Constitutionnel",
        "base": "CC 2007-554 DC — Individualisation préservée",
        "texte": "Lorsqu'un mineur âgé de seize ans révolus commet, en état de récidive légale, un crime ou l'un des délits mentionnés à l'article 21, la peine d'emprisonnement ne peut être inférieure au tiers de la peine encourue après application, le cas échéant, de l'atténuation. La juridiction peut prononcer une peine inférieure ou une peine autre que l'emprisonnement par décision spécialement motivée en considération des circonstances de l'infraction, de la personnalité de l'auteur ou des garanties d'insertion ou de réinsertion qu'il présente.",
    },
    {
        "num": 23,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Interdictions de paraître, confiscation et réparation",
        "nature": "Souverain",
        "base": "Frapper les réseaux et réparer",
        "texte": (
            "Toute condamnation pour trafic, violences urbaines ou dégradations s'accompagne, sauf décision spécialement motivée au regard des circonstances et de la situation du mineur, de la confiscation des téléphones, véhicules, espèces et avoirs utilisés ou tirés de l'infraction, ainsi que d'une interdiction de paraître dans la commune ou le quartier des faits pour une durée pouvant atteindre trois ans. "
            "L'interdiction de paraître ne peut faire obstacle à l'accès du mineur à son domicile, à sa scolarité ou à ses soins."
        ),
    },
    {
        "num": 24,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Détention provisoire encadrée des mineurs",
        "nature": "UE",
        "base": "Dir. (UE) 2016/800, art. 10 & 11",
        "texte": "Conformément à la directive (UE) 2016/800, la privation de liberté provisoire d'un mineur est ordonnée par le juge des libertés et de la détention lorsque le contrôle judiciaire ou le placement en centre éducatif fermé est insuffisant ou a été violé, pour les crimes dès treize ans et pour les délits punis d'au moins trois ans d'emprisonnement dès seize ans. Elle ne peut excéder six mois en matière délictuelle et un an en matière criminelle, prolongeable une fois pour une même durée par décision motivée. Elle s'exerce dans les conditions de dernier recours et de réexamen périodique, d'office ou à la demande du mineur ou de son avocat, prévues à l'article 14. Les détentions provisoires régulièrement ordonnées avant l'entrée en vigueur du présent code se poursuivent jusqu'à l'échéance du titre en cours ; toute prolongation postérieure est soumise aux conditions, plafonds de durée et réexamens périodiques du présent article, sans que la durée totale déjà exécutée puisse excéder les maxima les plus favorables au mineur.",
    },
    {
        "num": 25,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Séparation stricte des mineurs et des adultes en détention",
        "nature": "UE",
        "base": "Dir. (UE) 2016/800, art. 12",
        "texte": "Conformément à la directive (UE) 2016/800, les mineurs privés de liberté sont détenus séparément des adultes, dans des établissements pénitentiaires spécialisés pour mineurs ou des quartiers strictement isolés. Les jeunes devenus majeurs en cours d'incarcération peuvent être transférés immédiatement en détention pour adultes.",
    },
    {
        "num": 26,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Centres éducatifs fermés (CEF) à discipline stricte",
        "nature": "Souverain",
        "base": "Rupture ferme avec la délinquance",
        "texte": "Les centres éducatifs fermés accueillent les mineurs récidivistes ou auteurs de faits graves dans un cadre disciplinaire strict : éloignement géographique du quartier d'origine, port d'une tenue uniforme, interdiction des téléphones personnels, lever et activités encadrés, enseignement obligatoire et apprentissage d'un métier.",
    },
    {
        "num": 27,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Manquements en centre éducatif fermé",
        "nature": "Souverain",
        "base": "Crédibilité du placement fermé",
        "texte": "Toute fugue, violence contre le personnel ou violation grave du règlement d'un centre éducatif fermé entraîne la saisine immédiate du juge, qui peut, après débat contradictoire en présence de l'avocat et par décision motivée au regard de la gravité du manquement, révoquer le placement et ordonner, dans les conditions de l'article 24, la détention provisoire ou la mise à exécution de l'emprisonnement.",
    },
    {
        "num": 28,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Mandat de dépôt pour les mineurs de seize ans révolus",
        "nature": "Souverain",
        "base": "Mandat de dépôt effectif",
        "texte": "Lorsque le tribunal pour enfants prononce une peine d'emprisonnement ferme d'au moins un an à l'encontre d'un mineur âgé de seize ans révolus, en état de récidive légale ou pour violences graves ou trafic de stupéfiants, il peut, par décision spécialement motivée au regard de la nécessité de l'incarcération, décerner mandat de dépôt à l'audience. En cas d'appel, la détention résultant du mandat de dépôt fait l'objet du réexamen périodique prévu aux articles 14 et 24.",
    },
    {
        "num": 29,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Responsabilité civile solidaire et recouvrement contre les parents",
        "nature": "Souverain",
        "base": "Indemnisation effective des victimes",
        "texte": (
            "Les père et mère exerçant l'autorité parentale sont tenus in solidum, dans les conditions de l'article 70 du Code civil minimal, à la réparation intégrale du dommage causé par leur enfant mineur. "
            "Le recouvrement s'effectue sur titre exécutoire, y compris par saisie des rémunérations dans les conditions de l'article 17 du Code des procédures civiles d'exécution minimal."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Sanction de la carence éducative grave et répétée des parents",
        "nature": "Constitutionnel",
        "base": "Faute personnelle des parents (Art. 8 DDHC)",
        "texte": "Lorsque le juge constate, par décision contradictoire et motivée, qu'un parent s'est soustrait gravement et de manière répétée à ses obligations légales de surveillance, de scolarisation ou de comparution aux audiences de son enfant, il peut prononcer une amende civile pouvant atteindre trois mille euros, un stage obligatoire de responsabilité parentale ou la saisine du parquet pour délit de soustraction aux obligations parentales.",
    },
    {
        "num": 31,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Mise sous tutelle ou suspension ciblée des allocations familiales",
        "nature": "Souverain",
        "base": "Responsabilisation financière encadrée",
        "texte": (
            "En cas de carence constatée conformément à l'article 30, le juge des enfants peut ordonner la mesure judiciaire d'aide à la gestion du budget familial prévue à l'article 16 du Code civil minimal et à l'article L. "
            "552-6 du code de la sécurité sociale. "
            "La suspension ciblée de la part des prestations familiales afférente à l'enfant ne peut être ordonnée qu'après mise en demeure restée sans effet, pour une durée de six mois au plus, par décision motivée au regard de l'intérêt de l'enfant et des ressources du foyer."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Sanction pénale des commanditaires majeurs utilisant des mineurs",
        "nature": "Souverain",
        "base": "Protection des mineurs contre les gangs",
        "texte": (
            "Tout majeur qui recrute, contraint ou utilise un mineur pour commettre un crime, un trafic de stupéfiants, un guet ou une violence encourt la peine privative de liberté immédiatement supérieure dans l'échelle fixée au 5° de l'article 81 du Code pénal minimal, sans que le maximum encouru en matière de trafic de stupéfiants puisse être inférieur à vingt ans de réclusion criminelle, et sans possibilité de sursis."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Encadrement militaire volontaire ou service disciplinaire d'insertion",
        "nature": "Souverain",
        "base": "Alternative disciplinaire éprouvée (EPIDE / SMA)",
        "texte": "À titre de peine alternative ou de mesure probatoire, le juge peut orienter le mineur de seize à dix-huit ans vers un centre d'insertion à encadrement disciplinaire renforcé inspiré du service militaire adapté, combinant remise à niveau scolaire, sport quotidien, règles de vie strictes et formation qualifiante.",
    },
    {
        "num": 34,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Régime de détention des mineurs : école, métier et discipline",
        "nature": "UE",
        "base": "Dir. (UE) 2016/800, art. 12 — Éducation obligatoire",
        "texte": "En établissement pénitentiaire pour mineurs, où ils sont détenus séparément des adultes conformément à la directive (UE) 2016/800, les mineurs suivent obligatoirement vingt heures hebdomadaires d'enseignement général ou de formation professionnelle. Les téléphones portables sont prohibés et les locaux sont intégralement brouillés.",
    },
    {
        "num": 35,
        "livre": "Livre III — Sanctions fermes, CEF, détention & responsabilité parentale",
        "titre": "Travail d'intérêt général et réparation communautaire",
        "nature": "Souverain",
        "base": "Réparation visible des dégradations",
        "texte": "Le mineur d'au moins seize ans condamné pour dégradations, outrages ou délits mineurs peut être astreint à un travail d'intérêt général exécuté sous soixante jours au profit de la commune, des transports ou des établissements scolaires, consistant prioritairement à remettre en état les biens dégradés.",
    },

    # === LIVRE IV : SUIVI, CASIER, GOUVERNANCE & TRANSITION (Art. 36 à 45) ===
    {
        "num": 36,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Suivi post-carcéral obligatoire et prévention de la récidive",
        "nature": "Souverain",
        "base": "Continuité éducative à la sortie",
        "texte": "Toute sortie de détention ou de centre éducatif fermé est obligatoirement assortie d'un suivi probatoire d'une durée minimale d'un an comprenant obligation de scolarité, d'apprentissage ou d'emploi, interdiction de contact avec les coauteurs et contrôle régulier par la protection judiciaire de la jeunesse.",
    },
    {
        "num": 37,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Casier judiciaire des mineurs et prise en compte de la récidive",
        "nature": "Souverain",
        "base": "Fin de l'effacement automatique des crimes",
        "texte": (
            (
                "Les condamnations prononcées contre un mineur sont inscrites au bulletin n° 1. "
                "Celles prononcées pour un crime ou l'un des délits mentionnés à l'article 21, commis après seize ans révolus, demeurent prises en compte pour la récidive pendant le délai de droit commun. "
                "Toute autre condamnation est effacée à l'expiration d'un délai de trois ans sans nouvelle condamnation. "
                "La réhabilitation demeure régie par l'article 20 du Code pénal minimal."
            )
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Voies de recours et délais d'appel rapides",
        "nature": "Constitutionnel",
        "base": "Art. 16 DDHC — Double degré rapide",
        "texte": "L'appel des jugements du juge des enfants et du tribunal pour enfants est porté devant la chambre spéciale des mineurs de la cour d'appel dans un délai de dix jours. Lorsque le mineur est détenu ou placé en centre éducatif fermé, la cour statue dans un délai maximal de deux mois.",
    },
    {
        "num": 39,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Coordination mairie, école, police et justice",
        "nature": "Souverain",
        "base": "Partage d'information anti-décrochage",
        "texte": "Le maire, le chef d'établissement scolaire, les services de police et le procureur de la République échangent sans délai les informations utiles sur l'absentéisme grave, les violences scolaires et le respect des mesures de couvre-feu ou d'interdiction de paraître prononcées contre un mineur.",
    },
    {
        "num": 40,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Ouverture de la gestion des centres éducatifs fermés",
        "nature": "Souverain",
        "base": "Capacité d'accueil rapide",
        "texte": "L'État peut confier la construction et la gestion matérielle et éducative de centres éducatifs fermés à des opérateurs publics, associatifs ou privés agréés et contrôlés annuellement, soumis à des objectifs mesurables de discipline, de scolarisation et de non-récidive. Les missions de garde, de contrainte, d'usage de la force et de discipline demeurent exercées sous l'autorité et le contrôle des agents de l'État.",
    },
    {
        "num": 41,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Open data judiciaire de la délinquance des mineurs",
        "nature": "Souverain",
        "base": "Transparence démocratique",
        "texte": "Le ministère de la justice publie chaque année en données ouvertes anonymisées, par ressort de tribunal, le délai moyen entre l'interpellation et le jugement des mineurs, le taux d'exécution effective des peines, le taux d'occupation des centres éducatifs fermés et le taux de récidive à deux ans. Toute donnée portant sur un effectif inférieur à dix mineurs est occultée.",
    },
    {
        "num": 42,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Évaluation indépendante des mesures éducatives",
        "nature": "Souverain",
        "base": "Pilotage par résultats",
        "texte": "Chaque structure accueillant des mineurs délinquants fait l'objet d'une évaluation indépendante tous les trois ans portant sur la sécurité, la discipline, l'insertion scolaire ou professionnelle et la baisse effective de la récidive ; l'agrément est retiré en cas de défaillance grave.",
    },
    {
        "num": 43,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Non-rétroactivité des peines plus sévères",
        "nature": "Constitutionnel",
        "base": "Art. 8 DDHC",
        "texte": "Les dispositions du présent code instituant des peines plus sévères ou modifiant le régime d'atténuation de la responsabilité pénale ne s'appliquent qu'aux infractions commises postérieurement à son entrée en vigueur. Les règles de procédure et de jugement rapide s'appliquent immédiatement.",
    },
    {
        "num": 44,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Abrogation de l'ancien Code de la justice pénale des mineurs",
        "nature": "Souverain",
        "base": "Abrogation intégrale (563 articles)",
        "texte": "L'ancien Code de la justice pénale des mineurs est abrogé à la date d'entrée en vigueur du présent code. Les procédures en cours se poursuivent devant les juridictions spécialisées compétentes sans annulation des actes régulièrement accomplis.",
    },
    {
        "num": 45,
        "livre": "Livre IV — Suivi, casier, gouvernance & dispositions finales",
        "titre": "Entrée en vigueur et décret unique d'application",
        "nature": "Souverain",
        "base": "Simplicité réglementaire",
        "texte": (
            "Le présent code entre en vigueur six mois après sa promulgation. "
            "Ses modalités d'application sont fixées par décret en Conseil d'État. "
            "Dans les conditions de l'article 38 de la Constitution, le Gouvernement est autorisé à prendre par ordonnance, dans un délai de quatre mois à compter de la promulgation, les mesures de coordination des dispositions législatives avec le présent code. "
            "Un projet de loi de ratification est déposé dans les trois mois suivant la publication de l'ordonnance."
        ),
    },
]
