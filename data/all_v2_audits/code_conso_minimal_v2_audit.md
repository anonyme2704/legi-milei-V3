# Audit Red Team / Blue Team — Code de la consommation minimal (V1.4 → V2.0)

- **Articles V1.4 → V2.0** : `77 → 78` articles (remplace `1 928` art. LEGI)
- **Méthode** : Audit juridique interne 4 chapeaux (Conseil constitutionnel, Commission européenne, Avocat contentieux, Praticien terrain) + arbitrage Blue Team sans réintroduction de bureaucratie.

---

## Passe 1 — Red Team 4 chapeaux

**T-01 | CC | CRITIQUE | Art. 68, 69**
Faille : violation frontale du principe de légalité des délits et des peines (art. 8 DDHC) et incompétence négative du législateur (art. 34 Const.).
(a) L'article 68 § 1 prévoit des amendes administratives pour tous les manquements au code, mais le § 3 ne fixe un plafond (4 % du CA ou 2 M€) que pour les infractions de grande ampleur faisant l'objet d'une action coordonnée au titre du règlement (UE) 2017/2394 : pour tous les autres manquements nationaux, **aucun plafond légal d'amende administrative** n'est fixé, pas plus que les garanties de procédure contradictoire et de recours de pleine juridiction.
(b) L'article 69 § 1 crée un délit pénal de tromperie intentionnelle dangereuse pour la santé humaine ou animale **sans fixer aucune peine** (ni emprisonnement, ni amende), ce qui rend l'incrimination inapplicable et inconstitutionnelle.
Base : art. 8 et 16 DDHC ; art. 34 Const. ; Cons. const. 88-248 DC ; Cons. const. 2012-266 QPC.

**T-02 | CC / AVO | CRITIQUE | Art. 66**
Faille : l'article 66 confère à l'autorité administrative des pouvoirs d'« inspections sur place », d'accès aux documents et de « retrait de contenus ou restriction d'accès à une interface en ligne » sans aucune garantie légale : absence d'autorisation préalable du juge des libertés et de la détention (JLD) pour les visites dans des locaux à usage d'habitation ou saisies forcées (art. 66 Const., inviolabilité du domicile), absence de protection du secret professionnel de l'avocat, et absence de recours juridictionnel en référé contre le blocage d'interfaces en ligne (art. 11 et 16 DDHC).
Base : art. 66 Const. ; art. 2, 11 et 16 DDHC ; Cons. const. 83-164 DC ; Cons. const. 2013-679 DC.

**T-03 | AVO | HAUTE | Art. 57, 76**
Faille : lacune de sanction civile en matière d'usure. L'article 57 définit le prêt usuraire et le plafond des frais de défaillance (8 %), mais l'article 76 § 2 ne renvoie qu'aux articles 52 à 56 et 59 (omettant l'article 57), et l'article 69 dépénalise l'usure. Aucune règle explicite ne prévoit l'imputation ou la restitution des intérêts perçus au-delà du taux usuraire.
Base : art. 31 dir. (UE) 2023/2225 (caractère effectif de la prévention des taux excessifs) ; sécurité juridique.

**T-04 | CC / COM | HAUTE | Art. 14, 74, 77**
Faille : (a) L'article 14 § 1 procède à un renvoi dynamique (« dans sa rédaction en vigueur ») à l'annexe I de la directive 2005/29/CE, alors que sa méconnaissance est sanctionnée par les amendes administratives de l'article 68 : une directive n'est pas directement applicable aux particuliers (art. 288 TFUE) et un renvoi dynamique à des modifications futures heurte la légalité des sanctions (art. 8 DDHC) et l'intelligibilité de la loi (Cons. const. 99-421 DC). (b) L'article 77 § 1 maintient en vigueur toute transposition UE non reprise sans prévoir la publication d'un tableau de recensement, ce qui nuit à l'accessibilité du droit.
Base : art. 8 DDHC ; art. 34 Const. ; Cons. const. 99-421 DC ; art. 288 TFUE.

**T-05 | TERRAIN | HAUTE | Art. 61, 77**
Faille : vide transitoire d'abrogation et omission de l'outre-mer. (a) L'article 61 supprime les commissions administratives de surendettement (302 articles du Livre VII) sans aucun régime transitoire pour les dossiers en cours d'instruction, les plans conventionnels et les mesures imposées en cours d'exécution. (b) L'article 77 ne règle pas le sort des enquêtes, procédures de sanction administrative, médiations et actions de groupe en cours à la date d'entrée en vigueur. (c) Aucune disposition ne précise l'applicabilité outre-mer (art. 73 et 74 Const., Nouvelle-Calédonie).
Base : art. 16 DDHC (sécurité juridique) ; art. 73, 74 et 77 Const.

**T-06 | COM | HAUTE | Art. 39**
Faille : l'article 39 § 1 instaure une présomption de caractère raisonnable du délai de 30 jours pour la réparation ou le remplacement. Sans mention explicite du caractère réfragable de cette présomption au regard de la nature du bien ou de l'usage recherché, le texte risque d'être jugé trop rigide par rapport à l'article 14 § 1 b) de la directive (UE) 2019/771.
Base : art. 14 § 1 b) dir. (UE) 2019/771.

---

## Passe 2 — Arbitrage & Amendements Blue Team

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Compléter art. 68 et art. 69 | Fixe le plafond légal des amendes administratives nationales (15 000 € personne physique / 75 000 € personne morale, ou 2 % du CA en cas de manquement grave ou répété), les garanties du contradictoire et du recours de pleine juridiction, ainsi que les peines exactes du délit de tromperie dangereuse (5 ans et 300 000 € ou 10 % du CA). |
| **T-02** | **ACCEPTER** | Ajouter un § 4 à l'art. 66 | Encadre les visites domiciliaires et saisies forcées (autorisation préalable du JLD), protège le secret professionnel de l'avocat et garantit un recours effectif en référé contre les mesures de blocage en ligne. |
| **T-03** | **ACCEPTER** | Compléter art. 57 | Prévoit l'imputation de plein droit et la restitution des perceptions excédant le plafond légal d'usure ou de frais de défaillance, sans préjudice de l'amende administrative. |
| **T-04** | **ACCEPTER** | Préciser art. 14 § 1 et art. 77 § 1 | Remplace le renvoi dynamique par un renvoi figé (« dans sa rédaction issue de la directive (UE) 2024/825 ») et prévoit la publication par décret du tableau des dispositions maintenues et des annexes consolidées. |
| **T-05** | **ACCEPTER** | Créer art. 78 (nouveau) | Organise la continuité des plans et dossiers de surendettement en cours, des enquêtes/sanctions/actions de groupe pendantes, et précise l'applicabilité outre-mer (art. 73 et 74 Const.). |
| **T-06** | **ACCEPTER** | Préciser art. 39 § 1 | Précise que la présomption de 30 jours est réfragable (« sauf preuve contraire tenant à la nature du bien ou à l'usage recherché par le consommateur »). |

### Synthèse des modifications appliquées en V2.0
- **7 articles amendés** : art. 14, 39, 57, 66, 68, 69, 77.
- **1 article ajouté** : art. 78 (dispositions transitoires et application outre-mer).
- **Volume** : `77 → 78` articles (-95,95 % par rapport aux 1 928 articles abrogés).
