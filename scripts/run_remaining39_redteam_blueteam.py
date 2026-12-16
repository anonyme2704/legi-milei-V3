# -*- coding: utf-8 -*-
"""Audit Red Team (Sonnet 5.5) + Blue Team (Opus 5.5) sur les 39 codes minimaux restants
(hors Travail V4.0 déjà fait et Top 10 déjà fait) — 100 % des 50 codes audités !
Reprise automatique : saute tout code dont le fichier data/all_v2_audits/<slug>_v2_audit.json existe déjà.
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

import anthropic
from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

OUT_DIR = PROJECT_ROOT / "data" / "all_v2_audits"
OUT_JSON = PROJECT_ROOT / "data" / "remaining39_redteam_blueteam.json"
OUT_MD = PROJECT_ROOT / "data" / "REMAINING39_REDTEAM_BLUETEAM_REPORT.md"

ALREADY_DONE = {
    "code_travail_minimal",
    "code_sante_minimal",
    "code_rural_minimal",
    "code_transports_minimal",
    "code_secu_minimal",
    "code_cgi_minimal",
    "code_civil_minimal",
    "code_penal_minimal",
    "code_proc_pen_minimal",
    "code_environnement_minimal",
    "code_urba_construction_minimal",
}

REMAINING_39 = sorted(
    p.name
    for p in PROJECT_ROOT.glob("code_*_minimal")
    if p.is_dir() and p.name not in ALREADY_DONE and list(p.glob("code_*_minimal.json"))
)

SONNET_MODEL = "claude-sonnet-5-5"
OPUS_MODEL = "claude-opus-5-5"

PRICING = {
    SONNET_MODEL: {"in": 2.0, "cache_write": 2.50, "cache_read": 0.10, "out": 10.0},
    OPUS_MODEL: {"in": 5.0, "cache_write": 6.25, "cache_read": 0.50, "out": 25.0},
}


def calc_cost(model: str, usage) -> float:
    p = PRICING[model]
    i = getattr(usage, "input_tokens", 0) or 0
    cw = getattr(usage, "cache_creation_input_tokens", 0) or 0
    cr = getattr(usage, "cache_read_input_tokens", 0) or 0
    o = getattr(usage, "output_tokens", 0) or 0
    return round((i * p["in"] + cw * p["cache_write"] + cr * p["cache_read"] + o * p["out"]) / 1_000_000.0, 4)


def call_claude(client: anthropic.Anthropic, model: str, system_cached: str, prompt: str, max_tokens: int) -> tuple[str, dict]:
    resp = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        extra_body={"output_config": {"effort": "low"}},
        system=[{"type": "text", "text": system_cached, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": prompt}],
    )
    txt = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text").strip()
    if len(txt) < 200:
        raise RuntimeError(f"{model}: sortie trop courte ({len(txt)} car., stop={resp.stop_reason})")
    stats = {
        "model": model,
        "stop_reason": resp.stop_reason,
        "chars": len(txt),
        "input_tokens": getattr(resp.usage, "input_tokens", 0) or 0,
        "cache_write_tokens": getattr(resp.usage, "cache_creation_input_tokens", 0) or 0,
        "cache_read_tokens": getattr(resp.usage, "cache_read_input_tokens", 0) or 0,
        "output_tokens": getattr(resp.usage, "output_tokens", 0) or 0,
        "cost_usd": calc_cost(model, resp.usage),
    }
    return txt, stats


def audit_one_code(slug: str, api_key: str) -> dict:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cached_json = OUT_DIR / f"{slug}_v2_audit.json"
    if cached_json.exists():
        d = json.loads(cached_json.read_text(encoding="utf-8"))
        print(f"[{slug}] CACHE OK (${d['total_cost_usd']:.4f})", flush=True)
        return d

    client = anthropic.Anthropic(api_key=api_key)
    code_dir = PROJECT_ROOT / slug
    jfile = next(code_dir.glob("code_*_minimal.json"))
    data = json.loads(jfile.read_text(encoding="utf-8"))
    title = data["title"]
    ba = data["before_after"]

    articles_md = "\n\n".join(
        f"### Article {a['num']} — {a.get('titre', '')} ({a.get('livre', '')} · {a.get('nature', '')})\n{a.get('texte', '')}"
        for a in data["articles"]
    )
    risks_txt = json.dumps(data.get("residual_risks", []), ensure_ascii=False, indent=2)
    system_cached = (
        f"Tu es un collège de juristes français de très haut niveau (Conseil d'État, Cour de cassation, Conseil constitutionnel, Commission européenne). "
        f"Voici l'intégralité de « {title} » ({ba['new_articles']} articles, remplaçant {ba['old_articles']} articles LEGI) "
        f"et ses risques résiduels déjà documentés :\n\n{articles_md}\n\n"
        f"=== RISQUES RÉSIDUELS DÉJÀ DOCUMENTÉS ===\n{risks_txt}\n"
    )

    p1 = (
        "PASSE 1 — AUDIT RED TEAM 4 CHAPEAUX (CONCIS, EXHAUSTIF, ZÉRO TRONCATURE).\n"
        "Attaque ce code sous 4 angles : (CC) Conseil constitutionnel / QPC (Art. 34, Art. 8/16/17 DDHC, PFRLR), "
        "(COM) Commission européenne (directives/règlements UE manquants ou mal transposés), "
        "(AVO) Avocat hostile (vides de sanctions, vices de forme, contournements), "
        "(TERRAIN) Praticien opérationnel (effets de bord inter-codes, blocage d'application).\n"
        "Ne répète PAS les risques résiduels déjà documentés sauf angle critique nouveau.\n"
        "Produis exactement **6 tickets priorisés** (`T-01` à `T-06`, 4–5 lignes max par ticket) : "
        "Chapeau | Gravité (`CRITIQUE` / `HAUTE` / `MOYENNE`) | Article(s) | Faille exacte | Base juridique."
    )
    print(f"[{slug}] Passe 1 Red Team...", flush=True)
    rt_txt, rt_stats = call_claude(client, SONNET_MODEL, system_cached, p1, max_tokens=16000)

    p2 = (
        "PASSE 2 — BLUE TEAM RÉDACTEUR LÉGISTIQUE (SOBRE & CHIRURGICAL).\n"
        "Arbitre chacun des 6 tickets Red Team ci-dessous :\n"
        "- REJETTE toute bureaucratie ou surtransposition franco-française.\n"
        "- ACCEPTE uniquement les failles juridiques réelles (inconstitutionnalité Art. 8/34, infraction UE, sanction inapplicable, rupture inter-codes).\n"
        "Livrable concis en 3 parties :\n"
        "1. Tableau de décision (`T-01` à `T-06` : Décision `ACCEPTER` / `REJETER` / `RISQUE` | Action | Justification 1 ligne).\n"
        "2. Texte normatif exact prêt à insérer pour chaque amendement accepté (privilégier la précision d'un article existant ; max 2 à 3 nouveaux articles si strictement indispensables).\n"
        "3. Verdict chiffré en 2 lignes : `N articles actuels -> M articles V2`, failles critiques neutralisées.\n\n"
        f"=== TICKETS RED TEAM ===\n{rt_txt}"
    )
    print(f"[{slug}] Passe 1 OK (${rt_stats['cost_usd']:.4f}) -> Passe 2 Blue Team...", flush=True)
    bt_txt, bt_stats = call_claude(client, OPUS_MODEL, system_cached, p2, max_tokens=20000)

    tot_cost = round(rt_stats["cost_usd"] + bt_stats["cost_usd"], 4)
    print(f"[{slug}] TERMINÉ | Coût: ${tot_cost:.4f}", flush=True)

    code_md = (
        f"# Audit Red Team / Blue Team — {title}\n\n"
        f"- **Articles actuels** : {ba['new_articles']} (remplace {ba['old_articles']:,} art. LEGI)\n"
        f"- **Coût API réel** : **${tot_cost:.4f}** (RT `${rt_stats['cost_usd']:.4f}` · BT `${bt_stats['cost_usd']:.4f}`)\n\n"
        f"---\n## Passe 1 — Red Team 4 chapeaux\n\n{rt_txt}\n\n"
        f"---\n## Passe 2 — Arbitrage & Amendements Blue Team\n\n{bt_txt}\n"
    )
    (OUT_DIR / f"{slug}_v2_audit.md").write_text(code_md, encoding="utf-8")

    res = {
        "slug": slug,
        "title": title,
        "old_articles": ba["old_articles"],
        "current_articles": ba["new_articles"],
        "red_team_stats": rt_stats,
        "blue_team_stats": bt_stats,
        "total_cost_usd": tot_cost,
        "report_path": f"data/all_v2_audits/{slug}_v2_audit.md",
        "red_team_md": rt_txt,
        "blue_team_md": bt_txt,
    }
    cached_json.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    return res


def main() -> int:
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        print("ERREUR: ANTHROPIC_API_KEY manquant")
        return 1
    print(f"Lancement audit Red/Blue Team sur {len(REMAINING_39)} codes restants...", flush=True)
    results = []
    errors = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(audit_one_code, slug, api_key): slug for slug in REMAINING_39}
        for fut in as_completed(futs):
            slug = futs[fut]
            try:
                results.append(fut.result())
            except Exception as e:
                print(f"[{slug}] ERREUR: {e}", flush=True)
                errors.append({"slug": slug, "error": str(e)})

    results.sort(key=lambda r: REMAINING_39.index(r["slug"]))
    grand_cost = round(sum(r["total_cost_usd"] for r in results), 4)
    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "codes_audited": len(results),
        "errors": errors,
        "grand_total_cost_usd": grand_cost,
        "results": results,
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        f"# Rapport Consolidé des 39 Codes Restants — Red Team (Sonnet 5.5) + Blue Team (Opus 5.5)\n",
        f"- **Date** : {payload['generated_at']}",
        f"- **Codes audités** : **{len(results)} / {len(REMAINING_39)}** (`{len(errors)}` erreur)",
        f"- **Coût API total réel** : **${grand_cost:.4f}** (moyenne **${grand_cost/max(1,len(results)):.3f} / code**)\n",
        "| # | Code minimal | Art. | RT (`Sonnet`) | BT (`Opus`) | Total USD | Dossier |",
        "|---:|---|---:|---:|---:|---:|---|",
    ]
    for i, r in enumerate(results, 1):
        lines.append(
            f"| {i} | **{r['title']}** | {r['current_articles']} | ${r['red_team_stats']['cost_usd']:.4f} | "
            f"${r['blue_team_stats']['cost_usd']:.4f} | **${r['total_cost_usd']:.4f}** | `{r['report_path']}` |"
        )
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n39 CODES TERMINÉS : {len(results)}/{len(REMAINING_39)} OK | Coût total réel : ${grand_cost:.4f}", flush=True)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
