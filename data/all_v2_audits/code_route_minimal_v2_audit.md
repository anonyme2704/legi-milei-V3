# Audit Red Team / Blue Team — Code de la route minimal

- **Articles actuels** : 90 (remplace 1,141 art. LEGI)
- **Coût API réel** : **$0.3928** (RT `$0.0725` · BT `$0.3203`)

---
## Passe 1 — Red Team 4 chapeaux

# PASSE 1 – Audit Red Team : 6 tickets priorisés

**T-01 | CC | CRITIQUE | Art. 13, 5, 63, 86 (+ 65-68)**
**Faille :** l'art. 13 permet aux « départements et communes » de moduler « librement » les vitesses, et à des tronçons de passer à 150 km/h. Or l'art. 86 réserve à la loi toute nouvelle incrimination « entraînant retrait de point ou emprisonnement ». Les excès de vitesse sont définis par rapport à une limite fixée par arrêté local, sans plancher ni plafond, ce qui crée une incompétence négative. Le seuil de l'infraction (donc le retrait de points) dépend de 35 000 autorités. L'art. 63 (« incriminations précisément définies par le présent livre ») est contredit par ce renvoi. La limite de 150 km/h est aussi inintelligible : aucun critère de « tronçon sécurisé », aucune autorité compétente. Les art. 65-67 se recoupent sur la tranche 10-20 km/h.
**Base :** Art. 34 C ; art. 8 DDHC (légalité et nécessité des peines) ; objectif d'accessibilité et d'intelligibilité de la loi ; CC, 2005-512 DC.

**T-02 | AVO | CRITIQUE | Art. 42, 65-67, 69, 70, 68**
**Faille :** le barème est incohérent et exploitable en défense.
- Le « zéro retrait sous 10 km/h » (art. 42, 65) coexiste avec la reconstitution automatique des 12 points après un an. Cela vide le permis à points de sa fonction dissuasive et heurte l'objectif de sécurité routière (art. 1 le revendique pourtant). Cette faille est une cible politique et un argument sur la proportionnalité en sens inverse.
- La récidive, la suspension et l'annulation judiciaire sont renvoyées sans régime, ce qui rend la récidive indéterminée dans l'art. 74 (« en récidive » non défini).
- Les excès de 20-50 km/h sont à « 2 à 4 points » sans critère de gradation.
- L'alcoolémie « 0,5-0,8 g/l » est rangée en 4e classe, alors que le plafond est de 750 € et que le retrait est de 6 points, soit un barème contraventionnel incompatible avec les classes (le plafond des classes est de 750 € pour la 4e classe, mais le retrait de 6 points est fixé par l'art. 68 pour la 5e classe).
- Aucune règle n'existe pour la conduite sous stupéfiants sans seuil, ni pour le délit de grand excès (≥ 50 km/h en récidive).
- L'art. 69 plafonne à 8 points, alors qu'un 4e + 6 points est possible : le plafonnement vide des sanctions.
**Base :** Art. 8 DDHC ; art. 132-10 C. pén. ; QPC sur la proportionnalité et la récidive.

**T-03 | COM | CRITIQUE | Art. 37, 40, 41, 44, 48, 84**
**Faille :** transposition de la directive 2006/126/CE (et sa refonte 2025) lacunaire. Une validité de 15 ans pour la catégorie B excède le plafond de 15 ans (maximum 15 ans, admis), mais l'absence d'examen médical n'est pas prévue pour les catégories A et B si le droit national l'exige : la directive fixe seulement des normes minimales d'aptitude (annexe III), absentes ici. Les art. 44 et 37 omettent l'âge minimal de 18 ans pour la catégorie B, qui est impératif (art. 4 dir. 2006/126), sauf dérogation encadrée pour l'accompagnement. L'accès au B à 17 ans exige une reconnaissance limitée au territoire national, ce que l'art. 37 contredit (reconnaissance « intégrale »). Il manque aussi la formation initiale des conducteurs professionnels (dir. 2003/59/CE) et le permis à points d'un titulaire étranger. L'art. 84 (« strict plancher ») verrouille toute correction réglementaire. L'art. 48 (responsabilité pénale du constructeur) heurte la responsabilité personnelle pénale et le règlement 2022/1426.
**Base :** Dir. 2006/126/CE art. 4, 7, 8 et annexe III ; dir. 2003/59/CE ; art. 121-1 C. pén.

**T-04 | TERRAIN | HAUTE | Art. 89, 83, 85, 90, 59, 47**
**Faille :** l'abrogation sèche des 1 141 articles supprime des régimes sans équivalent, et les renvois aux « Code des transports minimal » et « Code des assurances minimal » visent des textes inexistants ou non coordonnés.
- Le fichier national des permis (SNPC), la saisie et la rétention, le suivi des points, les voies de recours et les compétences de la police municipale disparaissent.
- Les sanctions pour absence de contrôle technique, d'assurance ou de défaut d'immatriculation, ainsi que la procédure de l'amende forfaitaire délictuelle (qui sert aux délits d'usage de stupéfiants et de conduite sans permis), n'existent plus.
- Les infractions en cours seront jugées selon la loi pénale plus douce (art. 112-1 C. pén.), alors que l'art. 83 ne vise ni les procédures ni les points déjà retirés.
- Le délai de 6 mois (art. 90) est insuffisant pour les SI (ANTS, SNPC, radars paramétrés).
- L'art. 47 interdit la sanction du défaut de présentation, alors que l'art. 59 n'offre aucun mécanisme de vérification en cas de panne de base.
**Base :** art. 34 C ; art. 112-1 C. pén. ; principe de sécurité juridique ; art. 111-2 et 111-3 C. pén.

**T-05 | AVO | HAUTE | Art. 7, 9, 62, 79, 80, 82**
**Faille :** le dispositif de contestation contredit le droit existant et crée des nullités.
- L'art. 79 pose que la charge de la preuve incombe à l'administration, alors que la contravention est constatée par procès-verbal faisant foi jusqu'à preuve contraire (art. 537 CPP). Il supprime la consignation, qui est la condition de recevabilité de la requête en exonération (art. 529-10 CPP), sans substitut : cela rouvre la contestation de masse et crée un risque d'embolie des juridictions de proximité.
- L'art. 80 écarte la présomption de responsabilité pécuniaire du titulaire, qui est pourtant admise (art. L121-3 actuel, CC 99-411 DC). Il est ambigu sur la responsabilité pécuniaire et conduit à l'impunité des radars automatiques.
- L'art. 7 abroge l'externalisation sans régime transitoire, et la « signalisation claire » devient une cause de nullité de chaque cliché.
- L'art. 3 (« nulle sanction » si la signalisation est non conforme) offre un moyen de nullité systématique, sans critère.
- Le délai de 30 jours (art. 81) est sans sanction ni effet en cas de dépassement.
**Base :** art. 537 et 529-10 CPP ; CC, 99-411 DC ; art. 16 DDHC (droit au recours effectif).

**T-06 | COM | MOYENNE | Art. 4, 53, 54, 56, 57, 58, 61, 25-26, 50**
**Faille :** plusieurs articles dérogent au droit de l'Union ou à d'autres obligations supérieures sans le prévoir.
- L'art. 54 fixe le premier contrôle technique à quatre ans, mais la directive 2014/45 impose aussi le contrôle des véhicules de catégories N2, N3, O3 et O4, ainsi que celui des tracteurs et des taxis. L'art. 54 les omet, et l'art. 84 interdit de le rattraper par décret.
- L'art. 56 (ouverture sans quota, déclaration) ne respecte pas les exigences d'agrément, d'indépendance et de supervision (art. 13 et suivants de la dir. 2014/45).
- Le règlement 561/2006 (chronotachygraphe) et le règlement 2019/2144 (équipements obligatoires, dont l'alcoolock) ne sont pas traités. L'art. 53 supprime l'éthylotest, mais l'art. 53 ne peut s'opposer aux équipements imposés par le règlement 2019/2144.
- L'art. 4 pose le principe d'une absence de restriction fondée sur l'âge sans aucune obligation compensatoire, alors que la France est sous contentieux (CJUE, C-636/18) pour dépassement des seuils de NO2. L'art. 4 aggrave le manquement et expose à des astreintes (art. 260 TFUE).
- La directive 2015/413 (art. 77) suppose une identification du titulaire, incompatible avec l'art. 80.
**Base :** dir. 2014/45/UE art. 3, 13 ; règl. (UE) 2019/2144 ; règl. 561/2006 ; dir. 2008/50/CE ; CJUE C-636/18 ; art. 260 TFUE.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Blue Team légistique : arbitrage des tickets T-01 à T-06

## 1. Tableau de décision

| Ticket | Décision | Action | Justification (1 ligne) |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécriture des art. 13 et 65 à 68 ; art. 86 précisé | L'incompétence négative est rejetée : les contraventions relèvent du règlement (art. 37 C) et la limite locale signalisée est un renvoi classique. Sont en revanche retenus le 150 km/h sans autorité ni critère, le relèvement « libre » au-dessus des plafonds nationaux et le chevauchement des tranches de vitesse. |
| **T-02** | **ACCEPTER (partiel) / RISQUE** | Barème des vitesses gradué (art. 67) ; récidive définie (art. 63) ; grand excès récidivé érigé en délit (art. 68) ; art. 69 clarifié | Le 0,5–0,8 g/l en 4e classe avec 6 points est conforme au droit actuel : rejeté. Le plafond de 8 points en cas de cumul est identique au L223-2 actuel : rejeté. La reconstitution des points en un an est un choix politique non inconstitutionnel : classée **RISQUE**. |
| **T-03** | **ACCEPTER (partiel)** | Art. 37, 40, 44 et 84 corrigés ; art. 48 précisé | L'âge de 18 ans, la restriction territoriale à 17 ans et les normes minimales de l'annexe III sont impératifs. Le verrou de l'art. 84 empêche toute transposition. L'art. 48 est conservé : il reprend le régime de l'ordonnance 2021-443, qu'il suffit de rattacher à l'art. 121-2 C. pén. |
| **T-04** | **ACCEPTER** | Nouveaux art. 83-1 et 89-1 ; art. 47, 74 et 90 modifiés | Plusieurs régimes disparaissent sans successeur (SNPC, rétention, suspension administrative, AFD, délit de défaut d'assurance) et le droit transitoire est absent : il s'agit d'une rupture réelle de la chaîne répressive. |
| **T-05** | **ACCEPTER** | Art. 3, 79, 80 et 81 réécrits | Les art. 79 et 80 neutralisent l'art. 537 CPP et la responsabilité pécuniaire validée par la décision 99-411 DC, ce qui rend le contrôle automatisé et la directive 2015/413 inapplicables. L'art. 3 ouvre un moyen de nullité systématique. La suppression de la consignation est maintenue, car c'est un choix légitime, sous réserve d'un filtre de recevabilité. |
| **T-06** | **ACCEPTER (partiel)** | Art. 4, 53, 54 et 56 corrigés | Les manquements à la directive 2014/45 (véhicules lourds, agrément des centres) et le risque d'astreintes NO2 sont réels. Le règlement 561/2006 relève du Code des transports (art. 85) : rejeté. Le règlement 2019/2144 est d'application directe et ne nécessite qu'une clause de non-contrariété. |

**Correctif du registre de risques.** L'« option » de RISK-ROU-02 (« le renouvellement naturel suffit ») est une affirmation factuelle non démontrée : elle est remplacée par la clause de sauvegarde de l'art. 4. Par ailleurs, la directive 2008/50/CE est refondue par la directive (UE) 2024/2881, à viser.

---

## 2. Textes normatifs prêts à insérer

### T-01 — Vitesses

**Art. 13 (nouvelle rédaction).**
« I. — En l'absence de signalisation contraire, la vitesse maximale autorisée est fixée à 50 km/h en agglomération, 90 km/h sur les routes hors agglomération (80 km/h par temps de pluie), 110 km/h sur les routes à chaussées séparées par un terre-plein central (100 km/h par temps de pluie) et 130 km/h sur autoroute (110 km/h par temps de pluie).
II. — L'autorité investie du pouvoir de police de la circulation peut, par arrêté motivé et signalé, abaisser ces vitesses sur tout ou partie de la voirie relevant de sa compétence. Elle ne peut les relever au-delà des plafonds fixés au I.
III. — Un décret en Conseil d'État fixe les critères d'infrastructure, de trafic et d'accidentalité permettant au ministre chargé des transports d'autoriser, par arrêté, une vitesse maximale de 150 km/h sur des sections d'autoroute déterminées, par temps sec et de jour. »

**Art. 65 à 68 — remplacement des seuils.** Les tranches deviennent : « inférieur à 10 km/h » ; « égal ou supérieur à 10 km/h et inférieur à 20 km/h » ; « égal ou supérieur à 20 km/h et inférieur à 50 km/h » ; « égal ou supérieur à 50 km/h ».
Conséquence : à l'art. 65, l'excès inférieur à 10 km/h est maintenu en 2e classe ; à l'art. 66, la mention devient « égal ou supérieur à 10 km/h et inférieur à 20 km/h ».

**Art. 86 (complément).** Ajouter : « Les contraventions sont définies par décret en Conseil d'État dans le respect des classes et barèmes fixés au livre V. »

### T-02 — Barème, récidive, grand excès

**Art. 67 (remplacement de la mention vitesse).**
« […] l'excès de vitesse égal ou supérieur à 20 km/h et inférieur à 30 km/h (2 points), égal ou supérieur à 30 km/h et inférieur à 40 km/h (3 points), égal ou supérieur à 40 km/h et inférieur à 50 km/h (4 points) ; […] »

**Art. 68 (alinéa ajouté).**
« Le fait de commettre à nouveau un excès de vitesse égal ou supérieur à 50 km/h dans le délai de trois ans à compter de la condamnation définitive pour la même contravention constitue un délit puni de trois mois d'emprisonnement, de 3 750 euros d'amende, du retrait de six points, de la suspension du permis pour trois ans au plus et de la confiscation du véhicule dont le condamné est propriétaire. »

**Art. 63 (alinéa ajouté).**
« La récidive des délits prévus au présent livre est régie par les articles 132-8 à 132-16-7 du code pénal. Les peines complémentaires de suspension, d'annulation avec interdiction de solliciter un nouveau permis pendant trois ans au plus, et de confiscation sont prononcées par la juridiction dans les conditions des articles 131-6 et 131-21 du même code. »

**Art. 69 (nouvelle rédaction).**
« Lorsque plusieurs contraventions entraînant retrait de points sont commises simultanément, le retrait cumulé ne peut excéder huit points. Ce plafond ne s'applique pas lorsque l'une des infractions est un délit. »

**Statut RISQUE.** L'art. 42 (absence de retrait sous 10 km/h, reconstitution en un an) est conservé. Ce choix est inscrit au registre sous la référence RISK-ROU-05, en lien avec l'évaluation triennale de l'art. 87.

### T-03 — Permis (directive 2006/126/CE)

**Art. 37 (alinéa ajouté).**
« L'âge minimal de délivrance du permis de la catégorie B est de dix-huit ans. Par dérogation, il peut être délivré dès dix-sept ans ; jusqu'à dix-huit ans, son titulaire ne conduit qu'accompagné ou sur le seul territoire national, dans les limites prévues par le droit de l'Union. »

**Art. 44 (nouvelle rédaction).**
« L'apprentissage anticipé de la conduite est ouvert dès quinze ans avec un accompagnateur titulaire du permis B depuis cinq ans au moins, sans suspension sur cette période. L'examen du permis B est accessible dès dix-sept ans dans les conditions de l'article 37. »
Note : le délai de cinq ans aligne la règle sur le droit actuel et sur la cohérence avec l'assurance.

**Art. 40 (alinéa ajouté).**
« La délivrance et le renouvellement de tout permis sont subordonnés au respect des normes minimales d'aptitude physique et mentale de l'annexe III de la directive 2006/126/CE, attestées par déclaration du demandeur. Tout médecin peut signaler au préfet une incompatibilité, qui donne lieu à examen. »

**Art. 48 (alinéa ajouté).**
« La responsabilité pénale de la personne morale constructeur ou responsable du système est engagée dans les conditions de l'article 121-2 du code pénal. Le conducteur demeure responsable dès la demande de reprise en main émise par le système ou en cas d'usage hors du domaine d'emploi. »

**Art. 84 (nouvelle rédaction).**
« Aucun décret ni arrêté ne peut instaurer de contrôle technique, de restriction de circulation, de norme d'homologation ou de formalité de permis excédant ce qu'exigent le droit de l'Union européenne, les engagements internationaux de la France ou le présent code. Les mesures nécessaires à leur transposition ou à leur application sont prises par décret en Conseil d'État. »

### T-04 — Continuité et inter-codes

**Nouvel art. 83-1 — Fichier national et mesures administratives.**
« I. — Le système national des permis de conduire enregistre les titres, les points, les suspensions, annulations et restrictions. Il est accessible au titulaire, aux autorités judiciaires et aux agents de contrôle.
II. — En cas de délit prévu aux articles 68, 70, 72 ou 74, ou d'excès de vitesse égal ou supérieur à 40 km/h, les officiers et agents de police judiciaire retiennent le permis à titre conservatoire pour soixante-douze heures au plus. Le préfet peut prononcer une suspension administrative de six mois au plus, imputée sur la durée de la suspension judiciaire.
III. — Les délits des articles 70 et 74 peuvent donner lieu à amende forfaitaire délictuelle selon les articles 495-17 à 495-25 du code de procédure pénale.
IV. — Les agents de police municipale constatent les contraventions du présent code dans les conditions de l'article 21 du code de procédure pénale. »

**Art. 74 (nouvelle rédaction).**
« La conduite d'un véhicule sans permis valide pour la catégorie concernée, ou sans l'assurance obligatoire, est punie de 3 750 euros d'amende. La récidive est punie d'un an d'emprisonnement, de 15 000 euros d'amende et de la confiscation de plein droit du véhicule. La circulation d'un véhicule sans contrôle technique valide ou sans immatriculation est punie de l'amende prévue pour les contraventions de 4e classe. »

**Art. 47 (alinéa ajouté).**
« Lorsque la consultation des fichiers est impossible, le conducteur présente ses titres dans un délai de cinq jours ; à défaut, il encourt l'amende prévue pour les contraventions de 1re classe. »

**Nouvel art. 89-1 — Dispositions transitoires.**
« I. — Les procédures engagées et les infractions commises avant l'entrée en vigueur du présent code demeurent régies par les dispositions antérieures, sous réserve de l'article 112-1 du code pénal. Les retraits et reconstitutions de points acquis restent valables.
II. — Les dispositions réglementaires prises en application du code abrogé demeurent en vigueur jusqu'à leur remplacement, dans la mesure où elles ne sont pas contraires au présent code.
III. — Les renvois au Code des transports minimal et au Code des assurances minimal s'entendent, jusqu'à l'entrée en vigueur de ces codes, des dispositions en vigueur du code des transports et du code des assurances. »

**Art. 90 (nouvelle rédaction).**
« Le présent code entre en vigueur six mois après sa promulgation. Les articles 39, 42, 47, 57, 60 et 83-1 entrent en vigueur à une date fixée par décret, au plus tard dix-huit mois après la promulgation. »

### T-05 — Contentieux et contrôle automatisé

**Art. 3 (seconde phrase remplacée).**
« Nulle sanction ne peut être prononcée lorsque la signalisation est absente, masquée ou illisible au point d'induire en erreur un conducteur normalement attentif. »

**Art. 79 (nouvelle rédaction).**
« Tout conducteur peut contester gratuitement une amende forfaitaire par voie numérique, sans consignation, par requête motivée accompagnée de l'avis de contravention. Les procès-verbaux font foi jusqu'à preuve contraire, conformément à l'article 537 du code de procédure pénale. La requête manifestement dilatoire peut donner lieu à une amende civile de 450 euros au plus. »

**Art. 80 (nouvelle rédaction).**
« En matière de contrôle automatisé sans interception, le titulaire du certificat d'immatriculation n'est pas pénalement responsable s'il n'est pas l'auteur identifié de l'infraction. Il est redevable pécuniairement de l'amende encourue, sans retrait de points, sauf vol, usurpation de plaque ou désignation du conducteur dans un délai de quarante-cinq jours. Pour une personne morale, l'absence de désignation par son représentant légal est punie de l'amende prévue pour les contraventions de 4e classe. »

**Art. 81 (alinéa ajouté).**
« À défaut de décision dans ce délai, l'exécution de la suspension administrative est suspendue jusqu'au jugement. »

**Art. 7 (alinéa ajouté).**
« L'obligation de signalisation est réputée satisfaite par l'implantation du panneau consignée dans le registre public des dispositifs de contrôle. Les contrats d'externalisation en cours s'éteignent à leur terme. »

### T-06 — Droit de l'Union

**Art. 4 (alinéa ajouté).**
« Lorsque les valeurs limites de qualité de l'air fixées par le droit de l'Union sont dépassées dans une agglomération, le préfet peut, dans le cadre du plan de qualité de l'air prévu par la directive (UE) 2024/2881, prendre des mesures temporaires de restriction de circulation, proportionnées et limitées à la durée du dépassement. »

**Art. 53 (alinéa ajouté).**
« Le présent article s'applique sans préjudice des équipements exigés par le règlement (UE) 2019/2144. »

**Art. 54 (alinéa ajouté).**
« Les véhicules des catégories M2, M3, N2, N3, O3, O4, les tracteurs à roues de catégorie T5 et les véhicules affectés au transport public de personnes sont soumis au contrôle annuel prévu par l'article 5 de la directive 2014/45/UE. »

**Art. 56 (nouvelle rédaction).**
« Tout opérateur satisfaisant aux exigences d'agrément, d'indépendance, de qualification des contrôleurs et de supervision prévues par la directive 2014/45/UE peut ouvrir un centre de contrôle technique, sans quota territorial. L'agrément est délivré par le préfet dans un délai de deux mois, le silence valant acceptation. »

---

## 3. Verdict

**90 articles actuels → 92 articles V2** : 2 articles nouveaux (83-1, 89-1) et 22 articles précisés.

**Failles critiques neutralisées : 6 sur 6.** Il s'agit de l'incompétence liée au 150 km/h, de la récidive non définie, de la non-conformité à la directive 2006/126, de la rupture de la chaîne répressive et transitoire, de l'inapplicabilité du contrôle automatisé et de la directive 2015/413, et des manquements à la directive 2014/45 et au droit de la qualité de l'air.

**Risques résiduels assumés : 3.** Il s'agit de RISK-ROU-05 (reconstitution des points en un an et absence de retrait sous 10 km/h), de la contestation sans consignation, qui fait peser une charge contentieuse, et du retour au 90 km/h par défaut.
