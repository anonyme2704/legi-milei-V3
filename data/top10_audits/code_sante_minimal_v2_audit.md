# Audit Red Team / Blue Team — Code de la santé publique minimal (V1.0 — 60 articles)

- **Articles actuels** : 60 (remplace 13,551 art. LEGI)
- **Coût API réel** : **$0.5486** (Red Team `claude-sonnet-5-5` : `$0.0927` · Blue Team `claude-opus-5-5` : `$0.4559`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM 4 CHAPEAUX : 8 TICKETS PRIORISÉS

**T-01** | CC | **CRITIQUE** | Art. 4, 60, 30, 5, 8
- **Faille** : l'art. 60 qualifie tout le code de « loi ordinaire ». Or l'art. 4 fixe des règles contraignantes pour le législateur futur (limite de 30 jours, interdiction du passe sanitaire par décret). Une loi ordinaire ne peut lier une loi postérieure de même rang (principe de non-entrave du législateur, 2010-4/5 QPC ; 2004-500 DC). L'art. 4 invoque par ailleurs l'art. 66 de la Constitution (liberté individuelle, juge judiciaire) pour des mesures générales de confinement, ce qui est un fondement inadéquat. L'art. 7 se réfère à l'art. 34 pour l'IVG, alors que l'art. 34 ne garantit que la compétence du législateur. La loi organique est requise pour certaines matières (LFSS, art. LO 111-3 CSS, financement de la protection sociale), et le Parlement ne peut s'autolimiter.
- **Base** : Const. art. 34, 61-1, 66 ; CC 2004-500 DC ; CC 2020-800 DC (état d'urgence sanitaire) ; CC 2023-1038 DC.

**T-02** | CC | **CRITIQUE** | Art. 59, 57, 60, 52
- **Faille** : l'abrogation sèche de 13 551 articles (parties législative et réglementaire) sans table de concordance ni reprise de dispositions essentielles. Cela crée une **incompétence négative** (art. 34) et un vide de garanties légales de droits constitutionnels (protection de la santé, 11e al. du Préambule de 1946, objectif d'accessibilité et d'intelligibilité de la loi). Suppriment ainsi : l'encadrement des recherches impliquant la personne humaine (loi Jardé), la bioéthique, la lutte contre les infections, la santé environnementale, la santé au travail, la protection de l'enfance (PMI), les conditions des soins sans consentement hors durée (art. 30), le don d'organes, le DPC. Le décret ne peut abroger la loi ; l'art. 59 abroge aussi « toutes dispositions réglementaires contraires » de manière indéterminée, d'où une insécurité juridique. L'art. 60, avec une entrée en vigueur à 7 mois, est en décalage avec l'art. 58 (transition de 18 mois) : la dissolution des ARS est abrogée à l'entrée en vigueur, mais leur transition court 18 mois, d'où une période sans base légale.
- **Base** : CC 99-421 DC (accessibilité/intelligibilité) ; CC 2004-499 DC ; Const. art. 34 ; Préambule 1946, al. 11.

**T-03** | COM | **CRITIQUE** | Art. 36, 37, 39, 42, 43, 45, 47, 44
- **Faille** : mauvaise articulation avec le droit de l'UE.
  - (a) L'art. 36 déclare l'AMM européenne « valable sans réexamen national » : correct pour la procédure centralisée, mais la procédure décentralisée/reconnaissance mutuelle permet à un État de soulever un risque grave pour la santé publique (art. 29 dir. 2001/83) : suppression illicite de la réserve.
  - (b) L'art. 37 prévoit l'accès précoce en 30 jours sans cadre : les art. 5 et 83 de la dir. 2001/83 (usage compassionnel) et le règlement 726/2004 (art. 14-a) imposent des conditions ; les produits de thérapie génique (ATMP, règl. 1394/2007), l'exemption hospitalière et les médicaments orphelins (règl. 141/2000) ne sont pas traités.
  - (c) L'art. 43 : le règlement 536/2014 laisse aux États le **comité d'éthique national** et les règles d'indemnisation. « Abroger les formalités nationales redondantes » prive d'effectivité la partie nationale (art. 4, 76 du règlement). Les essais hors médicament (art. 59 abroge la loi Jardé) sont sans cadre.
  - (d) Manquent : RGPD/EHDS (art. 3, le règlement EHDS 2025/327 est invoqué sans nom), IA Act (art. 18 ne cite que le MDR : le règlement 2024/1689 impose des obligations à haut risque), dir. 2011/24 (soins transfrontaliers), dir. 2010/53 (organes : l'art. 6 cite seulement le règlement SoHO), dir. 2001/20 abrogée, règl. HTA 2021/2282, dir. 2010/84 (pharmacovigilance), dir. 2011/62 (médicaments falsifiés), dir. tabac et produits connexes (art. 10 ne cite que l'étiquetage), directive 2013/59 pour les travailleurs.
  - (e) L'art. 47 « exclusivement » Euratom : la directive exige une transposition nationale (autorités compétentes, justification), donc un règlement direct est impossible.
- **Base** : TFUE art. 288 ; CJUE C-…/ effet direct des directives (Van Duyn, Ratti) ; dir. 2001/83 art. 29 ; règl. 536/2014 art. 4 ; règl. 2024/1689.

**T-04** | CC | **HAUTE** | Art. 19, 20, 16, 17, 21, 24
- **Faille** : (a) la suppression des Ordres (art. 19) laisse sans base la **discipline** : une « juridiction indépendante » est promise sans création, composition ni compétence. Le Conseil constitutionnel exige les garanties d'indépendance et d'impartialité (art. 16 DDHC). La suppression du code de déontologie (art. R. 4127) est elle aussi implicite. L'ordre, personne morale de droit privé chargée d'une mission de service public (CE, Bouguen 1943), possède un rôle dans le contrôle de l'exercice (inscription, respect des conditions de moralité), requis par la dir. 2005/36 (art. 56 : autorités compétentes désignées, coopération administrative IMI).
  (b) Art. 17 : accès direct sans ordonnance pour les opticiens/orthoptistes, pharmaciens, etc. renvoie à « des prescriptions de premier recours » alors que l'art. 20 réserve la prescription de médicaments soumis à ordonnance aux praticiens qualifiés (contradiction interne). Les IPA et les kinés ne sont pas des prescripteurs au sens de l'art. 20 ; les pharmaciens ne peuvent prescrire ni des vaccins sans protocole.
  (c) Art. 16 : « toute mesure de régulation interdite » prive le législateur de l'art. 34 ; l'art. 16 allègue la Constitution sans fondement précis (liberté d'entreprendre, art. 4 DDHC, soumise à la conciliation avec la santé, al. 11 du Préambule, qui peut justifier les limitations : CC 2012-250 QPC). Ceci est un nouveau risque de censure inversé.
- **Base** : CC 2012-250 QPC ; CC 2011-213 QPC ; art. 16 DDHC ; dir. 2005/36 art. 56.

**T-05** | AVO | **HAUTE** | Art. 52, 20, 24, 10, 26, 41, 46
- **Faille** : **vides de sanctions** et lacunes pénales.
  - L'art. 52 abroge toute infraction « purement administrative » sans liste exhaustive ; ne subsiste que l'« exercice illégal de la médecine à haut risque » (notion indéterminée, contraire à la **légalité des délits**, art. 8 DDHC ; CC 2004-492 DC). Disparaissent donc : l'exercice illégal de la pharmacie, la vente de médicaments hors officine (art. 39 contrôlé par ?), l'usurpation de titres (art. 20 la dit « demeurant réprimée » mais le texte pénal de référence est abrogé par l'art. 59 : sanction orpheline), la violation du secret médical (art. 226-13 C. pén. maintenu, mais la répression du dossier médical numérique n'est plus définie).
  - L'art. 10 (interdiction de vente aux mineurs) n'a **ni sanction ni autorité de contrôle** ; l'art. 24 (interdiction de poser un diagnostic) idem.
  - L'art. 26 (« déclaration et contrôle indépendant ») : pas de régime de sanction en cas de fausse déclaration, ni d'autorité compétente (art. 25 dissout les ARS ; l'art. 49 ne couvre pas l'inspection de terrain).
  - L'art. 34 impose mise en demeure préalable et référé suspensif, mais l'autorité de suspension n'est plus désignée.
  - Art. 46 : l'abrogation de l'encadrement des avantages (loi anti-cadeaux) ne distingue pas la corruption (art. 432-11, 445-1 C. pén.), qui est une infraction autonome ; la directive 2001/83 (art. 94) interdit les avantages aux prescripteurs : **violation du droit de l'UE**.
- **Base** : DDHC art. 8 ; CC 2004-492 DC ; dir. 2001/83 art. 94 ; principe de légalité des délits (CEDH art. 7).

**T-06** | TERRAIN | **HAUTE** | Art. 9, 23, 3, 12, 25, 49, 58 (+ CSS minimal)
- **Faille** : **effets de bord inter-codes** non traités.
  - (a) Art. 9 : responsabilité pour faute seule et renvoi de l'aléa à un « Code de la sécurité sociale minimal ». L'ONIAM, la CCI, le régime de l'art. L. 1142-1 sont abrogés par l'art. 59 sans reprise ; renvoi à un code distinct dont la teneur est non garantie : droit à l'indemnisation illusoire, risque d'atteinte au droit à un recours effectif (art. 16 DDHC) et à la **jurisprudence sur les droits des victimes** (CC 2010-2 QPC, loi Perruche). L'art. 23 : le droit à l'assurance RCP libre supprime l'obligation d'assurance (L. 1142-2) : victimes non indemnisables en cas d'insolvabilité, alors que l'obligation n'est pas rétablie.
  - (b) Art. 3 et 12 : le dossier « partageable avec toute application » sans exigences d'hébergeur certifié (HDS), de chiffrement, de consentement, ni sanction ; le secret « absolu » est inconciliable avec les exceptions légales nécessaires (signalement de maltraitance, maladies à déclaration obligatoire, secret partagé de l'équipe de soins, médecine du travail, justice). L'art. 12 : publication de « tarifs » et d'indicateurs sans autorité pour les établir ni normaliser les données.
  - (c) Art. 25/49/58 : la dissolution des ARS emporte les **fonctions d'autorisations** (hors art. 26), de gestion de crise, de contrôle de la tarification des EHPAD (art. 31), de la veille sanitaire locale, de la permanence des soins (art. 28 : personne ne désigne qui l'organise ni qui rémunère ; pas d'obligation de service public), des **transports sanitaires**, de la psychiatrie et du médico-social. Le règlement 2022/2371 (art. 4) exige des autorités nationales compétentes et points de contact : le plan de préparation et d'intervention n'est plus attribué.
  - (d) Art. 49/55 : le fusion des agences supprime l'Agence de la biomédecine alors que le règlement SoHO exige des **autorités compétentes désignées** et un système d'inspection ; la HAS, qui évalue le médicament remboursé (CT, CEPS), est supprimée sans reprise : le remboursement du médicament n'a plus d'évaluateur (art. 40 évoque un « panier de soins de base » jamais défini).
- **Base** : DDHC art. 16 ; règl. 2022/2371 art. 4 ; règl. SoHO 2024/1938 (autorités compétentes) ; dir. 2011/24.

**T-07** | CC | **MOYENNE** | Art. 27, 33, 22, 31, 53, 50, 40
- **Faille** : (a) Art. 27 : les agents publics hospitaliers sont recrutés « selon le Code du travail » hors statut ; or le statut de la fonction publique hospitalière relève de l'art. 34 (garanties fondamentales des fonctionnaires) : la suppression du statut doit être faite par la loi (incompétence négative par renvoi à un code inexistant) et touche les **droits acquis** (art. 57 limité aux « droits acquis », sans définition) ; le principe d'égalité d'accès aux emplois publics (art. 6 DDHC) peut être invoqué.
  (b) Art. 50 : abroger les taxes affectées et les « remises hors loi de finances » : il manque la compensation et la base légale du financement de la sécurité sociale (LFSS, art. 34 al. 20 ; LOLFSS) ; la clause de sauvegarde (art. L. 138-10 CSS) relève de la LFSS, non de la LF. Confusion LF/LFSS.
  (c) Art. 40 : « sans clause de sauvegarde rétroactive » : intention contraignante pour le législateur financier, voir T-01.
  (d) Art. 53 : l'art. 72 impose une loi pour les compétences ; l'art. 72-2 impose la compensation des transferts de charges (ici, la dissolution des ARS reporte des charges sur les collectivités).
  (e) Art. 31 : l'ouverture libre des EHPAD sans habilitation à l'aide sociale ni tarification : contradiction avec la compétence des départements (art. L. 313-1 CASF) non traitée, et la protection des personnes vulnérables (CC 2015-725 DC sur l'autorisation préalable justifiée par un motif d'intérêt général).
- **Base** : Const. art. 34, 72, 72-2 ; DDHC art. 6 ; LOLFSS ; CC 2005-530 DC.

**T-08** | AVO | **MOYENNE** | Art. 30, 7, 8, 2, 5, 15, 14, 13
- **Faille** : (a) Art. 30 : la règle « 48 heures » ne couvre pas le régime d'**admission** en soins sans consentement (péril imminent, tiers, représentant de l'État) ni les mesures d'isolement et de contention (CC 2020-844 QPC : contrôle judiciaire exigé, art. L. 3222-5-1 abrogé) ; la fixation à 48 h est inférieure au standard de 12 jours (CC 2012-235 QPC) mais crée une charge pratique insoutenable pour les JLD, sans moyens ni règles de procédure (visioconférence, avocat d'office), donc un risque de mainlevées massives. Les mineurs, les soins ambulatoires sans consentement (programme de soins) et les UMD ne sont pas traités.
  (b) Art. 7 : l'IVG est limitée à 14 semaines sans mention des exceptions médicales (IMG) ni des conditions d'accès (délais, remboursement) ; le texte renvoie à l'art. 34 qui est une règle de compétence, et la loi constitutionnelle de 2024 a ajouté une « liberté garantie » à l'art. 34 : formulation à clarifier mais risque de **régression** si le délai est fixé en deçà du droit existant (cf. 14 semaines : égal, pas de régression). Pas de lien avec l'art. 8, qui exclut la recherche sur l'embryon et l'AMP du champ des 60 articles (renvoi à une « loi exclusive » inexistante, car abrogée par l'art. 59 : **vide bioéthique**, cf. loi de bioéthique 2021, délai de révision à 7 ans, art. L. 1412-1-1).
  (c) Art. 15 : PADHUE « sans quota » en 60 jours avec simple épreuve : contradiction avec la directive 2005/36 (art. 2 et 3 : reconnaissance par l'État membre d'un titre tiers déjà reconnu) et avec la garantie de compétence (art. 20) ; contentieux possible des candidats refusés par défaut de procédure (art. 51 : motivation et recours, mais pas de silence valant acceptation/rejet).
  (d) Art. 14 : « reconnaissance automatique » en 15 jours : l'art. 21 de la directive 2005/36 exige une **attestation de conformité** et laisse place à la vérification de la maîtrise linguistique (art. 53) et de moralité (art. 50) : omission contraire à la directive. Art. 13 : l'examen national anonyme est sans organisme ni statut ; la suppression des quotas peut contredire la capacité de formation clinique (terrains de stage) que le texte laisse aux universités.
- **Base** : CC 2020-844 QPC ; CC 2012-235 QPC ; dir. 2005/36 art. 21, 50, 53 ; Const. art. 34, 66.

**Synthèse de priorité** : T-01 et T-02 (vices de rang, d'incompétence et de vide normatif) conditionnent la validité de l'ensemble ; T-03 expose à un recours en manquement et à l'inapplicabilité du droit de l'UE ; T-04 à T-06 menacent l'opérationnalité immédiate (discipline, sanctions, indemnisation, autorités compétentes) ; T-07 et T-08 concernent des censures ciblées et des contentieux d'application.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM LÉGISTIQUE : arbitrage des 8 tickets

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER (partiel)** | Réécrire l'art. 4 (I à III). Retouches de forme aux art. 7, 16, 40 et 54. Art. 60 maintenu. | Le confinement général relève des art. 2 et 4 DDHC, et non de l'art. 66 (CC 2020-800 DC). L'art. 7 est en revanche correct : l'art. 34 vise la liberté d'IVG depuis la loi constitutionnelle du 8 mars 2024. Les injonctions au législateur (art. 54, 40) n'ont pas de portée normative et sont reformulées. |
| **T-02** | **ACCEPTER** | Nouvel art. 59-1 (socle législatif maintenu et ordonnance de recodification). Réécriture des art. 58, 59 et 60. | L'abrogation sèche crée une incompétence négative, un vide de garanties légales (al. 11 du Préambule de 1946) et un décalage de calendrier entre les 7 mois de l'art. 60 et les 18 mois de l'art. 58. |
| **T-03** | **ACCEPTER (a, b, c, e, et d partiel)** | Précisions aux art. 3, 6, 18, 36, 37, 43 et 47. Le reste de la liste (d) est rejeté. | La réserve de l'art. 29 de la directive 2001/83, les CPP et l'indemnisation prévue par le règlement 536/2014, ainsi que la transposition de la directive 2013/59/Euratom, sont obligatoires. Les directives 2010/84 et 2011/62 modifient la directive 2001/83, déjà couverte ; la directive 2001/20 est abrogée ; l'art. 10 vise l'étiquetage et ne contrevient pas à la directive 2014/40. |
| **T-04** | **ACCEPTER (a, b) / RISQUE (c)** | Nouvel art. 19-1 (discipline et autorité compétente au sens de la directive 2005/36). Réécriture de l'art. 17. Micro-retouche de l'art. 16. | L'art. 16 DDHC impose une juridiction disciplinaire réellement instituée, et l'art. 56 de la directive 2005/36 impose une autorité compétente. La contradiction entre les art. 17 et 20 doit être levée. L'art. 16 n'est pas inconstitutionnel : il est seulement non opposable au législateur futur. |
| **T-05** | **ACCEPTER** | Réécriture de l'art. 52 (liste fermée). Sanctions ajoutées aux art. 10 et 26. Art. 46 réécrit. Autorité désignée à l'art. 34. | Exigence de légalité des délits (art. 8 DDHC). L'art. 94 de la directive 2001/83 interdit les avantages aux prescripteurs, ce qui constitue une violation UE en l'état actuel du texte. |
| **T-06** | **ACCEPTER** | Réécriture des art. 3, 9, 23 et 49. Nouvel art. 25-1 (autorités de l'État). Précision de l'art. 28. | Plusieurs failles : la responsabilité du fait des produits défectueux (directive 85/374) est écartée par le mot « exclusivement » ; l'obligation d'assurance et l'ONIAM sont abrogés ; le secret « absolu » ignore les dérogations légales ; aucune autorité compétente n'est désignée au titre des règlements 2022/2371 et SoHO ni pour l'évaluation HTA. |
| **T-07** | **ACCEPTER (a, b, e) / REJETER (d)** | Retouches des art. 27, 31, 40 et 50. | Le statut de la fonction publique hospitalière (loi 86-33) est hors CSP et doit être préservé pour les titulaires. Le domaine LFSS doit être respecté. Le CASF continue de s'appliquer à l'aide sociale. Rejet de (d) : l'art. 72-2 ne joue qu'en cas de transfert de compétences, or l'art. 53 n'institue qu'une faculté. La référence 2015-725 DC est inopérante. |
| **T-08** | **ACCEPTER (a, b, d) / RISQUE (c)** | Réécriture des art. 7 et 30. Précisions aux art. 13 et 14. Art. 15 complété (silence de l'administration). | Le contrôle de l'isolement et de la contention est exigé (CC 2021-912/913/914 QPC, après 2020-844 QPC). La phrase « 48 h sans procédure » expose à des mainlevées massives. Les art. 50 et 53 de la directive 2005/36 (moralité, langue) sont omis. Pour (c), la directive 2005/36 ne régit pas les diplômes de pays tiers (hors art. 3 § 3) : il n'y a pas de violation UE. |

---

## 2. Texte normatif prêt à insérer

### A. Articles réécrits ou complétés

**Article 3 — Secret médical et dossier médical numérique**

> I. Toute personne prise en charge par un professionnel, un établissement ou un service de santé a droit au respect de sa vie privée et au secret des informations la concernant. Ce secret ne peut être levé que dans les cas prévus par la loi. Il ne fait pas obstacle :
> - à l'échange d'informations entre professionnels de l'équipe de soins, sauf opposition du patient ;
> - aux déclarations obligatoires de maladies ;
> - aux signalements de sévices ou de privations ;
> - aux réquisitions judiciaires.
>
> Sa violation est punie conformément à l'article 226-13 du code pénal.
>
> II. Le patient dispose d'un accès numérique direct, gratuit et immédiat à l'intégralité de son dossier médical. Il peut le partager ou le transférer dans les conditions du règlement (UE) 2016/679 et du règlement (UE) 2025/327 relatif à l'espace européen des données de santé.
>
> III. L'hébergement de données de santé pour le compte de tiers est réservé aux hébergeurs certifiés selon un référentiel publié par l'Autorité nationale de sécurité sanitaire.

**Article 4 — Menaces sanitaires graves**

> I. La surveillance épidémiologique et la coordination face aux menaces transfrontières graves s'exercent conformément au règlement (UE) 2022/2371. Le ministre chargé de la santé est l'autorité nationale compétente et le point de contact au sens de ce règlement. Il arrête le plan national de prévention, de préparation et de réaction.
>
> II. Le Premier ministre ne peut prendre de mesures générales restreignant la liberté d'aller et venir, la liberté d'entreprendre ou la liberté de réunion que sur le fondement d'une loi qui les autorise expressément, pour une durée ne pouvant excéder trente jours. Sont notamment visés le confinement, la subordination de l'accès à des lieux à la présentation d'un document sanitaire et la fermeture d'établissements recevant du public. La prorogation de ces mesures ne peut être autorisée que par la loi. Elles sont strictement nécessaires, adaptées et proportionnées au risque sanitaire, et il y est mis fin sans délai lorsqu'elles ne sont plus nécessaires. Elles peuvent faire l'objet des référés prévus aux articles L. 521-1 et L. 521-2 du code de justice administrative.
>
> III. Une mesure individuelle de quarantaine ou d'isolement interdisant toute sortie plus de douze heures par jour ne peut être prolongée au-delà de quatorze jours sans autorisation du juge des libertés et de la détention.

**Article 6 — Substances d'origine humaine** (ajout d'un alinéa)

> Le prélèvement et la transplantation d'organes sont régis par la directive 2010/53/UE, dans les conditions du titre III du livre II de la première partie maintenu par l'article 59-1. L'Autorité nationale de sécurité sanitaire est l'autorité compétente au sens de ces actes et du règlement (UE) 2024/1938.

**Article 7 — Interruption volontaire de grossesse**

> La liberté garantie à la femme d'avoir recours à une interruption volontaire de grossesse, en vertu de l'article 34 de la Constitution, s'exerce jusqu'à la fin de la quatorzième semaine de grossesse. L'interruption de grossesse pour motif médical peut être pratiquée à tout moment dans les conditions prévues par les dispositions maintenues à l'article 59-1. La clause de conscience individuelle des professionnels de santé est respectée, sous réserve de l'obligation d'orienter sans délai la patiente.

**Article 9 — Responsabilité médicale**

> Hors le cas où leur responsabilité est encourue en raison d'un défaut d'un produit de santé, conformément aux articles 1245 et suivants du code civil, les professionnels et établissements de santé ne sont responsables des conséquences dommageables d'actes de prévention, de diagnostic ou de soins qu'en cas de faute. Les établissements sont responsables des dommages résultant d'infections nosocomiales, sauf s'ils rapportent la preuve d'une cause étrangère. L'aléa thérapeutique grave non fautif est indemnisé au titre de la solidarité nationale par l'Office national d'indemnisation des accidents médicaux, dans les conditions des articles L. 1142-1 à L. 1142-29 maintenus par l'article 59-1.

**Article 10** (ajout d'un alinéa)

> La méconnaissance de l'interdiction de vente aux mineurs est punie de 7 500 € d'amende. Elle est constatée par les officiers et agents de police judiciaire et par les agents mentionnés à l'article L. 511-3 du code de la consommation.

**Article 13** (ajout)

> L'examen national de compétences cliniques est organisé conjointement par les ministres chargés de l'enseignement supérieur et de la santé. L'accréditation des formations tient compte de la capacité d'accueil en stages cliniques.

**Article 14 — Reconnaissance automatique des diplômes européens**

> Conformément aux articles 21, 50, 51 et 53 de la directive 2005/36/CE, les titres de formation mentionnés à son article 21 bénéficient de la reconnaissance automatique. L'autorité mentionnée à l'article 19-1 statue dans un délai de quinze jours suivant la réception d'un dossier complet. Ce dossier comprend, le cas échéant, l'attestation de conformité et le justificatif de l'honorabilité professionnelle. La vérification de la maîtrise de la langue française intervient après la reconnaissance et reste proportionnée.

**Article 15** (ajout)

> Le silence gardé pendant soixante jours après la réussite aux épreuves vaut décision d'acceptation.

**Article 16** (dernière phrase remplacée)

> Aucune mesure de régulation de l'installation ou de déconventionnement géographique ne peut être instituée par voie réglementaire ou conventionnelle.

**Article 17 — Accès direct aux paramédicaux**

> Les infirmiers en pratique avancée, pharmaciens, sages-femmes, masseurs-kinésithérapeutes, opticiens et orthoptistes peuvent recevoir directement les patients pour les soins courants, renouvellements d'ordonnances chroniques, vaccinations et bilans visuels relevant de leur champ de compétence. Par dérogation à l'article 20, ils peuvent prescrire ou administrer les seuls produits et actes figurant sur une liste fixée par profession par décret, après avis de l'Autorité nationale de sécurité sanitaire.

**Article 18** (ajout)

> … certifiés selon le règlement (UE) 2017/745 et conformes au règlement (UE) 2024/1689 sur l'intelligence artificielle, sous la responsabilité du praticien qui les utilise.

**Article 20** (fin de l'article)

> … toute usurpation de titre étant punie par l'article 433-17 du code pénal.

**Article 23 — Assurance obligatoire**

> Tout professionnel libéral et tout établissement ou service de santé est tenu de souscrire une assurance de responsabilité civile professionnelle auprès de l'assureur de son choix, agréé dans un État membre de l'Union européenne. Le défaut d'assurance est puni de 45 000 € d'amende.

**Article 26** (ajout)

> La fausse déclaration ou l'exploitation non conforme aux normes déclarées est passible d'une amende administrative d'un montant maximal de 150 000 €, prononcée par l'Autorité nationale de sécurité sanitaire, sans préjudice de la suspension prévue à l'article 34 et de l'article 441-6 du code pénal.

**Article 27** (fin de l'article)

> … pouvant recruter des agents contractuels et les rémunérer au mérite. Les fonctionnaires régis par la loi n° 86-33 du 9 janvier 1986 conservent leur statut.

**Article 28** (ajout)

> Le préfet de département arrête le tableau de la permanence des soins à partir des engagements volontaires. À défaut de couverture, il fait usage du pouvoir de réquisition prévu au 4° de l'article L. 2215-1 du code général des collectivités territoriales.

**Article 30 — Soins psychiatriques sans consentement**

> I. Les conditions d'admission en soins sans consentement à la demande d'un tiers, en cas de péril imminent ou sur décision du représentant de l'État sont régies par les dispositions maintenues à l'article 59-1. Il en va de même pour les mineurs, les programmes de soins et les unités pour malades difficiles.
>
> II. Le juge des libertés et de la détention est saisi dans les quarante-huit heures de l'admission. Il statue après débat contradictoire, avec l'assistance obligatoire d'un avocat, au plus tard le huitième jour. À défaut, la mainlevée est acquise.
>
> III. Le maintien de l'isolement au-delà de quarante-huit heures, ou de la contention au-delà de vingt-quatre heures, est soumis au contrôle du même juge.

**Article 31** (ajout)

> … sans préjudice de l'habilitation à l'aide sociale et de la tarification des soins prévues par le code de l'action sociale et des familles pour les établissements sollicitant un financement public.

**Article 34** (ajout)

> La suspension est prononcée par l'Autorité nationale de sécurité sanitaire ou, en cas d'urgence, par le préfet de département.

**Article 36** (ajout)

> … sans préjudice de la faculté, prévue aux articles 29 et 31 de la directive 2001/83/CE, d'invoquer un risque potentiel grave pour la santé publique.

**Article 37** (dernière phrase)

> … une autorisation d'accès précoce délivrée en trente jours par l'Autorité nationale de sécurité sanitaire, dans les conditions de l'article 5 de la directive 2001/83/CE et de l'article 83 du règlement (CE) n° 726/2004. Elle s'applique sans préjudice des règlements (CE) n° 141/2000 et n° 1394/2007.

**Article 40**

> Les prix des médicaments ne figurant pas sur la liste des spécialités remboursables sont libres. Les prix des médicaments remboursés sont fixés par convention publiée.

La disposition « sans clause de sauvegarde rétroactive » est supprimée : elle relève de la LFSS.

**Article 43** (seconde phrase remplacée)

> La partie II de l'évaluation est assurée par un comité de protection des personnes dans les délais du règlement. L'assurance et l'indemnisation des participants sont régies par les dispositions maintenues à l'article 59-1, lesquelles régissent également les recherches ne portant pas sur un médicament.

**Article 46 — Avantages consentis aux professionnels de santé**

> Conformément à l'article 94 de la directive 2001/83/CE, il est interdit aux entreprises produisant ou commercialisant des produits de santé d'offrir des avantages en espèces ou en nature aux professionnels habilités à prescrire ou à délivrer ces produits. Sont toutefois permises, sans autorisation préalable :
> - la rémunération proportionnée d'activités de recherche ou d'expertise ;
> - l'hospitalité de niveau raisonnable lors de manifestations scientifiques.
>
> Ces conventions et avantages sont déclarés dans la base publique de transparence en données ouvertes. La méconnaissance de l'interdiction est punie de 75 000 € d'amende, sans préjudice des articles 433-1 et 445-1 du code pénal.

**Article 47 — Radioprotection**

> Les expositions médicales aux rayonnements ionisants sont régies par les dispositions nationales transposant la directive 2013/59/Euratom, maintenues par l'article 59-1, sans exigence nationale supplémentaire. L'Autorité de sûreté nucléaire et de radioprotection est l'autorité compétente.

**Article 49** (ajout)

> L'Autorité est l'autorité compétente au titre :
> - du règlement (UE) 2024/1938 ;
> - de la directive 2010/53/UE ;
> - de l'évaluation des technologies de santé au sens du règlement (UE) 2021/2282 ;
> - de l'évaluation préalable au remboursement.
>
> Elle dispose d'inspecteurs habilités à constater les infractions au présent code.

**Article 50** (ajout)

> … sous réserve des dispositions relevant des lois de financement de la sécurité sociale.

**Article 52 — Infractions maintenues** (liste fermée)

> Les délits sanctionnant des manquements déclaratifs ou administratifs prévus par le code abrogé sont supprimés. Seules demeurent, outre les infractions du code pénal, les incriminations suivantes, dans leur rédaction en vigueur à la veille de l'entrée en vigueur du présent code :
> 1° l'exercice illégal des professions de médecin, chirurgien-dentiste, sage-femme, pharmacien et biologiste ;
> 2° les infractions relatives aux médicaments et produits de santé falsifiés ou non autorisés ;
> 3° les infractions relatives aux substances vénéneuses et stupéfiantes ;
> 4° les infractions relatives à la recherche impliquant la personne humaine, à la bioéthique et aux éléments et produits du corps humain ;
> 5° les infractions prévues aux articles 10, 23, 26 et 46 du présent code.
>
> La liste des articles correspondants figure en annexe.

**Article 54**

> Les fonds de commerce d'officine acquis à titre onéreux avant la promulgation du présent code peuvent faire l'objet d'un amortissement exceptionnel déductible sur cinq ans.

La rédaction initiale, simple injonction au législateur, est remplacée par une mesure directe. Son coût sera à constater en loi de finances.

**Article 58** (ajout)

> Les agences régionales de santé exercent leurs compétences jusqu'à la date de leur dissolution, fixée par ce décret au plus tard dix-huit mois après l'entrée en vigueur du présent code.

**Article 59 — Abrogation**

> Sous réserve de l'article 59-1, la partie législative du code de la santé publique est abrogée. Les dispositions réglementaires prises pour son application demeurent en vigueur, en tant qu'elles ne sont pas contraires au présent code, jusqu'à leur abrogation expresse par décret.

**Article 60** (ajout)

> Les dispositions relatives aux agences régionales de santé entrent en vigueur à la date fixée à l'article 58.

### B.
