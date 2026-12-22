# -*- coding: utf-8 -*-
"""V10.3 — Mise en cohérence de la partie réglementaire avec la partie législative (50 codes).

Applique les corrections rédigées code par code (data/corrections_reglementaire/<slug>.json) à la version
figée V10.1 (data/reglementaire_50_codes_v10_1.json), puis régénère :
  - data/reglementaire_50_codes.json
  - data/REGLEMENTAIRE_50_CODES_AUDIT.md
  - docs/reglementaire-minimal.html

Les 4 codes rédigés à la main (environnement, travail, urbanisme-construction, CGI) appliquent les mêmes
corrections dans leur script de compilation (fonction `appliquer`) : ce script reprend leur JSON compilé.
Le script est idempotent : il repart toujours de la version figée.

Format d'un fichier de corrections : {"modifs": [{"num", "texte", "titre"?, "art_leg"?, "base_ue"?}],
"ajouts": [{"apres", "livre", "titre", "art_leg", "base_ue", "texte"}], "suppressions": [{"num"}], ...}
Les numéros visent la numérotation V10.1 ; les articles sont renumérotés et les renvois « R. N » mis à jour.
"""
from __future__ import annotations
import pathlib as _pathlib
import sys as _sys

_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from donnees_personnelles import MOTS  # noqa: E402

import copy
import json
import pathlib
import re
import sys
from datetime import datetime

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE_JSON = PROJECT_ROOT / "data" / "reglementaire_50_codes_v10_1.json"
CORR_DIR = PROJECT_ROOT / "data" / "corrections_reglementaire"
# articles applicables oubliés par la première extraction (abrogation programmée)
COMPLEMENT = PROJECT_ROOT / "data" / "legi_articles_complement.json"
OUT_JSON = PROJECT_ROOT / "data" / "reglementaire_50_codes.json"
OUT_MD = PROJECT_ROOT / "data" / "REGLEMENTAIRE_50_CODES_AUDIT.md"
OUT_HTML = PROJECT_ROOT / "docs" / "reglementaire-minimal.html"
HANDWRITTEN = {
    "code_environnement_minimal": PROJECT_ROOT / "code_environnement_minimal" / "reglementaire_environnement_minimal.json",
    "code_travail_minimal": PROJECT_ROOT / "code_travail_minimal" / "reglementaire_travail_minimal.json",
    "code_urba_construction_minimal": PROJECT_ROOT / "code_urba_construction_minimal" / "reglementaire_urba_minimal.json",
    "code_cgi_minimal": PROJECT_ROOT / "code_cgi_minimal" / "reglementaire_cgi_minimal.json",
}
RREF = re.compile(r"\b(R\.\s?)(\d+)(?![\d-])")
FIELDS = ("titre", "art_leg", "base_ue", "texte", "livre")


def charger_corrections(slug: str) -> dict | None:
    p = CORR_DIR / f"{slug}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def appliquer(articles: list[dict], slug: str, alertes: list[str] | None = None) -> list[dict]:
    """Retourne une copie corrigée et renumérotée de `articles` (numérotation V10.1 en entrée)."""
    corr = charger_corrections(slug)
    if not corr:
        return copy.deepcopy(articles)
    alertes = alertes if alertes is not None else []
    arts = {int(a["num"]): copy.deepcopy(a) for a in articles}
    for m in corr.get("modifs", []):
        n = int(m["num"])
        if n not in arts:
            alertes.append(f"{slug} : modification de R. {n} inexistant")
            continue
        for k in FIELDS:
            if m.get(k):
                arts[n][k] = m[k].strip()
    supprimes = {int(s["num"]) for s in corr.get("suppressions", [])}
    # séquence : anciens articles conservés, ajouts insérés après leur ancre
    seq: list[tuple[str, int | None, dict]] = []
    ajouts = sorted(corr.get("ajouts", []), key=lambda x: int(x.get("apres", 0)))
    for x in [x for x in ajouts if int(x.get("apres", 0)) == 0]:
        seq.append(("new", None, x))
    for n in sorted(arts):
        if n not in supprimes:
            seq.append(("old", n, arts[n]))
        for x in [x for x in ajouts if int(x.get("apres", 0)) == n]:
            seq.append(("new", None, x))
    mapping = {}
    for i, (kind, old, _a) in enumerate(seq, start=1):
        if kind == "old":
            mapping[old] = i

    def remap(t: str) -> str:
        def f(m):
            n = int(m.group(2))
            if n in mapping:
                return f"{m.group(1)}{mapping[n]}"
            if n in supprimes:
                alertes.append(f"{slug} : renvoi à R. {n}, supprimé")
            return m.group(0)
        return RREF.sub(f, t or "")

    out = []
    prev_livre = None
    for i, (kind, old, a) in enumerate(seq, start=1):
        if kind == "old":
            b = a
        else:
            b = {k: (a.get(k) or "").strip() for k in FIELDS}
            b["livre"] = b["livre"] or prev_livre or ""
        b["num"] = i
        b["code_num"] = f"R. {i}"
        b["texte"] = remap(b["texte"])
        b["art_leg"] = re.sub(r"[,;\s]+$", "", b.get("art_leg") or "")
        prev_livre = b.get("livre")
        out.append(b)
    for passe in ("passe2", "passe3"):
        out = appliquer_remplacements(out, slug, alertes, passe)
    out = appliquer_suppressions_tardives(out, slug, alertes)
    # V10.4 : corrections de fond, exprimées dans la numérotation V10.3 (après suppressions)
    out = appliquer_remplacements(out, slug, alertes, "passe4")
    # V10.5 : nombres d'articles abrogés retirés des textes
    out = appliquer_remplacements(out, slug, alertes, "passe5")
    # V10.6 : assistance de l'avocat en garde à vue
    out = appliquer_remplacements(out, slug, alertes, "passe6")
    # V10.7 : préavis minimal
    out = appliquer_remplacements(out, slug, alertes, "passe7")
    # V10.8 : assurance sportive
    return appliquer_remplacements(out, slug, alertes, "passe8")


def appliquer_suppressions_tardives(out: list[dict], slug: str, alertes: list[str]) -> list[dict]:
    """Suppressions décidées après la V10.2 (clé « suppressions » des passes 2 et 3,
    numérotation V10.2), appliquées après tous les remplacements, puis
    renumérotation et mise à jour des renvois « R. N »."""
    sup = set()
    for passe in ("passe2", "passe3"):
        p = CORR_DIR / passe / f"{slug}.json"
        if p.exists():
            sup |= {s["article"] for s in json.loads(p.read_text(encoding="utf-8")).get("suppressions", [])}
    if not sup:
        return out
    nums = {a["code_num"] for a in out}
    for s in sup - nums:
        alertes.append(f"{slug} : suppression de {s} inexistant")
    kept = [a for a in out if a["code_num"] not in sup]
    mapping = {int(a["num"]): i for i, a in enumerate(kept, start=1)}
    gone = {int(re.sub(r"\D", "", s)) for s in sup}

    def f(m):
        n = int(m.group(2))
        if n in gone:
            alertes.append(f"{slug} : renvoi à R. {n}, supprimé")
            return m.group(0)
        return f"{m.group(1)}{mapping.get(n, n)}"

    for i, a in enumerate(kept, start=1):
        a["texte"] = RREF.sub(f, a["texte"])
        a["num"], a["code_num"] = i, f"R. {i}"
    return kept


def appliquer_remplacements(out: list[dict], slug: str, alertes: list[str], passe: str) -> list[dict]:
    """Passes 2 (après relecture de la V10.2) et 3 (arbitrages) : remplacements
    ciblés, exprimés dans la numérotation V10.2. Chaque « ancien » doit figurer
    une seule fois dans le champ visé, sinon alerte."""
    p = CORR_DIR / passe / f"{slug}.json"
    if not p.exists():
        return out
    corr = json.loads(p.read_text(encoding="utf-8"))
    by = {a["code_num"]: a for a in out}
    for r in corr.get("remplacements", []):
        a = by.get(r["article"])
        champ = r.get("champ", "texte")
        if a is None:
            alertes.append(f"{slug} : {passe}, {r['article']} inexistant")
            continue
        n = (a.get(champ) or "").count(r["ancien"])
        if n != 1:
            alertes.append(f"{slug} : {passe}, {r['article']} {champ} : « {r['ancien'][:60]} » trouvé {n} fois")
            continue
        a[champ] = a[champ].replace(r["ancien"], r["nouveau"])
        a[champ] = re.sub(r"\s{2,}", " ", a[champ]).replace(" .", ".").replace(" ,", ",").strip()
    return out


def main() -> int:
    base = json.loads(BASE_JSON.read_text(encoding="utf-8"))
    alertes: list[str] = []
    codes = []
    stats = {"modifies": 0, "ajoutes": 0, "supprimes": 0, "codes_corriges": 0}
    complement = json.loads(COMPLEMENT.read_text(encoding="utf-8"))["reglementaire_par_code_minimal"]
    for c in base["codes"]:
        slug = c["slug"]
        corr = charger_corrections(slug)
        c2 = dict(c)
        c2["old_rda"] = c["old_rda"] + complement.get(slug, 0)
        if slug in HANDWRITTEN:
            hw = json.loads(HANDWRITTEN[slug].read_text(encoding="utf-8"))
            c2["articles"] = hw["articles"]
            if corr and len(hw["articles"]) == len(c["articles"]) and all(
                    a["texte"] == b["texte"] for a, b in zip(hw["articles"], c["articles"])) and corr.get("modifs"):
                alertes.append(f"{slug} : JSON compilé non corrigé — relancer scripts/compile_reglementaire_*.py")
        else:
            c2["articles"] = appliquer(c["articles"], slug, alertes)
        if corr:
            stats["codes_corriges"] += 1
            stats["modifies"] += len(corr.get("modifs", []))
            stats["ajoutes"] += len(corr.get("ajouts", []))
            stats["supprimes"] += len(corr.get("suppressions", []))
            c2["source_mode"] = c["source_mode"].split(" · ")[0] + " · mis en cohérence L/R (V10.8)"
        codes.append(c2)

    sys.path.insert(0, str(PROJECT_ROOT))
    from scripts.generate_reglementaire_all50 import build_unified_html  # noqa: E402

    gen_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    tot_old = sum(c["old_rda"] for c in codes)
    tot_new = sum(len(c["articles"]) for c in codes)
    tot_words = sum(sum(len(a["texte"].split()) for a in c["articles"]) for c in codes)
    tot_red = round(100.0 * (1.0 - tot_new / max(1, tot_old)), 2)
    html_str = build_unified_html(codes, gen_at)
    pii = [w for w in MOTS if w in html_str.lower()]
    OUT_HTML.write_text(html_str, encoding="utf-8")
    data = dict(base)
    data.update({"generated_at": gen_at, "old_rda_total": tot_old, "new_r_total": tot_new, "reduction_pct": tot_red, "words_total": tot_words,
                 "zero_pii": not pii, "coherence_lr_v10_2": stats, "codes": codes})
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [
        "# Partie réglementaire minimale — 50 / 50 Codes de France (V10.8 — Mise en cohérence avec la partie législative, arbitrages et revue d'ensemble)\n",
        f"- **Date** : {gen_at} · **Couverture** : **50 / 50 codes** · **Mise en cohérence L/R** : "
        f"{stats['codes_corriges']} codes corrigés, {stats['modifies']} articles modifiés, {stats['ajoutes']} ajoutés, "
        f"{stats['supprimes']} supprimés (sources : `data/corrections_reglementaire/`)",
        f"- **Réduction globale** : **`{tot_old:,}` articles R/D/A (+ Annexes CGI) → `{tot_new:,}` articles R. "
        f"(`-{tot_red} %`)** · `{tot_words:,}` mots · `{'ZERO_PII_OK' if not pii else pii}`\n",
        "| Code | Anciens R/D/A | Nouveaux R. | Réduction | Mode |",
        "|---|---:|---:|---:|---|",
    ]
    for c in codes:
        r = round(100.0 * (1.0 - len(c["articles"]) / max(1, c["old_rda"])), 1) if c["old_rda"] > 0 else 0.0
        md.append(f"| **{c['title'].replace('Partie réglementaire minimale — ', '')}** | {c['old_rda']:,} | "
                  f"{len(c['articles'])} | -{r} % | {c['source_mode']} |")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"V10.8 : {stats} | {tot_new} articles R. | {tot_words:,} mots | {'ZERO_PII_OK' if not pii else pii}")
    for a in alertes:
        print("ALERTE :", a)
    return 1 if (pii or alertes) else 0


if __name__ == "__main__":
    raise SystemExit(main())
