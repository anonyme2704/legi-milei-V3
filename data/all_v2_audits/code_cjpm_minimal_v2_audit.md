# Audit Red Team / Blue Team — Code de la justice pénale des mineurs minimal

- **Articles actuels** : 45 (remplace 471 art. LEGI)
- **Coût API réel** : **$0.3106** (RT `$0.0571` · BT `$0.2535`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM : PASSE 1 (6 tickets priorisés)

**T-01 | CC | CRITIQUE | Art. 2, 3, 13 (et 15, 16)**
**Faille :** L'art. 3 autorise, dès dix ans, un « placement en établissement fermé » et un couvre-feu pour des mineurs présumés non discernants (art. 2, qui fixe la présomption à treize ans). Il crée ainsi une sanction à caractère punitif contre un enfant réputé sans discernement. Cela contredit le principe de responsabilité, la présomption retenue par l'art. 2 et la PFRLR sur la spécialisation (le seuil de discernement jouant ici de manière incohérente). L'art. 3 ne fixe ni durée, ni critère de proportionnalité, ni contrôle de nécessité. L'art. 2 renvoie à la « compréhension manifeste » sans définir la charge de la preuve ni l'autorité chargée de l'établir. L'art. 15 permet un « placement immédiat en CEF en cas de manquement » dès la mise en cause, sans plafond de durée et sans juge intermédiaire (violation de la présomption d'innocence, de la liberté individuelle et de la proportionnalité de la privation de liberté).
**Base :** Art. 9 et 66 Const. ; Art. 8 DDHC ; CC 2002-461 DC ; CC 2011-635 DC ; CC 2019-778 DC (nécessité et proportionnalité) ; CEDH, *V. c. Royaume-Uni*.

**T-02 | CC | CRITIQUE | Art. 22, 21, 28, 27, 4**
**Faille :** Le cumul de trois automatismes écarte l'individualisation de la peine. Il s'agit de l'écartement « par principe » de l'excuse de minorité (art. 21), du plancher du tiers du maximum (art. 22) et du mandat de dépôt à l'audience (art. 28). Les motifs de dérogation de l'art. 22 (« garanties exceptionnelles d'insertion ») sont quasi inatteignables : la dérogation est vidée de sa substance, et le plancher réintroduit de fait ce que le Conseil a censuré en 2011. L'art. 4 est contradictoire : « réduite de moitié » à 13-16 ans, mais l'art. 21 ne vise que les plus de 16 ans, d'où un angle mort pour les 13-16 ans auteurs de crimes. La révocation « de plein droit » (art. 27) retire au juge toute appréciation de la gravité de la fugue ou de la violence. Le seuil « plus de seize ans » exclut aussi les mineurs d'exactement 16 ans.
**Base :** Art. 8 DDHC (nécessité, individualisation) ; CC 2007-554 DC (peines planchers, avec dérogation motivée suffisante) ; CC 2011-635 DC ; CC 2002-461 DC ; Art. 66 Const.

**T-03 | COM | HAUTE | Art. 13, 14, 24, 28, 15, 12 (et art. 19)**
**Faille :** La transposition de la directive 2016/800 est lacunaire. Rien sur l'**évaluation individuelle** obligatoire (art. 7 : avant l'acte d'accusation, avec exceptions limitées), sur l'enregistrement audiovisuel des interrogatoires (art. 9, qui ne couvre ici que la garde à vue et pas toutes les auditions), sur le **droit à la présence des parents à l'audience** et sur le **droit de comparaître en personne** (art. 16). Rien non plus sur la **limitation de la durée** de la détention provisoire (art. 10 et 11 : dernier recours, alternatives, réexamen). Le mandat de dépôt automatique à l'audience (art. 28) et le CEF révoqué de plein droit (art. 27) contredisent le dernier recours et l'exigence de l'**intérêt supérieur de l'enfant**. Dans l'art. 19, la liste des garanties « essentielles » exclut de la sanction des nullités des garanties pourtant issues de la directive (examen médical, évaluation, enregistrement), d'où le risque de non-conformité et d'absence de voie de recours effective (art. 18 de la directive).
**Base :** Dir. (UE) 2016/800 art. 6, 7, 9, 10, 11, 12, 16, 18 ; Charte UE art. 24 et 47.

**T-04 | CC | HAUTE | Art. 37, 9, 41**
**Faille :** L'art. 37 supprime tout effacement automatique des condamnations pour crime ou délit grave commis après seize ans, ce qui affaiblit le relèvement et le droit à l'oubli propres à la justice des mineurs. Le renvoi au **bulletin n° 1** pour toutes les condamnations de mineurs est disproportionné, d'autant que le B1 n'est accessible qu'aux autorités judiciaires. Le texte ne précise pas non plus son articulation avec la réhabilitation. L'art. 9 est contradictoire : la publication « anonyme » des condamnations à des fins statistiques est floue, avec un risque de réidentification, notamment dans les petits ressorts avec des données par tribunal (art. 41). Le champ des « délits graves » n'est pas défini (principe de légalité des délits et des peines et art. 34 Const., incompétence négative).
**Base :** Art. 34 Const. ; Art. 8 DDHC ; CC 2011-635 DC ; Art. 8 CEDH ; RGPD et directive (UE) 2016/680 (données de mineurs).

**T-05 | AVO | HAUTE | Art. 7, 8, 18, 17, 38, 5**
**Faille :** Plusieurs vices de forme et d'articulation ouvrent des moyens de nullité. (1) **Compétence :** l'art. 7 attribue au tribunal pour enfants les crimes des moins de seize ans, et l'art. 8 en fait une formation à deux assesseurs citoyens, alors que le juge des enfants est un magistrat et que le principe d'impartialité impose qu'il ne siège pas après avoir instruit ou ordonné des mesures (cumul des fonctions d'instruction et de jugement). L'art. 7 est muet sur ce point. La mention des « assesseurs citoyens formés » ne dit rien du statut, du recrutement ni du régime de récusation. La cour d'assises des mineurs « en formation professionnelle » (art. 8) soulève un grief de **jury populaire** et d'égalité devant la justice, avec un renvoi à des notions floues (« terrorisme et narcotrafic organisé »). (2) **Comparution à 72 h** (art. 18) : aucun cadre pour l'évaluation de personnalité réellement « immédiate », d'où un risque d'incompatibilité avec l'art. 14. (3) **Âge** (art. 5) : le refus de coopérer à des examens osseux est apprécié « souverainement », sans garanties ni prise en compte du doute qui profite au mineur.
**Base :** Art. 6 CEDH ; CC 2011-635 DC ; CC 2011-147 QPC (impartialité) ; Art. 16 DDHC ; Art. 388 CPP (doute) ; CC 2019-797 QPC (tests osseux).

**T-06 | TERRAIN | HAUTE | Art. 10, 16, 31, 29, 44, 45 (et 26, 40)**
**Faille :** Des blocages opérationnels sont prévisibles. (1) **Renvois à des codes « minimaux »** (art. 10) inexistants ou non coordonnés : pas de table de concordance, risque de vide juridique après abrogation de 471 articles et incertitude sur les mesures d'assistance éducative (ordonnance de 1945 / CJPM, art. 375 C. civ.). (2) **Délais irréalistes** (art. 16 : 15 à 30 jours ; art. 18 : 72 h ; art. 38 : 2 mois) sans moyens (juges des enfants, PJJ, places en CEF) ni sanction de leur dépassement. La limite « deux rappels à la loi » est difficile à contrôler faute d'un fichier partagé. (3) **Art. 31 (allocations)** : la mise sous tutelle ou la suspension d'allocations touche les ressources familiales, avec un risque d'atteinte au droit à une vie familiale normale et à l'intérêt de l'enfant. L'articulation avec le Code de la sécurité sociale (CSS) et la **tutelle aux prestations familiales** n'est pas faite. (4) **Art. 29** : la responsabilité « solidaire » des deux parents est incompatible avec le régime de l'art. 1242 C. civ. (responsabilité fondée sur l'exercice de l'autorité parentale, pas sur une solidarité intégrale), et la retenue sur revenus se heurte aux règles de saisie. (5) **Art. 40** : la gestion privée de lieux de privation de liberté est une délégation de fonctions régaliennes, avec un risque d'incompétence négative. (6) **Art. 45** : le décret « limité à 40 articles » ne peut pas régler seul les modalités de 45 articles ni les contentieux de la transition.
**Base :** Art. 34 et 37 Const. ; Art. 1242 C. civ. ; Art. 375 C. civ. ; CSS ; CC 2003-484 DC (fonctions régaliennes) ; CC 2008-562 DC ; Art. 12 DDHC (force publique).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM LÉGISTIQUE : arbitrage des tickets T-01 à T-06

## 1. Tableau de décision

| Ticket | Décision | Action | Justification (1 ligne) |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécriture des art. 2, 3 et 15 | Sanction privative de liberté contre un mineur présumé non discernant, sans durée ni juge : violation des art. 66 Const. et 8 DDHC et du PFRLR (CC 2002-461 DC : seules des mesures éducatives sont possibles avant 13 ans). |
| **T-02** | **ACCEPTER (partiel)** | Réécriture des art. 21, 22, 27 et 28 ; correction « seize ans révolus » | Le cumul des automatismes et une dérogation quasi inatteignable vident l'individualisation (CC 2007-554 DC, CC 2011-625 DC). Le grief d'« angle mort 13-16 ans » est **rejeté** : l'art. 4 maintient l'atténuation pour cette tranche d'âge. |
| **T-03** | **ACCEPTER** | Précision des art. 11, 13, 14, 19 et 24 | Les art. 7, 9, 10, 15, 16 et 19 de la directive 2016/800 ne sont pas transposés : risque de manquement (art. 258 TFUE) et d'inopposabilité. |
| **T-04** | **ACCEPTER (partiel)** | Précision des art. 9, 37 et 41 | Notion de « délit grave » indéfinie (incompétence négative, art. 34) et absence de tout effacement contraire au relèvement. L'inscription au B1 est **maintenue** (droit commun, accès réservé aux juridictions). |
| **T-05** | **ACCEPTER (partiel)** | Précision des art. 5, 7 et 8 | Impartialité (CC 2011-147 QPC) et garanties des examens osseux (CC 2018-768 QPC, la référence « 2019-797 » du ticket est erronée). La formation professionnelle est **maintenue** par renvoi à l'art. 706-25 et à la cour d'assises spéciale du CPP. Le grief contre l'art. 18 est **rejeté**, déjà couvert par l'art. 14 précisé. |
| **T-06** | **ACCEPTER (partiel)** | Précision des art. 10, 16, 29, 31, 40 et 45 | Ruptures inter-codes réelles (codes « minimaux », C. civ., CSS, saisie des rémunérations), fonctions régaliennes et plafond du décret non normatif. Le grief des délais irréalistes et du « fichier des rappels » est **rejeté** : c'est une question de moyens, et Cassiopée existe déjà. |

## 2. Textes normatifs (aucun nouvel article : précisions par substitution)

**Art. 2 — Seuil de discernement pénal à treize ans**
> Les mineurs de moins de treize ans sont présumés ne pas être capables de discernement. Cette présomption simple ne peut être renversée que par décision motivée du juge des enfants ou de la juridiction de jugement, au vu des éléments de l'enquête et du recueil de personnalité, la charge de la preuve incombant au ministère public. À compter de treize ans révolus, le mineur est présumé capable de discernement.

**Art. 3 — Mesures éducatives applicables de dix à treize ans**
> Le mineur âgé de dix à treize ans dont le discernement a été établi conformément à l'article 2 et qui a commis un crime, des violences ayant entraîné une incapacité totale de travail supérieure à huit jours, un trafic de stupéfiants ou des dégradations réitérées ne peut faire l'objet que de mesures éducatives. Le juge des enfants peut ordonner, par décision motivée au regard de la nécessité et de la proportionnalité, une mesure éducative judiciaire comportant réparation, interdiction de paraître ou interdiction d'aller et venir entre vingt-deux heures et six heures, pour une durée maximale d'un an, ou un placement en établissement éducatif non fermé pour une durée maximale de six mois renouvelable une fois. Aucune mesure privative de liberté ni placement en centre éducatif fermé ne peut être prononcé avant treize ans.

**Art. 15 — Contrôle judiciaire**
> […] obligation de scolarité ou de formation. En cas de manquement, le juge des enfants ou le juge des libertés et de la détention, saisi sans délai, peut, après débat contradictoire en présence de l'avocat, ordonner le placement en centre éducatif fermé du mineur d'au moins treize ans pour une durée de six mois au plus, renouvelable une fois par décision motivée.

**Art. 21 — Écartement de l'excuse de minorité dès seize ans**
> Pour le mineur âgé de seize ans révolus au moment des faits, la juridiction peut, par décision spécialement motivée au regard des circonstances de l'infraction, de la personnalité du mineur et de sa situation, écarter l'atténuation de peine lorsqu'il est déclaré coupable d'un crime, d'une atteinte volontaire à l'intégrité physique punie d'au moins cinq ans d'emprisonnement, d'un délit commis en bande organisée ou relevant des articles 222-34 à 222-39 du code pénal, d'un port d'arme de catégorie A ou B, ou d'un délit commis en état de récidive légale. Le tribunal pour enfants statue en formation collégiale.

*Corrélat :* à l'art. 4, les mots « écartée par principe dans les cas prévus à l'article 21, sous réserve de la faculté de rétablissement spécialement motivé » sont remplacés par « susceptible d'être écartée dans les conditions de l'article 21 ».

**Art. 22 — Peines minimales en cas de récidive**
> Lorsqu'un mineur âgé de seize ans révolus commet, en état de récidive légale, un crime ou l'un des délits mentionnés à l'article 21, la peine d'emprisonnement ne peut être inférieure au tiers de la peine encourue après application, le cas échéant, de l'atténuation. La juridiction peut prononcer une peine inférieure ou une peine autre que l'emprisonnement par décision spécialement motivée en considération des circonstances de l'infraction, de la personnalité de l'auteur ou des garanties d'insertion ou de réinsertion qu'il présente.

**Art. 27 — Manquements en centre éducatif fermé**
> Toute fugue, violence contre le personnel ou violation grave du règlement d'un centre éducatif fermé entraîne la saisine immédiate du juge, qui peut, après débat contradictoire en présence de l'avocat et par décision motivée au regard de la gravité du manquement, révoquer le placement et ordonner, dans les conditions de l'article 24, la détention provisoire ou la mise à exécution de l'emprisonnement.

**Art. 28 — Mandat de dépôt**
> Lorsque le tribunal pour enfants prononce une peine d'emprisonnement ferme d'au moins un an à l'encontre d'un mineur âgé de seize ans révolus, en état de récidive légale ou pour violences graves ou trafic de stupéfiants, il peut, par décision spécialement motivée au regard de la nécessité de l'incarcération, décerner mandat de dépôt à l'audience.

**Art. 11 — Information, présence des parents et comparution personnelle**, alinéa ajouté :
> Le mineur a le droit d'être accompagné du titulaire de la responsabilité parentale, ou à défaut d'un adulte approprié désigné par le juge, durant les audiences et, sauf intérêt contraire de l'enfant ou atteinte à la procédure, lors des auditions. Il comparaît en personne à son procès ; en cas d'absence, il bénéficie d'un nouveau procès conformément à l'article 379-4 du code de procédure pénale.

**Art. 13 — Garde à vue**, dernière phrase remplacée par :
> Les auditions de tout mineur suspect, y compris hors garde à vue lorsque l'infraction est punie d'emprisonnement, font l'objet d'un enregistrement audiovisuel. Un examen médical est de droit et le titulaire de la responsabilité parentale ainsi que l'avocat sont avisés sans délai.

**Art. 14 — Évaluation individuelle et contrôle de la privation de liberté**
> Avant l'engagement des poursuites devant la juridiction de jugement, et au plus tard avant le prononcé de la sanction, le mineur fait l'objet d'une évaluation individuelle de sa situation familiale, scolaire, sanitaire et personnelle, actualisée en cas de changement significatif. Toute privation de liberté avant jugement est une mesure de dernier recours, décidée par un juge pour la durée la plus brève possible et réexaminée d'office au moins tous les mois.

**Art. 19 — Nullités**
> Hors la violation des garanties relatives à l'assistance de l'avocat, à l'information des droits, à l'avis au titulaire de la responsabilité parentale, à l'examen médical, à l'enregistrement audiovisuel, à l'évaluation individuelle et à la séparation des adultes, aucune nullité […].

**Art. 24 — Détention provisoire**, phrase ajoutée :
> Elle ne peut excéder six mois en matière délictuelle et un an en matière criminelle, prolongeable une fois pour une même durée par décision motivée.

**Art. 9 — Publicité restreinte et identité**, la fin de l'article est remplacée par :
> […] interdite. Seules des données agrégées, ne permettant aucune réidentification directe ou indirecte, peuvent être publiées.

**Art. 37 — Casier judiciaire**
> Les condamnations prononcées contre un mineur sont inscrites au bulletin n° 1. Celles prononcées pour un crime ou l'un des délits mentionnés à l'article 21, commis après seize ans révolus, demeurent prises en compte pour la récidive pendant le délai de droit commun. Toute autre condamnation est effacée à l'expiration d'un délai de trois ans sans nouvelle condamnation. La réhabilitation et l'effacement sur décision de la juridiction demeurent régis par le code de procédure pénale.

**Art. 41 — Open data**, phrase ajoutée :
> Toute donnée portant sur un effectif inférieur à dix mineurs est occultée.

**Art. 5 — Détermination de l'âge**, les deux dernières phrases sont remplacées par :
> […] les examens radiologiques osseux ne peuvent être ordonnés qu'en l'absence de documents d'identité valables et lorsque l'âge allégué n'est pas vraisemblable, sur décision de l'autorité judiciaire et avec le consentement de l'intéressé, dans les conditions de l'article 388 du code civil. Leurs conclusions précisent la marge d'erreur et ne peuvent à elles seules établir la majorité ; le doute profite à l'intéressé. Le refus de s'y soumettre ne peut à lui seul fonder la majorité.

**Art. 7 — Juridictions spécialisées**, alinéa ajouté :
> Le juge des enfants qui a renvoyé l'affaire devant le tribunal pour enfants ou instruit celle-ci ne peut présider cette juridiction.

**Art. 8 — Composition des juridictions**
> […] assisté de deux assesseurs désignés dans les conditions des articles L. 251-3 et L. 251-4 du code de l'organisation judiciaire et récusables dans les conditions de l'article 668 du code de procédure pénale. […] ou statue sans jurés, dans les conditions de l'article 706-25 du code de procédure pénale, pour les crimes mentionnés à l'article 706-16 et ceux mentionnés à l'article 706-27 du même code.

**Art. 10 — Articulation inter-codes**
> Sous réserve des règles propres au présent code, le code pénal, le code de procédure pénale et le code pénitentiaire, dans leur rédaction en vigueur, s'appliquent aux mineurs. Les mesures d'assistance éducative demeurent régies par les articles 375 à 375-9 du code civil.

**Art. 16 — Réponse pénale immédiate**, phrase ajoutée :
> Le dépassement de ces délais n'entache pas la régularité de la procédure.

**Art. 29 — Responsabilité civile des parents**
> Les père et mère exerçant l'autorité parentale sont tenus in solidum, dans les conditions de l'article 1242 du code civil, à la réparation intégrale du dommage causé par leur enfant mineur. Le recouvrement s'effectue sur titre exécutoire, y compris par saisie des rémunérations dans les conditions des articles L. 3252-1 et suivants du code du travail.

**Art. 31 — Prestations familiales**
> En cas de carence constatée conformément à l'article 30, le juge des enfants peut ordonner la mesure judiciaire d'aide à la gestion du budget familial prévue à l'article 375-9-1 du code civil et à l'article L. 552-6 du code de la sécurité sociale. La suspension ciblée de la part afférente à l'enfant ne peut être ordonnée qu'après mise en demeure restée sans effet, pour une durée de six mois au plus, par décision motivée au regard de l'intérêt de l'enfant et des ressources du foyer.

**Art. 40 — Gestion des centres éducatifs fermés**, phrase ajoutée :
> Les missions de garde, de contrainte, d'usage de la force et de discipline demeurent exercées sous l'autorité et le contrôle des agents de l'État.

**Art. 45 — Entrée en vigueur**
> Le présent code entre en vigueur six mois après sa promulgation. Ses modalités d'application sont fixées par décret en Conseil d'État. Une ordonnance prise sur le fondement de l'article 38 de la Constitution dans un délai de quatre mois assure la coordination des dispositions législatives et la table de concordance.

## 3. Verdict

**45 articles actuels → 45 articles V2** (0 création, 26 articles précisés).
**11 failles critiques neutralisées** : 3 constitutionnelles du Livre I, 4 automatismes du Livre III, la transposition UE 2016/800, l'incompétence négative de l'art. 37 et 2 ruptures inter-codes (C. civ./CSS et CPP). Le risque résiduel sur les délais et les moyens (art. 16, 18, 38) est assumé et relève de la loi de programmation.
