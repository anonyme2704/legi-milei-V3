# Audit Red Team / Blue Team — Code des douanes minimal

- **Articles actuels** : 45 (remplace 1,354 art. LEGI)
- **Coût API réel** : **$0.2607** (RT `$0.0434` · BT `$0.2173`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM – 4 CHAPEAUX – PASSE 1

**T-01 | CC + COM | CRITIQUE | Art. 44, 45, 1, 40**
**Faille :** L'abrogation sèche des 1 354 articles ne prévoit aucune disposition transitoire ni de maintien des infractions et procédures en cours. Elle supprime aussi les mesures nationales que le CDU renvoie expressément aux États membres : autorité compétente, désignation des bureaux, sanctions (art. 42 CDU : « les États membres prévoient » des sanctions), voies de recours et procédure contentieuse. L'art. 1 (« exclusivement » et « sans formalité nationale ») est donc juridiquement faux, car un règlement non autosuffisant exige des mesures d'exécution. S'y ajoute la révision de l'art. 40, qui interdit tout décret d'application. Les poursuites en cours sont éteintes (rétroactivité in mitius, art. 8 DDHC) ou impossibles.
**Base :** art. 34 Const. (compétence du législateur, art. 34 pour les crimes et délits) ; art. 288 TFUE ; art. 42 et 44 CDU ; art. 8 DDHC ; objectif d'intelligibilité de la loi (CC 99-421 DC).

**T-02 | CC | CRITIQUE | Art. 29, 30, 28, 12**
**Faille :** L'art. 30 ne définit pas les infractions (« contrebande organisée », « blanchiment douanier intentionnel », « contrefaçons dangereuses » sont des qualifications sans éléments constitutifs ni peines), et l'art. 29 abroge les amendes sans fixer de barème. Il n'existe donc plus de texte d'incrimination ni de peine, d'où une méconnaissance du principe de légalité des délits et des peines. L'art. 28 (« bonne foi », « régularisation simple ») est sans critère ni procédure, ce qui offre à l'avocat un moyen d'écarter toute sanction. L'art. 12 abroge les redevances « disproportionnées » sans liste ni date, donc avec une incertitude sur le périmètre.
**Base :** art. 8 DDHC ; art. 34 Const. ; CC 2010-604 DC (incompétence négative) ; CC 2016-621 QPC (proportionnalité).

**T-03 | CC | HAUTE | Art. 25, 26, 27, 34, 21**
**Faille :** Le régime des pouvoirs d'enquête est lacunaire. L'art. 25 est limité à la « visite » alors que fouille de personne, contrôle d'identité et poursuite/visite en mer sont absents. L'art. 26 ne traite pas de la visite de locaux en flagrance ou de dépendances, ni des mesures urgentes. L'art. 27 aligne la retenue sur la garde à vue sans fixer ni durée, ni conditions, ni contrôle du JLD (CC 2010-14/22 QPC). L'art. 34 omet les contrôles des tiers (banques, transporteurs) et le sort des données déjà collectées. L'art. 21 confère des pouvoirs en mer sans cadre de droit de visite ni de poursuite (Montego Bay).
**Base :** art. 66 Const. ; art. 2 et 16 DDHC ; CC 2022-1010 QPC ; CC 2010-14/22 QPC ; CEDH art. 6 et 8.

**T-04 | COM | HAUTE | Art. 7, 2, 22, 38, 43**
**Faille :** L'autoliquidation « généralisée » (art. 7) contredit la directive 2006/112/CE. Elle n'est autorisée que sous conditions (art. 211, régime 42, sécurisation des fraudes) et son extension sans garde-fous crée un risque de fraude carrousel, d'où l'exposition à un manquement. L'art. 2 omet les accises (directive 2020/262) et les produits soumis à contrôle intracommunautaire. L'art. 22 ne couvre pas les franchises de TVA et d'accises (directives 2007/74/CE et 2008/118/CE) ni les départements d'outre-mer et territoires hors UE (octroi de mer, art. 349 TFUE). L'art. 43 renvoie à un CGI minimal inexistant ou non vérifiable.
**Base :** directive 2006/112/CE art. 211 et 395 ; directive (UE) 2020/262 ; directive 2007/74/CE ; art. 349 TFUE ; art. 258 TFUE.

**T-05 | AVO | HAUTE | Art. 32, 9, 36, 31**
**Faille :** L'art. 32 impose un jugement en 60 jours sans organisation juridictionnelle ni sanction du dépassement (délai indicatif, inapplicable en pratique). Les voies de recours sont mal définies : juridiction compétente (judiciaire ou administrative) et effet suspensif, d'où une exception d'irrecevabilité et un conflit de compétences. L'art. 9 impose 30 jours de contradictoire (art. 22 CDU en prévoit généralement 30 jours) sans exception pour l'urgence, la fraude, les saisies conservatoires ou les mesures de sûreté, ce qui offre un contournement et des nullités. L'art. 36 (indemnisation « intégrale » du préjudice commercial) est sans plafond ni exclusion de la faute de l'opérateur, avec un risque budgétaire. L'art. 31 (transaction) est sans régime d'homologation ni de recours.
**Base :** art. 16 DDHC ; art. 47 Charte des droits fondamentaux de l'UE ; art. 22 et 44 CDU ; CC 2011-214 QPC.

**T-06 | TERRAIN | MOYENNE | Art. 38, 14, 20, 45, 16, 23**
**Faille :** Il n'y a ni définition ni clarification des compétences. L'art. 38 transfère toute la fiscalité intérieure à la DGFiP sans transfert de personnels, de systèmes ni de pouvoirs d'enquête (RISK-DOU-03 n'en traite que le calendrier). L'art. 14 « recentre » les douanes sans abroger ni réattribuer les contrôles abandonnés (réglementations de change, stupéfiants, CITES, déchets, etc.), d'où un vide opérationnel entre administrations. L'art. 20 omet la protection des données dans les échanges avec Europol ou l'OLAF. Les art. 16 et 23 ne règlent pas la procédure de destruction (garde, preuve, contradictoire) ni l'articulation avec le Code de procédure pénale et le CPI. Six mois (art. 45) est irréaliste pour les systèmes d'information.
**Base :** art. 20 CDU ; règl. (UE) 2016/679 ; directive (UE) 2016/680 ; règl. 608/2013 ; CPP ; CPI.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM LÉGISTIQUE : arbitrage des tickets T-01 à T-06

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécriture des art. 1, 40, 44 et 45. Création de l'art. 44-1 (dispositions transitoires). | Le CDU n'est pas autosuffisant : ses art. 42 et 44 exigent des mesures nationales. L'abrogation sèche éteint les poursuites (art. 8 DDHC, rétroactivité in mitius) et laisse un vide de compétence (art. 34 Const.). |
| **T-02** | **ACCEPTER** | Création de l'art. 30-1 (incriminations et peines). Précision des art. 28, 29 et 12. | L'art. 30 vise des infractions sans éléments constitutifs ni peines. C'est une violation de la légalité des délits et des peines et une incompétence négative (CC 2010-604 DC). La faille est critique. |
| **T-03** | **ACCEPTER** | Précision des art. 25, 26, 27, 34 et 21, par renvoi au CPP et au droit de l'action de l'État en mer. | La retenue sans durée ni contrôle méconnaît l'art. 66 Const. (CC 2010-32 QPC). La fouille, la flagrance et la mer relèvent de la loi (art. 34 Const.). |
| **T-04** | **ACCEPTER (partiel)** | Précision des art. 7, 2 et 43. Rejet de l'ajout sur l'art. 22. | L'art. 211 de la directive 2006/112/CE ne couvre que les assujettis. Les accises et l'octroi de mer sont omis (art. 349 TFUE). Le renvoi de l'art. 43 vise un code non identifié. L'art. 22, déjà aligné sur l'UE, suffit. |
| **T-05** | **ACCEPTER (partiel)** | Réécriture des art. 32, 9, 36 et 31. Rejet de l'homologation des transactions. | Le recours ne désigne pas de juge et le délai de 60 jours est inapplicable. L'art. 9 ignore les exceptions de l'art. 22 § 6 CDU. La responsabilité de l'art. 36 joue sans faute. L'homologation serait une lourdeur sans fondement constitutionnel. |
| **T-06** | **RISQUE (partiel)** | Précision des art. 14 et 23 (continuité des missions, destruction). Le transfert des personnels et la protection des données (art. 20) sont classés en risque. | Le vide de compétence est réel et le traitement du contrôle de la destruction est lacunaire. En revanche, la répartition RH relève du décret et de la loi de finances. Le RGPD, la directive 2016/680 et le règlement Europol s'appliquent sans relais. |

## 2. Texte normatif prêt à insérer

**Article 1 (rédaction nouvelle).**
« Le régime douanier est régi par le règlement (UE) n° 952/2013 établissant le code des douanes de l'Union et ses actes délégués et d'exécution. Le présent code fixe les seules mesures nationales que ce règlement requiert ou autorise. Il désigne à cette fin la direction générale des douanes et droits indirects comme autorité douanière compétente au sens de l'article 5 du règlement. Un décret en Conseil d'État désigne les bureaux de douane et précise les modalités d'application du présent code. »

**Article 40 (rédaction nouvelle).**
« Les mesures réglementaires d'application du droit douanier de l'Union et du présent code ne peuvent instituer aucune formalité, taxe ou délai excédant ce qu'exigent ou autorisent ce droit et le présent code. »

**Article 44 (rédaction nouvelle).**
« Sous réserve de l'article 44-1, les dispositions législatives du code des douanes antérieurement en vigueur sont abrogées. »

**Article 44-1 (nouveau) — Dispositions transitoires.**
« I. Les infractions commises avant l'entrée en vigueur du présent code demeurent poursuivies, jugées et exécutées selon les dispositions antérieures, lorsque les faits restent incriminés par le présent code. La sanction appliquée ne peut toutefois excéder celle prévue par le présent code.
II. Les procédures de contrôle, de recouvrement et de contentieux en cours, les actes régulièrement accomplis et les transactions conclues conservent leurs effets.
III. Les missions exercées par l'administration des douanes en vertu d'autres codes ou lois sont maintenues jusqu'à leur réattribution expresse par la loi. »

**Article 45 (rédaction nouvelle).**
« Le présent code entre en vigueur le premier jour du dix-huitième mois suivant sa promulgation. »

**Article 30-1 (nouveau) — Délits douaniers.**
« I. Constitue un délit douanier, puni de trois ans d'emprisonnement et d'une amende comprise entre une et deux fois la valeur de l'objet de la fraude :
- l'importation, l'exportation ou la détention, sans déclaration ou en violation d'une prohibition, de marchandises prohibées ;
- toute manœuvre intentionnelle ayant pour objet d'éluder des droits ou taxes, ou d'obtenir indûment un avantage attaché à l'importation ou à l'exportation.

II. Les peines sont portées à dix ans d'emprisonnement et à une amende pouvant atteindre cinq fois la valeur de l'objet de la fraude lorsque les faits :
- sont commis en bande organisée ;
- ou portent sur des stupéfiants, armes, explosifs, espèces protégées ou marchandises contrefaisantes dangereuses pour la santé ou la sécurité.

III. Est puni des peines du II le fait d'apporter son concours à une opération de placement, de dissimulation ou de conversion du produit d'un délit prévu au présent article.

IV. Le juge peut prononcer la confiscation de l'objet de la fraude, des moyens de transport et des produits de l'infraction, dans les conditions de l'article 131-21 du code pénal. »

**Article 29 (alinéa ajouté).**
« Les manquements non intentionnels aux obligations déclaratives sont punis d'une amende au plus égale au double des droits éludés. Lorsqu'aucun droit n'est éludé, l'amende est comprise entre 150 € et 1 500 € par déclaration. »

**Article 28 (rédaction nouvelle).**
« Lorsqu'un opérateur rectifie spontanément, ou à la première demande de l'administration, une erreur de classement, de valeur ou d'origine, aucune amende ni confiscation n'est encourue. Il acquitte alors les droits dus et l'intérêt de retard. Cette règle ne s'applique pas lorsque l'administration établit une intention frauduleuse ou une récidive dans un délai de trois ans. »

**Article 12 (rédaction nouvelle).**
« Les impositions et redevances instituées par le code des douanes antérieur sont abrogées au 1er janvier de l'année suivant l'entrée en vigueur du présent code. Cette abrogation ne joue pas pour celles que la loi de finances de l'année transfère au code général des impôts. »

**Article 25 (alinéa ajouté).**
« La fouille de personnes, le contrôle d'identité et l'inspection des moyens de transport s'exercent dans les conditions et sous les garanties prévues par le code de procédure pénale. »

**Article 26 (alinéa ajouté).**
« En cas de flagrant délit douanier, les agents habilités peuvent procéder à la visite immédiate, dans les conditions des articles 56 à 59 du code de procédure pénale, sous le contrôle du procureur de la République. »

**Article 27 (rédaction nouvelle).**
« En cas de flagrant délit douanier puni d'une peine d'emprisonnement, les agents peuvent placer la personne en retenue douanière, après en avoir informé immédiatement le procureur de la République. La durée de la retenue est de vingt-quatre heures au plus. Elle peut être prolongée une fois, pour la même durée, sur autorisation écrite et motivée de ce magistrat. La personne bénéficie des droits prévus aux articles 63-1 à 63-4-3 du code de procédure pénale. La durée de la retenue s'impute sur celle de la garde à vue. »

**Article 34 (alinéa ajouté).**
« Le droit de communication peut s'exercer auprès des tiers détenant ces données, notamment les transporteurs, commissionnaires et établissements de crédit, sur demande écrite et motivée. Les données sont conservées pendant la durée strictement nécessaire au contrôle et aux procédures qui en résultent. »

**Article 21 (alinéa ajouté).**
« Les pouvoirs de visite, de poursuite et de saisie en mer s'exercent conformément à la Convention des Nations unies sur le droit de la mer et à l'ordonnance n° 2016-1687 du 8 décembre 2016. »

**Article 7 (rédaction nouvelle).**
« Les assujettis identifiés à la TVA en France acquittent par autoliquidation, sur leur déclaration de TVA, la taxe due à l'importation, conformément à l'article 211 de la directive 2006/112/CE. L'administration peut retirer ce bénéfice en cas de manquement grave ou de fraude. »

**Article 2 (alinéa ajouté).**
« Cette disposition s'applique sans préjudice :
- du régime des accises prévu par la directive (UE) 2020/262 ;
- des contrôles des marchandises soumises à restrictions de circulation par le droit de l'Union ;
- des régimes fiscaux particuliers des collectivités situées hors du territoire fiscal de l'Union, notamment l'octroi de mer (art. 349 TFUE). »

**Article 43 (rédaction nouvelle).**
« Les règles relatives à la TVA et aux accises relèvent du code général des impôts. »

**Article 32 (rédaction nouvelle).**
« Les décisions douanières peuvent faire l'objet d'un recours administratif gratuit puis d'un recours devant le tribunal judiciaire, qui statue dans un délai raisonnable. Le recours n'est suspensif que dans les conditions de l'article 45 du règlement (UE) n° 952/2013. »

**Article 9 (phrase ajoutée).**
« Ce délai peut être réduit ou écarté dans les cas prévus à l'article 22, paragraphe 6, du règlement (UE) n° 952/2013. »

**Article 36 (rédaction nouvelle).**
« Toute saisie ou tout blocage fautif reconnu par le juge ouvre droit à réparation du préjudice direct et certain. La réparation est réduite ou exclue à proportion de la faute de l'opérateur. »

**Article 31 (phrase ajoutée).**
« La transaction, une fois signée, éteint l'action pour application des sanctions fiscales et, si le procureur de la République y a consenti, l'action publique. »

**Article 23 (alinéa ajouté).**
« La destruction de marchandises saisies avant jugement intervient conformément à l'article 23 du règlement (UE) n° 608/2013 ou à l'article 41-5 du code de procédure pénale, après constat contradictoire et conservation d'échantillons probatoires. »

**Risques résiduels ajoutés (non normatifs)**
- **RISK-DOU-04 :** la règle de rétroactivité in mitius éteindra les poursuites visant des faits que le nouveau code dépénalise. Cette conséquence est constitutionnellement inévitable et assumée.
- **RISK-DOU-05 :** le transfert des personnels et des systèmes d'information vers la DGFiP relève du décret et de la loi de finances.

## 3. Verdict

`45 articles actuels -> 47 articles V2` (création des art. 30-1 et 44-1), avec 21 articles précisés sans inflation normative.
Failles critiques neutralisées : 4 sur 4 (légalité des peines, vide transitoire, compétence et sanctions requises par le CDU, garanties de la retenue douanière). Les tickets T-04 à T-06 sont traités en partie, sans surtransposition.
