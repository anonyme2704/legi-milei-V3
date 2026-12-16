# Audit Red Team / Blue Team — Code de la commande publique minimal (V1.0 — 55 articles)

- **Articles actuels** : 55 (remplace 1,790 art. LEGI)
- **Coût API réel** : **$0.4400** (RT `$0.0703` · BT `$0.3697`)

---
## Passe 1 — Red Team 4 chapeaux

**PASSE 1 — AUDIT RED TEAM (6 tickets priorisés)**

**T-01 | COM | CRITIQUE | Art. 14, 19, 25, 40 (et 11)**
Faille : l'art. 14 dispense de toute publicité et mise en concurrence jusqu'à 100 000 € HT, sans condition d'intérêt transfrontalier certain. Or les art. 49 et 56 TFUE et la jurisprudence de la CJUE imposent une transparence adéquate pour tout marché présentant un tel intérêt (travaux ou services de plusieurs centaines de milliers d'euros dans une zone frontalière, par exemple). La transparence ex post de l'art. 11 ne la remplace pas. Le même grief vise les concessions sous seuil (art. 40), y compris leur absence de publicité préalable. L'art. 1 est contredit par l'art. 14 : « transparence » sans aucune publicité préalable. Risque de manquement et de recours préjudiciel en cascade.
Base : TFUE art. 49 et 56 ; CJUE, Commission c/ Irlande (C-226/04), Coname (C-231/03), communication interprétative 2006/C 179/02 ; directive 2014/23/UE, art. 3.

**T-02 | CC | CRITIQUE | Art. 55 (et 5, 29, 36, 50, 53)**
Faille : l'art. 55 proclame que le code « relève intégralement du domaine de la loi ordinaire », ce qu'un code ne peut pas décider seul. L'art. 34 de la Constitution réserve à la loi les « principes fondamentaux des obligations civiles et commerciales » et de la libre administration des collectivités. À l'inverse, des dispositions à portée réglementaire ou organique sont figées dans la loi, et l'art. 53 prive le pouvoir réglementaire de toute compétence. Le renvoi à un « décret simple en Conseil d'État » est une contradiction : un décret en Conseil d'État n'est pas un décret simple. L'art. 36 (arbitrage libre pour les personnes publiques) heurte le principe d'interdiction de compromettre des personnes publiques (art. 2060 C. civ., PFRLR/jurisprudence du Conseil d'État sur l'inaliénabilité du domaine et la compétence du juge administratif). Le code n'organise pas non plus la loi organique nécessaire en matière financière.
Base : Const. art. 34, 37, 72 ; art. 2060 C. civ. ; CE, avis Section de l'intérieur, 6 mars 1986 (arbitrage) ; art. L. 1112-2 et suivants du CGPPP pour le domaine.

**T-03 | COM | HAUTE | Art. 8, 12, 24, 26, 37, 43, 45**
Faille : transposition incomplète ou erronée des directives.
- L'art. 8 interdit aux textes réglementaires d'imposer des clauses sociales ou environnementales. Il se heurte à des obligations de la directive 2014/24 : art. 18 § 2 (respect du droit social et environnemental), art. 57 § 4 a et art. 71 pour la sous-traitance, et art. 42 (accessibilité pour les personnes handicapées dans les spécifications). Il se heurte aussi à des textes sectoriels : directive 2009/33/UE (véhicules propres), directive 2012/27/UE (efficacité énergétique) et loi Climat et résilience 2021.
- L'art. 12 est incomplet : absence des seuils des travaux, des concours et des services sociaux (art. 4), ainsi que de la mesure de non-transposabilité des règles sur la valeur estimée en cas de lots (art. 5).
- L'art. 24 est incomplet : les offres anormalement basses doivent aussi pouvoir être écartées en cas de non-respect des règles sociales et environnementales (art. 69 § 3).
- L'art. 43 passe sous silence l'obligation de sous-traitance et de publicité propre à la directive 2009/81.
- L'art. 26 omet le régime de réservation des marchés de services sociaux (art. 77).
- L'art. 20 ne reprend ni l'obligation d'exclusion pour manquement au droit du travail ni les motifs facultatifs de l'art. 57 § 4 (par exemple, manquements aux obligations environnementales, sociales et du travail).
Base : directive 2014/24/UE art. 18, 42, 57, 69, 77 ; directive 2009/81/CE ; règlement 2022/2560.

**T-04 | AVO | HAUTE | Art. 14, 29, 35, 49, 48, 53, 52**
Faille : vides de sanctions et vices de forme exploitables.
- L'art. 14 interdit de contracter « systématiquement » avec un même opérateur, mais sans seuil, sans sanction et sans voie de recours.
- L'art. 13 interdit le fractionnement sans définir de sanction ni de critère.
- L'art. 29 rend les CCAG facultatifs, ce qui permet de transférer le risque contractuel à l'acheteur ou à l'opérateur par des clauses abusives. Il donne aussi un caractère supplétif au droit commun, ce qui contredit les prérogatives de puissance publique (modification unilatérale, résiliation, pénalités, art. 35). Il n'y a pas de clause obligatoire pour le recours à la révision des prix, d'où le risque d'enrichissement sans cause (jurisprudence de l'imprévision).
- L'art. 35 indemnise le manque à gagner intégral, ce qui est plus favorable aux titulaires que le droit actuel (qui admet l'exclusion du manque à gagner en cas de résiliation pour motif d'intérêt général), au risque d'un contentieux sur la bonne utilisation des deniers publics.
- Les art. 47 à 49 ne précisent pas la juridiction (judiciaire ou administrative), l'art. 47 omet de traiter les concessions.
- L'art. 52 laisse les contrats antérieurs sans régime de recours.
- Les art. 15 et 38 ne sanctionnent pas le recours à une procédure inadaptée.
Base : Conseil d'État, 4 mai 2011, CCI de Nîmes ; jurisprudence sur l'imprévision (CE, 30 mars 1916, Gaz de Bordeaux) ; art. L. 521-1 CJA ; directive 89/665/CEE modifiée.

**T-05 | TERRAIN | HAUTE | Art. 30, 32, 31, 54, 55**
Faille : effets de bord inter-codes et blocage d'application.
- L'art. 54 abroge 1 790 articles en bloc, mais ne prévoit aucun toilettage des renvois dans le CGCT, le CGPPP, le Code de la construction, le Code de l'énergie, le Code de la défense, le Code du travail et le Code de commerce. Les renvois deviennent caducs, avec un vide pour les marchés de partenariat, les AMO, les sociétés d'économie mixte à opération unique, les DSP et les baux emphytéotiques.
- L'art. 30 abroge le paiement direct, alors que la loi du 31 décembre 1975 (art. 6 et suivants) et la jurisprudence l'imposent pour le sous-traitant accepté. Les articles de 1975 ne sont pas listés comme abrogés, d'où un conflit de normes (une loi spéciale antérieure survit).
- L'art. 32 fixe 30 jours (60 pour certains établissements), mais pas de modalité de calcul des intérêts moratoires ni d'interaction avec la directive 2011/7/UE et l'art. L. 441-10 C. com.
- Le délai d'entrée en vigueur de 6 mois (art. 55) est trop court pour adapter les profils d'acheteurs, la facturation (art. 31) et les outils comptables (Chorus Pro, DUME).
- Aucun dispositif transitoire pour la perte des formulaires et des CCAG, ce qui crée une insécurité sur les contrats en cours (art. 52) renvoyant à ces textes abrogés.
Base : loi n° 75-1334 ; directive 2011/7/UE ; art. L. 441-10 C. com. ; CGCT art. L. 1414-1 et suivants.

**T-06 | CC | MOYENNE | Art. 5, 11, 14, 33, 35, 44**
Faille : atteintes possibles à des principes constitutionnels.
- L'art. 5 supprime tout contrôle d'opportunité de l'État et déroge à l'art. 72 al. 6 (contrôle administratif). Le contrôle de légalité par le préfet est un principe constitutionnel que la loi ne peut supprimer, et la clause « sans contrôle d'opportunité » est ambiguë à ce sujet. Une délégation de signature de « tout marché » à l'exécutif, sans plafond, est contestable.
- L'art. 11 impose aux collectivités une obligation de publication des données essentielles en 15 jours, sans compensation financière (art. 72-2 de la Constitution), et sans protection du secret des affaires (directive 2016/943, art. 10).
- Les art. 33 et 42 laissent des modifications jusqu'à 50 % du montant initial sans mise en concurrence, avec un risque d'atteinte à l'égalité devant la commande publique (art. 6 DDHC, déc. 2003-473 DC, 2020-807 DC).
- L'art. 44 exclut de la compétence de la loi des marchés régis par des « règles de renseignement » sans en définir le périmètre, ce qui est contraire à l'objectif d'intelligibilité de la loi (déc. 99-421 DC) et fragilise la garantie des droits (art. 16 DDHC).
Base : Const. art. 34, 72, 72-2 ; DDHC art. 6, 14, 16 ; déc. n° 2003-473 DC ; déc. n° 99-421 DC ; directive 2016/943.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Arbitrage Blue Team (légistique)

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécrire les art. 1, 14 (in fine) et 40 (in fine) | L'intérêt transfrontalier certain impose une publicité préalable adéquate en vertu des art. 49 et 56 TFUE (CJUE, *Coname*, *Comm. c/ Irlande*). La transparence ex post ne suffit pas : c'est une infraction UE réelle. |
| **T-02** | **ACCEPTER partiel** | Réécrire les art. 36, 53 et 55. **REJETER** le grief « loi organique ». | Un code ne peut pas qualifier lui-même son domaine (art. 34 et 37). Le « décret simple en CE » est une contradiction. L'arbitrage exige une dérogation expresse à l'art. 2060 C. civ. Une imposition peut relever de toute loi, pas seulement d'une loi de finances. Aucune loi organique n'est requise. |
| **T-03** | **ACCEPTER partiel** | Réécrire les art. 8, 13, 20, 24 et 43. **REJETER** la partie art. 77 (réservation facultative, son omission ne constitue pas une infraction) et le grief « seuil travaux » (déjà couvert par l'art. 12). | L'art. 8 bloque des obligations UE impératives : art. 18 § 2 et art. 42 § 1 de la directive 2014/24, directive 2009/33. Le rejet de l'OAB est obligatoire (art. 69 § 3). Le motif facultatif de l'art. 57 § 4 a) et la règle des petits lots (art. 5 § 10) sont absents. |
| **T-04** | **ACCEPTER partiel** | Réécrire l'art. 29 et compléter l'art. 47. **REJETER** les griefs « sanction du non-systématique / fractionnement » (art. 432-14 C. pén. et art. 49 suffisent), « art. 35 » (conforme à CE 2011 *CCI Nîmes*), « art. 52 » et « art. 15/38 » (art. 48 et 49 déjà applicables), ainsi que la révision de prix obligatoire (surtransposition). | Le caractère supplétif du droit commun sans réserve neutralise les prérogatives de puissance publique et l'imprévision. L'ordre de juridiction n'est pas déterminé. La violation de la suspension du référé précontractuel n'est pas sanctionnée (art. 2 quinquies de la directive 89/665). |
| **T-05** | **ACCEPTER partiel** | Créer un **nouvel art. 56** (coordination inter-codes, loi de 1975, habilitation). Préciser l'art. 32. **RISQUE** sur le délai de 6 mois, maintenu. **REJETER** le grief CCAG (déjà couvert par l'art. 52). | Une abrogation en bloc sans réécriture des renvois crée des renvois caducs. La loi spéciale de 1975 survit et contredit l'art. 30. C'est une rupture inter-codes réelle. |
| **T-06** | **ACCEPTER partiel** | Réécrire les art. 5 et 44. **REJETER** les griefs sur l'art. 11 (l'art. 72-2 al. 4 ne vise que les créations ou transferts de compétences ; l'art. 10 protège déjà le secret des affaires), sur les art. 33 et 42 (plafonds fixés par les directives) et sur la délégation (identique à l'art. L. 2122-22 4° CGCT). | Le contrôle de légalité (art. 72 al. 6) doit être expressément préservé. L'art. 72 ne vise que les collectivités et non « tout acheteur ». L'expression « règles de renseignement » est inintelligible (déc. 99-421 DC). |

## 2. Textes normatifs prêts à insérer

**Art. 1, 3ᵉ phrase insérée avant la dernière :**
« La transparence est assurée par des mesures de publicité adaptées à l'objet et au montant du contrat, préalables à l'attribution lorsque le droit de l'Union européenne l'exige. »

**Art. 5 (réécrit) :**
« Conformément à l'article 72 de la Constitution, chaque collectivité territoriale choisit librement son mode de gestion — régie, marché public ou concession — ainsi que son organisation interne d'attribution. Les autres acheteurs disposent de la même liberté dans le respect de leurs statuts. La constitution d'une commission d'appel d'offres est facultative. L'organe délibérant peut déléguer à l'exécutif la passation et la signature de tout marché ou concession dans la limite des crédits budgétaires ouverts. Ces actes ne sont soumis à aucun contrôle d'opportunité de l'État, sans préjudice du contrôle de légalité exercé par le représentant de l'État en application du sixième alinéa de l'article 72 de la Constitution. »

**Art. 8 (réécrit) :**
« Sous réserve des obligations résultant du droit de l'Union européenne ou de la loi, aucune disposition réglementaire ne peut imposer l'insertion de clauses ou critères environnementaux, sociaux ou territoriaux, ni l'adoption de schémas de promotion des achats socialement et écologiquement responsables. L'acheteur reste libre d'inclure, lorsqu'il le juge pertinent et en lien avec l'objet du contrat, des considérations environnementales ou sociales non discriminatoires.
Les opérateurs économiques et leurs sous-traitants respectent, dans l'exécution du contrat, les obligations applicables en matière environnementale, sociale et de droit du travail. Ces obligations sont établies par le droit de l'Union, le droit national, les conventions collectives et les conventions internationales énumérées à l'annexe X de la directive 2014/24/UE. Lorsque des exigences d'accessibilité obligatoires sont fixées par un acte de l'Union, les spécifications techniques y renvoient. »

**Art. 13, alinéa ajouté :**
« Lorsque le marché est alloti, la valeur globale de l'ensemble des lots est prise en compte. L'acheteur peut néanmoins attribuer selon les modalités de l'article 14 des lots d'une valeur inférieure à 80 000 € HT pour les fournitures et services et à 1 000 000 € HT pour les travaux, dans la limite de 20 % de la valeur totale de l'ensemble des lots. »

**Art. 14, fin de la seconde phrase remplacée :**
« […] et assure la transparence ex post prévue à l'article 11. Cette dispense ne s'applique pas lorsque le marché présente un intérêt transfrontalier certain, apprécié notamment au regard de son montant, de son objet, de son lieu d'exécution et des caractéristiques du secteur concerné. Dans ce cas, l'acheteur assure une publicité préalable adéquate, accessible aux opérateurs des autres États membres, et une mise en concurrence impartiale. »

**Art. 20, ajout à la dernière phrase :**
« […] de défaillance majeure et persistante dans l'exécution d'un marché antérieur, ou de manquement, démontré par tout moyen approprié, aux obligations mentionnées au second alinéa de l'article 8. »

**Art. 24, dernière phrase réécrite :**
« Il ne peut rejeter l'offre que si les éléments fournis n'expliquent pas de manière satisfaisante le bas niveau du prix ou des coûts, ou s'il établit qu'elle résulte d'une aide d'État illégale. Il la rejette lorsqu'il établit que le prix anormalement bas résulte d'un manquement aux obligations mentionnées au second alinéa de l'article 8. »

**Art. 29 (réécrit) :**
« Les conditions d'exécution, garanties, pénalités, avances, acomptes et clauses de révision de prix sont librement fixées par le contrat, sous réserve des règles générales applicables aux contrats administratifs. Ces règles comprennent :
- le pouvoir de contrôle, de sanction et de résiliation unilatérale de l'acheteur ;
- le pouvoir de modification unilatérale dans les limites de l'article 33 ;
- le droit du cocontractant au maintien de l'équilibre financier ;
- le droit du cocontractant à une indemnité d'imprévision en cas de bouleversement temporaire de l'économie du contrat résultant d'un événement imprévisible et extérieur aux parties.

Les cahiers des clauses administratives générales sont indicatifs et ne s'appliquent que sur référence expresse. Le droit commun des contrats s'applique à titre supplétif, dans la mesure où il est compatible avec ces règles. »

**Art. 32, ajout :**
« Le taux de la Banque centrale européenne retenu est celui en vigueur au premier jour du semestre au cours duquel les intérêts ont commencé à courir. »

**Art. 36 (réécrit) :**
« Par dérogation à l'article 2060 du code civil, les parties à un marché public ou à un contrat de concession, y compris les personnes publiques, peuvent recourir à la conciliation, à la médiation, à la transaction ou à l'arbitrage pour régler tout différend relatif à l'exécution ou au règlement financier du contrat, sans autorisation préalable. La sentence rendue sur un contrat administratif demeure soumise, pour son exécution en France, au contrôle de la juridiction administrative quant au respect des règles impératives du droit public. »

**Art. 40, dernière phrase réécrite :**
« En dessous du seuil européen, la procédure est librement organisée. Elle comporte une publicité préalable adaptée lorsque la concession présente un intérêt transfrontalier certain au sens de l'article 14, et donne lieu à la transparence ex post prévue à l'article 11. »

**Art. 43, ajout :**
« Au-dessus des seuils de la directive 2009/81/CE, l'avis de marché est publié au Journal officiel de l'Union européenne. L'acheteur peut exiger du titulaire qu'il sous-traite une part du marché n'excédant pas 30 % de sa valeur ou qu'il mette en concurrence ses sous-traitants, conformément aux articles 21 et 50 à 54 de cette directive. »

**Art. 44, remplacement :**
les mots « les marchés régis par des règles de renseignement » sont remplacés par « les marchés destinés à des activités de renseignement au sens de l'article 13, point b), de la directive 2009/81/CE ».

**Art. 47, alinéa ajouté :**
« Le présent article s'applique aux marchés publics et aux contrats de concession. Les recours prévus aux articles 47 à 49 relèvent de la juridiction administrative pour les contrats administratifs et de la juridiction judiciaire pour les contrats de droit privé. La signature intervenue en méconnaissance de la suspension prévue au présent article est sanctionnée dans les conditions de l'article 48. »

**Art. 53, réécriture de la fin :**
« […] ne peut instituer d'imposition de toutes natures, laquelle relève de la loi, ni de redevance ou fonds obligatoire assis sur les contrats publics, ni imposer aux candidats des charges financières étrangères à l'objet économique du contrat. »

**Art. 55 (réécrit) :**
« Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation. Celles de ses dispositions qui relèvent du domaine réglementaire peuvent être modifiées par décret en Conseil d'État dans les conditions prévues au second alinéa de l'article 37 de la Constitution. Un décret en Conseil d'État précise les formats techniques ouverts de publication mentionnés à l'article 11. »

**Nouvel art. 56 — Coordination inter-codes et sous-traitance :**
« I. — Dans toutes les dispositions législatives et réglementaires en vigueur, les références au code de la commande publique issu de l'ordonnance n° 2018-1074 s'entendent comme faites aux dispositions correspondantes du présent code.
II. — Le titre II de la loi n° 75-1334 du 31 décembre 1975 relative à la sous-traitance est abrogé pour les contrats régis par le présent code. Le titre Ier et le titre III de cette loi demeurent applicables.
III. — Dans les conditions prévues à l'article 38 de la Constitution, le Gouvernement est autorisé à prendre par ordonnance, dans un délai de douze mois, les mesures de coordination rendues nécessaires par le présent code. Ces mesures concernent notamment le code général des collectivités territoriales (articles L. 1414-1 et suivants), le code général de la propriété des personnes publiques, le code de la construction et de l'habitation, le code de l'énergie, le code de la défense, le code du travail et le code de commerce. Un projet de loi de ratification est déposé dans les trois mois suivant sa publication.
IV. — Les marchés de partenariat et contrats mentionnés au III, conclus ou engagés avant l'entrée en vigueur du présent code, demeurent régis par l'article 52. »

*Note : le III suppose un texte d'initiative gouvernementale (art. 38). En cas de proposition de loi, il faut le remplacer par une coordination directe ou par une loi d'habilitation distincte.*

## 3. Verdict

**55 articles actuels → 56 articles V2** (1 article créé, 18 articles amendés).
Les 2 failles critiques (T-01 et T-02) et 4 failles hautes ou moyennes réelles sont neutralisées. Deux risques résiduels sont assumés : le délai d'entrée en vigueur de 6 mois (outillage SI) et l'appréciation casuistique de l'intérêt transfrontalier certain.
