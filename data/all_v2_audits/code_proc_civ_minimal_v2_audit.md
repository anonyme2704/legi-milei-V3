# Audit Red Team / Blue Team — Code de procédure civile minimal

- **Articles actuels** : 60 (remplace 2,027 art. LEGI)
- **Coût API réel** : **$0.2660** (RT `$0.0501` · BT `$0.2159`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM – PASSE 1 (6 tickets priorisés)

**T-01 | CC | CRITIQUE | Art. 59, 60 (+ 54, 58)**
Faille : l'abrogation sèche des 2 027 articles du CPC et le « décret unique ≤ 50 articles » créent un vide normatif. Le code ne reprend ni la procédure d'appel détaillée (représentation obligatoire, effet dévolutif, procédure à bref délai), ni les voies d'exécution, ni la procédure devant la Cour de cassation. Il ne prévoit aucun droit transitoire pour les instances en cours (art. 58 muet sur appels et pourvois contre des décisions rendues sous l'ancien code). Le plafond de 50 articles est inexécutable : il est inopposable au pouvoir réglementaire, et la loi ne peut pas le brider (art. 37 C.) sauf à empiéter dessus.
Base : art. 34 et 37 C. ; objectif d'intelligibilité et d'accessibilité de la loi (DC 99-421) ; incompétence négative (DC 2004-500) ; sécurité juridique, art. 16 DDHC.

**T-02 | CC | CRITIQUE | Art. 36, 30, 50 (+ 40)**
Faille : l'exécution provisoire de plein droit des décisions de première instance, sans filtre pour les décisions irréversibles (expulsion, état des personnes, démolition), conjuguée à un arrêt réservé à la double condition cumulative de l'art. 36, vide le recours effectif de sa substance. L'exequatur arbitral non contradictoire en 15 jours est combiné à un recours en annulation qui ne suspend rien. Les amendes civiles de l'art. 40 sont prononcées sans plafond ni garantie procédurale (art. 6 plafonné à 30 000 €, art. 40 non plafonné), ce qui pose un problème de proportionnalité des peines.
Base : art. 16 et 8 DDHC (recours effectif, nécessité et proportionnalité des sanctions de caractère punitif, DC 2010-604) ; art. 6 §1 CEDH ; art. 13 CEDH.

**T-03 | COM | HAUTE | Art. 29, 51, 52, 16 (+ 15)**
Faille : l'art. 29 cite le règlement 861/2007 sans intégrer sa refonte par le règlement (UE) 2015/2421, qui porte le seuil à 5 000 € (cohérent), mais le code ignore le formulaire type et la langue. Absence totale d'articulation avec : le règlement (UE) 1215/2012 (art. 51 : compétence, refus de reconnaissance art. 45, procédure de refus art. 46), le règlement (CE) 1896/2006 (injonction de payer européenne), le règlement (UE) 655/2014 (saisie conservatoire de comptes), la directive 2008/52/CE (médiation transfrontalière), le règlement (UE) 2020/1783 (preuves) et le règlement Rome I/II. L'art. 52 supprime la procédure d'exequatur classique sans traiter la Convention de La Haye de 2019 ni les conventions bilatérales. L'art. 15 (LRE qualifiée) n'articule pas la signification électronique avec eIDAS (UE 910/2014 modifié par 2024/1183).
Base : primauté du droit de l'Union (art. 88-1 C.) ; obligations de transposition (art. 288 TFUE) ; principe d'effectivité.

**T-04 | AVO | HAUTE | Art. 19, 21, 4, 17**
Faille : l'art. 19 (aucune nullité sans grief) englobe sans exception les nullités de fond et les irrégularités substantielles (défaut de capacité, de pouvoir de représentation, défaut d'assignation), et il neutralise toute sanction pour les formes protectrices de la défense. L'art. 21 (écartement d'office des conclusions tardives) entre en tension avec l'art. 4 : aucune exception pour une cause grave, une demande reconventionnelle ni les moyens d'ordre public. L'art. 17 dispose que les délais « expirent à vingt-quatre heures » sans traiter le point de départ, la suspension ni la computation à l'étranger (délais de distance supprimés). Une partie hostile peut contester les notifications électroniques (art. 12, 15) faute de règle de preuve de réception ou de défaillance technique.
Base : art. 6 CEDH (égalité des armes, droits de la défense) ; art. 16 DDHC ; DC 2011-640 ; Cass. ass. plén. sur nullités de fond.

**T-05 | TERRAIN | HAUTE | Art. 8, 9, 28, 39 (+ 53, 57)**
Faille : (i) la suppression de la postulation et la dispense d'avocat « sous 10 000 € » ne distinguent pas première instance, appel et référé, ni les matières à représentation obligatoire (famille, prud'hommes, procédures collectives). (ii) Les seuils sont incohérents : « inférieur ou égal à 10 000 € » (art. 28) versus « dépassant 10 000 € » (art. 39) et « juridiction de proximité » (art. 9), alors que l'art. 7 ne la prévoit pas : l'organisation judiciaire ne la connaît plus (juge des contentieux de la protection, tribunal judiciaire). (iii) L'art. 57 soumet JAF, TAE et prud'hommes au tronc commun et nie leurs spécificités (conciliation prud'homale, parité, procédure de divorce, procédures collectives, compétence du président du TAE). (iv) Les délais cibles (6 mois, 60 jours, 15 jours) n'ont aucun moyen budgétaire ni de greffe ; le portail unique (art. 12) n'a pas de base de repli en cas de panne ni d'interopérabilité avec RPVA/RPVJ.
Base : art. 34 C. (organisation des juridictions) ; art. 6 §1 CEDH ; décret du 29 déc. 2019 ; objectif d'accessibilité de la loi.

**T-06 | CC | MOYENNE | Art. 5, 32, 25, 37, 24**
Faille : (i) l'art. 5 exclut les actions « militantes » sans habilitation expresse : restriction du droit au recours qui heurte les associations agréées et les actions en défense d'intérêts collectifs (environnement, Charte art. 7), ainsi que l'action en justice de la Convention d'Aarhus. (ii) L'art. 32 n'autorise que l'opt-in, sans dommages punitifs, et se superpose aux régimes sectoriels (consommation, santé, discrimination, directive (UE) 2020/1828 sur les actions représentatives, qui n'impose pas l'opt-in mais exige des entités qualifiées). (iii) L'art. 25 autorise des experts non inscrits en expertise « judiciaire » : atteinte à l'indépendance et à la qualification du collaborateur du juge, et force probante floue. (iv) L'art. 37 (remboursement des frais réels d'avocat) crée un effet dissuasif sur l'accès au juge, contraire à l'esprit du plafonnement actuel (art. 700) et à l'aide juridictionnelle de l'art. 53 (pas de règle de coordination pour le bénéficiaire perdant).
Base : art. 6 et 7 Charte de l'environnement ; Convention d'Aarhus art. 9 ; directive (UE) 2020/1828 ; art. 16 DDHC ; DC 2011-631 (accès au juge) ; art. 6 §1 CEDH (accès au tribunal).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM : arbitrage légistique

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécriture des art. 58, 59 et 60 | Le texte ne prévoit pas de droit transitoire pour les recours. Le plafond de 50 articles empiète sur l'art. 37 C. et reste inopposable. Une abrogation non différée crée un vide (art. 16 DDHC, sécurité juridique). |
| **T-02** | **ACCEPTER (partiel)** | Précision des art. 6, 36, 40 et 50. Rejet de la critique contre l'exequatur non contradictoire et le recours non suspensif. | L'exécution provisoire de mesures irréversibles et l'amende non plafonnée (art. 8 DDHC) sont de vraies failles. L'exequatur sur requête et l'effet non suspensif du recours sont du droit positif conforme (C. pr. civ., art. 1516 et 1526). |
| **T-03** | **ACCEPTER (partiel)** | Une clause générale de primauté dans l'art. 16, et mise à jour des art. 29 et 51. Pas de recopie des règlements. | Les règlements sont d'effet direct (art. 288 TFUE) : les recopier serait de la surtransposition. Il faut en revanche corriger la référence à 861/2007 tel que modifié par 2015/2421 et la suppression de fait des motifs de refus de l'art. 45 Bruxelles I bis. |
| **T-04** | **ACCEPTER** | Précision des art. 15, 17, 19 et 21 | Une nullité de fond soumise au grief, des conclusions écartées sans exception pour cause grave et des délais à l'étranger non adaptés portent une atteinte réelle à l'art. 6 CEDH et à l'art. 16 DDHC. |
| **T-05** | **ACCEPTER (partiel)** | Précision des art. 8, 9, 12 et 57. Rejet du volet budgétaire. | La « juridiction de proximité » n'existe plus depuis 2017. L'art. 57 rompt avec les codes du travail, civil et de commerce (conciliation prud'homale L.1411-1 C. trav., divorce, procédures collectives). Les délais cibles sont non normatifs et n'appellent pas de crédit législatif. |
| **T-06** | **ACCEPTER (i), (ii), (iv) / REJETER (iii)** | Précision des art. 5, 32 et 37 | « Militantes » est une notion inintelligible qui heurte les habilitations existantes (Aarhus art. 9 §3). L'art. 32 doit réserver la directive 2020/1828 et ses lois de transposition. L'art. 37 sans coordination avec l'AJ menace l'accès au juge. En revanche, l'expert non inscrit est déjà admis en droit positif (C. pr. civ. art. 232 ; loi n° 71-498). |

## 2. Textes normatifs prêts à insérer

**Art. 5 (remplacé).** L'action est ouverte à tous ceux qui ont un intérêt légitime au succès ou au rejet d'une prétention, sous réserve des cas dans lesquels la loi attribue le droit d'agir aux seules personnes qu'elle qualifie pour élever ou combattre une prétention, ou pour défendre un intérêt déterminé. Une association peut agir en défense des intérêts collectifs entrant dans son objet statutaire.

**Art. 6, seconde phrase ajoutée.** L'amende civile est prononcée après que l'intéressé a été mis en mesure de présenter ses observations, par décision motivée tenant compte de la gravité du comportement et de ses ressources.

**Art. 8, phrase ajoutée.** Les articles 5 et 8 de la loi n° 71-1130 du 31 décembre 1971 sont modifiés en conséquence.

**Art. 9 (remplacé).** Devant le tribunal judiciaire statuant en première instance et le juge des référés, les parties peuvent se défendre elles-mêmes ou se faire assister ou représenter par un proche ou par toute personne habilitée par la loi, dans les litiges d'un montant inférieur ou égal à dix mille euros ou relevant de la compétence du juge des contentieux de la protection. Les règles de représentation obligatoire prévues par une loi spéciale demeurent applicables.

**Art. 12, phrase ajoutée.** En cas d'indisponibilité du portail constatée par son gestionnaire, le délai qui expire pendant l'indisponibilité est prorogé au premier jour ouvrable suivant son rétablissement. L'acte peut alors être accompli par tout moyen permettant d'en établir la date.

**Art. 15, phrase ajoutée.** La lettre recommandée électronique qualifiée et la signification électronique répondent aux exigences du règlement (UE) n° 910/2014 modifié. La notification électronique à une personne physique non représentée est subordonnée à son consentement exprès. Elle est réputée faite à la date de la première consultation ou, à défaut, quinze jours après sa mise à disposition.

**Art. 16 (intitulé élargi, alinéa ajouté).** Les dispositions du présent code s'appliquent sous réserve des règlements de l'Union européenne et des conventions internationales applicables en matière civile et commerciale. Ces textes prévalent en cas de conflit.

**Art. 17, phrases ajoutées.** Le délai court à compter de l'acte, de l'événement ou de la notification qui le fait courir. Le jour de ce point de départ n'est pas compté. Les délais de comparution, d'appel, d'opposition et de pourvoi sont augmentés d'un mois pour les personnes demeurant outre-mer et de deux mois pour celles demeurant à l'étranger.

**Art. 19 (remplacé).** La nullité d'un acte pour vice de forme ne peut être prononcée que si elle est prévue par la loi ou résulte de l'inobservation d'une formalité substantielle ou d'ordre public, et à charge pour celui qui l'invoque de prouver le grief que lui cause l'irrégularité. L'irrégularité est couverte si elle est régularisée sans qu'aucun grief ne subsiste. Les irrégularités de fond (défaut de capacité d'ester en justice, défaut de pouvoir de représentation) entraînent la nullité sans preuve d'un grief, sauf régularisation avant que le juge statue.

**Art. 21, phrase ajoutée.** Sont toutefois recevables après clôture, sur décision motivée, les écritures justifiées par une cause grave révélée postérieurement, par une intervention, ou qui répondent à des écritures adverses tardives. Le juge relève d'office les moyens d'ordre public dans le respect de l'article 4.

**Art. 29, première phrase corrigée.** « … règlement (CE) n° 861/2007 modifié par le règlement (UE) 2015/2421 … »

**Art. 32, phrase ajoutée.** Le présent article s'applique sans préjudice des actions de groupe et actions représentatives régies par la loi, notamment en application de la directive (UE) 2020/1828.

**Art. 36, phrase ajoutée.** L'exécution provisoire est exclue de plein droit pour les décisions relatives à l'état des personnes, ainsi que pour celles ordonnant une démolition ou une mesure dont l'exécution aurait des conséquences irréversibles, sauf décision spécialement motivée.

**Art. 37, phrase ajoutée.** Le juge tient compte de la situation économique de la partie condamnée. Le bénéficiaire de l'aide juridictionnelle ne peut être condamné qu'aux frais d'avocat fixés par le juge en équité.

**Art. 40, complément.** « … assortie d'une amende civile d'un montant maximal de dix mille euros, prononcée dans les conditions de l'article 6, et de dommages-intérêts … »

**Art. 50, seconde phrase (remplacée).** Le recours en annulation n'est ouvert que si le tribunal arbitral s'est déclaré à tort compétent ou incompétent, a été irrégulièrement constitué, a statué sans se conformer à sa mission, a méconnu le contradictoire, si la sentence n'est pas motivée, ou si sa reconnaissance ou son exécution est contraire à l'ordre public, interne pour l'arbitrage interne et international pour l'arbitrage international.

**Art. 51, phrase ajoutée.** La reconnaissance ou l'exécution peut être refusée, à la demande de toute partie intéressée, pour les motifs et selon la procédure prévus par le règlement (UE) n° 1215/2012.

**Art. 57 (remplacé).** Les procédures devant le juge aux affaires familiales, le tribunal des activités économiques et le conseil de prud'hommes suivent le tronc commun du présent code, sous réserve des règles particulières prévues par le code civil, le code de commerce et le code du travail.

**Art. 58 (remplacé).** Le présent code s'applique aux instances introduites après son entrée en vigueur. Les instances en cours, ainsi que les recours formés contre les décisions rendues dans ces instances, demeurent régis par les dispositions antérieures jusqu'à leur terme. Les actes régulièrement accomplis conservent leur validité.

**Art. 59 (remplacé).** Les dispositions législatives contraires au présent code sont abrogées à sa date d'entrée en vigueur. Les dispositions réglementaires du code de procédure civile demeurent applicables en tant qu'elles ne sont pas contraires au présent code, jusqu'à leur remplacement par les décrets prévus à l'article 60.

**Art. 60 (remplacé).** Le présent code entre en vigueur six mois après sa promulgation. Des décrets en Conseil d'État fixent ses modalités d'application, notamment la procédure d'appel et de cassation et les téléprocédures.

## 3. Verdict

**60 articles actuels → 60 articles V2.** Il n'y a aucun nouvel article : 17 articles sont précisés ou remplacés et 4 volets sont rejetés (exequatur non contradictoire, recours non suspensif, moyens budgétaires, expert non inscrit).

**Failles critiques neutralisées : 6/6.** Il s'agit du vide transitoire et de l'empiètement sur l'art. 37 C., de l'irréversibilité de l'exécution provisoire, de l'amende non plafonnée, des nullités de fond, de la primauté UE avec Bruxelles I bis, et de la rupture avec les codes du travail, civil et de commerce. Le risque résiduel de faisabilité budgétaire des délais cibles est à documenter en **RISK-CPC-04**.
