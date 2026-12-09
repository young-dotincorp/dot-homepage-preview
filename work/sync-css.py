# work/sync-css.py — 페이지 안에 복사된 공용 CSS 를 공용 파일 링크로 바꾼다(12/09 · HP-ui-system 5절 2단계). 되풀이해도 안전.
#   원본: work/page-base.css(머리 화면 · 영상 틀 · 버튼 · 구역 제목 · FAQ · 마무리 띠) → assets/page.css
#         work/pd-style.css(제품 페이지 구역 pd-*)                                 → assets/product.css
#   왜: 생성기가 dotpadx.html 의 <style>(위 두 파일)을 통째로 복사해 채용·문의·가이드·개발자 페이지에도 제품 페이지 규칙이 실렸다.
#   - 페이지 <style> 안에서 두 파일 내용이 «그대로» 들어 있는 곳만 지우고, 같은 자리(앞)에 <link> 를 넣는다 → 적용 순서는 그대로.
#   - product.css 는 페이지가 pd-* 클래스를 쓸 때만 링크한다.
#   - 내용이 원본과 조금이라도 다른 페이지(예전 복사본)는 건드리지 않는다 — 다음 단계에서 하나씩.
#   python3 work/sync-css.py           # 바꾸기
#   python3 work/sync-css.py --check   # 바꿀 곳이 남았으면 종료 코드 1
import glob, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
V = '1209a'
PB = open('work/page-base.css', encoding='utf8').read()
PD = open('work/pd-style.css', encoding='utf8').read()
LINK_PB = f'<link rel="stylesheet" href="assets/page.css?v={V}">'
LINK_PD = f'<link rel="stylesheet" href="assets/product.css?v={V}">'


def write_assets():
    head = '/* 생성됨 — 원본 work/{} 를 고치고 python3 work/sync-all.py 를 돌린다. 여기서 고치지 않는다. */\n'
    for src, dst in (('page-base.css', 'assets/page.css'), ('pd-style.css', 'assets/product.css')):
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
    if both in css:
        css = css.replace(both, '', 1)
        links.append(LINK_PB)
        if re.search(r'class="[^"]*\bpd-', body):
            links.append(LINK_PD)
    elif PB in css:
        css = css.replace(PB, '', 1)
        links.append(LINK_PB)
    if not links:
        return s
    style = '' if not css.strip() else '<style>' + css + '</style>'
    return s[:m.start()] + '\n'.join(links) + ('\n' + style if style else '') + s[m.end():]


def main():
    check = '--check' in sys.argv
    if not check:
        write_assets()
    left = 0
    for f in sorted(glob.glob('*.html')):
        s = open(f, encoding='utf8').read()
        t = convert(s)
        # 판이 바뀌면 이미 넣은 링크의 ?v= 도 맞춘다
        t = re.sub(r'(assets/(?:page|product)\.css\?v=)[^"]*', rf'\g<1>{V}', t)
        if t != s:
            left += 1
            if not check:
                open(f, 'w', encoding='utf8').write(t)
            print(('남음 ' if check else 'css ') + f)
    if check and left:
        sys.exit(1)


if __name__ == '__main__':
    main()
