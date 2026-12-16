# -*- coding: utf-8 -*-
"""Pilote méthodologique V2 (Stress-Test Cas Réels + Red Team 4 chapeaux + Blue Team Rédacteur)
sur le Code du travail minimal (50 articles), via l'API Anthropic avec Prompt Caching.
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
from datetime import datetime

import anthropic
from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

CODE_MD = PROJECT_ROOT / "code_travail_minimal" / "CODE_TRAVAIL_MINIMAL.md"
CODE_JSON = PROJECT_ROOT / "code_travail_minimal" / "code_travail_minimal.json"
CASES_JSON = PROJECT_ROOT / "data" / "stress_test_cases_travail.json"
OUT_JSON = PROJECT_ROOT / "data" / "pilot_travail_v4_report.json"
OUT_MD = PROJECT_ROOT / "data" / "PILOT_TRAVAIL_V4_REPORT.md"

# Tarifs indicatifs USD / 1M tokens (Anthropic API standard)
PRICING = {
    "claude-sonnet-5-5": {"in": 2.0, "cache_write": 2.50, "cache_read": 0.10, "out": 10.0},
    "claude-opus-5-5": {"in": 5.0, "cache_write": 6.25, "cache_read": 0.50, "out": 25.0},
    "claude-sonnet-4-5-20250929": {"in": 3.0, "cache_write": 3.75, "cache_read": 0.30, "out": 15.0},
    "claude-opus-4-5-20251101": {"in": 5.0, "cache_write": 6.25, "cache_read": 0.50, "out": 25.0},
}


def pick_models(client: anthropic.Anthropic) -> tuple[str, str]:
    """Détecte les meilleurs modèles Sonnet & Opus accessibles avec la clé API active."""
    try:
        models = [m.id for m in client.models.list(limit=40).data]
    except Exception:
        models = []
    sonnet = next((m for m in models if "sonnet" in m and ("5-6" in m or "5-5" in m or "4-6" in m or "4-5" in m)), None)
    opus = next((m for m in models if "opus" in m and ("5-5" in m or "4-6" in m or "4-5" in m)), None)
    if not sonnet:
        sonnet = next((m for m in models if "sonnet" in m), "claude-sonnet-5-5")
    if not opus:
        opus = next((m for m in models if "opus" in m), "claude-opus-5-5")
    return sonnet, opus


def estimate_cost(model: str, usage) -> float:
    p = PRICING.get(model, {"in": 3.0, "cache_write": 3.75, "cache_read": 0.30, "out": 15.0})
    in_tok = getattr(usage, "input_tokens", 0) or 0
    cw = getattr(usage, "cache_creation_input_tokens", 0) or 0
    cr = getattr(usage, "cache_read_input_tokens", 0) or 0
    out_tok = getattr(usage, "output_tokens", 0) or 0
    return (in_tok * p["in"] + cw * p["cache_write"] + cr * p["cache_read"] + out_tok * p["out"]) / 1_000_000.0


def call_claude(client: anthropic.Anthropic, model: str, system_cached: str, user_prompt: str, max_tokens: int = 16000) -> tuple[str, dict]:
    resp = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        extra_body={"output_config": {"effort": "low"}},
        system=[{"type": "text", "text": system_cached, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": user_prompt}],
    )
    text = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text").strip()
    if len(text) < 200:
        raise RuntimeError(f"Sortie texte trop courte ({len(text)} car.) | stop_reason={resp.stop_reason}")
    cost = estimate_cost(model, resp.usage)
    stats = {
        "model": model,
        "stop_reason": resp.stop_reason,
        "chars": len(text),
        "input_tokens": getattr(resp.usage, "input_tokens", 0) or 0,
        "cache_write_tokens": getattr(resp.usage, "cache_creation_input_tokens", 0) or 0,
        "cache_read_tokens": getattr(resp.usage, "cache_read_input_tokens", 0) or 0,
        "output_tokens": getattr(resp.usage, "output_tokens", 0) or 0,
        "cost_usd": round(cost, 4),
    }
    return text, stats


def main() -> int:
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        print("ERREUR: ANTHROPIC_API_KEY manquant dans .env")
        return 1

    client = anthropic.Anthropic(api_key=api_key)
    sonnet_model, opus_model = pick_models(client)
    print(f"Modèles sélectionnés : Stress-Test = {sonnet_model} | Red Team & Blue Team = {opus_model}")

    code_data = json.loads(CODE_JSON.read_text(encoding="utf-8"))
    code_text = "\n\n".join(
        f"### Article {a['num']} — {a.get('titre', '')} ({a.get('livre', '')} · {a.get('nature', '')})\n{a.get('texte', '')}"
        for a in code_data["articles"]
    )
    risks_txt = json.dumps(code_data.get("residual_risks", []), ensure_ascii=False, indent=2)
    cases = json.loads(CASES_JSON.read_text(encoding="utf-8"))["cases"]

    system_corpus = (
        "Tu es un juriste français de très haut niveau (agrégé de droit social, ancien membre du Conseil d'État et de la Cour de cassation). "
        "Voici l'intégralité du Code du travail minimal (50 articles) et ses risques résiduels déjà documentés :\n\n"
        f"{code_text}\n\n"
        f"=== RISQUES RÉSIDUELS DÉJÀ DOCUMENTÉS ===\n{risks_txt}\n"
    )

    cases_blob = "\n\n".join(
        f"--- {c['id']} | Thème: {c['theme']} | {c['source']} ({c['date']}) | {c['reference']} ---\n{c['excerpt'][:1400]}"
        for c in cases
    )

    # === PASSE 1 : STRESS-TEST SUR 12 AFFAIRES REELLES ===
    p1_prompt = (
        "PASSE 1 — STRESS-TEST « JUGE DE TERRAIN ».\n"
        "On te soumet 12 vraies décisions de la Cour de cassation (Chambre sociale) et QPC du Conseil constitutionnel.\n"
        "Pour CHAQUE affaire, essaie de la trancher UNIQUEMENT avec les 50 articles du Code du travail minimal ci-dessus.\n"
        "Réponds en Markdown structuré avec un tableau synthétique (ID | Thème | Verdict: JUGEABLE / PARTIEL / BLOQUÉ | Articles utilisés | Lacune concrète éventuelle | Gravité: CRITIQUE / MOYENNE / MINEURE), "
        "suivi d'une analyse concise (3-4 lignes max par affaire) uniquement pour les affaires PARTIEL ou BLOQUÉ. Sois impitoyable et factuel.\n\n"
        f"{cases_blob}"
    )
    print("Lancement Passe 1 (Stress-Test 12 affaires réelles)...")
    p1_text, p1_stats = call_claude(client, sonnet_model, system_corpus, p1_prompt, max_tokens=16000)
    print(f"  Passe 1 OK : {p1_stats}")

    # === PASSE 2 : RED TEAM 4 CHAPEAUX ===
    p2_prompt = (
        "PASSE 2 — AUDIT RED TEAM 4 CHAPEAUX (ADVERSARIAL).\n"
        "En t'appuyant sur le Code du travail minimal (50 articles) et sur les résultats du Stress-Test ci-dessous, "
        "attaque le texte sous 4 angles impitoyables :\n"
        "1. Conseil constitutionnel (QPC : incompétence négative Art. 34, Préambule 1946 al. 5/6/8, Art. 8 & 16 DDHC).\n"
        "2. Commission européenne (procédure d'infraction : directives UE impératives manquantes ou mal transposées — ex. 2019/1152 transparence, 2002/14 consultation, 2000/78 discriminations, 89/391 santé/sécurité, détachement 96/71, congés maladie 2003/88).\n"
        "3. Avocat hostile (failles de rédaction exploitables en contentieux prud'homal, contournements, vides de procédure).\n"
        "4. Praticien RH / Employeur / Salarié (blocage opérationnel au quotidien : calcul paie, rupture, inaptitude, prescription).\n\n"
        "Produis une liste numérotée et priorisée des **10 à 12 tickets les plus sérieux uniquement** (pas de chipotage bureaucratique). "
        "Pour chaque ticket : [ID] | Chapeau | Gravité (CRITIQUE / HAUTE / MOYENNE) | Article(s) visé(s) | Faille exacte | Impact juridique.\n\n"
        f"=== RÉSULTATS PASSE 1 ===\n{p1_text}"
    )
    print("Lancement Passe 2 (Red Team 4 chapeaux)...")
    p2_text, p2_stats = call_claude(client, opus_model, system_corpus, p2_prompt, max_tokens=16000)
    print(f"  Passe 2 OK : {p2_stats}")

    # === PASSE 3 : BLUE TEAM REDACTEUR LEGISTIQUE ===
    p3_prompt = (
        "PASSE 3 — BLUE TEAM (RÉDACTEUR LÉGISTIQUE SOBRE & CHIRURGICAL).\n"
        "Examine chaque ticket du Red Team ci-dessous. Tu as un double mandat :\n"
        "- REJETER tout ticket qui réintroduirait de la bureaucratie inutile ou des surtranspositions franco-françaises.\n"
        "- ACCEPTER et RÉDIGER un amendement chirurgical prêt-à-insérer (modification ciblée d'un article existant ou création d'un nouvel article strictement nécessaire) "
        "pour chaque faille réelle (UE, Constitution, sécurité juridique opérationnelle).\n\n"
        "Format attendu :\n"
        "1. Tableau de décision sur tous les tickets (Ticket | Décision: ACCEPTER / REJETER / DOCUMENTER EN RISQUE | Action : Amender art. X / Nouvel art. | Justification 1 ligne).\n"
        "2. Texte exact prêt-à-copier de chaque amendement retenu (en français normatif clair, concis, compatible loi ordinaire + UE).\n"
        "3. Bilan final : nombre d'articles V3.3 (50) -> V4.0 estimé (ex. 54–58 articles), gain de robustesse juridique et verdict honnête.\n\n"
        f"=== TICKETS RED TEAM ===\n{p2_text}"
    )
    print("Lancement Passe 3 (Blue Team Rédacteur)...")
    p3_text, p3_stats = call_claude(client, opus_model, system_corpus, p3_prompt, max_tokens=16000)
    print(f"  Passe 3 OK : {p3_stats}")

    total_cost = round(p1_stats["cost_usd"] + p2_stats["cost_usd"] + p3_stats["cost_usd"], 4)
    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "target_code": "code_travail_minimal (V3.3 — 50 articles)",
        "models": {"pass1_stress_test": sonnet_model, "pass2_red_team": opus_model, "pass3_blue_team": opus_model},
        "cases_tested": len(cases),
        "usage": {"pass1": p1_stats, "pass2": p2_stats, "pass3": p3_stats, "total_cost_usd": total_cost},
        "pass1_stress_test_md": p1_text,
        "pass2_red_team_md": p2_text,
        "pass3_blue_team_md": p3_text,
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        "# Pilote V4 — Stress-Test Cas Réels + Red Team / Blue Team sur le Code du travail minimal\n",
        f"- **Date** : {payload['generated_at']}",
        f"- **Modèles Anthropic** : Passe 1 `{sonnet_model}` · Passes 2 & 3 `{opus_model}` (avec Prompt Caching)",
        f"- **Affaires réelles testées** : {len(cases)} décisions (Cour de cassation + QPC Conseil constitutionnel)",
        f"- **Coût API total réel** : **${total_cost:.4f}** (Passe 1 : `${p1_stats['cost_usd']:.4f}` · Passe 2 : `${p2_stats['cost_usd']:.4f}` · Passe 3 : `${p3_stats['cost_usd']:.4f}`)\n",
        "---\n## Passe 1 — Stress-Test « Juge de terrain » (12 affaires réelles)\n",
        p1_text,
        "\n---\n## Passe 2 — Audit Red Team 4 chapeaux\n",
        p2_text,
        "\n---\n## Passe 3 — Amendements Blue Team prêts à appliquer (V4.0)\n",
        p3_text,
    ]
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"PILOTE TERMINE -> {OUT_MD} | Coût total réel : ${total_cost:.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
