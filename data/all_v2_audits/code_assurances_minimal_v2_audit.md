# Audit Red Team / Blue Team — Code des assurances minimal (V1.0 — 50 articles)

- **Articles actuels** : 50 (remplace 2,370 art. LEGI)
- **Coût API réel** : **$0.3320** (RT `$0.0529` · BT `$0.2791`)

---
## Passe 1 — Red Team 4 chapeaux

**T-01** | CC | CRITIQUE | Art. 50 §1, 45, 13
Faille : l'abrogation sèche de 2 370 articles, sans régime transitoire, prive de base légale des matières relevant de l'art. 34 C. (garanties fondamentales, régime des obligations civiles et commerciales). Les sinistres en cours, la prescription (art. 13 : 2 ans, contre 5 ans pour les contrats de vie, sans régime de suspension ni d'interruption) et les droits des victimes de dommages corporels (régime Badinter, loi 1985, hors code) restent sans règle. Par ailleurs, l'art. 45 écarte la loi nouvelle même pour les contrats en cours, au profit d'une survie de la loi ancienne qui est pourtant abrogée : contradiction logique.
Base : art. 34 C. ; objectif d'accessibilité et d'intelligibilité de la loi (DC 99-421) ; incompétence négative (art. 16 DDHC) ; art. 2 C. civ.

**T-02** | COM | CRITIQUE | Art. 2 §2, 17, 16, 20
Faille : (a) l'art. 2 §2 présente l'interdiction de la différenciation selon le sexe comme découlant de la directive 2004/113/CE, mais CJUE *Test-Achats* (C-236/09) a invalidé la dérogation ; l'article est correct sur le fond mais il omet les autres critères (handicap, santé, âge) et la directive 2000/43 et 2000/78 ; (b) le texte ne reprend pas l'obligation d'indemnisation des victimes de la route (art. 3 de la directive 2009/103 : accès à la couverture des passagers et victimes vulnérables, protection des piétons et cyclistes selon *Vnuk*, C-162/13, et *Fidelidade*) ; (c) l'art. 20 abroge la CCR sans vérifier la compatibilité avec la réassurance de l'État (régime d'aides) ; (d) la directive 2009/103 impose un contrôle d'assurance sur les véhicules.
Base : CJUE C-236/09, C-162/13, C-287/16 ; directive 2009/103 art. 3 ; TFUE art. 107.

**T-03** | COM | HAUTE | Art. 4, 11, 12, 24, 40, 42
Faille : transposition lacunaire des textes de consommation. Absents : directive 93/13/CEE (clauses abusives, alors que l'art. 8 neutralise tout contrôle de formalisme des exclusions), directive 2002/65 (vente à distance de services financiers, rétractation 14 jours pour la non-vie), directive 2005/29 (pratiques commerciales déloyales), règlement RGPD pour les données de santé, directive 2014/17 (insuffisante : « sans frais de délégation » excède la lettre de l'art. 12 §4). L'art. 12 qualifie de « libre » un contrat grand risque en dispensant d'information, alors que le droit de l'Union réserve la dispense à l'assuré professionnel, non à la seule taille d'entreprise ; les seuils indiqués sont aussi inexacts (art. 13 pt 27 : 6,2 M€ de bilan, 12,8 M€ de CA, 250 salariés, cumul de deux critères exact, mais renvoi à la directive modifiée à vérifier).
Base : directive 93/13 ; directive 2002/65 ; directive 2005/29 ; directive 2016/97.

**T-04** | AVO | HAUTE | Art. 8, 3, 6, 44, 48
Faille : vide de sanction et sources de contentieux. L'art. 8 supprime le formalisme des exclusions sans prévoir la sanction de l'ambiguïté (contra proferentem) ni l'inopposabilité. L'art. 3 ne prévoit ni la charge de la preuve de la mauvaise foi ni la distinction entre questionnaire et déclaration spontanée. L'art. 6 (suspension 15 jours, résiliation 10 jours) manque de preuve de réception et d'un régime pour l'assurance obligatoire (la suspension laisse la victime sans garantie : opposabilité aux tiers non prévue). L'art. 44 déclare les « facultés de durcissement réputées non exercées », ce qui crée une fiction indéterminée contestable. L'art. 48 renvoie à des sanctions « prévues par les directives » qui ne fixent que des principes : aucune sanction n'est définie, d'où violation du principe de légalité des délits et des peines.
Base : art. 8 DDHC ; art. 34 C. ; art. 1190 C. civ. ; DC 2010-604.

**T-05** | CC | HAUTE | Art. 15, 21, 22, 46
Faille : l'art. 46 interdit toute taxe hors loi de finances, mais certaines contributions relèvent des lois de financement de la sécurité sociale (taxe spéciale sur conventions d'assurance, TSCA, contribution santé, financement du FGAO, du FGTI et de l'ACPR). L'abrogation du financement du fonds de garantie (art. 18) sans source de financement prévue prive l'organisme de moyens. L'art. 21 limite la décennale au « constructeur » et supprime la DO : ruptures d'égalité entre acquéreurs successifs, pas de couverture lors de la vente. L'art. 15 abroge l'assurance habitation du locataire, l'assurance scolaire et la responsabilité civile de professions réglementées (médecins, notaires, avocats), dont plusieurs sont exigées par le droit de l'Union (directives sur l'intermédiation, la médiation et les services) ou découlent de la protection de victimes. Risque d'atteinte à l'objectif de protection de la santé (alinéa 11 du Préambule de 1946).
Base : art. 34 et 47 C. ; art. 13 DDHC ; DC 2012-659 ; directive 2006/123 art. 23.

**T-06** | TERRAIN | HAUTE | Art. 50 §2, 36 §2, 19, 31, 43, 20
Faille : effets de bord inter-codes et blocage opérationnel. Entrée en vigueur à 12 mois sans mesures d'application : les renvois du Code de la mutualité, du Code de la sécurité sociale (mutuelles, prévoyance collective, loi Evin), du Code monétaire et financier, du Code rural (assurance récolte), du Code de la construction, du Code de la route (art. L211-1 et suivants renvoyant au Code des assurances) et de la loi du 31 décembre 1989 deviennent orphelins. Le Bureau central de tarification (art. 19), l'ACPR (art. 31), le médiateur (art. 43) et l'ORIAS (art. 36) ne sont pas institués : renvoi à des organismes existants dont les textes sont abrogés. Les réserves mathématiques et les contrats vie en déshérence (loi Eckert) sont abrogés. La fin des associations de courtiers (art. 36 §2) comprend la perte de leur rôle de médiation et de garantie financière, imposée par l'art. 10 de la directive IDD.
Base : principe de continuité des services publics ; art. 37 et 21 C. ; directive 2016/97 art. 10 ; loi Eckert 2014-617.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Blue Team légistique : arbitrage des tickets Red Team

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** (partiel) | Réécrire les art. 45 et 50. Créer l'art. 51 (transitoire et renvois). Compléter l'art. 17 (procédure d'offre Badinter). | La loi Badinter (1985) survit hors code, mais sa procédure d'offre (anc. L. 211-8 à L. 211-24) est abrogée : le droit à indemnisation des victimes devient effectivement inapplicable. Il faut aussi un régime transitoire pour les sinistres et prescriptions en cours. Sur l'interruption et la suspension, le droit commun (art. 2233 s. C. civ.) s'applique : le grief est rejeté sur ce point. |
| **T-02** | **ACCEPTER** (b) / **REJETER** (a), (c) / **RISQUE** (d) | Préciser l'art. 16 (notion d'utilisation du véhicule, passagers, piétons, cyclistes). | (a) La directive 2004/113 ne vise que le sexe. La directive 2000/78 ne couvre pas la fourniture de services ; la directive 2000/43 et la loi 2008-496 s'appliquent hors code. (c) Supprimer une garantie d'État ne crée pas d'aide d'État au sens de l'art. 107 TFUE. (d) Le défaut d'assurance est sanctionné par l'art. L. 324-2 C. route, et l'art. 4 de la directive limite les contrôles. |
| **T-03** | **ACCEPTER** (partiel) | Préciser l'art. 8 (renvoi aux clauses abusives) et l'art. 11 (attribution juridique exacte). Créer l'art. 52 (vente à distance). | L'ancien art. L. 112-2-1, qui transpose la directive 2002/65, est abrogé : l'art. 49 ne suffit pas à garantir l'intelligibilité. L'art. 12 de la directive 2014/17 n'interdit pas les frais : l'attribution est fausse. Sont rejetés : la directive 2005/29 et le RGPD (régis hors code), ainsi que la critique de l'art. 12. Les seuils sont exacts et l'art. 22 §1 IDD autorise bien la dispense pour les grands risques. |
| **T-04** | **ACCEPTER** (art. 44 et 48) / **REJETER** (art. 3 et 8) / **RISQUE** (art. 6) | Réécrire l'art. 48 (échelle de sanctions). Supprimer la fiction de l'art. 44. | L'art. 8 DDHC s'applique aux sanctions administratives : un renvoi à des directives d'harmonisation minimale ne définit aucune peine. La fiction de l'art. 44 contredit les choix nationaux du code lui-même (art. 11, 19). Pour l'art. 3, la bonne foi est présumée (art. 2274 C. civ.) et la charge de la preuve suit l'art. 1353 C. civ. Pour l'art. 8, la règle *contra proferentem* résulte déjà de l'art. 1190 C. civ. et de l'art. L. 211-1 C. conso. |
| **T-05** | **ACCEPTER** (art. 15, 22, 46) / **REJETER** (art. 21) | Fusionner les art. 22 et 46. Réécrire l'art. 22 (financement du fonds de garantie). Circonscrire l'art. 15. | L'art. 34 C. permet à la loi ordinaire, et donc aussi aux LFSS, d'établir des impositions : une loi ne peut lier le législateur futur. Les art. 22 et 46 actuels sont donc inopérants et tarissent en pratique le FGAO, exigé par l'art. 10 de la directive 2009/103. L'art. 15 abroge des obligations situées hors code, dont la RC des professionnels de santé exigée par l'art. 4 §2 d) de la directive 2011/24. Il contredit aussi l'art. 38 (RC IDD). Sur l'art. 21, l'action décennale se transmet aux acquéreurs successifs : pas de rupture d'égalité. |
| **T-06** | **ACCEPTER** (partiel) | Créer l'art. 51 (renvois inter-codes, BCT, ORIAS, déshérence). Compléter l'art. 38 (art. 10 §6 IDD). | Les renvois des codes de la route, de la mutualité, de la sécurité sociale, monétaire et financier et rural deviennent orphelins : la rupture inter-codes est réelle. L'ACPR est instituée par l'art. L. 612-1 CMF, non abrogé : grief rejeté sur ce point. L'abrogation des associations de courtiers est maintenue, mais la protection des fonds des clients (art. 10 §6 IDD) doit être reprise. |

## 2. Texte normatif

**Art. 8 — rédaction**
> Toute clause d'exclusion de garantie est valable dès lors qu'elle est formulée en termes clairs, précis et lisibles dans le contrat remis au souscripteur. Elle est inopposable à l'assuré si elle est ambiguë ou si elle n'a pas été portée à sa connaissance avant la conclusion du contrat. Elle demeure soumise, dans les contrats conclus avec un consommateur, aux articles L. 212-1 et suivants du code de la consommation.

**Art. 11 — rédaction**
> Lorsque le prêteur exige une assurance en garantie d'un crédit immobilier, il accepte, en application de l'article 12, paragraphe 4, de la directive 2014/17/UE, tout contrat d'un autre assureur présentant un niveau de garantie équivalent. Il ne peut, à ce titre, ni modifier le taux d'intérêt du prêt ni percevoir de frais.

**Art. 16 — ajout d'un §3**
> 3. L'assurance couvre toute utilisation d'un véhicule conforme à sa fonction de moyen de transport au moment de l'accident, quels que soient le terrain et l'état de mouvement, au sens de l'article 1er, point 1 bis, de la directive 2009/103/CE. Elle couvre les dommages corporels des passagers, y compris le conducteur pour ses seuls ayants droit, ainsi que ceux des piétons, cyclistes et autres usagers non motorisés de la route, conformément à l'article 12 de cette directive.

**Art. 17 — ajout d'un §3**
> 3. Le §2 s'applique à toute victime d'un accident de la circulation survenu en France. À défaut d'offre dans le délai, ou en cas d'offre manifestement insuffisante, le montant de l'indemnité allouée produit de plein droit intérêt au double du taux de l'intérêt légal. Ces intérêts courent de l'expiration du délai jusqu'au jour de l'offre ou du jugement devenu définitif.

**Art. 22 — rédaction (financement du fonds de garantie)**
> L'organisme mentionné à l'article 18 est financé par une contribution assise sur les primes d'assurance automobile obligatoire, à la charge des entreprises d'assurance. La loi en fixe l'assiette, le taux maximal et les modalités de recouvrement.

**Art. 15 — compléter la dernière phrase**
> […] sont abrogées. Le présent article ne s'applique pas aux obligations d'assurance prévues par d'autres codes ou lois, notamment celles imposées aux professionnels de santé, ni à celles qui résultent du droit de l'Union européenne, y compris l'article 38.

**Art. 38 — ajout**
> Les intermédiaires qui encaissent des primes ou des sommes destinées aux clients justifient d'une garantie financière spéciale ou d'un cantonnement de ces fonds, conformément à l'article 10, paragraphe 6, de la directive (UE) 2016/97.

**Art. 44 — suppression de la seconde phrase**
> Les dispositions du présent code qui transposent un acte de l'Union européenne s'interprètent conformément à cet acte. Toute restriction nationale à la liberté contractuelle ou tarifaire en assurance est d'interprétation stricte.

**Art. 45 — rédaction**
> Les contrats en cours à la date d'entrée en vigueur du présent code demeurent régis par les dispositions législatives et réglementaires antérieures, qui leur restent applicables jusqu'à leur première échéance annuelle suivant cette date. Au-delà de cette échéance, la loi nouvelle s'applique. Les sinistres survenus avant l'échéance restent régis par la loi antérieure jusqu'à leur règlement définitif. Les prescriptions en cours sont régies par l'article 2222 du code civil.

**Art. 46 — rédaction (absorbe l'ancien art. 22)**
> Aucune imposition, surprime obligatoire ou contribution ne peut être perçue sur les primes d'assurance si elle n'a pas été établie par la loi, dans le respect de l'article 34 de la Constitution et des lois organiques relatives aux lois de finances et aux lois de financement de la sécurité sociale.

**Art. 48 — rédaction**
> 1. Les manquements aux obligations du présent code et des actes de l'Union qu'il mentionne sont sanctionnés par l'ACPR, après procédure contradictoire et sous réserve de l'article 47. Les sanctions possibles sont l'avertissement, le blâme, l'interdiction temporaire ou définitive d'exercer, le retrait d'agrément ou de l'immatriculation et une sanction pécuniaire.
> 2. La sanction pécuniaire ne peut excéder :
> - pour une personne morale, 5 000 000 euros ou 5 % du chiffre d'affaires annuel ;
> - pour une personne physique, 700 000 euros ;
> - ou, dans tous les cas, le double de l'avantage retiré du manquement, conformément à l'article 33 de la directive (UE) 2016/97.
> 3. La sanction est proportionnée à la gravité du manquement. Elle est susceptible d'un recours de pleine juridiction devant le Conseil d'État.
> 4. Les manquements purement formels ne sont pas pénalement sanctionnés.

**Art. 50 §1 — rédaction**
> 1. À l'entrée en vigueur du présent code, l'ancien code des assurances est abrogé, sous réserve des articles 45, 49 et 51.

**Art. 51 (nouveau) — Continuité inter-codes et organismes**
> 1. Les références faites par d'autres codes ou lois à des dispositions de l'ancien code des assurances s'entendent des dispositions correspondantes du présent code. À défaut de disposition correspondante, la disposition visée demeure en vigueur pour les besoins de ce renvoi jusqu'à sa codification dédiée. Un décret en Conseil d'État publie la table de concordance avant l'entrée en vigueur du présent code.
> 2. Le bureau central de tarification exerce la mission prévue à l'article 19. Le registre unique des intermédiaires (ORIAS) tient le registre prévu à l'article 36. Ces deux organismes ainsi que le fonds de garantie des assurances obligatoires de dommages, chargé de la mission prévue à l'article 18, sont maintenus dans leur statut actuel.
> 3. Les sommes dues au titre des contrats d'assurance sur la vie non réclamées sont, à l'issue d'un délai de dix ans à compter de la connaissance du décès, déposées à la Caisse des dépôts et consignations. Elles y sont tenues à la disposition des bénéficiaires pendant vingt ans.

**Art. 52 (nouveau) — Contrats conclus à distance**
> Le consommateur qui conclut un contrat d'assurance à distance dispose d'un délai de renonciation de quatorze jours calendaires révolus, sans motif ni pénalité. Ce délai est de trente jours pour l'assurance sur la vie (article 10). Les informations précontractuelles lui sont fournies sur support durable, conformément à la directive 2002/65/CE, puis aux dispositions de la directive (UE) 2023/2673 à compter de leur date d'application.

## 3. Verdict

`50 articles actuels -> 52 articles V2` : 2 créations (art. 51 et 52), une fusion (art. 22 et 46, le numéro 22 étant réaffecté au financement du FGAO), 10 articles précisés.

Failles critiques neutralisées : 5 sur 6. Restent documentés en risque résiduel : la suspension de garantie face aux tiers en assurance obligatoire (art. 6, couverte par le FGAO) et les contrôles d'assurance automobile (Code de la route). Les surtranspositions demandées sont rejetées : discrimination hors sexe, dommages-ouvrage, directive 2005/29, RGPD, CCR.
