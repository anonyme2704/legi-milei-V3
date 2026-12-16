# Audit Red Team / Blue Team — Code de la mutualité minimal

- **Articles actuels** : 40 (remplace 532 art. LEGI)
- **Coût API réel** : **$0.2496** (RT `$0.0440` · BT `$0.2056`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM – PASSE 1 : 6 tickets priorisés**

**T-01 | CC | CRITIQUE | Art. 39 (+ 1, 15-16, 32, 40)**
Faille : l'abrogation sèche des 532 articles supprime les dispositions qui fondent le régime mutualiste (principes de solidarité, interdiction de la sélection médicale et du questionnaire de santé, encadrement des cotisations en fonction du risque, dévolution des biens, règles de la mutualité sociale). Le code minimal ne les remplace pas. Les renvois à « la loi » (art. 12, 33) ou aux « Codes minimaux » pour l'essentiel (art. 2, 11, 37) créent des normes sans contenu. Le législateur n'exerce plus sa compétence (art. 34 C), ce qui constitue une incompétence négative susceptible d'affecter des garanties légales (alinéa 11 du Préambule de 1946, protection de la santé). L'art. 32 maintient les contrats et agréments mais ne règle pas leurs effets une fois la base légale abrogée.
Base : art. 34 C ; Cons. const., 2004-500 DC (incompétence négative) ; Préambule de 1946, al. 11 ; Cons. const., 2013-672 DC (liberté contractuelle et mutualisation).

**T-02 | COM | CRITIQUE | Art. 2, 3, 13, 22, 29, 34 (+ 7, 30)**
Faille : l'art. 13 invoque l'art. 4 de Solvabilité II. Or le seuil de 5 M€ de primes (ou 25 M€ de provisions) n'y est pas un régime « allégé » : en dessous, la directive ne s'applique pas du tout. Le texte confond exclusion et proportionnalité. L'art. 3 ne soumet à agrément que les « activités d'assurance au sens de Solvabilité II », alors que le droit de l'Union (art. 14 et 15 de la directive) impose l'agrément pour toute entreprise relevant de son champ. Les art. 22 et 34 ouvrent la retraite supplémentaire (IORP II, PEPP) sans règles d'agrément ni de transposition : IORP II relève d'un régime distinct, et les fonds de pension ne sont pas des assureurs. L'art. 30 (transfert de portefeuille) ne transpose pas le régime de redressement et de résolution : la directive 2025/1 sur le redressement et la résolution des assureurs (IRRD) n'est pas intégrée. La fusion transfrontalière (art. 34) renvoie à des mécanismes qui ne sont pas transposés (directive 2017/1132, fusions de sociétés de capitaux, mais pas de mutuelles).
Base : directive 2009/138/CE, art. 4, 14-15, 132 ; directive 2016/2341 (IORP II) ; règlement 2019/1238 (PEPP) ; directive (UE) 2025/1.

**T-03 | CC | HAUTE | Art. 16, 17, 18, 19**
Faille : l'abrogation du contrat responsable entraîne la perte de l'avantage fiscal et social attaché à ce statut. L'art. 16 promet « sans pénalité fiscale », ce qui ne peut être traité en loi ordinaire hors loi de finances ni sans financer la neutralité. L'art. 19 (chèque santé) contredit l'obligation de couverture collective (ANI 2013, art. L911-7 CSS), sans régime fiscal ni social défini, ce qui est une incompétence négative (art. 34 C) et une rupture d'égalité devant les charges publiques (art. 13 DDHC). L'art. 17 impose à tous les contrats une résiliation libre après un an : cela s'applique aux contrats en cours (art. 32), ce qui porte atteinte à l'économie des contrats légalement conclus (art. 4 DDHC et 16 DDHC, Cons. const. 2013-672 DC, 2021-828 DC). L'art. 18 est un cavalier pour le Code lui-même (art. 47 C, LOLF art. 34).
Base : art. 4, 13 et 16 DDHC ; art. 34, 47 C ; Cons. const., 2013-672 DC, 2021-828 DC.

**T-04 | AVO | HAUTE | Art. 5, 14, 20, 21, 24, 35, 36 (+ 31)**
Faille : l'accumulation d'obligations non sanctionnées. Aucune sanction ni autorité de contrôle n'est prévue pour les art. 5 (publication), 20 (cinq jours), 21 (tableau en euros réels) et 24 (médiation trente jours), alors que l'art. 31 dépénalise et ne prévoit que des mises en demeure. Cela vide ces obligations de portée et ouvre au contentieux sur le point de départ (réception de la demande complète ?). L'art. 14 (« jamais cédées ») est incompatible avec le RGPD (art. 9) : le texte ne distingue ni la cession, ni le transfert à des sous-traitants, ni les cas légaux (SNDS, tiers payant, réassureurs), et omet toute sanction. L'art. 35 impose un délai de jugement de 45 jours sans sanction ni juridiction désignée, donc sans effet réel (art. 6 CEDH) ; il est irréaliste pour un litige technique. L'art. 36 n'identifie aucun auteur du rapport.
Base : RGPD art. 9, 83 ; art. 34 C ; art. 6 CEDH ; Cons. const., 99-421 DC (intelligibilité de la loi).

**T-05 | TERRAIN | HAUTE | Art. 2, 11, 37, 39, 40 (+ 28)**
Faille : effets de bord inter-codes. Les art. 2, 11 et 37 renvoient à des « Codes minimaux » (assurances, santé, action sociale, sécurité sociale) dont l'existence, le calendrier d'entrée en vigueur et la coordination ne sont pas garantis. Si l'un n'est pas en vigueur dans les six mois (art. 40), il y a un vide normatif. Les établissements de soins mutualistes (art. 11, optique, dentaire, services de soins) perdent leur cadre d'autorisation et de tarification spécifique, sans règle de transition. L'art. 28 (portabilité) renvoie aux « clauses contractuelles » et efface la portabilité légale (art. L911-8 CSS), faisant perdre un droit aux chômeurs. Les renvois et abrogations dans le Code de la sécurité sociale, le Code général des impôts et le Code du travail (nombreux renvois au Code de la mutualité) ne sont pas traités : références brisées.
Base : art. L911-8 CSS ; art. 34 C ; Cons. const., 2005-512 DC (clarté et normativité).

**T-06 | COM | MOYENNE | Art. 25, 6, 10, 8, 23, 7**
Faille : l'art. 25 se limite à « mêmes règles que le Code des assurances » sans transposer l'IDD (devoir de conseil, document d'information produit, conflits d'intérêts, intermédiaires) pour les mutuelles de santé non agréées. L'art. 10 limite l'audit aux « mutuelles d'assurance », ce qui exclut les mutuelles du livre III, alors que la directive comptable et la directive 2014/56 sur le contrôle légal imposent une certification au-delà de certains seuils. L'art. 8 dispose qu'il n'y a « aucun quota étatique » sans respecter l'exigence de localisation ou de diversification de l'art. 132. L'art. 23 (réseaux de soins) ne règle pas la compatibilité avec la liberté d'installation ni avec l'interdiction des clauses d'exclusivité ou de déremboursement différentiel. Les obligations de lutte contre le blanchiment (directive 2015/849, assureurs vie) et de DORA (règlement 2022/2554) sont absentes.
Base : directive (UE) 2016/97 ; directive 2006/43/CE modifiée ; directive 2015/849 ; règlement (UE) 2022/2554 (DORA).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Blue Team rédacteur légistique

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Nouvel art. 1-1 (socle mutualiste) ; réécriture des art. 32 et 39 | L'abrogation sèche de l'interdiction de la sélection médicale et de la dévolution non lucrative du boni crée une incompétence négative (art. 34 C) touchant l'al. 11 du Préambule de 1946. |
| **T-02** | **ACCEPTER** | Réécriture des art. 3, 13, 22, 30 et 34 | Il y a confusion entre l'exclusion (art. 4 S II) et la proportionnalité, l'agrément est incomplet (art. 14 S II), IORP II est mal rattaché et la résolution n'est pas couverte (IRRD, transposition au plus tard en janvier 2027). Ce sont des infractions UE réelles. |
| **T-03** | **ACCEPTER (partiel)** | Réécriture des art. 16, 17 et 19 ; art. 18 maintenu | Deux failles sont réelles : le régime fiscal et social du chèque est indéfini et heurte l'art. L911-7 CSS, et l'art. 17 s'applique aux contrats en cours. Le grief de cavalier est rejeté : une loi ordinaire peut fixer l'assiette et le taux (art. 34 C), et ni l'art. 47 C ni la LOLF ne réservent la matière fiscale aux lois de finances. |
| **T-04** | **ACCEPTER (partiel)** | Réécriture des art. 14, 31, 35 et 36 | Les obligations des art. 5, 20, 21 et 24 sont dépourvues de sanction et donc inapplicables. L'art. 14 est imprécis sur les sous-traitants et les cas légaux. Le durcissement national de l'art. 14 est en revanche licite (art. 9 § 4 RGPD), de même que le délai de médiation de 30 jours (plus protecteur que la directive 2013/11). |
| **T-05** | **ACCEPTER** | Réécriture de l'art. 28 ; nouvel art. 39-1 (coordination et relais) | La portabilité « contractuelle » contredit l'art. L911-8 CSS, les renvois inter-codes sont brisés et un vide normatif apparaît si un Code minimal n'est pas en vigueur. |
| **T-06** | **REJETER (sauf art. 10)** | Réécriture de l'art. 10 uniquement | Sur l'art. 10, une certification au-delà de seuils est fondée (dir. 2013/34 et 2006/43). Les autres griefs relèvent de la surtransposition : l'IDD s'applique via l'art. 25, l'art. 132 S II n'impose aucune localisation, le régime anti-blanchiment s'applique directement par l'art. L561-2 CMF, DORA est un règlement d'application directe, et les réseaux de soins ne posent pas de question de droit de l'Union. |

## 2. Textes normatifs

**Article 1-1 (nouveau) — Principes mutualistes d'ordre public**
« I. — En matière de frais de santé, les mutuelles ne peuvent recueillir aucune information médicale lors de l'adhésion. Elles ne peuvent fixer les cotisations en fonction de l'état de santé de l'adhérent, et ce dans les contrats individuels comme collectifs.
II. — Les cotisations ne peuvent être modulées qu'en fonction du revenu, de la durée d'appartenance, du régime de sécurité sociale, du lieu de résidence, du nombre d'ayants droit et de l'âge, dans des conditions définies par les statuts.
III. — Les excédents ne peuvent être distribués aux membres. En cas de dissolution, l'actif net est dévolu à une autre mutuelle, à une union ou au fonds de garantie mentionné à l'article 30. »

**Article 3 (réécrit)**
« Les statuts des mutuelles sont déposés par voie électronique au registre national unique. Toute mutuelle qui pratique des opérations d'assurance, de réassurance ou de capitalisation est soumise à l'agrément préalable de l'Autorité de contrôle prudentiel et de résolution, conformément aux articles 14 et 15 de la directive 2009/138/CE ou, pour les mutuelles relevant de l'article 13 du présent code, selon le régime national défini à cet article. »

**Article 10 (réécrit)**
« Les comptes annuels des mutuelles agréées, ainsi que ceux des autres mutuelles dépassant deux des seuils prévus à l'article L612-1 du code de commerce, sont certifiés par un commissaire aux comptes et publiés en open data. »

**Article 13 (réécrit)**
« Les mutuelles exclues du champ de la directive 2009/138/CE en application de son article 4 sont soumises à un régime national d'agrément, de marge de solvabilité simplifiée et de garantie, fixé par décret en Conseil d'État. Ce régime n'est pas plus exigeant que celui résultant de la directive. Lorsque les seuils de l'article 4 sont dépassés durant trois exercices consécutifs, ou lorsque la mutuelle sollicite le passeport européen, elle relève de plein droit de la directive. »

**Article 14 (réécrit)**
« Les données de santé des adhérents ne peuvent être cédées, louées ni mises à disposition à des fins commerciales ou de prospection.
Les transmissions nécessaires à l'exécution du contrat (tiers payant, professionnels conventionnés, réassureurs, sous-traitants au sens de l'article 28 du règlement (UE) 2016/679) et celles prévues par la loi demeurent autorisées.
Tout manquement est passible des sanctions prévues à l'article 83 du même règlement, prononcées par la Commission nationale de l'informatique et des libertés. »

**Article 16 (réécrit)**
« Les plafonds, planchers et paniers de soins réglementaires imposés aux contrats de complémentaire santé sont abrogés. Chaque adhérent choisit librement son niveau de couverture.
Les exonérations et taux réduits attachés jusqu'alors aux contrats responsables bénéficient à tout contrat respectant l'article 1-1. »

**Article 17 (réécrit)**
« Pour les contrats conclus ou renouvelés à compter de l'entrée en vigueur du présent code, tout adhérent individuel peut, après un an d'engagement, résilier son contrat de complémentaire santé à tout moment, sans frais ni pénalité, par voie électronique. La résiliation prend effet un mois après sa notification. »

**Article 19 (réécrit)**
« Par dérogation au premier alinéa de l'article L911-7 du code de la sécurité sociale, le salarié qui justifie d'une couverture individuelle respectant l'article 1-1 peut demander à être dispensé de la couverture collective. Dans ce cas, l'employeur lui verse une somme égale à sa contribution à la couverture collective.
Cette somme suit le régime fiscal et social applicable à la contribution de l'employeur au financement de la couverture collective. »

**Article 22 (réécrit)**
« Les mutuelles agréées peuvent proposer des contrats de prévoyance et de dépendance ainsi que des produits paneuropéens d'épargne-retraite individuelle, dans les conditions du règlement (UE) 2019/1238.
L'activité de retraite professionnelle supplémentaire est exercée par une mutuelle ou une union de retraite professionnelle supplémentaire. Celle-ci est spécialement agréée par l'Autorité de contrôle prudentiel et de résolution selon le régime transposant la directive (UE) 2016/2341. »

**Article 28 (réécrit)**
« La portabilité des garanties collectives des anciens salariés est régie par l'article L911-8 du code de la sécurité sociale. Les clauses contractuelles ne peuvent qu'améliorer ce régime. »

**Article 30 (réécrit)**
« En cas de défaillance d'une mutuelle agréée, l'Autorité de contrôle prudentiel et de résolution met en œuvre les mesures de redressement, de résolution et de transfert de portefeuille prévues par le code monétaire et financier en application de la directive (UE) 2025/1. Les créances des adhérents et bénéficiaires y bénéficient du rang prévu à l'article 275 de la directive 2009/138/CE. Les mutuelles adhèrent au fonds de garantie des assurances de personnes désigné par la loi. »

**Article 31 (réécrit, alinéa ajouté)**
« Après mise en demeure restée sans effet, l'Autorité de contrôle prudentiel et de résolution peut prononcer contre la mutuelle qui méconnaît les articles 5, 20, 21 ou 24 une sanction pécuniaire. Celle-ci ne peut excéder 1 % des cotisations annuelles et est rendue publique. Les délais des articles 20 et 24 courent à compter de la réception de la demande complète. »

**Article 32 (réécrit)**
« Les contrats, agréments, statuts et droits acquis en cours à la date d'entrée en vigueur du présent code demeurent valables. Ils restent régis par les dispositions sous l'empire desquelles ils ont été conclus jusqu'à leur prochain renouvellement, sous réserve des articles 1-1, 14 et 26, qui sont d'application immédiate. »

**Article 34 (réécrit)**
« Toute mutuelle peut, par décision de son assemblée générale et après autorisation de l'Autorité de contrôle prudentiel et de résolution, se transformer en société d'assurance mutuelle ou transférer tout ou partie de son portefeuille à une entreprise agréée d'un autre État membre, conformément à l'article 39 de la directive 2009/138/CE. »

**Article 35 (réécrit)**
« Les décisions de l'Autorité de contrôle prudentiel et de résolution relatives à l'agrément ou aux sanctions sont susceptibles d'un recours de pleine juridiction devant le Conseil d'État, qui statue dans un délai de quatre mois. »

**Article 36 (alinéa ajouté)**
« Ce rapport est établi par le Gouvernement, sur la base des données transmises par l'Autorité de contrôle prudentiel et de résolution, et remis au Parlement. »

**Article 39-1 (nouveau) — Coordination et relais normatif**
« I. — Dans tous les textes législatifs et réglementaires, les références au code de la mutualité antérieur s'entendent des dispositions correspondantes du présent code ou, à défaut, du code des assurances.
II. — Jusqu'à l'entrée en vigueur du code minimal auquel renvoient les articles 2, 11 et 37, les dispositions antérieures correspondantes demeurent applicables.
III. — Les établissements et services mutualistes conservent leurs autorisations en cours jusqu'à leur terme. »

## 3. Verdict

**40 articles actuels → 42 articles V2** (2 articles créés, 16 articles réécrits, aucun article supprimé).

**Failles critiques neutralisées : 5 sur 6.** Sont traités :
- l'incompétence négative ;
- l'infraction à Solvabilité II, IORP II et IRRD ;
- le régime fiscal et social du chèque santé ;
- les sanctions inapplicables ;
- la rupture inter-codes et la portabilité.

T-06 est rejeté pour l'essentiel comme surtransposition, à l'exception de l'art. 10. Reste un **risque politique** : le financement de la C2S (RISK-MUT-01), à traiter en loi de finances.
