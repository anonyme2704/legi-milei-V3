# Pilote V4 — Stress-Test Cas Réels + Red Team / Blue Team sur le Code du travail minimal

- **Date** : 2026-12-16 12:24
- **Modèles Anthropic** : Passe 1 `claude-sonnet-5-5` · Passes 2 & 3 `claude-opus-5-5` (avec Prompt Caching)
- **Affaires réelles testées** : 12 décisions (Cour de cassation + QPC Conseil constitutionnel)
- **Coût API total réel** : **$0.7968** (Passe 1 : `$0.0700` · Passe 2 : `$0.4474` · Passe 3 : `$0.2794`)

---
## Passe 1 — Stress-Test « Juge de terrain » (12 affaires réelles)

# PASSE 1 — Stress-test « juge de terrain »

**Réserve méthodologique.** Les extraits fournis sont tronqués : les motifs et dispositifs ne sont pas visibles. Je juge d'après la question posée, telle qu'elle ressort des visas et des faits. Plusieurs affaires sont des décisions du Tribunal des conflits, de l'Assemblée plénière, de la Chambre mixte, de la 2e chambre civile ou du Conseil constitutionnel, qui ne sont pas des arrêts de la Chambre sociale. L'étiquette « Chambre sociale » est donc inexacte pour une partie du jeu de test. Cela biaise le test, mais n'enlève rien à la valeur des lacunes relevées.

## Tableau synthétique

| ID | Thème | Verdict | Articles utilisés | Lacune concrète éventuelle | Gravité |
|---|---|---|---|---|---|
| CASS-01 | Licenciement / CRP, action en contestation du motif économique | BLOQUÉ | 65, 66, 67, 71, 102 | Le code ne contient ni CRP, ni CSP, ni aucun dispositif de reclassement ou d'accompagnement conventionnel (art. 72 § 4 : « aucun congé de reclassement »). L'adhésion à un dispositif réputé « rupture d'un commun accord » n'y existe pas. Seul l'art. 63 (rupture d'un commun accord) permet un raisonnement par analogie, et l'art. 100 § 2 interdit l'analogie. | MOYENNE |
| CASS-02 | Licenciement économique / CRP, ordre des licenciements | BLOQUÉ | 65, 71–73, 67, 72 § 2 | Même lacune que CASS-01. En outre, aucune règle sur l'ordre des licenciements : l'art. 72 § 2 ne vise que les « critères de choix » à communiquer, sans les définir. La question de la contestation du critère n'a pas de support textuel. | MOYENNE |
| CASS-03 | Salaire minimum conventionnel / « guelte » (prime au prorata des ventes) | PARTIEL | 51, 53, 3, 93, 52 | Le salaire minimum relève des conventions « volontairement applicables » (art. 93). Une convention de branche non adhérée ne s'applique pas, donc la demande de rappel de salaire peut tomber faute de source obligatoire. Aucune règle sur l'imputation des primes variables sur le minimum garanti. Le principe « minimum conventionnel » est renvoyé au contrat. | MOYENNE |
| CASS-04 | Liberté syndicale / validité d'un « syndicat » (Front national de la Police) | PARTIEL | 14, 7 | Aucune définition du syndicat professionnel, de son objet, de son indépendance vis-à-vis d'un parti, ni d'action en dissolution ou en interdiction d'une dénomination. L'art. 14 garantit la liberté de constitution « sans autorisation préalable » et reste muet sur le contrôle judiciaire. Les fonctionnaires de police relèvent en outre du droit public, hors champ. | MOYENNE |
| CASS-05 | Transfert d'entreprise / compétence judiciaire contre une commune (ex-L. 122-12) | PARTIEL | 56, 57, 59 | L'art. 56 pose le principe de transfert, mais le code ne dit rien du transfert à une personne publique (SPA/SPIC) ni du juge compétent. L'art. 98 organise la juridiction judiciaire sans trancher le conflit de compétence. Le droit de l'Union (art. 56 et 100 § 1) permet de combler la question de fond, pas celle de la compétence. | MOYENNE |
| CASS-06 | Heures supplémentaires de marins de l'État / grille de salaire / SMIC | BLOQUÉ | 37, 51 | Il n'existe ni SMIC, ni majoration d'heures supplémentaires (art. 37 § 2, 51 § 2). Les références du litige (L. 132-4, SMIC, code du travail maritime) n'existent plus. Le régime des agents publics de l'État est hors champ. Aucune règle de compétence. | MINEURE (litige hors périmètre) |
| CASS-07 | CDD / requalification en CDI, compétence entre juridictions | PARTIEL | 26, 27, 101 § 3, 102, 98 | Les contrats à durée déterminée sont libres (art. 26), donc il n'y a plus de cas de recours et plus de requalification pour absence de motif. Seule la durée cumulée de 48 mois (art. 27) ouvre la requalification. Une association de droit privé mérite l'application du code, mais la compétence entre juridictions administrative et judiciaire reste muette. L'art. 101 § 3 verrouille toute requalification hors texte. | MOYENNE |
| CASS-08 | Période d'essai / délai de prévenance, sanction de son non-respect | JUGEABLE | 22 § 3, 102, 64 | Le délai de prévenance supplétif (48 h / 7 jours) est fixé. La sanction du non-respect relève de l'art. 102 : exécution, paiement des sommes dues ou préjudice prouvé. Il est incertain que le délai de prévenance soit inclus dans l'essai. L'art. 22 § 3 permet la rupture « par écrit » et n'en précise ni le calcul ni l'imputation. | MINEURE |
| CASS-09 | Clause de non-concurrence / compétence prud'homale ou commerciale | PARTIEL | 31 § 2, 98, 102 | Les conditions de validité sont claires. En revanche, le code ne tranche pas la compétence d'attribution entre le juge du travail et le tribunal de commerce quand l'ex-salarié a créé une société. La société tierce (concurrence déloyale) relève du droit commun, hors code. Il ne précise pas non plus la sanction d'une clause nulle faute de contrepartie. | MINEURE |
| QPC-01 | Définition du stupéfiant (code de la santé publique) | BLOQUÉ | — | Hors matière : aucun lien avec le droit du travail. Aucune question n'est jugeable avec le code. | MINEURE (sans objet) |
| QPC-02 | Fonds de compensation du handicap (CASF) | BLOQUÉ | 8 (indirectement) | Matière d'action sociale hors code. L'art. 8 ne traite que des aménagements raisonnables, sans lien avec le financement. Pas de matière pour juger. | MINEURE (sans objet) |
| QPC-03 | Pouvoirs de police des agents de droit privé de l'ONF | BLOQUÉ | 2, 4 (par analogie) | Le litige porte sur le code forestier, la police judiciaire et les garanties constitutionnelles (séparation des pouvoirs, droits de la défense). Le code du travail minimal ne régit pas l'agent contractuel de droit privé en mission de puissance publique. | MINEURE (sans objet) |

## Analyse des affaires PARTIEL ou BLOQUÉ

**CASS-01 et CASS-02 (CRP).** Le juge du fond ne trouve aucun mécanisme de CRP. Il peut raisonner à partir de l'art. 63 (accord d'un commun accord) et de l'art. 65 (motif sommaire dans la lettre). Mais l'adhésion à un dispositif d'accompagnement n'existe plus : la question est caduque. Le vrai risque est ailleurs. Si le salarié signe une rupture amiable (art. 63) qui masque un licenciement économique collectif, rien n'empêche de la requalifier dans les seuils de l'art. 71 § 2, qui assimile aux licenciements les cessations à l'initiative de l'employeur. C'est un point de fraude à documenter. L'ordre des licenciements est sans support : l'art. 72 impose seulement de communiquer les critères, sans garantie de contrôle judiciaire. Le droit de l'Union laisse cette liberté, mais le juge se trouve sans grille.

**CASS-03 (guelte et minimum).** L'art. 51 § 2 renvoie le minimum aux conventions collectives, et l'art. 93 les rend volontaires. Si l'employeur n'est pas adhérent, aucun minimum ne s'applique et la demande tombe. S'il est adhérent, le juge applique la convention comme contrat, mais le code ne dit pas comment on compare un fixe à un minimum en présence de primes variables. L'art. 3 § 2 laisse cela au contrat. Le juge doit donc forger une méthode d'imputation, ce que l'art. 101 § 1 lui interdit si cela crée une obligation sans texte. C'est le cas typique où le code réduit le juge à constater un vide.

**CASS-04 (syndicat et parti).** L'art. 14 garantit la liberté de constitution sans contrôle préalable, mais ne définit pas le syndicat professionnel. Le juge ne dispose d'aucun critère pour apprécier l'objet professionnel ou l'indépendance par rapport à un parti. Il ne peut s'appuyer ni sur l'art. 7 (qui vise les discriminations) ni sur l'art. 100 § 2 (interprétation stricte) pour interdire une dénomination. Les dispositions sur le droit de la dénomination ou la dissolution sont absentes. Il manque aussi une qualité pour agir des syndicats concurrents en matière de dénomination. Le code protège ainsi les syndicats par action en justice (art. 13 § 2) sans définir la notion.

**CASS-05 (transfert vers une commune).** L'art. 56 impose le transfert « légal ou conventionnel » d'une entité économique autonome, mais ne vise pas la reprise par une personne publique ni le régime de contrat de droit public proposé aux salariés. Le code est muet sur ce point, alors que la directive 2001/23/CE s'applique, via l'art. 100 § 1, à l'activité économique. L'art. 98 donne compétence à la chambre sociale du tribunal judiciaire, mais ne règle pas le conflit de juridiction. Le juge pourrait considérer que ses limites tiennent à l'ordre juridictionnel et non au code. Le renvoi à la directive est la seule voie pour combler ce vide.

**CASS-06 (marins, heures supplémentaires).** Rien dans le code ne permet de statuer. Il n'y a pas de SMIC, pas de majoration (art. 37 § 2), et les agents publics sont hors champ. Le litige disparaît par défaut d'objet. Il illustre toutefois le coût de la réforme : la suppression de la majoration est le point exposé au risque R-02 (Charte sociale européenne).

**CASS-07 (CDD et compétence).** L'art. 26 supprime tout cas de recours, donc la requalification pour défaut de motif disparaît. Il reste la durée de 48 mois (art. 27) ou la subordination (art. 2). Le litige sur la compétence (association à mission de service public) est hors code. Pour une association privée, le code s'applique, mais seul l'art. 27 permettrait la requalification, et l'art. 101 § 3 interdit toute autre voie.

**CASS-09 (non-concurrence).** Le code fixe les conditions de validité. Il laisse ouvertes trois questions :
- la sanction d'une clause sans contrepartie (nullité ou réduction), qui est sans texte ;
- la compétence entre juge du travail et tribunal de commerce ;
- l'action contre la société de l'ex-salarié, qui relève du droit commun.

**QPC-01, QPC-02, QPC-03.** Ces décisions n'ont aucun rattachement au code du travail, ce qui prouve seulement que le jeu de test est mal ciblé. Elles ne démontrent aucune lacune du code.

## Bilan

- Sur 12 affaires, 1 est jugeable, 5 sont partielles et 6 sont bloquées. Parmi ces 6, 3 relèvent de la matière hors code.
- Aucune lacune critique n'apparaît. Les lacunes sont de trois ordres :
  1. **Lacunes de compétence juridictionnelle** (CASS-05, 07, 09) : le code ne règle pas les conflits avec les juridictions administrative et commerciale.
  2. **Absence de techniques de contrôle judiciaire** quand le code laisse tout au contrat (CASS-03 : imputation des primes ; CASS-02 : ordre des licenciements ; CASS-04 : définition du syndicat). L'art. 101 interdit ensuite au juge de les créer.
  3. **Risque de contournement** : les ruptures amiables (art. 63) pourraient masquer des licenciements collectifs. Une disposition anti-fraude devrait relier l'art. 63 à l'art. 71 § 2.
- Recommandation : ajouter une règle de compétence (renvoi au tribunal des conflits), une définition du syndicat à l'art. 14, et une clause anti-contournement à l'art. 63.

---
## Passe 2 — Audit Red Team 4 chapeaux

# PASSE 2 — Audit Red Team en 4 chapeaux

**Périmètre.** Les risques R-01 à R-11 sont déjà documentés. Je ne les reprends que lorsque l'attaque ouvre un angle nouveau.

**Classement.** Les tickets sont classés par probabilité de censure ou de condamnation, multipliée par l'ampleur de l'effet systémique.

**Chapeaux.** CC = Conseil constitutionnel · COM = Commission européenne · AVO = avocat hostile · RH = praticien.

---

### T-01 | AVO + COM | **CRITIQUE** | Art. 1, 3 § 1-2, 100 § 4 (+ 21, 28, 30, 40)

**Faille exacte.** L'article 3 § 1 ne rend impératives que les dispositions « *expressément qualifiées* d'ordre public ». Or la qualification (ORDRE_PUBLIC_UE, ORDRE_PUBLIC_MINIMAL…) figure dans les intitulés de compilation, pas dans le corps normatif des articles. Les intitulés de division n'ont pas de valeur normative. En contentieux, l'avocat de l'employeur soutiendra donc que *tout* le code est supplétif (art. 3 § 2), et donc dérogeable par contrat individuel. Les contradictions internes aggravent le problème : plusieurs articles étiquetés « ordre public » contiennent eux-mêmes « sauf stipulation contraire » ou « librement » (art. 21 § 2, 28 § 1, 30 § 1, 40 *in fine*).

**Impact juridique.**
- **Côté Union.** Une directive n'a pas d'effet direct horizontal (*Faccini Dori*, *Dominguez* C-282/10). L'article 100 § 4 ne compense pas une transposition dont le caractère impératif est incertain, car celle-ci doit être claire et contraignante (C-361/88, *Commission c/ Allemagne*). Le risque d'infraction est donc transversal : il touche toutes les directives.
- **Côté interne.** Chaque article devient un terrain de discussion sur son caractère impératif.
- **Correctif.** Insérer dans chaque article impératif la mention textuelle « Les dispositions du présent article sont d'ordre public ». Ajouter à l'article 3 une liste exhaustive des articles concernés.

---

### T-02 | CC + COM | **CRITIQUE** | Art. 99, 96, 101 § 2, 102 § 3

**Faille exacte.** L'article 99 renvoie à des « amendes civiles ou administratives effectives, proportionnées et dissuasives » sans fixer de montant ni de maximum. Il ne désigne pas non plus l'autorité qui les prononce, la procédure, ni les garanties de la défense.

**Impact juridique.**
- **Constitution.** Le principe de légalité des peines (art. 8 DDHC) s'applique à toute sanction ayant le caractère de punition (CC 88-248 DC). Il s'y ajoute une incompétence négative (art. 34). La sanction est inapplicable : *aucune* sanction n'existe en pratique.
- **Union européenne.** Ce vide viole les obligations expresses de sanctions effectives prévues par les textes suivants : art. 17 dir. 2000/78, art. 15 dir. 2000/43, art. 25 dir. 2006/54, art. 23 dir. 2023/970, art. 23 dir. 2019/1937, art. 5 dir. 2009/52, art. 20 dir. 2014/67 et art. 19 dir. 2019/1152.
- **Effet cumulatif.** Deux règles achèvent de vider la protection :
  - le préjudice « jamais présumé » de l'article 101 § 2. En discrimination hors licenciement (refus d'embauche, promotion), il réduit la réparation à un montant symbolique, ce qui est contraire à *Von Colson* (C-14/83), à *Marshall II* (C-271/91) et à l'article 16 de la directive 2023/970 (réparation intégrale incluant le préjudice moral, sans plafond a priori) ;
  - l'interdiction de toute « peine privée » de l'article 102 § 3.

---

### T-03 | RH | **CRITIQUE** | Art. 37, 51, 52, 103 (+ 28, 32)

**Faille exacte.** Le code supprime le SMIC et la durée légale sans aucune disposition de coordination. Or des pans entiers du droit hors code sont calculés sur ces deux références :
- la réduction générale de cotisations

---
## Passe 3 — Amendements Blue Team prêts à appliquer (V4.0)

# PASSE 3 — BLUE TEAM : arbitrage et amendements

**Avertissement préalable.** Le lot transmis est tronqué : le ticket T-03 s'interrompt après « la réduction générale de cotisations ». Je traite T-01 et T-02 intégralement. Je traite T-03 sur sa partie lisible, en reconstituant son objet évident : coordination avec les législations indexées sur le SMIC et la durée légale. Les tickets suivants éventuels devront m'être retransmis.

**Écart de périmètre.** Le corpus reproduit compte **103 articles numérotés**, et non 50. Le bilan est donc établi sur 103.

---

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** (caractère d'ordre public non textualisé) | **ACCEPTER, en partie** | Réécrire l'art. 3 § 1-2 avec une liste exhaustive, une réserve de faveur et la neutralisation des intitulés. Pas de mention répétée dans chaque article. | La faille est réelle (C-361/88 : transposition contraignante et non équivoque). Une liste unique suffit ; la répétition dans 88 articles serait du bruit légistique. |
| T-01, point annexe (art. 19 § 2 classé supplétif) | **ACCEPTER** | Intégré dans la liste de l'art. 3 | L'obligation de vérification des titres (art. 4 dir. 2009/52/CE) ne peut pas être dérogeable par contrat. |
| T-01, point annexe (contradictions des art. 21, 28, 30, 40) | **REJETER la réécriture** de ces articles | Clause d'articulation à l'art. 3 § 2 | Ce n'est pas une contradiction : l'ordre public y est partiel par construction. Une règle de lecture générale suffit. |
| **T-02**, volet légalité des sanctions (art. 8 DDHC, art. 34) | **ACCEPTER** | Réécrire l'art. 99 § 1 et § 3 ; nouvel **art. 99-1** (procédure et barème administratifs) ; nouvel **art. 99-2** (incriminations pénales) | Sans maximum, autorité ni procédure, aucune sanction n'est prononçable. Il y a carence de transposition sur au moins 8 directives. L'art. 103 abroge en outre les incriminations actuelles (L. 8224-1, L. 8256-2). |
| **T-02**, volet réparation (art. 101 § 2, 102 § 3) | **ACCEPTER** | Ajouter une réserve aux art. 101 § 2 et 102 § 3 | *Von Colson*, *Marshall II*, art. 16 dir. 2023/970 : la réparation doit être intégrale, préjudice moral compris, sans plafond a priori. Le principe « préjudice jamais présumé » reste intact hors de ce noyau. |
| T-02, volet art. 96 (droit à l'erreur) | **REJETER** | Aucune | Les exclusions de l'art. 96 couvrent déjà les matières sensibles pour l'Union. Le droit à l'erreur est un choix national licite. |
| **T-03** (partie lisible : SMIC et durée légale comme références hors code) | **ACCEPTER** | Nouvel **art. 103-1** (valeurs de référence pour les autres législations) | C'est un risque opérationnel majeur : allègements de cotisations, validation de trimestres et ouverture des indemnités journalières (heures × SMIC), heures supplémentaires défiscalisées, apprentissage, aides. Le correctif est une valeur de référence **sans effet sur la relation de travail**, donc sans rétablir de SMIC. |
| T-03, suite non transmise | **EN ATTENTE** | — | Ticket tronqué. |
| *Constat Blue Team (hors tickets)* : art. 76 (prescription de 6 mois, nullités comprises) | **DOCUMENTER EN RISQUE (R-12)**, correctif minimal proposé | Ajouter une réserve à l'art. 76 | L'art. 21 de la dir. 2023/970 impose au moins 3 ans pour l'égalité de rémunération. Il y a conflit interne avec l'art. 60 § 2 et un risque sur le principe d'effectivité. |

---

## 2. Textes prêts à copier

### Amendement n° 1 — Article 3, § 1 et 2 (rédaction nouvelle)

> **1.** Sont d'ordre public et s'imposent à tout contrat et à tout accord collectif les articles 1er à 18, le paragraphe 2 de l'article 19, les articles 20 à 25, 27 à 36, 38 à 46, 48 à 50, 52, 54 à 61, 65 à 67, 70 à 88, 90, 92 à 94, 96 et 98 à 103-1.
>
> **2.** Les autres dispositions du présent code ont un caractère supplétif : elles ne s'appliquent qu'à défaut de stipulation contraire du contrat de travail ou d'un accord d'entreprise. Lorsqu'un article d'ordre public renvoie lui-même au contrat ou à l'accord la fixation d'un élément, seul cet élément est librement convenu, dans les limites que l'article fixe.
>
> **2 bis.** Les dispositions d'ordre public ne font pas obstacle aux stipulations plus favorables aux salariés. Les intitulés des livres, titres et articles du présent code sont dépourvus de portée normative.

*Les § 3 et 4 sont inchangés.*

---

### Amendement n° 2 — Article 99, § 1 et § 3 (rédaction nouvelle)

> **1.** Les manquements aux dispositions d'ordre public du présent code sont passibles des amendes administratives et civiles prévues à l'article 99-1, prononcées le cas échéant après la mise en demeure prévue à l'article 96. Seuls les faits énumérés à l'article 99-2 constituent des infractions pénales.
>
> **3.** Est passible de l'amende civile prévue à l'article 99-1, § 4, toute personne qui entrave ou tente d'entraver un signalement, exerce des représailles, intente une procédure abusive contre un lanceur d'alerte ou méconnaît l'obligation de confidentialité de l'article 12. L'est également l'auteur d'un signalement sciemment faux, qui répare en outre le dommage causé.

*Les § 2 et 4 sont inchangés.*

### Amendement n° 3 — Nouvel article 99-1 « Amendes administratives et civiles »

> **1.** L'autorité administrative compétente peut, sur le rapport d'un agent de contrôle de l'inspection du travail, prononcer à l'encontre de l'employeur une amende administrative en cas de manquement aux articles 2, 6 à 10, 12, 16, 19 § 2, 20, 22 à 25, 27 à 32, 35, 36, 38 à 46, 48 à 50, 55 à 59, 72, 73, 77 à 84, 86 et 90.
>
> **2.** Le montant maximal de l'amende est de 4 000 euros par salarié concerné, et de 10 000 euros par salarié concerné pour les manquements aux articles 7, 9, 10 et 12. Il est doublé en cas de nouveau manquement de même nature dans un délai de deux ans. Pour les manquements qui ne concernent pas des salariés déterminés, le maximum est de 50 000 euros.
>
> **3.** Pour fixer le montant, l'autorité tient compte des circonstances et de la gravité du manquement, du comportement de son auteur, notamment sa bonne foi, ainsi que de ses ressources et de ses charges. Elle informe préalablement l'intéressé, par écrit, du manquement retenu et de la sanction envisagée, et l'invite à présenter ses observations dans un délai de quinze jours. L'action se prescrit par deux ans à compter du manquement. La décision, motivée, est susceptible d'un recours de pleine juridiction devant le juge administratif.
>
> **4.** Lorsqu'une disposition du présent code prévoit une amende civile, celle-ci est prononcée par le juge judiciaire saisi du litige, à la demande d'une partie ou du ministère public. Son montant ne peut excéder 60 000 euros pour une personne physique et 300 000 euros pour une personne morale.
>
> **5.** Lorsqu'un même manquement est susceptible de plusieurs sanctions, le montant global prononcé ne peut dépasser le montant le plus élevé de l'une des sanctions encourues.

### Amendement n° 4 — Nouvel article 99-2 « Infractions pénales »

> **1.** Le travail forcé est réprimé dans les conditions des articles 225-4-1, 225-14-1 et 225-14-2 du code pénal.
>
> **2.** Est puni de trois ans d'emprisonnement et de 45 000 euros d'amende le travail dissimulé. Constitue un travail dissimulé :
> - le fait de se soustraire intentionnellement à la déclaration préalable à l'embauche d'un salarié ou à la déclaration des salaires et cotisations aux organismes de recouvrement ;
> - le fait d'exercer une activité à but lucratif en se soustrayant intentionnellement aux obligations d'immatriculation.
>
> **3.** Est puni de cinq ans d'emprisonnement et de 15 000 euros d'amende, appliquée autant de fois qu'il y a d'étrangers concernés, l'emploi intentionnel d'un ressortissant de pays tiers en séjour irrégulier dans l'une des circonstances énumérées à l'article 9 de la directive 2009/52/CE.
>
> **4.** Les manquements délibérés ayant directement exposé un salarié à un danger mortel ou ayant porté gravement atteinte à son intégrité physique sont réprimés conformément aux articles 221-6, 222-19, 222-20 et 223-1 du code pénal.
>
> **5.** Les personnes morales encourent, dans les conditions de l'article 121-2 du code pénal, l'amende prévue à l'article 131-38 de ce code ainsi que les peines d'exclusion prévues à l'article 99, § 4.

### Amendement n° 5 — Article 101, § 2 (phrase ajoutée)

> Toutefois, la seule constatation d'une discrimination, d'un harcèlement, d'une inégalité de rémunération ou de représailles au sens des articles 7 à 13 ouvre droit à la réparation du préjudice moral. La réparation de ces atteintes est intégrale et ne peut être limitée par un plafond fixé à l'avance.

### Amendement n° 6 — Article 102, § 3 (rédaction nouvelle)

> **3.** Aucune peine privée ni aucun dommage et intérêt punitif ne peut être prononcé, sans préjudice des amendes prévues à l'article 99-1 et de la réparation intégrale prévue à l'article 101, § 2.

### Amendement n° 7 — Nouvel article 103-1 « Valeurs de référence pour les autres législations »

> **1.** Pour l'application des dispositions législatives et réglementaires autres que celles du présent code qui se réfèrent au salaire minimum de croissance ou à la durée légale du travail, il est substitué :
> - au salaire minimum de croissance, une valeur horaire de référence égale à son montant en vigueur à la veille de l'entrée en vigueur du présent code, revalorisée le 1er janvier de chaque année selon l'évolution de l'indice des prix à la consommation hors tabac ;
> - à la durée légale du travail, une durée de référence de trente-cinq heures par semaine et de mille six cent sept heures par an.
>
> **2.** Ces valeurs ne servent qu'au calcul des prestations, cotisations, exonérations, aides et seuils prévus par ces autres législations. Elles ne créent aucune obligation de rémunération minimale ni de durée du travail dans les relations entre employeurs et salariés.
>
> **3.** Un décret en Conseil d'État, publié avant l'entrée en vigueur du présent code, établit la table de concordance des dispositions concernées.

### Amendement n° 8 (R-12) — Article 76 (phrase ajoutée)

> Par exception, l'action en nullité fondée sur l'article 66, a), lorsqu'elle se rattache à l'égalité de rémunération, est soumise à l'article 60, § 2 et 3.

---

## 3. Bilan

**Volumétrie.** On passe de **103 articles** (et non 50) en V3.3 à **106 articles** en V4.0 : trois créations (99-1, 99-2, 103-1). Six articles sont modifiés ponctuellement : 3, 76, 99, 101, 102 et, par la liste, le statut du 19 § 2. Aucune obligation documentaire, aucune instance et aucune négociation nouvelle n'est créée.

**Gain de robustesse.**
- **T-01 neutralisé.** Le caractère impératif repose désormais sur une norme textuelle unique et vérifiable. L'argument « tout est supplétif » tombe. La réserve de faveur sécurise la compatibilité avec les clauses « dispositions plus favorables » de chaque directive.
- **T-02 neutralisé.** Le régime de sanctions est désormais légal (maxima, autorité, contradictoire, recours, non-cumul) et dissuasif. La réparation est conforme à *Von Colson*. La carence de transposition sur au moins 8 directives disparaît, ainsi que l'abrogation accidentelle des incriminations de travail dissimulé et d'emploi d'étrangers sans titre.
- **T-03 neutralisé sur sa partie lisible.** La sécurité sociale, la fiscalité et l'apprentissage continuent de fonctionner au lendemain de l'entrée en vigueur, sans que le SMIC soit rétabli dans la relation de travail.

**Verdict honnête.** Les deux failles transversales qui rendaient la V3.3 *inapplicable* sont colmatées. Sans ces amendements, le code n'aurait pas survécu à un premier contrôle a priori ni à une mise en demeure de la Commission.

La V4.0 reste cependant exposée sur des points de **choix politique**, et non de malfaçon :
- R-01 : le plafond de 6 mois face à la convention OIT n° 158 reste le risque contentieux le plus probable devant le juge judiciaire ;
- R-02 : la Charte sociale européenne ;
- R-03 : la convention OIT n° 190 ;
- R-04 : le référendum dans les entreprises de 50 salariés et plus ;
- R-12 résiduel : le délai de 6 mois reste court au regard du principe d'effectivité pour les autres nullités.

Je recommande la transmission de la suite du lot Red Team (T-03 complet et au-delà) avant tout gel de la V4.0.
