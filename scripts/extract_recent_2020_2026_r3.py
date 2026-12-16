# -*- coding: utf-8 -*-
"""Round 3 — Extrait ~4 000 décisions RÉCENTES (2020–2026 uniquement : Cour de cassation + QPC/DC)
strictement disjointes des Rounds 1 et 2, depuis les archives DILA de novembre 2026 (0 € local).
"""
from __future__ import annotations

import json
import pathlib
import re
import tarfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
OPENDATA_DIR = PROJECT_ROOT / "extracted" / "opendata"
R1_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_50_codes.json"
R2_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_r2_5000.json"
OUT_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_r3_recent_2020_2026.json"

from scripts.extract_mass_jurisprudence_r2 import CODE_PATTERNS, match_code, parse_xml_fast

QUOTAS = {slug: max(60, q) for slug, _, q in CODE_PATTERNS}


def main() -> int:
    seen_refs: set[str] = set()
    for p in (R1_JSON, R2_JSON):
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            for slug, lst in d.get("cases_by_code", {}).items():
                for c in lst:
                    seen_refs.add(f"{slug}:{c.get('ref','')[:80]}:{c.get('date','')}")
    print(f"Références R1+R2 exclues : {len(seen_refs)}", flush=True)

    by_code: dict[str, list[dict]] = defaultdict(list)
    target_total = 4200

    def try_add(source: str, title: str, date_dec: str, body: str) -> bool:
        # Filtre strict 2020–2026 !
        if not date_dec or date_dec[:4] < "2020":
            return False
        if len(body) < 800 or len(body) > 30000:
            return False
        slug = match_code(body.lower())
        if not slug or len(by_code[slug]) >= QUOTAS[slug]:
            return False
        ref_key = f"{slug}:{title[:80]}:{date_dec}"
        if ref_key in seen_refs:
            return False
        seen_refs.add(ref_key)
        start = max(0, len(body) // 5) if len(body) > 2500 else 0
        excerpt = body[:480] + (" ... " + body[start : start + 820] if start > 480 else body[480:1300])
        by_code[slug].append({
            "id": f"R3-{slug[:8]}-{len(by_code[slug])+1:03d}",
            "source": source,
            "date": date_dec,
            "ref": title[:110],
            "excerpt": excerpt[:1350],
        })
        return True

    # 1. Conseil constitutionnel 2020–2026
    for tar_path in sorted(OPENDATA_DIR.glob("Freemium_constit_global_*.tar.gz")):
        with tarfile.open(tar_path, "r:gz") as tf:
            for m in tf:
                if not m.isfile() or not m.name.endswith(".xml"):
                    continue
                f = tf.extractfile(m)
                if not f:
                    continue
                raw = f.read()
                if b"code " not in raw.lower() or not any(y in raw for y in (b"2020-", b"2021-", b"2022-", b"2023-", b"2024-", b"2025-", b"2026-")):
                    continue
                t, d, b = parse_xml_fast(raw)
                try_add("Conseil constitutionnel (2020-2026)", t or pathlib.Path(m.name).stem, d, b)

    # 2. Cour de cassation 2020–2026 (filtre binaire ultra-rapide sur l'année avant parse XML !)
    for tar_path in sorted(OPENDATA_DIR.glob("Freemium_cass_global_*.tar.gz")):
        with tarfile.open(tar_path, "r:gz") as tf:
            for m in tf:
                if not m.isfile() or not m.name.endswith(".xml"):
                    continue
                if sum(len(v) for v in by_code.values()) >= target_total:
                    break
                f = tf.extractfile(m)
                if not f:
                    continue
                raw = f.read()
                if b"code " not in raw.lower():
                    continue
                if not any(y in raw for y in (b">2020-", b">2021-", b">2022-", b">2023-", b">2024-", b">2025-", b">2026-")):
                    continue
                t, d, b = parse_xml_fast(raw)
                try_add("Cour de cassation (2020-2026)", t or pathlib.Path(m.name).stem, d, b)

    total = sum(len(v) for v in by_code.values())
    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "period": "2020-2026",
        "total_cases": total,
        "codes_covered": len(by_code),
        "counts_by_code": {k: len(v) for k, v in sorted(by_code.items())},
        "cases_by_code": dict(sorted(by_code.items())),
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"EXTRACTION ROUND 3 (2020-2026) OK : {total} décisions récentes sur {len(by_code)}/50 codes -> {OUT_JSON}", flush=True)
    return 0


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(PROJECT_ROOT))
    raise SystemExit(main())
