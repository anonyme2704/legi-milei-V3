#!/usr/bin/env python3
"""
Audit déterministe 0 € des marges de manœuvre UE & risques de sur-codification (CELLAR × 8 codes classifiés)
============================================================================================================
  1. Sur les 37 grands textes UE en cache local (`extracted/opendata/eu_cellar/`), extrait toutes les
     clauses facultatives (« Les États membres peuvent… », « ont la faculté de… », « peuvent exempter… »)
     et les exemptions PME / microentreprises qui donnent une marge légale de simplification sans Bruxelles.
  2. Croise ces données avec les 8 codes français déjà classifiés dans `db/legi_milei_v2.sqlite`
     (`Commerce`, `CGI`, `Urbanisme`, `Construction`, `Environnement`, `Commande publique`,
     `Consommation`, `CIBS`) pour isoler 3 catégories concrètes de gains de simplification :
       A. Sections françaises classées `NEGOCIATION_UE` ou `UE` qui citent un acte UE **officiellement ABROGÉ**
          dans CELLAR (verrou UE caduc !).
       B. Sections françaises qui paraphrasent / **sur-codifient un Règlement UE directement applicable**
          (simplifiables par renvoi sec au règlement UE).
       C. Sections françaises transposant une **Directive UE comportant des clauses optionnelles**
          (« Les États membres peuvent… » / exemptions PME), avec l'extrait exact de la directive en regard.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import re
import sqlite3
import sys
import time

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from pipeline.config import DB_PATH
from pipeline import db
from pipeline.eu_context import (
    EU_DIR,
    _EU_CITE_RE,
    _EU_OPTIONAL_RE,
    _EU_SME_EXEMPT_RE,
    _load_local_eu_index,
    match_to_celex,
)

OUT_JSON = PROJECT_ROOT / "data" / "eu_surtransposition_audit.json"


def run_audit() -> dict:
    t0 = time.time()
    meta, texts = _load_local_eu_index(str(EU_DIR))

    # 1. Inventaire des marges de manœuvre UE (« Les États membres peuvent… » & exemptions PME) sur les directives/règlements locaux
    eu_margins = []
    for cx, arts in sorted(texts.items()):
        is_dir = cx[5:6] == "L"
        opt_arts = []
        sme_arts = []
        for num, txt in arts.items():
            mo = _EU_OPTIONAL_RE.search(txt)
            if mo:
                opt_arts.append({
                    "art": num,
                    "snippet": txt[max(0, mo.start() - 35) : min(len(txt), mo.end() + 115)].strip(),
                })
            ms = _EU_SME_EXEMPT_RE.search(txt)
            if ms:
                sme_arts.append({
                    "art": num,
                    "snippet": txt[max(0, ms.start() - 35) : min(len(txt), ms.end() + 115)].strip(),
                })
        eu_margins.append({
            "celex": cx,
            "nature": "Directive" if is_dir else "Règlement",
            "title_fr": (meta.get(cx, {}).get("title_fr") or "")[:130],
            "total_articles": len(arts),
            "optional_articles_count": len(opt_arts),
            "optional_pct": round(len(opt_arts) * 100.0 / max(1, len(arts)), 1),
            "sme_exemption_articles_count": len(sme_arts),
            "sample_optional": opt_arts[:3],
        })
    eu_margins.sort(key=lambda x: x["optional_articles_count"], reverse=True)

    # 2. Croisement avec les 8 codes déjà classifiés dans legi_milei_v2.sqlite
    eff = db.effective_classifications(db_path=DB_PATH)
    with db.connect(DB_PATH) as c:
        payloads = {
            r["section_id"]: r["payload_text"] or ""
            for r in c.execute("SELECT section_id, payload_text FROM sections").fetchall()
        }

    cat_a_false_ue_abrogated: list[dict] = []
    cat_b_reg_overcodification: list[dict] = []
    cat_c_dir_with_margins: list[dict] = []

    sections_citing_eu = 0
    for r in eff:
        sid = r["section_id"]
        pay = payloads.get(sid, "")
        if not pay or ("directive" not in pay.lower() and "glement" not in pay.lower()):
            continue

        flags = json.loads(r.get("drapeaux_json") or "[]")
        veh = r.get("vehicule_juridique") or ""
        cat = r.get("categorie") or ""
        seen_cx = set()

        for m in _EU_CITE_RE.finditer(pay):
            cx = match_to_celex(m.group("kind"), m.group("a"), m.group("b"))
            if not cx or cx in seen_cx:
                continue
            cm = meta.get(cx)
            if not cm or cm.get("in_force") is None:
                continue
            seen_cx.add(cx)

        if not seen_cx:
            continue
        sections_citing_eu += 1

        for cx in sorted(seen_cx):
            cm = meta[cx]
            is_reg = cx[5:6] == "R"
            if cm.get("in_force") is False:
                # Vérifier contexte non historique autour de la citation
                cat_a_false_ue_abrogated.append({
                    "section_id": sid,
                    "code_slug": r["code_slug"],
                    "title": r["title"][:90],
                    "categorie": cat,
                    "vehicule": veh,
                    "flags": flags,
                    "impact_eco": r.get("impact_economique"),
                    "eu_celex": cx,
                    "eu_end_date": cm.get("end_date", ""),
                    "eu_title": (cm.get("title_fr") or "")[:120],
                })
            elif is_reg and cat in ("A_SUPPRIMER", "FACULTATIF"):
                cat_b_reg_overcodification.append({
                    "section_id": sid,
                    "code_slug": r["code_slug"],
                    "title": r["title"][:90],
                    "categorie": cat,
                    "vehicule": veh,
                    "flags": flags,
                    "impact_eco": r.get("impact_economique"),
                    "eu_celex": cx,
                    "eu_title": (cm.get("title_fr") or "")[:120],
                })
            elif (not is_reg) and cx in texts and cat in ("A_SUPPRIMER", "FACULTATIF"):
                arts_dir = texts[cx]
                n_opt = sum(1 for t in arts_dir.values() if _EU_OPTIONAL_RE.search(t))
                if n_opt >= 5:
                    cat_c_dir_with_margins.append({
                        "section_id": sid,
                        "code_slug": r["code_slug"],
                        "title": r["title"][:90],
                        "categorie": cat,
                        "vehicule": veh,
                        "flags": flags,
                        "impact_eco": r.get("impact_economique"),
                        "eu_celex": cx,
                        "eu_optional_articles": n_opt,
                        "eu_title": (cm.get("title_fr") or "")[:120],
                    })

    summary = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "elapsed_s": round(time.time() - t0, 2),
        "local_eu_texts_indexed": len(texts),
        "total_eu_optional_articles": sum(x["optional_articles_count"] for x in eu_margins),
        "total_eu_sme_articles": sum(x["sme_exemption_articles_count"] for x in eu_margins),
        "top_eu_acts_by_member_state_margins": [
            {k: x[k] for k in ("celex", "nature", "title_fr", "total_articles", "optional_articles_count", "optional_pct", "sme_exemption_articles_count")}
            for x in eu_margins[:15]
        ],
        "classified_8codes_sections_citing_eu": sections_citing_eu,
        "cat_a_sections_citing_abrogated_eu": len(cat_a_false_ue_abrogated),
        "cat_a_marked_ue_or_negoc_ue": sum(1 for x in cat_a_false_ue_abrogated if "UE" in x["flags"] or x["vehicule"] == "NEGOCIATION_UE"),
        "cat_b_regulation_overcodification_candidates": len(cat_b_reg_overcodification),
        "cat_c_directive_with_margins_candidates": len(cat_c_dir_with_margins),
        "cat_a_by_code": dict(Counter(x["code_slug"] for x in cat_a_false_ue_abrogated).most_common()),
        "cat_b_by_code": dict(Counter(x["code_slug"] for x in cat_b_reg_overcodification).most_common()),
        "cat_c_by_code": dict(Counter(x["code_slug"] for x in cat_c_dir_with_margins).most_common()),
        "samples": {
            "cat_a_abrogated_eu_top15": cat_a_false_ue_abrogated[:15],
            "cat_b_reg_overcodif_top15": sorted(cat_b_reg_overcodification, key=lambda x: -(x["impact_eco"] or 0))[:15],
            "cat_c_dir_margins_top15": sorted(cat_c_dir_with_margins, key=lambda x: -(x["impact_eco"] or 0))[:15],
        },
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print("\n================ AUDIT 0 € MARGES UE & SUR-CODIFICATION (8 CODES CLASSIFIÉS) ================")
    print(f"  Textes UE indexés localement                       : {len(texts)} ({summary['total_eu_optional_articles']} articles avec « Les États membres peuvent… » | {summary['total_eu_sme_articles']} articles PME)")
    print(f"  Sections des 8 codes classifiés citant l'UE        : {sections_citing_eu}")
    print(f"  [A] Sections citant un acte UE ABROGÉ (CELLAR)     : {len(cat_a_false_ue_abrogated)} (dont {summary['cat_a_marked_ue_or_negoc_ue']} marquées UE / NEGOCIATION_UE !)")
    print(f"  [B] A_SUPPRIMER/FACULTATIF sur Règlement UE direct : {len(cat_b_reg_overcodification)} {summary['cat_b_by_code']}")
    print(f"  [C] A_SUPPRIMER/FACULTATIF sur Directive à marges  : {len(cat_c_dir_with_margins)} {summary['cat_c_by_code']}")
    print(f"  Temps : {summary['elapsed_s']}s -> {OUT_JSON}")
    return summary


if __name__ == "__main__":
    run_audit()
