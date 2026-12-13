#!/usr/bin/env python3
"""
Télécharge les directives et règlements européennes structurantes du droit du travail depuis CELLAR
(`publications.europa.eu`, officiel, 0 €) afin de disposer du texte intégral exact de chaque
obligation minimale UE avant la rédaction du Code du travail minimal.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_social_directives"
EXISTING_EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_cellar"
UA = "code-travail-minimal/1.0"

SOCIAL_DIRECTIVES = [
    ("32003L0088", "Temps_Travail_2003_88", "Temps de travail (48h, repos 11h/35h, 4 semaines congés, nuit)"),
    ("31998L0059", "Licenciements_Coll_98_59", "Licenciements collectifs (seuils 20/100/300, consultation, notification 30j)"),
    ("32001L0023", "Transfert_Entreprise_2001_23", "Transfert d'entreprise (maintien des contrats)"),
    ("32019L1152", "Conditions_Transparentes_2019_1152", "Conditions de travail transparentes et prévisibles (info 7j, essai max 6 mois, cumul)"),
    ("32022L2041", "Salaires_Minimaux_2022_2041", "Salaires minimaux adéquats (sans obligation de SMIC légal — art. 1 § 4)"),
    ("31999L0070", "CDD_1999_70", "Travail à durée déterminée (clause 5 : prévention abus CDD successifs)"),
    ("31997L0081", "Temps_Partiel_97_81", "Travail à temps partiel (non-discrimination prorata temporis)"),
    ("32008L0104", "Interim_2008_104", "Travail intérimaire (égalité de traitement, libre accès CDI)"),
    ("32002L0014", "Info_Consultation_2002_14", "Information et consultation des travailleurs (seuil 50 salariés)"),
    ("32009L0038", "CEE_2009_38", "Comité d'entreprise européen (groupes >= 1 000 EEE)"),
    ("31989L0391", "Sante_Securite_89_391", "Directive-cadre santé et sécurité au travail (évaluation risques, prévention)"),
    ("31994L0033", "Jeunes_Travail_94_33", "Protection des jeunes au travail (âge minimal 15 ans, repos, travaux interdits)"),
    ("31992L0085", "Maternite_92_85", "Travailleuses enceintes/allaitantes (14 semaines maternité, protection licenciement)"),
    ("32019L1158", "Equilibre_Vie_Pro_2019_1158", "Équilibre vie pro/perso (10j paternité, 4 mois parental, 5j aidant)"),
    ("32000L0078", "Egalite_Emploi_2000_78", "Égalité de traitement en matière d'emploi (non-discrimination, handicap)"),
    ("32006L0054", "Egalite_FH_2006_54", "Égalité femmes/hommes (accès emploi, rémunération, harcèlement)"),
    ("32023L0970", "Transparence_Salariale_2023_970", "Transparence des rémunérations (écarts >= 5 %, reporting >= 100)"),
    ("31996L0071", "Detachement_96_71", "Détachement de travailleurs (noyau dur + révision 2018/957)"),
    ("32008L0094", "Insolvabilite_2008_94", "Protection des salariés en cas d'insolvabilité de l'employeur (AGS)"),
    ("32019L1937", "Lanceurs_Alerte_2019_1937", "Protection des lanceurs d'alerte (canal interne >= 50 salariés)"),
    ("32024L2831", "Travail_Plateformes_2024_2831", "Travail via plateforme (présomption réfragable de salariat, gestion algorithmique) — transposition au 2 déc. 2026"),
    ("32000L0043", "Egalite_Race_2000_43", "Égalité de traitement sans distinction de race ou d'origine ethnique"),
    ("32001L0086", "Implication_SE_2001_86", "Implication des travailleurs dans la société européenne (SE)"),
    ("32004L0037", "Cancerogenes_2004_37", "Agents cancérigènes, mutagènes et reprotoxiques (listes d'exposition 40 ans)"),
    ("31991L0383", "Sante_CDD_Interim_91_383", "Santé-sécurité des travailleurs en CDD et intérimaires (information, formation, surveillance)"),
    ("32009L0052", "Sanctions_Emploi_Irregulier_2009_52", "Sanctions contre l'emploi de ressortissants de pays tiers en séjour irrégulier"),
    ("32014L0067", "Execution_Detachement_2014_67", "Exécution de la directive détachement (déclarations, responsabilité du donneur d'ordre)"),
    ("32011R0492", "Libre_Circulation_Reg_492_2011", "Libre circulation des travailleurs (égalité de traitement fondée sur la nationalité)"),
    ("32018L0957", "Revision_Detachement_2018_957", "Révision de la directive détachement (rémunération, détachement de longue durée > 12/18 mois)"),
    ("32009L0148", "Amiante_2009_148", "Protection contre l'amiante (notification préalable, registres 40 ans)"),
]


def fetch_celex(celex: str, out_path: Path) -> int:
    if out_path.exists() and out_path.stat().st_size > 1500:
        return out_path.stat().st_size
    # Réutiliser le cache local eu_cellar si déjà téléchargé !
    existing = list(EXISTING_EU_DIR.glob(f"{celex}_*.xhtml"))
    if existing and existing[0].stat().st_size > 1500:
        out_path.write_bytes(existing[0].read_bytes())
        return out_path.stat().st_size
    url = f"https://publications.europa.eu/resource/celex/{urllib.parse.quote(celex)}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept": "application/xhtml+xml, text/html;q=0.9",
            "Accept-Language": "fr",
        },
    )
    with urllib.request.urlopen(req, timeout=45) as r:
        body = r.read()
    out_path.write_bytes(body)
    return len(body)


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = []
    for celex, short, desc in SOCIAL_DIRECTIVES:
        p = OUT_DIR / f"{celex}_{short}.xhtml"
        try:
            sz = fetch_celex(celex, p)
            print(f"  [OK] {celex} {short:36s} ({sz:,} o)")
            manifest.append({"celex": celex, "short": short, "desc": desc, "file": p.name, "bytes": sz})
        except Exception as exc:
            print(f"  [ERR] {celex} {short}: {exc}")
            manifest.append({"celex": celex, "short": short, "desc": desc, "file": p.name, "bytes": 0, "error": str(exc)})
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    ok = sum(1 for m in manifest if m["bytes"] > 1500)
    print(f"\n[SOCIAL-UE] {ok}/{len(manifest)} directives sociales UE disponibles dans {OUT_DIR}")
    return 0 if ok == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
