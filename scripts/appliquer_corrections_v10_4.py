# -*- coding: utf-8 -*-
"""V10.4 — Applique les corrections de fond (manques et cohérence d'ensemble) aux 50 codes.

Source : data/corrections_v10_4/*.json, listes de constats portant une clé « corrections » :
  {"code", "partie": "L"|"R", "article": n, "ancien": extrait exact et unique, "nouveau": texte}
  {"code", "partie", "article", "ajout_fin": texte}      (ajout en fin d'article)
Seuls les constats dont « decision » vaut « applique » sont pris en compte.

Partie L : réécrit la chaîne de l'article dans code_<nom>_minimal/*.py (Code du travail : amendements_v10_4.py).
Partie R : écrit data/corrections_reglementaire/passe4/<slug>.json (numérotation V10.3), lu par
           appliquer_corrections_reglementaire.py et par les quatre compilateurs réglementaires.
Le script vérifie tout avant d'écrire : une seule anomalie, et rien n'est modifié. À lancer une fois
sur l'état V10.3 (une seconde exécution échoue car les extraits « ancien » ont disparu).

La contre-relecture (Z_contre_relecture.json) a été appliquée ensuite, directement dans les sources.

Usage : python -X utf8 scripts/appliquer_corrections_v10_4.py [--verifier]
"""
from __future__ import annotations

import ast
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "corrections_v10_4"
P4 = ROOT / "data" / "corrections_reglementaire" / "passe4"
TRAVAIL = "code_travail_minimal"


def litteral(texte: str, retrait: int) -> str:
    """Chaîne Python ; une phrase par ligne au-delà de 200 caractères."""
    if len(texte) <= 200:
        return json.dumps(texte, ensure_ascii=False)
    morceaux = re.findall(r".*?(?:[.;:]\s+|\n+|$)", texte, re.S)
    morceaux = [m for m in morceaux if m]
    assert "".join(morceaux) == texte
    pad = " " * (retrait + 4)
    return "(\n" + "".join(f"{pad}{json.dumps(m, ensure_ascii=False)}\n" for m in morceaux) + " " * retrait + ")"


def main() -> int:
    verifier = "--verifier" in sys.argv
    reg = {c["slug"]: {a["num"]: a["texte"] for a in c["articles"]}
           for c in json.loads((ROOT / "data/reglementaire_50_codes.json").read_text(encoding="utf-8"))["codes"]}
    loi = {s: {a["num"]: a["texte"] for a in json.loads((ROOT / s / f"{s}.json").read_text(encoding="utf-8"))["articles"]}
           for s in reg}
    err, ops = [], collections.defaultdict(list)
    for f in sorted(SRC.glob("*.json")):
        for c in json.loads(f.read_text(encoding="utf-8")):
            if c.get("decision") != "applique":
                continue
            for k in c["corrections"]:
                base = loi if k["partie"] == "L" else reg
                if int(k["article"]) not in base.get(k["code"], {}):
                    err.append(f"{c['id']} : {k['code']} {k['partie']} {k['article']} inexistant")
                    continue
                ops[(k["code"], k["partie"], int(k["article"]))].append((c, k))
    neufs = {}
    for cle, lst in ops.items():
        code, partie, num = cle
        t = t0 = (loi if partie == "L" else reg)[code][num]
        for c, k in lst:
            if "ajout_fin" in k:
                t = t.rstrip() + " " + k["ajout_fin"].strip()
                continue
            if t0.count(k["ancien"]) != 1 or t.count(k["ancien"]) != 1:
                err.append(f"{c['id']} : {code} {partie} {num} : « {k['ancien'][:70]} » trouvé {t0.count(k['ancien'])}/{t.count(k['ancien'])} fois")
                continue
            t = t.replace(k["ancien"], k["nouveau"])
        t = re.sub(r"[ ]{2,}", " ", t)
        neufs[cle] = t
    print(f"{sum(map(len, ops.values()))} opérations sur {len(neufs)} articles ; {len(err)} anomalie(s)")
    for e in err:
        print("ANOMALIE", e)
    if err or verifier:
        return 1 if err else 0

    # --- partie réglementaire
    par_code = collections.defaultdict(list)
    for (code, partie, num), t in neufs.items():
        if partie == "R":
            ids = [c["id"] for c, _k in ops[(code, partie, num)]]
            par_code[code].append({"article": f"R. {num}", "champ": "texte", "ancien": reg[code][num], "nouveau": t, "points": ids})
    P4.mkdir(parents=True, exist_ok=True)
    for code, r in par_code.items():
        (P4 / f"{code}.json").write_text(json.dumps({"remplacements": sorted(r, key=lambda x: int(x["article"][3:]))},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    # --- partie législative
    trav = {}
    for code in sorted({c for c, p, _n in neufs if p == "L"}):
        cibles = {n: t for (c, p, n), t in neufs.items() if c == code and p == "L"}
        if code == TRAVAIL:
            for n, t in cibles.items():
                trav[n] = {"type_v3": ["COHERENCE"], "motif_v3": "V10.4 : " + ", ".join(c["id"] for c, _k in ops[(code, "L", n)]), "texte": t}
            continue
        restants = dict(cibles)
        for py in sorted((ROOT / code).glob("*.py")):
            brut = py.read_text(encoding="utf-8")
            lignes = [ligne.encode("utf-8") for ligne in brut.splitlines(keepends=True)]
            debut = [0]
            for ligne in lignes:
                debut.append(debut[-1] + len(ligne))
            data = b"".join(lignes)
            edits = []
            for node in ast.walk(ast.parse(brut)):
                if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
                    continue
                for n in list(restants):
                    if node.value.strip() == loi[code][n].strip():
                        edits.append((debut[node.lineno - 1] + node.col_offset, debut[node.end_lineno - 1] + node.end_col_offset, n))
                        break
            for a, b, n in sorted(edits, reverse=True):
                retrait = len(data[data.rfind(b"\n", 0, a) + 1:a]) - len(data[data.rfind(b"\n", 0, a) + 1:a].lstrip())
                data = data[:a] + litteral(restants[n], retrait).encode("utf-8") + data[b:]
            if edits:
                ast.parse(data.decode("utf-8"))
                py.write_bytes(data)
                for _a, _b, n in edits:
                    restants.pop(n, None)
        if restants:
            print("NON ÉCRITS", code, sorted(restants))
            return 1
    if trav:
        corps = ",\n".join(f"    {n}: {json.dumps(v, ensure_ascii=False)}" for n, v in sorted(trav.items()))
        (ROOT / TRAVAIL / "amendements_v10_4.py").write_text(
            '# -*- coding: utf-8 -*-\n"""Amendements V10.4 (cohérence d\'ensemble des 50 codes)."""\n\nAMENDEMENTS_V104 = {\n' + corps + ",\n}\n", encoding="utf-8")
    print("écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
