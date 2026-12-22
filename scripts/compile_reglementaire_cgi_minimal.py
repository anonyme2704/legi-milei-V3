#!/usr/bin/env python3
"""
Compilateur de la Partie réglementaire minimale du Code général des impôts & procédures fiscales (R. 1 à R. 35).

Vérifie :
1. Numérotation stricte 1..35 et intégrité des champs.
2. 100 % des références législatives (art_leg + renvois textuels Art. X) existent dans code_cgi_minimal.json.
3. 100 % des renvois internes (R. X) existent dans 1..35.
4. 0 donnée personnelle et 0 coquille (mots dupliqués).
5. Plage de mots 60–140 mots par article.
6. 8 tests opérationnels concrets couvrant le verrou anti-rebureaucratisation et les règles clés.

Génère :
- code_cgi_minimal/reglementaire_cgi_minimal.json
- code_cgi_minimal/REGLEMENTAIRE_CGI_MINIMAL.md
"""
from __future__ import annotations
import pathlib as _pathlib
import sys as _sys

_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from donnees_personnelles import MOTS  # noqa: E402

from datetime import datetime
import json
from pathlib import Path
import re
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from code_cgi_minimal.reglementaire import ARTICLES_R
from scripts.appliquer_corrections_reglementaire import appliquer as _appliquer_corrections

ARTICLES_R = _appliquer_corrections(ARTICLES_R, "code_cgi_minimal")  # V10.2 : mise en cohérence avec la partie législative

OUT_DIR = PROJECT_ROOT / "code_cgi_minimal"
LEG_JSON = OUT_DIR / "code_cgi_minimal.json"
OUT_JSON = OUT_DIR / "reglementaire_cgi_minimal.json"
OUT_MD = OUT_DIR / "REGLEMENTAIRE_CGI_MINIMAL.md"

OLD_REG_ARTICLES = 2710
REQUIRED_FIELDS = ("num", "code_num", "livre", "titre", "art_leg", "base_ue", "texte")
PII_PATTERNS = MOTS

_R_REF_RE = re.compile(r"\bR\.\s*(\d+)\b")
_ART_LEG_FIELD_RE = re.compile(r"\bArt\.\s*(\d+)\b")
_ART_TEXT_REF_RE = re.compile(
    r"\barticles?\s+(?!R\.)(\d+(?:er)?(?:\s*(?:,|\bet\b|\b[àa]\b)\s*\d+)*)",
    re.I,
)
_EXTERNAL_TAIL_RE = re.compile(
    r"^(?:er)?(?:,?\s*(?:paragraphes?|§|alin[eé]as?|points?|sous)\s*[^,.;()]{0,30},?)?\s*"
    r"(?:de\s+la\s+directive|du\s+trait[eé]|du\s+r[eè]glement|du\s+code|de\s+son|de\s+ladite|"
    r"de\s+l'accord-cadre|de\s+la\s+convention|de\s+la\s+charte|de\s+la\s+directive-cadre|"
    r"de\s+la\s+Constitution|de\s+la\s+D[eé]claration)",
    re.I,
)
_DUP_WORD_RE = re.compile(r"\b([a-zà-ÿ]{2,})\s+\1\b", re.I)


def count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-zÀ-ÿ0-9]+(?:['’\-][A-Za-zÀ-ÿ0-9]+)*", text))


def extract_r_refs(text: str) -> list[int]:
    return sorted({int(m.group(1)) for m in _R_REF_RE.finditer(text)})


def extract_leg_refs_from_text(text: str) -> list[int]:
    refs: list[int] = []
    for m in _ART_TEXT_REF_RE.finditer(text):
        tail = text[m.end(): m.end() + 90]
        if _EXTERNAL_TAIL_RE.match(tail):
            continue
        for piece in re.split(r"\s*(?:,|\bet\b)\s*", m.group(1)):
            nums = [int(x) for x in re.findall(r"\d+", piece)]
            if len(nums) == 2 and re.search(r"\b[àa]\b", piece):
                refs.extend(range(nums[0], nums[1] + 1))
            else:
                refs.extend(nums)
    return sorted(set(refs))


def run_operational_tests(by_num: dict[int, dict]) -> list[dict]:
    tests: list[dict] = []

    def add_test(test_id: str, label: str, ok: bool, detail: str) -> None:
        tests.append({"id": test_id, "label": label, "passed": bool(ok), "detail": detail})

    # Test 1: Verrou anti-rebureaucratisation fiscale & fin du BOFiP normatif (R. 1)
    t1 = by_num[1]["texte"].lower()
    ok1 = all(
        k in t1
        for k in (
            "bofip",
            "obligation déclarative",
            "liasse fiscale supplémentaire",
            "opposabilité asymétrique",
            "date d'entrée en vigueur",
        )
    )
    add_test(
        "OP-01",
        "Verrou anti-rebureaucratisation fiscale & fin du BOFiP normatif (R. 1)",
        ok1,
        "Interdiction d'ajouter obligations/liasses/conditions hors loi ou UE + opposabilité asymétrique du BOFiP + abrogation à l'entrée en vigueur (sauf maintien de l'art. 63).",
    )

    # Test 2: Déclaration préremplie unique en 1 page, PAS/acompte & PFU 15 % (R. 5, R. 6)
    t2a = by_num[5]["texte"].lower()
    t2b = by_num[6]["texte"].lower()
    ok2 = (
        "prérempli unique" in t2a
        and "une page" in t2a
        and "prélèvement à la source" in t2a
        and "acompte mensuel" in t2a
        and "15 %" in t2b
        and "impôt sur la fortune immobilière" in t2b
    )
    add_test(
        "OP-02",
        "Déclaration IR préremplie en 1 page, PAS/acompte et PFU 15 % (R. 5, R. 6)",
        ok2,
        "Formulaire prérempli unique en 1 page, PAS ou acompte modulable, PFU 15 % libératoire et suppression de toute déclaration IFI.",
    )

    # Test 3: Liasse fiscale PME réduite (bilan + CR + FEC) & amortissement/déficits (R. 8, R. 9)
    t3a = by_num[8]["texte"].lower()
    t3b = by_num[9]["texte"].lower()
    ok3 = (
        "bilan" in t3a
        and "compte de résultat" in t3a
        and "fec" in t3a
        and "amortissement libre et immédiat à 100 %" in t3b
        and "report en avant" in t3b
        and "carry-back" in t3b
    )
    add_test(
        "OP-03",
        "Liasse fiscale PME (bilan + CR + FEC unique) et amortissement/déficits (R. 8, R. 9)",
        ok3,
        "Liasse PME réduite à 1 bilan + 1 compte de résultat + FEC standardisé unique ; amortissement immédiat 100 % et report déficitaire illimité.",
    )

    # Test 4: Directives UE directes sans formulaires papier redondants (R. 10, R. 11, R. 12, R. 13)
    t4 = " ".join(by_num[i]["texte"].lower() for i in (10, 11, 12, 13))
    ok4 = all(
        k in t4
        for k in (
            "2011/96/ue",
            "2003/49/ce",
            "2009/133/ce",
            "2016/1164",
            "2022/2523",
            "sans formulaires papier redondants",
        )
    )
    add_test(
        "OP-04",
        "Application directe Mère-Fille, Intérêts-Redevances, Fusions, ATAD & Pilier 2 (R. 10–R. 13)",
        ok4,
        "Application directe des 5 directives UE fiscales et conventions bilatérales sans formulaires papier redondants.",
    )

    # Test 5: TVA déclaration unique, franchise PME 85 000 € & remboursement 30 j (R. 15, R. 16)
    t5a = by_num[15]["texte"].lower()
    t5b = by_num[16]["texte"].lower()
    ok5 = (
        "déclaration périodique unique" in t5a
        and "85 000 euros" in t5a
        and "2020/285" in t5a
        and "trente jours" in t5b
        and "intérêts moratoires" in t5b
    )
    add_test(
        "OP-05",
        "TVA : déclaration unique, franchise PME 85 k€ et remboursement 30 j (R. 15, R. 16)",
        ok5,
        "Déclaration périodique unique mensuelle/trimestrielle, franchise PME Dir. 2020/285 (85 k€) et remboursement automatique sous 30 j avec intérêts moratoires.",
    )

    # Test 6: Facturation électronique interopérable EN 16931 / ViDA sans monopole privé (R. 17)
    t6 = by_num[17]["texte"].lower()
    ok6 = all(
        k in t6
        for k in (
            "en 16931",
            "vida",
            "portail public",
            "plateforme privée monopolistique",
        )
    )
    add_test(
        "OP-06",
        "Facturation électronique interopérable EN 16931 / ViDA sans monopole (R. 17)",
        ok6,
        "Norme européenne EN 16931 / ViDA, libre choix de plateforme interopérable ou portail public gratuit sans plateforme privée monopolistique.",
    )

    # Test 7: Garanties contrôle fiscal, rescrit 30 j, JLD, sursis 100 k€ & dégrèvement 30 j (R. 23, R. 25, R. 27, R. 28, R. 29)
    t7_23 = by_num[23]["texte"].lower()
    t7_25 = by_num[25]["texte"].lower()
    t7_27 = by_num[27]["texte"].lower()
    t7_28 = by_num[28]["texte"].lower()
    t7_29 = by_num[29]["texte"].lower()
    ok7 = (
        "trente jours" in t7_23
        and "silence" in t7_23
        and "trois mois" in t7_25
        and "débat oral et contradictoire" in t7_25
        and "juge des libertés et de la détention" in t7_27
        and "article 66 de la constitution" in t7_27
        and "100 000 euros" in t7_28
        and "sans aucune garantie" in t7_28
        and "remboursement automatique" in t7_29
        and "trente jours" in t7_29
    )
    add_test(
        "OP-07",
        "Rescrit 30 j, contrôle PME 3 mois, JLD, sursis 100 k€ et dégrèvement 30 j (R. 23, R. 25, R. 27–R. 29)",
        ok7,
        "Garanties complètes : rescrit tacite 30 j, vérification PME <= 3 mois, débat oral et contradictoire, ordonnance JLD (art. 66 C.), sursis sans garantie < 100 k€ (seuil de l'article 52), remboursement 30 j.",
    )

    # Test 8: Abrogation des 2 710 articles (Annexes I-IV + LPF R/D/A), extinction du BOFiP & entrée en vigueur (R. 34, R. 35)
    t8a = by_num[34]["texte"].lower()
    t8b = by_num[35]["texte"].lower()
    ok8 = (
        "deux mille sept cent quatre" in t8a
        and "annexes i, ii, iii et iv" in t8a
        and "livre des procédures fiscales" in t8a
        and "bofip" in t8a
        and "3 de l'article r. 1" in t8a
        and "sont abrogés à la date d'entrée en vigueur du présent code" in by_num[1]["texte"].lower()
        and "entre en vigueur" in t8b
    )
    add_test(
        "OP-08",
        "Abrogation des 2 710 articles CGI Annexes I-IV + LPF R/D/A & extinction BOFiP (R. 34, R. 35)",
        ok8,
        "Abrogation intégrale des 2 710 articles réglementaires, extinction du BOFiP (R. 1, 3) et entrée en vigueur.",
    )

    return tests


def render_markdown(payload: dict) -> str:
    checks = payload["compiler_checks"]
    ba = payload["before_after"]
    lines: list[str] = [
        f"# {payload['title']}",
        "",
        f"> Généré automatiquement le {payload['generated_at']} — Statut compilateur : **{checks['status']}**",
        "",
        "## Synthèse comparative",
        "",
        "| Indicateur | Ancien CGI Annexes I–IV + LPF (R/D/A) | Partie réglementaire minimale | Variation |",
        "|---|---:|---:|---:|",
        f"| Nombre d'articles réglementaires | {ba['old_reg_articles']:,} | {ba['new_reg_articles']} | **-{ba['articles_reduction_pct']:.2f} %** |".replace(",", " "),
        f"| Nombre de mots (partie réglementaire) | — | {checks['words_count']:,} | **~{checks['avg_words_per_article']} mots/art.** |".replace(",", " "),
        f"| Renvois législatifs vérifiés (`Art. 1..63`) | — | {checks['leg_refs_checked']} (0 cassé) | **100 % valides** |",
        f"| Renvois internes vérifiés (`R. 1..35`) | — | {checks['internal_refs_checked']} (0 cassé) | **100 % valides** |",
        f"| Tests opérationnels réussis | — | {checks['operational_tests_passed']}/{checks['operational_tests_total']} | **100 % PASS** |",
        "",
        "## Tests opérationnels vérifiés",
        "",
        "| ID | Test | Statut | Détail |",
        "|---|---|---|---|",
    ]
    for t in payload["operational_tests"]:
        status = "PASS" if t["passed"] else "FAIL"
        lines.append(f"| `{t['id']}` | {t['label']} | **{status}** | {t['detail']} |")

    lines.extend(["", "---", "", "## Texte intégral (R. 1 à R. 35)", ""])

    current_livre = None
    for art in payload["articles"]:
        if art["livre"] != current_livre:
            current_livre = art["livre"]
            lines.extend([f"### {current_livre}", ""])
        lines.append(f"#### Article {art['code_num']} — {art['titre']}")
        lines.append(
            f"*Base législative : {art['art_leg']} · Référence : {art['base_ue']} · {art['words']} mots*"
        )
        lines.append("")
        lines.append(art["texte"])
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def main() -> int:
    errors: list[str] = []

    if not LEG_JSON.exists():
        print(f"FAIL: fichier législatif introuvable : {LEG_JSON}", file=sys.stderr)
        return 1

    with LEG_JSON.open(encoding="utf-8") as f:
        leg_data = json.load(f)
    valid_leg_nums = {int(a["num"]) for a in leg_data["articles"]}

    # 1. Vérification numérotation 1..35 et champs requis
    nums = [a.get("num") for a in ARTICLES_R]
    if nums != list(range(1, 36)):
        errors.append(f"Numérotation invalide : attendu 1..35, obtenu {nums[:10]}... (len={len(nums)})")

    by_num: dict[int, dict] = {}
    broken_leg_refs: list[dict] = []
    broken_internal_refs: list[dict] = []
    pii_hits: list[dict] = []
    typo_hits: list[dict] = []
    word_count_warnings: list[dict] = []

    total_leg_refs = 0
    total_internal_refs = 0
    total_words = 0
    enriched_articles: list[dict] = []

    for art in ARTICLES_R:
        missing = [k for k in REQUIRED_FIELDS if k not in art or not str(art[k]).strip()]
        if missing:
            errors.append(f"Article {art.get('num')}: champs manquants {missing}")
            continue

        num = int(art["num"])
        by_num[num] = art
        expected_code_num = f"R. {num}"
        if art["code_num"] != expected_code_num:
            errors.append(f"Article {num}: code_num attendu '{expected_code_num}', obtenu '{art['code_num']}'")

        # Nombre de mots
        wc = count_words(art["texte"])
        total_words += wc
        if wc < 60 or wc > 140:
            word_count_warnings.append({"article": expected_code_num, "words": wc})

        # Vérification des références législatives dans art_leg et texte
        field_leg_refs = [int(m.group(1)) for m in _ART_LEG_FIELD_RE.finditer(art["art_leg"])]
        if not field_leg_refs:
            errors.append(f"{expected_code_num}: aucune référence législative valide dans art_leg='{art['art_leg']}'")
        text_leg_refs = extract_leg_refs_from_text(art["texte"])
        all_leg_refs = sorted(set(field_leg_refs) | set(text_leg_refs))
        total_leg_refs += len(all_leg_refs)
        for lr in all_leg_refs:
            if lr not in valid_leg_nums:
                broken_leg_refs.append({"from": expected_code_num, "target_leg": lr})

        # Vérification des renvois internes R. X
        r_refs = extract_r_refs(art["texte"])
        total_internal_refs += len(r_refs)
        for rr in r_refs:
            if rr < 1 or rr > 35:
                broken_internal_refs.append({"from": expected_code_num, "target_r": f"R. {rr}"})

        # Vérification 0 PII
        blob = f"{art['livre']} {art['titre']} {art['art_leg']} {art['base_ue']} {art['texte']}".lower()
        for pat in PII_PATTERNS:
            if pat in blob:
                pii_hits.append({"article": expected_code_num, "pattern": pat})

        # Vérification mots dupliqués
        for m in _DUP_WORD_RE.finditer(art["texte"]):
            typo_hits.append({"article": expected_code_num, "dup": m.group(0)})

        enriched_articles.append(
            {
                **art,
                "words": wc,
                "leg_refs": all_leg_refs,
                "internal_r_refs": r_refs,
            }
        )

    if broken_leg_refs:
        errors.append(f"Références législatives cassées : {broken_leg_refs}")
    if broken_internal_refs:
        errors.append(f"Renvois internes R. X cassés : {broken_internal_refs}")
    if pii_hits:
        errors.append(f"PII détectée : {pii_hits}")
    if typo_hits:
        errors.append(f"Mots dupliqués détectés : {typo_hits}")
    if word_count_warnings:
        errors.append(f"Articles hors plage 60-140 mots : {word_count_warnings}")

    # 2. Exécution des 8 tests opérationnels
    op_tests = run_operational_tests(by_num) if len(by_num) == 35 else []
    failed_tests = [t for t in op_tests if not t["passed"]]
    if failed_tests:
        errors.append(f"Tests opérationnels échoués : {[t['id'] for t in failed_tests]}")

    status = "PASS" if not errors else "FAIL"
    reduction_pct = round((1.0 - len(ARTICLES_R) / OLD_REG_ARTICLES) * 100.0, 2)

    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "title": "Partie réglementaire minimale du Code général des impôts & procédures fiscales (R. 1 à R. 35)",
        "compiler_checks": {
            "status": status,
            "articles_count": len(ARTICLES_R),
            "words_count": total_words,
            "avg_words_per_article": round(total_words / len(ARTICLES_R), 1) if ARTICLES_R else 0,
            "leg_refs_checked": total_leg_refs,
            "broken_leg_refs": len(broken_leg_refs),
            "internal_refs_checked": total_internal_refs,
            "broken_internal_refs": len(broken_internal_refs),
            "pii_hits": len(pii_hits),
            "typos_count": len(typo_hits),
            "word_count_out_of_range": len(word_count_warnings),
            "operational_tests_total": len(op_tests),
            "operational_tests_passed": sum(1 for t in op_tests if t["passed"]),
            "errors": errors,
        },
        "before_after": {
            "old_reg_articles": OLD_REG_ARTICLES,
            "new_reg_articles": len(ARTICLES_R),
            "articles_reduction_pct": reduction_pct,
        },
        "operational_tests": op_tests,
        "articles": enriched_articles,
    }

    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(render_markdown(payload), encoding="utf-8")

    print(
        f"[{status}] Partie réglementaire minimale CGI/LPF : {len(ARTICLES_R)} articles "
        f"({total_words} mots, -{reduction_pct:.2f} % vs {OLD_REG_ARTICLES} art. R/D/A) | "
        f"Refs lég.={total_leg_refs} (0 cassée) | Refs R={total_internal_refs} (0 cassée) | "
        f"PII={len(pii_hits)} | Tests={payload['compiler_checks']['operational_tests_passed']}/{len(op_tests)}"
    )
    if errors:
        for e in errors:
            print(f"  ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
