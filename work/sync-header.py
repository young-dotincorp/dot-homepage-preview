# work/sync-header.py — <SiteHeader> 를 모든 페이지에 똑같이 넣는다(12/09). 빌드·생성기 뒤에 sync-footer.py 와 함께 돌린다. 되풀이해도 안전.
#   마크업 원본: work/parts/header.html (머리말 안쪽 + 전체 메뉴 #fmenu, aria-current 없이)
#   동작: assets/site.js(어두운 면 · 내려가면 숨김 · 전체 메뉴) · 메가 메뉴: assets/mega.js(MENU) · 모양: assets/site.css(.fhead · .fmenu)
#   - <header …> 여는 태그는 페이지 것을 그대로 둔다(회사 소개의 «dark» 같은 페이지 색).
#   - 주 메뉴(.flinks)와 전체 메뉴(.f-nav)에서 페이지가 속한 갈래에 aria-current="page"(갈래 표는 sync-footer.py 와 같다).
#   - index.html 은 runtime.js 묶음({{ }})으로 메뉴를 여닫으므로 INDEX_BIND 만 바꿔 넣는다(첫 화면 안 #top · #contact 로 가는 것도 여기).
#   python3 work/sync-header.py           # 넣기
#   python3 work/sync-header.py --check   # 원본과 다른 페이지가 있으면 종료 코드 1
import glob, re, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
RAW = open('work/parts/header.html', encoding='utf8').read()
HEAD = RAW.split('<!-- header-inner -->', 1)[1].lstrip('\n').split('<!-- /header-inner -->', 1)[0].rstrip() + '\n'
FMENU = RAW.split('<!-- fmenu -->\n', 1)[1].split('\n<!-- /fmenu -->', 1)[0]
SECTION = {  # 페이지 → 주 메뉴 갈래 (sync-footer.py 의 SECTION 과 같게. 주 메뉴에 없는 contact 는 전체 메뉴 Support 에만 표시)
    'products.html': 'products.html', 'dotpadx.html': 'products.html', 'dotcell.html': 'products.html', 'module.html': 'products.html', 'kiosk.html': 'products.html', 'nemonic.html': 'products.html',
    'software.html': 'software.html', 'tactileworlds.html': 'tactileworlds.html', 'solutions.html': 'solutions.html',
    'company.html': 'company.html', 'news.html': 'company.html', 'ir.html': 'company.html',
    'partners.html': 'company.html', 'careers.html': 'company.html',
    'dotpad.html': 'products.html', 'lab.html': 'products.html', 'veronica.html': 'software.html', 'apps.html': 'software.html', 'ai.html': 'software.html', 'usecase.html': 'solutions.html',
    'news-7.html': 'company.html', 'branding.html': 'company.html', 'ir-notice-19.html': 'company.html', 'ir-notice-15.html': 'company.html', 'ir-notice-9.html': 'company.html', 'ir-notice-8.html': 'company.html', 'ir-notice-7.html': 'company.html',  # 12/17 새 쪽도 지금 갈래 표시
    'contact.html': 'support.html', 'support.html': 'support.html',  # 전체 메뉴 06 Support(고객지원) — 12/17 부터 고객지원 허브(support.html), 문의는 그 아래
}
# index.html 만 다른 곳 — runtime.js 묶음
INDEX_HEAD = [
    ('<a class="flogo" href="index.html" aria-label="Dot Inc. 홈">', '<a class="flogo" href="#top" aria-label="Dot Inc. 홈">'),
    ('<button class="fburger" type="button" aria-expanded="false" aria-label="전체 메뉴 열기" aria-controls="fmenu">\n    <span class="bl" aria-hidden="true">',
     '<button class="fburger" type="button" onClick="{{ toggleMenu }}" aria-expanded="{{ menuExp }}" aria-label="{{ menuLabel }}">\n    <span class="bl {{ menuFx }}" aria-hidden="true">'),
]
INDEX_MENU = [
    ('<div class="fmenu" id="fmenu" hidden role="dialog"', '<div class="fmenu {{ menuFx }}" role="dialog"'),
    ('<a class="flogo" href="index.html" aria-label="Dot Inc. 홈">', '<a class="flogo" href="#top" onClick="{{ closeMenu }}" aria-label="Dot Inc. 홈">'),
    ('<button type="button" class="fm-x" aria-label="메뉴 닫기">', '<button type="button" class="fm-x" onClick="{{ closeMenu }}" aria-label="메뉴 닫기">'),
    ('<a class="f-contact" href="contact.html">', '<a class="f-contact" href="#contact" onClick="{{ closeMenu }}">'),
]


def block_end(s, start):
    depth = 0
    for m in re.finditer(r'<(/?)div\b[^>]*?>', s[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return start + m.end()
    raise ValueError('fmenu 끝을 찾지 못함')


def build(f):
    head, menu = HEAD, FMENU
    sec = SECTION.get(f)
    if sec:
        head = head.replace(f'<a href="{sec}">', f'<a href="{sec}" aria-current="page">', 1)
        menu = menu.replace(f'<a href="{sec}">', f'<a href="{sec}" aria-current="page">', 1)
    if f == 'index.html':
        for a, b in INDEX_HEAD:
            assert a in head, a
            head = head.replace(a, b)
        for a, b in INDEX_MENU:
            assert a in menu, a
            menu = menu.replace(a, b)
        # 같은 페이지 안으로 바뀐 문의 버튼은 화살표도 ↓ (sync-arrows.py 기준과 같게 — 되풀이해도 같은 결과)
        i = menu.find('<a class="f-contact" href="#contact"')
        if i >= 0:
            j = menu.find('</a>', i)
            menu = menu[:i] + menu[i:j].replace('#i-arrow-right"', '#i-arrow-down"') + menu[j:]
        # 전체 메뉴 안 갈래 링크는 누르면 메뉴를 닫는다
        menu = re.sub(r'(<li style="--i:\d+"><a href="[^"]+")', r'\1 onClick="{{ closeMenu }}"', menu)
    return head, menu


def main():
    check = '--check' in sys.argv
    bad = 0
    for f in sorted(glob.glob('*.html')):
        s = open(f, encoding='utf8').read(); o = s
        m = re.search(r'(<header class="fhead[^>]*>)\n?([\s\S]*?)</header>', s)
        if not m:
            continue
        head, menu = build(f)
        s = s[:m.start(2)] + head + s[m.end(2):]
        i = s.find('<div class="fmenu')
        if i < 0:
            print('fmenu 없음', f); continue
        s = s[:i] + menu + s[block_end(s, i):]
        if s != o:
            bad += 1
            if not check:
                open(f, 'w', encoding='utf8').write(s)
            print(('다름 ' if check else 'header ') + f)
    if check and bad:
        sys.exit(1)


if __name__ == '__main__':
    main()
