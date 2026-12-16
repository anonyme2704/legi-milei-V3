# Audit Red Team / Blue Team — Code de la voirie routière minimal

- **Articles actuels** : 40 (remplace 444 art. LEGI)
- **Coût API réel** : **$0.2242** (RT `$0.0407` · BT `$0.1835`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM – PASSE 1 : 6 tickets priorisés**

**T-01 | CC | CRITIQUE | Art. 16, 30, 39**
Faille : l'art. 16 fait décider le Parlement, à l'échéance, entre gratuité et nouvelle concession, et les art. 16/17 imposent « plafonnement de rentabilité » et publication intégrale des contrats. Or l'art. 39 abroge d'un bloc 444 articles sans table de concordance ni régime transitoire. Les dispositions sur le domaine public, la police de la conservation, les redevances d'occupation et les servitudes disparaissent sans remplacement, ce qui crée une incompétence négative. L'art. 17 expose en outre les secrets d'affaires des concessionnaires (contrats, marges) sans réserve, alors que ces contrats sont en cours (art. 30), d'où une atteinte à la liberté d'entreprise (art. 4 DDHC) et à l'économie des contrats légalement conclus (art. 16 DDHC).
Base : art. 34 Const. ; objectif à valeur constitutionnelle d'accessibilité et d'intelligibilité de la loi ; art. 4 et 16 DDHC ; décision CC 2013-672 DC (légitimes attentes et contrats en cours) ; directive (UE) 2016/943 (secret des affaires).

**T-02 | COM | CRITIQUE | Art. 7, 15, 20, 31**
Faille : l'art. 7 prévoit un permis tacite en 30 jours pour les réseaux de télécoms, d'énergie et d'eau. Il peut contredire le code des communications électroniques européen (directive 2018/1972, art. 43-44 sur les droits de passage, qui exige décision motivée) et le droit de l'environnement, car le silence vaudrait accord sur le domaine public, y compris pour les réseaux dangereux. L'art. 31 interdit toute « contrainte excédant les directives », ce qui bloque la transposition correcte des normes de sécurité (par ex. règlement (UE) 2023/1804 AFIR sur les bornes de recharge, directive 2004/54/CE sur les tunnels, 2008/96 sur les audits). L'art. 15 ne vise que la 1999/62 « fondée sur les coûts » sans mentionner la modulation CO2, et l'art. 20 interdit une redevance nationale sans loi de finances, ce qui est contradictoire avec l'art. 7a de la directive 2022/362 (obligation de moduler).
Base : directives 2018/1972, 1999/62 modifiée, 2004/54/CE, 2008/96/CE ; principe de primauté ; art. 288 TFUE.

**T-03 | AVO | HAUTE | Art. 3, 11, 12, 14, 22, 33**
Faille : plusieurs obligations n'ont aucune sanction ni autorité de contrôle. Art. 3 (surveillance des ponts) : pas de périodicité, de norme technique, de sanction, ni de responsable en cas de défaillance. Art. 12 (viabilité hivernale) : seul le « dégagement rapide » est visé, sans délai. L'art. 11 pose la responsabilité de manière trop générale, sans reprise de la jurisprudence de l'ouvrage public (charge de la preuve, faute de la victime, entretien normal), ce qui ouvre un contentieux imprévisible. L'art. 14 vise la « surcharge illégale » sans définir le seuil ni la procédure de constatation (la contravention de grande voirie est supprimée). L'art. 33 (mise en demeure préalable) n'indique pas ce qu'est un « manquement formel », ce qui ouvre un contournement par les contrevenants.
Base : art. 8 DDHC (légalité des délits et des peines) ; art. 34 Const. ; jurisprudence CE sur la responsabilité pour dommage de travaux publics.

**T-04 | TERRAIN | HAUTE | Art. 4, 5, 10, 24, 37**
Faille : des effets de bord inter-codes bloquent l'application. L'art. 4 (déclassement sur consultation de 15 jours) ne précise pas les routes départementales ou nationales (compétence de l'État ou du département), et n'articule pas les exigences d'enquête publique du code de l'expropriation et du code de l'environnement (art. L123-1). L'art. 10 autorise la cession des chemins ruraux sans les garanties de désaffectation et de mise en demeure de l'association foncière, ce qui contredit la jurisprudence sur l'inaliénabilité tant que le chemin est affecté à l'usage du public. L'art. 5 ne précise pas la procédure de l'alignement (arrêté, enquête, délai de péremption) et son articulation avec l'expropriation. L'art. 24 crée une « procédure unique » inconnue du CG3P minimal ou du code de l'urbanisme et renvoie à des textes qui n'existent pas dans le présent code. L'art. 37 renvoie à deux codes « minimaux » dont le contenu n'est pas garanti.
Base : art. L161-1 s. code rural (chemins ruraux) ; art. 17 DDHC ; objectif d'intelligibilité de la loi.

**T-05 | CC | HAUTE | Art. 24, 32, 7**
Faille : l'art. 24 (« purge contentieuse en 60 jours ») et l'art. 32 (litige tranché en 60 jours sans conséquence en cas de dépassement) portent atteinte au droit au recours effectif et à l'indépendance de la juridiction administrative, car le législateur ne peut pas enfermer le juge dans un délai impératif sans garantie des droits de la défense. L'art. 32 ne précise ni la juridiction, ni l'effet du dépassement du délai. La combinaison avec la permission tacite de l'art. 7 prive les tiers (riverains, environnement) d'un contrôle préalable. Le droit à un environnement sain (art. 1 Charte de l'environnement) n'est pas pris en compte : aucune évaluation environnementale, alors que la directive 2011/92/UE l'impose pour certains projets routiers.
Base : art. 16 DDHC ; art. 6 et 13 CEDH ; Charte de l'environnement, art. 7 ; directive 2011/92/UE ; Convention d'Aarhus.

**T-06 | COM | MOYENNE | Art. 16, 19, 21, 23, 38**
Faille : le recours aux concessions (art. 16, 19, 38) ne vise pas les directives 2014/23/UE (concessions) et 2014/24/UE (marchés), notamment les règles de modification substantielle des contrats, de durée maximale et de publicité. L'art. 16, qui impose « gratuité ou concession courte » sans autre option (régie, quasi-régie), peut contredire les principes de libre administration et de choix du mode de gestion. L'art. 21 confie à l'ART un contrôle sans moyens, sans pouvoir de sanction et sans coordination avec l'Autorité de la concurrence. L'art. 23 renvoie à l'interopérabilité du SET sans citer la directive (UE) 2019/520, d'où une transposition incomplète et un défaut de sécurité juridique, notamment pour la protection des données personnelles collectées (art. 18 flux libre et RGPD).
Base : directives 2014/23/UE, 2019/520/UE, règlement (UE) 2016/679 (RGPD), art. 56 TFUE.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Blue Team rédacteur légistique

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** (partiel) | Réécrire art. 17 et 39 ; créer art. 14 bis (police de la conservation et redevances) | L'abrogation sèche supprime la police domaniale, la contravention de grande voirie (CGV) et les redevances, ce qui crée une incompétence négative (art. 34 Const.). La publication intégrale des contrats viole le secret des affaires (art. L311-6 CRPA, dir. 2016/943). Le plafonnement de rentabilité ne s'applique qu'aux contrats futurs : il est donc conforme. |
| **T-02** | **ACCEPTER** (partiel) | Réécrire art. 7, 15 et 31 ; maintenir art. 20 | L'art. 31 bloque les règlements UE et les impératifs de sécurité. L'art. 15 omet la modulation CO2 obligatoire (dir. 2022/362). L'accord tacite pour les réseaux dangereux et les projets soumis à évaluation environnementale est fragile. L'art. 20 ne vise que le réseau non concédé : la directive n'impose rien sur ce réseau. |
| **T-03** | **ACCEPTER** (partiel) | Préciser art. 3 (périodicité), art. 14 (surcharge) et art. 33 (« manquement formel ») ; maintenir art. 11 et 12 | La sanction et la constatation de la surcharge ne sont pas définies, ce qui pose un problème au regard de l'art. 8 DDHC. Le régime de l'art. 11 est jurisprudentiel et stable : le codifier rigidifierait le droit. Imposer un délai de déneigement relève de la bureaucratie. |
| **T-04** | **ACCEPTER** (partiel) | Préciser art. 5 et art. 10 ; fusionner art. 24 avec art. 32 ; maintenir art. 4 et 37 | La cession d'un chemin rural affecté au public sans enquête porte atteinte à la protection du domaine affecté. L'alignement sans procédure méconnaît l'art. 17 DDHC. La « procédure unique » de l'art. 24 est un renvoi vide. L'art. 4 vise déjà la « collectivité propriétaire ». L'art. 37 est un renvoi intra-systémique assumé. |
| **T-05** | **ACCEPTER** | Réécrire art. 32 ; supprimer la « purge » de l'art. 24 ; réserver l'évaluation environnementale | Un délai impératif imposé au juge viole l'art. 16 DDHC. L'absence d'évaluation environnementale enfreint la dir. 2011/92/UE et l'art. 7 de la Charte de l'environnement. |
| **T-06** | **ACCEPTER** (partiel) | Viser les dir. 2014/23 et 2019/520 ainsi que le RGPD dans les art. 16, 18, 19, 23 et 38 ; ajouter l'option de la régie à l'art. 16 ; maintenir art. 21 | La transposition est incomplète et la limitation des modes de gestion est fragile. L'ART dispose déjà de pouvoirs d'enquête et de sanction (code des transports) : créer de nouveaux pouvoirs serait superflu. |

## 2. Textes normatifs

**Art. 3 (réécrit).** Chaque gestionnaire de voirie inspecte ses ponts et ouvrages d'art au moins tous les trois ans, et chaque année pour ceux classés en état dégradé. Il publie en open data leur état structurel et leur programme d'entretien. Les ouvrages présentant un risque pour la sécurité des usagers font l'objet sans délai d'une restriction de circulation.

**Art. 5 (complété).** Le plan d'alignement est approuvé par l'autorité gestionnaire après enquête publique. Il attribue à la collectivité le sol des propriétés non bâties qu'il inclut, moyennant une indemnité juste et préalable fixée, à défaut d'accord amiable, comme en matière d'expropriation. Les terrains bâtis ne sont frappés que d'une servitude de reculement. Aucune emprise bâtie ne peut être acquise sans accord amiable ou expropriation.

**Art. 7 (réécrit).** Les permissions de voirie nécessaires au déploiement des réseaux de communications électroniques, d'électricité, de chaleur ou de bornes de recharge sont délivrées dans un délai de trente jours. Ces permissions respectent les principes de transparence et de non-discrimination de la directive (UE) 2018/1972. Le silence vaut accord. Il vaut toutefois rejet pour :
- les canalisations de transport de matières dangereuses ;
- les projets soumis à évaluation environnementale.

Tout refus est motivé.

**Art. 10 (complété).** Les chemins ruraux appartiennent au domaine privé des communes. Lorsqu'un chemin rural cesse d'être affecté à l'usage du public, la commune peut, après constatation de sa désaffectation et enquête publique, le céder ou l'échanger, prioritairement au profit des riverains.

**Art. 14 (complété).** Constitue une surcharge illégale toute circulation excédant les poids et dimensions fixés par le Code de la route minimal ou par arrêté de restriction publié.

**Art. 14 bis (nouveau) — Police de la conservation et occupation du domaine.**
1. Toute atteinte à l'intégrité ou à l'usage du domaine public routier constitue une contravention de grande voirie. Il en va ainsi de l'occupation sans titre, de la dégradation et du dépôt.
2. Cette contravention est constatée par les agents assermentés du gestionnaire et les officiers de police judiciaire, puis poursuivie devant le juge administratif.
3. Elle est punie de l'amende prévue pour les contraventions de cinquième classe, sans préjudice de la remise en état aux frais du contrevenant.
4. L'occupation privative du domaine public routier donne lieu à une redevance tenant compte des avantages procurés à l'occupant, sauf exonération légale.

**Art. 15 (réécrit).** Conformément à la directive 1999/62/CE telle que modifiée, notamment par la directive (UE) 2022/362, les péages autoroutiers sont fondés sur les coûts d'infrastructure. Ils sont modulés pour les véhicules lourds selon leur classe d'émissions de CO2. Ils s'appliquent sans discrimination entre usagers européens.

**Art. 16 (réécrit).** Toute prolongation de concession autoroutière sans mise en concurrence est interdite, sauf dans les cas limitativement admis par la directive 2014/23/UE. À l'échéance de chaque concession, le Parlement choisit entre trois options :
- la gratuité d'usage ;
- l'exploitation en régie ou par un organisme public ;
- une nouvelle concession attribuée par appel d'offres ouvert, d'une durée limitée à l'amortissement des investissements et assortie d'un plafonnement de rentabilité.

**Art. 17 (réécrit).** Sont publiés gratuitement en open data, sous la seule réserve du secret des affaires apprécié dans les conditions de l'article L. 311-6 du code des relations entre le public et l'administration :
- les contrats de concession autoroutière et leurs avenants ;
- les recettes de péage ;
- les coûts d'entretien ;
- les taux de rentabilité.

Les clauses tarifaires et les engagements de travaux ne peuvent être occultés.

**Art. 18 (complété).** Les données collectées pour le péage en flux libre sont traitées conformément au règlement (UE) 2016/679. Elles ne sont conservées que le temps nécessaire au recouvrement.

**Art. 19 et 38 (complétés).** Les attributions sont effectuées conformément à la directive 2014/23/UE.

**Art. 23 (réécrit).** Conformément à la directive (UE) 2019/520, les systèmes de télépéage assurent l'interopérabilité du service européen de télépéage. Ils permettent l'usage d'un badge unique sans surcoût.

**Art. 24 (réécrit).** Les projets de déviation, de sécurisation de routes nationales et de désenclavement rural sont instruits par priorité. Leur instruction respecte l'évaluation environnementale et la participation du public prévues par la directive 2011/92/UE. Leur contentieux relève de l'article 32.

**Art. 31 (réécrit).** Aucun décret ni arrêté ne peut ajouter aux directives européennes de contrainte technique routière sans motif impérieux de sécurité expressément justifié. Le présent article ne fait pas obstacle à l'application des règlements de l'Union.

**Art. 32 (réécrit).** Les recours contre les décisions relatives aux projets routiers mentionnés à l'article 24 sont jugés en premier et dernier ressort par la cour administrative d'appel territorialement compétente. Celle-ci statue dans un délai de dix mois. Le dépassement de ce délai est sans incidence sur sa compétence. Les droits des tiers et les procédures d'urgence demeurent garantis.

**Art. 33 (complété).** Est un manquement formel le défaut de déclaration, d'affichage ou de pièce administrative sans atteinte à l'intégrité du domaine ni à la sécurité de la circulation.

**Art. 39 (réécrit).** Les 444 articles législatifs du Code de la voirie routière antérieur sont abrogés. Les actes réglementaires pris pour leur application, les plans d'alignement et les servitudes régulièrement établies demeurent en vigueur, en tant qu'ils ne sont pas contraires au présent code, jusqu'à leur remplacement. Une table de concordance est publiée au plus tard à la date d'entrée en vigueur.

## 3. Verdict

`40 articles actuels -> 41 articles V2` (création de l'art. 14 bis ; 14 articles amendés ; les art. 4, 11, 12, 20, 21 et 37 sont maintenus en l'état).

Six failles critiques sont neutralisées :
- l'incompétence négative domaniale ;
- le secret des affaires ;
- la modulation CO2 Eurovignette ;
- l'atteinte à l'office du juge ;
- l'absence d'évaluation environnementale ;
- l'insuffisance de la transposition des directives 2014/23 et 2019/520.

Risque résiduel : le dimensionnement du plafonnement de rentabilité (art. 16).
