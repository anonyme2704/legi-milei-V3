"""
Injecteur local de contexte droit européen (0 $, RAG déterministe CELLAR -> Prompt V3.5).
========================================================================================
Lorsque la section d'un code français cite explicitement un règlement ou une directive UE :
  1. Vérifie son statut officiel dans le cache CELLAR (`in_force`, `end_date`, `title_fr`).
     Si l'acte UE cité est ABROGÉ, le signale explicitement (pas de contrainte UE active).
  2. Si le texte complet FR de l'acte UE est présent dans `extracted/opendata/eu_cellar/`,
     extrait l'article UE visé (ou l'article 1er/définitions) et signale automatiquement :
       - les clauses facultatives (« Les États membres peuvent… », « ont la faculté de… »),
       - les exemptions PME / microentreprises,
       - le caractère directement applicable d'un Règlement UE (risque de sur-codification).

Coût : 0 $ localement, 0 token supplémentaire sur les ~95 % de sections ne citant pas l'UE.
"""
from __future__ import annotations

from functools import lru_cache
import html
import json
from pathlib import Path
import re

from .config import PROJECT_ROOT

EU_DIR = PROJECT_ROOT / "extracted" / "opendata" / "eu_cellar"

_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")

_EU_CITE_RE = re.compile(
    r"(?:articles?\s+(?P<art>premier|\d+)\b[^.;]{0,55}?)?"
    r"(?P<kind>r[eè]glement|directive)\s*(?:\([^)]+\)\s*)?(?:n[°o]\s*)?(?P<a>\d{2,4})/(?P<b>\d{1,5})(?:/(?:ue|ce|cee|euratom))?",
    re.IGNORECASE,
)

_EU_OPTIONAL_RE = re.compile(
    r"\b(?:les\s+[eé]tats\s+membres\s+peuvent|un\s+[eé]tat\s+membre\s+peut|"
    r"ont\s+la\s+facult[eé]\s+de|peuvent\s+pr[eé]voir|peuvent\s+exempter|"
    r"peuvent\s+d[eé]roger|ne\s+s'oppose\s+pas\s+[àa]\s+ce\s+que\s+les\s+[eé]tats\s+membres)\b",
    re.IGNORECASE,
)

_EU_SME_EXEMPT_RE = re.compile(
    r"\b(?:microentreprises?|petites\s+et\s+moyennes\s+entreprises|\bpme\b|"
    r"moins\s+de\s+(?:10|50|250)\s+(?:salari[eé]s|personnes))\b",
    re.IGNORECASE,
)


def match_to_celex(kind_str: str, a_str: str, b_str: str) -> str | None:
    kind = "R" if kind_str.lower().startswith("r") else "L"
    a, b = int(a_str), int(b_str)
    if 1958 <= a <= 2026:
        yr, num = a, b
    elif 1958 <= b <= 2026:
        yr, num = b, a
    elif 58 <= a <= 99:
        yr, num = 1900 + a, b
    elif 58 <= b <= 99:
        yr, num = 1900 + b, a
    else:
        return None
    if not (1 <= num <= 9999):
        return None
    return f"3{yr}{kind}{num:04d}"


def _parse_articles_light(xhtml_path: Path) -> dict[str, str]:
    """Parse léger des articles du dispositif d'un XHTML CELLAR FR -> {num_str: text}."""
    raw = xhtml_path.read_text(encoding="utf-8", errors="replace")
    art_pat = re.compile(
        r'<p[^>]*class="[^"]*\b(?:oj-ti-art|ti-art)\b[^"]*"[^>]*>(.*?)</p>',
        re.IGNORECASE | re.DOTALL,
    )
    matches = list(art_pat.finditer(raw))
    if not matches:
        # Format pré-2004 (ex. ePrivacy 2002/58, Temps de travail 2003/88, Licenciements 98/59) : <p>Article premier</p>
        art_pat_old = re.compile(r"<p[^>]*>\s*(Article\s+(?:premier|\d+))\s*</p>", re.IGNORECASE)
        matches = list(art_pat_old.finditer(raw))
    if not matches:
        return {}
    end_disp = len(raw)
    m_end = re.search(
        r'<div[^>]+id="anx_|\bFait\s+[àa]\s+(?:Bruxelles|Strasbourg)\b',
        raw[matches[0].start():],
        re.I,
    )
    if m_end:
        end_disp = matches[0].start() + m_end.start()
    disp = [m for m in matches if m.start() < end_disp]
    out: dict[str, str] = {}
    for i, m in enumerate(disp):
        hdr = _WS_RE.sub(" ", html.unescape(_TAG_RE.sub(" ", m.group(1)))).strip()
        mn = re.match(r"^Article\s+(premier|\d+)\b", hdr, re.I)
        if not mn:
            continue
        k = "1" if mn.group(1).lower() == "premier" else mn.group(1)
        if k in out:
            continue
        s0 = m.end()
        e0 = disp[i + 1].start() if i + 1 < len(disp) else end_disp
        txt = _WS_RE.sub(" ", html.unescape(_TAG_RE.sub(" ", raw[s0:e0]))).strip()
        out[k] = txt
    return out


@lru_cache(maxsize=1)
def _load_local_eu_index(eu_dir_str: str = str(EU_DIR)) -> tuple[dict[str, dict], dict[str, dict[str, str]]]:
    eu_dir = Path(eu_dir_str)
    meta_file = eu_dir / "celex_metadata_cache.json"
    meta: dict[str, dict] = {}
    if meta_file.exists():
        try:
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
        except Exception:
            meta = {}
    texts: dict[str, dict[str, str]] = {}
    if eu_dir.exists():
        for p in sorted(eu_dir.glob("3*.xhtml")):
            cx = p.name.split("_")[0]
            if cx and p.stat().st_size > 100:
                try:
                    arts = _parse_articles_light(p)
                    if arts:
                        texts[cx] = arts
                except Exception:
                    pass
    return meta, texts


def build_eu_context_for_payload(
    payload: str,
    *,
    eu_dir: Path = EU_DIR,
    max_total_chars: int = 1500,
) -> str:
    """
    Construit un encadré synthétique de référence UE (0 $) pour injection dans le prompt V3.5
    si et seulement si la section française cite explicitement un règlement ou une directive UE.
    """
    if not payload:
        return ""
    low = payload.lower()
    if "directive" not in low and "glement" not in low:
        return ""

    meta, texts = _load_local_eu_index(str(eu_dir))
    if not meta and not texts:
        return ""

    blocks: list[str] = []
    seen_cx: set[str] = set()

    for m in _EU_CITE_RE.finditer(payload):
        cx = match_to_celex(m.group("kind"), m.group("a"), m.group("b"))
        if not cx or cx in seen_cx:
            continue
        cm = meta.get(cx)
        local_arts = texts.get(cx)
        if not cm and not local_arts:
            continue
        seen_cx.add(cx)

        is_reg = cx[5:6] == "R"
        nature_lbl = "Règlement UE (application directe)" if is_reg else "Directive UE (à transposer)"
        title = (cm.get("title_fr") or "")[:120] if cm else ""
        in_force = cm.get("in_force") if cm else True
        end_date = (cm.get("end_date") or "") if cm else ""

        if in_force is False:
            blocks.append(
                f"  * {cx} ({nature_lbl}) : ⚠️ OFFICIELLEMENT ABROGÉ (fin {end_date or '?'}) — {title}. "
                "Aucune contrainte UE active ne résulte de cet ancien renvoi."
            )
            continue

        line = f"  * {cx} ({nature_lbl}, EN VIGUEUR)"
        if title:
            line += f" : {title}"
        if is_reg:
            line += " · [Règlement directement applicable : vérifier s'il y a sur-codification française inutile ou surtransposition.]"

        if local_arts:
            art_raw = m.group("art")
            art_key = ("1" if art_raw.lower() == "premier" else art_raw) if art_raw else ""
            if art_key and art_key in local_arts:
                art_txt = local_arts[art_key]
                tags = []
                if _EU_OPTIONAL_RE.search(art_txt):
                    tags.append("CLAUSE OPTIONNELLE « Les États membres peuvent… »")
                if _EU_SME_EXEMPT_RE.search(art_txt):
                    tags.append("EXEMPTION/SEUIL PME")
                tag_str = f" [{' | '.join(tags)}]" if tags else ""
                line += f"\n    Extrait UE Art. {art_key}{tag_str} : {art_txt[:420]}"
            else:
                # Résumer combien d'articles de cette directive comportent des options facultatives
                n_opt = sum(1 for t in local_arts.values() if _EU_OPTIONAL_RE.search(t))
                if not is_reg and n_opt > 0:
                    line += f" ({len(local_arts)} art. en cache dont {n_opt} comportant des marges « Les États membres peuvent… »)."

        blocks.append(line)
        if len(blocks) >= 3:
            break

    if not blocks:
        return ""

    out = "\n".join(blocks)
    if len(out) > max_total_chars:
        out = out[: max_total_chars - 3] + "..."
    return out
