"""
Risques résiduels du Code du travail minimal V2.0 : points qui ne relèvent pas du droit de l'Union
(engagements internationaux, Constitution) ou qui dépendent de choix de mise en œuvre.
Ils ne font pas échouer le compilateur : ce sont des décisions politiques à arbitrer.
"""
from __future__ import annotations

RISQUES: list[dict] = [
    {
        "id": "R-01",
        "source": "Convention OIT n° 158 (art. 4, 9 et 10)",
        "articles": [65, 67],
        "risque": "Tant que la convention lie la France, l'indemnité pour licenciement injustifié doit être « adéquate ». Le plafond de 6 mois (art. 67 § 2) est très inférieur au barème Macron (jusqu'à 20 mois), validé par la Cour de cassation en 2022 précisément au regard de cet article 10. Le juge pourrait écarter ce plafond.",
        "option": "Garder un barème plus proche de l'actuel jusqu'à la dénonciation, possible du 23 novembre 2035 au 23 novembre 2036 (effet un an plus tard).",
    },
    {
        "id": "R-02",
        "source": "Charte sociale européenne révisée (Conseil de l'Europe), art. 2, 4 et 24",
        "articles": [37, 42, 47, 51, 67],
        "risque": "Le Comité européen des droits sociaux sanctionne les plafonds d'indemnisation (art. 24), l'absence de rémunération équitable (art. 4 § 1), l'absence de majoration des heures supplémentaires (art. 4 § 2) et de compensation pour les jours fériés travaillés (art. 2 § 2). Ses décisions n'ont pas d'effet direct devant le juge français (Cass. 2022), mais elles exposent la France à des constats de violation.",
        "option": "Accepter ce risque politique ou retirer les engagements correspondants : la Charte permet de ne retenir qu'une partie de ses paragraphes (art. A).",
    },
    {
        "id": "R-03",
        "source": "Convention OIT n° 190 (violence et harcèlement, ratifiée par la France en 2023)",
        "articles": [11],
        "risque": "Le code ne réprime que le harcèlement sexuel et le harcèlement lié à un motif discriminatoire (ce qu'exige le droit de l'UE). La convention n° 190 impose d'interdire par la loi la violence et le harcèlement au travail au sens large, y compris le harcèlement moral non discriminatoire.",
        "option": "Ajouter à l'article 11 une phrase interdisant la violence et le harcèlement au sens de l'article 1er de la convention, tant qu'elle lie la France (même technique que pour la C158 à l'article 65).",
    },
    {
        "id": "R-04",
        "source": "Constitution : Préambule de 1946, al. 8 (participation par l'intermédiaire de délégués)",
        "articles": [92],
        "risque": "Un accord ratifié par référendum sans aucun délégué dans les entreprises de 50 salariés et plus pourrait être jugé contraire au principe de participation. Le Conseil constitutionnel l'a admis pour les petites entreprises dépourvues de représentants élus (décision 2018-761 DC) ; son extension à toutes les entreprises n'a pas été jugée.",
        "option": "Réserver le référendum direct aux entreprises sans représentant élu.",
    },
    {
        "id": "R-05",
        "source": "Constitution, art. 34 et 88-1 ; exigence de transposition claire et précise (CJUE)",
        "articles": [2, 82, 90],
        "risque": "Les renvois en bloc aux directives (plateformes, directives particulières santé-sécurité, CEE/SE) sont juridiquement possibles mais fragiles. Ils supposent un décret fixant les choix laissés aux États, et la Commission peut contester une transposition jugée insuffisamment précise.",
        "option": "Publier en annexe du code un décret de transposition reprenant ces obligations directive par directive (le compilateur LEGI du projet peut le générer).",
    },
    {
        "id": "R-06",
        "source": "Directive (UE) 2024/2831 — transposition due le 2 décembre 2026",
        "articles": [2],
        "risque": "Le délai de transposition est expiré depuis dix jours. Une procédure d'infraction et l'invocabilité verticale de la directive sont possibles dès maintenant.",
        "option": "Traiter l'article 2 en priorité, indépendamment du reste de la réforme.",
    },
    {
        "id": "R-07",
        "source": "Directive (UE) 2022/2041, art. 4 § 2",
        "articles": [51, 93],
        "risque": "La fin de l'extension des branches fera chuter le taux de couverture conventionnelle (environ 98 % aujourd'hui, grâce à l'extension) sous 80 %. L'État devra alors adopter un plan d'action pour promouvoir la négociation collective (charge publique, non patronale).",
        "option": "Préparer le plan d'action en même temps que la réforme.",
    },
    {
        "id": "R-08",
        "source": "Abrogation globale de l'ancien code (art. 100)",
        "articles": [103],
        "risque": "L'ancien code contient aussi des transpositions sectorielles : transports, gens de mer, rayonnements ionisants, organismes d'égalité (directives 2024/1499 et 2024/1500), coopération administrative en matière de détachement. Une abrogation sans tri peut faire disparaître une transposition.",
        "option": "Croiser l'abrogation avec la liste officielle des mesures nationales d'exécution (NIM, EUR-Lex) déjà exploitée par le module UE V4 du projet, directive par directive.",
    },
    {
        "id": "R-09",
        "source": "Code de l'éducation (instruction obligatoire jusqu'à 16 ans) et directive 94/33/CE",
        "articles": [6],
        "risque": "L'âge minimal d'admission au travail reste en pratique 16 ans tant que l'instruction est obligatoire jusqu'à cet âge.",
        "option": "Sans objet pour le Code du travail ; à traiter dans le code de l'éducation si l'objectif est de descendre à 15 ans.",
    },
    {
        "id": "R-10",
        "source": "Clauses de fermeture (art. 100 à 102) : primauté du droit de l'UE et Constitution",
        "articles": [100, 101, 102],
        "risque": "Les clauses de fermeture empêchent le juge de créer des obligations (sécurité de résultat, reclassement, préjudice présumé, requalifications sans texte) ou des sanctions d'origine nationale. Elles ne peuvent pas l'empêcher d'appliquer le droit de l'Union tel qu'interprété par la CJUE, réservé expressément. Elles réservent aussi la responsabilité pour faute (Cons. const. 82-144 DC). La faute inexcusable en matière d'accidents du travail relève du code de la sécurité sociale et n'est pas touchée.",
        "option": "Garder la fermeture complète (texte) ou réintroduire, comme choix nationaux explicites, certaines obligations jurisprudentielles (reclassement interne avant licenciement économique, par exemple).",
    },
    {
        "id": "R-11",
        "source": "Clauses de non-régression (dir. 1999/70 clause 8 § 3, 97/81 clause 6 § 2, 2003/88 art. 23, 94/33 art. 16, 2019/1152 art. 20…) ; CJUE Mangold C-144/04, Angelidaki C-378/07",
        "articles": [100],
        "risque": "Ces clauses n'interdisent pas de réduire la protection, mais d'invoquer la transposition pour le faire. Le code affirme donc (art. 100 § 5) que ses allègements sont des choix nationaux autonomes de politique de l'emploi et de liberté contractuelle. Les travaux préparatoires d'une éventuelle loi devront tenir le même discours et motiver ces choix par leurs objectifs propres (emploi, simplification), faute de quoi la CJUE pourrait juger qu'ils sont liés à la transposition.",
        "option": "Motiver chaque allègement par un objectif national dans l'exposé des motifs ; ne pas présenter la réforme comme une « transposition minimale ».",
    },
]
