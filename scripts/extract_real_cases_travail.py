# -*- coding: utf-8 -*-
"""Extrait localement (0 €) 15 affaires réelles variées (Cour de cassation Chambre sociale + QPC Conseil constitutionnel)
portant sur le Code du travail, depuis les archives Open Data DILA locales, pour stress-tester le Code du travail minimal.
"""
from __future__ import annotations

import json
import pathlib
import re
import tarfile
import xml.etree.ElementTree as ET
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
OPENDATA_DIR = PROJECT_ROOT / "extracted" / "opendata"
OUT_JSON = PROJECT_ROOT / "data" / "stress_test_cases_travail.json"

THEMES_CASS = [
    ("licenciement_faute", ["licenciement", "faute grave", "cause réelle et sérieuse"]),
    ("temps_travail_heures_supp", ["heures supplémentaires", "temps de travail", "forfait"]),
    ("conges_payes_maladie", ["congés payés", "arrêt maladie", "directive 2003/88"]),
    ("periode_essai_rupture", ["période d'essai", "rupture", "délai de prévenance"]),
    ("harcelement_sante", ["harcèlement", "obligation de sécurité", "inaptitude"]),
    ("licenciement_economique", ["licenciement économique", "reclassement", "motif économique"]),
    ("transfert_entreprise", ["l. 1224-1", "transfert d'entreprise", "entité économique"]),
    ("discrimination_egalite", ["discrimination", "égalité de traitement", "syndical"]),
    ("cdd_requalification", ["requalification", "contrat à durée déterminée", "cdd"]),
    ("greve_representants", ["grève", "salarié protégé", "comité social"]),
    ("salaire_smic_prime", ["rappel de salaire", "smic", "rémunération"]),
    ("clause_non_concurrence", ["non-concurrence", "contrepartie financière", "clause"]),
]


def clean_xml_text(xml_bytes: bytes) -> tuple[str, str, str, str]:
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return "", "", "", ""
    title = root.findtext(".//TITRE") or root.findtext(".//NUM") or ""
    date_dec = root.findtext(".//DATE_DEC") or root.findtext(".//DATE_DECISION") or ""
    formation = root.findtext(".//FORMATION") or root.findtext(".//JURIDICTION") or ""
    body_parts = [t.strip() for t in root.itertext() if t and t.strip()]
    full_txt = re.sub(r"\s+", " ", " ".join(body_parts))
    return title.strip(), date_dec.strip(), formation.strip(), full_txt


def extract_cass_cases(tar_path: pathlib.Path, max_scan: int = 35000) -> list[dict]:
    found: dict[str, dict] = {}
    scanned = 0
    with tarfile.open(tar_path, "r:gz") as tf:
        for m in tf:
            if not m.isfile() or not m.name.endswith(".xml"):
                continue
            scanned += 1
            if scanned > max_scan or len(found) >= len(THEMES_CASS):
                break
            f = tf.extractfile(m)
            if not f:
                continue
            raw = f.read()
            if b"Chambre sociale" not in raw and b"CHAMBRE_SOCIALE" not in raw and b"code du travail" not in raw.lower():
                continue
            title, date_dec, formation, full_txt = clean_xml_text(raw)
            if len(full_txt) < 1200 or len(full_txt) > 18000:
                continue
            low = full_txt.lower()
            if "code du travail" not in low:
                continue
            for theme, kws in THEMES_CASS:
                if theme in found:
                    continue
                if sum(1 for k in kws if k in low) >= 2:
                    found[theme] = {
                        "id": f"CASS-{len(found)+1:02d}",
                        "source": "Cour de cassation — Chambre sociale (DILA Open Data)",
                        "theme": theme,
                        "reference": title or pathlib.Path(m.name).stem,
                        "date": date_dec,
                        "excerpt": full_txt[:3200],
                    }
                    break
    return list(found.values())


def extract_constit_cases(tar_path: pathlib.Path, limit: int = 3) -> list[dict]:
    cases = []
    with tarfile.open(tar_path, "r:gz") as tf:
        for m in tf:
            if not m.isfile() or not m.name.endswith(".xml"):
                continue
            if len(cases) >= limit:
                break
            f = tf.extractfile(m)
            if not f:
                continue
            raw = f.read()
            if b"code du travail" not in raw.lower() or b"QPC" not in raw:
                continue
            title, date_dec, formation, full_txt = clean_xml_text(raw)
            if len(full_txt) < 1500:
                continue
            cases.append({
                "id": f"QPC-{len(cases)+1:02d}",
                "source": "Conseil constitutionnel — QPC (DILA Open Data)",
                "theme": "qpc_travail",
                "reference": title or pathlib.Path(m.name).stem,
                "date": date_dec,
                "excerpt": full_txt[:3200],
            })
    return cases


def main() -> int:
    cass_tars = sorted(OPENDATA_DIR.glob("Freemium_cass_global_*.tar.gz"))
    constit_tars = sorted(OPENDATA_DIR.glob("Freemium_constit_global_*.tar.gz"))
    if not cass_tars or not constit_tars:
        print("Archives DILA introuvables dans", OPENDATA_DIR)
        return 1
    cass = extract_cass_cases(cass_tars[0])
    qpc = extract_constit_cases(constit_tars[0], limit=3)
    all_cases = cass + qpc
    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "count": len(all_cases),
        "cass_count": len(cass),
        "qpc_count": len(qpc),
        "cases": all_cases,
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"EXTRAIT: {len(all_cases)} affaires réelles ({len(cass)} Cassation sociale + {len(qpc)} QPC) -> {OUT_JSON}")
    for c in all_cases:
        print(f"  - {c['id']} [{c['theme']}] {c['date']} | {c['reference'][:70]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
