"""
Risques résiduels et décisions à arbitrer — livre IV du Code de commerce minimal (articles 75 à 106).
Choix nationaux contestables, incertitudes d'interprétation et points qui demandent l'avis d'un juriste.
"""
from __future__ import annotations

RISQUES: list[dict] = [
    {
        "id": "R4-01",
        "source": "Directive 2013/34/UE, art. 3 § 13 (rédaction 2026/470) ; Constitution, art. 34",
        "articles": [76],
        "risque": "L'article 76, paragraphe 8, substitue de plein droit aux seuils du code ceux que la Commission fixera par acte "
                  "délégué (révision au moins quinquennale), au niveau maximal pour la petite entreprise. Ce renvoi dynamique "
                  "évite tout retard de transposition, mais il pourrait être jugé contraire à la compétence du législateur pour "
                  "fixer les obligations comptables, et il laisse incertaine la date d'effet pour les exercices en cours.",
        "option": "Garder le renvoi dynamique (choix retenu) ou prévoir une actualisation par décret dans un délai bref après "
                  "chaque acte délégué.",
    },
    {
        "id": "R4-02",
        "source": "Directive 2013/34/UE, art. 3 § 10, 19 bis § 1 et 29 bis § 1 (rédaction 2026/470)",
        "articles": [90],
        "risque": "La règle des deux exercices consécutifs ne s'applique pas aux seuils de 450 M€ et 1 000 salariés. Une société "
                  "qui franchit ces seuils une seule année est soumise à l'information en matière de durabilité pour cet exercice. "
                  "Ajouter un lissage national serait une sous-transposition.",
        "option": "Texte retenu : seuils appréciés à chaque clôture (article 90, paragraphe 3). À réexaminer si la Commission "
                  "publie une interprétation contraire.",
    },
    {
        "id": "R4-03",
        "source": "Directive 2022/2464, art. 5 § 2 (rédaction 2025/794 et 2026/470) ; directive 2026/470, art. 5",
        "articles": [90],
        "risque": "Le régime transitoire des exercices 2024 à 2026 (première vague) est maintenu par renvoi au droit antérieur, avec "
                  "la dispense des exercices 2025 et 2026 pour les entreprises sous les seuils Omnibus. Si le code entre en vigueur "
                  "après la publication des rapports de 2025, la dispense joue rétroactivement en faveur des entreprises. La date "
                  "limite de transposition (19 mars 2027) suppose une entrée en vigueur du titre II avant cette date.",
        "option": "Fixer à l'article 151 l'entrée en vigueur du titre II au plus tard le 19 mars 2027, avec maintien exprès des "
                  "anciens articles L. 232-6-3 et L. 233-28-4 pour les exercices ouverts avant le 1er janvier 2027.",
    },
    {
        "id": "R4-04",
        "source": "Choix national : contrôle légal (directive 2013/34/UE, art. 34 ; directive 2006/43/CE, art. 2)",
        "articles": [76, 86],
        "risque": "Le contrôle légal ne vise plus que les EIP et les moyennes et grandes entreprises, avec des seuils de petite "
                  "entreprise portés à 7,5 M€ et 15 M€ (contre 4 M€ et 8 M€ aujourd'hui). Des milliers de sociétés et de petits "
                  "groupes perdent leur commissaire aux comptes ; des textes hors code (subventions, associations, code monétaire "
                  "et financier) renvoient encore aux anciens seuils.",
        "option": "Choix retenu conforme au plan. Recenser les renvois extérieurs au commissaire aux comptes et les remplacer par "
                  "des audits contractuels lorsque l'État en a besoin.",
    },
    {
        "id": "R4-05",
        "source": "Règlement (UE) n° 537/2014, art. 16 § 7 et 17 § 4 ; ancien L. 821-41",
        "articles": [97, 99],
        "risque": "La suppression du co-commissariat obligatoire des entités publiant des comptes consolidés et le passage de la "
                  "rotation à 20 ou 24 ans modifient fortement le marché de l'audit (concentration). Ce sont des choix nationaux "
                  "permis ; la prolongation à 24 ans suppose un contrôle conjoint volontaire.",
        "option": "Maintenir (choix du plan) ; suivre l'effet sur la concentration par le rapport annuel de la Haute autorité de "
                  "l'audit.",
    },
    {
        "id": "R4-06",
        "source": "Directive 2006/43/CE, art. 26 § 1 et 26 bis § 2 (rédaction 2026/470)",
        "articles": [93, 98],
        "risque": "Dans l'attente des actes délégués de la Commission, le code rend applicables les normes de l'IAASB (ISA et norme "
                  "internationale d'assurance de durabilité). Une norme nationale d'assurance doit être notifiée à la Commission "
                  "trois mois avant son entrée en vigueur ; le statut juridique d'une norme privée rendue obligatoire par renvoi "
                  "et de sa traduction française reste à sécuriser.",
        "option": "Homologuer par arrêté la traduction des normes, sans ajout, et notifier la norme d'assurance à la Commission.",
    },
    {
        "id": "R4-07",
        "source": "Directive (UE) 2024/1760, art. 29 (rédaction 2026/470), considérant 49 ; règlement (CE) n° 864/2007",
        "articles": [106],
        "risque": "L'Omnibus a supprimé le régime harmonisé de responsabilité. Le code renvoie aux articles 1240 et 1241 du code "
                  "civil, exclut la responsabilité pour le dommage causé par les seuls partenaires, refuse de qualifier ces règles "
                  "de lois de police et n'institue pas d'action représentative. La Commission pourrait soutenir que l'ensemble "
                  "méconnaît le principe d'effectivité, notamment pour les victimes situées hors de l'Union.",
        "option": "Choix retenu (plan). En cas de contestation, ajouter une règle de conflit unilatérale limitée à l'article 106, "
                  "paragraphes 2 à 4.",
    },
    {
        "id": "R4-08",
        "source": "Directive (UE) 2024/1760, art. 1 § 2 (rédaction 2026/470) ; loi n° 2017-399 du 27 mars 2017 ; Charte de "
                  "l'environnement",
        "articles": [102, 106],
        "risque": "L'alignement de la loi Vigilance sur le champ de la directive fait sortir les sociétés de 5 000 salariés ou plus "
                  "dont le chiffre d'affaires mondial n'excède pas 1,5 Md€. La seconde phrase de l'article 1er, paragraphe 2, "
                  "l'autorise, mais la clause de non-régression (première phrase) et le débat sur la non-régression "
                  "environnementale en droit interne exposent le choix à contestation. Les articles visés sont aujourd'hui "
                  "numérotés L. 225-102-1 et L. 225-102-2 (anciens L. 225-102-4 et L. 225-102-5).",
        "option": "Texte retenu : maintien transitoire du plan de vigilance jusqu'au 25 juillet 2029, puis régime unique de la "
                  "directive. Variante prudente : conserver jusqu'au réexamen de la directive (rapport de 2031) le plan de vigilance "
                  "pour les sociétés qui y étaient soumises.",
    },
    {
        "id": "R4-09",
        "source": "Directive (UE) 2024/1760, art. 24 § 1, 6 et 9",
        "articles": [105],
        "risque": "L'AMF devient autorité de contrôle de sociétés non cotées et l'ACPR de toutes les entreprises financières "
                  "réglementées. Leur indépendance satisfait l'article 24, mais leurs statuts (code monétaire et financier), leurs "
                  "procédures de sanction, leurs ressources et la répartition des compétences doivent être adaptés hors du présent "
                  "code ; le recours devant le Conseil d'État déroge à la compétence de la cour d'appel de Paris pour certaines "
                  "décisions de l'AMF.",
        "option": "Loi d'accompagnement modifiant le code monétaire et financier ; reporter ces désignations dans le tableau de "
                  "l'article 6 et communiquer les autorités à la Commission avant le 26 juillet 2028.",
    },
    {
        "id": "R4-10",
        "source": "Directive 2013/34/UE, art. 51 ; plan, article 73",
        "articles": [89],
        "risque": "L'article 73 (livre III) couvre déjà les sanctions de l'article 51 de la directive 2013/34. L'article 89 ajoute "
                  "une injonction sous astreinte et une amende civile plafonnée (50 000 € pour les PME ; 500 000 € ou 1 % du "
                  "chiffre d'affaires sinon). Il y a un risque de doublon ou d'incohérence avec la rédaction finale de l'article 73 "
                  "et un besoin de vérifier la proportionnalité des plafonds.",
        "option": "Harmoniser les deux articles lors de l'assemblage ; à défaut, faire de l'article 89, paragraphe 3, le régime "
                  "spécial des titres I et II.",
    },
    {
        "id": "R4-11",
        "source": "Règlement (UE) n° 537/2014, art. 7 et 12 ; directive 2006/43/CE, art. 25 quinquies",
        "articles": [97, 99],
        "risque": "Les signalements des contrôleurs d'EIP (irrégularités, informations de l'article 12) sont adressés à l'autorité "
                  "qui surveille l'entité (ACPR ou AMF). La répartition entre ces autorités pour les entités relevant des deux "
                  "(sociétés cotées bancaires ou d'assurance) devra être précisée.",
        "option": "Désignation par le code monétaire et financier ou double information ACPR-AMF pour les entités cotées.",
    },
    {
        "id": "R4-17",
        "source": "Directive (UE) 2024/1760, art. 4 (rédaction 2026/470) ; relecture L4-19 à L4-21",
        "articles": [103, 104],
        "risque": "Les articles 103 et 104 rendent applicables les articles 5 à 17 de la directive et en rappellent les règles en les "
                  "déclarant interprétés conformément à elle. Le résumé reste une source possible d'écart pour les dispositions "
                  "harmonisées au maximum.",
        "option": "Contrôle de fidélité ligne à ligne lors de la relecture finale ; à défaut, ne garder que le renvoi.",
    },
    {
        "id": "R4-12",
        "source": "Choix national : article 75, paragraphe 2 (anciens L. 123-12 à L. 123-28-2)",
        "articles": [75, 77, 78],
        "risque": "La suppression des obligations comptables commerciales des commerçants personnes physiques et des groupements "
                  "hors directive, de la réévaluation libre et du plan de comptes obligatoire touche des textes qui s'y réfèrent "
                  "(procédures collectives, preuve entre commerçants, fiscalité, règlements de l'ANC). Les réserves de réévaluation "
                  "existantes doivent être maintenues.",
        "option": "Clause de sauvegarde à l'article 150 pour les réserves de réévaluation ; renvoi au code général des impôts "
                  "pour la tenue de la comptabilité des entrepreneurs.",
    },
    {
        "id": "R4-13",
        "source": "Directive (UE) 2024/1760, art. 4 (rédaction 2026/470)",
        "articles": [103, 104],
        "risque": "Les articles harmonisés au maximum sont rendus applicables par renvoi et résumés dans le texte. Toute divergence "
                  "entre le résumé et la directive serait un manquement à l'harmonisation complète ; la précision selon laquelle la "
                  "suspension n'est ni une inexécution fautive ni une rupture abusive est un choix national de droit des contrats "
                  "(article 10, paragraphe 6, de la directive).",
        "option": "En cas de doute, la directive prévaut (article 146). Alternative : annexer au code le texte des articles 5 à 17 "
                  "de la directive.",
    },
    {
        "id": "R4-14",
        "source": "Règlement (UE) n° 537/2014, art. 7 ; directive (UE) 2015/849 ; ancienne révélation des faits délictueux",
        "articles": [97, 99],
        "risque": "La suppression de l'obligation de révéler les faits délictueux au procureur est un choix national sensible. "
                  "Seuls subsistent le signalement des irrégularités des EIP à l'AMF ou à l'ACPR et les déclarations de soupçon "
                  "imposées par le droit de la lutte contre le blanchiment.",
        "option": "Maintenir (choix minimal) ou rétablir une révélation limitée aux EIP.",
    },
    {
        "id": "R4-15",
        "source": "Directive 2013/34/UE, art. 34 § 4 et 5 (rédaction 2022/2464) ; anciens L. 822-1 à L. 822-43",
        "articles": [93],
        "risque": "L'ouverture de l'assurance aux organismes accrédités suppose des exigences équivalentes à celles de la directive "
                  "2006/43. Le renvoi aux articles 94 à 100 « pour » chaque domaine peut être jugé trop général ; le statut actuel "
                  "des organismes tiers indépendants est abrogé.",
        "option": "Préciser par décret les adaptations (examen, formation continue, contrôle qualité) ou maintenir les anciens "
                  "articles L. 822-1 et suivants comme mesures d'application.",
    },
    {
        "id": "R4-16",
        "source": "Écarts au plan",
        "articles": [88, 92, 104],
        "risque": "L'article 48 decies de la directive 2013/34 (information consolidée transitoire d'une filiale de mère de pays "
                  "tiers) est placé à l'article 92 et non à l'article 88, car il relève de la durabilité. Le « plan de transition » "
                  "annoncé par le plan à l'article 104 n'existe plus (article 22 de la directive 2024/1760 supprimé par l'Omnibus) : "
                  "l'article 104 se borne à exclure toute obligation de ce type.",
        "option": "Aucune ; ajuster l'intitulé du plan si nécessaire.",
    },
]
