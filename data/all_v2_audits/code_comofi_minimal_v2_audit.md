# Audit Red Team / Blue Team — Code monétaire et financier minimal (V1.0 — 60 articles)

- **Articles actuels** : 60 (remplace 5,171 art. LEGI)
- **Coût API réel** : **$0.3501** (RT `$0.0564` · BT `$0.2937`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM – PASSE 1 (6 tickets priorisés)

**T-01 | CC | CRITIQUE | Art. 60 (+ 59, 8, 11, 17, 19, 38, 39, 50, 51)**
Faille : l'art. 60 déclare le code « intégralement de loi ordinaire », ce qui est inopérant. Il contient des matières relevant de la loi organique ou de règles constitutionnellement réservées : statut et compétences d'autorités indépendantes dotées de pouvoirs de sanction, garanties de procédure, règles de l'art. 34 (régime de la propriété, droit pénal, assiette et taux des impositions, création de catégories d'établissements publics). Le juge constitutionnel requalifie lui-même la nature des dispositions. Le risque est la censure partielle, voire une inapplicabilité d'ensemble, en cas de dispositions indissociables.
Base : Const. art. 34, 46 et 61 ; DC sur la hiérarchie des normes ; jurisprudence de requalification (DC 2005-512 sur la « déclassification »).

**T-02 | CC | CRITIQUE | Art. 59, 56, 57 (+ 60)**
Faille : l'abrogation sèche de 5 171 articles, remplacés par 60 articles très généraux, crée une incompétence négative (art. 34) et un risque d'inintelligibilité. Les art. 8, 14, 17 et 24 ne définissent pas de procédure ni de sanction (surendettement, rétablissement personnel, délais). Les renvois à des textes UE sont parfois non opérants (directives non auto-exécutantes, DSP2, DGSD, CRD, MiFID II, OPA). L'art. 59 abroge aussi les dispositions de transposition et le droit pénal financier actuel, sans régime transitoire, d'où un vide juridique et une rupture de la continuité (sanctions, agréments, procédures en cours). L'art. 56 ne protège que les contrats, pas les situations légales (procédures, sanctions, agréments, garantie des dépôts, droit au compte).
Base : DC 99-421 (accessibilité et intelligibilité) ; art. 34 ; art. 4 et 5 DDHC (continuité de l'ordre juridique) ; art. 288 TFUE (transposition) ; CJUE sur l'obligation de transposition des directives.

**T-03 | COM | CRITIQUE | Art. 3, 7, 14, 15, 25, 27, 34, 35 (+ 13, 37, 48)**
Faille : le code confond règlements d'application directe et directives qui exigent une transposition. Il prétend « appliquer directement » des directives (DSP2, DGSD, BRRD, MiFID II, CRD, OPA 2004/25) et prohibe toute « règle nationale additionnelle », alors que la transposition exige des dispositions nationales. L'abrogation totale de la transposition en vigueur place la France en défaut de transposition (procédure en manquement, responsabilité de l'État, arrêts Francovich). Plusieurs directives sont aussi obsolètes ou mal citées : DSP2 est en cours de remplacement par PSD3/PSR, l'AMLR 2024/1624 est confondu avec le règlement sur les espèces (art. 2 invoque l'art. 80), et l'art. 35 écarte la directive CSRD et la taxonomie. Les art. 13 et 48 omettent la désignation d'autorités compétentes et de sanctions « effectives, proportionnées et dissuasives ».
Base : art. 288 TFUE ; art. 258 TFUE ; CJUE Francovich ; directives citées.

**T-04 | COM | HAUTE | Art. 17, 18, 19, 41, 51, 58**
Faille : plusieurs mesures « libérales » sont contraires au droit de l'UE ou non conformes à des obligations de résultat. L'art. 17 supprime l'usure alors que la directive 2023/2225 (crédit à la consommation), applicable à partir de novembre 2026, exige des mesures de protection (plafonnement ou équivalent). L'art. 18 retire des outils macroprudentiels (CRD/CRR, recommandations CERS) sans substitut, et l'art. 58 interdit leur rétablissement, au risque de priver la France de ses instruments prudentiels. L'art. 41 (silence vaut accord en 30 jours) est incompatible avec le mécanisme de coopération du règlement 2019/452 et avec les obligations de filtrage des investissements sensibles : il contredit l'obligation d'avoir un mécanisme opérationnel. L'art. 51 (exclusion de sanction pour manquements formels) heurte l'obligation de sanctions effectives dans les directives sectorielles.
Base : directive 2023/2225 ; règlement 2019/452 ; CRD art. 133 ; art. 288 TFUE.

**T-05 | AVO | HAUTE | Art. 39, 40, 45, 49, 53 (+ 12, 8)**
Faille : dispositifs mal articulés, sources de contentieux. L'art. 49 (silence vaut accord sur une qualification de bonne foi) crée un droit acquis à une qualification illégale et neutralise la compétence des régulateurs, avec possible contradiction avec le droit de l'UE (MiFID, MiCA). L'art. 45 immunise l'établissement pour « fraude dissimulée » sans préciser le périmètre (conflit avec les obligations de la directive 2015/2366 sur la responsabilité). L'art. 40 (blocage limité à 5 jours) autorise un débloquage de fonds suspects, contraire au gel et au mécanisme de report AMLR. L'art. 53 supprime la valeur des positions-recommandations alors que les orientations ESMA et ABE (« comply or explain ») sont intégrées par les autorités. L'art. 39 (48 h juge des référés) est inconnu des mécanismes de sanctions UE : le gel relève d'actes de l'UE (règlements art. 215 TFUE) qui s'imposent à la France, la compétence du juge des référés national est incertaine. L'art. 12 est purement déclaratif et non justiciable.
Base : art. 215 TFUE ; règlement 2015/2366 ; contentieux de la responsabilité ; règles ESMA/ABE.

**T-06 | TERRAIN | HAUTE | Art. 11, 20, 24, 29, 33, 46, 55, 57 (inter-codes)**
Faille : effets de bord non traités. L'art. 11 abroge les fichiers d'incidents de chèques (FCC/FICP) sans traiter les effets sur le Code de commerce, le Code pénal (art. L. 163-2 et s. de l'ancien CMF) et la procédure d'exécution. L'art. 20 ne précise pas le statut de l'ORIAS ni son financement. L'art. 24 renvoie au surendettement (Code de la consommation) sans articulation avec l'abrogation de l'ancien CMF et les fichiers de la Banque de France. L'art. 29 supprime le PSAN renforcé alors que MiCA contient des périodes transitoires jusqu'à juillet 2026 : risque d'incohérence entre régimes. L'art. 33 (tokenisation) abroge sans réécrire le droit des titres (Code de commerce, ordonnance 2017-1674). Les art. 46 et 57 (fichiers, Livret A) imposent des transferts sans calendrier, ni sort du personnel et du bilan, ni compensation pour les fonds d'épargne réglementée. Plus généralement, il manque le renvoi aux codes de commerce, de la consommation, de procédure pénale et des assurances.
Base : Code de commerce et Code de la consommation ; règlement MiCA, art. 143 (transition) ; ordonnance 2017-1674 ; RGPD art. 6.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Blue Team rédacteur légistique

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécriture de l'art. 60. | L'autoqualification « loi ordinaire » n'a aucune portée normative (CC requalifie, 2005-512 DC). Le code ne touche aucune matière organique, la LO 2010-838 relative à l'art. 13 al. 5 C. restant intacte. On supprime donc la clause, sans créer de loi organique. |
| **T-02** | **ACCEPTER** | Réécriture des art. 56 et 59, création de l'art. 59-1 (continuité, transition, habilitation art. 38 C.). | L'abrogation sèche crée une incompétence négative, un vide pénal et répressif et une rupture des situations légales (99-421 DC). C'est une faille réelle et critique. |
| **T-03** | **ACCEPTER (partiel)** | Création de l'art. 48-1 (clause générale de transposition, autorités compétentes, sanctions). | Une directive ne s'applique pas directement (art. 288 TFUE) : il y a risque de manquement et de responsabilité Francovich. Deux griefs sont **rejetés** : l'art. 2 cite correctement l'art. 80 de l'AMLR (plafond espèces), et la CSRD relève du Code de commerce, pas du CMF. |
| **T-04** | **ACCEPTER (partiel)** | Réécriture des art. 17, 18, 41, 51 et 58. | Quatre non-conformités réelles : l'art. 31 de la CCD2 impose un dispositif anti-abus effectif ; l'art. 458 CRR, l'art. 136 CRD et la recommandation CERS/2011/3 exigent une autorité macroprudentielle désignée ; le délai de l'art. 41 est incompatible avec le mécanisme de coopération de l'UE ; les sanctions doivent atteindre les maxima UE. La libéralisation de l'usure hors crédit à la consommation est conservée. |
| **T-05** | **ACCEPTER** | Réécriture des art. 12, 39, 40, 45, 49 et 53. | Plusieurs défauts réels : silence valant accord contra legem (MiFID/MiCA), immunité contraire au régime DSP2, déblocage contraire au pouvoir de suspension de la CRF, orientations ESMA/ABE soumises au « comply or explain », gels UE relevant de l'art. 215 TFUE. L'art. 12 est non normatif et tente de lier la BCE (art. 133 TFUE). |
| **T-06** | **RISQUE → absorbé** | Traité par l'art. 59-1 (maintien ORIAS, DEEP, FICP et transition MiCA) et un complément à l'art. 57. Aucun renvoi inter-codes supplémentaire. | Les effets de bord disparaissent par la continuité à droit constant. Lister les codes connexes serait de la bureaucratie, car le droit de la consommation et le Code pénal restent en vigueur et ne sont pas abrogés. |

## 2. Texte normatif prêt à insérer

**Art. 12 (réécrit) — Cours légal des espèces**
« Les billets et pièces en euros ont cours légal conformément à l'article 128 du TFUE et au règlement (CE) n° 974/98. Nul ne peut être contraint par la loi ou le règlement national d'utiliser un moyen de paiement numérique. Tout professionnel vendant des biens ou services à des consommateurs accepte le paiement en espèces dans la limite de l'article 2, sauf motif légitime tiré de la sécurité. »

**Art. 17 (réécrit) — Taux d'intérêt**
« I. Les taux d'intérêt sont librement convenus, sous réserve de l'indication du TAEG et du contrôle judiciaire de l'abus de faiblesse et du taux manifestement abusif.
II. Pour les contrats relevant de la directive (UE) 2023/2225, le TAEG ne peut excéder de plus d'un tiers le taux effectif moyen pratiqué au trimestre précédent pour la même catégorie de crédit, publié par la Banque de France. Les perceptions excessives s'imputent sur le capital restant dû ou sont restituées avec intérêts au taux légal.
III. Le plafonnement prévu au II ne s'applique ni aux crédits aux personnes morales ou aux professionnels, ni aux crédits immobiliers. »

**Art. 18 (réécrit) — Macroprudentiel**
« Les décisions du Haut Conseil de stabilité financière plafonnant le taux d'effort et la durée des crédits immobiliers sont abrogées. Le Haut Conseil demeure l'autorité macroprudentielle désignée au sens de l'article 136 de la directive 2013/36/UE, de l'article 458 du règlement (UE) n° 575/2013 et de la recommandation CERS/2011/3. Il peut adopter, par décision motivée, temporaire, proportionnée et révisée au moins annuellement, les seules mesures prévues par ces actes. »

**Art. 39 (réécrit) — Gel des avoirs**
« I. Les gels résultant d'actes de l'Union adoptés sur le fondement de l'article 215 du TFUE s'appliquent directement. Les dérogations humanitaires et pour besoins essentiels sont accordées par l'autorité nationale compétente dans les conditions prévues par ces actes.
II. Toute mesure nationale de gel est motivée et notifiée, sauf si la notification compromet l'objectif de la mesure ; elle l'est alors dans les plus brefs délais. Elle est prise pour six mois au plus, renouvelables, et peut faire l'objet d'un référé-liberté devant le juge administratif. Elle préserve les sommes nécessaires aux besoins courants et aux frais de défense. »

**Art. 40 (réécrit) — Blocages**
« Hors suspension décidée par TRACFIN en application du droit de l'Union, mesure de gel ou décision judiciaire, un établissement ne peut retenir des fonds au-delà de cinq jours ouvrables au seul titre de ses obligations de vigilance. »

**Art. 41, deuxième phrase (réécrite) — Filtrage des investissements étrangers**
« Le filtrage préalable porte sur les secteurs et facteurs mentionnés à l'article 4 du règlement (UE) 2019/452. L'instruction s'achève dans un délai de trente jours, suspendu pendant la mise en œuvre du mécanisme de coopération prévu aux articles 6 et 7 de ce règlement. À l'expiration de ce délai, le silence vaut accord. »

**Art. 45 (complété)**
Ajouter in fine : « … sans préjudice des obligations de remboursement et de responsabilité envers l'utilisateur de services de paiement prévues par le droit de l'Union. »

**Art. 49 (réécrit) — Rescrit**
« Le rescrit est rendu dans un délai de trente jours. À défaut de réponse, aucune sanction ne peut être prononcée pour les faits antérieurs conformes à la qualification exposée de bonne foi. Le silence ne vaut pas délivrance d'un agrément ou d'une autorisation requis par le droit de l'Union. »

**Art. 51, première phrase (réécrite) — Proportionnalité des sanctions**
« Les sanctions de l'ACPR et de l'AMF sont proportionnées à la gravité du manquement, au profit tiré et au préjudice causé, dans la limite des maxima prévus par le droit de l'Union, qui sont applicables de plein droit. »

**Art. 53 (complété)**
Ajouter : « Le présent article ne fait pas obstacle à la mise en œuvre des orientations et recommandations des autorités européennes de surveillance selon le mécanisme "se conformer ou s'expliquer". »

**Art. 56 (complété)**
Ajouter : « Il en va de même des agréments, immatriculations, procédures de sanction, d'exécution et de surendettement en cours, ainsi que des droits acquis au titre de la garantie des dépôts et du droit au compte. »

**Art. 57 (complété)**
Ajouter : « Un décret en Conseil d'État fixe le calendrier annuel de restitution, le sort des actifs et passifs du fonds d'épargne et la garantie de l'État attachée aux prêts en cours. »

**Art. 58 (complété)**
Ajouter : « … sous réserve des mesures prises en application des articles 17, II, et 18. »

**Art. 59 (réécrit) — Abrogation**
« Sous réserve de l'article 59-1, les dispositions législatives et réglementaires du Code monétaire et financier contraires au présent code sont abrogées à la date de son entrée en vigueur. »

**Art. 59-1 (nouveau) — Continuité et codification**
« I. Demeurent en vigueur jusqu'à leur remplacement, dans la mesure où elles sont compatibles avec le présent code :
1° les dispositions assurant la transposition des directives de l'Union ;
2° les dispositions désignant les autorités compétentes et fixant leurs pouvoirs, procédures et sanctions ;
3° les incriminations et peines, notamment en matière d'abus de marché et d'exercice illégal ;
4° les dispositions relatives à l'ORIAS, à l'inscription en DEEP et au fichier des incidents de remboursement des crédits aux particuliers.
II. Les prestataires de services sur actifs numériques enregistrés ou agréés avant l'entrée en vigueur du présent code peuvent poursuivre leurs services jusqu'au terme de la période transitoire fixée en application de l'article 143 du règlement (UE) 2023/1114.
III. Dans les conditions de l'article 38 de la Constitution, le Gouvernement est autorisé à procéder par ordonnance, dans un délai de dix-huit mois, à la codification à droit constant des dispositions mentionnées au I. Un projet de loi de ratification est déposé dans les trois mois suivant sa publication. »

**Art. 48-1 (nouveau) — Transposition et autorités compétentes**
« I. Lorsque le présent code se réfère à une directive, celle-ci s'applique dans les termes des dispositions nationales qui la transposent, ainsi que de tout acte qui la modifie ou la remplace.
II. L'interdiction de toute exigence nationale additionnelle, prévue aux articles 3, 13, 25, 37 et 58, ne fait pas obstacle :
- aux mesures strictement nécessaires à la transposition ;
- à l'exercice des options et pouvoirs prévus par le droit de l'Union ;
- aux exigences prudentielles individuelles décidées par l'autorité compétente.
III. L'ACPR, l'AMF, la Banque de France et le Haut Conseil de stabilité financière sont les autorités compétentes désignées dans leurs domaines respectifs. Elles prononcent des sanctions effectives, proportionnées et dissuasives. »

**Art. 60 (réécrit) — Entrée en vigueur**
« Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation. »

## 3. Verdict

**60 articles actuels → 62 articles V2** : 2 articles nouveaux (48-1 et 59-1) et 16 articles réécrits ou complétés, sans aucune surcouche nationale.

**Failles critiques neutralisées : 3/3** (vide juridique, défaut de transposition, inopérance de l'art. 60). **Failles hautes neutralisées : 3/3** (CCD2, macroprudentiel, filtrage IEF, sanctions, gel, rescrit) ; **2 griefs Red Team erronés rejetés** (art. 80 AMLR, CSRD).
