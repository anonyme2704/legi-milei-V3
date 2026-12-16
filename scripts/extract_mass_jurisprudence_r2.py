# -*- coding: utf-8 -*-
"""Round 2 — Extrait ~5 000 NOUVELLES décisions réelles (Cour de cassation + Conseil d'État + QPC)
STRICTEMENT DISJOINTES du Round 1 (zéro doublon avec data/mass_jurisprudence_50_codes.json), 0 € local.
"""
from __future__ import annotations

import json
import pathlib
import re
import tarfile
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
OPENDATA_DIR = PROJECT_ROOT / "extracted" / "opendata"
R1_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_50_codes.json"
OUT_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_r2_5000.json"

CODE_PATTERNS: list[tuple[str, list[str], int]] = [
    ("code_proc_civ_exec_minimal", ["code des procédures civiles d'exécution"], 120),
    ("code_proc_civ_minimal", ["code de procédure civile"], 220),
    ("code_proc_pen_minimal", ["code de procédure pénale"], 280),
    ("code_penitentiaire_minimal", ["code pénitentiaire"], 80),
    ("code_cjpm_minimal", ["justice pénale des mineurs", "ordonnance du 2 février 1945"], 80),
    ("code_penal_minimal", ["code pénal"], 280),
    ("code_travail_minimal", ["code du travail"], 300),
    ("code_civil_minimal", ["code civil"], 300),
    ("code_commerce_minimal", ["code de commerce"], 240),
    ("code_conso_minimal", ["code de la consommation"], 200),
    ("code_cgi_minimal", ["code général des impôts", "livre des procédures fiscales"], 260),
    ("code_secu_minimal", ["code de la sécurité sociale"], 260),
    ("code_sante_minimal", ["code de la santé publique"], 200),
    ("code_environnement_minimal", ["code de l'environnement"], 180),
    ("code_urba_construction_minimal", ["code de l'urbanisme", "code de la construction et de l'habitation"], 240),
    ("code_rural_minimal", ["code rural"], 140),
    ("code_transports_minimal", ["code des transports"], 120),
    ("code_route_minimal", ["code de la route"], 140),
    ("code_assurances_minimal", ["code des assurances"], 140),
    ("code_comofi_minimal", ["code monétaire et financier"], 140),
    ("code_commande_publique_minimal", ["code de la commande publique", "code des marchés publics"], 120),
    ("code_pi_minimal", ["code de la propriété intellectuelle"], 120),
    ("code_cgct_minimal", ["code général des collectivités territoriales"], 200),
    ("code_cgfp_minimal", ["code général de la fonction publique", "statut général des fonctionnaires"], 140),
    ("code_education_minimal", ["code de l'éducation"], 120),
    ("code_casf_minimal", ["code de l'action sociale et des familles"], 120),
    ("code_ceseda_minimal", ["code de l'entrée et du séjour des étrangers"], 180),
    ("code_csi_minimal", ["code de la sécurité intérieure"], 120),
    ("code_defense_minimal", ["code de la défense"], 80),
    ("code_cja_minimal", ["code de justice administrative"], 160),
    ("code_coj_minimal", ["code de l'organisation judiciaire"], 100),
    ("code_cjf_minimal", ["code des juridictions financières"], 60),
    ("code_electoral_minimal", ["code électoral"], 120),
    ("code_douanes_minimal", ["code des douanes"], 100),
    ("code_energie_minimal", ["code de l'énergie"], 80),
    ("code_cpce_minimal", ["code des postes et des communications électroniques"], 80),
    ("code_patrimoine_minimal", ["code du patrimoine"], 80),
    ("code_expropriation_minimal", ["code de l'expropriation"], 80),
    ("code_forestier_minimal", ["code forestier"], 60),
    ("code_minier_minimal", ["code minier"], 60),
    ("code_cg3p_minimal", ["code général de la propriété des personnes publiques"], 80),
    ("code_crpa_minimal", ["code des relations entre le public et l'administration"], 80),
    ("code_voirie_minimal", ["code de la voirie routière"], 60),
    ("code_pensions_minimal", ["code des pensions civiles et militaires", "code des pensions militaires d'invalidité"], 80),
    ("code_mutualite_minimal", ["code de la mutualité"], 60),
    ("code_recherche_minimal", ["code de la recherche"], 40),
    ("code_activites_minimal", ["code du sport", "code du tourisme", "code du cinéma", "code de l'artisanat"], 100),
    ("code_cibs_minimal", ["code des impositions sur les biens et services"], 60),
    ("code_justice_mil_sn_minimal", ["code de justice militaire", "code du service national"], 60),
    ("code_cloture_minimal", ["code de l'aviation civile", "légion d'honneur", "communes de la nouvelle-calédonie"], 60),
]

QUOTAS = {slug: q for slug, _, q in CODE_PATTERNS}


def parse_xml_fast(raw: bytes) -> tuple[str, str, str]:
    try:
        root = ET.fromstring(raw)
    except Exception:
        return "", "", ""
    title = (root.findtext(".//TITRE") or root.findtext(".//NUM") or root.findtext(".//Numero") or "").strip()
    date_dec = (root.findtext(".//DATE_DEC") or root.findtext(".//DATE_DECISION") or root.findtext(".//Date_Lecture") or "").strip()
    body = re.sub(r"\s+", " ", " ".join(t.strip() for t in root.itertext() if t and t.strip()))
    return title, date_dec, body


def match_code(low: str) -> str | None:
    for slug, kws, _ in CODE_PATTERNS:
        for k in kws:
            if k in low:
                return slug
    return None


def main() -> int:
    seen_refs: set[str] = set()
    if R1_JSON.exists():
        r1 = json.loads(R1_JSON.read_text(encoding="utf-8"))
        for slug, lst in r1.get("cases_by_code", {}).items():
            for c in lst:
                seen_refs.add(f"{slug}:{c.get('ref','')[:80]}:{c.get('date','')}")
    print(f"Round 1 références exclues : {len(seen_refs)}", flush=True)

    by_code: dict[str, list[dict]] = defaultdict(list)
    total_target = 5200

    def try_add(source: str, title: str, date_dec: str, body: str) -> bool:
        if len(body) < 800 or len(body) > 30000:
            return False
        low = body.lower()
        slug = match_code(low)
        if not slug or len(by_code[slug]) >= QUOTAS[slug]:
            return False
        ref_key = f"{slug}:{title[:80]}:{date_dec}"
        if ref_key in seen_refs:
            return False
        seen_refs.add(ref_key)
        start = max(0, len(body) // 5) if len(body) > 2500 else 0
        excerpt = body[:480] + (" ... " + body[start : start + 820] if start > 480 else body[480:1300])
        by_code[slug].append({
            "id": f"R2-{slug[:8]}-{len(by_code[slug])+1:03d}",
            "source": source,
            "date": date_dec,
            "ref": title[:110],
            "excerpt": excerpt[:1350],
        })
        return True

    # 1. Conseil d'État (tout le zip CE_202610.zip!)
    ce_zip = OPENDATA_DIR / "CE_202610.zip"
    if ce_zip.exists():
        with zipfile.ZipFile(ce_zip, "r") as zf:
            for name in zf.namelist():
                if not name.endswith(".xml"):
                    continue
                if sum(len(v) for v in by_code.values()) >= total_target:
                    break
                raw = zf.read(name)
                if b"code " not in raw.lower():
                    continue
                t, d, b = parse_xml_fast(raw)
                try_add("Conseil d'État", t or pathlib.Path(name).stem, d, b)

    # 2. Cour de cassation (scan profond jusqu'à 130 000 XML)
    cass_tars = sorted(OPENDATA_DIR.glob("Freemium_cass_global_*.tar.gz"))
    if cass_tars:
        scanned = 0
        with tarfile.open(cass_tars[0], "r:gz") as tf:
            for m in tf:
                if not m.isfile() or not m.name.endswith(".xml"):
                    continue
                scanned += 1
                if scanned > 130000 or sum(len(v) for v in by_code.values()) >= total_target:
                    break
                f = tf.extractfile(m)
                if not f:
                    continue
                raw = f.read()
                if b"code " not in raw.lower():
                    continue
                t, d, b = parse_xml_fast(raw)
                try_add("Cour de cassation", t or pathlib.Path(m.name).stem, d, b)

    total = sum(len(v) for v in by_code.values())
    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "total_cases": total,
        "codes_covered": len(by_code),
        "counts_by_code": {k: len(v) for k, v in sorted(by_code.items())},
        "cases_by_code": dict(sorted(by_code.items())),
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"EXTRACTION ROUND 2 OK : {total} NOUVELLES décisions sur {len(by_code)}/50 codes -> {OUT_JSON}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
