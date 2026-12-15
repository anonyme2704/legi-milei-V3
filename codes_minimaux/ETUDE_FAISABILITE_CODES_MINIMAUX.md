# Codes minimaux : la méthode du Code du travail peut-elle s'appliquer à d'autres codes ?

*Étude de faisabilité — 12 décembre 2026. Données : snapshot LEGI DILA (68 codes, 159 121 articles en vigueur), audits IG2, linter et classification V3 du projet, base CELLAR de l'Union (1 305 directives en vigueur, 9 985 mesures françaises de transposition déclarées). Scripts : `scripts/fetch_nim_france.py`, `scripts/audit_codes_minimaux.py`, `scripts/build_etude_codes_minimaux.py`.*

## 1. Réponse courte

**Oui pour une quinzaine de codes, et plusieurs s'y prêtent mieux que le Code du travail** : moins de conventions internationales à respecter, et un socle européen souvent d'harmonisation maximale, qui interdit déjà la surtransposition. Ce sont les codes qui imposent des règles aux entreprises et aux particuliers dans un domaine largement encadré par l'Union : consommation, commerce, assurances, commande publique, énergie, communications électroniques, monétaire et financier, et, pour un gain maximal, construction et urbanisme. Ces 23 codes « économiques » portent **60 % de toutes les contraintes pesant sur les personnes privées** dans les 68 codes.

**Non, ou avec une autre méthode,** pour les codes régaliens (pénal, procédure, justice, défense) et administratifs (collectivités, fonction publique, domaine) : leurs règles s'adressent surtout à l'État et protègent souvent les libertés au lieu de les restreindre. Les codes fiscaux et sociaux sont un cas intermédiaire : le socle européen y est étroit et les choix restants relèvent de la politique budgétaire ou sociale, pas de la simplification.

**Premier candidat recommandé : le Code de la consommation.** Son socle européen a une ampleur comparable à celle du Code du travail (× 0,8). Il est déjà en grande partie d'harmonisation maximale, et le projet l'a déjà classé section par section. **Viennent ensuite le Code de commerce** (gain élevé, ampleur × 1,2) puis, pour un gain maximal sur un socle européen très étroit, **construction et urbanisme** (× 0,2 à 0,3). Détails ci-dessous.

## 2. Ce que le Code du travail nous a appris

Ces leçons conditionnent la réussite sur les autres codes.

1. **Le socle européen ne se lit pas dans le code actuel.** Le Code du travail ne cite que **2 des 29 directives** qui forment réellement son socle (7 %). Les mesures de transposition déclarées par la France à la Commission en ajoutent 10 (41 % au total). Le répertoire officiel de l'UE classe 102 directives dans le domaine « politique sociale », soit 3,5 fois trop. **Aucune source automatique ne suffit** : le socle doit être établi à la main, domaine par domaine, en partant de ces trois sources.
2. **Rédiger d'abord et vérifier ensuite ne marche pas.** La V1 du Code du travail, rédigée de mémoire, ne satisfaisait que **52 des 167 exigences** européennes ; la V2, construite à partir de la matrice, les satisfait toutes. Pour les autres codes, l'ordre doit être inversé : **matrice d'exigences ancrée dans les textes officiels d'abord, rédaction ensuite.**
3. **Les obligations européennes se cachent dans les détails :** délais, motivation écrite, voies de recours, renversement de la charge de la preuve, sanctions pénales imposées (directive 2009/52). Des directives « transversales » touchent presque tous les codes : non-discrimination, lanceurs d'alerte, RGPD, règlement IA, services (2006/123), proportionnalité des réglementations professionnelles (2018/958).
4. **Les contraintes non européennes décident souvent :** conventions OIT et Charte sociale pour le travail. Pour les autres codes, ce seront la Charte de l'environnement et la convention d'Aarhus, la convention de Berne et l'accord ADPIC, les conventions maritimes et aériennes, le Préambule de 1946. Chaque code a besoin de son registre des risques (annexe D du Code du travail).
5. **Les facultés laissées aux États membres sont un gisement de liberté :** 32 ont été exploitées pour le travail. Elles se repèrent systématiquement dans les textes (« les États membres peuvent… »). Certaines directives jouent même en faveur de l'allègement : la directive « services » (2006/123) et la directive 2018/958 sur le contrôle de proportionnalité des réglementations professionnelles.

## 3. Classement des 68 codes

**Score de priorité** = poids des contraintes pesant sur les personnes privées (obligations, interdictions et autorisations préalables mesurées par l'audit IG2, en échelle logarithmique) × adéquation de la méthode selon la famille du code. Facteurs d'adéquation : économique 1,0 ; fiscal 0,6 ; social 0,5 ; administratif 0,3 ; régalien 0,1. Le classement complet des 68 codes figure dans `codes_minimaux/profil_68_codes.json`.

Colonnes « directives » :
- **noyau** : directives en vigueur dont les mesures françaises de transposition portent principalement sur ce code, ou que le code cite et qui relèvent de son domaine. Indicateur d'**ampleur**, pas liste exacte : pour le travail, le noyau (32 directives, 466 articles normatifs) a la bonne taille (le socle réel compte 29 directives et 475 articles normatifs), mais seulement 10 directives en commun.
- **domaine** : directives en vigueur du domaine dans le répertoire de l'UE. C'est un majorant grossier : il inclut beaucoup de directives techniques de la Commission.

| Rang | Code | Famille | Articles | Contraintes privées | Autorisations préalables | Directives (noyau) | Directives (domaine) | V3 : facultatif + à supprimer | Score |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Code rural et de la pêche maritime | économique | 9 736 | 1 591 | 85 | 10 | 272 | — | 100,0 |
| 2 | Code de la construction et de l'habitation | économique | 4 063 | 1 135 | 101 | 3 | — | 92 % | 95,4 |
| 3 | Code de l'environnement | économique | 7 232 | 1 051 | 360 | 75 | 215 | 78 % | 94,4 |
| 4 | Code des transports | économique | 9 178 | 1 019 | 129 | 22 | 146 | — | 94,0 |
| 5 | Code de commerce | économique | 7 246 | 1 011 | 91 | 13 | 37 | 91 % | 93,9 |
| 6 | Code monétaire et financier | économique | 5 171 | 852 | 58 | 30 | 108 | — | 91,5 |
| 7 | Code des assurances | économique | 2 370 | 815 | 17 | 10 | 93 | — | 90,9 |
| 8 | Code de l'énergie | économique | 3 219 | 391 | 21 | 10 | 19 | — | 81,0 |
| 9 | Code du sport | économique | 1 905 | 253 | 28 | 1 | — | — | 75,1 |
| 10 | Code de la route | économique | 1 141 | 250 | 25 | 13 | 80 | — | 74,9 |
| 11 | Code du cinéma et de l'image animée | économique | 2 057 | 210 | 64 | 1 | 7 | — | 72,6 |
| 12 | Code de l'urbanisme | économique | 2 450 | 207 | 312 | 7 | — | 89 % | 72,4 |
| 13 | Code de la consommation | économique | 1 928 | 179 | 1 | 19 | 69 | 75 % | 70,4 |
| 14 | Code des postes et des communications électroniques | économique | 733 | 175 | 11 | 4 | 41 | — | 70,1 |
| 15 | Code de la propriété intellectuelle | économique | 1 891 | 156 | 29 | 10 | 22 | — | 68,6 |
| 16 | Code forestier (nouveau) | économique | 1 367 | 124 | 11 | 3 | — | — | 65,5 |
| 17 | Code de la commande publique | économique | 1 790 | 110 | 3 | 5 | 12 | 73 % | 63,9 |
| 18 | Code du tourisme | économique | 641 | 104 | 9 | 1 | — | — | 63,1 |
| 19 | Code de la mutualité | économique | 532 | 74 | 8 | 1 | — | — | 58,6 |
| 20 | Code général des impôts | fiscal | 2 030 | 729 | 39 | 21 | 81 | 84 % | 53,6 |
| 21 | Code de l'artisanat | économique | 392 | 46 | 4 | 1 | — | — | 52,2 |
| 22 | Code général des impôts, annexe III | fiscal | 1 114 | 462 | 23 | 4 | — | — | 49,9 |
| 23 | Code minier (nouveau) | économique | 569 | 36 | 12 | 1 | — | — | 49,0 |
| 24 | Code de la santé publique | social | 13 551 | 1 044 | 187 | 33 | 31 | — | 47,1 |
| 25 | Code du travail | social | 11 479 | 736 | 85 | 32 | 102 | — | 44,8 |

Rangs 26 à 68 : Code de la sécurité sociale, action sociale, annexes du CGI, douanes, puis les codes administratifs (CGCT 33e, éducation 34e…) et régaliens (sécurité intérieure 48e, défense 49e, Code civil 50e, Code pénal 51e, CESEDA 52e…).

## 4. Taille du socle européen des codes candidats

Pour chaque code, les directives du « noyau » ont été téléchargées depuis CELLAR (textes officiels français). On compte les **articles normatifs** (tous les articles sauf les dispositions finales : objet, transposition, entrée en vigueur, comités, rapports, réexamen…), dont ceux qui commencent par « les États membres veillent… », et les articles qui ouvrent une **faculté** aux États. La ligne « socle établi » du Code du travail sert d'étalon : 29 directives qui ont donné **167 exigences** et **32 facultés exploitées**, rédigées en 100 articles.

| Code | Directives lues | Articles normatifs | dont « obligations des États » | Articles « facultés » | Ampleur vs socle travail | Directives les plus lourdes |
|---|---:|---:|---:|---:|---:|---|
| **Code du travail — socle établi (étalon)** | 29 | 475 | 186 | 108 | × 1,0 | 2006/54, 2009/148, 2023/970, 2024/2831, 2003/88 |
| Code monétaire et financier | 30 | 1 963 | 720 | 276 | × 4,1 | 2009/138, 2013/36, 2009/65, 2015/2366, 2014/59 |
| Code de l'environnement | 75 | 1 041 | 357 | 168 | × 2,2 | 2010/75, 2008/98, 2018/2001, 2001/18, 2016/802 |
| Code des assurances | 10 | 977 | 189 | 122 | × 2,1 | 2009/138, 2009/65, 2016/2341, 1991/674, 2009/103 |
| Code de commerce | 13 | 575 | 213 | 181 | × 1,2 | 2017/1132, 2024/1640, 2013/34, 2006/43, 2019/1 |
| Code des transports | 22 | 513 | 131 | 92 | × 1,1 | 2012/34, 2016/797, 2017/159, 2009/16, 2014/90 |
| Code de la commande publique | 5 | 409 | 33 | 65 | × 0,9 | 2014/25, 2014/24, 2009/81, 2014/23, 2021/1187 |
| Code de la consommation | 19 | 380 | 139 | 81 | × 0,8 | 2023/2225, 2023/2673, 2014/17, 2011/83, 2019/771 |
| Code de l'énergie | 10 | 267 | 130 | 103 | × 0,6 | 2019/944, 2023/1791, 2018/2001, 2011/92, 2023/2413 |
| Code des postes et des communications électroniques | 4 | 228 | 76 | 50 | × 0,5 | 2018/1972, 2014/53, 2000/31, 2022/2380 |
| Code rural et de la pêche maritime | 10 | 218 | 72 | 42 | × 0,5 | 2010/63, 2014/98, 2008/90, 1992/43, 2002/11 |
| Code de la propriété intellectuelle | 10 | 141 | 76 | 32 | × 0,3 | 2014/26, 2019/790, 2004/48, 1993/83, 2001/29 |
| Code de l'urbanisme | 7 | 134 | 66 | 35 | × 0,3 | 2023/1791, 2007/2, 2009/147, 2001/42, 2002/49 |
| Code des impositions sur les biens et services | 5 | 122 | 8 | 45 | × 0,3 | 2020/262, 2025/516, 2020/1151, 2025/1539, 2019/2235 |
| Code de la construction et de l'habitation | 3 | 86 | 20 | 7 | × 0,2 | 2014/33, 2009/125, 2018/844 |

Étalon : les 29 directives du socle du Code du travail comptent 475 articles normatifs et 108 articles « facultés » ; elles ont donné 167 exigences et 32 facultés exploitées, soit environ 0,35 exigence par article normatif. Les codes qui transposent surtout par ordonnances multi-codes (environnement, transports, monétaire et financier) sont probablement sous-estimés.

**Lecture.** La colonne « ampleur » compare le nombre d'articles normatifs à celui du socle du Code du travail : × 2 signifie un chantier environ deux fois plus lourd que celui qui vient d'être mené. Pour le travail, 475 articles normatifs ont donné 167 exigences, mais très inégalement : certaines directives n'en ont fourni qu'une ou deux, d'autres une vingtaine. La colonne « facultés » mesure le gisement de souplesse ; pour le travail, environ un tiers a pu être exploité (32 sur 108). Les directives sur les marchés publics et l'assurance sont longues et s'adressent directement aux acheteurs ou aux assureurs, d'où un grand nombre d'articles normatifs pour peu d'« obligations des États ».

## 5. Fiches des meilleurs candidats

### 5.1 Code de la consommation — premier candidat (pilote recommandé)
- **Pourquoi lui :** c'est le code le plus « européen » rapporté à sa taille (1 928 articles, 61 % législatifs), avec un socle d'ampleur maîtrisée (19 directives dans le noyau, 380 articles normatifs : × 0,8 par rapport au travail). Les grandes directives y sont souvent d'**harmonisation maximale** (pratiques commerciales déloyales 2005/29, droits des consommateurs 2011/83, crédit 2023/2225 en partie) : toute règle française plus stricte y est déjà, en principe, **contraire au droit de l'UE** (CJUE Plus Warenhandelsgesellschaft C-304/08 sur les ventes avec primes). Le projet a déjà classé ses 571 sections (V3), et l'audit UE y a relevé 43 sections renvoyant à des actes européens abrogés et 80 sections qui recopient des règlements européens d'application directe.
- **Socle UE :** 2005/29, 2011/83, 93/13 (clauses abusives), 2019/771 et 2019/770 (vente de biens et contenus numériques), 2023/2225 et 2014/17 (crédit), 98/6 (indication des prix), 2020/1828 (actions représentatives), règlement 2023/988 sur la sécurité des produits.
- **À arbitrer :** démarchage téléphonique, encadrement des soldes, régime du surendettement (politique sociale nationale), taux d'usure. Attention : la directive 2023/2225 (art. 31) impose des mesures efficaces contre les taux et coûts excessifs du crédit, donc un plafond ou un mécanisme équivalent doit subsister.
- **Contraintes non UE :** faibles (pas de convention internationale structurante).

### 5.2 Code de commerce — gain le plus élevé parmi les codes déjà étudiés
- **Pourquoi lui :** 7 246 articles, 1 011 contraintes privées, 91 autorisations préalables ; la V3 classe **83 % de ses sections en « facultatif »** et 8 % « à supprimer ». Socle européen d'ampleur comparable au travail (× 1,2).
- **Socle UE :** droit des sociétés (2017/1132), comptes annuels (2013/34), durabilité (CSRD 2022/2464, en cours d'allègement par le paquet « Omnibus » — état exact à vérifier au moment de la rédaction), devoir de vigilance (2024/1760), retards de paiement (2011/7), secret des affaires (2016/943), restructurations (2019/1023), agents commerciaux (86/653).
- **Gisement national :** statut des baux commerciaux, relations commerciales et négociations annuelles (lois Egalim, LME), délais de paiement plus stricts que la directive, autorisations d'urbanisme commercial (à examiner au regard de la directive services 2006/123), seuils du commissariat aux comptes.
- **Contraintes non UE :** droit de propriété et liberté d'entreprendre (art. 2, 4 et 17 DDHC), qui jouent plutôt en faveur de l'allègement.

### 5.3 Code des assurances
- **Pourquoi lui :** la plus forte part de contraintes pesant sur les personnes privées (78 %) ; 815 contraintes privées pour 2 370 articles. Le socle est lourd (× 2,1), mais il s'agit surtout de règles prudentielles de Solvabilité II, que complète un règlement délégué d'application directe (2015/35) : le code minimal pourrait largement y renvoyer.
- **Socle UE :** Solvabilité II (2009/138, révisée), distribution d'assurances (2016/97), assurance automobile (2009/103), redressement et résolution des assureurs (2025/1).
- **À arbitrer :** assurances obligatoires nationales (décennale, dommages-ouvrage, catastrophes naturelles), règles de résiliation.

### 5.4 Code de la commande publique — un chantier de tri plus que d'écriture
- **Pourquoi lui :** 1 790 articles, déjà classés en V3 ; au-dessus des seuils, presque tout est d'origine européenne (directives 2014/23, 2014/24, 2014/25, recours 89/665 et 92/13, défense 2009/81). Les directives sont longues (409 articles normatifs, × 0,9), mais le code actuel les recopie déjà largement : le travail consiste à trier, pas à rédiger.
- **Limite :** sous les seuils, les principes constitutionnels d'égalité d'accès, de transparence et de bon emploi des deniers publics (Cons. const. 2003-473 DC) imposent un minimum. Les règles s'adressent surtout aux acheteurs publics : le gain en liberté pour les entreprises vient de l'allègement des procédures, pas de la suppression de contraintes privées (110 seulement).

### 5.5 Code de la construction et de l'habitation, Code de l'urbanisme — le gain maximal
- **Pourquoi eux :** 2e et 12e du classement. Le socle européen est **très étroit** (× 0,2 et × 0,3 : performance énergétique des bâtiments 2024/1275, ascenseurs, écoconception, produits de construction, évaluations environnementales 2011/92 et 2001/42, bruit 2002/49), alors que les contraintes nationales sont massives : 1 135 contraintes privées et 101 autorisations préalables pour la construction ; **312 autorisations préalables** pour l'urbanisme (permis, déclarations).
- **Limite :** quand le plancher européen est presque vide, c'est la Constitution qui fixe le minimum : objectif de valeur constitutionnelle de logement décent (Cons. const. 94-359 DC), Charte de l'environnement (art. 7 : participation du public), droit de propriété. La convention ONU relative aux droits des personnes handicapées (ratifiée par la France et par l'UE) impose un socle d'accessibilité. Le résultat serait un code très court mais **politiquement plus exposé**, car il toucherait des normes nationales anciennes (accessibilité, RE2020 au-delà de la directive, diagnostics).

### 5.6 Autres codes économiques
- **Énergie** et **postes et communications électroniques** : socle européen dense et bien délimité (marchés de l'électricité et du gaz, renouvelables, efficacité énergétique ; code européen des communications électroniques 2018/1972). Le droit de l'UE limite déjà les tarifs réglementés (CJUE Federutility C-265/08, ANODE C-121/15), ce qui va dans le sens de la méthode.
- **Monétaire et financier** : très européen (CRD/CRR, MiFID II, services de paiement, lutte anti-blanchiment, MiCA, DORA), mais dominé par des **règlements** d'application directe. Le code minimal y consisterait surtout à désigner les autorités, fixer les sanctions et exercer les options.
- **Artisanat, tourisme, sport, cinéma** : petits codes à fort taux de contraintes ; les qualifications professionnelles obligatoires sont à passer au crible de la directive 2018/958 (proportionnalité).

### 5.7 Faisables mais lourds : à traiter livre par livre
- **Environnement** (3e) : le socle UE le plus étendu (75 directives dans le noyau, 357 articles d'obligations), 360 autorisations préalables, 98 sections renvoyant à des actes UE abrogés. Les contraintes non européennes sont fortes : **Charte de l'environnement** (valeur constitutionnelle, dont le principe de précaution), convention d'Aarhus, conventions de Berne, Ramsar et CITES. Le Conseil constitutionnel n'a pas reconnu de principe constitutionnel de non-régression : celui de l'article L. 110-1 est législatif et peut être modifié.
- **Rural et pêche maritime** (1er au score brut) : la politique agricole commune repose surtout sur des règlements. Le gisement national est considérable (contrôle des structures, préemption SAFER, statut du fermage), et le droit de l'UE (libre circulation des capitaux) encadre déjà ces dispositifs. C'est un sujet politiquement très sensible.
- **Transports** : socle UE dense et nombreuses conventions internationales (SOLAS, MARPOL, STCW, travail maritime 2006, Chicago, COTIF) ; chantier long.

## 6. Codes pour lesquels la méthode n'est pas adaptée

| Famille | Codes | Raison |
|---|---|---|
| Fiscal | CGI et annexes, LPF, CIBS, douanes | Le socle UE se limite à la TVA, aux accises, à la fiscalité de l'énergie et à la coopération administrative. Le reste (assiettes, taux) relève d'un choix budgétaire. L'exercice possible est un **CIBS minimal** (accises et énergie, déjà classé en V3) ou une refonte fiscale, mais c'est un autre projet. |
| Social | Santé publique, sécurité sociale, action sociale | Le Préambule de 1946 (al. 10 et 11), la Charte sociale et la convention OIT n° 102 fixent le plancher. Ces codes organisent surtout de la redistribution et des monopoles professionnels, pas des contraintes de marché. La santé publique pourrait être traitée par sous-ensembles (tabac, produits de santé). |
| Administratif | CGCT, fonction publique, éducation, domaine, patrimoine… | Les règles s'adressent aux administrations (320 contraintes privées au plus par code). C'est un enjeu de simplification administrative, pas de liberté. |
| Régalien | Civil, pénal, procédures, justice, défense, sécurité intérieure, électoral | Ces règles protègent les libertés (légalité des délits, droits de la défense) ou relèvent de la souveraineté. Le Code civil est déjà largement supplétif. Le **CESEDA** est techniquement très européen (pacte sur la migration et l'asile applicable depuis juin 2026), mais l'objectif de « liberté maximale » n'y a pas de sens univoque : c'est une décision politique. |

## 7. Méthode recommandée pour un nouveau code (mise à jour après le pilote)

1. **Inventaire** du code actuel (articles, mots, contraintes IG2, classification V3) : `scripts/extract_code_inventory.py <code>`.
2. **Socle européen** : partir du noyau automatique, compléter avec les autres directives du domaine dans le répertoire de l'UE et les directives transversales, trier à la main, puis télécharger les textes officiels.
3. **Matrice d'exigences ancrée** et **liste des facultés** **avant** toute rédaction. Pour chaque faculté, vérifier qu'elle est toujours ouverte : une ancre prouve que le texte existe, pas que la faculté n'est pas transitoire ou expirée (cas de la dispense « petits commerces » de la directive 98/6).
4. **Table de concordance article par article** : chaque article de chaque directive doit être soit repris, soit déclaré sans objet avec un motif. C'est le seul contrôle qui détecte les oublis que la matrice ne prévoit pas : sur le travail, 314 articles n'étaient rattachés à rien, dont une quarantaine d'obligations réelles.
5. **Ne pas résumer les directives d'harmonisation complète** : un résumé ampute des droits dans les deux sens. Il faut les reprendre fidèlement ou y renvoyer article par article, avec une règle de lecture des renvois. Chaque choix que la directive réserve à l'État doit être fait **explicitement** par une phrase du code : un renvoi ne peut pas le faire à sa place.
6. **Clauses de fermeture** contre les contraintes créées par le juge sans texte : interprétation stricte des contraintes nationales, facultés de durcissement réputées non exercées, devoirs et obligations prétoriens exclus, préjudice jamais présumé, liste fermée des conséquences civiles. Le droit de l'Union et la responsabilité pour faute restent réservés.
7. **Registre des contraintes non européennes** : Constitution, conventions internationales, avec la date de leurs fenêtres de dénonciation.
8. **Compilation** (renvois internes, coquilles, matrice, concordance, tests chiffrés), puis **contre-épreuves** : suppression de chaque article pour vérifier qu'il porte une exigence, et croisement avec la classification V3 du code.
9. **Relecture juridique indépendante** par un agent qui ignore les conclusions de l'auteur, confrontée aux textes officiels, puis seconde passe sur les corrections. Sur la consommation, la première relecture a trouvé 16 problèmes, dont 8 graves, malgré un compilateur « vert » ; la seconde en a trouvé 7 de plus.
10. **Croisement avec l'abrogation** et **clause de sauvegarde** : aucune transposition non reprise ne disparaît.

Les outils sont désormais communs (`scripts/code_minimal_lib.py`) : le pilote de la consommation (`scripts/compile_code_conso_minimal.py`) sert de modèle.

### Résultat du pilote

| | Code de la consommation minimal V1.3 | Code du travail minimal V3.2 | Code de commerce minimal V1.0 |
|---|---|---|---|
| Articles (actuel → minimal) | 1 928 → 77 | 11 479 → 103 | 7 246 → 151 |
| Exigences UE ancrées et satisfaites | 194 / 194 | 238 / 238 | 655 / 655 |
| Facultés d'allègement exploitées | 26 | 35 | 231 |
| Concordance article par article | 9 directives, aucun oubli | 23 directives, aucun oubli | 17 directives, aucun oubli |
| Relectures indépendantes | 2 (16 puis 7 constats intégrés) | 2 (22 puis 6 constats intégrés) | 1 (89 constats, 88 intégrés) |

## 8. Limites de cette étude

- Le score de priorité repose sur le comptage IG2 des formules d'obligation (« doit », « est interdit », autorisations). Il mesure la densité de contraintes rédigées, pas leur coût économique.
- Les colonnes « directives » et le tableau du § 4 mesurent une ampleur, pas un contenu : le vrai socle doit être établi à la main (leçon 1). Les codes très européens qui transposent par ordonnances multi-codes (environnement, transports, monétaire et financier) sont probablement sous-estimés.
- Les facteurs d'adéquation par famille sont un jugement documenté, pas une mesure.
- La base des mesures françaises de transposition (NIM) est incomplète : les directives refondues n'en ont souvent aucune, et 73 % des mesures ne nomment pas de code.
