#!/usr/bin/env python3
"""Insère les tableaux chiffrés (classement des 68 codes, taille du socle UE) dans l'étude de faisabilité."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "codes_minimaux"
TEMPLATE = DIR / "etude_modele.md"
PROFILE = DIR / "profil_68_codes.json"
FLOOR = DIR / "plancher_ue_codes_retenus.json"

FAM_FR = {"MARCHE": "économique", "FISCAL": "fiscal", "SOCIAL": "social", "ADMIN": "administratif", "REGALIEN": "régalien"}


def _short(cx: str) -> str:
    m = re.match(r"3(\d{4})L(\d{4})", cx)
    return f"{m.group(1)}/{int(m.group(2))}" if m else cx


def _n(x: int) -> str:
    return f"{x:,}".replace(",", " ")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    prof = json.loads(PROFILE.read_text(encoding="utf-8"))
    floor = json.loads(FLOOR.read_text(encoding="utf-8"))
    md = TEMPLATE.read_text(encoding="utf-8")

    # Tableau 1 : classement (25 premiers)
    t1 = ["| Rang | Code | Famille | Articles | Contraintes privées | Autorisations préalables | Directives (noyau) | Directives (domaine) | V3 : facultatif + à supprimer | Score |",
          "|---:|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in prof["codes"][:25]:
        v3 = f"{r['v3']['pct_facultatif'] + r['v3']['pct_a_supprimer']:.0f} %" if r["v3"] else "—"
        t1.append(f"| {r['rang']} | {r['titre']} | {FAM_FR[r['famille']]} | {_n(r['articles'])} | {_n(r['restrictions_charge_privee'])} | "
                  f"{r['autorisations_prealables']} | {len(r['directives_noyau'])} | {r['directives_domaine_repertoire'] or '—'} | {v3} | {str(r['score_priorite']).replace('.', ',')} |")
    t1.append("")
    t1.append("Rangs 26 à 68 : Code de la sécurité sociale, action sociale, annexes du CGI, douanes, puis les codes administratifs (CGCT 33e, éducation 34e…) et régaliens (sécurité intérieure 48e, défense 49e, Code civil 50e, Code pénal 51e, CESEDA 52e…).")

    # Tableau 2 : socle UE
    etalon = floor.get("code_travail_socle_etabli")
    base = etalon["articles_normatifs"] if etalon else None
    t2 = ["| Code | Directives lues | Articles normatifs | dont « obligations des États » | Articles « facultés » | Ampleur vs socle travail | Directives les plus lourdes |",
          "|---|---:|---:|---:|---:|---:|---|"]
    order = sorted(floor.items(), key=lambda kv: (kv[0] != "code_travail_socle_etabli", -kv[1]["articles_normatifs"]))
    for slug, v in order:
        if slug == "code_travail":
            continue
        ratio = ("× " + str(round(v['articles_normatifs'] / base, 1)).replace(".", ",")) if base else "—"
        top = ", ".join(_short(a["celex"]) for a in v["actes"][:5])
        name = "**Code du travail — socle établi (étalon)**" if slug == "code_travail_socle_etabli" else v["titre"]
        t2.append(f"| {name} | {v['directives_lues']} | {_n(v['articles_normatifs'])} | {v['articles_obligations_etats']} | {v['articles_facultes_etats']} | {ratio} | {top} |")
    if etalon:
        t2.append("")
        t2.append(f"Étalon : les {etalon['directives_lues']} directives du socle du Code du travail comptent {_n(etalon['articles_normatifs'])} articles normatifs "
                  f"et {etalon['articles_facultes_etats']} articles « facultés » ; elles ont donné 167 exigences et 32 facultés exploitées, "
                  f"soit environ {str(round(167 / etalon['articles_normatifs'], 2)).replace('.', ',')} exigence par article normatif. "
                  "Les codes qui transposent surtout par ordonnances multi-codes (environnement, transports, monétaire et financier) sont probablement sous-estimés.")

    md = md.replace("{{TABLEAU_CLASSEMENT}}", "\n".join(t1)).replace("{{TABLEAU_SOCLE}}", "\n".join(t2))
    out = DIR / "ETUDE_FAISABILITE_CODES_MINIMAUX.md"
    out.write_text(md, encoding="utf-8")
    print(f"-> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
