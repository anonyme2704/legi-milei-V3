> **Périmé** : ce rapport portait sur les tables de la V10.3, remplacées en V10.5 par `data/concordance/` et `scripts/construire_concordance.py`.

# Vérification déterministe des 50 tables de concordance contre LEGI (159 121 articles)

- **Date** : 2026-12-16 22:54 · **Coût API** : `0 €` (100 % déterministe sur `db/legi_articles_index.json`)
- **Lignes totales** : **2,902** articles mappés sur **50/50 codes**
- **Références LEGI vérifiées** : **2,134 / 2,156 (`98.98 %`)** (`1,731` exactes + `403` plages/sections LEGI valides)
- **Articles nouveaux / socle UE-Constitution** : **746**
- **Références à relire manuellement** : **22** (`1.02 %`)

| Code minimal | Total | Exact LEGI | Plage LEGI | Nouveau/UE | À vérifier | Taux vérifié |
|---|---:|---:|---:|---:|---:|---:|
| **Code pénitentiaire minimal** | 50 | 6 | 16 | 24 | 4 | **84.6 %** |
| **Code de procédure pénale minimal** | 81 | 0 | 65 | 12 | 4 | **94.2 %** |
| **Code de l'expropriation minimal** | 35 | 1 | 20 | 13 | 1 | **95.5 %** |
| **Code de la défense minimal** | 56 | 26 | 18 | 10 | 2 | **95.7 %** |
| **Code de la commande publique minimal (V2.1 — 56 articles)** | 56 | 28 | 19 | 7 | 2 | **95.9 %** |
| **Code unique Justice militaire & Service national minimal** | 40 | 15 | 13 | 11 | 1 | **96.6 %** |
| **Code des relations entre le public et l'administration (CRPA) minimal** | 45 | 25 | 4 | 15 | 1 | **96.7 %** |
| **Code du travail minimal** | 106 | 90 | 1 | 13 | 2 | **97.8 %** |
| **Code général des impôts minimal** | 63 | 43 | 1 | 18 | 1 | **97.8 %** |
| **Code de la sécurité intérieure (CSI) minimal** | 57 | 42 | 4 | 10 | 1 | **97.9 %** |
| **Code civil minimal** | 92 | 77 | 1 | 13 | 1 | **98.7 %** |
| **Code pénal minimal** | 84 | 67 | 8 | 8 | 1 | **98.7 %** |
| **Code de commerce minimal** | 151 | 119 | 14 | 17 | 1 | **99.3 %** |
| **Code de la sécurité sociale minimal** | 62 | 21 | 4 | 37 | 0 | **100.0 %** |
| **Code de l'urbanisme & construction minimal** | 62 | 36 | 5 | 21 | 0 | **100.0 %** |
| **Code de l'environnement minimal** | 63 | 54 | 2 | 7 | 0 | **100.0 %** |
| **Code de la santé publique minimal** | 63 | 49 | 3 | 11 | 0 | **100.0 %** |
| **Code unique Artisanat, Tourisme, Sport & Cinéma minimal (V2.1 — 56 articles)** | 56 | 39 | 2 | 15 | 0 | **100.0 %** |
| **Code des assurances minimal (V2.0 — 52 articles)** | 52 | 40 | 6 | 6 | 0 | **100.0 %** |
| **Code de l'action sociale et des familles minimal** | 57 | 31 | 2 | 24 | 0 | **100.0 %** |
| **CESEDA (Étrangers et Asile) minimal** | 57 | 34 | 5 | 18 | 0 | **100.0 %** |
| **Code général de la propriété des personnes publiques (CG3P) minimal** | 46 | 27 | 0 | 19 | 0 | **100.0 %** |
| **Code général des collectivités territoriales minimal (V3.2 — 57 articles)** | 57 | 36 | 3 | 18 | 0 | **100.0 %** |
| **Code général de la fonction publique minimal (V2.0 — 51 articles)** | 51 | 30 | 2 | 19 | 0 | **100.0 %** |
| **Code des impositions sur les biens et services (CIBS) minimal** | 47 | 15 | 8 | 24 | 0 | **100.0 %** |
| **Code de justice administrative (CJA) minimal** | 47 | 27 | 4 | 16 | 0 | **100.0 %** |
| **Code des juridictions financières (CJF) minimal** | 47 | 20 | 5 | 22 | 0 | **100.0 %** |
| **Code de la justice pénale des mineurs minimal** | 45 | 26 | 6 | 13 | 0 | **100.0 %** |
| **Code de clôture Outre-mer, Distinctions & Micro-codes minimal** | 37 | 18 | 11 | 8 | 0 | **100.0 %** |
| **Code de l'organisation judiciaire (COJ) minimal** | 45 | 20 | 13 | 12 | 0 | **100.0 %** |
| **Code monétaire et financier minimal (V2.1 — 62 articles)** | 62 | 44 | 1 | 17 | 0 | **100.0 %** |
| **Code de la consommation minimal (V3.1)** | 78 | 56 | 11 | 11 | 0 | **100.0 %** |
| **Code des postes et des communications électroniques minimal (V3.1 — 51 articles)** | 51 | 29 | 18 | 4 | 0 | **100.0 %** |
| **Code des douanes minimal** | 47 | 4 | 28 | 15 | 0 | **100.0 %** |
| **Code de l'éducation minimal (V2.0 — 56 articles)** | 56 | 25 | 0 | 31 | 0 | **100.0 %** |
| **Code électoral minimal** | 55 | 41 | 5 | 9 | 0 | **100.0 %** |
| **Code de l'énergie minimal (V2.1 — 51 articles)** | 51 | 36 | 6 | 9 | 0 | **100.0 %** |
| **Code forestier minimal** | 46 | 30 | 6 | 10 | 0 | **100.0 %** |
| **Code minier minimal** | 46 | 27 | 5 | 14 | 0 | **100.0 %** |
| **Code de la mutualité minimal** | 42 | 15 | 4 | 23 | 0 | **100.0 %** |
| **Code du patrimoine minimal** | 52 | 28 | 3 | 21 | 0 | **100.0 %** |
| **Code unique des pensions publiques, militaires & marins minimal** | 46 | 23 | 4 | 19 | 0 | **100.0 %** |
| **Code de la propriété intellectuelle minimal (V2.0 — 57 articles)** | 57 | 49 | 1 | 7 | 0 | **100.0 %** |
| **Code des procédures civiles d'exécution minimal** | 46 | 35 | 1 | 10 | 0 | **100.0 %** |
| **Code de procédure civile minimal** | 60 | 49 | 0 | 11 | 0 | **100.0 %** |
| **Code de la recherche minimal** | 46 | 21 | 11 | 14 | 0 | **100.0 %** |
| **Code de la route minimal** | 92 | 47 | 24 | 21 | 0 | **100.0 %** |
| **Code rural et de la pêche maritime minimal (V2.1 — 55 articles)** | 55 | 48 | 0 | 7 | 0 | **100.0 %** |
| **Code des transports minimal (V2.0 — 60 articles)** | 63 | 43 | 9 | 11 | 0 | **100.0 %** |
| **Code de la voirie routière minimal** | 41 | 19 | 1 | 21 | 0 | **100.0 %** |

## Échantillon des références à relire manuellement

- `code_travail_minimal` **Art. 12** : `L. 1351-1 ; L. 1351-2`
- `code_travail_minimal` **Art. 31** : `L. 1229-1 à L. 1229-3`
- `code_civil_minimal` **Art. 36** : `Art. 2011 à 2031`
- `code_penal_minimal` **Art. 18** : `Art. 706-141 à 706-164`
- `code_proc_pen_minimal` **Art. 15** : `Art. 695-11 à 695-47 CPP`
- `code_proc_pen_minimal` **Art. 20** : `Art. 63-1, 63-2, 63-3 CPP`
- `code_proc_pen_minimal` **Art. 42** : `145-1, 145-2, 145-3, 145-4`
- `code_proc_pen_minimal` **Art. 71** : `Art. 801-1`
- `code_cgi_minimal` **Art. 31** : `Art. 283-2 à 283-2 nonies CGI`
- `code_commerce_minimal` **Art. 99** : `L. 823-19 à L. 823-21, L. 823-22, L. 823-23`
- `code_commande_publique_minimal` **Art. 36** : `L. 219-20 à L. 219-22`
- `code_commande_publique_minimal` **Art. 46** : `L. 2180-1 à L. 2180-3 ; R. 2180-1 à R. 2180-4`
- `code_crpa_minimal` **Art. 34** : `L. 911-9 CJA`
- `code_csi_minimal` **Art. 54** : `L. 891-1 à L. 891-3`
- `code_defense_minimal` **Art. 55** : `L. 1191-1 à L. 1191-2`
- `code_defense_minimal` **Art. 56** : `L. 1201-1 à L. 1201-9`
- `code_expropriation_minimal` **Art. 30** : `L. 21-1 à L. 21-2, R. 21-1 à R. 21-3`
- `code_justice_mil_sn_minimal` **Art. 1** : `L. 1-1 à L. 1-3`
- `code_penitentiaire_minimal` **Art. 24** : `L. 419-1 à L. 419-4`
- `code_penitentiaire_minimal` **Art. 31** : `Art. 712-16-1 C. pr. pén.`
- `code_penitentiaire_minimal` **Art. 32** : `Art. 720-1-1 C. pr. pén.`
- `code_penitentiaire_minimal` **Art. 44** : `Art. R. 57-7-1 à R. 57-7-33 C. pr. pén.`
