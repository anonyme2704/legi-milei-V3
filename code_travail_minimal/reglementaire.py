#!/usr/bin/env python3
"""
Prototype de Partie réglementaire minimale du Code du travail (R. 1 à R. 45).

Remplace les 7 085 articles réglementaires (R/D/A) du Code du travail LEGI (-99,36 %)
tout en garantissant une applicabilité opérationnelle immédiate, le strict respect du
plancher européen sans surtransposition et un verrou anti-rebureaucratisation.
"""
from __future__ import annotations

ARTICLES_R: list[dict] = [
    # =========================================================================
    # LIVRE I — VERROU ANTI-REBUREAUCRATISATION ET PORTAIL NUMÉRIQUE UNIQUE
    # =========================================================================
    {
        "num": 1,
        "code_num": "R. 1",
        "livre": "Livre I — Verrou anti-rebureaucratisation et portail numérique unique",
        "titre": "Verrou anti-rebureaucratisation sociale",
        "art_leg": "Art. 1, Art. 3, Art. 100",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. Aucun décret, arrêté, instruction de la direction générale du travail (DGT), circulaire ou document "
            "administratif ne peut instituer une obligation déclarative, un registre papier, un affichage obligatoire, "
            "un seuil d'effectif supplémentaire, un modèle de formulaire impératif ou un délai qui ne soit expressément "
            "exigé par la partie législative du présent code ou par un acte contraignant de l'Union européenne. "
            "2. Toute disposition réglementaire ou infra-réglementaire méconnaissant cette interdiction est inopposable "
            "aux employeurs et aux salariés. "
            "3. Toutes les circulaires, instructions administratives et arrêtés techniques antérieurs non expressément "
            "consolidés sur le portail numérique unique mentionné à l'article R. 2 sont abrogés de plein droit à "
            "l'expiration d'un délai de douze mois."
        ),
    },
    {
        "num": 2,
        "code_num": "R. 2",
        "livre": "Livre I — Verrou anti-rebureaucratisation et portail numérique unique",
        "titre": "Portail numérique unique social et principe « dites-le-nous une fois »",
        "art_leg": "Art. 1, Art. 18, Art. 95",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. L'ensemble des déclarations, dépôts et notifications prévus par le présent code s'effectue par voie "
            "électronique sur un portail numérique unique public, accessible gratuitement aux entreprises et aux salariés. "
            "2. Une information déjà transmise à l'administration sociale ou fiscale ne peut être réclamée une seconde "
            "fois à l'employeur. Tout formulaire papier ou envoi postal recommandé imposé par d'anciens textes est "
            "remplacé par un horodatage électronique simple délivré instantanément. "
            "3. Les simulateurs officiels, fiches pratiques et réponses écrites publiés sur le portail sont opposables "
            "à l'administration : aucun redressement ni aucune amende ne peut être prononcé contre un employeur qui s'y "
            "est conformé de bonne foi."
        ),
    },
    {
        "num": 3,
        "code_num": "R. 3",
        "livre": "Livre I — Verrou anti-rebureaucratisation et portail numérique unique",
        "titre": "Décompte automatisé des effectifs et calcul des délais",
        "art_leg": "Art. 18",
        "base_ue": "Règl. (CEE, Euratom) 1182/71",
        "texte": (
            "1. L'effectif de l'entreprise, lorsqu'un seuil prévu par la partie législative est applicable, est calculé "
            "automatiquement à partir des déclarations sociales nominatives déjà souscrites, en équivalent temps plein "
            "en moyenne sur les douze derniers mois civils, sans déclaration spécifique supplémentaire. "
            "2. Le franchissement à la hausse d'un seuil d'effectif ne produit d'effet qu'après avoir été constaté "
            "pendant douze mois consécutifs. "
            "3. Sauf règle spéciale prévue par le présent code, les délais exprimés en jours, semaines, mois ou années "
            "sont computés conformément au règlement (CEE, Euratom) n° 1182/71 du Conseil, tout délai expirant un "
            "samedi, un dimanche ou un jour férié légal étant prorogé au premier jour ouvrable suivant."
        ),
    },
    {
        "num": 4,
        "code_num": "R. 4",
        "livre": "Livre I — Verrou anti-rebureaucratisation et portail numérique unique",
        "titre": "Canal de signalement interne et usage de l'intelligence artificielle au travail",
        "art_leg": "Art. 12, Art. 16",
        "base_ue": "Dir. (UE) 2019/1937 ; RGPD (UE) 2016/679",
        "texte": (
            "1. Dans les entreprises d'au moins cinquante salariés, le canal interne de signalement prévu à l'article 12 "
            "peut prendre la forme d'une adresse électronique dédiée ou d'un outil numérique mutualisé garantissant la "
            "confidentialité de l'identité de l'auteur et des personnes visées. L'employeur accuse réception du "
            "signalement sous sept jours calendaires et informe l'auteur des suites envisagées dans un délai raisonnable "
            "n'excédant pas trois mois. "
            "2. Avant la mise en service sur le lieu de travail d'un système d'intelligence artificielle à haut risque "
            "au sens du droit de l'Union européenne, l'employeur transmet aux représentants du personnel, s'il en existe, "
            "et aux salariés concernés une notice concise précisant la finalité du système et les modalités de contrôle humain."
        ),
    },
    # =========================================================================
    # LIVRE II — EMBAUCHE, CONTRAT, BULLETIN DE PAIE ET RUPTURE
    # =========================================================================
    {
        "num": 5,
        "code_num": "R. 5",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Déclaration préalable numérique unique à l'embauche (DPAE en un clic)",
        "art_leg": "Art. 19",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. Préalablement à la prise de poste de tout salarié, l'employeur effectue en un clic sur le portail "
            "numérique unique prévu à l'article R. 2 une déclaration préalable à l'embauche (DPAE) comprenant "
            "exclusivement l'identifiant de l'entreprise, l'identité et le numéro de sécurité sociale du salarié, la "
            "date et l'heure d'embauche ainsi que la nature du contrat. "
            "2. Cette déclaration unique vaut immatriculation auprès des organismes de protection sociale et génère un "
            "accusé de réception électronique immédiat remis au salarié. "
            "3. Le registre unique du personnel sur support papier est supprimé ; l'historique automatisé des "
            "déclarations sur le portail en tient lieu de plein droit."
        ),
    },
    {
        "num": 6,
        "code_num": "R. 6",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Informations écrites sur les conditions essentielles de travail",
        "art_leg": "Art. 20, Art. 21",
        "base_ue": "Dir. (UE) 2019/1152",
        "texte": (
            "1. Conformément à la directive (UE) 2019/1152, l'employeur remet au salarié, par voie électronique ou "
            "papier, au plus tard le septième jour calendaire suivant le début du travail : l'identité des parties, "
            "le lieu de travail, l'intitulé ou la description sommaire du poste, la date de début, la durée prévisible "
            "en cas de contrat à durée déterminée, la durée de la période d'essai, la rémunération initiale et la durée "
            "du travail. "
            "2. Les informations complémentaires relatives aux congés payés, à la procédure de rupture, à la formation "
            "obligatoire, à la convention collective applicable le cas échéant et aux organismes de sécurité sociale "
            "sont communiquées dans un délai d'un mois. Toute modification est notifiée au plus tard le jour de sa prise d'effet."
        ),
    },
    {
        "num": 7,
        "code_num": "R. 7",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Calcul de la période d'essai et délai de prévenance",
        "art_leg": "Art. 22",
        "base_ue": "Dir. (UE) 2019/1152",
        "texte": (
            "1. La période d'essai convenue par écrit en contrat à durée indéterminée ne peut excéder six mois, "
            "renouvellement éventuel compris, sauf exception expressément admise par l'article 22. "
            "2. Pour un contrat à durée déterminée, la durée de la période d'essai est strictement proportionnée à la "
            "durée du contrat : à défaut de stipulation plus courte, elle est calculée à raison d'un jour par semaine "
            "dans la limite de deux semaines pour un contrat d'au plus six mois, et d'un mois au-delà. Aucun nouvel "
            "essai ne peut être imposé lors du renouvellement d'un contrat pour le même poste. "
            "3. La rupture pendant l'essai est notifiée par tout moyen écrit ou électronique, dans le respect du délai "
            "de prévenance convenu ou, à défaut, de quarante-huit heures sous un mois de présence et de sept jours au-delà."
        ),
    },
    {
        "num": 8,
        "code_num": "R. 8",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Horaires imprévisibles, CDD, temps partiel et travail intérimaire",
        "art_leg": "Art. 24, Art. 27, Art. 28, Art. 29",
        "base_ue": "Dir. (UE) 2019/1152 ; Dir. 1999/70/CE ; Dir. 2008/104/CE",
        "texte": (
            "1. Lorsque le rythme de travail est majoritairement imprévisible, l'employeur indique par écrit les jours "
            "et heures de référence ainsi qu'un délai minimal de prévenance qui, à défaut d'accord, est de vingt-quatre "
            "heures. Toute mission annulée après ce délai ouvre droit au paiement de la rémunération prévue pour la "
            "prestation annulée. "
            "2. Le salarié ayant au moins six mois d'ancienneté peut demander une forme d'emploi plus prévisible et "
            "plus sûre ; l'employeur adresse une réponse écrite motivée dans un délai d'un mois, porté à trois mois "
            "dans les entreprises de moins de cinquante salariés. "
            "3. Les salariés en contrat à durée déterminée, à temps partiel ou intérimaires sont informés des postes "
            "vacants en contrat à durée indéterminée par tout moyen numérique interne."
        ),
    },
    {
        "num": 9,
        "code_num": "R. 9",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Bulletin de paie simplifié limité à six lignes obligatoires",
        "art_leg": "Art. 52",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. Lors de chaque paiement du salaire, l'employeur met à disposition du salarié, par voie électronique par "
            "défaut sauf opposition écrite de celui-ci, un bulletin de paie simplifié mentionnant l'identité des parties "
            "et comportant exclusivement six lignes obligatoires : "
            "a) le salaire brut total ; "
            "b) le montant global des cotisations sociales salariales et patronales ; "
            "c) le montant net imposable et l'impôt retenu à la source ; "
            "d) le montant net à payer ; "
            "e) le solde des droits à congés payés ; "
            "f) la période de travail et la date de paiement. "
            "2. En application de l'article R. 1, aucun texte réglementaire ne peut imposer de rubrique, mention sociale "
            "ou sous-total supplémentaire sur le bulletin de paie."
        ),
    },
    {
        "num": 10,
        "code_num": "R. 10",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Plafond de l'assurance garantie des salaires (AGS) et quotité saisissable",
        "art_leg": "Art. 54, Art. 55",
        "base_ue": "Dir. 2008/94/CE",
        "texte": (
            "1. Pour l'application de l'article 55 et de la directive 2008/94/CE, le plafond global des créances "
            "salariales garanties par l'institution de garantie des salaires (AGS) est fixé à six fois le plafond "
            "mensuel de la sécurité sociale en vigueur à la date d'ouverture de la procédure d'insolvabilité, couvrant "
            "au minimum la rémunération des trois derniers mois. "
            "2. Les sommes dues sont versées directement par l'institution de garantie dans un délai maximal de quinze "
            "jours suivant la réception du relevé dématérialisé établi par le mandataire judiciaire. "
            "3. La quotité saisissable ou cessible des rémunérations est calculée selon un barème annuel simplifié en "
            "tranches, publié sur le portail numérique unique et préservant dans tous les cas un reste à vivre au moins "
            "égal au montant forfaitaire du revenu de solidarité active."
        ),
    },
    {
        "num": 11,
        "code_num": "R. 11",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Calcul de l'indemnité de résiliation et du préavis supplétif",
        "art_leg": "Art. 61, Art. 62, Art. 64",
        "base_ue": "Sécurité juridique",
        "texte": (
            "1. À défaut de stipulation contractuelle ou d'accord d'entreprise différent, l'indemnité supplétive de "
            "résiliation prévue à l'article 64, égale à un quart de mois de salaire brut par année complète "
            "d'ancienneté à compter de douze mois ininterrompus, est calculée sur le salaire mensuel brut moyen des "
            "douze derniers mois précédant la notification de la rupture, ou des trois derniers mois si cette formule "
            "est plus favorable au salarié. "
            "2. Les primes annuelles ou exceptionnelles versées au cours des trois derniers mois sont prises en compte "
            "au prorata temporis. "
            "3. L'employeur peut dispenser le salarié d'exécuter le préavis prévu à l'article 62 par notification écrite "
            "ou électronique, moyennant le maintien intégral du salaire correspondant jusqu'au terme du préavis."
        ),
    },
    {
        "num": 12,
        "code_num": "R. 12",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Rupture d'un commun accord, motifs écrits et inaptitude médicale",
        "art_leg": "Art. 63, Art. 65, Art. 75",
        "base_ue": "Conv. OIT n° 158",
        "texte": (
            "1. La rupture d'un commun accord prévue à l'article 63 est constatée par un écrit libre, papier ou "
            "électronique, signé par l'employeur et le salarié, précisant la date de cessation du contrat et le montant "
            "éventuel de l'indemnité convenue, sans formulaire administratif ni demande d'homologation. "
            "2. Lorsqu'un salarié demande par écrit la communication des motifs de son licenciement en application de "
            "l'article 65, l'employeur lui répond par écrit ou voie électronique dans un délai de quinze jours calendaires. "
            "3. L'inaptitude médicale au poste prévue à l'article 75 est constatée par un avis écrit unique d'un "
            "médecin du travail ou d'un médecin agréé après examen du salarié et échange avec l'employeur."
        ),
    },
    {
        "num": 13,
        "code_num": "R. 13",
        "livre": "Livre II — Embauche, contrat, bulletin de paie et rupture",
        "titre": "Solde de tout compte numérique et documents de fin de contrat",
        "art_leg": "Art. 70",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. À la date de cessation effective du contrat de travail, l'employeur met à disposition du salarié, par "
            "voie électronique par défaut ou via le portail numérique unique, un dossier unique de fin de contrat "
            "regroupant : le certificat de travail, l'attestation destinée à l'organisme d'assurance chômage transmise "
            "simultanément par flux automatisé, et le solde de tout compte numérique détaillant les sommes versées. "
            "2. Le reçu pour solde de tout compte peut être signé électroniquement par le salarié ; il a un effet "
            "libératoire pour les sommes qui y sont mentionnées s'il n'est pas dénoncé par écrit ou voie électronique "
            "dans un délai de six mois suivant sa signature."
        ),
    },
    # =========================================================================
    # LIVRE III — TEMPS DE TRAVAIL, REPOS ET CONGÉS
    # =========================================================================
    {
        "num": 14,
        "code_num": "R. 14",
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre": "Décompte simplifié du temps de travail journalier",
        "art_leg": "Art. 37, Art. 38, Art. 44",
        "base_ue": "Dir. 2003/88/CE ; CJUE C-55/18 CCOO",
        "texte": (
            "1. Pour satisfaire à l'obligation de suivi du temps de travail prévue à l'article 44, l'employeur recourt "
            "librement à un dispositif numérique ou déclaratif adapté à l'activité : auto-déclaration périodique par "
            "le salarié, badgeage électronique, relevé horaire intégré au logiciel métier ou tableau numérique partagé. "
            "2. Le dispositif doit permettre de consulter de manière objective et fiable la durée journalière et "
            "hebdomadaire de travail effectuée par chaque salarié concerné. "
            "3. Les relevés sont conservés sous forme numérique pendant trois ans et mis à disposition du salarié et "
            "de l'inspection du travail sur demande. Toute obligation d'affichage papier des horaires collectifs dans "
            "les locaux est supprimée."
        ),
    },
    {
        "num": 15,
        "code_num": "R. 15",
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre": "Respect des repos quotidien et hebdomadaire et du plafond moyen de 48 heures",
        "art_leg": "Art. 38, Art. 41, Art. 42, Art. 50",
        "base_ue": "Dir. 2003/88/CE",
        "texte": (
            "1. Le suivi prévu à l'article R. 14 vérifie le respect des planchers européens impératifs : onze heures "
            "consécutives de repos quotidien, une pause d'au moins vingt minutes lorsque le temps de travail quotidien "
            "dépasse six heures, trente-cinq heures consécutives de repos hebdomadaire (vingt-quatre heures auxquelles "
            "s'ajoutent onze heures de repos quotidien, sur une période de référence maximale de quatorze jours) et "
            "quarante-huit heures hebdomadaires en moyenne sur quatre mois, ou douze mois par accord collectif. "
            "2. En cas de dérogation sectorielle ou d'activité continue fondée sur l'article 50, le repos compensateur "
            "équivalent est attribué au plus tard dans les quatorze jours suivant la période concernée, sauf impossibilité "
            "objective donnant lieu à une protection appropriée."
        ),
    },
    {
        "num": 16,
        "code_num": "R. 16",
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre": "Opt-out individuel écrit au plafond de 48 heures hebdomadaires",
        "art_leg": "Art. 39",
        "base_ue": "Dir. 2003/88/CE (art. 22)",
        "texte": (
            "1. L'accord individuel écrit par lequel un salarié majeur consent à dépasser la durée moyenne de "
            "quarante-huit heures hebdomadaires en application de l'article 39 est établi sur formulaire libre, papier "
            "ou électronique, sans modèle administratif imposé. Il peut figurer dans un avenant distinct du contrat de "
            "travail et rappelle la faculté de révocation sans préjudice. "
            "2. Le salarié peut révoquer son consentement à tout moment par écrit ou message électronique moyennant un "
            "préavis d'un mois calendaire. "
            "3. L'employeur tient à jour une liste numérique simple des salariés ayant signé cet accord et du volume "
            "d'heures accompli, tenue à la disposition de l'inspection du travail qui peut limiter ou interdire le "
            "dépassement par décision motivée pour des raisons avérées de santé ou de sécurité."
        ),
    },
    {
        "num": 17,
        "code_num": "R. 17",
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre": "Travail de nuit à risques particuliers et temps de travail des jeunes",
        "art_leg": "Art. 43, Art. 48",
        "base_ue": "Dir. 2003/88/CE ; Dir. 94/33/CE",
        "texte": (
            "1. À défaut de définition par accord collectif, relèvent du plafond absolu de huit heures par période de "
            "vingt-quatre heures prévu à l'article 43, paragraphe 2, les travaux de nuit comportant des risques "
            "particuliers suivants : exposition à des agents cancérigènes, mutagènes, reprotoxiques ou à l'amiante, "
            "travaux en hauteur ou en espace confiné, conduite d'engins lourds ou de transports collectifs et travail "
            "isolé présentant un danger grave. "
            "2. Pour les jeunes de quinze à dix-huit ans mentionnés à l'article 48, la durée maximale de huit heures "
            "par jour et quarante heures par semaine, la pause de trente minutes au-delà de quatre heures trente et "
            "l'interdiction du travail de nuit s'appliquent strictement selon les limites de la directive 94/33/CE."
        ),
    },
    {
        "num": 18,
        "code_num": "R. 18",
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre": "Acquisition et report de quinze mois des congés payés en cas d'arrêt maladie",
        "art_leg": "Art. 45, Art. 46, Art. 47",
        "base_ue": "Dir. 2003/88/CE ; CJUE C-214/10 KHS",
        "texte": (
            "1. Les quatre semaines de congés payés annuels prévues à l'article 45 s'acquièrent pendant les périodes "
            "de travail effectif ainsi que pendant les arrêts de travail pour maladie ou accident, dans la stricte "
            "limite de ce plancher européen. "
            "2. Les droits à congés payés non pris du fait d'un arrêt maladie bénéficient d'une période de report "
            "plafonnée à quinze mois à compter de la fin de la période de référence au titre de laquelle ils ont été "
            "acquis. "
            "3. Dans le mois suivant la reprise du travail, l'employeur informe le salarié par voie électronique, "
            "notamment sur le bulletin de paie simplifié prévu à l'article R. 9, du nombre de jours reportés et de "
            "la date limite d'expiration au-delà de laquelle ces droits s'éteignent de plein droit."
        ),
    },
    {
        "num": 19,
        "code_num": "R. 19",
        "livre": "Livre III — Temps de travail, repos et congés",
        "titre": "Modalités simplifiées des congés familiaux et formules souples de travail",
        "art_leg": "Art. 30, Art. 35, Art. 36",
        "base_ue": "Dir. 92/85/CEE ; Dir. (UE) 2019/1158",
        "texte": (
            "1. Le salarié informe l'employeur par écrit ou voie électronique de la date et de la durée envisagées au "
            "moins quinze jours avant la prise du congé de paternité de dix jours ouvrables, un mois avant le début du "
            "congé parental individuel de quatre mois et dès que possible pour le congé d'aidant de cinq jours par an "
            "ou l'absence pour force majeure familiale. "
            "2. L'employeur qui refuse ou reporte une demande de congé parental fractionné ou de formule souple de "
            "travail au sens de l'article 30 notifie sa réponse écrite motivée par des raisons objectives de service "
            "dans un délai d'un mois. "
            "3. Aucun justificatif administratif redondant ne peut être exigé au-delà de la pièce attestant l'événement familial."
        ),
    },
    # =========================================================================
    # LIVRE IV — SANTÉ ET SÉCURITÉ AU TRAVAIL (STRICT PLANCHER UE)
    # =========================================================================
    {
        "num": 20,
        "code_num": "R. 20",
        "livre": "Livre IV — Santé et sécurité au travail (strict plancher UE)",
        "titre": "DUERP simplifié d'une page pour les PME de moins de 50 salariés",
        "art_leg": "Art. 77, Art. 78",
        "base_ue": "Dir. 89/391/CEE",
        "texte": (
            "1. Dans les entreprises de moins de cinquante salariés, l'obligation d'évaluation écrite des risques "
            "prévue à l'article 78 est intégralement satisfaite par l'établissement d'un document unique d'évaluation "
            "des risques professionnels (DUERP) simplifié tenant sur une page, papier ou numérique, recensant les "
            "risques principaux identifiés et les mesures concrètes de prévention retenues. "
            "2. Ces entreprises sont exonérées de tout formalisme lourd, de plan d'action annuel chiffré obligatoire, "
            "de dépôt sur un portail administratif et d'archivage de quarante ans hors expositions visées à l'article R. 22. "
            "3. Le DUERP est mis à jour uniquement lors d'un changement significatif des procédés, des équipements ou "
            "de l'organisation du travail, et tenu à la disposition des salariés et de l'inspection du travail."
        ),
    },
    {
        "num": 21,
        "code_num": "R. 21",
        "livre": "Livre IV — Santé et sécurité au travail (strict plancher UE)",
        "titre": "Renvoi direct aux valeurs limites (VLEP) et annexes techniques européennes",
        "art_leg": "Art. 82",
        "base_ue": "Dir. 89/391/CEE ; Dir. 98/24/CE ; Dir. 2004/37/CE",
        "texte": (
            "1. En application de l'article 82, les valeurs limites d'exposition professionnelle (VLEP) contraignantes "
            "et indicatives ainsi que les prescriptions techniques figurant aux annexes des directives européennes "
            "particulières prises en vertu de la directive 89/391/CEE et de la directive 2013/59/Euratom s'appliquent "
            "directement sans recopie en articles réglementaires nationaux. "
            "2. Le portail numérique unique prévu à l'article R. 2 publie un tableau consolidé et actualisé renvoyant "
            "directement aux valeurs limites en vigueur au Journal officiel de l'Union européenne. "
            "3. Le respect d'une norme européenne harmonisée (EN) ou d'une norme internationale pertinente emporte "
            "présomption simple de conformité aux exigences techniques correspondantes."
        ),
    },
    {
        "num": 22,
        "code_num": "R. 22",
        "livre": "Livre IV — Santé et sécurité au travail (strict plancher UE)",
        "titre": "Agents cancérigènes, mutagènes, reprotoxiques (CMR) et amiante",
        "art_leg": "Art. 78, Art. 82",
        "base_ue": "Dir. 2004/37/CE ; Dir. 2009/148/CE",
        "texte": (
            "1. Les travaux exposant à des agents cancérigènes, mutagènes ou reprotoxiques (directive 2004/37/CE) ou "
            "à l'amiante (directive 2009/148/CE) respectent strictement les valeurs limites d'exposition et les mesures "
            "de substitution ou de confinement en système clos fixées par ces directives dans leur version en vigueur. "
            "2. Les opérations exposant à l'amiante font l'objet d'une notification électronique préalable sur le portail "
            "numérique unique avant le début des travaux, dans les cas et conditions strictement prévus par la directive "
            "2009/148/CE. "
            "3. L'employeur tient sous forme numérique la liste des travailleurs exposés aux agents CMR, à l'amiante ou "
            "aux agents biologiques des groupes 3 et 4 et la conserve pendant quarante ans après la fin de l'exposition."
        ),
    },
    {
        "num": 23,
        "code_num": "R. 23",
        "livre": "Livre IV — Santé et sécurité au travail (strict plancher UE)",
        "titre": "Bruit, vibrations, rayonnements et vérification des équipements de travail",
        "art_leg": "Art. 79, Art. 82",
        "base_ue": "Dir. 2003/10/CE ; Dir. 2002/44/CE ; Dir. 2009/104/CE",
        "texte": (
            "1. Les valeurs d'exposition déclenchant l'action et les valeurs limites d'exposition relatives au bruit "
            "(80 dB(A), 85 dB(A) et plafond de 87 dB(A) de la directive 2003/10/CE), aux vibrations mécaniques "
            "(directive 2002/44/CE), aux champs électromagnétiques et aux rayonnements optiques ou ionisants sont "
            "strictement celles des directives européennes applicables. "
            "2. Conformément à la directive 2009/104/CE, les équipements de travail dont la sécurité dépend des "
            "conditions d'installation ou qui sont soumis à des détériorations susceptibles de créer des dangers font "
            "l'objet de vérifications périodiques effectuées par toute personne compétente, interne ou externe, selon "
            "la périodicité recommandée par le fabricant ou la norme européenne harmonisée applicable."
        ),
    },
    {
        "num": 24,
        "code_num": "R. 24",
        "livre": "Livre IV — Santé et sécurité au travail (strict plancher UE)",
        "titre": "Lieux de travail, équipements de protection individuelle et chantiers mobiles",
        "art_leg": "Art. 79, Art. 82",
        "base_ue": "Dir. 89/654/CEE ; Dir. 89/656/CEE ; Dir. 92/57/CEE",
        "texte": (
            "1. Les lieux de travail satisfont aux exigences essentielles de sécurité et d'hygiène de la directive "
            "89/654/CEE (issues de secours dégagées, aération, éclairage, installations sanitaires et températures "
            "adaptées à l'activité), sans norme dimensionnelle nationale surtransposée. "
            "2. Lorsque les risques ne peuvent être évités par une protection collective, l'employeur fournit "
            "gratuitement et entretient des équipements de protection individuelle portant le marquage CE conforme à "
            "la directive 89/656/CEE. "
            "3. Sur les chantiers temporaires ou mobiles où interviennent plusieurs entreprises, le maître d'ouvrage "
            "désigne un coordonnateur sécurité et établit un plan simplifié de sécurité dans les strictes limites de "
            "la directive 92/57/CEE."
        ),
    },
    {
        "num": 25,
        "code_num": "R. 25",
        "livre": "Livre IV — Santé et sécurité au travail (strict plancher UE)",
        "titre": "Visite médicale d'embauche réservée aux seuls postes à risques",
        "art_leg": "Art. 83",
        "base_ue": "Dir. 89/391/CEE (art. 14)",
        "texte": (
            "1. En application de l'article 83, la visite médicale d'embauche et le suivi médical périodique ne sont "
            "obligatoires que pour les salariés affectés à des postes exposés à un risque particulier identifié par "
            "le DUERP ou par une directive européenne (agents CMR, amiante, agents biologiques dangereux, rayonnements "
            "ionisants, bruit ou vibrations dépassant les seuils d'action, conduite d'engins dangereux et travail de nuit). "
            "2. Ce suivi est assuré, au libre choix de l'employeur, par un médecin du travail, un médecin agréé ou, "
            "sous protocole médical, par un infirmier en santé au travail, y compris par téléconsultation lorsque "
            "l'examen physique n'est pas requis. "
            "3. Toute visite d'embauche systématique et toute cotisation forfaitaire obligatoire à un service de santé "
            "au travail pour les postes sans risque particulier sont supprimées."
        ),
    },
    {
        "num": 26,
        "code_num": "R. 26",
        "livre": "Livre IV — Santé et sécurité au travail (strict plancher UE)",
        "titre": "Travaux interdits aux jeunes travailleurs et aux femmes enceintes",
        "art_leg": "Art. 6, Art. 35, Art. 84",
        "base_ue": "Dir. 94/33/CE ; Dir. 92/85/CEE",
        "texte": (
            "1. Les agents, procédés et travaux interdits aux jeunes de moins de dix-huit ans et aux salariées "
            "enceintes, accouchées ou allaitantes sont strictement ceux énumérés aux annexes des directives 94/33/CE "
            "et 92/85/CEE. "
            "2. Les jeunes en formation professionnelle peuvent être affectés à certains travaux réglementés nécessaires "
            "à leur apprentissage sous la surveillance d'une personne compétente, après simple déclaration électronique "
            "de l'employeur ou de l'établissement de formation sur le portail numérique unique, sans autorisation "
            "administrative préalable. "
            "3. Dès qu'une salariée informe l'employeur de sa grossesse, celui-ci évalue l'exposition du poste et "
            "procède aux aménagements ou au reclassement temporaire requis par l'article 35."
        ),
    },
    {
        "num": 27,
        "code_num": "R. 27",
        "livre": "Livre IV — Santé et sécurité au travail (strict plancher UE)",
        "titre": "Danger grave et imminent et liste simplifiée des accidents du travail",
        "art_leg": "Art. 78, Art. 80, Art. 81",
        "base_ue": "Dir. 89/391/CEE",
        "texte": (
            "1. Le salarié qui exerce son droit de retrait face à un danger grave et imminent au sens de l'article 81 "
            "en informe l'employeur ou son responsable par tout moyen verbal ou écrit sans formalisme particulier ; "
            "aucun registre spécial papier de danger grave et imminent n'est exigé. "
            "2. Conformément à l'article 78, paragraphe 2, et à la directive 89/391/CEE, l'employeur tient sous forme "
            "numérique la seule liste des accidents du travail ayant entraîné une incapacité de travail de plus de "
            "trois jours, alimentée automatiquement par les déclarations d'accident transmises à l'assurance maladie "
            "en application du principe posé à l'article R. 2."
        ),
    },
    # =========================================================================
    # LIVRE V — REPRÉSENTATION (CSE >= 50), NÉGOCIATION ET LICENCIEMENTS COLLECTIFS
    # =========================================================================
    {
        "num": 28,
        "code_num": "R. 28",
        "livre": "Livre V — Représentation (CSE >= 50), négociation et licenciements collectifs",
        "titre": "Scrutin électronique unique du comité social et économique (CSE >= 50)",
        "art_leg": "Art. 85, Art. 87",
        "base_ue": "Dir. 2002/14/CE",
        "texte": (
            "1. Dans les entreprises d'au moins cinquante salariés, l'élection quadriennale des représentants du "
            "personnel (CSE) s'organise selon un protocole électoral simplifié par scrutin électronique unique à un "
            "seul tour, ou à défaut par vote secret à l'urne, dans un délai de trente jours calendaires entre l'annonce "
            "du scrutin aux salariés et la clôture du vote. "
            "2. Tout salarié majeur disposant de six mois d'ancienneté peut déposer sa candidature librement par voie "
            "électronique jusqu'à dix jours avant le scrutin, sans parrainage ni monopole syndical. "
            "3. Sauf accord d'entreprise différent, le nombre de représentants titulaires est fixé à deux de 50 à 99 "
            "salariés, quatre de 100 à 249, six de 250 à 999 et neuf à partir de 1 000 salariés."
        ),
    },
    {
        "num": 29,
        "code_num": "R. 29",
        "livre": "Livre V — Représentation (CSE >= 50), négociation et licenciements collectifs",
        "titre": "Information-consultation simplifiée du CSE et crédit d'heures supplétif",
        "art_leg": "Art. 86, Art. 88, Art. 89, Art. 91",
        "base_ue": "Dir. 2002/14/CE",
        "texte": (
            "1. L'employeur transmet aux représentants élus les informations économiques et sociales prévues à "
            "l'article 86 par tout support numérique ordinaire, au moins sept jours avant la réunion de consultation, "
            "sans obligation de tenir une base de données économique, sociale et environnementale (BDESE) ni de "
            "financer des expertises ou des budgets de fonctionnement imposés. "
            "2. Les réunions peuvent se tenir en visioconférence de plein droit et font l'objet d'un relevé synthétique "
            "établi par voie électronique. "
            "3. Le temps de délégation supplétif prévu à l'article 89 est suivi par simple déclaration mensuelle du "
            "représentant. Les entreprises de moins de cinquante salariés organisent librement le dialogue social sans "
            "aucune instance obligatoire."
        ),
    },
    {
        "num": 30,
        "code_num": "R. 30",
        "livre": "Livre V — Représentation (CSE >= 50), négociation et licenciements collectifs",
        "titre": "Comité d'entreprise européen et information préalable au transfert d'entreprise",
        "art_leg": "Art. 56, Art. 59, Art. 90",
        "base_ue": "Dir. 2009/38/CE ; Dir. 2001/23/CE",
        "texte": (
            "1. Dans les entreprises et groupes de dimension communautaire relevant de l'article 90 (au moins mille "
            "salariés dans l'Espace économique européen et cent cinquante dans au moins deux États membres), les "
            "membres représentant les salariés en France au groupe spécial de négociation ou au comité d'entreprise "
            "européen sont désignés par les représentants élus ou, à défaut, élus par scrutin électronique simplifié "
            "selon les règles de l'article R. 28. "
            "2. En cas de transfert d'entreprise relevant des articles 56 à 59, le cédant et le cessionnaire "
            "communiquent par écrit ou voie électronique aux représentants du personnel ou, à défaut, aux salariés "
            "concernés, au moins quinze jours avant le transfert, la date, les motifs et les conséquences envisagées."
        ),
    },
    {
        "num": 31,
        "code_num": "R. 31",
        "livre": "Livre V — Représentation (CSE >= 50), négociation et licenciements collectifs",
        "titre": "Dépôt numérique des accords d'entreprise et référendum direct",
        "art_leg": "Art. 92, Art. 93, Art. 94, Art. 95",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. Tout accord d'entreprise signé conformément à l'article 92 est déposé en un fichier numérique unique "
            "sur le portail prévu à l'article R. 2. Ce dépôt délivre un récépissé instantané et confère à l'accord "
            "une opposabilité immédiate dès la date qu'il fixe, sans contrôle de légalité ni agrément administratif "
            "préalable. "
            "2. Lorsque l'employeur soumet un projet d'accord à la consultation directe des salariés par référendum, "
            "le texte est communiqué au moins quinze jours avant le scrutin électronique ou secret, organisé dans des "
            "conditions garantissant la confidentialité du vote. "
            "3. Les parties peuvent demander lors du dépôt l'occultation des éléments couverts par le secret des affaires."
        ),
    },
    {
        "num": 32,
        "code_num": "R. 32",
        "livre": "Livre V — Représentation (CSE >= 50), négociation et licenciements collectifs",
        "titre": "Notification dématérialisée à la DREETS des licenciements collectifs",
        "art_leg": "Art. 71, Art. 72, Art. 73, Art. 74",
        "base_ue": "Dir. 98/59/CE",
        "texte": (
            "1. Pour tout projet de licenciement collectif atteignant les seuils européens de l'article 71, l'employeur "
            "transmet à la direction régionale de l'économie, de l'emploi, du travail et des solidarités (DREETS), via "
            "le portail numérique unique, une notification électronique contenant les informations mentionnées à "
            "l'article 72 et un état synthétique de la consultation des représentants du personnel. "
            "2. Une copie électronique est adressée simultanément aux représentants du personnel, qui peuvent transmettre "
            "leurs observations sur le portail. "
            "3. Conformément à la directive 98/59/CE, les licenciements prennent effet au plus tôt trente jours "
            "calendaires après cette notification ; la DREETS ne peut exiger ni plan de sauvegarde de l'emploi ni "
            "homologation administrative."
        ),
    },
    {
        "num": 33,
        "code_num": "R. 33",
        "livre": "Livre V — Représentation (CSE >= 50), négociation et licenciements collectifs",
        "titre": "Transparence salariale : reporting limité aux seuils européens (>= 100 / 250)",
        "art_leg": "Art. 9, Art. 10",
        "base_ue": "Dir. (UE) 2023/970",
        "texte": (
            "1. En application de l'article 10 et de la directive (UE) 2023/970, l'obligation de déclaration des écarts "
            "de rémunération entre femmes et hommes s'applique exclusivement aux entreprises atteignant les seuils "
            "européens : chaque année pour les entreprises d'au moins deux cent cinquante salariés, et tous les trois "
            "ans pour celles comptant entre cent et deux cent quarante-neuf salariés. "
            "2. Les entreprises de moins de cent salariés sont intégralement dispensées de tout reporting ou index "
            "d'égalité professionnelle. "
            "3. Les indicateurs strictement requis par l'article 9 de la directive précitée sont transmis sur le "
            "portail numérique unique. Toute demande individuelle d'un salarié au titre de l'article 10 reçoit une "
            "réponse écrite dans un délai de deux mois."
        ),
    },
    {
        "num": 34,
        "code_num": "R. 34",
        "livre": "Livre V — Représentation (CSE >= 50), négociation et licenciements collectifs",
        "titre": "Évaluation conjointe des rémunérations en cas d'écart injustifié",
        "art_leg": "Art. 10",
        "base_ue": "Dir. (UE) 2023/970 (art. 10)",
        "texte": (
            "1. L'évaluation conjointe des rémunérations avec les représentants du personnel prévue par la directive "
            "(UE) 2023/970 n'est obligatoire que lorsque le rapport transmis en application de l'article R. 33 révèle "
            "cumulativement un écart moyen de rémunération d'au moins cinq pour cent dans une catégorie de travailleurs, "
            "que cet écart n'est pas justifié par des critères objectifs et non sexistes et qu'il n'a pas été corrigé "
            "dans les six mois suivant la transmission du rapport. "
            "2. L'évaluation conjointe donne lieu à un plan d'action concis, librement défini par l'employeur et les "
            "représentants du personnel, mis à disposition des salariés et de l'inspection du travail sur demande."
        ),
    },
    # =========================================================================
    # LIVRE VI — PLATEFORMES, DÉTACHEMENT, PRUD'HOMMES ET INSPECTION DU TRAVAIL
    # =========================================================================
    {
        "num": 35,
        "code_num": "R. 35",
        "livre": "Livre VI — Plateformes, détachement, prud'hommes et inspection du travail",
        "titre": "Plateformes numériques : déclaration simplifiée et révision humaine des décisions",
        "art_leg": "Art. 2",
        "base_ue": "Dir. (UE) 2024/2831",
        "texte": (
            "1. En application de l'article 2 et de la directive (UE) 2024/2831, toute plateforme de travail numérique "
            "opérant en France effectue une déclaration électronique annuelle simplifiée sur le portail numérique "
            "unique indiquant le nombre moyen de personnes actives et les conditions générales d'intervention. "
            "2. Elle met à disposition de chaque personne exécutant un travail une notice numérique claire décrivant "
            "les paramètres principaux des systèmes automatisés de surveillance ou de décision. "
            "3. Toute décision de restriction, suspension ou clôture de compte doit faire l'objet d'un réexamen "
            "humain motivé dans un délai maximal de deux semaines à compter de la demande présentée via le canal "
            "sécurisé de la plateforme."
        ),
    },
    {
        "num": 36,
        "code_num": "R. 36",
        "livre": "Livre VI — Plateformes, détachement, prud'hommes et inspection du travail",
        "titre": "Détachement transnational : déclaration préalable unique et personne de contact",
        "art_leg": "Art. 32",
        "base_ue": "Dir. 96/71/CE ; Dir. 2014/67/UE ; Dir. (UE) 2018/957",
        "texte": (
            "1. Conformément à l'article 32 et dans les strictes limites de l'article 9 de la directive 2014/67/UE, "
            "l'employeur établi hors de France qui détache temporairement un salarié adresse, avant le début de la "
            "prestation, une déclaration électronique unique sur le portail numérique mentionné à l'article R. 2, "
            "précisant l'identité du prestataire, le nombre et l'identité des salariés détachés, la durée prévue, le "
            "lieu de la prestation et la personne de contact désignée. "
            "2. La prolongation du régime de détachement de douze à dix-huit mois s'opère par notification motivée "
            "sur le même portail avant le terme du douzième mois. "
            "3. Seuls les justificatifs de rémunération et de temps de travail sont tenus à disposition sous format "
            "numérique, en français ou en anglais."
        ),
    },
    {
        "num": 37,
        "code_num": "R. 37",
        "livre": "Livre VI — Plateformes, détachement, prud'hommes et inspection du travail",
        "titre": "Saisine numérique simplifiée de la juridiction du travail et barème indemnitaire",
        "art_leg": "Art. 67, Art. 76, Art. 97, Art. 98",
        "base_ue": "Sécurité juridique",
        "texte": (
            "1. Le conseil de prud'hommes ou la chambre sociale du tribunal judiciaire visée à l'article 98 est saisi "
            "par requête électronique simplifiée sur le portail de la justice, accompagnée des pièces numérisées et "
            "de l'exposé succinct des demandes. "
            "2. Sauf demande conjointe de conciliation, le dossier est orienté immédiatement vers la mise en état "
            "numérique afin de permettre un jugement au fond dans le délai cible de six mois. "
            "3. Hors les cas de nullité impérative de l'article 66 ouvrant droit à réparation intégrale, le juge "
            "applique le barème lisible de l'article 67 plafonné à un demi-mois de salaire brut par année d'ancienneté "
            "dans la limite absolue de six mois de salaire brut."
        ),
    },
    {
        "num": 38,
        "code_num": "R. 38",
        "livre": "Livre VI — Plateformes, détachement, prud'hommes et inspection du travail",
        "titre": "Médiation, arbitrage conventionnel et homologation rapide",
        "art_leg": "Art. 97, Art. 98",
        "base_ue": "Sécurité juridique",
        "texte": (
            "1. L'accord issu d'une médiation conventionnelle ou la sentence arbitrale rendue en application de "
            "l'article 97 peut être soumis par voie électronique au président de la juridiction compétente aux fins "
            "d'homologation ou d'exequatur. "
            "2. Le juge statue sur pièces dans un délai de quinze jours calendaires, en vérifiant uniquement le "
            "respect de l'ordre public impératif du présent code. "
            "3. La saisine d'un médiateur suspend le cours de la prescription des articles 60 et 76 à compter de "
            "l'acceptation écrite de la médiation par les deux parties et jusqu'à son terme constaté par écrit."
        ),
    },
    {
        "num": 39,
        "code_num": "R. 39",
        "livre": "Livre VI — Plateformes, détachement, prud'hommes et inspection du travail",
        "titre": "Contrôle ciblé de l'inspection du travail, rescrit et droit à l'erreur",
        "art_leg": "Art. 96",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. Les agents de contrôle de l'inspection du travail concentrent leurs contrôles sur la sécurité physique "
            "des travailleurs, la lutte contre le travail forcé ou illégal et le respect des planchers impératifs du "
            "droit de l'Union européenne. "
            "2. Tout employeur peut solliciter via le portail numérique unique un rescrit social portant sur "
            "l'application d'une règle du présent code ; la réponse est rendue sous trente jours et est opposable à "
            "l'administration dans les conditions de l'article R. 2. "
            "3. Hors discriminations, harcèlement, représailles, travail dissimulé ou danger grave et imminent, tout "
            "premier manquement de faible gravité commis de bonne foi fait l'objet d'une mise en demeure accordant un "
            "délai de régularisation de quinze à soixante jours avant toute proposition d'amende."
        ),
    },
    {
        "num": 40,
        "code_num": "R. 40",
        "livre": "Livre VI — Plateformes, détachement, prud'hommes et inspection du travail",
        "titre": "Procédure contradictoire et plafond des amendes administratives",
        "art_leg": "Art. 99, Art. 104, Art. 105",
        "base_ue": "Sécurité juridique",
        "texte": (
            "1. Lorsque l'autorité administrative envisage de prononcer une amende administrative sur le fondement "
            "de l'article 104, elle notifie par voie électronique à l'employeur les faits reprochés, la règle violée "
            "et le montant envisagé, en lui ouvrant un délai de quinze jours calendaires pour présenter ses observations. "
            "2. Le montant prononcé respecte strictement les plafonds légaux de quatre mille euros par salarié concerné "
            "(dix mille euros pour les manquements aux articles 7, 9, 10 et 12) et de cinquante mille euros pour les "
            "manquements ne concernant pas des salariés déterminés, avec minoration obligatoire pour les entreprises "
            "de moins de cinquante salariés de bonne foi. "
            "3. En cas de concours de sanctions, le montant cumulé ne peut excéder le plafond le plus élevé encouru."
        ),
    },
    {
        "num": 41,
        "code_num": "R. 41",
        "livre": "Livre VI — Plateformes, détachement, prud'hommes et inspection du travail",
        "titre": "Table de concordance des valeurs de référence hors Code du travail",
        "art_leg": "Art. 106",
        "base_ue": "Sécurité juridique",
        "texte": (
            "1. Avant l'entrée en vigueur du présent code, la table de concordance prévue à l'article 106 est publiée "
            "par décret en Conseil d'État et mise en ligne sur le portail numérique unique. "
            "2. Elle substitue, dans les seuls textes extérieurs au présent code (sécurité sociale, fiscalité, aides "
            "publiques et action sociale), la valeur horaire de référence revalorisée chaque 1er janvier selon l'indice "
            "des prix à la consommation hors tabac et la durée de référence de trente-cinq heures hebdomadaires et "
            "mille six cent sept heures annuelles. "
            "3. Cette table est purement technique et ne crée aucune obligation de salaire minimal ni de durée du "
            "travail dans les relations entre employeurs et salariés."
        ),
    },
    # =========================================================================
    # LIVRE VII — DISPOSITIONS TRANSITOIRES, ABROGATIONS ET ENTRÉE EN VIGUEUR
    # =========================================================================
    {
        "num": 42,
        "code_num": "R. 42",
        "livre": "Livre VII — Dispositions transitoires, abrogations et entrée en vigueur",
        "titre": "Maintien transitoire limité aux seules transpositions UE sectorielles non reprises",
        "art_leg": "Art. 103",
        "base_ue": "Sécurité juridique UE",
        "texte": (
            "1. En application de l'article 103, paragraphe 1, le portail numérique unique publie, avant l'entrée en "
            "vigueur du présent code, la liste limitative des dispositions réglementaires sectorielles transposant un "
            "acte spécifique de l'Union européenne non repris par le présent code, notamment dans les transports "
            "routiers, ferroviaires, aériens et maritimes. "
            "2. Ces dispositions demeurent temporairement applicables dans la stricte mesure requise par le droit de "
            "l'Union européenne jusqu'à leur codification dans le code sectoriel correspondant, qui intervient au plus "
            "tard dans les vingt-quatre mois suivant l'entrée en vigueur du présent code."
        ),
    },
    {
        "num": 43,
        "code_num": "R. 43",
        "livre": "Livre VII — Dispositions transitoires, abrogations et entrée en vigueur",
        "titre": "Transfert des dispositions réglementaires hors droit du travail",
        "art_leg": "Art. 103",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. Les dispositions réglementaires relatives à l'assurance chômage, à l'indemnisation des demandeurs "
            "d'emploi, au service public de l'emploi et à la formation professionnelle initiale sont transférées, à "
            "droit constant et sans formalité nouvelle pour les employeurs, vers les parties réglementaires du code "
            "de la sécurité sociale et du code de l'éducation. "
            "2. Ce transfert ne peut en aucun cas rétablir au sein de ces codes une obligation déclarative, un registre "
            "ou un seuil d'effectif supprimé par le présent code, sous peine d'inopposabilité dans les conditions "
            "prévues à l'article R. 1."
        ),
    },
    {
        "num": 44,
        "code_num": "R. 44",
        "livre": "Livre VII — Dispositions transitoires, abrogations et entrée en vigueur",
        "titre": "Abrogation des 7 085 articles réglementaires antérieurs et extinction des circulaires",
        "art_leg": "Art. 1, Art. 103",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. À la date d'entrée en vigueur du présent code, l'intégralité des sept mille quatre-vingt-cinq articles "
            "réglementaires (R., D. et A.) des huit parties de l'ancien code du travail est abrogée, sous la seule "
            "réserve transitoire strictement définie à l'article R. 42. "
            "2. Sont simultanément abrogés tous les arrêtés d'application, décisions techniques, instructions de la "
            "DGT, circulaires ministérielles et questions-réponses administratives pris pour l'application de l'ancien "
            "code. "
            "3. Tout acte infra-réglementaire résiduel non consolidé sur le portail numérique unique s'éteint "
            "automatiquement à l'expiration du délai de douze mois prévu à l'article R. 1."
        ),
    },
    {
        "num": 45,
        "code_num": "R. 45",
        "livre": "Livre VII — Dispositions transitoires, abrogations et entrée en vigueur",
        "titre": "Entrée en vigueur et audit annuel anti-inflation normative",
        "art_leg": "Art. 1, Art. 103",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. La présente partie réglementaire entre en vigueur à la même date que la partie législative du code du "
            "travail minimal, soit douze mois après sa promulgation, à l'exception des articles R. 2, R. 41 et R. 42 "
            "qui entrent en vigueur dès la publication du présent décret afin d'assurer le déploiement du portail "
            "numérique unique et de la table de concordance. "
            "2. Chaque année au 1er mars, un rapport public automatisé publié sur le portail recense le nombre exact "
            "d'articles réglementaires, le nombre de mots et toute création de formalité, afin de garantir le respect "
            "permanent du verrou anti-rebureaucratisation institué à l'article R. 1."
        ),
    },
]
