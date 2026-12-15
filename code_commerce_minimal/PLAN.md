# Code de commerce minimal — plan arrêté avant rédaction (V1.0, 2026-12-13)

Méthode (identique au Code de la consommation minimal V1.3 et au Code du travail minimal V3.2) :
toutes les obligations du droit de l'Union et les garanties constitutionnelles et conventionnelles ;
au-delà, choix national de laisser au contrat, aux statuts et au droit commun tout ce que ni l'Union,
ni la Constitution, ni un traité n'imposent ; chaque faculté d'allègement est exercée, aucune faculté
de durcissement ne l'est. Les allègements sont présentés comme des **choix nationaux** (jamais comme
une conséquence de la transposition : clauses de non-régression).

Inventaire de départ : 7 246 articles en vigueur (L, R, D, A), 997 809 mots. Cible : **151 articles**.
Analyses de l'Union : `analyse_ue/*.json` (obligations, options, articles sans objet, ancres vérifiées).

Natures : `ORDRE_PUBLIC_UE`, `ORDRE_PUBLIC_CONSTITUTION`, `ORDRE_PUBLIC_INTERNATIONAL` (traité),
`ORDRE_PUBLIC_MINIMAL` (règle nationale minimale nécessaire au fonctionnement du code), `SUPPLETIF`.

## Choix nationaux arrêtés (s'imposent aux rédacteurs)

| Domaine | Choix |
|---|---|
| Registre | Registre unique et électronique des entreprises, tenu par l'Institut national de la propriété industrielle (« le teneur du registre ») ; contrôle préventif des statuts par le seul teneur du registre (pas de notaire) ; constitution en ligne en 5 jours ouvrables (10 au plus dans les autres cas) ; dépôt des modifications en 15 jours ouvrables ; frais limités au coût administratif. |
| Entrepreneurs individuels | Immatriculation facultative au titre du présent code (sans préjudice des législations fiscale et sociale). Plus d'obligations comptables commerciales propres (le droit fiscal suffit). |
| Contrats entre entreprises | Liberté contractuelle ; abrogation des pratiques restrictives (déséquilibre significatif, rupture brutale, avantage sans contrepartie, revente à perte, seuil de revente à perte, conventions annuelles écrites, communication des CGV, encadrement des promotions) ; l'article 1171 du code civil ne s'applique pas aux contrats entre entreprises ; seules exceptions : chaîne agroalimentaire (dir. 2019/633) et plateformes (règl. 2019/1150). |
| Délais de paiement | Plancher de la directive 2011/7 : 60 jours au plus sauf stipulation expresse non manifestement abusive ; 30 jours à défaut de délai convenu ; intérêts BCE + 8 points ; indemnité forfaitaire de 40 € ; pas d'amende administrative. Pouvoirs adjudicateurs : renvoi au code de la commande publique. |
| Agents commerciaux | Système de l'**indemnité** (art. 17 § 2 dir. 86/653 : au plus une année de rémunération moyenne), exclusion des agents dont l'activité est accessoire (art. 2 § 2), préavis légal minimal (1, 2, 3 mois), non-concurrence 2 ans au plus. |
| Secret des affaires | Plancher de la directive 2016/943 ; prescription de 5 ans. |
| Agroalimentaire | Listes noire et grise de la directive 2019/633, par tranches de chiffre d'affaires ; autorité d'application : l'autorité administrative chargée de la concurrence et de la consommation ; aucune pratique interdite supplémentaire. |
| Effets de commerce | Loi uniforme de Genève (convention du 7 juin 1930) rendue applicable par renvoi (obligation conventionnelle). |
| Sûretés, fonds de commerce, bail | Droit commun du code civil ; suppression des sûretés commerciales spéciales, du formalisme de vente du fonds et du statut des baux commerciaux, avec clause de sauvegarde pour les situations en cours (art. 150). |
| Ventes et équipement commercial | Soldes, liquidations, ventes au déballage, ventes volontaires aux enchères, équipement commercial (CDAC), marchés d'intérêt national : aucune autorisation ni déclaration spéciale (dir. 2006/123 art. 9 à 16 comme cadre). |
| Formes de sociétés | SA, SCA, SAS, SARL (y compris unipersonnelles), SNC, SCS, SE, GIE, GEIE. SARL et SAS : régime commun des « sociétés fermées », liberté statutaire, pas de capital minimum. SA : capital minimum 25 000 € et régime de la directive 2017/1132. Seules la SA, la SCA et la SE peuvent faire admettre leurs titres sur un marché réglementé. |
| Capital (SA) | Perte de la moitié du capital : convocation de l'assemblée dans les 4 mois pour délibérer, sans obligation de reconstitution ni dissolution ; distributions : test de l'art. 56 ; actions propres : autorisation d'assemblée de 5 ans, plafond 10 % (si option) ; assistance financière permise dans les conditions de l'art. 64. Sociétés fermées : distributions libres sous réserve du droit commun (fraude). |
| Opérations transfrontalières | Majorité des deux tiers des voix ; certificat préalable délivré par le teneur du registre ; délais minimaux de la directive. Fusions et scissions internes : régime de la directive pour les SA, simplifications exercées, applicable par renvoi aux autres sociétés. |
| Dirigeants | Responsabilité pour faute ; déchéance (interdiction de gérer) prononcée par le juge et reconnaissance des déchéances des autres États membres ; abrogation des infractions pénales spéciales du droit des sociétés (abus de biens sociaux, etc.) au profit du droit pénal commun (risque signalé). |
| Sociétés cotées | Convocation 21 jours (14 sur autorisation) ; seuil de 5 % pour l'inscription de points ; date d'enregistrement au 2e jour ouvré ; vote consultatif sur la politique de rémunération ; discussion à la place du vote sur le rapport pour les PME cotées ; transactions avec des parties liées approuvées par le conseil (seuil 10 % du bilan consolidé), sans rapport spécial ni vote de l'assemblée ; sanctions civiles et administratives seulement ; représentation équilibrée : suspension de l'art. 12 dir. 2022/2381 si ses conditions sont remplies, à défaut 33 % de l'ensemble des administrateurs. |
| Comptes | Seuils maximaux : micro 450 k€ / 900 k€ / 10 ; petite 7,5 M€ / 15 M€ / 50 ; moyenne 25 M€ / 50 M€ / 250 ; toutes les exemptions (micro, petites, moyennes, groupes moyens, filiales garanties) ; publication unique dans les 12 mois. |
| Audit | Obligatoire pour les seules EIP, moyennes et grandes entreprises ; autorité unique : Haute autorité de l'audit ; mandat librement fixé (1 an au moins) ; pas de co-commissariat obligatoire ; rotation EIP portée à 20/24 ans ; pas de services interdits ni de règles nationales supplémentaires. |
| Durabilité | Omnibus I : entreprises dépassant à la fois 1 000 salariés et 450 M€ ; assurance limitée ; plafond de la chaîne de valeur ; exemptions maximales. |
| Vigilance | Directive 2024/1760 modifiée : plus de 5 000 salariés et 1,5 Md€ ; autorité de contrôle indépendante existante (AMF, ACPR pour le secteur financier) ; responsabilité civile de droit commun ; la loi de 2017 est alignée sur la directive (art. 1 § 2 modifié). |
| Concurrence | Droit national aligné sur les articles 101 et 102 TFUE ; Autorité de la concurrence (dir. 2019/1) ; contrôle national des concentrations supprimé (risque signalé) ; abus de dépendance économique, prix abusivement bas, droits exclusifs outre-mer : supprimés. |
| Insolvabilité | Deux procédures, sous les noms inscrits à l'annexe A du règlement 2015/848 (rédaction 2025/2073) pour conserver la reconnaissance automatique : **sauvegarde** (cadre de restructuration préventive de la dir. 2019/1023, ouvert au débiteur dont l'insolvabilité est probable), dénommée **redressement judiciaire** lorsque le débiteur est en cessation des paiements (mêmes règles, praticien désigné pour surveiller la gestion), et **liquidation judiciaire** (dir. 2026/799) ; la sauvegarde accélérée est absorbée par la sauvegarde ; conciliation et mandat ad hoc remplacés par la liberté de négocier ; obligation des dirigeants de demander le redressement ou la liquidation dans les trois mois de la cessation des paiements (dir. 2026/799, à compter du 22 janvier 2029) ; actions révocatoires prescrites par trois ans au plus ; cession aux proches du débiteur permise (art. 35 dir. 2026/799) ; majorité des deux tiers par classe ; priorité absolue (art. 11 § 2) ; remise de dettes à la clôture et en tout cas dans les 3 ans ; responsabilité pour insuffisance d'actif limitée à la faute de gestion caractérisée, simple négligence exclue ; banqueroute et faillite personnelle supprimées (droit pénal commun ; interdiction de gérer conservée) ; praticiens : liste ouverte, qualification et supervision, sans monopole. |
| Organisation | Tribunaux des activités économiques, greffes, chambres de commerce et d'industrie : renvoi au code de l'organisation judiciaire et aux lois d'organisation (hors du présent code). Commerce des métaux précieux : supprimé. |

## Table des articles

### Livre I — Dispositions générales (1 à 6)
1. Objet ; liberté du commerce et de l'industrie ; liberté contractuelle — CONSTITUTION
2. Définitions (entreprise, entrepreneur, société, société cotée, EIP, teneur du registre, jour ouvrable ; catégories renvoyées à l'art. 76) — UE
3. Dispositions impératives et supplétives — MINIMAL
4. Formalités électroniques et langue (2017/1132 art. 13 à 13 bis, 16, 21 ; 2019/1151 ; 2025/25) — UE
5. Juridictions et arbitrage (renvoi au code de l'organisation judiciaire ; clause compromissoire libre entre entreprises) — MINIMAL
6. Autorités compétentes (tableau unique des autorités désignées par le code) — UE

### Livre II — Activité commerciale et contrats entre entreprises (7 à 34)
Titre I — Registre et publicité
7. Registre des entreprises ; interconnexion (2017/1132 art. 16 à 22, 2025/25)
8. Constitution en ligne des sociétés (art. 13 bis à 13 nonies)
9. Actes et informations publiés ; délais ; opposabilité (art. 14, 15, 16)
10. Contrôle préventif et vérifications du teneur du registre (art. 10 nouveau, 13 nonies, 16 bis)
11. Succursales (art. 28 bis à 43)
12. Certificat de société de l'Union, procuration numérique, informations sur les groupes (2025/25)
13. Mentions obligatoires sur les papiers et sites ; frais (art. 19, 26)
14. Entrepreneurs individuels et nom commercial — MINIMAL
Titre II — Contrats entre entreprises
15. Liberté contractuelle entre entreprises — MINIMAL
16. Délais de paiement (2011/7 art. 3 et 4)
17. Intérêts de retard et indemnité de recouvrement (art. 2, 5, 6)
18. Clauses et pratiques manifestement abusives ; actions des organisations représentatives (art. 7)
19. Réserve de propriété ; recouvrement des créances incontestées (art. 9 et 10)
20. Agents commerciaux — définition et champ (86/653 art. 1 et 2)
21. Agents commerciaux — obligations des parties (art. 3 à 5)
22. Agents commerciaux — rémunération et commissions (art. 6 à 12)
23. Agents commerciaux — écrit, durée et préavis (art. 13 à 16)
24. Agents commerciaux — indemnité de fin de contrat et non-concurrence (art. 17 à 20)
25. Secret des affaires — définition ; obtention, utilisation et divulgation licites et illicites (2016/943 art. 1 à 5)
26. Secret des affaires — mesures, dommages et intérêts, prescription (art. 6 à 8, 10 à 15)
27. Secret des affaires — confidentialité au cours des procédures (art. 9)
28. Chaîne agroalimentaire — champ et pratiques interdites (2019/633 art. 1 à 3)
29. Chaîne agroalimentaire — autorité, plaintes, pouvoirs, sanctions (art. 4 à 8)
30. Services d'intermédiation en ligne (règl. 2019/1150 art. 14 et 15)
Titre III — Instruments, garanties et activités libres
31. Lettre de change et billet à ordre — INTERNATIONAL
32. Sûretés — MINIMAL
33. Fonds de commerce et baux — MINIMAL
34. Ventes et activités commerciales libres — MINIMAL (dir. 2006/123)

### Livre III — Sociétés (35 à 74)
Titre I — Dispositions communes
35. Formes de sociétés
36. Statuts ; liberté statutaire ; indications obligatoires (2017/1132 art. 3 et 4)
37. Personnalité morale ; actes antérieurs à l'immatriculation (art. 7)
38. Pouvoirs des représentants ; opposabilité (art. 9)
39. Nullité des sociétés (art. 10 à 12)
40. Dirigeants : déchéance et reconnaissance (art. 13 decies) ; responsabilité
41. Décisions collectives et assemblées (participation à distance)
42. Résultat et distributions (sociétés fermées)
43. Dissolution et liquidation amiable
44. Fusions et scissions internes (art. 87 à 117, 135 à 160)
45. Opérations transfrontalières — règles communes (transformations, fusions, scissions)
46. Opérations transfrontalières — contrôle de légalité, certificat, immatriculation, effets
47. Transformation interne
Titre II — Société anonyme et société en commandite par actions
48. Constitution ; capital minimum ; libération (art. 44 à 48)
49. Apports en nature ; acquisitions auprès des fondateurs (art. 49 à 55)
50. Distributions et acomptes (art. 56 et 57)
51. Perte grave du capital (art. 58)
52. Actions propres et assistance financière (art. 59 à 67)
53. Augmentation du capital ; droit préférentiel (art. 68 à 72)
54. Réduction du capital ; protection des créanciers ; actions rachetables (art. 73 à 84)
55. Égalité de traitement ; catégories d'actions (art. 85)
56. Organes de la SA ; SCA
57. Société européenne (règl. 2157/2001)
58. Actions à votes multiples (dir. 2024/2810)
Titre III — Sociétés cotées
59. Champ (2007/36 art. 1)
60. Assemblées des sociétés cotées (art. 5 à 14)
61. Identification des actionnaires et intermédiaires (art. 3 bis à 3 sexies)
62. Investisseurs institutionnels, gestionnaires d'actifs, conseillers en vote (art. 3 septies à 3 duodecies)
63. Rémunération des dirigeants (art. 9 bis et 9 ter)
64. Transactions avec des parties liées (art. 9 quater)
65. Représentation équilibrée des femmes et des hommes (dir. 2022/2381)
66. Franchissements de seuils (dir. 2004/109 art. 9 à 16)
67. Offres publiques : neutralité, restrictions, retrait obligatoire (dir. 2004/25)
68. Sanctions (art. 14 ter)
Titre IV — Sociétés fermées et sociétés de personnes
69. SARL et SAS : régime commun des sociétés fermées
70. Société unipersonnelle (dir. 2009/102)
71. SNC et SCS
72. GIE et GEIE (règl. 2137/85)
Titre V — Sanctions
73. Injonctions et sanctions administratives (2017/1132 art. 28 ; 2013/34 art. 51)
74. Responsabilité des dirigeants ; infractions pénales spéciales supprimées

### Livre IV — Comptes, contrôle légal, durabilité et vigilance (75 à 106)
Titre I — Comptes
75. Champ (2013/34 art. 1, annexes I et II)
76. Catégories d'entreprises et de groupes (art. 3 ; dir. 2023/2775)
77. Principes généraux et présentation (art. 4, 6, 9 à 13)
78. Évaluation (art. 6 à 8, 12)
79. Annexe (art. 15 à 18)
80. Rapport de gestion (art. 19)
81. Déclaration sur le gouvernement d'entreprise (art. 20)
82. Micro-entreprises (art. 36)
83. Petites et moyennes entreprises : exemptions (art. 14, 16, 31, 34)
84. Comptes consolidés et exemptions (art. 21 à 29, 37, 39)
85. Publication (art. 30 à 33)
86. Contrôle légal obligatoire (art. 34 et 35)
87. Paiements aux gouvernements (art. 41 à 48)
88. Déclaration publique pays par pays (art. 48 bis à 48 decies)
89. Responsabilité des organes ; sanctions (art. 33 et 51)
Titre II — Information en matière de durabilité
90. Champ et calendrier (Omnibus I)
91. Contenu, normes, chaîne de valeur, exemptions
92. Groupes et entreprises de pays tiers (art. 40 bis)
93. Assurance de l'information en matière de durabilité
Titre III — Contrôle légal des comptes
94. Agrément des contrôleurs et cabinets (2006/43 art. 3 à 14)
95. Registre public (art. 15 à 20)
96. Déontologie, indépendance, secret, honoraires (art. 21 à 25)
97. Désignation, mission, révocation (art. 37 et 38)
98. Normes et rapport d'audit (art. 26 à 28)
99. Entités d'intérêt public : comité d'audit ; choix au titre du règlement 537/2014
100. Assurance qualité, enquêtes et sanctions (art. 29 à 30 septies)
101. Haute autorité de l'audit ; coopération ; contrôleurs de pays tiers (art. 32 à 36, 44 à 47)
Titre IV — Vigilance
102. Champ et calendrier (dir. 2024/1760 modifiée)
103. Devoir de vigilance : intégration, recensement, prévention, cessation
104. Dialogue, mécanisme de plainte, suivi, communication ; plan de transition
105. Autorité de contrôle et sanctions
106. Responsabilité civile ; articulation avec la loi du 27 mars 2017

### Livre V — Concurrence (107 à 118)
107. Liberté des prix — MINIMAL
108. Ententes (art. 101 TFUE ; règl. 1/2003 art. 3)
109. Abus de position dominante (art. 102 TFUE)
110. Autorité de la concurrence : indépendance et moyens (dir. 2019/1 art. 4 et 5)
111. Pouvoirs d'enquête (art. 6 à 9)
112. Décisions, mesures provisoires, engagements (art. 10 à 12)
113. Amendes et astreintes (art. 13 à 16)
114. Clémence (art. 17 à 23)
115. Coopération, assistance mutuelle, prescription (art. 24 à 32)
116. Actions en dommages et intérêts : principes et communication des preuves (dir. 2014/104 art. 1 à 8)
117. Actions en dommages et intérêts : effets des décisions, prescription, solidarité, répercussion, règlement consensuel (art. 9 à 19)
118. Régimes nationaux supprimés (concentrations, dépendance économique, prix abusivement bas) — MINIMAL

### Livre VI — Difficultés des entreprises (119 à 145)
Titre I — Dispositions générales
119. Champ et définitions
120. Juridictions ; communication électronique (2019/1023 art. 25 et 28 ; règl. 2015/848)
121. Praticiens de l'insolvabilité (art. 26 et 27)
122. Outils d'alerte précoce (art. 3)
123. Obligation de demander l'ouverture ; devoirs des dirigeants (dir. 2026/799 ; 2019/1023 art. 19)
124. Contrats en cours et clauses de résiliation (2019/1023 art. 7)
Titre II — Sauvegarde et redressement judiciaire (restructuration)
125. Accès et ouverture (sauvegarde ; redressement judiciaire en cas de cessation des paiements) ; maintien du débiteur (art. 4 et 5)
126. Suspension des poursuites individuelles (art. 6 et 7)
127. Plan : contenu et classes (art. 8 et 9)
128. Vote et majorités (art. 9)
129. Homologation ; meilleur intérêt des créanciers ; application forcée interclasses (art. 10 et 11)
130. Détenteurs de participations ; travailleurs (art. 12 et 13)
131. Évaluation, effets, recours (art. 14 à 16)
132. Financements nouveaux et intermédiaires (art. 17 et 18)
Titre III — Liquidation
133. Ouverture et effets
134. Créances : déclaration, information des créanciers, vérification
135. Réalisation des actifs et cession de l'entreprise
136. Cession prénégociée (dir. 2026/799)
137. Actions révocatoires (dir. 2026/799)
138. Localisation des actifs (dir. 2026/799)
139. Comité des créanciers (dir. 2026/799)
140. Répartition et ordre des paiements
141. Clôture
Titre IV — Remise de dettes, responsabilités, procédures transfrontalières
142. Remise de dettes des entrepreneurs (2019/1023 art. 20 à 24)
143. Responsabilité des dirigeants
144. Interdiction de gérer
145. Procédures d'insolvabilité transfrontalières (règl. 2015/848)

### Livre VII — Interprétation, articulation avec le droit commun et dispositions finales (146 à 151)
146. Interprétation (interprétation conforme, interprétation stricte, facultés de durcissement réputées non exercées, renvois, non-régression)
147. Articulation avec le droit commun et la jurisprudence (pas d'obligation, de devoir ou de préjudice présumé sans texte)
148. Conséquences civiles des manquements (liste fermée)
149. Outre-mer
150. Abrogation et clause de sauvegarde
151. Entrée en vigueur et dates d'application différées
