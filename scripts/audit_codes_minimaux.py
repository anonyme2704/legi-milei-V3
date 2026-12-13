#!/usr/bin/env python3
"""
Étude de faisabilité « Codes minimaux » : peut-on refaire, pour d'autres codes, l'exercice du
Code du travail minimal (plancher UE + Constitution, liberté maximale pour le reste) ?

Phase 1 — profil des 68 codes LEGI en vigueur (100 % local, 0 €) :
  - volume (articles, mots, part législative / réglementaire) ;
  - contraintes IG2 (obligations, interdictions, autorisations préalables) et part pesant sur les
    personnes privées (db/legi_ig2_regdata.json) ;
  - actes de l'Union en vigueur cités (directives / règlements), via les métadonnées CELLAR ;
  - défauts du linter, résultats de la classification V3 lorsqu'elle existe ;
  - famille juridique et facteur d'adéquation de la méthode (jugement documenté ci-dessous).
Calibration : la méthode par citations est comparée au socle UE réellement établi pour le Code du
travail (code_travail_minimal/exigences_ue.py).

Phase 2 (--phase2) — pour les codes retenus, télécharge les directives citées en vigueur depuis
CELLAR et mesure la taille du « plancher UE » : articles imposant une obligation aux États membres
et articles leur ouvrant une faculté (souplesse).
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import html
import json
import math
from pathlib import Path
import re
import sys
import time
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from pipeline.codes import CODES

VIGUEUR_CACHE = PROJECT_ROOT / "db" / "legi_vigueur_cache.json"
IG2 = PROJECT_ROOT / "db" / "legi_ig2_regdata.json"
LINTER = PROJECT_ROOT / "data" / "linter_faults.csv"
STATS_V3 = PROJECT_ROOT / "data" / "stats_v2.json"
SURTRANS = PROJECT_ROOT / "data" / "eu_surtransposition_audit.json"
CELEX_META = PROJECT_ROOT / "extracted" / "opendata" / "eu_cellar" / "celex_metadata_cache.json"
EU_TEXT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_directives_codes"
OUT_DIR = PROJECT_ROOT / "codes_minimaux"
OUT_PROFILE = OUT_DIR / "profil_68_codes.json"
OUT_FLOOR = OUT_DIR / "plancher_ue_codes_retenus.json"
UA = "codes-minimaux-faisabilite/1.0"

_EU_ACT_RE = re.compile(
    r"(r[eè]glement|directive)\s*(?:d[ée]l[ée]gu[ée]e?\s*|d'ex[ée]cution\s*)?(?:\([^)]+\)\s*)?(?:n[°o]\s*)?(\d{2,4})/(\d{1,5})(?:/(?:ue|ce|cee|euratom))?",
    re.I,
)

# Famille juridique et adéquation de la méthode « plancher UE + Constitution, liberté maximale ».
#   MARCHE   : règles imposées aux acteurs économiques privés, fort encadrement par des directives (1.0)
#   FISCAL   : socle UE limité (TVA, accises, coopération), art. 13 et 34 de la Constitution (0.6)
#   SOCIAL   : protection sociale et santé, Préambule de 1946 al. 10 et 11, compétence nationale (0.5)
#   ADMIN    : règles adressées aux administrations (organisation, domaine, statuts) (0.3)
#   REGALIEN : justice, procédure, pénal, ordre public, défense : garanties des libertés (0.1)
FAMILLES = {
    "MARCHE": ["code_commerce", "code_consommation", "code_monetaire", "code_assurances", "code_energie", "code_postes",
               "code_propriete_intel", "code_environnement", "code_transports", "code_aviation_civile", "code_rural",
               "code_forestier_nouveau", "code_minier_nouveau", "code_construction", "code_urbanisme",
               "code_commande_publique", "code_tourisme", "code_artisanat", "code_cinema", "code_sport",
               "code_deontologie_archi", "code_mutualite", "code_route"],
    "FISCAL": ["code_impots", "cgi_annexe_1", "cgi_annexe_2", "cgi_annexe_3", "cgi_annexe_4", "livre_proc_fiscales",
               "code_impositions_biens_services", "code_douanes", "code_douanes_mayotte"],
    "SOCIAL": ["code_travail", "code_secu_sociale", "code_action_sociale", "code_sante_publique"],
    "ADMIN": ["code_cgct", "code_fonction_publique", "code_education", "code_recherche", "code_crpa", "code_cgppp",
              "code_expropriation", "code_patrimoine", "code_voirie_routiere", "code_domaine_fluvial",
              "code_domaine_mayotte", "code_communes_nc", "code_instruments_mon", "code_legion_honneur",
              "code_service_national", "code_pensions_civ_mil", "code_pensions_marins", "code_pensions_mil_inv",
              "code_juridictions_fin"],
    "REGALIEN": ["code_civil", "code_penal", "code_proc_pen", "code_proc_civ", "code_proc_civ_exec", "code_justice_admin",
                 "code_org_judiciaire", "code_penitentiaire", "code_justice_pen_mineurs", "code_justice_militaire",
                 "code_marine_marchande", "code_defense", "code_securite_interieure", "code_ceseda", "code_electoral"],
}
FIT = {"MARCHE": 1.0, "FISCAL": 0.6, "SOCIAL": 0.5, "ADMIN": 0.3, "REGALIEN": 0.1}
FAMILLE_OF = {slug: fam for fam, slugs in FAMILLES.items() for slug in slugs}


def _to_celex(kind: str, a: str, b: str) -> str | None:
    k = "R" if kind.lower().startswith("r") else "L"
    x, y = int(a), int(b)
    if 1958 <= x <= 2026:
        yr, num = x, y
    elif 1958 <= y <= 2026:
        yr, num = y, x
    elif 58 <= x <= 99:
        yr, num = 1900 + x, y
    elif 58 <= y <= 99:
        yr, num = 1900 + y, x
    else:
        return None
    return f"3{yr}{k}{num:04d}" if 1 <= num <= 9999 else None


def _nature(num: str) -> str:
    n = (num or "").upper().lstrip("*")
    if n.startswith("LO"):
        return "L"
    for p in ("L", "R", "D", "A"):
        if n.startswith(p):
            return p
    return "AUTRE"


NIM_FILE = PROJECT_ROOT / "extracted" / "opendata" / "eu_cellar" / "nim_france.json"
REPERTOIRE_FILE = PROJECT_ROOT / "extracted" / "opendata" / "eu_cellar" / "directives_en_vigueur_repertoire.json"

# Sous-chapitres du répertoire de la législation de l'Union en vigueur rattachés à chaque code
# (indicateur du volume de directives du domaine ; un même sous-chapitre peut concerner plusieurs codes).
REPERTOIRE_CODES = {
    "code_rural": ["0305", "0307", "0320", "0330", "0350", "0360", "1540"],
    "code_environnement": ["1510", "1410"],
    "code_consommation": ["1520"],
    "code_sante_publique": ["1530"],
    "code_travail": ["0520", "1507"],
    "code_monetaire": ["0610", "0620", "1030", "1040", "1340"],
    "code_assurances": ["0620"],
    "code_commerce": ["1710", "1730", "0810", "0820", "1701"],
    "code_propriete_intel": ["1720", "1640"],
    "code_transports": ["0705", "0707", "0710", "0720", "0730", "0740"],
    "code_aviation_civile": ["0740"],
    "code_route": ["0720"],
    "code_energie": ["1210", "1230", "1250", "1260"],
    "code_postes": ["1320", "0850"],
    "code_commande_publique": ["0630"],
    "code_impots": ["0910", "0920", "0930", "0950"],
    "code_impositions_biens_services": ["0930"],
    "code_douanes": ["0210", "0230", "0240", "0250"],
    "code_ceseda": ["1910", "0510"],
    "code_penal": ["1930", "1901"],
    "code_proc_pen": ["1930", "1901"],
    "code_proc_civ": ["1920", "1940"],
    "code_electoral": ["2020"],
    "code_cinema": ["1630"],
    "code_patrimoine": ["1640"],
    "code_defense": ["18"],
    "code_crpa": ["1360"],
}

_NIM_CODE_ALIASES = [
    (r"code general des impots,? annexe (?:1|i)\b", "cgi_annexe_1"), (r"code general des impots,? annexe (?:2|ii)\b", "cgi_annexe_2"),
    (r"code general des impots,? annexe (?:3|iii)\b", "cgi_annexe_3"), (r"code general des impots,? annexe (?:4|iv)\b", "cgi_annexe_4"),
    (r"code general des impots|\bcgi\b", "code_impots"), (r"code rural", "code_rural"), (r"code forestier", "code_forestier_nouveau"),
    (r"code minier", "code_minier_nouveau"), (r"code des postes et (?:des )?(?:telecommunications|communications electroniques)", "code_postes"),
    (r"code de l'entree et du sejour", "code_ceseda"), (r"code general de la fonction publique|\bcgfp\b|code de la fonction publique", "code_fonction_publique"),
    (r"code des douanes de mayotte", "code_douanes_mayotte"), (r"code des douanes", "code_douanes"),
    (r"code des relations entre le public et l'administration", "code_crpa"), (r"code de la justice penale des mineurs", "code_justice_pen_mineurs"),
    (r"code de justice militaire", "code_justice_militaire"), (r"code de procedure civile", "code_proc_civ"),
    (r"code des procedures civiles d'execution", "code_proc_civ_exec"), (r"code de procedure penale", "code_proc_pen"),
]


def _strip(s: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn").replace("’", "'")


def nim_code_map(dominance: float = 0.0) -> dict[str, set[str]]:
    """slug -> directives (CELEX) dont une mesure française déclarée nomme ce code.

    Avec `dominance` > 0, une directive n'est rattachée qu'aux codes qui la portent principalement :
    code le plus cité parmi ses mesures françaises, ou part au moins égale au seuil. Cela écarte le bruit
    des ordonnances « multi-codes »."""
    nims = json.loads(NIM_FILE.read_text(encoding="utf-8"))["nims"]
    pats = [(re.compile(p), s) for p, s in _NIM_CODE_ALIASES]
    titled = sorted(((_strip(v["titre"]).replace(" (nouveau)", ""), k) for k, v in CODES.items()), key=lambda x: -len(x[0]))
    pats += [(re.compile(re.escape(t)), s) for t, s in titled if s not in {x for _, x in _NIM_CODE_ALIASES}]
    per: dict[str, Counter] = defaultdict(Counter)
    for n in nims:
        t = _strip(n["titre"])
        if "code" not in t and "cgi" not in t and "cgfp" not in t:
            continue
        for slug in {s for rx, s in pats if rx.search(t)}:
            per[n["celex"]][slug] += 1
    out: dict[str, set[str]] = defaultdict(set)
    for cx, cnt in per.items():
        tot, top = sum(cnt.values()), cnt.most_common(1)[0][1]
        for slug, k in cnt.items():
            if dominance <= 0 or k == top or k / tot >= dominance:
                out[slug].add(cx)
    return out


def phase1() -> dict:
    t0 = time.time()
    meta = json.loads(CELEX_META.read_text(encoding="utf-8"))
    print(f"[1/4] Chargement du cache LEGI en vigueur ({VIGUEUR_CACHE.stat().st_size / 1e6:.0f} Mo)…", flush=True)
    arts = json.loads(VIGUEUR_CACHE.read_text(encoding="utf-8"))

    prof: dict[str, dict] = defaultdict(lambda: {"articles": 0, "words": 0, "nature": Counter(), "eu_articles": 0,
                                                 "dir_cites": Counter(), "reg_cites": Counter(), "dead_eu": 0,
                                                 "transpos_mentions": 0})
    for a in arts:
        slug = a.get("code_slug") or ""
        txt = a.get("text") or ""
        if not slug:
            continue
        p = prof[slug]
        p["articles"] += 1
        p["words"] += len(txt.split())
        p["nature"][_nature(a.get("num", ""))] += 1
        low = txt.lower()
        if "transpos" in low:
            p["transpos_mentions"] += 1
        if "directive" not in low and "glement" not in low:
            continue
        has_eu = False
        for m in _EU_ACT_RE.finditer(txt):
            cx = _to_celex(m.group(1), m.group(2), m.group(3))
            cm = meta.get(cx or "")
            if not cm or cm.get("in_force") is None:
                continue
            has_eu = True
            if cm.get("in_force") is False:
                p["dead_eu"] += 1
                continue
            (p["dir_cites"] if cx[5] == "L" else p["reg_cites"])[cx] += 1
        if has_eu:
            p["eu_articles"] += 1
    del arts
    print(f"      {len(prof)} codes profilés en {time.time() - t0:.0f} s", flush=True)

    ig2 = {r["code_slug"]: r for r in json.loads(IG2.read_text(encoding="utf-8"))["by_code"]}
    lint = Counter()
    with LINTER.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            lint[row["slug"]] += 1
    v3 = {c["code_slug"]: c for c in json.loads(STATS_V3.read_text(encoding="utf-8"))["codes"]}
    st = json.loads(SURTRANS.read_text(encoding="utf-8"))

    nimmap = nim_code_map()
    nimdom = nim_code_map(dominance=1 / 3)
    nim_dirs = json.loads(NIM_FILE.read_text(encoding="utf-8"))["directives"]
    rep = json.loads(REPERTOIRE_FILE.read_text(encoding="utf-8"))
    in_force = set(rep) | {c for c, v in nim_dirs.items() if v.get("in_force")}

    def _domain(slug: str) -> set[str]:
        prefs = REPERTOIRE_CODES.get(slug, [])
        return {c for c, codes in rep.items() if any(x.startswith(pf) for x in codes for pf in prefs)}

    rows = []
    for slug, p in prof.items():
        g = ig2.get(slug, {})
        fam = FAMILLE_OF.get(slug, "ADMIN")
        restr = g.get("restrictions_total", 0)
        priv = g.get("private_burden_pct", 0.0)
        private_restr = restr * priv / 100.0
        rows.append({
            "code_slug": slug,
            "titre": CODES.get(slug, {}).get("titre", slug),
            "famille": fam,
            "adequation_methode": FIT[fam],
            "articles": p["articles"],
            "mots": p["words"],
            "articles_par_nature": dict(p["nature"]),
            "part_legislative_pct": round(100 * p["nature"]["L"] / max(1, p["articles"]), 1),
            "restrictions_ig2": restr,
            "autorisations_prealables": g.get("prior_auth", 0),
            "part_charge_privee_pct": priv,
            "restrictions_charge_privee": round(private_restr),
            "articles_citant_ue": p["eu_articles"],
            "directives_en_vigueur_citees": len(p["dir_cites"]),
            "reglements_en_vigueur_cites": len(p["reg_cites"]),
            "top_directives": [c for c, _ in p["dir_cites"].most_common(25)],
            "toutes_directives": sorted(p["dir_cites"]),
            "top_reglements": [c for c, _ in p["reg_cites"].most_common(10)],
            "directives_nim_en_vigueur": len({c for c in nimmap.get(slug, set()) if c in in_force}),
            "directives_sures": sorted(({c for c in nimmap.get(slug, set()) if c in in_force} | set(p["dir_cites"]))),
            "directives_domaine_repertoire": len(_domain(slug)),
            # Noyau : transposition principalement portée par ce code, ou citation d'une directive de son domaine
            "directives_noyau": sorted({c for c in nimdom.get(slug, set()) if c in in_force}
                                       | ({c for c in p["dir_cites"] if c in _domain(slug)} if slug in REPERTOIRE_CODES else set(p["dir_cites"]))),
            "renvois_ue_abroges": p["dead_eu"],
            "mentions_transposition": p["transpos_mentions"],
            "defauts_linter": lint.get(slug, 0),
            "v3": ({k: v3[slug][k] for k in ("sections", "pct_indispensable", "pct_facultatif", "pct_a_supprimer", "pct_loi_requise")} if slug in v3 else None),
            "surtransposition_cat_a_b_c": [st["cat_a_by_code"].get(slug, 0), st["cat_b_by_code"].get(slug, 0), st["cat_c_by_code"].get(slug, 0)],
        })

    # Score de priorité = poids des contraintes privées (échelle log) × adéquation de la méthode
    mx = max(math.log1p(r["restrictions_charge_privee"]) for r in rows) or 1
    for r in rows:
        r["score_gain"] = round(100 * math.log1p(r["restrictions_charge_privee"]) / mx, 1)
        r["score_priorite"] = round(r["score_gain"] * r["adequation_methode"], 1)
    rows.sort(key=lambda r: -r["score_priorite"])
    for i, r in enumerate(rows, 1):
        r["rang"] = i

    # Calibration : directives citées par le Code du travail vs socle UE établi à la main (V2.0)
    from code_travail_minimal.exigences_ue import EXIGENCES, SOUPLESSES
    socle = {c for _, c, *_ in EXIGENCES + SOUPLESSES if c and c[5] == "L"}
    trav = next(r for r in rows if r["code_slug"] == "code_travail")
    cites = set(trav["toutes_directives"])
    sures = set(trav["directives_sures"])
    calib = {
        "socle_ue_travail_directives": len(socle),
        "dont_citees_dans_le_code_actuel": len(socle & cites),
        "rappel_pct": round(100 * len(socle & cites) / max(1, len(socle)), 1),
        "directives_du_socle_non_citees": sorted(socle - cites),
        "directives_citees_hors_socle": len(cites - socle),
        "avec_nim_dont_citees": len(socle & sures),
        "rappel_nim_plus_citations_pct": round(100 * len(socle & sures) / max(1, len(socle)), 1),
        "directives_sures_travail": len(sures),
        "directives_domaine_0520_travail": trav["directives_domaine_repertoire"],
        "noyau_travail": len(trav["directives_noyau"]),
        "noyau_travail_dans_socle": len(socle & set(trav["directives_noyau"])),
    }
    out = {"generated_at": time.strftime("%Y-%m-%d %H:%M:%S"), "codes": rows, "calibration_code_travail": calib,
           "familles": FAMILLES, "adequation": FIT}
    OUT_DIR.mkdir(exist_ok=True)
    OUT_PROFILE.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


# ---------------------------------------------------------------------------------------------
# Phase 2 — taille du plancher UE des codes retenus
_OBLIG_RE = re.compile(r"\bles\s+[ée]tats\s+membres\s+(?:veillent|prennent|imposent|exigent|assurent|garantissent|d[ée]terminent|d[ée]signent|fixent|[ée]tablissent|pr[ée]voient\s+que|interdisent|mettent\s+en\s+place|font\s+en\s+sorte)\b", re.I)
_OPT_RE = re.compile(r"\bles\s+[ée]tats\s+membres\s+peuvent\b|\bun\s+[ée]tat\s+membre\s+peut\b|\bpar\s+d[ée]rogation\b|\bpeuvent\s+d[ée]roger\b", re.I)
_FINAL_RE = re.compile(
    r"^\W*(?:Objet|Transposition|Entr[ée]e en vigueur|Destinataires|Abrogation|R[ée]examen|Rapports?|[ÉE]valuation|Comit[ée]|"
    r"Proc[ée]dure de comit[ée]|Exercice de la d[ée]l[ée]gation|Actes? d[ée]l[ée]gu[ée]s?|Actes? d'ex[ée]cution|Modifications? (?:de|du|des)|"
    r"Coop[ée]ration (?:administrative|entre)|Statistiques|Suivi|Clause de r[ée]examen|Mise en application|Dispositions? finales?)",
    re.I,
)
_SME_RE = re.compile(r"\b(?:petites?\s+et\s+moyennes\s+entreprises|PME|microentreprises?|micro-entreprises?)\b", re.I)


def _fetch(celex: str) -> Path | None:
    EU_TEXT_DIR.mkdir(parents=True, exist_ok=True)
    p = EU_TEXT_DIR / f"{celex}.xhtml"
    if p.exists() and p.stat().st_size > 1500:
        return p
    for d in (PROJECT_ROOT / "extracted" / "opendata" / "eu_social_directives", PROJECT_ROOT / "extracted" / "opendata" / "eu_cellar"):
        hit = next(iter(d.glob(f"{celex}_*.xhtml")), None)
        if hit and hit.stat().st_size > 1500:
            p.write_bytes(hit.read_bytes())
            return p
    url = f"https://publications.europa.eu/resource/celex/{urllib.parse.quote(celex)}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/xhtml+xml, text/html;q=0.9", "Accept-Language": "fr"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
    except Exception as exc:  # noqa: BLE001
        print(f"      [ERR] {celex}: {exc}", flush=True)
        return None
    if len(body) < 1500:
        return None
    p.write_bytes(body)
    return p


def _articles(text: str) -> list[str]:
    parts = re.split(r"\bArticle\s+(?:premier|\d+(?:\s*(?:bis|ter|quater|[a-z]))?)\s", text)
    return [x for x in parts[1:] if len(x) > 40]


def phase2(slugs: list[str]) -> dict:
    prof = {r["code_slug"]: r for r in json.loads(OUT_PROFILE.read_text(encoding="utf-8"))["codes"]}
    # Étalon : socle UE du Code du travail établi à la main pour le Code du travail minimal V2.0
    from code_travail_minimal.exigences_ue import EXIGENCES, SOUPLESSES
    prof["code_travail_socle_etabli"] = {"titre": "Code du travail — socle UE établi (V2.0)",
                                         "directives_noyau": sorted({c for _, c, *_ in EXIGENCES + SOUPLESSES if c and c[5] == "L"})}
    if "code_travail" in slugs and "code_travail_socle_etabli" not in slugs:
        slugs = slugs + ["code_travail_socle_etabli"]
    out = {}
    for slug in slugs:
        r = prof[slug]
        liste = r["directives_noyau"]
        print(f"[phase 2] {r['titre']} : {len(liste)} directives en vigueur (noyau : transposition principale ou citation du domaine)", flush=True)
        acts = []
        for cx in liste:
            p = _fetch(cx)
            if not p:
                acts.append({"celex": cx, "telecharge": False})
                continue
            raw = p.read_text(encoding="utf-8", errors="replace")
            t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw))).replace("’", "'")
            arts = _articles(t)
            oblig = sum(1 for a in arts if _OBLIG_RE.search(a))
            normatifs = sum(1 for a in arts if not _FINAL_RE.match(a[:80]))
            opt = sum(1 for a in arts if _OPT_RE.search(a))
            sme = sum(1 for a in arts if _SME_RE.search(a))
            acts.append({"celex": cx, "telecharge": True, "articles": len(arts), "articles_obligations_etats": oblig, "articles_normatifs": normatifs,
                         "articles_facultes_etats": opt, "articles_pme": sme, "mots": len(t.split())})
        ok = [a for a in acts if a.get("telecharge")]
        out[slug] = {
            "titre": r["titre"],
            "directives_citees": len(acts),
            "directives_lues": len(ok),
            "articles_obligations_etats": sum(a["articles_obligations_etats"] for a in ok),
            "articles_normatifs": sum(a["articles_normatifs"] for a in ok),
            "articles_facultes_etats": sum(a["articles_facultes_etats"] for a in ok),
            "articles_pme": sum(a["articles_pme"] for a in ok),
            "mots_directives": sum(a["mots"] for a in ok),
            "actes": sorted(ok, key=lambda a: -a["articles_normatifs"]),
            "echecs": [a["celex"] for a in acts if not a.get("telecharge")],
        }
    # Étalon : Code du travail (socle établi à la main)
    OUT_FLOOR.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase2", nargs="*", help="slugs des codes pour la phase 2")
    args = ap.parse_args()
    if args.phase2 is not None:
        res = phase2(args.phase2)
        for slug, v in res.items():
            print(f"  {v['titre'][:45]:45s} directives {v['directives_lues']:3d}/{v['directives_citees']:3d} | "
                  f"art. normatifs {v['articles_normatifs']:5d} | obligations {v['articles_obligations_etats']:5d} | facultés {v['articles_facultes_etats']:5d} | PME {v['articles_pme']:3d}")
        return 0
    out = phase1()
    print("\nRang | Code | Famille | Articles | Restr. privées | Autor. | Dir. citées | Dir. NIM | Dir. sûres | Dir. domaine | Score")
    for r in out["codes"][:40]:
        print(f"{r['rang']:3d} | {r['titre'][:44]:44s} | {r['famille']:8s} | {r['articles']:6d} | {r['restrictions_charge_privee']:5d} | {r['autorisations_prealables']:4d} | "
              f"{r['directives_en_vigueur_citees']:3d} | {r['directives_nim_en_vigueur']:3d} | {len(r['directives_sures']):3d} | {r['directives_domaine_repertoire']:3d} | {r['score_priorite']:5.1f}")
    print("\nCalibration Code du travail :", json.dumps(out["calibration_code_travail"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
