# Audit Red Team / Blue Team — Code de commerce minimal (V1.0 → V2.0)

- **Articles V1.0 → V2.0** : `151 → 151` articles (remplace `7 246` art. LEGI)
- **Méthode** : Audit juridique interne 4 chapeaux (Conseil constitutionnel, Commission européenne, Avocat contentieux, Praticien terrain) + arbitrage Blue Team sans réintroduction de bureaucratie.

---

## Passe 1 — Red Team 4 chapeaux

**T-01 | CC | CRITIQUE | Art. 123 § 5**
Faille : incompétence négative et atteinte à la séparation des pouvoirs (art. 34 et 38 Const.). L'article 123 § 5 habilite un décret en Conseil d'État à suspendre, pour un an renouvelable indéfiniment par périodes de six mois, l'application de dispositions législatives régissant les obligations civiles et commerciales (obligation de déclarer la cessation des paiements, actions révocatoires de l'art. 137, comités de créanciers de l'art. 139, responsabilité civile des dirigeants de l'art. 143 § 2), sans ratification parlementaire ni plafond de durée totale (risque R56-16).
Base : art. 34 et 38 Const. ; principe d'interdiction de suspendre la loi par décret sans ratification législative.

**T-02 | CC | CRITIQUE | Art. 76 § 8 & Art. 146 § 5**
Faille : contradiction interne et incompétence négative (art. 34 Const.). L'article 76 § 8 dispose que les actes délégués futurs de la Commission modifiant les seuils de la directive 2013/34/UE remplacent « de plein droit » les montants légaux des articles 76, 80, 90 et 92. Or : (a) cela contredit frontalement l'article 146 § 5, qui impose des renvois statiques aux directives ; (b) une directive déléguée n'a pas d'effet direct horizontal et ne peut modifier automatiquement des obligations légales assorties de sanctions (art. 89), tout en laissant incertaine la date d'effet sur les exercices en cours (risque R4-01).
Base : art. 34 Const. ; art. 288 TFUE ; cohérence interne avec art. 146 § 5.

**T-03 | CC / AVO | CRITIQUE | Art. 73 § 2, Art. 89 § 3 & Art. 105 § 2**
Faille : (a) Risque de cumul disproportionné de sanctions (*non bis in idem*, art. 8 DDHC) : pour un même manquement (défaut de dépôt des comptes dans le délai de l'art. 85), l'article 73 § 2 (amende administrative du teneur du registre jusqu'à 15 000 €) et l'article 89 § 3 (amende civile judiciaire jusqu'à 50 000 € / 500 000 € ou 1 % du CA) s'appliquent « sans préjudice » l'un de l'autre sans règle de plafonnement du cumul (risque R4-10).
(b) Garanties constitutionnelles lacunaires à l'article 105 § 2 (devoir de vigilance) : les pouvoirs d'inspection et de sanction (jusqu'à 3 % du CA mondial consolidé) conférés à l'AMF et à l'ACPR ne mentionnent ni l'autorisation préalable du juge des libertés et de la détention (JLD) pour les saisies forcées ou visites domiciliaires (art. 66 Const.), ni le secret professionnel de l'avocat, ni la séparation des fonctions d'enquête et de jugement après procédure contradictoire (art. 16 DDHC).
Base : art. 8 et 16 DDHC ; art. 66 Const. ; Cons. const. 89-260 DC ; Cons. const. 2012-280 QPC ; Cons. const. 2014-453/454 QPC.

**T-04 | AVO | HAUTE | Art. 143 § 1 et § 2**
Faille : risque de double indemnisation du même préjudice collectif de la masse. L'article 143 fait coexister la responsabilité pour insuffisance d'actif (§ 1, faute caractérisée) et la responsabilité pour retard de déclaration de cessation des paiements (§ 2, incluant la simple négligence au titre de l'art. 42 dir. 2026/799) sans exclure le cumul des sommes allouées à la masse pour un même préjudice (risque R56-09), en tension avec le principe de réparation intégrale sans peine privée de l'article 148 § 4.
Base : principe de réparation intégrale ; cohérence avec art. 148 § 4.

**T-05 | TERRAIN / COM | HAUTE | Art. 150 § 6 & Art. 151 § 3 b)**
Faille : vide transitoire d'application. (a) L'article 150 ne prévoit pas l'inscription de plein droit sur la liste de l'article 121 des administrateurs et mandataires judiciaires en exercice, créant un risque de blocage immédiat des nouvelles procédures collectives dès l'entrée en vigueur (risque R56-14), ni le maintien du régime comptable et fiscal des réserves de réévaluation constituées avant l'abrogation de la réévaluation libre (risque R4-12). (b) L'article 151 § 3 b) ne sécurise pas la date limite de transposition de la directive (UE) 2026/470 (19 mars 2027, risque R4-03).
Base : art. 16 DDHC (sécurité juridique) ; dir. (UE) 2026/470, art. 5.

**T-06 | COM | HAUTE | Art. 30 § 4**
Faille : effectivité et caractère dissuasif des sanctions du règlement (UE) 2019/1150 (plateformes B2B). L'article 30 § 4 se limite à l'action en cessation sous astreinte et à la réparation du préjudice prouvé, sans aucune sanction pécuniaire en cas de manquement grave ou de violation d'une injonction, exposant la France à un grief d'insuffisance au titre de l'article 15 du règlement (risque R12-06).
Base : règl. (UE) 2019/1150, art. 15.

---

## Passe 2 — Arbitrage & Amendements Blue Team

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Encadrer art. 123 § 5 | Impose le dépôt d'un projet de loi de ratification dans le mois (à peine de caducité) et plafonne à deux ans la durée totale de suspension sans nouvelle loi, préservant l'art. 34 Const. et l'art. 52 dir. 2026/799. |
| **T-02** | **ACCEPTER** | Réécrire art. 76 § 8 | Remplace la modification « de plein droit » par un décret constatant les nouveaux seuils délégués et précisant le premier exercice d'application, résolvant la contradiction avec l'art. 146 § 5. |
| **T-03** | **ACCEPTER** | Compléter art. 89 § 3 et art. 105 § 2 | Inscrit le plafonnement du cumul des amendes des art. 73 et 89 pour un même manquement (art. 8 DDHC) et les garanties JLD / secret avocat / séparation enquête-sanction / contradictoire à l'art. 105 § 2. |
| **T-04** | **ACCEPTER** | Compléter art. 143 § 2 | Exclut expressément le cumul des condamnations au profit de la masse au titre des § 1 et § 2 pour la réparation d'un même préjudice. |
| **T-05** | **ACCEPTER** | Compléter art. 150 § 6 et art. 151 § 3 b) | Inscrit de plein droit les administrateurs et mandataires judiciaires en exercice sur la liste de l'art. 121, sécurise les réserves de réévaluation existantes et fixe l'entrée en vigueur du titre II du livre IV au plus tard le 19 mars 2027. |
| **T-06** | **ACCEPTER** | Compléter art. 30 § 4 | Ouvre au juge saisi une amende civile plafonnée (100 000 € ou 1 % du CA français) en cas de manquement grave ou de méconnaissance d'une injonction, sans créer aucune bureaucratie administrative. |

### Synthèse des modifications appliquées en V2.0
- **8 articles amendés** : art. 30, 76, 89, 105, 123, 143, 150, 151.
- **Volume** : `151 → 151` articles (-97,92 % par rapport aux 7 246 articles abrogés).
