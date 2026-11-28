#!/usr/bin/env python3
"""raw/ 의 수집 JSON을 합쳐 주제별 HTML(단독 파일)과 Markdown을 만든다.

쓰는 법: python3 build.py   (먼저 python3 linkcheck.py 로 raw/linkcheck.json 을 갱신한다)
        python3 build.py --public <출력 폴더>   공개용 출력: 원본 화면 캡처(captures/)를 싣지 않고, 페이지·md·data/ 와
        공개할 스크립트·스타일(PUBLIC_COPY)과 public/ 의 README 등을 그 폴더에 쓴다. raw/build-report.json 은 쓰지 않는다.
HTML·Markdown은 이 스크립트의 산출물이다. 내용을 고치려면 raw/ 의 JSON이나 raw/patches/ 의 치환 목록을 고치고 다시 만든다.
"""
import json
import os
import re
import shutil
import sys
from collections import Counter, OrderedDict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
TODAY = date.today().isoformat()

# 공개용 출력(--public). 인자가 없으면 OUT = ROOT 이고 원래 빌드와 같다.
PUBLIC = None
if "--public" in sys.argv[1:]:
    _i = sys.argv.index("--public")
    if _i + 1 >= len(sys.argv):
        sys.exit("--public 뒤에 출력 폴더를 적는다")
    PUBLIC = Path(sys.argv[_i + 1]).resolve()
    if PUBLIC == ROOT or ROOT in PUBLIC.parents or PUBLIC in ROOT.parents:
        sys.exit(f"공개용 출력 폴더는 이 폴더({ROOT}) 밖의 따로 된 폴더여야 한다: {PUBLIC}")
OUT = PUBLIC or ROOT
# 공개용 출력에 그대로 복사하는 것(이 밖의 원본 — raw/ · captures/ · tools/ — 은 복사하지 않는다)
PUBLIC_COPY = ["build.py", "linkcheck.py", "template.html", "modules/*"]
PUBLIC_EXTRA = ROOT / "public"  # README.md · .gitignore · .nojekyll — 공개 폴더의 루트로 복사한다
PUBLIC_NO_CAPTURE = "공개판에는 원본 화면 캡처를 싣지 않았습니다. 지금의 원본은 사이트 이름 아래 \"구성·설계 지침·접근성·출처\"의 원본 사이트 링크로 볼 수 있고, 사이트는 계속 바뀌므로 관찰한 날의 모습과 다를 수 있습니다."
REPORT = {"missing": [], "topics": {}, "patches": {}, "links": {}, "notes": []}

# ---------------------------------------------------------------- 읽기·치환

URL_KEYS = {"url", "u", "source_url", "evidence_url", "evidence"}

# 파일끼리 달랐던 표기를 하나로 맞춘다(뜻이 하나뿐인 낱말만).
GLOBAL_WORDS = [
    ("다크모드", "다크 모드"),
    ("다크패턴", "다크 패턴"),
    ("네비게이션", "내비게이션"),
    ("마이크로 인터랙션", "마이크로인터랙션"),
    ("그라데이션", "그라디언트"),
    ("디렉토리", "디렉터리"),
]


PHRASES = json.loads((RAW / "phrases.json").read_text(encoding="utf-8")) if (RAW / "phrases.json").exists() else []
PHRASE_HITS = Counter()


def prose(v):
    """문장 속 일부 표현을 고친다(raw/phrases.json — 완성 문서를 어색한 표현 표로 검색해 찾은 것)."""
    if isinstance(v, str):
        for a, b in GLOBAL_WORDS:
            v = v.replace(a, b)
        for e in PHRASES:
            if e["before"] in v:
                PHRASE_HITS[e["before"]] += v.count(e["before"])
                v = v.replace(e["before"], e["after"])
        return v
    if isinstance(v, list):
        return [prose(x) for x in v]
    return v


def load(rel):
    p = RAW / rel
    if not p.exists():
        REPORT["missing"].append(rel)
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def load_patches():
    table = {}
    for p in sorted((RAW / "patches").glob("*.json")):
        for e in json.loads(p.read_text(encoding="utf-8")):
            table.setdefault(e["file"], {})[e["before"]] = e["after"]
    return table


PATCHES = load_patches() if (RAW / "patches").exists() else {}

# 모듈 파일(raw/modules/**) 의 글자 일부를 바꾸는 목록 — raw/patches/code/*.json: {"file": raw 기준 경로 또는 "*", "before", "after", "why"}.
# 위 PATCHES(값 전체 치환)는 모듈 파일에 닿지 않는다. 예시 연락처(전화번호·이메일)처럼 코드 속 글자를 바꿀 때 쓴다.
CODE_PATCHES = [e for p in sorted((RAW / "patches" / "code").glob("*.json")) for e in json.loads(p.read_text(encoding="utf-8"))] if (RAW / "patches" / "code").exists() else []
CODE_PATCH_HITS = {}  # (목록 번호, 파일) → 바꾼 곳 수 — 같은 파일을 여러 번 읽어도 한 번으로 센다


def read_module_file(fp):
    """모듈 JSON 파일을 읽어 CODE_PATCHES 를 적용한 뒤 파싱하고, 로고 · 소셜 링크의 도형 규칙(logo_shapes)을 적용한다."""
    raw_text = text = fp.read_text(encoding="utf-8")
    rel = fp.relative_to(RAW).as_posix()
    for n, e in enumerate(CODE_PATCHES):
        if e["file"] in ("*", rel) and e["before"] in text:
            CODE_PATCH_HITS[(n, rel)] = text.count(e["before"])
            text = text.replace(e["before"], e["after"])
    d = json.loads(text)
    orig = json.loads(raw_text) if text != raw_text else d
    om = {m.get("id"): m for m in orig.get("modules") or []} if isinstance(orig, dict) else {}
    for m in (d.get("modules") or []) if isinstance(d, dict) else []:
        logo_shapes(m, (om.get(m.get("id")) or {}).get("html") or "")
    return d


# ---------------------------------------------------------------- 로고 · 소셜 링크의 도형
# 모듈의 HTML 판과 React 판(react_tailwind)의 SVG 가운데 로고 그림을 일반 도형으로 바꾼다. 위 코드 치환 뒤에 차례로:
#  1) raw/patches/shapes/*.json({"sig": 도형 서명, "kind", "why"}) 의 서명과 같은 SVG — 모든 모듈의 두 판
#  2) 글자 · aria-label 이 플랫폼 이름인 링크 · 단추 안의 SVG — 모양과 상관없이 플랫폼마다 정한 도형(SOCIAL)
#  3) React 판: 원본 HTML 에서 바뀐 SVG 의 도형을 (부분 집합으로) 가진 SVG — HTML 판이 바뀐 도형과 같은 도형으로
# 그 뒤 React 판에만 있는 도형(HTML 판의 어느 SVG 에도 다 들어 있지 않은 것)을 모아 둔다(SHAPE_LOG) — main 이 허용 목록과 견주고, 공개용 빌드는 밖의 것이 있으면 멈춘다.
SVG_RE = re.compile(r"<svg\b.*?</svg>", re.S)
SHAPE_EL = re.compile(r"<(path|rect|circle|ellipse|polygon|polyline|line|text)\b([^>]*)")
SHAPE_GEOM = ("d", "points", "x", "y", "cx", "cy", "r", "rx", "ry", "width", "height", "x1", "y1", "x2", "y2")
NUM_RE = re.compile(r"-?\d*\.?\d+(?:e-?\d+)?")
SHAPE_RULES = {e["sig"]: e for p in sorted((RAW / "patches" / "shapes").glob("*.json")) for e in json.loads(p.read_text(encoding="utf-8"))} if (RAW / "patches" / "shapes").exists() else {}
# React 판에만 있어도 되는 도형: raw/patches/check/*.json {"id": 모듈 id, "sig": 도형 서명, "why"}
RT_ONLY_ALLOW = {(e["id"], e["sig"]): e["why"] for p in sorted((RAW / "patches" / "check").glob("*.json")) for e in json.loads(p.read_text(encoding="utf-8"))} if (RAW / "patches" / "check").exists() else {}
# 모듈 id → {"rules": Counter(서명), "social": Counter((플랫폼, 판)), "carried": React 판으로 옮긴 수, "rt_only": [(서명, 단순 도형 하나인가)], "note"} — 같은 파일을 두 번 읽어도 한 번으로 센다
SHAPE_LOG = {}
# 플랫폼 이름(소문자로 견준다) → 일반 도형. 앞서 손으로 바꾼 대응(Instagram 마름모 · YouTube 육각형 · Facebook 원 · LinkedIn 둥근 네모 · TikTok 세모 …)을 따른다.
SOCIAL = [("구글 플레이", r"구글 ?플레이|google ?play|플레이 ?스토어|play ?store", "diamond"), ("앱 스토어", r"앱 ?스토어|app ?store", "circle"),
          ("인스타그램", r"인스타그램|인스타|instagram", "diamond"), ("유튜브", r"유튜브|youtube", "hexagon"), ("링크드인", r"링크드인|linkedin", "roundsq"),
          ("페이스북", r"페이스북|facebook", "circle"), ("엑스 · 트위터", r"트위터|twitter|x\.com|^(?:x|엑스)(?:\s*[(（].*)?$|^엑스\b|\(엑스\)|\bx\s*\(구", "triangle"),
          ("틱톡", r"틱톡|tiktok", "triangle"), ("깃허브", r"깃허브|github", "circle"), ("트위치", r"트위치|twitch", "diamond"), ("디스코드", r"디스코드|discord", "hexagon"),
          ("카카오", r"카카오|kakao", "circle"), ("네이버", r"네이버|naver", "roundsq"), ("텔레그램", r"텔레그램|telegram", "triangle"), ("왓츠앱", r"왓츠앱|whatsapp", "circle"),
          ("핀터레스트", r"핀터레스트|pinterest", "circle"), ("스레드", r"^스레드$|threads", "diamond"), ("레딧", r"레딧|reddit", "circle")]
SHAPE_STYLE_SKIP = {"d", "cx", "cy", "r", "x", "y", "width", "height", "rx", "ry", "points", "x1", "x2", "y1", "y2", "transform", "fill-rule", "fillRule",
                    "clip-rule", "clipRule", "pathLength", "stroke-dasharray", "strokeDasharray", "stroke-dashoffset", "strokeDashoffset", "mask", "clip-path", "clipPath"}
ATTR_RE = re.compile(r"""\s([\w:-]+)=("[^"]*"|'[^']*'|\{\{.*?\}\}|\{[^}]*\})""", re.S)


def shape_els(svg):
    """SVG 안 도형 요소마다 '태그(좌표 속성=정규화한 값,…)'. 색 · 선 · class 는 보지 않는다(HTML 과 JSX 의 꼴 차이를 지운다)."""
    out = []
    for tag, attrs in SHAPE_EL.findall(svg):
        a = []
        for g in SHAPE_GEOM:
            m = re.search(r"\s" + g + r'=(?:"([^"]*)"|\{"?([^"}]*)"?\})', attrs)
            if m:
                v = m.group(1) if m.group(1) is not None else m.group(2)
                a.append(g + "=" + NUM_RE.sub(lambda n: "%g" % float(n.group(0)), v.replace(",", " ")).strip())
        if tag == "path" and len(a) == 1 and a[0].startswith("d="):  # 경로는 절대 M 마다 하위 경로로 — React 판이 원본의 일부만 그린 것을 잡는다
            out += ["path(d=" + p.strip() + ")" for p in re.split(r"(?=M)", a[0][2:]) if p.strip()]
            continue
        out.append(tag + "(" + ",".join(a) + ")")
    out += ["T:" + t.strip() for t in re.findall(r"<text\b[^>]*>([^<]*)<", svg) if t.strip()]
    return out


def shape_sig(svg):
    return " ".join(shape_els(svg))


def svg_dynamic(svg):
    """JSX 식으로 그리는 SVG(map · 조건 · 템플릿 글자) — 글자로는 도형을 알 수 없다."""
    inner = re.sub(r'=\{(?:"[^"]*"|-?[\d.]+)\}', "", svg.split(">", 1)[-1])
    return "${" in svg or "{" in inner


def shape_kind(svg):
    """SVG 가 일반 도형 하나뿐이면 그 종류, 아니면 None."""
    els = [e for e in shape_els(svg) if not e.startswith("T:")]
    if len(els) != 1 or "T:" in shape_sig(svg):
        return None
    e = els[0]
    if e.startswith(("circle(", "ellipse(")):
        return "circle"
    if e.startswith("rect("):
        rx, h = re.search(r"rx=([\d.]+)", e), re.search(r"height=([\d.]+)", e)
        return "pill" if rx and h and float(rx.group(1)) * 2 >= float(h.group(1)) * 0.99 else "roundsq"
    if e.startswith("polygon("):
        return {3: "triangle", 4: "diamond", 6: "hexagon"}.get(len(NUM_RE.findall(e)) // 2)
    return None


def _f(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


def generic_svg(svg, kind):
    """SVG 의 여는 태그(크기 · class · 접근성 속성)를 두고 안을 일반 도형 하나로 바꾼다. 첫 도형의 색 · 선 속성을 옮긴다(HTML · JSX 꼴 그대로)."""
    root = re.match(r"<svg\b[^>]*>", svg, re.S).group(0)
    inner = svg[len(root):-len("</svg>")]
    vb = re.search(r'viewBox=(?:"([^"]*)"|\{"([^"]*)"\})', root)
    p = [float(x) for x in re.split(r"[\s,]+", (vb.group(1) or vb.group(2)).strip())] if vb else []
    if len(p) != 4:
        w = re.search(r'\swidth=(?:"(\d+(?:\.\d+)?)"|\{(\d+(?:\.\d+)?)\})', root)
        h = re.search(r'\sheight=(?:"(\d+(?:\.\d+)?)"|\{(\d+(?:\.\d+)?)\})', root)
        W = float(w.group(1) or w.group(2)) if w else 24.0
        p = [0, 0, W, float(h.group(1) or h.group(2)) if h else W]
    x0, y0, w, h = p
    first = re.search(r"<(path|circle|rect|ellipse|polygon|polyline|line)\b([^>]*?)/?>", inner, re.S)
    style = "".join(f" {k}={v}" for k, v in ATTR_RE.findall(" " + first.group(2)) if k not in SHAPE_STYLE_SKIP) if first else ""
    g = re.search(r"<g\b([^>]*)>", inner)
    if g and "fill" not in style:
        style += "".join(f" {k}={v}" for k, v in ATTR_RE.findall(" " + g.group(1)) if k in ("fill", "stroke", "stroke-width", "strokeWidth"))
    keep = "".join(re.findall(r"<title\b.*?</title>|<desc\b.*?</desc>", inner, re.S))
    if kind in ("roundsq", "circle", "diamond", "hexagon", "triangle") and w / h > 1.6:
        kind = "pill"
    cx, cy, s = x0 + w / 2, y0 + h / 2, min(w, h)
    if kind == "pill":
        hh = h * 0.56
        el = f'<rect x="{_f(x0 + w * 0.04)}" y="{_f(cy - hh / 2)}" width="{_f(w * 0.92)}" height="{_f(hh)}" rx="{_f(hh / 2)}"{style}/>'
    elif kind == "circle":
        el = f'<circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(s * 0.4)}"{style}/>'
    elif kind == "roundsq":
        a = s * 0.78
        el = f'<rect x="{_f(cx - a / 2)}" y="{_f(cy - a / 2)}" width="{_f(a)}" height="{_f(a)}" rx="{_f(a * 0.24)}"{style}/>'
    else:
        r = s * 0.42
        pts = {"diamond": [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)],
               "hexagon": [(cx + r * c, cy + r * sn) for c, sn in ((1, 0), (.5, .866), (-.5, .866), (-1, 0), (-.5, -.866), (.5, -.866))],
               "triangle": [(cx, cy - r), (cx + r * .9, cy + r * .75), (cx - r * .9, cy + r * .75)]}[kind]
        el = f'<polygon points="{" ".join(_f(a) + "," + _f(b) for a, b in pts)}"{style}/>'
    return root + keep + el + "</svg>"


def link_labels(attrs, inner):
    """링크 · 단추의 이름들(소문자): aria-label · title 과 안쪽 글자(태그 · JSX 식을 뺀 것)를 따로."""
    labs = [a or b for a, b in re.findall(r'(?:aria-label|title)=(?:"([^"]*)"|\{"([^"]*)"\})', attrs)]
    labs.append(re.sub(r"<svg\b.*?</svg>|<[^>]*>|\{[^{}]*\}", " ", inner))
    return [" ".join(x.split()).lower() for x in labs if x.strip()]


def social_platform(attrs, inner):
    labs = link_labels(attrs, inner)
    return next(((name, kind) for name, pat, kind in SOCIAL if any(re.search(pat, x) for x in labs)), None)


def social_shapes(code, side, hits):
    """플랫폼 이름의 링크 · 단추 안 SVG 를 플랫폼마다 정한 일반 도형으로(모양과 상관없이). hits[(플랫폼, 판)] 에 바꾼 수를 더한다."""
    def one(mm):
        inner = mm.group(3)
        hit = social_platform(mm.group(2), inner) if "<svg" in inner else None
        if not hit:
            return mm.group(0)
        name, kind = hit

        def sub(sm):
            sv = sm.group(0)
            if svg_dynamic(sv):
                return sv
            new = generic_svg(sv, kind)
            if shape_sig(new) == shape_sig(sv):
                return sv
            hits[(name, side)] += 1
            return new
        a, b = mm.start(3) - mm.start(0), mm.end(3) - mm.start(0)
        return mm.group(0)[:a] + SVG_RE.sub(sub, inner) + mm.group(0)[b:]
    return re.sub(r"<(a|button)\b([^>]*)>(.*?)</\1>", one, code, flags=re.S)


# 플랫폼 마크를 흉내 낸 한두 글자 · 기호(in · f · X · IG · YT · ◎ · ▶ · ♪) — 링크 · 단추의 보이는 글자가 이것뿐이면 플랫폼의 이름으로 바꾼다
SOCIAL_MARK = re.compile(r"(?i)in|f|x|ig|yt|[◎▶♪]")
SOCIAL_WORD = re.compile(r"채널|계정|네트워크|인맥|공유|팔로우|저장소")  # 이름 대신 쓴 소셜 자리의 aria-label(예 "소식 채널")


def social_marks(code, hits):
    """보이는 글자가 SOCIAL_MARK 뿐인 링크 · 단추: aria-label · title 이 플랫폼 이름(SOCIAL)이거나 소셜 자리 낱말이면 그 이름으로,
    이름이 없는 링크의 'X' 는 '엑스'로. 재생 · 위치 같은 다른 뜻의 기호는 그대로 둔다. hits[이름] 에 바꾼 수를 더한다."""
    def one(mm):
        tag, attrs, inner = mm.groups()
        vis = " ".join(re.sub(r"<svg\b.*?</svg>|<[^>]*>|\{[^{}]*\}", " ", inner).split())
        if not SOCIAL_MARK.fullmatch(vis):
            return mm.group(0)
        labs = [a or b for a, b in re.findall(r'(?:aria-label|title)=(?:"([^"]*)"|\{"([^"]*)"\})', attrs)]
        lab = labs[0].strip() if labs else ""
        if lab and (SOCIAL_MARK.fullmatch(lab) or lab.lower() == "x"):
            name = "엑스"
        elif lab and (any(re.search(p, lab.lower()) for _, p, _ in SOCIAL) or SOCIAL_WORD.search(lab)):
            name = lab
        elif not lab and tag == "a" and vis.lower() == "x":
            name = "엑스"
        else:
            return mm.group(0)
        parts, done = re.split(r"(<svg\b.*?</svg>)", inner, flags=re.S), False
        for n, p in enumerate(parts):
            if not done and not p.startswith("<svg"):
                parts[n], k = re.subn(r"(^|>)(\s*)" + re.escape(vis) + r"(\s*)(<|$)", lambda x: x.group(1) + x.group(2) + name + x.group(3) + x.group(4), p, count=1)
                done = bool(k)
        if not done:
            return mm.group(0)
        hits[name] += 1
        return mm.group(0)[:mm.start(3) - mm.start(0)] + "".join(parts) + mm.group(0)[mm.end(3) - mm.start(0):]
    return re.sub(r"<(a|button)\b([^>]*)>(.*?)</\1>", one, code, flags=re.S)


def logo_shapes(m, orig_html):
    """한 모듈에 위 세 규칙을 적용하고 React 판에만 남은 도형을 SHAPE_LOG 에 적는다."""
    h, rt = m.get("html") or "", m.get("react_tailwind") or ""
    if not isinstance(h, str) or not isinstance(rt, str):
        return
    log = SHAPE_LOG[m.get("id") or ""] = {"rules": Counter(), "social": Counter(), "marks": Counter(), "carried": 0, "rt_only": [], "note": ""}
    h, rt = social_marks(h, log["marks"]), social_marks(rt, log["marks"])
    if rt:
        m["react_tailwind"] = rt

    def rules(code):
        def sub(sm):
            e = SHAPE_RULES.get(shape_sig(sm.group(0)))
            if not e or svg_dynamic(sm.group(0)):
                return sm.group(0)
            log["rules"][e["sig"]] += 1
            return generic_svg(sm.group(0), e["kind"])
        return SVG_RE.sub(sub, code)

    m["html"] = h = social_shapes(rules(h), "html", log["social"])
    if not rt:
        return
    rt = social_shapes(rules(rt), "rt", log["social"])
    O, N = SVG_RE.findall(orig_html or h), SVG_RE.findall(h)
    pairs = []
    if len(O) == len(N):
        pairs = [(set(shape_els(o)), shape_kind(n)) for o, n in zip(O, N) if shape_sig(o) != shape_sig(n) and shape_kind(n)]
    else:
        log["note"] = "코드 치환 뒤 HTML 판의 SVG 수가 달라 React 판으로 도형을 옮기지 않음"
    hsets = [set(shape_els(x)) for x in N]

    def in_html(els):  # HTML 판의 어느 SVG 가 이 도형들을 모두 가졌는가
        return any(set(els) <= x for x in hsets)

    def carry(sm):
        sv = sm.group(0)
        els = shape_els(sv)
        if not els or in_html(els) or svg_dynamic(sv):
            return sv
        for oe, kind in pairs:
            if set(els) <= oe:
                log["carried"] += 1
                return generic_svg(sv, kind)
        return sv
    m["react_tailwind"] = rt = SVG_RE.sub(carry, rt)
    for sv in SVG_RE.findall(rt):
        s = shape_sig(sv)
        if s and not in_html(shape_els(sv)) and not svg_dynamic(sv):
            log["rt_only"].append((s, shape_kind(sv) is not None))


def patched(rel):
    """파일을 읽어 치환 목록(값 전체가 before와 같은 문자열 → after)과 공통 표기를 적용한다."""
    data = load(rel)
    if data is None:
        return None
    table = PATCHES.get(rel, {})
    used = Counter()

    def walk(v, key=None):
        if isinstance(v, str):
            if key in URL_KEYS or v.startswith("http"):
                return v
            if v in table:
                used[v] += 1
                v = table[v]
            return prose(v)
        if isinstance(v, list):
            return [walk(x, key) for x in v]
        if isinstance(v, dict):
            return {k: walk(x, k) for k, x in v.items()}
        return v

    out = walk(data)
    unmatched = [b for b in table if b not in used]
    REPORT["patches"][rel] = {"entries": len(table), "replaced_values": sum(used.values()), "unmatched": len(unmatched)}
    if unmatched:
        REPORT["notes"].append(f"치환 before가 원본에 없음: {rel} {len(unmatched)}건 — 예: {unmatched[0][:60]}")
    return out


LINKS = json.loads((RAW / "linkcheck.json").read_text(encoding="utf-8")) if (RAW / "linkcheck.json").exists() else {}


def link_state(url):
    """ok | bot(응답은 왔지만 거절) | slow(무응답) | dead(주소 없음·404) | unk(검사 안 함)"""
    r = LINKS.get(url)
    if r is None:
        return "unk"
    s = r.get("status", 0)
    if 200 <= s < 400:
        return "ok"
    if s in (404, 410) or (s == 0 and "resolve host" in r.get("err", "")):
        return "dead"
    return "slow" if s == 0 else "bot"


def embeddable(url):
    r = LINKS.get(url)
    return bool(r) and link_state(url) == "ok" and r.get("frame") == "ok"


def norm_url(u):
    u = re.sub(r"^https?://(www\.)?", "", u.strip().lower())
    return u.rstrip("/")


def live_links(lst, name_key="name", url_key="url"):
    """기법·지침에 딸린 링크 목록에서 죽은 주소를 뺀다."""
    out = []
    for x in lst or []:
        if not isinstance(x, dict):
            continue
        u = x.get(url_key) or ""
        if u and link_state(u) == "dead":
            REPORT["links"]["dropped_sublinks"] = REPORT["links"].get("dropped_sublinks", 0) + 1
            continue
        n = x.get(name_key) or x.get("title") or u
        why = x.get("why")
        out.append({"n": f"{n} — {why}" if why else n, "u": u})
    return out


def blk(label, p=None, ul=None, links=None):
    if p:
        return {"l": label, "p": p}
    if ul:
        return {"l": label, "ul": [x for x in ul if x]}
    if links:
        return {"l": label, "links": links}
    return None


def body(*blocks):
    return [b for b in blocks if b and (b.get("p") or b.get("ul") or b.get("links"))]


def primary_url(item, key="url"):
    """항목의 대표 링크. 죽은 주소면 링크를 떼고 표시를 남긴다(항목은 남긴다)."""
    u = item.get(key) or ""
    if u and link_state(u) == "dead":
        REPORT["links"]["dead_primary"] = REPORT["links"].get("dead_primary", 0) + 1
        return None, True
    return (u or None), False


# ---------------------------------------------------------------- 주제별 변환

REF_FILES = [
    ("refs/web-galleries.json", "웹 갤러리·어워드"),
    ("refs/app-ui.json", "앱·제품 UI"),
    ("refs/specialized.json", "업종·페이지·섹션별 갤러리"),
    ("refs/responsive-interaction.json", "반응형·인터랙션·3D"),
    ("refs/systems-assets.json", "디자인 시스템·자산"),
    ("refs/community-regional.json", "커뮤니티·지역별"),
    ("refs/exemplars-product.json", "모범 사례(실제 사이트·앱)"),
    ("refs/exemplars-brand.json", "모범 사례(실제 사이트·앱)"),
]
REGION = {"global": "전세계", "kr": "한국", "jp": "일본", "cn": "중국", "tw": "대만", "hk": "홍콩", "us": "미국", "eu": "유럽", "uk": "영국",
          "de": "독일", "fr": "프랑스", "in": "인도", "ca": "캐나다", "it": "이탈리아", "br": "브라질", "latam": "중남미", "au": "호주",
          "sg": "싱가포르", "nl": "네덜란드", "se": "스웨덴", "es": "스페인", "mena": "중동·북아프리카", "za": "남아공", "fi": "핀란드", "ru": "러시아"}
PLATFORM = {"web": "웹", "mobile": "모바일", "both": "웹+모바일"}
PRICING = {"free": "무료", "freemium": "일부 유료", "paid": "유료", "unknown": "미확인"}


def build_refs():
    items, seen, cat_group = [], {}, {}
    sidx = site_index()
    stat = Counter()
    sources = list(REF_FILES) + [("supp/refs-supp.json", None)]
    for rel, big in sources:
        data = patched(rel)
        if data is None:
            continue
        for x in data:
            stat["raw"] += 1
            url = (x.get("url") or "").strip()
            cat = x.get("category") or "기타"
            if big:
                cat_group.setdefault(cat, big)
            g_big = big or cat_group.get(cat) or ("모범 사례(실제 사이트·앱)" if cat.startswith("모범 사례") else "기타")
            if not url.startswith("http"):
                stat["no_url"] += 1
                continue
            st = link_state(url)
            if st == "dead":
                stat["dead"] += 1
                REPORT["links"].setdefault("dead_refs", []).append(url)
                continue
            k = norm_url(url)
            if k in seen:
                stat["dup"] += 1
                old = seen[k]
                old["tags"] = list(OrderedDict.fromkeys(old["tags"] + (x.get("tags") or [])))
                continue
            region = (x.get("region") or "global").lower()
            it = {"t": "ref", "g": cat, "name": x.get("name") or url, "url": url, "sub": x.get("subtype") or "", "desc": x.get("desc") or "",
                  "tags": x.get("tags") or [], "region": region, "platform": x.get("platform") or "web", "pricing": x.get("pricing") or "unknown",
                  "frame": embeddable(url), "st": "ok" if st == "ok" else st,
                  "f": {"big": g_big, "region": REGION.get(region, region.upper()), "platform": PLATFORM.get(x.get("platform"), "웹"),
                        "preview": "페이지 안 미리보기 가능" if embeddable(url) else "새 탭으로만", "pricing": PRICING.get(x.get("pricing"), "미확인")}}
            dk = domain_of(url)
            if dk in sidx and sidx[dk]["n"] and g_big.startswith("모범 사례") and norm_url(url).count("/") == 0:
                it["sm"] = sidx[dk]
                stat["linked_site_modules"] += 1
            seen[k] = it
            items.append(it)
    big_order = list(OrderedDict.fromkeys([b for _, b in REF_FILES] + ["기타"]))
    groups = []
    for b in big_order:
        for it in items:
            if it["f"]["big"] == b and it["g"] not in groups:
                groups.append(it["g"])
    stat["final"] = len(items)
    stat["embeddable"] = sum(1 for i in items if i["frame"])
    REPORT["topics"]["references"] = dict(stat)
    facets = [{"key": "big", "label": "대분류", "order": big_order}, {"key": "region", "label": "지역"}, {"key": "platform", "label": "플랫폼"},
              {"key": "preview", "label": "미리보기"}, {"key": "pricing", "label": "요금"}]
    return items, groups, facets


FITS_VOCAB = ["랜딩·마케팅", "커머스", "대시보드·데이터", "업무 도구·SaaS", "콘텐츠·읽기", "소셜·채팅", "예약·거래 흐름", "금융·공공(신뢰)", "포트폴리오·브랜드",
              "개발자 도구·문서", "AI 제품", "모바일 앱", "데스크톱 웹", "터치 우선", "정보 밀도 높음", "처음 쓰는 사용자", "반복 사용(숙련)"]
FITS_FACET = {"key": "fits", "label": "어울리는 상황", "order": ["모든 유형"] + FITS_VOCAB}


def load_labels():
    d = load("labels/fits.json") or {}
    tech = {(x.get("file"), x.get("name_en")): x for x in d.get("techniques", [])}
    pal = {x.get("name"): x for x in d.get("palettes", [])}
    return tech, pal


def label_blocks(lab):
    """상황 라벨을 본문 블록으로. 허용 낱말 밖의 라벨은 버리고 보고한다."""
    ok = lambda arr: [v for v in (arr or []) if v in FITS_VOCAB or v == "모든 유형"]
    fits, avoid = ok(lab.get("fits")), ok(lab.get("avoid"))
    bad = [v for v in (lab.get("fits") or []) + (lab.get("avoid") or []) if v not in FITS_VOCAB and v != "모든 유형"]
    if bad:
        REPORT["notes"].append(f"허용 목록 밖 상황 라벨 버림: {bad[:3]}")
    return fits, [b for b in (blk("어울리는 상황", p=", ".join(fits)), blk("맞지 않는 상황", p=", ".join(avoid)), blk("라벨 근거", p=lab.get("why"))) if b]


def tech_items(rel, area):
    out = []
    labels = load_labels()[0]
    for x in patched(rel) or []:
        lab = labels.get((rel, x.get("name_en")))
        fits, lblocks = label_blocks(lab) if lab else ([], [])
        out.append({"t": "note", "g": x.get("group") or "기타", "title": x.get("name") or "", "sub": x.get("name_en") or "", "lead": x.get("summary") or "",
                    "badges": ([{"t": x["era"]}] if x.get("era") else []) + [{"t": v, "k": "info"} for v in fits],
                    "body": body(blk("언제 쓰나", p=x.get("when")), *lblocks, blk("구현 요령", ul=x.get("how")), blk("주의할 점", ul=x.get("pitfalls")),
                                 blk("예시", links=live_links(x.get("examples"))), blk("출처", links=live_links(x.get("sources"), "title"))),
                    "f": {"area": area, **({"fits": fits} if fits else {})}})
    return out


def build_grouped(parts, topic, extra_facets=()):
    items = []
    for rel, area in parts:
        items += tech_items(rel, area)
    groups = list(OrderedDict.fromkeys(i["g"] for i in items))
    REPORT["topics"][topic] = {"final": len(items)}
    facets = [{"key": "area", "label": "분야", "order": [a for _, a in parts]}] + list(extra_facets)
    if any("fits" in i["f"] for i in items):
        facets.append(FITS_FACET)
    return items, groups, facets


def build_a11y():
    items = []
    for x in patched("knowledge/a11y-usability.json") or []:
        ev = x.get("evidence") or ""
        bs = []
        if x.get("numbers"):
            bs.append({"t": x["numbers"], "k": "info"})
        bs.append({"t": x.get("kind") or ""})
        bs.append({"t": "근거: " + ev, "k": "warn" if ev == "논쟁 중" else ""})
        items.append({"t": "note", "g": x.get("element") or "기타", "title": x.get("guideline") or "", "lead": x.get("detail") or "", "badges": [b for b in bs if b["t"]],
                      "body": body(blk("특히 중요한 사용자", p=x.get("who")), blk("출처", links=live_links(x.get("sources"), "title"))),
                      "more": "대상 사용자와 출처", "f": {"kind": x.get("kind") or "", "evidence": ev}})
    groups = list(OrderedDict.fromkeys(i["g"] for i in items))
    REPORT["topics"]["accessibility"] = {"final": len(items)}
    return items, groups, [{"key": "kind", "label": "구분"}, {"key": "evidence", "label": "근거 유형"}]


def build_books():
    data = (patched("knowledge/books.json") or []) + [dict(x, _supp=True) for x in (patched("supp/asia-books.json") or [])]
    verify = {v["title"]: v for v in (load("supp/books-verify.json") or [])}
    fix = {v["title"]: v for v in (load("supp/books-fix.json") or [])}
    items, seen = [], set()
    stat = Counter()
    for x in data:
        stat["raw"] += 1
        title = x.get("title") or ""
        k = re.sub(r"\W+", "", title.lower())
        if k in seen:
            stat["dup"] += 1
            continue
        seen.add(k)
        v, fx = verify.get(title), fix.get(title)
        authors, year, url = x.get("authors") or "", x.get("year") or 0, x.get("url") or ""
        status = "미확인"
        if v:
            status = v.get("status") or "미확인"
            if status == "정정":
                authors = v.get("authors") or authors
                year = v.get("year") or year
            if v.get("url"):
                url = v["url"]
        elif x.get("_supp"):
            status = "확인"  # 보강 조사분은 서점 페이지에서 읽은 값이다
        title_ko = x.get("title_ko") or ""
        if fx and fx.get("title_ko"):
            title_ko = fx["title_ko"]
        elif title_ko and x.get("lang") not in ("ko",) and not fx:
            stat["title_ko_unverified"] += 1
        dead = bool(url) and link_state(url) == "dead"
        sub = " · ".join(str(p) for p in [title_ko if title_ko != title else "", authors, year or ""] if p)
        bs = [{"t": x.get("level") or ""}]
        if x.get("free_online"):
            bs.append({"t": "무료로 읽기 가능", "k": "ok"})
        bs.append({"t": {"en": "영어", "ko": "한국어", "ja": "일본어", "de": "독일어", "zh": "중국어"}.get(x.get("lang"), x.get("lang") or "")})
        bs.append({"t": "서지 " + status, "k": "ok" if status in ("확인", "정정") else "warn"})
        items.append({"t": "note", "g": x.get("topic") or "기타", "title": title, "sub": sub, "lead": x.get("desc") or "", "badges": [b for b in bs if b["t"]],
                      "url": None if dead else (url or None), "body": [],
                      "f": {"level": x.get("level") or "", "lang": bs[-2]["t"], "free": "무료로 읽기 가능" if x.get("free_online") else "구매·대출", "verify": "서지 " + status}})
    groups = list(OrderedDict.fromkeys(i["g"] for i in items))
    stat["final"] = len(items)
    REPORT["topics"]["books"] = dict(stat)
    return items, groups, [{"key": "level", "label": "수준", "order": ["입문", "중급", "심화"]}, {"key": "lang", "label": "원서 언어"}, {"key": "free", "label": "읽는 방법"}, {"key": "verify", "label": "서지 확인"}]


def build_papers():
    data = (patched("knowledge/papers.json") or []) + (patched("supp/papers-supp.json") or []) + (patched("supp/asia-papers.json") or [])
    items, seen = [], set()
    stat = Counter()
    for x in data:
        stat["raw"] += 1
        k = re.sub(r"\W+", "", (x.get("title") or "").lower())
        if k in seen:
            stat["dup"] += 1
            continue
        seen.add(k)
        url, dead = primary_url(x)
        bs = [{"t": x.get("type") or "논문"}]
        if x.get("open_access"):
            bs.append({"t": "공개 열람(추정)", "k": "ok"})
        if dead:
            bs.append({"t": "링크 확인 불가", "k": "warn"})
        sub = " · ".join(str(p) for p in [x.get("authors"), x.get("year"), x.get("venue")] if p)
        items.append({"t": "note", "g": x.get("topic") or "기타", "title": x.get("title") or "", "sub": sub, "lead": x.get("finding") or "", "badges": bs, "url": url,
                      "body": body(blk("UI 설계에 주는 시사점", p=x.get("implication"))), "more": "설계 시사점",
                      "f": {"type": x.get("type") or "논문", "oa": "공개 열람(추정)" if x.get("open_access") else "구독·구매 필요할 수 있음"}})
    groups = list(OrderedDict.fromkeys(i["g"] for i in items))
    stat["final"] = len(items)
    REPORT["topics"]["papers"] = dict(stat)
    return items, groups, [{"key": "type", "label": "유형"}, {"key": "oa", "label": "열람"}]


def build_talks():
    data = (patched("knowledge/talks.json") or []) + (patched("supp/talks-supp.json") or []) + (patched("supp/asia-talks.json") or [])
    items, seen = [], set()
    stat = Counter()
    lang = {"en": "영어", "ko": "한국어", "ja": "일본어", "zh": "중국어", "de": "독일어", "fr": "프랑스어"}
    for x in data:
        stat["raw"] += 1
        k = norm_url(x.get("url") or x.get("title") or "")
        if k in seen:
            stat["dup"] += 1
            continue
        seen.add(k)
        url, dead = primary_url(x)
        bs = [{"t": x.get("kind") or ""}, {"t": lang.get(x.get("lang"), x.get("lang") or "")}]
        if x.get("free") is False:
            bs.append({"t": "유료", "k": "warn"})
        if dead:
            bs.append({"t": "링크 확인 불가", "k": "warn"})
        sub = " · ".join(str(p) for p in [x.get("speaker"), x.get("event"), x.get("year") or ""] if p)
        items.append({"t": "note", "g": x.get("topic") or "기타", "title": x.get("title") or "", "sub": sub, "lead": x.get("desc") or "", "badges": [b for b in bs if b["t"]],
                      "url": url, "body": [], "f": {"kind": x.get("kind") or "", "lang": lang.get(x.get("lang"), x.get("lang") or "")}})
    groups = list(OrderedDict.fromkeys(i["g"] for i in items))
    stat["final"] = len(items)
    REPORT["topics"]["talks"] = dict(stat)
    return items, groups, [{"key": "kind", "label": "종류"}, {"key": "lang", "label": "언어"}]


def build_apps():
    items = []
    for rel in ("apps/app-types-consumer.json", "apps/app-types-work.json"):
        for x in patched(rel) or []:
            pts, srcs = [], []
            for p in x.get("ux_points") or []:
                pts.append(f"{p.get('point', '')} — {p.get('why', '')}".strip(" —"))
                s = p.get("source")
                if isinstance(s, dict) and s.get("url"):
                    srcs.append(s)
            uniq = list({s["url"]: s for s in srcs}.values())
            items.append({"t": "note", "g": x.get("group") or "기타", "title": x.get("type") or "", "sub": x.get("type_en") or "", "lead": x.get("summary") or "", "badges": [],
                          "body": body(blk("핵심 화면", ul=x.get("core_screens")), blk("핵심 흐름", ul=x.get("key_flows")), blk("UX 요점과 근거", ul=pts),
                                       blk("접근성에서 걸리는 곳", ul=x.get("a11y")), blk("관련 UI 패턴", p=", ".join(x.get("patterns") or [])),
                                       blk("참고할 실제 서비스", links=live_links(x.get("examples"))), blk("이 유형의 화면을 더 볼 수 있는 곳", links=live_links(x.get("galleries"))),
                                       blk("근거 출처", links=live_links(uniq, "title"))),
                          "more": "화면·흐름·UX 요점·참고 서비스", "f": {"group": x.get("group") or "기타"}})
    groups = list(OrderedDict.fromkeys(i["g"] for i in items))
    REPORT["topics"]["app-types"] = {"final": len(items)}
    return items, groups, [{"key": "group", "label": "분류"}]


# ---- 색

def _lum(hexv):
    m = re.fullmatch(r"#?([0-9a-fA-F]{6})", hexv or "")
    if not m:
        return None
    n = int(m.group(1), 16)

    def f(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(n >> 16) + 0.7152 * f((n >> 8) & 255) + 0.0722 * f(n & 255)


def contrast(a, b):
    la, lb = _lum(a), _lum(b)
    if la is None or lb is None:
        return None
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


# 팔레트 설명문에 섞인 역할 키(영문 식별자)를 화면의 역할 이름으로 바꾼다. 토큰 이름의 일부(primary-container 등)는 건드리지 않는다.
_ROLE_WORDS = [("onPrimary", "주요 색 위 글자"), ("textMuted", "보조 글자"), ("primary", "주요 색"), ("accent", "강조색"), ("border", "테두리"), ("surface", "표면"), ("bg", "배경")]


def role_words(s):
    if not s:
        return s
    s = s.replace("contrast_level", "본문 대비 등급").replace("null이다", "비어 있다").replace("null이라", "비어 있어").replace("null로", "빈 값으로")
    for k, v in _ROLE_WORDS:
        s = re.sub(rf"(?<![A-Za-z0-9_.#-]){k}(?![A-Za-z0-9_.-])", v, s)
    s = re.sub(r"(?<![A-Za-z0-9_.#-])text(?=\s*/)|(?<=/)text(?![A-Za-z0-9_.-])", "본문", s)
    s = re.sub(r"(?<![A-Za-z0-9_.#-])null(?![A-Za-z0-9_.-])", "없음", s)
    # 영문 키에 붙어 있던 조사를 받침 있는 한국어 이름에 맞춘다("primary와" → "주요 색과").
    josa = {"와": "과", "는": "은", "가": "이", "를": "을", "로": "으로"}
    return re.sub(r"(주요 색|강조색|표면|배경|본문|없음)(와|는|가|를|로)(?![가-힣])", lambda m: m.group(1) + josa[m.group(2)], s)


PAIRS = [("본문 / 배경", "text", "bg", "text_bg"), ("보조 글자 / 배경", "textMuted", "bg", "textMuted_bg"), ("본문 / 표면", "text", "surface", None),
         ("주요 색 위 글자 / 주요 색", "onPrimary", "primary", "onPrimary_primary"), ("주요 색 / 배경", "primary", "bg", "primary_bg"), ("강조 / 배경", "accent", "bg", None)]


def build_color():
    items = []
    pr = patched("color/color-principles.json") or {}
    si = patched("color/color-situations.json") or {}
    sets = patched("color/palette-sets.json") or []

    def note(g, sec, title, **kw):
        it = {"t": "note", "g": g, "title": title, "sub": kw.get("sub", ""), "lead": kw.get("lead", ""), "badges": kw.get("badges", []), "body": kw.get("body", []),
              "f": {"sec": sec, **kw.get("f", {})}}
        if kw.get("more"):
            it["more"] = kw["more"]
        if kw.get("url"):
            it["url"] = kw["url"]
        items.append(it)

    G = ["1. 색 세트를 잡는 절차", "2. 색 관계(배색) 유형", "3. 대비의 종류", "4. 색 스케일을 만드는 시스템", "5. 역할별 색 배정", "6. 세트를 화면에 적용하는 법"]
    for x in pr.get("procedure", []):
        note(G[0], "원리·절차", f"{x.get('step', '')}단계 — {x.get('title', '')}", lead=x.get("do", ""),
             body=body(blk("통과 기준", p=x.get("check")), blk("쓰는 도구", links=live_links(x.get("tools")))), more="통과 기준과 도구")
    for x in pr.get("relations", []):
        note(G[1], "원리·절차", x.get("name", ""), sub=x.get("name_en", ""), lead=x.get("impression", ""), badges=[{"t": x["geometry"], "k": "info"}] if x.get("geometry") else [],
             body=body(blk("UI에서 어울리는 쓰임", p=x.get("use")), blk("흔한 실패", p=x.get("avoid")), blk("출처", links=live_links(x.get("sources"), "title"))))
    for x in pr.get("contrasts", []):
        note(G[2], "원리·절차", x.get("name", ""), sub=x.get("name_en", ""), lead=x.get("what", ""), badges=[{"t": x["numbers"], "k": "info"}] if x.get("numbers") else [],
             body=body(blk("UI에서 쓰는 법", p=x.get("ui_use")), blk("출처", links=live_links(x.get("sources"), "title"))))
    for x in pr.get("scales", []):
        note(G[3], "원리·절차", x.get("system", ""), lead=x.get("model", ""), url=x.get("url"), body=body(blk("규칙", ul=x.get("rules"))), more="규칙 보기")
    for x in pr.get("roles", []):
        tk = x.get("tokens") or {}
        names = {"material3": "Material 3", "apple": "Apple", "radix": "Radix", "primer": "Primer"}
        note(G[4], "원리·절차", x.get("role", ""), sub=x.get("role_en", ""), lead=x.get("what", ""),
             body=body(blk("어떤 색을 고르나", p=x.get("pick")), blk("시스템별 토큰 이름", ul=[f"{names.get(k, k)}: {v}" for k, v in tk.items() if v]),
                       blk("출처", links=live_links(x.get("sources"), "title"))))
    for x in pr.get("apply", []):
        note(G[5], "원리·절차", x.get("topic", ""), lead=x.get("summary", ""),
             body=body(blk("구현 요령", ul=x.get("how")), blk("주의할 점", ul=x.get("pitfalls")), blk("출처", links=live_links(x.get("sources"), "title"))))

    pal_groups, diffs = [], 0
    pal_labels = load_labels()[1]
    for s in sets:
        roles = {k: v for k, v in (s.get("roles") or {}).items() if isinstance(v, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", v)}
        ct = []
        for label, a, b, wk in PAIRS:
            if a in roles and b in roles and roles[a].lower() != roles[b].lower():
                r = contrast(roles[a], roles[b])
                ct.append({"pair": label, "ratio": r})
                w = (s.get("contrast") or {}).get(wk) if wk else None
                if isinstance(w, (int, float)) and abs(w - r) > 0.1:
                    diffs += 1
        tb = next((c["ratio"] for c in ct if c["pair"] == "본문 / 배경"), None)
        level = "해당 없음(역할 미배정)" if tb is None else "고대비(7:1 이상)" if tb >= 7 else "표준(4.5:1 이상)" if tb >= 4.5 else "저대비(4.5:1 미만)"
        rel = s.get("relation") or ("데이터 시각화용 범주형" if not roles else "관계 분류 없음")
        g = "7. 팔레트 세트 — " + rel
        if g not in pal_groups:
            pal_groups.append(g)
        mode = {"light": "라이트", "dark": "다크"}.get(s.get("mode"), "") if roles else ""
        extra = [e for e in (s.get("extra") or []) if isinstance(e, dict) and re.fullmatch(r"#[0-9a-fA-F]{6}", e.get("hex") or "")]
        lab = pal_labels.get(s.get("name"))
        pfits = label_blocks(lab)[0] if lab else []
        items.append({"t": "pal", "g": g, "name": s.get("name") or "", "source": s.get("source") or "", "url": s.get("source_url"), "roles": roles, "contrast": ct, "labels": pfits,
                      "impression": role_words(s.get("impression") or ""), "fits": role_words(s.get("fits") or ""), "caution": role_words(s.get("caution") or ""),
                      "basis": role_words(s.get("relation_basis") or ""), "extra": extra,
                      "badges": [b for b in [{"t": mode}, {"t": rel, "k": "info"}, {"t": level, "k": "warn" if level.startswith("저대비") else ""}, {"t": s.get("kind") or ""}] if b["t"]],
                      "f": {"sec": "팔레트 세트", "mode": mode, "level": level, "kind": s.get("kind") or "", **({"fits": pfits} if pfits else {})}})
        items[-1]["badges"] += [{"t": v, "k": "ok"} for v in pfits]
    if diffs:
        REPORT["notes"].append(f"팔레트 명도 대비: 원본 데이터의 값과 다시 계산한 값이 0.1 넘게 다른 쌍 {diffs}개 — 화면에는 다시 계산한 값을 쓴다")

    S = ["8. 조합 유형별 어울리는 상황", "9. 업종·제품 유형별 색 방향", "10. 화면·맥락별 권고", "11. 문화권별 색 의미", "12. 접근성 관점의 색 조합", "13. 색 연구"]

    def ev(x):
        e = x.get("evidence") or ""
        return ([{"t": "근거: " + e, "k": "warn" if "통념" in e else ""}] if e else []), ({"evidence": e} if e else {})

    for x in si.get("by_combo", []):
        b, f = ev(x)
        note(S[0], "상황별", x.get("combo", ""), sub=x.get("combo_en", ""), lead=x.get("impression", ""), badges=b, f=f,
             body=body(blk("어울리는 상황", ul=x.get("fits")), blk("어울리지 않는 상황", ul=x.get("avoid")), blk("접근성 주의", p=x.get("a11y")), blk("출처", links=live_links(x.get("sources"), "title"))))
    for x in si.get("by_industry", []):
        b, f = ev(x)
        note(S[1], "상황별", x.get("industry", ""), lead=x.get("direction", ""), badges=b, f=f,
             body=body(blk("이유", p=x.get("why")), blk("피할 것", p=x.get("avoid")), blk("실제 사례", links=live_links(x.get("examples"))), blk("출처", links=live_links(x.get("sources"), "title"))))
    for x in si.get("by_context", []):
        b, f = ev(x)
        note(S[2], "상황별", x.get("context", ""), lead=x.get("advice", ""), badges=([{"t": x["numbers"], "k": "info"}] if x.get("numbers") else []) + b, f=f,
             body=body(blk("출처", links=live_links(x.get("sources"), "title"))), more="출처")
    for x in si.get("by_culture", []):
        note(S[3], "상황별", x.get("color", ""), lead=x.get("ui_note", ""),
             body=body(blk("지역별 의미", ul=[f"{m.get('region', '')}: {m.get('meaning', '')}" for m in x.get("meanings") or []]), blk("출처", links=live_links(x.get("sources"), "title"))))
    for x in si.get("a11y", []):
        note(S[4], "상황별", x.get("who", ""), lead=x.get("problem", ""), body=body(blk("대안", p=x.get("fix")), blk("출처", links=live_links(x.get("sources"), "title"))))
    for x in si.get("research", []):
        u, dead = primary_url(x)
        note(S[5], "연구", x.get("title", ""), sub=" · ".join(str(p) for p in [x.get("authors"), x.get("year"), x.get("venue")] if p), lead=x.get("finding", ""), url=u,
             body=body(blk("UI 색 선택에 주는 시사점", p=x.get("implication"))), more="시사점")
    rel_order = ["무채색+강조색", "단색", "유사색", "보색", "분할 보색", "삼각", "중성색 기반 다색", "데이터 시각화용 범주형", "관계 분류 없음"]
    pal_groups.sort(key=lambda g: rel_order.index(g.split(" — ", 1)[1]) if g.split(" — ", 1)[1] in rel_order else len(rel_order))
    groups = [g for g in G + pal_groups + S if any(i["g"] == g for i in items)]
    REPORT["topics"]["color"] = {"final": len(items), "palettes": len(sets)}
    facets = [{"key": "sec", "label": "구분", "order": ["원리·절차", "팔레트 세트", "상황별", "연구"]}, {"key": "mode", "label": "모드"}, {"key": "level", "label": "본문 대비"},
              {"key": "kind", "label": "팔레트 출처"}, {"key": "evidence", "label": "근거 유형"}]
    if any("fits" in i["f"] for i in items):
        facets.append(FITS_FACET)
    return items, groups, facets


# ---- 요소 모듈·애니메이션

SLOT_KO = {"top": "상단", "side": "옆", "main": "본문", "bottom": "하단", "overlay": "오버레이", "inline": "부품"}
_COLOR_LIT = re.compile(r"#[0-9a-fA-F]{3,8}\b|\bhsla?\(|\brgba?\((?!\s*0\s+0\s+0\s*/)")


def lint_css_scope(css, mid):
    """모든 규칙의 선택자가 .m-<id>로 시작하는지 본다. 어긴 선택자 목록을 돌려준다."""
    css = re.sub(r"/\*.*?\*/", "", css or "", flags=re.S)
    bad, i, n, root = [], 0, len(css), ".m-" + mid
    stack = []  # 열린 블록의 종류: "group"(@media 등 — 안에 규칙이 온다) | "skip"(@keyframes 등) | "rule"
    buf = ""
    while i < n:
        c = css[i]
        if c == "{":
            head = buf.strip()
            buf = ""
            if stack and stack[-1] in ("skip", "rule"):
                stack.append(stack[-1] if stack[-1] == "skip" else "rule")  # 중첩 규칙·keyframes 단계
            elif head.startswith("@"):
                name = head.split()[0].lower()
                if name in ("@media", "@container", "@supports", "@layer", "@scope", "@starting-style"):
                    stack.append("group")
                else:
                    if name == "@keyframes" and not head.split()[-1].startswith((mid + "-", "m-" + mid)):
                        bad.append(head)
                    stack.append("skip")
            else:
                for sel in re.split(r",(?![^()]*\))", head):  # 괄호 안의 쉼표(:is(a, b))는 선택자 구분이 아니다
                    if sel.strip() and not sel.strip().startswith(root):
                        bad.append(sel.strip())
                stack.append("rule")
        elif c == "}":
            buf = ""
            if stack:
                stack.pop()
        elif c == ";" and (not stack or stack[-1] == "group"):
            buf = ""
        else:
            buf += c
        i += 1
    return bad


def lint_module(m, seen):
    mid, issues = m.get("id") or "", []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", mid):
        issues.append("id 형식")
    if mid in seen:
        issues.append("id 중복")
    html, css = m.get("html") or "", m.get("css") or ""
    if not re.search(r'class="[^"]*\bm-' + re.escape(mid) + r'(?![\w-])', html):
        issues.append("html에 m-<id> 클래스 없음")
    bad = lint_css_scope(css, mid)
    if bad:
        issues.append(f"한정 안 된 선택자 {len(bad)}개: {bad[0][:50]}")
    for name, code in (("css", css), ("html", re.sub(r'xmlns(:\w+)?="[^"]*"', "", html))):
        lit = _COLOR_LIT.findall(code)
        if lit:
            issues.append(f"{name}에 직접 색상값 {len(lit)}곳: {lit[0]}")
        if re.search(r"https?://", code):
            issues.append(f"{name}에 외부 URL")
    if re.search(r"\bfetch\(|XMLHttpRequest|https?://|\bimport\(", m.get("js") or ""):
        issues.append("js에 외부 요청")
    if m.get("slot") not in SLOT_KO:
        issues.append("slot 값")
    if any(v not in FITS_VOCAB for v in m.get("fits") or []):
        issues.append("허용 목록 밖 fits")
    return issues


MOD_CATS = {
    "components": ["내비게이션", "섹션·레이아웃", "입력·동작 기본", "폼·입력 조합", "데이터 표시", "피드백·상태·오버레이", "앱 유형별 요소"],
    "animations": ["마이크로인터랙션·피드백", "로딩·등장·목록", "전환·오버레이·내비게이션", "스크롤 연출", "텍스트·배경·3D 표현", "모션 원리 비교"],
}
GUIDE = [
    {"h": "1. HTML + CSS로 쓰기",
     "p": ["tokens.css를 페이지에서 한 번 불러오고, 쓰려는 모듈의 HTML과 CSS(필요하면 JS)를 붙여 넣습니다. 모듈의 선택자는 모두 .m-<모듈 id>로 시작하므로 여러 모듈을 한 페이지에 넣어도 서로 충돌하지 않습니다.",
           "모듈은 색·간격·모서리·시간 값을 tokens.css의 변수로만 씁니다. 그래서 변수 값만 바꾸면 모든 모듈의 모습이 함께 바뀝니다.",
           "이 페이지의 미리보기는 권한을 줄인 틀 안에서 실행됩니다. 그래서 클립보드에 쓰는 데모(복사 버튼)는 미리보기 안에서 \"복사 실패\" 상태를 보여 줍니다. 내 페이지에 넣으면 정상으로 동작합니다."],
     "code": '<link rel="stylesheet" href="tokens.css">\n<style>/* 모듈의 CSS를 붙여 넣는다 */</style>\n<body>\n  <!-- 모듈의 HTML을 붙여 넣는다 -->\n  <script>/* 모듈에 JS가 있으면 붙여 넣는다 */</script>\n</body>'},
    {"h": "2. 색 세트 바꾸기",
     "p": ["위 \"모든 미리보기에 입힐 색 세트\"에서 세트를 고르면 이 페이지의 모든 미리보기에 그 색이 입혀집니다. 내 프로젝트에서는 --color-bg부터 --color-info까지 역할 색 12개만 덮어쓰면 됩니다. 옅은 배경이나 호버 색 같은 파생 색은 color-mix()로 계산되어 따라옵니다.",
           "색 조합 세트 페이지의 \"CSS 변수 복사\"가 같은 이름의 변수를 만들어 주므로, 복사한 것을 tokens.css 뒤에 붙이면 됩니다. 다크 테마는 <html data-theme=\"dark\">로 켭니다."],
     "code": ':root {\n  --color-bg: #ffffff;\n  --color-text: #171a1f;\n  --color-primary: #2557d6;\n  --color-on-primary: #ffffff;\n  /* … 나머지 역할 색 */\n}'},
    {"h": "3. 조립하기",
     "p": ["모듈 카드의 \"조립대에 담기\"를 누르면 화면 아래에 조립대가 생깁니다. \"조립해서 보기\"를 누르면 담은 모듈이 한 화면으로 합쳐집니다.",
           "모듈마다 조립 위치가 정해져 있습니다. 상단 모듈은 맨 위, 옆 모듈은 왼쪽 열, 본문·부품·오버레이 모듈은 본문 열에 담은 순서대로, 하단 모듈은 맨 아래에 놓입니다. 순서는 목록의 \"위로\"·\"아래로\"로 바꾸고, \"전체 코드 복사\"로 합친 HTML 문서를 통째로 가져갑니다.",
           "앱 셸(화면 틀) 모듈은 안에 header·nav·main 랜드마크를 이미 품고 있습니다. 한 화면에는 앱 셸을 하나만 담으세요. 둘 이상 담으면 main 랜드마크가 중복됩니다."]},
    {"h": "4. React + Tailwind로 쓰기",
     "p": ["모듈마다 \"코드 보기\"의 React + Tailwind 탭에 같은 모듈을 React 함수 컴포넌트와 Tailwind 유틸리티 클래스로 옮긴 코드가 있습니다. Tailwind CSS v4.3 문서의 문법을 기준으로 썼습니다.",
           "__RT_CHECK__",  # 빌드할 때 rt_guide()의 검사 결과 문단으로 바뀐다
           "이 코드는 bg-(color:--color-surface)처럼 tokens.css의 변수를 직접 가리킵니다. 그래서 Tailwind를 설치하고 tokens.css만 함께 불러오면 색 세트를 바꾸는 방법도 HTML + CSS일 때와 같습니다. tokens.css는 반드시 layer(base)로 불러옵니다. 그냥 불러오면 tokens.css의 기본 규칙(버튼·입력란이 글자색과 서체를 물려받게 하는 규칙)이 레이어 밖에 놓여 Tailwind 유틸리티를 항상 이기고, 버튼에 붙인 글자색·서체 클래스가 적용되지 않습니다. 글자색·테두리색에는 (color:--변수), 글자 크기에는 (length:--변수)처럼 타입 힌트를 붙였습니다. 변수만으로는 색인지 크기인지 Tailwind가 알 수 없기 때문입니다.",
           "주의: tokens.css는 --text-xs·sm·lg·xl·2xl·3xl, --radius-sm·md·lg, --font-sans·mono, --ease-in·out·in-out을 정의하는데, 이 이름들은 Tailwind v4의 테마 변수와 같습니다. tokens.css를 위처럼 layer(base)로 함께 불러오면 text-xl·rounded-lg 같은 클래스가 Tailwind 기본값이 아니라 이 창고의 값을 따릅니다. 예를 들어 text-xl은 1.25rem이 아니라 1.5rem, rounded-lg는 0.5rem(8px)이 아니라 16px, text-3xl은 1.875rem이 아니라 2.75rem이 됩니다. 반대로 tokens.css 없이 코드만 가져가면 이런 클래스는 Tailwind 기본값으로 돌아가 크기가 달라집니다. --text-md와 --radius-full도 정의하지만 Tailwind에 이 변수를 쓰는 클래스는 없습니다(rounded-full은 변수와 상관없이 완전한 원입니다).",
           "클래스 이름을 짧게 쓰고 싶으면 @theme inline으로 토큰을 Tailwind 테마 변수에 연결합니다. 아래 예에서는 bg-ui-surface, text-ui-muted 같은 유틸리티가 생깁니다. Tailwind 문서의 예가 서로 다른 이름의 변수를 연결하는 꼴이라, 테마 변수 이름에 ui-를 붙여 토큰 이름과 겹치지 않게 했습니다."],
     "code": '/* 설치(Vite): npm install tailwindcss @tailwindcss/vite  →  vite.config.ts의 plugins에 tailwindcss() 추가 */\n@import "tailwindcss";\n@import "./tokens.css" layer(base);  /* layer(base)를 빼면 버튼·입력란의 글자색·서체 클래스가 듣지 않는다 */\n\n/* 선택: 짧은 유틸리티 이름 만들기 */\n@theme inline {\n  --color-ui-bg: var(--color-bg);\n  --color-ui-surface: var(--color-surface);\n  --color-ui-border: var(--color-border);\n  --color-ui-text: var(--color-text);\n  --color-ui-muted: var(--color-text-muted);\n  --color-ui-primary: var(--color-primary);\n  --color-ui-on-primary: var(--color-on-primary);\n  --radius-ui-md: var(--radius-md);\n}'},
    {"h": "5. 모션 감소 설정",
     "p": ["tokens.css는 운영체제의 동작 줄이기 설정(prefers-reduced-motion: reduce)이 켜져 있으면 애니메이션과 전환의 시간을 거의 0으로 줄입니다. 다만 이 방법으로는 스크롤에 묶인 애니메이션(animation-timeline)이 멈추지 않습니다. 스크롤 위치가 곧 진행도라서 시간과 무관하게 움직이기 때문입니다.",
           "그래서 스크롤 연출 데모는 @media (prefers-reduced-motion: no-preference) 안에서만 애니메이션을 겁니다. 스크롤 구동 애니메이션을 직접 쓸 때도 같은 방식으로 감싸세요."]},
    {"h": "6. 접근성 확인",
     "p": ["모듈은 만들 때 자동 검사를 거쳤습니다. 검사한 것은 콘솔 오류, 폭 320px에서의 가로 넘침, 이름 없는 버튼·링크, 레이블 없는 입력 요소, 모션 감소 설정에서 내용이 보이는지입니다.",
           "자동 검사가 보지 못하는 것은 직접 확인해야 합니다. 키보드만으로 끝까지 조작되는지, 스크린리더가 상태 변화를 읽는지, 내 색 세트에서 명도 대비가 4.5:1 이상인지를 실제 화면에 넣은 뒤 확인하세요. 요소마다 \"구성·설계 지침·접근성·출처\"에 확인할 항목과 근거 문서가 있습니다."]},
]


# ---- React + Tailwind 코드 검사 결과(검사 보고서 셋 — 이 저장소에는 없다). 보고서가 없거나 모듈이 빠져 있으면 그 결과는 "확인됨"으로 세지 않는다.
# 모양 비교 보고서(rt-parity-report.json)는 가짜 차이가 많아 모듈별로 쓰지 않는다 — 안내 문구에 기준만 적는다.
RT_SRC = {"19": ("RT_REPORT", "rt-check-report.json", "React 19 실행 검사"), "18": ("RT18_REPORT", "rt-check-react18-report.json", "React 18 실행 검사"),
          "ui": ("RI_REPORT", "rt-interact-report.json", "자동 조작 검사")}
RT_VERS = ("18", "19")  # 실행 검사의 버전(두 판 모두 통과해야 "실행 확인됨")
RT_OK, RT_NOTARGET, RT_AFTER, RT_NOUI = "실행·조작 확인됨", "실행 확인됨 · 누를 곳 없음", "조작 뒤 달라짐", "실행 확인됨 · 조작 기록 없음"
RT_ONE, RT_BAD, RT_NONE = "한 버전에서만 확인됨", "문제 남음", "확인하지 않음"
RT_AFTER_KINDS = {"빈 화면", "실행 오류", "320px 넘침"}


def load_rt(key):
    env, name, label = RT_SRC[key]
    path = Path(os.environ.get(env) or RAW / name)
    if not path.exists():
        REPORT["notes"].append(f"{label} 보고서 없음({path.name}) — 그 결과를 '확인됨'으로 세지 않는다")
        return None
    try:
        r = json.loads(path.read_text(encoding="utf-8"))
        r["_date"] = (r.get("createdAt") or "")[:10]
        r["_file"] = path.name
        return r
    except Exception as e:
        REPORT["notes"].append(f"{label} 보고서 읽기 실패({path.name}): {type(e).__name__} — 그 결과를 '확인됨'으로 세지 않는다")
        return None


RTS = {k: load_rt(k) for k in RT_SRC}
RT = RTS["19"] or RTS["18"]  # 페이지 정보(Tailwind·TypeScript 버전)를 읽을 실행 보고서


def mm(v):
    return ".".join(str(v or "").split(".")[:2])


def rt_page():
    """페이지 전체에 한 번 넣는 값(D.rtc): 실행 검사 버전, Tailwind 버전, 날짜(읽은 보고서 가운데 가장 늦은 날)."""
    if not RT:
        return None
    v = (RT.get("how") or {}).get("versions") or {}
    return {"vers": "·".join(RT_VERS), "tailwind": mm(v.get("tailwindcss")), "date": max(r["_date"] for r in RTS.values() if r)}


def rt_short(t):
    return t if len(t) <= 80 else t[:79] + "…"


def rt_reasons(r, prefix=""):
    """실행 검사에서 통과 못 한 판정마다 '판정 — 이유 두 개' 한 줄."""
    out = []
    for v in (r or {}).get("verdict") or []:
        if v == "통과":
            continue
        texts = [x.get("text") or "" for x in r.get("reasons") or [] if x.get("verdict") == v]
        out.append(prefix + v + (" — " + "; ".join(rt_short(t) for t in texts[:2]) if texts else "") + (f" 외 {len(texts) - 2}건" if len(texts) > 2 else ""))
    return out


def obj(w):
    """목적격 조사: 받침 있으면 '을', 없으면 '를'(한글이 아니면 '을(를)')."""
    c = ord(w[-1]) - 0xAC00 if w else -1
    return ("을" if c % 28 else "를") if 0 <= c < 11172 else "을(를)"


def rt_after(r):
    """조작 뒤 문제를 사실만 짧게: 무엇을 누른 뒤 어떻게 됐는지. 의도한 동작인지는 판정하지 않는다."""
    out = []
    for v in r.get("verdict") or []:
        rs = [x for x in r.get("reasons") or [] if x.get("verdict") == v]
        at = (rs[0].get("at") or "") if rs else ""
        m = re.search(r'"([^"]{1,30})"', at)
        lab = f'"{m.group(1)}"' if m else ""
        act = "누름" if " click " in at else "조작"
        if v == "빈 화면":
            out.append((lab + obj(m.group(1)) + " " if m else "") + ("누르면" if act == "누름" else "조작하면") + " 모두 사라짐(닫기 버튼이면 정상)")
        elif v == "실행 오류":
            msg = re.sub(r"^(pageerror|console\.error|unhandledrejection):\s*(Uncaught\s+)?", "", rs[0].get("text") or "") if rs else ""
            out.append(f"조작 뒤 오류({(lab + ' ') if m else ''}{act}): {rt_short(msg)} · 예시 값 탓일 수 있음")
        else:
            out.append(f"조작 뒤 폭 320px 넘침({(lab + ' ') if m else ''}{act})")
    return out


def rt_n(it, ui):
    n = max((ui.get("targets") or {}).values() or [0])  # 두 폭 가운데 더 많이 조작한 쪽
    if n:
        it["rn"] = n


def rt_check(it, kind):
    """모듈의 검사 결과를 붙인다: f["rt"](필터 값), rn(조작한 곳 수), rv(한 버전에서만 통과했을 때 그 버전), rc(문제 문구 목록).
    모두 검색 글(hay)에서 빠지는 키다. 문구는 template.html 의 rtLine 이 D.rtc 와 합쳐 만든다."""
    if not it["rt"]:
        return
    mods = {k: ((r or {}).get("modules") or {}).get(it["id"]) for k, r in RTS.items()}
    ran = {k: (mods[k] or {}).get("verdict") or [] for k in RT_VERS}
    passed = [k for k in RT_VERS if ran[k] and all(v == "통과" for v in ran[k])]
    rc = []
    for k in RT_VERS:
        if k not in passed:
            rc += rt_reasons(mods[k], f"React {k}: ") if ran[k] else ([f"React {k}: 검사 기록 없음"] if passed else [])
    ui = mods["ui"] or {}
    uv = ui.get("verdict") or []
    if not passed:
        st = RT_BAD if any(ran.values()) else RT_NONE
    else:
        if uv and set(uv) <= {"통과", "조작 대상 없음"}:
            rt_n(it, ui)
            uist = RT_OK if "통과" in uv else RT_NOTARGET
        elif uv and ui.get("onlyAfterInteraction") and set(uv) <= RT_AFTER_KINDS:
            rt_n(it, ui)
            rc += rt_after(ui)
            uist = RT_AFTER
        elif uv:
            rc += rt_reasons(ui, "조작 검사: ")
            uist = RT_BAD
        else:
            rc.append("조작 검사 기록 없음")
            uist = RT_NOUI
        if len(passed) < len(RT_VERS):
            it["rv"] = passed[0]
            st = RT_BAD if uist == RT_BAD else RT_ONE
        else:
            st = uist
    it["f"]["rt"] = st
    if rc:
        it["rc"] = rc
    REPORT.setdefault("rt", {}).setdefault(kind, Counter())[st] += 1


RT_FACET = {"key": "rt", "label": "React 코드 검사", "order": [RT_OK, RT_NOTARGET, RT_AFTER, RT_NOUI, RT_ONE, RT_BAD, RT_NONE]}


def rt_counts(c):
    """'값 n개' 목록 — 개수는 이번 빌드가 보고서에서 센 것."""
    return ", ".join(f"{v} {c[v]:,}개" for v in RT_FACET["order"] if c[v])


def rt_texts(c):
    """안내 문구(쓰는 법·목차 공용). 버전·개수·조작 상한은 보고서에서 읽는다."""
    if not RT:
        return ["React + Tailwind 코드는 실행해 확인하지 않았습니다(검사 보고서가 없습니다)."]
    pg, v = rt_page(), (RT.get("how") or {}).get("versions") or {}
    reacts = "·".join(mm(((RTS[k] or {}).get("how") or {}).get("versions", {}).get("react")) or "" for k in RT_VERS if RTS[k])
    ui = RTS["ui"]
    mx = ((ui or {}).get("summary") or {}).get("maxTargets") or 0
    uireact = mm(re.sub(r"[^0-9.]", "", str(((ui or {}).get("how") or {}).get("react") or "")))
    missing = [RT_SRC[k][2] for k, r in RTS.items() if not r]
    seen = (f"검사한 것은 React {reacts}{' 각각' if '·' in reacts else ''}에서 TypeScript 타입 검사와 컴파일이 되는지, className에 쓴 클래스마다 Tailwind가 CSS를 만드는지, 자동으로 만든 예시 값(props)으로 폭 320px과 1100px에서 그렸을 때 실행 오류·빈 화면·폭 320px 가로 넘침이 없는지입니다."
            + (f" 그린 뒤에는 React {uireact}에서 버튼·탭·입력란 같은 조작 대상을 모듈마다 {mx}곳까지 차례로 누르거나 글자를 넣고, 화살표·Esc 키와 스크롤까지 해 본 뒤 같은 것을 다시 봤습니다. 모듈의 \"눌러 봄 N곳\"은 누른 곳과 글자를 넣은 곳을 함께 센 수입니다." if ui else ""))
    unseen = (f"보지 못한 것도 있습니다. 마우스 올리기(호버)와 끌기, {mx + 1}번째 이후의 조작 대상, 예시 값으로는 닿지 않는 분기, 동작이 의도대로인지, React 판과 HTML 판의 모양이 같은지는 판정하지 않았습니다. "
              f"\"{RT_AFTER}\"은 누른 뒤 그린 것이 모두 사라졌거나 오류가 난 것이라, 닫기·거부 버튼처럼 사라지는 것이 정상인 모듈도 들어 있습니다." if ui else
              "보지 못한 것도 있습니다. 클릭·스크롤·입력 뒤에 바뀌는 상태, 예시 값으로는 닿지 않는 분기, 동작이 의도대로인지, React 판과 HTML 판의 모양이 같은지는 판정하지 않았습니다.")
    return [f"React + Tailwind 코드는 {pg['date']}에 React {reacts}, Tailwind CSS {v.get('tailwindcss', '')}, TypeScript {v.get('typescript', '')} 환경에서 실행해 검사했습니다. "
            f"이 코드 {sum(c.values()):,}개의 결과는 {rt_counts(c)}입니다." + (" " + "·".join(missing) + " 보고서가 없어 그 결과는 확인됨으로 세지 않았습니다." if missing else ""),
            seen, unseen,
            "모양의 기준은 HTML 판입니다. React 판은 예시 값으로 그려 견준 결과 배경 무늬·그라데이션 같은 장식이 줄어 있는 모듈이 있습니다."]


def rt_guide(guide, kind):
    """쓰는 법의 __RT_CHECK__ 자리를 이 페이지의 검사 결과 문단으로 바꾼다(개수는 빌드할 때 보고서에서 센다)."""
    paras = rt_texts(REPORT.get("rt", {}).get(kind, Counter()))
    if RT:
        paras[0] += " 모듈마다 \"코드 보기\" 아래에 결과가 있고, 위 \"React 코드 검사\" 필터로 골라 볼 수 있습니다."
        paras[2] += " 내 프로젝트에 넣은 뒤 직접 확인하세요."
    return [dict(s, p=[q for p in s["p"] for q in (paras if p == "__RT_CHECK__" else [p])]) if "p" in s else s for s in guide]


def build_modules(kind):
    base = RAW / "modules" / kind
    items, ginfo, seen, lint = [], {}, set(), {}
    stat = Counter()
    cats = MOD_CATS[kind]
    files = sorted(base.glob("*/*.json")) if base.exists() else []
    for fp in files:
        try:
            d = read_module_file(fp)
        except Exception as e:
            REPORT["notes"].append(f"모듈 파일 파싱 실패: {fp.name} {type(e).__name__}")
            continue
        for k in ("what", "anatomy", "guidelines", "a11y"):
            d[k] = prose(d.get(k))
        for m in d.get("modules") or []:
            for k in ("variant", "summary", "use_when", "avoid_when", "timing", "support", "notes"):
                if m.get(k):
                    m[k] = prose(m[k])
        comp, cat = d.get("component") or fp.stem, d.get("group") or "기타"
        if cat not in cats:
            REPORT["notes"].append(f"{fp.name}: group '{cat}'이 목록에 없음")
        g = comp if comp not in ginfo else f"{comp} ({cat})"
        ginfo[g] = {"what": d.get("what") or "", "body": body(blk("구성", ul=d.get("anatomy")), blk("설계 지침", ul=d.get("guidelines")), blk("접근성 요구", ul=d.get("a11y")),
                                                              blk("출처", links=live_links(d.get("refs"))))}
        for m in d.get("modules") or []:
            stat["raw"] += 1
            issues = lint_module(m, seen)
            mid = m.get("id") or ""
            if issues:
                lint[mid or fp.name] = issues
            if "id 중복" in issues or "id 형식" in issues or not m.get("html"):
                stat["dropped"] += 1
                continue
            seen.add(mid)
            fits = [v for v in m.get("fits") or [] if v in FITS_VOCAB]
            it = {"t": "mod", "g": g, "id": mid, "title": m.get("variant") or mid, "summary": m.get("summary") or "", "fits": fits, "use": m.get("use_when") or "", "avoid": m.get("avoid_when") or "",
                  "slot": m.get("slot") if m.get("slot") in SLOT_KO else "main", "h": int(m.get("height") or 240), "html": m.get("html") or "", "css": m.get("css") or "", "js": m.get("js") or "",
                  "rt": m.get("react_tailwind") or "", "f": {"cat": cat, "fits": fits, "slot": SLOT_KO.get(m.get("slot"), "본문")}}
            if kind == "animations":
                it.update(anim=True, trigger=m.get("trigger") or "", technique=m.get("technique") or "", timing=m.get("timing") or "", support=m.get("support") or "", notes=m.get("notes") or "")
                it["f"].update(trigger=m.get("trigger") or "", technique=m.get("technique") or "")
            rt_check(it, kind)
            items.append(it)
    order = {c: i for i, c in enumerate(cats)}
    items.sort(key=lambda i: order.get(i["f"]["cat"], 99))  # 안정 정렬 — 분류 안에서는 파일·작성 순서
    groups = list(OrderedDict.fromkeys(i["g"] for i in items))
    stat["final"], stat["lint_flagged"] = len(items), len(lint)
    REPORT["topics"][kind] = dict(stat)
    REPORT.setdefault("lint", {})[kind] = lint
    facets = [{"key": "cat", "label": "분류", "order": cats}, FITS_FACET]
    facets += [{"key": "trigger", "label": "트리거"}, {"key": "technique", "label": "기법"}] if kind == "animations" else [{"key": "slot", "label": "조립 위치", "order": list(SLOT_KO.values())}]
    facets.append(RT_FACET)
    tokens = (ROOT / "modules" / "tokens.css").read_text(encoding="utf-8") if (ROOT / "modules" / "tokens.css").exists() else ""
    need = ("bg", "text", "primary", "onPrimary")
    pals = [{"name": p.get("name"), "mode": p.get("mode") or "light", "roles": {k: v for k, v in (p.get("roles") or {}).items() if isinstance(v, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", v)}}
            for p in (load("color/palette-sets.json") or [])]
    pals = [p for p in pals if all(k in p["roles"] for k in need)]
    return items, groups, facets, {"tokens": tokens, "guide": rt_guide(GUIDE, kind), "palettes": pals, "ginfo": {g: ginfo[g] for g in groups}, "rtc": rt_page()}


# ---- 사이트에서 뽑은 모듈

TOKEN_NAMES = set(re.findall(r"(--[a-z0-9-]+)\s*:", (ROOT / "modules" / "tokens.css").read_text(encoding="utf-8"))) if (ROOT / "modules" / "tokens.css").exists() else set()


def site_files():
    base = RAW / "modules" / "sites"
    out = []
    for fp in sorted(base.glob("*.json")) if base.exists() else []:
        try:
            out.append((fp, read_module_file(fp)))
        except Exception as e:
            REPORT["notes"].append(f"사이트 모듈 파일 파싱 실패: {fp.name} {type(e).__name__}")
    return out


def site_index():
    """레퍼런스 목록의 사이트 카드에 연결할 '이 사이트에서 뽑은 모듈' 색인."""
    return {domain_of(d.get("url") or ""): {"q": d.get("site") or "", "n": len(d.get("modules") or [])} for _, d in site_files() if d.get("url")}


def domain_of(u):
    """주소에서 도메인만(www. 제외). 사이트 모듈과 레퍼런스 카드를 잇는 열쇠 — 경로가 달라도 같은 사이트로 본다."""
    return norm_url(u).split("/")[0].split("?")[0]


def theme_css(theme, slug):
    """사이트 테마를 토큰 덮어쓰기 CSS로. tokens.css에 있는 변수만, 값에 구문을 깨는 글자가 없을 때만 받는다."""
    lines = []
    for k, v in (theme or {}).get("vars", {}).items():
        v = str(v).strip()
        if k not in TOKEN_NAMES or not v or re.search(r"[;{}<>]", v):
            REPORT["notes"].append(f"사이트 테마 값 버림: {slug} {k}: {v[:40]}")
            continue
        if k.startswith("--color-") and not re.fullmatch(r"#[0-9a-fA-F]{6}", v):
            REPORT["notes"].append(f"사이트 테마 색 형식 아님: {slug} {k}: {v[:40]}")
            continue
        lines.append(f"  {k}: {v};")
    return ":root[data-theme] {\n" + "\n".join(lines) + "\n}"


def build_site_modules():
    items, ginfo, themes, seen, lint = [], {}, {}, set(), {}
    stat = Counter()
    for fp, d in site_files():
        slug = d.get("slug") or fp.stem
        site, typ = d.get("site") or slug, d.get("type") or "기타"
        mode = (d.get("theme") or {}).get("mode")
        themes[slug] = {"mode": mode if mode in ("light", "dark") else "light", "css": theme_css(d.get("theme"), slug)}
        ty = d.get("typography") or {}
        ginfo[site] = {"what": prose(d.get("summary") or ""), "body": body(
            blk("디자인 언어", ul=prose(d.get("design_language"))),
            blk("타이포그래피", ul=[x for x in ["원본 서체: " + ", ".join(ty.get("fonts") or []) if ty.get("fonts") else "", "대신 쓴 서체: " + ty["substitute"] if ty.get("substitute") else "", ty.get("scale") or ""] if x]),
            blk("레이아웃", p=prose(d.get("layout"))), blk("모션", p=prose(d.get("motion"))), blk("원본에서 본 접근성", ul=prose(d.get("a11y_notes"))),
            blk("테마 세트(토큰 덮어쓰기 값)", ul=[f"{k}: {v}" for k, v in ((d.get("theme") or {}).get("vars") or {}).items() if k in TOKEN_NAMES]),
            blk("원본 사이트", links=[{"n": f"{site} — {d.get('observed') or ''}에 관찰", "u": d.get("url") or ""}]))}
        brand = [w for w in {site.lower(), slug.lower(), re.sub(r"^https?://(www\.)?", "", (d.get("url") or "")).split("/")[0].lower()} if len(w) >= 4]
        for m in d.get("modules") or []:
            stat["raw"] += 1
            mid = m.get("id") or ""
            issues = lint_module(m, seen)
            # 원본 이름 누출 검사: 화면에 보이거나 읽히는 글(본문 글자, aria-label·alt·title·placeholder)과 JSX 글자에서 낱말 단위로 찾는다.
            # 클래스·id(모듈 id에 slug가 들어간다)와 CSS(cursor:, linear-gradient 같은 낱말)는 보지 않는다.
            shown = []
            for k in ("html", "react_tailwind"):
                src_code = str(m.get(k) or "")
                shown += re.findall(r'(?:aria-label|alt|title|placeholder)=["\']([^"\']*)', src_code)
                shown.append(re.sub(r"<[^>]*>|\{[^{}]*\}", " ", src_code) if k == "html" else " ".join(re.findall(r">([^<>{}]+)<", src_code)))
            text = " ".join(shown).lower()
            leak = [w for w in brand if re.search(r"(?<![a-z0-9])" + re.escape(w) + r"(?![a-z0-9])", text)]
            if leak:
                issues.append(f"코드에 원본 이름이 남음: {leak[0]}")
            cap = m.get("capture") or ""
            src = RAW / "modules" / "sites" / cap
            if cap and re.fullmatch(r"captures/[a-z0-9-]+/[a-z0-9-]+\.jpe?g", cap) and src.exists():
                if not PUBLIC:  # 공개용 출력에는 캡처를 싣지 않는다(아래에서 cap을 비운다 — 카드에 캡처 칸이 생기지 않는다)
                    dst = ROOT / cap
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(src, dst)
                if src.stat().st_size > 200_000:
                    issues.append(f"캡처가 큼({src.stat().st_size // 1000}KB)")
            else:
                if cap:
                    issues.append("캡처 파일 없음 또는 경로 형식 아님")
                cap = ""
            if PUBLIC:
                cap = ""
            if issues:
                lint[mid or fp.name] = issues
            if "id 중복" in issues or "id 형식" in issues or not m.get("html"):
                stat["dropped"] += 1
                continue
            seen.add(mid)
            fits = [v for v in m.get("fits") or [] if v in FITS_VOCAB]
            el = m.get("element") or "기타"
            items.append({"t": "mod", "g": site, "id": mid, "th": slug, "el": el, "seen": d.get("observed") or "", "title": f"{el} — {prose(m.get('variant') or '')}", "summary": prose(m.get("summary") or ""),
                          "learn": prose(m.get("learn") or []), "measured": m.get("measured") or [], "cap": cap, "fits": fits, "use": prose(m.get("use_when") or ""), "avoid": prose(m.get("avoid_when") or ""),
                          "slot": m.get("slot") if m.get("slot") in SLOT_KO else "main", "h": int(m.get("height") or 320), "html": m.get("html") or "", "css": m.get("css") or "", "js": m.get("js") or "",
                          "rt": m.get("react_tailwind") or "", "f": {"type": typ, "el": el, "fits": fits, "slot": SLOT_KO.get(m.get("slot"), "본문")}})
            rt_check(items[-1], "sites")
    groups = list(OrderedDict.fromkeys(i["g"] for i in sorted(items, key=lambda i: i["f"]["type"])))
    items.sort(key=lambda i: groups.index(i["g"]))
    # 유형 키: 모듈 코드를 나눠 담는 파일 이름(data/site-modules/<키>.js). 유형 이름의 가나다순 번호.
    type_key = {t: f"t{n:02d}" for n, t in enumerate(sorted({i["f"]["type"] for i in items}), 1)}
    for i in items:
        i["ck"] = type_key[i["f"]["type"]]
    stat["final"], stat["sites"], stat["lint_flagged"] = len(items), len(themes), len(lint)
    REPORT["topics"]["site-modules"] = dict(stat)
    REPORT.setdefault("lint", {})["sites"] = lint
    tokens = (ROOT / "modules" / "tokens.css").read_text(encoding="utf-8") if TOKEN_NAMES else ""
    need = ("bg", "text", "primary", "onPrimary")
    pals = [{"name": p.get("name"), "mode": p.get("mode") or "light", "roles": {k: v for k, v in (p.get("roles") or {}).items() if isinstance(v, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", v)}}
            for p in (load("color/palette-sets.json") or [])]
    facets = [{"key": "type", "label": "사이트 유형"}, {"key": "el", "label": "요소"}, FITS_FACET, {"key": "slot", "label": "조립 위치", "order": list(SLOT_KO.values())}, RT_FACET]
    guide = [{"h": "이 주제가 다른 점",
              "p": ["레퍼런스 사이트를 실제로 열어 화면을 보고 값을 잰 뒤, 그 사이트의 요소를 모듈로 새로 구현한 것입니다. 배치·비율·간격·글자 크기·모서리·전환 시간은 원본에서 잰 값을 따랐습니다. 원본의 소스 코드와 이미지는 가져오지 않았습니다. 화면 속 회사·사람 이름은 가상의 것으로 바꿨습니다(소셜·앱 장터의 링크에는 그 플랫폼의 이름이 글자로 남아 있습니다). 연락처도 가상의 것으로 바꿨고, 알아볼 수 있는 로고 그림은 일반 도형으로 바꿨습니다. 화면의 문구에는 원본을 참고해 옮기거나 각색한 것이 있습니다. 각 사이트의 디자인과 문구의 권리는 그 사이트에 있습니다." + (" 빼야 할 것이 있으면 이 저장소의 이슈로 알려 주세요." if PUBLIC else "") + " 유료·전용 서체는 이름만 기록하고 시스템 서체로 대신했습니다.",
                    "사이트마다 색·모서리·글자 크기·서체를 담은 테마 세트가 있습니다. 미리보기는 기본으로 그 사이트의 테마를 입혀 보여 주고, 위 \"모든 미리보기에 입힐 색 세트\"에서 기본 토큰이나 다른 색 세트로 바꾸면 같은 구조에 다른 색을 입혀 볼 수 있습니다. 테마 값은 사이트 이름 아래 \"구성·설계 지침·접근성·출처\"에 있습니다.",
                    PUBLIC_NO_CAPTURE if PUBLIC else
                    "모듈마다 \"원본 화면 조각과 견줘 보기\"에 관찰한 날의 원본 화면 캡처가 있습니다. 사이트는 계속 바뀌므로 지금의 모습과 다를 수 있습니다."]}] + GUIDE
    return items, groups, facets, {"tokens": tokens, "guide": rt_guide(guide, "sites"), "palettes": [p for p in pals if all(k in p["roles"] for k in need)], "ginfo": {g: ginfo[g] for g in groups}, "themes": themes,
                                  "chunkDir": CHUNK_DIR, "rtc": rt_page()}


# ---------------------------------------------------------------- 출력

CHUNK_DIR = "data/site-modules/"
CODE_KEYS = ("html", "css", "js", "rt")


def write_chunks(items, ginfo):
    """펼쳐야 보이는 무거운 값 — 모듈 코드(html·css·js·rt)와 사이트 설명 본문(ginfo body) — 을 유형 키별 파일로 내보낸다.
    검색이 보는 칸은 페이지에 남긴다. 코드를 뺀 항목 목록과 본문을 뺀 ginfo를 돌려준다.
    파일은 window.__hubChunk(키, {"m": {모듈 id: {코드}}, "gb": {사이트: 본문}}) 를 한 번 부르는 꼴이다(file:// 에서 fetch 대신 script로 읽는다)."""
    out_dir = OUT / CHUNK_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    chunks, light, light_ginfo = {}, [], {}
    for i in items:
        c = chunks.setdefault(i["ck"], {"m": {}, "gb": {}})
        c["m"][i["id"]] = {k: i[k] for k in CODE_KEYS if i.get(k) or k in ("html", "css")}
        light.append({k: v for k, v in i.items() if k not in CODE_KEYS})
        gi = ginfo.get(i["g"])
        if gi and i["g"] not in light_ginfo:
            light_ginfo[i["g"]] = {"what": gi["what"], **({"ck": i["ck"]} if gi["body"] else {})}
            if gi["body"]:
                c["gb"][i["g"]] = gi["body"]
    sizes = {}
    for key, data in chunks.items():
        text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
        p = out_dir / f"{key}.js"
        p.write_text(f"window.__hubChunk({json.dumps(key)},{text});\n", encoding="utf-8")
        sizes[key] = p.stat().st_size
    removed = []
    for p in out_dir.glob("*.js"):  # 이전 빌드가 남긴 파일(지금 없는 유형 키)
        if p.stem not in chunks:
            p.unlink()
            removed.append(p.name)
    REPORT["chunks"] = {"dir": CHUNK_DIR, "files": len(sizes), "bytes": sum(sizes.values()), "largest": max(sizes.values()), "removed": removed}
    return light, light_ginfo

TOPICS = [
    {"id": "references", "title": "레퍼런스 사이트", "desc": "전세계의 웹·반응형 웹·앱 디자인 갤러리, 자료 사이트, 실제 모범 사이트를 유형별로 모았습니다. 이름을 누르면 그 사이트가 열립니다.",
     "intro": "디자인을 시작할 때 참고할 사이트를 유형별로 모은 목록입니다. \"미리보기\"를 누르면 이 화면 옆에 사이트가 뜨고, 다른 페이지 안에 표시되는 것을 막아 둔 사이트는 새 탭으로 열립니다.", "build": build_refs},
    {"id": "app-types", "title": "앱 유형별 레퍼런스", "desc": "커머스, 채팅, 대시보드처럼 애플리케이션 유형마다 핵심 화면·흐름, UX 요점과 근거, 참고할 실제 서비스를 정리했습니다.",
     "intro": "만들려는 제품의 유형을 찾아 그 유형에서 지켜야 할 것과 참고할 서비스를 확인하는 목록입니다. 유형마다 핵심 화면과 흐름, 근거가 붙은 UX 요점, 접근성에서 걸리는 곳을 적었습니다.", "build": build_apps},
    {"id": "techniques", "title": "디자인 기법", "desc": "시각 스타일, 레이아웃·반응형·타이포그래피·컬러, 인터랙션·모션, UX 패턴과 원칙을 기법 단위로 정리했습니다.",
     "intro": "화면을 설계할 때 쓰는 기법을 하나씩 정리한 목록입니다. 기법마다 무엇인지, 언제 쓰는지, 구현 요령과 주의할 점, 출처를 적었습니다.",
     "build": lambda: build_grouped([("techniques/visual-style.json", "시각 스타일·트렌드"), ("techniques/layout-responsive.json", "레이아웃·반응형·타이포·컬러"),
                                     ("techniques/interaction-motion.json", "인터랙션·모션"), ("techniques/ux-patterns.json", "UX 패턴·원칙")], "techniques")},
    {"id": "site-modules", "title": "사이트에서 뽑은 모듈", "desc": "유형별 대표 사이트를 실제로 열어 측정하고, 헤더·히어로·기능 섹션·가격표·푸터 같은 요소를 모듈로 구현했습니다. 사이트별 테마 세트와 원본 화면 조각이 함께 있습니다.",
     "intro": "좋은 사이트의 디자인 요소를 조립할 수 있는 모듈로 옮겨 온 창고입니다. 사이트마다 디자인 언어 요약과 테마 세트가 있고, 요소마다 실제로 동작하는 구현, 원본에서 잰 값, 배울 점, 원본 화면 조각이 있습니다. 원본의 코드와 이미지는 가져오지 않고 새로 썼고, 화면의 문구에는 원본을 참고해 옮기거나 각색한 것이 있습니다.",
     "build": build_site_modules},
    {"id": "components", "title": "UI 요소 모듈", "desc": "헤더, 사이드바, 모달, 버튼처럼 화면을 이루는 요소를 조립할 수 있는 모듈로 모았습니다. 실제로 동작하는 미리보기와 HTML·CSS 코드, React + Tailwind 코드가 있습니다.",
     "intro": "화면을 이루는 요소를 변형별 모듈로 모은 창고입니다. 모듈마다 실제로 동작하는 미리보기와 복사할 코드, 어울리는 상황 라벨이 있습니다. 색 세트를 골라 모든 모듈에 입혀 보고, 모듈을 조립대에 담아 한 화면으로 합쳐 볼 수 있습니다.",
     "build": lambda: build_modules("components")},
    {"id": "animations", "title": "애니메이션", "desc": "호버·누름 피드백, 로딩과 등장, 화면 전환, 스크롤 연출, 텍스트·배경·3D 표현을 실제로 움직이는 데모와 코드로 모았습니다.",
     "intro": "움직임을 직접 재생해 보고 코드를 가져가는 창고입니다. 데모마다 트리거, 쓰는 기법, 지속 시간과 이징, 브라우저 지원, 어울리는 상황을 적었습니다. 운영체제에서 동작 줄이기를 켜 두면 데모가 움직이지 않습니다.",
     "build": lambda: build_modules("animations")},
    {"id": "color", "title": "색 조합 세트", "desc": "색 관계와 대비의 원리, 실제 색상값으로 된 팔레트 세트와 화면 적용 예시, 조합별·업종별·문화권별로 어울리는 상황을 정리했습니다.",
     "intro": "색을 어떻게 잡고 화면에 어떻게 배정하는지를 다룹니다. 절차와 원리를 먼저 읽고, 팔레트 세트에서 실제 색상값과 명도 대비를 확인한 뒤, 상황별 권고에서 만들려는 제품에 맞는 방향을 고르세요. 팔레트의 색상값은 출처에 있는 값 그대로입니다.", "build": build_color},
    {"id": "accessibility", "title": "접근성·사용성 지침", "desc": "색, 글자, 터치 타깃, 폼, 포커스처럼 디자인 요소별로 무엇이 접근성 좋고 쓰기 편한지 기준 수치와 근거를 정리했습니다.",
     "intro": "디자인 요소마다 \"이렇게 하라\"는 지침과 그 근거를 모은 목록입니다. 근거 유형이 \"논쟁 중\"인 항목은 널리 알려졌지만 근거가 약하거나 반박된 것입니다.", "build": build_a11y},
    {"id": "frontend-patterns", "title": "프론트엔드 구현 패턴·최적화", "desc": "컴포넌트·상태·데이터 페칭·폼 같은 구현 패턴과 렌더링 방식, Core Web Vitals, 로딩·런타임 성능 최적화 기법을 정리했습니다.",
     "intro": "디자인을 코드로 옮길 때 쓰는 구현 패턴과 성능을 올리는 방법을 모은 목록입니다. 항목마다 어떤 문제를 푸는지, 언제 쓰는지, 구현 요령과 주의할 점을 적었습니다.",
     "build": lambda: build_grouped([("frontend/implementation-patterns.json", "구현 패턴"), ("frontend/rendering-performance.json", "렌더링·성능 최적화")], "frontend-patterns")},
    {"id": "frontend-architecture", "title": "프레임워크별 패턴·아키텍처", "desc": "React, Vue, Angular, Svelte 등 프레임워크별 권장 패턴과 API 프록시·BFF, 모듈 경계, 마이크로 프론트엔드 같은 아키텍처 설계를 정리했습니다.",
     "intro": "프레임워크마다 권장하는 짜는 법과, 프론트엔드 시스템을 나누고 백엔드와 잇는 설계 패턴을 모은 목록입니다. 프레임워크 항목의 배지는 읽은 공식 문서의 버전입니다.",
     "build": lambda: build_grouped([("frontend/framework-patterns.json", "프레임워크별 패턴"), ("frontend/architecture.json", "아키텍처·설계")], "frontend-architecture")},
    {"id": "books", "title": "책", "desc": "UX, UI, 접근성, 타이포그래피, 반응형, 디자인 시스템 등 분야별 책 목록입니다. 무료로 읽을 수 있는 책을 표시했습니다.",
     "intro": "분야별로 읽을 책을 모은 목록입니다. \"서지 확인\" 배지는 제목·저자·연도를 서점이나 도서 정보 서비스에서 대조했는지를 나타냅니다.", "build": build_books},
    {"id": "papers", "title": "논문·연구", "desc": "UI 설계의 근거가 되는 HCI 논문, 연구 보고서, 표준 문서를 주제별로 모으고 설계 시사점을 붙였습니다.",
     "intro": "\"왜 그렇게 설계하는가\"의 근거가 되는 연구를 모은 목록입니다. 항목마다 핵심 발견과 UI 설계에 주는 시사점을 적었습니다.", "build": build_papers},
    {"id": "talks", "title": "강연·강좌", "desc": "WWDC, Google I/O, Config, CSS Day 등의 강연 영상과 슬라이드, 무료 강좌, 채널을 주제별로 모았습니다.",
     "intro": "영상과 발표 자료로 배울 수 있는 자료를 모은 목록입니다. 제목을 누르면 영상이나 자료 페이지가 열립니다.", "build": build_talks},
]
# 공개용 출력에서 바꾸는 주제 문구(캡처를 싣지 않으므로 "원본 화면 조각"을 말하지 않는다)
PUBLIC_TOPIC_TEXT = {"site-modules": {
    "desc": "유형별 대표 사이트를 실제로 열어 측정하고, 헤더·히어로·기능 섹션·가격표·푸터 같은 요소를 모듈로 구현했습니다. 사이트별 테마 세트와 원본 사이트 링크가 함께 있습니다.",
    "intro": "좋은 사이트의 디자인 요소를 조립할 수 있는 모듈로 옮겨 온 창고입니다. 사이트마다 디자인 언어 요약과 테마 세트가 있고, 요소마다 실제로 동작하는 구현, 원본에서 잰 값, 배울 점이 있습니다. 원본의 코드와 이미지는 가져오지 않고 새로 썼고, 화면의 문구에는 원본을 참고해 옮기거나 각색한 것이 있습니다."}}
if PUBLIC:
    for _t in TOPICS:
        _t.update(PUBLIC_TOPIC_TEXT.get(_t["id"], {}))


def md_escape(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def to_markdown(t, items, groups, extra=None):
    out = [f"# {t['title']}", "", f"{t['intro']} 이 문서는 {TODAY}에 만들었고, 같은 내용을 화면으로 보려면 `{t['id']}.html`을 엽니다.", "",
           f"전체 {len(items)}개 항목이 아래 {len(groups)}개 유형으로 나뉘어 있습니다.", ""]
    for g in groups:
        out.append(f"- {g}: {sum(1 for i in items if i['g'] == g)}개")
    for g in groups:
        arr = [i for i in items if i["g"] == g]
        out += ["", f"## {g} ({len(arr)}개)", ""]
        if arr[0]["t"] == "ref":
            out += ["아래 표는 이 유형의 사이트를 이름, 세부 유형, 설명, 지역 순으로 보여 줍니다.", "", "| 이름 | 세부 유형 | 설명 | 지역 |", "|---|---|---|---|"]
            for i in arr:
                out.append(f"| [{md_escape(i['name'])}]({i['url']}) | {md_escape(i['sub']) or '해당 없음'} | {md_escape(i['desc'])} | {i['f']['region']} |")
            continue
        gi = (extra or {}).get("ginfo", {}).get(g)
        if gi:
            out += [gi["what"], ""]
            for b in gi["body"]:
                if b.get("ul"):
                    out += [f"{b['l']}:", ""] + [f"- {x}" for x in b["ul"]] + [""]
                elif b.get("links"):
                    out += [f"{b['l']}:", ""] + [f"- [{x['n']}]({x['u']})" if x.get("u") else f"- {x['n']}" for x in b["links"]] + [""]
        for i in arr:
            if i["t"] == "mod":
                out += [f"### {i['title']}", "", f"모듈 id `{i['id']}` · 조립 위치: {SLOT_KO.get(i['slot'], i['slot'])}" + (f" · 어울리는 상황: {', '.join(i['fits'])}" if i["fits"] else ""), ""]
                for label, key in (("배울 점", "learn"), ("원본에서 잰 값", "measured")):
                    if i.get(key):
                        out += [label + ":", ""] + [f"- {x}" for x in i[key]] + [""]
                for label, key in (("", "summary"), ("쓰는 상황: ", "use"), ("피할 상황: ", "avoid"), ("트리거: ", "trigger"), ("기법: ", "technique"), ("지속 시간·이징: ", "timing"), ("브라우저 지원: ", "support"), ("구현 메모: ", "notes")):
                    if i.get(key):
                        out += [label + i[key], ""]
                for lang, key in (("html", "html"), ("css", "css"), ("js", "js"), ("tsx", "rt")):
                    if i.get(key):
                        fence = "````" if "```" in i[key] else "```"
                        out += [fence + lang, i[key].rstrip(), fence, ""]
                continue
            name = i.get("name") or i.get("title")
            out += [f"### [{name}]({i['url']})" if i.get("url") and i["t"] == "note" else f"### {name}", ""]
            if i.get("sub"):
                out += [i["sub"], ""]
            bs = [b["t"] for b in i.get("badges") or []]
            if bs:
                out += ["분류: " + " / ".join(bs), ""]
            if i["t"] == "pal":
                if i.get("impression"):
                    out += [i["impression"], ""]
                if i["roles"]:
                    out += ["아래 표는 역할별 색상값입니다.", "", "| 역할 | 색상값 |", "|---|---|"] + [f"| {k} | `{v}` |" for k, v in i["roles"].items()] + [""]
                if i["contrast"]:
                    out += ["아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.", "", "| 색 쌍 | 대비 |", "|---|---|"] + [f"| {c['pair']} | {c['ratio']:.2f}:1 |" for c in i["contrast"]] + [""]
                for label, key in (("어울리는 상황", "fits"), ("주의", "caution")):
                    if i.get(key):
                        out += [f"{label}: {i[key]}", ""]
                if i.get("extra"):
                    out += ["원천 팔레트의 나머지 색: " + ", ".join(f"{e['name']} `{e['hex']}`" for e in i["extra"]), ""]
                if i.get("url"):
                    out += [f"출처: [{i['source']}]({i['url']})", ""]
                continue
            if i.get("lead"):
                out += [i["lead"], ""]
            for b in i.get("body") or []:
                if b.get("p"):
                    out += [f"{b['l']}: {b['p']}", ""]
                elif b.get("ul"):
                    out += [f"{b['l']}:", ""] + [f"- {x}" for x in b["ul"]] + [""]
                elif b.get("links"):
                    out += [f"{b['l']}:", ""] + [f"- [{x['n']}]({x['u']})" if x.get("u") else f"- {x['n']}" for x in b["links"]] + [""]
    return "\n".join(out).rstrip() + "\n"


def collect_used_urls(results):
    """만든 페이지에 실제로 실린 http(s) 주소."""
    urls = set()

    def walk(v, key=None):
        if isinstance(v, str):
            if key in ("url", "u") and v.startswith("http"):
                urls.add(v)
        elif isinstance(v, list):
            for x in v:
                walk(x, key)
        elif isinstance(v, dict):
            for k, x in v.items():
                if k not in ("html", "css", "js", "rt"):
                    walk(x, k)
    for _, items, _, _, extra in results:
        walk(items)
        walk(extra.get("ginfo"))
    return urls


def render(template, payload):
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return template.replace("__TITLE__", payload["title"]).replace("__DATA__", data)


def copy_public():
    """공개용 출력 폴더에 스크립트·스타일(PUBLIC_COPY)과 public/ 의 파일(README 등)을 복사한다. 그 밖의 것은 복사하지 않는다."""
    n = 0
    # 공개판에만 주석 · 문자열의 일부를 바꾼다(raw/patches/public/*.json: {"file", "before", "after"} — 원본 파일은 그대로).
    # 바꿀 글자를 이 파일에 적으면 복사본에 그 글자가 남으므로 목록은 공개하지 않는 raw/ 에 둔다.
    scrub = [e for p in sorted((RAW / "patches" / "public").glob("*.json")) for e in json.loads(p.read_text(encoding="utf-8"))] if (RAW / "patches" / "public").exists() else []
    for pat in PUBLIC_COPY:
        for src in sorted(ROOT.glob(pat)):
            if src.is_file():
                dst = PUBLIC / src.relative_to(ROOT)
                dst.parent.mkdir(parents=True, exist_ok=True)
                rel = src.relative_to(ROOT).as_posix()
                mine = [e for e in scrub if e["file"] == rel]
                if mine:
                    text = src.read_text(encoding="utf-8")
                    for e in mine:
                        if e["before"] not in text:
                            REPORT["notes"].append(f"공개판 거르기의 before 가 {rel} 에 없음: {e.get('why', '')}")
                        text = text.replace(e["before"], e["after"])
                    dst.write_text(text, encoding="utf-8")
                else:
                    shutil.copyfile(src, dst)
                n += 1
    extra = sorted(p for p in PUBLIC_EXTRA.iterdir() if p.is_file()) if PUBLIC_EXTRA.exists() else []
    if not any(p.name == "README.md" for p in extra):
        REPORT["notes"].append(f"공개용 README 없음: {PUBLIC_EXTRA / 'README.md'}")
    for src in extra:
        shutil.copyfile(src, PUBLIC / src.name)
        n += 1
    print(f"공개용 출력: {PUBLIC} — 페이지·md·data 외에 복사한 파일 {n}개(캡처를 싣지 않음)")
    # 이 빌드가 만들지 않는 것(숨은 파일 · 폴더, 이미지)이 출력 폴더에 있으면 알린다 — 지우지는 않는다(올리기 전에 지운다).
    img = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".bmp", ".ico", ".svg", ".tif", ".tiff", ".heic"}
    stray = sorted({p.relative_to(PUBLIC).parts[0] if p.relative_to(PUBLIC).parts[0].startswith(".") else p.relative_to(PUBLIC).as_posix()
                    for p in PUBLIC.rglob("*") if p.name not in (".gitignore", ".nojekyll")
                    and (any(x.startswith(".") for x in p.relative_to(PUBLIC).parts) or (p.is_file() and p.suffix.lower() in img))})
    if stray:
        print(f"경고: 공개용 출력 폴더에 공개 대상이 아닌 것 {len(stray)}개(숨은 파일·폴더 또는 이미지) — 올리기 전에 지운다: {', '.join(stray[:10])}", file=sys.stderr)


def shape_check():
    """모듈마다 React 판에만 있는 도형을 허용 목록(RT_ONLY_ALLOW)과 견준다. 일반 도형 하나뿐인 SVG(원 · 네모 · 마름모 …)는 로고가 아니므로 센 뒤 넘긴다.
    밖의 것이 있으면 공개용 빌드는 그 모듈을 적고 1 로 끝난다(원래 빌드는 메모로 남긴다)."""
    bad, allowed, simple, used = [], 0, 0, set()
    social, marks, rules, carried = Counter(), Counter(), Counter(), 0
    for mid, log in SHAPE_LOG.items():
        social.update(log["social"])
        marks.update(log["marks"])
        rules.update(log["rules"])
        carried += log["carried"]
        if log["note"]:
            REPORT["notes"].append(f"{mid}: {log['note']}")
        for s, one in log["rt_only"]:
            if (mid, s) in RT_ONLY_ALLOW:
                allowed += 1
                used.add((mid, s))
            elif one:
                simple += 1
            else:
                bad.append((mid, s))
    REPORT["logoShapes"] = {"rules": sum(rules.values()), "rulesUnused": len([s for s in SHAPE_RULES if s not in rules]), "carriedToReact": carried,
                            "social": {f"{n} {side}": c for (n, side), c in sorted(social.items())}, "socialMarks": dict(sorted(marks.items())), "reactOnly": {"allowed": allowed, "simpleShape": simple, "other": len(bad)}}
    for k in RT_ONLY_ALLOW:
        if k not in used:
            REPORT["notes"].append(f"React 판 도형 허용 목록의 항목이 쓰이지 않음: {k[0]}")
    for s in SHAPE_RULES:
        if s not in rules:
            REPORT["notes"].append(f"도형 규칙이 어느 SVG 에도 맞지 않음: {SHAPE_RULES[s].get('why', '')}")
    print("로고 · 소셜 도형:", REPORT["logoShapes"])
    if bad:
        lines = [f"  {mid}: {s[:100]}" for mid, s in bad]
        if PUBLIC:
            print(f"React 판에만 있는 도형 {len(bad)}개(허용 목록 밖) — HTML 판과 같은 도형으로 바꾸거나 raw/patches/check/ 에 까닭과 함께 적는다:", *lines, sep="\n", file=sys.stderr)
            sys.exit(1)
        REPORT["notes"].append(f"React 판에만 있는 도형 {len(bad)}개(허용 목록 밖): " + ", ".join(sorted({mid for mid, _ in bad})))


def main():
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    if PUBLIC:
        # 브라우저가 저절로 요청하는 /favicon.ico 는 Pages 의 하위 경로에서 404 가 된다 — 빈 아이콘을 박아 요청을 없앤다.
        # 단순화: 공개용에만 넣는다(원래 빌드의 출력을 바꾸지 않으려고). template.html 에 넣으면 두 출력이 같아진다.
        template = template.replace('<head>\n<meta charset="utf-8">\n', '<head>\n<meta charset="utf-8">\n<link rel="icon" href="data:,">\n', 1)
        if 'rel="icon"' not in template:
            REPORT["notes"].append("공개용 빈 아이콘을 넣을 자리(<head> 다음 charset 줄)를 template.html 에서 찾지 못함")
        for bad in ("captures", "raw", "tools"):
            if (PUBLIC / bad).exists():
                sys.exit(f"공개용 출력 폴더에 {bad}/ 가 있다 — 지우고 다시 돌린다: {PUBLIC / bad}")
    (OUT / "md").mkdir(parents=True, exist_ok=True)
    results = []
    for t in TOPICS:
        res = t["build"]()
        items, groups, facets = res[:3]
        if items:
            results.append((t, items, groups, facets, res[3] if len(res) > 3 else {}))
        else:
            REPORT["notes"].append(f"{t['id']}: 데이터가 없어 만들지 않음")
    shape_check()  # 페이지를 쓰기 전에 — 공개용 빌드는 여기서 멈출 수 있다
    nav =[{"file": t["id"] + ".html", "title": t["title"]} for t, *_ in results]
    built = []
    for t, items, groups, facets, extra in results:
        page = {"items": items, **extra}
        if extra.get("chunkDir"):  # 사이트 모듈: 무거운 값은 유형 파일로(Markdown은 아래에서 전체 값으로 만든다)
            page["items"], page["ginfo"] = write_chunks(items, extra["ginfo"])
        payload = {"kind": "list", "file": t["id"] + ".html", "title": t["title"], "intro": t["intro"], "nav": nav, "groups": groups, "facets": facets, "built": TODAY, **page}
        (OUT / (t["id"] + ".html")).write_text(render(template, payload), encoding="utf-8")
        (OUT / "md" / (t["id"] + ".md")).write_text(to_markdown(t, items, groups, extra), encoding="utf-8")
        built.append({"file": t["id"] + ".html", "md": f"md/{t['id']}.md", "title": t["title"], "count": len(items), "desc": t["desc"]})
    info = patched("info.json") or []  # raw/patches/*.json 의 "info.json" 치환을 적용한다
    # raw/info.json 의 "React 코드는 실행해 확인하지 않았다" 한 줄을 이번 빌드의 검사 결과로 바꾼다(개수는 보고서에서 센다).
    rc = sum(REPORT.get("rt", {}).values(), Counter())
    rt_line = " ".join(rt_texts(rc)) + " HTML·CSS·JS 코드는 미리보기로 실행되는 그 코드입니다." if RT else None
    hit = 0
    for s in info:
        for k in ("p", "ul"):
            for n, x in enumerate(s.get(k) or []):
                if "React + Tailwind" in x and "실행해 확인하지 않았습니다" in x and rt_line:
                    s[k][n], hit = rt_line, hit + 1
    if rt_line and not hit:
        REPORT["notes"].append("info.json에서 React 검사 안내를 바꿀 문장을 찾지 못함 — 목차의 '알아 둘 한계'를 확인할 것")
    if OUT != ROOT:  # 공개판에는 raw/ 가 없다 — "다시 만드는 법" 끝에 그 사실을 붙인다
        sec = next((s for s in info if "다시 만드는 법" in s.get("h", "")), None)
        if not sec:
            sys.exit("info.json 에 '다시 만드는 법' 구역이 없어 공개판 안내를 붙이지 못함")
        sec.setdefault("p", []).append("이 저장소에는 raw 폴더가 없어 여기서 다시 만들 수는 없습니다(README 참고).")
    used = collect_used_urls(results)
    kinds = Counter(link_state(u) for u in used)
    info.append({"h": "링크 검사 결과", "p": [
        f"이 창고에 실린 주소 {len(used):,}개를 자동으로 열어 보았습니다. 정상 응답 {kinds['ok']:,}개, 자동 접속을 거절한 곳(봇 차단 등) {kinds['bot']:,}개, 응답이 없던 곳 {kinds['slow']:,}개, 검사하지 않은 곳 {kinds['unk']:,}개입니다. 거절하거나 응답이 없던 곳도 브라우저로는 열릴 수 있어 목록에 남겼고, 주소가 없어진 곳(404, 도메인 없음)은 뺐습니다.",
        f"레퍼런스 사이트 {REPORT['topics']['references']['final']:,}개 가운데 {REPORT['topics']['references']['embeddable']:,}개는 페이지 안 미리보기가 됩니다. 나머지는 사이트가 다른 페이지 안에 표시되는 것을 막았거나 자동 검사에서 응답을 확인하지 못해 새 탭으로만 열립니다."]})
    index = {"kind": "index", "file": "index.html", "title": "디자인 레퍼런스 허브",
             "intro": f"접근성 좋고 쓰기 편한 프론트엔드 UI/UX를 설계하려고 모은 레퍼런스와 기법 모음입니다. 주제마다 파일 하나로 나뉘어 있고, 전체 {sum(b['count'] for b in built):,}개 항목이 들어 있습니다. {TODAY}에 만들었습니다.",
             "nav": nav, "topics": built, "info": info}
    (OUT / "index.html").write_text(render(template, index), encoding="utf-8")
    if CODE_PATCHES:
        used = Counter()
        for (n, _), c in CODE_PATCH_HITS.items():
            used[n] += c
        REPORT["codePatches"] = {"entries": len(CODE_PATCHES), "replaced": sum(used.values()), "files": len({f for _, f in CODE_PATCH_HITS})}
        for n, e in enumerate(CODE_PATCHES):
            if not used[n]:
                REPORT["notes"].append(f"코드 치환 before가 모듈 파일에 없음: {e['file']} — {e.get('why', '')}")
    REPORT["built"] = built
    REPORT["rtReports"] = {k: (r["_file"] + " " + r["_date"]) if r else None for k, r in RTS.items()}
    if PUBLIC:
        copy_public()
    else:  # 공개용 출력은 보고서를 남기지 않는다(raw/ 를 건드리지 않는다)
        (RAW / "build-report.json").write_text(json.dumps(REPORT, ensure_ascii=False, indent=1), encoding="utf-8")
    for b in built:
        print(f"{b['count']:>6}  {b['file']}")
    print("합계", sum(b["count"] for b in built))
    for k, v in REPORT["topics"].items():
        print(" ", k, v)
    print("치환:", {k: v for k, v in REPORT["patches"].items() if v["entries"]})
    if REPORT.get("codePatches"):
        print("코드 치환(raw/patches/code):", REPORT["codePatches"])
    print("링크:", {k: (len(v) if isinstance(v, list) else v) for k, v in REPORT["links"].items()})
    print("없는 원본:", REPORT["missing"])
    if REPORT.get("chunks"):
        c = REPORT["chunks"]
        print(f"모듈 코드 파일({c['dir']}): {c['files']}개, 합계 {c['bytes'] / 1e6:.1f}MB, 가장 큰 것 {c['largest'] / 1e6:.2f}MB, 지운 낡은 파일 {c['removed']}")
    unused = [e["before"] for e in PHRASES if e["before"] not in PHRASE_HITS]
    REPORT["phrases"] = {"entries": len(PHRASES), "replaced": sum(PHRASE_HITS.values()), "unused": unused}
    print("표현 치환(phrases.json):", REPORT["phrases"]["replaced"], "곳", "| 안 쓰인 항목:", unused)
    print("React 코드 검사(보고서 " + ", ".join(f"{k}={v or '없음'}" for k, v in REPORT["rtReports"].items()) + "):", {k: dict(v) for k, v in REPORT.get("rt", {}).items()})
    for kind, lint in REPORT.get("lint", {}).items():
        print(f"모듈 검사({kind}): 걸린 모듈 {len(lint)}개")
        for mid, issues in list(lint.items())[:12]:
            print("   ", mid, "—", "; ".join(issues))
    for n in REPORT["notes"]:
        print("메모:", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
