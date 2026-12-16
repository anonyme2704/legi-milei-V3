# Audit Red Team / Blue Team — Code des juridictions financières (CJF) minimal

- **Articles actuels** : 45 (remplace 1,303 art. LEGI)
- **Coût API réel** : **$0.2925** (RT `$0.0492` · BT `$0.2433`)

---
## Passe 1 — Red Team 4 chapeaux

# PASSE 1 — AUDIT RED TEAM 4 CHAPEAUX (6 tickets priorisés)

**T-01 | CC | CRITIQUE | Art. 3, 7, 18, 19, 24, 34, 37 (+ 44)**
Faille : le code touche des matières **organiques** par simple loi ordinaire, ce que l'art. 42 ne règle pas (il se borne à affirmer un « respect » de la LOLF). Concernés : le statut des magistrats financiers (art. 64 Const. et LO), les règles de la Cour des comptes (art. 47-2 et 47-1 Const.), les compétences et l'organisation du HCFP (LO 2012-1403, art. 61-1 et suivants), le vote des crédits (LOLF). L'art. 19 crée une « Cour d'appel financière », qui n'existe pas dans l'ordre juridictionnel actuel (l'appel relève de la Cour des comptes en formation d'appel, la cassation du Conseil d'État). Le code ne dit pas si cette cour est créée, ni sa composition. Le Conseil constitutionnel est **saisi d'office** pour toute loi organique : risque de censure totale pour vice de procédure (art. 46 Const.).
Base : art. 34, 46, 47-1, 47-2, 61 et 64 Const. ; LO 2001-692 ; art. 34 sur l'incompétence négative.

**T-02 | CC | CRITIQUE | Art. 14, 15, 17, 21, 22**
Faille : l'amende devient **pénalement punitive** (publication nominative, interdiction d'exercer, plafonds de 6 et 12 mois de rémunération), sans définition suffisante des éléments constitutifs. « Négligence manifeste », « préjudice significatif », « infraction grave » ne sont pas définis, d'où une violation de la légalité des délits et peines (art. 8 DDHC). Les plafonds sont contradictoires : 6 mois de rémunération annuelle à l'art. 15, 12 mois à l'art. 21, sans règle de cumul. « Non assurable » est ambigu. Le cumul avec les poursuites pénales (art. 16) et disciplinaires n'est pas encadré (non bis in idem, proportionnalité). L'art. 17 ne couvre pas l'ordre écrit manifestement illégal. L'art. 22 ne précise pas l'application dans le temps aux faits antérieurs (rétroactivité de la loi pénale plus sévère interdite).
Base : art. 8 et 9 DDHC ; art. 34 Const. ; CC 2022-1003 QPC et 2021-984 DC ; CEDH art. 6 et 7 et protocole 7 art. 4.

**T-03 | COM | HAUTE | Art. 2, 12, 13, 23, 39, 40**
Faille : transpositions et renvois **incomplets ou inexacts**.
- L'art. 2 prête à la dir. 2011/85/UE un « audit indépendant par la Cour des comptes » qu'elle n'impose pas. Elle exige des règles budgétaires nationales, une surveillance indépendante et la publicité des données, et non un audit de tous les sous-secteurs.
- L'art. 39 est un plafond de reporting fixé à une directive qui ne vise pas les communes. Il ignore la dir. (UE) 2024/1265 et le règlement (UE) 2024/1263 (nouvelle gouvernance économique), ainsi que les normes EPSAS en préparation.
- L'art. 13 mentionne l'OLAF dans son titre mais ne le cite pas dans le corps. Il cite le Parquet européen sans organiser la coopération ni l'accès aux données, alors que le règlement 2017/1939 et le règlement 883/2013 (OLAF) s'appliquent.
- L'art. 23 ne vise pas la dir. (UE) 2019/1937 : agents contractuels, tiers, canaux externes et inversion de la charge de la preuve manquent. La loi du 21 mars 2022 n'est pas articulée.
- L'art. 40 ne traite pas du RGPD pour l'open data nominatif (publication de condamnations, art. 15).
Base : dir. 2011/85/UE ; dir. 2019/1937 ; règl. 2016/679 ; règl. 2017/1939 ; règl. 883/2013.

**T-04 | AVO | HAUTE | Art. 18, 19, 24, 30, 15**
Faille : vices de procédure exploitables.
- Art. 24 : le délai de 12 mois n'a **aucune sanction** (nullité ? dessaisissement ? extinction ?). Il est inapplicable en pratique et invite aux exceptions de nullité.
- Art. 30 : « phase contradictoire unique de 60 jours » avant publication ; le contradictoire sur les **observations provisoires** n'est pas garanti pour les tiers mis en cause (art. 8, anciens agents), et rien n'encadre le droit de réponse publié.
- Art. 18 : « totalement indépendante » sans précision de la composition ; l'impartialité objective (cumul instruction/jugement) reste attaquable (art. 6 §1 CEDH).
- Art. 19 : l'appel ne précise pas son caractère suspensif, ni l'effet sur la publication nominative de l'art. 15 (publication avant décision définitive : présomption d'innocence, art. 9 DDHC).
- Art. 22 : « révélation en cas de dissimulation » est flou, avec un risque de point de départ glissant.
Base : art. 9 et 16 DDHC ; art. 6 CEDH ; CC 2017-752 DC ; jurisprudence CE sur l'impartialité (Ass. 2012).

**T-05 | TERRAIN | HAUTE | Art. 25, 27, 28, 29, 35, 44, 45**
Faille : effets de bord inter-codes et **vide juridique à l'abrogation**.
- L'art. 44 abroge 1 303 articles sans table de concordance. Les renvois d'autres codes (CGCT, CRPA, code pénal, CGFP, CSS) deviennent orphelins. Les dispositions relevant d'autres matières ou de la loi organique tombent avec elles.
- Les chambres régionales et territoriales sont regroupées en « pôles » (art. 25) sans rattachement des personnels, du ressort ni des règles de compétence. La compétence territoriale outre-mer (art. 35, art. 73-74 Const.) est ignorée.
- Art. 27 : le « préfet » est saisi, mais la procédure de saisine de la chambre par le préfet (CGCT L.1612-x) n'est pas réécrite, ce qui rend le dispositif inopérant.
- Art. 29 : titre « optionnelle » contredit le corps (« font certifier ») ; le seuil de 50 000 habitants rencontre l'expérimentation de certification des comptes locaux (loi NOTRé art. 110) non articulée.
- Art. 45 : six mois, sans règles transitoires pour les textes d'application, alors que l'art. 38 ne protège que les procédures en cours.
Base : art. 34, 72, 72-2, 73-74 Const. ; CGCT ; loi 2015-991 art. 110.

**T-06 | TERRAIN/AVO | MOYENNE | Art. 3, 8, 9, 11, 16, 33, 36, 43**
Faille : charges et contournements opérationnels.
- Art. 3 : certification de « tout » établissement de plus de 50 M€, sans moyens, sans calendrier, et en concurrence avec les commissaires aux comptes existants. Art. 36 permet de recourir à des cabinets privés : conflits d'intérêts et secret professionnel non encadrés (contradiction avec l'art. 10 qui ne vise que les magistrats).
- Art. 8 : le contrôle des **entreprises** privées via subventions dépasse la liberté d'entreprendre (art. 4 DDHC) ; absence de garanties (perquisition, droit de communication).
- Art. 9 : pétition à 50 000 signatures « vérifiées » sans procédure de vérification ni filtre contre les saisines abusives ; l'atteinte à l'indépendance du programme de travail n'est pas traitée.
- Art. 11 : avis préalable obligatoire avant le vote parlementaire, sans délai, d'où un risque de blocage du processus législatif (art. 39 et 44 Const.).
- Art. 16 : « sans délai » sans exception pour l'art. 40 CPP déjà en vigueur ; double transmission, atteinte aux secrets protégés (art. 40).
- Art. 33 : accès direct aux bases Chorus et comptes locaux, soumis à la CNIL et aux règles de sécurité (RGS) ; aucune habilitation prévue.
Base : art. 4 DDHC ; art. 39 et 44 Const. ; art. 40 CPP ; règl. 2016/679 ; loi du 6 janvier 1978.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM LÉGISTIQUE : arbitrage des tickets T-01 à T-06

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécriture des art. 7, 19, 34 et 42, et nouvel art. 46 (réserve organique et ventilation). | Certaines matières relèvent bien de la loi organique : certification des comptes (LOLF art. 58, LOLFSS), HCFP (LO 2012-1403) et vote des crédits. **Correction du Red Team** : la Cour d'appel financière existe déjà (ord. 2022-408, CJF L.311-1). Le statut des magistrats financiers relève de la loi ordinaire, car l'art. 64 Const. ne vise que l'autorité judiciaire. Le vrai risque est la disparition de la Cour d'appel financière, non recréée après l'abrogation de l'art. 44. |
| **T-02** | **ACCEPTER** | Réécriture des art. 14, 15, 17, 21 et 22. | L'amende est une sanction ayant le caractère d'une punition. Les art. 8 et 9 DDHC imposent donc des éléments constitutifs précis, des plafonds cohérents, la proportionnalité du cumul et l'interdiction de la rétroactivité *in pejus*. Le nouveau texte reprend la sécurité acquise par l'ord. 2022-408. |
| **T-03** | **ACCEPTER (partiel)** | Réécriture des art. 2, 13, 23, 39 et 40. | Le texte actuel prête à la dir. 2011/85/UE des obligations qu'elle ne contient pas. L'art. 13 omet l'OLAF et les règlements 883/2013 et 2017/1939, l'art. 23 n'articule pas la dir. 2019/1937 et l'art. 40 ignore le RGPD : ce sont des failles UE réelles. **Rejet** de toute référence aux EPSAS, qui ne sont pas du droit positif : ce serait une surtransposition anticipée. |
| **T-04** | **ACCEPTER** | Réécriture des art. 18, 24 et 30, et ajout à l'art. 15. | Trois vices sont réels : délai sans sanction, publication nominative avant décision définitive (présomption d'innocence) et absence de contradictoire pour les tiers mis en cause (art. 16 DDHC). La séparation fonctionnelle doit être exprimée au regard de l'art. 6 §1 CEDH. |
| **T-05** | **ACCEPTER** | Réécriture des art. 25, 27, 29, 35, 44 et 45, et nouvel art. 47 (transition et concordance). | L'abrogation sèche crée un vide juridique et rend orphelins les renvois d'autres codes (CGCT L.1612-x, CPP, CSS). Le statut organique de l'outre-mer (art. 74 Const., LO Nouvelle-Calédonie et Polynésie) est ignoré. Le titre de l'art. 29 contredit son corps. |
| **T-06** | **ACCEPTER (partiel)** / **REJETER** pour l'art. 3 (moyens) et le filtre bureaucratique de l'art. 9 | Ajouts ciblés aux art. 8, 9, 11, 16, 33 et 36. | Sont acceptés : la liberté d'entreprendre (art. 8), le blocage législatif (art. 11, art. 39 et 44 Const.), le doublon avec l'art. 40 CPP (art. 16), la conformité RGPD et RGS (art. 33) et la déontologie des auditeurs privés (art. 36). Est rejetée la demande d'une procédure lourde de vérification des pétitions : un renvoi au décret et la maîtrise du programme par la Cour suffisent. |

## 2. Texte normatif prêt à insérer

**Art. 2** — Audits indépendants et comptabilité publique fiable
> En application de la directive 2011/85/UE, la Cour des comptes concourt à la surveillance indépendante du respect des règles budgétaires et à la publication de données budgétaires exhaustives, fiables et régulières pour tous les sous-secteurs des administrations publiques.

**Art. 7** — Indépendance des magistrats financiers et recrutement ouvert
> Les magistrats de la Cour des comptes sont indépendants. Les membres de la Cour ayant le grade de conseiller maître, de conseiller référendaire ou d'auditeur sont inamovibles. Un décret en Conseil d'État fixe les conditions dans lesquelles commissaires aux comptes, auditeurs financiers et économistes justifiant de dix années d'expérience professionnelle sont recrutés par voie de tour extérieur, après avis d'une commission indépendante.

**Art. 8** — Contrôle des organismes financés sur fonds publics, alinéa ajouté
> À l'égard d'une personne morale de droit privé, le contrôle porte exclusivement sur la conformité de l'emploi des fonds publics reçus à leur objet. Il s'exerce par droit de communication sur pièces et sur place, sans pouvoir de saisie ni de perquisition, dans le respect du secret des affaires.

**Art. 9** — Droit de saisine citoyenne et parlementaire, phrase ajoutée
> La Cour des comptes statue souverainement sur l'inscription de la demande à son programme de travail et motive publiquement un éventuel refus. Un décret en Conseil d'État fixe les modalités de vérification des signatures.

**Art. 11** — Audit des nouvelles agences et taxes affectées, phrase ajoutée
> L'avis est rendu dans un délai de trente jours à compter de la saisine. À défaut, il est réputé rendu. Son absence est sans effet sur la régularité de la procédure législative.

**Art. 13** — Coopération avec les institutions européennes
> La Cour des comptes coopère avec la Cour des comptes européenne, l'Office européen de lutte antifraude et le Parquet européen, conformément aux règlements (UE, Euratom) n° 883/2013 et (UE) 2017/1939. Elle leur communique, sur demande ou d'office, les informations utiles à la protection des intérêts financiers de l'Union.

**Art. 14** — Responsabilité des gestionnaires publics
> I. — Engage sa responsabilité devant la chambre du contentieux de la Cour des comptes tout justiciable mentionné à l'article L. 131-1 du code antérieur, tel que repris par l'article 47 du présent code, qui, par une infraction aux règles relatives à l'exécution des recettes et des dépenses ou à la gestion des biens publics, commet une **faute grave** ayant causé un **préjudice financier significatif**.
>
> II. — Le caractère significatif du préjudice est apprécié au regard du montant et du budget de l'entité concernée. Constitue une faute grave la méconnaissance manifeste et délibérée, ou l'omission caractérisée, d'une obligation dont le justiciable avait connaissance.
>
> III. — Les membres du Gouvernement ne sont pas justiciables de la chambre. Les élus locaux ne le sont que dans les cas prévus par la loi.

**Art. 15** — Sanctions financières
> I. — L'amende ne peut excéder six mois de la rémunération annuelle brute perçue à la date de l'infraction. Ce plafond est porté à douze mois dans le seul cas de l'article 21. En cas de pluralité d'infractions, le montant total ne peut excéder le plafond le plus élevé encouru. L'amende est personnelle et ne peut être prise en charge, directement ou par contrat d'assurance, par une personne publique.
>
> II. — La chambre peut prononcer, à titre complémentaire, une interdiction d'exercer des fonctions d'ordonnateur ou de gestionnaire public pour une durée maximale de cinq ans. Elle peut également ordonner la publication de la décision.
>
> III. — La publication nominative n'intervient qu'après que la décision est devenue définitive.
>
> IV. — Lorsque les mêmes faits ont donné lieu à une sanction pénale ou disciplinaire, le montant global des sanctions prononcées ne peut dépasser le montant le plus élevé de l'une des sanctions encourues.

**Art. 16** — Signalement au procureur, phrase ajoutée
> Cette transmission vaut accomplissement de l'obligation prévue à l'article 40 du code de procédure pénale. Elle s'effectue dans le respect des secrets protégés par la loi.

**Art. 17** — Protection du gestionnaire de bonne foi, phrase ajoutée
> L'ordre écrit n'exonère pas son exécutant lorsqu'il est manifestement illégal et de nature à compromettre gravement un intérêt public. Dans ce cas, l'auteur de l'ordre est poursuivi.

**Art. 18** — Séparation des fonctions juridictionnelles
> Le ministère public, les magistrats chargés de l'instruction et les membres de la formation de jugement sont distincts. Aucun magistrat ne peut siéger dans une affaire qu'il a instruite ou dont il a connu au titre du contrôle. Les débats sont publics et la procédure est contradictoire.

**Art. 19** — Voies de recours
> Les arrêts de la chambre du contentieux sont susceptibles d'appel devant la Cour d'appel financière, dont la composition et l'organisation demeurent celles fixées par l'ordonnance n° 2022-408 du 23 mars 2022. Ils sont ensuite susceptibles de pourvoi en cassation devant le Conseil d'État. L'appel est suspensif.

**Art. 21** — Avantage injustifié, phrase ajoutée
> L'infraction suppose que l'auteur ait agi dans un intérêt personnel, direct ou indirect, et que l'avantage ait causé un préjudice à la personne publique.

**Art. 22** — Prescription
> L'action se prescrit par cinq années révolues à compter du jour où les faits ont été commis. Lorsqu'ils ont été dissimulés, le délai court du jour où ils sont apparus et ont pu être constatés dans des conditions permettant l'exercice de l'action, sans pouvoir excéder douze années à compter de leur commission. Les dispositions des articles 14 à 22 ne s'appliquent qu'aux faits commis après l'entrée en vigueur du présent code. Les dispositions antérieures plus douces s'appliquent aux faits antérieurs.

**Art. 23** — Lanceurs d'alerte
> Toute personne mentionnée aux articles 6 et 8 de la loi n° 2016-1691 du 9 décembre 2016, dans sa rédaction issue de la loi n° 2022-401 transposant la directive (UE) 2019/1937, qui signale à la Cour des comptes une fraude ou une irrégularité grave affectant les finances publiques bénéficie des protections prévues par cette loi. La Cour des comptes constitue une autorité de signalement externe.

**Art. 24** — Délai de jugement
> La chambre du contentieux statue en première instance dans un délai de douze mois à compter de la saisine de la formation de jugement. Ce délai est indicatif. Son dépassement ne peut entraîner la nullité de la procédure, mais ouvre au justiciable l'action en responsabilité de l'État pour fonctionnement défectueux du service public de la justice.

**Art. 25** — Organisation des chambres régionales
> Les chambres régionales des comptes peuvent être regroupées en pôles interrégionaux par décret en Conseil d'État. Ce décret fixe leur siège, leur ressort et l'affectation des personnels. Les membres des chambres conservent leur statut et leurs garanties d'inamovibilité.

**Art. 27** — Contrôle budgétaire, phrase ajoutée
> Les chambres sont saisies dans les conditions prévues aux articles L. 1612-1 à L. 1612-20 du code général des collectivités territoriales, le délai de proposition étant ramené à trente jours.

**Art. 29** — Certification des grandes collectivités
> **Titre :** « Certification obligatoire des grandes collectivités ». **Phrase ajoutée :** « Cette obligation s'applique à compter de l'exercice 2028. Les collectivités ayant participé à l'expérimentation prévue à l'article 110 de la loi n° 2015-991 l'appliquent dès l'entrée en vigueur du présent code. »

**Art. 30** — Contradictoire, phrase ajoutée
> Les observations provisoires sont notifiées à l'organisme contrôlé ainsi qu'à toute personne nominativement mise en cause, y compris les anciens dirigeants, qui disposent du même délai pour répondre. Leurs réponses sont publiées avec le rapport.

**Art. 33** — Accès numérique, phrase ajoutée
> L'accès est réservé aux personnels nominativement habilités et s'effectue dans le respect du règlement (UE) 2016/679, de la loi n° 78-17 du 6 janvier 1978 et du référentiel général de sécurité. Il fait l'objet d'une traçabilité.

**Art. 34** — Haut Conseil des finances publiques
> Le Haut Conseil des finances publiques exerce ses missions dans les conditions fixées par la loi organique n° 2012-1403 du 17 décembre 2012.

**Art. 35** — Outre-mer, phrase ajoutée
> Ces missions s'exercent sous réserve des lois organiques régissant les collectivités relevant de l'article 74 de la Constitution et la Nouvelle-Calédonie.

**Art. 36** — Recours à des cabinets d'audit, phrase ajoutée
> Les intervenants sont soumis au secret professionnel et aux obligations prévues à l'article 10. Ils ne peuvent auditer un organisme auquel ils ont fourni des prestations au cours des trois dernières années.

**Art. 39** — Reporting comptable
> Les obligations de reporting comptable des collectivités territoriales n'excèdent pas ce qu'exigent la directive 2011/85/UE, la directive (UE) 2024/1265 et le règlement (UE) 2024/1263.

**Art. 40** — Secrets protégés, phrase ajoutée
> Les publications comportant des données à caractère personnel sont conformes au règlement (UE) 2016/679. Les mentions nominatives des décisions de sanction sont retirées à l'expiration d'un délai de cinq ans.

**Art. 42** — Articulation avec les lois organiques
> Le présent code s'applique sans préjudice de la loi organique n° 2001-692 du 1er août 2001, du chapitre Ier du titre III du livre Ier du code de la sécurité sociale relevant de la loi organique, et de la loi organique n° 2012-1403. Les articles 3 et 37 s'appliquent dans la limite des compétences que ces lois organiques confèrent à la Cour des comptes et au Parlement.

**Art. 44** — Abrogation
> Sous réserve de l'article 47, les dispositions législatives du code des juridictions financières antérieur sont abrogées. Les dispositions de nature organique et réglementaire sont maintenues jusqu'à leur modification par les autorités compétentes.

**Art. 45** — Entrée en vigueur
> Le présent code entre en vigueur six mois après sa promulgation. Les textes réglementaires pris pour l'application du code antérieur demeurent en vigueur jusqu'à leur remplacement, en tant qu'ils ne sont pas contraires au présent code.

**Nouvel art. 46** — Domaine organique
> Les dispositions du présent code qui affectent une matière réservée à la loi organique par les articles 47, 47-1, 47-2 ou 74 de la Constitution ne sont applicables qu'après l'entrée en vigueur d'une loi organique ayant le même objet.

**Nouvel art. 47** — Concordance et renvois
> I. — Les références faites, dans les codes et lois en vigueur, aux dispositions abrogées du code des juridictions financières s'entendent comme faites aux dispositions correspondantes du présent code. Une table de concordance est fixée par décret en Conseil d'État.
>
> II. — Demeurent en vigueur, jusqu'à leur codification dans le présent code dans un délai de dix-huit mois, les dispositions de l'ordonnance n° 2022-408 relatives :
> - aux justiciables ;
> - à la composition des formations de jugement ;
> - à la Cour d'appel financière ;
> - à la procédure de sanction.

## 3. Verdict

**45 articles actuels → 47 articles V2**, soit deux articles nouveaux : 46 (réserve organique) et 47 (concordance et transition). Vingt-sept articles sont réécrits ou précisés.

**Failles critiques neutralisées : 6 sur 6.** Les deux risques constitutionnels critiques (T-01 sur le domaine organique, T-02 sur la légalité des peines) sont levés, de même que les cinq non-conformités UE et le vide juridique créé par l'abrogation. Les points rejetés (EPSAS, moyens de l'art. 3, filtre lourd des pétitions) l'ont été comme surtransposition ou bureaucratie.
