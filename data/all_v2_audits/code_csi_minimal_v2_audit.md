# Audit Red Team / Blue Team — Code de la sécurité intérieure (CSI) minimal

- **Articles actuels** : 55 (remplace 2,888 art. LEGI)
- **Coût API réel** : **$0.3753** (RT `$0.0547` · BT `$0.3206`)

---
## Passe 1 — Red Team 4 chapeaux

# PASSE 1 — AUDIT RED TEAM 4 CHAPEAUX : 6 TICKETS PRIORISÉS

**T-01 | CC | CRITIQUE | Art. 3, 8, 35 (et 1)**
Faille : l'art. 3 laisse au maire la décision « libre » de l'armement et des équipements de la police municipale, sans cadre national (doctrine d'emploi, convention de coordination, agrément par le préfet et le procureur). C'est une incompétence négative du législateur. L'art. 8 autorise les services internes de sécurité des transports à « appréhender » en flagrance, sans définir leurs pouvoirs (palpations, fouilles, contrôle d'identité) ni leur contrôle. L'art. 35 confie des « bâtiments publics non régaliens » à des privés sans critère. Cela revient à une délégation de pouvoirs de police, sans les garanties qu'exige la jurisprudence sur la sécurité privée (nouveau angle : ce n'est pas la frontière de l'art. 1, mais l'absence de définition légale des pouvoirs délégués).
Base : art. 34 et 72 Const. (libre administration limitée par la loi) ; art. 12 DDHC ; CC 2011-625 DC ; CC 2021-817 DC ; CC 2025-885 DC (polices municipales).

**T-02 | CC | CRITIQUE | Art. 4, 7, 21, 22, 50**
Faille : plusieurs mesures restrictives de liberté n'ont ni critères ni garanties de procédure. L'art. 4 prévoit une « interpellation immédiate » et une « interdiction judiciaire de manifester » sans critère précis, alors que la notion de « port d'arme par destination » est floue. L'art. 7 permet une fermeture préfectorale de 6 mois avec un juge des référés en 48 h, mais sans préciser si le recours est suspensif, ni la notion de « base de trafic » ou de « blanchiment avéré » (qui constate l'« avéré » ?). L'art. 21 ne fixe ni durée, ni plafond de renouvellement, ni détail des obligations, ni délai du contrôle (« rapide »). L'art. 22 ne définit pas « manifeste ». Le délai de 30 jours de l'art. 50 est incompatible avec les référés-liberté (48 h, art. L. 521-2 CJA), et il est sans effet en cas de silence ou d'inertie du juge.
Base : art. 34 Const. ; art. 8, 9 et 11 DDHC ; art. 66 Const. ; CC 2017-695 QPC (MICAS) ; CC 2020-845 QPC ; CC 2020-801 DC ; CC 2019-780 DC (manifestations, interdiction administrative de manifester).

**T-03 | COM | CRITIQUE | Art. 14, 16, 17, 23, 15**
Faille : l'AI Act (règl. UE 2024/1689, art. 5 §1 h) n'est pas transposé dans le texte. L'art. 16 ne prévoit ni autorisation préalable judiciaire ou administrative indépendante, ni liste fermée d'infractions, ni DPIA/AIPD. Les art. 14 et 17 se limitent à la « directive 2016/680 au strict plancher » : ils omettent le RGPD pour la vidéoprotection privée (art. 15, commerces), les droits des personnes (information, accès, effacement), l'autorité de contrôle (CNIL) et la journalisation. L'art. 15 supprime tout contrôle préalable : il faut au moins une AIPD et un avis CNIL pour les dispositifs à grande échelle (art. 35 RGPD), et une déclaration « attestant » n'est vérifiée par personne. L'art. 23 (interopérabilité) ne respecte pas les règlements (UE) 2019/817 et 2019/818 ni la limitation des finalités.
Base : règl. (UE) 2024/1689 ; règl. (UE) 2016/679 art. 35 ; dir. (UE) 2016/680 art. 4, 8, 10, 20, 25 ; CJUE C-205/21 (collecte biométrique) ; CJUE La Quadrature du Net (C-511/18).

**T-04 | AVO | HAUTE | Art. 29, 31, 51, 9, 12**
Faille : les sanctions sont lacunaires ou contradictoires. L'art. 29 vise les catégories A et B, mais la catégorie C n'est pas sanctionnée (alors que l'art. 25 la soumet à déclaration). Aucune sanction ne couvre les armuriers (art. 28), la sécurité privée (art. 34, 35, 43), les stands de tir (art. 32) ni le port d'arme blanche (art. 30, « sanctionné » sans texte d'incrimination, contraire au principe de légalité des délits). L'art. 29 impose une peine « ferme » obligatoire, ce qui heurte le principe d'individualisation des peines. L'art. 31 déclenche l'inscription « immédiate » dès la condamnation, y compris non définitive, sans voie de recours. L'art. 9 (anonymisation des agents) peut porter atteinte aux droits de la défense et au contradictoire, sans mécanisme de levée judiciaire. L'art. 12 confie les enquêtes « sous l'autorité exclusive du procureur », ce qui supprime l'IGPN/IGGN, le Défenseur des droits et le juge d'instruction, et ne répond pas au critère d'indépendance (le parquet français n'est pas indépendant du pouvoir exécutif au sens de la CEDH). L'art. 51 « dépénalise » sans liste d'infractions concernées ni articulation avec les contraventions existantes.
Base : art. 8 DDHC (légalité et nécessité des peines) ; CC 2005-520 DC (individualisation) ; art. 6 CEDH ; CEDH Medvedyev (parquet) ; CJUE C-452/16 PPU Poltorak.

**T-05 | TERRAIN | CRITIQUE | Art. 54, 55, 48, 53, 44, 45**
Faille : l'abrogation sèche de 2 888 articles pour les remplacer par 55 crée un vide opérationnel que 6 mois ne comblent pas. Disparaissent notamment : les régimes de la garde à vue de sécurité privée et de leurs sanctions, les fichiers (TAJ, FPR, FAED, FNAEG), les cadres de la vidéoprotection de la RATP/SNCF, les polices spéciales (armes, sécurité des grands événements, JO), la réserve civile, le statut des ASVP et des gardes champêtres, le régime des gendarmes, le CNAPS (art. 34 le supprime sans réaffecter ses pouvoirs disciplinaires), les dispositions sur Mayotte, la Polynésie et la Nouvelle-Calédonie (applicabilité outre-mer, art. 73-74 Const.). L'art. 48 ne maintient que les autorisations en cours, pas leurs règles de renouvellement ni de retrait. Aucun texte de coordination ni de décrets d'application n'est prévu. L'art. 44 supprime des organes (CNAPS, CNIL ?) sans les nommer, ce qui expose à des contentieux sur l'étendue de l'abrogation. L'art. 53 renvoie à un « CESEDA minimal » qui n'existe pas dans le droit positif.
Base : objectif d'intelligibilité et d'accessibilité de la loi (CC 99-421 DC) ; principe de sécurité juridique ; art. 34 Const. ; art. 73-74 Const. ; art. 38 Const.

**T-06 | COM | HAUTE | Art. 25–28, 33, 49, 36**
Faille : la directive (UE) 2021/555 est mal transposée. L'art. 25 ne retient que les catégories A, B et C, mais la directive impose aussi d'autres obligations, comme le traçage de chaque arme (marquage, art. 4), l'archivage des données pendant 30 ans (art. 4 §2), l'évaluation médicale et psychologique (art. 5 : une « attestation médicale simple » à l'art. 27 est insuffisante), les contrôles continus (art. 5 §2), le régime des armes à blanc et à alarme, des répliques et des armes neutralisées (règl. d'exécution (UE) 2015/2403 : l'art. 33 les laisse « circuler librement » alors que la directive impose une vérification de neutralisation et une preuve), et le courtage (art. 17). Les délais de 15 et 30 jours à l'art. 26 et à l'art. 27 sont sans mécanisme de silence ou de sanction. L'art. 49 (interdiction de la sur-transposition) est un contre-sens : la directive est d'harmonisation minimale (art. 3 : les États peuvent durcir), et une telle interdiction limite l'art. 29. Il en est de même pour la sécurité nationale (art. 4 TUE). L'art. 36 ne transpose ni la dir. 2005/36/CE (procédure de reconnaissance, mesures compensatoires) ni la dir. (UE) 2018/958 (proportionnalité). La reconnaissance en 15 jours est irréaliste et sans base légale en cas de silence.
Base : dir. (UE) 2021/555 art. 3, 4, 5, 17 ; dir. 2005/36/CE ; art. 4 §2 TUE ; art. 288 TFUE.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM : ARBITRAGE LÉGISTIQUE

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécriture des art. 3, 8 et 35 | Le texte délègue à des personnes privées et au maire des pouvoirs de police non définis. C'est une incompétence négative au regard de l'art. 34 Const. et de l'art. 12 DDHC (CC 2021-817 DC). La libre administration est conservée. |
| **T-02** | **ACCEPTER** | Réécriture des art. 4, 7, 21, 22 et 50 | Ces mesures privatives de liberté n'ont pas de critères légaux (CC 2017-695 QPC, CC 2019-780 DC). L'art. 50 entre en conflit avec les référés du CJA (art. L. 521-1 et L. 521-2). |
| **T-03** | **ACCEPTER partiellement** | Précision des art. 14, 15, 16, 17 et 23 | L'AI Act et le RGPD sont d'application directe, donc il n'y a rien à « transposer ». Mais l'art. 16 ouvre une identification biométrique sans le cadre exigé par l'art. 5 §2-5 du règl. (UE) 2024/1689, et l'art. 15 autorise des commerces à filmer la voie publique (CC 94-352 DC). Le retour de commissions préalables est rejeté : l'AIPD de l'art. 35 RGPD s'applique de plein droit. |
| **T-04** | **ACCEPTER** | Réécriture des art. 9, 12, 29, 30, 31 et 51, et création d'un art. 29-1 | Le texte contient des incriminations sans peine (art. 8 DDHC), une peine « ferme » automatique contraire à l'individualisation (CC 2005-520 DC), une inscription sans condamnation définitive, et une anonymisation sans levée judiciaire. Le procureur reste maître des enquêtes, mais l'exclusivité est supprimée (exigence d'enquête indépendante, art. 2 CEDH, *Ramsahai*). |
| **T-05** | **ACCEPTER** | Réécriture des art. 44, 45, 53 et 54, et création d'un art. 54-1 | L'abrogation sèche crée un vide (fichiers, CNAPS, ASVP, gardes champêtres, grands événements, outre-mer). Elle méconnaît l'objectif d'intelligibilité (CC 99-421 DC) et la sécurité juridique. Le « CESEDA minimal » n'existe pas. |
| **T-06** | **ACCEPTER partiellement** | Précision des art. 26, 27, 28, 33, 36 et 49 | Le marquage, l'archivage sur 30 ans, l'évaluation psychique, le courtage, la neutralisation (règl. 2015/2403) et la procédure de la dir. 2005/36/CE sont des obligations UE réelles. La grief de contrariété au droit de l'UE de l'art. 49 est **rejeté** : une interdiction de surtransposition par voie *réglementaire* est licite. On ajoute seulement une réserve de transposition et de sécurité nationale. |

## 2. Texte normatif prêt à insérer

**Art. 3 (rédaction nouvelle)**
« Le maire décide de la création, des effectifs et des équipements de la police municipale, y compris les caméras individuelles. Les agents sont agréés par le procureur de la République et le préfet.
Le préfet, à la demande motivée du maire, autorise l'armement des agents. Il statue dans un délai d'un mois au vu d'une convention de coordination avec les forces de sécurité de l'État. Son silence vaut acceptation. Il ne peut refuser que pour un motif tiré de la formation ou de la probité des agents. Un décret en Conseil d'État fixe les catégories d'armes et la formation exigée.
Les agents de police municipale consultent directement les fichiers des véhicules volés, de l'assurance des véhicules et des personnes recherchées, dans la stricte limite des besoins de leurs missions. Chaque consultation est journalisée. »

**Art. 8 (rédaction nouvelle)**
« Les agents des services internes de sécurité de la SNCF et de la RATP, agréés par le préfet, peuvent, dans les emprises et véhicules de transport :
1° inspecter visuellement les bagages et, avec le consentement de la personne, les fouiller ;
2° procéder à des palpations de sécurité, avec le consentement de la personne et par un agent du même sexe ;
3° en cas de crime ou délit flagrant puni d'emprisonnement, appréhender l'auteur dans les conditions de l'article 73 du code de procédure pénale et le présenter sans délai à un officier de police judiciaire.
En cas de refus de la personne, l'agent peut lui interdire l'accès au véhicule ou à l'emprise. Les agents ne procèdent à aucun contrôle d'identité. Ils agissent sous le contrôle du préfet, qui peut suspendre ou retirer l'agrément. »

**Art. 35 (rédaction nouvelle)**
« Les entreprises de sécurité privée peuvent surveiller les biens, sites privés, commerces, événements culturels ou sportifs, ainsi que les bâtiments publics dont la surveillance ne relève pas de la défense nationale ou d'une mission de souveraineté. Cette surveillance s'exerce à l'intérieur des lieux concernés.
Sur la voie publique, la surveillance ne peut s'exercer qu'aux abords immédiats de ces lieux, et sur autorisation préfectorale limitée dans le temps et l'espace, pour prévenir des atteintes aux biens et personnes qu'elles gardent.
Aucun pouvoir de police judiciaire, de contrôle d'identité ou de contrainte ne peut leur être délégué. »

**Art. 4 (rédaction nouvelle)**
« La liberté de manifester pacifiquement s'exerce sur déclaration en mairie ou en préfecture trois jours francs à l'avance. L'autorité de police ne peut interdire une manifestation que si l'interdiction est le seul moyen de prévenir un trouble grave à l'ordre public.
Les infractions commises à l'occasion d'une manifestation sont poursuivies selon le code de procédure pénale. Elles comprennent :
- le port d'une arme ou d'un objet utilisé ou destiné à être utilisé comme arme au sens de l'article 132-75 du code pénal ;
- la dissimulation volontaire du visage sans motif légitime au sens de l'article 431-9-1 du même code ;
- les violences et les dégradations.
Pour ces infractions, la juridiction peut prononcer la peine complémentaire d'interdiction de participer à des manifestations, pour une durée maximale de trois ans, dans les conditions de l'article 131-32-1 du code pénal. »

**Art. 7 (rédaction nouvelle)**
« Le préfet peut ordonner, par arrêté motivé, la fermeture provisoire d'un établissement pour une durée maximale de six mois. Il le fait au vu de faits matériels constatés par procès-verbal d'officier ou d'agent de police judiciaire, établissant que l'établissement est le lieu habituel ou le support :
- d'un trafic de stupéfiants ;
- d'une vente illicite d'armes ;
- ou d'opérations de blanchiment au sens de l'article 324-1 du code pénal.
L'exploitant est mis à même de présenter ses observations, sauf urgence motivée. Les recours des articles L. 521-1 et L. 521-2 du code de justice administrative lui sont ouverts. Le juge des référés statue dans les quarante-huit heures. La mesure cesse de plein droit en cas de classement sans suite ou de relaxe. »

**Art. 21 (rédaction nouvelle)**
« Aux seules fins de prévenir un acte de terrorisme, le ministre de l'intérieur peut prendre une mesure individuelle de contrôle administratif et de surveillance. Il doit exister des raisons sérieuses de penser que le comportement de la personne constitue une menace d'une particulière gravité, et que cette personne soit entretient des relations habituelles avec des personnes ou organisations terroristes, soit soutient ou adhère à des thèses incitant au terrorisme.
La mesure peut comporter :
- l'interdiction de sortir d'un périmètre au moins communal ;
- une obligation de présentation, au plus une fois par jour ;
- la déclaration du domicile ;
- l'interdiction d'entrer en relation avec des personnes nommément désignées.
Elle est prise pour trois mois au plus. Elle est renouvelable par décision motivée, dans la limite de douze mois cumulés. Tout renouvellement au-delà de six mois exige des éléments nouveaux ou complémentaires.
La personne peut saisir le tribunal administratif, qui statue dans un délai de soixante-douze heures, sans préjudice des référés. »

**Art. 22 (rédaction nouvelle)**
« Sans décision juridictionnelle préalable, aucun blocage de service en ligne ne peut être ordonné, sauf dans les cas suivants :
- les injonctions de retrait de contenus à caractère terroriste prises en application du règlement (UE) 2021/784 ;
- le retrait ou le blocage de contenus relevant manifestement, à leur seule lecture, des articles 421-2-5 ou 227-23 du code pénal.
Ces mesures sont notifiées sans délai à une personnalité qualifiée désignée par la CNIL, qui peut saisir le juge administratif. Ce juge statue en référé dans les quarante-huit heures. »

**Art. 50 (rédaction nouvelle)**
« Sans préjudice des articles L. 521-1 et L. 521-2 du code de justice administrative, le recours au fond contre un refus ou un retrait de carte professionnelle ou d'autorisation d'arme est jugé dans un délai de trente jours. »

**Art. 14 (rédaction nouvelle)**
« Les traitements de données à des fins de prévention et de détection des infractions pénales et d'exécution des sanctions respectent la directive (UE) 2016/680. Les autres traitements, notamment la vidéoprotection privée, respectent le règlement (UE) 2016/679.
La CNIL est l'autorité de contrôle. Les droits d'information, d'accès, de rectification et d'effacement s'exercent dans les conditions de la loi n° 78-17 du 6 janvier 1978. Toute consultation est journalisée. »

**Art. 15 — alinéa ajouté**
« Les commerces ne peuvent filmer la voie publique qu'aux abords immédiats de leurs accès exposés à des risques d'agression ou de vol. La CNIL contrôle les dispositifs a posteriori et peut en ordonner le retrait. »

**Art. 16 (rédaction nouvelle)**
« Le recours à des drones et à des traitements algorithmiques d'images est autorisé par le préfet, pour une durée et un périmètre limités. Il a pour seules finalités la détection d'incidents graves, de mouvements de foule, d'armes abandonnées ou de véhicules signalés. Il est précédé d'une analyse d'impact au sens de l'article 27 de la directive (UE) 2016/680.
Tout système d'identification biométrique à distance, en temps réel ou a posteriori, est interdit dans les espaces accessibles au public. »

**Art. 17 — phrase ajoutée**
« Les données concordantes sont conservées quinze jours au plus, sauf procédure judiciaire. »

**Art. 23 (rédaction nouvelle)**
« Les fichiers de police judiciaire et de sécurité sont interopérables dans le respect de leurs finalités propres et des règlements (UE) 2019/817 et 2019/818. Ils sont traçables et soumis à des audits indépendants. »

**Art. 9 — alinéa ajouté**
« L'anonymisation est levée par le juge saisi, d'office ou à la demande d'une partie, lorsque la connaissance de l'identité de l'agent est indispensable à l'exercice des droits de la défense. »

**Art. 12 (rédaction nouvelle)**
« Les enquêtes pénales relatives aux manquements graves d'agents de la force publique sont dirigées par le procureur de la République ou par un juge d'instruction. Elles sont confiées à un service d'inspection hiérarchiquement distinct de l'unité mise en cause, sans préjudice des attributions du Défenseur des droits. »

**Art. 29 (rédaction nouvelle)**
« Sont punis de sept ans d'emprisonnement et de 100 000 euros d'amende l'acquisition, la détention et le port sans titre d'une arme de catégorie A ou B.
Sont punis de dix ans d'emprisonnement et de 150 000 euros d'amende la fabrication et le commerce illicites, le courtage illicite et le trafic de ces armes.
La détention d'une arme de catégorie C sans déclaration est punie de 3 750 euros d'amende si elle persiste après mise en demeure restée sans effet pendant un mois.
La confiscation de l'arme est obligatoire, sauf décision spécialement motivée. »

**Art. 29-1 (nouveau) — Sanctions des professions réglementées**
« Est puni de deux ans d'emprisonnement et de 30 000 euros d'amende l'exercice d'une activité d'armurier, de courtier en armes, de sécurité privée ou de recherches privées sans agrément, carte ou déclaration en cours de validité.
Sans préjudice des poursuites pénales, le préfet peut suspendre ou retirer, après procédure contradictoire, l'agrément, la carte ou le droit d'exercer, dans les cas suivants :
- manquement grave aux obligations professionnelles ;
- atteinte à la probité ;
- condamnation inscrite au bulletin n° 2. »

**Art. 30 — seconde phrase remplacée**
« Le port ou le transport sans motif légitime d'une arme blanche sur la voie publique est puni d'un an d'emprisonnement et de 15 000 euros d'amende. »

**Art. 31 (rédaction nouvelle)**
« Toute condamnation définitive pour violences volontaires ou menaces entraîne l'inscription au fichier national des personnes interdites d'acquisition et de détention d'armes, sauf décision contraire de la juridiction.
Dès la mise en examen ou les poursuites pour ces faits, le préfet peut ordonner la remise ou la saisie conservatoire des armes, après procédure contradictoire sauf urgence. Cette mesure peut faire l'objet d'un recours dans les conditions de l'article 50. »

**Art. 51 (rédaction nouvelle)**
« Les manquements aux obligations déclaratives et documentaires du présent code font l'objet d'une mise en demeure préalable. Il s'agit notamment :
- du défaut d'information du public ;
- du retard de déclaration ;
- de la tenue irrégulière d'un registre.
Ils ne sont punissables que s'ils persistent à l'expiration du délai imparti. »

**Art. 44 (rédaction nouvelle)**
« Sont supprimés les organismes consultatifs nationaux institués par le code antérieur, dont la liste est fixée à l'annexe du présent code. La CNCTR, la CNIL et le Défenseur des droits ne sont pas concernés. »

**Art. 45 — mot ajouté**
« … sont abrogées, *à l'exception du rapport annuel de la CNCTR* »

**Art. 53 (rédaction nouvelle)**
« Les enquêtes judiciaires relèvent du code de procédure pénale. L'entrée et le séjour des étrangers relèvent du code de l'entrée et du séjour des étrangers et du droit d'asile. »

**Art. 54 (rédaction nouvelle)**
« Les dispositions législatives du code de la sécurité intérieure antérieur sont abrogées, sous réserve de l'article 54-1. Les dispositions réglementaires prises pour leur application demeurent en vigueur, en tant qu'elles ne sont pas contraires au présent code, jusqu'à leur abrogation expresse. »

**Art. 54-1 (nouveau) — Maintien transitoire, transfert et outre-mer**
« I. Demeurent applicables jusqu'à l'entrée en vigueur des ordonnances prévues au III :
- les dispositions relatives au renseignement ;
- les dispositions relatives aux fichiers de police ;
- les statuts des agents de surveillance de la voie publique, des gardes champêtres et de la réserve civile ;
- les dispositions relatives à la sécurité des grands événements ;
- les dispositions d'applicabilité outre-mer.
II. Les compétences d'agrément, de contrôle et de sanction du Conseil national des activités privées de sécurité (CNAPS) sont transférées au préfet, à l'entrée en vigueur du présent code. Le guichet numérique de l'article 34 instruit les demandes. Les procédures en cours sont reprises en l'état.
III. Dans les conditions de l'article 38 de la Constitution, le Gouvernement est autorisé à prendre par ordonnance, dans un délai de douze mois, les mesures suivantes :
- la coordination des autres codes avec le présent code ;
- l'extension et l'adaptation de celui-ci à Mayotte, aux collectivités de l'article 74 et à la Nouvelle-Calédonie ;
- l'abrogation des dispositions maintenues au I.
Un projet de loi de ratification est déposé dans les trois mois suivant la publication de chaque ordonnance. »

**Art. 26 — alinéa ajouté**
« Toute arme est marquée conformément à l'article 4 de la directive (UE) 2021/555. Les données du fichier sont conservées trente ans après destruction de l'arme. Le silence gardé pendant quinze jours sur une demande de carte européenne vaut rejet, susceptible du recours prévu à l'article 50. »

**Art. 27 — modifications**
« attestation médicale simple » est remplacé par « certificat médical attestant de l'aptitude physique et psychique ». L'article est complété par la phrase suivante :
« Le détenteur fait l'objet d'un contrôle continu par consultation automatisée des fichiers. Le silence de l'administration vaut rejet. »

**Art. 28 — modifications**
Après « armuriers », sont insérés les mots : « et courtiers ». L'article est complété par la phrase suivante :
« L'agrément est retiré en cas de perte des conditions de probité ou de qualification. »

**Art. 33 (rédaction nouvelle)**
« Les armes neutralisées conformément au règlement d'exécution (UE) 2015/2403 et accompagnées du certificat de neutralisation circulent sans formalité nationale supplémentaire. Elles relèvent de la catégorie C pour leur déclaration. »

**Art. 36 (rédaction nouvelle)**
« Les qualifications d'agent de sécurité acquises dans un autre État membre sont reconnues selon la directive 2005/36/CE. Une mesure de compensation peut être exigée en cas de différence substantielle. L'autorité accuse réception sous un mois et statue sous trois mois. Son silence vaut acceptation, sous réserve de la vérification de probité. »

**Art. 49 — phrase ajoutée**
« …, sauf mesure nécessaire à la transposition du droit de l'Union ou à la sauvegarde de la sécurité nationale au sens de l'article 4, paragraphe 2, du traité sur l'Union européenne. »

## 3. Verdict chiffré

**55 articles actuels → 57 articles V2** (2 articles créés : 29-1 et 54-1 ; 30 articles précisés ; aucune commission préalable recréée).
**8 failles critiques neutralisées** : délégation de police, MICAS et manifestations, identification biométrique, légalité des peines, vide d'abrogation, outre-mer, CNAPS et transposition de la directive 2021/555. Il reste **un risque résiduel** : la compatibilité des délais de 15 et 30 jours avec les moyens réels des préfectures.
