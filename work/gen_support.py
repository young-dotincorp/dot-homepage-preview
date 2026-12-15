# 고객지원 쪽(support.html) 만들기 — 12/17 다음 순서 2-2 ①. 옛 dotincorp.com 고객센터(자주하는 질문 · A/S 안내 · 자료실)를 한 쪽으로.
#   업계 표준(지원 센터: Apple Support · Logitech Support — 질문 · 보증/수리 · 내려받기를 한 허브에, 왼쪽 목차로 오감)
#   틀: 우리 «가이드와 자료» 쪽 그대로(첫 화면 .ptitle → 왼쪽 목차 .lib-side(거르기 + 따라가는 표시) | 오른쪽 묶음 .lib-sec → 마무리 띠)
#   부품: 질문 = .faq/.fq(hub.js 하나만 펼침, 제품 쪽과 같은 모양) · 요금/유상 기준 = 법률 쪽 .lg-card · 다른 쪽 = .qlinks 행
#   내용 work/support-content.py · 공용 CSS assets/support.css. 영어는 같은 틀을 영어로 그려 i18n_extract 로 같은 열쇠의 글을 뽑음(gen_irn 방식).
#   python3 work/gen_support.py  (그다음 sync-all)
import html, json, os, re, sys
from urllib.parse import quote
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'work'))
C = {}
exec(open(os.path.join(ROOT, 'work', 'support-content.py'), encoding='utf-8').read(), C)
import i18n_extract as X
e = html.escape

src = open(os.path.join(ROOT, 'guides.html'), encoding='utf-8').read()
HEAD = src[:src.index('<main id="main">')]
END = re.search(r'  <section class="sol-end hub-end".*?</section>\n', src, re.S).group(0)
TAIL = src[src.index('</main>'):]
ICON = lambda i, s=20: (f'<svg aria-hidden="true" class="ti" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                        f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#{i}"/></svg>')
PLUS = ('<span class="pm" aria-hidden="true">' + ICON('i-plus') + '</span>')
DL = ('<svg aria-hidden="true" class="dl" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
      'stroke-linecap="round" stroke-linejoin="round"><path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2 -2v-2"/><path d="M7 11l5 5l5 -5"/><path d="M12 4l0 12"/></svg>')
TEL = ('<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" '
       'stroke-linejoin="round"><path d="M5 4h4l2 5l-2.5 1.5a11 11 0 0 0 5 5l1.5 -2.5l5 2v4a2 2 0 0 1 -2 2a16 16 0 0 1 -15 -15a2 2 0 0 1 2 -2"/></svg>')


def dk(d):
    return d.replace('-', '.')


def faq_block(b, lang):
    k = b[0]
    if k == 'p':
        return f'<p>{e(b[1])}</p>'
    if k == 'ol':
        return '<ol>' + ''.join(f'<li>{e(x)}</li>' for x in b[1]) + '</ol>'
    if k == 'a':
        word = '자료실' if lang == 'ko' else 'Resources'
        t = e(b[1]).replace(word, f'<a href="{b[2]}">{word}</a>', 1)
        return f'<p>{t}</p>'


def page(lang):
    P, F, A, R, M = C['PAGE'][lang], C['FAQ'][lang], C['AS'][lang], C['RES'][lang], C['MORE'][lang]
    n_faq = sum(len(g[1]) for g in C['FAQ_ITEMS'][lang])
    n_res = sum(len(g[4]) for g in C['GROUPS'])
    secs = [('faq', F['side'], n_faq), ('as', A['side'], 3), ('res', R['side'], n_res)]
    tot = sum(s[2] for s in secs)
    cnt = (lambda n: f'{n}개' if lang == 'ko' else f'{n}')
    side = (f'<li><button type="button" data-f="all" data-label="{e(P["all"])}" aria-pressed="true">{e(P["all"])}<span class="n" aria-hidden="true">{tot}</span><span class="sr"> ({cnt(tot)})</span></button></li>'
            + ''.join(f'<li><button type="button" data-f="{k}" data-label="{e(lab)}" aria-pressed="false">{e(lab)}<span class="n" aria-hidden="true">{n}</span><span class="sr"> ({cnt(n)})</span></button></li>' for k, lab, n in secs))
    # 자주하는 질문
    qn, faq = 0, ''
    for gname, items in C['FAQ_ITEMS'][lang]:
        rows = ''
        for q, blocks in items:
            qn += 1
            rows += (f'<div class="fq"><h4><button type="button" aria-expanded="false" aria-controls="sa{qn}" id="sb{qn}">{e(q)}{PLUS}</button></h4>'
                     f'<div class="fa" id="sa{qn}" role="region" aria-labelledby="sb{qn}" hidden>{"".join(faq_block(b, lang) for b in blocks)}</div></div>')
        # 12/17 묶음 머리 — 이름 + 질문 수 + 굵은 선(질문 사이 가는 선과 구분), 묶음 사이 넓은 간격
        faq += f'<div class="sp-grp"><h3 class="sp-gh"><span>{e(gname)}</span><span class="sp-n" aria-hidden="true">{len(items)}</span></h3><div class="faq" data-faq>{rows}</div></div>'
    # A/S
    fee = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in A['fee'])
    paid = ''.join(f'<div><dt>{e(k)}</dt><dd>' + (e(v[0]) if len(v) == 1 else '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in v) + '</ul>') + '</dd></div>' for k, v in A['paid'])
    mail = 'dotcare@dotincorp.com'
    asx = f'''<h3 class="sp-sub" id="s-fee">{e(A["fee_h"])}</h3><p>{e(A["fee_p"])}</p><dl class="lg-card sp-card">{fee}</dl>
        <h3 class="sp-sub" id="s-policy">{e(A["pol_h"])}</h3><h4 class="sp-h4">{e(A["free_h"])}</h4><ul class="sp-list">{"".join(f"<li>{e(x)}</li>" for x in A["free"])}</ul>
        <h4 class="sp-h4">{e(A["paid_h"])}</h4><dl class="lg-card sp-card">{paid}</dl>
        <h3 class="sp-sub" id="s-request">{e(A["req_h"])}</h3>{"".join(f"<p>{e(x)}</p>" for x in A["req"])}
        <div class="sp-req"><dl class="sp-contact"><div><dt>{e(A["mail_k"])}</dt><dd><a href="mailto:{mail}">{mail}</a></dd></div><div><dt>{e(A["tel_k"])}</dt><dd><a href="tel:+8228641113">+82-2-864-1113</a></dd></div></dl>
        <a class="btn btn-ink" href="mailto:{mail}?subject={quote(A["subject"])}">{e(A["btn"])}</a></div>
        <h4 class="sp-h4">{e(A["form_h"])}</h4><ul class="sp-chips">{"".join(f"<li>{e(x)}</li>" for x in A["form"])}</ul>'''
    # 자료실
    res = ''
    for key, ko, en, date, files in C['GROUPS']:
        name = ko if lang == 'ko' else en
        lis = ''.join(f'<li><a href="{C["OLD"]}{quote(f, safe="/()_.-")}" download>{DL}<span class="lg">{e(l)}</span><span class="ft">{t}</span></a></li>' for l, f, t in files)
        res += (f'<div class="sp-res"><div class="sp-rh"><h3>{e(name)}</h3><span class="sp-meta"><time datetime="{date}">{dk(date)}</time> · {len(files)}{e(R["files"])}</span></div>'
                f'<ul class="sp-files">{lis}</ul></div>')
    more = ''.join(f'<li><a href="{h}">{e(t)} {ICON("i-arrow-right")}</a></li>' for h, t in M['items'])
    main = f'''<main id="main">
  <section class="ptitle aura sp-top" aria-labelledby="sTitle">
    <div class="rail pt-in">
      <div><span class="chip-o">{e(P["chip"])}</span><h1 id="sTitle" data-words>{e(P["h1"])}</h1></div>
      <div class="r lined"><p>{e(P["lead"])}</p></div>
    </div>
  </section>

  <div class="rail lib">
    <aside class="lib-side" aria-label="{e(P["h1"])}">
      <div class="in" data-filter="support" data-spy data-param="type">
        <span class="lab" id="sLab">{e(P["side"])}</span>
        <ul aria-labelledby="sLab">{side}</ul>
      </div>
    </aside>
    <div class="lib-main">
      <section class="lib-sec" data-filter-item="support" data-key="faq" aria-labelledby="s-faq">
        <span class="chip-o">{e(F["chip"])}</span>
        <h2 id="s-faq" tabindex="-1" style="margin-top:16px">{e(F["h"])}</h2><p>{e(F["p"])}</p>
        {faq}
      </section>
      <section class="lib-sec" data-filter-item="support" data-key="as" aria-labelledby="s-as">
        <span class="chip-o">{e(A["chip"])}</span>
        <h2 id="s-as" tabindex="-1" style="margin-top:16px">{e(A["h"])}</h2><p>{e(A["p"])}</p>
        {asx}
      </section>
      <section class="lib-sec" data-filter-item="support" data-key="res" aria-labelledby="s-res">
        <span class="chip-o">{e(R["chip"])}</span>
        <h2 id="s-res" tabindex="-1" style="margin-top:16px">{e(R["h"])}</h2><p>{e(R["p"])}</p>
        {res}
      </section>
    </div>
  </div>

  <div class="rail hub-ql">
    <nav class="qlinks" aria-labelledby="sMore"><h2 id="sMore">{e(M["h"])}</h2><ul>{more}</ul></nav>
  </div>

{END}'''
    head = HEAD.replace('<title>가이드와 자료 · Dot Inc. (시안)</title>', f'<title>{e(P["title"])}</title>')
    head = head.replace('<link rel="stylesheet" href="assets/hub.css?v=1216a">', '<link rel="stylesheet" href="assets/hub.css?v=1216a">\n<link rel="stylesheet" href="assets/support.css?v=1217c">', 1)
    return head + main + TAIL


def page_keys(s):
    tree = X.Tree(s); segs = X.collect(tree, s); keys = X.keys_for(segs)
    return {k: s[a:b] for (a, b, kind, part, anchor), k in zip(segs, keys) if not part}


ko, en = page('ko'), page('en')
open(os.path.join(ROOT, 'support.html'), 'w', encoding='utf-8').write(ko)
kk, ek = page_keys(ko), page_keys(en)
# data-label 은 한글일 때만 뽑힘(i18n_extract 규칙) → 영어 판에서는 빠지므로 목차 이름으로 채운다
labs = [C['PAGE']['en']['all'], C['FAQ']['en']['side'], C['AS']['en']['side'], C['RES']['en']['side']]
for i, k in enumerate(k for k in kk if k.startswith('main@data-label.')):
    ek[k] = labs[i]
ek = {k: ek[k] for k in kk if k in ek}
assert list(kk) == list(ek), ([k for k in kk if k not in ek], [k for k in ek if k not in kk])
# 머리 · 마무리 띠처럼 guides 와 같은 문구는 guides 영어를 그대로
g_ko = json.load(open(os.path.join(ROOT, 'content/ko/guides.json'), encoding='utf-8'))
g_en = json.load(open(os.path.join(ROOT, 'content/en/guides.json'), encoding='utf-8'))
back = {v: g_en[k] for k, v in g_ko.items() if g_en.get(k)}
out = {k: (back[kk[k]] if kk[k] == ek[k] and kk[k] in back else ek[k]) for k in kk}
os.makedirs(os.path.join(ROOT, 'content/en'), exist_ok=True)
with open(os.path.join(ROOT, 'content/en/support.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
print('support.html · 문구', len(kk), '· 영어가 한국어와 같은 칸', sum(1 for k in kk if out[k] == kk[k]))
