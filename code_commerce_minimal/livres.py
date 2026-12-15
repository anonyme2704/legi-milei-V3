"""
Code de commerce minimal — assemblage des livres (151 articles), de la matrice UE, des risques et de la concordance.
"""
from __future__ import annotations

from code_commerce_minimal import livre_1_2, livre_3, livre_4, livre_5_6, livre_7
from code_commerce_minimal import exigences_livre_1_2, exigences_livre_3, exigences_livre_4, exigences_livre_5_6, exigences_livre_7
from code_commerce_minimal import risques_livre_1_2, risques_livre_3, risques_livre_4, risques_livre_5_6, risques_livre_7
from code_commerce_minimal import concordance_livre_1_2, concordance_livre_3, concordance_livre_4, concordance_livre_5_6

_LIVRES = (livre_1_2, livre_3, livre_4, livre_5_6, livre_7)
_EXIG = (exigences_livre_1_2, exigences_livre_3, exigences_livre_4, exigences_livre_5_6, exigences_livre_7)
_RISK = (risques_livre_1_2, risques_livre_3, risques_livre_4, risques_livre_5_6, risques_livre_7)
_CONC = (concordance_livre_1_2, concordance_livre_3, concordance_livre_4, concordance_livre_5_6)

ARTICLES: list[dict] = [a for m in _LIVRES for a in m.ARTICLES]
EXIGENCES: list[tuple] = [r for m in _EXIG for r in m.EXIGENCES]
SOUPLESSES: list[tuple] = [r for m in _EXIG for r in getattr(m, "SOUPLESSES", [])]
RISQUES: list[dict] = [r for m in _RISK for r in m.RISQUES]


def _merge_concordance() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for m in _CONC:
        for cx, v in getattr(m, "CONCORDANCE", {}).items():
            assert cx not in out, f"Directive {cx} déclarée par deux livres"
            out[cx] = {"id": v["id"], "articles": list(v["articles"]), "sans_objet": dict(v.get("sans_objet", {}))}
    # Directive partagée entre livres (2017/1132 : registre au livre II, droit des sociétés au livre III)
    for m in _CONC:
        for cx, v in getattr(m, "CONCORDANCE_PARTIELLE", {}).items():
            cur = out.setdefault(cx, {"id": v["id"], "articles": [], "sans_objet": {}})
            cur["articles"] = sorted(set(cur["articles"]) | set(v["articles"]))
            cur["sans_objet"].update(v.get("sans_objet", {}))
    return out


CONCORDANCE_SPEC = _merge_concordance()
