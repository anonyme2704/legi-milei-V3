# Audit Red Team / Blue Team — Code de l'éducation minimal (V1.0 — 55 articles)

- **Articles actuels** : 55 (remplace 5,017 art. LEGI)
- **Coût API réel** : **$0.3149** (RT `$0.0599` · BT `$0.2550`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM — PASSE 1 (6 tickets priorisés)

**T-01 | CC | CRITIQUE | Art. 55 (et 1, 13, 14, 18, 25, 46, 54)**
Faille : l'art. 55 déclare l'ensemble du code « loi ordinaire », ce qui est inopérant : le législateur ne peut fixer lui-même la nature de ses dispositions. Plusieurs articles touchent des matières réservées à la loi organique (LOLF pour le chèque éducation et le vote des crédits, art. 48) ou relèvent de l'art. 34 (garanties fondamentales des fonctionnaires, création de catégories d'établissements publics). En outre, l'abrogation globale (art. 54), sans reprise des dispositions organiques existantes, crée un vide ou une incompétence négative. Le code n'est pas non plus conforme à l'objectif d'accessibilité et d'intelligibilité de la loi, car il renvoie à des « critères transparents » sans les définir.
Base : art. 34 et 46 C ; art. 47 C et LOLF 2001-692 ; CC 2005-512 DC (normativité) ; CC 99-421 DC (accessibilité).

**T-02 | CC | CRITIQUE | Art. 14, 15, 52, 53 (et 22, 18)**
Faille : le recrutement par contrat de droit commun et la fin de l'affectation nationale remettent en cause le statut des fonctionnaires. L'art. 52 ne protège que les titulaires en poste. Il ne dit rien du sort de leur affectation (le chef d'établissement peut-il refuser un titulaire ?), de leur carrière, de leur rémunération ni de leur reclassement, ce qui crée une rupture d'égalité et un risque de licenciement déguisé. Le principe d'égal accès aux emplois publics (art. 6 DDHC) et le concours restent sans réponse, et les « garanties fondamentales » (art. 34 C) sont renvoyées à un « Code du travail minimal » inexistant dans le périmètre. L'art. 22 (service minimum déclaratif à 48 h) touche au droit de grève (alinéa 7 du Préambule de 1946) sans conciliation explicite, et l'art. 18 supprime le conseil de discipline sans garanties procédurales suffisantes pour les exclusions définitives (droits de la défense, art. 16 DDHC).
Base : art. 6 et 16 DDHC ; alinéa 7 du Préambule de 1946 ; CC 79-105 DC (service minimum) ; art. L. 511-1 CGFP ; CC 2019-790 DC (contractuels).

**T-03 | COM | HAUTE | Art. 29, 28, 30, 31, 40 (et 2, 7)**
Faille : l'art. 29 ne mentionne que la directive 2016/801, sans traiter la directive Carte bleue (2021/1883) ni les passeports talents ou chercheurs. L'art. 30 vise la directive 2005/36/CE (qualifications professionnelles), alors que la reconnaissance académique relève de la Convention de Lisbonne, et la directive 2005/36 n'organise pas la reconnaissance académique des diplômes. L'art. 31 renvoie aux « standards ESG » comme accréditation « européenne » obligatoire, mais aucun mécanisme (agence inscrite à l'EQAR) n'est précisé. Pour l'art. 40, la suppression des OPCO et de la déduction intégrale doit être examinée au regard des aides d'État (art. 107 TFUE) et de la directive 2003/88 pour la durée du travail des apprentis mineurs (art. 38). L'art. 2 (chèque finançant des établissements privés « sociétés ») et l'art. 7 ne traitent pas de l'éventuelle qualification d'aide d'État ni de la TVA sur l'enseignement (art. 132 directive 2006/112). Le RGPD est absent des art. 11 et 37 (croisement de données fiscales, open data par établissement), alors qu'aucune base légale, analyse d'impact ni garantie d'anonymisation n'est prévue.
Base : directive 2021/1883 ; règlement 2016/679 (art. 6, 9, 35) ; art. 107 TFUE ; directive 2006/112/CE ; directive 94/33/CE (jeunes au travail).

**T-04 | AVO | HAUTE | Art. 6, 7, 49, 50, 51**
Faille : les sanctions manquent. L'art. 50 dépénalise les manquements déclaratifs sans sanction administrative de substitution (amende, fermeture, astreinte), si bien que l'ouverture sans déclaration, la fausse attestation incendie ou le non-respect du casier B2 n'ont plus de conséquence. L'art. 6 prévoit une déclaration « simple » avec un délai d'opposition non fixé, sans régime de silence, ni suspension, ni procédure de fermeture après ouverture. L'art. 7 accrédite « de plein droit » (ouvert depuis un an) sans organe de contrôle, sans critère de retrait ni voie de recours précisée. Les termes « principes républicains », « transparence financière » et « objectif de sécurité ou d'ordre public » sont trop vagues, donc contournables ou annulables pour incompétence négative. L'art. 51 supprime toute circulaire non fondée sur la loi, ce qui rend aussi inopérantes les circulaires interprétatives, dont les lignes directrices (jurisprudence Duvignères) sont pourtant justiciables. Enfin, l'art. 49 désigne le « juge compétent » sans organiser la dualité administratif/judiciaire.
Base : art. 8 DDHC (légalité des peines) ; art. 34 C (incompétence négative) ; CE Sect. 18 déc. 2002, *Duvignères* ; art. L. 521-1 CJA (référé-suspension).

**T-05 | TERRAIN | HAUTE | Art. 3, 4, 8, 13, 24, 53, 55**
Faille : les effets de bord inter-codes bloquent l'application. L'abrogation de 5 017 articles (art. 54) emporte la disparition de dispositions que d'autres codes (Code de l'action sociale et des familles pour le handicap/MDPH, Code du travail pour l'apprentissage, Code de la sécurité sociale, Code général des collectivités territoriales pour les compétences communes/départements/régions, Code pénal pour l'art. L. 131-8 sur l'absentéisme) visent par renvoi : il en résulte des renvois orphelins. Le statut de personne morale des établissements (art. 13) n'est pas articulé avec la propriété et la responsabilité des collectivités (art. 24) : qui est employeur, assureur, responsable en cas de sinistre ? L'art. 3 (liberté d'inscription « dans la limite des capacités », sans critère de départage) et l'art. 4 (accueil gratuit dès trois ans sans offre garantie) provoquent le contentieux de l'accès et le transport scolaire, sans compensation financière aux collectivités (art. 72-2 C). L'art. 8 (majoration handicap) ne tient pas compte de la décision de la CDAPH de la MDPH, ni du droit opposable à la scolarisation. Le calendrier de l'art. 55 (douze mois) contredit l'art. 53 (24 mois) et le décret d'application est une condition d'effectivité, avec risque d'application chaotique.
Base : art. 72-2 C ; CGCT ; CASF art. L. 241-6 ; art. 55 contre art. 53 ; Préambule 1946, alinéa 13.

**T-06 | CC | MOYENNE | Art. 9, 26, 27, 32, 36, 25**
Faille : l'art. 9 ne distingue pas le public du privé sous contrat bénéficiaire du chèque. Il en résulte une asymétrie : un établissement financé par fonds publics échappe à la laïcité et au « caractère propre » encadré (loi Debré), sans régime clair. L'art. 25, qui garantit la liberté académique « de manière absolue », est contradictoire avec l'art. 36 (sanctions) et avec les limites d'ordre public (CC 83-165 DC admet l'indépendance des enseignants-chercheurs mais dans le respect des principes de la tradition républicaine). L'art. 26 (sélection libre en licence) et l'art. 27 (droits libres) reprennent la jurisprudence 2019-809 QPC, mais la sélection libre à l'entrée de la licence heurte le droit à la poursuite d'études des bacheliers (L. 612-3 CE), à traiter hors QPC : aucun critère de non-discrimination n'est fixé, et le recours (art. 49) ne couvre pas le refus d'admission. L'art. 32 (fin du CNU) fragilise le statut des enseignants-chercheurs titulaires (PFRLR d'indépendance, CC 84-128 DC) en laissant la promotion à la discrétion des seuls organes locaux, sans organe de garantie ni collège de pairs statutaire.
Base : CC 83-165 DC ; CC 84-128 DC ; PFRLR d'indépendance des professeurs d'université (CC 93-322 DC) ; art. 6 DDHC ; art. L. 612-3 C. éduc. (abrogé en cas d'adoption).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Arbitrage Blue Team

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécrire les art. 48 et 55. Le critère de l'art. 3 est traité en T-05. | L'autoqualification « loi ordinaire » n'a aucune portée normative (CC 2005-512 DC). L'interdiction des taxes affectées relève de la LOLF, et une loi ordinaire ne peut pas lier les lois de finances futures. |
| **T-02** | **ACCEPTER (partiel)** | Réécrire les art. 14, 18 et 52. **Rejet** sur l'art. 22. | Le renvoi à un « Code du travail minimal » hors périmètre est orphelin. Il manque le recrutement sur capacités (art. 6 DDHC) et les droits de la défense pour l'exclusion définitive. Le 48 h a déjà été validé (CC 2008-569 DC). |
| **T-03** | **ACCEPTER (partiel)** | Réécrire les art. 30, 31 et 37, et préciser les art. 11 et 38. **Rejet** sur Carte bleue, aides d'État et TVA. | L'art. 30 vise une directive inadaptée et l'art. 31 ne désigne aucune agence. Le croisement fiscal est sans base RGPD. En revanche, l'enseignement financé dans un système national n'est pas une activité économique (CJCE *Humbel*, C-263/86 ; *Wirth*, C-109/92), la déduction générale ne constitue pas une mesure sélective et la TVA relève du CGI. |
| **T-04** | **ACCEPTER (partiel)** | Réécrire les art. 6, 7 et 50. **Rejet** sur les art. 49 et 51. | La dépénalisation sans sanction de substitution laisse les manquements sans conséquence. Les délais et les cas de retrait sont absents. L'art. 51 reprend déjà la solution *Duvignères*, et la dualité de juridiction se règle selon la nature de l'acte. |
| **T-05** | **ACCEPTER** | Réécrire les art. 3, 8, 13 et 54, et créer un **art. 56** (coordination inter-codes et transition). **Rejet** sur l'art. 72-2 C. | L'abrogation de 5 017 articles produit des renvois orphelins (CASF, CGCT, C. pén., C. trav.) et un vide entre les art. 54 et 53. L'employeur et la responsabilité civile ne sont pas désignés, et la CDAPH est ignorée. Aucune compétence nouvelle n'est transférée aux collectivités, d'où le rejet sur l'art. 72-2 C. |
| **T-06** | **ACCEPTER (partiel)** | Préciser les art. 7, 25, 32 et 49. | Les fonds publics doivent avoir pour contrepartie l'accueil sans distinction (CC 77-87 DC). Une liberté qualifiée d'« absolue » est incohérente. Le PFRLR d'indépendance exige une évaluation par des pairs de rang au moins égal (CC 84-179 DC). |

## 2. Texte normatif

**Art. 3 — 2ᵉ phrase remplacée :**
« Lorsque les demandes excèdent les capacités d'accueil, l'établissement départage les candidats selon les critères suivants, publiés à l'avance et appliqués dans cet ordre : élèves en situation de handicap, fratrie déjà scolarisée, élèves bénéficiant de la majoration sociale dans la limite d'un quart des places, proximité du domicile, puis tirage au sort. Tout établissement public garantit l'inscription des enfants résidant dans la commune qui ne disposeraient d'aucune autre place à distance raisonnable. »

**Art. 6 — remplacé :**
« Toute personne […] peut ouvrir un établissement d'enseignement privé sur déclaration électronique adressée à l'autorité académique, accompagnée de l'avis de la commission de sécurité, de l'extrait de casier judiciaire (bulletin n° 2) des dirigeants et enseignants et de la liste de ceux-ci.

L'autorité académique peut s'opposer à l'ouverture dans le délai d'un mois, par décision motivée, pour l'un des motifs suivants :
- un risque pour la sécurité ou la santé des élèves ;
- une condamnation d'un dirigeant ou d'un enseignant pour crime ou délit contre les personnes ou contre les mineurs ;
- une atteinte à l'ordre public, notamment par la provocation à la haine, à la violence ou au séparatisme.

Le silence gardé pendant ce délai vaut non-opposition. Les mêmes motifs, s'ils surviennent après l'ouverture, permettent à l'autorité académique, après mise en demeure, de prononcer la fermeture de l'établissement. En cas d'urgence, la fermeture peut être prononcée sans mise en demeure. »

**Art. 7 — complété :**
« Le respect des principes républicains s'entend de l'accueil des élèves sans distinction d'origine, d'opinion ou de croyance, et du respect de leur liberté de conscience, l'établissement conservant son caractère propre. La transparence financière s'entend de la publication des comptes annuels certifiés. L'accréditation est retirée par l'autorité académique, après procédure contradictoire, en cas de manquement à l'une de ces conditions, de non-respect du socle des savoirs fondamentaux constaté lors de deux contrôles successifs, ou de fermeture prononcée en application de l'article 6. »

**Art. 8 — remplacé :**
« Le montant de la majoration du chèque éducation de l'enfant en situation de handicap correspond aux mesures d'accompagnement et d'adaptation fixées par la commission des droits et de l'autonomie des personnes handicapées, en application de l'article L. 241-6 du code de l'action sociale et des familles. Il est versé à l'établissement, ordinaire ou spécialisé, choisi par la famille, qui est tenu de mettre en œuvre ces mesures. »

**Art. 11 — complété :**
« Aucune donnée permettant d'identifier directement ou indirectement un élève ne peut être publiée. Les résultats portant sur moins de dix élèves sont agrégés. »

**Art. 13 — complété :**
« L'établissement public autonome est un établissement public administratif. Il est l'employeur de ses personnels contractuels et assure les risques liés à son activité. La collectivité propriétaire répond des dommages imputables à l'ouvrage. La responsabilité de l'État se substitue à celle des membres de l'enseignement public pour les dommages causés aux élèves ou par eux, dans les conditions prévues par la loi du 5 avril 1937, qui est maintenue en vigueur. »

**Art. 14 — remplacé :**
« Les chefs d'établissement publics recrutent directement leurs enseignants et personnels, sur la base de leurs capacités appréciées au vu d'un diplôme de niveau master ou d'une expérience professionnelle pertinente, à l'issue d'une procédure de sélection publique. Ces personnels sont des agents contractuels de droit public régis par le code général de la fonction publique. L'algorithme national d'affectation et de mutation à points est abrogé. »

**Art. 18 — complété :**
« L'exclusion définitive ne peut être prononcée qu'après notification écrite des griefs, dans un délai d'au moins cinq jours ouvrés permettant à l'élève et à ses représentants légaux de présenter leurs observations, assistés de la personne de leur choix. Pour un élève soumis à l'obligation d'instruction, l'autorité académique assure son inscription dans un autre établissement dans un délai de huit jours. »

**Art. 25 — 2ᵉ phrase :**
Les mots « de manière absolue » sont remplacés par « dans le respect des principes de tolérance et d'objectivité ».

**Art. 30 — remplacé :**
« La reconnaissance académique des diplômes de l'enseignement supérieur délivrés à l'étranger est régie par la convention de Lisbonne du 11 avril 1997. La reconnaissance des qualifications donnant accès à une profession réglementée est régie par la directive 2005/36/CE. »

**Art. 31 — 1ʳᵉ phrase, fin :**
« … dès lors qu'elle est accréditée, au regard des références et lignes directrices européennes (ESG), par une agence d'assurance qualité inscrite au registre européen EQAR. »

**Art. 32 — complété :**
« Le recrutement et la promotion des enseignants-chercheurs relèvent de comités composés majoritairement de pairs d'un rang au moins égal, dont la moitié au moins sont extérieurs à l'établissement. »

**Art. 37 — complété :**
« Les données sont produites par le service statistique public, conformément à l'article 6, paragraphe 1, point e), du règlement (UE) 2016/679, selon des modalités fixées par décret en Conseil d'État pris après avis de la CNIL. »

**Art. 38 — complété :**
« Le contrat d'apprentissage d'un mineur reste soumis aux règles du code du travail relatives à la durée du travail, au repos et aux travaux interdits aux jeunes travailleurs. »

**Art. 48 — remplacé :**
« Le montant annuel du chèque éducation, des bourses sociales et des dotations de recherche est fixé en loi de finances. »

**Art. 49 — complété :**
Après « d'opposition à ouverture d'école », ajouter « , de retrait d'accréditation, de refus d'admission dans l'enseignement supérieur public ».

**Art. 50 — complété :**
« Le fait d'ouvrir ou de diriger un établissement sans déclaration, ou après opposition ou fermeture, est puni d'une amende administrative de 15 000 euros au plus, prononcée par l'autorité académique après procédure contradictoire et susceptible de recours de plein contentieux. La production d'une fausse attestation demeure réprimée par l'article 441-1 du code pénal. Le défaut de déclaration d'instruction en famille, après mise en demeure restée sans effet, entraîne l'obligation d'inscrire l'enfant dans un établissement. »

**Art. 52 — complété :**
« Ils conservent leur grade, leur rémunération et leur déroulement de carrière. À défaut de recrutement par un établissement, l'autorité académique les affecte d'office dans un établissement public autonome, qui ne peut les refuser. »

**Art. 54 — remplacé :**
« Sous réserve de l'article 56, sont abrogées la partie législative du code de l'éducation et les dispositions réglementaires prises pour son application. »

**Art. 55 — remplacé :**
« Le présent code entre en vigueur à la rentrée scolaire suivant le douzième mois après sa promulgation. Le chèque éducation et l'autonomie des établissements sont mis en œuvre selon le calendrier de l'article 53. »

**Art. 56 (nouveau) — Coordination inter-codes et transition :**
« I. — Les références au code de l'éducation figurant dans d'autres codes et lois s'entendent des dispositions correspondantes du présent code. Un décret en Conseil d'État en établit la table de concordance dans un délai de douze mois.
II. — Jusqu'à l'achèvement du déploiement prévu à l'article 53, les dispositions abrogées relatives à l'affectation des élèves, au financement des établissements et à la gestion des personnels demeurent applicables, dans la mesure où elles sont compatibles avec le présent code. »

## 3. Verdict

**55 articles actuels -> 56 articles V2** : 17 articles sont précisés et un seul est créé (art. 56).
**8 failles critiques neutralisées** :
1. art. 48 contraire à la LOLF ;
2. renvois orphelins inter-codes ;
3. vide transitoire entre les art. 53 et 54 ;
4. absence de sanction de substitution (art. 50) ;
5. recrutement contractuel sans fondement statutaire ;
6. droits de la défense des élèves ;
7. PFRLR d'indépendance des enseignants-chercheurs ;
8. base RGPD du croisement fiscal.

Les rejets écartent les ajouts relevant de la surtransposition : Carte bleue, aides d'État, TVA, art. 22, art. 51.
