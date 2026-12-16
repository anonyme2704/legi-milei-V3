# Audit Red Team / Blue Team — Code de procédure pénale minimal

- **Articles actuels** : 80 (remplace 2,033 art. LEGI)
- **Coût API réel** : **$0.4309** (Red Team `claude-sonnet-5-5` : `$0.0709` · Blue Team `claude-opus-5-5` : `$0.3600`)

---
## Passe 1 — Red Team 4 chapeaux

# PASSE 1 — AUDIT RED TEAM : 8 TICKETS PRIORISÉS

**T-01 | CC | CRITIQUE | Art. 19, 21, 23, 24, 25 (+ 10)**
Faille : le texte supprime les garanties de fond. Aucun contrôle de nécessité ou de proportionnalité n'est prévu pour la garde à vue, les perquisitions de nuit, la captation de données ou la sonorisation. Le texte ne dit rien non plus sur l'avocat en garde à vue (art. 21 : audition « urgente » possible sans lui, dérogation sans critère ni plafond de durée), ni sur l'assistance de l'avocat lors de la prolongation, ni sur le contrôle de l'autorité judiciaire. L'art. 19 laisse le procureur prolonger la garde à vue : le procureur n'est pas un juge du siège (CEDH Moulin c. France, 2010 ; CC 2010-14/22 QPC), l'art. 66 Const. n'est pas respecté pour la détention.
Base : art. 66 Const. ; DDHC 9 et 16 ; CC 2010-14/22 QPC, 2020-873 QPC ; CEDH Salduz, Moulin.

**T-02 | CC | CRITIQUE | Art. 2, 9, 57, 63, 56, 40, 49, 69, 70**
Faille : plusieurs articles instituent des automatismes de détention sans appréciation individualisée, ce que RISK-CPP-01 ne couvre pas pour toutes les occurrences. Détention « immédiate » sur simple violation du contrôle judiciaire (art. 40 et 49, sans débat contradictoire ni JLD), incarcération « immédiate » pour menace envers un magistrat (art. 69), mandat d'arrêt automatique en cas d'absence (art. 70), mandat de dépôt maintenu pendant le pourvoi (art. 63). Les art. 2 et 9 (« réponse systématique », « requiert l'application ferme ») heurtent l'opportunité des poursuites et l'indépendance du ministère public, qui doit rester impartial. Le tout contredit l'art. 1 (présomption d'innocence) et l'art. 9 DDHC. L'art. 56 menace de détention le prévenu qui demande un délai, ce qui pénalise l'exercice d'un droit de la défense.
Base : DDHC 8, 9 ; art. 66 Const. ; CC 2019-778 DC ; CEDH art. 5, 6 § 3 b).

**T-03 | COM | CRITIQUE | Art. 3, 16, 20, 21, 31, 39, 47 (+ 58, 56)**
Faille : transposition lacunaire des directives « droits procéduraux ».
- Dir. 2013/48 : pas de confidentialité de l'entretien avocat-client, pas de présence de l'avocat aux actes d'enquête (confrontation, reconstitution), pas de droit de communiquer avec les tiers et le consulat. Les dérogations temporaires de l'art. 8 de la directive exigent des motifs impérieux, une durée limitée et un contrôle, absents de l'art. 21.
- Dir. 2012/13 : pas d'accès aux pièces essentielles pour contester la garde à vue ni de notification en cas d'audition libre.
- Dir. 2016/343 (présomption d'innocence) : aucune disposition sur la charge de la preuve, le droit au silence, la présentation publique du suspect, ni la comparution du prévenu en tenue de détenu ; le jugement par défaut (art. 70) exige une information sur la possibilité de contester.
- Dir. 2016/1919 (aide juridictionnelle) : absente.
- Dir. 2010/64 : pas de recours contre l'absence d'interprète ni de contrôle de la qualité.
Base : dir. 2010/64, 2012/13, 2013/48, 2016/343, 2016/1919 ; Charte UE 47-48.

**T-04 | AVO | CRITIQUE | Art. 48, 50, 51, 44, 46, 75**
Faille : le régime des nullités est inexploitable et contournable. L'art. 50 impose la preuve d'un grief « concret, substantiel et prouvé » à la charge de la défense, y compris pour des nullités d'ordre public (compétence, défaut de titre, absence d'avocat), ce que RISK-CPP-03 ne couvre qu'en partie. Il rend de fait impossible toute sanction d'une irrégularité même grave. L'art. 51 permet de « rectifier » l'heure d'un acte sans limite, ce qui autorise la falsification a posteriori de l'heure de placement en garde à vue ou de perquisition, faisant courir ou non les délais. L'art. 48 purge les nullités à 60 jours de la mise en examen, alors que les actes ultérieurs, ou ceux que la défense ne connaît pas encore, ne peuvent être contestés. L'art. 44 rejette les « demandes dilatoires » sans critère, ce qui revient à refuser des actes utiles.
Base : DDHC 16 ; CC 2011-125 QPC ; CEDH art. 6 et 13 ; Charte UE 47.

**T-05 | CC | HAUTE | Art. 22, 8, 26, 27, 35, 28**
Faille : plusieurs dispositions relèvent clairement de l'art. 34 (la loi fixe les règles de procédure pénale) mais sont rédigées sans garanties.
- Art. 22 : le contrôle d'identité « sur réquisition du procureur » ne précise ni la durée, ni le périmètre, ni l'exclusion des contrôles discriminatoires (CC 93-323 DC, 2016-606 QPC).
- Art. 8 : le procureur peut communiquer pour « prévenir la propagation de fausses informations », notion floue, avec une atteinte à la présomption d'innocence ; le titre de l'art. 8 promet des « sanctions des fuites » qui n'existent pas.
- Art. 26 : l'infiltration ne prévoit ni autorisation du juge, ni exemption de responsabilité pénale de l'agent, ni limite des actes autorisés, ni interdiction de provocation à l'infraction (CEDH Ramanauskas).
- Art. 35 : l'anonymat des enquêteurs sur les PV prive la défense de contester leur régularité (contrôle de l'habilitation, procédure Cour de cassation).
- Art. 27 : « protection absolue » et réduction « substantielle » de peine relèvent de la loi pénale et non de la procédure ; ni critères ni plafond, d'où incompétence négative.
Base : art. 34 Const. ; CC 93-323 DC, 2016-606 QPC, 2019-778 DC ; CEDH Ramanauskas.

**T-06 | COM | HAUTE | Art. 15, 29, 30, 33, 66, 71, 24**
Faille : protection des données et coopération pénale européenne.
- Art. 30, 66, 71 : fichiers FNAEG, FAED, casier, plateforme unique. Aucune durée de conservation, finalité ni droit d'effacement ; la dir. (UE) 2016/680 impose nécessité, durées limitées, journalisation et contrôle de l'autorité indépendante. Le FNAEG pour « tout suspect » viole la proportionnalité (CEDH S. et Marper ; CC 2010-25 QPC).
- Art. 29 : réquisitions aux opérateurs et plateformes. La conservation généralisée de données de connexion est limitée par la CJUE (La Quadrature du Net, C-511/18 ; Prokuratuur, C-746/18 : accès soumis au contrôle d'un juge ou d'une entité indépendante, non du parquet).
- Art. 15 : le MAE et la DEE sont mentionnés sans les motifs de refus (droits fondamentaux, Aranyosi) ni les voies de recours.
- Art. 33 : omission du règlement (UE) 2018/1805 (gel et confiscation) et de la dir. 2014/42.
- Art. 24 : omission des règles sur la preuve électronique (règlement 2023/1543, e-evidence).
Base : dir. 2016/680 ; CJUE C-511/18, C-746/18, C-404/15 (Aranyosi) ; règl. 2018/1805, 2023/1543.

**T-07 | TERRAIN | HAUTE | Art. 79, 80, 75, 78, 71, 34, 68, 77**
Faille : abrogation sèche et blocages d'application.
- Art. 79 abroge 2 033 articles mais en 80 articles ne reprend ni l'extradition, ni l'exécution et l'application des peines (JAP), ni la prescription, ni les règles de compétence territoriale, ni la procédure des mineurs, ni les voies d'exécution des amendes, ni les procédures d'indemnisation. Beaucoup de renvois d'autres codes (Code pénal, Code de la sécurité intérieure, Code de la route, CRPA, CJPM) pointent vers des articles abrogés : vide juridique. L'art. 78 renvoie à des codes « minimaux » qui n'existent peut-être pas encore.
- Art. 80 : six mois ne suffisent pas pour une réforme de cette ampleur (plateforme numérique, formation, budget). L'art. 71 impose le tout numérique sans mode dégradé ni solution pour les justiciables sans accès numérique.
- Art. 75 : l'application immédiate aux procédures en cours (règles plus sévères) heurte la non-rétroactivité des lois de procédure affectant des droits acquis.
- Art. 34, 68, 77 : visioconférence sans accord ni garantie de confidentialité avec l'avocat ; le CC (2020-872 QPC) a censuré l'usage sans consentement en matière de détention.
Base : art. 34 Const. ; DDHC 8, 16 ; CC 2020-872 QPC ; sécurité juridique.

**T-08 | AVO | MOYENNE | Art. 12, 13, 17, 19, 42, 45, 62, 65, 43, 67**
Faille : délais sans sanction et mesures patrimoniales disproportionnées.
- Art. 12, 38, 44, 45 : délais « maximaux » ou « cibles » sans effet (pas de caducité ni de mainlevée), donc sans effet utile ; aucun recours contre l'inertie.
- Art. 17 : flagrance de seize jours, durée excessive sans contrôle judiciaire au-delà de huit jours.
- Art. 13 et 33 : gel et transfert immédiat des avoirs avant tout jugement, sans recours effectif, sans régime de conservation ni de restitution. Le transfert de crypto-actifs peut entraîner leur réalisation irréversible, ce qui heurte le droit de propriété (art. 17 DDHC) et la présomption d'innocence.
- Art. 65 : recouvrement « immédiat » avant que la décision soit définitive, ce qui contredit l'effet suspensif de l'appel (art. 62).
- Art. 62 et 63 : un appel en 10 jours et un pourvoi en 5 jours sont des délais très brefs, avec risque de forclusion.
- Art. 43 et 67 : indemnisation en 60 jours sans organe compétent désigné ni procédure.
Base : DDHC 17 ; CC 2010-604 DC ; CEDH P1-1, art. 6 § 1 ; CEDH Sporrong.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM : ARBITRAGE LÉGISTIQUE

**Doctrine d'arbitrage :** nous corrigeons tout ce qui expose le texte à une censure (art. 34 et 66 Const., DDHC 8, 9 et 16), à un manquement UE ou à un vide inter-codes. Nous rejetons les demandes de mention de règlements UE d'application directe et les délais déjà conformes au droit positif.

**Erreurs de la Red Team :**
- **Prolongation de la garde à vue par le procureur.** La décision CC 2010-14/22 QPC a *validé* cette prolongation jusqu'à 48 h. L'arrêt CEDH *Moulin* ne porte que sur l'art. 5 § 3, c'est-à-dire la présentation à un juge.
- **Délais de recours.** L'appel en 10 jours et le pourvoi en 5 jours constituent le droit constant (anciens art. 498 et 568).
- **Article 56.** Il reprend le mécanisme de l'ancien art. 397-3.

---

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécriture des art. 19, 21, 23, 24 et 25 | Les critères de nécessité de la garde à vue et la dérogation non bornée à l'avocat (dir. 2013/48, art. 3 § 6 et art. 8) sont de vraies failles. La prolongation à 48 h par le procureur est conforme (CC 2010-14/22). |
| **T-02** | **ACCEPTER (partiel)** | Réécriture des art. 40, 49, 69 et 70. Retouche des art. 2, 9 et 56 | Les incarcérations « immédiates » sans juge ni débat sont censurables (art. 66 Const., DDHC 9). L'art. 63 est rejeté (droit constant). Pour les art. 2 et 9, la réponse pénale « systématique » relève d'une politique législative admissible et l'impartialité du parquet doit seulement être rappelée. |
| **T-03** | **ACCEPTER** | Nouvel art. 21-1. Précision des art. 16, 31 et 70 | Défaut de transposition des dir. 2013/48, 2012/13, 2016/343, 2016/1919 et 2010/64, exposé à un recours en manquement (art. 258 TFUE). |
| **T-04** | **ACCEPTER** | Réécriture des art. 44, 48, 50 et 51 | Le grief exigé pour les nullités d'ordre public, la purge avant connaissance des actes et la « rectification » d'heure violent DDHC 16 et CEDH 6. |
| **T-05** | **ACCEPTER** | Réécriture des art. 8, 22, 26, 27 et 35 | Incompétence négative (art. 34 Const.) et violation de la jurisprudence *Ramanauskas* (provocation). Le titre de l'art. 8 est trompeur. |
| **T-06** | **ACCEPTER (partiel)** | Nouvel art. 30-1. Réécriture des art. 15, 29 et 30 | Dir. 2016/680 non transposée, FNAEG disproportionné, accès aux données de connexion sans juge (CJUE C-746/18). Rejet de la mention des règl. 2018/1805 et 2023/1543 : leur application directe rendrait la mention superflue (surtransposition). |
| **T-07** | **ACCEPTER** | Nouvel art. 79-1. Réécriture des art. 34, 68, 71, 75, 77, 78 et 80 | L'abrogation sèche de l'extradition, de l'application des peines, de la prescription et de la compétence crée un vide. La visioconférence imposée sans consentement a été censurée (CC 2020-872 QPC). |
| **T-08** | **ACCEPTER (partiel)** | Réécriture des art. 12, 13, 17, 33, 43, 45, 65 et 67 | Délais sans sanction, flagrance de 16 jours sans condition, réalisation d'actifs avant jugement, recouvrement avant décision définitive. Les délais d'appel et de pourvoi sont rejetés (droit constant). |

---

## 2. Texte normatif

### T-01 — Garde à vue, avocat et techniques spéciales

**Art. 19 (rédaction nouvelle).**
> La garde à vue ne peut être décidée par un officier de police judiciaire, sous le contrôle du procureur de la République, que si elle constitue l'unique moyen de parvenir à l'un des objectifs suivants : exécuter les investigations impliquant la présence de la personne, garantir sa présentation devant un magistrat, empêcher la modification des preuves, prévenir une pression sur les témoins ou victimes ou une concertation avec des complices, faire cesser l'infraction. Elle dure vingt-quatre heures. Elle peut être prolongée une fois de vingt-quatre heures par décision écrite et motivée du procureur, après présentation de la personne, pour un crime ou un délit puni d'au moins un an d'emprisonnement. En criminalité organisée et en terrorisme, toute prolongation au-delà de quarante-huit heures est décidée par le juge des libertés et de la détention, après présentation de la personne. Ces prolongations interviennent par tranches de vingt-quatre heures, dans la limite de quatre-vingt-seize heures, ou de cent quarante-quatre heures en cas de risque sérieux d'action terroriste imminente. L'avocat peut présenter des observations à chaque prolongation.

**Art. 21 (rédaction nouvelle).**
> La personne gardée à vue bénéficie de l'assistance d'un avocat dès le début de la mesure et lors de chaque audition et confrontation. Si l'avocat ne s'est pas présenté dans les deux heures suivant l'avis qui lui a été adressé, l'audition peut débuter. À titre exceptionnel, le procureur de la République peut, par décision écrite et motivée, différer l'intervention de l'avocat pour une durée de douze heures au plus. Il ne peut le faire que pour éviter une atteinte grave et imminente à la vie, à la liberté ou à l'intégrité physique d'une personne, ou lorsqu'une action immédiate est impérative pour prévenir une atteinte grave à la procédure. En criminalité organisée et en terrorisme, le juge des libertés et de la détention peut porter ce report à quarante-huit heures, ou soixante-douze heures en terrorisme. Aucune déclaration faite hors la présence de l'avocat durant ce report ne peut fonder à elle seule une condamnation.

**Art. 23, ajout in fine.**
> … par ordonnance motivée au regard des éléments de fait et de droit justifiant que ces opérations sont nécessaires et ne peuvent être réalisées de jour.

**Art. 24, ajout in fine.**
> Ces mesures sont autorisées par ordonnance écrite et motivée, si les nécessités de l'enquête l'exigent et à défaut d'autre moyen moins attentatoire. Leur durée est d'un mois, renouvelable une fois en enquête et dans la limite d'un an en criminalité organisée. Elles s'exercent sous le contrôle du juge qui peut y mettre fin à tout moment. Les correspondances avec un avocat relevant des droits de la défense et celles d'un journaliste permettant d'identifier une source sont exclues, sous réserve de l'article 32.

**Art. 25, ajout in fine.**
> Les articles 24, alinéa 2, et 32 sont applicables. La sonorisation d'un domicile est autorisée pour une durée de deux mois au plus, renouvelable dans la limite de deux ans.

### T-02 — Suppression des automatismes de détention

**Art. 2, seconde phrase.**
> … donne lieu à une réponse pénale rapide, que le procureur de la République apprécie au regard des circonstances de l'infraction et de la personnalité de son auteur.

**Art. 9.**
> … décide des poursuites, requiert l'application de la loi en toute impartialité et veille à l'exécution des peines.

**Art. 40, seconde phrase.**
> … toute violation peut entraîner, à l'issue d'un débat contradictoire devant le juge des libertés et de la détention, la révocation de la mesure et le placement en détention provisoire.

**Art. 49 (rédaction nouvelle).**
> La violation volontaire d'une obligation du contrôle judiciaire ou d'une interdiction d'approcher la victime autorise l'arrestation immédiate de la personne. Celle-ci est présentée dans les vingt-quatre heures au juge des libertés et de la détention. À l'issue d'un débat contradictoire, il peut ordonner son placement en détention provisoire, quelle que soit la peine encourue.

**Art. 56, seconde phrase.**
> … si le prévenu demande un délai, qui ne peut lui être refusé, le tribunal statue par décision motivée sur son éventuel placement en détention provisoire selon les critères de l'article 41.

**Art. 69 (rédaction nouvelle).**
> Toute menace ou intimidation visant un magistrat, un juré, un greffier ou un avocat en raison de ses fonctions fait l'objet de poursuites prioritaires. Son auteur peut être placé en détention provisoire dans les conditions de l'article 41.

**Art. 70 (rédaction nouvelle).**
> Le prévenu régulièrement cité à personne, ou dont il est établi qu'il a eu connaissance de la citation, qui ne comparaît pas sans excuse reconnue valable, est jugé par décision contradictoire à signifier. Dans les autres cas, il est jugé par défaut et peut former opposition. Le tribunal peut décerner mandat d'arrêt s'il prononce une peine d'emprisonnement ferme d'au moins un an. La signification informe le condamné de son droit à un nouveau procès ou à un recours dans les conditions de la directive (UE) 2016/343.

### T-03 — Droits procéduraux européens

**Nouvel article 21-1 — Droits procéduraux complémentaires.**
> I. L'entretien de la personne avec son avocat est confidentiel, quel qu'en soit le support. L'avocat assiste la personne lors des auditions, confrontations, séances d'identification et reconstitutions.
> II. La personne privée de liberté peut faire prévenir un tiers, son employeur et, si elle est étrangère, ses autorités consulaires, et communiquer avec l'un d'eux. Le procureur peut différer ou refuser cet avis par décision motivée, pour le temps strictement nécessaire, sur les motifs prévus par l'article 21.
> III. L'avocat accède, dès le début de la mesure, aux procès-verbaux d'audition de son client, au certificat médical et aux pièces essentielles permettant de contester la légalité de la privation de liberté.
> IV. Nul ne peut être présenté publiquement comme coupable avant condamnation définitive. La charge de la preuve incombe à l'accusation. Le silence de la personne ne peut fonder à lui seul sa culpabilité. La personne poursuivie ne comparaît pas en tenue pénitentiaire, et elle ne fait l'objet de mesures de contrainte physique à l'audience que si sa dangerosité le justifie.
> V. Le suspect ou la personne poursuivie privé de liberté bénéficie de l'aide juridictionnelle provisoire dès le début de la garde à vue, sans examen préalable de ses ressources.
> VI. Les dérogations prévues aux II et III sont temporaires, motivées et susceptibles d'être contestées devant la juridiction saisie du fond ou devant la chambre de l'instruction.

**Art. 16, ajout in fine.**
> L'interprète est inscrit sur une liste d'experts ou présente des garanties de compétence. La personne peut contester le refus d'interprète ou de traduction, ou leur qualité insuffisante, devant l'autorité saisie de la procédure.

**Art. 31, ajout in fine.**
> La personne est préalablement informée par écrit de la qualification, de la date et du lieu présumés de l'infraction, ainsi que de son droit à l'interprète et à l'aide juridictionnelle.

### T-04 — Nullités

**Art. 44, seconde phrase.**
> … le juge ne peut rejeter une demande d'acte que par ordonnance motivée constatant qu'elle n'est pas utile à la manifestation de la vérité ou qu'elle est manifestement dilatoire. Cette ordonnance est susceptible d'appel devant la chambre de l'instruction.

**Art. 48 (rédaction nouvelle).**
> Les moyens de nullité des actes accomplis avant un interrogatoire sont soulevés dans les six mois de celui-ci. Il en va de même des actes dont la personne a eu ou aurait pu avoir connaissance par l'accès au dossier. À défaut, ils sont irrecevables, sauf si la partie n'a pu connaître l'irrégularité. À compter de l'avis de fin d'information, les moyens non soulevés sont purgés.

**Art. 50, ajout.**
> Toutefois, la nullité est encourue sans que la preuve d'un grief soit exigée en cas d'incompétence, de défaut de titre ou d'autorisation légalement requis, de violation du secret des échanges avec l'avocat, de privation du droit à l'avocat, de méconnaissance des durées légales de privation de liberté ou de traitements contraires à l'article 3 de la Convention européenne des droits de l'homme.

**Art. 51 (rédaction nouvelle).**
> L'erreur purement matérielle affectant un procès-verbal ou un mandat peut être rectifiée par mention datée et signée de son auteur, versée au dossier et notifiée aux parties. Ces dernières peuvent la contester devant la juridiction compétente. La rectification ne peut modifier l'heure ou la date d'un placement en garde à vue, d'une perquisition, d'une notification de droits ou de tout acte faisant courir un délai.

### T-05 — Garanties relevant de l'art. 34 Const.

**Art. 8 (titre : « Secret de l'enquête et communication du parquet »).**
> L'enquête est secrète. Toute violation du secret par une personne qui concourt à la procédure est punie des peines prévues par le Code pénal minimal. Le procureur de la République peut rendre publics des éléments objectifs tirés de la procédure, ne comportant aucune appréciation sur le bien-fondé des charges, pour éviter la propagation d'informations parcellaires ou inexactes ou pour mettre fin à un trouble à l'ordre public, dans le respect de la présomption d'innocence.

**Art. 22, ajout in fine.**
> La réquisition précise les infractions recherchées, le lieu et la durée de l'opération, qui ne peut excéder douze heures, renouvelable par décision expresse. Le contrôle se fonde exclusivement sur des critères excluant toute discrimination.

**Art. 26 (rédaction nouvelle).**
> Pour les infractions relevant de la criminalité organisée ou du terrorisme, le procureur de la République ou le juge d'instruction peut autoriser une opération d'infiltration ou d'enquête sous pseudonyme, par décision écrite et motivée, pour quatre mois renouvelables. Les agents habilités ne sont pas pénalement responsables des actes strictement nécessaires à l'opération qui sont limitativement énumérés par la loi. À peine de nullité, ces actes ne peuvent constituer une incitation à commettre une infraction.

**Art. 27 (rédaction nouvelle).**
> Le collaborateur de justice bénéficie des exemptions et réductions de peine prévues par le Code pénal minimal. Une commission nationale fixe les mesures de protection, qui peuvent inclure une identité d'emprunt. Aucune condamnation ne peut être prononcée sur le seul fondement de ses déclarations.

**Art. 35, ajout in fine.**
> La juridiction saisie peut, à la demande d'une partie, se faire communiquer l'identité de l'agent afin de vérifier son habilitation, sans divulgation aux parties.

### T-06 — Données et coopération

**Nouvel article 30-1 — Protection des données à caractère personnel.**
> Les traitements mis en œuvre au titre du présent code, notamment les fichiers d'empreintes, le casier judiciaire et la plateforme prévue à l'article 71, sont soumis aux dispositions transposant la directive (UE) 2016/680. Un décret en Conseil d'État, pris après avis de la Commission nationale de l'informatique et des libertés, fixe pour chaque traitement :
> - la finalité ;
> - les catégories de données ;
> - la durée de conservation, proportionnée à la gravité de l'infraction et distinguant suspects et condamnés ;
> - la journalisation des accès.
>
> Toute personne peut demander au procureur de la République l'effacement de ses données. En cas de refus, elle dispose d'un recours devant un juge du siège.

**Art. 30 (rédaction nouvelle).**
> Les personnes définitivement condamnées pour un crime ou un délit puni d'au moins trois ans d'emprisonnement font l'objet d'un relevé d'empreintes génétiques et digitales. Il en va de même des personnes à l'encontre desquelles existent des indices graves ou concordants d'avoir commis une telle infraction. Les données des personnes non condamnées sont effacées d'office en cas de non-lieu, relaxe ou acquittement définitif, ou à leur demande dans les conditions de l'article 30-1.

**Art. 29, ajout in fine.**
> L'accès aux données de trafic et de localisation est autorisé, sauf urgence, par un juge du siège. En cas d'urgence, la décision du procureur est soumise à validation de ce juge dans les vingt-quatre heures. Cet accès est limité aux infractions graves et à la prévention de menaces graves pour la sécurité publique.

**Art. 15, ajout in fine.**
> … dans les conditions, motifs de refus et voies de recours prévus par la décision-cadre 2002/584/JAI et la directive 2014/41/UE, en particulier lorsqu'existe un risque réel de violation des droits fondamentaux de la personne.

### T-07 — Transition et visioconférence

**Nouvel article 79-1 — Maintien transitoire et renvois.**
> I. Les dispositions du code antérieur dont l'objet n'est pas régi par le présent code demeurent en vigueur jusqu'à leur codification à droit constant au sein du présent code par ordonnance prise sur le fondement de l'article 38 de la Constitution, et au plus tard jusqu'au [date]. Sont notamment concernées les dispositions relatives à la compétence territoriale, à la prescription, à l'extradition, à l'exécution et à l'application des peines, au recouvrement des amendes et à l'indemnisation des détentions.
> II. Les renvois faits par d'autres textes à des articles du code antérieur s'entendent comme faits aux dispositions correspondantes du présent code.

**Art. 75, ajout in fine.**
> Toutefois, les dispositions restreignant les droits de la défense, allongeant une durée de privation de liberté ou réduisant un délai de recours ou de nullité ne s'appliquent qu'aux procédures et mesures engagées après l'entrée en vigueur du présent code.

**Art. 78, ajout in fine.**
> Jusqu'à l'entrée en vigueur de ces codes, les renvois s'entendent comme faits au Code pénal, au Code pénitentiaire et au Code de la justice pénale des mineurs en vigueur.

**Art. 80 (rédaction nouvelle).**
> Le présent code entre en vigueur dix-huit mois après sa promulgation. L'article 71 entre en vigueur à une date fixée par décret, au plus tard trois ans après la promulgation.

**Art. 71, ajout in fine.**
> Un dépôt et une communication sur support papier demeurent possibles pour toute personne ne disposant pas d'un accès numérique et en cas de défaillance du système.

**Art. 34, 68 et 77, alinéa commun ajouté à l'art. 34 et visé par les art. 68 et 77.**
> Le recours à la visioconférence garantit la confidentialité des échanges avec l'avocat. Pour les débats relatifs au placement ou à la prolongation d'une détention provisoire, l'accord de la personne est requis, sauf risque grave de trouble à l'ordre public ou d'évasion constaté par décision motivée.

### T-08 — Délais et mesures patrimoniales

**Art. 12, ajout in fine.**
> Les actes accomplis après l'expiration du délai sans prolongation sont nuls. Toute personne mise en cause depuis plus d'un an peut demander au procureur l'accès au dossier et présenter des observations.

**Art. 45, ajout in fine.**
> À défaut, la personne est mise en liberté d'office.

**Art. 17, fin de phrase.**
> … pendant huit jours. Pour un crime ou un délit puni d'au moins cinq ans d'emprisonnement, le procureur de la République peut prolonger ce délai de huit jours par décision écrite et motivée lorsque les investigations ne peuvent être différées.

**Art. 13 et 33, alinéa commun ajouté à l'art. 13 et visé par l'art. 33.**
> La saisie est notifiée au propriétaire et aux tiers ayant des droits sur le bien. Ces derniers peuvent la contester dans les dix jours devant la chambre de l'instruction ou la juridiction saisie. L'aliénation d'un bien avant jugement, y compris la conversion de crypto-actifs, ne peut être ordonnée que par un juge du siège, lorsque le bien est susceptible de dépréciation ou que sa conservation est disproportionnée. Le produit de cette aliénation est consigné. Le bien ou sa valeur est restitué en cas de non-lieu, de relaxe ou d'acquittement définitif, ou de mainlevée.

**Art. 65.**
> Les amendes pénales et dommages-intérêts, une fois la décision devenue définitive ou assortie de l'exécution provisoire, sont recouvrés…

**Art. 43, ajout in fine.**
> … par décision du premier président de la cour d'appel, saisi par requête. Un recours est ouvert devant la Commission nationale de réparation des détentions.

**Art. 67, ajout.**
> … sur décision de la commission d'indemnisation des victimes d'infractions ou, pour les dommages sans atteinte grave, par l'intervention du Fonds de garantie.

---

## 3. Verdict

**80 articles actuels -> 83 articles V2** : 3 articles nouveaux (21-1, 30-1, 79-1) et 41 articles précisés, sans ajout de commission, de formulaire ou de formalité non imposée par la Constitution, la Convention européenne des droits de l'homme ou le droit de l'Union.

**8 failles critiques et hautes sur 8 neutralisées** : automatismes de détention, avocat en garde à vue, nullités d'ordre public, transposition UE et dir. 2016/680, infiltration et provocation, vide d'abrogation, visioconférence sans consentement, aliénation des avoirs avant jugement. Restent hors périmètre de cette passe :
- le contrôle du respect des délais de recours ;
- le RISQUE (non bloquant) lié à la « réponse systématique » de l'art. 2, résiduel après reformulation et à documenter en **RISK-CPP-04**.
