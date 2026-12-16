# work/link-old.py — 옛 홈페이지(dotincorp.com) 링크 중 우리 페이지가 생긴 것을 우리 페이지로 돌린다(12/09). 되풀이해도 안전.
#   문의(/ko/contact)는 유형을 고르는 일이 있어 link-contact.py 가 따로 맡는다.
#   우리 페이지로 바뀐 링크는 같은 창: target · rel · (새 창) 읽기 글자를 빼고 ↗ 화살표를 → 로.
#   예외: 양식 안 동의 문구의 개인정보처리방침 링크는 쓰던 내용을 잃지 않게 새 창을 그대로 둔다(KEEP_NEW).
#   아직 우리 페이지가 없는 링크(닷 패드 · 베로니카 · 스크린리더 · B2G · 사례 · 스토리 · IR/뉴스 상세)는 그대로 — HP-next 3-A 표.
#   전체 메뉴(assets/mega.js)의 h:OLD+'경로' 도 같은 MAP 으로 바꾼다 — 새 페이지를 MAP 에 넣으면 메뉴가 저절로 따라간다.
#   python3 work/link-old.py           # 바꾸기
#   python3 work/link-old.py --check   # 바꿀 것이 남았으면 종료 코드 1
import glob, re, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OLD = 'https://www.dotincorp.com'
MAP = {  # 옛 주소 → 우리 주소. 페이지별 예외는 PAGE 에
    '/ko/privacy': 'privacy.html',
    '/ko/terms': 'terms.html',
    '/ko/career': 'careers.html',
    '/ko/customer/reseller': 'partners.html#resellers',
    '/ko/service/veronica': 'veronica.html',   # 12/17 소프트웨어 상세(work/gen_svc.py)
    '/ko/service/dot-apps': 'apps.html', '/ko/service/translate': 'apps.html#translate', '/ko/service/ai': 'ai.html',
    '/ko/product/module': 'module.html',
    '/ko/product/kiosk': 'kiosk.html',
    '/ko/product/nemonic-dot': 'nemonic.html',
    '/ko/product/robotics': 'lab.html#robotics',   # 12/15 로보틱스 · 햅틱스 랩 페이지(gen_lab.py)
    '/ko/product/haptics': 'lab.html#haptics',
    '/ko/usecase': 'usecase.html', '/ko/story': 'usecase.html#stories', '/ko/service/sr': 'usecase.html#readers',   # 12/17 적용사례(gen_usecase.py)
    # 12/17 고객지원 허브(work/gen_support.py) — 옛 고객센터 다섯 쪽
    '/ko/faq': 'support.html#s-faq', '/ko/payment': 'support.html#s-fee', '/ko/policy': 'support.html#s-policy',
    '/ko/request': 'support.html#s-request', '/ko/resources': 'support.html#s-res',
    # 12/16 IR 공고 상세(work/gen_irn.py) — 홈 IR 카드 · IR 목록이 같은 창으로 우리 상세 쪽에
    '/ko/ir/19': 'ir-notice-19.html',
    '/ko/ir/15': 'ir-notice-15.html',
    '/ko/ir/9': 'ir-notice-9.html',
    '/ko/ir/8': 'ir-notice-8.html',
    '/ko/ir/7': 'ir-notice-7.html',
    '/ko/news/7': 'news-7.html',
    '/ko/product/pad': 'dotpad.html',   # 12/17 G12 닷 패드(work/gen_dotpad.py)
    '/ko/branding': 'branding.html',   # 12/17 G13 브랜딩(work/gen_branding.py)   # 12/17 회사소식 상세(work/gen_nwn.py) — 옛 사이트 안에만 글이 있던 소식 하나
    '/ko/sales/b2g': 'solutions.html',   # 12/17 공공 도입(B2G) → 공공·교육 기관 쪽(contact · products 바로가기)
}
PAGE = {  # (파일, 옛 주소) → 우리 주소 · None 이면 그대로 둠
    ('careers.html', '/ko/career'): '#apply',              # 채용 페이지 안에서는 지원서로
    ('apps.html', '/ko/service/translate'): None,          # 번역 창(옛 사이트 기능)은 도메인 연결 때 옮김 — 그때까지 옛 쪽으로
}
LABEL = {('careers.html', '#apply'): ('인재채용 페이지', '지원서 쓰기')}  # 같은 쪽으로 바뀌어 뜻이 달라진 버튼 이름(시안 문구)
A = re.compile(r'<a([^>]*?) href="' + re.escape(OLD) + r'(/[a-z]{2}/[^"#?]*)"([^>]*)>(.*?)</a>', re.S)


def fixer(f):
    page = os.path.basename(f)
    def fix(m):
        pre, path, post, inner = m.groups()
        if path not in MAP:
            return m.group(0)
        new = PAGE.get((page, path), MAP[path])
        if new is None:
            return m.group(0)
        attrs = pre + post
        keep = path == '/ko/privacy' and '(새 창)' in inner
        if not keep:
            attrs = attrs.replace(' target="_blank"', '').replace(' rel="noopener"', '')
            inner = re.sub(r'\s*<span class="?sr"?>\((?:dotincorp\.com )?새 창\)</span>', '', inner)  # 12/15 «(dotincorp.com 새 창)» 도
            inner = inner.replace('#i-arrow-up-right', '#i-arrow-right')
        if (page, new) in LABEL:
            a, b = LABEL[(page, new)]
            inner = inner.replace(a, b)
        return f'<a{attrs} href="{new}">{inner}</a>'
    return fix


MEGA = re.compile(r"h:OLD\+'([^']*)'")


def mega(s):                                                          # assets/mega.js — {t:…,h:OLD+'product/x'} → h:'x.html'
    def fix(m):
        new = MAP.get('/ko/' + m.group(1))
        return f"h:'{new}'" if new else m.group(0)
    return MEGA.sub(fix, s)


def main():
    check = '--check' in sys.argv
    files = sorted(set(glob.glob('*.html') + glob.glob('work/*.html') + glob.glob('work/parts/*.html')))
    n = 0
    for f in files:
        s = open(f, encoding='utf8').read()
        t = A.sub(fixer(f), s)
        if t != s:
            n += 1
            print(('다름 ' if check else 'old-link ') + f)
            if not check:
                open(f, 'w', encoding='utf8').write(t)
    f = 'assets/mega.js'
    s = open(f, encoding='utf8').read()
    t = mega(s)
    if t != s:
        n += 1
        print(('다름 ' if check else 'old-link ') + f)
        if not check:
            open(f, 'w', encoding='utf8').write(t)
    sys.exit(1 if (check and n) else 0)


if __name__ == '__main__':
    main()
