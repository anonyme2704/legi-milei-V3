# Audit Red Team / Blue Team — Code général de la fonction publique minimal (V1.0 — 50 articles)

- **Articles actuels** : 50 (remplace 4,239 art. LEGI)
- **Coût API réel** : **$0.3008** (RT `$0.0541` · BT `$0.2467`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM – PASSE 1 : 6 tickets priorisés**

**T-01 | CC | CRITIQUE | Art. 50 (+ 1, 15, 31, 34, 43)**
Faille : l'art. 50 déclare l'ensemble du code « loi ordinaire », ce qui est juridiquement inopérant. Une loi ordinaire ne peut pas fixer sa propre nature. Le code touche des matières relevant de la loi organique (LOLF, art. 34 al. 18 : plafond d'emplois, art. 44) et de l'art. 34 C. (garanties fondamentales des fonctionnaires, droit syndical, droit de grève, principes de la sécurité sociale). Le contrôle de constitutionnalité s'opère matière par matière. Le renvoi au « Code du travail minimal » et au « Code de la sécurité sociale minimal » (art. 15, 16, 23, 31, 32, 43), qui sont des codes non précisés, crée un risque d'incompétence négative. Rien n'est dit sur la validité de ces renvois ni sur l'existence de ces codes.
Base : art. 34 et 46 C. ; art. 61 C. ; CC 2019-790 DC (compétence du législateur sur les garanties des fonctionnaires) ; jurisprudence sur l'incompétence négative.

**T-02 | CC | CRITIQUE | Art. 1, 3, 8, 47 (+ 10)**
Faille : le statut est réservé aux emplois régaliens, y compris pour les enseignants, soignants et administrations sociales. Cela pose une difficulté sur le principe d'égalité et sur les garanties de l'indépendance. Cette indépendance est un PFRLR pour les professeurs d'université (CC 83-165 DC) et fait l'objet d'une garantie constitutionnelle pour les magistrats (art. 64-65 C.). L'art. 8 permet de révoquer à discrétion des dirigeants « en cas de non-atteinte des objectifs », sans critère ni procédure. Cela porte atteinte à la neutralité du service public et aux droits de la défense. L'art. 47 laisse aux fonctionnaires en poste un traitement « acquis » mais le soumet aux art. 21-23 et 32 (régression sur les droits acquis), sans étude d'impact, sans garantie légale de compensation ni de dispositif transitoire.
Base : art. 6 DDHC ; art. 16 DDHC (garanties des droits) ; art. 64-65 C. ; PFRLR de l'indépendance des professeurs ; principe d'égalité.

**T-03 | COM | HAUTE | Art. 6, 21, 24, 27, 33, 39 (+ 36)**
Faille : plusieurs directives sont incomplètes ou mal transposées.
- Dir. 2003/88 : l'art. 21 évoque le « plafond moyen de 48 h » sans fixer de repos quotidien (11 h), de repos hebdomadaire (24 h), de plafond journalier de 10 h ni de pause. Il n'y a pas de période de référence ni de régime des astreintes (CJUE Matzak, C-518/15). Le rachat de congés (art. 24) au-delà de 4 semaines est permis, mais la jurisprudence interdit le rachat du minimum de 4 semaines. La rédaction doit le garantir expressément.
- Dir. 1999/70 : l'art. 6 transpose mal la clause 5. La requalification « au-delà de 3 ans » sans règle sur les CDD successifs ni sur les contrats de projet est insuffisante et reste fragile.
- Dir. 2008/104 (intérim) : l'art. 39 autorise un « recours libre » sans respecter les motifs de recours justifiés (art. 5 et 4).
- Dir. 2001/23 : l'art. 34-35 sur l'externalisation et la reprise de personnel ne prévoit rien sur le transfert d'entreprise ni le maintien de la rémunération des agents transférés.
- Dir. 98/59 (licenciements collectifs) : les art. 32 et 38 ne prévoient pas l'information-consultation.
Base : dir. 2003/88/CE ; 1999/70/CE cl. 5 ; 2008/104/CE ; 2001/23/CE ; 98/59/CE.

**T-04 | AVO | HAUTE | Art. 13, 14, 20, 12, 42**
Faille : il y a des vides de sanctions et des contournements.
- L'art. 13 supprime toute autorisation de cumul et ne conserve que le « conflit d'intérêts avéré » : une preuve impossible a priori, d'où un contournement du devoir d'exclusivité. L'art. 13 cite la dir. 2019/1152 en omettant son art. 9 §2 (limites objectives).
- L'art. 20 restreint le pantouflage, ce qui entre en contradiction avec les exigences de l'art. 432-13 du Code pénal, qui n'est pas abrogé mais est vidé de son contenu. Le texte ne précise pas les sanctions administratives (retraite, nullité) ni le contrôle effectif de la HATVP.
- L'art. 14 ne prévoit ni sanction des représailles, ni charge de la preuve renversée (art. 21 dir.), ni nullité des sanctions. Il manque aussi l'aménagement pour les petites communes.
- L'art. 42 supprime le conseil de discipline, mais aucun délai de prescription n'est fixé ni aucune voie de recours gracieux. Une annulation systématique pour vice de procédure est possible.
Base : dir. 2019/1937 art. 19-21 ; dir. 2019/1152 art. 9 ; art. 432-12, 432-13 C. pén. ; principe des droits de la défense.

**T-05 | TERRAIN | HAUTE | Art. 49, 50, 47, 46 (+ 3, 31)**
Faille : l'abrogation sèche des 4 239 articles et des « décrets statutaires contraires » (art. 49) avec une entrée en vigueur à 6 mois (art. 50) crée un vide opérationnel.
- Plus aucun texte ne fixe la gestion des fonctionnaires maintenus (positions, détachement, congés, pensions civiles). Pourtant, l'art. 47 les maintient en poste.
- Le sort des statuts spéciaux (magistrats, militaires, policiers) n'est pas réglé : le statut des magistrats relève de la loi organique.
- Les effets de bord sur les codes existants (Code de la sécurité sociale, Code des pensions, Code de la défense, CGCT, Code de l'éducation, Code de la santé publique) ne sont pas traités. Aucune table de concordance n'est prévue.
- Il n'y a pas de dispositif pour ceux qui n'ont pas opté entre deux régimes de retraite (art. 31) ni pour les caisses CNRACL et SRE.
- L'art. 3 supprime les corps sans règle de classement ni d'équivalence pour la mobilité ou les concours.
Base : sécurité juridique ; art. 34 C. ; ordonnance statutaire de 1958 sur la magistrature ; CGCT.

**T-06 | CC | MOYENNE | Art. 15, 16, 34, 35 (angle nouveau)**
Faille : l'art. 15 met en place une obligation de déclaration individuelle 48 h avant la grève, étendue à la « sécurité, santé, accueil scolaire, transports » sans définir ces services. C'est une atteinte au droit de grève (al. 7 du Préambule de 1946), qui exige la conciliation avec la continuité du service public. Elle est jugée de façon différente selon les secteurs : le préavis individuel de 48 h n'existe aujourd'hui que dans le transport (loi de 2007 et loi de 2019 sur l'éducation). La retenue « sans possibilité de récupération » ne distingue pas la grève de la simple absence. L'art. 35 contraint le CNFPT et les centres de gestion à devenir concurrentiels : cela pose une question d'égalité entre collectivités et de compétence, ainsi qu'une atteinte à l'art. 72 C. sur la libre administration (art. 34 de la Constitution), puisque l'art. 34 impose aussi des services obligatoires. De plus, la prestation de formation obligatoire de l'art. 30 n'est plus financée.
Base : Préambule de 1946 al. 6-7 ; art. 72 et 72-2 C. ; CC 2007-556 DC ; CC 2019-790 DC.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# Passe 2 : arbitrage Blue Team sur le Code général de la fonction publique minimal

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécrire l'art. 50 (supprimer l'autoqualification et créer une clause de renvois). Réécrire l'art. 44 (renvoi à la LOLF). | Une loi ordinaire ne fixe pas sa propre nature (art. 46 C.). Le plafond d'emplois relève de la LOLF (art. 7 et 34). Un renvoi à des codes inexistants crée un risque d'incompétence négative. |
| **T-02** | **ACCEPTER (partiel)** | Art. 1 : garantie d'indépendance pour les enseignants-chercheurs. Art. 8 : procédure contradictoire avant révocation. Le grief tiré de l'art. 47 est **REJETÉ**. | PFRLR (CC 83-165 DC). Art. 16 DDHC : les droits de la défense valent pour toute mesure prise en considération de la personne. Le fonctionnaire est en situation légale et réglementaire et n'a aucun droit acquis au maintien de son statut. La différence régalien / non régalien est justifiée par une différence de situation. |
| **T-03** | **ACCEPTER (partiel)** | Préciser les art. 21, 24, 6 et 34. Le grief sur la dir. 2008/104 est **REJETÉ**. Le grief sur la dir. 98/59 est **REJETÉ**. Le plafond de 10 h par jour est **REJETÉ**. | Sont acceptés : repos de 11 h et de 24 h, pause et définition du temps de travail (2003/88, Matzak) ; contournement possible de la limite de 3 ans (1999/70, clause 5) ; externalisation d'une activité économique couverte par la dir. 2001/23. Sont rejetés : la dir. 2008/104 n'impose aucun motif de recours ; la dir. 98/59 exclut les administrations publiques (art. 1 §2 b) ; le plafond de 10 h par jour n'existe pas dans la directive (surtransposition). |
| **T-04** | **ACCEPTER (partiel)** | Art. 13 : déclaration simple, sans autorisation. Art. 20 : délai aligné sur 3 ans. Art. 14 : renvoi à la loi Sapin II. Art. 42 : prescription de 3 ans. Le recours gracieux est **REJETÉ**. | Le critère de conflit « avéré » expose à l'art. 432-12 C. pén. L'écart entre 2 ans (HATVP) et 3 ans (art. 432-13 C. pén.) crée un piège pénal. Les art. 19 à 21 de la dir. 2019/1937 ne sont pas transposés dans le code. L'absence de prescription est source d'insécurité. Le recours gracieux, lui, est facultatif de droit commun. |
| **T-05** | **ACCEPTER** | Créer un **nouvel article 51** (régime de survie des titulaires, retraites, statuts organiques). Réserve à l'art. 49. Classification renvoyée à un décret (art. 3). | Faille opérationnelle réelle : l'art. 47 maintient des titulaires sans plus aucune règle de gestion. Le statut des magistrats relève de l'ordonnance organique n° 58-1270, intouchable par une loi ordinaire. |
| **T-06** | **ACCEPTER (partiel)** | Art. 15 : énumération limitative des services, retenue proportionnelle, réquisition pour le secteur de la santé. Le grief sur les art. 35 et 30 est **REJETÉ**. | La déclaration individuelle de 48 h a été validée seulement dans des secteurs définis (CC 2007-556 DC pour les transports, CC 2008-569 DC pour l'accueil scolaire) ; une liste indéterminée est censurable (CC 87-230 DC sur la proportionnalité de la retenue). En revanche, le caractère facultatif du CNFPT renforce la libre administration (art. 72 C.), et le CPF est financé. |

## 2. Textes normatifs prêts à insérer

**Art. 1, nouvelle phrase finale**
> « Les enseignants-chercheurs, quel que soit leur mode de recrutement, bénéficient de la garantie d'indépendance dans l'exercice de leurs fonctions d'enseignement et de recherche ; leur évaluation et leur recrutement relèvent d'instances composées majoritairement de pairs. Le statut des magistrats de l'ordre judiciaire demeure régi par l'ordonnance n° 58-1270 du 22 décembre 1958 portant loi organique. »

**Art. 8, après « objectifs »**
> « …révocables pour non-atteinte des objectifs fixés par écrit lors de la nomination, après communication des motifs et mise à même de l'intéressé de présenter ses observations. Le présent article s'applique sans préjudice de l'article 13 de la Constitution et des emplois à la décision du Gouvernement. »

**Art. 6, seconde phrase remplacée**
> « Les contrats à durée déterminée ne peuvent répondre qu'à un besoin temporaire ou à un projet identifié. Ils sont requalifiés de plein droit en contrat à durée indéterminée lorsque leur durée cumulée excède trois ans sur le même emploi ou sur des fonctions de même nature auprès du même employeur, les interruptions de moins de quatre mois n'interrompant pas le décompte. »

**Art. 21, alinéa ajouté**
> « Tout agent bénéficie d'un repos quotidien de onze heures consécutives, d'un repos hebdomadaire de vingt-quatre heures consécutives s'ajoutant au repos quotidien, et d'une pause dès que le temps de travail quotidien excède six heures. Le plafond de quarante-huit heures s'apprécie sur une période de référence n'excédant pas quatre mois. Constitue du temps de travail toute période durant laquelle l'agent est à la disposition de l'employeur et tenu de répondre dans un délai qui restreint significativement la libre gestion de son temps, au sens de la directive 2003/88/CE. »

**Art. 24, phrase ajoutée**
> « Les quatre semaines de congés annuels minimales ne peuvent être remplacées par une indemnité financière, sauf en cas de fin de la relation de travail ; les congés non pris pour cause de maladie sont reportés. »

**Art. 34, phrase ajoutée**
> « En cas d'externalisation d'une activité à un opérateur privé, les contrats des agents affectés à cette activité sont transférés au repreneur avec maintien de leurs droits, dans les conditions de l'article L. 1224-1 du code du travail transposant la directive 2001/23/CE. »

**Art. 13, remplacement de « sous la seule réserve d'absence de conflit d'intérêts avéré »**
> « …sous réserve d'une déclaration écrite préalable à son employeur, qui ne peut s'y opposer que pour un motif objectif tiré d'un conflit d'intérêts au sens de l'article 2 de la loi n° 2013-907 du 11 octobre 2013, de la confidentialité, de la santé et la sécurité, ou de l'intégrité du service public, conformément à l'article 9, paragraphe 2, de la directive (UE) 2019/1152. »

**Art. 14, phrase ajoutée**
> « Les chapitres II et III de la loi n° 2016-1691 du 9 décembre 2016 s'appliquent aux agents publics, notamment l'aménagement de la charge de la preuve, la nullité des mesures de représailles et les sanctions prévues à son article 13. »

**Art. 20, remplacement de « deux ans »**
> « …à un délai de trois ans, aligné sur l'article 432-13 du code pénal… » 

Ajout en fin d'article : « L'avis d'incompatibilité de la Haute Autorité lie l'administration ; sa méconnaissance entraîne la résiliation du contrat irrégulièrement conclu. »

**Art. 42, phrase ajoutée**
> « Aucune procédure disciplinaire ne peut être engagée au-delà d'un délai de trois ans à compter de la connaissance par l'employeur de la réalité, de la nature et de l'ampleur des faits ; ce délai est interrompu par l'engagement de poursuites pénales. »

**Art. 15, rédaction intégrale**
> « Le droit de grève s'exerce dans le respect de la continuité des services publics. L'absence de service fait pour fait de grève entraîne une retenue sur rémunération à due proportion de sa durée, sans compensation. Dans les seuls services d'accueil des élèves des écoles maternelles et élémentaires, de transport public régulier de voyageurs et de surveillance pénitentiaire non statutaire, les agents dont la présence conditionne le service déclarent leur participation au moins quarante-huit heures à l'avance. Dans les établissements de santé, la continuité est assurée par voie d'assignation motivée des agents strictement nécessaires à la sécurité des patients. »

**Art. 44, rédaction intégrale**
> « Le plafond des autorisations d'emplois de l'État et de ses opérateurs est fixé par la loi de finances dans les conditions prévues par la loi organique n° 2001-692 du 1er août 2001. »

**Art. 49, ajout final**
> « …sous réserve de l'article 51 et sans préjudice des dispositions de nature organique. »

**Art. 50, rédaction intégrale**
> « Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation. Les renvois au "Code du travail minimal" et au "Code de la sécurité sociale minimal" s'entendent du code du travail et du code de la sécurité sociale en vigueur. Les références au code général de la fonction publique figurant dans d'autres textes s'entendent des dispositions correspondantes du présent code ou, pour les titulaires, de l'article 51. »

**Nouvel article 51 — Régime transitoire des fonctionnaires titulaires**
> « I. Les fonctionnaires titulaires à la date d'entrée en vigueur du présent code demeurent régis, pour les positions statutaires, les congés, la mobilité, le reclassement et la discipline, par les dispositions du code général de la fonction publique et de leurs statuts particuliers dans leur rédaction antérieure, en tant qu'elles ne sont pas contraires aux articles 21 à 23, 32 et 42.
> II. Les droits à pension acquis avant cette date restent liquidés selon le code des pensions civiles et militaires de retraite et les règles de la CNRACL, dont les régimes sont maintenus en extinction. L'article 31 ne s'applique qu'aux périodes postérieures.
> III. Un décret en Conseil d'État fixe, dans un délai de six mois, la classification par métiers et niveaux prévue à l'article 3 et les équivalences avec les corps et grades antérieurs. »

## 3. Verdict

`50 articles actuels -> 51 articles V2` (1 seul article nouveau ; 13 articles précisés).

Failles critiques neutralisées : 2 sur 2 (nature normative et renvois ; vide de gestion des titulaires). Failles hautes : 3 sur 3, neutralisées en partie ; 6 griefs sont rejetés comme surtranspositions ou inopérants. Risque résiduel à ajouter au registre (R-FP-05) : un contrôle de proportionnalité de la rétroactivité des art. 21 et 32 sur les titulaires, faible au regard de la jurisprudence sur la situation statutaire.
