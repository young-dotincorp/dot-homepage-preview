# work/sync-footer.py — <SiteFooter> 를 모든 페이지에 똑같이 넣는다(12/08). 빌드·생성기 뒤에 돌린다. 되풀이해도 안전.
#   마크업 원본: work/parts/footer.html (aria-current 없이). 동작: assets/footer.js. 모양: assets/site.css (.site-foot · .f-nav)
#   - 페이지 자기 링크에는 aria-current="page" 를 붙인다.
#   - index.html 은 runtime.js 묶음({{ }})으로 구독 폼을 쓰므로 그 부분만 바꿔 넣는다.
#   - footer.js 는 site.js 바로 뒤에(없으면 </body> 앞에) 한 번만 넣는다. 생성기(gen_*.py)도 같은 자리에 넣는다.
import glob, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
FOOT_V = '1208a'
PART = re.sub(r'^<!--.*?-->\s*', '', open('work/parts/footer.html', encoding='utf8').read()).strip()
TAG = f'<script src="assets/footer.js?v={FOOT_V}" defer></script>'
MQ = '<script src="assets/marquee.js?v=1215b" defer></script>'
SECTION = {  # 페이지 → 큰 목록 갈래
    'products.html': 'products.html', 'dotpadx.html': 'products.html', 'dotcell.html': 'products.html', 'module.html': 'products.html', 'kiosk.html': 'products.html', 'nemonic.html': 'products.html',
    'software.html': 'software.html', 'tactileworlds.html': 'tactileworlds.html', 'solutions.html': 'solutions.html',
    'company.html': 'company.html', 'news.html': 'company.html', 'ir.html': 'company.html', 'news-7.html': 'company.html', 'branding.html': 'company.html',
    'dotpad.html': 'products.html',
    'partners.html': 'company.html', 'careers.html': 'company.html',
    'dotpad.html': 'products.html', 'lab.html': 'products.html', 'veronica.html': 'software.html', 'apps.html': 'software.html', 'ai.html': 'software.html', 'usecase.html': 'solutions.html',
    'news-7.html': 'company.html', 'branding.html': 'company.html', 'ir-notice-19.html': 'company.html', 'ir-notice-15.html': 'company.html', 'ir-notice-9.html': 'company.html', 'ir-notice-8.html': 'company.html', 'ir-notice-7.html': 'company.html',  # 12/17 새 쪽도 지금 갈래 표시
    'contact.html': 'support.html', 'guides.html': 'support.html', 'developers.html': 'support.html', 'support.html': 'support.html',  # 12/17 06 Support = support.html
}
INDEX_BIND = [
    ('<form class="sub-form" novalidate>', '<form class="sub-form" onSubmit="{{ onSub }}" noValidate="{{ yes }}">'),
    ('<input id="subEmail" type="email" placeholder="이메일 주소*" autocomplete="email" aria-describedby="subMsg">',
     '<input id="subEmail" ref="{{ subRef }}" type="email" placeholder="이메일 주소*" autoComplete="email" aria-describedby="subMsg">'),
    ('<p class="sub-msg" id="subMsg" role="status"></p>', '<p class="sub-msg" id="subMsg" role="status">{{ subMsg }}</p>'),
]
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf8').read(); o = s
    m = re.search(r'<footer class="site-foot[\s\S]*?</footer>', s)
    if not m:
        continue
    # 큰 목록(.f-nav)은 페이지가 속한 갈래에, 아래 작은 목록은 그 페이지 링크에 aria-current
    a, b = PART.index('<ol class="f-nav">'), PART.index('</ol>')
    big, rest = PART[a:b], PART[:a] + '\0' + PART[b:]
    sec = SECTION.get(f)
    if sec:
        big = big.replace(f'<a href="{sec}">', f'<a href="{sec}" aria-current="page">')
    if f not in SECTION.values():
        rest = rest.replace(f'<a href="{f}">', f'<a href="{f}" aria-current="page">')
    foot = rest.replace('\0', big)
    if f == 'index.html':
        for a, b in INDEX_BIND:
            assert a in foot, a
            foot = foot.replace(a, b)
    s = s[:m.start()] + foot + s[m.end():]
    s = re.sub(r'\n?<script src="assets/footer\.js[^"]*" defer></script>', '', s)
    sj = re.search(r'<script src="assets/site\.js[^"]*" defer></script>', s)
    if sj:
        s = s[:sj.end()] + '\n' + TAG + s[sj.end():]
    else:
        i = s.rindex('</body>')
        s = s[:i].rstrip('\n') + '\n' + TAG + '\n' + s[i:]
    # 로고 흐름(.marquee)이 있는 쪽만 멈춤 버튼 스크립트(assets/marquee.js · 12/15 M6)를 footer.js 바로 뒤에 한 번
    s = re.sub(r'\n?<script src="assets/marquee\.js[^"]*" defer></script>', '', s)
    if 'class="marquee"' in s:
        s = s.replace(TAG, TAG + '\n' + MQ, 1)
    if s != o:
        open(f, 'w', encoding='utf8').write(s); print('footer', f)
