# Audit Red Team / Blue Team — Code électoral minimal

- **Articles actuels** : 55 (remplace 1,213 art. LEGI)
- **Coût API réel** : **$0.3321** (RT `$0.0466` · BT `$0.2855`)

---
## Passe 1 — Red Team 4 chapeaux

# AUDIT RED TEAM – 6 TICKETS PRIORISÉS

**T-01 | CC | CRITIQUE | Art. 35, 36, 39, 45, 12, 54**
Faille : le code fixe par loi ordinaire des matières que la Constitution réserve à la loi organique. Art. 25 : durée des pouvoirs, nombre des parlementaires, régime d'inéligibilité et d'incompatibilité. Art. 24 : élection des sénateurs, soit la composition du collège (art. 36) et le nombre de sièges. L'art. 12 se borne à « réserver » le domaine organique, mais l'abrogation globale (art. 54) emporte les dispositions organiques du code antérieur (LO du Code électoral, livres I et II) sans qu'une LO les reprenne. Les art. 7 (inéligibilité) et 10 (incompatibilités) touchent aussi le statut des parlementaires. La mention « 100 % adoptable par loi ordinaire » est donc fausse. Contrôle obligatoire (art. 46 C) et vide juridique garanti.
Base : art. 24, 25, 46, 34 C ; CC 2017-752 DC.

**T-02 | CC | CRITIQUE | Art. 7, 33, 30, 43**
Faille : l'art. 7 est incohérent et inopérant. Son titre évoque un « casier B2 vierge », mais son texte exige une inéligibilité prononcée. La condition recouvre tout « crime », mais aussi la « fraude fiscale grave », notion non définie (art. 34 C, légalité des délits, art. 8 DDHC). Le cumul avec l'art. 33 (10 ans d'inéligibilité) pose un problème de proportionnalité et de durée. L'art. 30 interdit toute inéligibilité pour « erreur mineure de bonne foi » sans définir ce critère : il prive l'art. L.118-3 de sa portée et crée une insécurité. La hiérarchie des peines n'est pas définie, ce qui est un risque d'incompétence négative.
Base : art. 8 DDHC ; CC 2010-6/7 QPC ; CC 2017-752 DC ; art. 34 C.

**T-03 | COM | HAUTE | Art. 21, 23, 14, 26, 29**
Faille : le règlement (UE) 2024/900 sur la publicité politique, applicable en octobre 2025, impose des obligations précises : étiquetage, transparence, limites de ciblage, sanctions, interdiction des prestataires de pays tiers dans les 3 mois avant un scrutin. L'art. 21 est une simple mention de « commanditaire et coût » et ne désigne ni autorité compétente ni sanctions. Il n'y a pas non plus de désignation de l'autorité DSA (règlement 2022/2065) ni de prise en compte du RGPD (art. 9 : opinions politiques, ciblage). L'art. 23 vise les « personnes morales étrangères » sans exclure les entités UE, ce qui pose une difficulté au regard de la libre circulation des capitaux et du principe de non-discrimination (art. 18 TFUE). L'art. 3 de la directive 94/80 est transposé sans les clauses de déclaration formelle et de déchéance.
Base : Règl. (UE) 2024/900 ; Règl. 2022/2065 ; RGPD art. 9 ; art. 18, 63 TFUE ; Dir. 94/80.

**T-04 | AVO | HAUTE | Art. 33, 24, 13, 6, 42**
Faille : vides de sanctions et vices de forme. Art. 24 : « sanctionnée » sans texte d'incrimination ni procédure. Art. 13 : « communes sans exception » supprime de fait les machines à voter et ne dit rien du cas d'absence de photo. Art. 6 : « 48 heures » sans juge identifié, ni voie de recours, ni sanction du délai. Art. 42 : délai de recours de 5 jours (contre 5 jours après proclamation, selon le droit actuel) sans point de départ ni modalités de computation, et délai de jugement de 60 jours sans conséquence en cas de dépassement. Art. 33 : les peines sont fixées en bloc, sans gradation entre achat de voix, vote multiple et falsification, d'où un risque de disproportion et d'incompétence négative. Aucune sanction des art. 21, 22, 23 (sondages, ingérences) sauf renvoi implicite à l'art. 33.
Base : art. 34 C ; art. 8 DDHC ; principe de légalité criminelle ; CC 2018-717/718 QPC.

**T-05 | TERRAIN | HAUTE | Art. 47, 15, 16, 5, 11, 51, 55**
Faille : effets de bord et blocages. Art. 47 : le vote du samedi outre-mer crée un décalage de résultats avec l'Hexagone et heurte le principe de sincérité (diffusion de résultats partiels, influence sur les électeurs). Art. 5 + REU (art. 4) : 15 jours avant le scrutin, contre 6e vendredi précédent actuellement, sans délai de traitement ni contrôle de pièces. Art. 15 : procuration jusqu'à la veille sans traitement du mandataire (plafond, inscription dans la même commune) ni vérification du jour J, un risque de fraude. Art. 16 : vote anticipé en mairie sans registre d'émargement, sans lien avec le REU, et incompatible avec l'art. 22 (sondages) et avec la clôture des campagnes. Art. 11 : le vote internet des Français de l'étranger n'a pas de cadre technique (ANSSI, CNIL). Art. 55 : l'entrée en vigueur à 6 mois peut tomber dans la fenêtre des 12 mois de l'art. 51 (neutralisation du code lui-même) et aucune disposition transitoire ne traite les contentieux en cours ni les renvois d'autres codes (CGCT, CJA, code pénal) vers des articles abrogés.
Base : principe de sincérité du scrutin (art. 3 C) ; CC 2012-2012 DC ; art. 51 du code ; RGPD ; loi du 1er août 2019 ; Cons. const. sur la confiance du vote électronique.

**T-06 | CC | MOYENNE | Art. 29, 28, 20, 22, 31, 34**
Faille : atteinte à l'égalité et au pluralisme. Art. 29 : le seuil de 1 % dans 50 circonscriptions et le financement « strictement proportionnel » aux seules législatives excluent les partis qui concourent à d'autres scrutins, sans lien avec les outre-mer (art. 4 C, pluralisme, art. 1 al. 2 sur la parité). Art. 28 : 5 % pour le remboursement est plus élevé que le droit actuel et pénalise les petites listes. Art. 31 : « soutien sérieux » n'est pas défini, d'où un pouvoir d'appréciation sans critère. Art. 20 : suppression du comptage hors campagne, ce qui heurte la compétence du régulateur (Arcom) sur le pluralisme (loi de 1986). Art. 34 : suppression des « trois commissions » sans les nommer, ce qui laisse l'abrogation indéterminée. Art. 9 : parité exigée pour les scrutins de liste, mais absente des scrutins uninominaux (art. 1 al. 2, art. 4 C).
Base : art. 1, 4, 34 C ; CC 2000-429 DC ; CC 2015-717 DC ; art. 11 DDHC.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Blue Team rédacteur légistique

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Réécrire les art. 12, 35 et 36, et l'art. 54 (exclusion des dispositions LO). Corriger RISK-ELE-01. | Une loi ordinaire ne peut ni abroger ni régler les matières des art. 6, 24 al. 2 et 25 C. Le vide et la censure seraient certains. |
| **T-02** | **ACCEPTER** | Réécrire l'art. 7 (renvoi aux art. 131-26 et 131-26-2 C. pén.) et l'art. 30 (critère jurisprudentiel de L.118-3). | « Fraude fiscale grave » et « erreur mineure » sont des notions indéterminées (art. 8 DDHC, incompétence négative). L'art. 7 est en outre tautologique. |
| **T-03** | **ACCEPTER partiellement** | Réécrire les art. 2, 3, 21 et 23. **REJETER** l'ajout de dispositions RGPD et DSA. | Le règl. 2024/900 impose de désigner une autorité et de prévoir des sanctions, et les directives imposent des déclarations formelles. En revanche, le RGPD est d'application directe et le coordinateur DSA est déjà désigné (Arcom, loi SREN 2024) : les recopier serait une surtransposition. |
| **T-04** | **ACCEPTER partiellement** | Réécrire les art. 6, 13, 24, 33 et 42. **REJETER** le maintien des machines à voter. | Le principe de légalité criminelle et la nécessité des peines imposent des incriminations graduées. Les délais de recours doivent être sanctionnés. Supprimer les machines à voter relève d'un choix politique légitime. |
| **T-05** | **ACCEPTER partiellement** | Réécrire les art. 5, 11, 15, 16, 47 et 55, et réaffecter l'art. 34 à des dispositions transitoires. **RISQUE** sur l'art. 51. **REJETER** l'incompatibilité entre les art. 16 et 22. | Les délais REU, l'émargement, la limite de procurations et les renvois inter-codes sont des failles réelles. L'art. 51 ne lie pas le législateur futur, puisqu'une loi ordinaire ne peut contraindre une loi ultérieure. |
| **T-06** | **ACCEPTER partiellement** | Réécrire les art. 20, 29 et 31, et supprimer la portée autonome de l'art. 34. **REJETER** les griefs sur l'art. 28. **RISQUE** sur l'art. 9 (uninominal). | Il faut une clause outre-mer pour le financement des partis (jurisprudence CC 89-271 DC sur les seuils et le pluralisme), une articulation avec l'art. 13 de la loi de 1986 et un critère objectif pour l'art. 31. Le seuil de 5 % de l'art. 28 correspond au droit positif pour les législatives et les municipales. La parité ne peut pas être imposée en scrutin uninominal : seule une modulation financière est possible (art. 9-1 de la loi de 1988). |

**Correction du registre des risques.** L'option de RISK-ELE-01 (« 100 % adoptable par loi ordinaire ») est remplacée par : *« Code adopté par loi ordinaire. Les dispositions de nature organique sont maintenues (art. 12 et 54). Toute extension des art. 7 et 10 aux parlementaires suppose une loi organique distincte. »*

---

## 2. Texte normatif prêt à insérer

**Art. 2, alinéa ajouté.** « L'électeur ou le candidat produit la déclaration formelle prévue aux articles 9 et 10 de la directive 93/109/CE, attestant sa nationalité, son adresse en France, l'absence de vote ou de candidature dans un autre État membre et l'absence de déchéance dans son État d'origine. »

**Art. 3, alinéa ajouté.** « L'inscription et la candidature sont subordonnées à la déclaration formelle prévue aux articles 8 et 9 de la directive 94/80/CE. La déchéance du droit d'éligibilité prononcée dans l'État d'origine est opposable dans les conditions de l'article 5 de cette directive. »

**Art. 5.** « Tout électeur peut s'inscrire ou modifier son bureau de vote en ligne jusqu'au sixième vendredi précédant le scrutin. Le maire statue dans les cinq jours, sous le contrôle de la commission de contrôle des listes électorales. »

**Art. 6.** « Tout électeur peut consulter la liste électorale de sa commune et saisir le tribunal judiciaire, jusqu'au jour du scrutin, de toute omission ou inscription indue. Le tribunal statue en dernier ressort dans les huit jours. Sa décision peut faire l'objet d'un pourvoi en cassation dans les dix jours de sa notification. »

**Art. 7.** « Nul ne peut être candidat à un mandat électif s'il est privé du droit d'éligibilité par une décision juridictionnelle définitive prononcée en application des articles 131-26 et 131-26-2 du code pénal. Le présent article s'applique aux mandats parlementaires dans les conditions fixées par la loi organique. »

**Art. 12.** « L'élection du Président de la République, le nombre des députés et des sénateurs, la durée de leurs pouvoirs, leurs conditions d'éligibilité, leurs inéligibilités et leurs incompatibilités sont régis par la loi organique, conformément aux articles 6, 24 et 25 de la Constitution. Les dispositions organiques du code antérieur demeurent en vigueur jusqu'à leur modification par loi organique. »

**Art. 13.** « Dans toutes les communes, le vote s'effectue dans une urne transparente, après passage obligatoire en isoloir et présentation d'un titre d'identité officiel avec photographie, dont la liste est fixée par décret. À défaut de présentation de ce titre, l'électeur n'est pas admis à voter. »

**Art. 15, alinéa ajouté.** « Un mandataire ne peut détenir plus d'une procuration établie en France. La procuration est inscrite au répertoire électoral unique et vérifiée sur la liste d'émargement le jour du scrutin. »

**Art. 16, alinéa ajouté.** « Le vote anticipé donne lieu à émargement sur un registre spécial relié au répertoire électoral unique. L'urne est scellée et conservée sous la garde du maire. Les bulletins sont dépouillés avec ceux du bureau de rattachement, à la clôture du scrutin. »

**Art. 11, alinéa ajouté.** « Le système de vote par internet est homologué après avis de l'Agence nationale de la sécurité des systèmes d'information et de la Commission nationale de l'informatique et des libertés. Il fait l'objet d'une expertise indépendante publiée avant chaque scrutin. »

**Art. 20, phrase ajoutée.** « Le présent article s'applique sans préjudice des missions de l'Autorité de régulation de la communication audiovisuelle et numérique en matière de pluralisme, en application de l'article 13 de la loi n° 86-1067 du 30 septembre 1986. »

**Art. 21.** « La publicité à caractère politique est soumise au règlement (UE) 2024/900. L'Autorité de régulation de la communication audiovisuelle et numérique est l'autorité compétente au sens de ce règlement, sans préjudice de la compétence de la Commission nationale de l'informatique et des libertés pour les techniques de ciblage. Les manquements sont passibles d'une sanction administrative pouvant atteindre 4 % du chiffre d'affaires annuel mondial du prestataire. »

**Art. 23.** « Il est interdit à tout État étranger et à toute personne morale, quelle que soit sa nationalité, de consentir à un candidat ou à un parti politique un don, un prêt ou un avantage, direct ou indirect. Les infractions sont punies dans les conditions prévues à l'article 33. »

**Art. 24, phrase ajoutée.** « Les troubles, pressions ou violences commis dans le bureau de vote sont réprimés dans les conditions de l'article 33. Le président en dresse procès-verbal, transmis sans délai au procureur de la République. »

**Art. 29, phrase ajoutée.** « Pour les partis ne présentant des candidats qu'outre-mer, le seuil est de 1 % des suffrages exprimés dans l'ensemble des circonscriptions où ils sont présents. »

**Art. 30.** « Le contrôle des comptes porte sur la sincérité et le respect du plafond. L'inéligibilité ne peut être prononcée qu'en cas de volonté de fraude ou de manquement d'une particulière gravité aux règles de financement. »

**Art. 31.** « Tout candidat ou liste régulièrement déclaré bénéficie du droit à l'ouverture d'un compte de dépôt, sur désignation de la Banque de France, et peut saisir le médiateur du crédit aux candidats et partis. »

**Art. 33.** « I. Sont punis de deux ans d'emprisonnement et de 15 000 euros d'amende : l'achat ou la vente de suffrage, le vote multiple, l'usurpation d'identité électorale et les pressions ou troubles dans un bureau de vote.
II. Sont punis de cinq ans d'emprisonnement et de 75 000 euros d'amende : la falsification de procès-verbal, l'introduction frauduleuse de bulletins, et toute infraction du I commise par un membre du bureau ou un agent public.
III. Est puni de trois ans d'emprisonnement et de 45 000 euros d'amende le fait de méconnaître l'article 23.
IV. Est punie de 75 000 euros d'amende la diffusion d'un sondage en méconnaissance de l'article 22, ou de résultats en méconnaissance de l'article 47.
V. La juridiction peut prononcer la peine complémentaire d'inéligibilité, pour une durée maximale de dix ans, en application de l'article 131-26 du code pénal. »

**Art. 34 (réaffecté) — Dispositions transitoires.** « Les contentieux en cours demeurent régis par les règles en vigueur à leur introduction. Les renvois opérés par d'autres codes et lois vers des dispositions abrogées s'entendent des dispositions correspondantes du présent code. Un décret en Conseil d'État fixe la table de concordance et les modalités d'application dans un délai de six mois. »

**Art. 35 et 36, incise ajoutée.** « … dans la limite du nombre de sièges fixé par la loi organique. »

**Art. 42.** « Tout recours contre une élection municipale, départementale ou régionale est formé dans les cinq jours suivant la proclamation des résultats. Le tribunal administratif statue dans un délai de soixante jours à compter de l'enregistrement. À défaut, il est dessaisi et le recours est transmis au Conseil d'État. »

**Art. 47, phrase ajoutée.** « Aucun résultat, partiel ou estimé, ne peut être diffusé avant la fermeture du dernier bureau de vote en métropole. »

**Art. 54.** « Les dispositions législatives et réglementaires du code électoral antérieur sont abrogées, à l'exception des dispositions de nature organique, qui demeurent en vigueur dans les conditions de l'article 12. »

**Art. 55.** « Le présent code entre en vigueur six mois après sa promulgation. Il ne s'applique pas aux scrutins dont le premier tour a lieu dans les douze mois suivant sa promulgation, qui demeurent régis par le droit antérieur. »

---

## 3. Verdict

**55 articles actuels → 55 articles V2.** Aucun article n'est créé : l'art. 34 est réaffecté aux dispositions transitoires, 26 articles sont précisés, et la LO, l'outre-mer et la table de concordance sont assurées par renvoi.

**Failles neutralisées :**
- **Critiques (2/2) :** domaine organique (T-01) et légalité des inéligibilités (T-02).
- **Hautes (3/3) :** conformité au règl. 2024/900 et aux directives (T-03), incriminations graduées (T-04), REU, procurations et transition (T-05).
- **Risques assumés (2) :** valeur non contraignante de l'art. 51 et absence de parité en scrutin uninominal.
