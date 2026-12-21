# Contribuer aux 50 Codes minimaux français

Merci de votre intérêt ! Les **50 codes minimaux** de ce dépôt adoptent volontairement une **approche très minimaliste** (159 121 ➔ 4 146 articles, loi et règlement, `-97,4 %`) afin de poser un socle lisible, cohérent et conforme au droit de l'UE et à la Constitution.

Parce qu'un droit opérationnel doit résister à l'épreuve du terrain, **vos retours critiques, ajouts d'articles manquants et corrections juridiques sont vivement encouragés**.

---

## 1. Contribuer sans coder (via une Issue GitHub)

Ouvrez simplement une **[Issue](https://github.com/anonyme2704/legi-milei-V3/issues/new)** en précisant :
1. **Le code concerné** (ex. `Code civil minimal`, `Code pénal minimal`, `Code de la santé publique minimal`).
2. **Ce qui manque ou pose problème** :
   - Un garde-fou opérationnel indispensable omis par excès de minimalisme ;
   - Une exigence UE (directive/règlement) ou constitutionnelle/CEDH/OIT mal calibrée ;
   - Une ambiguïté rédactionnelle ou un conflit entre deux codes minimaux.
3. **Votre proposition concrète** (même en quelques lignes : un projet d'article ou une modification d'article existant).

---

## 2. Contribuer par Pull Request (PR)

Chaque code minimal suit la même structure simple :

```text
code_<nom>_minimal/
  ├── livres.py          # Texte des articles (liste ARTICLES)
  ├── exigences_ue.py    # Ancres UE CELLAR, souplesses & risques résiduels
  ├── code_<nom>_minimal.json   # Généré automatiquement
  └── CODE_<NOM>_MINIMAL.md     # Généré automatiquement
```

### Étapes pour proposer un amendement par PR
1. Forkez le dépôt et créez une branche (`git checkout -b amendement-code-civil`).
2. Modifiez `code_<nom>_minimal/livres.py` (et `exigences_ue.py` si vous ajoutez un risque résiduel ou une ancre UE).
3. Lancez le compilateur du code pour vérifier **0 lien cassé, 0 coquille, 100 % des ancres UE et 100 % des tests PASS** :
   ```bash
   python scripts/compile_code_<nom>_minimal.py
   ```
4. Régénérez la vitrine interactive :
   ```bash
   python scripts/build_codes_minimaux_site.py
   ```
5. Soumettez votre Pull Request en expliquant brièvement le gain juridique ou pratique de votre ajout.

---

## 3. Règles d'or rédactionnelles

- **Adoptable par simple loi ordinaire** : toute proposition doit rester compatible avec le **bloc de constitutionnalité** et le **strict plancher impératif du droit de l'UE** (ou documenter explicitement le risque dans `RISQUES_RESIDUELS`).
- **Français clair et normatif** : un article = une règle claire, autonome, directement applicable devant un juge.
- **Zéro inflation bureaucratique** : n'ajoutez un article que s'il répond à un vrai besoin juridique, économique ou de sécurité — pas pour recréer un formulaire ou un comité consultatif.
