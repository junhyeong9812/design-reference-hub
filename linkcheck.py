#!/usr/bin/env python3
"""raw/ 아래 수집 JSON에 나온 모든 URL의 생존 여부와 iframe 임베드 가능 여부를 검사해 raw/linkcheck.json 에 쌓는다.

쓰는 법: python3 linkcheck.py          이미 검사한 URL은 건너뛴다
        python3 linkcheck.py --retry  응답이 없었던 URL(status 0, 5xx)만 다시 검사한다
외부 사이트에 GET 요청을 보낸다(브라우저 User-Agent, 본문은 버린다).
"""
import json
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAW = Path(__file__).resolve().parent / "raw"
OUT = RAW / "linkcheck.json"
SKIP = {"linkcheck.json", "build-report.json", "info.json"}
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
# 단순화: 한 호스트에 요청이 몰리면 타임아웃이 난다(openlibrary.org 실측) — 호스트별 속도 제한 없이 --retry 로 다시 돈다. 같은 호스트 URL이 수백 개로 늘면 호스트별 간격을 둔다.
WORKERS = 24


def collect():
    urls = set()

    def walk(v):
        if isinstance(v, str):
            if re.match(r"https?://\S+$", v):
                urls.add(v)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)

    for p in RAW.rglob("*.json"):
        if p.name in SKIP or p.parent.name == "patches":
            continue
        walk(json.loads(p.read_text(encoding="utf-8")))
    return sorted(urls)


def check(url):
    try:
        p = subprocess.run(
            ["curl", "-sS", "-L", "--max-time", "25", "--connect-timeout", "10", "--max-redirs", "8", "-A", UA,
             "-H", "Accept: text/html,*/*;q=0.8", "-H", "Accept-Language: ko,en;q=0.8", "-o", "/dev/null", "-D", "-",
             "-w", "\n__CODE__%{http_code} %{url_effective}", "--", url],
            capture_output=True, text=True, errors="replace", timeout=45)
    except Exception as e:  # 타임아웃 등 — 결과에 남겨 드러낸다
        return url, {"status": 0, "err": type(e).__name__, "frame": "unknown"}
    out = p.stdout
    m = re.search(r"__CODE__(\d+) (\S*)", out)
    code = int(m.group(1)) if m else 0
    blocks = [b for b in re.split(r"\r?\n\r?\n", out.split("__CODE__")[0]) if b.strip().startswith("HTTP/")]
    hdr = blocks[-1].lower() if blocks else ""  # 리다이렉트를 따라간 마지막 응답의 헤더
    frame = "ok"
    xfo = re.search(r"^x-frame-options:\s*(.+)$", hdr, re.M)
    if xfo and re.search(r"deny|sameorigin", xfo.group(1)):
        frame = "blocked"
    for csp in re.findall(r"^content-security-policy:\s*(.+)$", hdr, re.M):
        fa = re.search(r"frame-ancestors([^;]*)", csp)
        if fa and "*" not in fa.group(1).split():
            frame = "blocked"
    if code == 0 or code >= 400:
        frame = "unknown"
    r = {"status": code, "frame": frame}
    if code == 0:
        r["err"] = (p.stderr or "").strip()[:120]
    return url, r


def main():
    res = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    urls = collect()
    if "--retry" in sys.argv:
        todo = [u for u in urls if u in res and (res[u]["status"] == 0 or res[u]["status"] >= 500)]
    else:
        todo = [u for u in urls if u not in res]
    print(f"URL {len(urls)}개 중 {len(todo)}개 검사")
    with ThreadPoolExecutor(6 if "--retry" in sys.argv else WORKERS) as ex:
        for u, r in ex.map(check, todo):
            res[u] = r
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
    now = [res[u] for u in urls if u in res]
    kind = Counter("정상" if 200 <= r["status"] < 400 else "무응답" if r["status"] == 0 else "없음(404·410)" if r["status"] in (404, 410) else "거절(봇 차단 등)" for r in now)
    print(dict(kind), "| 임베드:", dict(Counter(r["frame"] for r in now)))


if __name__ == "__main__":
    main()
