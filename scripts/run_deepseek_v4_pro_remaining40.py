# -*- coding: utf-8 -*-
"""Contre-audit cross-model `deepseek-v4-pro` (thinking disabled, 5 workers en parallèle)
sur les 40 codes restants (hors Top 10 déjà contre-audité) — 50/50 codes vérifiés cross-model !
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

import requests
from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

OUT_MD = PROJECT_ROOT / "data" / "DEEPSEEK_V4_PRO_REMAINING40.md"
OUT_JSON = PROJECT_ROOT / "data" / "deepseek_v4_pro_remaining40.json"
API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-v4-pro"

DONE_TOP10 = {
    "code_travail_minimal",
    "code_cgi_minimal",
    "code_civil_minimal",
    "code_penal_minimal",
    "code_proc_pen_minimal",
    "code_sante_minimal",
    "code_secu_minimal",
    "code_environnement_minimal",
    "code_urba_construction_minimal",
    "code_commerce_minimal",
}

REMAINING_40 = sorted(
    p.name
    for p in PROJECT_ROOT.glob("code_*_minimal")
    if p.is_dir() and p.name not in DONE_TOP10 and list(p.glob("code_*_minimal.json"))
)


def audit_one(slug: str, api_key: str) -> dict:
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    jfile = next((PROJECT_ROOT / slug).glob("code_*_minimal.json"))
    data = json.loads(jfile.read_text(encoding="utf-8"))
    title = data["title"]
    arts = "\n".join(f"Art. {a['num']} ({a.get('titre','')}): {a.get('texte','')}" for a in data["articles"])
    prompt = (
        f"Tu es un membre du Conseil constitutionnel et un ancien avocat général à la CJUE. "
        f"Contre-audit cross-model de « {title} » (déjà audité par Claude).\n"
        f"RÈGLE D'OR : ne critique PAS les choix politiques libéraux (suppression de monopoles, agences, taxes ou seuils nationaux non imposés par l'UE/Constitution). "
        f"Signale UNIQUEMENT les **3 à 4 vraies failles techniques incontournables** (inconstitutionnalité avérée Art. 8/16/34/66, violation directive/règlement UE impératif, contradiction interne ou vide de compétence/transition). "
        f"Si aucune faille technique majeure n'existe, dis-le honnêtement.\n"
        f"Format ultra-concis (puces numérotées : Gravité | Art. | Faille technique exacte | Correctif en 1 phrase).\n\n"
        f"{arts}"
    )
    r = requests.post(
        API_URL,
        headers=headers,
        json={
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "thinking": {"type": "disabled"},
            "temperature": 0.1,
            "max_tokens": 1800,
        },
        timeout=90,
    )
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:200]}")
    j = r.json()
    txt = (j["choices"][0]["message"].get("content") or "").strip()
    print(f"[{slug}] OK ({len(txt)} car.)", flush=True)
    return {"slug": slug, "title": title, "audit_md": txt, "usage": j.get("usage", {})}


def main() -> int:
    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    headers = {"Authorization": f"Bearer {api_key}"}
    b0 = requests.get("https://api.deepseek.com/user/balance", headers=headers, timeout=15).json()
    bal_start = float(b0["balance_infos"][0]["total_balance"])
    print(f"Solde DeepSeek initial : ${bal_start:.4f} | Lancement sur {len(REMAINING_40)} codes...", flush=True)

    results = []
    errors = []
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = {ex.submit(audit_one, s, api_key): s for s in REMAINING_40}
        for f in as_completed(futs):
            s = futs[f]
            try:
                results.append(f.result())
            except Exception as e:
                print(f"[{s}] ERREUR: {e}", flush=True)
                errors.append({"slug": s, "error": str(e)})

    results.sort(key=lambda x: x["slug"])
    b1 = requests.get("https://api.deepseek.com/user/balance", headers=headers, timeout=15).json()
    bal_end = float(b1["balance_infos"][0]["total_balance"])
    spent = round(bal_start - bal_end, 4)

    OUT_JSON.write_text(json.dumps({
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "count": len(results),
        "errors": errors,
        "spent_usd": spent,
        "balance_remaining_usd": bal_end,
        "results": results,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        f"# Contre-Audit Cross-Model `deepseek-v4-pro` — 40 Codes Restants (50/50 couverts)\n",
        f"- **Date** : {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"- **Codes contre-audités** : **{len(results)} / {len(REMAINING_40)}** (`{len(errors)}` erreur)",
        f"- **Coût réel mesuré** : **${spent:.4f}** · **Solde DeepSeek restant** : **${bal_end:.4f}**\n",
    ]
    for r in results:
        md.append(f"## {r['title']} (`{r['slug']}`)\n\n{r['audit_md']}\n")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"\n40 CODES CONTRE-AUDITÉS : {len(results)}/{len(REMAINING_40)} OK | Coût=${spent:.4f} | Solde=${bal_end:.4f}", flush=True)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
