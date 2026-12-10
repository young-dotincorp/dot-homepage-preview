# work/sync-css.py — 페이지 안에 복사된 공용 CSS 를 공용 파일 링크로 바꾼다(12/09 · HP-ui-system 5절 2단계). 되풀이해도 안전.
#   원본: work/page-base.css(머리 화면 · 영상 틀 · 버튼 · 구역 제목 · FAQ · 마무리 띠) → assets/site.css 끝의 표시된 구역(12/10 · 따로 있던 assets/page.css 를 합침)
#         work/pd-style.css(제품 페이지 구역 pd-*)                                 → assets/product.css
#   12/10: 공용 CSS 를 site.css 한 벌로. page-base 는 <body class="pb"> 페이지에만 걸리게 :where(.pb) 로 감싸 넣는다
#          (:where 는 우선순위 0 이라 규칙 세기는 예전 page.css 와 같다). site.css 맨 끝에 두어 «site.css 다음 page.css» 순서도 지킨다.
#          감싸지 않고 그냥 넣으면 page.css 를 안 쓰던 8쪽(메인 첫 영상 높이 810→900 등)이 달라진다 — 요소별 계산값 비교로 확인.
#   왜: 생성기가 dotpadx.html 의 <style>(위 두 파일)을 통째로 복사해 채용·문의·가이드·개발자 페이지에도 제품 페이지 규칙이 실렸다.
#   - 페이지 <style> 안에서 두 파일 내용이 «그대로» 들어 있는 곳만 지우고, 같은 자리(앞)에 <link> 를 넣는다 → 적용 순서는 그대로.
#   - product.css 는 페이지가 pd-* 클래스를 쓸 때만 링크한다.
#   - 내용이 원본과 조금이라도 다른 페이지(예전 복사본)는 건드리지 않는다 — 다음 단계에서 하나씩.
#   python3 work/sync-css.py           # 바꾸기
#   python3 work/sync-css.py --check   # 바꿀 곳이 남았으면 종료 코드 1
import glob, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
V = '1209a'
V_SITE = '1210a'   # site.css 가 바뀌면 올린다
MARK_A = '/* ▼ 페이지 공통 바탕(<body class="pb"> 페이지만) — 생성됨: 원본 work/page-base.css 를 고치고 python3 work/sync-all.py 를 돌린다. 여기서 고치지 않는다. */'
MARK_B = '/* ▲ 페이지 공통 바탕 끝 */'
PB = open('work/page-base.css', encoding='utf8').read()
PD = open('work/pd-style.css', encoding='utf8').read()
LINK_PD = f'<link rel="stylesheet" href="assets/product.css?v={V}">'


def _split_top(sel):
    out, depth, cur = [], 0, ''
    for ch in sel:
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth -= 1
        if ch == ',' and depth == 0:
            out.append(cur); cur = ''
        else:
            cur += ch
    out.append(cur)
    return [x.strip() for x in out]


def _scope_sel(x):
    if x == ':root':
        return ':root:where(:has(> body.pb))'
    if x == 'html':
        return 'html:where(:has(> body.pb))'
    if x == 'body':
        return 'body:where(.pb)'
    if x == '*':
        return ':where(.pb, .pb *)'
    return ':where(.pb) ' + x


def scope(css):
    """규칙마다 선택자를 :where(.pb) 안으로. @media 등 한 겹 안의 규칙도. 주석은 그대로."""
    out, i = [], 0
    while i < len(css):
        if css.startswith('/*', i):
            j = css.index('*/', i) + 2; out.append(css[i:j]); i = j; continue
        if css[i] in ' \n\t':
            out.append(css[i]); i += 1; continue
        b = css.index('{', i)
        head = css[i:b].strip()
        # 짝 맞는 } 찾기
        d, j = 0, b
        while True:
            if css[j] == '{': d += 1
            elif css[j] == '}':
                d -= 1
                if d == 0: break
            j += 1
        body = css[b + 1:j]
        if head.startswith('@'):
            out.append(head + '{' + (scope(body) if '{' in body else body) + '}')
        else:
            out.append(','.join(_scope_sel(x) for x in _split_top(head)) + '{' + body + '}')
        i = j + 1
    return ''.join(out)


def write_assets():
    # page-base → site.css 끝 구역(있으면 바꾸고 없으면 붙인다)
    site = open('assets/site.css', encoding='utf8').read()
    block = MARK_A + '\n' + scope(PB).rstrip('\n') + '\n' + MARK_B + '\n'
    if MARK_A in site:
        site2 = site[:site.index(MARK_A)] + block + site[site.index(MARK_B) + len(MARK_B):].lstrip('\n')
    else:
        site2 = site.rstrip('\n') + '\n' + block
    if site2 != site:
        open('assets/site.css', 'w', encoding='utf8').write(site2)
    if os.path.exists('assets/page.css'):
        os.remove('assets/page.css')   # site.css 로 합쳤다
    head = '/* 생성됨 — 원본 work/{} 를 고치고 python3 work/sync-all.py 를 돌린다. 여기서 고치지 않는다. */\n'
    for src, dst in (('pd-style.css', 'assets/product.css'),):
        body = head.format(src) + open('work/' + src, encoding='utf8').read()
        if not os.path.exists(dst) or open(dst, encoding='utf8').read() != body:
            open(dst, 'w', encoding='utf8').write(body)


def convert(s):
    m = re.search(r'<style>(.*?)</style>', s, re.S)
    if not m:
        return s
    css = m.group(1)
    body = s[s.find('<body'):]
    links = []
    both = PB + '\n' + PD
    hit = False
    if both in css:
        css = css.replace(both, '', 1)
        hit = True
        if re.search(r'class="[^"]*\bpd-', body):
            links.append(LINK_PD)
    elif PB in css:
        css = css.replace(PB, '', 1)
        hit = True
    if not hit:
        return s
    style = '' if not css.strip() else '<style>' + css + '</style>'
    s = s[:m.start()] + '\n'.join(links) + ('\n' + style if style else '') + s[m.end():]
    return mark_pb(s)


def mark_pb(s):
    """page-base 를 쓰는 페이지 = <body class="pb">."""
    m = re.search(r'<body([^>]*)>', s)
    if not m or re.search(r'class="[^"]*\bpb\b', m.group(1)):
        return s
    attrs = m.group(1)
    if 'class="' in attrs:
        attrs = attrs.replace('class="', 'class="pb ', 1)
    else:
        attrs = ' class="pb"' + attrs
    return s[:m.start()] + '<body' + attrs + '>' + s[m.end():]


def main():
    check = '--check' in sys.argv
    if not check:
        write_assets()
    left = 0
    for f in sorted(glob.glob('*.html')):
        s = open(f, encoding='utf8').read()
        t = convert(s)
        # 예전 page.css 링크 → 지우고 그 페이지는 body.pb(site.css 로 합침)
        if re.search(r'assets/page\.css\?v=', t):
            t = mark_pb(re.sub(r'<link rel="stylesheet" href="assets/page\.css\?v=[^"]*">\n?', '', t))
        # 판이 바뀌면 이미 넣은 링크의 ?v= 도 맞춘다
        t = re.sub(r'(assets/product\.css\?v=)[^"]*', rf'\g<1>{V}', t)
        t = re.sub(r'(assets/site\.css\?v=)[^"]*', rf'\g<1>{V_SITE}', t)
        if t != s:
            left += 1
            if not check:
                open(f, 'w', encoding='utf8').write(t)
            print(('남음 ' if check else 'css ') + f)
    if check and left:
        sys.exit(1)


if __name__ == '__main__':
    main()
