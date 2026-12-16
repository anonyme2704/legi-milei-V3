# Audit Red Team / Blue Team — Code de la recherche minimal

- **Articles actuels** : 45 (remplace 1,027 art. LEGI)
- **Coût API réel** : **$0.2980** (RT `$0.0504` · BT `$0.2476`)

---
## Passe 1 — Red Team 4 chapeaux

# PASSE 1 : AUDIT RED TEAM 4 CHAPEAUX (6 tickets priorisés)

**T-01 | CC | CRITIQUE | Art. 1, 3, 4, 7, 8, 44**
**Faille :** L'abrogation du HCERES (art. 8), l'autonomie illimitée des universités (art. 3, 4, 7) et la suppression de toute tutelle centrale portent atteinte à plusieurs garanties constitutionnelles. D'une part, l'indépendance des enseignants-chercheurs est un PFRLR (CC 84-128 DC, 93-322 DC), et leur recrutement et leur rémunération doivent offrir des garanties de collégialité et de statut. D'autre part, la suppression d'un organisme sans le remplacer, alors que l'évaluation est une condition d'exercice de la liberté académique, relève de l'incompétence négative. Le renvoi à des « indicateurs publics » non définis (art. 8) et la rémunération « sans plafond » (art. 4) laissent au pouvoir réglementaire ou aux établissements des garanties relevant de l'art. 34 C. Aucun cadre de compétence n'est fixé.
**Base :** Art. 34 C ; art. 6 DDHC (égal accès aux emplois publics) ; PFRLR d'indépendance des professeurs d'université ; CC 2010-20/21 QPC ; art. L. 952-2 C. éduc. (reprise nécessaire).

**T-02 | AVO | CRITIQUE | Art. 12, 41, 22, 27, 40**
**Faille :** L'art. 12 qualifie la falsification de « faute grave sanctionnée de manière transparente » sans en définir la procédure, l'autorité compétente, l'échelle des sanctions ni les voies de recours. L'art. 22 (secret défense, technologies duales) renvoie à des « mesures proportionnées » sans incrimination ni autorité désignée. L'art. 41 dépénalise « les manquements formels » sans lister les infractions concernées, ce qui rend la frontière avec les « violations graves » indéterminée. Or les 1 027 articles abrogés (art. 44) contenaient les régimes disciplinaires et répressifs. Résultat : vide de sanction et principe de légalité des délits et des peines (art. 8 DDHC) non respecté. De plus, le délai de jugement de 45 jours (art. 40) est inapplicable sans moyens ni sanction et pourrait être contourné ou invoqué comme un moyen d'irrégularité.
**Base :** Art. 8 DDHC ; art. 34 C ; CC 80-127 DC ; art. 413-9 s. C. pén. (secret de la défense nationale) ; principe de légalité des délits.

**T-03 | COM | CRITIQUE | Art. 5, 27, 29, 30, 39, 26, 28**
**Faille :** L'art. 39 interdit toute mesure « excédant le plancher » de l'Union, ce qui empêche notamment de transposer correctement les directives qui exigent des mesures nationales. Pour la directive 2010/63/UE (art. 27), la transposition suppose des autorités compétentes, un comité d'éthique, des inspections et des sanctions effectives (art. 36, 38, 60 de la directive), tous absents. Le délai de 40 jours ouvrables est une reprise partielle de l'art. 41 de la directive, laquelle prévoit aussi la suspension du délai. La directive (UE) 2016/801 (art. 5) impose des garanties (convention d'accueil agréée, art. 10 s. de la directive), alors que le code ouvre l'accueil à « un laboratoire public ou privé » sans agrément : transposition incomplète. L'art. 28 prétend créer une exception « impérative » TDM, mais l'art. 3 de la directive 2019/790 ne vise que les organismes de recherche et le patrimoine culturel, avec des garanties de sécurité (art. 3 §3), et il faut aussi viser l'art. 4 (opt-out). L'art. 30 (reconnaissance mutuelle des avis éthiques) va au-delà du règlement 536/2014 (évaluation coordonnée via CTIS) et fragilise la procédure de ce règlement. Un risque de manquement (art. 258 TFUE) en résulte, avec sanction pécuniaire (art. 260 TFUE).
**Base :** Dir. 2010/63/UE ; Dir. (UE) 2016/801 ; Dir. (UE) 2019/790 art. 3-4 ; Règl. (UE) 536/2014 ; art. 288 TFUE.

**T-04 | CC | HAUTE | Art. 15, 18, 14, 17**
**Faille :** L'art. 18 transfère « gratuitement et de plein droit » au chercheur les droits d'exploitation sur une invention après 12 mois d'inaction de l'établissement. Il s'agit d'un transfert de propriété d'une personne publique vers un particulier sans contrepartie, qui méconnaît le principe d'incessibilité des biens publics à vil prix (CC 86-207 DC, 2006-543 DC) et l'art. 17 DDHC en ce qui concerne la propriété des personnes publiques. L'art. 15 impose un taux plancher de 50 % sans que soit réglé le sort des financeurs tiers, des co-inventeurs ou des contrats existants. Le chercheur agent public peut ainsi capter une valeur issue de moyens publics. Un enjeu d'aides d'État s'y ajoute (art. 107 TFUE, hors RISK-REC-02, qui ne vise que les licences/CIR). Enfin, le sort de l'invention de service (L. 611-7 CPI) n'est pas articulé : l'art. 43 renvoie à un code PI « minimal » non établi.
**Base :** Art. 17 DDHC ; CC 86-207 DC ; art. L. 3112-1 CGPPP ; art. L. 611-7 CPI ; art. 107 TFUE.

**T-05 | AVO | HAUTE | Art. 19, 40, 2, 36, 38**
**Faille :** L'art. 19 prévoit que le silence de l'administration « vaut accord définitif » en matière de CIR. L'administration fiscale est en situation de compétence liée par la loi de finances (art. 244 quater B CGI), et un accord tacite définitif et opposable contrevient à la jurisprudence selon laquelle l'administration ne peut renoncer à percevoir un impôt légalement dû (principe d'égalité devant l'impôt, art. 13 DDHC ; CC 2013-685 DC). Un accord tacite ouvre des risques de fraude, de non-conformité au régime d'aides d'État (art. 107 TFUE) et de recours en responsabilité. L'art. 40 impose un délai de 45 jours au juge pour trancher tout litige scientifique, sans distinction de juridiction. La fixation d'un délai de rigueur pour le juge est inopérante sans sanction, tout en créant un risque d'inconstitutionnalité au regard de l'indépendance de l'autorité judiciaire et de la bonne administration de la justice. Les art. 2 (45 jours, 2 pages) et 36 (trajectoire pluriannuelle) engagent des crédits sans rattachement à la LOLF, ce qui rend toute annulation contentieuse du refus de dotation difficile à exécuter.
**Base :** Art. 13 DDHC ; art. 64 C ; LOLF (loi organique 2001-692) ; art. L. 80 B LPF ; art. 107 TFUE.

**T-06 | TERRAIN | HAUTE | Art. 33, 34, 35, 43, 44, 45**
**Faille :** L'abrogation globale de 1 027 articles en six mois (art. 44-45) sans table de concordance ni mesures transitoires opérationnelles bloque l'application sur le terrain. Les codes de l'éducation, de la PI et de la santé « minimaux » (art. 43) sont de simples renvois à des textes qui n'existent pas encore, ce qui crée un vide de référence. Les art. 33 et 34 suppriment des comités et des rapports, ce qui peut retirer des avis obligatoires dont dépendent d'autres codes (CSP, code de l'environnement, comités de protection des personnes, CNIL) et fait disparaître le contrôle parlementaire de l'art. 24 C. Le guichet unique (art. 35) n'a ni opérateur, ni calendrier, ni plan de continuité, et le droit des données personnelles (RGPD, art. 26 et 31) n'est pas articulé. Les statuts des EPST (art. 7), les conventions collectives, les contrats en cours (art. 38) et la comptabilité publique (art. 3 : GBCP, décret 2012-1246, qui prévoit le contrôle des comptables) entrent en conflit. L'art. 3 écarte tout « visa » mais ne règle pas le contrôle du comptable public.
**Base :** Art. 24 C ; RGPD (UE) 2016/679 ; décret 2012-1246 (GBCP) ; art. 38 C ; art. LO 111-1 s. CJF (articulation) ; circulaires de transition.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM RÉDACTEUR LÉGISTIQUE

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécriture des art. 1, 4 et 8. Pas de rétablissement du HCERES ni de tutelle centrale. | Le PFRLR d'indépendance des enseignants-chercheurs (84-185 DC, 93-322 DC) impose dans la loi deux garanties : un recrutement par des pairs et une évaluation indépendante. L'autonomie budgétaire et l'absence de grille indiciaire restent possibles. |
| **T-02** | **ACCEPTER** | Réécriture des art. 12, 22 et 41 par renvoi aux régimes disciplinaires et pénaux existants (statut général, C. pén.). Aucune incrimination nouvelle. | Les art. 8 DDHC et 34 C exigent une autorité, une échelle de sanctions et un recours. Le droit commun déjà en vigueur hors du code abrogé suffit. |
| **T-03** | **ACCEPTER** | Réécriture des art. 5, 27, 28, 30 et 39. | La transposition est incomplète (Dir. 2010/63 art. 36-41 et 59-60, Dir. 2016/801 art. 9-10, Dir. 2019/790 art. 3-4), et l'art. 30 est contraire au Règl. 536/2014. Le risque relève des art. 258 et 260 TFUE. « Ne pas surtransposer » ne doit pas devenir « sous-transposer ». |
| **T-04** | **ACCEPTER** | Réécriture des art. 15 et 18. | La cession gratuite d'un actif public méconnaît l'art. 17 DDHC (86-207 DC) et pose un risque au regard de l'art. 107 TFUE. Il faut aussi articuler le texte avec l'art. L. 611-7 CPI. |
| **T-05** | **ACCEPTER (partiel)** | Art. 19 : l'accord tacite est maintenu mais circonscrit, à l'image de l'art. L. 80 B 3° bis LPF, qui le prévoit déjà. Art. 40 : délai sanctionné par un mécanisme procédural. Art. 2 et 36 : réserve LOLF. | L'accord tacite sur l'éligibilité est déjà admis en droit positif ; seul son caractère « définitif » en cas de fraude est censurable. Un délai imposé au juge est inopérant sans conséquence procédurale. Une loi ordinaire ne peut lier la loi de finances (LOLF art. 1er et 34). |
| **T-06** | **ACCEPTER (partiel)** | Réécriture des art. 3, 31, 33 et 43, et ajout d'un art. 44-1 (coordination et transition). **REJETER** le volet « art. 24 C » et le plan opérationnel du guichet. | Le contrôle du comptable public, le RGPD et les renvois à des codes inexistants sont des failles réelles. En revanche, la suppression de rapports ne prive pas le Parlement de ses pouvoirs de contrôle (art. 24 et 47-2 C). Le calendrier du guichet relève du réglementaire. |

## 2. Texte normatif

**Article 1 — Liberté de la recherche et indépendance scientifique** (alinéa ajouté)
> « Les enseignants-chercheurs et chercheurs jouissent d'une pleine indépendance et d'une entière liberté d'expression dans l'exercice de leurs fonctions d'enseignement et de recherche, sous les réserves que leur imposent les principes de tolérance et d'objectivité. »

**Article 4 — Recrutement et rémunérations** (rédaction nouvelle)
> « Les établissements et organismes de recherche recrutent librement leurs chercheurs, ingénieurs et post-doctorants, français ou étrangers, après publicité de l'emploi. Le recrutement et la promotion des enseignants-chercheurs et chercheurs sont prononcés sur avis d'un comité composé majoritairement de pairs de rang au moins égal, dont au moins la moitié extérieurs à l'établissement, au vu des seuls mérites scientifiques. Les rémunérations et primes sont fixées par le conseil d'administration selon des critères rendus publics, dans la limite des crédits ouverts en loi de finances et de la masse salariale votée. »

**Article 8 — Évaluation par les pairs** (rédaction nouvelle)
> « L'évaluation des laboratoires et établissements est conduite par une autorité publique indépendante, l'Autorité d'évaluation de la recherche, qui succède au Haut Conseil de l'évaluation de la recherche et de l'enseignement supérieur dans ses droits et obligations. Ses membres sont des pairs désignés pour une durée non renouvelable de six ans, dont un tiers au moins exercent à l'étranger ; ils ne peuvent recevoir d'instruction. L'évaluation, réalisée au moins tous les six ans, repose sur des revues par les pairs internationaux et sur des indicateurs d'impact et de valorisation dont la liste est publiée ; ses rapports sont publics. Les règles d'organisation de l'autorité sont fixées par la loi n° 2017-55 du 20 janvier 2017. »

**Article 12 — Intégrité scientifique** (rédaction nouvelle)
> « Les chercheurs respectent les principes d'intégrité scientifique. La fabrication, la falsification ou le plagiat de données ou de résultats constituent une faute disciplinaire. Les signalements sont instruits par un référent intégrité désigné dans chaque établissement, dans le respect du contradictoire. Les sanctions sont prononcées par l'autorité investie du pouvoir disciplinaire, selon l'échelle et les garanties du statut ou du contrat de l'agent, sous le contrôle du juge compétent. La décision de sanction est publiée sous forme anonymisée, sans préjudice des articles 441-1 et 313-1 du code pénal. »

**Article 22 — Protection du potentiel scientifique** (alinéa ajouté)
> « Les unités détenant des savoirs ou technologies sensibles peuvent être qualifiées de zones à régime restrictif dans les conditions de l'article 413-7 du code pénal. Les travaux couverts par le secret de la défense nationale relèvent des articles 413-9 à 413-12 du même code. Les exportations de biens et technologies à double usage sont régies par le règlement (UE) 2021/821. »

**Article 41 — Manquements formels** (rédaction nouvelle)
> « Le défaut, le retard ou l'inexactitude non intentionnelle d'une déclaration prévue aux articles 13, 16, 20, 21 et 24 donne lieu à une mise en demeure de régulariser dans un délai d'un mois. Le défaut de régularisation peut être sanctionné par une amende administrative d'un montant maximal de 15 000 €, prononcée après procédure contradictoire et susceptible de recours de plein contentieux. Demeurent applicables les sanctions pénales prévues par le code pénal, le code de la santé publique et le code rural et de la pêche maritime pour les atteintes à la sécurité des personnes, la santé publique ou le bien-être animal. »

**Article 5 — Accueil des chercheurs** (rédaction nouvelle)
> « Les chercheurs ressortissants de pays tiers titulaires d'une convention d'accueil signée avec un organisme de recherche public ou privé agréé bénéficient d'une procédure de délivrance du visa et du titre de séjour dans un délai de trente jours, conformément aux articles 9, 10 et 34 de la directive (UE) 2016/801. L'agrément, d'une durée de cinq ans, est délivré par le ministre chargé de la recherche à tout organisme justifiant d'une activité de recherche réelle ; il peut être retiré en cas de fraude ou de manquement aux obligations de la directive. »

**Article 27 — Animaux utilisés à des fins scientifiques** (rédaction nouvelle)
> « L'utilisation d'animaux à des fins scientifiques respecte les principes de remplacement, de réduction et de raffinement de la directive 2010/63/UE.
> Le ministre chargé de la recherche est l'autorité compétente au sens de l'article 59 de la directive. Les projets sont évalués par des comités d'éthique en expérimentation animale, et chaque éleveur, fournisseur ou utilisateur dispose d'une structure chargée du bien-être des animaux.
> L'autorisation de projet est délivrée dans un délai de quarante jours ouvrables à compter de la réception du dossier complet, prolongeable une fois de quinze jours ouvrables par décision motivée, conformément à l'article 41 de la directive.
> Les établissements font l'objet d'inspections régulières selon l'article 34 de la directive. Les manquements sont punis des sanctions prévues aux articles L. 215-10 et suivants du code rural et de la pêche maritime.
> Aucune exigence nationale n'excède celles de la directive, sous réserve du maintien des mesures plus protectrices en vigueur au 9 novembre 2010 permis par son article 2. »

**Article 28 — Fouille de textes et de données** (rédaction nouvelle)
> « Les organismes de recherche et institutions du patrimoine culturel peuvent réaliser, à des fins de recherche scientifique, des fouilles de textes et de données sur les œuvres et bases de données auxquelles ils ont un accès licite ; toute stipulation contraire est réputée non écrite. Les copies sont stockées avec un niveau de sécurité approprié, conformément à l'article 3 de la directive (UE) 2019/790. Les fouilles réalisées à d'autres fins sont autorisées sauf opposition exprimée par le titulaire de droits de manière appropriée, conformément à l'article 4 de la même directive. »

**Article 30 — Coopération éthique européenne** (rédaction nouvelle)
> « Les essais cliniques sont évalués selon la procédure coordonnée et le système d'information prévus par le règlement (UE) n° 536/2014. Pour les recherches non couvertes par un acte de l'Union, l'avis favorable d'un comité d'éthique d'un autre État membre est pris en compte par le comité français, qui statue en procédure simplifiée dans un délai de vingt jours. »

**Article 39 — Non-surtransposition** (rédaction nouvelle)
> « Aucun acte réglementaire ne peut instaurer de procédure d'autorisation ou de restriction de la recherche excédant les exigences du droit de l'Union européenne, à l'exception des mesures nécessaires à sa transposition ou à sa mise en œuvre effective, notamment la désignation des autorités compétentes, les contrôles et les sanctions, et des mesures justifiées par la protection de la santé, de l'ordre public ou de la sécurité nationale. »

**Article 15 — Intéressement des inventeurs** (rédaction nouvelle)
> « Sous réserve de l'article L. 611-7 du code de la propriété intellectuelle, l'agent public auteur d'une invention de service brevetée et exploitée perçoit au moins cinquante pour cent des revenus nets de licence ou de cession revenant à son établissement, après déduction des frais de protection et de valorisation et de la part due aux copropriétaires et cofinanceurs. Le présent article s'applique aux revenus perçus après l'entrée en vigueur du présent code. »

**Article 18 — Reprise en cas d'inaction** (rédaction nouvelle)
> « Si l'établissement propriétaire n'a ni déposé de demande de brevet, ni engagé de démarche de valorisation, ni conclu de licence dans les douze mois suivant la déclaration de l'invention, l'inventeur peut obtenir de droit une licence exclusive d'exploitation. Cette licence est consentie en contrepartie d'une redevance sur le chiffre d'affaires réalisé, fixée par référence aux conditions du marché, ou, à défaut d'accord, par la commission prévue à l'article L. 615-21 du code de la propriété intellectuelle. Elle est résiliée de plein droit en cas d'absence d'exploitation pendant trois ans. Elle ne peut porter atteinte aux droits des copropriétaires et cofinanceurs, ni aux obligations résultant de l'article 22. »

**Article 19 — Rescrit CIR** (rédaction nouvelle)
> « L'éligibilité d'un projet aux dispositifs fiscaux de soutien à la recherche fait l'objet, sur demande, d'une prise de position formelle dans un délai de trente jours. Le silence gardé vaut accord sur l'éligibilité du projet décrit, dans les conditions de l'article L. 80 B du livre des procédures fiscales. L'accord ne vaut pas sur le montant des dépenses, et il est inopposable en cas de présentation inexacte ou incomplète de la situation par le contribuable. »

**Article 40 — Contentieux accéléré** (rédaction nouvelle)
> « Les recours contre les refus d'autorisation de recherche et les décisions relatives à la valorisation des inventions des personnes publiques sont jugés en premier ressort dans un délai de trois mois. À défaut, la juridiction d'appel est saisie de plein droit. Le référé-suspension leur est applicable sans condition d'urgence lorsque le refus fait obstacle à l'exécution d'un financement déjà attribué. »

**Article 2 et article 36** (ajout identique à la fin de chacun)
> « … dans la limite des crédits ouverts par les lois de finances. »

**Article 3 — Autonomie financière** (ajout)
> « … sans préjudice des contrôles exercés par l'agent comptable en application du décret n° 2012-1246 du 7 novembre 2012 et du contrôle juridictionnel de la Cour des comptes. »

**Article 31 — Données FAIR** (ajout)
> « … et dans le respect du règlement (UE) 2016/679 et de la loi n° 78-17 du 6 janvier 1978. »

**Article 33** (alinéa ajouté)
> « Lorsqu'un avis d'un organisme supprimé est requis par un autre texte, il est réputé ne plus être exigé, sauf s'il est imposé par le droit de l'Union, auquel cas le ministre chargé de la recherche est compétent. »

**Article 43 — Cohérence inter-codes** (rédaction nouvelle)
> « Les règles relatives aux diplômes, aux inventions et aux recherches impliquant la personne humaine demeurent régies respectivement par le code de l'éducation, le code de la propriété intellectuelle et le code de la santé publique, dans leur rédaction en vigueur. »

**Article 44-1 (nouveau) — Coordination et dispositions transitoires**
> « I. Les références au code de la recherche figurant dans d'autres textes sont réputées faites aux dispositions correspondantes du présent code ; une table de concordance est publiée au Journal officiel avant l'entrée en vigueur.
> II. Les dispositions réglementaires prises pour l'application du code antérieur demeurent en vigueur, en tant qu'elles ne sont pas contraires au présent code, jusqu'à leur abrogation et au plus tard deux ans après l'entrée en vigueur.
> III. Les établissements publics à caractère scientifique et technologique conservent leur statut jusqu'à l'intervention du décret prévu à l'article 7 ; les procédures disciplinaires, d'évaluation et d'autorisation en cours sont poursuivies selon les règles antérieures. »

## 3. Verdict

`45 articles actuels -> 46 articles V2` (ajout de l'art. 44-1 ; 22 articles réécrits ou complétés).
Failles critiques neutralisées : 6 tickets sur 6, dont 3 en totalité (T-02, T-03, T-04) et 3 sur leur seul volet juridiquement fondé (T-01, T-05, T-06). Les demandes bureaucratiques sont rejetées : pas de restauration du HCERES sous forme de tutelle, pas de rapports parlementaires, pas de plan opérationnel du guichet. Le cap libéral reste intact.
