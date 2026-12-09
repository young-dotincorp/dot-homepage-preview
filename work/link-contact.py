# work/link-contact.py — 옛 홈페이지 문의(dotincorp.com/ko/contact)로 가던 링크를 우리 문의 페이지(contact.html)로 돌린다(12/09). 되풀이해도 안전.
#   버튼 글자로 문의 유형을 미리 고른다: contact.html?type=… (assets/hub.js contactForm 이 form[data-q="type"] 으로 읽음)
#   새 창이 아니므로 target · rel · «(새 창)» 읽기 글자를 빼고, 바깥 화살표(↗)를 오른쪽 화살표(→)로 바꾼다.
#   대상: 페이지 · work 원본(html) · 생성기(py) · 머리말 원본(work/parts/header.html)
#   python3 work/link-contact.py           # 바꾸기
#   python3 work/link-contact.py --check   # 남은 링크가 있으면 종료 코드 1
import glob, re, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OLD = 'https://www.dotincorp.com/ko/contact'
TYPE = [  # 버튼 글자 → 문의 유형(contact.html 의 radio value)
    ('구매', 'purchase'), ('시연', 'demo'), ('제휴', 'dev'), ('도입', 'b2b'), ('프로젝트', 'b2b'),
]
ARROW = '<svg aria-hidden="true" class="ti" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-right"/></svg>'
A = re.compile(r'<a([^>]*?) href="' + re.escape(OLD) + r'"([^>]*)>(.*?)</a>', re.S)
# 메인(index) 안 «도입 문의 · 파트너십 문의» 버튼(class btn)도 같은 페이지 #contact 대신 문의 페이지로(12/09 영훈 님).
#   전체 메뉴 «도입·제휴 문의»(f-contact) · KO / EN 은 메인 맨 아래 문의 구역으로 두는 것이라 그대로.
B = re.compile(r'<a class="(btn [^"]*)" href="#contact">([^<]*)</a>')
TYPE.insert(0, ('파트너십', 'dev'))


def kind(text):
    t = re.sub(r'<[^>]+>|\{EXT\}|\(새 창\)', '', text)
    if '고객지원' in t or 'Support' in t:
        return ''
    for w, v in TYPE:
        if w in t:
            return v
    return ''


def fix(m):
    pre, post, inner = m.group(1), m.group(2), m.group(3)
    attrs = (pre + post).replace(' target="_blank"', '').replace(' rel="noopener"', '')
    v = kind(inner)
    href = 'contact.html' + (f'?type={v}' if v else '')
    inner = re.sub(r'\s*<span class="sr">\(새 창\)</span>', '', inner)
    inner = inner.replace('#i-arrow-up-right', '#i-arrow-right').replace('{EXT}', ARROW)
    return f'<a{attrs} href="{href}">{inner}</a>'


def main():
    check = '--check' in sys.argv
    files = sorted(set(glob.glob('*.html') + glob.glob('work/*.html') + glob.glob('work/parts/*.html')
                       + [f for f in glob.glob('work/*.py') if not f.endswith(('link-contact.py', 'sync-header.py'))]))
    left = 0
    for f in files:
        s = open(f, encoding='utf8').read()
        n = A.sub(fix, s)
        if f.endswith('index.html'):
            n = B.sub(lambda m: f'<a class="{m.group(1)}" href="contact.html' + (f'?type={kind(m.group(2))}' if kind(m.group(2)) else '') + f'">{m.group(2)}</a>', n)
        if OLD + '"' in n:
            print('남음', f); left += 1
        if n != s:
            if check:
                print('다름', f); left += 1
            else:
                open(f, 'w', encoding='utf8').write(n); print('contact', f)
    sys.exit(1 if (check and left) else 0)


if __name__ == '__main__':
    main()
