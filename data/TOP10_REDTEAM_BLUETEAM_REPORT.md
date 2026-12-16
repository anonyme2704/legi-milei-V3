# Rapport Consolidé Top 10 — Red Team (Sonnet 5.5) + Blue Team (Opus 5.5)

- **Date** : 2026-12-16 12:37
- **Codes audités** : **10 / 10** (`0` erreur)
- **Coût API total réel** : **$4.1841** (moyenne **$0.418 / code**)

| # | Code minimal | Art. actuels | RT (`Sonnet 5.5`) | BT (`Opus 5.5`) | Total USD | Dossier complet |
|---:|---|---:|---:|---:|---:|---|
| 1 | **Code de la santé publique minimal (V1.0 — 60 articles)** | 60 | $0.0927 | $0.4559 | **$0.5486** | `data/top10_audits/code_sante_minimal_v2_audit.md` |
| 2 | **Code rural et de la pêche maritime minimal (V1.0 — 55 articles)** | 55 | $0.0726 | $0.2932 | **$0.3658** | `data/top10_audits/code_rural_minimal_v2_audit.md` |
| 3 | **Code des transports minimal (V1.0 — 60 articles)** | 60 | $0.0704 | $0.4453 | **$0.5157** | `data/top10_audits/code_transports_minimal_v2_audit.md` |
| 4 | **Code de la sécurité sociale minimal (V1.0 — 60 articles)** | 60 | $0.0720 | $0.2838 | **$0.3558** | `data/top10_audits/code_secu_minimal_v2_audit.md` |
| 5 | **Code général des impôts & procédures fiscales minimal (V1.0 — 60 articles)** | 60 | $0.0773 | $0.2752 | **$0.3525** | `data/top10_audits/code_cgi_minimal_v2_audit.md` |
| 6 | **Code civil minimal** | 90 | $0.0761 | $0.2564 | **$0.3325** | `data/top10_audits/code_civil_minimal_v2_audit.md` |
| 7 | **Code pénal minimal** | 80 | $0.0773 | $0.3523 | **$0.4296** | `data/top10_audits/code_penal_minimal_v2_audit.md` |
| 8 | **Code de procédure pénale minimal** | 80 | $0.0709 | $0.3600 | **$0.4309** | `data/top10_audits/code_proc_pen_minimal_v2_audit.md` |
| 9 | **Code de l'environnement minimal (V1.0 — 60 articles)** | 60 | $0.0773 | $0.3420 | **$0.4193** | `data/top10_audits/code_environnement_minimal_v2_audit.md` |
| 10 | **Code minimal de la construction et de l'urbanisme (V1.0 — 60 articles)** | 60 | $0.0797 | $0.3537 | **$0.4334** | `data/top10_audits/code_urba_construction_minimal_v2_audit.md` |

---
## Synthèse rapide par code (verdicts Blue Team)

### Code de la santé publique minimal (V1.0 — 60 articles) (`code_sante_minimal`)

> Sous réserve de l'article 59-1, la partie législative du code de la santé publique est abrogée. Les dispositions réglementaires prises pour son application demeurent en vigueur, en tant qu'elles ne sont pas contraires au présent code, jusqu'à leur abrogation expresse par décret.

**Article 60** (ajout)

> Les dispositions relatives aux agences régionales de santé entrent en vigueur à la date fixée à l'article 58.

### B.

### Code rural et de la pêche maritime minimal (V1.0 — 55 articles) (`code_rural_minimal`)
Aucun article nouveau n'est nécessaire : toutes les corrections sont absorbées par réécriture.

---

## 3. Verdict

**55 articles actuels → 55 articles V2** (24 articles réécrits ou complétés, 0 ajout).
**6 failles critiques ou hautes neutralisées** (T-01, T-02, T-03, T-04, T-06, T-07) et une moyenne (T-08). T-05 est versé au registre des risques résiduels sous la référence **R-RUR-06**. Le texte reste libéral et ne contient aucune surtransposition réintroduite.

### Code des transports minimal (V1.0 — 60 articles) (`code_transports_minimal`)
### Article 57 (remplacé)
> « Les concessions et contrats de service public en cours demeurent régis par leurs stipulations jusqu'à leur terme. Ils peuvent toutefois être modifiés dans les conditions du code de la commande publique et sont soumis aux dispositions d'ordre public du présent code et du droit de l'Union européenne. Les personnels en poste conservent les garanties définies au II de l'article 50 ter. »

### Article 59 (remplacé)
> « I. Le code des transports, dans ses parties législative et réglementaire, est abrogé.
>
> II. Demeurent en vigueur jusqu'à l'entrée en vigueur de la loi qui les remplace :
> - 1° les dispositions instituant et organisant l'Autorité de régulation des transports, l'Établissement public de sécurité ferroviaire, la société SNCF et ses filiales, Voies navigables de France,

### Code de la sécurité sociale minimal (V1.0 — 60 articles) (`code_secu_minimal`)

**60 articles actuels → 62 articles V2** (+ art. 61 et 62 ; 19 articles précisés, aucune strate bureaucratique ajoutée).

**Failles critiques neutralisées : 3/3.** Il s'agit de la forme LFSS et de l'art. 34 C, des droits acquis au regard de la DDHC et du P1, et du dispositif de concurrence UE (SIEG). **Failles hautes : 3/3 corrigées.**

**Risques résiduels à documenter :**
- **R-SECU-06** : déserts médicaux et dépassements d'honoraires (choix politique assumé).
- **R-SECU-07** : absence de droits familiaux compensatoires dans la retraite (conforme à la directive 79/7, exposé politiquement).

### Code général des impôts & procédures fiscales minimal (V1.0 — 60 articles) (`code_cgi_minimal`)

---

## 3. Verdict chiffré

**60 articles actuels → 63 articles V2** (+3 : art. 29 bis, 55 bis et 59 bis ; 19 articles précisés).

**13 failles critiques neutralisées** : énumération CSG/CRDS, bouclier opérant, quatre infractions UE (TVA, mère-filiale, ATAD 2, Pilier 2), immunité du rescrit, GAAR, ordre des juridictions, non bis in idem, vide de sanctions, incompétence négative locale, vide transitoire. Deux risques restent suivis (art. 33 ViDA, art. 52 sursis) ; aucune surtransposition n'a été introduite.

### Code civil minimal (`code_civil_minimal`)
**Nouvel art. 92 — Concordance et transition**
> Une table de concordance entre les articles abrogés et ceux du présent code est annexée à la loi de promulgation et publiée en données ouvertes. Les baux en cours demeurent régis par la loi ancienne jusqu'à leur prochain renouvellement ou tacite reconduction.

## 3. Verdict chiffré

`90 articles actuels -> 92 articles V2` : 2 nouveaux articles (91, 92), 22 articles modifiés et 0 réintroduction bureaucratique. Les tickets T-02 et T-04 sont rejetés au fond.

Six failles critiques ou hautes sont neutralisées : expulsion sans juge (T-01), infraction aux directives consommateurs (T-03), rupture avec les codes du travail et de commerce (T-05), règles Rome I et règlements familiaux (T-06), vide de renvois inter-codes (T-07) et nullité de la GPA ou abus du mandat de protection (T-08). Restent en RISQUE : le clawback successoral par des États tiers et la filiation en PMA.

### Code pénal minimal (`code_penal_minimal`)
**80 articles actuels → 84 articles V2** (+4 : art. 3-1, 19-1, 72-1 et 79-1) ; environ 30 articles sont précisés sans création de structure nouvelle.

**Failles critiques neutralisées : 8/8 tickets traités.** Sont couverts les 3 critiques constitutionnels (vide d'abrogation, légalité, automatismes d'exécution) et les 3 manquements UE (2024/1203, 2017/541 et 2011/36, décision-cadre 2008/913).

Risques résiduels assumés :
- tentative de tout délit (art. 6) ;
- présomption de légitime défense (art. 9, risque contentieux CEDH faible) ;
- capacité carcérale, renvoyée au recours prévu par le CPP.

### Code de procédure pénale minimal (`code_proc_pen_minimal`)

## 3. Verdict

**80 articles actuels -> 83 articles V2** : 3 articles nouveaux (21-1, 30-1, 79-1) et 41 articles précisés, sans ajout de commission, de formulaire ou de formalité non imposée par la Constitution, la Convention européenne des droits de l'homme ou le droit de l'Union.

**8 failles critiques et hautes sur 8 neutralisées** : automatismes de détention, avocat en garde à vue, nullités d'ordre public, transposition UE et dir. 2016/680, infiltration et provocation, vide d'abrogation, visioconférence sans consentement, aliénation des avoirs avant jugement. Restent hors périmètre de cette passe :
- le contrôle du respect des délais de recours ;
- le RISQUE (non bloquant) lié à la « réponse systématique » de l'art. 2, résiduel après reformulation et à documenter en **RISK-CPP-04**.

### Code de l'environnement minimal (V1.0 — 60 articles) (`code_environnement_minimal`)
>
> Un décret en Conseil d'État procède dans un délai de douze mois aux adaptations rédactionnelles nécessaires, notamment dans les codes de l'urbanisme, de l'énergie, rural et des transports.

## 3. Verdict

`60 articles actuels -> 63 articles V2`. 21 articles sont réécrits, 3 articles sont créés, et 1 article est signalé hors ticket (art. 39).

Les 7 failles critiques ou hautes sont neutralisées : Charte art. 3 à 5 et 7, transposition UE (autorités et sanctions), nucléaire, air, espèces protégées, ICPE/MCP et Aarhus. Le seul risque résiduel est l'effet in mitius de la dépénalisation (art. 8 DDHC), atténué par l'art. 62.

### Code minimal de la construction et de l'urbanisme (V1.0 — 60 articles) (`code_urba_construction_minimal`)

---

## 3. Verdict chiffré

**60 articles actuels → 62 articles V2** (+31-1, +55-1 ; 20 articles précisés), soit environ 1 % du volume LEGI.

**Failles critiques neutralisées : 6 sur 6** (antinomie 59/60, transposition EPBD, cas par cas EIA, Aarhus 9 § 2-4 / art. 16 DDHC, procédure d'expulsion, art. 8 DDHC sur les sanctions). **Risques ouverts : 2** (T-05 b et c : SIEG, autonomie financière), à couvrir en loi de finances. Aucune surtransposition n'est réintroduite.

