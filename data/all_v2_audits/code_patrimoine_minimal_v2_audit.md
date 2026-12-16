# Audit Red Team / Blue Team — Code du patrimoine minimal

- **Articles actuels** : 50 (remplace 1,634 art. LEGI)
- **Coût API réel** : **$0.4026** (RT `$0.0510` · BT `$0.3516`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM : PASSE 1 (6 tickets priorisés)

**T-01 | COM | CRITIQUE | Art. 5, 14, 23-26, 46, 49**
**Faille :** Le silence vaut accord généralisé (art. 5, 26) et la fin de tout régime national d'exportation s'appliquent à des régimes imposés par l'UE. Le règlement 116/2009 impose une licence **expresse** (art. 2 et 4 : autorité compétente, licence valable dans toute l'Union). Une licence « tacite » est incompatible avec l'exigence de licence délivrée, et expose à une procédure en manquement. L'art. 46 interdit la « surtransposition » alors que le règlement laisse une marge sur l'autorité compétente et la procédure. L'art. 24 renvoie au règlement 2019/880 sans désigner d'autorité compétente, ni sanctions (art. 13 du règlement : sanctions « effectives, proportionnées et dissuasives »). Il faut aussi des dispositions sur la directive 2014/60 : désignation d'autorité centrale, procédure judiciaire, délai de prescription (un an après connaissance, 30 ans maximum).
**Base juridique :** règl. 116/2009 art. 2, 4 ; règl. 2019/880 art. 13 ; dir. 2014/60/UE art. 5-8 ; art. 258 TFUE ; art. 88-1 Constitution.

**T-02 | CC | CRITIQUE | Art. 25, 27, 29, 12 (et 1, 6)**
**Faille :** Le refus de sortie de 12 mois, sans offre d'achat, libère de plein droit un trésor national. Les biens culturels relèvent d'un intérêt général reconnu par les dispositions constitutionnelles, et l'art. 34 impose au législateur de garantir la sauvegarde d'un patrimoine national. Cela peut constituer une **incompétence négative** et une régression sans garanties équivalentes (« effet cliquet » culturel, Préambule 1946 al. 13). L'art. 29 (aliénation d'œuvres des collections publiques) heurte la protection du domaine public (art. 17 DDHC et PFRLR sur l'inaliénabilité du domaine public, CC 2003-473 DC, CC 2009-594 DC) : l'imprécision de « œuvre mineure », « avis motivé » et « publicité transparente » laisse trop de latitude à l'administration. De plus, le délai de 45 jours (art. 12) pour juger les refus est irréaliste et dépourvu de sanction.
**Base juridique :** art. 34 Const. ; art. 17 DDHC ; préambule 1946 ; CC 2003-473 DC ; CC 2009-594 DC ; CG3P art. L. 3111-1.

**T-03 | AVO | CRITIQUE | Art. 1, 2, 3, 4, 10, 49**
**Faille :** Le **silence vaut accord** (art. 5) et l'impossibilité de refuser (art. 4) sont en tension avec la jurisprudence environnementale. L'avis conforme étant supprimé, toute autorisation d'urbanisme aux abords devient illégale en l'absence d'un cadre de substitution (**vide juridique** : l'art. 49 abroge tout, y compris les définitions de « abords », « covisibilité » et les sanctions du Code de l'urbanisme renvoyant à ces dispositions). Le texte laisse subsister **les renvois croisés** du Code de l'urbanisme (L. 421-6, R. 425-1 à 425-30), du Code de l'environnement (sites classés, L. 341-1 s.) et du Code de la construction : ces dispositions deviennent orphelines, et les avocats attaqueront tout permis sur ce fondement. Art. 4 : « aucun refus esthétique » est insuffisant, puisqu'un refus pour motif de structure ou de sécurité reste possible. Cela ouvre contentieux et contournements.
**Base juridique :** C. urbanisme L. 421-6, L. 425-1 ; C. envir. L. 341-1 s. ; art. L. 231-1 CRPA (silence vaut accord, exceptions) ; principe de sécurité juridique.

**T-04 | CC | HAUTE | Art. 21, 41, 47, 6, 17**
**Faille :** Les art. 21 et 47 posent des infractions (« pillage », « sévèrement réprimés ») sans définir ni **élément constitutif ni peine**. Violation du principe de légalité des délits et des peines (art. 8 DDHC, art. 34 Const.). Ce sont des « coquilles vides », car l'abrogation totale (art. 49) emporte la suppression des infractions existantes (C. patrimoine L. 544-1 s., L. 624-1 s.) sans substitut. Art. 41 : la dépénalisation des « travaux mineurs » ne définit pas « mineur » ni « structure » : imprécision et rupture d'égalité. Art. 6 : le propriétaire doit consentir au classement, ce qui contredit le classement d'office et rend les critères « objectifs » inopérants. Art. 17 : le partage par moitié de la découverte fortuite avec l'inventeur est incompatible avec le régime de la propriété publique des vestiges (C. patrimoine L. 541-1 : « 50 % » concernait déjà les trouvailles, mais pas les vestiges en fouille).
**Base juridique :** art. 8 DDHC ; art. 34 Const. ; CC 80-127 DC ; CC 2010-604 DC ; art. 8 DDHC proportionnalité.

**T-05 | COM | HAUTE | Art. 13-15, 19, 30, 32, 35, 42**
**Faille :** (a) Exemption archéologique générale (art. 15) et délais couperets (art. 14) : la **Convention de Malte** (ratifiée, art. 3-5) impose l'évaluation préalable. Elle prime la loi (art. 55 Const.). Le texte n'organise pas non plus le **financement** (suppression de la RAP sans compensation, ce qui crée un déficit de financement, art. 40 Const. et LOLF). Les art. 14 et 13 ne règlent pas l'agrément ni la certification des opérateurs. (b) La directive (UE) 2019/1024 (« open data ») autorise des redevances de réutilisation pour certaines institutions culturelles (art. 6). L'art. 30 en interdit toute redevance, ce qui est plus favorable que l'UE (pas de non-conformité), mais l'art. 32 (archives en open data) et l'art. 19 (carte archéologique) ignorent le **RGPD** et la protection des **sites sensibles** (risque de pillage par publication de la localisation). La carte précise des sites facilite le détectorisme illégal.
**Base juridique :** Convention de Malte 1992 art. 3-6 ; art. 55 Const. ; dir. 2019/1024 ; RGPD art. 5, 9 ; art. 40 Const.

**T-06 | TERRAIN | HAUTE | Art. 36-37, 40, 43, 49-50, 8, 44**
**Faille :** (a) **Transition** : 6 mois (art. 50) pour abroger 1 634 articles, supprimer les commissions (CNPA, CRPA, CTRA) et les DRAC de la tutelle d'urbanisme, et créer un **guichet numérique unique** (art. 40) : irréaliste, aucun décret, aucune disposition transitoire sur les dossiers en cours (l'art. 45 ne couvre que les autorisations **délivrées**, pas les demandes pendantes ni les PSMV, les SPR et les protections existantes). (b) L'abrogation des SPR/PSMV (art. 10) laisse des documents d'urbanisme (PLU) avec des **renvois à des servitudes supprimées**. (c) Les statuts de **l'État propriétaire**, du **Centre des monuments nationaux**, des **maîtres d'œuvre** (art. 8 : fin du monopole ACMH, mais maîtrise d'œuvre sur crédits publics, Code de la commande publique) et la **TVA/fiscalité** ne sont pas articulés. (d) Art. 43 : la fin de toute taxe affectée est incompatible avec le financement actuel des opérateurs (INRAP, CMN).
**Base juridique :** Code de l'urbanisme L. 151-19, L. 152-7 ; C. patrimoine L. 621-30 s. ; Code de la commande publique ; LOLF art. 34 ; principe de sécurité juridique (CE, Ass., 24 mars 2006, KPMG).

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM : arbitrage légistique

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécriture des art. 5, 22, 24, 25, 26 et 46 | Une licence d'exportation tacite est contraire au règl. 116/2009. L'absence d'autorité compétente et de sanctions est contraire au règl. 2019/880 (art. 13). Sans définition du « trésor national » (art. 36 TFUE), les biens sortent librement vers les autres États membres. *Correctif : la directive 2014/60 fixe 3 ans, et non 1 an, à compter de la connaissance du lieu **et** du possesseur, avec un plafond de 30 ou 75 ans.* |
| **T-02** | **ACCEPTER partiel** | Art. 29 précisé. Art. 25 et 12 inchangés | Art. 29 : « œuvre mineure » laisse une marge excessive au regard de l'art. 34 Const. (incompétence négative) et de la protection du domaine public (CC 2003-473 DC). Art. 25 : le mécanisme « refus puis offre d'achat » existe déjà (ancien L. 121-1, 30 mois). L'« effet cliquet » est abandonné par le CC. Art. 12 : un délai imparti au juge sans sanction n'est pas inconstitutionnel. |
| **T-03** | **ACCEPTER partiel** | Art. 4 précisé. **Nouvel art. 51** (coordination inter-codes) | La rupture des renvois est réelle : C. urb. L. 421-6, R. 425-1 s., annexes des PLU (servitudes d'utilité publique). Le silence vaut accord en urbanisme est conforme à l'art. L. 231-1 CRPA et ne pose pas de difficulté. Les sites classés du C. env. restent hors champ. |
| **T-04** | **ACCEPTER partiel** | Art. 21, 41 et 47 réécrits. Art. 6 et 17 inchangés | Les art. 21 et 47 prévoient des sanctions sans peine, contrairement à l'art. 8 DDHC, et sont donc inapplicables. Art. 41 : le champ de la dépénalisation est imprécis. Art. 6 : le classement d'office est une exception explicite, pas une contradiction. Art. 17 : le partage par moitié reprend l'art. 716 C. civ. ; c'est un choix législatif libre. |
| **T-05** | **ACCEPTER partiel** | Art. 13, 14, 15 et 19 précisés | Convention de Malte, art. 3 et 5 : elle impose des opérateurs autorisés et une protection des zones sensibles, y compris urbaines. L'art. 14 entre en conflit avec l'art. 16. Publier la localisation exacte des sites expose au pillage. Rejet du grief RAP : l'art. 40 Const. ne vise pas le projet du Gouvernement. Rejet du grief RGPD : l'art. 32 réserve déjà la vie privée. Art. 30 : conforme à la dir. 2019/790 (art. 14). |
| **T-06** | **ACCEPTER partiel** | **Nouvel art. 52** (continuité et transition) | L'art. 49 fait disparaître la base légale de l'INRAP (ancien L. 523-1) et des protections existantes. Les demandes pendantes ne sont pas réglées. Rejet du grief art. 8 : le Code de la commande publique s'applique de plein droit aux crédits publics. Rejet du grief art. 43 : la suppression des taxes affectées est un choix budgétaire conforme à la LOLF. Délai de 6 mois : maintenu, classé RISQUE. |

## 2. Texte normatif

**Art. 4 (remplacé).** Les travaux de rénovation thermique, de pose de panneaux solaires en toiture, de pompes à chaleur ou de remplacement de menuiseries sur les immeubles situés aux abords d'un monument historique ne peuvent être refusés au titre de la protection des abords. Ils restent soumis aux règles de droit commun relatives à la sécurité, à la solidité et à l'urbanisme. Le présent article ne s'applique pas aux immeubles classés eux-mêmes.

**Art. 5 (alinéa ajouté).** Par exception, le silence ne vaut pas accord pour les autorisations régies par le règlement (CE) n° 116/2009 et pour les décisions prises en application des articles 22, 24, 25 et 29.

**Art. 13 (2ᵉ phrase remplacée).** Tout maître d'ouvrage choisit librement son opérateur, public ou privé, parmi les opérateurs agréés par l'État pour cinq ans au vu de leur qualification scientifique. Les rapports d'opération et le mobilier archéologique sont remis à l'État.

**Art. 14 (début remplacé).** « Sauf décision motivée prise en application de l'article 16, tout diagnostic… » (suite inchangée).

**Art. 15 (phrase ajoutée).** Ces dispenses ne s'appliquent pas dans les zones de sensibilité archéologique avérée publiées en application de l'article 19.

**Art. 19 (phrase ajoutée).** La publication s'effectue à l'échelle de la zone. La localisation précise des sites et gisements n'est communiquée qu'aux propriétaires, aux maîtres d'ouvrage concernés et aux opérateurs agréés.

**Art. 21 (remplacé).** Est puni de deux ans d'emprisonnement et de 30 000 euros d'amende le fait :
- de réaliser sans autorisation de l'État une fouille ou un sondage destructif sur un immeuble classé, sur un terrain faisant l'objet d'une prescription archéologique ou dans une zone mentionnée à l'article 19 ;
- de s'approprier les vestiges qui en sont extraits.

Ces peines sont portées à cinq ans d'emprisonnement et 75 000 euros d'amende lorsque l'infraction est commise en bande organisée.

**Art. 22 (remplacé).** Conformément à la directive 2014/60/UE, le ministre chargé de la culture est l'autorité centrale.
- L'action en restitution d'un bien culturel classé trésor national par un État membre et ayant quitté illicitement son territoire est portée devant le tribunal judiciaire.
- Elle se prescrit par trois ans à compter du jour où l'autorité centrale requérante a eu connaissance du lieu où se trouve le bien et de l'identité de son possesseur ou détenteur.
- Elle se prescrit en tout état de cause par trente ans à compter de la sortie illicite. Ce délai est porté à soixante-quinze ans pour les biens des collections publiques et des inventaires ecclésiastiques.
- Le possesseur ayant exercé la diligence requise lors de l'acquisition perçoit une indemnité équitable.

**Art. 24 (phrase ajoutée).** Le ministre chargé de la culture délivre les licences d'importation et reçoit les déclarations prévues par le règlement (UE) 2019/880. L'administration des douanes en assure le contrôle. Les biens introduits en méconnaissance de ce règlement sont des marchandises prohibées au sens de l'article 38 du code des douanes, et les infractions sont punies par l'article 414 du même code.

**Art. 25 (alinéa liminaire ajouté).** Sont des trésors nationaux, au sens de l'article 36 du TFUE :
- les biens des collections publiques ;
- les biens classés monuments historiques ;
- les biens d'intérêt majeur pour le patrimoine national déclarés tels par arrêté motivé et publié du ministre chargé de la culture.

Leur sortie du territoire national, y compris vers un État membre, est subordonnée à une autorisation expresse.

**Art. 26 (remplacé).** Les autorisations d'exportation requises par le règlement (CE) n° 116/2009 font l'objet d'une décision expresse, délivrée par voie électronique dans un délai maximal de quinze jours. Le dépassement de ce délai ouvre droit à réparation.

**Art. 29 (remplacé).** Par dérogation au principe d'inaliénabilité, un musée public peut céder ou échanger une œuvre si les conditions suivantes sont toutes réunies :
- l'œuvre n'est pas un trésor national ;
- elle n'a pas été acquise par don, legs ou avec le concours financier de l'État ;
- elle n'a été ni exposée ni prêtée depuis plus de trente ans.

La cession ou l'échange suit la procédure suivante :
1. avis conforme de trois conservateurs extérieurs à l'établissement ;
2. publication de cet avis trois mois avant la cession ;
3. offre de priorité aux autres personnes publiques ;
4. prix au moins égal à la valeur vénale.

Le produit est affecté exclusivement à la restauration d'œuvres majeures ou de monuments en péril.

**Art. 41 (phrases ajoutées).** Sont mineurs les travaux d'entretien et de réparation qui n'affectent ni le gros œuvre, ni la structure, ni la couverture, ni les éléments de décor protégés, ni l'aspect extérieur. Le préfet peut prononcer une amende administrative d'un montant maximal de 30 000 euros en cas d'inexécution de la mise en demeure dans le délai imparti, qui ne peut être inférieur à trois mois.

**Art. 46 (phrase ajoutée).** Le présent article s'applique sans préjudice de la protection des trésors nationaux prévue à l'article 25.

**Art. 47 (remplacé).** Les infractions suivantes sont réprimées par les textes indiqués :

| Infraction | Texte applicable |
|---|---|
| Destruction, dégradation ou détérioration volontaire d'un monument historique classé ou d'un bien culturel | Art. 322-3-1 du code pénal |
| Vol de biens culturels | Art. 311-4-2 du code pénal |
| Recel et blanchiment de biens culturels | Art. 321-1 et 324-1 du code pénal |
| Exportation ou importation en méconnaissance des articles 23 à 25 | Art. 414 du code des douanes |

**Art. 51 (nouveau) — Coordination inter-codes.**
1. Les renvois que font le code de l'urbanisme, le code de l'environnement, le code de la construction et de l'habitation, le code général des impôts, le code pénal et le code général de la propriété des personnes publiques à des dispositions abrogées par l'article 49 s'entendent comme faits aux dispositions correspondantes du présent code.
2. Tout accord de l'Architecte des Bâtiments de France requis par ces codes vaut avis simple au sens de l'article 2.
3. Les sites patrimoniaux remarquables, les plans de sauvegarde et de mise en valeur et les périmètres d'abords cessent d'être des servitudes d'utilité publique. Leur mention dans les documents d'urbanisme est réputée non écrite.
4. Les sites classés et inscrits au titre du code de l'environnement ne sont pas affectés.
5. Un décret en Conseil d'État assure la mise en cohérence des dispositions réglementaires dans le délai prévu à l'article 50.

**Art. 52 (nouveau) — Continuité et transition.**
1. L'Institut national de recherches archéologiques préventives et les autres organismes créés par des dispositions abrogées sont maintenus. Ils sont régis par le présent code et par leurs statuts.
2. Les classements et inscriptions au titre des monuments historiques en vigueur sont maintenus, sous réserve de l'article 7.
3. Les demandes pendantes à la date d'entrée en vigueur sont instruites selon le présent code, sauf option expresse du demandeur pour le régime antérieur.

## 3. Verdict

**50 articles actuels → 52 articles V2** : 15 articles modifiés et 2 articles créés (51, 52).

**Failles critiques neutralisées : 9.** Licence tacite UE, autorités et sanctions du règl. 2019/880, prescription de la dir. 2014/60, trésors nationaux, art. 29, peines des art. 21 et 47, renvois inter-codes, Convention de Malte, disparition de l'INRAP. **Risques résiduels maintenus** : délai de 6 mois (art. 50) et délai juridictionnel de 45 jours (art. 12).
