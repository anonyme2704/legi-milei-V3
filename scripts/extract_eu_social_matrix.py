#!/usr/bin/env python3
"""
Parse les directives et règlements sociaux UE téléchargées depuis CELLAR et extrait :
  - nombre d'articles et volume en mots par directive,
  - toutes les clauses de souplesse / dérogation autorisées par l'UE (« Les États membres peuvent... »,
    « dérogations », « au choix », « au moins », « au plus »),
  - vérification verbatim des seuils clés utilisés dans le Code du travail minimal.
"""
from __future__ import annotations

import html
import json
from pathlib import Path
import re
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from pipeline.eu_context import _parse_articles_light

DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_social_directives"
OUT = PROJECT_ROOT / "data" / "eu_social_directives_matrix.json"

_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_FLEX_RE = re.compile(r"\b(?:les\s+[eé]tats\s+membres\s+peuvent|peuvent\s+d[eé]roger|ne\s+s['’]applique\s+pas|[àa]\s+l['’]exception\s+de|par\s+d[eé]rogation|facult[eé]|ne\s+comporte\s+aucune\s+obligation)\b", re.I)


def _clean_full(p: Path) -> str:
    return _WS_RE.sub(" ", html.unescape(_TAG_RE.sub(" ", p.read_text(encoding="utf-8", errors="replace")))).strip()


def main() -> int:
    manifest = json.loads((DIR / "manifest.json").read_text(encoding="utf-8"))
    rows = []
    for item in manifest:
        p = DIR / item["file"]
        arts = _parse_articles_light(p)
        full = _clean_full(p)
        flex_arts = [k for k, v in arts.items() if _FLEX_RE.search(v)]
        rows.append({
            "celex": item["celex"],
            "short": item["short"],
            "desc": item["desc"],
            "articles_parsed": len(arts),
            "words_full": len(full.split()),
            "flexibility_articles_count": len(flex_arts),
            "flexibility_articles_sample": flex_arts[:12],
        })
    # Vérifications verbatim des seuils critiques directement dans les XHTML officiels
    checks = {}
    def _find(fname: str, pat: str) -> str:
        t = _clean_full(DIR / fname)
        m = re.search(pat, t, re.I)
        return t[max(0, m.start() - 50) : m.end() + 140] if m else "NOT_FOUND"

    checks["2022_2041_no_smic_obligation"] = _find("32022L2041_Salaires_Minimaux_2022_2041.xhtml", r"l['’]obligation\s+de\s+mettre\s+en\s+place\s+un\s+salaire\s+minimum\s+l[eé]gal")
    checks["2003_88_opt_out_art22"] = _find("32003L0088_Temps_Travail_2003_88.xhtml", r"ne\s+pas\s+appliquer\s+l['’]article\s+6")
    checks["2003_88_4_weeks_leave"] = _find("32003L0088_Temps_Travail_2003_88.xhtml", r"cong[eé]\s+annuel\s+pay[eé]\s+d['’]au\s+moins\s+quatre\s+semaines")
    checks["2002_14_threshold_50"] = _find("32002L0014_Info_Consultation_2002_14.xhtml", r"au\s+moins\s+50\s+travailleurs")
    checks["2019_1152_probation_6m"] = _find("32019L1152_Conditions_Transparentes_2019_1152.xhtml", r"p[eé]riode\s+d['’]essai[^.]{0,120}?six\s+mois")
    checks["1999_70_clause5_cdd"] = _find("31999L0070_CDD_1999_70.xhtml", r"pr[eé]venir\s+les\s+abus")
    checks["1998_59_thresholds"] = _find("31998L0059_Licenciements_Coll_98_59.xhtml", r"au\s+moins\s+[eé]gal\s+[àa]\s+10")
    checks["2019_1158_paternity_10d"] = _find("32019L1158_Equilibre_Vie_Pro_2019_1158.xhtml", r"cong[eé]\s+de\s+paternit[eé]\s+de\s+dix\s+jours")
    checks["1992_85_maternity_14w"] = _find("31992L0085_Maternite_92_85.xhtml", r"au\s+moins\s+quatorze\s+semaines")
    checks["2019_1937_threshold_50"] = _find("32019L1937_Lanceurs_Alerte_2019_1937.xhtml", r"50\s+travailleurs\s+ou\s+plus")
    checks["2023_970_reporting_100"] = _find("32023L0970_Transparence_Salariale_2023_970.xhtml", r"au\s+moins\s+100\s+travailleurs")

    out = {"directives_count": len(rows), "directives": rows, "verbatim_floor_checks": checks}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[MATRIX-UE] {len(rows)} directives parsées -> {OUT}")
    for k, v in checks.items():
        print(f"  {k:32s}: {'OK' if v != 'NOT_FOUND' else 'MISS'} | {v[:105]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
