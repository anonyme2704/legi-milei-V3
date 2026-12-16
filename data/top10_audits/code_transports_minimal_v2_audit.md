# Audit Red Team / Blue Team — Code des transports minimal (V1.0 — 60 articles)

- **Articles actuels** : 60 (remplace 9,178 art. LEGI)
- **Coût API réel** : **$0.5157** (Red Team `claude-sonnet-5-5` : `$0.0704` · Blue Team `claude-opus-5-5` : `$0.4453`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM, PASSE 1 : 8 tickets priorisés**

**T-01** | CC + COM | CRITIQUE | Art. 59, 60, 56
**Faille :** Le code prétend relever « intégralement de la loi ordinaire » (art. 60) alors qu'il abroge et redéfinit des matières réservées à la loi organique ou à des régimes spéciaux : lois organiques LOLF (art. 53, taxes affectées), statuts des collectivités d'outre-mer (art. 73/74 C : le code abrogé contient des livres spécifiques DOM-COM, non repris). L'art. 56 prétend lier le pouvoir réglementaire pour l'avenir, mais une loi ordinaire ne peut lier le législateur futur (l'art. 56 est inopposable à une loi postérieure) et ne peut interdire au pouvoir réglementaire autonome (art. 37) d'agir dans son domaine. Une abrogation en bloc de 9 178 articles sans table de concordance viole l'objectif de valeur constitutionnelle d'accessibilité et d'intelligibilité de la loi.
**Base :** Art. 34, 37, 46, 72-2, 73, 74 C ; CC 99-421 DC (codification, intelligibilité) ; CC 2005-512 DC (normativité).

**T-02** | COM | CRITIQUE | Art. 14, 18, 59, 50
**Faille :** L'abrogation sèche du code ferroviaire supprime les mesures nationales de transposition de dispositions de directives non auto-exécutoires (2012/34, 2016/797, 2016/798, 2007/59 exigent des autorités désignées, procédures, voies de recours, sanctions). L'art. 14 impose indépendance « juridique et financière » mais sans définir la structure (le groupe public intégré SNCF est supprimé en pratique sans régime de transition). Aucune désignation de l'autorité nationale de sécurité (EPSF/ARAFER-ART), de l'organisme d'enquête, de l'organisme de contrôle de l'allocation des sillons. Le renvoi « application directe » ne vaut pas transposition pour les directives. Risque de manquement (art. 258 TFUE) et responsabilité de l'État (Francovich/Brasserie du Pêcheur).
**Base :** Art. 288 TFUE ; CJUE C-6/90 Francovich ; CJUE C-473/93 (transposition effective) ; dir. 2016/798 art. 16 s.

**T-03** | CC | CRITIQUE | Art. 21, 57, 42
**Faille :** Suppression du statut des cheminots pour les nouveaux entrants et des priorités d'embauche portuaires, avec maintien des seuls « droits acquis » (art. 57). Les transferts de personnel lors des changements d'opérateur (TER, art. 4, 19) ne sont pas traités : la directive 2001/23/CE, l'art. 26 du règlement 1370/2007 et le règlement 2016/2338 laissent le transfert aux États. Silence = vide, avec transfert de contrats sans garantie du sac à dos social. Les « droits acquis » ne sont pas définis (rémunération, retraite, régime spécial de retraite, garanties de reclassement) et le principe de confiance légitime est exposé. Atteinte possible au 8e alinéa du Préambule de 1946 (participation) et à l'égalité (art. 6 DDHC) entre salariés d'un même service.
**Base :** Préambule 1946 al. 6 et 8 ; CC 2014-700 DC ; dir. 2001/23/CE ; règl. 1370/2007 art. 4(5).

**T-04** | COM | HAUTE | Art. 2, 6, 11, 37, 38, 56
**Faille :** Plusieurs abrogations contredisent des obligations UE : (i) art. 11 supprime l'affichage CO₂ des billets, or la directive 2008/50/CE, la loi climat et les objectifs du règlement (UE) 2021/1119 et du Fit for 55 (dont ReFuelEU Aviation, FuelEU Maritime, règlement 2023/851) imposent des mécanismes nationaux, et la directive 2008/50 art. 23 impose des plans d'action de qualité de l'air « adaptés » (l'art. 2 ne contient aucun mécanisme de substitution contraignant, seulement un vœu). (ii) Art. 37 : abroger l'interdiction des vols courts est licite, mais l'art. 20 du règlement 1008/2008 est la seule voie de restriction ; l'abrogation ne pose pas de difficulté UE, en revanche l'art. 56 interdit toute future mesure de ce type. Un tel verrou unilatéral est contraire à l'art. 20 du règlement qui reconnaît aux États la faculté de restreindre pour l'environnement. (iii) Art. 6 : les règlements passagers renvoient à des organismes nationaux d'exécution et de sanction (règl. 261/2004 art. 16, 1371/2007/2021/782 art. 28), non désignés.
**Base :** Dir. 2008/50 art. 23 ; règl. 1008/2008 art. 20 ; règl. 261/2004 art. 16 ; CJUE C-404/13 ClientEarth.

**T-05** | AVO | HAUTE | Art. 52, 5, 25, 33
**Faille :** Vides de sanctions et de légalité pénale. L'art. 52 abroge en bloc des « délits pénaux sanctionnant des manquements purement administratifs ou déclaratifs » sans liste ; le critère qualitatif est flou, d'où contentieux sur l'application de la loi pénale plus douce, de fait immédiate. Contrôle des nouveaux régimes en libre accès : taxis/VTC (art. 25) sans sanction de l'exercice illégal ni de la fraude à l'enregistrement, commissionnaires sans aucune condition d'honorabilité (art. 33), ce qui facilite la fraude et le travail illégal (dir. 2006/22 et règl. 1071/2009 imposent l'honorabilité aux transporteurs). L'art. 5 (réquisitions, déclaration individuelle) ne prévoit aucune sanction de l'absence de déclaration, donc la règle est inapplicable, tandis que toute sanction disciplinaire doit respecter les limites du CC 2007-556. Le plafond de 3 % du CA (art. 52) est au contraire inférieur à ce qu'exige l'effectivité (règl. 2016/... et dir. 2012/34 art. 56 : sanctions « dissuasives »).
**Base :** Art. 8 DDHC (légalité des délits et peines) ; art. 34 C ; CC 2007-556 DC ; CJUE C-68/88 (sanctions effectives, proportionnées, dissuasives).

**T-06** | CC | HAUTE | Art. 28, 20, 3, 46, 47
**Faille :** Atteinte à la libre administration (art. 72 C) et incompétence négative. L'art. 28 interdit aux régions toute limitation des lignes d'autocar et supprime la déclaration à l'ART, alors que le règlement 1073/2009 (art. 8, 15) autorise les États à limiter les services pour préserver l'équilibre économique d'un contrat de service public, et l'ART exerce ce contrôle. Contradiction avec l'art. 3 qui proclame la libre administration des AOM. De même l'art. 20 (petites lignes : conversion en voie dédiée, concession privée) ne traite ni le déclassement du domaine public ferroviaire (inaliénabilité, art. L. 3111-1 CG3P) ni la réversibilité. L'art. 46 (cession de capital de ports et aéroports) heurte l'alinéa 9 du Préambule de 1946 (service public national) pour les aéroports/ports d'intérêt national : seuil de « service public national » non traité, aucune garantie de contrôle public.
**Base :** Art. 72 C ; Préambule 1946 al. 9 ; CC 86-207 DC ; CC 2019-781 DC (ADP) ; règl. 1073/2009 art. 8.

**T-07** | TERRAIN | HAUTE | Art. 57, 59, 34, 16, 39
**Faille :** Effets de bord et blocage d'application : (i) L'abrogation du code des transports emporte la disparition de textes sur lesquels reposent d'autres codes (renvois du code de la route, code de l'environnement, code général des collectivités, code des douanes, code du travail, code de la sécurité intérieure pour la sûreté, code de la défense pour les réquisitions) : renvois orphelins. (ii) Art. 57 fige les concessions « intégralement régies par leurs stipulations initiales », ce qui gèle aussi leur régulation tarifaire et les avenants, et contredit les art. 16, 34, 39 (redevances nouvelles) pour les contrats en cours. (iii) Entrée en vigueur à six mois (art. 60) pour un transfert de compétences massif (ADS, sillons, gares, fin des monopoles, matériel roulant), sans décrets d'application, sans plan de transfert du matériel roulant (art. 19, propriété incertaine entre régions, SNCF Voyageurs et Île-de-France Mobilités) et sans régime de l'incorporation de la RATP (art. 4 ignore le calendrier spécifique du règlement 1370/2007 art. 5(3)).
**Base :** Art. 34 C ; CC 2013-682 DC (continuité) ; règl. 1370/2007 art. 5, 8 ; CE Ass. 2006 KPMG (sécurité juridique, mesures transitoires).

**T-08** | AVO + CC | MOYENNE | Art. 27, 35, 36, 53, 9
**Faille :** (i) Art. 27 renvoie à une « loi de finances » sans plafond, ni calendrier, ni éligibilité chiffrée : renvoi sans effectivité, d'où QPC pour atteinte aux biens (art. 17 DDHC) et recours en responsabilité du fait des lois (CE, La Fleurette). Il ignore aussi les licences ADS acquises après la promulgation, avant l'entrée en vigueur. (ii) Art. 35 : véhicules autonomes, avec une responsabilité civile sans régime d'assurance obligatoire spécifique ni accès aux données de l'événement (cf. règl. 2022/1426, 2019/2144) ; l'art. 36 (transport sanitaire) supprime les quotas alors que ces transports sont pris en charge par l'assurance maladie (art. 34 : sécurité sociale, LFSS), donc un risque budgétaire et de contrôle non traité. (iii) Art. 9 : l'enquête technique « indépendamment de toute enquête judiciaire » omet la protection des enregistreurs et témoignages (règl. 996/2010 art. 14, 15), l'articulation avec le secret de l'instruction et la saisie de pièces. (iv) Art. 53 interdit toute taxe affectée hors loi de finances, mais ne règle pas le sort des taxes existantes (ex. taxe d'aménagement du territoire, versement mobilité) abrogées avec le code, sans compensation aux AOM (art. 72-2 C, autonomie financière).
**Base :** Art. 17 DDHC ; art. 72-2 C ; CE 1938 La Fleurette ; CC 2010-605 DC ; règl. (UE) 996/2010.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 : Blue Team rédacteur légistique

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** (partiel) | Réécriture des art. 56, 59 et 60. Nouvel art. 59 bis (outre-mer et renvois). | Une loi ordinaire ne lie ni le législateur futur ni les pouvoirs de police. L'abrogation sèche fait disparaître les livres outre-mer, alors que l'art. 74 C exige la loi organique statutaire. Le grief tiré de CC 99-421 est surdimensionné, mais une table de concordance suffit. |
| **T-02** | **ACCEPTER** | Nouvel art. 50 bis (autorités désignées). Transition à l'art. 14. Clause de survie des entités à l'art. 59. | Un manquement est certain : les directives 2012/34, 2016/797, 2016/798, 2007/59 et 2009/18 imposent des autorités désignées. De plus, l'art. 59 supprimerait la base légale de l'ART, de l'EPSF, du groupe SNCF, de VNF et d'IDFM (faille non vue par la Red Team). |
| **T-03** | **ACCEPTER** (partiel) | Nouvel art. 50 ter (transfert des personnels). Réécriture de l'art. 57. | Le transfert des personnels lors d'un changement d'opérateur et la notion de « droits acquis » sont réellement indéfinis. En revanche, les griefs tirés de l'al. 8 du Préambule et de l'égalité sont rejetés : une différence fondée sur la date de recrutement est admise. |
| **T-04** | **ACCEPTER** (i ZFE, iii) / **REJETER** (i CO₂, ii) | Réécriture des art. 2 et 56. Organismes « passagers » désignés à l'art. 50 bis. | Point (i) : la jurisprudence ClientEarth et l'art. 23 de la dir. 2008/50 (refondue par la dir. 2024/2881) imposent des mesures effectives, que l'art. 56 ne peut interdire. L'affichage CO₂ est en revanche purement national. Point (ii) : l'art. 20 du règl. 1008/2008 est une faculté, pas une obligation, et peut donc être abandonné. |
| **T-05** | **ACCEPTER** (partiel) | Réécriture de l'art. 52. Ajout à l'art. 5. | Le critère d'abrogation pénale est flou, l'art. 25 n'est assorti d'aucune sanction et la déclaration de grève est privée d'effet. Ajout d'un plafond de 5 % en cas de réitération, comme le prévoit le droit actuel. L'honorabilité des commissionnaires est rejetée : le règl. 1071/2009 ne vise que les transporteurs (classée RISQUE). |
| **T-06** | **RISQUE** (art. 28) / **ACCEPTER** (art. 20, 46) | Précisions aux art. 20 et 46. | Art. 28 : CC 2015-715 DC a validé la libéralisation des autocars, et le règl. 1073/2009 ne régit pas les services intérieurs. Art. 20 et 46 : le déclassement du domaine public et l'al. 9 du Préambule (CC 2019-781 DC) sont des contraintes réelles. |
| **T-07** | **ACCEPTER** | Réécriture des art. 57, 59 et 60. Ajout à l'art. 19. Renvois traités à l'art. 59 bis. | Renvois orphelins, gel des concessions et calendrier de six mois sont autant de failles réelles. Les échéances RATP (règl. 1370/2007, art. 8) sont des maxima, et les contrats en cours sont protégés par l'art. 57. |
| **T-08** | **ACCEPTER** (i, ii-art. 35, iii) / **REJETER** (ii-art. 36, iv) | Réécriture de l'art. 27. Ajout à l'art. 35. Enquêtes à l'art. 50 bis. | ADS : seules celles délivrées avant le 1er octobre 2014 sont cessibles (loi 2014-1104), donc le grief « post-promulgation » est sans objet. Le versement mobilité (CGCT L. 2333-64) et la taxe d'aménagement du territoire (CGI) ne figurent pas dans le code abrogé. Les quotas sanitaires (CSP L. 6312-4) sont classés RISQUE, car le contrôle passe par le conventionnement CPAM. |

**Faille supplémentaire neutralisée (hors tickets).** L'art. 59 abrogeait aussi :
- la police des transports : fraude, agents assermentés SUGE et GPSR ;
- les délits de sécurité : alcool chez les conducteurs de trains, sûreté aéroportuaire.

Ces dispositions sont désormais préservées à l'art. 59.

---

## 2. Texte normatif

### Article 2 (second alinéa remplacé)
> « Sans préjudice des mesures prises par le représentant de l'État et les autorités de police, notamment dans le cadre des plans de protection de l'atmosphère prévus par le code de l'environnement, pour assurer dans le délai le plus court possible le respect des valeurs limites fixées par le droit de l'Union européenne, ces mesures sont proportionnées, limitées dans le temps et dans l'espace, et privilégient les instruments qui ne privent pas les ménages de l'usage de leur véhicule légalement immatriculé. »

### Article 5 (ajout d'un troisième alinéa)
> « Est passible d'une sanction disciplinaire, à l'exclusion de toute sanction pécuniaire, le salarié qui n'a pas informé son employeur de son intention de participer à la grève dans le délai prévu au premier alinéa. »

### Article 14 (ajout)
> « Jusqu'à l'entrée en vigueur de la loi réorganisant le groupe public ferroviaire, SNCF Réseau demeure régi par ses dispositions constitutives, sous réserve du respect des garanties d'indépendance prévues aux articles 7 à 7 quinquies de la directive 2012/34/UE, dont l'Autorité de régulation des transports contrôle l'application. »

### Article 19 (ajout)
> « À la demande de l'autorité organisatrice, la propriété des matériels roulants et des pièces de rechange qu'elle a financés lui est transférée de plein droit, moyennant le versement à l'opérateur sortant de la valeur nette comptable de la part non financée par elle. »

### Article 20 (ajout)
> « La conversion ou la cession d'une emprise est précédée de son déclassement dans les conditions du code général de la propriété des personnes publiques, après avis du gestionnaire de l'infrastructure. L'emprise demeure réservée à un usage de transport permettant son rétablissement ferroviaire. »

### Article 27 (remplacé)
> « Les titulaires d'une autorisation de stationnement délivrée avant le 1er octobre 2014 et acquise à titre onéreux perçoivent une indemnité égale au prix d'acquisition, diminué d'un quinzième par année d'exploitation écoulée, dans la limite d'un plafond fixé par la loi de finances. L'article 25 n'entre en vigueur qu'après la promulgation de cette loi de finances. »

### Article 35 (ajout)
> « Ces dispositions s'appliquent sans préjudice de la loi n° 85-677 du 5 juillet 1985 et de l'obligation d'assurance prévue à l'article L. 211-1 du code des assurances. Les données des enregistreurs prévus par le règlement (UE) 2019/2144 sont communiquées sur demande aux organismes d'enquête et à l'autorité judiciaire. »

### Article 46 (ajout)
> « Le transfert au secteur privé de la majorité du capital d'une société dont l'exploitation présente le caractère d'un service public national ou d'un monopole de fait au sens du neuvième alinéa du Préambule de la Constitution de 1946 est exclu. »

### Article 50 bis (nouveau) — Autorités nationales désignées
> « I. Pour l'application des actes de l'Union européenne mentionnés au présent code :
> - 1° l'Établissement public de sécurité ferroviaire est l'autorité nationale de sécurité au sens de la directive (UE) 2016/798 et l'autorité compétente au sens de la directive 2007/59/CE ;
> - 2° l'Autorité de régulation des transports est l'organisme de contrôle au sens de l'article 55 de la directive 2012/34/UE et l'autorité de supervision indépendante au sens de la directive 2009/12/CE ;
> - 3° le ministre chargé des transports délivre les licences d'entreprise ferroviaire et les autorisations d'exercer la profession de transporteur routier ;
> - 4° le Bureau d'enquêtes et d'analyses pour la sécurité de l'aviation civile, le Bureau d'enquêtes sur les accidents de transport terrestre et le Bureau d'enquêtes sur les événements de mer sont les organismes d'enquête au sens du règlement (UE) n° 996/2010, de la directive (UE) 2016/798 et de la directive 2009/18/CE. Ils bénéficient des garanties d'indépendance, d'accès aux preuves et de protection des enregistrements et déclarations prévues par ces actes. La communication d'éléments à l'autorité judiciaire n'intervient que dans les conditions qu'ils fixent.
>
> II. Un décret désigne les organismes chargés de l'application des règlements relatifs aux droits des passagers. Les manquements à ces règlements sont passibles d'une amende administrative de 7 500 € par manquement, portée à 15 000 € en cas de réitération dans un délai d'un an. L'amende est prononcée après procédure contradictoire et est susceptible d'un recours de pleine juridiction.
>
> III. Ces autorités disposent des pouvoirs d'enquête, d'accès aux documents et d'injonction que leur confèrent ces actes. »

### Article 50 ter (nouveau) — Transfert des personnels
> « I. En cas de changement d'exploitant d'un service public de transport de voyageurs, les contrats de travail des salariés affectés à titre principal à ce service sont transférés au nouvel exploitant. L'avis de mise en concurrence mentionne le nombre et les catégories des salariés concernés.
>
> II. Les salariés transférés conservent :
> - leur rémunération annuelle, qui ne peut être inférieure à celle des douze mois précédant le transfert ;
> - leur ancienneté ;
> - leur affiliation au régime spécial de retraite dont ils relevaient ;
> - la garantie d'emploi dont ils bénéficiaient. »

### Article 52 (remplacé)
> « I. Les manquements aux obligations d'accès non discriminatoire ou de transparence sont passibles d'une sanction administrative proportionnée. Celle-ci est plafonnée à 3 % du chiffre d'affaires hors taxes du dernier exercice clos, et portée à 5 % en cas de réitération. Elle est prononcée après procédure contradictoire.
>
> II. Le fait d'exercer l'activité mentionnée à l'article 25 sans enregistrement, ou au moyen d'un enregistrement obtenu par fraude, est puni d'un an d'emprisonnement et de 15 000 € d'amende.
>
> III. Les infractions pénales du code abrogé à l'article 59 sont abrogées, à l'exception de celles maintenues par le II de cet article. »

### Article 53 (remplacé)
> « Les impositions de toute nature affectées au secteur des transports sont établies par la loi dans les conditions de la loi organique relative aux lois de finances. Les redevances d'infrastructures couvrent exclusivement les coûts du service rendu, sous réserve des majorations autorisées par le droit de l'Union européenne. »

### Article 56 (remplacé)
> « Sauf disposition législative expresse ou obligation résultant du droit de l'Union européenne, le pouvoir réglementaire ne peut instituer de numerus clausus, d'interdiction générale de ligne, de tarif imposé ou de formalité préalable à l'exercice d'une activité de transport. Ces dispositions s'appliquent sans préjudice des pouvoirs de police administrative. »

### Article 57 (remplacé)
> « Les concessions et contrats de service public en cours demeurent régis par leurs stipulations jusqu'à leur terme. Ils peuvent toutefois être modifiés dans les conditions du code de la commande publique et sont soumis aux dispositions d'ordre public du présent code et du droit de l'Union européenne. Les personnels en poste conservent les garanties définies au II de l'article 50 ter. »

### Article 59 (remplacé)
> « I. Le code des transports, dans ses parties législative et réglementaire, est abrogé.
>
> II. Demeurent en vigueur jusqu'à l'entrée en vigueur de la loi qui les remplace :
> - 1° les dispositions instituant et organisant l'Autorité de régulation des transports, l'Établissement public de sécurité ferroviaire, la société SNCF et ses filiales, Voies navigables de France,
