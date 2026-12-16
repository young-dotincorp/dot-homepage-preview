# work/res-contacts.py — partners.html 제품 구매처(#resellers)에 연락처 · 취급 품목 · 유통사 되기 · 구매 안내를 넣는다(12/17)
#   내용: work/reseller-content.py(옛 dotincorp.com/customer/reseller 그대로). 다시 돌려도 같은 결과(이미 넣은 것은 다시 만든다).
#   카드 안 유통사 한 줄 = 이름(누리집 새 창) · 취급 품목 칩 · 메일 · 전화. 맨 아래 = 유통사 되기 · 정보 업데이트 두 판 + 구매 안내 질문(details).
#   모양: assets/reseller.css
import html, importlib.util, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sp = importlib.util.spec_from_file_location('rc', 'work/reseller-content.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
from urllib.parse import quote
E = lambda s: html.escape(s, quote=True)
V = '1217a'
ARROW = '<svg class="ti" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><use href="assets/icons.svg?v=1209a#i-arrow-up-right"/></svg>'
MAIL = '<span class="rs-ic m" aria-hidden="true"></span>'  # 메일 · 전화 아이콘은 CSS 마스크(Tabler mail · phone, reseller.css) — 줄마다 svg 를 되풀이하지 않게
PHONE = '<span class="rs-ic t" aria-hidden="true"></span>'
PROD = {'X': ('Dot Pad X', 'dotpadx.html'), 'N': ('Nemonic Dot', 'nemonic.html')}


def item(name):
    c = M.C[name]
    nm = f'<a class="rs-nm" href="https://{E(c["w"])}" target="_blank" rel="noopener">{E(name)}{ARROW}<span class="sr">(새 창)</span></a>'
    pr = '<span class="rs-pr">' + ''.join(f'<span>{PROD[k][0]}</span>' for k in c['p']) + '</span>'
    ct = ''.join(f'<a href="mailto:{E(e)}">{MAIL}<span>{E(e)}</span></a>' for e in c['e']) + ''.join(f'<a href="tel:{M.tel(t)}">{PHONE}<span>{E(t)}</span></a>' for t in c['t'])
    return f'<li class="rs-i">{nm}{pr}' + (f'<span class="rs-ct">{ct}</span>' if ct else '') + '</li>'


def guide(lang):
    g = M.GUIDE[lang]
    sub = quote(g['apply_s'])
    apply = (f'<div class="rs-card"><span class="rs-k">{E(g["apply_k"])}</span><h3>{E(g["apply_h"])}</h3>'
             f'<ul class="rs-f">' + ''.join(f'<li>{E(x)}</li>' for x in g['apply_f']) + '</ul>'
             f'<a class="btn btn-ink" href="mailto:info@dotincorp.com?subject={sub}">{E(g["apply_b"])}</a></div>')
    upd = (f'<div class="rs-card"><span class="rs-k">{E(g["upd_k"])}</span><h3>{E(g["upd_h"])}</h3><p>{E(g["upd_p"])}</p>'
           f'<a class="rs-mail" href="mailto:info@dotincorp.com">{MAIL}<span>info@dotincorp.com</span></a></div>')
    faq = ''.join(f'<details class="rs-q"><summary><h4>{E(q)}</h4><span class="pm" aria-hidden="true"><svg class="ti" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><use href="assets/icons.svg?v=1209a#i-plus"/></svg></span></summary><p>{E(a)}</p></details>' for q, a in g['faq'])
    return (f'<div class="rs-more"><div class="rs-cards">{apply}{upd}</div>'
            f'<div class="rs-faq"><h3 class="rs-fh">{E(g["faq_h"])}</h3>{faq}</div></div>')


def apply(src, lang='ko'):
    i = src.index('id="resellers"'); j = src.index('</section>', i)
    seg = src[i:j]
    # 1) 카드 안 이름 → 연락처 한 줄(처음 상태 · 이미 바꾼 상태 모두)
    def rn(m):
        body = m.group(1)
        names = re.findall(r'<li class="rs-i"><a class="rs-nm"[^>]*>(.*?)<svg', body) or re.findall(r'<li>(.*?)</li>', body)
        names = [html.unescape(n) for n in names]
        missing = [n for n in names if n not in M.C]
        assert not missing, missing
        return '<ul class="rc-n">' + ''.join(item(n) for n in names) + '</ul>'
    seg = re.sub(r'<ul class="rc-n">(.*?)</ul>(?=(?:<span class="rc-c">[^<]*</span>)?</li>)', rn, seg, flags=re.S)
    # 2) 아래 안내: 옛 사이트로 나가던 «구매처 연락처 보기» 버튼을 빼고 유통사 되기 · 구매 안내
    if '<div class="rs-more">' in seg:
        a = seg.index('<div class="rs-more">'); b = seg.index('</details></div></div>', a) + len('</details></div></div>')
        seg = seg[:a] + seg[b:]
    seg = re.sub(r'(<div class="rs-note"><p>[^<]*</p>)<a class="obtn" href="https://www\.dotincorp\.com/ko/customer/reseller"[^>]*>.*?</a>(</div>)', r'\1\2', seg, flags=re.S)
    if '<div class="rs-more">' not in seg:
        k = seg.index('<div class="rs-note">'); k = seg.index('</div>', k) + len('</div>')
        seg = seg[:k] + guide(lang) + seg[k:]
    src = src[:i] + seg + src[j:]
    # 3) 모양 파일
    link = f'<link rel="stylesheet" href="assets/reseller.css?v={V}">'
    src = re.sub(r'<link rel="stylesheet" href="assets/reseller\.css\?v=[^"]*">', link, src)
    if link not in src:
        src = src.replace('</head>', link + '\n</head>', 1)
    return src


if __name__ == '__main__':
    s = open('partners.html', encoding='utf-8').read()
    o = apply(s)
    open('partners.html', 'w', encoding='utf-8').write(o)
    print('partners.html', len(s), '→', len(o), '· 유통사 줄', o.count('class="rs-i"'))
