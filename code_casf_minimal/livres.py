# -*- coding: utf-8 -*-
"""
Code de l'action sociale et des familles minimal (V1.0 — 55 articles, 5 Livres).
Remplace les 3 660 articles (610 634 mots) du CASF en vigueur.
100 % compatible avec le socle UE (Dir. 2004/38/CE, Dir. 2003/109/CE, Dir. 2019/882 Accessibilité,
Dir. 2024/2841 Carte européenne du handicap) et 100 % adoptable par simple loi ordinaire
(Alinéas 10 & 11 Préambule 1946 ; Art. 66, 72 & 72-2 Const. ; Art. 4, 14 & 16 DDHC).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — ALLOCATION SOCIALE UNIQUE (ASU) & INCITATION AU TRAVAIL (1-13)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Socle constitutionnel de solidarité et dignité",
        "nature": "Constitution",
        "base": "Alinéas 10 & 11 Préambule 1946",
        "texte": (
            "Conformément aux dixième et onzième alinéas du Préambule de 1946, la Nation assure à l'individu et à la famille "
            "les conditions nécessaires à leur développement, et garantit à tout être humain qui, en raison de son âge, de son état physique ou mental "
            "ou de la situation économique, se trouve dans l'incapacité de travailler des moyens convenables d'existence."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Fusion des minima sociaux en une Allocation sociale unique (ASU)",
        "nature": "Souplesse libérale",
        "base": "Remplacement des 14 minima sociaux empilés (RSA, ASS, APL, prime d'activité) par un versement unique",
        "texte": (
            "L'ensemble des prestations nationales d'assistance non contributives (RSA, allocation de solidarité spécifique, aides personnelles au logement et prime d'activité) "
            "est fusionné en une Allocation sociale unique (ASU), calculée de manière transparente sur le revenu net fiscal du foyer "
            "et versée mensuellement par un guichet numérique unique."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Plafonnement de l'assistance pour garantir la primauté du travail",
        "nature": "Souplesse libérale",
        "base": "Le travail rémunère toujours nettement plus que l'assistance",
        "texte": (
            "Pour tout foyer composé d'adultes valides sans revenu d'activité, le montant cumulé de l'Allocation sociale unique et des aides sociales non contributives "
            "est plafonné à 70 % du salaire minimum net légal, majoré de manière dégressive par enfant à charge, "
            "afin que le retour à l'emploi demeure systématiquement plus rémunérateur que l'inactivité."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Conditionnalité effective d'activité (15 à 20 heures par semaine)",
        "nature": "Souplesse libérale",
        "base": "Activation du retour à l'emploi ; exemptions handicap/parent isolé",
        "texte": (
            "Le versement de l'Allocation sociale unique à tout bénéficiaire valide en âge de travailler est subordonné à l'accomplissement effectif "
            "de quinze à vingt heures hebdomadaires d'activité (emploi à temps partiel, formation qualifiante, immersion en entreprise ou mission d'intérêt général). "
            "Tout refus répété et injustifié entraîne la suspension progressive de l'allocation ; les personnes en situation de handicap, malades ou parents isolés sans solution de garde en sont exemptés."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Dégressivité linéaire et suppression des trappes à inactivité",
        "nature": "Souplesse libérale",
        "base": "Mécanisme d'impôt négatif : zéro effet de seuil à 100 %",
        "texte": (
            "L'Allocation sociale unique décroît de manière strictement linéaire avec la reprise d'activité, à un taux marginal de retrait plafonné à 50 %, "
            "de sorte que chaque euro gagné par le travail accroisse immédiatement et durablement le revenu disponible du foyer, sans aucun effet de seuil."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Condition de résidence régulière et socle UE d'assistance sociale",
        "nature": "Plancher UE",
        "base": "Dir. 2004/38/CE art. 24 ; Dir. 2003/109/CE art. 11 § 4 ; Sécurité juridique séjour",
        "texte": (
            "Conformément à l'article 24 de la directive 2004/38/CE, l'État n'est pas tenu d'accorder une prestation d'assistance sociale aux citoyens de l'Union "
            "durant les trois premiers mois de séjour ni de devenir une charge déraisonnable pour le système d'assistance sociale. "
            "Conformément à l'article 11, paragraphe 4, de la directive 2003/109/CE, l'accès des ressortissants de pays tiers résidents de longue durée aux prestations d'assistance sociale "
            "peut être limité aux prestations essentielles ; l'octroi de l'ASU est subordonné à une résidence régulière et effective de trois ans en France ou à douze mois d'activité professionnelle déclarée, "
            "sans préjudice de l'hébergement d'urgence vitale et de la protection de l'enfance."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Financement intégral de l'ASU par l'État et libération des départements",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72-2 Const. ; Fin de l'asphyxie budgétaire des conseils départementaux",
        "texte": (
            "Le financement de l'Allocation sociale unique est intégralement assuré par le budget de l'État voté en loi de finances, "
            "mettant fin au transfert non maîtrisé de la charge du RSA aux conseils départementaux."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Versement automatisé à la source et lutte anti-fraude",
        "nature": "Souplesse libérale",
        "base": "Croisement automatisé fiscal/bancaire ; fin de la fraude à la domiciliation fictive",
        "texte": (
            "L'éligibilité et le montant de l'Allocation sociale unique sont vérifiés automatiquement par interconnexion sécurisée des données fiscales, "
            "sociales et de résidence effective en France. Le versement s'effectue exclusivement sur un compte bancaire domicilié dans l'espace SEPA, "
            "et toute fraude caractérisée entraîne la restitution intégrale majorée d'une pénalité financière."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Hébergement d'urgence ciblé et contrats de résultats",
        "nature": "Constitution + Souplesse",
        "base": "Dignité humaine ; Fin des nuitées d'hôtel non maîtrisées",
        "texte": (
            "La mise à l'abri d'urgence des personnes sans abri en situation de détresse médicale, psychique ou climatique "
            "est assurée par des opérateurs associatifs ou privés mis en concurrence sur la base de contrats de résultats, "
            "privilégiant la réinsertion rapide plutôt que le recours coûteux aux nuitées d'hôtel."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Liberté des œuvres caritatives et de la solidarité civile",
        "nature": "Souplesse libérale",
        "base": "Débureaucratisation des associations et fondations d'entraide",
        "texte": (
            "Les associations, fondations et initiatives privées de solidarité, d'aide alimentaire et d'entraide locale "
            "s'exercent librement sans agrément préfectoral préalable, dans le seul respect des règles d'hygiène alimentaire et d'ordre public."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Caractère facultatif des CCAS et fin des aides locales redondantes",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Const. ; Libre administration des communes",
        "texte": (
            "La création et le maintien d'un centre communal ou intercommunal d'action sociale (CCAS) sont facultatifs dans toutes les communes, "
            "quelle que soit leur population, le conseil municipal pouvant exercer directement ou déléguer l'action sociale facultative."
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Prise en compte transparente du patrimoine liquide",
        "nature": "Souplesse libérale",
        "base": "Ciblage de la solidarité nationale sur les besoins réels",
        "texte": (
            "Le calcul de l'Allocation sociale unique tient compte des actifs financiers et immobiliers non affectés à la résidence principale "
            "excédant un seuil fixé en loi de finances, la résidence principale demeurant intégralement exonérée."
        ),
    },
    {
        "num": 13,
        "livre": "Livre I — Allocation sociale unique (ASU) et incitation au travail",
        "titre": "Droit à l'erreur et recouvrement proportionné des indus",
        "nature": "Constitution",
        "base": "Sécurité juridique et proportionnalité",
        "texte": (
            "En l'absence de manœuvre frauduleuse, toute erreur déclarative de bonne foi ouvre droit à régularisation sans pénalité "
            "et à un échéancier de remboursement proportionné aux ressources du foyer."
        ),
    },
    # =========================================================================
    # LIVRE II — FAMILLE, PETITE ENFANCE ET PROTECTION DE L'ENFANCE (14-24)
    # =========================================================================
    {
        "num": 14,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Liberté d'ouverture des crèches et micro-crèches sur déclaration",
        "nature": "Souplesse libérale",
        "base": "Fin de l'autorisation préalable discrétionnaire PMI ; fin de la pénurie de 200 000 places",
        "texte": (
            "L'ouverture d'une crèche, d'une micro-crèche ou d'une maison d'assistantes maternelles est libre sur simple déclaration électronique "
            "attestant de la conformité des locaux aux normes objectives de sécurité incendie et d'hygiène, du respect des taux d'encadrement minimal "
            "et de l'absence de condamnation incompatible de tout personnel (vérification obligatoire du casier judiciaire B2 et du FIJAIS). "
            "Le régime d'autorisation préalable discrétionnaire par les services départementaux de PMI est abrogé."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Chèque garde d'enfant universel et libre choix des parents",
        "nature": "Constitution + Souplesse",
        "base": "Alinéa 10 Préambule 1946 ; Fin du monopole tarifaire PSU de la CAF",
        "texte": (
            "L'aide publique à la garde des enfants de moins de trois ans est versée directement aux parents sous forme d'un chèque garde d'enfant universel, "
            "utilisable librement auprès de toute crèche publique, crèche privée, micro-crèche, assistante maternelle ou garde à domicile, "
            "mettant fin au monopole tarifaire de la prestation de service unique (PSU)."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Agrément national simplifié et liberté tarifaire des assistantes maternelles",
        "nature": "Souplesse libérale",
        "base": "Fin des blocages départementaux sur les assistantes maternelles",
        "texte": (
            "L'agrément des assistants maternels est délivré sous trente jours sur critères objectifs de sécurité et de probité (B2/FIJAIS), "
            "vaut sur l'ensemble du territoire national sans nouvelle procédure en cas de déménagement, et s'accompagne d'une totale liberté tarifaire."
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Aides familiales universelles et lisibles",
        "nature": "Constitution",
        "base": "Alinéa 10 Préambule 1946",
        "texte": (
            "Les allocations familiales versées au titre de l'entretien des enfants sont attribuées de manière universelle, simple et automatique dès le premier enfant "
            "selon le barème fixé en loi de finances, sans modulation confiscatoire ni dossier papier récurrent."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Protection de l'enfance recentrée sur le danger réel sous contrôle du juge",
        "nature": "Constitution",
        "base": "Art. 66 Const. (autorité judiciaire) ; Alinéa 11 Préambule 1946",
        "texte": (
            "La protection de l'enfance a pour mission prioritaire de soustraire tout mineur à un danger physique, psychique ou moral avéré. "
            "Tout placement hors du domicile familial relève exclusivement de l'autorité judiciaire dans le respect du contradictoire ; "
            "la seule précarité matérielle des parents ne peut jamais justifier le retrait d'un enfant."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Évaluation nationale unifiée et rapide de la minorité (MNA)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72-2 Const. ; Prise en charge nationale de l'évaluation",
        "texte": (
            "L'évaluation de la minorité et de l'isolement des personnes se déclarant mineures non accompagnées relève d'une procédure nationale unifiée, "
            "exécutée et financée par l'État dans un délai maximal de quinze jours, incluant l'interconnexion biométrique et documentaire, "
            "afin de concentrer les moyens de l'aide sociale à l'enfance sur les mineurs réellement vulnérables."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Revalorisation des familles d'accueil et ouverture aux opérateurs spécialisés",
        "nature": "Souplesse libérale",
        "base": "Fin de la pénurie de places d'accueil de qualité en protection de l'enfance",
        "texte": (
            "Les départements peuvent librement contractualiser avec des familles d'accueil indépendantes, des villages d'enfants et des opérateurs associatifs ou privés contrôlés "
            "sur la base d'objectifs de stabilité scolaire et affective des mineurs protégés."
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Simplification de l'adoption et délai maximal de quatre mois",
        "nature": "Souplesse libérale",
        "base": "Réduction des délais bureaucratiques d'agrément d'adoption",
        "texte": (
            "L'agrément en vue d'adoption est instruit sur critères objectifs de sécurité et d'aptitude dans un délai maximal de quatre mois, "
            "avec validité nationale unique. Toute décision de refus est motivée en fait et en droit et susceptible de recours rapide devant le juge."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Suppression des comités et conseils consultatifs redondants",
        "nature": "Souplesse libérale",
        "base": "Abrogation des 7 comités/conseils théodules du CASF (CNPE, CNA, CDSF, etc.)",
        "texte": (
            "Le Conseil national de la protection de l'enfance, le Conseil national de l'adoption, les comités départementaux des services aux familles "
            "et les commissions consultatives départementales redondantes institués par le code antérieur sont supprimés."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Accompagnement vers l'autonomie des jeunes majeurs issus de l'ASE",
        "nature": "Constitution",
        "base": "Alinéa 11 Préambule 1946 ; Sortie réussie vers l'emploi ou l'apprentissage",
        "texte": (
            "Tout jeune majeur précédemment confié à l'aide sociale à l'enfance engagé dans un parcours d'apprentissage, d'études ou d'insertion professionnelle "
            "bénéficie jusqu'à vingt-et-un ans d'une bourse d'autonomie et d'un accès prioritaire aux logements étudiants ou jeunes travailleurs."
        ),
    },
    {
        "num": 24,
        "livre": "Livre II — Famille, petite enfance et protection de l'enfance",
        "titre": "Respect de l'autorité parentale et de la vie privée familiale",
        "nature": "Constitution",
        "base": "Art. 2 DDHC ; Art. 8 CEDH",
        "texte": (
            "Les services sociaux interviennent dans le strict respect de l'autorité parentale et de la vie privée des familles ; "
            "aucune mesure d'accompagnement éducatif ne peut être imposée hors consentement des parents ou décision motivée du juge."
        ),
    },
    # =========================================================================
    # LIVRE III — HANDICAP, ACCESSIBILITÉ UE ET GRAND ÂGE / EHPAD (25-36)
    # =========================================================================
    {
        "num": 25,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Allocation handicap unique, déconjugalisée et attribuée à vie",
        "nature": "Constitution + Souplesse",
        "base": "Alinéa 11 Préambule 1946 ; Fin des renouvellements MDPH absurdes",
        "texte": (
            "Toute personne présentant un handicap reconnu bénéficie d'une allocation de solidarité et de compensation calculée individuellement, "
            "sans prise en compte des revenus du conjoint (déconjugalisation intégrale). "
            "Lorsque le handicap n'est pas susceptible d'évolution favorable, les droits sont attribués définitivement sans renouvellement périodique."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Carte européenne du handicap et carte européenne de stationnement",
        "nature": "Plancher UE",
        "base": "Dir. (UE) 2024/2841 (Carte européenne du handicap et carte de stationnement)",
        "texte": (
            "Conformément à la directive (UE) 2024/2841, les personnes handicapées résidant en France reçoivent gratuitement, en format physique et numérique, "
            "la carte européenne du handicap et la carte européenne de stationnement pour personnes handicapées, "
            "garantissant la reconnaissance mutuelle de leurs droits d'accès et conditions préférentielles dans tous les États membres."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Accessibilité au strict plancher UE et exemption des microentreprises",
        "nature": "Plancher UE + Souplesse",
        "base": "Dir. (UE) 2019/882 (European Accessibility Act) art. 4 § 5 ; Fin des surcouches Ad'AP sur bâti ancien",
        "texte": (
            "Les exigences d'accessibilité applicables aux produits et services numériques, terminaux de paiement, transports et communications électroniques "
            "sont strictement alignées sur la directive (UE) 2019/882. Conformément à son article 4, paragraphe 5, les microentreprises fournissant des services "
            "sont intégralement exemptées de ces obligations ; les surcouches nationales disproportionnées d'accessibilité sur les locaux commerciaux anciens (Ad'AP) sont abrogées."
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Délai maximal de trente jours et guichet médical direct (fin des retards MDPH)",
        "nature": "Souplesse libérale",
        "base": "Fin des délais MDPH de 6 à 12 mois ; silence = reconduction",
        "texte": (
            "Les demandes de reconnaissance du handicap et de compensation sont instruites par voie numérique sur certificat médical dans un délai maximal de trente jours. "
            "Pour tout renouvellement, le silence de l'administration au-delà de quarante-cinq jours vaut reconduction automatique des droits."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Chèque autonomie grand âge et libre choix du mode de vie",
        "nature": "Constitution + Souplesse",
        "base": "Alinéa 11 Préambule 1946 ; Fusion APA et aides domicile en un chèque libre",
        "texte": (
            "Les aides publiques à la perte d'autonomie des personnes âgées (APA et aides au maintien à domicile) sont réunies en un chèque autonomie "
            "versé directement au bénéficiaire ou à son mandataire, librement utilisable pour financer des aides à domicile, un habitat partagé, une résidence services ou un établissement d'hébergement."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Liberté d'ouverture des EHPAD et fin du numerus clausus des appels à projets",
        "nature": "Souplesse libérale",
        "base": "Fin du monopole d'autorisation ARS/Département créant une rente de rareté des lits",
        "texte": (
            "La procédure d'appel à projets et le numerus clausus administratif pour la création d'établissements d'hébergement pour personnes âgées dépendantes (EHPAD) "
            "et de résidences autonomie sont abrogés. Tout opérateur public, associatif ou privé peut ouvrir un établissement sur déclaration certifiée "
            "attestant du respect des normes de sécurité, de soins médicaux, d'encadrement minimal et de probité des dirigeants (B2)."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Liberté tarifaire des EHPAD et transparence open data totale",
        "nature": "Souplesse libérale",
        "base": "Abrogation des 3 sections tarifaires bureaucratiques (CPOM) ; concurrence par la qualité",
        "texte": (
            "Les tarifs d'hébergement et de services des EHPAD sont librement fixés dans le cadre d'une concurrence ouverte. "
            "En contrepartie, chaque établissement publie mensuellement en open data ses tarifs complets, son taux réel d'encadrement soignant par résident "
            "et l'intégralité des rapports d'inspection sanitaire des trois dernières années."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Contrôles inopinés renforcés et tolérance zéro contre la maltraitance",
        "nature": "Constitution",
        "base": "Protection de la dignité et de la santé des personnes vulnérables",
        "texte": (
            "En contrepartie de la suppression des autorisations bureaucratiques préalables, les établissements accueillant des personnes âgées ou handicapées "
            "font l'objet de contrôles sanitaires et de bientraitance inopinés. Tout fait grave de maltraitance, de négligence ou de mise en danger "
            "entraîne la suspension immédiate de l'exploitation et des sanctions pénales et civiles exemplaires."
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Liberté de l'habitat inclusif, des béguinages et des colocations seniors",
        "nature": "Souplesse libérale",
        "base": "Exonération du régime médico-social lourd pour l'habitat partagé non médicalisé",
        "texte": (
            "Les habitats inclusifs, béguinages, résidences services et colocations pour personnes âgées ou handicapées ne fournissant pas de soins médicaux permanents "
            "relèvent du seul droit commun du bail et des services à la personne, sans autorisation ni tarification médico-sociale."
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Libéralisation des services à la personne et de l'aide à domicile",
        "nature": "Souplesse libérale",
        "base": "Déclaration simple ; fin de l'agrément qualité bureaucratique redondant",
        "texte": (
            "L'exercice des activités de services à la personne et d'aide à domicile est libre sur simple déclaration électronique avec vérification du casier B2 des intervenants, "
            "ouvrant directement droit aux dispositifs fiscaux d'avance immédiate prévus en loi de finances."
        ),
    },
    {
        "num": 35,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Soutien direct aux aidants familiaux",
        "nature": "Souplesse libérale",
        "base": "Rémunération libre de l'aidant via le chèque autonomie ou l'allocation handicap",
        "texte": (
            "Le bénéficiaire du chèque autonomie de l'article 29 ou de la compensation du handicap de l'article 25 peut librement l'employer "
            "pour dédommager un proche aidant familial ou financer des solutions temporaires de répit."
        ),
    },
    {
        "num": 36,
        "livre": "Livre III — Handicap, accessibilité UE et grand âge",
        "titre": "Liberté de la prévoyance dépendance privée complémentaire",
        "nature": "Souplesse libérale",
        "base": "Développement de l'assurance dépendance volontaire sans monopole public",
        "texte": (
            "Les contrats individuels ou collectifs d'assurance dépendance sont librement commercialisés dans le respect du Code des assurances minimal, "
            "leurs prestations s'ajoutant librement au chèque autonomie sans venir en déduction."
        ),
    },
    # =========================================================================
    # LIVRE IV — FIN DE LA BUREAUCRATIE MÉDICO-SOCIALE & TRANSPARENCE (37-46)
    # =========================================================================
    {
        "num": 37,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Abrogation des CPOM, schémas départementaux et autorisations de 15 ans",
        "nature": "Souplesse libérale",
        "base": "Suppression de la planification administrative ESSMS",
        "texte": (
            "Les contrats pluriannuels d'objectifs et de moyens (CPOM) obligatoires, les schémas départementaux d'organisation sociale et médico-sociale "
            "et le renouvellement administratif quindécennal des autorisations d'établissements sont abrogés."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Neutralité concurrentielle entre opérateurs publics, associatifs et privés",
        "nature": "Souplesse libérale",
        "base": "Fin des distorsions de concurrence et des subventions opaques",
        "texte": (
            "Les opérateurs publics, associatifs et privés intervenant dans l'accueil de la petite enfance, du handicap et du grand âge "
            "bénéficient d'une stricte égalité d'accès aux chèques-usagers et aux règles fiscales, mettant fin aux subventions d'équilibre opaques."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Open data intégral et évaluation par les résultats des subventions sociales",
        "nature": "Souplesse libérale",
        "base": "Fin des associations rentières sans résultat mesurable",
        "texte": (
            "Toute subvention publique supérieure à 5 000 euros versée à un organisme d'action sociale ou médico-sociale est publiée en open data sous quinze jours, "
            "assortie d'objectifs chiffrés publics ; tout renouvellement est interdit en l'absence de comptes certifiés et de résultats vérifiés."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Ouverture des métiers du travail social et VAE express",
        "nature": "Souplesse libérale",
        "base": "Fin de la pénurie d'éducateurs et aides-soignants par ouverture des formations",
        "texte": (
            "L'accès aux métiers du travail social, de la petite enfance et de l'accompagnement est ouvert par validation des acquis de l'expérience (VAE) "
            "délivrée en trois mois maximum et par des formations agréées sur résultats, supprimant les monopoles corporatistes de centres de formation."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Dématérialisation intégrale et règle Dites-le nous une fois",
        "nature": "Souplesse libérale",
        "base": "Zéro justificatif redondant pour les familles et personnes vulnérables",
        "texte": (
            "Toutes les démarches sociales s'effectuent via un portail numérique unique appliquant le principe Dites-le nous une fois, "
            "avec maintien d'un accueil physique ou téléphonique dédié pour les personnes éloignées du numérique ou en situation de grande vulnérabilité."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Dissolution des hauts conseils et observatoires sociaux redondants",
        "nature": "Souplesse libérale",
        "base": "Suppression HCFEA, CNLE, ONPES ; CNSA recentrée sur le paiement pur",
        "texte": (
            "Le Haut Conseil de la famille, de l'enfance et de l'âge (HCFEA), le Conseil national des politiques de lutte contre la pauvreté (CNLE) "
            "et les observatoires nationaux redondants sont dissous ; la Caisse nationale de solidarité pour l'autonomie est recentrée sur la seule gestion financière transparente."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Abrogation des rapports obligatoires au Parlement sans sanction",
        "nature": "Souplesse libérale",
        "base": "Suppression des 5 rapports parlementaires bureaucratiques identifiés par IG 2.0",
        "texte": (
            "Les obligations légales de remise de rapports périodiques au Parlement figurant dans le code antérieur sont abrogées "
            "et remplacées par un tableau de bord budgétaire et social publié chaque trimestre en open data."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Liberté des accords d'établissement dans le secteur médico-social",
        "nature": "Souplesse libérale",
        "base": "Abrogation de l'agrément ministériel obligatoire des conventions (ex art. L. 314-6)",
        "texte": (
            "L'obligation d'agrément ministériel préalable des conventions collectives et accords d'entreprise dans les établissements sociaux et médico-sociaux est abrogée, "
            "chaque établissement pouvant librement négocier l'organisation du travail et les primes de ses personnels."
        ),
    },
    {
        "num": 45,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Recours juridictionnel unifié et jugement rapide en soixante jours",
        "nature": "Constitution",
        "base": "Art. 16 DDHC ; Droit au recours effectif sans engorgement",
        "texte": (
            "Tout litige relatif à l'attribution de l'Allocation sociale unique, du chèque autonomie ou des droits liés au handicap "
            "est tranché par le juge compétent dans un délai maximal de soixante jours, après une réclamation numérique facultative."
        ),
    },
    {
        "num": 46,
        "livre": "Livre IV — Fin de la bureaucratie médico-sociale et transparence",
        "titre": "Partage sécurisé des informations pour la protection des vulnérables",
        "nature": "Constitution",
        "base": "Conciliation secret professionnel et protection effective des mineurs/majeurs vulnérables",
        "texte": (
            "Dans le strict respect du règlement général sur la protection des données, les professionnels de santé, de l'éducation et de l'action sociale "
            "partagent sans délai les informations strictement nécessaires à la protection d'un mineur ou d'un majeur vulnérable en danger."
        ),
    },
    # =========================================================================
    # LIVRE V — BUDGET, DROITS ACQUIS, TRANSITION ET ABROGATION (47-55)
    # =========================================================================
    {
        "num": 47,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Vote annuel en loi de finances et fin des taxes affectées opaques",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "L'ensemble des crédits affectés à l'Allocation sociale unique, au handicap, au grand âge et aux aides familiales "
            "est voté chaque année en loi de finances dans un budget transparent, sans création de taxe parafiscale affectée hors budget."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Compensation financière intégrale des compétences départementales résiduelles",
        "nature": "Constitution",
        "base": "Art. 72-2 Constitution",
        "texte": (
            "Conformément à l'article 72-2 de la Constitution, les compétences sociales maintenues aux départements en matière de protection de l'enfance "
            "et d'action sociale de proximité bénéficient de ressources fiscales propres ou d'une compensation financière intégrale par l'État."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Sanctuarisation des droits acquis et transition progressive sur vingt-quatre mois",
        "nature": "Constitution",
        "base": "Art. 4 & 16 DDHC ; Sécurité juridique des bénéficiaires vulnérables",
        "texte": (
            "Aucun bénéficiaire actuel d'une allocation de handicap ou de perte d'autonomie ne subit de diminution nominale de ses droits acquis lors de l'entrée en vigueur du présent code. "
            "La fusion des minima existants dans l'Allocation sociale unique s'opère de manière progressive sur vingt-quatre mois."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Continuité des contrats de séjour et agréments en cours",
        "nature": "Constitution",
        "base": "Art. 4 & 16 DDHC ; Non-rétroactivité contractuelle",
        "texte": (
            "Les contrats de séjour en EHPAD, les agréments d'assistantes maternelles et les contrats d'accueil en cours à la date d'entrée en vigueur du présent code "
            "demeurent pleinement valables sans formalité nouvelle."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Interdiction de toute surtransposition nationale",
        "nature": "Plancher UE + Souplesse",
        "base": "Principe de transposition stricte (Dir. 2019/882, Dir. 2024/2841, Dir. 2004/38, Dir. 2003/109)",
        "texte": (
            "Aucune disposition réglementaire ne peut ajouter de contrainte administrative, de quota ou de formalité excédant le strict plancher impératif "
            "des directives européennes en matière d'accessibilité, de carte du handicap ou de séjour."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Évaluation triennale fondée sur des résultats mesurables",
        "nature": "Souplesse libérale",
        "base": "Pilotage par la sortie de pauvreté, le retour à l'emploi et la création de places",
        "texte": (
            "Tous les trois ans, la Cour des comptes publie en open data une évaluation mesurable de l'impact du présent code "
            "sur le taux de retour à l'emploi des bénéficiaires de l'ASU, la réduction de la grande pauvreté, les délais de reconnaissance du handicap "
            "et la création nette de places en crèche et en EHPAD."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Dépénalisation des manquements purement formels",
        "nature": "Constitution + Souplesse",
        "base": "Art. 8 DDHC (nécessité et proportionnalité des peines)",
        "texte": (
            "Les manquements purement déclaratifs ou formels sans préjudice pour les personnes accueillies relèvent exclusivement de mises en demeure "
            "et sanctions administratives proportionnées ; les peines pénales sont réservées aux maltraitances, mises en danger et fraudes organisées."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Abrogation intégrale des 3 660 articles du CASF antérieur",
        "nature": "Souplesse libérale",
        "base": "Simplification radicale : 3 660 articles (610 634 mots) -> 55 articles",
        "texte": (
            "Les 3 660 articles du Code de l'action sociale et des familles antérieurement en vigueur sont intégralement abrogés "
            "et remplacés par les cinquante-cinq articles du présent code."
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Budget, droits acquis, transition et abrogation",
        "titre": "Entrée en vigueur échelonnée",
        "nature": "Souplesse libérale",
        "base": "Déploiement rapide des libertés d'ouverture (6 mois) et transition ASU (12-24 mois)",
        "texte": (
            "Les libertés d'ouverture des crèches, EHPAD et services à la personne entrent en vigueur six mois après la promulgation de la présente loi ; "
            "le déploiement de l'Allocation sociale unique et du chèque autonomie intervient entre douze et vingt-quatre mois après sa promulgation."
        ),
    },
]
