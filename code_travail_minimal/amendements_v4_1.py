# -*- coding: utf-8 -*-
"""
Amendements V4.1 — Contre-audit cross-model DeepSeek V4 Pro.

Colmate la faille procédurale de l'article 2 § 3 :
- Retire l'exclusion des procédures de « sécurité sociale » du champ de la présomption
  de salariat des travailleurs de plateformes afin d'assurer une conformité intégrale
  à l'article 5 § 1 de la directive (UE) 2024/2831 (procédures civiles, administratives
  et de sécurité sociale incluses ; seules les procédures fiscales et pénales restent exclues).
"""
from __future__ import annotations

AMENDEMENTS_V41: dict[int, dict] = {
    2: {
        "type_v3": ["CONFORMITE_UE"],
        "motif_v3": "V4.1 (Contre-audit DeepSeek V4 Pro) — Extension de la présomption de salariat des travailleurs de plateformes aux procédures de sécurité sociale (seules les procédures fiscales et pénales restant exclues), conformément à l'article 5 § 1 de la directive (UE) 2024/2831.",
        "remplacements": [
            (
                "Cette présomption s'applique dans toute procédure civile ou administrative portant sur le statut professionnel, à l'exclusion des procédures fiscales, pénales et de sécurité sociale ;",
                "Cette présomption s'applique dans toute procédure civile, administrative ou de sécurité sociale portant sur le statut professionnel, à l'exclusion des procédures fiscales et pénales ;",
            ),
        ],
    },
}
