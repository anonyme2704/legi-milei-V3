# Stress-Test Massif de Jurisprudence — DeepSeek V4.1-Flash (`deepseek-flash`)

- **Date** : 2026-12-16 21:49
- **Décisions réelles évaluées** : **869** (Cour de cassation, Conseil d'État, QPC) sur **37 codes minimaux**
- **Coût API DeepSeek réel** : **$0.1027**
- **Répartition des verdicts** : `JUGEABLE` = **334** · `CHOIX_POLITIQUE` = **43** · `HORS_CHAMP` = **360** · `LACUNE_REELLE` = **132** (dont **45** `CRITIQUE/HAUTE`)

## Classement des codes par lacunes critiques/hautes détectées

| Code minimal | Arrêts testés | Jugeables | Choix pol. | Lacunes C/H | Coût USD |
|---|---:|---:|---:|---:|---:|
| **Code de procédure pénale minimal** | 280 | 97 | 2 | **23** | $0.0334 |
| **Code des procédures civiles d'exécution minimal** | 120 | 47 | 1 | **12** | $0.0147 |
| **Code civil minimal** | 25 | 6 | 0 | **3** | $0.0029 |
| **Code pénal minimal** | 12 | 3 | 1 | **2** | $0.0015 |
| **Code de procédure civile minimal** | 220 | 47 | 2 | **2** | $0.0255 |
| **Code de l'organisation judiciaire (COJ) minimal** | 4 | 3 | 0 | **1** | $0.0012 |
| **Code général des impôts & procédures fiscales minimal (V3.0 — 63 articles)** | 19 | 4 | 12 | **1** | $0.0020 |
| **Code du travail minimal (V4.0 — 106 articles)** | 60 | 6 | 20 | **1** | $0.0068 |
| **Code de la santé publique minimal (V2.0 — 60 articles)** | 2 | 0 | 2 | **0** | $0.0003 |
| **Code rural et de la pêche maritime minimal (V2.0 — 55 articles)** | 3 | 0 | 3 | **0** | $0.0004 |
| **Code unique Artisanat, Tourisme, Sport & Cinéma minimal (V2.0 — 56 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de l'action sociale et des familles minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **CESEDA (Étrangers et Asile) minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code général des collectivités territoriales minimal (V3.1 — 57 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code général de la fonction publique minimal (V2.0 — 51 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de justice administrative (CJA) minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code des juridictions financières (CJF) minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de la commande publique minimal (V2.0 — 56 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code monétaire et financier minimal (V2.0 — 62 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de la consommation minimal (V3.0)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code des postes et des communications électroniques minimal (V3.0 — 51 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de la sécurité intérieure (CSI) minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de la défense minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code des douanes minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de l'éducation minimal (V2.0 — 56 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de l'énergie minimal (V2.0 — 51 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de l'environnement minimal (V2.0 — 60 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de l'expropriation minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code minier minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code du patrimoine minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code unique des pensions publiques, militaires & marins minimal** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de la propriété intellectuelle minimal (V2.0 — 57 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de la sécurité sociale minimal (V3.0 — 62 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code des transports minimal (V2.0 — 60 articles)** | 0 | 0 | 0 | **0** | $0.0000 |
| **Code de commerce minimal (V2.0)** | 3 | 2 | 0 | **0** | $0.0007 |
| **Code minimal de la construction et de l'urbanisme (V2.0 — 60 articles)** | 1 | 0 | 0 | **0** | $0.0002 |
| **Code électoral minimal** | 120 | 119 | 0 | **0** | $0.0132 |

## Top des vraies lacunes CRITIQUES / HAUTES détectées sur cas réels

### Code de procédure pénale minimal (23 lacunes C/H)
- **[HAUTE]** `R3-code_pro-031` (art. 40, 41, 42, 49) : Le code minimal ne prévoit aucune procédure ni voie de recours (double degré) pour l'examen des requêtes en confusion de peines, ni ne désigne la juridiction compétente pour les incidents d'exécution.
- **[HAUTE]** `R3-code_pro-036` (art. 20, 40, 81) : Le code minimal impose l'information du droit de se taire en garde à vue (art. 20) mais ne prévoit pas expressément cette information devant le JLD statuant sur contrôle judiciaire ou ARSE dans le cadre d'une convocation par procès verbal.
- **[HAUTE]** `R3-code_pro-037` (art. 20, 41, 81) : Le code minimal ne prévoit pas l'information de la personne mise en examen du droit de se taire devant le JLD appelé à statuer sur la détention provisoire dans le cadre d'une instruction.
- **[HAUTE]** `R3-code_pro-045` (art. 62, 65) : Le code ne prévoit aucune voie de recours ni double degré de juridiction contre les décisions statuant sur les incidents contentieux d'exécution d'une peine de confiscation.
- **[HAUTE]** `R3-code_pro-060` (art. 42, 78) : Absence de régime spécifique de durée de la détention provisoire des mineurs après mise en accusation criminelle, l'article 42 ne distinguant pas selon la minorité et l'article 78 renvoyant au CJPM minimal sans préciser les plafonds applicables.
- **[HAUTE]** `R3-code_pro-065` (art. 9, 40) : Le code ne confère aucune compétence au procureur européen délégué pour décider du placement, du maintien ou de la modification du contrôle judiciaire, ni ne règle le régime de ces décisions.
- **[HAUTE]** `R3-code_pro-071` (art. 81, VII) : L'article 81 VII prévoit l'information du tuteur ou curateur et la désignation d'un avocat, mais n'impose pas l'assistance obligatoire par un avocat durant la garde à vue d'un majeur protégé, contrairement à la solution constitutionnelle.
- **[HAUTE]** `R3-code_pro-079` (art. 81, VII) : L'article 81 VII impose l'information du tuteur ou curateur sans délai, mais ne prévoit pas l'obligation d'aviser le curateur ou tuteur de la prolongation de la garde à vue ou de la notification de nouveaux faits, contrairement à la réserve constitutionnelle.

### Code des procédures civiles d'exécution minimal (12 lacunes C/H)
- **[HAUTE]** `R3-code_pro-002` (art. 39) : Le code impose la plateforme numérique unique de signification mais ne fixe aucune règle de validité de la délivrance à une adresse erronée du bien saisi, laissant le juge sans critère pour apprécier le grief.
- **[HAUTE]** `R3-code_pro-032` (art. 21, 43) : Le code ne fixe aucun délai maximal de validité du commandement de payer valant saisie immobilière ni les conditions de sa prorogation ou de sa caducité en cas de report sine die de la vente forcée.
- **[HAUTE]** `R3-code_pro-037` (art. 8, 34, 46) : Le code ne règle pas la compétence juridictionnelle pour condamner le tiers saisi défaillant (JEX ou tribunal judiciaire) ni le régime des avis à tiers détenteur fiscaux, renvoyés à la voie réglementaire par l'article 46.
- **[HAUTE]** `R3-code_pro-051` (art. 21, 34) : Absence de procédure de contestation du certificat de non-paiement du prix d'adjudication et de compétence du JEX pour connaître de la réitération des enchères.
- **[HAUTE]** `R3-code_pro-068` (art. 21, 22, 46) : Le code ne fixe ni le délai de paiement du prix d'adjudication ni le régime de la résolution de la vente pour défaut de paiement, renvoyant la distribution du prix à un décret inexistant.
- **[HAUTE]** `R3-code_pro-101` (art. 21, 34, 35) : Le code ne fixe aucun délai de forclusion pour contester une saisie-attribution après l'audience d'orientation, ni ne règle l'articulation entre contestation de saisie-attribution et procédure d'orientation immobilière.
- **[HAUTE]** `R3-code_pro-106` (art. 11, 15) : Le code ne prévoit aucune règle sur l'immunité d'exécution des États étrangers et des biens affectés à des fins publiques, ni sur les conditions de renonciation à cette immunité.
- **[HAUTE]** `R3-code_pro-110` (art. 23, 46) : Le code ne règle pas l'articulation entre les mesures conservatoires de droit commun (art. 23) et les procédures conservatoires spéciales prévues par d'autres codes, notamment en matière de travail dissimulé.

### Code civil minimal (3 lacunes C/H)
- **[HAUTE]** `R3-code_civ-011` (art. 23) : L'article 23 ne règle pas l'incidence d'une mesure de curatelle prononcée en cours de délibéré sur la validité de la procédure sans assistance du curateur.
- **[HAUTE]** `R3-code_civ-014` (art. 16) : L'article 16 ne prévoit pas le retrait total de l'autorité parentale en cas de défaut de soins mettant en danger l'enfant, ni son incidence sur l'adoption par le conjoint.
- **[HAUTE]** `R3-code_civ-020` (art. 15) : L'article 15 ne règle pas la contestation d'une filiation établie par possession d'état constatée par acte de notoriété après le décès prétendu père.

### Code pénal minimal (2 lacunes C/H)
- **[HAUTE]** `R3-code_pen-004` (art. 1, 42, 58) : Le code minimal ne comporte aucune incrimination de participation à une entreprise de démoralisation de l'armée, de sorte que l'infraction poursuivie n'a plus de base légale précise au sens de l'article 1.
- **[HAUTE]** `R3-code_pen-011` (art. 1, 3, 12, 81) : Le code minimal ne définit ni ne réprime le refus d'obtempérer aggravé par la mise en danger d'autrui ni la conduite sans permis, de sorte que ces poursuites pénales sont sans base légale précise.

### Code de procédure civile minimal (2 lacunes C/H)
- **[HAUTE]** `R3-code_pro-088` (art. 52) : L'article 52 ne précise pas les conditions du contrôle de la compétence internationale indirecte du juge étranger, ni l'étendue du réexamen des faits déjà examinés par ce juge pour vérifier l'absence de fraude.
- **[HAUTE]** `R3-code_pro-117` (art. 39, 41) : Le code ne fixe aucun délai de constitution d'avocat pour l'intimé en appel ni la sanction de caducité de la déclaration d'appel.

### Code de l'organisation judiciaire (COJ) minimal (1 lacunes C/H)
- **[HAUTE]** `R3-code_coj-002` (art. 35) : Le code ne prévoit aucune procédure ni délai pour le renvoi préjudiciel devant la Cour de justice de l'Union européenne, alors que l'article 35 ne régit que la coopération directe entre juridictions.

### Code général des impôts & procédures fiscales minimal (V3.0 — 63 articles) (1 lacunes C/H)
- **[HAUTE]** `R3-code_cgi-019` (art. 54, 63) : Le code ne fixe ni les modalités de recouvrement des créances fiscales étrangères ni les voies de recours du contribuable contre une mise en demeure d'assistance internationale, l'article 54 ne visant que l'échange d'informations.

### Code du travail minimal (V4.0 — 106 articles) (1 lacunes C/H)
- **[HAUTE]** `R3-code_tra-017` (art. 33, 61, 65) : L'article 33 impose d'entendre le salarié avant sanction mais ne prévoit aucune notification du droit de se taire ni de droit à l'assistance, et l'article 61 supprime l'entretien préalable sans organiser de garantie équivalente pour les sanctions disciplinaires.

