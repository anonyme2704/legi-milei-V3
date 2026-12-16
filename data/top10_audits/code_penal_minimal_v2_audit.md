# Audit Red Team / Blue Team — Code pénal minimal

- **Articles actuels** : 80 (remplace 1,213 art. LEGI)
- **Coût API réel** : **$0.4296** (Red Team `claude-sonnet-5-5` : `$0.0773` · Blue Team `claude-opus-5-5` : `$0.3523`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM – PASSE 1 : 8 TICKETS PRIORISÉS**

---

**T-01** | **CC** | **CRITIQUE** | Art. 79 (+ 80, 77, 76)
**Faille** : l'abrogation sèche des 1 213 articles supprime sans les reprendre : la complicité détaillée, la récidive (régime des art. 132-8 s., que l'art. 14 invoque sans le définir), le sursis, le TIG, la semi-liberté, les peines complémentaires, l'interdiction de séjour, les règles de cumul/confusion, la prescription (point de départ, interruption, infractions occultes/dissimulées) et les infractions non reprises (délits de presse partiellement, droit pénal de la santé, de l'urbanisme, du travail). Le code renvoie à trois codes « minimaux » (CPP, pénitentiaire, CJPM) dont l'existence n'est pas garantie : incompétence négative et vide juridique. Six mois de vacatio sans loi de transition (art. 77 vague).
**Base** : Art. 34 Const. (incompétence négative) ; CC 2005-512 DC (intelligibilité/accessibilité) ; art. 8 DDHC ; art. 7 CEDH (qualité de la loi).

---

**T-02** | **CC** | **CRITIQUE** | Art. 1, 5, 9, 28, 29, 47, 60, 61 (+ 4, 13, 31, 32)
**Faille** : définitions trop floues pour l'art. 34 : « délits graves » (art. 4, 13), « bande organisée » (non définie), « circonstance aggravante » (art. 24, 26, 27 : renvoi à des cas non listés), « harcèlement » (art. 28 : « dégradant gravement la santé »), « manœuvres », « réseau organisé », « gang » (art. 60), « mise en danger » (art. 29), « sévèrement réprimé jusqu'à » (art. 32 : l'élément matériel et la peine ne sont pas fixés avec précision). L'art. 5 (« sauf cas exprès d'imprudence grave ») crée en outre un flou sur l'élément moral. Chaque terme est un moyen de QPC.
**Base** : Art. 34 Const., art. 8 DDHC ; CC 2004-492 DC ; CC 2010-604 DC ; CC 2013-3 QPC ; CC 2019-785 QPC (qualification de bande).

---

**T-03** | **CC** | **CRITIQUE** | Art. 15, 16, 14 (+ 11)
**Faille** : (a) l'exécution « intégrale » sans aménagement ni individualisation, avec suppression des crédits de réduction de peine et plafond de 10 %, heurte le principe d'individualisation des peines ; (b) le cumul réel de plein droit, la révocation automatique du sursis et la période de sûreté de plein droit (art. 14) sont des automatismes qui privent le juge de tout pouvoir d'appréciation ; (c) l'exécution immédiate sans aménagement des courtes peines contredit l'objectif de réinsertion et la recommandation de la CEDH sur la surpopulation (sans dispositif de régulation carcérale) ; (d) l'incompressibilité de l'art. 11 sans mécanisme de réexamen. Angle nouveau par rapport à RISK-CP-01 : ce ticket vise l'architecture de l'exécution, pas seulement la peine plancher.
**Base** : Art. 8 DDHC ; CC 2005-520 DC ; CC 2010-612 DC ; CC 2019-778 DC ; CEDH *Vinter c. RU* (2013), *Murray c. Pays-Bas* (2016) (réexamen après 25 ans), *J.M.B. c. France* (2020) (surpopulation, recours effectif).

---

**T-04** | **CC** | **HAUTE** | Art. 9, 38, 62, 17 (+ 23)
**Faille** : (a) art. 9 : la présomption de légitime défense pour intrusion « nocturne » (sans violence) ou « commerce » autorise la riposte, y compris létale, contre un simple intrus : portée excessive, rupture de proportionnalité, atteinte au droit à la vie ; (b) art. 17 et 23 : des listes de victimes protégées (policiers, élus, enseignants, pompiers) font varier la peine selon la qualité de la victime sans définir précisément le lien avec la fonction, ce qui crée un risque de rupture d'égalité ; art. 62 « ferme » sans régime d'aménagement ; (c) art. 38 : « évacuation policière immédiate » sans contrôle du juge, sans distinguer le domicile principal du local vide, au mépris de l'inviolabilité du domicile et de la procédure contradictoire (art. 66 Const.).
**Base** : Art. 2 CEDH (Guerra/*McCann*) ; art. 6 DDHC ; CC 2003-467 DC ; CC 2022-1011 QPC ; CC 2023-1038 QPC.

---

**T-05** | **COM** | **HAUTE** | Art. 33, 57, 72, 51, 32, 78 (+ 35, 36, 41, 45, 49)
**Faille** : transposition lacunaire ou imprécise.
- Environnement : la directive (UE) 2024/1203 (qui a remplacé la directive 2008/99/CE) exige une liste d'infractions précises (déchets, navires, mercure, bois illégal, espèces protégées, produits chimiques, biocides, eau, OGM) et des sanctions proportionnelles au chiffre d'affaires pour les personnes morales. Or l'art. 72 se limite à un « rejet toxique grave » : sous-transposition manifeste. L'art. 7 (amende « au quintuple » uniquement) n'est pas conforme aux seuils en pourcentage du chiffre d'affaires.
- Terrorisme : la directive 2017/541 impose l'incrimination des voyages à fins terroristes, de l'entraînement et de l'apologie, ainsi que des mesures de protection des victimes ; l'art. 57 n'en reprend qu'une partie.
- Cybercriminalité : la directive 2013/40/UE (sanctions des personnes morales, outils de piratage) n'est que partiellement reprise.
- Traite : la directive 2011/36/UE n'est reprise ni dans la protection des victimes, ni dans la non-sanction des victimes contraintes, ni dans l'infraction d'usage de services de la victime.
- Contrefaçon, blanchiment (directive 2018/1673), sanctions de l'UE (directive 2024/1226, violation des mesures restrictives) : absence.
- L'art. 78 (« pas de surtransposition ») est un obstacle : la CJUE exige l'effet utile.
**Base** : art. 83 TFUE ; art. 288 TFUE ; CJUE C-176/03 (Commission/Conseil) ; CJUE C-565/19 ; principe d'effectivité (*Pupino* C-105/03).

---

**T-06** | **AVO** | **HAUTE** | Art. 7, 11, 12, 13, 19, 25, 26 (+ 33, 43)
**Faille** : incohérences d'échelle des peines exploitables.
- Art. 12 : le plafond délictuel est de « dix ans », mais de nombreux délits dépassent ce plafond (art. 27 : 15 ans de réclusion, art. 33 : 30 ans) ; l'art. 11 ne prévoit pas la réclusion de 10 ans, alors que l'art. 43 prévoit 15 ou 30 ans, et que l'art. 35 prévoit 7 à 20 ans de réclusion pour la traite. L'art. 22 (meurtre) est fixé à trente ans : conflit avec la peine de 30 ans « criminelle » de l'art. 33 pour le trafic en bande.
- Art. 36, 43, 45, 50, 53 : des délits sont punis de « réclusion » : une qualification délictuelle ou criminelle ambiguë peut entraîner un vice de compétence (cour d'assises / tribunal correctionnel). Art. 3 : l'échelle n'a pas de définition par la peine.
- Absence de peines complémentaires listées, d'amendes pour de nombreux crimes, de sanction de la tentative de contravention, de définition du mineur et de sa responsabilité.
- Art. 7 : « quintuple » sans maximum défini pour des infractions sans amende prévue (art. 22 etc.) : la peine est impossible à calculer.
- Art. 19 : pas de point de départ ni d'interruption de la prescription, et pas de régime pour les infractions occultes ou dissimulées ; les contraventions à un an conservent un régime inchangé.
**Base** : art. 111-3 s. (anc. CP) ; CC 2010-14/22 QPC ; art. 7 CEDH ; Cass. crim. (nullité pour qualification erronée).

---

**T-07** | **TERRAIN** | **HAUTE** | Art. 75, 76, 14, 15, 60, 62 (+ 13, 18)
**Faille** : effets de bord inter-codes et surcharge opérationnelle.
- Le CPP, le Code pénitentiaire et le CJPM « minimaux » sont requis (art. 76) mais non présents : toute la procédure (garde à vue, prescription, nullités, appel, exécution) est en suspens.
- Art. 15 + 14 + 16 : l'exécution intégrale de toutes les courtes peines, le cumul réel et la suppression des crédits de peine vont accroître l'occupation carcérale (déjà >120 %) et entraîner des condamnations de la France pour traitement inhumain ; aucune régulation prévue.
- Art. 60 : « régime carcéral de haute sécurité » sans cadre législatif ni capacité (quartiers de lutte contre la criminalité organisée).
- Art. 13 + 18 : la confiscation systématique et l'indemnisation prioritaire des victimes entrent en conflit avec l'AGRASC, les droits des tiers de bonne foi, les créanciers et le fisc : il manque un ordre de priorité et une procédure contradictoire.
- Art. 62 : peine « ferme » obligatoire pour des violences contre un enseignant ou un élu, ce qui contredit l'art. 14 (motivation) et l'art. 15 (réduction).
- Art. 75 : l'open data suppose des applicatifs (Cassiopée) et des données personnelles (RGPD), sans base légale précise.
**Base** : CEDH *J.M.B. c. France* (2020) ; CC 2020-858/859 QPC (conditions de détention) ; art. 34 Const.

---

**T-08** | **AVO** | **MOYENNE** | Art. 73, 74, 42, 39, 41, 68 (+ 2, 21, 71)
**Faille** : contournements et vides de sanction.
- Art. 73 : disposition à valeur de principe sans portée normative : elle n'empêche pas une loi ultérieure (art. 74 : « seule la loi »), mais ouvre des contentieux sur les infractions maintenues de fait (santé, travail, environnement, fiscal, urbanisme) dont l'abrogation globale (art. 79) supprime les incriminations sans les remplacer par des sanctions administratives (non créées).
- Art. 42 : la diffamation et l'injure sont renvoyées au civil, mais les diffamations et injures à caractère raciste, sexiste ou homophobe (art. 17 les mentionne comme aggravantes), l'apologie de crime, la négation de crimes contre l'humanité, la provocation à la haine et la décision-cadre 2008/913/JAI ne sont plus réprimées : manquement UE. Aucune disposition sur le harcèlement en ligne, le revenge porn, ni la diffusion de contenus illicites (DSA).
- Art. 21 et 71 : pas de définitions des crimes contre l'humanité et crimes de guerre conformes au Statut de Rome (complémentarité CPI), pas de compétence universelle ni de non-immunité, et art. 4 limité aux Français.
- Art. 2 : la mention « non définitivement jugées » ne règle pas la loi plus douce pour les peines exécutées.
- Art. 39/41 : « secret professionnel légal » et « motif prohibé par la loi » renvoient à des textes abrogés ou non précisés.
**Base** : décision-cadre 2008/913/JAI ; Statut de Rome ; art. 7 CEDH ; CC 2016-745 DC (qualité de la loi).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM LÉGISTIQUE : Arbitrage des 8 tickets

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécriture des art. 76, 77, 79 et 80, plus un nouvel **art. 79-1** sur le droit transitoire. | L'abrogation sèche, sans les codes satellites en vigueur, crée une incompétence négative (art. 34 Const.) et un vide d'incrimination. |
| **T-02** | **ACCEPTER** | Nouvel **art. 3-1** (définitions) et précision des art. 5, 28, 32 et 60. | Les notions « délit grave », « bande organisée » et « gang » ainsi que l'art. 32 sans peine fixe méconnaissent la légalité (CC 2019-785 QPC). |
| **T-03** | **ACCEPTER** | Réécriture des art. 11, 14, 15 et 16 : automatismes réversibles par le juge et réexamen de la perpétuité. | L'individualisation (art. 8 DDHC, CC 2005-520 DC) et le réexamen de la perpétuité (*Vinter*, *Murray*) imposent ces ajustements. On rejette en revanche tout « numerus clausus » carcéral, qui serait de la bureaucratie. |
| **T-04** | **ACCEPTER (partiel)** | Alignement de l'art. 9 sur l'actuel 122-6, exigence d'un lien avec la fonction (art. 17, 23, 62), contrôle préfectoral et judiciaire pour l'art. 38. | Le risque art. 2 CEDH est réel sur l'intrusion « nocturne » sans violence. Le reste relève d'une rupture d'égalité évitable à coût nul. |
| **T-05** | **ACCEPTER (plancher UE strict)** | Nouvel **art. 72-1** (dir. 2024/1203) et compléments aux art. 7, 35, 51, 57, 58 et 78. | Les manquements de transposition sont réels (art. 288 TFUE). On rejette l'extension aux art. 41, 45 et à la contrefaçon générale, qui serait une surtransposition. |
| **T-06** | **ACCEPTER** | Critère de classification par la peine (art. 3), corrections des art. 7, 12, 35 et 50, nouvel **art. 19-1** (prescription). | Les qualifications ambiguës entraînent une incompétence de juridiction, et la peine des personnes morales est incalculable. **RISQUE résiduel** sur la tentative de délit (art. 6), assumé politiquement. |
| **T-07** | **ACCEPTER (partiel)** | Ordre de priorité des confiscations (art. 13, 18), ITF motivée (art. 13), suppression de « ferme » (art. 62), anonymisation (art. 75). | L'atteinte aux droits des tiers et l'art. 8 CEDH sont en jeu. La surpopulation est traitée par renvoi au recours existant (CPP), sans nouvel organe. |
| **T-08** | **ACCEPTER (partiel)** | Art. 21, 42 et 71 (décision-cadre 2008/913, Statut de Rome), art. 39 (diffusion sexuelle sans consentement), art. 41, art. 73 (portée limitée). | Le manquement UE et la complémentarité CPI sont réels. Le grief sur l'art. 2 (peines exécutées) est **REJETÉ** : il est identique au droit actuel (anc. 112-4). |

## 2. Texte normatif

**Art. 3 (complété)** — « … Constitue un crime l'infraction punie de la réclusion ou de la détention criminelle d'au moins quinze ans ; un délit, l'infraction punie d'un emprisonnement n'excédant pas dix ans ou d'une amende supérieure à 3 000 € ; une contravention, l'infraction punie d'une amende n'excédant pas 3 000 €. »

**Art. 3-1 (nouveau) — Définitions**
Pour l'application du présent code :
1° Le *délit grave* est le délit puni d'au moins cinq ans d'emprisonnement.
2° La *bande organisée* est tout groupement formé ou entente établie, caractérisés par une organisation structurée et durable, en vue de la préparation, matérialisée par un ou plusieurs faits matériels, d'une ou plusieurs infractions.
3° La *personne vulnérable* est la personne dont la particulière vulnérabilité, due à l'âge, à la maladie, à l'infirmité, à une déficience ou à la grossesse, est apparente ou connue de l'auteur.
4° Le *mineur* est la personne âgée de moins de dix-huit ans.
5° Sauf disposition contraire, une *circonstance aggravante* énumérée à l'article 17 porte le maximum de la peine à l'échelon immédiatement supérieur de l'échelle suivante : 3, 5, 7, 10 ans d'emprisonnement ; 15, 20, 30 ans de réclusion ; perpétuité.
6° La *récidive légale* est constituée lorsqu'une personne, déjà condamnée définitivement pour un crime ou un délit, commet un crime dans un délai illimité, ou le même délit ou un délit assimilé dans les cinq ans de l'expiration ou de la prescription de la précédente peine.

**Art. 5 (réécrit)** — « … Il n'y a point de crime ou de délit sans intention de le commettre. Toutefois, lorsque la loi le prévoit, il y a délit en cas de faute d'imprudence, de négligence ou de manquement à une obligation de sécurité. La personne physique qui n'a pas causé directement le dommage n'est responsable qu'en cas de violation manifestement délibérée d'une obligation de sécurité ou de faute caractérisée exposant autrui à un risque d'une particulière gravité qu'elle ne pouvait ignorer. »

**Art. 7 (complété)** — « … Lorsqu'aucune amende n'est prévue pour les personnes physiques, l'amende encourue par la personne morale est de 1 000 000 € pour un crime et de 500 000 € pour un délit. Pour les infractions des articles 51, 57 et 72-1, le maximum est porté, s'il est plus élevé, à 5 % du chiffre d'affaires mondial. »

**Art. 9, 2e phrase (réécrite)** — « Est présumé, sauf preuve contraire, avoir agi en état de légitime défense celui qui accomplit l'acte pour repousser, de nuit, l'entrée par effraction, violence ou ruse dans un lieu habité, ou pour se défendre contre les auteurs de vols ou de pillages exécutés avec violence. »

**Art. 11 (complété)** — « … La période de sûreté incompressible ne fait pas obstacle à ce que le tribunal de l'application des peines, après trente ans d'incarcération et expertise collégiale, réexamine la situation du condamné. »

**Art. 12 (complété)** — « … jusqu'à 1 500 €, portés à 3 000 € en cas de récidive lorsque le règlement le prévoit. »

**Art. 13 (réécrit)** — « Pour tout crime ou délit ayant procuré un profit direct ou indirect, la juridiction prononce, sauf décision spécialement motivée, la confiscation de l'instrument et du produit de l'infraction, sous réserve des droits du propriétaire et des tiers de bonne foi. Elle peut prononcer, à titre définitif ou pour dix ans au plus, l'interdiction du territoire français contre l'étranger condamné pour crime ou délit grave, par décision motivée au regard de sa situation personnelle et familiale. »

**Art. 14 (réécrit)**
« En cas de récidive légale de crime, de délit violent ou de trafic de stupéfiants, la peine d'emprisonnement prononcée ne peut être inférieure à la moitié du maximum encouru, puis aux deux tiers à compter de la deuxième récidive, sauf décision spécialement motivée au regard des circonstances de l'infraction, de la personnalité de l'auteur ou de ses garanties de réinsertion.
Pour les crimes de violences volontaires ayant entraîné la mort, de viol, de trafic de stupéfiants en bande organisée et de terrorisme, une période de sûreté des deux tiers s'applique de plein droit ; la juridiction peut, par décision spéciale, la réduire ou la porter aux neuf dixièmes. »

**Art. 15 (réécrit)**
« La peine d'emprisonnement ferme est mise à exécution sans aménagement automatique ab initio. La juridiction de jugement peut toutefois, par décision motivée, aménager la peine inférieure ou égale à un an.
Le juge de l'application des peines peut accorder des réductions de peine dans la limite de trois mois par année d'incarcération, au regard de la conduite du condamné et de ses efforts d'indemnisation des victimes, appréciés selon ses ressources.
La libération conditionnelle demeure régie par le Code pénitentiaire. »

**Art. 16 (réécrit)**
« Les peines prononcées pour des infractions en concours s'exécutent cumulativement dans la limite du maximum légal le plus élevé majoré de moitié, sauf confusion totale ou partielle ordonnée par décision motivée.
Toute condamnation à une peine privative de liberté sans sursis pour un crime ou un délit commis pendant le délai d'épreuve emporte révocation du sursis antérieur, sauf décision contraire spécialement motivée. »

**Art. 17 (complété)** — « … sur une personne dépositaire de l'autorité publique ou chargée d'une mission de service public, dans l'exercice ou du fait de ses fonctions, lorsque cette qualité est apparente ou connue de l'auteur… »

**Art. 18 (réécrit)** — « Le produit des confiscations est affecté, par l'organisme public de gestion des avoirs saisis et confisqués, à l'indemnisation des victimes de l'infraction titulaires d'une décision exécutoire, par priorité sur les créances de l'État et après les droits des tiers de bonne foi. »

**Art. 19-1 (nouveau) — Régime de la prescription**
Le délai de prescription de l'action publique court du jour de la commission de l'infraction.
Pour les infractions occultes ou dissimulées, il court du jour où l'infraction est apparue et a pu être constatée dans des conditions permettant l'exercice de l'action publique, sans pouvoir excéder douze ans pour les délits et trente ans pour les crimes à compter de la commission.
Le délai est interrompu par tout acte d'enquête, d'instruction ou de poursuite, et suspendu par tout obstacle insurmontable.
Les peines se prescrivent par vingt ans pour les crimes, six ans pour les délits et trois ans pour les contraventions, à compter de la décision définitive.

**Art. 21 (complété)** — « … Le génocide, les crimes contre l'humanité et, à l'article 71, les crimes de guerre s'entendent au sens des articles 6, 7 et 8 du Statut de Rome de la Cour pénale internationale ; la qualité officielle de l'auteur n'exonère pas de sa responsabilité. »

**Art. 28 (réécrit)** — « Les menaces de mort ou de crime, réitérées ou matérialisées par un écrit, une image ou tout autre objet, ainsi que les propos ou comportements répétés, y compris par voie numérique ou par plusieurs personnes de manière concertée, ayant pour objet ou pour effet une dégradation des conditions de vie se traduisant par une altération de la santé physique ou mentale, sont punis de trois ans d'emprisonnement et 45 000 € d'amende ; cinq ans si la victime est mineure ou conjointe ; dix ans en cas de suicide ou de tentative de suicide de la victime. »

**Art. 32 (réécrit)**
Est puni de vingt ans de réclusion criminelle tout acte de pénétration sexuelle ou bucco-génital commis par un majeur sur un mineur de quinze ans.
Sont punis de dix ans d'emprisonnement et 150 000 € d'amende :
- toute autre atteinte sexuelle d'un majeur sur un mineur de quinze ans ;
- la proposition sexuelle faite par voie électronique à un mineur de quinze ans ;
- la production, la diffusion, l'offre et l'importation d'images pédopornographiques.

La détention ou la consultation habituelle de ces images est punie de cinq ans d'emprisonnement et 75 000 € d'amende.
Toute condamnation entraîne l'inscription au FIJAIS dans les conditions du Code de procédure pénale.

**Art. 35 (réécrit)**
« La traite des êtres humains, le travail forcé et la servitude sont punis de dix ans d'emprisonnement. La traite et le travail forcé sont punis de vingt ans de réclusion lorsqu'ils sont commis sur mineur, en bande organisée ou avec mise en danger de la vie. La réduction en esclavage est punie de vingt ans de réclusion.
L'usage sciemment des services d'une victime de traite est puni de cinq ans d'emprisonnement.
Les victimes de traite peuvent être dispensées de peine pour les infractions qu'elles ont été contraintes de commettre. »

**Art. 38 (fin réécrite)** — « … ; l'évacuation du domicile ou du local occupé est ordonnée par le préfet sur demande du propriétaire ou de l'occupant légitime, après mise en demeure d'exécuter dans un délai de vingt-quatre heures, sous le contrôle du juge administratif saisi en référé. »

**Art. 39 (complété)** — « … ainsi que la diffusion, sans le consentement de la personne, d'un enregistrement ou d'une image à caractère sexuel la concernant (deux ans d'emprisonnement et 60 000 €). Le secret professionnel s'entend de celui auquel est tenue une personne en vertu de son état, de sa profession, ou d'une fonction ou mission temporaire. »

**Art. 41 (précisé)** — « … fondé sur l'origine, le sexe, la situation de famille, la grossesse, l'apparence physique, le handicap, l'état de santé, l'orientation sexuelle, l'identité de genre, l'âge, les opinions politiques, les activités syndicales, l'appartenance vraie ou supposée à une ethnie, une nation, une prétendue race ou une religion déterminée. »

**Art. 42 (complété)** — « … Sont punies d'un an d'emprisonnement et 45 000 € d'amende l'incitation publique à la violence ou à la haine, ainsi que l'apologie, la négation ou la banalisation grossière publiques des crimes visés aux articles 21 et 71, lorsqu'elles visent un groupe ou une personne en raison des motifs de l'article 17 et sont de nature à inciter à la violence ou à la haine. La diffamation et l'injure demeurent régies par la loi du 29 juillet 1881 sur la liberté de la presse. »

**Art. 50 (fin réécrite)** — « … portés à dix ans d'emprisonnement en cas d'incendie ou d'explosif, et à vingt ans de réclusion criminelle lorsque l'infraction a entraîné une mutilation ou une infirmité permanente, trente ans en cas de mort. »

**Art. 51 (complété)** — « … Est puni de cinq ans d'emprisonnement le fait de produire, détenir, céder ou mettre à disposition, sans motif légitime, un outil ou programme conçu pour commettre ces infractions. Les peines sont respectivement de trois ans (accès), cinq ans (altération ou entrave) et sept ans (rançongiciel). »

**Art. 57 (complété)** — « … sont notamment incriminés le fait de recevoir un entraînement, de se déplacer ou de tenter de se déplacer à l'étranger à des fins terroristes, et l'apologie publique du terrorisme (cinq ans ; sept ans en ligne). Les victimes bénéficient de l'assistance et de l'indemnisation prévues par la loi. »

**Art. 58 (complété)** — « … La violation intentionnelle des mesures restrictives de l'Union européenne est punie de cinq ans d'emprisonnement et 750 000 € d'amende, portés à l'équivalent de dix fois la valeur des fonds ou biens en cause. »

**Art. 60 (réécrit)** — « Le fait de participer sciemment à une bande organisée au sens de l'article 3-1, en vue de préparer des crimes ou des délits graves, est puni de dix ans d'emprisonnement, et de vingt ans de réclusion pour celui qui la dirige ou l'organise. Les modalités d'affectation dans un quartier de haute sécurité relèvent du Code pénitentiaire. »

**Art. 62** — supprimer « ferme » ; insérer « dans l'exercice ou du fait de ses fonctions, lorsque cette qualité est apparente ou connue de l'auteur ».

**Art. 72-1 (nouveau) — Infractions environnementales (dir. 2024/1203)**
Est puni de cinq ans d'emprisonnement et 1 000 000 € d'amende le fait, en violation d'une obligation prévue par le droit de l'Union ou par la loi, et causant ou susceptible de causer la mort, une atteinte grave à la santé des personnes ou un dommage substantiel à l'air, à l'eau, au sol, à la faune ou à la flore, de commettre l'un des actes suivants :
1° rejeter, émettre ou introduire des substances ;
2° collecter, transporter, traiter ou transférer des déchets ;
3° exploiter une installation dangereuse ;
4° détruire ou commercialiser des spécimens d'espèces protégées, ou des bois illégalement récoltés ;
5° mettre sur le marché ou utiliser des produits chimiques, biocides, mercure, gaz fluorés ou OGM ;
6° rejeter depuis un navire.

Les peines sont portées à dix ans et 4 500 000 € lorsque l'infraction cause la mort d'une personne ou un dommage étendu, durable ou irréversible à un écosystème.

**Art. 73 (complété)** — « … Le présent article s'impose au pouvoir réglementaire ; il ne porte pas atteinte aux incriminations prévues par les autres codes et lois. »

**Art. 75 (complété)** — « … sous forme de données agrégées et anonymisées. »

**Art. 76 (complété)** — « … Les dispositions des codes et lois en vigueur auxquelles ils se substituent demeurent applicables jusqu'à l'entrée en vigueur de ces codes. »

**Art. 78 (réécrit)** — « Les incriminations d'origine européenne sont transposées avec précision, sans aller au-delà de ce qu'exige l'effet utile du droit de l'Union. »

**Art. 79 (réécrit)** — « Sous réserve de l'article 79-1, les articles de la partie législative du Code pénal antérieur sont abrogés. Les incriminations prévues par d'autres codes et lois, ainsi que la loi du 29 juillet 1881, ne sont pas affectées. »

**Art. 79-1 (nouveau) — Dispositions transitoires**
Jusqu'à l'entrée en vigueur des dispositions correspondantes du Code de procédure pénale minimal et du Code pénitentiaire minimal, demeurent applicables les dispositions du Code pénal antérieur relatives :
- au sursis simple et probatoire ;
- au travail d'intérêt général, à la détention à domicile sous surveillance électronique et à la semi-liberté ;
- aux peines complémentaires et à l'interdiction de séjour ;
- au suivi socio-judiciaire ;
- à la responsabilité pénale des mineurs.

Les infractions commises avant l'entrée en vigueur du présent code restent poursuivies sous leur qualification antérieure, la peine la plus douce étant seule applicable.

**Art. 80 (réécrit)** — « Le présent code entre en vigueur le premier jour du sixième mois suivant sa promulgation, et au plus tôt à la date d'entrée en vigueur du Code de procédure pénale minimal. »

## 3. Verdict

**80 articles actuels → 84 articles V2** (+4 : art. 3-1, 19-1, 72-1 et 79-1) ; environ 30 articles sont précisés sans création de structure nouvelle.

**Failles critiques neutralisées : 8/8 tickets traités.** Sont couverts les 3 critiques constitutionnels (vide d'abrogation, légalité, automatismes d'exécution) et les 3 manquements UE (2024/1203, 2017/541 et 2011/36, décision-cadre 2008/913).

Risques résiduels assumés :
- tentative de tout délit (art. 6) ;
- présomption de légitime défense (art. 9, risque contentieux CEDH faible) ;
- capacité carcérale, renvoyée au recours prévu par le CPP.
