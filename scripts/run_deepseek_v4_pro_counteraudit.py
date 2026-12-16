# -*- coding: utf-8 -*-
"""Contre-audit cross-model avec `deepseek-v4-pro` (modèle raisonneur lourd DeepSeek)
sur nos 5 codes les plus stratégiques (Travail V4.0, CGI V3.0, Civil V3.0, Pénal V2.0, Santé V2.0).
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
from datetime import datetime

import requests
from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

OUT_MD = PROJECT_ROOT / "data" / "DEEPSEEK_V4_PRO_COUNTERAUDIT.md"
API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-v4-pro"

TARGETS = [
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
]


def main() -> int:
    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        print("ERREUR: DEEPSEEK_API_KEY manquant")
        return 1
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    b0 = requests.get("https://api.deepseek.com/user/balance", headers=headers, timeout=15).json()
    bal_start = float(b0["balance_infos"][0]["total_balance"])
    print(f"Solde DeepSeek initial : ${bal_start:.4f}", flush=True)

    sections = [
        f"# Contre-Audit Cross-Model `deepseek-v4-pro` — Top 5 Codes Stratégiques\n",
        f"- **Date** : {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"- **Modèle** : `{MODEL}` (famille indépendante de Claude — contre-audit adversarial pur)\n",
    ]
    ok = 0
    for slug in TARGETS:
        jfile = next((PROJECT_ROOT / slug).glob("code_*_minimal.json"))
        data = json.loads(jfile.read_text(encoding="utf-8"))
        title = data["title"]
        arts = "\n".join(f"Art. {a['num']} ({a.get('titre','')}): {a.get('texte','')}" for a in data["articles"])
        prompt = (
            f"Tu es un membre du Conseil constitutionnel et un ancien avocat général à la CJUE. "
            f"Ce code minimal (« {title} », déjà durci en V2/V3/V4 par Claude) prétend être adoptable par simple loi ordinaire, "
            f"100 % conforme à la Constitution française et au droit de l'UE.\n"
            f"Ta mission de CONTRE-AUDIT CROSS-MODEL : trouve UNIQUEMENT les **5 failles juridiques les plus sérieuses et subtiles** "
            f"que Claude aurait manquées (inconstitutionnalité cachée, violation directive UE/CEDH, contradiction interne ou piège contentieux majeur). "
            f"Ne propose aucune bureaucratie. Format ultra-concis (5 puces numérotées : Gravité | Art. | Faille précise | Correctif en 1 phrase).\n\n"
            f"{arts}"
        )
        print(f"[{slug}] Appel {MODEL}...", flush=True)
        r = requests.post(
            API_URL,
            headers=headers,
            json={
                "model": MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "thinking": {"type": "disabled"},
                "temperature": 0.1,
                "max_tokens": 2500,
            },
            timeout=90,
        )
        if r.status_code != 200:
            print(f"  [{slug}] STOP HTTP {r.status_code}: {r.text[:220]}", flush=True)
            sections.append(f"## {title}\n*Non exécuté (HTTP {r.status_code})*\n")
            break
        j = r.json()
        txt = (j["choices"][0]["message"].get("content") or "").strip()
        if not txt:
            txt = "(raisonnement seul) " + (j["choices"][0]["message"].get("reasoning_content") or "")[-2000:]
        u = j.get("usage", {})
        print(f"  [{slug}] OK | {len(txt)} car. | usage={u}", flush=True)
        sections.append(f"## {title} (`{slug}`)\n\n{txt}\n")
        ok += 1

    b1 = requests.get("https://api.deepseek.com/user/balance", headers=headers, timeout=15).json()
    bal_end = float(b1["balance_infos"][0]["total_balance"])
    spent = round(bal_start - bal_end, 4)
    sections.insert(3, f"- **Codes contre-audités** : **{ok}/{len(TARGETS)}** · **Coût réel mesuré** : **${spent:.4f}** (solde restant : `${bal_end:.4f}`)\n")
    OUT_MD.write_text("\n".join(sections) + "\n", encoding="utf-8")
    print(f"CONTRE-AUDIT TERMINE : {ok}/{len(TARGETS)} OK | Coût réel=${spent:.4f} | Solde restant=${bal_end:.4f} -> {OUT_MD}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
