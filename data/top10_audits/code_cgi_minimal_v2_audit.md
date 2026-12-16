# Audit Red Team / Blue Team — Code général des impôts & procédures fiscales minimal (V1.0 — 60 articles)

- **Articles actuels** : 60 (remplace 5,176 art. LEGI)
- **Coût API réel** : **$0.3525** (Red Team `claude-sonnet-5-5` : `$0.0773` · Blue Team `claude-opus-5-5` : `$0.2752`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM, PASSE 1 : 8 tickets priorisés**

**T-01** | CC + COM | CRITIQUE | Art. 2, 3, 59, et omission des prélèvements sociaux
Faille : le plafond de 50 % des « revenus réels » (art. 2) ne vise que l'IR. Il ignore CSG/CRDS (9,7 % sur le capital, ≈17,2 %), qui sont des « impositions de toutes natures » et que le code ne mentionne ni n'abroge ni ne maintient. L'art. 59 abroge le CGI, qui contient la CSG (art. 1600-0 C et s.). Le code laisse donc un vide, ou une survie hors énumération, en contradiction avec l'art. 1 (« limitativement énumérés »). Par ailleurs, le « revenu réel » n'est pas défini (plus-values latentes, revenus non encaissés, déficits) et le plafond est inapplicable en pratique, sans mécanisme de restitution ni de procédure. L'art. 2 mélange en outre une non-rétroactivité absolue (inexistante en droit : le CC admet des motifs d'intérêt général) et un plafond de valeur législative ordinaire, sans portée supra-législative.
Base : CC 2012-662 DC (le CC a refusé de consacrer un taux plafond général), CC 2013-684 DC (CSG, caractère confiscatoire), art. 13 DDHC, CJUE C-169/80 sur la rétroactivité, art. 34 Const.

**T-02** | COM | CRITIQUE | Art. 26, 29 et 31, taux de TVA et exonérations
Faille : l'art. 26 invoque à tort un « plancher de 15 % » (art. 97) en omettant que les taux réduits sont strictement limités par les annexes III et IX et l'art. 98. Le taux réduit unique de 5,5 % ne couvre que des produits listés de façon incomplète. La suppression du taux réduit pour des biens à taux obligatoire ne pose pas de difficulté, mais le taux de 5,5 % appliqué à « l'eau, médicaments, équipements handicapés » doit rester conforme à l'annexe III. Plus grave, l'art. 29 exonère « les opérations financières et bancaires » et « l'enseignement » sans les conditions de l'art. 132 (organismes d'intérêt général, droit à option art. 137). L'art. 29 mêle aussi les « livraisons intracommunautaires » (art. 138) aux exonérations « de l'art. 146 » sans cohérence. Absence de dispositions sur les régimes spéciaux imposés (agences de voyages art. 306 et s., agriculteurs forfaitaires, or d'investissement), sur les droits à déduction partiels (prorata, art. 173), sur la régularisation des biens d'investissement (art. 187) et sur la TVA immobilière (art. 135 §1 j et k).
Base : directive 2006/112/CE art. 98, 132, 137, 138, 173, 187, 306 ; CJUE C-255/02 Halifax.

**T-03** | CC | CRITIQUE | Art. 56, 51, 53, 55, protection des garanties procédurales et peines
Faille : l'art. 56 s'intitule « unification du juge de l'impôt » mais ne l'unifie pas. Le texte ne dit rien de la répartition entre juridictions administratives (contentieux de l'IR/IS) et judiciaires (TVA indirecte, enregistrement), qui est de valeur PFRLR/constitutionnelle (CC 86-224 DC). Le remboursement « intégral » des frais d'avocat est illimité, sans plafond ni encadrement, et contredit l'art. 700 CPC/L.761-1 CJA. À l'art. 55, « le cumul ne peut excéder le maximum légal le plus élevé » omet les définitions des « manquements délibérés » (qui déclenchent la peine) et le principe non bis in idem (CC 2016-545/546 QPC, CC 2016-550 QPC). L'art. 53 supprime la collecte de masse sans exception pour la lutte contre la fraude grave, ce qui contredit la décision CC 2019-796 DC (qui avait validé le dispositif sous strict encadrement). Aucune prévision sur les amendes de procédure (défaut de déclaration, refus de communication) : vide de sanction, d'où contournement.
Base : CC 86-224 DC, CC 2016-545 QPC, art. 8 et 16 DDHC, CEDH art. 6 et 7 (Jussila, A et B c. Norvège).

**T-04** | AVO | CRITIQUE | Art. 48, 49 et 20, rescrit tacite, GAAR et opposabilité
Faille : à l'art. 48, le silence vaut approbation « pleinement opposable » et interdit « tout rehaussement ultérieur ». Cela crée une immunité contra legem : on pourrait faire valider une interprétation manifestement contraire à la loi (et même au droit de l'UE, qui prime) ou un montage abusif. Aucun mécanisme d'exclusion pour fraude, omission de faits, ou changement de législation. La contradiction avec l'art. 20 est directe (le GAAR est paralysé par un silence). Le « de bonne foi et complet » invoqué en réponse au risque R-CGI-05 n'est pas dans le texte de l'art. 48 : c'est un renvoi à un texte inexistant, sans critère d'appréciation. De plus, l'art. 20 déclare « toujours opposable à l'administration » le montage à motifs commerciaux valables. Ce renversement inverse la charge de la preuve du GAAR, au-delà de la directive, qui ne vise que le « but principal ». La CJUE exige l'application des principes anti-abus, même sans texte national.
Base : CJUE C-196/04 Cadbury Schweppes, C-115/16 N Luxembourg 1, C-251/16 Cussens, principe d'égalité devant la loi fiscale (art. 6 DDHC), CC 2013-685 DC (art. 100 LF 2014, GAAR).

**T-05** | COM | HAUTE | Art. 17, 19, 20, 21 et 22, directives ATAD, mère-filiale, Pilier 2
Faille : (i) l'art. 17 exonère à 100 % les dividendes sans retenue sans transposer la clause anti-abus de l'art. 1 §2-3 de la directive 2011/96 ni l'exclusion des dispositifs hybrides (art. 4 §1 bis) ; (ii) l'art. 19 « exempte intégralement » les entreprises autonomes : la directive ATAD le permet (art. 4 §3 b), mais la règle de sauvegarde et la clause de grand-père des prêts existants sont omises ; (iii) l'art. 20 limite les SEC et hybrides « au strict minimum », ce qui ne remplit pas ATAD 2 (2017/952, hybrides avec pays tiers) ; (iv) l'art. 21 transpose 2022/2523 sans règles de mise en œuvre : IIR, UTPR, QDMTT, calcul du GloBE, safe harbours, déclaration (GIR), dates d'application. Le texte ne précise pas non plus le périmètre « groupe national » : la directive s'y applique, mais les seuils exigent des règles de définition précises. (v) L'art. 22 omet l'exigence de participation minimale de 25 % et de la qualité de bénéficiaire effectif (2003/49). L'art. 12 oublie DAC6 et la jurisprudence sur la liberté d'établissement : le report sur 5 ans réservé à l'EEE est conforme, mais l'abrogation de l'exit tax particuliers est possible sans faille UE.
Base : directives 2011/96, 2003/49, 2016/1164, 2017/952, 2022/2523 ; CJUE C-115/16, C-118/16, C-119/16 (Danemark).

**T-06** | TERRAIN | HAUTE | Art. 59 et 60, abrogation sèche et vide transitoire
Faille : l'art. 59 abroge d'un bloc 5 176 articles « et toutes dispositions réglementaires contraires », alors que le code de 60 articles ne comporte aucun régime de remplacement pour : la TVA (modalités, taux DOM, régimes spéciaux), les procédures de recouvrement (comptables publics, privilèges du Trésor, prescription du recouvrement), la fiscalité des DOM-COM (art. 73 et 74 Const.), les droits d'enregistrement, la taxe de publicité foncière, les revenus fonciers, les BIC/BNC/BA détaillés, la fiscalité agricole, les régimes des fonds et de l'assurance-vie, l'impôt sur les non-résidents (retenue à la source, art. 119 bis CGI, indispensable aux conventions), les conventions fiscales (principes d'application) et le contentieux. Aucune table de concordance ni mesures de bascule. Entrée en vigueur au 1er janvier suivant la promulgation, sans délai de préparation SI (PAS, DGFiP). Risque de vide juridique dès le 1er janvier : impossibilité de percevoir, d'où nullité des actes et un contentieux de masse. L'art. 58 sauvegarde les régimes en cours mais non les créances et procédures en cours (contrôles, contentieux pendants, prescriptions).
Base : art. 34 Const., objectif d'intelligibilité (CC 99-421 DC), CC 2005-512 DC, sécurité juridique (CEDH, Protocole 1 art. 1), CE Ass. 2006 KPMG.

**T-07** | CC | HAUTE | Art. 5, 6, 8, 9, 13, 24, 39, égalité devant les charges publiques
Faille : (i) l'art. 3 prévoit un taux « ajustable chaque année par la loi de finances » : renvoi légitime, mais l'art. 39 laisse les collectivités voter un additionnel sur le « revenu imposable » ou « les bénéfices localisés » sans définir ni l'assiette, ni la localisation, ni l'affectation des bénéfices multi-sites. C'est une incompétence négative (art. 34) qui viole aussi l'art. 72-2 (le CC exige que la loi fixe l'assiette et encadre le taux). (ii) Les art. 5 et 3 créent un PFU de 15 % alors que l'IR marginal est de 20 % : c'est possible, mais l'option « barème » est dénuée de sens avec un taux unique, sauf pour l'abattement. (iii) L'art. 6 exonère les plus-values au-delà de 15 ans sans régime de transition, ce qui donne des effets d'aubaine. (iv) L'art. 9 abroge toutes les niches « non expressément prévues » sans traiter les avantages dont l'art. 44 conserve le principe (mécénat 10 % : plus faible que le dispositif actuel, risque de contestation de l'art. 17 DDHC sur les fondations). (v) L'art. 24 permet l'option libre sans condition de durée, ce qui est un outil d'optimisation (arbitrage IR/IS année par année) sans encadrement antiabus.
Base : CC 2010-622 DC, CC 2016-744 DC, CC 2018-757 QPC, art. 6, 13, 34 et 72-2 Const.

**T-08** | AVO + TERRAIN | MOYENNE | Art. 27, 28, 33, 35, 47, 50, 52, vices et vides d'application
Faille : (i) art. 27 : le plafond de 85 000 € est celui de l'art. 284 *optionnel*, et la franchise doit prévoir le seuil de tolérance et le régime transfrontalier (directive 2020/285, franchise UE de 100 000 € de CA UE) ; une franchise « de plein droit » sans dispense de la mention légale pose problème pour les opérations B2B. (ii) Art. 28 : remboursement en 30 jours sans contrôle préalable est contraire à la jurisprudence qui autorise un contrôle proportionné (art. 183 directive ; CJUE C-107/10 Enel Maritsa). Absence de mesures anti-fraude et de garanties. (iii) Art. 33 : renvoi vague à la norme EN 16931 sans date, tandis que la réforme française issue de la LF 2024 est abrogée par l'art. 59 sans décision de rechange. (iv) Art. 47 : « première erreur » : notion floue (par impôt ? par année ?), sans définition de la bonne foi. (v) Art. 50 : prescription uniforme de trois ans, y compris pour les taxes locales, sans règle d'interruption ni de suspension, et fraude pénale « caractérisée » sans condamnation préalable, ce qui crée un risque d'insécurité. (vi) Art. 52 : le sursis sans garantie en dessous de 100 000 € ouvre un bouclier dilatoire massif et rend inutile le recouvrement.
Base : directives 2006/112 (art. 183, 284) et 2020/285 ; CJUE C-107/10 ; CC 2013-679 DC ; art. 16 DDHC.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Blue Team rédacteur légistique : arbitrage des tickets T-01 à T-08

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** (partiel) | Réécriture des art. 1 et 2 | La CSG/CRDS survit hors énumération, ce qui contredit l'art. 1. Le bouclier est inapplicable faute d'assiette et de procédure. La non-rétroactivité absolue est intenable au regard de la jurisprudence du CC (motif impérieux d'intérêt général). |
| **T-02** | **ACCEPTER** | Précision des art. 26 et 29, création d'un art. 29 bis | Infraction UE certaine : conditions de l'art. 132 omises, art. 138 confondu avec l'art. 146, absence de transposition du prorata, des régularisations et des régimes spéciaux obligatoires. |
| **T-03** | **ACCEPTER** (partiel) / **REJETER** (art. 53) | Art. 55 et 56 précisés, création d'un art. 55 bis | Trois failles réelles : rupture de la répartition des ordres de juridiction (CC 86-224 DC), absence de non bis in idem, absence de sanction des défauts déclaratifs. L'art. 53 est maintenu : le CC 2019-796 DC autorise la collecte de masse sans l'imposer. |
| **T-04** | **ACCEPTER** | Précision des art. 20 et 48 | Le rescrit tacite crée une immunité contra legem et paralyse le GAAR. La formule « toujours opposable » excède l'art. 6 ATAD (CJUE, affaires danoises). |
| **T-05** | **ACCEPTER** | Art. 17, 19 et 22 précisés ; maintien des transpositions existantes via l'art. 59 bis | Transposition obligatoire : anti-abus de la directive 2011/96, ATAD 2, règles IIR/UTPR/QDMTT du Pilier 2, seuil de 25 % et bénéficiaire effectif de la directive 2003/49. Il ne s'agit pas d'une surtransposition. |
| **T-06** | **ACCEPTER** | Art. 59 et 60 réécrits, création d'un art. 59 bis | L'abrogation sèche empêche de percevoir l'impôt et rompt les liens avec les autres codes (CSS, CGCT, CPC). Il faut un maintien transitoire ciblé et un délai SI. |
| **T-07** | **ACCEPTER** (i, v) / **REJETER** (ii, iii, iv) | Art. 24 et 39 précisés | (i) L'assiette locale non définie constitue une incompétence négative (art. 34 et 72-2 Const.). (v) L'arbitrage annuel IR/IS est un risque d'abus réel. Les points (ii), (iii) et (iv) relèvent de l'opportunité politique et non de l'inconstitutionnalité. |
| **T-08** | **ACCEPTER** (i, ii, iv, v) / **RISQUE** (iii, vi) | Art. 27, 28, 47 et 50 précisés | (i) Franchise transfrontalière imposée par la directive 2020/285. (ii) Contrôle préalable du remboursement admis par la CJUE. (iv) et (v) Défaut d'intelligibilité. (iii) relève du calendrier ViDA. (vi) est un choix politique qui reste soumis au suivi du recouvrement. |

---

## 2. Texte normatif prêt à insérer

### Article 1 — alinéa ajouté
> « Sont seules maintenues, au titre des impositions de toutes natures non régies par le présent code, la contribution sociale généralisée et la contribution au remboursement de la dette sociale, dont l'assiette et les taux sont fixés par le code de la sécurité sociale et l'ordonnance n° 96-50 du 24 janvier 1996. Les prélèvements assis sur les revenus du patrimoine et de placement y sont régis exclusivement. »

### Article 2 — rédaction intégrale
> « I. — Une disposition fiscale plus rigoureuse ne s'applique pas aux revenus perçus ni aux opérations réalisées avant son entrée en vigueur, sauf motif impérieux d'intérêt général expressément énoncé par la loi.
>
> II. — Le total de l'impôt sur le revenu, de l'additionnel local de l'article 39 et des contributions mentionnées au dernier alinéa de l'article 1er, dus par un foyer au titre d'une année, ne peut excéder 50 % de ses revenus de cette année. Ces revenus s'entendent des revenus nets imposables, des produits soumis au prélèvement de l'article 5 et des revenus exonérés, réalisés ou encaissés, à l'exclusion des plus-values latentes.
>
> III. — L'excédent est restitué sur réclamation présentée avant le 31 décembre de la deuxième année suivant celle de la perception des revenus. »

### Article 17 — alinéa ajouté
> « L'exonération ne s'applique pas aux dividendes déductibles chez la filiale, ni aux distributions réalisées dans le cadre d'un montage non authentique au sens de l'article 1er, paragraphes 2 et 3, de la directive 2011/96/UE. »

### Article 19 — alinéa ajouté
> « Sont exclus de la limitation les emprunts conclus avant le 17 juin 2016, pour leur montant et leur durée non modifiés. »

### Article 20 — rédaction intégrale
> « Un montage ou une série de montages qui, ayant été mis en place pour obtenir, à titre d'objectif principal ou au titre d'un des objectifs principaux, un avantage fiscal allant à l'encontre de l'objet ou de la finalité de la loi fiscale, n'est pas authentique compte tenu de l'ensemble des faits et circonstances pertinents, est écarté pour l'établissement de tout impôt.
>
> Un montage n'est pas authentique s'il n'est pas mis en place pour des motifs commerciaux valables qui reflètent la réalité économique.
>
> Les règles relatives aux sociétés étrangères contrôlées et aux dispositifs hybrides, y compris avec les États tiers, sont celles des directives (UE) 2016/1164 et 2017/952. »

### Article 22 — complément
Après « sociétés associées », insérer :
> « détenant directement au moins 25 % du capital, la société bénéficiaire étant le bénéficiaire effectif des paiements, ».

### Article 24 — complément
Remplacer « sans condition de durée restrictive » par :
> « l'option étant irrévocable pendant trois exercices ».

### Article 26 — complément
Après « personnes handicapées », insérer :
> « dans les limites des catégories de l'annexe III de la directive 2006/112/CE ».

### Article 29 — rédaction intégrale
> « I. — Sont exonérés de TVA, dans les conditions et limites des articles 132 et 135 de la directive 2006/112/CE :
> - les soins dispensés par les professions médicales et paramédicales réglementées ;
> - l'enseignement scolaire, universitaire et la formation professionnelle dispensés par des organismes de droit public ou des organismes reconnus ;
> - les opérations d'assurance et de réassurance ;
> - les opérations bancaires et financières énumérées à l'article 135, paragraphe 1, points b) à g) ;
> - la location d'immeubles d'habitation, à l'exclusion des prestations d'hébergement hôtelier ou para-hôtelier.
>
> II. — Les assujettis peuvent opter pour la taxation de la location d'immeubles professionnels, en application de l'article 137 de la directive.
>
> III. — Sont exonérées les livraisons intracommunautaires, au sens de l'article 138, et les exportations hors de l'Union, au sens de l'article 146. »

### Article 29 bis (nouveau) — Déduction partielle, régularisations et régimes spéciaux
> « I. — L'assujetti réalisant des opérations ouvrant droit et n'ouvrant pas droit à déduction déduit la taxe selon un prorata annuel, conformément aux articles 173 à 175 de la directive 2006/112/CE.
>
> II. — Les déductions afférentes aux biens d'investissement sont régularisées sur cinq ans, et sur vingt ans pour les immeubles, en cas de modification de l'utilisation (articles 184 à 192).
>
> III. — Sont soumises à la TVA les livraisons de terrains à bâtir et d'immeubles neufs de moins de cinq ans (article 135, paragraphe 1, points j et k, et article 12).
>
> IV. — S'appliquent, dans les conditions de la directive, les régimes particuliers :
> - des agences de voyages (articles 306 à 310) ;
> - des producteurs agricoles forfaitaires (articles 295 à 305) ;
> - de l'or d'investissement (articles 344 à 356). »

### Article 27 — compléments
> « Les factures portent la mention “TVA non applicable — franchise en base”. Le dépassement du seuil en cours d'année entraîne l'exigibilité dès l'opération qui le franchit. Les assujettis établis dans un autre État membre bénéficient de la franchise dans les conditions de la directive (UE) 2020/285, sous réserve d'un chiffre d'affaires dans l'Union n'excédant pas 100 000 euros. »

### Article 28 — complément
Après « trente jours », insérer :
> « Ce délai est suspendu, sur décision motivée notifiée, pendant un contrôle de la réalité du crédit qui ne peut excéder soixante jours. »

### Article 39 — 2e phrase réécrite
> « En contrepartie, chaque commune ou établissement public de coopération intercommunale peut voter un taux additionnel compris entre 0 % et 3 %, applicable :
> - au revenu imposable, défini à l'article 3, des personnes domiciliées sur son territoire au 1er janvier ;
> - au bénéfice imposable à l'impôt sur les sociétés, réparti entre les collectivités au prorata des valeurs locatives des établissements de l'entreprise.
>
> Le produit est recouvré par l'État et reversé mensuellement. »

### Article 47 — complément
Après « première erreur déclarative », insérer :
> « afférente à un même impôt au cours des trois dernières années ; est de bonne foi l'erreur qui ne procède ni d'un manquement délibéré ni de manœuvres frauduleuses ».

### Article 48 — 3e phrase réécrite
> « À défaut de réponse dans ce délai à une demande complète et sincère, l'interprétation exposée est opposable à l'administration pour les seuls faits décrits.
>
> Cette garantie cesse :
> - en cas de présentation inexacte ou incomplète des faits ;
> - en cas de montage relevant de l'article 20 ;
> - en cas de modification de la loi ou du droit de l'Union, pour l'avenir ;
> - lorsque l'interprétation est contraire au droit de l'Union.
>
> L'administration peut rapporter l'accord tacite pour l'avenir par décision motivée. »

### Article 50 — complément
> « La prescription est interrompue par la proposition de rectification, la déclaration ou la notification d'un procès-verbal, et suspendue pendant la durée d'une procédure d'assistance administrative internationale ou d'une procédure pénale.
>
> Le délai de six ans s'applique en cas d'activité occulte ou lorsque l'administration a déposé plainte pour fraude fiscale. »

### Article 55 — alinéa ajouté
> « Est délibéré le manquement commis sciemment, la preuve incombant à l'administration. Une même personne ne peut être poursuivie pénalement pour des faits ayant donné lieu à majoration de 40 % ou de 80 % que si ces faits présentent une particulière gravité, appréciée selon le montant éludé, la nature des agissements ou les circonstances. »

### Article 55 bis (nouveau) — Sanctions des obligations déclaratives
> « Le défaut ou retard de déclaration entraîne une majoration de 10 %, portée à 40 % après une mise en demeure restée sans effet pendant trente jours.
>
> Le refus de communication de documents en cours de contrôle est sanctionné d'une amende de 5 000 euros par exercice contrôlé.
>
> L'omission d'une déclaration exigée par la directive 2011/16/UE est sanctionnée d'une amende de 5 000 euros par manquement, plafonnée à 100 000 euros par an. »

### Article 56 — rédaction intégrale
> « Le contentieux des impôts directs et des taxes sur le chiffre d'affaires relève de la juridiction administrative. Celui des droits d'enregistrement, de la taxe de publicité foncière et des accises relève de la juridiction judiciaire.
>
> Le contribuable dispose d'un recours effectif contre toute décision de rejet de réclamation ou de sanction.
>
> Le contribuable ayant obtenu gain de cause se voit allouer, en application de l'article L. 761-1 du code de justice administrative ou de l'article 700 du code de procédure civile, une somme couvrant ses frais exposés dans la limite d'un barème fixé par décret en Conseil d'État. »

### Article 59 — complément final
> « …sous réserve de l'article 59 bis. »

### Article 59 bis (nouveau) — Maintien transitoire et continuité
> « I. — Demeurent applicables, jusqu'à l'entrée en vigueur d'une loi les remplaçant et au plus tard jusqu'au 31 décembre de la troisième année suivant celle de l'entrée en vigueur du présent code, dans leur rédaction antérieure et en tant qu'ils ne sont pas contraires au présent code, les dispositions du code général des impôts et du livre des procédures fiscales relatives :
> 1° aux modalités d'exigibilité, de déclaration et de recouvrement de la TVA, aux taux applicables dans les collectivités régies par les articles 73 et 74 de la Constitution et à la fiscalité de ces collectivités ;
> 2° au recouvrement, aux privilèges du Trésor et à la prescription de l'action en recouvrement ;
> 3° aux retenues à la source sur les revenus des non-résidents ;
> 4° à l'assurance-vie, aux organismes de placement collectif et aux revenus fonciers ;
> 5° à la transposition des directives (UE) 2016/1164, 2017/952 et 2022/2523 ;
> 6° à la facturation électronique.
>
> II. — Les procédures de contrôle, de recouvrement et les instances contentieuses en cours se poursuivent selon les règles applicables à la date de leur engagement. Les créances nées avant l'entrée en vigueur restent dues.
>
> III. — Les renvois opérés par d'autres codes à des dispositions abrogées s'entendent des dispositions correspondantes du présent code, selon une table de concordance publiée par décret dans les trois mois de la promulgation. »

### Article 60 — modification
Remplacer « au 1er janvier suivant sa promulgation » par :
> « au 1er janvier de la deuxième année suivant sa promulgation ».

---

## 3. Verdict chiffré

**60 articles actuels → 63 articles V2** (+3 : art. 29 bis, 55 bis et 59 bis ; 19 articles précisés).

**13 failles critiques neutralisées** : énumération CSG/CRDS, bouclier opérant, quatre infractions UE (TVA, mère-filiale, ATAD 2, Pilier 2), immunité du rescrit, GAAR, ordre des juridictions, non bis in idem, vide de sanctions, incompétence négative locale, vide transitoire. Deux risques restent suivis (art. 33 ViDA, art. 52 sursis) ; aucune surtransposition n'a été introduite.
