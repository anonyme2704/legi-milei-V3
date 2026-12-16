# Audit Red Team / Blue Team — Code de l'organisation judiciaire (COJ) minimal

- **Articles actuels** : 45 (remplace 986 art. LEGI)
- **Coût API réel** : **$0.3979** (RT `$0.0433` · BT `$0.3546`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM – PASSE 1 : 6 tickets priorisés**

**T-01 | CC | CRITIQUE | Art. 13, 17, 18, 19, 21, 22, 24, 44**
Faille : le code fixe l'organisation et la compétence des juridictions, matière de l'art. 34 C (« création de nouveaux ordres de juridiction », règles de procédure pénale), mais renvoie à « la loi » ou au silence pour tout le détail. La suppression de 986 articles supprime les règles de composition, de compétence territoriale et d'attribution (cours d'assises, JLD, JIRS/pôles, JEX, chambres de proximité) sans les remplacer. L'incompétence négative (art. 34) est caractérisée, et l'absence de garanties légales prive de base légale des droits protégés par les art. 7, 8, 9 et 16 DDHC et l'art. 66 C. Le JLD (art. 17) vise « toute mesure privative de liberté » sans régime, délai ni voie de recours. La cour criminelle départementale (art. 18) n'a ni composition ni compétence définies. Le code est donc inapplicable et censurable en QPC.
Base : art. 34 et 66 C ; art. 16 DDHC ; jurisprudence sur l'incompétence négative (CC 2004-500 DC, 2009-595 DC) ; CC 2019-778 DC (organisation juridictionnelle).

**T-02 | CC | CRITIQUE | Art. 2, 3, 14, 28, 32**
Faille : atteinte au droit à un recours juridictionnel effectif et à l'égalité devant la justice (art. 16 et 6 DDHC). L'art. 32 (remboursement des frais réels de la partie gagnante) crée un effet dissuasif d'accès au juge, sans plafonnement ni modulation par l'équité ou les ressources. L'art. 28 (exécution provisoire de principe et amende pour appel « dilatoire ») est sans critère ni garde-fou pour les affaires familiales, d'état des personnes et d'expulsion, et pèse sur l'effectivité de l'appel. L'art. 14 écarte l'avocat obligatoire sans garantie d'assistance. L'art. 3 (gratuité) est incompatible avec l'art. 32 et avec les droits de timbre ou de procédure.
Base : art. 16 DDHC ; CC 2011-198 QPC ; CC 2019-778 DC ; art. 6 et 13 CEDH.

**T-03 | COM | HAUTE | Art. 4, 5, 6, 29, 35, 39**
Faille : citations UE incomplètes ou inexactes. Art. 5 : Bruxelles I bis supprime l'exequatur mais maintient les motifs de refus (art. 45) et l'opposabilité des défenses ; « exécutoires de plein droit » ne mentionne ni le certificat de l'art. 53 ni le refus d'exécution. Les art. 4 et 35 omettent la dimension du règlement 2023/2844 (usage volontaire de la visioconférence, consentement, droits de la défense en matière pénale) et ne traitent pas la compatibilité avec le règlement (UE) 2020/1783 (obtention des preuves) et 2020/1784 (notification). L'art. 6 (open data intégral à 15 jours) méconnaît le RGPD (art. 5, 9, 10 : données pénales) et les règles d'anonymisation. L'art. 39, qui interdit tout acte réglementaire freinant la numérisation, est une norme vague et inapplicable ; elle crée de plus un risque de conflit avec le pouvoir réglementaire (art. 21 C).
Base : règl. 1215/2012 art. 39, 45, 53 ; règl. 2023/2844 ; RGPD ; art. 21 C.

**T-04 | AVO | HAUTE | Art. 2, 10, 11, 20, 23, 27, 36**
Faille : délais sans sanction ni point de départ, et procédure incomplète. Art. 2 : « manifestement excessif » et « indemnisation forfaitaire rapide » sans barème, juridiction ni procédure, et sans articulation avec l'art. L. 141-1 COJ abrogé (faute lourde ou déni de justice). Art. 10 : délai de 15 jours pour la récusation sans effet suspensif, sans sanction, sans voie de recours. Art. 20 et 23 : délais de 30 et 60 jours sans conséquence en cas de dépassement. Art. 27 : « liste ouverte » d'experts et « barème transparent » sans autorité ni critères, contraire à l'exigence de compétence et d'impartialité de l'expert. Art. 36 : la QPC est transmise « sans délai » alors que le filtre du juge du fond est mal défini (L.O. 58-1067). Terrain fertile pour les nullités et incidents dilatoires.
Base : art. 6 CEDH ; L. 141-1 COJ ; art. 61-1 C et L.O. 58-1067 ; jurisprudence sur le délai raisonnable.

**T-05 | TERRAIN | HAUTE | Art. 15, 16, 26, 38, 42, 44, 45**
Faille : effets de bord inter-codes. L'abrogation sèche de 986 articles (art. 44) supprime sans renvoi les articles auxquels les codes de procédure civile, de procédure pénale, de commerce, du travail, de la sécurité sociale, de la consommation et de l'action sociale renvoient, d'où des références mortes. L'art. 42 (« s'articulent directement ») est inopérant. Art. 15 : les tribunaux des activités économiques et les chambres internationales sont créés sans règles sur les juges consulaires, l'anglais (art. 2 de l'ordonnance de Villers-Cotterêts et art. 111 CPC) ni la compétence des chambres. Art. 16 : le renvoi à un « Code du travail minimal » inexistant dans le droit positif. Art. 38 : « continuité des instances » ne règle ni la compétence ni le droit applicable aux affaires pendantes. Art. 45 : six mois sont insuffisants pour la reconfiguration des juridictions, des SI et des greffes.
Base : art. 34 C ; art. 2 de l'ordonnance de Villers-Cotterêts ; principe de sécurité juridique ; CPC, C. com., C. trav.

**T-06 | CC | MOYENNE | Art. 9, 11, 12, 31, 40**
Faille : atteinte à l'indépendance de la magistrature et à la séparation des pouvoirs (art. 16 DDHC, art. 64-65 C), hors du risque COJ-01 déjà documenté. Art. 9 : les présidents de juridiction recrutent librement des contractuels et gèrent leur budget, ce qui crée une gestion de fait de l'exécutif et un risque d'inégalité entre juridictions, avec des juristes assistants non soumis à des garanties de déontologie et de secret du délibéré. Art. 40 : la révision de la carte judiciaire est confiée à une procédure « transparente » sans autorité ni critère, alors que l'organisation des juridictions est du domaine de la loi et touche l'égal accès au juge. Art. 12 : la publication par tribunal sans garde-fou permet un profilage et un « classement » des juridictions. Art. 11 : « faute grave caractérisée » est une notion nouvelle, distincte des art. 43 à 48 de l'ordonnance de 1958 qui définissent la faute disciplinaire.
Base : art. 34, 64, 65 C ; ordonnance 58-1270 ; CC 2023-855 DC (juridictions).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 : Blue Team, arbitrage légistique du COJ minimal

Doctrine d'arbitrage : on ne réécrit pas 986 articles. On neutralise trois choses :

- **l'incompétence négative**, en maintenant ou renvoyant les règles législatives de composition et de compétence ;
- **les garanties fondamentales logées aujourd'hui dans le COJ** (L. 111-6 récusation, L. 111-13 open data, L. 141-1 responsabilité de l'État), qu'une abrogation sèche ferait disparaître ;
- **les inexactitudes UE**.

Les délais d'ordre, la carte judiciaire et la transparence statistique ne sont pas des failles. Ils sont rejetés.

---

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécriture des art. 17, 18 et 44 ; maintien d'un Livre V « composition et compétence » | La composition et la compétence d'attribution des juridictions pénales et privatives de liberté relèvent de l'art. 34 C. Leur abrogation sans remplacement caractérise une incompétence négative affectant l'art. 66 C et l'art. 16 DDHC. |
| **T-02** | **ACCEPTER (partiel)** | Réécriture des art. 3, 28 et 32. **Rejet** du grief sur l'art. 14 | Des frais réels sans modulation par l'équité ou les ressources, et une exécution provisoire sans exception, portent atteinte à l'art. 16 DDHC. En revanche, la dispense d'avocat sous 10 000 € est déjà le droit positif, avec l'aide juridictionnelle en garantie. |
| **T-03** | **ACCEPTER (partiel)** | Réécriture des art. 4, 5, 6 et 35 ; **suppression de l'art. 39** | Il y a infraction UE sur trois points : motifs de refus et certificat de Bruxelles I bis, voie non numérique et visioconférence non imposée (règl. 2023/2844), et RGPD art. 10. L'art. 39 est non normatif. |
| **T-04** | **ACCEPTER (partiel)** | Réécriture des art. 2, 10, 11, 27 et 36. **Rejet** sur les art. 20 et 23 | L. 141-1 et L. 111-6 doivent être réintégrés et la QPC alignée sur la loi organique. Les délais des art. 20 et 23 sont des délais d'ordre : une sanction de forclusion serait contre-productive. |
| **T-05** | **ACCEPTER** | Réécriture des art. 15, 16, 38 et 45 ; **nouvel art. 44-1** (renvois) | Il y a rupture inter-codes : références mortes, « Code du travail minimal » inexistant, conseils de prud'hommes supprimés sans régime, langue des décisions (Villers-Cotterêts), règles transitoires absentes. |
| **T-06** | **RISQUE / partiel** | Réécriture des art. 9 et 11. **Rejet** sur les art. 12 et 40 | L'art. 9 doit respecter la LOLF, le statut des greffiers et le secret du délibéré. En revanche, la carte judiciaire relève du décret (sièges et ressorts : jurisprudence constante du CE) et les statistiques par tribunal ne constituent pas un profilage des magistrats, déjà interdit à l'art. 6 V2. |

---

## 2. Texte normatif prêt à insérer

### Article 2 — Délai raisonnable et responsabilité de l'État *(remplace)*
« L'État est tenu de réparer le dommage causé par le fonctionnement défectueux du service public de la justice. Sauf dispositions particulières, cette responsabilité est engagée par une faute lourde ou un déni de justice. Constitue un déni de justice le dépassement du délai raisonnable, apprécié au regard de la complexité de l'affaire, du comportement des parties et de l'enjeu du litige.

L'action est portée devant le tribunal judiciaire. Une indemnité forfaitaire minimale par mois de dépassement, fixée par décret en Conseil d'État, est allouée sans préjudice de la réparation intégrale du préjudice.

Les juridictions s'efforcent de statuer dans un délai de six mois en matière civile et commerciale courante, et de trois mois en référé. Ces délais sont indicatifs. »

### Article 3 — Gratuité et publicité *(remplace)*
« Le service public de la justice est rendu gratuitement, sous réserve des dépens, des sommes mises à la charge d'une partie en application de l'article 32 et des droits prévus par la loi. Les audiences sont publiques, sauf dans les cas où la loi prévoit qu'elles ont lieu en chambre du conseil ou à huis clos, notamment pour la protection de la vie privée, des mineurs ou du secret des affaires. »

### Article 4 — Justice numérique *(remplace)*
« Les saisines, échanges de pièces, notifications et convocations s'effectuent sur un portail numérique judiciaire unique, sécurisé et interopérable, obligatoire pour les avocats et les professionnels représentant une partie.

La personne physique non représentée conserve la faculté de saisir la juridiction, de recevoir et de transmettre tout acte sur support papier ou auprès d'un service d'accueil.

Le juge peut décider de tenir l'audience par visioconférence après avoir recueilli les observations des parties, sous réserve des garanties du contradictoire et de la confidentialité des échanges avec l'avocat. En matière pénale, la visioconférence ne peut être imposée que dans les cas prévus par le code de procédure pénale.

Dans les procédures transfrontières, le présent article s'applique conformément au règlement (UE) 2023/2844. »

### Article 5 — Décisions des États membres *(remplace)*
« Conformément au règlement (UE) n° 1215/2012, les décisions rendues dans un autre État membre en matière civile et commerciale sont reconnues sans procédure particulière. Elles sont exécutoires en France sans déclaration constatant leur force exécutoire, sur production d'une copie authentique et du certificat prévu à l'article 53 de ce règlement.

Toute partie intéressée peut demander le refus de reconnaissance ou d'exécution pour les motifs énumérés à l'article 45 du règlement, devant la juridiction désignée en application de son article 75. »

### Article 6 — Open data des décisions *(remplace ; réintègre L. 111-13)*
« Les décisions rendues publiquement par les juridictions judiciaires sont mises à la disposition du public, à titre gratuit et sous forme électronique, dans un délai de quinze jours suivant leur prononcé.

Les nom et prénoms des personnes physiques parties ou tiers sont occultés. Est également occulté tout élément permettant d'identifier ces personnes ou les magistrats et membres du greffe, lorsque sa divulgation porte atteinte à leur sécurité ou au respect de leur vie privée.

Les données relatives aux condamnations pénales et aux infractions ne sont traitées que dans les limites de l'article 10 du règlement (UE) 2016/679.

Les données d'identité des magistrats et des membres du greffe ne peuvent faire l'objet d'aucune réutilisation ayant pour objet ou pour effet d'évaluer, d'analyser, de comparer ou de prédire leurs pratiques professionnelles réelles ou supposées. Toute violation est punie des peines prévues aux articles 226-18, 226-24 et 226-31 du code pénal.

Un décret en Conseil d'État, pris après avis de la Commission nationale de l'informatique et des libertés, précise les modalités d'occultation. »

### Article 9 — Équipes autour du juge *(remplace)*
« Dans la limite des crédits votés et selon les règles de la loi organique relative aux lois de finances, les chefs de juridiction disposent d'un budget opérationnel déconcentré. Ils recrutent des juristes assistants et des attachés de justice contractuels.

Ces agents prêtent serment, sont tenus au secret professionnel et au secret du délibéré, et sont soumis aux obligations déontologiques des magistrats qu'ils assistent.

Les fonctions de greffe sont exercées par des fonctionnaires des greffes, sans préjudice du recours à des agents contractuels dans les conditions du code général de la fonction publique. »

### Article 10 — Abstention et récusation *(remplace ; réintègre L. 111-6)*
« Le magistrat qui suppose en sa personne une cause de récusation, ou estime en conscience devoir s'abstenir, se fait remplacer sans délai.

La récusation peut être demandée pour les causes prévues par la loi, notamment :
- un intérêt personnel à la contestation ;
- un lien de parenté, d'alliance, de subordination ou de conseil avec une partie ;
- une amitié ou une inimitié notoire ;
- une connaissance antérieure de l'affaire en une autre qualité.

La demande est jugée dans un délai de quinze jours. Elle ne suspend pas l'instance, sauf décision contraire de la juridiction saisie. La décision est susceptible de recours dans les conditions prévues par le code de procédure civile ou le code de procédure pénale. La demande abusive ou dilatoire est passible d'une amende civile. »

### Article 11 — Responsabilité et discipline des magistrats *(remplace)*
« Les magistrats ne sont responsables de leurs fautes personnelles se rattachant au service public de la justice que sur l'action récursoire de l'État. La discipline des magistrats, y compris la saisine du Conseil supérieur de la magistrature par les justiciables, est régie par l'ordonnance n° 58-1270 du 22 décembre 1958 portant loi organique relative au statut de la magistrature. »

### Article 15, phrase ajoutée in fine
« La composition, l'élection des juges consulaires et la compétence des tribunaux des activités économiques sont régies par le code de commerce. Devant les chambres internationales, les parties peuvent, avec l'accord du juge, produire des pièces non traduites et s'exprimer en anglais. Les actes de procédure et les décisions sont établis en langue française et accompagnés, à la demande d'une partie, d'une traduction. »

### Article 16 — Contentieux du travail *(remplace)*
« Les litiges individuels nés du contrat de travail relèvent des conseils de prud'hommes, juridictions paritaires régies par le code du travail, qui s'efforcent de statuer dans un délai de six mois. »

### Article 17 — Juge des libertés et de la détention *(remplace)*
« Le juge des libertés et de la détention, magistrat du siège du tribunal judiciaire, statue sur la détention provisoire, la rétention administrative, les soins psychiatriques sans consentement, les visites domiciliaires et toute autre mesure privative ou restrictive de liberté, dans les cas, conditions et délais prévus par :
- le code de procédure pénale ;
- le code de l'entrée et du séjour des étrangers et du droit d'asile ;
- le code de la santé publique ;
- les lois particulières.

Ses décisions sont motivées et susceptibles de recours devant le premier président de la cour d'appel ou la chambre de l'instruction. »

### Article 18, phrase ajoutée in fine
« La composition, la compétence et le fonctionnement de la cour d'assises et de la cour criminelle départementale sont fixés par le code de procédure pénale. »

### Article 27 — Expertise *(remplace)*
« Le juge désigne l'expert parmi les personnes inscrites sur les listes dressées par les cours d'appel et par la Cour de cassation, selon des critères de compétence, d'indépendance et de probité fixés par la loi n° 71-498 du 29 juin 1971. Il peut, par décision motivée, désigner toute autre personne.

Le rapport est déposé dans le délai fixé par le juge, qui ne peut excéder quatre mois sauf prorogation motivée. Tout retard injustifié entraîne une réduction de la rémunération par le juge qui la fixe, et peut justifier le remplacement de l'expert. »

### Article 28 — Exécution provisoire et appel dilatoire *(remplace)*
« Les décisions de première instance en matière civile et commerciale sont exécutoires de droit à titre provisoire, sauf :
- disposition légale ou réglementaire contraire, notamment en matière d'état des personnes ;
- décision motivée du juge l'écartant, en tout ou partie, lorsqu'elle est incompatible avec la nature de l'affaire.

Le premier président peut en arrêter l'exécution en cas de moyen sérieux d'annulation ou de réformation, si l'exécution risque d'entraîner des conséquences manifestement excessives. L'expulsion d'un local d'habitation demeure soumise aux délais et garanties du code des procédures civiles d'exécution.

L'appel abusif ou dilatoire peut être sanctionné d'une amende civile, dont le plafond est fixé par décret en Conseil d'État, sans préjudice de dommages-intérêts. »

### Article 32 — Frais exposés *(remplace)*
« En matière civile et commerciale, le juge condamne la partie tenue aux dépens à payer à l'autre partie les frais d'avocat et de procédure réellement exposés, dans la limite de ce qui est justifié et raisonnable.

Il tient compte de l'équité et de la situation économique de la partie condamnée. Pour les mêmes considérations, il peut réduire cette somme ou dire n'y avoir lieu à condamnation.

Les droits du bénéficiaire de l'aide juridictionnelle sont régis par l'article 37 de la loi n° 91-647 du 10 juillet 1991. »

### Article 35, phrase ajoutée in fine
« Cette coopération s'effectue conformément aux règlements (UE) 2020/1783, 2020/1784 et 2023/2844. »

### Article 36 — QPC *(remplace)*
« La juridiction saisie d'une question prioritaire de constitutionnalité statue sans délai sur sa transmission à la Cour de cassation, dans les conditions prévues aux articles 23-1 à 23-3 de l'ordonnance n° 58-1067 du 7 novembre 1958 portant loi organique sur le Conseil constitutionnel. »

### Article 38 — Instances en cours *(remplace)*
« Les instances introduites avant l'entrée en vigueur du présent code se poursuivent devant la juridiction saisie, qui demeure compétente, selon les règles de procédure applicables à la date de sa saisine.

En cas de suppression ou de fusion d'une juridiction, les procédures pendantes sont transférées de plein droit, dans l'état où elles se trouvent, à la juridiction qui lui succède. Ce transfert
