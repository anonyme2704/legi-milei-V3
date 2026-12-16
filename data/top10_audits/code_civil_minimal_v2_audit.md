# Audit Red Team / Blue Team — Code civil minimal

- **Articles actuels** : 90 (remplace 2,897 art. LEGI)
- **Coût API réel** : **$0.3325** (Red Team `claude-sonnet-5-5` : `$0.0761` · Blue Team `claude-opus-5-5` : `$0.2564`)

---
## Passe 1 — Red Team 4 chapeaux

# PASSE 1 : Audit Red Team 4 chapeaux (8 tickets priorisés)

**T-01** | CC | **CRITIQUE** | Art. 27, 79 (et 3, 87)
- **Faille :** Évacuation forcée en 48 h « sans trêve hivernale », sur simple justification du titre. L'art. 27 vise toute occupation « sans droit ni titre » d'un immeuble « bâti ou non bâti ». Il englobe donc l'ancien locataire, l'occupant d'un domicile, le sous-locataire et le titulaire d'un bail expiré. Il ne prévoit ni débat contradictoire, ni recours suspensif, ni examen de proportionnalité, ni relogement. Le préfet peut en outre évacuer sans juge. L'art. 79 organise une indemnisation directe par l'État (charge publique non chiffrée, art. 34 et 40 C).
- **Base :** DC 94-359 (objectif à valeur constitutionnelle de disposition d'un logement décent) ; DC 2023-854 (squat, sanctions) ; art. 16 DDHC (recours effectif) ; CEDH *Winterstein c. France* (2013), *Ivanova c. Bulgarie* ; art. 8 CEDH. Distinct de RISK-CIV-03 : l'angle neuf est l'absence totale de recours juridictionnel préalable et l'extension aux locataires.

**T-02** | CC | **CRITIQUE** | Art. 41, 44, 42 (et 40, 51)
- **Faille :** La réserve héréditaire est réduite à un tiers global, et la renonciation anticipée est permise sans plafond (art. 44). Rien ne protège le conjoint survivant : sa part ab intestat est mentionnée à l'art. 40 mais n'est pas réservataire, et son droit d'habitation (art. 51) cède devant le testament. Pour les enfants majeurs non handicapés, la protection tombe à un tiers partagé. Le conflit avec l'ordre public successoral international reste entier (art. 49 et 86) : l'art. 41 est écartable ou invocable par les héritiers étrangers (clawback, règl. 650/2012 art. 35 et 75).
- **Base :** Art. 34 C (garanties fondamentales) ; PFRLR non établi, mais DC 2011-159 QPC admet une réserve législative modulable ; CEDH *Marckx*, *Mazurek* (égalité des filiations) ; art. 8 CEDH. Angle neuf : sort du conjoint et clawback UE.

**T-03** | COM | **CRITIQUE** | Art. 55, 61, 64, 66, 80, 71, 77 (et 54)
- **Faille :** Le code supprime des protections issues du droit de l'Union.
  - Garantie de conformité : l'art. 66 permet d'exclure les vices cachés par convention, ce qui contredit la directive 2019/771 (impérative) et la directive 2019/770 (contenus numériques).
  - Clauses abusives : le code n'y fait aucune référence autonome, alors que la directive 93/13 exige un contrôle d'office (CJUE *Océano*, *Pannon*, C-243/08).
  - Produits défectueux : l'art. 71 reprend l'exonération pour risque de développement, mais la directive (UE) 2024/2853 impose une responsabilité étendue (logiciels, IA, présomptions probatoires) à transposer d'ici 12/2026.
  - Preuve et art. 64 : l'exigence d'un écrit au-delà de 10 000 € ne vaut pas pour les consommateurs. Le renvoi à un « Code de la consommation minimal » est hors périmètre et n'a pas de valeur normative propre.
- **Base :** Dir. 93/13, 2019/771, 2019/770, 2024/2853, 2011/83 ; CJUE C-618/10 *Banco Español*, C-453/10.

**T-04** | AVO | **HAUTE** | Art. 57, 58, 61, 56, 53
- **Faille :** Le code exclut l'imprévision (art. 57) tout en conditionnant la force majeure à un événement imprévisible (art. 62). Le contrat d'adhésion n'est pas défini. Aucune clause abusive n'est écartée, et il n'y a ni déséquilibre significatif, ni dol par réticence, ni abus de dépendance, ni violence économique. L'art. 54 limite les vices du consentement. Les clauses limitatives sont validées « hors faute lourde » sans clause sur l'obligation essentielle (jurisprudence *Chronopost*, *Faurecia*). L'art. 58 (« les clauses claires ne s'interprètent pas ») contredit l'art. 1188 ancien et l'interdiction de dénaturation. Les contrats de travail, de consommation ou de bail d'habitation (art. 77 « liberté totale ») échappent donc à tout filet. Le risque est la requalification par le juge via la bonne foi.
- **Base :** DC 2000-437 (liberté contractuelle non absolue, intérêt général) ; DC 2012-648 ; art. 4 DDHC ; Dir. 93/13.

**T-05** | CC | **HAUTE** | Art. 84, 83, 81 (et 79)
- **Faille :** Les privilèges de l'État et des organismes sociaux (salaires, URSSAF, fisc) sont abaissés derrière les sûretés réelles. L'art. 84 n'organise aucun super-privilège des salariés, alors que l'AGS et la convention OIT n° 173 imposent un rang protecteur. Pas de coordination avec le livre VI du Code de commerce (procédures collectives), qui prévoit privilège de *new money* et de conciliation. Le pacte commissoire généralisé à « valeur d'expert ou de marché » (art. 81) vise aussi le consommateur et la résidence principale (art. 2459 ancien interdisait). Le droit à indemnisation direct par l'État (art. 79) engage les finances publiques sans gage.
- **Base :** Art. 34 C (sûretés, garanties fondamentales) ; DC 2011-221 ; Préambule 1946, al. 10-11 ; dir. 2008/94 (insolvabilité de l'employeur) ; OIT C173 ; art. 1 Protocole 1 CEDH.

**T-06** | COM | **HAUTE** | Art. 5, 6, 12, 20, 49, 65, 85
- **Faille :**
  - Art. 6 : l'interdiction de réclamer un extrait papier méconnaît le règlement (UE) 2016/1191 (documents publics) et la nécessité d'apostilles ou de copies certifiées pour l'étranger.
  - Art. 5 : la nationalité est un droit souverain, mais l'art. 5 ne mentionne ni citoyenneté de l'UE ni perte de nationalité (CJUE C-135/08 *Rottmann*, proportionnalité). L'art. 5 omet l'enfant né en France (double droit du sol) et la nationalité d'un enfant né de GPA.
  - Art. 20 : le règlement 2019/1111 est visé sans prévoir les motifs de non-reconnaissance (ordre public, intérêt de l'enfant), de sorte que « de plein droit » est trop large. Les règlements 2016/1103 et 2016/1104 (régimes matrimoniaux, partenariats) sont absents, alors que l'art. 11 laisse un choix libre.
  - Art. 65 : « sans autre limite que les lois de police » est incorrect. Les arts. 6 (consommateur), 8 (travail), 9 Rome I et le règlement Rome II sont ignorés (art. 85 renvoie « au lieu du dommage » sans qualifier les exceptions).
  - Art. 49 : le choix de loi doit être exprès et formel (art. 22 R. 650/2012).
- **Base :** Règl. 2016/1191, 2016/1103-1104, 2019/1111, 650/2012, 593/2008, 864/2007 ; CJUE C-490/20 *Pancharevo* (filiation, libre circulation).

**T-07** | TERRAIN | **HAUTE** | Art. 89, 90, 87, 35, 83 (et 6, 24, 36)
- **Faille :** L'abrogation de 2 897 articles d'un coup, sans table de concordance ni dispositions transitoires, crée des vides. Les textes renvoyant à des articles abrogés restent en l'état : Code de commerce, CPC, Code de la consommation, CGI (droits de mutation, assurance-vie, fiducie), Code pénal (art. 226-4, 226-4-2), Code de la sécurité sociale. Les « Code de la consommation minimal » et « CGPPP minimal » (art. 37, 61) n'existent pas. Le décret « ne pouvant excéder 50 articles » (art. 90) est irréaliste pour des registres (foncier, sûretés, successions, état civil, fiducie) et méconnaît la compétence du pouvoir réglementaire. Six mois suffisent mal pour le registre foncier, la dématérialisation des hypothèques et l'état civil unique. L'art. 87 impose la coexistence de deux droits pour plusieurs décennies (baux, successions longues). Cela rend inintelligible le droit applicable (objectif d'accessibilité et d'intelligibilité de la loi).
- **Base :** DC 99-421 (accessibilité et intelligibilité) ; DC 2004-500 ; art. 34 C ; art. 21 C (pouvoir réglementaire) ; art. 15 DDHC ; RGPD pour les registres.

**T-08** | AVO | **MOYENNE** | Art. 3, 4, 12, 13, 15, 22, 24, 36, 88
- **Faille :** Plusieurs vides de sanctions et de procédure.
  - Art. 3 et 4 : aucune sanction de nullité ni d'indemnisation de la violation de l'intégrité corporelle. La GPA, la maternité pour autrui et les actes de procréation ne sont pas traités (art. 4 : « non-patrimonialité » sans nullité de convention). L'art. 15 ne règle pas la filiation en PMA ni l'accès aux origines.
  - Art. 13 : le divorce déposé devant notaire sans protection de l'enfant mineur capable de discernement (art. 388-1 ancien ; CEDH) ni contrôle des violences conjugales. L'art. 18 exclut les violences mais l'art. 13 non.
  - Art. 22 : un mandat de protection future « prévaut sur toute mesure judiciaire », sans contrôle du juge sur l'abus ou l'incapacité, d'où un risque de contournement.
  - Art. 24 : la capacité par « simple déclaration » ouvre la voie aux associations frauduleuses (financement, secte, blanchiment), sans contrôle ni dissolution (loi du 24 août 2021).
  - Art. 36 : fiducie ouverte aux particuliers sans régime de fraude fiscale (TRACFIN, LCB-FT, directive 2015/849 et 5e directive sur les registres de bénéficiaires effectifs).
  - Art. 88 : l'open data des décisions exige un régime de pseudonymisation et un risque de ré-identification (RGPD art. 5, 9 ; loi du 23 mars 2019, art. 33).
- **Base :** Art. 16 DDHC ; art. 34 C ; DC 94-343/344 (dignité) ; CEDH *Mennesson*, *Mandet* ; Dir. 2015/849 ; RGPD.

---
## Passe 2 — Arbitrage & Amendements Blue Team

# PASSE 2 — Arbitrage Blue Team (légistique sobre)

## 1. Tableau de décision

| Ticket | Décision | Action | Justification |
|---|---|---|---|
| **T-01** | **ACCEPTER** (partiel) | Réécriture art. 27 et 79 | Évacuer un domicile sans juge, sans recours ni proportionnalité, viole l'art. 16 DDHC et l'art. 8 CEDH (*Winterstein*). L'exclusion de la trêve hivernale pour les squatteurs est conservée (DC 2023-854). |
| **T-02** | **REJETER** / RISQUE | Aucune | La réserve n'a pas de valeur constitutionnelle. L'absence de réserve n'est pas contraire à l'ordre public international (Cass. 1re civ., 27 sept. 2017, *Jarre*). Le sort du conjoint relève d'un choix politique. Risque résiduel : clawback par certains États tiers. |
| **T-03** | **ACCEPTER** | Art. 61, 66 + nouvel art. 91 | Il y a infraction aux directives 93/13, 2019/770, 2019/771 et 2011/83, qui sont d'harmonisation impérative. En revanche, l'exonération pour risque de développement reste permise (dir. 2024/2853, art. 11) ; seul un renvoi de transposition est ajouté. |
| **T-04** | **REJETER** (micro-fix) | Une incise à l'art. 61 | Exclure l'imprévision et le déséquilibre significatif entre professionnels est constitutionnel (droit antérieur à 2016). Seule la clause qui vide l'obligation essentielle est neutralisée (*Chronopost*), pour la cohérence de l'art. 56. |
| **T-05** | **ACCEPTER** (partiel) | Art. 81, 84 | La rupture avec le Code du travail (super-privilège des salariés, AGS, dir. 2008/94) et avec le livre VI du Code de commerce est réelle. Le pacte commissoire est exclu envers le consommateur. Le rang des privilèges fiscaux reste un choix politique. |
| **T-06** | **ACCEPTER** (partiel) | Art. 6, 20, 49, 65 | L'art. 65 est juridiquement faux (Rome I, art. 3 §3-4, 6 et 8). Les art. 20 et 49 doivent être alignés sur les règlements. Le droit du sol et la GPA sont rejetés : ils relèvent d'un choix souverain, et la perte de nationalité n'est pas prévue, donc *Rottmann* n'est pas en jeu. |
| **T-07** | **ACCEPTER** | Art. 37, 61, 89, 90 + nouvel art. 92 | Les renvois inter-codes deviennent caducs, des « codes minimaux » inexistants sont cités et le plafond de 50 articles est inopérant (art. 21 C). L'objectif d'intelligibilité est méconnu (DC 99-421). |
| **T-08** | **ACCEPTER** (partiel) | Art. 4, 13, 22, 24, 36, 88 | Ce sont de vrais vides : la convention de GPA serait licite en application de l'art. 2, le mandat de protection échappe à tout contrôle de l'abus, la parole de l'enfant n'est pas garantie (CIDE, art. 12), et le RGPD et la LCB-FT ne sont pas articulés. La PMA et les origines restent en RISQUE et relèvent du Code de la santé publique. |

## 2. Texte normatif prêt à insérer

**Art. 27 — Occupation illicite (rédaction intégrale)**
> Constitue une voie de fait l'introduction et le maintien dans le domicile ou l'immeuble d'autrui à l'aide de manœuvres, menaces, voies de fait ou contrainte. Sur justification de son titre, le propriétaire ou le titulaire du droit de jouissance obtient :
> - soit du préfet une mise en demeure de quitter les lieux sous vingt-quatre heures, suivie de l'évacuation forcée. Cette décision peut faire l'objet d'un recours suspensif devant le juge administratif, qui statue sous quarante-huit heures ;
> - soit du juge des référés, après débat contradictoire, l'expulsion sous quarante-huit heures.
>
> La trêve hivernale et les délais de grâce ne sont pas applicables. L'occupant entré dans les lieux en vertu d'un titre, même expiré ou résilié, relève de l'article 79.

**Art. 79 — dernière phrase remplacée par :**
> Le juge statue en référé sous trente jours ; il peut, au vu de la situation de l'occupant de bonne foi, accorder un délai de grâce n'excédant pas trois mois. Le refus de concours de la force publique engage la responsabilité de l'État dans les conditions du droit commun.

**Art. 61 — rédaction :**
> Les clauses fixant forfaitairement l'indemnité due en cas d'inexécution ou limitant la responsabilité contractuelle s'appliquent pleinement entre parties, hors dol ou faute lourde, et sauf si elles privent de sa substance l'obligation essentielle du débiteur. Elles sont soumises à l'article 91.

**Art. 66 — dernière phrase remplacée par :**
> Le vendeur garantit la délivrance conforme et l'absence de vices cachés. Entre professionnels, cette garantie peut être exclue ou limitée par une clause licite, sauf vices connus du vendeur.

**Art. 81 — phrase ajoutée :**
> Le pacte commissoire est sans effet lorsque le constituant est un consommateur.

**Art. 84 — rédaction :**
> Sous réserve des privilèges et garanties des créances salariales prévus par le code du travail et des règles des procédures collectives du code de commerce, les privilèges généraux de l'État et des organismes sociaux ne priment pas les sûretés réelles régulièrement publiées antérieurement.

**Art. 6 — phrase ajoutée :**
> Une copie ou un extrait certifié, revêtu le cas échéant du formulaire multilingue prévu par le règlement (UE) 2016/1191, est délivré sur demande pour usage à l'étranger.

**Art. 20 — fin de l'article remplacée par :**
> … sont reconnues et exécutées en France sans procédure d'exequatur, sous réserve des motifs de refus prévus par ce règlement. Les régimes matrimoniaux et les effets patrimoniaux des partenariats enregistrés sont régis par les règlements (UE) 2016/1103 et 2016/1104.

**Art. 49 — remplacer « sauf choix exprès » par :**
> sauf choix de la loi de sa nationalité formulé dans les conditions de l'article 22 de ce règlement.

**Art. 65 — rédaction :**
> Conformément au règlement (CE) n° 593/2008, le contrat international est régi par la loi choisie par les parties, dans les limites prévues par ce règlement, notamment en faveur des consommateurs et des travailleurs et au titre des lois de police. Les obligations non contractuelles sont régies par le règlement (CE) n° 864/2007.

**Art. 4 — phrase ajoutée :**
> Toute convention portant sur la procréation ou la gestation pour le compte d'autrui, ou conférant une valeur patrimoniale au corps humain, à ses éléments ou à ses produits, est nulle de nullité absolue.

**Art. 13 — phrase ajoutée :**
> La voie conventionnelle est fermée lorsqu'un enfant mineur capable de discernement demande à être entendu par le juge, ou en cas de violences conjugales alléguées.

**Art. 22 — phrase ajoutée :**
> Tout intéressé peut saisir le juge pour contester la mise en œuvre du mandat, son exécution ou l'aptitude du mandataire. Le juge peut le révoquer en cas d'abus ou d'insuffisance de protection.

**Art. 24 — phrase ajoutée :**
> Le tribunal judiciaire prononce, à la demande du ministère public ou de tout intéressé, la dissolution de la personne morale dont l'objet ou l'activité est illicite.

**Art. 36 — phrase ajoutée :**
> La fiducie est déclarée au registre des bénéficiaires effectifs et soumise aux obligations de lutte contre le blanchiment de capitaux et le financement du terrorisme du code monétaire et financier.

**Art. 88 — ajouter après « pseudonymisées » :**
> dans des conditions prévenant tout risque de réidentification des personnes, conformément au règlement (UE) 2016/679.

**Art. 37 et art. 61 — corrections de renvoi :**
- Art. 37 : remplacer « Code général de la propriété des personnes publiques minimal » par « code général de la propriété des personnes publiques ».
- Art. 61 : la référence au « Code de la consommation minimal » est supprimée par la nouvelle rédaction de l'article.

**Art. 89 — phrase ajoutée :**
> Les dispositions légales et réglementaires faisant référence aux articles abrogés s'entendent comme visant les articles correspondants du présent code, selon la table de concordance prévue à l'article 92.

**Art. 90 — rédaction :**
> Le présent code entre en vigueur six mois après sa promulgation. Les articles 6, 35, 47, 81, 82 et 83 entrent en vigueur à la date d'ouverture des registres numériques fixée par décret en Conseil d'État, et au plus tard vingt-quatre mois après la promulgation. Jusqu'à cette date, les registres existants demeurent applicables.

**Nouvel art. 91 — Protection impérative du consommateur**
> Les dispositions du présent code s'appliquent sans préjudice des règles impératives du code de la consommation. Ces règles transposent notamment les directives 93/13/CEE, 2011/83/UE, (UE) 2019/770, (UE) 2019/771 et (UE) 2024/2853 et portent sur les clauses abusives, relevées d'office par le juge, sur la garantie légale de conformité et sur la responsabilité du fait des produits défectueux. Aucune clause ne peut y déroger au détriment du consommateur.

**Nouvel art. 92 — Concordance et transition**
> Une table de concordance entre les articles abrogés et ceux du présent code est annexée à la loi de promulgation et publiée en données ouvertes. Les baux en cours demeurent régis par la loi ancienne jusqu'à leur prochain renouvellement ou tacite reconduction.

## 3. Verdict chiffré

`90 articles actuels -> 92 articles V2` : 2 nouveaux articles (91, 92), 22 articles modifiés et 0 réintroduction bureaucratique. Les tickets T-02 et T-04 sont rejetés au fond.

Six failles critiques ou hautes sont neutralisées : expulsion sans juge (T-01), infraction aux directives consommateurs (T-03), rupture avec les codes du travail et de commerce (T-05), règles Rome I et règlements familiaux (T-06), vide de renvois inter-codes (T-07) et nullité de la GPA ou abus du mandat de protection (T-08). Restent en RISQUE : le clawback successoral par des États tiers et la filiation en PMA.
