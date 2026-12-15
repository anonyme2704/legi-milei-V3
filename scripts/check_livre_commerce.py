#!/usr/bin/env python3
"""
Vérification d'un livre du Code de commerce minimal pendant la rédaction.

Usage : python scripts/check_livre_commerce.py <module_livre> <module_exigences> <premier> <dernier>
  ex.   python scripts/check_livre_commerce.py code_commerce_minimal.livre_4 code_commerce_minimal.exigences_livre_4 75 106

Contrôles : numérotation exacte de la plage, natures, renvois internes dans [1, 151],
ancres présentes dans le texte officiel, motifs présents dans les articles visés (qui doivent appartenir à la plage).
"""
from __future__ import annotations

import importlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT, ROOT / "scripts"):
    sys.path.insert(0, str(p))

from code_minimal_lib import check_matrix, extract_internal_refs, load_eu_texts  # noqa: E402

TOTAL = 151


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    mod_l, mod_e, first, last = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    arts = importlib.import_module(mod_l).ARTICLES
    ex = importlib.import_module(mod_e)
    rows = list(ex.EXIGENCES) + list(getattr(ex, "SOUPLESSES", []))
    errors = 0
    nums = [a["num"] for a in arts]
    if nums != list(range(first, last + 1)):
        print(f"ERREUR numérotation : attendu {first}..{last}, obtenu {nums}")
        errors += 1
    text = {a["num"]: a["texte"] for a in arts}
    for a in arts:
        bad = [r for r in extract_internal_refs(a["texte"]) if r < 1 or r > TOTAL]
        if bad:
            print(f"ERREUR renvoi hors code art. {a['num']} : {bad}")
            errors += 1
    ids = [r[0] for r in rows]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        print(f"ERREUR identifiants en double : {sorted(dup)}")
        errors += 1
    for r in rows:
        out = [n for n in r[4] if n < first or n > last]
        if out:
            print(f"ERREUR {r[0]} vise des articles hors plage : {out}")
            errors += 1
    eu = load_eu_texts({r[1] for r in rows if r[1]})
    missing_acts = {r[1] for r in rows if r[1]} - set(eu)
    if missing_acts:
        print(f"ERREUR textes officiels introuvables : {sorted(missing_acts)}")
        errors += 1
    res = check_matrix(rows, text, eu)
    for r in res:
        if r["statut"] != "OK":
            print(f"ECHEC {r['id']} ancre={r['ancre_officielle']} motifs manquants={r['motifs_manquants']}")
            errors += 1
    words = sum(len(t.split()) for t in text.values())
    print(f"{len(arts)} articles, {words} mots, {len(rows)} lignes de matrice, {sum(r['statut'] == 'OK' for r in res)} OK, erreurs : {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
