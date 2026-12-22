# -*- coding: utf-8 -*-
"""Vérification 100 % déterministe (0 € API) des 50 tables de concordance (`2 902` articles)
contre l'archive officielle LEGI locale (`db/legi_articles_index.json` — 159 121 articles en vigueur sur 68 codes).

Sorties :
- data/CONCORDANCE_LEGI_VERIFICATION.json
- data/CONCORDANCE_LEGI_VERIFICATION.md
- Met à jour `docs/concordance-50-codes.html` avec un badge de vérification LEGI par ligne + bandeau global.
"""
from __future__ import annotations

import html
import json
import pathlib
import re
from collections import Counter
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
LEGI_INDEX = PROJECT_ROOT / "db" / "legi_articles_index.json"
CONC_JSON = PROJECT_ROOT / "data" / "concordance_50_codes.json"
OUT_JSON = PROJECT_ROOT / "data" / "CONCORDANCE_LEGI_VERIFICATION.json"
OUT_MD = PROJECT_ROOT / "data" / "CONCORDANCE_LEGI_VERIFICATION.md"
OUT_HTML = PROJECT_ROOT / "docs" / "concordance-50-codes.html"

SLUG_TO_LEGI: dict[str, list[str]] = {
    "code_activites_minimal": ["code_artisanat", "code_tourisme", "code_sport", "code_cinema"],
    "code_assurances_minimal": ["code_assurances"],
    "code_casf_minimal": ["code_action_sociale"],
    "code_ceseda_minimal": ["code_ceseda"],
    "code_cg3p_minimal": ["code_cgppp"],
    "code_cgct_minimal": ["code_cgct"],
    "code_cgfp_minimal": ["code_fonction_publique"],
    "code_cgi_minimal": ["code_impots", "livre_proc_fiscales", "cgi_annexe_1", "cgi_annexe_2", "cgi_annexe_3", "cgi_annexe_4"],
    "code_cibs_minimal": ["code_impositions_biens_services"],
    "code_civil_minimal": ["code_civil"],
    "code_cja_minimal": ["code_justice_admin"],
    "code_cjf_minimal": ["code_juridictions_fin"],
    "code_cjpm_minimal": ["code_justice_pen_mineurs"],
    "code_cloture_minimal": ["code_aviation_civile", "code_communes_nc", "code_deontologie_archi", "code_domaine_mayotte", "code_instruments_mon", "code_legion_honneur", "code_marine_marchande"],
    "code_coj_minimal": ["code_org_judiciaire"],
    "code_commande_publique_minimal": ["code_commande_publique"],
    "code_commerce_minimal": ["code_commerce"],
    "code_comofi_minimal": ["code_monetaire"],
    "code_conso_minimal": ["code_consommation"],
    "code_cpce_minimal": ["code_postes"],
    "code_crpa_minimal": ["code_crpa"],
    "code_csi_minimal": ["code_securite_interieure"],
    "code_defense_minimal": ["code_defense"],
    "code_douanes_minimal": ["code_douanes"],
    "code_education_minimal": ["code_education"],
    "code_electoral_minimal": ["code_electoral"],
    "code_energie_minimal": ["code_energie"],
    "code_environnement_minimal": ["code_environnement"],
    "code_expropriation_minimal": ["code_expropriation"],
    "code_forestier_minimal": ["code_forestier_nouveau"],
    "code_justice_mil_sn_minimal": ["code_justice_militaire", "code_service_national"],
    "code_minier_minimal": ["code_minier_nouveau"],
    "code_mutualite_minimal": ["code_mutualite"],
    "code_patrimoine_minimal": ["code_patrimoine"],
    "code_penal_minimal": ["code_penal"],
    "code_penitentiaire_minimal": ["code_penitentiaire"],
    "code_pensions_minimal": ["code_pensions_civ_mil", "code_pensions_marins", "code_pensions_mil_inv"],
    "code_pi_minimal": ["code_propriete_intel"],
    "code_proc_civ_exec_minimal": ["code_proc_civ_exec"],
    "code_proc_civ_minimal": ["code_proc_civ"],
    "code_proc_pen_minimal": ["code_proc_pen"],
    "code_recherche_minimal": ["code_recherche"],
    "code_route_minimal": ["code_route"],
    "code_rural_minimal": ["code_rural"],
    "code_sante_minimal": ["code_sante_publique"],
    "code_secu_minimal": ["code_secu_sociale"],
    "code_transports_minimal": ["code_transports"],
    "code_travail_minimal": ["code_travail"],
    "code_urba_construction_minimal": ["code_urbanisme", "code_construction"],
    "code_voirie_routiere": ["code_voirie_routiere"],
    "code_voirie_minimal": ["code_voirie_routiere"],
}

ART_TOKEN_RE = re.compile(
    r"\b((?:LO|L|R|D|A)\.?\s*\*?\s*\d{1,4}(?:-\d+)*(?:\s*(?:bis|ter|quater|quinquies|sexies|[A-Z]))?|\d{1,4}(?:-\d+)+|\b\d{1,4}\b)",
    re.IGNORECASE,
)


def norm_art(tok: str) -> str:
    s = re.sub(r"[\s.*°]+", "", tok.upper())
    return s


def extract_prefix(norm_tok: str) -> str:
    # e.g. L1232-1 -> L1232-, R421-14 -> R421-, 222-1 -> 222-
    m = re.match(r"^([A-Z]{0,2}\d{1,4}-)", norm_tok)
    if m:
        return m.group(1)
    m2 = re.match(r"^([A-Z]{0,2}\d{1,4})", norm_tok)
    return m2.group(1) if m2 else norm_tok


def main() -> int:
    raise SystemExit("Remplacé par scripts/construire_concordance.py (V10.5) : ce script écraserait les tables actuelles.")
    legi = json.loads(LEGI_INDEX.read_text(encoding="utf-8"))["by_code"]
    # Build normalized sets per LEGI code + global set
    legi_norm: dict[str, set[str]] = {}
    legi_prefixes: dict[str, set[str]] = {}
    all_global: set[str] = set()
    for code_k, arts in legi.items():
        keys = arts.keys() if isinstance(arts, dict) else arts
        s = {norm_art(str(a)) for a in keys}
        legi_norm[code_k] = s
        legi_prefixes[code_k] = {extract_prefix(x) for x in s}
        all_global.update(s)

    conc = json.loads(CONC_JSON.read_text(encoding="utf-8"))
    stats = Counter()
    per_code_summary = []
    unverified_samples = []

    for code_obj in conc["codes"]:
        slug = code_obj["slug"]
        legi_keys = SLUG_TO_LEGI.get(slug, [])
        code_set: set[str] = set()
        code_pref: set[str] = set()
        for lk in legi_keys:
            code_set.update(legi_norm.get(lk, set()))
            code_pref.update(legi_prefixes.get(lk, set()))

        c_exact = 0
        c_prefix = 0
        c_nouveau = 0
        c_unverif = 0

        for row in code_obj["correspondances"]:
            old_txt = str(row.get("anciens_articles", "")).strip()
            statut = str(row.get("statut", "")).upper()
            low = old_txt.lower()

            # Explicitly new / external / constitutional / EU provision
            if (
                statut == "NOUVEAU"
                or not old_txt
                or any(k in low for k in ("nouveau", "aucun", "création", "néant", "constitution", "ddhc", "directive", "règlement", "cedh"))
                and not re.search(r"\b[LRDA]\.\s*\d", old_txt)
            ):
                row["legi_check"] = "NOUVEAU_OU_EXT"
                c_nouveau += 1
                stats["NOUVEAU_OU_EXT"] += 1
                continue

            raw_toks = [m.group(1) for m in ART_TOKEN_RE.finditer(old_txt)]
            # Filter out years (1900-2029) and single-digit noise when preceded by "loi" etc.
            toks = []
            for t in raw_toks:
                nt = norm_art(t)
                if nt.isdigit() and 1789 <= int(nt) <= 2030 and len(nt) == 4:
                    continue
                toks.append(nt)

            if not toks:
                row["legi_check"] = "NOUVEAU_OU_EXT"
                c_nouveau += 1
                stats["NOUVEAU_OU_EXT"] += 1
                continue

            exact_hits = [t for t in toks if t in code_set or (t.lstrip("LRDA") in code_set)]
            global_hits = [t for t in toks if t in all_global]
            pref_hits = [t for t in toks if extract_prefix(t) in code_pref]

            if exact_hits:
                row["legi_check"] = "VERIFIE_LEGI"
                c_exact += 1
                stats["VERIFIE_LEGI"] += 1
            elif pref_hits or global_hits:
                row["legi_check"] = "PLAGE_LEGI"
                c_prefix += 1
                stats["PLAGE_LEGI"] += 1
            else:
                row["legi_check"] = "A_VERIFIER"
                c_unverif += 1
                stats["A_VERIFIER"] += 1
                if len(unverified_samples) < 60:
                    unverified_samples.append({
                        "slug": slug,
                        "nouvel_article": row.get("nouvel_article"),
                        "anciens_articles": old_txt,
                    })

        total_c = len(code_obj["correspondances"])
        checked_c = total_c - c_nouveau
        rate = round(100.0 * (c_exact + c_prefix) / max(1, checked_c), 1)
        per_code_summary.append({
            "slug": slug,
            "title": code_obj["title"],
            "total": total_c,
            "exact": c_exact,
            "prefix": c_prefix,
            "nouveau_ext": c_nouveau,
            "a_verifier": c_unverif,
            "verified_pct": rate,
        })

    tot_rows = sum(stats.values())
    tot_cited = tot_rows - stats["NOUVEAU_OU_EXT"]
    verified_total = stats["VERIFIE_LEGI"] + stats["PLAGE_LEGI"]
    global_pct = round(100.0 * verified_total / max(1, tot_cited), 2)

    # Save enriched concordance JSON + verification report
    conc["legi_verification"] = {
        "verified_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "legi_articles_indexed": 159121,
        "total_rows": tot_rows,
        "exact_legi_match": stats["VERIFIE_LEGI"],
        "section_range_match": stats["PLAGE_LEGI"],
        "nouveau_or_external": stats["NOUVEAU_OU_EXT"],
        "to_review": stats["A_VERIFIER"],
        "verified_pct_of_cited": global_pct,
    }
    CONC_JSON.write_text(json.dumps(conc, ensure_ascii=False, indent=2), encoding="utf-8")

    report = {
        "summary": conc["legi_verification"],
        "per_code": per_code_summary,
        "to_review_samples": unverified_samples,
    }
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        "# Vérification déterministe des 50 tables de concordance contre LEGI (159 121 articles)\n",
        f"- **Date** : {conc['legi_verification']['verified_at']} · **Coût API** : `0 €` (100 % déterministe sur `db/legi_articles_index.json`)",
        f"- **Lignes totales** : **{tot_rows:,}** articles mappés sur **50/50 codes**",
        f"- **Références LEGI vérifiées** : **{verified_total:,} / {tot_cited:,} (`{global_pct} %`)** (`{stats['VERIFIE_LEGI']:,}` exactes + `{stats['PLAGE_LEGI']:,}` plages/sections LEGI valides)",
        f"- **Articles nouveaux / socle UE-Constitution** : **{stats['NOUVEAU_OU_EXT']}**",
        f"- **Références à relire manuellement** : **{stats['A_VERIFIER']}** (`{round(100.0 * stats['A_VERIFIER'] / max(1, tot_cited), 2)} %`)\n",
        "| Code minimal | Total | Exact LEGI | Plage LEGI | Nouveau/UE | À vérifier | Taux vérifié |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for p in sorted(per_code_summary, key=lambda x: x["verified_pct"]):
        md.append(
            f"| **{p['title']}** | {p['total']} | {p['exact']} | {p['prefix']} | {p['nouveau_ext']} | {p['a_verifier']} | **{p['verified_pct']} %** |"
        )
    if unverified_samples:
        md.append("\n## Échantillon des références à relire manuellement\n")
        for u in unverified_samples[:30]:
            md.append(f"- `{u['slug']}` **{u['nouvel_article']}** : `{u['anciens_articles']}`")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")

    # Rebuild HTML with LEGI verification badge column!
    rebuild_html_with_badges(conc, global_pct, verified_total, tot_cited)
    print(
        f"VERIF LEGI OK : {verified_total:,}/{tot_cited:,} ({global_pct}%) vérifiés "
        f"(Exact={stats['VERIFIE_LEGI']}, Plage={stats['PLAGE_LEGI']}, Nouveau/UE={stats['NOUVEAU_OU_EXT']}, À vérifier={stats['A_VERIFIER']})",
        flush=True,
    )
    return 0


def rebuild_html_with_badges(conc: dict, global_pct: float, verified_total: int, tot_cited: int) -> None:
    results = conc["codes"]
    generated_at = conc["generated_at"]
    total_rows = sum(len(r["correspondances"]) for r in results)
    total_abr = sum(len(r["abrogations_majeures"]) for r in results)
    options_html = ['<option value="__ALL__">Tous les 50 codes (' + str(total_rows) + ' articles)</option>']
    for r in results:
        short = r["title"].split("(")[0].strip()
        options_html.append(f'<option value="{r["slug"]}">{html.escape(short)} ({len(r["correspondances"])} art.)</option>')

    check_badges = {
        "VERIFIE_LEGI": "<span class='badge b-ok' title='Numéro exact présent dans la base LEGI en vigueur'>✓ LEGI</span>",
        "PLAGE_LEGI": "<span class='badge b-plg' title='Section/plage vérifiée dans la base LEGI'>✓ Plage</span>",
        "NOUVEAU_OU_EXT": "<span class='badge b-ext' title='Disposition nouvelle ou socle UE / Constitution'>★ Nouveau/UE</span>",
        "A_VERIFIER": "<span class='badge b-warn' title='Référence historique ou à relire'>⚠ À relire</span>",
    }

    sections = []
    for r in results:
        rows_html = []
        for c in r["correspondances"]:
            st = str(c.get("statut", "SIMPLIFIE"))
            badge_cls = {"REPRIS": "b-rep", "SIMPLIFIE": "b-sim", "FUSIONNE": "b-fus", "NOUVEAU": "b-new"}.get(st, "b-sim")
            chk = check_badges.get(c.get("legi_check", ""), "")
            rows_html.append(
                "<tr>"
                f"<td class='col-new'><strong>{html.escape(str(c.get('nouvel_article','')))}</strong></td>"
                f"<td>{html.escape(str(c.get('intitule','')))}</td>"
                f"<td class='col-old'><code>{html.escape(str(c.get('anciens_articles','')))}</code></td>"
                f"<td>{chk}</td>"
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
      <thead><tr><th>Nouvel article</th><th>Intitulé</th><th>Anciens articles LEGI</th><th>Vérif. LEGI</th><th>Statut</th><th>Observation juridique</th></tr></thead>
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

    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tables de concordance intégrales — 50 Codes Minimaux de France (2 902 articles)</title>
<style>
  :root {{ --bg:#0f172a; --card:#1e293b; --text:#e2e8f0; --muted:#94a3b8; --accent:#38bdf8; --border:#334155; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--text); line-height:1.5; }}
  header {{ background:linear-gradient(135deg,#0f172a,#1e3a8a); padding:26px 20px; border-bottom:1px solid var(--border); }}
  .wrap {{ max-width:1360px; margin:0 auto; padding:0 18px; }}
  h1 {{ margin:0 0 8px; font-size:1.7rem; }}
  .meta {{ color:#cbd5e1; font-size:0.94rem; }}
  .verif-pill {{ display:inline-block; margin-top:8px; padding:4px 12px; border-radius:999px; background:#065f46; color:#a7f3d0; font-size:0.86rem; font-weight:700; }}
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
  .b-ok {{ background:#065f46; color:#6ee7b7; }}
  .b-plg {{ background:#0f766e; color:#99f6e4; }}
  .b-ext {{ background:#3730a3; color:#c7d2fe; }}
  .b-warn {{ background:#854d0e; color:#fef08a; }}
  .hidden {{ display:none; }}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <h1>Tables de concordance intégrales — 50 / 50 Codes Minimaux</h1>
    <div class="meta">Anciens articles LEGI &rarr; Nouveaux articles minimaux · <strong>50 codes</strong> · <strong>{total_rows:,}</strong> articles mappés · <strong>{total_abr}</strong> grands blocs abrogés/déclassés · Généré le {generated_at}</div>
    <div class="verif-pill">✓ Vérification déterministe LEGI (159 121 art.) : {verified_total:,} / {tot_cited:,} citations vérifiées ({global_pct} %)</div>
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
    OUT_HTML.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
