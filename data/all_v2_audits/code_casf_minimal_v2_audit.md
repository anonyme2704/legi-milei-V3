# Audit Red Team / Blue Team — Code de l'action sociale et des familles minimal

- **Articles actuels** : 55 (remplace 3,660 art. LEGI)
- **Coût API réel** : **$0.3270** (RT `$0.0667` · BT `$0.2603`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM – PASSE 1 : 6 tickets priorisés**

**T-01 | CC | CRITIQUE | Art. 54 (+ 2, 11, 22, 37, 42, 43, 50, 55)**
Faille : l'abrogation sèche des 3 660 articles supprime sans remplacement des garanties relevant de l'art. 34 C (principes fondamentaux de la sécurité sociale, de l'aide sociale, libre administration des collectivités). Elle emporte l'abrogation d'obligations de valeur législative qui n'ont pas d'équivalent dans le code minimal (droit d'accès aux dossiers, secret professionnel, statuts des établissements, voies de recours spécifiques, régimes d'aide sociale légale départementale). Elle crée une incompétence négative (art. 34 C) et des régressions sans garanties légales équivalentes. Aucune clause de sauvegarde de l'ordre public social ni table de concordance. Les dispositions de renvoi dans d'autres codes (CSS, CGCT, Code de la santé publique, Code de l'éducation, CESEDA) deviennent orphelines.
Base : art. 34 C ; CC 2004-500 DC (incompétence négative) ; CC 2005-512 DC ; objectif d'intelligibilité et d'accessibilité de la loi (art. 4, 5, 6, 16 DDHC) ; exigence de codification à droit constant (L. 2000-321).

**T-02 | COM | CRITIQUE | Art. 6, 8, 51**
Faille : (i) L'art. 6 conditionne l'ASU à 3 ans de résidence ou 12 mois d'activité sans distinguer les citoyens de l'Union. Or les travailleurs migrants, les personnes conservant ce statut et les membres de famille relèvent du principe d'égalité de traitement (art. 24 §1 dir. 2004/38, art. 4 et 7 §2 règl. 492/2011, règl. 883/2004 art. 4 et 70 pour les prestations spéciales en espèces non contributives). L'exportabilité et la coordination sont ignorées. Le critère de « résidence effective » est indirectement discriminatoire. Ces textes priment (art. 88-1 C). (ii) L'art. 8 impose un compte SEPA et la résidence « effective » : risque de discrimination indirecte et d'entrave à la libre circulation (art. 45 TFUE), plus RGPD (interconnexions massives sans base légale précise, art. 6 et 35 RGPD, minimisation). (iii) L'art. 6 invoque l'art. 11 §4 dir. 2003/109 pour les résidents de longue durée en le citant comme une faculté de limiter aux « prestations essentielles » : l'ASU, qui regroupe RSA/APL, doit être qualifiée prestation essentielle ; la CJUE (C-571/10 Kamberaj) l'interprète strictement. Les réfugiés et bénéficiaires de protection subsidiaire (dir. 2011/95, art. 29 : même protection sociale que les nationaux) ne sont pas exemptés : la condition de 3 ans leur est inopposable.
Base : art. 18, 45 TFUE ; dir. 2004/38 art. 24 ; dir. 2003/109 art. 11 ; dir. 2011/95 art. 29 ; règl. 883/2004 ; CJUE C-571/10 Kamberaj, C-333/13 Dano, C-709/20 CG.

**T-03 | CC | HAUTE | Art. 4, 5, 3**
Faille : (i) Art. 4 : notions de « refus répété et injustifié », « suspension progressive », « solution de garde » non définies : renvoi au pouvoir réglementaire d'éléments touchant à la privation de moyens d'existence, donc incompétence négative. Aucune procédure contradictoire ni garantie de plancher de subsistance (art. 11 Préambule 1946, art. 16 DDHC). Un sanctionné sans ressources, y compris avec enfants, peut tomber à zéro. (ii) Les 15-20 heures sont incompatibles avec l'art. 5 : l'« absence d'effet de seuil » est contredite par la sanction de suspension et le plafonnement (art. 3), qui créent des seuils. Le plafond à 70 % du SMIC est de nature à rompre l'égalité entre foyers (art. 6 DDHC) car il ignore les loyers (APL fusionnées) et l'outre-mer. (iii) L'obligation d'activité « mission d'intérêt général » gratuite : risque travail forcé (art. 4 CEDH, Conv. OIT 29), requalification en contrat de travail, absence de cadre de protection (Code du travail, assurance AT/MP).
Base : Préambule 1946 al. 11 ; art. 34 C ; CC 2003-487 DC, CC 2011-137 QPC ; CC 2018-769 DC ; art. 4 CEDH.

**T-04 | AVO | HAUTE | Art. 14, 16, 30, 32, 33, 34, 53**
Faille : (i) Passage à la déclaration sans régime de sanction : pas de sanction explicite d'exercice sans déclaration ni de fausse déclaration, pas de délai ni de pouvoir de suspension précis, pas de mécanisme de conformité préalable des locaux. L'art. 32 prévoit la « suspension immédiate » sans voie de recours ni procédure contradictoire d'urgence (art. 16 DDHC, art. L.521-1 CJA). Dérive d'un contrôle a priori vers un contrôle a posteriori sans moyens de contrôle (aucun financement des inspections prévu à l'art. 47). (ii) L'art. 53 dépénalise les manquements « formels » sans définition : contournement par les exploitants ; peine pénale réservée à la « fraude organisée », notion non définie, violation du principe de légalité des délits et peines (art. 8 DDHC). (iii) L'art. 33 exclut du contrôle les habitats « ne fournissant pas de soins permanents » : requalification frauduleuse d'EHPAD déguisés pour échapper à la tarification et aux normes ; l'absence de critère de qualification invite à l'évasion réglementaire. (iv) La liberté tarifaire (art. 31) pour les EHPAD sans protection des résidents (hausses unilatérales de tarifs, contrats de séjour) laisse un vide de droit de la consommation.
Base : art. 8 et 16 DDHC ; art. 34 C ; CC 2010-604 DC (légalité des délits) ; CJA L.521-1 ; Code de la consommation.

**T-05 | COM | HAUTE | Art. 26, 27, 28, 34, 38, 51**
Faille : (i) L'art. 27 abroge l'Ad'AP et les obligations d'accessibilité des ERP existants : la dir. 2019/882 ne régit pas le bâti (art. 4 §4 renvoie à des exigences de ses annexes pour l'environnement bâti de services) ; mais l'art. 9 CIDPH, ratifiée par l'UE et la France, impose l'accessibilité et le principe de non-régression (CC 2005-516). La mention « verbatim » de l'art. 4 §5 est inexacte : l'exemption des microentreprises vise les services seulement (l'art. 4 §5 de la directive est sans portée sur les produits, art. 4 §5 exempte aussi les microentreprises de services mais non les fabricants). (ii) Dir. 2024/2841 : la carte européenne relève d'une transposition avant le 5 juin 2027, avec conditions d'attribution et recours à fixer ; l'art. 26 ne prévoit pas la procédure, la non-discrimination de nationalité ni le recours effectif. (iii) Dir. 2014/24 et 2014/23 : l'art. 9 (contrats de résultats avec mise en concurrence) et l'art. 38 omettent la distinction SIEG/marchés ; les subventions d'équilibre relèvent de la décision SIEG 2012/21/UE. La suppression de la tarification et l'ouverture sans quota sont à articuler avec la dir. 2006/123 (services). (iv) L'art. 51 interdit toute « surtransposition » mais fait obstacle aux exigences protectrices (RGPD, accueil des mineurs, dir. 2011/36 pour la traite) : une règle absolue impossible à manier.
Base : dir. 2019/882 art. 4 ; dir. 2024/2841 ; CIDPH art. 9 ; décision 2012/21/UE ; dir. 2014/24 ; CC 2005-516 (non-régression à titre de garantie).

**T-06 | TERRAIN | HAUTE | Art. 2, 7, 11, 19, 29, 41, 45, 48, 49, 55**
Faille : (i) Fusion RSA/ASS/APL/prime d'activité : les APL relèvent du Code de la construction et de l'habitation et de l'indexation sur les loyers ; l'ASS est un régime de l'assurance chômage (Code du travail) : fusion non coordonnée, perte de la logique contributive (ASS), arbitrages impossibles pour les locataires du parc social (réduction de loyer de solidarité, accessibilité). Le calcul sur le « revenu net fiscal » (N-2) est incompatible avec la réactivité du dispositif. Aucune définition du foyer, pas d'outre-mer, pas de Mayotte. (ii) Chaînes d'exécution : suppression du pouvoir des départements sur l'insertion (RSA), des CCAS (art. 11) sans prise en charge de la domiciliation (obligatoire pour accéder aux droits, CASF L.264-1) ni de l'instruction des dossiers, ce qui bloque l'accès au guichet numérique pour les sans domicile. (iii) Calendrier : l'art. 55 fait entrer en vigueur les libertés d'ouverture à 6 mois, mais l'ASU à 12-24 mois, tandis que l'art. 49 prévoit 24 mois : indétermination du régime transitoire, double régime et rupture de droits. L'art. 45 (jugement en 60 jours) est dépourvu de sanction et de moyens et déroge à la répartition des compétences (juridiction administrative pour les prestations, JEX/TJ pour le contentieux de la sécurité sociale, Pôle social) sans la fixer. (iv) La suppression de toute la gouvernance (CNLE, HCFEA, schémas, CPOM) prive les financeurs de leviers de pilotage, alors que l'art. 29 ne définit pas le mandataire ni le contrôle de l'usage du chèque autonomie (risque de détournement, abus de faiblesse).
Base : art. 34 C ; CCH L.351-1 s. ; CASF L.264-1 ; CSS L.142-1 ; CJA ; art. 72-2 C.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Arbitrage Blue Team (légistique)

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** (partiel) | Réécriture art. 54 ; nouvel **art. 56** (garanties législatives maintenues) | Une abrogation sèche crée une incompétence négative (art. 34 C) et rend orphelins les renvois d'autres codes. La table de concordance est publiée par décret, sans valeur normative propre. |
| **T-02** | **ACCEPTER** (partiel) | Réécriture art. 6 ; précision art. 8 | Infraction UE certaine pour les travailleurs UE, les réfugiés, les bénéficiaires de la protection subsidiaire et les résidents de longue durée. Le grief SEPA est **rejeté** : la règle est conforme à l'art. 9 du règl. 260/2012. |
| **T-03** | **ACCEPTER** (partiel) | Réécriture art. 3, 4 et 5 | Il manque une gradation légale, un contradictoire, un plancher enfants, un volet logement et une couverture AT/MP. Le grief de travail forcé est **écarté** sur le fond (CEDH, *Schuitemaker c. Pays-Bas*, 2010), mais la couverture AT/MP est ajoutée. |
| **T-04** | **ACCEPTER** (partiel) | Nouvel **art. 57** (régime déclaratif) ; précision art. 31, 32, 33 et 53 | Il n'existe ni incrimination ni procédure de suspension, ce qui méconnaît les art. 8 et 16 DDHC. Le grief sur le financement des inspections est **rejeté** : il relève de la loi de finances. |
| **T-05** | **ACCEPTER** (i-rédactionnel, ii, iii, iv) / **RISQUE** (Ad'AP) | Précision art. 26, 27, 38 et 51 | Corrections nécessaires : citation inexacte de l'art. 4 §5, procédure de la carte (dir. 2024/2841), régime SIEG, et rigidité de l'art. 51. Le principe de « non-régression » n'a pas de valeur constitutionnelle autonome : la question Ad'AP reste un risque politique et conventionnel (CIDPH) assumé. |
| **T-06** | **ACCEPTER** (partiel) | Précision art. 2, 11, 29, 45 et 55 | Failles réelles : base de ressources N-2, définition du foyer, outre-mer (art. 73 C), domiciliation, juge compétent non désigné, calendrier incohérent, mandataire non défini. Le grief sur l'ASS est **rejeté** : elle est financée par l'État et non contributive. Le grief sur la gouvernance (CNLE, CPOM) est **rejeté** : c'est de la bureaucratie. |

## 2. Texte normatif prêt à insérer

**Art. 2 (alinéa ajouté)**
« L'ASU est calculée sur les ressources mensuelles du foyer déclarées à la source au titre du trimestre précédent. Le foyer s'entend du demandeur, de son conjoint, partenaire lié par un pacte civil de solidarité ou concubin, et des enfants à charge au sens de l'article L. 512-3 du code de la sécurité sociale. L'ASU comporte une composante logement, modulée selon la zone géographique et le loyer réellement acquitté, qui se substitue aux aides personnelles au logement ; la réduction de loyer de solidarité est maintenue. Les adaptations aux collectivités régies par l'article 73 de la Constitution, dont Mayotte, sont fixées par décret en Conseil d'État. »

**Art. 3 (rédaction)**
« Pour tout foyer composé d'adultes valides sans revenu d'activité, le montant de l'ASU, hors composante logement, est plafonné à 70 % du salaire minimum net mensuel, majoré pour chaque enfant à charge selon un barème dégressif fixé par la loi de finances. »

**Art. 4 (alinéas ajoutés)**
« L'activité est fixée dans un contrat d'engagement conclu avec le bénéficiaire et adapté à sa situation. Les missions d'intérêt général ouvrent droit à la couverture accidents du travail et maladies professionnelles prévue à l'article L. 412-8 du code de la sécurité sociale.

Constitue un refus répété et injustifié le non-respect, à deux reprises au cours d'une période de six mois, d'un engagement du contrat, sans motif légitime. Après mise en demeure et recueil des observations de l'intéressé dans un délai de quinze jours, la suspension intervient par décision motivée :
- elle est de 30 % au premier manquement ;
- elle est de 50 % en cas de réitération ;
- elle est totale à partir du troisième manquement, pour une durée maximale de trois mois.

La suspension ne porte jamais sur la majoration pour enfant à charge ni sur la composante logement. Elle cesse dès la reprise des engagements. Est réputé sans solution de garde le parent isolé d'un enfant de moins de six ans auquel aucune place d'accueil n'a été proposée à moins de trente minutes de son domicile. »

**Art. 5 (fin de l'article ajoutée)**
« …sans aucun effet de seuil lié aux revenus d'activité, sous réserve des sanctions prévues à l'article 4. »

**Art. 6 (rédaction)**
« L'ASU est ouverte aux personnes résidant en France de manière stable et régulière.

Les ressortissants de pays tiers doivent justifier de trois ans de résidence régulière ou de douze mois d'activité professionnelle déclarée.

Sont dispensés de ces conditions :
1° les citoyens de l'Union, de l'Espace économique européen et de la Suisse ayant la qualité de travailleur salarié ou non salarié, ou conservant cette qualité, ainsi que les membres de leur famille, conformément à l'article 7 de la directive 2004/38/CE et à l'article 7 du règlement (UE) n° 492/2011 ;
2° les citoyens de l'Union titulaires d'un droit de séjour permanent ;
3° les bénéficiaires d'une protection internationale, conformément à l'article 29 de la directive 2011/95/UE ;
4° les résidents de longue durée au sens de la directive 2003/109/CE, l'ASU constituant une prestation essentielle au sens de son article 11.

Les autres citoyens de l'Union ne peuvent prétendre à l'ASU durant les trois premiers mois de séjour, ni lorsque leur séjour a pour seul objet l'obtention de l'assistance sociale, conformément à l'article 24 de la même directive.

L'ASU est une prestation spéciale en espèces à caractère non contributif inscrite à l'annexe X du règlement (CE) n° 883/2004 ; elle n'est pas exportable.

Le présent article est applicable sans préjudice de l'hébergement d'urgence et de la protection de l'enfance. »

**Art. 8 (alinéa ajouté)**
« Un décret en Conseil d'État, pris après avis de la Commission nationale de l'informatique et des libertés et d'une analyse d'impact au sens de l'article 35 du règlement (UE) 2016/679, fixe :
- les fichiers interconnectés ;
- les catégories de données traitées, limitées aux seules ressources, à la composition du foyer et à la résidence ;
- les durées de conservation.

Aucune décision défavorable ne peut être fondée exclusivement sur un traitement automatisé sans possibilité d'intervention humaine. »

**Art. 11 (alinéa ajouté)**
« Toute personne sans domicile stable a droit à une domiciliation. Celle-ci est assurée, dans chaque commune, par le centre d'action sociale ou, à défaut, par la commune ou par un organisme agréé par le préfet. Elle ouvre l'accès à l'ensemble des droits prévus par le présent code. »

**Art. 26 (alinéa ajouté)**
« Les cartes sont délivrées, sans condition de nationalité, aux personnes dont le handicap est reconnu en application de l'article 28. Tout refus est motivé et susceptible du recours prévu à l'article 45. Le présent article entre en vigueur au plus tard le 5 juin 2027. »

**Art. 27, deuxième phrase (rédaction)**
« Conformément à l'article 4, paragraphe 5, de la directive (UE) 2019/882, les microentreprises fournissant des services sont exemptées des exigences applicables à ces services ; cette exemption ne s'étend pas aux produits. »

**Art. 29 (alinéa ajouté)**
« Le mandataire est le tuteur ou le curateur désigné par le juge, ou une personne désignée par le bénéficiaire par mandat écrit révocable. Cette personne ne peut être le gestionnaire du service ou de l'établissement rémunéré. L'usage du chèque est justifié par des dépenses tracées sur le compte dédié ; tout usage étranger à son objet entraîne la récupération des sommes et peut être signalé au procureur de la République au titre de l'article 223-15-2 du code pénal. »

**Art. 31 (alinéa ajouté)**
« Le prix fixé au contrat de séjour ne peut être révisé en cours de contrat qu'une fois par an, dans la limite de l'indice de référence publié par arrêté, sauf avenant accepté par écrit par le résident ou son représentant. »

**Art. 32, seconde phrase (rédaction)**
« En cas de danger grave et immédiat pour la santé ou la sécurité des personnes accueillies, le préfet suspend l'exploitation par arrêté motivé pour une durée maximale de six mois. L'exploitant est entendu dans les huit jours suivant la suspension. L'arrêté peut faire l'objet du référé prévu à l'article L. 521-1 du code de justice administrative. »

**Art. 33 (alinéa ajouté)**
« Relève des articles 30 à 32 toute structure qui assure, directement ou par contrat conclu avec un prestataire lié, des soins infirmiers quotidiens ou une surveillance continue de nuit à plus de la moitié de ses résidents. »

**Art. 38 (alinéa ajouté)**
« Les compensations versées au titre d'obligations de service public sont octroyées conformément à la décision 2012/21/UE de la Commission ; les contrats de l'article 9 sont passés selon les règles du code de la commande publique applicables aux services sociaux. »

**Art. 45 (rédaction)**
« Les litiges relatifs à l'ASU et au chèque autonomie relèvent de la juridiction administrative. Les litiges relatifs aux droits liés au handicap relèvent du pôle social du tribunal judiciaire, conformément à l'article L. 142-1 du code de la sécurité sociale. La juridiction statue dans un délai de soixante jours ; à défaut, le requérant peut saisir le juge des référés, qui statue sans condition d'urgence sur le maintien provisoire des droits. »

**Art. 51 (fin de l'article ajoutée)**
« …sauf motif impérieux tenant à la sécurité des personnes, à la protection des mineurs et des majeurs vulnérables ou à la protection des données personnelles. »

**Art. 53 (alinéa ajouté)**
« Est purement formel le manquement à une obligation de déclaration, de publication ou de transmission qui n'affecte ni la sécurité, ni la santé, ni les droits des personnes accueillies. »

**Art. 54 (rédaction)**
« Sous réserve de l'article 56, les dispositions législatives du code de l'action sociale et des familles antérieur sont abrogées. Les références faites à ces dispositions par d'autres textes s'entendent des dispositions correspondantes du présent code. Une table de concordance est publiée par décret dans un délai de six mois. »

**Art. 55 (alinéa ajouté)**
« Les dispositions antérieures relatives au revenu de solidarité active, à l'allocation de solidarité spécifique, aux aides personnelles au logement, à la prime d'activité et à l'allocation personnalisée d'autonomie demeurent applicables à chaque bénéficiaire jusqu'à la date de sa bascule effective dans l'ASU ou dans le chèque autonomie. Cette bascule intervient au plus tard vingt-quatre mois après la promulgation. »

**Art. 56 (nouveau) — Garanties législatives maintenues**
« Demeurent en vigueur, jusqu'à leur codification dans le présent code, les dispositions législatives antérieures relatives :
1° au secret professionnel et à l'accès des personnes à leur dossier ;
2° aux droits des usagers des établissements et services, notamment à la personne de confiance et au contrat de séjour ;
3° à l'aide sociale légale départementale à l'hébergement, ainsi qu'à l'obligation alimentaire et aux recours en récupération ;
4° à la procédure d'assistance éducative et au recueil des informations préoccupantes ;
5° à la domiciliation. »

**Art. 57 (nouveau) — Régime déclaratif et sanctions**
« Les déclarations prévues aux articles 14, 16, 30 et 34 sont adressées à l'autorité administrative, qui peut s'y opposer par décision motivée dans un délai de deux mois ; l'activité ne peut débuter avant l'expiration de ce délai. Une visite de conformité des locaux est réalisée dans les six mois suivant l'ouverture.

Le fait d'exploiter sans déclaration, malgré une opposition ou en violation d'une suspension est puni de deux ans d'emprisonnement et de 30 000 euros d'amende. Le fait de souscrire une déclaration sciemment inexacte est puni d'un an d'emprisonnement et de 15 000 euros d'amende. »

## 3. Verdict

**55 articles actuels → 57 articles V2.**

Failles critiques neutralisées : 6 sur 6, à savoir l'incompétence négative, l'infraction UE (dir. 2004/38, 2011/95, 2003/109 et RGPD), l'absence de gradation des sanctions, la légalité des délits, la rupture inter-codes et l'incohérence du calendrier. Un seul risque résiduel est assumé : l'abrogation de l'Ad'AP au regard de la CIDPH.
