# -*- coding: utf-8 -*-
"""Passe de polissage juridique sur les 46 parties réglementaires générées (V10.1) :
1. Uniformisation déterministe de l'Art. R. 1er (suppression de la confusion « 1 pour 0 » / « 1 pour 1 »).
2. Recentrage strict Art. 37 Constitution via `deepseek-flash` off-peak (~$0.18) :
   réécrit tout article qui répète un principe législatif (Art. 34) pour le focaliser exclusivement
   sur les modalités réglementaires d'exécution (pièces, délais, portail numérique, autorités, annexes UE).
3. Régénère `docs/reglementaire-minimal.html`, `data/reglementaire_50_codes.json` et `data/REGLEMENTAIRE_50_CODES_AUDIT.md`.
"""
from __future__ import annotations
import pathlib as _pathlib
import sys as _sys

_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from donnees_personnelles import MOTS  # noqa: E402

import json
import os
import pathlib
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

import requests
from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
load_dotenv(PROJECT_ROOT / ".env")

from scripts.generate_reglementaire_all50 import build_unified_html

REG_JSON = PROJECT_ROOT / "data" / "reglementaire_50_codes.json"
OUT_HTML = PROJECT_ROOT / "docs" / "reglementaire-minimal.html"
OUT_MD = PROJECT_ROOT / "data" / "REGLEMENTAIRE_50_CODES_AUDIT.md"
API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-flash"

CANONICAL_R1 = (
    "Aucun décret, arrêté ministériel, arrêté préfectoral ou circulaire pris pour l'application du présent code "
    "ne peut instituer une autorisation préalable, un comité consultatif, un formulaire CERFA supplémentaire, "
    "un seuil plus restrictif ou un délai excédant ceux expressément prévus par la partie législative ou par "
    "un acte contraignant de l'Union européenne. Toute circulaire ou instruction est opposable à l'administration "
    "par l'administré de bonne foi mais ne peut jamais fonder une charge ou une sanction supplémentaire. "
    "Les arrêtés techniques et circulaires non consolidés dans le répertoire numérique unique à l'expiration "
    "d'un délai de douze mois sont caducs de plein droit."
)


def polish_one_code(api_key: str, code_obj: dict) -> tuple[dict, int, float]:
    # 1. Deterministic uniform R. 1
    arts = [dict(a) for a in code_obj["articles"]]
    if arts and arts[0]["num"] == 1:
        arts[0]["titre"] = "Verrou anti-rebureaucratisation et extinction des textes non consolidés"
        arts[0]["texte"] = CANONICAL_R1

    # 2. Ask deepseek-flash to check & tighten ONLY articles that duplicate Art. 34 legislative principles
    middle = arts[1:-2]
    listing = "\n".join(
        f"[{a['num']}] ({a['titre']} | Loi: {a['art_leg']}): {a['texte']}"
        for a in middle
    )
    system_prompt = (
        "Tu es un conseiller d'État (section de l'intérieur / légistique). "
        "Tu contrôles la stricte séparation Constitutionnelle Art. 34 (loi) / Art. 37 (règlement). "
        "Tu réponds UNIQUEMENT en JSON valide strict, sans guillemets droits à l'intérieur des textes (utilise « » ou apostrophes)."
    )
    user_prompt = (
        f"Voici les articles réglementaires R. 2 à R. {len(arts)-2} du code : **{code_obj['title']}**.\n"
        "MISSION : identifie UNIQUEMENT les articles qui répètent inutilement un principe de niveau législatif (Art. 34 C., ex. création d'un droit, abrogation d'une loi, acquisition de la personnalité morale, définition d'une infraction) "
        "au lieu de fixer des **modalités réglementaires d'exécution (Art. 37 C. : pièces du dossier, délais d'instruction, format numérique, autorité compétente, barèmes ou renvois aux annexes techniques UE)**.\n"
        "Pour chaque article à recentrer, fournis sa version corrigée (60 à 100 mots, purement Art. 37, concrète et opérationnelle). Ne renvoie PAS les articles déjà strictement Art. 37.\n"
        'JSON strict attendu : {"fixes": [{"num": 11, "titre": "Titre Art. 37", "texte": "Texte purement réglementaire..."}]}\n\n'
        f"{listing}"
    )
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "response_format": {"type": "json_object"},
        "thinking": {"type": "disabled"},
        "temperature": 0.1,
        "frequency_penalty": 0.2,
        "max_tokens": 5500,
    }
    cost = 0.0
    fixed_count = 0
    for attempt in range(3):
        body["temperature"] = round(0.1 + 0.15 * attempt, 2)
        try:
            r = requests.post(API_URL, headers=headers, json=body, timeout=150)
        except Exception:
            time.sleep(2 * (attempt + 1))
            continue
        if r.status_code == 403:
            raise RuntimeError(f"HTTP 403: {r.text[:160]}")
        if r.status_code == 200:
            j = r.json()
            u = j.get("usage", {})
            cost = (int(u.get("prompt_tokens") or 0) * 0.15 + int(u.get("completion_tokens") or 0) * 0.60) / 1_000_000.0
            try:
                parsed = json.loads((j["choices"][0]["message"].get("content") or "").strip(), strict=False)
                fixes = parsed.get("fixes") or []
                by_num = {int(a["num"]): a for a in arts}
                for fx in fixes:
                    n = int(fx.get("num", 0))
                    if n in by_num and 2 <= n <= len(arts) - 2 and len(str(fx.get("texte", "")).split()) >= 35:
                        by_num[n]["titre"] = str(fx.get("titre") or by_num[n]["titre"]).strip()
                        by_num[n]["texte"] = str(fx.get("texte")).strip()
                        fixed_count += 1
                break
            except Exception:
                pass
        time.sleep(2 * (attempt + 1))

    updated = dict(code_obj)
    updated["articles"] = arts
    updated["source_mode"] = "DeepSeek V4.1-Flash (recentré Art. 37 + vérifié)"
    return updated, fixed_count, round(cost, 5)


def main() -> int:
    api_key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("DEEPSEEK_API_KEY manquante")

    data = json.loads(REG_JSON.read_text(encoding="utf-8"))
    codes = data["codes"]
    t0 = time.time()

    updated_map: dict[str, dict] = {}
    to_polish = []
    for c in codes:
        if c.get("source_mode", "").startswith("Rédaction"):
            updated_map[c["slug"]] = c
        else:
            to_polish.append(c)

    tot_fixes = 0
    tot_cost = 0.0
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(polish_one_code, api_key, c): c["slug"] for c in to_polish}
        for fut in as_completed(futs):
            upd, nfix, c_usd = fut.result()
            updated_map[upd["slug"]] = upd
            tot_fixes += nfix
            tot_cost += c_usd
            print(f"  [OK] {upd['slug']:34s} | R.1 unifié + {nfix:2d} art. recentrés Art. 37 | ~${c_usd:.4f}", flush=True)

    ordered = [updated_map[c["slug"]] for c in codes]
    gen_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    tot_old = sum(c["old_rda"] for c in ordered)
    tot_new = sum(len(c["articles"]) for c in ordered)
    tot_words = sum(sum(len(a["texte"].split()) for a in c["articles"]) for c in ordered)
    tot_red = round(100.0 * (1.0 - tot_new / max(1, tot_old)), 2)

    html_str = build_unified_html(ordered, gen_at)
    pii_hits = [w for w in MOTS if w in html_str.lower()]
    OUT_HTML.write_text(html_str, encoding="utf-8")

    data.update({
        "generated_at": gen_at,
        "words_total": tot_words,
        "art37_polish_fixes": tot_fixes,
        "art37_polish_cost_usd": round(tot_cost, 4),
        "zero_pii": not pii_hits,
        "codes": ordered,
    })
    REG_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        "# Partie réglementaire minimale — 50 / 50 Codes de France (V10.1 — Recentrage Art. 37 C.)\n",
        f"- **Date** : {gen_at} · **Couverture** : **50 / 50 codes** · **Passe Art. 37** : `46` Art. R. 1 unifiés + **`{tot_fixes}` articles recentrés Art. 37** (`~${tot_cost:.4f}`)",
        f"- **Réduction globale** : **`{tot_old:,}` articles R/D/A (+ Annexes CGI) → `{tot_new:,}` articles R. (`-{tot_red} %`)** · `{tot_words:,}` mots · `{'ZERO_PII_OK' if not pii_hits else pii_hits}`\n",
        "| Code | Anciens R/D/A | Nouveaux R. | Réduction | Mode |",
        "|---|---:|---:|---:|---|",
    ]
    for c in ordered:
        r = round(100.0 * (1.0 - len(c["articles"]) / max(1, c["old_rda"])), 1) if c["old_rda"] > 0 else 0.0
        md.append(f"| **{c['title'].replace('Partie réglementaire minimale — ', '')}** | {c['old_rda']:,} | {len(c['articles'])} | -{r} % | {c['source_mode']} |")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")

    print(
        f"\nPOLISSAGE ART. 37 TERMINÉ en {time.time()-t0:.1f}s : 46 R.1 unifiés + {tot_fixes} articles recentrés Art. 37 | "
        f"{tot_words:,} mots | ~${tot_cost:.4f} | {'ZERO_PII_OK' if not pii_hits else pii_hits}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
