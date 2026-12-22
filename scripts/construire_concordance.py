# -*- coding: utf-8 -*-
"""Tables de concordance des 50 codes minimaux, dans les deux sens.

Source : data/concordance/<slug>.jsonl (un objet par ligne : article nouveau -> anciens articles, ou bloc ancien -> sort).
Contrôle : chaque borne existe dans LEGI (db/legi_articles_index.json, complété par data/legi_articles_complement.json), chaque article nouveau a sa ligne, chaque article
de l'ancienne partie législative a un sort. Le contrôle porte sur l'existence et l'exhaustivité ; le rapprochement de fond
a été fait à la lecture des textes et reste à relire par un juriste.

Sorties : data/concordance_50_codes.json, data/TABLES_CONCORDANCE_50_CODES.md, docs/concordance-50-codes.html,
docs/concordance-anciens-articles.csv (un ancien article de loi par ligne).
Usage : python -X utf8 scripts/construire_concordance.py [--controle]
"""
from __future__ import annotations

import bisect
import collections
import csv
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from pipeline import codes as _codes  # noqa: E402
from scripts.verify_concordance_legi import SLUG_TO_LEGI  # noqa: E402

VERSION = "V10.8"
STATUTS = {"REPRIS": "Repris", "SIMPLIFIE": "Simplifié ou modifié", "FUSIONNE": "Fusionné", "NOUVEAU": "Nouveau"}
SORTS = {"ABROGE": "Abrogé", "MAINTENU": "Maintenu en vigueur", "RENVOI_AUTRE_CODE": "Réglé par un autre code minimal",
         "TRANSFERE_DECRET": "Réglé par décret"}
SANS_LOI = {"code_proc_civ", "code_deontologie_archi", "cgi_annexe_1", "cgi_annexe_2", "cgi_annexe_3", "cgi_annexe_4"}
_LAT = {x: i for i, x in enumerate(
    "BIS TER QUATER QUINQUIES SEXIES SEPTIES OCTIES NONIES DECIES UNDECIES DUODECIES TERDECIES QUATERDECIES QUINDECIES "
    "SEXDECIES SEPTDECIES OCTODECIES NOVODECIES VICIES".split(), 2)}
_RX = re.compile(r"\d+|" + "|".join(sorted(_LAT, key=len, reverse=True)) + "|[A-Z]")


def cle(n: str) -> tuple:
    """Ordre des numéros d'articles (L et LO ensemble, R et D ensemble)."""
    m = re.match(r"^(LO|L|R|D|A)(?=\d)", n)
    p = m.group(1) if m else ""
    return {"LO": "L", "D": "R"}.get(p, p), tuple(
        (1, int(t)) if t.isdigit() else (2, _LAT[t]) if t in _LAT else (0, ord(t)) for t in _RX.findall(n[len(p):]))


def lisible(n: str) -> str:
    m = re.match(r"^(LO|L|R|D|A)(?=\d)", n)
    p = m.group(1) if m else ""
    r = re.sub(r"(" + "|".join(sorted(_LAT, key=len, reverse=True)) + r")", lambda x: " " + x.group(1).lower() + " ", n[len(p):])
    r = re.sub(r"(?<=\d)([A-Z])", r" \1", r)
    return (p + ". " if p else "") + re.sub(r"\s+", " ", r).strip()


class Legi:
    def __init__(self) -> None:
        idx = json.loads((ROOT / "db/legi_articles_index.json").read_text(encoding="utf-8"))["by_code"]
        comp = json.loads((ROOT / "data/legi_articles_complement.json").read_text(encoding="utf-8"))["par_code"]
        self.arts, self.pos, self.cles = {}, {}, {}
        for c in sorted(set(idx) | set(comp)):
            a = sorted({re.sub(r"[\s.*]", "", n).upper() for n in [*idx.get(c, {}), *comp.get(c, {})]}, key=cle)
            a = [n for n in a if re.match(r"^(LO|L|R|D|A)?\d", n)]
            self.arts[c], self.pos[c], self.cles[c] = a, {n: i for i, n in enumerate(a)}, [cle(n) for n in a]

    def loi(self, c: str, n: str) -> bool:
        return c not in SANS_LOI and cle(n)[0] in ("L", "")

    def plage(self, s: str) -> tuple[str, int, int]:
        m = re.fullmatch(r"(\w+):([^.\s]+)(?:\.\.(\S+))?", s.strip())
        if not m or m[1] not in self.arts:
            raise ValueError(f"plage illisible : {s}")
        c, a, b = m[1], m[2], m[3] or m[2]
        for x in (a, b):
            if x not in self.pos[c]:
                i = bisect.bisect(self.cles[c], cle(x))
                raise ValueError(f"{c}:{x} n'existe pas (voisins : {', '.join(self.arts[c][max(0, i - 2):i + 2])})")
        i, j = self.pos[c][a], self.pos[c][b]
        if j < i or cle(a)[0] != cle(b)[0]:
            raise ValueError(f"plage incohérente : {s}")
        return c, i, j


def main() -> int:
    legi, err = Legi(), []
    noms = {c: _codes.CODES[c]["titre"] for c in legi.arts}
    regl = {c["slug"]: len(c["articles"]) for c in json.loads((ROOT / "data/reglementaire_50_codes.json").read_text(encoding="utf-8"))["codes"]}
    out = []
    for f in sorted(ROOT.glob("code_*_minimal/code_*_minimal.json")):
        slug, d = f.stem, json.loads(f.read_text(encoding="utf-8"))
        titres = {a["num"]: a["titre"] for a in d["articles"]}
        rows, blocs, vus = {}, [], collections.defaultdict(set)
        src = ROOT / "data/concordance" / f"{slug}.jsonl"
        for i, l in enumerate(src.read_text(encoding="utf-8").splitlines(), 1):
            if not l.strip():
                continue
            r = json.loads(l)
            pl = []
            for s in r.get("anciens", r.get("bloc", [])):
                try:
                    c, a, b = legi.plage(s)
                    pl.append([c, a, b])
                    vus[c].update(range(a, b + 1))
                except ValueError as e:
                    err.append(f"{slug} ligne {i} : {e}")
            if "art" in r:
                if r["art"] not in titres or r["art"] in rows or r["statut"] not in STATUTS or (r["statut"] == "NOUVEAU") != (not pl):
                    err.append(f"{slug} : ligne de l'article {r['art']} incohérente")
                rows[r["art"]] = {"num": r["art"], "titre": titres.get(r["art"], ""), "anciens": pl, "statut": r["statut"], "obs": r["obs"]}
            else:
                if r["sort"] not in SORTS:
                    err.append(f"{slug} ligne {i} : sort {r['sort']}")
                blocs.append({"anciens": pl, "theme": r["theme"], "sort": r["sort"], "obs": r["obs"]})
        err += [f"{slug} : article {n} sans ligne" for n in titres if n not in rows]
        for c in SLUG_TO_LEGI[slug]:
            m = [n for i, n in enumerate(legi.arts[c]) if legi.loi(c, n) and i not in vus[c]]
            if m:
                err.append(f"{slug} : {len(m)} anciens articles de loi sans sort dans {c} ({m[0]}…)")
        out.append({"slug": slug, "titre": re.sub(r"\s*\([^()]*\d+ articles?\)|\s*\(V[\d.]+\)", "", d["title"]), "anciens_codes": SLUG_TO_LEGI[slug],
                    "nb_r": regl[slug], "articles": [rows[n] for n in sorted(rows)], "blocs": blocs})
    if err:
        print(f"{len(err)} erreurs", *err[:40], sep="\n  ")
        return 1

    # sens inverse : ancien article -> nouveaux articles, à défaut bloc
    par, parb = collections.defaultdict(list), collections.defaultdict(list)
    for k, c in enumerate(out):
        for r in c["articles"]:
            for o, a, b in r["anciens"]:
                for i in range(a, b + 1):
                    par[o, i].append((k, r))
        for r in c["blocs"]:
            for o, a, b in r["anciens"]:
                for i in range(a, b + 1):
                    parb[o, i].append((k, r))
    st, n_csv = collections.Counter(), 0
    with open(ROOT / "docs/concordance-anciens-articles.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["Ancien code", "Ancien article", "Sort", "Code minimal", "Article nouveau", "Intitulé ou thème"])
        for o, arts in legi.arts.items():
            for i, n in enumerate(arts):
                if par[o, i]:
                    for k, r in par[o, i]:
                        w.writerow([noms[o], lisible(n), STATUTS[r["statut"]], out[k]["titre"], r["num"], r["titre"]])
                        n_csv += 1
                    st["repris"] += legi.loi(o, n)
                elif parb[o, i]:
                    for k, r in parb[o, i][:1]:
                        w.writerow([noms[o], lisible(n), SORTS[r["sort"]], out[k]["titre"], "", r["theme"]])
                        n_csv += 1
                    st[parb[o, i][0][1]["sort"]] += legi.loi(o, n)

    def txt(p):
        o, a, b = p
        x = lisible(legi.arts[o][a])
        return x if a == b else f"{x} à {lisible(legi.arts[o][b])}"

    def anc(pl, prim):
        g = collections.OrderedDict()
        for p in pl:
            g.setdefault(p[0], []).append(txt(p))
        return " ; ".join(", ".join(v) + ("" if [k] == prim else f" ({noms[k]})") for k, v in g.items())

    n_art, n_blocs = sum(len(c["articles"]) for c in out), sum(len(c["blocs"]) for c in out)
    n_loi = sum(legi.loi(c, n) for c, v in legi.arts.items() for n in v)
    bilan = {"articles_nouveaux": n_art, "sans_equivalent": sum(r["statut"] == "NOUVEAU" for c in out for r in c["articles"]),
             "blocs": n_blocs, "anciens_articles_de_loi": n_loi, "sort_des_anciens_articles_de_loi": dict(st)}
    print(json.dumps(bilan, ensure_ascii=False), "| lignes CSV", n_csv)
    if "--controle" in sys.argv:
        return 0
    jour = datetime.date.today().isoformat()
    (ROOT / "data/concordance_50_codes.json").write_text(json.dumps(
        {"version": VERSION, "date": jour, "bilan": bilan, "codes": [
            {**{k: c[k] for k in ("slug", "titre", "anciens_codes")},
             "articles": [{**r, "anciens": anc(r["anciens"], c["anciens_codes"])} for r in c["articles"]],
             "blocs": [{**r, "anciens": anc(r["anciens"], c["anciens_codes"])} for r in c["blocs"]]} for c in out]},
        ensure_ascii=False, indent=1), encoding="utf-8")
    e = lambda s: s.replace("|", "\\|").replace("\n", " ")  # noqa: E731
    md = [f"# Tables de concordance des 50 codes minimaux ({VERSION}, {jour})\n",
          f"{n_art} articles nouveaux rapprochés des {n_loi} articles de loi en vigueur dans les 68 codes. Chaque ancien article de loi a un sort : "
          "repris, maintenu, transféré ou abrogé. L'existence des numéros est contrôlée sur la base LEGI ; le rapprochement de fond est indicatif et reste à relire par un juriste.\n"]
    for c in out:
        md += [f"\n## {c['titre']}\n", "| Article | Intitulé | Anciens articles | Statut | Observation |", "|---|---|---|---|---|"]
        md += [f"| {r['num']} | {e(r['titre'])} | {anc(r['anciens'], c['anciens_codes']) or '—'} | {STATUTS[r['statut']]} | {e(r['obs'])} |" for r in c["articles"]]
        md += ["\n**Autres articles de l'ancienne loi**\n", "| Anciens articles | Thème | Sort | Observation |", "|---|---|---|---|"]
        md += [f"| {anc(r['anciens'], c['anciens_codes'])} | {e(r['theme'])} | {SORTS[r['sort']]} | {e(r['obs'])} |" for r in c["blocs"]]
    (ROOT / "data/TABLES_CONCORDANCE_50_CODES.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    data = {"noms": noms, "arts": {c: " ".join(v) for c, v in legi.arts.items()}, "sansloi": sorted(SANS_LOI), "statuts": STATUTS, "sorts": SORTS,
            "codes": [[c["slug"], c["titre"], c["anciens_codes"], c["nb_r"], [[r["num"], r["titre"], r["anciens"], r["statut"], r["obs"]] for r in c["articles"]],
                       [[r["anciens"], r["theme"], r["sort"], r["obs"]] for r in c["blocs"]]] for c in out]}
    page = (ROOT / "scripts/concordance_modele.html").read_text(encoding="utf-8")
    for a, b in {"@@VERSION@@": VERSION, "@@JOUR@@": datetime.date.today().strftime("%d/%m/%Y"), "@@NART@@": f"{n_art:,}".replace(",", " "),
                 "@@NLOI@@": f"{n_loi:,}".replace(",", " "),
                 "@@DATA@@": json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}.items():
        page = page.replace(a, b)
    (ROOT / "docs/concordance-50-codes.html").write_text(page, encoding="utf-8")
    print("page", len(page) // 1024, "Ko")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
