#!/usr/bin/env python3
"""
Télécharge depuis CELLAR (SPARQL officiel, 0 €) toutes les mesures nationales d'exécution (NIM)
déclarées par la France pour les directives de l'Union, avec :
  - la directive transposée (CELEX), son statut en vigueur, son titre et ses codes du répertoire ;
  - le titre de la mesure française (ex. « Article L1251-25 - Code du travail »).
Ces titres permettent de rattacher chaque directive aux codes français qui la transposent,
bien plus sûrement que les citations de directives dans le texte des codes (rappel de 7 % seulement
mesuré sur le Code du travail).
Sortie : extracted/opendata/eu_cellar/nim_france.json
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import time

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.fetch_eu_opendata import _sparql

OUT = PROJECT_ROOT / "extracted" / "opendata" / "eu_cellar" / "nim_france.json"
PREFIX = "PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>\n"
FRA = "<http://publications.europa.eu/resource/authority/country/FRA>"
PAGE = 2500


def _paged(body: str, order: str) -> list[dict]:
    rows: list[dict] = []
    off = 0
    while True:
        q = f"{PREFIX}{body}\nORDER BY {order}\nLIMIT {PAGE} OFFSET {off}"
        for attempt in range(4):
            try:
                page = _sparql(q, timeout=180)
                break
            except Exception as exc:  # noqa: BLE001
                print(f"  retry {attempt + 1} offset {off}: {exc}", flush=True)
                time.sleep(5 * (attempt + 1))
        else:
            raise RuntimeError(f"échec SPARQL à l'offset {off}")
        rows += page
        print(f"  +{len(page)} (total {len(rows)})", flush=True)
        if len(page) < PAGE:
            return rows
        off += PAGE


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    print("[NIM-FR] 1. Mesures françaises et directives transposées…", flush=True)
    nim_rows = _paged(f"""
SELECT DISTINCT ?nim ?celex ?title WHERE {{
  ?nim cdm:measure_national_implementing_implements_resource_legal ?dir ;
       cdm:measure_national_implementing_implemented_by_country {FRA} .
  ?dir cdm:resource_legal_id_celex ?celex .
  OPTIONAL {{ ?e cdm:expression_belongs_to_work ?nim ; cdm:expression_title ?title . }}
}}""", "?nim ?title")

    print("[NIM-FR] 2. Métadonnées des directives (en vigueur, titre, répertoire)…", flush=True)
    meta_rows = _paged(f"""
SELECT DISTINCT ?celex ?inforce ?dircode ?titre WHERE {{
  ?nim cdm:measure_national_implementing_implements_resource_legal ?dir ;
       cdm:measure_national_implementing_implemented_by_country {FRA} .
  ?dir cdm:resource_legal_id_celex ?celex .
  OPTIONAL {{ ?dir cdm:resource_legal_in-force ?inforce . }}
  OPTIONAL {{ ?dir cdm:resource_legal_is_about_concept_directory-code ?dircode . }}
  OPTIONAL {{ ?ex cdm:expression_belongs_to_work ?dir ;
              cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/FRA> ;
              cdm:expression_title ?titre . }}
}}""", "?celex ?dircode")

    directives: dict[str, dict] = {}
    for r in meta_rows:
        cx = r["celex"]["value"]
        d = directives.setdefault(cx, {"in_force": None, "titre": "", "repertoire": set()})
        if "inforce" in r:
            d["in_force"] = r["inforce"]["value"] in ("1", "true")
        if "dircode" in r:
            d["repertoire"].add(r["dircode"]["value"].rsplit("/", 1)[-1])
        if "titre" in r and not d["titre"]:
            d["titre"] = r["titre"]["value"][:300]
    nims = [{"nim": r["nim"]["value"].rsplit("/", 1)[-1], "celex": r["celex"]["value"],
             "titre": r.get("title", {}).get("value", "")} for r in nim_rows]
    out = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "nims": nims,
        "directives": {k: {**v, "repertoire": sorted(v["repertoire"])} for k, v in directives.items()},
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    print(f"[NIM-FR] {len(nims)} lignes NIM, {len(directives)} directives -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
