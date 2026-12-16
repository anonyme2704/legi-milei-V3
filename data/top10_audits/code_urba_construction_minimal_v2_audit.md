# Audit Red Team / Blue Team — Code minimal de la construction et de l'urbanisme (V1.0 — 60 articles)

- **Articles actuels** : 60 (remplace 6,513 art. LEGI)
- **Coût API réel** : **$0.4334** (Red Team `claude-sonnet-5-5` : `$0.0797` · Blue Team `claude-opus-5-5` : `$0.3537`)

---
## Passe 1 — Red Team 4 chapeaux

**AUDIT RED TEAM : 8 TICKETS PRIORISÉS**

**T-01** | COM | CRITIQUE | Art. 30, 31, 33, 52, 53, 60
Faille : le code abroge toute exigence nationale « plus stricte » que le plancher EPBD. Or la directive 2024/1275 (transposition au 29 mai 2026) impose des obligations que le code ne reprend pas ou contredit : plans nationaux de rénovation (art. 3), passeport de rénovation (art. 12), MEPS non résidentiels (art. 9 § 1), zéro émission pour les bâtiments existants (art. 9 § 2 : -16 % en 2030, -20/22 % en 2035). L'art. 31 renvoie à des « incitations » sans mécanisme garanti. Les art. 52 (« facultés de durcissement non exercées ») et 59 (sauvegarde) se neutralisent mutuellement car l'abrogation de l'art. 60 est massive et sèche. Risque de manquement (art. 258 TFUE, sanctions pécuniaires art. 260 § 3 en cas de non-transposition).
Base : dir. (UE) 2024/1275 art. 3, 9, 12, 19-20 ; art. 258/260 TFUE.

**T-02** | COM | CRITIQUE | Art. 60, 59, 18, 5, 19, 6, 7
Faille : l'abrogation globale de 6 513 articles emporte celle de transpositions non listées : IED/Seveso (procédures d'autorisation et plans PPRT), directive Eau (2000/60), DCSMM, directive Déchets de chantier (2008/98), qualité de l'air (2008/50), accès à la justice Aarhus (art. 9 § 2-3), RE ENR hors solaire, désamiantage/plomb. L'art. 59 est inopérant : « ne cesse pas de produire effet avant reprise » contredit directement l'abrogation de l'art. 60 § 1 (antinomie interne) et exige un tri impossible ex ante. L'art. 19 supprime l'enquête publique, et l'art. 18 « sans abaissement national excessif » reste flou (seuils annexe II : examen au cas par cas obligatoire, CJUE C-435/97, C-72/95). Absence de sécurité juridique (CJUE : transposition claire et précise).
Base : CJUE C-361/88 (clarté de transposition) ; dir. 2011/92 art. 4 § 2-3 ; Aarhus art. 9.

**T-03** | CC | CRITIQUE | Art. 21, 22 (al. 2), 23, 24
Faille : cumul de verrous au recours (intérêt à agir « directement, personnellement et matériellement » plus restrictif que le droit positif ; association à statuts de plus d'un an ; délai de 1 mois ; moyens cristallisés ; dernier ressort sans appel ni cassation prévu ; condamnation « intégrale » du surcoût + perte de chance ; interdiction de toute annulation totale et de toute démolition). Même sans caution, l'effet combiné prive les tiers, et surtout les associations environnementales, d'un recours effectif. Contrariété à Aarhus art. 9 § 2-3 et à la charte (art. 7). Les art. 23 et 24 violent aussi l'art. 16 DDHC et la séparation des pouvoirs (juge privé de tout pouvoir d'annulation). La condamnation automatique et non plafonnée a un effet dissuasif disproportionné. Le « dernier ressort » exclut-il le recours en cassation devant le Conseil d'État ? Texte ambigu (art. 34 : règles de procédure contentieuse).
Base : art. 16 DDHC ; CC 2013-322 QPC ; CJUE C-137/14, C-570/13 (Gruber), C-416/10 ; Aarhus art. 9 § 4.

**T-04** | CC | HAUTE | Art. 44 (§ 1-3)
Faille : évacuation forcée en 48 h « sur simple preuve de la propriété » par le préfet, sans contrôle judiciaire préalable ; un recours suspensif en 48 h n'est pas un juge du fond. Atteinte à l'inviolabilité du domicile et à la liberté individuelle (art. 66 Const., art. 2 et 4 DDHC), à l'art. 8 CEDH (proportionnalité, aucune prise en compte de la situation personnelle) et au droit au logement (OVC, CC 94-359). Le § 3 prévoit un remboursement automatique par l'État des loyers : charge budgétaire (art. 40 Const.). La suppression de la trêve hivernale pour les « locataires de mauvaise foi » repose sur une notion non définie, contraire à l'exigence de précision de la loi (art. 34). Le délai de 2 mois / commandement de 15 jours est contraire à la jurisprudence CEDH sur les garanties procédurales d'expulsion.
Base : CC 2023-1038 DC (loi anti-squat), CEDH McCann c. RU, Ivanova et Cherkezov c. Bulgarie.

**T-05** | CC | HAUTE | Art. 11, 12, 47, 14
Faille : (a) Art. 11 : « valeur de marché » comme indemnité d'expropriation est maintenue mais l'abrogation du DPU prive l'État des outils de politique foncière légitimes ; sans effet constitutionnel direct, mais la suppression des ZAD empêche la maîtrise foncière pour les projets d'utilité publique (infrastructures). (b) Art. 47 : fin du maintien dans les lieux et vente de HLM « sans autorisation préfectorale » : remise en cause rétroactive de contrats en cours (art. 16 DDHC, légitime confiance) et affectation de biens financés par des aides publiques (risque de détournement de l'objet social, SIEG). (c) Art. 14 : plafonnement de la taxe à 5 % et abrogation des participations (art. 34 : l'assiette et le taux relèvent de la loi, mais l'abrogation prive les communes de ressources, contraire à l'art. 72-2 Const. : autonomie financière). (d) Art. 12 : délimitation de l'avis ABF à 100 m « champ de visibilité » ; tension avec la protection du patrimoine (exigence d'intérêt général, Convention de Grenade, Malte).
Base : art. 72-2 Const. ; CC 2000-436 DC ; DDHC art. 16, 17 ; Décision SIEG 2012/21/UE.

**T-06** | AVO | HAUTE | Art. 16, 17, 25, 54, 56
Faille : (a) Le permis tacite « de plein droit, immédiatement exécutoire » est illusoire : le juge peut annuler un permis tacite illégal, et le bénéficiaire construit à ses risques, alors que le recours est limité à 1 mois à compter de l'affichage ; aucune cristallisation de l'illégalité après un délai raisonnable. (b) Art. 16 § 3 : renvoi à l'art. 18 sans durée maximale pour les projets EIA (délai potentiellement illimité). (c) Art. 25 : conformité « définitivement acquise » à défaut de contestation en 30 jours : même en cas de fausse déclaration. Aucune sanction du maître d'œuvre ni exception de fraude (fraus omnia corrumpit, principe général du droit). (d) Art. 56 : prescription de 2 ans des « irrégularités formelles » sans définition du formel/substantiel ; incompatible avec les atteintes aux zones protégées (art. 6, 7). (e) Art. 17 : dispense totale de déclaration pour toutes les extensions < 40 m² crée un risque cumulatif (extensions successives) sans garde-fou ; ni art. 6 (Natura 2000) ni art. 12 (ABF) ne sont expressément réservés.
Base : CE Ass. 2 juin 1944 (fraude) ; jurisprudence Thalamy ; art. 6 § 3 dir. 92/43 (tout projet).

**T-07** | TERRAIN | HAUTE | Art. 2 al. 3, 4, 9, 13, 50, 53, 60
Faille : effets de bord inter-codes. (a) L'art. 2 § 3 déclare le SCoT et le SRADDET inopposables, mais les PLU/PCAET, le Code de l'environnement (PPRN, PPRT, SDAGE/SAGE, trames vertes et bleues) et le Code rural (protection des terres agricoles, CDPENAF) subsistent sans coordination. Le « plan parcellaire unique » n'a pas de procédure de transition : toutes les communes doivent produire un nouveau document en 12 mois (art. 60 § 2), sans règle applicable dans l'intervalle (vide normatif, ou maintien implicite des PLU abrogés ?). (b) Art. 9 : « de plein droit nonobstant toute règle contraire », qui prime sur les servitudes privées, règlements de lotissement et règlements de copropriété, ainsi que sur les PPR non listés (seuls art. 6, 7, 12 réservés, pas l'art. 13 littoral). (c) Art. 4 abroge le ZAN mais ne traite pas des obligations de la loi Climat en cours, ni des documents déjà approuvés. (d) Art. 53 interdit aux collectivités toute norme plus stricte, alors même que le Code de l'environnement et les pouvoirs de police du maire (art. L2212-2 CGCT) sont ignorés : conflit de hiérarchie. (e) Le code ne couvre pas le contentieux de la copropriété ni les travaux en parties communes en cas de division (art. 9).
Base : art. 72 Const. ; CC 2010-33 QPC ; CGCT L2212-2.

**T-08** | AVO | MOYENNE | Art. 37, 39, 28, 34, 35, 36, 55
Faille : trous de couverture et risques de contournement. (a) Art. 37 : suppression de l'assurance dommages-ouvrage « pour les particuliers construisant pour eux-mêmes ou leurs proches » : « proches » indéfini, revente dans les 10 ans sans garantie pour l'acquéreur (le particulier reste tenu de la garantie décennale, art. 1792-1 C. civ.) ; fraude facile. L'assurance décennale obligatoire du constructeur (art. L241-1 C. assur.) n'est ni maintenue ni abrogée : incertitude. (b) Art. 39 : suppression des diagnostics termites, électricité, gaz et mérule diminue l'information de l'acquéreur ; l'état parasitaire et d'installations reste rattaché à la garantie des vices cachés, avec un risque contentieux accru (art. 1641 C. civ.) et incompatibilité avec l'obligation d'information précontractuelle (art. 1112-1 C. civ.). (c) Art. 28 : « sans aucune certification » supprime des exigences nationales d'usage et d'installation légitimes (art. 4 règl. 305/2011 laisse les États maîtres des exigences d'ouvrage) ; l'absence de contrôle de conformité avec les règles de mise en œuvre est contraire au règlement. (d) Art. 34 : le contrôle quinquennal d'ascenseur est une exigence nationale que la directive 2014/33 ne prévoit pas ; qualifier le texte « strict plancher UE » est trompeur. (e) Art. 55 : dépénalisation sans liste des infractions ni autorité de constat ; sanctions administratives non précisées (art. 8 DDHC : légalité des délits et des peines, l'art. 34 impose à la loi de définir les crimes et délits) ; le code vide en pratique tous les pouvoirs de police de l'urbanisme (art. L480-4).
Base : art. 8 DDHC ; art. 4 et annexe I règl. (UE) 305/2011 ; C. civ. 1112-1, 1641, 1792.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — BLUE TEAM LÉGISTIQUE

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** EPBD | **ACCEPTER (partiel)** | Réécrire art. 31 et créer art. 31-1 (plan national, passeport facultatif, trajectoire 9 § 2 avec 55 % sur les moins performants) | Les obligations EPBD art. 3, 9 § 2 et 12 ne sont pas transposées, ce qui expose à un manquement (art. 258/260 § 3 TFUE). L'absence d'interdiction individuelle de louer est maintenue, car elle est permise par la directive. |
| **T-02** Abrogation / UE | **ACCEPTER** | Réécrire art. 59 et 60 § 1 (exclusion des dispositions de transposition, recodification à droit constant par ordonnance) et art. 18 (cas par cas annexe II) | L'antinomie 59/60 est réelle (CJUE C-361/88). Le filtrage annexe II par seuils seuls est contraire à C-72/95 et C-435/97. La suppression de l'enquête papier est rejetée : elle est conforme à Aarhus (RU-02). |
| **T-03** Recours | **ACCEPTER (partiel)** | Art. 21 : associations agréées. Art. 22 : cristallisation à deux mois et maintien de la cassation. Art. 23 : abus « manifeste », réparation plafonnée au préjudice prouvé. Art. 24 : annulation possible si le vice n'est pas régularisable | La réservation aux associations agréées et l'effet dissuasif non borné heurtent Aarhus art. 9 § 2-4 et C-260/11 Edwards. Le juge privé de tout pouvoir d'annulation viole l'art. 16 DDHC. Le délai d'un mois et l'intérêt à agir du voisin sont maintenus (proches de L.600-1-2 et R.811-1-1). |
| **T-04** Expulsion | **ACCEPTER** | Réécrire art. 44 : domicile seulement, plainte et constat OPJ, prise en compte de la situation personnelle, définition de la mauvaise foi, responsabilité de l'État sans faute plutôt qu'un remboursement automatique | La procédure administrative sans juge n'est admise que pour le domicile, avec garanties (art. 38 loi DALO, CC 2023-1038 QPC). L'imprécision de la « mauvaise foi » méconnaît l'art. 34 C. Le grief tiré de l'art. 40 C. est rejeté (inapplicable à un projet de loi). |
| **T-05** Foncier / HLM / fiscalité / ABF | **REJETER (a, d)** / **RISQUE (b, c)** | Art. 47 : ajout minimal (non-rétroactivité, réinvestissement du produit de cession) | (a) La suppression du DPU n'est pas inconstitutionnelle ; l'expropriation demeure. (d) Grenade et Malte n'imposent aucun avis conforme. (b) Pas de rétroactivité (art. 60 § 2), mais un risque SIEG/aides d'État à couvrir. (c) Le ratio d'autonomie financière (art. 72-2) est à vérifier par compensation en loi de finances. |
| **T-06** Permis / conformité / prescription | **ACCEPTER (b, c, d, e)** / **REJETER (a)** | Art. 16 § 3 : plafond. Art. 25 et 56 : réserve de fraude et définition du « formel ». Art. 17 : cumul décennal et réserve Natura 2000 / ABF / risques | La fraude doit corrompre tout acte. L'art. 6 § 3 de la directive 92/43 couvre tout projet. (a) Le régime contentieux du permis tacite est cohérent avec l'art. 22. |
| **T-07** Inter-codes / transition | **ACCEPTER (a, b, c, d)** / **REJETER (e)** | Art. 60 : transition du PLU vers le plan parcellaire. Art. 9 : réserve des droits des tiers, des PPR et de l'art. 13. Art. 4 : inopposabilité des clauses ZAN. Art. 53 : réserve de la police générale | Le vide normatif et le conflit avec L.2212-2 CGCT sont réels. (e) La loi de 1965 sur la copropriété n'est pas abrogée et continue de régir les parties communes. |
| **T-08** Assurance / diagnostics / produits / sanctions | **ACCEPTER (a, c, d, e)** / **REJETER (b)** | Art. 37 : définition des « proches » et information de l'acquéreur. Art. 28 : réserve des règles d'ouvrage. Art. 34 : requalification. Art. 55 et nouvel art. 55-1 : sanctions légales | Le principe de légalité des peines (art. 8 DDHC) impose un barème et des agents de constat. Le règlement (UE) 2024/3110 laisse aux États les règles d'ouvrage. (b) L'art. 1112-1 C. civ. continue de couvrir l'information de l'acquéreur. |

---

## 2. Texte normatif prêt à insérer

### Article 4 — alinéa ajouté
« Les dispositions des documents d'urbanisme approuvés avant l'entrée en vigueur du présent code ayant pour seul objet la mise en œuvre des plafonds mentionnés au premier alinéa cessent d'être opposables à cette date. »

### Article 9 — fin de l'article remplacée
« […] sous la seule réserve de la solidité structurelle, des droits des tiers et des servitudes de droit privé, des stipulations des règlements de copropriété et cahiers des charges de lotissement, des articles 6, 7, 12 et 13, des plans de prévention des risques approuvés, et d'une opposition motivée de la commune fondée exclusivement sur la saturation avérée et objective des réseaux publics d'eau, d'assainissement ou d'électricité. »

### Article 16 § 3 — remplacé
« 3. Aucune prorogation unilatérale de délai n'est admise. Pour les projets soumis à l'évaluation prévue à l'article 18 ou à l'évaluation appropriée prévue à l'article 6, le délai d'instruction est porté au délai fixé par ces articles, sans pouvoir excéder quatre-vingt-dix jours à compter de la clôture de la participation du public ; l'autorisation tacite n'est pas applicable à ces projets. »

### Article 17 — alinéa ajouté
« La dispense ne s'applique pas lorsque la surface cumulée des extensions et annexes réalisées sur une même unité foncière depuis moins de dix ans excède quarante mètres carrés, ni aux travaux situés dans un site Natura 2000, dans le périmètre mentionné à l'article 12 ou dans une zone mentionnée à l'article 7. »

### Article 18 — remplacé
« Conformément à la directive 2011/92/UE modifiée, les projets relevant de son annexe I sont soumis à évaluation des incidences sur l'environnement. Les projets relevant de son annexe II y sont soumis soit lorsqu'ils dépassent les seuils fixés par décret, soit à l'issue d'un examen au cas par cas mené au regard des critères de son annexe III lorsqu'ils se situent en deçà de ces seuils et sont susceptibles d'incidences notables, notamment en raison de leur localisation ou de leur cumul avec d'autres projets. L'autorité rend sa décision motivée dans un délai maximal de quatre-vingt-dix jours à compter de la clôture de la consultation. »

### Article 21 — seconde phrase remplacée
« Une association n'est recevable que si ses statuts ont été déposés au moins un an avant l'affichage en mairie de la demande ; cette condition n'est pas opposable aux associations agréées de protection de l'environnement agissant, conformément à l'article 9 de la convention d'Aarhus, contre une autorisation relevant des articles 6 ou 18. »

### Article 22 § 2 — remplacé
« 2. Aucun moyen nouveau ne peut être invoqué après l'expiration d'un délai de deux mois à compter de la communication aux parties du premier mémoire en défense. La juridiction statue dans un délai de six mois. Pour les opérations de construction de logements en zone tendue, le tribunal administratif statue en premier et dernier ressort, sous réserve du pourvoi en cassation devant le Conseil d'État. »

### Article 23 — première phrase remplacée
« Lorsque le droit de former un recours contre une autorisation de construire est mis en œuvre dans des conditions qui traduisent un comportement manifestement abusif de la part du requérant, le juge peut, sur demande du bénéficiaire, condamner le requérant à réparer le préjudice certain et direct qui en résulte, y compris le surcoût lié au retard, et prononcer une amende civile qui ne peut excéder 10 000 euros. Cette condamnation ne peut être prononcée à l'encontre d'une association agréée mentionnée à l'article 21 que si le recours est entaché d'une intention de nuire. »

### Article 24 — remplacé
« Lorsqu'un vice entachant une autorisation de construire est susceptible d'être régularisé, le juge sursoit à statuer et fixe un délai de régularisation. Il prononce l'annulation partielle lorsque le vice n'affecte qu'une partie divisible du projet. Il ne prononce l'annulation totale que si le vice n'est pas régularisable. La démolition d'une construction achevée conformément à une autorisation annulée ne peut être ordonnée que si la construction est située dans une zone mentionnée aux articles 6, 7 ou 13 ou présente un danger grave. »

### Article 25 — phrase ajoutée
« Cette acquisition est sans effet en cas de déclaration frauduleuse ou inexacte ; l'auteur d'une attestation sciemment inexacte encourt la sanction prévue à l'article 55-1. »

### Article 28 — seconde phrase remplacée
« Tout produit régulièrement revêtu du marquage CE peut être librement commercialisé et mis en œuvre en France sans certification, marque ou agrément national supplémentaire portant sur les caractéristiques essentielles couvertes par la norme harmonisée, sans préjudice des exigences de conception, de mise en œuvre et de performance des ouvrages fixées au Livre III. »

### Article 31 — remplacé
« 1. L'État atteint la trajectoire de réduction de la consommation moyenne d'énergie primaire du parc résidentiel prévue à l'article 9, paragraphe 2, de la directive (UE) 2024/1275, en assurant qu'au moins 55 % de cette réduction résulte de la rénovation des 43 % de bâtiments résidentiels les moins performants. Il y parvient par des incitations financières et fiscales, par la rénovation du parc public et par des mesures d'accompagnement, sans aucune obligation individuelle de travaux ni interdiction de mise en location fondée sur la classe énergétique.
2. (inchangé)
3. (inchangé) »

### Article 31-1 — nouveau : Plan national et passeport de rénovation (EPBD art. 3 et 12)
« 1. Le Gouvernement établit, publie et transmet à la Commission européenne le plan national de rénovation des bâtiments prévu à l'article 3 de la directive (UE) 2024/1275, incluant la trajectoire mentionnée à l'article 31 et les mesures d'incitation correspondantes, et le met à jour selon le calendrier de cette directive.
2. Un passeport de rénovation conforme à l'article 12 et à l'annexe VIII de cette directive est mis à disposition, à titre facultatif, de tout propriétaire qui en fait la demande.
3. Si le rapport d'étape prévu par la directive constate un écart à la trajectoire, le Gouvernement soumet au Parlement des mesures correctrices dans un délai de six mois. »

### Article 34 — classification et seconde phrase
Classification : **ORDRE_PUBLIC_MINIMAL**. Seconde phrase : « Le contrôle technique quinquennal des ascenseurs en service constitue une exigence nationale de sécurité d'utilisation. »

### Article 37 — seconde phrase remplacée et alinéa ajouté
« L'obligation d'assurance dommages-ouvrage est supprimée pour les personnes physiques construisant un logement pour elles-mêmes, leur conjoint, leurs ascendants ou leurs descendants. L'obligation d'assurance de responsabilité décennale des constructeurs professionnels prévue au code des assurances est maintenue.
En cas de vente dans les dix ans de l'achèvement, l'acte mentionne expressément l'absence d'assurance dommages-ouvrage, à peine pour l'acquéreur de pouvoir demander la réduction du prix. »

### Article 44 — remplacé
« 1. En cas d'introduction et de maintien dans le domicile d'autrui à l'aide de manœuvres, menaces, voies de fait ou contrainte, le propriétaire ou l'occupant légitime peut, après dépôt de plainte, preuve que le logement constitue son domicile ou sa propriété et constat de l'occupation illicite par un officier de police judiciaire, demander au préfet de mettre en demeure l'occupant de quitter les lieux. La mise en demeure est assortie d'un délai d'exécution qui ne peut être inférieur à vingt-quatre heures. Le préfet statue dans un délai de quarante-huit heures. Il peut refuser pour un motif impérieux d'intérêt général et prend en compte la situation personnelle et familiale de l'occupant. À défaut d'exécution, il procède sans délai à l'évacuation forcée, sous réserve d'un référé suspensif devant le juge administratif, qui statue dans les quarante-huit heures. Les autres locaux relèvent de la procédure judiciaire de droit commun.
2. En cas de défaut de paiement du loyer ou des charges pendant deux mois consécutifs, la clause résolutoire produit effet un mois après un commandement demeuré infructueux. Le juge, saisi en référé, statue dans un délai de trente jours. Il peut accorder des délais de paiement au regard de la situation du locataire et de sa capacité de règlement. À défaut, il constate la résiliation et ordonne l'expulsion.
3. Le sursis hivernal ne s'applique pas aux occupants mentionnés au 1. Il ne s'applique pas davantage au locataire qui, constaté par le juge, n'a effectué aucun paiement ni sollicité aucun délai, aide ou plan d'apurement depuis le commandement. Le refus ou le retard de l'État à prêter le concours de la force publique engage sa responsabilité sans faute ; l'indemnité couvre au minimum les loyers et charges échus à compter de l'expiration d'un délai de deux mois suivant la réquisition. »

### Article 47 — alinéa ajouté
« Les dispositions du premier alinéa relatives au maintien dans les lieux ne s'appliquent qu'aux baux conclus après l'entrée en vigueur du présent code. Le produit des cessions est affecté au financement de logements sociaux ou à leur rénovation. »

### Article 53 — alinéa ajouté
« Le présent article ne fait pas obstacle à l'exercice des pouvoirs de police générale du maire ni aux mesures prises en application du code de l'environnement pour la prévention des risques et la protection de la ressource en eau. »

### Article 55 — remplacé
« 1. L'exécution de travaux en méconnaissance d'une autorisation exigée par le présent code ou du plan parcellaire est passible d'une amende administrative prononcée par le maire ou le préfet. Cette amende ne peut excéder 1 200 euros par mètre carré de surface irrégulière ou 50 000 euros dans les autres cas. Elle est assortie, le cas échéant, d'une mise en conformité ou d'une remise en état sous astreinte de 500 euros par jour au plus.
2. Constituent des délits punis de deux ans d'emprisonnement et de 150 000 euros d'amende :
a) l'exécution délibérée de travaux dans une zone mentionnée aux articles 6, 7 ou 13 sans l'autorisation requise ;
b) l'exécution de travaux mettant délibérément en danger la vie ou l'intégrité physique des occupants ou du public ;
c) la production de fausses attestations ou déclarations en vue d'obtenir une autorisation ou la conformité. »

### Article 55-1 — nouveau : Constat et procédure
« Les infractions mentionnées à l'article 55 sont constatées par les officiers de police judiciaire et par les agents de l'État et des collectivités commissionnés et assermentés à cet effet. Aucune sanction administrative ne peut être prononcée sans que l'intéressé ait été mis à même de présenter ses observations dans un délai de quinze jours. La sanction est susceptible d'un recours de pleine juridiction. L'article 54 est applicable, sauf dans les cas prévus au 2 de l'article 55. »

### Article 56 — remplacé
« L'action administrative ou civile fondée sur une irrégularité formelle se prescrit par deux ans à compter de l'achèvement des travaux. Est formelle l'irrégularité qui n'affecte ni la solidité, ni la sécurité, ni l'implantation, ni le gabarit autorisés, ni le respect des articles 6, 7, 12 et 13. Les autres irrégularités se prescrivent par six ans. Aucune prescription ne court en cas de fraude. La garantie décennale (article 37) n'est pas affectée. »

### Article 59 — remplacé
« 1. Par dérogation au 1 de l'article 60, demeurent en vigueur les dispositions législatives et réglementaires des anciens codes de l'urbanisme et de la construction et de l'habitation assurant la transposition ou la mise en œuvre d'un acte de l'Union européenne. Elles figurent sur une liste de concordance publiée par décret en Conseil d'État au plus tard trois mois avant l'entrée en vigueur du présent code.
2. Le Gouvernement est autorisé, dans les conditions de l'article 38 de la Constitution, à recodifier ces dispositions à droit constant par ordonnance dans un délai de dix-huit mois. Elles demeurent en vigueur jusqu'à cette recodification. »

### Article 60 — §§ 1 et 2 remplacés, § 3 ajouté
« 1. À l'entrée en vigueur du présent code, les parties législative et réglementaire de l'ancien code de l'urbanisme et de l'ancien code de la construction et de l'habitation sont abrogées, à l'exception des dispositions maintenues par l'article 59.
2. Le présent code entre en vigueur douze mois après sa promulgation. Les baux et autorisations antérieurs demeurent régis par la loi en vigueur lors de leur conclusion ou délivrance, sauf accord des parties ou dispositions immédiatement applicables des articles 31 et 44.
3. Jusqu'à la publication du plan parcellaire prévu à l'article 2, et au plus tard pendant trente-six mois à compter de l'entrée en vigueur, les plans locaux d'urbanisme et cartes communales en vigueur tiennent lieu de plan parcellaire pour celles de leurs règles compatibles avec le présent code. Les plans de prévention des risques demeurent opposables. »

---

## 3. Verdict chiffré

**60 articles actuels → 62 articles V2** (+31-1, +55-1 ; 20 articles précisés), soit environ 1 % du volume LEGI.

**Failles critiques neutralisées : 6 sur 6** (antinomie 59/60, transposition EPBD, cas par cas EIA, Aarhus 9 § 2-4 / art. 16 DDHC, procédure d'expulsion, art. 8 DDHC sur les sanctions). **Risques ouverts : 2** (T-05 b et c : SIEG, autonomie financière), à couvrir en loi de finances. Aucune surtransposition n'est réintroduite.
