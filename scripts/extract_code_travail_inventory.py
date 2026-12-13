#!/usr/bin/env python3
"""
Extrait l'inventaire complet (Parties, Livres, Titres, nb articles, nb mots, restrictions IG 2.0)
du Code du travail actuel (LEGI en vigueur) depuis l'archive locale Freemium_legi_*.tar.gz.
100 % local, 0 €, < 15 secondes.
"""
from __future__ import annotations

from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys
import tarfile
import xml.etree.ElementTree as ET

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_JSON = PROJECT_ROOT / "data" / "code_travail_current_inventory.json"

_WS_RE = re.compile(r"\s+")
_MUST_RE = re.compile(r"\b(?:doit|doivent|est\s+tenu[es]?|sont\s+tenu[es]?|il\s+est\s+obligatoire|est\s+soumis[es]?\s+[àa])\b", re.I)
_MUST_NOT_RE = re.compile(r"\b(?:il\s+est\s+interdit|est\s+interdit[es]?|sont\s+interdit[es]?|ne\s+peut\s+pas|ne\s+peuvent\s+pas|nul\s+ne\s+peut)\b", re.I)
_PRIOR_AUTH_RE = re.compile(r"\b(?:autorisation\s+pr[eé]alable|homologation|agr[eé]ment\s+pr[eé]alable|d[eé]claration\s+pr[eé]alable|avis\s+conforme)\b", re.I)

PARTIE_NAMES = {
    "1": "Partie 1 : Les relations individuelles de travail",
    "2": "Partie 2 : Les relations collectives de travail",
    "3": "Partie 3 : Durée du travail, salaire, intéressement, participation et épargne salariale",
    "4": "Partie 4 : Santé et sécurité au travail",
    "5": "Partie 5 : L'emploi",
    "6": "Partie 6 : La formation professionnelle tout au long de la vie",
    "7": "Partie 7 : Dispositions particulières à certaines professions et activités",
    "8": "Partie 8 : Contrôle de l'application de la législation du travail",
}


def find_legi_tar() -> Path:
    cands = sorted(PROJECT_ROOT.glob("**/Freemium_legi_global*.tar.gz")) + sorted(
        (PROJECT_ROOT.parent).glob("Freemium_legi_global*.tar.gz")
    )
    if not cands:
        raise FileNotFoundError("Archive Freemium_legi_global*.tar.gz introuvable.")
    return cands[-1]


def main() -> int:
    tar_path = find_legi_tar()
    print(f"[INV-TRAVAIL] Lecture de {tar_path.name} (LEGITEXT000006072050 = Code du travail)...")

    total_arts = 0
    total_words = 0
    by_prefix = Counter()  # L, R, D, A
    by_partie = defaultdict(lambda: {"articles": 0, "words": 0, "must": 0, "must_not": 0, "prior_auth": 0, "L": 0, "R": 0, "D": 0})
    by_livre = defaultdict(lambda: {"articles": 0, "words": 0, "sample_titles": []})
    by_section_title = defaultdict(lambda: {"articles": 0, "words": 0})

    with tarfile.open(tar_path, "r:gz") as tf:
        for m in tf:
            if not m.isfile():
                continue
            name = m.name
            if "LEGITEXT000006072050" not in name or "/article/" not in name or not name.endswith(".xml"):
                continue
            f = tf.extractfile(m)
            if not f:
                continue
            raw = f.read()
            if b"<ETAT>VIGUEUR</ETAT>" not in raw:
                continue
            try:
                root = ET.fromstring(raw)
            except ET.ParseError:
                continue
            num = (root.findtext(".//META/META_SPEC/META_ARTICLE/NUM") or "").strip()
            bloc = root.find(".//BLOC_TEXTUEL/CONTENU")
            txt = _WS_RE.sub(" ", "".join(bloc.itertext())).strip() if bloc is not None else ""
            words = len(txt.split())
            total_arts += 1
            total_words += words

            # Ex. L1234-5, R4121-1, D3141-3 -> prefix=L, partie=1, livre=12
            pm = re.match(r"^([LRDA])\.?\s*(\d)(\d)?", num)
            pref = pm.group(1) if pm else "AUTRE"
            partie = pm.group(2) if pm else "0"
            livre = f"P{partie}-L{pm.group(3)}" if (pm and pm.group(3)) else f"P{partie}-L0"
            by_prefix[pref] += 1

            pstat = by_partie[partie]
            pstat["articles"] += 1
            pstat["words"] += words
            if pref in ("L", "R", "D"):
                pstat[pref] += 1
            pstat["must"] += len(_MUST_RE.findall(txt))
            pstat["must_not"] += len(_MUST_NOT_RE.findall(txt))
            pstat["prior_auth"] += len(_PRIOR_AUTH_RE.findall(txt))

            # Extraire le chemin de contexte (Partie / Livre / Titre)
            titles = [t.text.strip() for t in root.findall(".//CONTEXTE/TEXTE//TITRE_TM") if t.text and t.text.strip()]
            lstat = by_livre[livre]
            lstat["articles"] += 1
            lstat["words"] += words
            if len(titles) >= 2 and len(lstat["sample_titles"]) < 1:
                lstat["sample_titles"].append(" > ".join(titles[:2]))
            if len(titles) >= 3:
                key_t = " > ".join(titles[:3])
                by_section_title[key_t]["articles"] += 1
                by_section_title[key_t]["words"] += words

    parties_list = []
    for k in sorted(by_partie):
        st = by_partie[k]
        parties_list.append({
            "partie": k,
            "label": PARTIE_NAMES.get(k, f"Partie {k}"),
            **st,
        })

    livres_list = []
    for k in sorted(by_livre):
        st = by_livre[k]
        livres_list.append({
            "code": k,
            "label": st["sample_titles"][0] if st["sample_titles"] else k,
            "articles": st["articles"],
            "words": st["words"],
        })

    top_titres = sorted(
        [{"path": k, **v} for k, v in by_section_title.items()],
        key=lambda x: x["articles"],
        reverse=True,
    )

    out = {
        "source_archive": tar_path.name,
        "total_articles_vigueur": total_arts,
        "total_words": total_words,
        "by_prefix": dict(by_prefix),
        "total_ig2_restrictions": sum(p["must"] + p["must_not"] + p["prior_auth"] for p in parties_list),
        "parties": parties_list,
        "livres": livres_list,
        "titres_all_count": len(top_titres),
        "top_60_titres": top_titres[:60],
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[INV-TRAVAIL] {total_arts:,} articles VIGUEUR | {total_words:,} mots | {dict(by_prefix)} | {out['total_ig2_restrictions']:,} restrictions IG 2.0")
    for p in parties_list:
        print(f"  {p['label']:78s} | {p['articles']:4d} art | {p['words']:7,d} mots | L={p['L']} R={p['R']} D={p['D']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
