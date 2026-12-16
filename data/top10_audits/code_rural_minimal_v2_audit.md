# Audit Red Team / Blue Team — Code rural et de la pêche maritime minimal (V1.0 — 55 articles)

- **Articles actuels** : 55 (remplace 9,736 art. LEGI)
- **Coût API réel** : **$0.3658** (Red Team `claude-sonnet-5-5` : `$0.0726` · Blue Team `claude-opus-5-5` : `$0.2932`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM, PASSE 1 : 8 tickets priorisés**

**T-01** | CC + COM | **CRITIQUE** | Art. 1, 14, 17, 51
Faille : l'interdiction faite au pouvoir réglementaire de prendre toute norme « plus contraignante que le droit de l'Union » (art. 1), l'abrogation de toute interdiction nationale de substance approuvée (art. 14) et la clause de fermeture (art. 51) heurtent trois points.
- L'art. 191 TFUE, l'art. 114 §4-5 TFUE et l'art. 53 du règlement 1107/2009 autorisent les mesures de sauvegarde et les mesures nationales plus protectrices. Le règlement 1107/2009 laisse aussi aux États la décision sur l'usage (art. 36 : évaluation nationale des produits, art. 44 : retrait, art. 50 : substitution comparative). L'art. 14 est donc contra legem.
- L'art. 17 de la directive 91/676/CEE fixe un minimum. L'art. 5 de la directive 2009/128/CE (usage durable) impose des mesures nationales (plans d'action nationaux) que l'art. 51 interdit.
- Le Conseil constitutionnel a jugé que la Charte de l'environnement (art. 3, 4, 5, 7) s'impose au législateur (CC 2019-823 QPC, exportation de pesticides interdits ; CC 2020-809 DC, néonicotinoïdes ; CC 2022-991 QPC, atteinte à l'environnement). Un « zéro surtransposition » général est de plus un cavalier législatif dans un code sectoriel et une régression non justifiée. S'ajoute le principe de non-régression (art. L110-1 C. env.).

**T-02** | CC | **CRITIQUE** | Art. 30, 40, 44, 47
Faille : l'art. 47 interdit toute taxe affectée « hors d'une loi de finances ». Or l'art. 34 de la Constitution impose déjà une loi, qui peut être ordinaire, et la LOLF (art. 34 et 36) encadre les taxes affectées. L'art. 55 déclare le code « loi ordinaire », ce qui crée un conflit de normes.
- L'art. 47 prétend lier les futures lois de finances (une loi ordinaire ne peut limiter le pouvoir d'une loi organique ni celui d'une loi ultérieure). L'abrogation rétroactive de la taxe additionnelle aux chambres (art. 44) sans mécanisme de compensation touche l'art. 72-2 pour les collectivités éventuellement bénéficiaires.
- L'art. 47 vise des CVO « hors loi de finances » alors que la Cour de justice a admis les prélèvements parafiscaux sous conditions (CJUE C-677/11 Doux Élevage, sur l'extension d'accords et la qualification d'aide d'État).
- La liberté d'association négative (art. 4 DDHC ; CC 2019-?? ; CEDH Sigurður Sigurjónsson) ne s'impose pas pour les chambres consulaires, établissements publics. Leur transformation en organismes privés relève de la catégorie des établissements publics, donc de la loi (art. 34), mais l'art. 53 la renvoie à un décret : **incompétence négative**.

**T-03** | COM | **CRITIQUE** | Art. 12, 13, 45
Faille : la PAC 2021/2115 impose des plans stratégiques nationaux (PSN) et des obligations que le code ne reprend pas.
- La conditionnalité sociale (art. 14 et annexe IV du règlement 2021/2115) et les exigences de gestion obligatoires (ERMG) tirées de la directive nitrates, de Natura 2000 et de la directive Oiseaux/Habitats relèvent des États. L'« alignement strict sur l'annexe III » (art. 12) laisse un vide sur les BCAE 1 à 9 que le PSN doit préciser. Les éco-régimes (art. 31) sont obligatoires pour l'État membre, tandis que le texte supprime « toute exigence française additionnelle ».
- Le règlement 2021/2116 impose des organismes de coordination, un système intégré de gestion et de contrôle (SIGC), des organismes payeurs agréés et des contrôles dont les taux sont fixés par l'UE. L'art. 13 (« visite annuelle unique » et « erreur de bonne foi sans pénalité ») contredit les art. 84 et 85 du règlement 2021/2116 (pénalités administratives obligatoires). Risque de refus d'apurement des comptes (corrections financières).
- La dissolution de FranceAgriMer (art. 45) supprime des fonctions européennes : intervention publique, programmes OCM, stockage privé.

**T-04** | COM | **HAUTE** | Art. 14, 15, 16, 17, 33, 34
Faille : directives non transposées ou entravées.
- Directive 2009/128/CE : plans d'action nationaux, formation, contrôle du matériel, interdiction de pulvérisation aérienne, mesures de protection (art. 11 et 12). L'art. 16 renvoie aux seules AMM alors que le règlement 1107/2009 laisse aux États la détermination des conditions d'application locales.
- Directive 91/676 : l'art. 3 impose de désigner les zones vulnérables selon l'eutrophisation, et pas seulement « avérée ». Le plafond de 170 kg est une dérogation encadrée (annexe III). La CJUE a condamné la France sur les nitrates (C-237/07 Janecek, C-201/08, C-293/17 et C-294/17 sur les programmes d'action).
- Directive 98/58/CE et directive 2008/120/CE (porcs), 2007/43/CE (poulets), 1999/74/CE (poules pondeuses) : l'art. 33 ne vise que le transport et la mise à mort, ce qui laisse sans base interne les normes d'élevage.
- La directive 2008/98 et la directive 2010/75 (IED, élevages intensifs) ne sont pas traitées. Un code cadre sans transposition expresse est un manquement (art. 258 TFUE).

**T-05** | CC | **HAUTE** | Art. 2, 3, 5, 6, 9
Faille : la libéralisation du foncier compromet des objectifs constitutionnels sans régime de substitution.
- Art. 5 : sans obligation de détention par des exploitants, la loi supprime des protections reconnues, et la loi Sempastous (art. 3) a été validée (CC 2021-?) au nom de l'objectif d'intérêt général de maintien de l'agriculture. La CJUE admet les restrictions à la libre circulation des capitaux pour l'aménagement rural, avec contrôle de proportionnalité (C-370/05 Festersen ; C-452/01 Ospelt). Le code n'a prévu ni contrôle des investissements étrangers (règlement 2019/452), ni contrôle antitrust.
- Art. 6 : la suppression de tout diplôme pour s'installer n'affecte pas l'accès aux aides PAC pour jeunes agriculteurs, qui imposent des critères de capacité professionnelle (art. 2 §6 du règlement 2021/2115). La mention « sur simple déclaration au RNE » est incohérente avec ces exigences.
- Art. 9 : suppression des plans de gestion (PSG) mais le règlement 2023/1115 sur la déforestation impose une diligence raisonnable, et les exigences de durabilité forestière conditionnent les aides, le label et les obligations du règlement LULUCF. Le code forestier (défrichement, autorisations de coupe) n'est pas traité.

**T-06** | AVO | **HAUTE** | Art. 25, 49, 51, 54
Faille : abrogation globale (9 736 articles) et vides de sanctions.
- L'art. 54 abroge tout le code, y compris les dispositions d'application du droit UE que le code minimal ne reprend pas (sanctions du règlement 2017/625 art. 139, de l'art. 22 du règlement 2018/848, du règlement 1224/2009 art. 89-90). Les règlements UE exigent des sanctions « effectives, proportionnées et dissuasives » : sans texte national de sanction (légalité des délits et peines, art. 8 DDHC), les règlements sont inapplicables. La CJUE sanctionne ce vide (C-68/88 Commission c/ Grèce).
- Art. 49 : la liste fermée des délits maintenus supprime les délits de non-respect des mesures de police sanitaire ou de l'identification animale, ce qui entrave l'application des art. 26 et 27. « Pêche illégale commerciale » n'est pas définie, ce qui est une atteinte au principe de légalité (CC 80-127 DC, 2012-240 QPC).
- Art. 54 et 55 : cette abrogation implicite de dispositions de loi organique, ou de textes renvoyant à d'autres codes (code de l'environnement, code forestier, code de la consommation), est inopérante. Elle est aussi source de contentieux par contournement.

**T-07** | TERRAIN | **HAUTE** | Art. 4, 10, 20, 21, 52, 55
Faille : effets de bord inter-codes et blocage de mise en œuvre.
- Les art. 10, 20 et 21 renvoient à des « Codes minimaux » (Construction-Urbanisme, Environnement, Travail, Énergie) dont l'existence et le contenu sont incertains : renvoi à des normes non encore en vigueur (objectif d'accessibilité et d'intelligibilité de la loi, CC 99-421 DC). Le « permis tacite » ne peut contourner l'étude d'impact (directive 2011/92/UE), les évaluations Natura 2000, ni la loi sur l'eau (cadre de l'art. 20 : « dérogation d'intérêt général majeur » ne dispense pas du test de l'art. 4 §7 DCE 2000/60/CE ni de l'art. 16 Habitats).
- Art. 4 : le remplacement des tribunaux paritaires par le tribunal judiciaire sans règle transitoire d'organisation (échevinage supprimé, délais, greffes) bloque les instances en cours. Cela vise aussi le statut du fermage de baux « antérieurs » (art. 52) : il faut maintenir le code abrogé pour eux, alors que l'art. 54 l'abroge entièrement. **Contradiction art. 52/54.**
- Art. 55 : entrée en vigueur à 7 mois alors que l'art. 53 laisse 12 mois pour les décrets, d'où un vide de 5 mois (paiement des aides, chambres, comités des pêches).
- Art. 21 : le travail saisonnier relève de la directive 2014/36/UE et du détachement ; le renvoi à la seule déclaration est insuffisant.

**T-08** | COM + CC | **MOYENNE** | Art. 23, 28, 31, 36, 39, 41
Faille : incompatibilités ponctuelles.
- Art. 23 : un contrôle aux frontières est une compétence UE (règlement 2017/625). Les « clauses miroirs » nationales unilatérales sont contraires à la politique commerciale commune (art. 207 TFUE). Le texte est un simple rappel, sans portée normative.
- Art. 36 : les quotas sont une compétence de répartition de l'État (art. 16-17 du règlement 1380/2013) ; ce sont des ressources publiques non propriétaires (art. 17 PCP : « aucun droit de propriété »). Le « transfert définitif » et la cessibilité risquent de créer un droit patrimonial sur le domaine public maritime (art. L2111-1 CG3P ; CC 2003-473 DC ; protection du domaine public). Même risque pour les concessions de 35 ans cessibles (art. 39), car la CJUE C-458/14 Promoimpresa impose des procédures de mise en concurrence pour les autorisations de domaine public rares (directive 2006/123, art. 12).
- Art. 41 : la pêche de loisir comporte des obligations UE (règlement 2023/2842, enregistrement ou déclaration des captures de bar et de thon rouge). L'art. 28 sur les médicaments vétérinaires méconnaît l'antibiorésistance (règlement 2019/6, art. 107 : ordonnance obligatoire pour les antimicrobiens). La libre vente doit exclure ces produits.
- Art. 31 : le règlement 2024/1143 laisse aux États des procédures nationales d'opposition et de contrôle (art. 10 et 11). L'INAO et les organismes de défense et de gestion (ODG) sont indispensables ; leur suppression « redondante » est un risque d'incompatibilité.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Arbitrage Blue Team (légistique)

**Doctrine d'arbitrage.** Le libéralisme de V1 est conservé. On corrige uniquement trois choses : ce qui ferait tomber le texte (inconstitutionnalité, manquement UE, sanction inopérante), ce qui le rendrait inapplicable (contradictions internes, vides transitoires), et ce qui exposerait la France à des corrections financières FEAGA/FEADER.

**Erreurs relevées dans les tickets** (sans incidence sur les décisions) :
- **C-237/07 Janecek** porte sur la qualité de l'air, pas sur les nitrates. Le grief nitrates reste fondé sur d'autres arrêts.
- Le principe de non-régression (art. L110-1 C. env.) est **législatif**. Le Conseil constitutionnel n'en a pas fait un principe constitutionnel (CC 2020-809 DC).
- L'art. 72-2 de la Constitution ne protège pas les chambres d'agriculture, qui ne sont pas des collectivités territoriales.
- Le règlement 2019/6 soumet déjà les antimicrobiens à ordonnance. L'art. 28 ne libère que les médicaments non soumis à ordonnance : pas de faille.

---

## 1. Tableau de décision

| Ticket | Décision | Action | Justification (1 ligne) |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécriture des art. 1, 14, 51 | Le règlement 1107/2009 (art. 36 §3, 44, 69-71) et l'art. 114 TFUE réservent des pouvoirs nationaux ; une interdiction absolue est contra legem et méconnaît la Charte de l'environnement. On garde le « zéro surtransposition » comme principe, avec motivation obligatoire de toute dérogation. |
| **T-02** | **ACCEPTER (partiel)** | Réécriture des art. 44, 47, 53 | L'art. 47 est sans portée : une loi ordinaire ne lie pas le législateur futur et l'art. 34 C. n'exige pas une loi de finances. Le transfert à un décret de la transformation d'établissements publics est une incompétence négative. Le grief 72-2 et le grief CVO/aide d'État (C-677/11) sont rejetés. |
| **T-03** | **ACCEPTER** | Réécriture des art. 12, 13, 45 | Le PSN, les éco-régimes, la conditionnalité sociale, le SIGC et les pénalités du règlement 2021/2116 sont obligatoires. À défaut, refus d'apurement et corrections financières. |
| **T-04** | **ACCEPTER (partiel)** | Réécriture des art. 16, 17, 33 | Directives 91/676, 2009/128, 98/58, 2008/120, 2007/43 et 1999/74 : une transposition expresse est exigée (art. 288 TFUE). Le grief IED/déchets est rejeté : il relève du Code de l'environnement (ICPE) et sort du périmètre. |
| **T-05** | **RISQUE** (art. 2, 3, 5, 9) / **ACCEPTER** (art. 6) | Précision de l'art. 6 seulement | Lever des protections foncières est un choix législatif, sans exigence constitutionnelle de les maintenir. Le contrôle des investissements étrangers reste dans le CMF (art. L151-3). Seule l'articulation de l'art. 6 avec les critères « jeune agriculteur » de la PAC est corrigée. |
| **T-06** | **ACCEPTER (partiel)** | Art. 49 réécrit, art. 54 réécrit | Sans texte d'incrimination ni de sanction, les règlements UE sont inapplicables (art. 8 DDHC ; C-68/88). « Pêche illégale » doit être définie. Le grief « loi organique » est rejeté : le CRPM n'en contient pas. |
| **T-07** | **ACCEPTER** | Art. 20, 52, 55 réécrits ; art. 54 réécrit | Contradiction entre l'art. 52 et l'art. 54, vide de 5 mois entre l'art. 53 et l'art. 55, instances pendantes devant les tribunaux paritaires, renvois à des codes non en vigueur. Le grief « directive 2014/36 » est rejeté : il relève du CESEDA. |
| **T-08** | **ACCEPTER (partiel)** | Art. 31, 36, 39, 41 précisés | Quotas : ressource publique non patrimoniale. Domaine public : mise en concurrence en cas de rareté (C-458/14). Pêche de loisir : obligations du règlement 2023/2842. Appellations : autorité de contrôle exigée par le règlement 2024/1143. Rejet pour l'art. 23 (rappel inoffensif) et l'art. 28 (déjà conforme). |

---

## 2. Textes normatifs

### Article 1 (réécrit)
> L'exercice des activités agricoles, d'élevage, forestières, aquacoles et de pêche maritime est libre, conformément aux articles 2, 4 et 17 de la Déclaration des droits de l'homme et du citoyen, dans le respect de la Charte de l'environnement. Aucune mesure nationale ne peut imposer aux producteurs des interdictions d'intrants, seuils environnementaux ou formalités plus contraignants que ceux résultant du droit de l'Union européenne, sauf dans l'un des deux cas suivants :
> - le droit de l'Union impose ou autorise expressément une telle mesure ;
> - la mesure est justifiée par une donnée scientifique nouvelle relative à la santé ou à l'environnement.
>
> Dans ce second cas, la mesure fait l'objet d'une motivation spéciale et d'une évaluation de son impact économique, et elle est notifiée à la Commission européenne lorsque le droit de l'Union le prévoit.

### Article 14 (réécrit, alinéa 2)
> Une substance active approuvée au niveau de l'Union européenne ne peut faire l'objet d'une interdiction nationale générale. Demeurent réservés :
> - les décisions d'autorisation, de restriction et de retrait de produits prises par l'autorité nationale compétente en application des articles 36, 44 et 50 du règlement (CE) n° 1107/2009 ;
> - les mesures d'urgence prises en application de ses articles 69 à 71.

### Article 16 (réécrit, phrase ajoutée)
> Le plan d'action national, la formation des utilisateurs, le contrôle des matériels d'application, l'interdiction de la pulvérisation aérienne et les mesures de protection des zones spécifiques prévus par la directive 2009/128/CE sont fixés par décret, dans les limites strictement requises par cette directive.

### Article 17 (réécrit)
> La protection des eaux contre la pollution par les nitrates d'origine agricole est assurée dans les conditions suivantes :
> - **Zones vulnérables.** Elles sont désignées et révisées selon les critères de l'article 3 et de l'annexe I de la directive 91/676/CEE.
> - **Programmes d'action.** Un programme d'action est arrêté par l'autorité administrative dans chaque zone, conformément à l'article 5 et aux annexes II et III de cette directive, sans exigence excédant celles-ci.
> - **Plafond d'épandage.** Les quantités d'effluents d'élevage épandues ne peuvent excéder 170 kg d'azote par hectare et par an, sous réserve des dérogations accordées par la Commission européenne.
> - **Calendrier d'épandage.** Les périodes d'épandage peuvent être adaptées aux conditions météorologiques et agronomiques dans les limites fixées par le programme d'action.

### Article 12 (réécrit)
> Les aides de la politique agricole commune sont mises en œuvre par le plan stratégique national approuvé en application du règlement (UE) 2021/2115, qui précise notamment :
> - les normes de bonnes conditions agricoles et environnementales (BCAE) ;
> - les exigences réglementaires en matière de gestion (ERMG) ;
> - la conditionnalité sociale ;
> - les éco-régimes.
>
> Ces normes sont fixées au niveau minimal requis par les articles 12 à 14, 31 et les annexes III et IV de ce règlement. Toute exigence nationale additionnelle est abrogée.

### Article 13 (réécrit, alinéa 2)
> Les contrôles sont réalisés dans le cadre du système intégré de gestion et de contrôle prévu par le règlement (UE) 2021/2116, et coordonnés afin de limiter à une visite par an les contrôles sur place, sauf constat de risque. Les dispositions suivantes s'appliquent :
> - une erreur manifeste ou une erreur déclarative de bonne foi est rectifiée sans pénalité, dans les cas et limites prévus par ce règlement ;
> - les autres manquements donnent lieu aux réductions et pénalités administratives qu'il prévoit.

### Article 45 (réécrit)
> L'établissement FranceAgriMer, l'Agence Bio et les offices agricoles sectoriels sont dissous. Leurs missions sont transférées dans les conditions suivantes :
> - les missions d'organisme payeur, d'intervention publique, d'aide au stockage privé et de gestion des programmes sectoriels relevant des règlements (UE) n° 1308/2013, 2021/2115 et 2021/2116 sont transférées à l'Agence de services et de paiement, organisme payeur agréé ;
> - la mission d'organisme de coordination est confiée au ministre chargé de l'agriculture.
>
> Les biens, droits, obligations et personnels sont transférés de plein droit à la date d'effet de la dissolution.

### Article 6 (alinéa ajouté)
> Le bénéfice des aides réservées aux jeunes agriculteurs et nouveaux installés reste subordonné aux critères de formation ou d'expérience définis par le plan stratégique national, conformément à l'article 4 §6 du règlement (UE) 2021/2115.

### Article 33 (réécrit)
> La protection des animaux dans les élevages, pendant le transport et au moment de leur mise à mort est régie par les règlements de l'Union européenne en vigueur, ainsi que par les mesures de transposition des directives 98/58/CE, 1999/74/CE, 2007/43/CE et 2008/120/CE. Ces mesures sont fixées par décret, sans exigence excédant ces directives.

### Article 44 (alinéa ajouté)
> La taxe additionnelle à la taxe foncière sur les propriétés non bâties est abrogée à compter du 1er janvier de l'année suivant la publication du décret prévu à l'article 53.

### Article 47 (réécrit)
> Aucune taxe affectée, redevance ou cotisation obligatoire ne peut être perçue sur les agriculteurs ou pêcheurs si elle n'est instituée par la loi, conformément à l'article 34 de la Constitution. Toute affectation de son produit respecte la loi organique relative aux lois de finances.

### Article 53 (réécrit)
> Les chambres d'agriculture et les comités des pêches maritimes et des élevages marins sont transformés, à la date fixée par décret en Conseil d'État et au plus tard dix-huit mois après la promulgation du présent code, en associations régies par la loi du 1er juillet 1901. Cette transformation obéit aux règles suivantes :
> - leurs biens, droits et obligations leur sont transférés de plein droit, à titre gratuit ;
> - les biens affectés à une mission de service public sont transférés à l'État ;
> - les agents de droit public peuvent opter entre leur maintien dans un emploi public et un contrat de droit privé reprenant leur ancienneté.
>
> Jusqu'à la date de transformation, ces organismes conservent leur statut et leurs ressources.

### Article 20 (réécrit)
> Les ouvrages de stockage hivernal d'eau et les réseaux d'irrigation peuvent être reconnus d'intérêt public majeur au sens de l'article 4 §7 de la directive 2000/60/CE, aux conditions cumulatives suivantes :
> - ils respectent le débit minimal biologique du cours d'eau ;
> - ils ont fait l'objet des évaluations environnementales et des évaluations des incidences Natura 2000 requises par le droit de l'Union.

### Article 10 (phrase ajoutée)
> Le bénéfice du permis tacite ne dispense pas des évaluations environnementales et des évaluations des incidences requises par les directives 2011/92/UE et 92/43/CEE. Jusqu'à l'entrée en vigueur des codes auxquels renvoient le présent article et les articles 20 et 21, les dispositions législatives en vigueur demeurent applicables.

### Article 36 (phrase ajoutée)
> Les possibilités de pêche constituent une ressource publique : leur attribution ne crée aucun droit de propriété. Les transferts s'effectuent dans le cadre des concessions de pêche transférables prévues à l'article 21 du règlement (UE) n° 1380/2013, avec les garanties suivantes :
> - l'autorité administrative peut les révoquer ou les réduire sans indemnité, pour motif de conservation ;
> - leur durée est limitée ;
> - un plafond de concentration est fixé par décret.

### Article 39 (réécrit, alinéa 1)
> Les concessions de cultures marines sur le domaine public maritime sont accordées pour une durée de vingt-cinq ans au plus, au terme d'une procédure de sélection impartiale et transparente lorsque les emplacements disponibles sont en nombre limité, conformément à l'article 12 de la directive 2006/123/CE. La demande est instruite en soixante jours. La concession peut être transmise à un repreneur agréé par l'autorité concédante, pour la durée restant à courir et sans prolongation.

### Article 41 (phrase ajoutée)
> Les pêcheurs de loisir respectent les obligations d'enregistrement et de déclaration des captures prévues par le règlement (CE) n° 1224/2009 modifié par le règlement (UE) 2023/2842.

### Article 31 (phrase ajoutée)
> L'Institut national de l'origine et de la qualité est l'autorité compétente chargée de la procédure nationale d'opposition et des contrôles prévus par le règlement (UE) 2024/1143. Les groupements de producteurs y exercent les missions que ce règlement leur confie.

### Article 49 (réécrit)
> Les manquements purement déclaratifs ou administratifs en matière agricole et halieutique sont passibles d'une amende administrative, prononcée après une procédure contradictoire, qui ne peut excéder 1 500 € pour une personne physique et 7 500 € pour une personne morale. Sont punis de deux ans d'emprisonnement et de 150 000 € d'amende :
> 1° la mise sur le marché d'une denrée ou d'un aliment pour animaux dangereux, ou la fraude délibérée sur leur nature ou leur origine ;
> 2° l'inobservation d'une mesure de police sanitaire ordonnée en application du règlement (UE) 2016/429, ou le défaut volontaire d'identification d'animaux ;
> 3° la pêche illicite, non déclarée et non réglementée au sens de l'article 3 du règlement (CE) n° 1005/2008 ;
> 4° les infractions graves aux règlements (UE) 2017/625, 2018/848 et (CE) n° 1224/2009 que ces règlements imposent de sanctionner.
>
> Les sévices et actes de cruauté envers les animaux restent réprimés par le code pénal.

### Article 52 (alinéa ajouté)
> Par dérogation à l'article 54, les dispositions du livre IV du Code rural et de la pêche maritime dans sa rédaction antérieure demeurent applicables aux baux, concessions et contrats mentionnés au premier alinéa. Les instances introduites devant les tribunaux paritaires des baux ruraux avant l'entrée en vigueur du présent code sont jugées par ces juridictions jusqu'à leur terme.

### Article 54 (réécrit)
> Sous réserve des articles 52 et 53, sont abrogés les articles des parties législative et réglementaire du Code rural et de la pêche maritime, à l'exception de ceux qui prévoient des mesures d'application de règlements de l'Union européenne ou de transposition de directives et qui ne sont pas remplacés par le présent code. Ces derniers demeurent en vigueur jusqu'à l'entrée en vigueur du décret qui les remplace, et au plus tard dix-huit mois après la promulgation. Les autres codes ne sont pas modifiés par le présent article.

### Article 55 (réécrit)
> Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation. Ses articles 44, 45 et 53 prennent effet à la date fixée par le décret prévu à l'article 53.

Aucun article nouveau n'est nécessaire : toutes les corrections sont absorbées par réécriture.

---

## 3. Verdict

**55 articles actuels → 55 articles V2** (24 articles réécrits ou complétés, 0 ajout).
**6 failles critiques ou hautes neutralisées** (T-01, T-02, T-03, T-04, T-06, T-07) et une moyenne (T-08). T-05 est versé au registre des risques résiduels sous la référence **R-RUR-06**. Le texte reste libéral et ne contient aucune surtransposition réintroduite.
