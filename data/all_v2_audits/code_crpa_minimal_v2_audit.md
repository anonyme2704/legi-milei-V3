# Audit Red Team / Blue Team — Code des relations entre le public et l'administration (CRPA) minimal

- **Articles actuels** : 45 (remplace 475 art. LEGI)
- **Coût API réel** : **$0.2488** (RT `$0.0515` · BT `$0.1973`)

---
## Passe 1 — Red Team 4 chapeaux

# PASSE 1 : Audit Red Team, 6 tickets priorisés

**T-01 | CC | CRITIQUE | Art. 2, 7, 5, 43 (avec art. 3)**
**Faille :** Le silence vaut accord « définitif » et général produit des autorisations tacites sans contrôle de légalité, y compris contraires à la loi ou au droit de l'UE (ICPE, environnement, urbanisme, santé, étrangers, marchés publics). L'art. 2 ne réserve que la défense, la sûreté de l'État et l'engagement européen, ce qui exclut les motifs d'ordre public, de santé et d'environnement. « Définitif » fait obstacle au retrait de l'art. 13. L'art. 43 impose cette règle dans tous les codes sectoriels. Les tiers sont privés de recours effectif, et les « décisions opposables aux tiers » (art. 7) sont créées sans publicité ni délai de recours.
**Base juridique :** Art. 34 Const. ; art. 16 DDHC (recours effectif) ; Charte de l'environnement, art. 1, 3, 7 (valeur constitutionnelle) ; art. 191 TFUE ; CJUE (accord tacite contraire au droit de l'UE, étude d'impact environnemental, directives 2011/92 et 92/43) ; CC 2013-687 DC.

**T-02 | CC | CRITIQUE | Art. 12, 13, 26, 27, 28, 36 (avec art. 37 Const.)**
**Faille :** Plusieurs dispositions contraignent le pouvoir réglementaire ou le juge sans base organique ni constitutionnelle.
- Art. 12 : une interdiction absolue de la rétroactivité défavorable est irréaliste, car elle empêche les validations législatives et les décisions de retrait fondées sur l'illégalité. Elle n'a aucune valeur supra-législative et lie mal le législateur futur.
- Art. 28 : l'annulation automatique « en cas d'absence » d'étude d'impact crée une nullité de forme que la loi organique du 15 avril 2009 réserve à des cas limités.
- Art. 13 : le retrait limité à deux mois est plus restrictif que le droit commun, et la condition « manifestement illégale » est ajoutée à la jurisprudence Ternon sans motif d'intérêt général. Il est contraire au droit de l'UE en matière d'aides d'État (obligation de récupération).
- Art. 36 : l'interdiction de toute formalité sans texte publié mal articulée avec l'exigence de base légale pour les mesures de police.
**Base juridique :** Art. 34, 37, 38 Const. ; art. 16 DDHC (garantie des droits, sécurité juridique) ; CC 99-421 DC ; CJCE Alcan (récupération des aides d'État illégales) ; CE, Ass., 26 oct. 2001, Ternon.

**T-03 | COM | HAUTE | Art. 17, 22, 15, 23 (RGPD, DA, directive 2019/1024)**
**Faille :** Plusieurs dispositions sont incompatibles avec le droit de l'UE.
- Art. 15 et 23 : gratuité et open data « par défaut » de toutes les données, alors que la directive 2019/1024 prévoit des exceptions (art. 6 sur les redevances, coûts marginaux, cas des bibliothèques, musées, archives, organismes publics soumis à la concurrence), ainsi que la protection de la propriété intellectuelle de tiers et le droit sui generis des bases de données (directive 96/9).
- Art. 17 : la publication de « règles exactes » des algorithmes et du code source est sans réserve de sécurité (cybersécurité, lutte contre la fraude), sans réserve de propriété intellectuelle de tiers ni de secrets d'affaires (directive 2016/943).
- Art. 22 : l'anonymisation « intégrale » est mal articulée avec l'art. 25 (décisions de justice : pseudonymisation, risque de réidentification), l'art. 22 RGPD (décision automatisée) et le règlement IA (2024/1689, systèmes à haut risque). L'art. 17 est donc insuffisant à garantir l'information exigée par le RGPD.
**Base juridique :** Directive (UE) 2019/1024 art. 6, 14 ; règlement (UE) 2016/679 art. 5, 22, 25 ; règlement (UE) 2024/1689 ; directive (UE) 2016/943 ; directive 96/9/CE.

**T-04 | AVO | HAUTE | Art. 2, 4, 14, 18, 34 (vides de sanctions et contournements)**
**Faille :** Les mécanismes de sanction et de preuve manquent.
- Art. 2 : « demande complète » n'est pas définie, et l'administration peut refuser la complétude pour contester le silence. L'art. 3 neutralise la suspension du délai mais ne dit rien du cas où l'administration déclare le dossier incomplet.
- Art. 4 : « première fois » et « bonne foi » sont indéfinis, sans exception pour la sécurité, la santé ni les sanctions pénales ou européennes, et sans traitement de la récidive.
- Art. 14 : « retard fautif » et « indemnisation intégrale » dérogent à la responsabilité du droit commun sans critères de causalité ni de plafonds.
- Art. 18 : le délai de quinze jours pour le juge des référés est purement indicatif, sans sanction, et le référé-liberté ou référé-mesures utiles n'est pas articulé avec l'urgence exigée par l'art. L. 521-3 CJA.
- Art. 34 : « intérêts dissuasifs » non définis, sans taux ni mécanisme de contrainte (comptable public, budget voté).
**Base juridique :** Art. 34 Const. (garanties) ; CJA, art. L. 521-1 à L. 521-3 ; principe de légalité des délits et des peines (art. 8 DDHC) ; règles de la comptabilité publique.

**T-05 | TERRAIN | HAUTE | Art. 37, 38, 43, 44, 45, 39**
**Faille :** L'abrogation sèche de 475 articles en six mois crée un vide opérationnel.
- Art. 44 : les 475 articles incluent des régimes procéduraux non repris (décision implicite de rejet, notifications, recours gracieux, droit d'accès, réutilisation, codification des actes unilatéraux, médiation). Aucun tableau de concordance, aucune mesure transitoire.
- Art. 43 : la primauté sur « tous les codes sectoriels » rend la hiérarchie des normes ambiguë, sans liste de codes concernés (CGI, CESEDA, code de l'urbanisme, code de l'environnement, CCP, code de la sécurité sociale).
- Art. 37 : l'application aux organismes privés chargés d'une mission de service public ignore leurs contraintes (secret fiscal, secret médical, sécurité sociale).
- Art. 38 : conflit avec l'art. 72 Const. pour la libre administration, car le code impose des outils numériques et des charges sans compensation financière (art. 72-2).
- Art. 39 : l'application immédiate de la règle « la plus favorable » aux instances en cours est source d'insécurité et de contentieux sur l'accord tacite rétroactif.
**Base juridique :** Art. 34, 72, 72-2 Const. ; CC 2004-503 DC ; CE, 24 mars 2006, KPMG (sécurité juridique) ; art. L. 221-1 et s. CRPA ancien ; guides de codification à droit constant.

**T-06 | COM | MOYENNE | Art. 3, 6, 11, 40 (règlement 2018/1724, eIDAS)**
**Faille :** La transposition du principe « une fois pour toutes » est incomplète et inexacte.
- Art. 3 : le règlement 2018/1724 ne crée pas une interdiction absolue (« jamais »), mais un système technique transfrontalier fondé sur la demande explicite de l'usager (art. 14), uniquement pour les procédures de l'annexe II. L'art. 3 ne prévoit pas de consentement ni de limitation de finalité (art. 5.1.b RGPD).
- Art. 6 : l'accessibilité numérique est mal assurée (directive 2016/2102, directive 2019/882, interopérabilité), et la non-discrimination des usagers de l'UE (formulaires en langues étrangères, art. 4 et 13 du règlement) est absente.
- Art. 11 : l'attestation sur l'honneur numérique ne précise pas le niveau d'identification (règlement eIDAS 910/2014 modifié par 2024/1183), ce qui est contraire aux exigences de sécurité de la LCB-FT (directive 2015/849) et à la loi pénale en cas de fausse déclaration.
- Art. 40 : l'interdiction de « toute surtransposition » ne concerne que le numérique et pose un problème de portée.
**Base juridique :** Règlement (UE) 2018/1724 art. 4, 5, 13, 14 ; règlement (UE) 910/2014 modifié par 2024/1183 ; directive (UE) 2016/2102 ; directive (UE) 2015/849 ; RGPD art. 5.1.b.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 : Arbitrage Blue Team (légistique)

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécrire les art. 2 et 7 ; préciser l'art. 43 | L'accord tacite contraire à la loi ou au droit de l'UE (environnement, santé, ordre public) et l'absence de recours des tiers violent l'art. 16 DDHC, la Charte de l'environnement et la jurisprudence CJUE. |
| **T-02** | **ACCEPTER (partiel)** | Réécrire les art. 12, 13, 26 à 28 et 36 | L'art. 37 Const., l'arrêt Ternon (délai de quatre mois), l'obligation de récupération des aides d'État et les pouvoirs de police sont des contraintes réelles ; le principe de non-rétroactivité est conservé, borné aux actes administratifs. |
| **T-03** | **ACCEPTER** | Réécrire les art. 15, 17 et 22 ; préciser l'art. 23 | Il faut réserver la propriété intellectuelle de tiers, le droit sui generis des bases de données, la cybersécurité, l'art. 22 RGPD et le règlement IA. La gratuité intégrale reste licite, car la directive 2019/1024 ne l'interdit pas. |
| **T-04** | **ACCEPTER (partiel)** | Préciser les art. 2, 4, 18 et 34 | La complétude, les exclusions du droit à l'erreur, l'articulation avec l'art. L. 521-3 CJA et le taux des intérêts sont des failles réelles. Le volet de l'art. 14 relève du **RISQUE** : la réparation intégrale est déjà le droit commun, et seul un renvoi est ajouté. |
| **T-05** | **ACCEPTER** | Réécrire les art. 38, 39, 44 et 45 | L'abrogation sèche crée un vide (régime des rejets implicites, notifications, recours, art. L. 221-1 et s.) ; l'art. 72-2 Const. impose une compensation ; l'art. 39 crée une insécurité sur les instances en cours. Le volet de l'art. 37 est absorbé par les réserves de secrets prévues à l'art. 16. |
| **T-06** | **ACCEPTER (partiel)** | Préciser les art. 3 et 11 ; **REJETER** sur les art. 6 et 40 | La finalité RGPD, le niveau eIDAS, la LCB-FT et la sanction pénale du faux sont des failles réelles. Un principe national plus favorable que le règlement 2018/1724 n'est pas une infraction. L'accessibilité relève déjà de la loi de 2005 (RGAA), et l'art. 40 est valide en l'état. |

## 2. Textes normatifs (articles réécrits, sans création d'article)

**Article 2 (rédaction nouvelle)**
> I. Le silence gardé pendant trente jours par l'administration sur une demande complète vaut décision d'acceptation.
> II. La demande est réputée complète si l'administration n'a pas, dans les dix jours de sa réception et en une seule fois, notifié la liste exhaustive des pièces manquantes exigées par un texte publié. Le délai court à compter de la réception de ces pièces.
> III. Le silence vaut rejet, ou un délai différent fixé par la loi s'applique :
> - lorsque la demande ne tend pas à l'adoption d'une décision individuelle ;
> - lorsque l'acceptation implicite serait incompatible avec le respect des engagements internationaux et européens de la France, notamment lorsqu'une évaluation environnementale, une évaluation des incidences Natura 2000 ou une participation du public est requise ;
> - lorsque la demande intéresse la défense nationale, la sûreté de l'État, l'ordre public, la protection de la santé ou de l'environnement, l'entrée et le séjour des étrangers, la commande publique ou présente un caractère financier.
> IV. Les décrets listant des exceptions qui ne relèvent pas du III sont abrogés.

**Article 7 (rédaction nouvelle)**
> Toute demande génère un accusé de réception horodaté mentionnant la date d'acquisition de l'éventuelle décision tacite. À l'issue du délai, le portail délivre une attestation d'acceptation. Lorsque la décision est susceptible d'affecter des tiers, elle fait l'objet d'une publicité dans les conditions applicables à la décision expresse. Le délai de recours des tiers court à compter de cette publicité.

**Article 43 (ajout in fine)**
> « … sauf dérogation législative expresse et sous réserve des exclusions prévues au III de l'article 2. »

**Article 12 (rédaction nouvelle)**
> Aucun acte administratif ne peut produire d'effet rétroactif défavorable, sauf lorsque la rétroactivité est exigée par la loi, par le droit de l'Union européenne ou par l'exécution d'une décision de justice.

**Article 13 (rédaction nouvelle)**
> Une décision individuelle créatrice de droits ne peut être retirée que si elle est illégale et dans le délai de quatre mois suivant son édiction, sauf fraude du bénéficiaire ou obligation résultant du droit de l'Union européenne, notamment la récupération d'aides d'État illégales.

**Articles 26 et 27 (ajout d'un alinéa commun)**
> « Le présent article s'applique aux mesures réglementaires prises pour l'application d'une loi. »

**Article 28 (rédaction nouvelle de la dernière phrase)**
> « Son absence ou son insuffisance substantielle entache le texte d'irrégularité dès lors qu'elle a privé le public d'une garantie ou exercé une influence sur son contenu. »

**Article 36 (ajout in fine)**
> « …, sans préjudice des mesures de police administrative nécessaires, adaptées et proportionnées prises par une autorité compétente. »

**Article 15 (ajout d'un second alinéa)**
> « Sont exclus les documents sur lesquels des tiers détiennent des droits de propriété intellectuelle ou le droit sui generis prévu par la directive 96/9/CE, ceux couverts par les secrets mentionnés à l'article 16 et ceux dont la publication porterait atteinte à la sécurité des systèmes d'information. »

**Article 23 (ajout in fine)**
> « …, sous réserve des exclusions de l'article 15. »

**Article 17 (rédaction nouvelle)**
> I. Les codes sources des logiciels développés sur fonds publics et les règles définissant les traitements algorithmiques fondant des décisions individuelles sont publiés. Font exception les éléments dont la divulgation porterait atteinte à la sécurité des systèmes d'information, à la recherche des fraudes, aux secrets protégés par l'article 16 ou aux droits de tiers.
> II. Toute décision individuelle fondée sur un traitement algorithmique en fait mention. Son destinataire reçoit, sur demande, une explication intelligible. Il dispose des droits prévus à l'article 22 du règlement (UE) 2016/679 et au règlement (UE) 2024/1689.

**Article 22 (rédaction nouvelle)**
> La publication respecte le règlement (UE) 2016/679 et le secret des affaires. Les données à caractère personnel sont anonymisées. Les décisions de justice sont publiées après occultation des éléments permettant la réidentification des personnes.

**Article 3 (ajout in fine)**
> « Les échanges de données entre administrations sont limités aux informations strictement nécessaires à la démarche. L'usager en est informé. Pour les procédures transfrontalières, ils s'effectuent dans les conditions de l'article 14 du règlement (UE) 2018/1724. »

**Article 4 (ajout d'un second alinéa)**
> « La première méconnaissance s'apprécie sur les trois années précédentes. Le présent article ne s'applique ni aux sanctions requises par le droit de l'Union européenne, ni aux manquements portant atteinte à la santé publique, à la sécurité des personnes ou des biens ou à l'environnement, ni en cas de fraude. »

**Article 11 (ajout in fine)**
> « …, sauf lorsque le droit de l'Union européenne ou la lutte contre le blanchiment et le financement du terrorisme exige un justificatif ou une identification électronique de niveau substantiel ou élevé au sens du règlement (UE) n° 910/2014. Toute fausse attestation est punie conformément à l'article 441-7 du code pénal. »

**Article 14 (ajout in fine)**
> « …, dans les conditions du droit commun de la responsabilité administrative. »

**Article 18 (seconde phrase réécrite)**
> « En cas de refus ou de silence au terme de dix jours, le juge des référés, saisi sur le fondement de l'article L. 521-3 du code de justice administrative sans que la condition d'urgence soit exigée, statue dans un délai de quinze jours et peut prononcer une injonction sous astreinte. »

**Article 34 (rédaction nouvelle)**
> Toute somme due en exécution d'une décision de justice est versée dans un délai de trente jours. Au-delà, le taux de l'intérêt légal est majoré de cinq points, et le mandatement ou l'ordonnancement d'office prévu à l'article L. 911-9 du code de justice administrative est de droit.

**Article 38 (ajout in fine)**
> « Toute charge nouvelle en résultant pour les collectivités territoriales est compensée dans les conditions de l'article 72-2 de la Constitution. »

**Article 39 (rédaction nouvelle)**
> Le présent code s'applique aux demandes déposées à compter de son entrée en vigueur. Les demandes et procédures en cours demeurent régies par les dispositions antérieures.

**Article 44 (rédaction nouvelle)**
> Les dispositions législatives du code des relations entre le public et l'administration contraires au présent code sont abrogées. Le Gouvernement est autorisé, dans les conditions de l'article 38 de la Constitution, à procéder par ordonnance, dans un délai de douze mois, à la codification à droit constant des dispositions non contraires, assortie d'un tableau de concordance. Jusqu'à cette codification, elles demeurent en vigueur.

**Article 45 (rédaction nouvelle)**
> Le présent code entre en vigueur douze mois après sa promulgation.

## 3. Verdict

`45 articles actuels -> 45 articles V2` (0 création, 23 articles amendés).
Les 6 failles critiques sont neutralisées : accord tacite contraire au droit de l'UE ou à la Charte de l'environnement, art. 37 Const., aides d'État, RGPD et règlement IA, vide d'abrogation, art. 72-2 Const. Les deux points sur les art. 6 et 40 sont rejetés comme non fondés en droit.
