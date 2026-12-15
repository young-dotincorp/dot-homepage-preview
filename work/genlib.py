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

