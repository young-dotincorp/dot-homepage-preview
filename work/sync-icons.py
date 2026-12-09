#!/usr/bin/env python3
"""work/sync-icons.py — 아이콘 공통 부품(스프라이트). 12/09

왜: 같은 Tabler 아이콘이 16쪽에 SVG 로 900여 번 복사돼 있었다(화살표 하나가 200번 가까이).
    바닥글처럼 «한 원본 → 모든 페이지»로 바꾼다.

원본: 아래 ICONS(이름 → 24×24 path). 이 스크립트가 assets/icons.svg(<symbol id="i-이름">)를 만들고,
      페이지 안의 같은 모양 SVG 를 <svg …><use href="assets/icons.svg?v=…#i-이름"/></svg> 로 바꾼다.
      바깥 <svg> 의 class·크기·선 굵기·aria 는 그대로 둔다(선 색·굵기는 바깥 <svg> 에서 물려받는다).

쓰는 법: 생성기(build.py · gen_*.py) 다음, sync-footer.py 와 함께 돌린다. 되풀이해도 안전하다.
    python3 work/sync-icons.py          # 바꾸기
    python3 work/sync-icons.py --check  # 바꿀 것이 남았는지 보기(남으면 종료 코드 1)

새 아이콘: Tabler(https://tabler.io/icons) 의 path 만 ICONS 에 더한다. 페이지에는 <svg … viewBox="0 0 24 24" …><use href="assets/icons.svg?v=…#i-이름"/></svg>.
주의: <use> 안쪽은 CSS 선택자(svg path …)가 닿지 않는다. 아이콘 path 를 CSS 로 고쳐야 하면 그 아이콘은 여기 넣지 않는다.
JS 안의 아이콘(mega.js · site.js · hub.js)은 아직 옮기지 않았다(다음 단계).
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
V = '1209a'
SPRITE = 'assets/icons.svg'

ICONS = {
    'chevron-right': '<path d="M9 6l6 6l-6 6"/>',
    'chevron-up': '<path d="M6 15l6 -6l6 6"/>',
    'chevron-left': '<path d="M15 6l-6 6l6 6"/>',
    'arrow-up-right': '<path d="M17 7l-10 10"/><path d="M8 7l9 0l0 9"/>',
    'arrow-right': '<path d="M5 12l14 0"/><path d="M13 18l6 -6"/><path d="M13 6l6 6"/>',
    'arrow-up': '<path d="M12 5l0 14"/><path d="M18 11l-6 -6"/><path d="M6 11l6 -6"/>',
    'arrow-down': '<path d="M12 5l0 14"/><path d="M18 13l-6 6"/><path d="M6 13l6 6"/>',
    'player-pause': '<path d="M6 5m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/><path d="M14 5m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/>',
    'player-play': '<path d="M7 4v16l13 -8z"/>',
    'x': '<path d="M18 6l-12 12"/><path d="M6 6l12 12"/>',
    'plus': '<path d="M12 5l0 14"/><path d="M5 12l14 0"/>',
    'circle-plus': '<path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0"/><path d="M9 12h6"/><path d="M12 9v6"/>',
    'circle-arrow-up-right': '<path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0"/><path d="M15 9l-6 6"/><path d="M15 15v-6h-6"/>',
    'brand-youtube': '<path d="M2 8a4 4 0 0 1 4 -4h12a4 4 0 0 1 4 4v8a4 4 0 0 1 -4 4h-12a4 4 0 0 1 -4 -4v-8z"/><path d="M10 9l5 3l-5 3z"/>',
    'brand-instagram': '<path d="M4 8a4 4 0 0 1 4 -4h8a4 4 0 0 1 4 4v8a4 4 0 0 1 -4 4h-8a4 4 0 0 1 -4 -4z"/><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0"/><path d="M16.5 7.5v.01"/>',
    'brand-linkedin': '<path d="M8 11v5"/><path d="M8 8v.01"/><path d="M12 16v-5"/><path d="M16 16v-3a2 2 0 1 0 -4 0"/><path d="M3 7a4 4 0 0 1 4 -4h10a4 4 0 0 1 4 4v10a4 4 0 0 1 -4 4h-10a4 4 0 0 1 -4 -4z"/>',
    'brand-facebook': '<path d="M7 10v4h3v7h4v-7h3l1 -4h-4v-2a1 1 0 0 1 1 -1h3v-4h-3a5 5 0 0 0 -5 5v2h-3"/>',
    'brand-x': '<path d="M4 4l11.733 16h4.267l-11.733 -16z"/><path d="M4 20l6.768 -6.768m2.46 -2.46l6.772 -6.772"/>',
    'article': '<path d="M3 4m0 2a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2z"/><path d="M7 8h10"/><path d="M7 12h10"/><path d="M7 16h10"/>',
    'copy': '<path d="M7 9.667a2.667 2.667 0 0 1 2.667 -2.667h8.666a2.667 2.667 0 0 1 2.667 2.667v8.666a2.667 2.667 0 0 1 -2.667 2.667h-8.666a2.667 2.667 0 0 1 -2.667 -2.667z"/><path d="M4.012 16.737a2.005 2.005 0 0 1 -1.012 -1.737v-10c0 -1.1 .9 -2 2 -2h10c.75 0 1.158 .385 1.5 1"/>',
    'device-mobile': '<path d="M5 4a1 1 0 0 1 1 -1h12a1 1 0 0 1 1 1v16a1 1 0 0 1 -1 1h-12a1 1 0 0 1 -1 -1v-16z"/><path d="M11 17a1 1 0 1 0 2 0a1 1 0 0 0 -2 0"/>',
    'device-desktop': '<path d="M3 5a1 1 0 0 1 1 -1h16a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-16a1 1 0 0 1 -1 -1v-10z"/><path d="M7 20h10"/><path d="M9 16v4"/><path d="M15 16v4"/>',
    'devices': '<path d="M13 9a1 1 0 0 1 1 -1h6a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-6a1 1 0 0 1 -1 -1v-10z"/><path d="M18 8v-3a1 1 0 0 0 -1 -1h-13a1 1 0 0 0 -1 1v12a1 1 0 0 0 1 1h9"/><path d="M16 9h2"/>',
    'award': '<path d="M12 9m-6 0a6 6 0 1 0 12 0a6 6 0 1 0 -12 0"/><path d="M12 15l3.4 5.89l1.598 -3.233l3.598 .232l-3.4 -5.889"/><path d="M6.802 12l-3.4 5.89l3.598 -.233l1.598 3.232l3.4 -5.889"/>',
    'chart-line': '<path d="M4 19l16 0"/><path d="M4 15l4 -6l4 2l4 -5l4 4"/>',
    'search': '<path d="M10 10m-7 0a7 7 0 1 0 14 0a7 7 0 1 0 -14 0"/><path d="M21 21l-6 -6"/>',
    'book': '<path d="M3 19a9 9 0 0 1 9 0a9 9 0 0 1 9 0"/><path d="M3 6a9 9 0 0 1 9 0a9 9 0 0 1 9 0"/><path d="M3 6l0 13"/><path d="M12 6l0 13"/><path d="M21 6l0 13"/>',
    'school': '<path d="M22 9l-10 -4l-10 4l10 4l10 -4v6"/><path d="M6 10.6v5.4a6 3 0 0 0 12 0v-5.4"/>',
    'bluetooth': '<path d="M7 8l10 8l-5 4l0 -16l5 4l-10 8"/>',
    'message': '<path d="M8 9h8"/><path d="M8 13h6"/><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12z"/>',
    'sparkles': '<path d="M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6z"/>',
    'send': '<path d="M10 14l11 -11"/><path d="M21 3l-6.5 18a.55 .55 0 0 1 -1 0l-3.5 -7l-7 -3.5a.55 .55 0 0 1 0 -1l18 -6.5"/>',
    'shield-check': '<path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06"/><path d="M15 19l2 2l4 -4"/>',
    'layout-grid': '<path d="M4 4m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v4a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z"/><path d="M14 4m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v4a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z"/><path d="M4 14m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v4a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z"/><path d="M14 14m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v4a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z"/>',
    'users-group': '<path d="M10 13a2 2 0 1 0 4 0a2 2 0 0 0 -4 0"/><path d="M8 21v-1a2 2 0 0 1 2 -2h4a2 2 0 0 1 2 2v1"/><path d="M15 5a2 2 0 1 0 4 0a2 2 0 0 0 -4 0"/><path d="M17 10h2a2 2 0 0 1 2 2v1"/><path d="M5 5a2 2 0 1 0 4 0a2 2 0 0 0 -4 0"/><path d="M3 13v-1a2 2 0 0 1 2 -2h2"/>',
    'users': '<path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0"/><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/><path d="M21 21v-2a4 4 0 0 0 -3 -3.85"/>',
    'file-text': '<path d="M14 3v4a1 1 0 0 0 1 1h4"/><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2z"/><path d="M9 9l1 0"/><path d="M9 13l6 0"/><path d="M9 17l6 0"/>',
    'building': '<path d="M8 9l5 5v7h-5v-4m0 4h-5v-7l5 -5m1 1v-6a1 1 0 0 1 1 -1h10a1 1 0 0 1 1 1v17h-8"/><path d="M13 7l0 .01"/><path d="M17 7l0 .01"/><path d="M17 11l0 .01"/><path d="M17 15l0 .01"/>',
    'world': '<path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0"/><path d="M3.6 9h16.8"/><path d="M3.6 15h16.8"/><path d="M11.5 3a17 17 0 0 0 0 18"/><path d="M12.5 3a17 17 0 0 1 0 18"/>',
    'paperclip': '<path d="M15 7l-6.5 6.5a1.5 1.5 0 0 0 3 3l6.5 -6.5a3 3 0 0 0 -6 -6l-6.5 6.5a4.5 4.5 0 0 0 9 9l6.5 -6.5"/>',
    'upload': '<path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2 -2v-2"/><path d="M7 9l5 -5l5 5"/><path d="M12 4l0 12"/>',
}


def norm(inner):
    """path 모양을 한 가지로: <path …></path> · <path … /> · 공백 차이를 없앤다."""
    inner = re.sub(r'<path\b([^>]*?)\s*/?>\s*(?:</path>)?', lambda m: '<path' + m.group(1).rstrip() + '/>', inner)
    return re.sub(r'>\s+<', '><', inner).strip()


BY_BODY = {norm(v): k for k, v in ICONS.items()}
assert len(BY_BODY) == len(ICONS), '같은 모양이 두 이름으로 들어 있다'
SVG_RE = re.compile(r'(<svg\b[^>]*>)(.*?)</svg>', re.S)


def sprite():
    out = ['<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="display:none">',
           '<!-- 아이콘 공통 부품 — work/sync-icons.py 가 만든다. 여기서 고치지 않는다. Tabler Icons(MIT). -->']
    for name, body in ICONS.items():
        out.append(f'<symbol id="i-{name}" viewBox="0 0 24 24">{norm(body)}</symbol>')
    out.append('</svg>\n')
    return '\n'.join(out)


def convert(text):
    n = 0

    def rep(m):
        nonlocal n
        opn, inner = m.group(1), m.group(2)
        if 'viewBox="0 0 24 24"' not in opn or '<use' in inner:
            return m.group(0)
        name = BY_BODY.get(norm(inner))
        if not name:
            return m.group(0)
        n += 1
        return f'{opn}<use href="{SPRITE}?v={V}#i-{name}"/></svg>'

    text = SVG_RE.sub(rep, text)
    # 판이 바뀌면 이미 바꾼 것의 ?v= 도 맞춘다
    text = re.sub(r'(href="assets/icons\.svg\?v=)[^"#]*(#i-)', rf'\g<1>{V}\g<2>', text)
    return text, n


def styleguide_list(text):
    """styleguide.html 의 아이콘 목록을 ICONS 와 같게 다시 쓴다(<!-- icons:start --> … <!-- icons:end -->)."""
    items = ''.join(
        f'<li><svg class="ti" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><use href="{SPRITE}?v={V}#i-{n}"/></svg><code>{n}</code></li>'
        for n in ICONS)
    return re.sub(r'(<!-- icons:start -->).*?(<!-- icons:end -->)', lambda m: m.group(1) + items + m.group(2), text, flags=re.S)


def main():
    check = '--check' in sys.argv
    (ROOT / SPRITE).write_text(sprite(), encoding='utf-8') if not check else None
    total = 0
    for p in sorted(ROOT.glob('*.html')) + sorted(ROOT.glob('work/parts/*.html')):   # 부품 원본도 같게(바닥글·머리말)
        s = p.read_text(encoding='utf-8')
        t, n = convert(s)
        if p.name == 'styleguide.html':
            t = styleguide_list(t)
            if t != s and not check:
                p.write_text(t, encoding='utf-8')
        total += n
        if n and not check:
            p.write_text(t, encoding='utf-8')
        if n:
            print(f'{p.name}: {n}')
    print(('남은 것' if check else '바꾼 것'), total)
    if check and total:
        sys.exit(1)


if __name__ == '__main__':
    main()
