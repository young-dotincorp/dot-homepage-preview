# work/sync-arrows.py — 링크 화살표 기준을 모든 페이지에 맞춘다(12/09). sync-icons 다음, sync-all 마지막 단계. 되풀이해도 안전.
#   기준(링크가 어디로 가는지를 화살표 하나로 알린다):
#     ↗ i-arrow-up-right : 다른 사이트(http… · 새 창)
#     → i-arrow-right    : 우리 다른 페이지(xxx.html, xxx.html#…)
#     ↓ i-arrow-down     : 같은 페이지 안 구역(#…)
#   대상: 페이지 + 머리말 · 바닥글 원본(work/parts). chevron(›)은 메뉴 · 목록 표시라 건드리지 않는다. href="#" (자리만 있는 링크)와 styleguide 견본은 그대로.
#   python3 work/sync-arrows.py           # 맞추기
#   python3 work/sync-arrows.py --check   # 다른 것이 있으면 종료 코드 1
import glob, re, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A = re.compile(r'(<a\b[^>]*?href="([^"]*)"[^>]*>)((?:(?!</a>).)*?)(</a>)', re.S)
ARROWS = ('arrow-up-right', 'arrow-right', 'arrow-down')
SKIP = {'styleguide.html'}


def want(h):
    if h.startswith(('http://', 'https://', 'mailto:', 'tel:')):
        return 'arrow-up-right'
    if h.startswith('#'):
        return None if h == '#' else 'arrow-down'
    return 'arrow-right'


def fix(m):
    open_, h, inner, close = m.groups()
    w = want(h)
    if not w:
        return m.group(0)
    inner2 = re.sub(r'#i-(' + '|'.join(ARROWS) + r')"', f'#i-{w}"', inner)
    return open_ + inner2 + close


def main():
    check = '--check' in sys.argv
    n = 0
    for f in sorted(glob.glob('*.html') + glob.glob('work/parts/*.html')):
        if os.path.basename(f) in SKIP:
            continue
        s = open(f, encoding='utf8').read()
        t = A.sub(fix, s)
        if t != s:
            n += 1
            print(('다름 ' if check else 'arrows ') + f)
            if not check:
                open(f, 'w', encoding='utf8').write(t)
    sys.exit(1 if (check and n) else 0)


if __name__ == '__main__':
    main()
