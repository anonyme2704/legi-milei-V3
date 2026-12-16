# -*- coding: utf-8 -*-
"""Round 4 — Extrait 10 000 décisions RÉCENTES (2023–2026) via l'API PISTE / Judilibre
(Cour de cassation + Cours d'appel + Tribunaux judiciaires & de commerce),
strictement disjointes des Rounds 1, 2 et 3, couvrant les 50 codes minimaux.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys
import threading
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

import requests
from dotenv import load_dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
load_dotenv(PROJECT_ROOT / ".env")

from scripts.extract_mass_jurisprudence_r2 import CODE_PATTERNS

R1_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_50_codes.json"
R2_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_r2_5000.json"
R3_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_r3_recent_2020_2026.json"
OUT_JSON = PROJECT_ROOT / "data" / "mass_jurisprudence_r4_judilibre_2023_2026_10k.json"

ENDPOINTS = {
    "sandbox": {
        "oauth": "https://sandbox-oauth.piste.gouv.fr/api/oauth/token",
        "api": "https://sandbox-api.piste.gouv.fr/cassation/judilibre/v1.0",
    },
    "production": {
        "oauth": "https://oauth.piste.gouv.fr/api/oauth/token",
        "api": "https://api.piste.gouv.fr/cassation/judilibre/v1.0",
    },
}

JUR_LABELS = {
    "cc": "Cour de cassation",
    "ca": "Cour d'appel",
    "tj": "Tribunal judiciaire",
    "tcom": "Tribunal de commerce",
}


class JudilibreFetcher:
    def __init__(self, max_rps: float = 8.0) -> None:
        self.env = os.getenv("PISTE_ENV", "sandbox").strip().lower()
        self.client_id = os.getenv("PISTE_CLIENT_ID", "").strip()
        self.client_secret = os.getenv("PISTE_CLIENT_SECRET", "").strip()
        self.oauth_url = ENDPOINTS[self.env]["oauth"]
        self.api_base = ENDPOINTS[self.env]["api"]
        self._tok = ""
        self._tok_exp = 0.0
        self._tok_lock = threading.Lock()
        self._rate_lock = threading.Lock()
        self._min_interval = 1.0 / max(1.0, max_rps)
        self._last = 0.0
        self._tls = threading.local()

    def _sess(self) -> requests.Session:
        s = getattr(self._tls, "s", None)
        if s is None:
            s = requests.Session()
            self._tls.s = s
        return s

    def _token(self, force: bool = False) -> str:
        with self._tok_lock:
            now = time.time()
            if not force and self._tok and now < self._tok_exp - 120:
                return self._tok
            r = requests.post(
                self.oauth_url,
                data={
                    "grant_type": "client_credentials",
                    "client_id": self.client_id,
                    "client_secret": self.client_secret,
                    "scope": "openid",
                },
                timeout=20,
            )
            r.raise_for_status()
            d = r.json()
            self._tok = d["access_token"]
            self._tok_exp = now + float(d.get("expires_in", 3600))
            return self._tok

    def _throttle(self) -> None:
        with self._rate_lock:
            now = time.monotonic()
            wait = self._min_interval - (now - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.monotonic()

    def search_page(self, query: str, page: int, page_size: int = 50, date_start: str = "2023-01-01") -> dict:
        for attempt in range(4):
            tok = self._token(force=(attempt > 0))
            self._throttle()
            try:
                r = self._sess().get(
                    f"{self.api_base}/search",
                    headers={"Authorization": f"Bearer {tok}"},
                    params={
                        "query": f'"{query}"',
                        "exact": "true",
                        "jurisdiction": ["cc", "ca", "tj", "tcom"],
                        "date_start": date_start,
                        "sort": "scorepub",
                        "order": "desc",
                        "page_size": page_size,
                        "page": page,
                        "resolve_references": "true",
                    },
                    timeout=30,
                )
            except Exception:
                time.sleep(1.5 * (attempt + 1))
                continue
            if r.status_code == 200:
                return r.json()
            if r.status_code == 401:
                self._token(force=True)
                continue
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(min(8.0, 1.5 * (2 ** attempt)))
                continue
            return {"results": [], "total": 0}
        return {"results": [], "total": 0}


def build_excerpt(item: dict) -> str:
    parts: list[str] = []
    themes = item.get("themes") or []
    if themes:
        parts.append("Thèmes : " + " ; ".join(str(t) for t in themes[:6]))
    summary = (item.get("summary") or "").strip()
    if summary:
        parts.append("Sommaire : " + summary)
    hl = item.get("highlights") or {}
    if isinstance(hl, dict):
        for k, vals in hl.items():
            if isinstance(vals, list):
                cleaned = [re.sub(r"</?em>", "", str(v)).strip() for v in vals[:3]]
                if cleaned:
                    parts.append("Extrait : " + " ... ".join(cleaned))
    elif isinstance(hl, list):
        cleaned = [re.sub(r"</?em>", "", str(v)).strip() for v in hl[:4]]
        if cleaned:
            parts.append("Extrait : " + " ... ".join(cleaned))
    txt = re.sub(r"\s+", " ", " | ".join(parts)).strip()
    return txt[:1350]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--target", type=int, default=10000)
    ap.add_argument("--date-start", default="2023-01-01")
    args = ap.parse_args()

    client = JudilibreFetcher(max_rps=8.0)
    if args.probe:
        res = client.search_page("code du travail", page=0, page_size=3, date_start=args.date_start)
        print(f"ENV={client.env} | total={res.get('total')} | results={len(res.get('results', []))}")
        if res.get("results"):
            it = res["results"][0]
            print("KEYS:", list(it.keys()))
            print("DATE:", it.get("decision_date"), "JUR:", it.get("jurisdiction"), "NUM:", it.get("number"))
            print("EXCERPT:", build_excerpt(it)[:500])
        return 0

    # Load seen refs from R1 + R2 + R3
    seen_ids: set[str] = set()
    for p in (R1_JSON, R2_JSON, R3_JSON):
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            for slug, lst in d.get("cases_by_code", {}).items():
                for c in lst:
                    seen_ids.add(f"{c.get('date','')}:{c.get('ref','')[:60]}")

    # Compute per-code quotas scaling proportionally to reach ~10,000
    base_sum = sum(q for _, _, q in CODE_PATTERNS)
    scale = (args.target * 1.15) / max(1, base_sum)
    quotas = {slug: min(550, max(80, int(q * scale))) for slug, _, q in CODE_PATTERNS}

    by_code: dict[str, list[dict]] = defaultdict(list)
    global_seen_jids: set[str] = set()
    lock = threading.Lock()

    def fetch_code(entry: tuple[str, list[str], int]) -> tuple[str, int]:
        slug, patterns, _ = entry
        quota = quotas[slug]
        collected: list[dict] = []
        for pat in patterns:
            if len(collected) >= quota:
                break
            max_pages = min(14, (quota // 40) + 2)
            for page in range(max_pages):
                if len(collected) >= quota:
                    break
                data = client.search_page(pat, page=page, page_size=50, date_start=args.date_start)
                items = data.get("results") or []
                if not items:
                    break
                for it in items:
                    if len(collected) >= quota:
                        break
                    jid = str(it.get("id") or "")
                    dt = str(it.get("decision_date") or "")[:10]
                    num = str(it.get("number") or jid[:20])
                    jur = JUR_LABELS.get(str(it.get("jurisdiction") or "").lower(), str(it.get("jurisdiction") or "Judilibre"))
                    chamber = str(it.get("chamber") or "").strip()
                    ref = f"{jur}{' (' + chamber + ')' if chamber else ''} n° {num}"
                    excerpt = build_excerpt(it)
                    if len(excerpt) < 120:
                        continue
                    dedup_key = f"{dt}:{ref[:60]}"
                    with lock:
                        if jid in global_seen_jids or dedup_key in seen_ids:
                            continue
                        global_seen_jids.add(jid)
                        seen_ids.add(dedup_key)
                    collected.append({
                        "id": f"R4-{slug[:8]}-{len(collected)+1:03d}",
                        "judilibre_id": jid,
                        "source": f"{jur} (Judilibre 2023-2026)",
                        "date": dt,
                        "ref": ref[:110],
                        "excerpt": excerpt,
                    })
                if len(items) < 50:
                    break
        by_code[slug] = collected
        return slug, len(collected)

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(fetch_code, e) for e in CODE_PATTERNS]
        for fut in as_completed(futs):
            slug, cnt = fut.result()
            print(f"  [OK] {slug:34s} : {cnt:4d} arrêts 2023-2026", flush=True)

    # Trim proportionally if > target + 250
    total = sum(len(v) for v in by_code.values())
    if total > args.target:
        ratio = args.target / total
        for slug in list(by_code.keys()):
            keep = max(1, int(len(by_code[slug]) * ratio))
            by_code[slug] = by_code[slug][:keep]
        total = sum(len(v) for v in by_code.values())

    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "period": f"{args.date_start[:4]}-2026",
        "source": "PISTE / Judilibre API (Cour de cassation, Cours d'appel, TJ, TCom)",
        "total_cases": total,
        "codes_covered": sum(1 for v in by_code.values() if v),
        "counts_by_code": {k: len(v) for k, v in sorted(by_code.items()) if v},
        "cases_by_code": {k: v for k, v in sorted(by_code.items()) if v},
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nEXTRACTION ROUND 4 (JUDILIBRE 2023-2026) OK : {total:,} arrêts sur {payload['codes_covered']}/50 codes en {time.time()-t0:.1f}s -> {OUT_JSON}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
