# Audit Red Team / Blue Team — Code pénitentiaire minimal

- **Articles actuels** : 50 (remplace 1,786 art. LEGI)
- **Coût API réel** : **$0.3096** (RT `$0.0543` · BT `$0.2553`)

---
## Passe 1 — Red Team 4 chapeaux

**PASSE 1 – AUDIT RED TEAM : 6 TICKETS PRIORISÉS**

**T-01 | CC | CRITIQUE | Art. 33 (et 28, 27)**
**Faille :** L'appel du procureur dans les 24 h suspend *de plein droit* toute libération ou aménagement jusqu'à la décision de la cour d'appel, sans délai de jugement ni plafond de maintien en détention. Une personne dont la libération a été ordonnée par un juge reste incarcérée sans titre pendant une durée indéterminée. L'article 28 conditionne en outre toute libération conditionnelle à un « projet vérifié d'emploi » (condition non prévue par la loi, discriminatoire pour les malades, âgés, inaptes) et à l'« évaluation de dangerosité » sans en fixer ni l'autorité ni le contenu.
**Base :** Art. 66 Const. (autorité judiciaire, gardienne de la liberté individuelle) ; Art. 9 DDHC (rigueur non nécessaire) ; art. 5 §1 et §4 CEDH (délai bref de contrôle) ; CC 2019-778 DC (nécessité et proportionnalité) ; l'art. 148-1-1 CPP et l'appel suspensif du parquet ont déjà été encadrés par des délais stricts (par ex. 5 jours).

**T-02 | CC | CRITIQUE | Art. 20, 29, 11, 40, 6, 7**
**Faille :** (a) Art. 20 : le refus de TIG entraîne « immédiatement » l'incarcération pour toute la durée d'emprisonnement fixée. Cela supprime l'intervention du JAP, le contradictoire et le caractère contradictoire de la révocation (le TIG exige le consentement du prévenu, art. 131-8 C. pén.). (b) Art. 29 : l'incarcération « immédiate » sur arrachement du bracelet est automatique, sans débat. (c) Art. 11, 40, 6 : sanctions « automatiques » et « maximales » prévues sans qu'une procédure disciplinaire contradictoire soit prévue (retrait de permission et peine disciplinaire sans appréciation individuelle). (d) Art. 7 : « librement » pour fouilles, sans encadrement (fouilles intégrales).
**Base :** Art. 8 DDHC (individualisation, nécessité des peines, CC 2005-520 DC) ; Art. 16 DDHC (droits de la défense, recours) ; CC 2009-593 DC et 2009-593 (art. 24 loi pénitentiaire : fouilles nécessaires, proportionnées, subsidiaires) ; art. 6 et 3 CEDH ; art. L. 4 et suivants du CPP (compétence du JAP) ; Art. 34 Const. (incompétence négative sur la procédure disciplinaire).

**T-03 | COM | HAUTE | Art. 13, 34, 44**
**Faille :** Le transfèrement « systématique » des détenus étrangers contredit la décision-cadre 2008/909/JAI, qui prévoit un mécanisme fondé sur la décision de l'État d'émission, la transmission et la *reconnaissance par l'État d'exécution* (motifs de refus, art. 9), sans consentement du condamné dans certains cas seulement (art. 6). La reconduite « immédiate » dès la levée d'écrou ignore la directive 2008/115/CE (retour : décision individuelle, délai de départ volontaire, recours effectif, non-refoulement, art. 3 CEDH et art. 19 Charte UE). L'art. 44 (« aucun acte réglementaire ne peut freiner ») est inopérant : le frein tient à l'État tiers et aux garanties, non au règlement. La mention des États tiers (« accords bilatéraux ») est vide, sans effectivité.
**Base :** DC 2008/909/JAI art. 4, 6, 9 ; directive 2008/115/CE art. 7, 12, 13 ; Charte UE art. 19 ; art. 3 CEDH (Soering) ; art. 55 Const. (primauté des traités).

**T-04 | COM | HAUTE | Art. 5, 6, 7, 10, 23, 36**
**Faille :** (a) Art. 5 : l'enregistrement « intégral » des parloirs et le filtrage « systématique » des courriers impliquent des traitements de données personnelles sans base légale précise ni durée de conservation. La directive (UE) 2016/680 (« police-justice ») et la loi du 6 janvier 1978 (titre III) exigent finalité, proportionnalité, durée, droits des personnes. (b) Art. 36 : le portail unique « police-justice-prison » est une interconnexion massive de fichiers sans cadre (AIPD, CNIL, interopérabilité, accès). (c) Art. 10 : visioconférence imposée pour audiences et prolongations, sans consentement ni garanties de confidentialité avec l'avocat. (d) Art. 23 : confidentialité « en toutes circonstances » contredite par l'enregistrement (art. 5) et les brouilleurs (art. 6) sans régime de protection technique. Absence de transposition de la directive 2013/48/UE (accès à l'avocat) et de la directive 2012/13/UE (information).
**Base :** Directive (UE) 2016/680 art. 4, 5, 8 ; directive 2013/48/UE art. 4 ; art. 8 CEDH ; art. 7 et 8 Charte UE ; CC 2020-872 QPC et CC 2021-911/912 QPC (visioconférence sans consentement censurée).

**T-05 | AVO | HAUTE | Art. 15, 16, 19, 12, 17, 21**
**Faille :** (a) Art. 15 : obligation de travailler sans statut. Le travail sous obligation, rémunéré sous le SMIC, n'a ni contrat ni droits sociaux (le contrat de travail est pourtant rétabli depuis 2022). L'art. 15 est silencieux sur la sanction du refus, et l'invocation de l'art. 4 §3 a) CEDH exige une relation avec la détention régulière. (b) Art. 16 et 19 : prélèvement « automatique » sur toute somme, sans plafond, sans insaisissabilité minimale définie (« minimum d'hygiène » est indéterminé), sans procédure ni recours (atteinte au droit de propriété, aux dons familiaux, aux fonds destinés à la défense). Concurrence mal ordonnée entre victimes, pécule et frais. (c) Art. 12 et 17 : délégation et « ouverture libre » des ateliers sans mise en concurrence ni règles de publicité (marchés publics, concessions, dir. 2014/23/UE et 2014/24/UE) ; le « contrat simplifié » est contraire aux règles de commande publique. (d) Art. 21 : « troubles dangereux » est notion psychiatrique vague. L'hospitalisation sans consentement relève de l'autorité judiciaire et du juge des libertés.
**Base :** Art. 2 et 17 DDHC (propriété) ; art. 34 Const. ; CC 2013-320/321 QPC (travail pénitentiaire, droits sociaux) ; CC 2015-485 QPC (absence de contrat de travail) ; dir. 2014/24/UE ; art. 6 CEDH (art. 1 P1).

**T-06 | TERRAIN | HAUTE | Art. 1, 3, 4, 8, 9, 43, 47, 49, 50**
**Faille :** (a) Art. 49 : l'abrogation de 1 786 articles sans table de concordance supprime des pans entiers indispensables, tels que le statut des personnels, les procédures d'écrou, la discipline, les droits des détenus, les voies de recours, l'outre-mer et les dispositions réglementaires (R. et D.). Les textes restent sans base législative. (b) Art. 43 : seule la réduction de peine est protégée. Rien n'est dit pour les permissions (art. 11), la libération conditionnelle (art. 28), les périodes de sûreté ou les régimes plus sévères appliqués aux condamnés en cours, ce qui expose à la rétroactivité *in pejus* et à l'insécurité juridique. (c) Art. 8, 3, 4, 5 : l'encellulement individuel n'est qu'une règle de « construction », alors que l'actuel art. 100 de la loi pénitentiaire prévoit un moratoire. Ni la fin de ce moratoire, ni la sanction des dépassements d'occupation (régulation carcérale), ni la définition des « courtes peines » ou de la durée maximale dans les centres dédiés n'existent. Les séparations de l'art. 4 (prévenus, condamnés, multirécidivistes, isolés totalement) sont irréalisables et sans calendrier. (d) Art. 47 : renvoi à des codes « minimaux » qui n'existent pas dans l'ordre juridique (renvoi à une norme inexistante). (e) Art. 50 : six mois d'entrée en vigueur sans mesures transitoires pour 80 000 détenus, ni décrets d'application. (f) Art. 9 : l'armement des agents et l'anonymisation dans les procédures heurtent le contradictoire sans cadre.
**Base :** Art. 34 Const. (incompétence négative) ; objectif de valeur constitutionnelle d'intelligibilité et d'accessibilité de la loi (CC 99-421 DC) ; Art. 8 DDHC ; art. 7 CEDH ; art. 6 CEDH (anonymat des agents et témoins, Doorson).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Blue Team rédacteur législatif

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécrire les art. 28 et 33 | L'appel suspensif sans délai de jugement crée une détention sans titre (art. 66 C., art. 5 § 4 CEDH). Le seul « projet d'emploi » exclut les malades et les inaptes, ce qui pose un problème d'égalité et de nécessité. |
| **T-02** | **ACCEPTER** | Réécrire les art. 6, 7, 20, 29 et 40, et créer l'art. 7-1 | Les révocations et sanctions automatiques, sans juge ni contradictoire, méconnaissent les art. 8 et 16 DDHC. Les fouilles « libres » contredisent la jurisprudence constitutionnelle et européenne (nécessité, proportionnalité, subsidiarité). L'art. 11 est maintenu : l'exclusion des permissions pendant la période de sûreté existe déjà en droit positif. |
| **T-03** | **ACCEPTER** | Réécrire l'art. 13 en y fusionnant les art. 34 et 44, puis abroger l'art. 44 | Un transfèrement « systématique » et une reconduite « immédiate » sont incompatibles avec la DC 2008/909 (art. 4, 6, 9), la directive 2008/115 et l'art. 19 de la Charte. L'art. 44 est normativement vide. |
| **T-04** | **ACCEPTER (partiel)** | Réécrire les art. 5 (dernière phrase), 10 et 36, et compléter l'art. 23 | Les traitements de données sont sans encadrement (dir. 2016/680, loi 1978 titre III) et la visioconférence est imposée sans consentement (CC 2020-872 QPC, 2021-911/919 QPC). **Rejeté :** la « transposition » des directives 2013/48 et 2012/13, déjà assurée par le CPP (surtransposition). |
| **T-05** | **ACCEPTER (partiel)** | Réécrire les art. 15, 17, 19 et 21, et ajuster l'art. 12 | Le travail obligatoire au profit d'entreprises privées sans consentement est prohibé (Conv. OIT n° 29, art. 2 § 2 c, et art. 4 CEDH). La saisie sans plafond ni recours méconnaît les art. 2 et 17 DDHC. Le « contrat simplifié » enfreint les directives 2014/23 et 2014/24. L'hospitalisation sans consentement doit être placée sous contrôle du JLD. **Rejeté :** le statut social complet, l'absence de contrat n'étant pas inconstitutionnelle (CC 2013-320/321 QPC). |
| **T-06** | **ACCEPTER (a, b, d, e, f) / RISQUE (c)** | Réécrire les art. 3, 9, 43, 47, 49 et 50 | L'abrogation en bloc crée un vide législatif (incompétence négative, OVC d'intelligibilité). L'art. 43 laisse une rétroactivité *in pejus*. L'art. 47 renvoie à des normes inexistantes. L'anonymisation n'a pas de soupape pour les droits de la défense. **Rejeté :** l'encadrement de l'armement, qui relève du réglementaire. **(c)** est traité comme risque résiduel (RISK-PENIT-04). |

## 2. Texte normatif prêt à insérer

### Article 3 (modifié)
Des centres de détention pour courtes peines, à discipline stricte, assurent l'incarcération immédiate et effective des condamnés à une ou plusieurs peines d'emprisonnement ferme dont le total n'excède pas deux ans.

### Article 5 (dernière phrase ajoutée)
Le placement, d'une durée maximale d'un an renouvelable, est décidé par décision motivée au regard du risque individuel. Il est susceptible de recours devant le juge. Les enregistrements et données de correspondance sont conservés au plus six mois, sauf procédure judiciaire, dans les conditions du titre III de la loi n° 78-17 du 6 janvier 1978.

### Article 6, seconde phrase (modifiée)
La détention d'un téléphone ou de stupéfiants en cellule fait l'objet de poursuites disciplinaires dans les conditions de l'article 7-1, sans préjudice des poursuites pénales, et peut justifier le retrait des permissions accordées.

### Article 7 (modifié)
Les surveillants procèdent aux fouilles de cellules, contrôles et palpations nécessaires à la sécurité. Les fouilles intégrales sont justifiées par la présomption d'une infraction ou par les risques que le comportement du détenu fait courir. Elles ne sont réalisées qu'en cas d'insuffisance des moyens de détection électronique. Toute agression contre un agent ou un codétenu peut entraîner un placement préventif en quartier disciplinaire, dans les conditions de l'article 7-1, et donne lieu à poursuite pénale prioritaire.

### Article 7-1 (nouveau) — Procédure disciplinaire
Aucune sanction disciplinaire ne peut être prononcée sans que le détenu ait été informé des faits reprochés et mis en mesure de présenter ses observations, assisté s'il le souhaite d'un avocat, devant une commission présidée par le chef d'établissement. Le placement préventif en quartier disciplinaire ne peut excéder deux jours ouvrables. La sanction de cellule disciplinaire ne peut excéder trente jours. Les sanctions sont proportionnées à la gravité des faits et à la personnalité de leur auteur, et susceptibles de recours devant le juge administratif. Un décret en Conseil d'État fixe la liste des fautes et des sanctions.

### Article 9 (complété)
… L'anonymisation est autorisée par le procureur de la République lorsque la révélation de l'identité met en danger l'agent ou ses proches. La juridiction saisie peut ordonner la communication de l'identité lorsqu'elle est indispensable à l'exercice des droits de la défense.

### Article 10 (modifié)
Les consultations médicales courantes et les audiences des détenus à haut risque peuvent se tenir par visioconférence sécurisée garantissant la confidentialité des échanges avec l'avocat. Lorsqu'il s'agit de statuer sur le placement ou le maintien en détention, ou sur le fond, le recours à la visioconférence requiert l'accord de l'intéressé, sauf risque grave de trouble à l'ordre public ou d'évasion constaté par décision motivée.

### Article 13 (modifié, absorbant les art. 34 et 44)
L'État engage, pour tout condamné ressortissant d'un État membre de l'Union européenne, la procédure de transfèrement prévue par la décision-cadre 2008/909/JAI du 27 novembre 2008, sous réserve des motifs de refus qu'elle prévoit. Il l'engage pour les ressortissants d'États tiers en application des conventions internationales.

Pour tout détenu étranger faisant l'objet d'une interdiction du territoire ou d'une décision de retour, l'identification consulaire est engagée six mois avant la fin de peine. L'éloignement est exécuté dès la levée d'écrou dans le respect de la directive 2008/115/CE, des voies de recours prévues par la loi et de l'interdiction d'éloigner vers un État où l'intéressé encourt un risque réel de traitements contraires à l'article 3 de la Convention européenne des droits de l'homme.

### Article 15 (modifié)
Conformément à l'article 4, paragraphe 3, a), de la Convention européenne des droits de l'homme, tout détenu condamné valide est tenu, sauf motif médical, de travailler au service général de l'établissement ou de suivre une formation professionnelle qualifiante. Le travail pour le compte d'une entreprise privée requiert l'accord du détenu. Le travail est exercé dans le cadre du contrat d'emploi pénitentiaire, selon une rémunération horaire plancher fixée par décret. Le refus injustifié est pris en compte pour l'octroi des réductions de peine et de la libération conditionnelle.

### Article 17 (modifié)
Toute entreprise peut implanter un atelier de production au sein d'un établissement pénitentiaire par convention conclue dans le respect du code de la commande publique.

L'article 12 est complété en conséquence : « … sur contrats de performance conclus conformément au code de la commande publique ».

### Article 19 (modifié)
Les sommes versées sur le compte nominatif d'un détenu sont affectées à l'indemnisation des parties civiles dans la limite d'une fraction fixée par décret en Conseil d'État. Une part insaisissable garantit l'hygiène, la correspondance et les frais de défense. Le détenu est informé de chaque prélèvement et peut le contester devant le juge de l'application des peines.

### Article 20, seconde phrase (modifiée)
En cas d'inexécution injustifiée, le juge de l'application des peines, après débat contradictoire, peut ordonner la mise à exécution de tout ou partie de l'emprisonnement fixé par la juridiction.

### Article 21, seconde phrase (modifiée)
Les détenus dont les troubles mentaux rendent impossible leur consentement et compromettent la sûreté des personnes sont hospitalisés en unité sécurisée dans les conditions du code de la santé publique, sous le contrôle du juge des libertés et de la détention.

### Article 23 (complété)
… L'administration met à disposition des locaux et lignes non soumis à l'enregistrement ni au brouillage pour ces échanges.

### Article 28 (modifié)
Aucune libération anticipée n'est automatique. La libération conditionnelle ne peut être accordée par la juridiction de l'application des peines qu'après exécution de la période de sûreté, après une évaluation de la dangerosité comportant une expertise lorsque la loi la prévoit, et au vu d'un projet sérieux d'insertion (emploi, formation, soins ou hébergement).

### Article 29, seconde phrase (modifiée)
Tout arrachement ou manquement grave permet au juge de l'application des peines d'ordonner l'incarcération provisoire du condamné. Le débat contradictoire sur la révocation se tient dans un délai de quinze jours, faute de quoi l'intéressé est remis sous surveillance électronique.

### Article 33 (modifié)
L'appel formé par le procureur de la République dans les vingt-quatre heures de la notification d'une décision de libération anticipée ou d'aménagement de peine en suspend l'exécution. La chambre de l'application des peines statue dans un délai de quinze jours. À défaut, la décision de première instance est exécutée.

### Article 36 (complété)
… Ce traitement est créé par décret en Conseil d'État pris après avis motivé et publié de la Commission nationale de l'informatique et des libertés. Ce décret fixe les finalités, les catégories de données, les durées de conservation, les personnes habilitées à y accéder et les droits des personnes concernées, conformément au titre III de la loi n° 78-17 du 6 janvier 1978.

### Article 40 (modifié)
Toute publication sur un réseau social réalisée depuis un établissement pénitentiaire constitue une faute disciplinaire de premier degré, sanctionnée dans les conditions de l'article 7-1, sans préjudice des poursuites pénales.

### Article 43 (modifié)
Les dispositions des articles 11, 27 et 28, ainsi que toute disposition aggravant le régime des réductions de peine, des permissions de sortir, de la libération conditionnelle ou des périodes de sûreté, ne s'appliquent qu'aux condamnations pour des infractions commises après l'entrée en vigueur du présent code. Les mesures de sécurité et d'organisation s'appliquent immédiatement.

### Article 44
Abrogé (son contenu est absorbé par l'article 13).

### Article 47 (modifié)
Le présent code s'applique sans préjudice des dispositions du code pénal et du code de procédure pénale relatives à l'exécution et à l'application des peines.

### Article 49 (modifié)
Les dispositions de la partie législative du code pénitentiaire contraires au présent code sont abrogées. Leur liste figure dans une table de concordance annexée. Les dispositions non abrogées relatives au statut des personnels, à l'écrou, aux droits des personnes détenues, aux voies de recours et à l'outre-mer demeurent en vigueur. Les dispositions réglementaires restent applicables jusqu'à leur modification, en tant qu'elles ne sont pas contraires au présent code.

### Article 50 (modifié)
Le présent code entre en vigueur six mois après sa promulgation, sous réserve de l'article 43. Les décrets en Conseil d'État prévus aux articles 7-1, 15, 19 et 36 sont publiés avant cette date.

### Nouveau risque résiduel à documenter

**RISK-PENIT-04 (T-06 c)**
- **Source :** art. 3 CEDH (J.M.B. c. France) et loi pénitentiaire 2009, art. 100 (moratoire de l'encellulement individuel).
- **Risque :** l'encellulement individuel reste une règle de construction, non un droit opposable. Les séparations prévues par l'article 4 dépendent des capacités disponibles.
- **Option :** le recours de l'article 35 et le contrôle de l'article 14 jouent le rôle de soupape. La trajectoire des articles 2, 41 et 42 est publiée en open data (article 38). Aucun mécanisme de régulation carcérale automatique n'est retenu, par choix politique assumé.

## 3. Verdict

**50 articles actuels → 50 articles V2** : suppression de l'article 44 et création de l'article 7-1 ; 22 articles amendés.

Les **6 failles critiques ou hautes** sont neutralisées : détention sans titre, automatismes sans juge, contrariétés avec le droit de l'Union (transfèrement, retour, données, commande publique), travail forcé au profit du privé, rétroactivité et vide législatif. Une seule faille demeure en risque assumé (RISK-PENIT-04).
