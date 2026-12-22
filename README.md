# Codes minimaux français — 100 % du droit codifié réécrit (Legi-Milei V3)

> **100 % des 68 codes officiels français (LEGI) réécrits « feuille blanche » et audités Red Team / Blue Team en 50 codes minimaux (`V2.0` / `V4.0`).**
> **`164 435` articles (loi et règlement) ➔ `4 146` articles (`-97,5 %`) : `2 903` de loi et `1 243` de décret** · Conforme au **droit de l'UE** (ancré verbatim sur EUR-Lex CELLAR) et au **bloc de constitutionnalité** (adoptable par simple loi ordinaire, **0 révision constitutionnelle**).

👉 **[Explorer les 50 codes minimaux en ligne (interface interactive)](https://anonyme2704.github.io/legi-milei-V3/codes-minimaux.html)**
👉 **[📑 Tables de concordance intégrales — 50 / 50 codes (pour juristes)](https://anonyme2704.github.io/legi-milei-V3/concordance-50-codes.html)** *(V10.8 : 2 903 articles nouveaux rapprochés des anciens ; les 64 174 anciens articles de loi ont chacun un sort ; [version tableur CSV](docs/concordance-anciens-articles.csv))*
👉 **[⚖️ Partie réglementaire minimale intégrale — 50 / 50 Codes de France](https://anonyme2704.github.io/legi-milei-V3/reglementaire-minimal.html)** *(98 062 articles R/D/A + Annexes CGI ➔ 1 243 articles R., -98,73 % + verrou anti-rebureaucratisation)*
👉 **[📄 Télécharger l'édition PDF intégrale — 140 pages A4 · 1,42 Mo](https://anonyme2704.github.io/legi-milei-V3/50_CODES_MINIMAUX_FRANCE.pdf)** *(contre ~11 500 pages pour les 68 codes actuels au même format)*
👉 **[Proposer un amendement ou signaler un article manquant (Issues)](https://github.com/anonyme2704/legi-milei-V3/issues/new)** · **[Guide de contribution (`CONTRIBUTING.md`)](CONTRIBUTING.md)**

> **Rectification (V10.5, 22 décembre 2026)** : les versions précédentes annonçaient 159 121 anciens articles. L'extraction avait oublié 5 314 articles encore applicables mais dont l'abrogation est déjà programmée (dont 2 601 du seul code de procédure pénale). Le total exact à cette date est de **164 435**. Les études antérieures du dépôt (linter, axiomes, classification) portent toujours sur les 159 121 articles alors extraits.
>
> **Corrections (V10.6, 22 décembre 2026)** : six défauts réparés. L'outrage, l'entremise en vue d'une gestation pour autrui et la dissolution par décret des groupements violents avaient disparu ; la production de stupéfiants est de nouveau punie de vingt ans ; la cessation des paiements doit être déclarée sous quarante-cinq jours jusqu'en 2029 ; en garde à vue, l'audition ne commence plus sans l'avocat demandé. Détail : [`data/corrections_v10_6/corrections.json`](data/corrections_v10_6/corrections.json).
>
> **Corrections (V10.7, 22 décembre 2026)** : protections rétablies. **Pénal** : privation de soins et mise en péril de mineurs, mariage forcé, disparition forcée, provocation au suicide. **Travail** : harcèlement moral, préavis minimal en cas de licenciement, trois ans pour réclamer un salaire. **Logement** : dix jours de rétractation pour l'acheteur, condition suspensive de prêt. **Santé et social** : SAMU, protection maternelle et infantile, publicité pour l'alcool et le tabac, interdiction de fumer, accès à l'hébergement d'urgence. **Impôts** : exonération des prestations familiales et des aides au handicap, pouvoir de contrôle de l'administration. Détail : [`data/corrections_v10_7/corrections.json`](data/corrections_v10_7/corrections.json).
>
> **Corrections (V10.8, 22 décembre 2026)** : non-dénonciation de crimes et de mauvais traitements, séparatisme, attroupements, retenue pour vérification du droit au séjour, contrat de maison individuelle, assurance sportive obligatoire et objets mobiliers classés rétablis. Détail : [`data/corrections_v10_8/corrections.json`](data/corrections_v10_8/corrections.json).

---

## 🎯 Pourquoi ce projet ?

Plutôt que de se limiter à cocher des articles à abroger dans un mille-feuille illisible, ce projet repart d'une **feuille blanche** pour l'intégralité du droit français codifié :

1. **Strict plancher impératif du droit de l'UE** : chaque obligation européenne est vérifiée automatiquement par ancrage textuel verbatim sur les fichiers officiels **EUR-Lex CELLAR** (directives et règlements).
2. **Respect intégral du bloc de constitutionnalité** : DDHC de 1789 (`Art. 2, 4, 8, 9, 13, 16, 17`), Préambule de 1946, Charte de l'environnement, Constitution de 1958 (`Art. 34, 64, 66, 72`, Titre XIII) et jurisprudence du Conseil constitutionnel (`CC 2002-461 DC`, `2007-554 DC`, `2011-159 QPC`, etc.) — **aucune révision constitutionnelle requise**.
3. **Maximum de liberté aux acteurs** : toutes les surtranspositions franco-françaises, monopoles corporatistes, autorisations préalables superflues et comités redondants sont supprimés.
4. **Fermeté pénale constitutionnelle** : sur le bloc pénal (4 codes), une approche à la fois lisible et nettement plus ferme (crime autonome anti-gang/narcotrafic, régime carcéral haute sécurité `41-bis` validé par la CEDH, travail pénitentiaire systématique, fin des nullités sans grief prouvé).

| Indicateur global | Résultat |
|---|---|
| **Couverture LEGI** | **100 % des 68 codes** remplacés par **50 codes minimaux** |
| **Articles (loi et règlement)** | **`164 435` ➔ `4 146` articles (`-97,5 %`)** : `2 903` de loi, `1 243` de décret |
| **Audit adversarial** | **50 / 50 codes audités & patchés *cross-model*** (Red/Blue Team **Claude Opus 5.5** + contre-audit **DeepSeek V4 Pro**, 40 failles UE/CC corrigées) |
| **Stress-Test jurisprudence** | **16 941 vraies décisions** (Cour de cassation, Cours d'appel Judilibre 2023–2026, Conseil d'État, QPC) + contre-épreuve Avant/Après sur **35 codes** (**`1 010 → 104`** lacunes, **`-89,7 %`**, taux résiduel **`1,26 %`**) |
| **Concordance juristes** | **Tables de concordance 50 / 50 codes** ([interface filtrable](https://anonyme2704.github.io/legi-milei-V3/concordance-50-codes.html) : `2 903` articles nouveaux, `64 174` anciens articles de loi tous pourvus d'un sort ; existence des références contrôlée automatiquement, rapprochements de fond à relire par un juriste) |
| **Partie réglementaire** | **50 / 50 codes complets** ([explorateur réglementaire](https://anonyme2704.github.io/legi-milei-V3/reglementaire-minimal.html) : `98 062 → 1 243` art. R., **`-98,73 %`**, clause verrou anti-rebureaucratisation) |
| **Compilateurs automatiques** | **`50 / 50` PASS** (`0` lien interne cassé, `0` coquille) |
| **Socle UE CELLAR** | **100 % des exigences UE ancrées verbatim** sur EUR-Lex |
| **Transparence juridique** | **Risques résiduels** (OIT, CEDH, Constitution, Aarhus) documentés code par code |

---

## 🤝 Appel à contributions : enrichissez ce qui manque !

**Cette version est volontairement très minimaliste.** C'est une base de départ radicalement épurée destinée à prouver que l'essentiel du droit peut être clair et lisible — mais un droit vivant a besoin de l'expertise du terrain.

**Juristes, avocats, magistrats, notaires, entrepreneurs, médecins, élus locaux, économistes, citoyens : votre regard critique est essentiel.**

Nous recherchons activement des contributions pour :
- **Ajouter un garde-fou opérationnel manquant** (ex. une règle technique indispensable en pratique quotidienne, comme lors du passage du Code de la route de 50 à 90 articles) ;
- **Signaler un angle mort juridique** (conflit avec une convention internationale, une jurisprudence constante CEDH/CJUE/Conseil constitutionnel, ou un effet de bord imprévu) ;
- **Rédiger ou affiner un article** pour le rendre encore plus précis, exécutable et sûr juridiquement ;
- **Vérifier les renvois croisés** entre nos 50 codes minimaux.

### Comment contribuer en 2 minutes ?
- **Sans coder (le plus simple)** : ouvrez une **[Issue GitHub](https://github.com/anonyme2704/legi-milei-V3/issues/new)** en précisant le code concerné, l'article manquant ou à amender, et la raison pratique/juridique.
- **Via Pull Request** : éditez directement `code_<nom>_minimal/livres.py`, lancez son compilateur (`python scripts/compile_code_<nom>_minimal.py`) et soumettez votre PR. Tous les détails sont dans **[`CONTRIBUTING.md`](CONTRIBUTING.md)**.

---

## 📚 Catalogue complet des 50 codes minimaux (100 % de LEGI)

### ⚖️ Vie économique, Travail, Fiscalité & Finance
- **Code du travail minimal** (`106` art., remplace `11 594`) — [Lire le texte](code_travail_minimal/CODE_DU_TRAVAIL_MINIMAL.md)
- **CGI & Procédures fiscales minimal** (`63` art., remplace CGI + 4 Annexes + LPF : `5 664` art.) — [Lire le texte](code_cgi_minimal/CODE_CGI_MINIMAL.md)
- **CIBS — Impositions biens & services** (`47` art., remplace `1 784`) — [Lire le texte](code_cibs_minimal/CODE_CIBS_MINIMAL.md)
- **Code de commerce minimal** (`151` art., remplace `7 283`) — [Lire le texte](code_commerce_minimal/CODE_DE_COMMERCE_MINIMAL.md)
- **Code de la consommation minimal** (`78` art., remplace `2 092`) — [Lire le texte](code_conso_minimal/CODE_DE_LA_CONSOMMATION_MINIMAL.md)
- **Code monétaire et financier minimal** (`62` art., remplace `5 315`) — [Lire le texte](code_comofi_minimal/CODE_COMOFI_MINIMAL.md)
- **Code des assurances minimal** (`52` art., remplace `2 389`) — [Lire le texte](code_assurances_minimal/CODE_ASSURANCES_MINIMAL.md)
- **Code de la mutualité minimal** (`42` art., remplace `533`) — [Lire le texte](code_mutualite_minimal/CODE_MUTUALITE_MINIMAL.md)
- **Code de la commande publique minimal** (`56` art., remplace `1 811`) — [Lire le texte](code_commande_publique_minimal/CODE_COMMANDE_PUBLIQUE_MINIMAL.md)
- **Code de la propriété intellectuelle minimal** (`57` art., remplace `1 896`) — [Lire le texte](code_pi_minimal/CODE_PI_MINIMAL.md)
- **Code unique Artisanat, Tourisme, Sport & Cinéma** (`56` art., fusionne 4 codes : `5 019` art.) — [Lire le texte](code_activites_minimal/CODE_ACTIVITES_MINIMAL.md)
- **Code des douanes minimal** (`47` art., remplace `1 428`) — [Lire le texte](code_douanes_minimal/CODE_DOUANES_MINIMAL.md)

### 🏥 Protection sociale, Santé, Éducation & Famille
- **Code de la santé publique minimal** (`63` art., remplace `13 668`) — [Lire le texte](code_sante_minimal/CODE_SANTE_MINIMAL.md)
- **Code de la sécurité sociale minimal** (`62` art., remplace `7 417`) — [Lire le texte](code_secu_minimal/CODE_SECU_MINIMAL.md)
- **Code unique des pensions** (`46` art., fusionne 3 codes : `1 476` art.) — [Lire le texte](code_pensions_minimal/CODE_PENSIONS_MINIMAL.md)
- **Code de l'action sociale et des familles (CASF)** (`57` art., remplace `3 691`) — [Lire le texte](code_casf_minimal/CODE_CASF_MINIMAL.md)
- **Code de l'éducation minimal** (`56` art., remplace `5 055`) — [Lire le texte](code_education_minimal/CODE_EDUCATION_MINIMAL.md)
- **Code de la recherche minimal** (`46` art., remplace `1 027`) — [Lire le texte](code_recherche_minimal/CODE_RECHERCHE_MINIMAL.md)

### 🏗️ Logement, Territoires, Énergie, Transports & Environnement
- **Code Construction & Urbanisme minimal** (`62` art., fusionne 2 codes : `6 585` art.) — [Lire le texte](code_urba_construction_minimal/CODE_URBA_CONSTRUCTION_MINIMAL.md)
- **Code de l'environnement minimal** (`63` art., remplace `7 277`) — [Lire le texte](code_environnement_minimal/CODE_ENVIRONNEMENT_MINIMAL.md)
- **Code rural & pêche maritime minimal** (`55` art., remplace `9 826`) — [Lire le texte](code_rural_minimal/CODE_RURAL_MINIMAL.md)
- **Code des transports minimal** (`63` art., remplace `9 273`) — [Lire le texte](code_transports_minimal/CODE_TRANSPORTS_MINIMAL.md)
- **Code de la route minimal (V1.1)** (`92` art., remplace `1 174`) — [Lire le texte](code_route_minimal/CODE_ROUTE_MINIMAL.md)
- **Code de la voirie routière minimal** (`41` art., remplace `446`) — [Lire le texte](code_voirie_minimal/CODE_VOIRIE_MINIMAL.md)
- **Code de l'énergie minimal** (`51` art., remplace `3 226`) — [Lire le texte](code_energie_minimal/CODE_ENERGIE_MINIMAL.md)
- **CPCE — Télécoms & Postes minimal** (`51` art., remplace `736`) — [Lire le texte](code_cpce_minimal/CODE_CPCE_MINIMAL.md)
- **Code du patrimoine minimal** (`52` art., remplace `1 637`) — [Lire le texte](code_patrimoine_minimal/CODE_PATRIMOINE_MINIMAL.md)
- **Code minier minimal** (`46` art., remplace `571`) — [Lire le texte](code_minier_minimal/CODE_MINIER_MINIMAL.md)
- **Code forestier minimal** (`46` art., remplace `1 379`) — [Lire le texte](code_forestier_minimal/CODE_FORESTIER_MINIMAL.md)
- **Code de l'expropriation minimal** (`35` art., remplace `372`) — [Lire le texte](code_expropriation_minimal/CODE_EXPROPRIATION_MINIMAL.md)

### 🏛️ État, Collectivités, Justice & Institutions
- **Code général des collectivités territoriales (CGCT)** (`57` art., remplace `6 598`) — [Lire le texte](code_cgct_minimal/CODE_CGCT_MINIMAL.md)
- **Code général de la fonction publique (CGFP)** (`51` art., remplace `4 244`) — [Lire le texte](code_cgfp_minimal/CODE_CGFP_MINIMAL.md)
- **CG3P — Propriété des personnes publiques** (`46` art., remplace `1 132`) — [Lire le texte](code_cg3p_minimal/CODE_CG3P_MINIMAL.md)
- **CRPA — Relations public-administration** (`45` art., remplace `476`) — [Lire le texte](code_crpa_minimal/CODE_CRPA_MINIMAL.md)
- **Code électoral minimal** (`55` art., remplace `1 250`) — [Lire le texte](code_electoral_minimal/CODE_ELECTORAL_MINIMAL.md)
- **Code de justice administrative (CJA)** (`47` art., remplace `1 280`) — [Lire le texte](code_cja_minimal/CODE_CJA_MINIMAL.md)
- **Code de l'organisation judiciaire (COJ)** (`45` art., remplace `1 019`) — [Lire le texte](code_coj_minimal/CODE_COJ_MINIMAL.md)
- **Code des juridictions financières (CJF)** (`47` art., remplace `1 310`) — [Lire le texte](code_cjf_minimal/CODE_CJF_MINIMAL.md)

### 🔒 Régalien, Sécurité & Salve Pénale ferme
- **Code pénal minimal (fermeté constitutionnelle)** (`84` art., remplace `1 301`) — [Lire le texte](code_penal_minimal/CODE_PENAL_MINIMAL.md)
- **Code de procédure pénale minimal** (`81` art., remplace `4 634`) — [Lire le texte](code_proc_pen_minimal/CODE_PROC_PEN_MINIMAL.md)
- **Code pénitentiaire minimal (`41-bis`)** (`50` art., remplace `1 869`) — [Lire le texte](code_penitentiaire_minimal/CODE_PENITENTIAIRE_MINIMAL.md)
- **Code de la justice pénale des mineurs (CJPM)** (`45` art., remplace `563`) — [Lire le texte](code_cjpm_minimal/CODE_CJPM_MINIMAL.md)
- **Code de la sécurité intérieure (CSI)** (`57` art., remplace `2 929`) — [Lire le texte](code_csi_minimal/CODE_CSI_MINIMAL.md)
- **CESEDA — Étrangers & Asile** (`57` art., remplace `2 498`) — [Lire le texte](code_ceseda_minimal/CODE_CESEDA_MINIMAL.md)
- **Code de la défense minimal** (`56` art., remplace `3 435`) — [Lire le texte](code_defense_minimal/CODE_DEFENSE_MINIMAL.md)
- **Code unique Justice militaire & Service national** (`40` art., fusionne 2 codes : `1 357` art.) — [Lire le texte](code_justice_mil_sn_minimal/CODE_JUSTICE_MIL_SN_MINIMAL.md)

### 📜 Droit civil, Procédure civile & Clôture 100 %
- **Code civil minimal** (`92` art., remplace `2 900`) — [Lire le texte](code_civil_minimal/CODE_CIVIL_MINIMAL.md)
- **Code de procédure civile minimal** (`60` art., remplace `2 085`) — [Lire le texte](code_proc_civ_minimal/CODE_PROC_CIV_MINIMAL.md)
- **Code des procédures civiles d'exécution minimal** (`46` art., remplace `755`) — [Lire le texte](code_proc_civ_exec_minimal/CODE_PROC_CIV_EXEC_MINIMAL.md)
- **Code de clôture Outre-mer, Distinctions & Micro-codes** (`38` art., fusionne les 7 derniers codes : `1 156` art.) — [Lire le texte](code_cloture_minimal/CODE_CLOTURE_MINIMAL.md)

---

## 🧭 Écosystème complet (séparation stricte politique / apolitique)

Pour éviter toute confusion entre **propositions libérales** et **outils techniques objectifs**, le projet est séparé en **3 dépôts indépendants** :

1. **🟠 Ce dépôt — Propositions libérales (`legi-milei-V3`)** :
   - **[50 Codes minimaux (100 % LEGI)](https://anonyme2704.github.io/legi-milei-V3/codes-minimaux.html)** — cœur du projet.
   - **[Explorateur Grille Milei V3](https://anonyme2704.github.io/legi-milei-V3/)** — classification section par section (`7 201` sections, véhicules juridiques `Loi` vs `Décret`, jurisprudence Open Data & Judilibre).
2. **🟢 Compilateur Droit Français — 100 % apolitique ([`compilateur-droit-fr`](https://anonyme2704.github.io/compilateur-droit-fr/))** :
   - Linter LEGI 5 familles, axiomes racines, preuves formelles Lean 4 / SymPy, Grammaire Institutionnelle `IG 2.0` & `RegData`.
3. **🔵 Audit Droit Européen — 100 % apolitique ([`audit-droit-ue`](https://anonyme2704.github.io/audit-droit-ue/))** :
   - Détection déterministe de références circulaires, divergences FR/EN/DE, corrigenda et qualité légistique EUR-Lex.

---

## 📄 Licence

- Code & compilateurs : **MIT** ([`LICENSE`](LICENSE)).
- Textes des 50 codes minimaux, analyses et visualisations : **CC-BY-4.0** (réutilisation et amendements libres avec citation).
- Les textes officiels de référence proviennent des données ouvertes DILA ([legifrance.gouv.fr](https://www.legifrance.gouv.fr)) et EUR-Lex CELLAR.
