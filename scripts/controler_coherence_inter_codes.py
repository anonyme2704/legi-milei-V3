# -*- coding: utf-8 -*-
"""Contrôle de cohérence entre les 50 codes minimaux (parties législative et réglementaire).

Vérifie :
  1. tout renvoi « article(s) N … du Code X minimal » vise un article qui existe dans ce code ;
  2. tout renvoi interne « article N » / « article R. N » vise un article qui existe dans le code ;
  3. les renvois numérotés à un ancien code que le corpus abroge, hors maintien exprès, sont recensés.
Les points 1 et 2 sont bloquants (code retour 1). Le point 3 est une liste à relire, écrite dans
data/controle_coherence_inter_codes.json.

Usage : python -X utf8 scripts/controler_coherence_inter_codes.py [--simuler] [--liste]
  --simuler : contrôle le texte tel qu'il sera après data/corrections_v10_4, sans rien écrire.
"""
from __future__ import annotations

import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOMS = {  # intitulés usuels -> dossier
    "assurances": "assurances", "action sociale et des familles": "casf", "civil": "civil", "commerce": "commerce",
    "monétaire et financier": "comofi", "consommation": "conso", "postes et des communications électroniques": "cpce",
    "relations entre le public et l'administration": "crpa", "sécurité intérieure": "csi", "défense": "defense",
    "douanes": "douanes", "éducation": "education", "électoral": "electoral", "énergie": "energie",
    "environnement": "environnement", "expropriation": "expropriation", "forestier": "forestier",
    "juridictions financières": "cjf", "justice administrative": "cja", "justice pénale des mineurs": "cjpm",
    "justice militaire et du service national": "justice_mil_sn", "minier": "minier", "mutualité": "mutualite",
    "organisation judiciaire": "coj", "patrimoine": "patrimoine", "pénal": "penal", "pénitentiaire": "penitentiaire",
    "procédure civile": "proc_civ", "procédure pénale": "proc_pen", "procédures civiles d'exécution": "proc_civ_exec",
    "propriété intellectuelle": "pi", "recherche": "recherche", "route": "route", "rural": "rural",
    "santé publique": "sante", "sécurité sociale": "secu", "transports": "transports", "travail": "travail",
    "voirie routière": "voirie", "commande publique": "commande_publique",
    "construction et de l'urbanisme": "urba_construction", "général des impôts": "cgi",
    "général des collectivités territoriales": "cgct", "général de la fonction publique": "cgfp",
    "général de la propriété des personnes publiques": "cg3p",
    "impositions sur les biens et services": "cibs", "pensions": "pensions",
    "entrée et du séjour des étrangers et du droit d'asile": "ceseda",
    "entrée et du séjour des étrangers": "ceseda",
}
NUM = r"(?:R\.\s?)?\d+(?:er)?(?:-\d+)?"
LISTE = rf"(?:{NUM})(?:(?:\s?,\s|\set\s|\sou\s|\sà\s)(?:{NUM}))*"
_noms = "|".join(sorted((re.escape(n) for n in NOMS), key=len, reverse=True))
CODE = rf"[Cc]ode\s(?:unique\s)?(?:de\sla\s|de\sl'|des\s|du\s|de\s)?(?P<nom>{_noms})[^,;.()«»]{{0,45}}?\sminimal"
INTER = re.compile(rf"articles?\s(?P<l>{LISTE})(?:,\s(?:[IVX]+|\w+\salinéa|paragraphe\s\d+|\d+°),?)?\s(?:du|de\sce|des)\s{CODE}")
ANCIEN = re.compile(r"articles?\s(?:[LRD]\.?\s?)?\d[\w.\-]*(?:(?:,\s|\set\s|\sà\s|\sou\s)(?:[LRD]\.?\s?)?\d[\w.\-]*)*(?:\set\ssuivants)?\s(?:du|de\sl'ancien)\s(?:code|livre\sdes\sprocédures)[^,;.()]{0,70}")
MAINTIEN = re.compile(r"maint(?:ien|enu)|antérieur|ancien|abrog|demeure|conserv|en vigueur|issu", re.I)


def nombres(liste: str):
    """(partie, numéro) de chaque article ; les plages « 3 à 7 » donnent leurs deux bornes."""
    for r, n in re.findall(r"(R\.\s?)?(\d+)", liste):
        yield ("R" if r else "L"), int(n)


def charger(simuler: bool):
    reg = {c["slug"]: {a["num"]: a["texte"] for a in c["articles"]}
           for c in json.loads((ROOT / "data/reglementaire_50_codes.json").read_text(encoding="utf-8"))["codes"]}
    t = {}
    for s in reg:
        for a in json.loads((ROOT / s / f"{s}.json").read_text(encoding="utf-8"))["articles"]:
            t[(s, "L", int(a["num"]))] = a["texte"]
        for n, x in reg[s].items():
            t[(s, "R", int(n))] = x
    if simuler:
        for f in sorted((ROOT / "data/corrections_v10_4").glob("*.json")):
            for c in json.loads(f.read_text(encoding="utf-8")):
                if c.get("decision") != "applique":
                    continue
                for k in c.get("corrections", []):
                    cle = (k["code"], k["partie"], int(k["article"]))
                    t[cle] = t[cle].rstrip() + " " + k["ajout_fin"] if "ajout_fin" in k else t[cle].replace(k["ancien"], k["nouveau"])
    return t


def main() -> int:
    t = charger("--simuler" in sys.argv)
    existe = set(t)
    codes = {c for c, _p, _n in t}
    absents = [v for v in set(NOMS.values()) if f"code_{v}_minimal" not in codes]
    if absents:
        print("Dossiers inconnus :", absents)
        return 2
    err, anciens, nb, cites = [], collections.defaultdict(list), 0, collections.Counter()
    for (code, partie, num), texte in sorted(t.items()):
        for m in INTER.finditer(texte):
            cible = f"code_{NOMS[m['nom']]}_minimal"
            for p, n in nombres(m["l"]):
                nb += 1
                cites[(cible, p, n)] += 1
                if (cible, p, n) not in existe:
                    err.append(f"{code} {partie}{num} -> {cible} {p}{n} inexistant : « {m.group(0)[:110]} »")
        for m in ANCIEN.finditer(texte):
            if "minimal" in m.group(0):
                continue
            autour = texte[max(0, m.start() - 160):m.end() + 160]
            if not MAINTIEN.search(autour):
                anciens[code].append({"partie": partie, "article": num, "renvoi": m.group(0)})
    total = sum(map(len, anciens.values()))
    print(f"{nb} renvois entre codes minimaux contrôlés ; {len(err)} vers un article inexistant")
    for e in err:
        print("  ERREUR", e)
    print(f"{total} renvois numérotés à un ancien code sans maintien exprès à proximité ({len(anciens)} codes)")
    if "--liste" in sys.argv:
        for c, lst in anciens.items():
            for x in lst:
                print(f"  {c[5:-8]} {x['partie']}{x['article']} : {x['renvoi']}")
    if "--simuler" not in sys.argv:
        (ROOT / "data/controle_coherence_inter_codes.json").write_text(json.dumps(
            {"renvois_entre_codes_minimaux": nb, "erreurs": err, "renvois_anciens_codes_a_relire": anciens},
            ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if err else 0


if __name__ == "__main__":
    raise SystemExit(main())
