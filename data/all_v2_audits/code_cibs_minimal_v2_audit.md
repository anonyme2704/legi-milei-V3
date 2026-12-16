# Audit Red Team / Blue Team — Code des impositions sur les biens et services (CIBS) minimal

- **Articles actuels** : 45 (remplace 1,500 art. LEGI)
- **Coût API réel** : **$0.3336** (RT `$0.0502` · BT `$0.2834`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM – PASSE 1 (6 tickets priorisés)

**T-01 | COM | CRITIQUE | Art. 15, 16, 18, 19, 20, 27, 17, 28**
Faille : renvoi aux « minima » de la directive 2003/96/CE traité comme un plancher modulable à volonté. Or les exonérations de la directive sont facultatives et strictement encadrées. L'art. 16 prévoit une exonération « de plein droit » des data centers, qui ne relèvent d'aucune catégorie de la directive et qui seraient une aide d'État. L'art. 19 exonère totalement le carburant maritime et de pêche, et l'art. 20 le carburant aérien : la directive autorise l'exonération de l'aviation commerciale, mais l'exonération de la navigation de plaisance est interdite, et les produits utilisés dans le transport intra-UE sont soumis à des conditions. L'art. 27 vise un taux « nul ou symbolique » pour le vin : la directive 92/84/CEE fixe un minimum nul pour le vin, mais l'art. 27 n'est pas aligné sur la structure harmonisée pour les produits intermédiaires. L'art. 28 renvoie aux minima de la directive 2011/64/UE (accise globale de 60 % du prix et 90 €/1000 cigarettes), non cités. Les renvois dynamiques sont par ailleurs absents de l'art. 15 : l'art. 15 est statique et ne garantit aucune conformité permanente.
Base : Dir. 2003/96/CE art. 5, 14, 15, 17 ; Dir. 2011/64/UE ; art. 107 TFUE ; art. 288 TFUE.

**T-02 | CC | CRITIQUE | Art. 1, 4, 5, 30, 35, 38, 44**
Faille : l'art. 1 interdit toute taxe hors accises harmonisées et TVA, ce qui est incompatible avec l'existence de la fiscalité locale (art. 72-2 C.), de l'octroi de mer (art. 37 le maintient pourtant, en contradiction interne), des taxes sur les jeux (art. 35) et du tarif unique des cotisations sociales (art. 30). Une loi ordinaire ne peut lier le législateur futur (art. 34 C., valeur législative seulement : l'art. 1 est inopposable à une loi postérieure). L'art. 5 (non-affectation) méconnaît l'art. 36 LOLF sur les affectations par la loi, et l'art. 30 prive la Sécurité sociale de ressources sans les compenser (art. LO 111-3 CSS, LFSS). L'art. 44 abroge « 1 500 articles » sans les identifier, ce qui crée un risque d'incompétence négative et de défaut d'intelligibilité (objectif à valeur constitutionnelle d'accessibilité et d'intelligibilité de la loi, art. 4, 5, 6 et 16 DDHC).
Base : art. 34, 72-2, 47-1 C. ; DDHC 4, 5, 6, 13, 14, 16 ; Cons. const. 99-421 DC (codification) ; LOLF art. 6 et 36.

**T-03 | AVO | HAUTE | Art. 9, 13, 10, 36, 41**
Faille : le silence valant accord définitif (art. 9) et l'agrément tacite (art. 13) contredisent l'art. 12 (le droit de l'Union impose une autorisation expresse de l'entrepositaire agréé : Dir. 2020/262 art. 16), si bien qu'un agrément tacite serait inopposable aux autres États membres. Le rescrit tacite peut valider une exonération contraire à la directive : un tel acte illégal peut être retiré et la sécurité juridique ne protège pas une erreur de droit de l'UE. Le « droit à l'erreur » (art. 10) ne définit ni la bonne foi, ni la charge de la preuve, ni les cas de fraude ; il entre en conflit avec les sanctions de l'art. 32. L'art. 36 et l'art. 41 renvoient à un « CGI minimal » inexistant dans ce texte : les règles de contrôle et de recours sont ainsi indéterminées. Aucune sanction n'est prévue en cas de défaillance d'un opérateur à l'art. 7 (facturation) ou à l'art. 24 (cautions).
Base : Dir. 2020/262 art. 16-17, 19 ; principe de légalité des délits et des peines (art. 8 DDHC) ; Cons. const. 2018-727 DC (droit à l'erreur) ; CJUE C-94/05 (sécurité juridique).

**T-04 | TERRAIN | HAUTE | Art. 6, 13, 21, 24, 26, 43, 45**
Faille : transfert exclusif à la DGFiP (art. 6) de la compétence en matière d'accises, alors que la DGDDI assure aujourd'hui le contrôle, la gestion et le contentieux (EMCS, entrepôts, laboratoires) : aucune transition de personnels, de systèmes (GAMMA, SI) ni de calendrier. L'art. 45 prévoit une entrée en vigueur au 1er janvier suivant la promulgation, avec une abrogation sèche de 1 500 articles (art. 44), alors que les art. 21 et 37 supposent une dotation « globale unique du CGCT minimal » qui n'existe pas dans le texte. Les art. 43 et 21 dépendent de codes tiers non adoptés. Sans clause de renvoi transitoire ni table de concordance, les opérateurs n'auront aucun tarif applicable (taux abrogés, nouveaux taux non chiffrés en dehors du renvoi au minimum UE). Les art. 24 et 26 (CRD) supposent une traçabilité électronique non définie : la suppression des CRD affecte la preuve d'acquittement des droits en circulation.
Base : Dir. 2020/262 art. 19-26 ; art. 34 C. (compétence du législateur) ; principe de sécurité juridique, Cons. const. 2013-682 DC.

**T-05 | CC | HAUTE | Art. 2, 3, 8, 16, 18, 19, 27, 29**
Faille : ruptures d'égalité devant l'impôt non justifiées par un motif d'intérêt général (art. 6 et 13 DDHC) : exonération de plein droit de catégories ciblées (data centers, agriculteurs, brasseries indépendantes), sans critères objectifs, ce qui expose à une censure sur l'égalité devant les charges publiques. L'art. 8 (neutralité public/privé) est trop vague pour être applicable et contredit l'art. 18 (régime différencié selon l'origine nucléaire ou renouvelable de l'électricité, non traçable physiquement, d'où la nécessité de garanties d'origine). L'art. 29 exempte le vapotage « sans tabac » alors que la directive 2020/262 et la directive 2011/64/UE traitent des tabacs à fumer, mais que la directive 2014/40/UE régule les e-cigarettes : la notion de « sevrage » est indéterminée et crée un risque d'abus. L'abrogation du malus (art. 2) retire des instruments de politique environnementale sans motif et sans examen du principe de précaution (art. 5 Charte de l'environnement).
Base : DDHC 6, 13 ; Cons. const. 2012-662 DC, 2013-685 DC (égalité devant l'impôt) ; Charte de l'environnement art. 2-6 ; Dir. 2014/40/UE.

**T-06 | COM | MOYENNE | Art. 22, 31, 32, 33, 34, 40**
Faille : l'art. 22 vide de leur substance les règles de la directive 2020/262 (art. 32 : l'achat transfrontalier de particulier exige des droits payés dans l'État d'achat et des quantités indicatives de 800 cigarettes, 10 L d'alcool fort, 90 L de vin ; au-delà, présomption d'usage commercial). Le texte ne les cite pas, ce qui fait courir un risque de contrefaçon de transposition. L'art. 33 (vente à distance) omet l'exigence d'un représentant fiscal ou d'un expéditeur certifié : les ventes à distance sont taxées dans l'État de destination (art. 36 Dir. 2020/262) et le « guichet fiscal simplifié » n'existe pas à ce jour. L'art. 34 (dénaturation) renvoie à la franchise sans respecter les conditions de dénaturation (Règlement (CE) 3199/93 ; Dir. 92/83/CEE art. 27). L'art. 40 (interdiction de surtransposition) pourrait empêcher la transposition d'obligations obligatoires de contrôle et de sécurité (art. 31 et traçabilité, Dir. 2014/40/UE art. 15). L'art. 32 n'est pas conforme à l'exigence de proportionnalité des sanctions (art. 49 Charte des droits fondamentaux).
Base : Dir. 2020/262 art. 32, 36, 38 ; Dir. 92/83/CEE ; Règl. 3199/93 ; Dir. 2014/40/UE art. 15 ; Charte UE art. 49.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Arbitrage Blue Team (légistique)

**Doctrine d'arbitrage.** Sont acceptées l'infraction au droit de l'Union, l'incompétence négative, l'atteinte aux articles 72-2 et 34 de la Constitution, la sanction sans base légale et la rupture entre codes. Sont rejetées la création de formalités, la surtransposition et les griefs sans portée normative.

---

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** (partiel) | Réécriture des art. 15, 16, 18, 19, 20, 27 et 28 | Trois infractions certaines : l'exonération du nucléaire est hors art. 15 Dir. 2003/96, les data centers relèvent d'une aide d'État sans base, et la plaisance est exclue par l'art. 14 ; le renvoi dynamique est rendu effectif. |
| **T-02** | **ACCEPTER** | Réécriture des art. 1, 5, 30 et 44 ; art. 35 maintenu | L'art. 1 ne peut lier le législateur futur et contredit l'art. 37 ; la compensation à la Sécurité sociale et l'identification de l'abrogation sont indispensables. |
| **T-03** | **ACCEPTER** (partiel) | Réécriture des art. 9, 10 et 13 ; renvoi procédural au nouvel art. 47 ; sanctions des art. 7 et 24 **rejetées** | L'agrément tacite est incompatible avec l'autorisation expresse de la Dir. 2020/262. Le rescrit tacite contra legem UE est retirable. La bonne foi doit être définie. Sanctionner l'art. 7 serait de la bureaucratie. |
| **T-04** | **ACCEPTER** (transition) / **RISQUE** (SI DGDDI) | Nouvel art. 46 (transition) ; précision des art. 6 et 26 | L'abrogation sèche crée un vide tarifaire et les codes tiers ne sont pas adoptés : une clause de survie est nécessaire. La migration des systèmes d'information relève de l'exécution, non de la loi. |
| **T-05** | **ACCEPTER** (partiel) | Critères objectifs aux art. 16 et 27, précision de l'art. 29, réécriture de l'art. 8 ; grief « malus / Charte » **REJETÉ** | Le critère objectif est en rapport avec l'objet de la loi (2012-662 DC). Supprimer un impôt ne méconnaît pas la Charte de l'environnement, qui ne crée pas de droit au maintien d'une taxe. |
| **T-06** | **ACCEPTER** (art. 22, 32, 33, 34) / **REJETER** (art. 40, sous réserve d'une incise) | Réécriture des art. 22, 32, 33 et 34 ; incise à l'art. 40 | Les seuils indicatifs, la taxation à destination, la dénaturation encadrée et la proportionnalité (art. 49 de la Charte) sont imposés. L'art. 40 ne vise que les formalités excédentaires : une incise suffit. |

**Risques nouveaux à inscrire au registre :**
- **RISK-CIBS-04** : migration DGDDI→DGFiP (EMCS, GAMMA, laboratoires), à réaliser par voie conventionnelle et réglementaire.
- **RISK-CIBS-05** : système ETS2 (Dir. 2023/959) à compter de 2027-2028. Il réintroduit un prix carbone européen sur les carburants et le chauffage, que l'art. 17 ne peut neutraliser.

---

## 2. Texte normatif

**Art. 1 — Champ et consentement à l'impôt**
> Le présent code régit les accises harmonisées par le droit de l'Union européenne sur les produits énergétiques, l'électricité, l'alcool, les boissons alcooliques et les tabacs manufacturés. Les impositions sur les biens et services qui ne sont pas des accises harmonisées sont abrogées dans les conditions des articles 2 à 4 et 44, à l'exception de la TVA, de l'octroi de mer (art. 37), du prélèvement sur les jeux (art. 35) et des impositions des collectivités territoriales régies par leur code propre.

**Art. 5 — Affectation**
> Le produit des accises est affecté au budget général de l'État, sous réserve des affectations décidées par une loi de finances ou une loi de financement de la sécurité sociale dans les conditions prévues par la loi organique relative aux lois de finances.

**Art. 8 — Neutralité**
> Les tarifs et exonérations du présent code s'appliquent dans les mêmes conditions aux opérateurs publics et privés placés dans une situation identique au regard de l'objet de l'accise.

**Art. 9 — Rescrit**
> Tout opérateur peut solliciter un rescrit sur le tarif ou l'exonération applicable à une situation de fait exactement décrite. À défaut de réponse dans un délai de trente jours, la position de l'opérateur est opposable à l'administration jusqu'à sa révocation expresse, qui ne vaut que pour l'avenir. Le rescrit tacite ne peut faire naître une exonération non prévue par le droit de l'Union européenne.

**Art. 10 — Droit à l'erreur**
> Est de bonne foi l'opérateur qui commet pour la première fois une erreur matérielle ou une méconnaissance d'une règle applicable à sa situation et la régularise spontanément ou à la première demande. La preuve de la mauvaise foi incombe à l'administration. La régularisation donne lieu au paiement des droits et de l'intérêt de retard, à l'exclusion de toute amende ou majoration. Le présent article ne s'applique pas en cas de manœuvres frauduleuses, d'abus de droit, d'opposition à contrôle ou des infractions mentionnées à l'article 32.

**Art. 13 — Entrepositaire agréé**
> L'agrément d'entrepositaire agréé est délivré par décision expresse de l'administration dans un délai de quinze jours à compter du dépôt d'une demande complète par voie numérique. À défaut, le demandeur peut saisir le supérieur hiérarchique, qui statue sous huit jours. La circulation en suspension de droits et la circulation des produits mis à la consommation dans un autre État membre s'effectuent exclusivement par le système informatisé prévu par la directive (UE) 2020/262.

**Art. 15 — Tarifs énergie (renvoi dynamique)**
> Les tarifs d'accise sur les produits énergétiques et l'électricité sont égaux aux niveaux minimaux de taxation fixés à l'annexe I de la directive 2003/96/CE, dans sa rédaction en vigueur au 1er janvier de l'année d'imposition, distinctement pour les usages professionnels et non professionnels. Un tableau récapitulatif en euros figure en annexe de chaque loi de finances initiale. Toute modification de ces minima est applicable au 1er janvier suivant son entrée en vigueur.

**Art. 16 — Exonérations industrielles et agricoles**
> I. — Sont exclus du champ de l'accise, conformément à l'article 2, paragraphe 4, de la directive 2003/96/CE, les produits énergétiques à double usage, ceux utilisés dans les procédés métallurgiques, d'électrolyse et minéralogiques, ainsi que l'électricité utilisée principalement pour la réduction chimique, l'électrolyse et les procédés métallurgiques.
>
> II. — Les entreprises grandes consommatrices d'énergie au sens de l'article 17, paragraphe 1, point a), de la même directive bénéficient du tarif réduit qui y est prévu. Ce tarif est accordé sur déclaration unique valable jusqu'à modification de la situation, dans le respect des conditions prévues par cet article et du règlement (UE) n° 651/2014.

*(La mention des data centers est supprimée ; ceux-ci relèvent du II s'ils en remplissent les critères.)*

**Art. 18 — Autoconsommation et renouvelables**
> Sont exonérées :
> 1° l'électricité produite à partir de sources renouvelables, au sens de l'article 15, paragraphe 1, point b), de la directive 2003/96/CE ;
> 2° l'électricité autoconsommée par les petits producteurs, au sens de l'article 21, paragraphe 5, de la même directive.
>
> Les exonérations prévues aux 1° et 2° sont prouvées par garantie d'origine ou par comptage. L'électricité d'origine nucléaire est soumise au tarif prévu à l'article 15.

**Art. 19 — Agriculture, pêche, navigation**
> Sont exonérés les produits énergétiques fournis pour la navigation maritime dans les eaux de l'Union, y compris la pêche, à l'exclusion de la navigation de plaisance privée (article 14, paragraphe 1, point c), de la directive 2003/96/CE). Les produits utilisés pour les travaux agricoles, horticoles, piscicoles et forestiers bénéficient d'un tarif nul (article 15, paragraphe 3). Ces régimes s'appliquent à la livraison, au moyen de produits marqués.

**Art. 20 — Aviation et biocarburants**
> Est exonéré le carburéacteur fourni pour la navigation aérienne autre que l'aviation de tourisme privée, dans les conditions de l'article 14, paragraphe 1, point b), et paragraphe 2, de la directive 2003/96/CE. Les biocarburants satisfaisant aux critères de durabilité de la directive (UE) 2018/2001 bénéficient d'un tarif réduit fixé en loi de finances, dans les conditions de l'article 16 de la directive 2003/96/CE, sans surcompensation des surcoûts de production.

**Art. 21, phrase ajoutée**
> La compensation est égale au produit perçu l'année précédant l'abrogation, indexée sur la dotation globale de fonctionnement, et inscrite en loi de finances jusqu'à l'entrée en vigueur du dispositif de dotation qui s'y substitue.

**Art. 22 — Achats des particuliers**
> Les produits soumis à accise acquis et transportés par un particulier pour ses besoins propres, droits acquittés dans l'État membre d'acquisition, ne sont pas taxés en France. Les quantités indicatives retenues sont celles de l'article 32 de la directive (UE) 2020/262 :
> - 800 cigarettes, 400 cigarillos, 200 cigares et 1 kg de tabac ;
> - 10 l de boissons spiritueuses et 20 l de produits intermédiaires ;
> - 90 l de vin, dont 60 l au plus de vin mousseux ;
> - 110 l de bière.
>
> Au-delà, la destination commerciale peut être établie par l'administration au vu de l'ensemble des circonstances.

**Art. 24, phrase ajoutée**
> La dispense porte sur la garantie d'entrepôt. Elle est sans effet sur la garantie de circulation en suspension de droits exigée par la directive (UE) 2020/262.

**Art. 26, phrase ajoutée**
> La preuve de l'acquittement des droits en circulation est apportée par le document électronique de suivi ou par l'enregistrement dans le registre de l'entrepositaire.

**Art. 27 — Alcools**
> Le tarif d'accise sur les vins tranquilles et mousseux est nul (directive 92/84/CEE). Les produits intermédiaires, bières et alcool éthylique sont soumis aux tarifs fixés en loi de finances, qui ne peuvent être inférieurs aux minima de la directive 92/84/CEE. Les petites brasseries et petites distilleries indépendantes, au sens et dans les limites de production des articles 4 et 22 de la directive 92/83/CEE, bénéficient d'un tarif réduit de 50 %.

**Art. 28, phrase ajoutée**
> Ces tarifs respectent les minima de la directive 2011/64/UE, notamment, pour les cigarettes, 60 % du prix moyen pondéré de vente au détail et au moins 90 € par 1 000 unités.

**Art. 29 — Vapotage**
> Les produits du vapotage ne contenant pas de tabac, au sens de la directive 2014/40/UE, ne sont soumis à aucune accise.

**Art. 30, phrase ajoutée**
> La perte de recettes en résultant pour les régimes obligatoires de sécurité sociale est compensée intégralement par l'État, dans les conditions de l'article L. 131-7 du code de la sécurité sociale.

**Art. 32 — Contrebande**
> La fabrication clandestine, la détention et le transport en bande organisée de tabacs ou d'alcools de contrebande sont punis des peines prévues par le code des douanes pour la contrebande de marchandises fortement taxées. Le juge peut prononcer la confiscation des avoirs, dans les conditions de l'article 131-21 du code pénal, de façon proportionnée à la gravité des faits.

**Art. 33 — Vente à distance**
> Les ventes à distance de produits soumis à accise vers un autre État membre sont taxées dans l'État membre de destination, conformément à la directive (UE) 2020/262. Pour les ventes à destination de la France, le vendeur établi dans un autre État membre peut acquitter les droits directement par voie électronique, sans représentant fiscal.

**Art. 34 — Alcools dénaturés**
> Est exonéré l'alcool totalement dénaturé selon les prescriptions de l'Union, ainsi que l'alcool dénaturé ou utilisé, sous contrôle, pour la fabrication de médicaments, cosmétiques, parfums, arômes ou à des fins industrielles. Ces exonérations s'appliquent dans les conditions de l'article 27 de la directive 92/83/CEE et du règlement (CE) n° 3199/93.

**Art. 40, incise ajoutée**
> … sous réserve des mesures nécessaires à l'exécution des obligations de contrôle et de traçabilité résultant du droit de l'Union.

**Art. 44 — Abrogation**
> La partie législative du code des impositions sur les biens et services, issue de l'ordonnance n° 2021-1843 du 22 décembre 2021, est abrogée. Une table de concordance est publiée au Journal officiel en même temps que le présent code.

**Art. 46 (nouveau) — Dispositions transitoires**
> I. — Jusqu'au premier tableau tarifaire annexé à une loi de finances en application de l'article 15, les tarifs applicables sont les minima de l'Union en vigueur à la date d'entrée en vigueur du présent code.
>
> II. — La direction générale des douanes et droits indirects demeure compétente pour la gestion des entrepôts, de la circulation et des laboratoires jusqu'à la date fixée par décret pour le transfert prévu à l'article 6, et au plus tard le 1er janvier de la troisième année suivant la promulgation.
>
> III. — Les actes, agréments et contentieux en cours se poursuivent sur le fondement des dispositions applicables à leur date.

**Art. 47 (nouveau) — Procédure, contrôle et sanctions**
> Jusqu'à l'entrée en vigueur des codes auxquels renvoient les articles 21, 36, 41 et 43, le contrôle, le recouvrement, le contentieux et les sanctions administratives des accises sont régis par le livre des procédures fiscales et par le code des douanes en vigueur. Les garanties prévues à l'article 36 s'y appliquent.

---

## 3. Verdict

**45 articles actuels → 47 articles en V2** : deux articles nouveaux (46 et 47) et dix-neuf articles précisés, sans aucune formalité ajoutée.

**Sept failles critiques neutralisées :**
1. l'exonération du nucléaire, qui méconnaissait la directive ;
2. l'exonération des data centers, assimilable à une aide d'État ;
3. l'exonération de la plaisance, exclue par la directive ;
4. l'agrément tacite d'entrepositaire ;
5. le vide tarifaire et procédural ;
6. la contradiction de l'art. 1 avec les art. 35, 37 et 72-2 C. ;
7. l'absence de compensation à la Sécurité sociale et l'abrogation non identifiée.

Deux risques résiduels sont ouverts : RISK-CIBS-04 (migration des systèmes DGDDI) et RISK-CIBS-05 (ETS2).
