# -*- coding: utf-8 -*-
"""Contre-épreuve statistique Avant/Après sur les 10 codes patchés à l'issue du Round 4 Judilibre 2023-2026.

Ré-évalue exactement les arrêts qui avaient généré des lacunes CRITIQUE/HAUTE dans le Round 4 initial
sur ces 10 codes, avec la version nouvellement patchée (V2.1/V2.2/V3.1/V3.2/V3.3), via `deepseek-flash`.
Mesure objectivement le taux de résolution des lacunes sur cas réels (~$0.08, ~25s).
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
load_dotenv(PROJECT_ROOT / ".env")

from scripts.run_deepseek_mass_stresstest import call_deepseek_batch

R4_CASES_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_r4_judilibre_2023_2026_10k.json"
R4_CACHE_DIR = PROJECT_ROOT / "data" / "deepseek_stresstest_r4"
OUT_JSON = PROJECT_ROOT / "data" / "R4_CONTRE_EPREUVE_AVANT_APRES.json"
OUT_MD = PROJECT_ROOT / "data" / "R4_CONTRE_EPREUVE_AVANT_APRES.md"

TARGET_10 = [
    "code_casf_minimal",
    "code_cgct_minimal",
    "code_proc_pen_minimal",
    "code_expropriation_minimal",
    "code_ceseda_minimal",
    "code_csi_minimal",
    "code_proc_civ_minimal",
    "code_civil_minimal",
    "code_urba_construction_minimal",
    "code_penal_minimal",
]


def load_code_system_prompt(slug: str) -> tuple[str, str]:
    jfile = next((PROJECT_ROOT / slug).glob("code_*_minimal.json"))
    data = json.loads(jfile.read_text(encoding="utf-8"))
    title = data.get("title", slug)
    arts = "\n".join(
        f"Art. {a['num']} ({a.get('titre', '')}): {a.get('texte', '')}"
        for a in data.get("articles", [])
    )
    return title, f"=== {title} ===\n{arts}"


def retest_code(slug: str, all_r4_cases: dict, api_key: str) -> dict:
    r4_res = json.loads((R4_CACHE_DIR / f"{slug}.json").read_text(encoding="utf-8"))
    before_gaps = r4_res.get("critical_or_high_gaps", [])
    gap_ids = {g["id"] for g in before_gaps}
    cases_map = {c["id"]: c for c in all_r4_cases.get(slug, [])}
    to_retest = [cases_map[cid] for cid in gap_ids if cid in cases_map]

    title, sys_prompt = load_code_system_prompt(slug)
    verdicts: list[dict] = []
    tot_cost = 0.0
    batch_size = 12
    for i in range(0, len(to_retest), batch_size):
        batch = to_retest[i : i + batch_size]
        vs, cost, _ = call_deepseek_batch(api_key, sys_prompt, batch)
        verdicts.extend(vs)
        tot_cost += cost

    counts = Counter(v.get("statut", "INCONNU") for v in verdicts)
    after_gaps = [
        v for v in verdicts
        if v.get("statut") == "LACUNE_REELLE" and v.get("gravite") in ("CRITIQUE", "HAUTE")
    ]
    before_n = len(to_retest)
    after_n = len(after_gaps)
    closed = max(0, before_n - after_n)
    drop_pct = round(100.0 * closed / max(1, before_n), 1)
    return {
        "slug": slug,
        "title": title,
        "r4_total_tested": r4_res.get("cases_evaluated", 0),
        "before_gaps_ch": before_n,
        "after_gaps_ch": after_n,
        "gaps_closed": closed,
        "drop_pct": drop_pct,
        "after_status_counts": dict(counts),
        "cost_usd": round(tot_cost, 5),
    }


TARGET_WAVE2 = [
    "code_secu_minimal",
    "code_environnement_minimal",
    "code_conso_minimal",
    "code_transports_minimal",
    "code_proc_civ_exec_minimal",
    "code_rural_minimal",
    "code_cpce_minimal",
    "code_cloture_minimal",
    "code_assurances_minimal",
    "code_route_minimal",
    "code_comofi_minimal",
    "code_education_minimal",
    "code_voirie_minimal",
    "code_mutualite_minimal",
    "code_cgi_minimal",
    "code_activites_minimal",
]


TARGET_WAVE3 = [
    "code_energie_minimal",
    "code_douanes_minimal",
    "code_travail_minimal",
    "code_crpa_minimal",
    "code_pi_minimal",
    "code_cjpm_minimal",
    "code_cja_minimal",
    "code_cgfp_minimal",
    "code_penitentiaire_minimal",
]


def main() -> int:
    global OUT_JSON, OUT_MD
    wave2 = "--wave2" in sys.argv
    wave3 = "--wave3" in sys.argv
    if wave3:
        targets = TARGET_WAVE3
        OUT_JSON = PROJECT_ROOT / "data" / "R4_CONTRE_EPREUVE_WAVE3_9CODES.json"
        OUT_MD = PROJECT_ROOT / "data" / "R4_CONTRE_EPREUVE_WAVE3_9CODES.md"
    elif wave2:
        targets = TARGET_WAVE2
        OUT_JSON = PROJECT_ROOT / "data" / "R4_CONTRE_EPREUVE_WAVE2_16CODES.json"
        OUT_MD = PROJECT_ROOT / "data" / "R4_CONTRE_EPREUVE_WAVE2_16CODES.md"
    else:
        targets = TARGET_10
    api_key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("DEEPSEEK_API_KEY manquante")

    all_r4_cases = json.loads(R4_CASES_JSON.read_text(encoding="utf-8"))["cases_by_code"]
    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(retest_code, slug, all_r4_cases, api_key): slug for slug in targets}
        for fut in as_completed(futs):
            r = fut.result()
            results.append(r)
            print(
                f"  [OK] {r['slug']:32s} | Avant={r['before_gaps_ch']:3d} -> Après={r['after_gaps_ch']:3d} "
                f"(-{r['drop_pct']:5.1f} %) | ${r['cost_usd']:.4f}",
                flush=True,
            )

    results.sort(key=lambda x: -x["drop_pct"])
    tot_before = sum(r["before_gaps_ch"] for r in results)
    tot_after = sum(r["after_gaps_ch"] for r in results)
    tot_closed = tot_before - tot_after
    tot_drop = round(100.0 * tot_closed / max(1, tot_before), 1)
    tot_cost = round(sum(r["cost_usd"] for r in results), 4)
    gen_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    payload = {
        "generated_at": gen_at,
        "codes_retested": len(results),
        "before_gaps_total": tot_before,
        "after_gaps_total": tot_after,
        "gaps_closed_total": tot_closed,
        "global_drop_pct": tot_drop,
        "cost_usd": tot_cost,
        "per_code": results,
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        "# Contre-épreuve empirique Avant / Après — 10 codes patchés (Round 4 Judilibre 2023–2026)\n",
        f"- **Date** : {gen_at} · **Modèle** : `deepseek-flash` · **Coût réel** : **${tot_cost:.4f}** · **Durée** : `{time.time()-t0:.1f}s`",
        f"- **Lacunes CRITIQUE/HAUTE re-testées (exactement les mêmes arrêts)** : **{tot_before} → {tot_after}** (**-{tot_closed} lacunes fermées**, soit **-{tot_drop} %** en 0 nouvel article !)\n",
        "| Code minimal (version patchée) | Arrêts R4 | Lacunes C/H AVANT | Lacunes C/H APRÈS | Fermées | Baisse | Coût USD |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in results:
        md.append(
            f"| **{r['title']}** | {r['r4_total_tested']} | {r['before_gaps_ch']} | **{r['after_gaps_ch']}** | "
            f"-{r['gaps_closed']} | **-{r['drop_pct']} %** | ${r['cost_usd']:.4f} |"
        )
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"\nCONTRE-ÉPREUVE TERMINÉE : {tot_before} -> {tot_after} lacunes C/H (-{tot_drop} %) pour ${tot_cost:.4f} -> {OUT_MD}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
