# Audit Red Team / Blue Team — Code unique des activités réglementées minimal (V1.0 → V2.0)

- **Articles V1.0 → V2.0** : `55 → 56` articles (remplace `4 995` art. LEGI — Artisanat, Tourisme, Sport & Cinéma)
- **Méthode** : Audit juridique interne 4 chapeaux (Conseil constitutionnel, Commission européenne, Avocat contentieux, Praticien terrain) + arbitrage Blue Team sans réintroduction de bureaucratie.

---

## Passe 1 — Red Team 4 chapeaux

**T-01 | CC | CRITIQUE | Art. 6, 45, 51, 55**
Faille : (a) L'article 45 interdit de lever toute taxe affectée « hors d'une loi de finances et sans justification budgétaire annuelle » : une loi ordinaire ne peut réserver à la loi de finances la création d'impositions (seule l'affectation à un tiers relève de la loi de finances au titre de l'art. 36 LOLF) ni lier le législateur futur. (b) L'article 55 auto-qualifie le code comme relevant « intégralement du domaine de la loi ordinaire » : qualification sans portée normative qui ne lie pas le Conseil constitutionnel et ne modifie pas le partage des articles 34 et 37 de la Constitution. (c) L'article 6 prétend interdire au législateur futur d'adopter une loi sans évaluation préalable de proportionnalité : une loi ordinaire ne peut imposer de condition de procédure à une loi future hors loi organique. (d) L'article 51 gagnerait à réserver l'habilitation législative expresse.
Base : art. 34, 37, 39 Const. ; art. 36 LOLF ; Cons. const. 2005-512 DC ; principe de non-liage du législateur futur.

**T-02 | CC / AVO | CRITIQUE | Art. 30, 32, 48**
Faille : violation du principe de légalité des délits et des peines (art. 8 DDHC) et incompétence négative (art. 34 Const.). L'article 54 abroge intégralement le Code du sport (dont les délits de trafic de dopants, le barème des sanctions de l'AFLD et le régime de l'interdiction de stade). Or : (a) l'article 48 affirme que demeurent pénalement sanctionnés la mise en danger, la vente d'alcool aux mineurs, la fraude financière et le trafic de substances dopantes, sans définir ni les éléments constitutifs ni les peines encourues pour le trafic de dopants ou l'exercice illégal des activités à haut risque (art. 8 et 27) ; (b) l'article 30 confie un pouvoir de sanction à l'AFLD sans fixer la nature ni le maximum des sanctions ; (c) l'article 32 évoque l'interdiction judiciaire de stade et la mesure administrative provisoire d'urgence sans fixer ni motifs, ni durée maximale.
Base : art. 8 DDHC ; art. 34 Const. ; Cons. const. 88-248 DC (sanctions administratives) ; Cons. const. 2004-496 DC.

**T-03 | COM | CRITIQUE | Art. 5, 15, 16, 38, 39, 44**
Faille : planchers européens manquants exposant la France à un recours en manquement (art. 258 TFUE). (a) Voyages à forfait (dir. (UE) 2015/2302) : l'article 15 omet le droit de cession du contrat (art. 9), le plafond de révision de prix de 8 % ouvrant droit à résiliation sans frais (art. 10), la prise en charge de 3 nuitées et l'assistance en cas de circonstances exceptionnelles (art. 13 § 7 & art. 16), ainsi que la réduction de prix et réparation pour non-conformité (art. 14) ; l'article 16 omet la reconnaissance mutuelle de la garantie insolvabilité d'un autre État membre (art. 18). (b) Directive SMA (2010/13/UE modifiée par (UE) 2018/1808) : l'article 38 omet l'interdiction de l'incitation à la violence, à la haine et à la provocation terroriste (art. 6 & 28 ter) ainsi que l'accessibilité progressive aux personnes handicapées (art. 7) ; l'article 39 abroge tous les sous-quotas d'œuvres indépendantes sans préserver le plancher UE de la télévision linéaire (art. 16 & 17 : proportion majoritaire d'œuvres européennes et 10 % d'œuvres indépendantes lorsque réalisable). (c) Directive Qualifications (2005/36/CE) : l'article 5 omet le délai maximal d'instruction (art. 51 : 3 mois, 4 mois au plus) et la carte professionnelle européenne.
Base : dir. (UE) 2015/2302 art. 9, 10, 13, 14, 16, 18 ; dir. 2010/13/UE modifiée par (UE) 2018/1808 art. 6, 7, 16, 17, 28 ter ; dir. 2005/36/CE art. 51 ; art. 258 TFUE.

**T-04 | CC / AVO | HAUTE | Art. 18, 52**
Faille : l'article 18 abroge sans indemnisation ni dispositif transitoire les licences IV contingentées de débits de boissons, alors qu'elles constituent un actif patrimonial cessible acquis à titre onéreux. Le risque de rupture d'égalité devant les charges publiques et d'atteinte disproportionnée au droit de propriété (art. 13 et 17 DDHC ; art. 1er Protocole n° 1 CEDH) est identifié en risque R-ACT-04 mais non traité dans le dispositif normatif de l'article 52.
Base : art. 13 et 17 DDHC ; art. 1er Protocole n° 1 CEDH.

**T-05 | TERRAIN | HAUTE | Art. 43, 53, 54, 55**
Faille : vide transitoire d'abrogation et contradiction calendaire. L'article 54 abroge 4 995 articles (parties L et R) à M+7 (art. 55), alors que l'article 53 donne 12 mois pour liquider les organismes dissous (CMA, Atout France, ANCV, ANS, CNC) sans prévoir le maintien de leur personnalité morale pour les besoins de la liquidation. Aucun régime transitoire n'est prévu pour : (a) la continuité du registre public du cinéma (RPCA) jusqu'à son transfert effectif à l'INPI (risque de rupture d'opposabilité des nantissements et cessions de droits en cours) ; (b) les procédures disciplinaires AFLD et contentieuses en cours ; (c) le maintien temporaire des renvois d'autres codes.
Base : objectif d'intelligibilité et de sécurité juridique (Cons. const. 99-421 DC ; art. 16 DDHC).

**T-06 | AVO | HAUTE | Art. 7, 23, 26, 40**
Faille : renvois internes/externes à des intitulés non codifiés dans l'ordre juridique positif (« Code de la consommation minimal », « Code de la commande publique minimal », « Code de commerce minimal », « Code Construction & Urbanisme minimal »), source d'ambiguïté interprétative.
Base : légistique, intelligibilité de la loi.

---

## Passe 2 — Arbitrage & Amendements Blue Team

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** | Amender art. 6, 45, 51, 55 | Supprime l'auto-qualification inutile (art. 55) et le liage inconstitutionnel du législateur futur (art. 6 et 45), tout en rappelant le domaine de la loi de finances pour l'affectation de taxes à des tiers (art. 36 LOLF). |
| **T-02** | **ACCEPTER** | Amender art. 30, 32, 48 | Rétablit la légalité des délits et des peines (art. 8 DDHC) : barème de sanctions AFLD, plafonds d'interdiction de stade, peines précises pour trafic de dopants et exercice sans qualification des activités à haut risque. Zéro bureaucratie ajoutée. |
| **T-03** | **ACCEPTER** | Amender art. 5, 15, 16, 38, 39, 44 | Ferme les manquements UE (Voyages à forfait, SMA TV linéaire & contenus illicites/accessibilité, délais Qualifications) au strict plancher des directives. |
| **T-04** | **ACCEPTER** | Compléter art. 52 | Sécurise la suppression des licences IV au regard de l'art. 17 DDHC en renvoyant à la loi de finances pour l'amortissement fiscal exceptionnel ou l'indemnisation des licences acquises à titre onéreux. |
| **T-05** | **ACCEPTER** | Créer art. 56 (nouveau) | Évite tout vide juridique : survie de la personnalité morale des organismes dissous pour les seuls besoins de leur liquidation (12 mois), continuité du registre cinéma jusqu'au transfert à l'INPI, poursuite des procédures AFLD et contentieuses en cours. |
| **T-06** | **ACCEPTER** | Amender art. 7, 23, 26, 40 | Aligne les renvois sur les dénominations usuelles des codes en vigueur. |

### Synthèse des modifications appliquées en V2.0
- **14 articles amendés** : art. 5, 6, 7, 15, 16, 23, 26, 30, 32, 38, 39, 40, 44, 45, 48, 51, 52, 55 (corrections chirurgicales).
- **1 article ajouté** : art. 56 (dispositions transitoires relatives aux organismes dissous, au registre cinématographique et aux procédures en cours).
- **Volume** : `55 → 56` articles (-98,88 % par rapport aux 4 995 articles abrogés).
