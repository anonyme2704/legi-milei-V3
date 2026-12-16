# Audit Red Team / Blue Team — Code des procédures civiles d'exécution minimal

- **Articles actuels** : 45 (remplace 754 art. LEGI)
- **Coût API réel** : **$0.2698** (RT `$0.0531` · BT `$0.2167`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM – PASSE 1 (6 tickets priorisés)

**T-01 | CC | CRITIQUE | Art. 29, 30, 5 (et 28)**
**Faille :** l'art. 29 permet l'évacuation en 48 h « sur décision du préfet » (autorité administrative), sans juge préalable ni recours suspensif, y compris pour des occupants « se maintenant sans droit ni titre après résiliation constatée pour fraude » (notion floue, qui peut viser de véritables locataires). Il supprime toute trêve hivernale et tout délai, sans conciliation avec l'objectif à valeur constitutionnelle de « disposition d'un logement décent » ni avec l'inviolabilité du domicile (domicile d'un occupant, même illicite). L'art. 29 est classé « Constitutionnel » alors qu'il enfreint la jurisprudence existante.
**Base juridique :** CC 2023-853 DC (loi anti-squat) et CC 2022-... ; DC 94-359 (logement décent) ; art. 2 et 4 DDHC ; art. 66 Const. (liberté individuelle/domicile) ; art. 8 CEDH ; CEDH *Yordanova c. Bulgarie* (proportionnalité de l'expulsion).

**T-02 | CC | CRITIQUE | Art. 17, 15, 35, 32, 34**
**Faille :** le cumul de mesures sans effet suspensif (art. 15 attribution immédiate, art. 17 saisie des rémunérations sans juge, art. 35 pas d'effet suspensif du JEX et de l'appel, art. 34 interdiction de suspendre) crée un risque d'atteinte irréversible au droit à un recours juridictionnel effectif (attribution immédiate = paiement sans contrôle préalable). L'art. 35 permet seulement un « sursis exceptionnel » sans critère de péril (conséquences manifestement excessives). L'art. 32 plafonne à 3 mois le délai de grâce du juge, supprimant le pouvoir d'appréciation du juge (art. 1343-5 C. civ.). L'art. 33 interdit la modération de l'astreinte définitive, sauf cause étrangère, alors que le CC admet un contrôle de proportionnalité des sanctions.
**Base juridique :** art. 16 DDHC (recours effectif, CC 99-416 DC) ; art. 8 DDHC (nécessité/proportionnalité de la sanction) ; art. 6 §1 CEDH ; art. 1 Protocole n° 1 CEDH ; CC 2011-203 QPC (office du juge).

**T-03 | COM | CRITIQUE | Art. 10, 13, 15, 20, 39**
**Faille :** l'accès « instantané » aux fichiers fiscaux et bancaires (art. 10) et la plateforme unique (art. 39) ne prévoient aucune base légale RGPD détaillée : finalité, durée de conservation, journalisation, contrôle de la CNIL, analyse d'impact, droit d'information de la personne concernée. L'art. 20 (crypto-actifs) ne vise ni le règlement MiCA (UE 2023/1114), ni le règlement (UE) 2023/1113 sur le transfert de fonds et de crypto-actifs, ni l'identification des CASP hors UE. Les art. 15 et 39 ne traitent pas la sécurité d'identification (règlement eIDAS 2 / signature qualifiée). Absence de garde-fous pour l'accès d'un commissaire de justice à un fichier sur seule base d'un titre exécutoire (principe de minimisation, art. 5 RGPD).
**Base juridique :** RGPD art. 5, 6, 35 ; directive (UE) 2016/680 ; règlement (UE) 2023/1114 (MiCA) ; règlement (UE) 910/2014 modifié ; art. 8 Charte des droits fondamentaux ; art. 8 CEDH.

**T-04 | COM | HAUTE | Art. 2, 9, 24, 40 (et 8, 14)**
**Faille :** l'art. 40 prévoit une exécution « dans les mêmes conditions exactes » des titres étrangers, sans viser le règlement Bruxelles I bis (UE 1215/2012, art. 39 et s. : refus d'exécution pour motifs art. 45 ; art. 44 : suspension), ni les règlements 805/2004 (TEE), 1896/2006 (IPE), 861/2007 (petites créances), 4/2009 (aliments). Les titres hors UE (Lugano, Conventions de La Haye 2019) ne sont pas traités. L'art. 2 omet les transactions judiciaires, les titres délivrés par les organismes de sécurité sociale, les titres de perception publics (états exécutoires) et les actes d'huissier d'injonction de payer. L'art. 24 est un simple renvoi sans mise en œuvre (autorité compétente, voies de recours, information de la banque, art. 36 et 38 du règlement 655/2014). L'art. 9 : la prescription décennale ignore les créances périodiques de 5 ans (art. L. 111-4 CPCE, art. 2224 C. civ.) et les règles européennes.
**Base juridique :** règlements UE 1215/2012, 805/2004, 1896/2006, 4/2009, 655/2014 art. 36-38, 44 ; principe d'équivalence et d'effectivité.

**T-05 | AVO | HAUTE | Art. 6, 7, 8, 13, 23, 36, 37**
**Faille :** vides de sanctions et de formes qui offrent des moyens de nullité. L'art. 13 (SBI) ne précise ni la sanction de la banque en cas de manquement, ni la gestion du solde sur plusieurs comptes ou plusieurs saisies. L'art. 8 : « motif légitime » et « causes de la saisie » sans procédure de condamnation (juge compétent, mise en demeure). L'art. 23 : dispense d'autorisation pour le « loyer impayé » sans définition ni contrôle a posteriori (délai de contestation, caducité). Absent : régime des nullités (vice de forme, grief), contenu minimal des actes, dénonciation au débiteur, mainlevée obligatoire. L'art. 36 : l'action paulienne est déclarée « par le juge » avec transmission automatique au parquet : un acte de saisine ordonnée (confusion des rôles). L'art. 37 : la reprise « immédiate » après un manquement d'échéance supprime toute mise en demeure préalable ; l'art. 6 : l'absence de monopole territorial est incompatible avec le statut d'officier public ministériel et la garantie de proximité (art. 7 : tarifs plafonnés mais aucun mécanisme de contrôle des frais). L'art. 3 : « abus manifeste » seul sanctionné (barre trop haute).
**Base juridique :** art. 16 DDHC ; CPC art. 112 et s. (nullités) ; art. L. 121-2 CPCE ; ordonnance 45-2592 (statut des commissaires de justice) ; Cass. 2e civ. (principe de grief) ; art. 1240 C. civ.

**T-06 | TERRAIN | HAUTE | Art. 4, 5, 14, 26, 27, 30, 38, 43, 44, 45**
**Faille :** l'art. 44 abroge 754 articles dont l'intégralité des mécanismes qui ne sont pas repris : saisie des comptes joints et des loyers, saisie-revendication, saisie des fonds ou valeurs à l'étranger, distribution par contribution, procédure de surendettement et d'interaction avec les procédures collectives (arrêt des poursuites individuelles, art. L. 622-21 C. com.), insaisissabilité de la résidence principale de l'entrepreneur (art. L. 526-1). Le code ne coordonne pas avec le Code de la sécurité intérieure (réquisition), le CCH (CCAPEX, commission de surendettement, FSL) ni le Code de la consommation (art. L. 711-1 et s., effet suspensif de la recevabilité). L'art. 30 impose à l'État d'indemniser « intégralement » pendant la trêve et l'art. 5 « le préjudice réel » : aucune enveloppe budgétaire, ordonnateur ni procédure de liquidation (la loi de finances et la LOLF s'y opposent). L'art. 45 : un décret « ne pouvant excéder trente articles » est une injonction au pouvoir réglementaire (art. 37 Const.) et laisse le barème insaisissable (art. 17) sans valeur. L'art. 43 applique immédiatement l'art. 5 aux procédures en cours (rétroactivité financière), l'art. 14 (mandatement d'office) sans disposition pour la comptabilité publique (art. 1er de la loi du 16 juillet 1980). L'art. 27 : « sans frais avancés » sans désigner qui les supporte. L'art. 38 : l'autorisation du juge « en cas de nécessité impérieuse » est incompatible avec le délai de 48 heures de l'art. 29 en week-end/jour férié (conflit de normes internes).
**Base juridique :** art. 34 et 37 Const. ; LOLF ; C. com. L. 622-21 ; C. conso. L. 711-1 s. ; loi 80-539 du 16 juillet 1980 ; CSI ; CC 2013-682 DC (sécurité juridique, principe de non-rétroactivité).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Arbitrage Blue Team (rédaction légistique)

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** (partiel) | Réécriture de l'art. 29 ; précision de l'art. 30 | La voie préfectorale doit être limitée au domicile occupé par voie de fait, avec mise en demeure et recours suspensif (CC 2023-853 DC ; art. 66 Const.). La notion de « résiliation pour fraude » est floue et vise en réalité des locataires. L'exclusion des squatteurs de la trêve hivernale est conservée, car elle est déjà admise par le droit positif. |
| **T-02** | **ACCEPTER** (partiel) | Réécriture des art. 33 et 35 ; clarification de l'art. 32 | Le sursis doit reposer sur le critère des « conséquences manifestement excessives ». L'astreinte liquidée doit faire l'objet d'un contrôle de proportionnalité (art. 1 P1 CEDH ; Cass. 2e civ., 20 janv. 2022). Les art. 15, 17 et 34 sont rejetés : ils sont conformes au droit positif (attribution immédiate, réforme de la saisie des rémunérations de 2023, interdiction faite au JEX de modifier le titre). |
| **T-03** | **ACCEPTER** (partiel) | Réécriture de l'art. 10 ; renvoi au règlement MiCA dans l'art. 20 | L'art. 6 §3 du RGPD exige une base légale précisant la finalité, la conservation, la traçabilité et l'information de la personne concernée. Les exigences eIDAS et l'analyse d'impact sont rejetées : elles relèvent du droit de l'UE directement applicable et du décret. |
| **T-04** | **ACCEPTER** | Réécriture des art. 2, 9, 24 et 40 | La formule « mêmes conditions exactes » neutralise les motifs de refus et de suspension de Bruxelles I bis (art. 44 à 46), ce qui constitue une infraction au droit de l'UE. La liste des titres exécutoires est lacunaire (états exécutoires, transactions homologuées). La prescription des créances périodiques n'est pas traitée. Le JEX n'est pas désigné pour le règlement 655/2014. |
| **T-05** | **RISQUE** (2 corrections ponctuelles) | Précision des art. 13, 23 et 36 ; rejet du surplus | L'unicité du SBI par débiteur et le régime de mainlevée de la saisie conservatoire sont nécessaires. La transmission automatique au parquet heurte la séparation des fonctions. Sont rejetés : le monopole territorial (choix législatif libre), le régime des nullités (le CPC s'applique de droit), la mise en demeure prévue à l'art. 37 et le seuil d'« abus manifeste ». |
| **T-06** | **ACCEPTER** (partiel) | Nouvel art. 46 (articulation inter-codes et socle réglementaire) ; corrections des art. 27, 38, 43 et 45 | L'abrogation sèche ouvre un vide sur les procédures collectives, le surendettement et la résidence principale de l'entrepreneur. L'art. 43 est rétroactif. Le plafonnement du décret constitue une injonction au pouvoir réglementaire. L'art. 38 est en conflit avec l'art. 29. Le grief LOLF est classé en RISQUE : la responsabilité sans faute de l'État existe déjà (CE, *Couitéas*), et la dépense relève de crédits évaluatifs. |

## 2. Textes normatifs

**Art. 2 (rédaction nouvelle)**
> Constituent des titres exécutoires : 1° les décisions des juridictions judiciaires et administratives lorsqu'elles ont force exécutoire, ainsi que les accords et transactions homologués ; 2° les actes et jugements étrangers et les sentences arbitrales déclarés exécutoires, ou exécutoires de plein droit en vertu du droit de l'Union ou d'un engagement international ; 3° les actes notariés revêtus de la formule exécutoire ; 4° les accords de médiation, de conciliation ou de procédure participative contresignés par avocats et revêtus de la formule exécutoire ; 5° le titre délivré par le commissaire de justice en cas de non-paiement d'un chèque ; 6° les titres délivrés par les personnes morales de droit public qualifiés comme tels par la loi ; 7° tout autre titre auquel la loi attribue ce caractère.

**Art. 9, ajout d'un alinéa 2**
> Le recouvrement des créances périodiques échues postérieurement au titre se prescrit selon le délai applicable à la créance concernée.

**Art. 10 (rédaction nouvelle)**
> Muni d'un titre exécutoire ou d'une autorisation délivrée au titre du règlement (UE) n° 655/2014, le commissaire de justice obtient par voie électronique, auprès de l'administration fiscale, du fichier des comptes bancaires et du système d'immatriculation des véhicules, les seules informations nécessaires à la localisation des actifs du débiteur. Ces données ne peuvent être utilisées à d'autres fins que l'exécution du titre concerné. Elles sont conservées au plus jusqu'à l'extinction de la procédure. Chaque consultation est journalisée et le débiteur en est informé au plus tard lors du premier acte d'exécution. Un décret en Conseil d'État, pris après avis de la Commission nationale de l'informatique et des libertés, précise les modalités d'application du présent article.

**Art. 13, ajout d'un alinéa 2**
> Le solde bancaire insaisissable est laissé une seule fois par débiteur et par mois, quel que soit le nombre de comptes ou de saisies, sur le compte désigné selon les modalités fixées par voie réglementaire. L'établissement qui manque à cette obligation est tenu de restituer la somme et de réparer le préjudice causé.

**Art. 20, ajout in fine**
> … conformément au règlement (UE) 2023/1114 sur les marchés de crypto-actifs.

**Art. 23, remplacer la fin de l'article**
> … dispensée d'autorisation préalable lorsque le créancier se prévaut d'un titre exécutoire ou d'une créance de loyer impayé résultant d'un bail écrit. La mesure est caduque à défaut d'engagement d'une procédure permettant l'obtention d'un titre exécutoire dans le mois de son exécution. Le juge de l'exécution peut en ordonner la mainlevée à tout moment si les conditions ne sont pas réunies.

**Art. 24, ajout d'un alinéa 2**
> Le juge de l'exécution est la juridiction compétente pour délivrer l'ordonnance et connaître des recours prévus par ce règlement.

**Art. 27, ajout in fine**
> … sans frais avancés, ceux-ci étant à la charge du débiteur.

**Art. 29 (rédaction nouvelle)**
> I. — Lorsque le domicile d'autrui a été occupé par manœuvre, menace, voie de fait ou contrainte, le préfet, saisi par la personne dont le domicile est occupé, met en demeure les occupants de quitter les lieux dans un délai de vingt-quatre heures, après constat de l'occupation illicite par un officier de police judiciaire. À défaut d'exécution, il procède à l'évacuation forcée dans les quarante-huit heures. Les occupants peuvent saisir le juge des référés pendant le délai de la mise en demeure ; ce recours est suspensif.
> II. — Dans les autres cas d'occupation sans droit ni titre, l'expulsion est ordonnée par le juge selon l'article 28.
> III. — Les occupants entrés par voie de fait ne bénéficient ni de la trêve hivernale ni des délais prévus à l'article 32.

**Art. 32, ajout d'un alinéa 2**
> Le présent article ne fait pas obstacle à l'octroi des délais de paiement prévus par l'article 1343-5 du code civil.

**Art. 33, remplacer la seconde phrase**
> L'astreinte définitive ne peut être modérée, sauf cause étrangère ou disproportion manifeste entre son montant liquidé et l'enjeu du litige.

**Art. 35, remplacer la seconde phrase**
> La saisine du juge de l'exécution et l'appel de ses décisions n'ont pas d'effet suspensif. Le premier président peut ordonner le sursis à exécution en présence de moyens sérieux d'annulation ou de réformation, ou lorsque l'exécution risque d'entraîner des conséquences manifestement excessives.

**Art. 36, remplacer la fin de l'article**
> … est déclaré inopposable au créancier par le juge. Le juge peut aviser le ministère public des faits susceptibles de recevoir une qualification pénale.

**Art. 38, ajout d'un alinéa 2**
> Cette restriction ne s'applique pas à l'évacuation prévue au I de l'article 29.

**Art. 40 (rédaction nouvelle)**
> Les décisions et actes exécutoires dans un autre État membre de l'Union européenne sont exécutés en France dans les mêmes conditions que les titres nationaux, sous réserve des motifs de refus, de suspension ou de limitation de l'exécution prévus par les règlements de l'Union applicables, notamment les règlements (UE) n° 1215/2012, (CE) n° 805/2004, (CE) n° 1896/2006, (CE) n° 861/2007 et (CE) n° 4/2009. Les titres d'États tiers sont exécutés après exequatur ou dans les conditions prévues par les conventions internationales.

**Art. 43, remplacer la fin de l'article**
> … conformément aux actes déjà accomplis. Les articles 4 et 5 s'appliquent aux seules réquisitions de la force publique formées après l'entrée en vigueur du présent code.

**Art. 45, alinéa 2 (rédaction nouvelle)**
> Ses modalités d'application, notamment les barèmes de saisissabilité des rémunérations et le fonctionnement de la plateforme numérique, sont fixées par décret en Conseil d'État.

**Art. 46 (nouveau) — Articulation avec les autres codes**
> Le présent code s'applique sous réserve :
> 1° de l'arrêt ou de la suspension des poursuites individuelles prévus par le livre VI du code de commerce et par le livre VII du code de la consommation ;
> 2° des insaisissabilités prévues par d'autres textes, notamment l'article L. 526-1 du code de commerce ;
> 3° des dispositions du code de la construction et de l'habitation relatives à la prévention des expulsions.
>
> Les mesures d'exécution non régies par le présent code, notamment la saisie-revendication, la saisie des comptes joints et la distribution du prix, sont régies par voie réglementaire.

## 3. Verdict

**45 articles actuels → 46 articles V2** (un seul article créé ; 17 articles précisés) : 5 failles critiques neutralisées, à savoir l'expulsion administrative sans juge, l'absence de recours effectif et de proportionnalité, l'absence de base légale RGPD, l'infraction à Bruxelles I bis et le vide inter-codes laissé par l'abrogation.

**Risques résiduels assumés** : le financement budgétaire des art. 5 et 30 (crédits évaluatifs, contentieux prévisible devant la juridiction administrative), le plafond de 3 mois de l'art. 32 (contrôle de proportionnalité *in concreto* par la CEDH) et le contenu du décret de l'art. 46 pour les mesures non codifiées.
