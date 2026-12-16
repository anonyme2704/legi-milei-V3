#!/usr/bin/env python3
"""
Prototype de Partie réglementaire minimale du Code général des impôts & procédures fiscales (R. 1 à R. 35).

Remplace les 2 704 articles réglementaires actuels (CGI Annexes I, II, III, IV + LPF R/D/A, -98,71 %)
tout en garantissant une applicabilité opérationnelle immédiate, le strict respect du plancher
européen sans surtransposition et un verrou anti-rebureaucratisation fiscale.
"""
from __future__ import annotations

ARTICLES_R: list[dict] = [
    # =========================================================================
    # LIVRE I — VERROU ANTI-REBUREAUCRATISATION FISCALE ET PORTAIL UNIQUE
    # =========================================================================
    {
        "num": 1,
        "code_num": "R. 1",
        "livre": "Livre I — Verrou anti-rebureaucratisation fiscale et portail unique",
        "titre": "Verrou anti-rebureaucratisation fiscale et fin du BOFiP normatif",
        "art_leg": "Art. 1, Art. 49, Art. 59",
        "base_ue": "Anti-bureaucratie ; Art. 34 Constitution",
        "texte": (
            "1. Aucun décret, arrêté, circulaire ou instruction administrative, notamment publiée au Bulletin officiel "
            "des finances publiques (BOFiP), ne peut créer une obligation déclarative, une liasse fiscale supplémentaire, "
            "un formulaire impératif ou une condition de fond ou de forme non expressément inscrite dans la partie "
            "législative du présent code ou dans une directive ou un règlement de l'Union européenne. "
            "2. Le BOFiP est régi par une opposabilité asymétrique stricte : il protège le contribuable de bonne foi "
            "qui s'y conforme au jour de l'opération, mais ne peut jamais fonder une imposition ou un redressement. "
            "3. Toutes les instructions administratives et commentaires doctrinaux non expressément consolidés sur le "
            "portail mentionné à l'article R. 2 sont abrogés de plein droit à l'expiration d'un délai de douze mois."
        ),
    },
    {
        "num": 2,
        "code_num": "R. 2",
        "livre": "Livre I — Verrou anti-rebureaucratisation fiscale et portail unique",
        "titre": "Portail fiscal numérique unique et principe « dites-le-nous une fois »",
        "art_leg": "Art. 10, Art. 45, Art. 48",
        "base_ue": "Anti-bureaucratie",
        "texte": (
            "1. L'ensemble des déclarations fiscales, options, paiements, demandes de rescrit, de remboursement et "
            "réclamations prévus par le présent code s'effectue par voie électronique sur un portail fiscal numérique "
            "unique public, gratuit et accessible par interface de programmation ouverte. "
            "2. En application du principe « dites-le-nous une fois », aucune donnée déjà détenue par une administration "
            "fiscale, sociale ou douanière ne peut être redemandée au contribuable. "
            "3. Chaque dépôt ou notification sur le portail délivre instantanément un récépissé électronique horodaté "
            "faisant foi de la date de transmission, en remplacement de tout envoi postal recommandé ou formulaire papier "
            "imposé par des textes antérieurs."
        ),
    },
    {
        "num": 3,
        "code_num": "R. 3",
        "livre": "Livre I — Verrou anti-rebureaucratisation fiscale et portail unique",
        "titre": "Computation des délais fiscaux et publication en données ouvertes",
        "art_leg": "Art. 11, Art. 45, Art. 46",
        "base_ue": "Règl. (CEE, Euratom) 1182/71 ; Art. 14 & 15 DDHC",
        "texte": (
            "1. Sauf disposition spéciale du présent code, les délais fiscaux exprimés en jours, mois ou années sont "
            "computés conformément au règlement (CEE, Euratom) n° 1182/71 du Conseil ; tout délai expirant un samedi, "
            "un dimanche ou un jour férié légal est prorogé au premier jour ouvrable suivant. "
            "2. La domiciliation fiscale mentionnée à l'article 11 s'apprécie au vu des justificatifs usuels de foyer "
            "ou de séjour de plus de cent quatre-vingt-trois jours, sans déclaration préalable de départ. "
            "3. Avant le 31 mars de chaque année, le ministère chargé du budget publie en données ouvertes, conformément "
            "aux articles 45 et 46, le rendement exact, le coût de collecte et l'affectation budgétaire de chaque impôt."
        ),
    },
    {
        "num": 4,
        "code_num": "R. 4",
        "livre": "Livre I — Verrou anti-rebureaucratisation fiscale et portail unique",
        "titre": "Mise en œuvre du bouclier anti-confiscatoire à 50 %",
        "art_leg": "Art. 2",
        "base_ue": "Art. 13 & 17 DDHC",
        "texte": (
            "1. Pour l'application du plafonnement à 50 % prévu à l'article 2, le contribuable dépose sur le portail "
            "mentionné à l'article R. 2 une demande dématérialisée unique récapitulant ses revenus réalisés ou encaissés "
            "et les impositions acquittées au titre de l'année considérée, à l'exclusion des plus-values latentes. "
            "2. L'administration contrôle automatiquement ces éléments à partir des données dont elle dispose déjà "
            "sans exiger d'attestation papier redondante. "
            "3. L'excédent constaté est restitué par virement bancaire dans un délai maximal de trente jours suivant "
            "la validation de la demande ou imputé, au choix du contribuable, sur les acomptes de l'année en cours, "
            "avec intérêts moratoires automatiques en cas de dépassement."
        ),
    },
    # =========================================================================
    # LIVRE II — IMPÔT SUR LE REVENU, IS ET FISCALITÉ DU CAPITAL
    # =========================================================================
    {
        "num": 5,
        "code_num": "R. 5",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Déclaration préremplie unique en une page, prélèvement à la source et acompte",
        "art_leg": "Art. 3, Art. 4, Art. 10",
        "base_ue": "Simplification déclarative",
        "texte": (
            "1. La déclaration annuelle d'impôt sur le revenu est réduite à un formulaire prérempli unique tenant sur "
            "une page, intégrant automatiquement l'abattement universel de 15 000 euros par part prévu à l'article 3 "
            "et l'option forfaitaire de 10 % pour frais professionnels mentionnée à l'article 4. "
            "2. Les foyers ne percevant que des revenus transmis par des tiers bénéficient de la déclaration automatique "
            "tacite sans aucune formalité. "
            "3. L'impôt est recouvré par prélèvement à la source contemporain ou, pour les revenus non soumis à retenue, "
            "par acompte mensuel ou trimestriel librement modulable en ligne sur le portail prévu à l'article R. 2 "
            "avec effet immédiat au mois suivant."
        ),
    },
    {
        "num": 6,
        "code_num": "R. 6",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Prélèvement forfaitaire unique (15 %) et plus-values mobilières et immobilières",
        "art_leg": "Art. 5, Art. 6, Art. 7",
        "base_ue": "Simplification épargne et patrimoine",
        "texte": (
            "1. Le prélèvement forfaitaire unique libératoire de 15 % prévu à l'article 5 est prélevé à la source par "
            "l'établissement payeur établi en France ou déclaré en une ligne sur le formulaire unique mentionné à "
            "l'article R. 5 ; l'option pour le barème de l'article 3 s'exerce par simple case à cocher. "
            "2. L'exonération des plus-values de cession de titres détenus depuis plus de dix ans et celle de la "
            "résidence principale ou des immeubles détenus depuis plus de quinze ans prévues aux articles 5 et 6 "
            "s'appliquent de plein droit, l'indexation sur l'inflation étant calculée selon l'indice officiel des prix "
            "à la consommation publié par l'INSEE. "
            "3. En application de l'article 7, toute déclaration patrimoniale au titre de l'impôt sur la fortune "
            "immobilière est définitivement supprimée."
        ),
    },
    {
        "num": 7,
        "code_num": "R. 7",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Successions, assurance-vie, transmission d'entreprises et dons",
        "art_leg": "Art. 8, Art. 44",
        "base_ue": "Protection de l'épargne familiale",
        "texte": (
            "1. La déclaration de succession ou de donation et celle afférente aux contrats d'assurance-vie mentionnées "
            "à l'article 8 sont déposées par voie dématérialisée sur le portail prévu à l'article R. 2, qui applique "
            "automatiquement les exonérations entre époux ou partenaires liés par un pacte civil de solidarité et les "
            "abattements de 500 000 euros en ligne directe ou de 152 500 euros pour les autres bénéficiaires. "
            "2. L'exonération intégrale de transmission d'entreprises prévue à l'article 8 est acquise sur dépôt d'un "
            "engagement unique de poursuite d'activité pendant quatre ans, sans attestation annuelle intermédiaire. "
            "3. La déduction des dons prévue à l'article 44 est justifiée par le seul reçu électronique standardisé "
            "délivré par l'organisme bénéficiaire."
        ),
    },
    {
        "num": 8,
        "code_num": "R. 8",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Liasse fiscale PME réduite à un bilan, un compte de résultat et un FEC unique",
        "art_leg": "Art. 13, Art. 15, Art. 24",
        "base_ue": "Anti-bureaucratie PME",
        "texte": (
            "1. La liasse fiscale des petites et moyennes entreprises est strictement réduite à deux états : un bilan "
            "simplifié et un compte de résultat, accompagnés sur demande en cas de contrôle du seul fichier des "
            "écritures comptables (FEC) standardisé unique. Tous les tableaux annexes redondants des anciens formulaires "
            "sont supprimés. "
            "2. Le taux normal de 20 % et le taux réduit PME de 15 % jusqu'à 100 000 euros prévus à l'article 13 sont "
            "liquidés automatiquement sur le portail mentionné à l'article R. 2, sans aucune déclaration au titre des "
            "impôts de production abrogés à l'article 15. "
            "3. L'option pour la transparence fiscale des sociétés de moins de cinquante salariés prévue à l'article 24 "
            "s'exerce en un clic sur le portail avant la clôture du premier exercice concerné."
        ),
    },
    {
        "num": 9,
        "code_num": "R. 9",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Amortissement libre immédiat à 100 % et report déficitaire illimité",
        "art_leg": "Art. 14, Art. 16",
        "base_ue": "Compétitivité industrielle",
        "texte": (
            "1. L'amortissement libre et immédiat à 100 % des machines, équipements industriels, logiciels, matériels "
            "de recherche et investissements productifs neufs prévu à l'article 14 s'exerce directement par inscription "
            "en charge au compte de résultat de l'exercice d'acquisition, sans tableau d'amortissement fiscal dérogatoire "
            "ni agrément administratif préalable. "
            "2. Le report en avant sans limitation de durée ni de montant des déficits fiscaux prévu à l'article 16 "
            "s'opère par simple report automatique de ligne sur le compte de résultat déposé sur le portail prévu à "
            "l'article R. 2. "
            "3. L'option pour le report en arrière sur les trois exercices précédents (carry-back) s'exerce sur le "
            "portail et génère une créance immédiatement imputable sur l'impôt sur les sociétés ou remboursable sous "
            "trente jours en cas de cessation."
        ),
    },
    {
        "num": 10,
        "code_num": "R. 10",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Application directe des conventions fiscales et directives Mère-Fille et Intérêts-Redevances",
        "art_leg": "Art. 11, Art. 17, Art. 22",
        "base_ue": "Dir. 2011/96/UE (Mère-Fille) ; Dir. 2003/49/CE (Intérêts-Redevances)",
        "texte": (
            "1. Les exonérations d'impôt sur les sociétés et de retenue à la source prévues par les conventions fiscales "
            "bilatérales mentionnées à l'article 11, par la directive 2011/96/UE (Mère-Fille) transposée à l'article 17 "
            "et par la directive 2003/49/CE (Intérêts-Redevances) transposée à l'article 22 s'appliquent directement "
            "lors du versement, sans formulaires papier redondants ni demande de remboursement a posteriori. "
            "2. Il suffit à l'établissement payeur de conserver une attestation électronique unique de résidence fiscale "
            "et de qualité de bénéficiaire effectif, valable trois ans sauf changement de situation. "
            "3. Conformément à l'article 17, aucune réintégration de quote-part de frais et charges n'est exigée au "
            "titre des dividendes éligibles."
        ),
    },
    {
        "num": 11,
        "code_num": "R. 11",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Intégration fiscale simplifiée et directive Fusions (2009/133/CE)",
        "art_leg": "Art. 18",
        "base_ue": "Dir. 2009/133/CE (Fusions)",
        "texte": (
            "1. L'option pour la consolidation fiscale des groupes détenus à au moins 75 % prévue à l'article 18 "
            "s'effectue par notification électronique unique de la société mère sur le portail mentionné à l'article R. 2 "
            "avant la clôture de l'exercice, accompagnée de la liste des filiales intégrées et de leur accord dématérialisé. "
            "2. Les opérations de fusion, scission, apport partiel d'actifs et échange d'actions bénéficient directement "
            "de la neutralité fiscale de la directive 2009/133/CE mentionnée à l'article 18, sans agrément préalable "
            "ni formulaires papier redondants. "
            "3. Le suivi des valeurs fiscales des actifs apportés est assuré directement par le fichier des écritures "
            "comptables mentionné à l'article R. 8, sans état de suivi papier distinct."
        ),
    },
    {
        "num": 12,
        "code_num": "R. 12",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Modalités d'application directe de la directive ATAD (2016/1164/UE)",
        "art_leg": "Art. 12, Art. 19, Art. 20",
        "base_ue": "Dir. (UE) 2016/1164 (ATAD) ; Dir. (UE) 2017/952",
        "texte": (
            "1. La limitation de déduction des surcoûts d'emprunt nets au plus élevé de 30 % de l'EBITDA fiscal ou de "
            "3 000 000 euros prévue à l'article 19 et les règles anti-abus et hybrides prévues à l'article 20 "
            "s'appliquent directement selon les définitions de la directive (UE) 2016/1164 (ATAD) et de la directive "
            "(UE) 2017/952, sans formulaires papier redondants. "
            "2. Les entreprises autonomes exemptées au titre de l'article 19 sont dispensées de tout état déclaratif "
            "spécifique relatif aux charges financières. "
            "3. L'échelonnement sur cinq ans de l'imposition à la sortie des actifs d'entreprises au sein de l'Espace "
            "économique européen prévu à l'article 12 est accordé de plein droit sur simple option électronique, aucune "
            "formalité d'exit tax ne subsistant pour les personnes physiques."
        ),
    },
    {
        "num": 13,
        "code_num": "R. 13",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Déclaration GloBE Pilier 2 réservée aux groupes >= 750 000 000 €",
        "art_leg": "Art. 21",
        "base_ue": "Dir. (UE) 2022/2523 (Pilier 2)",
        "texte": (
            "1. Les obligations déclaratives afférentes à l'impôt minimal mondial de 15 % prévu à l'article 21 "
            "s'appliquent exclusivement aux entités constitutives des groupes dont le chiffre d'affaires consolidé "
            "atteint au moins 750 000 000 euros, au strict périmètre de la directive (UE) 2022/2523. "
            "2. La déclaration d'information GloBE est déposée au format numérique standardisé de l'Union européenne "
            "sur le portail mentionné à l'article R. 2, sans formulaires papier redondants ; le dépôt par l'entité mère "
            "ultime dans un État membre dispensant les entités françaises de tout dépôt redondant. "
            "3. Les petites, moyennes et entreprises de taille intermédiaire situées sous le seuil de 750 000 000 euros "
            "sont intégralement dispensées de toute déclaration ou attestation négative."
        ),
    },
    {
        "num": 14,
        "code_num": "R. 14",
        "livre": "Livre II — Impôt sur le revenu, IS et fiscalité du capital",
        "titre": "Documentation prix de transfert OCDE et accord préalable en six mois",
        "art_leg": "Art. 23",
        "base_ue": "Principes directeurs OCDE",
        "texte": (
            "1. Pour l'application de l'article 23, la documentation des prix de transfert suit exclusivement le format "
            "standardisé de l'OCDE (fichier principal et fichier local) et n'est exigible que des entreprises dépassant "
            "les seuils internationaux applicables aux grands groupes, sans déclaration annuelle papier supplémentaire. "
            "2. Toute entreprise peut solliciter en ligne sur le portail prévu à l'article R. 2 un accord préalable de "
            "prix de transfert en déposant une présentation synthétique de sa méthode de valorisation de pleine concurrence. "
            "3. L'administration instruit la demande et notifie sa décision motivée dans le délai maximal de six mois "
            "fixé à l'article 23, l'accord conclu étant pleinement opposable pendant cinq exercices."
        ),
    },
    # =========================================================================
    # LIVRE III — TVA AU STRICT PLANCHER EUROPÉEN ET FISCALITÉ LOCALE
    # =========================================================================
    {
        "num": 15,
        "code_num": "R. 15",
        "livre": "Livre III — TVA au strict plancher européen et fiscalité locale",
        "titre": "Déclaration périodique unique de TVA et franchise en base PME (Dir. 2020/285)",
        "art_leg": "Art. 25, Art. 26, Art. 27",
        "base_ue": "Dir. 2006/112/CE ; Dir. (UE) 2020/285",
        "texte": (
            "1. Les assujettis redevables de la taxe sur la valeur ajoutée déposent sur le portail prévu à l'article R. 2 "
            "une déclaration périodique unique dématérialisée, mensuelle ou, sur option lorsque la taxe annuelle exigible "
            "est inférieure à 4 000 euros, trimestrielle, distinguant exclusivement le taux normal de 20 % et le taux "
            "réduit de 5,5 % fixés à l'article 26. "
            "2. Les petites entreprises bénéficiant de la franchise en base harmonisée jusqu'à 85 000 euros en France et "
            "100 000 euros dans l'Union européenne prévue à l'article 27 et par la directive (UE) 2020/285 sont dispensées "
            "de toute déclaration périodique de TVA. "
            "3. Leurs factures portent la mention « TVA non applicable — franchise en base », l'option pour la taxation "
            "s'exerçant en ligne."
        ),
    },
    {
        "num": 16,
        "code_num": "R. 16",
        "livre": "Livre III — TVA au strict plancher européen et fiscalité locale",
        "titre": "Remboursement automatique de crédit de TVA sous trente jours et intérêts moratoires",
        "art_leg": "Art. 28",
        "base_ue": "Art. 183 dir. 2006/112/CE",
        "texte": (
            "1. Tout crédit de TVA constaté sur la déclaration périodique unique mentionnée à l'article R. 15 peut faire "
            "l'objet d'une demande de remboursement en un clic intégrée à cette même déclaration, sans formulaire annexe. "
            "2. Conformément à l'article 28, le remboursement est versé automatiquement par virement bancaire dans un "
            "délai maximal de trente jours calendaires à compter de la réception horodatée de la déclaration. "
            "3. Au-delà de trente jours, des intérêts moratoires au taux légal courent et sont versés automatiquement "
            "au profit de l'entreprise sans démarche supplémentaire. La suspension de ce délai pour contrôle de la "
            "réalité du crédit, plafonnée à soixante jours, exige une décision motivée notifiée sur le portail."
        ),
    },
    {
        "num": 17,
        "code_num": "R. 17",
        "livre": "Livre III — TVA au strict plancher européen et fiscalité locale",
        "titre": "Facturation électronique interopérable EN 16931 et paquet ViDA",
        "art_leg": "Art. 33",
        "base_ue": "Art. 218 dir. 2006/112/CE ; Norme EN 16931 ; Paquet ViDA",
        "texte": (
            "1. Conformément à l'article 33, les factures électroniques échangées entre entreprises respectent la norme "
            "européenne interopérable EN 16931 et le calendrier harmonisé du paquet européen ViDA, sans format national "
            "propriétaire ni données obligatoires excédant la directive 2006/112/CE. "
            "2. Les entreprises choisissent librement leur prestataire interopérable ou recourent gratuitement au portail "
            "public prévu à l'article R. 2, sans qu'aucune plateforme privée monopolistique ne puisse leur être imposée. "
            "3. Les très petites entreprises en franchise en base au sens de l'article 27 sont dispensées de toute "
            "obligation payante d'équipement ou d'abonnement à un opérateur privé."
        ),
    },
    {
        "num": 18,
        "code_num": "R. 18",
        "livre": "Livre III — TVA au strict plancher européen et fiscalité locale",
        "titre": "Exonérations harmonisées, prorata de déduction et régimes particuliers de TVA",
        "art_leg": "Art. 29, Art. 61",
        "base_ue": "Dir. 2006/112/CE, titre IX et titre XII",
        "texte": (
            "1. Les exonérations de TVA prévues à l'article 29 pour les exportations et livraisons intracommunautaires "
            "sont justifiées par tout document commercial ou électronique probant de transport ou de déclaration "
            "douanière, sans visa papier préalable. L'option pour la taxation des locations d'immeubles professionnels "
            "s'exerce en ligne sur le portail mentionné à l'article R. 2. "
            "2. Le prorata annuel de déduction et les régularisations sur cinq ans pour les biens d'investissement et "
            "sur vingt ans pour les immeubles prévus à l'article 61 sont liquidés en une ligne de la déclaration unique "
            "de fin d'exercice. "
            "3. Les régimes particuliers des agences de voyages, producteurs agricoles forfaitaires et de l'or "
            "d'investissement suivent directement les règles de la directive 2006/112/CE."
        ),
    },
    {
        "num": 19,
        "code_num": "R. 19",
        "livre": "Livre III — TVA au strict plancher européen et fiscalité locale",
        "titre": "Guichet unique européen OSS / IOSS et auto-liquidation B2B",
        "art_leg": "Art. 30, Art. 31",
        "base_ue": "Art. 44, 199, 199 bis & 358 bis dir. 2006/112/CE",
        "texte": (
            "1. L'immatriculation et la déclaration des ventes à distance de biens et de services aux consommateurs dans "
            "l'Union européenne prévues à l'article 30 s'effectuent directement sur l'interface dédiée aux guichets "
            "uniques européens OSS et IOSS intégrée au portail mentionné à l'article R. 2, un seul versement couvrant "
            "l'ensemble des États membres de consommation. "
            "2. Pour les opérations soumises à l'auto-liquidation B2B dans les secteurs sensibles limitativement "
            "énumérés à l'article 31, le prestataire ou vendeur émet une facture hors taxes portant la mention "
            "« Autoliquidation — article 31 ». "
            "3. L'acheteur assujetti liquide et déduit simultanément la taxe sur sa déclaration périodique unique "
            "mentionnée à l'article R. 15."
        ),
    },
    {
        "num": 20,
        "code_num": "R. 20",
        "livre": "Livre III — TVA au strict plancher européen et fiscalité locale",
        "titre": "Comptabilité de caisse PME et récupération de TVA sur créances impayées",
        "art_leg": "Art. 34, Art. 35",
        "base_ue": "Art. 90 & 167 bis dir. 2006/112/CE",
        "texte": (
            "1. Les entreprises dont le chiffre d'affaires annuel n'excède pas 2 000 000 euros exercent l'option pour "
            "le paiement de la TVA sur les encaissements prévue à l'article 34 par simple notification électronique sur "
            "le portail mentionné à l'article R. 2 ; leurs factures comportent la mention « Comptabilité de caisse ». "
            "2. En cas de non-paiement total ou partiel d'une facture demeurée impayée plus de six mois après son "
            "échéance conformément à l'article 35, l'entreprise impute de plein droit la TVA correspondante sur sa "
            "déclaration périodique unique suivante. "
            "3. La justification de la créance impayée résulte de la conservation d'une relance électronique horodatée "
            "ou d'un extrait comptable, sans jugement d'irrécouvrabilité préalable."
        ),
    },
    {
        "num": 21,
        "code_num": "R. 21",
        "livre": "Livre III — TVA au strict plancher européen et fiscalité locale",
        "titre": "TVA sur la marge des biens d'occasion et constitution d'un groupe TVA",
        "art_leg": "Art. 32, Art. 36",
        "base_ue": "Art. 11 & 313 dir. 2006/112/CE",
        "texte": (
            "1. Les assujettis revendeurs appliquant le régime de la TVA sur la marge prévu à l'article 32 déterminent "
            "la base d'imposition opération par opération ou globalement par période déclarative à partir de leur "
            "comptabilité courante, sans registre papier supplémentaire. "
            "2. Les entreprises liées financièrement, économiquement et organisationnellement qui choisissent de former "
            "un groupe TVA en application de l'article 36 déposent une notification électronique conjointe unique sur "
            "le portail mentionné à l'article R. 2 avant le 31 octobre pour prise d'effet au 1er janvier suivant. "
            "3. Le représentant désigné dépose une déclaration périodique unique consolidée pour l'ensemble du groupe, "
            "les opérations internes étant neutralisées."
        ),
    },
    {
        "num": 22,
        "code_num": "R. 22",
        "livre": "Livre III — TVA au strict plancher européen et fiscalité locale",
        "titre": "Fiscalité locale autonome, DMTO plafonnés à 2 % et accises harmonisées UE",
        "art_leg": "Art. 37, Art. 38, Art. 39, Art. 40, Art. 41, Art. 42, Art. 43",
        "base_ue": "Art. 72-2 Constitution ; Dir. (UE) 2020/262 ; Règl. (UE) 952/2013",
        "texte": (
            "1. La valeur locative simplifiée servant d'assiette à la taxe foncière prévue aux articles 37 et 38 est "
            "actualisée automatiquement tous les trois ans à partir des données ouvertes de transactions immobilières "
            "observées par secteur. "
            "2. Les délibérations fixant le taux de l'additionnel local optionnel de 0 % à 3 % prévu à l'article 39 "
            "sont transmises par voie électronique avant le 15 avril ; l'État reverse mensuellement le produit recouvré "
            "aux collectivités. "
            "3. Les droits de mutation immobiliers plafonnés à 2 % (0 % pour les primo-accédants jusqu'à 300 000 euros) "
            "prévus à l'article 40 sont liquidés électroniquement par le notaire. Les accises de l'article 41 et les "
            "droits douaniers de l'article 43 suivent directement les systèmes électroniques européens EMCS et CDU, "
            "toute formalité liée aux taxes abrogées à l'article 42 étant supprimée."
        ),
    },
    # =========================================================================
    # LIVRE IV — CONTRÔLE FISCAL, RESCRIT, GARANTIES ET CONTENTIEUX
    # =========================================================================
    {
        "num": 23,
        "code_num": "R. 23",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Rescrit numérique contraignant sous trente jours (silence vaut accord)",
        "art_leg": "Art. 48",
        "base_ue": "Sécurité juridique du contribuable",
        "texte": (
            "1. La demande de rescrit prévue à l'article 48 est déposée sur le portail mentionné à l'article R. 2 au "
            "moyen d'un formulaire synthétique exposant de bonne foi les faits précis et la question fiscale posée ; "
            "l'accusé de réception électronique horodaté fait courir le délai maximal de trente jours. "
            "2. À défaut de réponse motivée notifiée dans ce délai de trente jours à une demande complète et sincère, "
            "le silence de l'administration vaut accord d'opposabilité sur les seuls faits exposés de bonne foi. "
            "3. Toute décision rapportant cet accord pour l'avenir en application de l'article 48 est motivée en fait "
            "et en droit et ne produit d'effet qu'après un délai de prévenance de trente jours."
        ),
    },
    {
        "num": 24,
        "code_num": "R. 24",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Droit à l'erreur et déclaration rectificative spontanée en ligne",
        "art_leg": "Art. 47, Art. 55",
        "base_ue": "Art. 16 DDHC ; Relation de confiance",
        "texte": (
            "1. Le contribuable exerce son droit à l'erreur prévu à l'article 47 ou dépose la déclaration rectificative "
            "spontanée mentionnée à l'article 55 directement sur le portail prévu à l'article R. 2, en signalant la "
            "ligne corrigée sans formulaire papier distinct. "
            "2. La régularisation spontanée avant tout contrôle ou dans les trente jours suivant une demande de "
            "l'administration entraîne automatiquement la dispense de pénalité et la réduction de moitié des intérêts "
            "de retard, sauf preuve par l'administration d'un manquement délibéré ou de manœuvres frauduleuses. "
            "3. L'avis de mise en recouvrement rectifié précise distinctement le principal et l'intérêt de retard réduit."
        ),
    },
    {
        "num": 25,
        "code_num": "R. 25",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Vérification de comptabilité PME limitée à trois mois et débat oral et contradictoire",
        "art_leg": "Art. 51",
        "base_ue": "Art. 16 DDHC (droits de la défense)",
        "texte": (
            "1. L'avis préalable de vérification prévu à l'article 51 est notifié au moins quinze jours avant la "
            "première intervention et mentionne les exercices contrôlés, les impôts visés et la faculté de se faire "
            "assister d'un conseil de son choix. "
            "2. La vérification de comptabilité sur place des petites et moyennes entreprises réalisant moins de "
            "10 000 000 euros de chiffre d'affaires est strictement limitée à trois mois entre la première et la "
            "dernière intervention, à peine de nullité des rectifications ultérieures. "
            "3. Un débat oral et contradictoire effectif avec le vérificateur est garanti tout au long du contrôle, "
            "y compris avant toute proposition de rectification ou toute demande de substitution de base légale ou de "
            "motif prévue à l'article 51."
        ),
    },
    {
        "num": 26,
        "code_num": "R. 26",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Remise dématérialisée du FEC et décompte strict de la prescription de trois ans",
        "art_leg": "Art. 50, Art. 51, Art. 62",
        "base_ue": "Sécurité juridique et droits de la défense",
        "texte": (
            "1. En cas de vérification de comptabilité, l'entreprise transmet le fichier des écritures comptables "
            "standardisé unique mentionné à l'article R. 8 via le portail sécurisé prévu à l'article R. 2 dans un "
            "délai de quinze jours à compter de la réception de l'avis de vérification ; aucune copie papier des livres "
            "comptables ne peut être exigée. "
            "2. L'administration notifie au contribuable tout acte interrompant ou suspendant le délai de prescription "
            "de trois ans — ou de six ans en cas d'activité occulte ou de plainte pénale — fixé à l'article 50, en "
            "précisant le fondement légal et la date d'effet. "
            "3. L'amende de refus de communication prévue à l'article 62 ne peut être prononcée qu'après mise en "
            "demeure électronique précise restée sans réponse pendant quinze jours."
        ),
    },
    {
        "num": 27,
        "code_num": "R. 27",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Visites domiciliaires et saisies informatiques sur ordonnance du JLD",
        "art_leg": "Art. 53",
        "base_ue": "Art. 66 Constitution ; Art. 2 DDHC",
        "texte": (
            "1. Conformément à l'article 53 et à l'article 66 de la Constitution, toute visite domiciliaire ou saisie "
            "informatique fiscale est strictement subordonnée à une ordonnance préalable et motivée du juge des libertés "
            "et de la détention (JLD), précisant les lieux visés, les présomptions de fraude et l'officier de police "
            "judiciaire chargé d'y assister. "
            "2. Un procès-verbal et un inventaire contradictoire des pièces ou copies numériques saisies sont remis "
            "sur-le-champ à l'occupant des lieux, avec mention des voies de recours immédiat devant le premier président "
            "de la cour d'appel. "
            "3. En application de l'article 53, tout traitement de collecte automatisée et indifférenciée sur les réseaux "
            "sociaux ou sur les relevés bancaires sans indice préalable de fraude est nul et inopposable."
        ),
    },
    {
        "num": 28,
        "code_num": "R. 28",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Sursis de paiement de plein droit jusqu'à 50 000 € sans garantie et encadrement des SATD",
        "art_leg": "Art. 52",
        "base_ue": "Art. 16 & 17 DDHC",
        "texte": (
            "1. La demande de sursis de paiement formulée dans la réclamation numérique mentionnée à l'article R. 29 "
            "suspend de plein droit et immédiatement le recouvrement des impositions contestées jusqu'à la décision "
            "juridictionnelle, sans aucune garantie exigée lorsque le montant en principal contesté n'excède pas "
            "50 000 euros. "
            "2. Entre 50 000 euros et le plafond légal de 100 000 euros fixé à l'article 52, aucune garantie "
            "confiscatoire ne peut être exigée, une simple attestation de solvabilité suffisant ; au-delà, le "
            "contribuable peut proposer librement une caution, une hypothèque ou un nantissement proportionné. "
            "3. Toute saisie administrative à tiers détenteur (SATD) exige une mise en demeure horodatée restée "
            "infructueuse pendant quinze jours ; sa mainlevée est transmise par voie électronique sous vingt-quatre heures."
        ),
    },
    {
        "num": 29,
        "code_num": "R. 29",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Réclamation numérique unique et remboursement automatique sous trente jours après dégrèvement",
        "art_leg": "Art. 52, Art. 56",
        "base_ue": "Art. 16 DDHC (recours effectif)",
        "texte": (
            "1. Toute réclamation contentieuse est déposée par voie électronique sur le portail prévu à l'article R. 2 "
            "au moyen d'un formulaire unique délivrant un accusé de réception horodaté ; l'administration notifie sa "
            "décision motivée dans un délai maximal de quatre mois, le silence valant décision implicite de rejet "
            "ouvrant immédiatement le recours devant le juge compétent désigné à l'article 56. "
            "2. Tout dégrèvement prononcé par l'administration ou toute décision juridictionnelle donnant gain de cause "
            "au contribuable entraîne le remboursement automatique par virement bancaire dans un délai maximal de "
            "trente jours. "
            "3. Au-delà de ce délai de trente jours, des intérêts moratoires au taux légal sont liquidés et versés "
            "automatiquement au contribuable sans demande complémentaire."
        ),
    },
    {
        "num": 30,
        "code_num": "R. 30",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Barème des frais exposés, médiation fiscale indépendante et transaction",
        "art_leg": "Art. 56, Art. 57",
        "base_ue": "Art. 16 DDHC ; Règlement rapide des litiges",
        "texte": (
            "1. Pour l'application du dernier alinéa de l'article 56, la somme allouée au contribuable ayant obtenu "
            "gain de cause au titre de ses frais exposés est fixée selon un barème public compris entre 1 000 euros "
            "et 15 000 euros par instance, modulable par le juge selon la complexité du litige et les justificatifs "
            "produits. "
            "2. Le contribuable peut saisir gratuitement en ligne le médiateur fiscal indépendant mentionné à "
            "l'article 57, qui rend un avis motivé dans un délai de trente jours ; cette saisine suspend les délais "
            "de recours contentieux. "
            "3. Toute demande de transaction sur les pénalités déposée sur le portail prévu à l'article R. 2 reçoit "
            "une proposition écrite motivée dans un délai de trente jours."
        ),
    },
    {
        "num": 31,
        "code_num": "R. 31",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Proportionnalité des sanctions, comptes étrangers et surendettement",
        "art_leg": "Art. 55, Art. 62",
        "base_ue": "Art. 8 DDHC (proportionnalité et non bis in idem)",
        "texte": (
            "1. Avant toute application des majorations de 40 % ou 80 % ou des amendes prévues aux articles 55 et 62, "
            "l'administration notifie une motivation individualisée démontrant le respect du plafonnement légal et "
            "de la règle de non-cumul disproportionné des sanctions. "
            "2. La déclaration des comptes bancaires ou d'actifs numériques détenus à l'étranger mentionnée à "
            "l'article 62 s'effectue en une rubrique simplifiée intégrée au formulaire unique prévu à l'article R. 5, "
            "avec reconduction automatique d'une année sur l'autre en l'absence de modification. "
            "3. En procédure de surendettement ou de rétablissement personnel mentionnée à l'article 62, le comptable "
            "public communique son état de créance en ligne sous quinze jours et applique sans formalité les remises "
            "ou effacements décidés."
        ),
    },
    {
        "num": 32,
        "code_num": "R. 32",
        "livre": "Livre IV — Contrôle fiscal, rescrit, garanties et contentieux",
        "titre": "Coopération administrative fiscale européenne (Directive DAC) sans surtransposition",
        "art_leg": "Art. 54, Art. 62",
        "base_ue": "Dir. 2011/16/UE (DAC)",
        "texte": (
            "1. Les échanges automatiques et sur demande d'informations fiscales prévus à l'article 54 s'effectuent "
            "exclusivement selon les schémas numériques harmonisés de la directive 2011/16/UE et de ses modifications "
            "en vigueur, sans aucune obligation déclarative nationale excédant le strict périmètre du droit de l'Union. "
            "2. Les déclarations transmises par les institutions financières, plateformes numériques ou intermédiaires "
            "s'effectuent par dépôt électronique unique sur le portail mentionné à l'article R. 2, qui assure la "
            "transmission interopérable aux autres États membres. "
            "3. Le contribuable concerné par un échange de données bénéficie d'un droit d'accès et de rectification "
            "des erreurs matérielles, les manquements étant strictement encadrés par les plafonds de l'article 62."
        ),
    },
    # =========================================================================
    # LIVRE V — TRANSITION, ABROGATION DES 2 704 ARTICLES ET ENTRÉE EN VIGUEUR
    # =========================================================================
    {
        "num": 33,
        "code_num": "R. 33",
        "livre": "Livre V — Transition, abrogation des 2 704 articles et entrée en vigueur",
        "titre": "Continuité des rescrits, procédures en cours et table de concordance",
        "art_leg": "Art. 58, Art. 63",
        "base_ue": "Sécurité juridique et transition ordonnée",
        "texte": (
            "1. Conformément à l'article 58, les rescrits, agréments, déficits reportables et engagements pluriannuels "
            "valablement souscrits avant l'entrée en vigueur du présent code demeurent automatiquement reconnus sur le "
            "portail prévu à l'article R. 2 jusqu'à leur terme, sans nouvelle demande de renouvellement. "
            "2. Les procédures de contrôle, de recouvrement et les instances contentieuses engagées avant la date "
            "d'entrée en vigueur se poursuivent selon les règles antérieures, sous réserve de l'application immédiate "
            "des dispositions répressives plus douces mentionnées à l'article 59. "
            "3. Dans les trois mois de la promulgation de la loi, un arrêté publié sur le portail diffuse la table de "
            "concordance électronique prévue à l'article 63."
        ),
    },
    {
        "num": 34,
        "code_num": "R. 34",
        "livre": "Livre V — Transition, abrogation des 2 704 articles et entrée en vigueur",
        "titre": "Abrogation intégrale des Annexes I à IV du CGI et de la partie réglementaire du LPF (2 704 articles)",
        "art_leg": "Art. 49, Art. 59",
        "base_ue": "Codification et choc de simplification",
        "texte": (
            "1. Sont intégralement abrogés les deux mille sept cent quatre articles réglementaires actuels composant "
            "les annexes I, II, III et IV du code général des impôts ainsi que l'ensemble de la partie réglementaire "
            "(articles R., D. et A.) du livre des procédures fiscales, sous la seule réserve des dispositions "
            "transitoires temporaires strictement maintenues par l'article 63. "
            "2. L'ensemble des commentaires, instructions et circulaires du BOFiP antérieurs non expressément "
            "consolidés sur le portail mentionné à l'article R. 2 dans le respect du verrou de l'article R. 1 s'éteint "
            "de plein droit à l'expiration d'un délai de douze mois. "
            "3. Aucun texte réglementaire abrogé ne peut être invoqué pour fonder une obligation déclarative ou un "
            "redressement."
        ),
    },
    {
        "num": 35,
        "code_num": "R. 35",
        "livre": "Livre V — Transition, abrogation des 2 704 articles et entrée en vigueur",
        "titre": "Entrée en vigueur, revue triennale et garantie de stabilité réglementaire",
        "art_leg": "Art. 60, Art. 63",
        "base_ue": "Codification ; Art. 14 & 15 DDHC",
        "texte": (
            "1. La présente partie réglementaire minimale entre en vigueur à la même date que la partie législative "
            "fixée à l'article 60, soit au 1er janvier de la deuxième année suivant sa promulgation, les dispositions "
            "transitoires visées à l'article 63 s'éteignant au plus tard au 31 décembre de la troisième année suivante. "
            "2. Le portail fiscal numérique unique prévu à l'article R. 2 et les interfaces de facturation électronique "
            "mentionnées à l'article R. 17 sont ouverts en préproduction au moins six mois avant l'entrée en vigueur. "
            "3. Tous les trois ans, un audit indépendant public vérifie le strict respect du verrou anti-rebureaucratisation "
            "de l'article R. 1 et l'absence de reconstitution d'obligations déclaratives ou de formulaires redondants."
        ),
    },
]
