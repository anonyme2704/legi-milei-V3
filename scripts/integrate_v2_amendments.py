# -*- coding: utf-8 -*-
"""Intégrateur V2.0 vérifié par compilateur :
Applique les amendements Blue Team (data/top10_audits/ ou data/all_v2_audits/) dans livres.py,
met à jour n_expected & version V2.0 dans compile_code_*.py, et vérifie PASS sur le compilateur
(avec 1 boucle d'auto-réparation chirurgicale si un mot-clé UE ou un test casse).
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import pprint
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

import anthropic
from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

SONNET_MODEL = "claude-sonnet-5-5"
PRICING = {"in": 2.0, "out": 10.0}

TOP_10 = [
    "code_sante_minimal",
    "code_rural_minimal",
    "code_transports_minimal",
    "code_secu_minimal",
    "code_cgi_minimal",
    "code_civil_minimal",
    "code_penal_minimal",
    "code_proc_pen_minimal",
    "code_environnement_minimal",
    "code_urba_construction_minimal",
]


def find_audit_md(slug: str) -> pathlib.Path | None:
    for d in ("top10_audits", "all_v2_audits"):
        p = PROJECT_ROOT / "data" / d / f"{slug}_v2_audit.md"
        if p.exists():
            return p
    return None


def find_compiler(slug: str) -> pathlib.Path:
    p = PROJECT_ROOT / "scripts" / f"compile_{slug}.py"
    if p.exists():
        return p
    raise FileNotFoundError(f"Compilateur introuvable pour {slug}")


def extract_json_obj(raw: str) -> dict:
    raw = raw.strip()
    m = re.search(r"```json\s*(\{.*?\})\s*```", raw, re.S)
    if m:
        return json.loads(m.group(1))
    start = raw.find("{")
    end = raw.rfind("}")
    if start >= 0 and end > start:
        return json.loads(raw[start : end + 1])
    raise ValueError("JSON introuvable dans la réponse")


def call_sonnet_patch(client: anthropic.Anthropic, prompt: str) -> tuple[dict, float]:
    resp = client.messages.create(
        model=SONNET_MODEL,
        max_tokens=16000,
        extra_body={"output_config": {"effort": "low"}},
        messages=[{"role": "user", "content": prompt}],
    )
    txt = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text").strip()
    cost = ((resp.usage.input_tokens * PRICING["in"]) + (resp.usage.output_tokens * PRICING["out"])) / 1_000_000.0
    return extract_json_obj(txt), round(cost, 4)


def run_compiler(comp_path: pathlib.Path) -> tuple[bool, str]:
    p = subprocess.run(
        [sys.executable, str(comp_path)],
        cwd=str(PROJECT_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    out = (p.stdout + "\n" + p.stderr).strip()
    return (p.returncode == 0 and "PASS" in out), out


def write_livres_py(livres_path: pathlib.Path, articles: list[dict], title: str) -> None:
    lines = [
        "# -*- coding: utf-8 -*-",
        f'"""{title} — V2.0 ({len(articles)} articles, enrichi Red Team / Blue Team)."""',
        "from __future__ import annotations",
        "",
        "ARTICLES: list[dict] = [",
    ]
    for a in articles:
        lines.append("    " + json.dumps(a, ensure_ascii=False) + ",")
    lines.append("]")
    livres_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def update_compiler_version_and_count(comp_path: pathlib.Path, new_count: int) -> None:
    txt = comp_path.read_text(encoding="utf-8")
    txt = re.sub(r"\bn_expected\s*=\s*\d+", f"n_expected = {new_count}", txt)
    txt = re.sub(r"assert len\(ARTICLES\)\s*==\s*\d+", f"assert len(ARTICLES) == {new_count}", txt)
    txt = re.sub(r"list\(range\(1,\s*\d+\s*\+\s*1\)\)", f"list(range(1, {new_count} + 1))", txt)
    txt = re.sub(r"list\(range\(1,\s*\d+\)\)", f"list(range(1, {new_count + 1}))", txt)
    txt = re.sub(r"1\.\.\d+", f"1..{new_count}", txt)
    txt = txt.replace('"version": "V1.0"', '"version": "V2.0"').replace('"version": "V1.1"', '"version": "V2.0"')
    txt = re.sub(r'VERSION\s*=\s*"V1\.\d+"', 'VERSION = "V2.0"', txt)
    txt = txt.replace("V1.0 —", "V2.0 —").replace("(V1.0 —", "(V2.0 —")
    comp_path.write_text(txt, encoding="utf-8")


def integrate_one(slug: str, api_key: str) -> dict:
    audit_md = find_audit_md(slug)
    if not audit_md:
        return {"slug": slug, "status": "SKIP", "reason": "Pas d'audit V2"}

    code_dir = PROJECT_ROOT / slug
    jfile = next(code_dir.glob("code_*_minimal.json"))
    data = json.loads(jfile.read_text(encoding="utf-8"))
    if data.get("version") == "V2.0":
        return {"slug": slug, "status": "ALREADY_V2", "cost_usd": 0.0, "articles": len(data["articles"])}

    comp_path = find_compiler(slug)
    livres_path = code_dir / "livres.py"
    if not livres_path.exists():
        return {"slug": slug, "status": "SKIP", "reason": "Pas de livres.py standard"}

    # Charger ARTICLES courants depuis livres.py
    ns: dict = {}
    exec(compile(livres_path.read_text(encoding="utf-8"), str(livres_path), "exec"), ns)
    orig_articles: list[dict] = [dict(a) for a in ns["ARTICLES"]]
    orig_count = len(orig_articles)
    orig_livres_text = livres_path.read_text(encoding="utf-8")
    orig_comp_text = comp_path.read_text(encoding="utf-8")

    # Récupérer exigences UE & tests du compilateur pour garantir 100 % PASS
    ex_txt = (code_dir / "exigences_ue.py").read_text(encoding="utf-8") if (code_dir / "exigences_ue.py").exists() else ""
    comp_txt = comp_path.read_text(encoding="utf-8")
    test_block = comp_txt[comp_txt.find("def run_tests"):comp_txt.find("def main")] if "def run_tests" in comp_txt else ""

    audit_full = audit_md.read_text(encoding="utf-8")
    bt_idx = audit_full.find("## Passe 2")
    bt_section = audit_full[bt_idx:] if bt_idx >= 0 else audit_full

    cur_json = json.dumps(
        [{"num": a["num"], "livre": a.get("livre", ""), "titre": a.get("titre", ""), "texte": a.get("texte", "")} for a in orig_articles],
        ensure_ascii=False,
    )

    prompt = (
        f"Tu es un ingénieur légiste. Applique les amendements Blue Team acceptés pour passer « {data['title']} » en V2.0.\n"
        f"RÈGLES STRICTES :\n"
        f"1. Retourne UNIQUEMENT un objet JSON valide (entre ```json et ```) de la forme :\n"
        f'   {{"modified_articles": [{{"num": 3, "texte": "nouveau texte complet de l\'article 3"}}], '
        f'"new_articles": [{{"livre": "Livre ...", "titre": "...", "nature": "Souverain|UE|Constitutionnel", "base": "V2.0 Red/Blue Team", "texte": "..."}}]}}\n'
        f"2. Les nouveaux articles sont ajoutés en fin de code avec numérotation séquentielle ({orig_count+1}, {orig_count+2}, ...). "
        f"Remplace toute référence interne de type « art. 29 bis » ou « art. 55 bis » par le VRAI numéro séquentiel correspondant (ex. « article {orig_count+1} »), "
        f"et ne crée AUCUN renvoi vers un numéro inexistant (> {orig_count} + nb nouveaux articles) !\n"
        f"3. IMPÉRATIF COMPILATEUR : ne supprime AUCUN mot-clé exigé par la matrice UE ni par les tests unitaires ci-dessous !\n"
        f"4. N'introduis aucun doublon de mot (ex. « de de ») ni coquille.\n\n"
        f"=== ARTICLES ACTUELS ({orig_count} articles) ===\n{cur_json}\n\n"
        f"=== EXIGENCES UE À PRÉSERVER ===\n{ex_txt[:3500]}\n\n"
        f"=== TESTS UNITAIRES À PRÉSERVER ===\n{test_block[:2500]}\n\n"
        f"=== AMENDEMENTS BLUE TEAM À INTÉGRER ===\n{bt_section[:14000]}"
    )

    client = anthropic.Anthropic(api_key=api_key)
    tot_cost = 0.0
    print(f"[{slug}] Application V2.0...", flush=True)
    patch, c1 = call_sonnet_patch(client, prompt)
    tot_cost += c1

    def apply_patch(base_arts: list[dict], p_obj: dict) -> list[dict]:
        arts = [dict(a) for a in base_arts]
        by_num = {a["num"]: a for a in arts}
        for mod in p_obj.get("modified_articles", []):
            n = int(mod["num"])
            if n in by_num and mod.get("texte"):
                by_num[n]["texte"] = mod["texte"].strip()
                if mod.get("titre"):
                    by_num[n]["titre"] = mod["titre"].strip()
        next_num = len(arts) + 1
        default_livre = arts[-1].get("livre", "Livre final")
        template_keys = set(arts[0].keys())
        for na in p_obj.get("new_articles", []):
            if not na.get("texte"):
                continue
            item = {
                "num": next_num,
                "livre": na.get("livre") or default_livre,
                "titre": na.get("titre", f"Disposition complémentaire {next_num}"),
                "nature": na.get("nature") or arts[0].get("nature", "Souverain"),
                "base": na.get("base", "V2.0 — Amendement Red/Blue Team"),
                "texte": na["texte"].strip(),
            }
            # Préserver les clés optionnelles présentes dans les anciens codes (ex. titre_section, sources_ue, etc.)
            for extra_k in template_keys - set(item.keys()):
                item[extra_k] = [] if extra_k.startswith("sources_") else ""
            arts.append(item)
            next_num += 1
        return arts

    new_articles = apply_patch(orig_articles, patch)
    write_livres_py(livres_path, new_articles, data["title"])
    update_compiler_version_and_count(comp_path, len(new_articles))
    ok, comp_out = run_compiler(comp_path)

    # 1 passe d'auto-réparation si le compilateur échoue
    if not ok:
        print(f"[{slug}] Auto-réparation compilateur : {comp_out[:240]}", flush=True)
        repair_prompt = (
            f"Le compilateur de « {data['title']} » a échoué après application du patch V2.0.\n"
            f"ERREUR COMPILATEUR :\n{comp_out}\n\n"
            f"Corrige UNIQUEMENT les articles en cause dans le JSON (en préservant les amendements V2.0 et tous les mots-clés/tests).\n"
            f"Retourne un objet JSON {{\"modified_articles\": [{{\"num\": X, \"texte\": \"...\"}}]}}.\n"
            f"Articles actuels ({len(new_articles)}) :\n"
            + json.dumps([{"num": a["num"], "texte": a["texte"]} for a in new_articles], ensure_ascii=False)
        )
        rep_patch, c2 = call_sonnet_patch(client, repair_prompt)
        tot_cost += c2
        by_num = {a["num"]: a for a in new_articles}
        for mod in rep_patch.get("modified_articles", []):
            n = int(mod["num"])
            if n in by_num and mod.get("texte"):
                by_num[n]["texte"] = mod["texte"].strip()
        write_livres_py(livres_path, new_articles, data["title"])
        ok, comp_out = run_compiler(comp_path)

    if not ok:
        # Rollback propre pour ne jamais laisser un code en FAIL !
        livres_path.write_text(orig_livres_text, encoding="utf-8")
        comp_path.write_text(orig_comp_text, encoding="utf-8")
        run_compiler(comp_path)
        print(f"[{slug}] ROLLBACK (échec compilateur persistant) : {comp_out[:240]}", flush=True)
        return {"slug": slug, "status": "ROLLBACK", "cost_usd": round(tot_cost, 4), "error": comp_out[:400]}

    print(f"[{slug}] V2.0 PASS ({orig_count}->{len(new_articles)} art.) | Coût: ${tot_cost:.4f}", flush=True)
    return {
        "slug": slug,
        "status": "PASS",
        "old_v1_articles": orig_count,
        "new_v2_articles": len(new_articles),
        "cost_usd": round(tot_cost, 4),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--targets", choices=["top10", "all49"], default="top10")
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()

    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        print("ERREUR: ANTHROPIC_API_KEY manquant")
        return 1

    if args.targets == "top10":
        slugs = TOP_10
    else:
        slugs = sorted(
            p.name
            for p in PROJECT_ROOT.glob("code_*_minimal")
            if p.is_dir() and p.name != "code_travail_minimal" and find_audit_md(p.name)
        )

    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(integrate_one, s, api_key): s for s in slugs}
        for f in as_completed(futs):
            results.append(f.result())

    ok_cnt = sum(1 for r in results if r["status"] in ("PASS", "ALREADY_V2"))
    tot_cost = round(sum(r.get("cost_usd", 0.0) for r in results), 4)
    print(f"\nINTÉGRATION V2.0 ({args.targets}) : {ok_cnt}/{len(slugs)} PASS | Coût: ${tot_cost:.4f}", flush=True)
    for r in sorted(results, key=lambda x: x["slug"]):
        if r["status"] not in ("PASS", "ALREADY_V2"):
            print(f"  ! {r['slug']} : {r['status']} — {r.get('error') or r.get('reason')}")
    return 0 if ok_cnt == len(slugs) else 1


if __name__ == "__main__":
    sys.exit(main())
