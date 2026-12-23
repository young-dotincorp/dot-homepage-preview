# work/genlib.py — 생성기들이 같이 쓰는 작은 도우미(12/10).
import re


def put_css(head, css):
    """머리(<head> 부분)에 이 페이지만의 CSS 를 넣는다.
    예전에는 dotpadx.html 의 <style> 끝에 붙였는데, 12/09 공용 CSS 를 파일로 꺼낸 뒤 dotpadx 에 <style> 이 없어져
    replace('</style>') 가 아무 일도 안 해 페이지 CSS 가 통째로 빠졌다. <style> 이 없으면 site.css 링크 바로 뒤에 새로 만든다."""
    if '</style>' in head:
        return head.replace('</style>', css + '</style>', 1)
    m = re.search(r'<link rel="stylesheet" href="assets/site\.css\?v=[^"]*">\n?', head)
    at = m.end() if m else head.index('</head>')
    return head[:at] + '<style>' + css + '</style>' + head[at:]


def pinart_svg(on, icon_paths, label, C=60, R=40):
    """핀 그림(.pinart) — 왼쪽 원본 아이콘 → 점선 → 오른쪽 닷패드 60×40 핀 격자에 솟은 모양.
    gen_np.py 의 pinart 와 같은 그림(같은 좌표 · 같은 그라데이션). on = {(x, y)} 올라온 핀, icon_paths = Tabler path 문자열들"""
    W, H = 640, 400
    gx0, gy0, p = 262, 84, 5.9
    pts = sorted(on, key=lambda q: (q[1], q[0])); tot = max(1, len(pts))
    dots = ''.join(f'<circle class="r" cx="{gx0 + x*p:.1f}" cy="{gy0 + y*p:.1f}" r="2.35" style="--d:{round(i*55/tot)}"/>' for i, (x, y) in enumerate(pts) if 0 <= x < C and 0 <= y < R)
    grid = (f'<pattern id="pinF" x="{gx0 - p/2:.2f}" y="{gy0 - p/2:.2f}" width="{p}" height="{p}" patternUnits="userSpaceOnUse"><circle class="f" cx="{p/2}" cy="{p/2}" r=".8"/></pattern>'
            f'<rect x="{gx0 - p/2:.2f}" y="{gy0 - p/2:.2f}" width="{C*p:.1f}" height="{R*p:.1f}" fill="url(#pinF)"/>')
    ic = ''.join(f'<path d="{d}"/>' for d in icon_paths)
    return (f'<svg class="pinart" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" aria-hidden="true">'
            f'<defs><linearGradient id="pinG" gradientUnits="userSpaceOnUse" x1="260" y1="60" x2="610" y2="280"><stop offset="0" stop-color="#f77745"/><stop offset=".5" stop-color="#b462f3"/><stop offset="1" stop-color="#fb8e60"/></linearGradient></defs>'
            f'<g transform="translate(64 140) scale(4.2)"><g class="ln" style="stroke-width:.4">{ic}</g></g>'
            f'<foreignObject x="0" y="283" width="228" height="64"><div xmlns="http://www.w3.org/1999/xhtml" style="font:500 13px/1.5 var(--f-mono);letter-spacing:.06em;color:#6e6e73;text-align:center;word-break:keep-all;text-wrap:pretty">{label}</div></foreignObject>'
            f'<path class="ar" d="M178 190 C205 190 220 190 250 190"/>'
            f'{grid}{dots}</svg>')



# ── 공용 파일 링크(12/23) ───────────────────────────────────────────────
# 왜: 생성기가 'product.css?v=1215b' 처럼 캐시 번호까지 글자 그대로 찾아 바꿨다. 번호를 올리면 못 찾아 멈추거나(usecase · dotpad · svc)
#     링크를 조용히 빠뜨렸다(irn · lab · support). 이제 이름으로만 찾고, 번호는 지금 html 에서 읽는다 → 번호를 올려도 생성기는 고칠 것이 없다.
import collections, functools, glob, json, os
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_LINK = r'<link rel="stylesheet" href="assets/{}\.css(?:\?v=[0-9A-Za-z]+)?">'
_ASSET = re.compile(r'assets/([A-Za-z0-9_-]+\.(?:css|js))\?v=([0-9A-Za-z]+)')


@functools.lru_cache(None)
def asset_versions():
    """지금 html 들이 쓰는 {파일: 캐시 번호}. 쪽마다 다르면 가장 많이 쓰는 번호."""
    n = collections.defaultdict(collections.Counter)
    for f in sorted(glob.glob(os.path.join(_ROOT, '*.html'))):
        if os.path.basename(f) in ('admin.html', 'styleguide.html'):
            continue
        for name, v in _ASSET.findall(open(f, encoding='utf-8').read()):
            n[name][v] += 1
    return {k: c.most_common(1)[0][0] for k, c in n.items()}


def fresh(s):
    """공용 css · js 의 ?v= 를 지금 쓰는 번호로. 쪽을 파일로 쓰기 직전에 부른다."""
    v = asset_versions()
    return _ASSET.sub(lambda m: f'assets/{m[1]}?v={v.get(m[1], m[2])}', s)


def keep_css(head, *names):
    """틀로 빌려 온 머리에서 이 쪽이 쓰는 공용 CSS 만 남긴다(예: 닷 패드 X 전용 pd-stage.css 가 따라오지 않게)."""
    return re.sub(r'\n?' + _LINK.format(r'([A-Za-z0-9_-]+)'), lambda m: m[0] if m[1] in names else '', head)


def add_css(head, after, *names, sep=''):
    """after.css 링크 바로 뒤에 names 를 차례로 넣는다. 자리를 못 찾으면 조용히 넘어가지 않고 멈춘다."""
    links = ''.join(f'{sep}<link rel="stylesheet" href="assets/{n}.css?v=0">' for n in names)
    out, k = re.subn('(' + _LINK.format(re.escape(after)) + ')', lambda m: m[1] + links, head, count=1)
    if k != 1:
        raise SystemExit(f'✗ 머리에 {after}.css 링크가 없어 {", ".join(names)}.css 를 넣지 못했습니다.')
    return out


@functools.lru_cache(None)
def _tabler():
    return json.load(open(os.path.join(_ROOT, 'work', 'parts', 'tabler.json'), encoding='utf-8'))


def tabler(name):
    """Tabler 바깥선 아이콘의 path 들. 원본: work/parts/tabler.json(@tabler/icons 3.36.0 에서 쓰는 것만).
    새 아이콘은 https://tabler.io/icons 의 path 를 그 파일에 더한다."""
    icons = _tabler()
    if name not in icons:
        raise SystemExit(f'✗ 아이콘 {name} 이 work/parts/tabler.json 에 없습니다.')
    return ''.join(f'<path d="{d}"/>' for d in icons[name])
