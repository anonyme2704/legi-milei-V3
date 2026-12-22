"""
Bibliothèque commune des compilateurs de « codes minimaux » (consommation et suivants).

Fournit : normalisation, extraction des renvois internes, chargement des textes officiels de l'Union,
vérification d'une matrice d'exigences ancrées, contre-épreuve par suppression d'articles,
et génération du JSON et du Markdown.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import html
import json
from pathlib import Path
import re

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EU_DIRS = [PROJECT_ROOT / "extracted" / "opendata" / d for d in ("eu_directives_codes", "eu_social_directives", "eu_cellar")]

_SUFFIX = r"(?:\s+(?:bis|ter|quater|quinquies|sexies|septies|octies|nonies|decies))?"
_ART_REF_RE = re.compile(r"\barticles?\s+(\d+(?:er)?" + _SUFFIX + r"(?:\s*(?:,|\bet\b|\b[àa]\b)\s*\d+" + _SUFFIX + r")*)", re.I)
_EXTERNAL_TAIL_RE = re.compile(
    r"^(?:er)?(?:,?\s*(?:paragraphes?|§|alin[eé]as?|points?|sous)\s*[^,.;()]{0,30},?)?\s*"
    r"(?:de\s+la\s+directive|du\s+trait[eé]|du\s+r[eè]glement|du\s+code|de\s+son|de\s+ladite|de\s+l'accord-cadre|"
    r"de\s+la\s+convention|de\s+la\s+charte|de\s+la\s+directive-cadre|de\s+cette\s+directive|de\s+ce\s+r[eè]glement|"
    r"inséré|ins[eé]r[eé]s)",
    re.I,
)
_DUP_WORD_RE = re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)
_MUST_RE = re.compile(r"\b(?:doit|doivent|est\s+tenu[es]?|sont\s+tenu[es]?|est\s+obligatoire)\b", re.I)
_MUST_NOT_RE = re.compile(r"\b(?:est\s+interdit[es]?|sont\s+interdit[es]?|ne\s+peut\s+pas|ne\s+peuvent\s+pas|nul\s+ne\s+peut)\b", re.I)


def norm(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\xa0", " ").replace("\u202f", " ")
    return re.sub(r"\s+", " ", text)


def extract_internal_refs(text: str) -> list[int]:
    refs: list[int] = []
    for m in _ART_REF_RE.finditer(text):
        if _EXTERNAL_TAIL_RE.match(text[m.end(): m.end() + 90]):
            continue
        raw = re.sub(r"\s+(?:bis|ter|quater|quinquies|sexies|septies|octies|nonies|decies)\b", "", m.group(1))
        for piece in re.split(r"\s*(?:,|\bet\b)\s*", raw):
            nums = [int(x) for x in re.findall(r"\d+", piece)]
            if len(nums) == 2 and re.search(r"\b[àa]\b", piece):
                refs.extend(range(nums[0], nums[1] + 1))
            else:
                refs.extend(nums)
    return sorted(set(refs))


def load_eu_texts(celexes: set[str]) -> dict[str, str]:
    out = {}
    for cx in celexes:
        for d in EU_DIRS:
            f = next(iter(list(d.glob(f"{cx}.xhtml")) + list(d.glob(f"{cx}_*.xhtml"))), None)
            if f:
                raw = f.read_text(encoding="utf-8", errors="replace")
                out[cx] = norm(html.unescape(re.sub(r"<[^>]+>", " ", raw)))
                break
    return out


def check_matrix(rows: list[tuple], art_text: dict[int, str], eu_texts: dict[str, str]) -> list[dict]:
    results = []
    for rid, celex, ancre, libelle, arts, motifs in rows:
        anchor_ok = None
        if celex and ancre:
            src = eu_texts.get(celex)
            anchor_ok = bool(src and re.search(ancre, src, re.I))
        corpus = norm(" ".join(art_text.get(a, "") for a in arts))
        missing = [m for m in motifs if not re.search(m, corpus, re.I)]
        missing_arts = [a for a in arts if a not in art_text]
        ok = (anchor_ok is not False) and not missing and not missing_arts
        results.append({"id": rid, "celex": celex, "exigence": libelle, "articles": arts,
                         "ancre_officielle": "SANS_OBJET" if anchor_ok is None else ("OK" if anchor_ok else "ABSENTE"),
                         "motifs_manquants": missing, "statut": "OK" if ok else "ECHEC"})
    return results


_SUF = r"(?:\s+(?:bis|ter|quater|quinquies|sexies|septies))?"
_NUMLIST = r"\d+" + _SUF + r"(?:\s*(?:,|\bet\b|\b[àa]\b)\s*\d+" + _SUF + r")*"
_TXT_REF_RE = re.compile(
    r"\barticles?\s+(?P<nums>" + _NUMLIST + r")(?P<tail>[^.;]{0,80}?)\b(?P<kind>de la directive|de cette directive|du r[eè]glement|de ce r[eè]glement)"
    r"(?:\s*\((?:UE|CE|CEE)\))?\s*(?:n°\s*)?(?P<id>\d{2,4}/\d+)?", re.I)
_ID_RE = re.compile(r"(?:directive|r[eè]glement)\s*(?:\((?:UE|CE|CEE)\))?\s*(?:n°\s*)?(\d{2,4}/\d+)", re.I)
_SRC_ART_RE = re.compile(r"\bart\.\s*([^)]*)", re.I)


def _nums(raw: str) -> set[int]:
    raw = re.sub(r"§\s*\d+(?:\s*(?:bis|ter))?(?:\s*[a-z]\))?", " ", raw)
    raw = re.sub(r"\b[a-z]\)", " ", raw)
    raw = re.sub(r"\s+(?:bis|ter|quater|quinquies|sexies|septies)\b", "", raw)
    out: set[int] = set()
    for piece in re.split(r"\s*(?:,|;|\bet\b)\s*", raw):
        n = [int(x) for x in re.findall(r"\d+", piece)]
        if len(n) == 2 and re.search(r"\b[àa]\b", piece):
            out |= set(range(n[0], n[1] + 1))
        elif n:
            out.add(n[0])
    return out


def concordance(articles: list[dict], spec: dict[str, dict]) -> dict[str, dict]:
    """Table de concordance : chaque article de chaque acte doit être repris (texte ou source), ou déclaré sans objet.

    spec : {celex: {"id": "2011/83", "articles": [1..n], "sans_objet": {n: motif}}}
    """
    by_id = {v["id"]: cx for cx, v in spec.items()}
    covered: dict[str, dict[int, set[int]]] = {cx: {} for cx in spec}
    for a in articles:
        txt = norm(a["texte"])
        for m in _TXT_REF_RE.finditer(txt):
            did = m.group("id")
            if not did and m.group("kind").lower().startswith(("de cette", "de ce")):
                prev = _ID_RE.findall(txt[: m.start()])
                did = prev[-1] if prev else None
            cx = by_id.get(did or "")
            if cx:
                for n in _nums(m.group("nums")):
                    covered[cx].setdefault(n, set()).add(a["num"])
        pieces = [p.strip() for src in a.get("sources_ue", []) for p in re.split(r"\s;\s", src)]
        for src in pieces:
            cx = next((c for c in spec if src.startswith(c)), None) or next((by_id[i] for i in by_id if i in src), None)
            if not cx:
                continue
            for seg in _SRC_ART_RE.findall(src):
                if ":" in seg:  # « art. 1 : art. 6 § 2 c) » : on ne retient que l'article modifié
                    after = seg.split(":", 1)[1]
                    seg = after if re.search(r"\d", after) else seg.split(":", 1)[0]
                for n in _nums(seg):
                    covered[cx].setdefault(n, set()).add(a["num"])
    out = {}
    for cx, v in spec.items():
        arts = set(v["articles"])
        so = set(v.get("sans_objet", {}))
        cov = {n: sorted(x) for n, x in covered[cx].items() if n in arts}
        missing = sorted(arts - set(cov) - so)
        out[cx] = {"id": v["id"], "total": len(arts), "repris": len(cov), "sans_objet": len(so - set(cov)),
                   "non_couverts": missing, "detail": {str(n): cov.get(n, "SANS_OBJET: " + v.get("sans_objet", {}).get(n, "") if n in so else "NON COUVERT")
                                                      for n in sorted(arts)}}
    return out


def mutation_test(rows: list[tuple], art_text: dict[int, str], eu_texts: dict[str, str]) -> dict[int, list[str]]:
    """Contre-épreuve : pour chaque article, exigences qui échouent si on le supprime."""
    base_ok = {r["id"] for r in check_matrix(rows, art_text, eu_texts) if r["statut"] == "OK"}
    out = {}
    for n in art_text:
        trimmed = {k: ("" if k == n else v) for k, v in art_text.items()}
        # seules les exigences qui citent l'article n peuvent changer de résultat
        cites = [r for r in rows if n in r[4]]
        now_ko = {r["id"] for r in check_matrix(cites, trimmed, eu_texts) if r["statut"] != "OK"}
        out[n] = sorted(base_ok & now_ko)
    return out


def compile_stats(articles: list[dict]) -> dict:
    broken, typos, edges = [], [], {}
    words = 0
    nature = Counter()
    must = 0
    n_max = max(a["num"] for a in articles)
    for a in articles:
        n, txt = a["num"], a["texte"]
        words += len(txt.split())
        nature[a["nature"]] += 1
        must += len(_MUST_RE.findall(txt)) + len(_MUST_NOT_RE.findall(txt))
        refs = extract_internal_refs(txt)
        edges[n] = [r for r in refs if r != n]
        broken += [{"from": n, "to": r} for r in refs if r < 1 or r > n_max]
        typos += [{"art": n, "match": d.group(0)} for d in _DUP_WORD_RE.finditer(txt) if d.group(1).lower() not in ("nous", "vous")]
    return {"words": words, "nature": dict(nature), "broken_refs": broken, "typos": typos,
            "edges": sum(len(v) for v in edges.values()), "ig2_restrictions": must}


def _n(x: int) -> str:
    return f"{x:,}".replace(",", "\u202f")


def _d(x: float) -> str:
    return str(x).replace(".", ",")


def _esc(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def write_outputs(*, title: str, version: str, principle: str, articles: list[dict], matrix: list[dict], flex: list[dict],
                  risks: list[dict], tests: list[dict], mutation: dict[int, list[str]], inventory: dict,
                  stats: dict, out_json: Path, out_md: Path, extra_sections: list[str] | None = None) -> dict:
    old_arts, old_words = inventory["total_articles_vigueur"], inventory["total_words"]
    m_fail = [r for r in matrix if r["statut"] != "OK"]
    f_fail = [r for r in flex if r["statut"] != "OK"]
    instruments = sorted({r["celex"] for r in matrix + flex if r["celex"]})
    status = "PASS" if not (stats["broken_refs"] or stats["typos"] or m_fail or f_fail) else "FAIL"
    no_req = [n for n, ids in sorted(mutation.items()) if not ids]
    report = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "title": f"{title} ({version})",
        "compiler_checks": {
            "status": status, "articles_count": len(articles), "words_count": stats["words"],
            "broken_internal_refs": stats["broken_refs"], "internal_edges_count": stats["edges"], "typos": stats["typos"],
            "eu_requirements_total": len(matrix), "eu_requirements_ok": len(matrix) - len(m_fail),
            "eu_requirements_anchored": sum(1 for r in matrix if r["ancre_officielle"] == "OK"),
            "eu_flexibilities_used": len(flex) - len(f_fail), "eu_instruments": instruments,
            "executable_tests_passed": len(tests), "nature_breakdown": stats["nature"],
            "articles_sans_exigence_ue": no_req,
        },
        "before_after": {
            "old_articles": old_arts, "new_articles": len(articles), "articles_reduction_pct": round((1 - len(articles) / old_arts) * 100, 2),
            "old_words": old_words, "new_words": stats["words"], "words_reduction_pct": round((1 - stats["words"] / old_words) * 100, 2),
            "reading_time_old_hours": round(old_words / 220 / 60, 1), "reading_time_new_minutes": round(stats["words"] / 220),
        },
        "inventory_old": inventory, "eu_conformity_matrix": matrix, "eu_flexibilities": flex, "residual_risks": risks,
        "mutation_test": {str(k): v for k, v in mutation.items()}, "executable_tests": tests, "articles": articles,
    }
    out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    c, ba = report["compiler_checks"], report["before_after"]
    md = [f"# {title} ({version} — {len(articles)} articles)", "",
          f"> **Avant (LEGI en vigueur)** : `{_n(old_arts)}` articles · `{_n(old_words)}` mots (~`{_d(ba['reading_time_old_hours'])}` heures de lecture)  ",
          f"> **Après** : **`{len(articles)}` articles** (`-{_d(ba['articles_reduction_pct'])} %`) · **`{_n(stats['words'])}` mots** (`-{_d(ba['words_reduction_pct'])} %`, ~`{ba['reading_time_new_minutes']}` minutes de lecture)  ",
          f"> **Conformité UE** : **`{c['eu_requirements_ok']}/{c['eu_requirements_total']}` exigences** (dont `{c['eu_requirements_anchored']}` ancrées mot pour mot dans le texte officiel de `{len(instruments)}` actes de l'Union) · `{c['eu_flexibilities_used']}` facultés de souplesse exploitées  ",
          f"> **Compilateur** : `{len(stats['broken_refs'])}` renvoi interne cassé · `{len(stats['typos'])}` coquille · `{len(tests)}/{len(tests)}` tests exécutables · statut **{status}**", "",
          f"**Principe** : {principle}", "", "---", ""]
    cur_l = cur_s = ""
    for a in articles:
        if a["livre"] != cur_l:
            cur_l = a["livre"]
            md += [f"## {cur_l}", ""]
        if a["titre_section"] != cur_s:
            cur_s = a["titre_section"]
            md += [f"### {cur_s}", ""]
        md += [f"#### Article {a['num']} — {a['titre']} *(`{a['nature']}`)*", "", a["texte"].replace("\n", "  \n"), ""]
        if a["sources_ue"]:
            md.append(f"- **Droit de l'Union** : {' ; '.join(a['sources_ue'])}")
        if a["sources_const_juris"]:
            md.append(f"- **Constitution / jurisprudence** : {' ; '.join(a['sources_const_juris'])}")
        if a["replaces_old"]:
            md.append(f"- **Remplace** : {a['replaces_old']}")
        if a["surtranspositions_supprimees"]:
            md.append(f"- **Allègement** : {a['surtranspositions_supprimees']}")
        md.append("")
    md += ["---", "", f"## Annexe A — Matrice de conformité au droit de l'Union ({c['eu_requirements_ok']}/{c['eu_requirements_total']})", "",
           "« Ancre » : exigence retrouvée mot pour mot dans le texte officiel français de l'acte (CELLAR). « S.O. » : exigence jurisprudentielle.", "",
           "| Id | Acte (CELEX) | Exigence | Articles | Ancre | Statut |", "|---|---|---|---|---|---|"]
    for r in matrix:
        anc = {"OK": "✔", "ABSENTE": "✘", "SANS_OBJET": "S.O."}[r["ancre_officielle"]]
        md.append(f"| {r['id']} | {r['celex'] or '—'} | {_esc(r['exigence'])} | {', '.join(map(str, r['articles']))} | {anc} | {r['statut']} |")
    md += ["", f"## Annexe B — Facultés de souplesse du droit de l'Union exploitées ({c['eu_flexibilities_used']})", "",
           "| Id | Acte (CELEX) | Faculté | Articles | Statut |", "|---|---|---|---|---|"]
    for r in flex:
        md.append(f"| {r['id']} | {r['celex'] or '—'} | {_esc(r['exigence'])} | {', '.join(map(str, r['articles']))} | {r['statut']} |")
    md += ["", "## Annexe C — Risques résiduels et décisions à arbitrer", "", "| Id | Source | Articles | Risque | Option |", "|---|---|---|---|---|"]
    for r in risks:
        md.append(f"| {r['id']} | {_esc(r['source'])} | {', '.join(map(str, r['articles']))} | {_esc(r['risque'])} | {_esc(r['option'])} |")
    md += ["", "## Annexe D — Contre-épreuve : utilité de chaque article", "",
           "Chaque article a été supprimé tour à tour et la matrice (exigences et facultés) relancée. Un article dont la suppression ne fait échouer aucune ligne ne porte ni obligation ni faculté européenne propre : il doit être justifié autrement (liberté contractuelle, Constitution, choix national signalé) ou supprimé.", "",
           f"Articles concernés : **{', '.join(map(str, no_req)) or 'aucun'}**.", ""]
    for n in no_req:
        a = next(x for x in articles if x["num"] == n)
        md.append(f"- Art. {n} — {a['titre']} (`{a['nature']}`)")
    md += ["", f"## Annexe E — Tests exécutables ({len(tests)}/{len(tests)})", ""]
    md += [f"- ✔ **{t['name']}** — {t['detail']}" for t in tests]
    for sec in extra_sections or []:
        md += ["", sec]
    md.append("")
    out_md.write_text("\n".join(md), encoding="utf-8")
    return report
