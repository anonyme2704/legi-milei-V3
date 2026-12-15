# Consignes de rédaction — Code de commerce minimal

À lire en entier avant d'écrire. Le plan et les choix nationaux sont dans `PLAN.md`. Ils s'imposent : ne pas
les rediscuter dans le texte. Si un choix paraît contraire au droit de l'Union, le signaler dans le compte rendu et
dans un risque, et rédiger la solution conforme.

## Objectif
Un code qui contient **toutes** les obligations du droit de l'Union relevant de son champ, les garanties
constitutionnelles et conventionnelles, et rien de plus. Chaque faculté d'allègement laissée aux États est
exercée ; aucune faculté de durcissement ne l'est ; tout le reste relève du contrat, des statuts et du droit commun.
Le code doit aussi empêcher le juge de créer des contraintes faute de texte (voir livre VII, art. 146 à 148).
Les rédacteurs peuvent y renvoyer.

## Sources à utiliser
- Analyses vérifiées : `code_commerce_minimal/analyse_ue/*.json`. Elles contiennent les obligations, les options avec le
  choix minimal proposé, les articles sans objet et les ancres.
- Textes officiels français : `extracted/opendata/eu_directives_codes/<CELEX>.xhtml`. Les consulter au moindre doute
  (Grep). Les actes modificatifs sont dans des fichiers distincts : raisonner sur l'état **modifié**.
- Code actuel, pour le champ « old » : `db/legi_vigueur_cache.json` (très gros : ne pas le lire en entier, ne pas le charger
  inutilement ; le champ « old » peut se contenter des plages d'articles connues, par exemple « L. 232-1 à L. 232-23, R. 232-1 et suivants »).
- Exemples de style : `code_conso_minimal/livres.py` (art. 22 à 26, 74 à 77) et `code_travail_minimal/CODE_DU_TRAVAIL_MINIMAL.md`.

## Format des fichiers (Python, UTF-8)
1. `code_commerce_minimal/livre_<n>.py` :
   ```python
   from code_commerce_minimal._base import A, L4
   T41 = "Titre I — Comptes"
   ARTICLES: list[dict] = [
       A(75, L4, T41, "Champ", "ORDRE_PUBLIC_UE",
         "1. ...\n2. ...",
         ue=["32013L0034 (art. 1 ; annexes I et II)"],
         cj=["..."],
         old="L. 123-12 à L. 123-28 ; L. 232-1 à L. 232-23 ; R. 123-172 et suivants",
         surt="Choix national : ..."),
       ...
   ]
   ```
   - Numéros : exactement ceux du plan, sans trou ni ajout. Si une matière n'entre pas, la regrouper dans l'article le plus proche.
   - `nature` : `ORDRE_PUBLIC_UE`, `ORDRE_PUBLIC_CONSTITUTION`, `ORDRE_PUBLIC_INTERNATIONAL`, `ORDRE_PUBLIC_MINIMAL` ou `SUPPLETIF`.
   - `ue` : une entrée par acte, au format exact `"<CELEX> (art. 3, 5 à 7, 9 bis ; annexe I)"`. Les numéros d'articles
     de l'acte doivent figurer après « art. », car la table de concordance les lit automatiquement. Pour un acte modificatif,
     citer l'article de l'acte **modifié** (ex. `"32013L0034 (art. 19 bis, rédaction 2022/2464 et 2026/470)"`).
   - `surt` : ce qui est supprimé par rapport au droit actuel, **toujours présenté comme un choix national**
     (« Choix national : … »). Ne jamais écrire que la directive impose une suppression, ni parler de « retour au plancher ».
   - `old` : articles actuels remplacés ou abrogés.
2. `code_commerce_minimal/exigences_livre_<n>.py` :
   ```python
   EXIGENCES: list[tuple] = [
       ("CPT-01", "32013L0034", r"ancre", "Libellé de l'exigence (acte, article)", [75], [r"motif 1", r"motif 2"]),
   ]
   SOUPLESSES: list[tuple] = [
       ("S4-01", "32013L0034", r"ancre", "Faculté exercée (acte, article)", [82], [r"motif"]),
   ]
   ```
   - Une ligne par obligation « a_reprendre » des analyses (regrouper les obligations voisines si elles visent le même article),
     une ligne par faculté d'allègement exercée.
   - Les ancres sont des expressions régulières appliquées sans distinction de casse au texte officiel normalisé
     (apostrophes typographiques remplacées par « ' », espaces insécables par des espaces). Échapper les caractères spéciaux
     (`\(`, `\.`) ou utiliser `.` ; préférer `[ée]` aux accents incertains. 6 à 15 mots, pris dans les analyses.
   - Les motifs sont des expressions régulières qui doivent toutes figurer dans le texte des articles visés. Ils prouvent que
     l'article reprend réellement l'obligation : chiffres, délais, mots clés. Deux ou trois motifs par ligne.
   - Préfixes d'identifiants imposés (uniques dans tout le code) : voir la consigne de chaque livre.
3. `code_commerce_minimal/concordance_livre_<n>.py` : pour chaque directive (pas les règlements) relevant du livre :
   ```python
   CONCORDANCE = {
       "32013L0034": {"id": "2013/34", "articles": range(1, 56), "sans_objet": {1: "objet", 52: "dispositions finales", ...}},
   }
   ```
   Chaque article de la directive doit être soit cité dans le champ `ue` d'un article du livre (ou dans son texte), soit
   déclaré sans objet avec un motif (adressé à l'État ou à la Commission, dispositions finales, modification d'un autre acte, abrogé…).
   Les articles insérés (bis, ter…) sont comptés avec l'article de base.
4. `code_commerce_minimal/risques_livre_<n>.py` : `RISQUES: list[dict]`, avec des éléments
   `{"id": "R4-01", "source": "...", "articles": [..], "risque": "...", "option": "..."}`. On y met les choix nationaux
   contestables, les incertitudes d'interprétation et les points où l'avis d'un juriste est nécessaire.

## Règles de rédaction
- Français juridique clair, phrases courtes, paragraphes numérotés « 1. », « 2. » séparés par `\n`. Chiffres en lettres
  pour les délais et seuils (« quinze jours ouvrables », « vingt-cinq mille euros »), sauf les montants complexes.
- Transposition **substantielle**. On ne recopie pas la directive, mais chaque droit et chaque obligation doivent
  être identifiables dans le texte : délais, seuils, conditions, exceptions.
- Le renvoi est permis pour les annexes techniques et les règlements d'application directe. Formule : « Les articles X à Y
  du règlement (UE) n° … s'appliquent » ou « … rendus applicables comme dispositions du présent code ». Il ne peut pas
  remplacer un choix que la directive laisse à l'État : ce choix doit être écrit.
- Un règlement d'application directe n'est pas recopié. Le code n'écrit que les choix et les mesures nationales qu'il demande
  (autorité, sanctions, options).
- Renvois internes : « l'article 76 », « les articles 94 à 96 ». Uniquement vers des numéros du plan (1 à 151).
  Pour viser un acte de l'Union, toujours écrire « de la directive (UE) 2013/34 » ou « du règlement (UE) n° 537/2014 ».
- Sanctions : conformes aux exigences « effectives, proportionnées et dissuasives », avec le minimum de pénal.
  Préférer les injonctions, les astreintes et les amendes administratives plafonnées, quand l'acte le permet.
- Aucune obligation nationale nouvelle. Aucun rapport, registre, déclaration ou autorisation qui ne soit exigé par un acte
  de l'Union, sauf s'il est indispensable au fonctionnement d'une règle de l'Union. Dans ce cas, le justifier dans `surt` ou dans un risque.
- Dates : tenir compte des dates d'application différées (Omnibus I, 2025/25, 2026/799) en les écrivant dans l'article
  concerné ou en les signalant pour l'art. 151 dans le compte rendu.

## Contrôle avant de rendre
Lancer, depuis la racine du dépôt (`C:\Users\Nicol\Documents\SCA Toulon\legi-milei-v2`) :
`PYTHONIOENCODING=utf-8 python scripts/check_livre_commerce.py code_commerce_minimal.livre_<n> code_commerce_minimal.exigences_livre_<n> <premier> <dernier>`
Corriger jusqu'à « erreurs : 0 ». Ne modifier aucun autre fichier que les quatre fichiers du livre.

## Compte rendu attendu (moins de 400 mots)
Nombre d'articles et de mots, nombre de lignes de matrice, choix délicats, écarts éventuels au plan, dates à reporter à
l'art. 151, points de doute.
