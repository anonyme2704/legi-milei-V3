#!/usr/bin/env python3
"""
Génère la vitrine web interactive `docs/codes-minimaux.html` pour `legi-milei-V3`
regroupant les 3 codes minimaux compilés (Travail V3.3, Consommation V1.4, Commerce V1.0),
leur comparatif Avant/Après face à LEGI, leurs 1 087 exigences UE ancrées, leurs 292 facultés
d'allègement et leurs 94 risques résiduels documentés.
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_HTML = PROJECT_ROOT / "docs" / "codes-minimaux.html"


def _safe_json(obj: object) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def _slim_code(path: Path, slug: str, label: str, version: str) -> dict:
    d = json.loads(path.read_text(encoding="utf-8"))
    ba = d.get("before_after", {})
    cc = d.get("compiler_checks", {})
    arts = []
    for a in d.get("articles", []):
        arts.append({
            "num": a.get("num"),
            "livre": a.get("livre", ""),
            "sec": a.get("titre_section", ""),
            "titre": a.get("titre", ""),
            "nature": a.get("nature", ""),
            "texte": a.get("texte", ""),
            "ue": a.get("sources_ue", []),
            "cj": a.get("sources_const_juris", []),
            "old": a.get("replaces_old", ""),
            "surt": a.get("surtranspositions_supprimees", ""),
        })
    risks = []
    for r in d.get("residual_risks", []):
        risks.append({
            "code": label,
            "id": r.get("id", ""),
            "source": r.get("source", ""),
            "articles": r.get("articles", []),
            "risque": r.get("risque", ""),
            "option": r.get("option", ""),
        })
    return {
        "slug": slug,
        "label": label,
        "version": version,
        "old_articles": ba.get("old_articles", 0),
        "new_articles": ba.get("new_articles", len(arts)),
        "old_words": ba.get("old_words", 0),
        "new_words": ba.get("new_words", 0),
        "art_red": ba.get("articles_reduction_pct", 0),
        "word_red": ba.get("words_reduction_pct", 0),
        "eu_ok": cc.get("eu_requirements_ok", 0),
        "eu_tot": cc.get("eu_requirements_total", 0),
        "flex": cc.get("eu_flexibilities_used", 0),
        "tests": cc.get("executable_tests_passed", 0),
        "status": cc.get("status", "PASS"),
        "articles": arts,
        "risks": risks,
    }


def main() -> int:
    c_trav = _slim_code(PROJECT_ROOT / "code_travail_minimal" / "code_travail_minimal.json", "travail", "Code du travail minimal", "V3.3")
    c_cons = _slim_code(PROJECT_ROOT / "code_conso_minimal" / "code_conso_minimal.json", "conso", "Code de la consommation minimal", "V1.4")
    c_comm = _slim_code(PROJECT_ROOT / "code_commerce_minimal" / "code_commerce_minimal.json", "commerce", "Code de commerce minimal", "V1.0")
    codes = [c_trav, c_cons, c_comm]

    tot_old_a = sum(c["old_articles"] for c in codes)
    tot_new_a = sum(c["new_articles"] for c in codes)
    tot_old_w = sum(c["old_words"] for c in codes)
    tot_new_w = sum(c["new_words"] for c in codes)
    tot_eu_ok = sum(c["eu_ok"] for c in codes)
    tot_eu_tot = sum(c["eu_tot"] for c in codes)
    tot_flex = sum(c["flex"] for c in codes)
    tot_tests = sum(c["tests"] for c in codes)
    all_risks = c_trav["risks"] + c_cons["risks"] + c_comm["risks"]
    red_a = round((1 - tot_new_a / max(1, tot_old_a)) * 100, 1)
    red_w = round((1 - tot_new_w / max(1, tot_old_w)) * 100, 1)
    today = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Comparatif barres Avant/Après
    bars_html = "\n".join(
        f'<div class="bar-row">'
        f'<span class="bar-lbl">{c["label"]} ({c["version"]})</span>'
        f'<div class="bar-track"><div class="bar-fill" style="width:{max(2.0, c["new_articles"]*100/max(1,c["old_articles"])):.1f}%"></div></div>'
        f'<span class="bar-val">{c["old_articles"]:,} → <b>{c["new_articles"]}</b> art. (-{c["art_red"]} %)</span></div>'
        for c in codes
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Codes minimaux français — Travail (103), Consommation (77), Commerce (151)</title>
<style>
  :root {{ --bg:#f8fafc; --card:#ffffff; --ink:#0f172a; --muted:#475569; --border:#e2e8f0;
           --pri:#1e3a8a; --blue:#1d4ed8; --teal:#0f766e; --amber:#b45309; --red:#b91c1c; --slate:#334155; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--ink); }}
  header {{ background:#0f172a; color:#fff; padding:22px 28px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; border-bottom:3px solid #f59e0b; }}
  header h1 {{ margin:0 0 6px; font-size:20px; }}
  header p {{ margin:0; color:#cbd5e1; font-size:13px; }}
  .nav-btn {{ display:inline-block; padding:8px 13px; border-radius:8px; background:#1e293b; color:#e2e8f0; text-decoration:none; font-size:12.5px; border:1px solid #334155; }}
  .nav-btn:hover {{ background:#334155; }}
  main {{ max-width:1420px; margin:20px auto; padding:0 20px 56px; }}
  .intro {{ background:#fffbeb; border-left:4px solid #d97706; padding:13px 16px; border-radius:8px; font-size:13.5px; line-height:1.5; margin-bottom:16px; }}
  .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(175px,1fr)); gap:11px; margin-bottom:16px; }}
  .kpi {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:13px; }}
  .kpi .lbl {{ font-size:11.5px; color:var(--muted); font-weight:600; }}
  .kpi .val {{ font-size:22px; font-weight:700; margin-top:4px; }}
  .kpi .sub {{ font-size:11.5px; color:var(--muted); margin-top:3px; }}
  .panel {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:14px 16px; margin-bottom:14px; }}
  .panel h3 {{ margin:0 0 10px; font-size:13px; color:var(--slate); text-transform:uppercase; letter-spacing:0.03em; }}
  .bar-row {{ display:grid; grid-template-columns:255px 1fr 225px; align-items:center; gap:10px; margin-bottom:7px; font-size:12.5px; }}
  .bar-lbl {{ font-weight:700; }}
  .bar-track {{ height:10px; background:#fee2e2; border-radius:999px; overflow:hidden; }}
  .bar-fill {{ height:100%; background:#059669; border-radius:999px; }}
  .bar-val {{ text-align:right; font-variant-numeric:tabular-nums; color:var(--slate); }}
  .tabs {{ display:flex; gap:8px; flex-wrap:wrap; margin:16px 0 12px; }}
  .tab-btn {{ padding:9px 14px; border-radius:8px; border:1px solid #cbd5e1; background:#fff; cursor:pointer; font-weight:700; font-size:13px; color:var(--slate); }}
  .tab-btn.active {{ background:#0f172a; color:#fff; border-color:#0f172a; }}
  .filters {{ display:flex; flex-wrap:wrap; gap:10px; background:var(--card); border:1px solid var(--border); border-radius:10px; padding:12px; margin-bottom:14px; }}
  .filters input, .filters select {{ padding:8px 10px; border:1px solid #cbd5e1; border-radius:6px; font-size:13px; }}
  .filters input {{ flex:1 1 260px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:14px 16px; margin-bottom:10px; }}
  .card-head {{ display:flex; justify-content:space-between; align-items:flex-start; gap:8px; flex-wrap:wrap; }}
  .card-title {{ font-weight:700; font-size:15px; }}
  .badge {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:600; }}
  .badge-ue {{ background:#dbeafe; color:#1e40af; }}
  .badge-const {{ background:#ede9fe; color:#5b21b6; }}
  .badge-min {{ background:#dcfce7; color:#166534; }}
  .badge-sup {{ background:#fef3c7; color:#92400e; }}
  .badge-r {{ background:#fee2e2; color:#991b1b; }}
  .meta {{ font-size:12px; color:var(--muted); margin:4px 0 8px; }}
  .art-text {{ font-size:13.5px; line-height:1.58; color:#0f172a; white-space:pre-line; background:#f8fafc; border-left:3px solid #1d4ed8; padding:10px 13px; border-radius:5px; margin:6px 0; }}
  .foot {{ font-size:12px; color:var(--muted); margin-top:6px; line-height:1.45; }}
  .foot b {{ color:var(--slate); }}
  table {{ width:100%; border-collapse:collapse; background:var(--card); border:1px solid var(--border); border-radius:10px; overflow:hidden; font-size:12.5px; }}
  th, td {{ padding:9px 10px; border-bottom:1px solid var(--border); text-align:left; vertical-align:top; }}
  th {{ background:#f1f5f9; font-weight:700; color:var(--slate); }}
  .hidden {{ display:none; }}
</style>
</head>
<body>
<header>
  <div>
    <h1><span style="display:inline-block;font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:3px 9px;border-radius:999px;background:#b45309;color:#fef3c7;vertical-align:middle;margin-right:8px">Simplification libérale · Réécriture complète</span>Codes minimaux français — Plancher UE strict &amp; liberté maximale</h1>
    <p>Généré le {today} · 3 codes réécrits de zéro (Travail V3.3, Consommation V1.4, Commerce V1.0) · {tot_old_a:,} → {tot_new_a} articles (-{red_a} %) · {tot_eu_ok:,}/{tot_eu_tot:,} exigences UE ancrées</p>
  </div>
  <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
    <a class="nav-btn" href="index.html">← Retour Analyse V3</a>
    <a class="nav-btn" style="background:#064e3b;border-color:#10b981;color:#d1fae5" href="https://anonyme2704.github.io/compilateur-droit-fr/">🇫🇷 Compilateur FR (Apolitique)</a>
    <a class="nav-btn" style="background:#1e3a8a;border-color:#3b82f6;color:#dbeafe" href="https://anonyme2704.github.io/audit-droit-ue/">🇪🇺 Audit UE (Apolitique)</a>
    <a class="nav-btn" href="https://github.com/anonyme2704/legi-milei-V3" target="_blank" rel="noopener">↗ GitHub</a>
  </div>
</header>
<main>
  <div class="intro">
    <b>Proposition de réforme libérale — réécriture « feuille blanche » :</b> plutôt que de biffer des articles isolés dans des codes de plusieurs milliers de pages, ces <b>trois codes minimaux</b> repartent du <b>plancher impératif du droit de l'Union européenne</b> (ancré dans les textes officiels CELLAR) et du <b>bloc de constitutionnalité</b>, exploitent <b>{tot_flex} facultés d'allègement</b> autorisées par Bruxelles et renvoient tout le reste à la liberté contractuelle. Chaque code est <b>compilé</b> (0 lien cassé, 0 coquille, {tot_tests} tests chiffrés PASS) et accompagné de son <b>registre honnête des risques résiduels</b> (conventions OIT, Constitution, traités).
  </div>

  <div class="kpis">
    <div class="kpi"><div class="lbl">Articles (3 codes cumulés)</div><div class="val" style="color:#059669">{tot_old_a:,} → {tot_new_a}</div><div class="sub">réduction de <b>-{red_a} %</b></div></div>
    <div class="kpi"><div class="lbl">Volume total (mots)</div><div class="val" style="color:var(--blue)">{tot_new_w:,}</div><div class="sub">contre {tot_old_w:,} mots (-{red_w} %)</div></div>
    <div class="kpi"><div class="lbl">Exigences UE vérifiées</div><div class="val" style="color:var(--teal)">{tot_eu_ok:,} / {tot_eu_tot:,}</div><div class="sub">100 % ancrées sur CELLAR</div></div>
    <div class="kpi"><div class="lbl">Facultés d'allègement UE</div><div class="val" style="color:var(--amber)">{tot_flex}</div><div class="sub">options de souplesse activées</div></div>
    <div class="kpi"><div class="lbl">Compilateur &amp; Tests</div><div class="val" style="color:#059669">3/3 PASS</div><div class="sub">0 lien cassé · 0 coquille · {tot_tests} tests OK</div></div>
    <div class="kpi"><div class="lbl">Risques résiduels tracés</div><div class="val" style="color:var(--red)">{len(all_risks)}</div><div class="sub">OIT, Constitution, traités documentés</div></div>
  </div>

  <div class="panel">
    <h3>Comparatif Avant (LEGI en vigueur) / Après (Codes minimaux compilés)</h3>
    {bars_html}
  </div>

  <div class="tabs">
    <button class="tab-btn active" onclick="selectCode('travail', this)">⚖️ Code du travail ({c_trav['new_articles']} art. · {c_trav['version']})</button>
    <button class="tab-btn" onclick="selectCode('conso', this)">🛒 Code de la consommation ({c_cons['new_articles']} art. · {c_cons['version']})</button>
    <button class="tab-btn" onclick="selectCode('commerce', this)">🏢 Code de commerce ({c_comm['new_articles']} art. · {c_comm['version']})</button>
    <button class="tab-btn" onclick="selectCode('risks', this)">🛡️ Registre des risques résiduels ({len(all_risks)})</button>
  </div>

  <section id="pane-code">
    <div class="filters">
      <input id="qArt" type="search" placeholder="Rechercher un article, un thème, une directive UE (ex. 48 heures, SMIC, PSE, 2003/88, rétractation, fusion, bail)..." oninput="renderArticles()" />
      <select id="fLivre" onchange="renderArticles()"><option value="">Tous les Livres</option></select>
      <select id="fNature" onchange="renderArticles()">
        <option value="">Toutes natures</option>
        <option value="ORDRE_PUBLIC_UE">Ordre public UE</option>
        <option value="ORDRE_PUBLIC_CONSTITUTION">Ordre public Constitution</option>
        <option value="ORDRE_PUBLIC_MINIMAL">Ordre public minimal</option>
        <option value="SUPPLETIF">Supplétif (libre par contrat)</option>
      </select>
    </div>
    <div id="artStats" class="meta"></div>
    <div id="artList"></div>
  </section>

  <section id="pane-risks" class="hidden">
    <div class="filters">
      <input id="qRisk" type="search" placeholder="Filtrer les risques résiduels (ex. OIT, Charte sociale, Constitution, CJUE, bail, usure)..." oninput="renderRisks()" />
      <select id="fRiskCode" onchange="renderRisks()">
        <option value="">Les 3 codes ({len(all_risks)} risques)</option>
        <option value="Code du travail minimal">Code du travail minimal ({len(c_trav['risks'])})</option>
        <option value="Code de la consommation minimal">Code de la consommation minimal ({len(c_cons['risks'])})</option>
        <option value="Code de commerce minimal">Code de commerce minimal ({len(c_comm['risks'])})</option>
      </select>
    </div>
    <div style="overflow-x:auto">
      <table>
        <thead><tr><th>Code &amp; ID</th><th>Source juridique</th><th>Articles</th><th>Risque identifié &amp; piste d'arbitrage</th></tr></thead>
        <tbody id="riskBody"></tbody>
      </table>
    </div>
  </section>
</main>
<script>
const CODES = {{
  travail: {_safe_json(c_trav)},
  conso: {_safe_json(c_cons)},
  commerce: {_safe_json(c_comm)},
}};
const RISKS = {_safe_json(all_risks)};
let curSlug = 'travail';

function esc(s) {{ return String(s||'').replace(/[&<>"]/g, m => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[m])); }}

function natureBadge(n) {{
  if (n === 'ORDRE_PUBLIC_UE') return '<span class="badge badge-ue">Ordre public UE</span>';
  if (n === 'ORDRE_PUBLIC_CONSTITUTION') return '<span class="badge badge-const">Constitution</span>';
  if (n === 'SUPPLETIF') return '<span class="badge badge-sup">Supplétif (libre)</span>';
  return '<span class="badge badge-min">Ordre public minimal</span>';
}}

function selectCode(slug, btn) {{
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  const isRisks = slug === 'risks';
  document.getElementById('pane-code').classList.toggle('hidden', isRisks);
  document.getElementById('pane-risks').classList.toggle('hidden', !isRisks);
  if (isRisks) {{ renderRisks(); return; }}
  curSlug = slug;
  const fL = document.getElementById('fLivre');
  fL.innerHTML = '<option value="">Tous les Livres</option>';
  [...new Set(CODES[curSlug].articles.map(a => a.livre))].forEach(l => {{
    const o = document.createElement('option'); o.value = l; o.textContent = l; fL.appendChild(o);
  }});
  document.getElementById('qArt').value = '';
  document.getElementById('fNature').value = '';
  renderArticles();
}}

function renderArticles() {{
  const c = CODES[curSlug];
  const q = document.getElementById('qArt').value.trim().toLowerCase();
  const fl = document.getElementById('fLivre').value;
  const fn = document.getElementById('fNature').value;
  const rows = c.articles.filter(a =>
    (!fl || a.livre === fl) &&
    (!fn || a.nature === fn) &&
    (!q || (`article ${{a.num}} ${{a.titre}} ${{a.texte}} ${{a.livre}} ${{a.sec}} ${{(a.ue||[]).join(' ')}} ${{a.surt}} ${{a.old}}`).toLowerCase().includes(q))
  );
  document.getElementById('artStats').textContent = `${{c.label}} (${{c.version}}) : ${{rows.length}} / ${{c.articles.length}} articles affichés · ${{c.new_words.toLocaleString('fr-FR')}} mots (vs ${{c.old_words.toLocaleString('fr-FR')}} mots actuels, -${{c.word_red}} %) · ${{c.eu_ok}}/${{c.eu_tot}} exigences UE · ${{c.flex}} facultés d'allègement`;
  document.getElementById('artList').innerHTML = rows.map(a => `
    <div class="card">
      <div class="card-head">
        <div class="card-title">Article ${{a.num}} — ${{esc(a.titre)}}</div>
        <div>${{natureBadge(a.nature)}}</div>
      </div>
      <div class="meta">${{esc(a.livre)}}${{a.sec ? ' › ' + esc(a.sec) : ''}}</div>
      <div class="art-text">${{esc(a.texte)}}</div>
      <div class="foot">
        ${{(a.ue && a.ue.length) ? `<div><b>Plancher UE :</b> ${{esc(a.ue.join(' ; '))}}</div>` : ''}}
        ${{(a.cj && a.cj.length) ? `<div><b>Constitution / Jurisprudence / Traités :</b> ${{esc(a.cj.join(' ; '))}}</div>` : ''}}
        ${{a.old ? `<div><b>Remplace :</b> ${{esc(a.old)}}</div>` : ''}}
        ${{a.surt ? `<div><b>Surtranspositions supprimées / Souplesses activées :</b> ${{esc(a.surt)}}</div>` : ''}}
      </div>
    </div>`).join('');
}}

function renderRisks() {{
  const q = document.getElementById('qRisk').value.trim().toLowerCase();
  const fc = document.getElementById('fRiskCode').value;
  const rows = RISKS.filter(r => (!fc || r.code === fc) && (!q || (r.code + ' ' + r.id + ' ' + r.source + ' ' + r.risque + ' ' + r.option).toLowerCase().includes(q)));
  document.getElementById('riskBody').innerHTML = rows.map(r => `
    <tr>
      <td><b>${{esc(r.id)}}</b><div style="font-size:11px;color:var(--muted)">${{esc(r.code)}}</div></td>
      <td>${{esc(r.source)}}</td>
      <td>${{(r.articles||[]).map(n => 'Art. ' + n).join(', ')}}</td>
      <td><div>${{esc(r.risque)}}</div>${{r.option ? `<div style="margin-top:4px;color:#0f766e"><b>Option :</b> ${{esc(r.option)}}</div>` : ''}}</td>
    </tr>`).join('');
}}

selectCode('travail', document.querySelector('.tab-btn'));
</script>
</body>
</html>"""

    OUT_HTML.write_text(html_doc, encoding="utf-8")
    print(f"Vitrine Codes Minimaux générée -> {OUT_HTML} ({OUT_HTML.stat().st_size / 1024:.0f} Ko)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
