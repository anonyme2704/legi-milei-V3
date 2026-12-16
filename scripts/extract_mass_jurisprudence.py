# -*- coding: utf-8 -*-
"""Extrait localement (0 €) un corpus propre de plusieurs milliers de décisions réelles
(Cour de cassation, Conseil d'État, QPC Conseil constitutionnel) mappées précisément à nos 50 codes minimaux.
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
OUT_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_50_codes.json"

# Règles de rattachement précis par nom de code officiel (du plus spécifique au plus général)
CODE_PATTERNS: list[tuple[str, list[str], int]] = [
    ("code_proc_civ_exec_minimal", ["code des procédures civiles d'exécution"], 60),
    ("code_proc_civ_minimal", ["code de procédure civile"], 80),
    ("code_proc_pen_minimal", ["code de procédure pénale"], 100),
    ("code_penitentiaire_minimal", ["code pénitentiaire"], 40),
    ("code_cjpm_minimal", ["justice pénale des mineurs", "ordonnance du 2 février 1945"], 40),
    ("code_penal_minimal", ["code pénal"], 100),
    ("code_travail_minimal", ["code du travail"], 120),
    ("code_civil_minimal", ["code civil"], 120),
    ("code_commerce_minimal", ["code de commerce"], 100),
    ("code_conso_minimal", ["code de la consommation"], 80),
    ("code_cgi_minimal", ["code général des impôts", "livre des procédures fiscales"], 100),
    ("code_secu_minimal", ["code de la sécurité sociale"], 100),
    ("code_sante_minimal", ["code de la santé publique"], 80),
    ("code_environnement_minimal", ["code de l'environnement"], 80),
    ("code_urba_construction_minimal", ["code de l'urbanisme", "code de la construction et de l'habitation"], 100),
    ("code_rural_minimal", ["code rural"], 60),
    ("code_transports_minimal", ["code des transports"], 60),
    ("code_route_minimal", ["code de la route"], 60),
    ("code_assurances_minimal", ["code des assurances"], 60),
    ("code_comofi_minimal", ["code monétaire et financier"], 60),
    ("code_commande_publique_minimal", ["code de la commande publique", "code des marchés publics"], 60),
    ("code_pi_minimal", ["code de la propriété intellectuelle"], 60),
    ("code_cgct_minimal", ["code général des collectivités territoriales"], 80),
    ("code_cgfp_minimal", ["code général de la fonction publique", "statut général des fonctionnaires"], 60),
    ("code_education_minimal", ["code de l'éducation"], 60),
    ("code_casf_minimal", ["code de l'action sociale et des familles"], 60),
    ("code_ceseda_minimal", ["code de l'entrée et du séjour des étrangers"], 80),
    ("code_csi_minimal", ["code de la sécurité intérieure"], 50),
    ("code_defense_minimal", ["code de la défense"], 40),
    ("code_cja_minimal", ["code de justice administrative"], 60),
    ("code_coj_minimal", ["code de l'organisation judiciaire"], 40),
    ("code_cjf_minimal", ["code des juridictions financières"], 30),
    ("code_electoral_minimal", ["code électoral"], 50),
    ("code_douanes_minimal", ["code des douanes"], 50),
    ("code_energie_minimal", ["code de l'énergie"], 40),
    ("code_cpce_minimal", ["code des postes et des communications électroniques"], 40),
    ("code_patrimoine_minimal", ["code du patrimoine"], 40),
    ("code_expropriation_minimal", ["code de l'expropriation"], 40),
    ("code_forestier_minimal", ["code forestier"], 30),
    ("code_minier_minimal", ["code minier"], 30),
    ("code_cg3p_minimal", ["code général de la propriété des personnes publiques"], 40),
    ("code_crpa_minimal", ["code des relations entre le public et l'administration"], 40),
    ("code_voirie_minimal", ["code de la voirie routière"], 30),
    ("code_pensions_minimal", ["code des pensions civiles et militaires", "code des pensions militaires d'invalidité"], 40),
    ("code_mutualite_minimal", ["code de la mutualité"], 30),
    ("code_recherche_minimal", ["code de la recherche"], 20),
    ("code_activites_minimal", ["code du sport", "code du tourisme", "code du cinéma", "code de l'artisanat"], 50),
    ("code_cibs_minimal", ["code des impositions sur les biens et services"], 30),
    ("code_justice_mil_sn_minimal", ["code de justice militaire", "code du service national"], 30),
    ("code_cloture_minimal", ["code de l'aviation civile", "légion d'honneur", "communes de la nouvelle-calédonie"], 30),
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
    by_code: dict[str, list[dict]] = defaultdict(list)
    seen_refs: set[str] = set()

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
        # Garder un extrait juridique dense (~1 200 car.) centré sur le cœur des motifs
        start = max(0, len(body) // 5) if len(body) > 2500 else 0
        excerpt = body[:500] + (" ... " + body[start : start + 900] if start > 500 else body[500:1400])
        by_code[slug].append({
            "id": f"{slug[:10]}-{len(by_code[slug])+1:03d}",
            "source": source,
            "date": date_dec,
            "ref": title[:110],
            "excerpt": excerpt[:1450],
        })
        return True

    # 1. Conseil constitutionnel (QPC/DC — rapide, ~1 500 XML)
    constit_tars = sorted(OPENDATA_DIR.glob("Freemium_constit_global_*.tar.gz"))
    if constit_tars:
        with tarfile.open(constit_tars[0], "r:gz") as tf:
            for m in tf:
                if not m.isfile() or not m.name.endswith(".xml"):
                    continue
                f = tf.extractfile(m)
                if not f:
                    continue
                raw = f.read()
                if b"code " not in raw.lower():
                    continue
                t, d, b = parse_xml_fast(raw)
                try_add("Conseil constitutionnel", t or pathlib.Path(m.name).stem, d, b)

    # 2. Conseil d'État (CE_202610.zip — décisions administratives récentes 2026!)
    ce_zip = OPENDATA_DIR / "CE_202610.zip"
    if ce_zip.exists():
        scanned_ce = 0
        with zipfile.ZipFile(ce_zip, "r") as zf:
            for name in zf.namelist():
                if not name.endswith(".xml"):
                    continue
                scanned_ce += 1
                if scanned_ce > 12000:
                    break
                raw = zf.read(name)
                if b"code " not in raw.lower():
                    continue
                t, d, b = parse_xml_fast(raw)
                try_add("Conseil d'État", t or pathlib.Path(name).stem, d, b)

    # 3. Cour de cassation (Freemium_cass_global_*.tar.gz — scan borné à 45 000 XML pour rapidité)
    cass_tars = sorted(OPENDATA_DIR.glob("Freemium_cass_global_*.tar.gz"))
    if cass_tars:
        scanned_cass = 0
        with tarfile.open(cass_tars[0], "r:gz") as tf:
            for m in tf:
                if not m.isfile() or not m.name.endswith(".xml"):
                    continue
                scanned_cass += 1
                if scanned_cass > 45000:
                    break
                if all(len(by_code[s]) >= q for s, _, q in CODE_PATTERNS):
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
    print(f"EXTRACTION OK : {total} décisions réelles sur {len(by_code)}/50 codes -> {OUT_JSON}")
    for k, v in sorted(payload["counts_by_code"].items(), key=lambda x: -x[1])[:15]:
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
