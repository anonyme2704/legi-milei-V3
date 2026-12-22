# -*- coding: utf-8 -*-
"""Génère les tables de concordance officielles (Ancien code LEGI -> Nouvel article minimal)
pour l'INTÉGRALITÉ des 50 codes minimaux (2 902 articles) via `deepseek-flash` (off-peak,
thinking disabled, tranches de 15 articles, frequency_penalty=0.3).

Réutilise automatiquement les 10 codes déjà en cache dans `data/concordance_cache/`.
Sorties :
- data/concordance_50_codes.json
- data/TABLES_CONCORDANCE_50_CODES.md
- docs/concordance-50-codes.html (interface interactive rapide 50/50 codes, zéro PII)
"""
from __future__ import annotations

import html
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
load_dotenv(PROJECT_ROOT / ".env")

CACHE_DIR = PROJECT_ROOT / "data" / "concordance_cache"
OUT_JSON = PROJECT_ROOT / "data" / "concordance_50_codes.json"
OUT_MD = PROJECT_ROOT / "data" / "TABLES_CONCORDANCE_50_CODES.md"
OUT_HTML = PROJECT_ROOT / "docs" / "concordance-50-codes.html"

API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-flash"

TOP10_ORDER = [
    "code_travail_minimal",
    "code_civil_minimal",
    "code_penal_minimal",
    "code_proc_pen_minimal",
    "code_cgi_minimal",
    "code_secu_minimal",
    "code_urba_construction_minimal",
    "code_commerce_minimal",
    "code_environnement_minimal",
    "code_sante_minimal",
]


def discover_all_50_codes() -> list[tuple[str, str, str, list[dict]]]:
    found: dict[str, tuple[str, str, str, list[dict]]] = {}
    for jfile in sorted(PROJECT_ROOT.glob("code_*_minimal/code_*_minimal.json")):
        slug = jfile.parent.name
        data = json.loads(jfile.read_text(encoding="utf-8"))
        title = data.get("title", slug)
        ba = data.get("before_after") or {}
        old_art = ba.get("before_articles") or ba.get("articles_avant") or ba.get("legi_articles") or ""
        old_name = f"{title.replace(' minimal', '')} ({old_art} art. LEGI)" if old_art else title.replace(" minimal", "")
        found[slug] = (slug, title, old_name, data.get("articles", []))
    ordered: list[tuple[str, str, str, list[dict]]] = []
    for s in TOP10_ORDER:
        if s in found:
            ordered.append(found.pop(s))
    for s in sorted(found.keys()):
        ordered.append(found[s])
    return ordered


def _call_chunk(api_key: str, title: str, old_name: str, chunk: list[dict], include_abrogations: bool) -> tuple[dict, int, int, float]:
    arts_txt = "\n".join(
        f"Art. {a['num']} — {a.get('titre', '')} : {a.get('texte', '')}" for a in chunk
    )
    system_prompt = (
        "Tu es un légiste expert du SGG et du Conseil d'État, spécialiste des tables de concordance. "
        "Tu réponds UNIQUEMENT en JSON valide strict. N'utilise JAMAIS de guillemets droits à l'intérieur des valeurs texte (utilise « » ou des apostrophes)."
    )
    abr_spec = (
        '  "abrogations_majeures": [{"anciens_articles": "ex. L. 123-1 à L. 123-20", "theme": "Thème court", '
        '"sort": "ABROGE_LIBERAL|TRANSFERE_DECRET|RENVOI_AUTRE_CODE", "justification": "1 phrase courte"}]\n'
        if include_abrogations
        else '  "abrogations_majeures": []\n'
    )
    user_prompt = (
        f"Code minimal : {title} (remplace : {old_name}).\n"
        f"Génère la table de concordance EXACTE pour les {len(chunk)} articles ci-dessous.\n"
        "JSON strict attendu :\n"
        "{\n"
        '  "correspondances": [{"nouvel_article": "Art. X", "intitule": "Titre court", '
        '"anciens_articles": "plages LEGI exactes", "statut": "REPRIS|SIMPLIFIE|FUSIONNE|NOUVEAU", '
        '"observation": "1 phrase courte (max 15 mots)"}],\n'
        f"{abr_spec}"
        "}\n"
        "RÈGLES STRICTES : exactement 1 entrée par article ci-dessous (sans en omettre aucun). "
        "Pour anciens_articles, utilise TOUJOURS des plages synthétiques (ex. L. 421-1 à L. 421-8, JAMAIS d'énumération séquentielle L. 421-1, L. 421-2, L. 421-3...), "
        "maximum 3 plages/références (max 60 caractères par champ)"
        + (", plus 8 à 12 grands blocs abrogés dans abrogations_majeures." if include_abrogations else ".")
        + f"\n\n=== ARTICLES ===\n{arts_txt}"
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
        "temperature": 0.0,
        "frequency_penalty": 0.3,
        "max_tokens": 4000,
    }
    last_err = ""
    for attempt in range(4):
        body["temperature"] = round(0.15 * attempt, 2)
        try:
            r = requests.post(API_URL, headers=headers, json=body, timeout=120)
        except Exception as e:
            last_err = f"Net error: {e}"
            time.sleep(2 * (attempt + 1))
            continue
        if r.status_code == 200:
            j = r.json()
            u = j.get("usage", {})
            in_tok = int(u.get("prompt_tokens") or 0)
            out_tok = int(u.get("completion_tokens") or 0)
            cost = (in_tok * 0.15 + out_tok * 0.60) / 1_000_000.0
            content = (j["choices"][0]["message"].get("content") or "").strip()
            try:
                parsed = json.loads(content, strict=False)
                if parsed.get("correspondances"):
                    return parsed, in_tok, out_tok, cost
                last_err = "correspondances vide"
            except Exception as e:
                last_err = f"JSON error: {e}"
        else:
            last_err = f"HTTP {r.status_code}: {r.text[:200]}"
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Échec DeepSeek ({title}): {last_err}")


def generate_one(api_key: str, slug: str, title: str, old_name: str, articles: list[dict]) -> dict:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"{slug}.json"
    if cache_file.exists():
        cached = json.loads(cache_file.read_text(encoding="utf-8"))
        if len(cached.get("correspondances", [])) >= len(articles) - 2:
            return cached

    chunk_size = 15
    chunks = [articles[i : i + chunk_size] for i in range(0, len(articles), chunk_size)]
    all_corr: list[dict] = []
    all_abr: list[dict] = []
    tot_in = 0
    tot_out = 0
    tot_cost = 0.0
    with ThreadPoolExecutor(max_workers=min(5, len(chunks))) as ex:
        futs = [
            (i, ex.submit(_call_chunk, api_key, title, old_name, ch, i == 0))
            for i, ch in enumerate(chunks)
        ]
        for i, fut in futs:
            parsed, in_t, out_t, c = fut.result()
            all_corr.extend(parsed.get("correspondances", []))
            if i == 0:
                all_abr.extend(parsed.get("abrogations_majeures", []))
            tot_in += in_t
            tot_out += out_t
            tot_cost += c

    res = {
        "slug": slug,
        "title": title,
        "old_name": old_name,
        "correspondances": all_corr,
        "abrogations_majeures": all_abr,
        "in_tokens": tot_in,
        "out_tokens": tot_out,
        "est_cost_usd": round(tot_cost, 4),
    }
    cache_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    return res


def build_html(results: list[dict], generated_at: str) -> str:
    total_rows = sum(len(r["correspondances"]) for r in results)
    total_abr = sum(len(r["abrogations_majeures"]) for r in results)
    options_html = ['<option value="__ALL__">Tous les 50 codes (' + str(total_rows) + ' articles)</option>']
    for r in results:
        short = r["title"].split("(")[0].strip()
        options_html.append(f'<option value="{r["slug"]}">{html.escape(short)} ({len(r["correspondances"])} art.)</option>')

    sections = []
    for r in results:
        rows_html = []
        for c in r["correspondances"]:
            st = str(c.get("statut", "SIMPLIFIE"))
            badge_cls = {
                "REPRIS": "b-rep",
                "SIMPLIFIE": "b-sim",
                "FUSIONNE": "b-fus",
                "NOUVEAU": "b-new",
            }.get(st, "b-sim")
            rows_html.append(
                "<tr>"
                f"<td class='col-new'><strong>{html.escape(str(c.get('nouvel_article','')))}</strong></td>"
                f"<td>{html.escape(str(c.get('intitule','')))}</td>"
                f"<td class='col-old'><code>{html.escape(str(c.get('anciens_articles','')))}</code></td>"
                f"<td><span class='badge {badge_cls}'>{html.escape(st)}</span></td>"
                f"<td class='col-obs'>{html.escape(str(c.get('observation','')))}</td>"
                "</tr>"
            )
        abr_html = []
        for a in r["abrogations_majeures"]:
            abr_html.append(
                "<tr>"
                f"<td class='col-old'><code>{html.escape(str(a.get('anciens_articles','')))}</code></td>"
                f"<td><strong>{html.escape(str(a.get('theme','')))}</strong></td>"
                f"<td><span class='badge b-abr'>{html.escape(str(a.get('sort','ABROGE_LIBERAL')))}</span></td>"
                f"<td class='col-obs'>{html.escape(str(a.get('justification','')))}</td>"
                "</tr>"
            )
        sections.append(f"""
<section class="code-sec" id="{r['slug']}" data-slug="{r['slug']}">
  <h2>{html.escape(r['title'])} <span class="sub">remplace : {html.escape(r['old_name'])}</span></h2>
  <h3>Concordance article par article ({len(r['correspondances'])} articles)</h3>
  <div class="tbl-wrap">
    <table class="conc-table">
      <thead><tr><th>Nouvel article</th><th>Intitulé</th><th>Anciens articles LEGI</th><th>Statut</th><th>Observation juridique</th></tr></thead>
      <tbody>{''.join(rows_html)}</tbody>
    </table>
  </div>
  <h3>Grands blocs abrogés ou déclassés ({len(r['abrogations_majeures'])} blocs)</h3>
  <div class="tbl-wrap">
    <table class="conc-table abr-table">
      <thead><tr><th>Anciens articles LEGI</th><th>Thème</th><th>Sort</th><th>Justification</th></tr></thead>
      <tbody>{''.join(abr_html)}</tbody>
    </table>
  </div>
</section>""")

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tables de concordance intégrales — 50 Codes Minimaux de France (2 902 articles)</title>
<style>
  :root {{ --bg:#0f172a; --card:#1e293b; --text:#e2e8f0; --muted:#94a3b8; --accent:#38bdf8; --border:#334155; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--text); line-height:1.5; }}
  header {{ background:linear-gradient(135deg,#0f172a,#1e3a8a); padding:26px 20px; border-bottom:1px solid var(--border); }}
  .wrap {{ max-width:1340px; margin:0 auto; padding:0 18px; }}
  h1 {{ margin:0 0 8px; font-size:1.7rem; }}
  .meta {{ color:#cbd5e1; font-size:0.95rem; }}
  .nav-top {{ margin-top:12px; display:flex; gap:10px; flex-wrap:wrap; }}
  .btn {{ display:inline-block; padding:7px 14px; border-radius:8px; text-decoration:none; font-weight:600; font-size:0.88rem; background:#0284c7; color:#fff; }}
  .btn.sec {{ background:#334155; }}
  .search-bar {{ position:sticky; top:0; z-index:20; background:#0f172af2; backdrop-filter:blur(8px); padding:12px 0; border-bottom:1px solid var(--border); }}
  .controls {{ display:flex; gap:10px; flex-wrap:wrap; align-items:center; }}
  #q {{ flex:1; min-width:260px; padding:10px 14px; border-radius:8px; border:1px solid #475569; background:#1e293b; color:#fff; font-size:0.96rem; }}
  #codeFilter {{ min-width:280px; max-width:420px; padding:10px 12px; border-radius:8px; border:1px solid #475569; background:#1e293b; color:#fff; font-size:0.92rem; }}
  #hitCount {{ font-size:0.86rem; color:#93c5fd; font-weight:600; }}
  .code-sec {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:20px; margin:20px 0; }}
  .code-sec h2 {{ margin:0 0 6px; font-size:1.3rem; color:#7dd3fc; }}
  .code-sec h2 .sub {{ font-size:0.86rem; font-weight:400; color:var(--muted); margin-left:8px; }}
  .code-sec h3 {{ margin:14px 0 8px; font-size:0.98rem; color:#cbd5e1; }}
  .tbl-wrap {{ overflow-x:auto; }}
  table {{ width:100%; border-collapse:collapse; font-size:0.86rem; }}
  th, td {{ text-align:left; padding:7px 10px; border-bottom:1px solid #334155; vertical-align:top; }}
  th {{ background:#0f172a; color:#94a3b8; font-weight:600; }}
  tr:hover {{ background:#263449; }}
  .col-new {{ white-space:nowrap; color:#38bdf8; }}
  .col-old code {{ background:#0f172a; padding:2px 6px; border-radius:4px; color:#fcd34d; font-size:0.81rem; }}
  .col-obs {{ color:#cbd5e1; }}
  .badge {{ display:inline-block; padding:2px 7px; border-radius:6px; font-size:0.73rem; font-weight:700; white-space:nowrap; }}
  .b-rep {{ background:#065f46; color:#a7f3d0; }}
  .b-sim {{ background:#1e40af; color:#bfdbfe; }}
  .b-fus {{ background:#6b21a8; color:#e9d5ff; }}
  .b-new {{ background:#92400e; color:#fde68a; }}
  .b-abr {{ background:#991b1b; color:#fecaca; }}
  .hidden {{ display:none; }}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <h1>Tables de concordance intégrales — 50 / 50 Codes Minimaux</h1>
    <div class="meta">Anciens articles LEGI &rarr; Nouveaux articles minimaux · <strong>50 codes</strong> · <strong>{total_rows:,}</strong> articles mappés · <strong>{total_abr}</strong> grands blocs abrogés/déclassés · Généré le {generated_at}</div>
    <div class="nav-top">
      <a class="btn" href="codes-minimaux.html">&larr; Retour aux 50 Codes Minimaux</a>
      <a class="btn sec" href="50_CODES_MINIMAUX_FRANCE.pdf">PDF intégral (129 p.)</a>
      <a class="btn sec" href="index.html">Accueil du projet</a>
    </div>
  </div>
</header>
<div class="search-bar">
  <div class="wrap">
    <div class="controls">
      <input id="q" type="search" placeholder="Chercher un ancien article LEGI (ex: L. 1232, 1240, 222-1, L. 600-1) ou mot-clé..." oninput="applyFilter()">
      <select id="codeFilter" onchange="applyFilter()">{''.join(options_html)}</select>
      <span id="hitCount"></span>
    </div>
  </div>
</div>
<main class="wrap">
  {''.join(sections)}
</main>
<script>
function applyFilter() {{
  const q = document.getElementById('q').value.trim().toLowerCase();
  const sel = document.getElementById('codeFilter').value;
  let visibleRows = 0;
  let visibleCodes = 0;
  document.querySelectorAll('.code-sec').forEach(sec => {{
    const slug = sec.dataset.slug;
    if (sel !== '__ALL__' && slug !== sel) {{
      sec.classList.add('hidden');
      return;
    }}
    let secHits = 0;
    sec.querySelectorAll('.conc-table tbody tr').forEach(tr => {{
      const match = !q || tr.textContent.toLowerCase().includes(q);
      tr.classList.toggle('hidden', !match);
      if (match) secHits++;
    }});
    const showSec = !q || secHits > 0;
    sec.classList.toggle('hidden', !showSec);
    if (showSec) {{
      visibleCodes++;
      visibleRows += secHits;
    }}
  }});
  document.getElementById('hitCount').textContent = (q || sel !== '__ALL__')
    ? `${{visibleRows}} lignes dans ${{visibleCodes}} code(s)`
    : '';
}}
</script>
</body>
</html>"""


def main() -> int:
    raise SystemExit("Remplacé par scripts/construire_concordance.py (V10.5) : ce script écraserait les tables actuelles.")
    api_key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("DEEPSEEK_API_KEY manquante dans .env")

    all_codes = discover_all_50_codes()
    print(f"Lancement tables de concordance 50/50 codes ({sum(len(c[3]) for c in all_codes)} articles)...", flush=True)

    t0 = time.time()
    results_map: dict[str, dict] = {}
    errors: list[str] = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {
            ex.submit(generate_one, api_key, slug, title, old_name, arts): slug
            for slug, title, old_name, arts in all_codes
        }
        for fut in as_completed(futs):
            slug = futs[fut]
            try:
                res = fut.result()
                results_map[slug] = res
                print(
                    f"  [OK] {slug:34s} | {len(res['correspondances']):3d} art. | "
                    f"{len(res['abrogations_majeures']):2d} abrog. | ~${res['est_cost_usd']:.4f}",
                    flush=True,
                )
            except Exception as e:
                errors.append(f"{slug}: {e}")
                print(f"  [ERR] {slug}: {e}", flush=True)

    if errors:
        print(f"ERREURS ({len(errors)}): " + " ; ".join(errors), flush=True)
        return 1

    ordered = [results_map[slug] for slug, _, _, _ in all_codes]
    gen_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    tot_cost = sum(r["est_cost_usd"] for r in ordered)
    tot_art = sum(len(r["correspondances"]) for r in ordered)
    tot_abr = sum(len(r["abrogations_majeures"]) for r in ordered)

    payload = {
        "generated_at": gen_at,
        "model": MODEL,
        "codes_count": len(ordered),
        "total_article_mappings": tot_art,
        "total_major_abrogations": tot_abr,
        "est_cost_usd": round(tot_cost, 4),
        "codes": ordered,
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        "# Tables de concordance article-par-article — 50 / 50 Codes Minimaux\n",
        f"- **Date** : {gen_at} · **Modèle** : `{MODEL}` · **Coût estimé total (50 codes)** : `~${tot_cost:.4f}`",
        f"- **Couverture** : **{len(ordered)} / 50 codes** · **{tot_art:,} articles mappés** · **{tot_abr} grands blocs abrogés/déclassés**\n",
    ]
    for r in ordered:
        md.append(f"## {r['title']} (remplace : {r['old_name']})\n")
        md.append("| Nouvel article | Intitulé | Anciens articles LEGI | Statut | Observation |")
        md.append("|---|---|---|---|---|")
        for c in r["correspondances"]:
            md.append(
                f"| **{c.get('nouvel_article','')}** | {c.get('intitule','')} | `{c.get('anciens_articles','')}` | "
                f"`{c.get('statut','')}` | {c.get('observation','')} |"
            )
        md.append("\n### Grands blocs abrogés ou déclassés\n")
        md.append("| Anciens articles LEGI | Thème | Sort | Justification |")
        md.append("|---|---|---|---|")
        for a in r["abrogations_majeures"]:
            md.append(
                f"| `{a.get('anciens_articles','')}` | **{a.get('theme','')}** | `{a.get('sort','')}` | {a.get('justification','')} |"
            )
        md.append("")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    OUT_HTML.write_text(build_html(ordered, gen_at), encoding="utf-8")

    print(
        f"\nCONCORDANCE 50/50 TERMINÉE en {time.time()-t0:.1f}s : {tot_art:,} articles mappés, "
        f"{tot_abr} blocs abrogés, coût total ~${tot_cost:.4f} -> {OUT_HTML}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
