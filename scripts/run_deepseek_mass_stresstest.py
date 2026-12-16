# -*- coding: utf-8 -*-
"""Stress-Test massif de nos 50 codes minimaux (V2.0/V4.0) contre des milliers de vraies décisions
(Cour de cassation, Conseil d'État, QPC) via DeepSeek V4.1-Flash (`deepseek-flash`) en heures creuses.

- Cache automatique sur le texte du code ($0.003/M tokens en cache hit off-peak).
- Lots de 10 décisions par requête, JSON strict, 12 workers en parallèle, plafond budgétaire dur.
- Distingue impitoyablement : JUGEABLE / CHOIX_POLITIQUE / HORS_CHAMP / LACUNE_REELLE (CRITIQUE/HAUTE/MOYENNE).
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

import requests
from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

CASES_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_50_codes.json"
OUT_DIR = PROJECT_ROOT / "data" / "deepseek_stresstest"
OUT_JSON = PROJECT_ROOT / "data" / "deepseek_mass_stresstest.json"
OUT_MD = PROJECT_ROOT / "data" / "DEEPSEEK_MASS_STRESSTEST_REPORT.md"

API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-flash"
# Tarifs off-peak deepseek-flash (USD / 1M tokens)
P_CACHE_HIT = 0.003
P_CACHE_MISS = 0.15
P_OUTPUT = 0.60

COST_LOCK = threading.Lock()
CUM_COST = 0.0


def calc_cost(usage: dict) -> float:
    hit = int(usage.get("prompt_cache_hit_tokens") or 0)
    miss = int(usage.get("prompt_cache_miss_tokens") or usage.get("prompt_tokens") or 0)
    if hit and usage.get("prompt_cache_miss_tokens") is None:
        miss = max(0, int(usage.get("prompt_tokens") or 0) - hit)
    out = int(usage.get("completion_tokens") or 0)
    return (hit * P_CACHE_HIT + miss * P_CACHE_MISS + out * P_OUTPUT) / 1_000_000.0


def call_deepseek_batch(api_key: str, system_code: str, batch: list[dict]) -> tuple[list[dict], float, dict]:
    cases_txt = "\n\n".join(
        f"[{c['id']}] ({c['source']} | {c['date']} | {c['ref']})\n{c['excerpt']}"
        for c in batch
    )
    user_msg = (
        "Tu es un magistrat français (Cour de cassation / Conseil d'État). "
        "Pour CHAQUE décision réelle ci-dessous, tente de la trancher UNIQUEMENT avec le code minimal fourni dans le message système.\n"
        "Réponds UNIQUEMENT en JSON valide de la forme :\n"
        '{"verdicts": [{"id": "...", "statut": "JUGEABLE|CHOIX_POLITIQUE|HORS_CHAMP|LACUNE_REELLE", '
        '"gravite": "AUCUNE|MOYENNE|HAUTE|CRITIQUE", "articles": "art. X, Y", '
        '"lacune": "1 phrase ultra-précise uniquement si LACUNE_REELLE, sinon vide"}]}\n'
        "RÈGLES STRICTES :\n"
        "- CHOIX_POLITIQUE : l'ancien litige disparaît volontairement parce que le code minimal a abrogé un monopole, une taxe ou une restriction bureaucratique (CE N'EST PAS une lacune).\n"
        "- LACUNE_REELLE : vrai défaut juridique/opérationnel (vide de délai/procédure/compétence, sanction sans plafond Art. 8 DDHC, violation directive UE impérative, contradiction interne, blocage réel du juge).\n"
        "- Ne mets CRITIQUE ou HAUTE que pour les vrais défauts juridiques indiscutables.\n\n"
        f"{cases_txt}"
    )
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_code},
            {"role": "user", "content": user_msg},
        ],
        "response_format": {"type": "json_object"},
        "thinking": {"type": "disabled"},
        "temperature": 0.0,
        "max_tokens": 3000,
    }
    for attempt in range(3):
        r = requests.post(API_URL, headers=headers, json=body, timeout=90)
        if r.status_code == 200:
            j = r.json()
            usage = j.get("usage", {})
            cost = calc_cost(usage)
            content = j["choices"][0]["message"]["content"]
            parsed = json.loads(content)
            return parsed.get("verdicts", []), cost, usage
        if r.status_code in (429, 500, 502, 503):
            time.sleep(2 * (attempt + 1))
            continue
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:250]}")
    raise RuntimeError("Échec après 3 tentatives DeepSeek")


def process_code(slug: str, cases: list[dict], api_key: str, batch_size: int, max_budget: float) -> dict:
    global CUM_COST
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = OUT_DIR / f"{slug}.json"
    if cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))

    code_dir = PROJECT_ROOT / slug
    jfile = next(code_dir.glob("code_*_minimal.json"))
    data = json.loads(jfile.read_text(encoding="utf-8"))
    title = data["title"]
    articles_txt = "\n".join(
        f"Art. {a['num']} ({a.get('titre', '')}): {a.get('texte', '')}"
        for a in data["articles"]
    )
    system_code = (
        f"CODE MINIMAL TESTÉ : {title} ({len(data['articles'])} articles, version {data.get('version', 'V2.0')}).\n\n"
        f"{articles_txt}"
    )

    all_verdicts: list[dict] = []
    code_cost = 0.0
    cache_hits = 0
    for i in range(0, len(cases), batch_size):
        with COST_LOCK:
            if CUM_COST >= max_budget:
                break
        batch = cases[i : i + batch_size]
        try:
            verdicts, c, usage = call_deepseek_batch(api_key, system_code, batch)
            all_verdicts.extend(verdicts)
            code_cost += c
            cache_hits += int(usage.get("prompt_cache_hit_tokens") or 0)
            with COST_LOCK:
                CUM_COST += c
        except Exception as e:
            print(f"  [{slug}] batch {i} ERREUR: {e}", flush=True)

    counts = Counter(v.get("statut", "INCONNU") for v in all_verdicts)
    lacunes_crit = [v for v in all_verdicts if v.get("statut") == "LACUNE_REELLE" and v.get("gravite") in ("CRITIQUE", "HAUTE")]
    res = {
        "slug": slug,
        "title": title,
        "cases_submitted": len(cases),
        "cases_evaluated": len(all_verdicts),
        "cost_usd": round(code_cost, 5),
        "cache_hit_tokens": cache_hits,
        "status_counts": dict(counts),
        "critical_or_high_gaps_count": len(lacunes_crit),
        "critical_or_high_gaps": lacunes_crit,
        "verdicts": all_verdicts,
    }
    if all_verdicts:
        cache_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[{slug}] {len(all_verdicts)}/{len(cases)} arrêts | "
        f"Jugeable={counts.get('JUGEABLE',0)} Pol={counts.get('CHOIX_POLITIQUE',0)} "
        f"Lacunes(C/H)={len(lacunes_crit)} | ${code_cost:.4f}",
        flush=True,
    )
    return res


def main() -> int:
    global CASES_JSON, OUT_DIR, OUT_JSON, OUT_MD
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-budget-usd", type=float, default=1.35)
    ap.add_argument("--batch-size", type=int, default=10)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--cases-json", type=str, default=str(CASES_JSON))
    ap.add_argument("--out-dir", type=str, default=str(OUT_DIR))
    ap.add_argument("--out-json", type=str, default=str(OUT_JSON))
    ap.add_argument("--out-md", type=str, default=str(OUT_MD))
    args = ap.parse_args()
    CASES_JSON = pathlib.Path(args.cases_json)
    OUT_DIR = pathlib.Path(args.out_dir)
    OUT_JSON = pathlib.Path(args.out_json)
    OUT_MD = pathlib.Path(args.out_md)

    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        print("ERREUR: DEEPSEEK_API_KEY manquant")
        return 1

    corpus = json.loads(CASES_JSON.read_text(encoding="utf-8"))
    cases_by_code = corpus["cases_by_code"]
    print(f"Lancement Stress-Test DeepSeek V4.1-Flash : {corpus['total_cases']} décisions sur {len(cases_by_code)} codes (plafond ${args.max_budget_usd:.2f})...", flush=True)

    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {
            ex.submit(process_code, slug, cases, api_key, args.batch_size, args.max_budget_usd): slug
            for slug, cases in sorted(cases_by_code.items(), key=lambda x: -len(x[1]))
        }
        for f in as_completed(futs):
            results.append(f.result())

    results.sort(key=lambda r: -r["critical_or_high_gaps_count"])
    tot_eval = sum(r["cases_evaluated"] for r in results)
    tot_cost = round(sum(r["cost_usd"] for r in results), 4)
    tot_counts = Counter()
    all_crit = []
    for r in results:
        for k, v in r["status_counts"].items():
            tot_counts[k] += v
        for g in r["critical_or_high_gaps"]:
            all_crit.append({"slug": r["slug"], "title": r["title"], **g})

    summary = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "model": MODEL,
        "codes_tested": len(results),
        "total_decisions_evaluated": tot_eval,
        "total_cost_usd": tot_cost,
        "verdict_distribution": dict(tot_counts),
        "critical_or_high_gaps_total": len(all_crit),
        "per_code": [
            {k: v for k, v in r.items() if k != "verdicts"}
            for r in results
        ],
    }
    OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        f"# Stress-Test Massif de Jurisprudence — DeepSeek V4.1-Flash (`{MODEL}`)\n",
        f"- **Date** : {summary['generated_at']}",
        f"- **Décisions réelles évaluées** : **{tot_eval:,}** (Cour de cassation, Conseil d'État, QPC) sur **{len(results)} codes minimaux**",
        f"- **Coût API DeepSeek réel** : **${tot_cost:.4f}**",
        f"- **Répartition des verdicts** : `JUGEABLE` = **{tot_counts.get('JUGEABLE',0):,}** · `CHOIX_POLITIQUE` = **{tot_counts.get('CHOIX_POLITIQUE',0):,}** · `HORS_CHAMP` = **{tot_counts.get('HORS_CHAMP',0):,}** · `LACUNE_REELLE` = **{tot_counts.get('LACUNE_REELLE',0):,}** (dont **{len(all_crit)}** `CRITIQUE/HAUTE`)\n",
        "## Classement des codes par lacunes critiques/hautes détectées\n",
        "| Code minimal | Arrêts testés | Jugeables | Choix pol. | Lacunes C/H | Coût USD |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for r in results:
        sc = r["status_counts"]
        md.append(
            f"| **{r['title']}** | {r['cases_evaluated']} | {sc.get('JUGEABLE',0)} | "
            f"{sc.get('CHOIX_POLITIQUE',0)} | **{r['critical_or_high_gaps_count']}** | ${r['cost_usd']:.4f} |"
        )
    md.append("\n## Top des vraies lacunes CRITIQUES / HAUTES détectées sur cas réels\n")
    for r in results:
        if not r["critical_or_high_gaps"]:
            continue
        md.append(f"### {r['title']} ({len(r['critical_or_high_gaps'])} lacunes C/H)")
        for g in r["critical_or_high_gaps"][:8]:
            md.append(f"- **[{g.get('gravite')}]** `{g.get('id')}` ({g.get('articles','')}) : {g.get('lacune','')}")
        md.append("")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"\nSTRESS-TEST MASSIF TERMINÉ : {tot_eval} arrêts sur {len(results)} codes | Lacunes C/H={len(all_crit)} | Coût=${tot_cost:.4f} -> {OUT_MD}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
