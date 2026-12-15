# IR 공고 상세 쪽(ir-notice-N.html) 만들기 — 12/16 대표님: IR 목록에서 옛 dotincorp.com 으로 나가지 말고 우리 안에 상세 쪽.
#   업계 표준(전자공고 · 공시 게시판: 목록 → 상세, 공고마다 고유 주소, 이전/다음 · 목록으로) — 한국 상장사 IR 공고 · GOV.UK 공지 쪽.
#   틀: 우리 IR 쪽 그대로(머리 .sh.ih.aura · 왼쪽 붙박이 이름표 .ps-h | 오른쪽 본문) + 바로가기 판(.qlinks) 으로 이전/다음.
#   머리말 · 바닥글 · 공통 스크립트는 ir.html 에서 가져온다(sync-all 이 다시 맞춤). 내용은 work/irn-content.py.
#   영어: 같은 틀을 영어로 한 번 더 그려 i18n_extract 로 같은 열쇠의 글을 뽑아 content/en/ir-notice-N.json 에 쓴다.
#   python3 work/gen_irn.py   (그다음 python3 work/sync-all.py)
import html, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'work'))
C = {}
exec(open(os.path.join(ROOT, 'work', 'irn-content.py'), encoding='utf-8').read(), C)
N, CAT, ORDER, UI = C['N'], C['CAT'], C['ORDER'], C['UI']
import i18n_extract as X

src = open(os.path.join(ROOT, 'ir.html'), encoding='utf-8').read()
head_end = src.index('</style></head>')
HEAD = src[:head_end]
BODY_TOP = src[head_end:src.index('<main id="main">')]
ASK = re.search(r'  <section class="ps" aria-labelledby="ps-ask">.*?</section>\n', src, re.S).group(0)
TAIL = src[src.index('</main>'):]
TAIL = re.sub(r'<script>\n\(function\(\)\{function T.*?</script>\n', '', TAIL, flags=re.S)   # 목록 거르기 스크립트는 상세에 필요 없음
ICON = lambda i, s=20: (f'<svg aria-hidden="true" class="ti" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                        f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#{i}"/></svg>')
e = html.escape


def dk(d, lang):
    y, m, dd = d.split('-')
    return f'{y}.{m}.{dd}'   # 영어 쪽 날짜는 React 의 <Time> 이 datetime 으로 다시 씀(IR 목록과 같음)


def block(b):
    k, v = b
    if k == 'p':
        return f'<p>{e(v)}</p>'
    if k == 'mark':
        return f'<p class="irn-mark">{e(v)}</p>'
    if k == 'note':
        return f'<p class="irn-note"><b>{e(v[0])}</b> {e(v[1])}</p>'
    if k == 'sign':
        return '<div class="irn-sign">' + ''.join(f'<p>{e(x)}</p>' for x in v) + '</div>'
    if k == 'ol':
        li = []
        for name, val in v:
            if isinstance(val, tuple) and val[0] == 'choice':
                _, (h1, h2), rows = val
                tr = ''.join(f'<tr><td>{e(t)}</td><td>{"<span class=\"irn-pick\">●</span>" if on else ""}</td></tr>' for t, on in rows)
                body = f'<table class="irn-tbl"><thead><tr><th scope="col">{e(h1)}</th><th scope="col">{e(h2)}</th></tr></thead><tbody>{tr}</tbody></table>'
            elif isinstance(val, list):
                body = '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in val) + '</ul>'
            else:
                body = f'<span class="v">{e(val)}</span>'
            li.append(f'<li>{"<b class=\"k\">" + e(name) + "</b>" if name else ""}{body}</li>')
        return '<ol class="irn-list">' + ''.join(li) + '</ol>'
    raise ValueError(k)


def page(n, lang):
    d, u = N[n], UI[lang]
    t = d[lang]
    cat = CAT[d['cat']][0 if lang == 'ko' else 1]
    i = ORDER.index(n)
    older = ORDER[i + 1] if i + 1 < len(ORDER) else None
    newer = ORDER[i - 1] if i > 0 else None
    pn = ''
    for lab, m in ((u['prev'], older), (u['next'], newer)):
        if m:
            pn += f'<li><a href="ir-notice-{m}.html"><span class="pn"><small>{e(lab)}</small>{e(N[m][lang]["title"])}</span> {ICON("i-arrow-right")}</a></li>'
    head = HEAD.replace('<title>IR · Dot Inc. (시안)</title>', f'<title>{e(u["title"].format(t=t["title"]))}</title>')
    head = head.replace('<link rel="stylesheet" href="assets/site.css?v=1216a">', '<link rel="stylesheet" href="assets/site.css?v=1216a">\n<link rel="stylesheet" href="assets/irn.css?v=1216a">', 1)
    pin = f'<span class="irn-pin">{e(u["pin"])}</span>' if d.get('pin') else ''
    main = f'''<main id="main">
  <section class="sh ih aura irn-h" aria-labelledby="nTitle">
    <div class="rail">
      <nav class="irn-crumb" aria-label="{e(u["crumb"])}"><ol><li><a href="ir.html">{e(u["ir"])}</a></li><li><a href="ir.html#notice">{e(u["notice"])}</a></li></ol></nav>
      <div class="irn-tags">{pin}<span class="chip-o">{e(cat)}</span></div>
      <h1 id="nTitle" data-words>{e(t["title"])}</h1>
      <dl class="irn-meta"><div><dt>{e(u["date"])}</dt><dd><time datetime="{d["date"]}">{dk(d["date"], lang)}</time></dd></div><div><dt>{e(u["cat"])}</dt><dd>{e(cat)}</dd></div></dl>
    </div>
  </section>

  <section class="ps irn" aria-labelledby="nTitle">
    <div class="rail ps-in">
      <div class="ps-h irn-side"><a class="obtn" href="ir.html#notice">{e(u["list"])} {ICON("i-arrow-right", 16)}</a></div>
      <article class="irn-body">{"".join(block(b) for b in t["body"])}</article>
    </div>
  </section>

  <div class="rail irn-more">
    <nav class="qlinks" aria-labelledby="nMore"><h2 id="nMore">{e(u["other"])}</h2><ul>{pn}</ul></nav>
  </div>

{ASK}  <div class="ir-end"></div>
'''
    return head + BODY_TOP + main + TAIL


def page_keys(s):
    tree = X.Tree(s); segs = X.collect(tree, s); keys = X.keys_for(segs)
    return {k: s[a:b] for (a, b, kind, part, anchor), k in zip(segs, keys) if not part}


for n in ORDER:
    ko = page(n, 'ko')
    with open(os.path.join(ROOT, f'ir-notice-{n}.html'), 'w', encoding='utf-8') as f:
        f.write(ko)
    kk, ek = page_keys(ko), page_keys(page(n, 'en'))
    assert list(kk) == list(ek), (n, [k for k in kk if k not in ek], [k for k in ek if k not in kk])
    # 주주 문의 · 바로 가기 같은 IR 쪽 공통 문구는 IR 영어를 그대로
    ir_en, ir_ko = json.load(open(os.path.join(ROOT, 'content/en/ir.json'), encoding='utf-8')), json.load(open(os.path.join(ROOT, 'content/ko/ir.json'), encoding='utf-8'))
    back = {v: ir_en[k] for k, v in ir_ko.items() if ir_en.get(k)}
    en = {k: (back.get(kk[k]) if kk[k] in back and ek[k] == kk[k] else ek[k]) for k in kk}
    with open(os.path.join(ROOT, 'content/en', f'ir-notice-{n}.json'), 'w', encoding='utf-8') as f:
        json.dump(en, f, ensure_ascii=False, indent=1); f.write('\n')
    print(f'ir-notice-{n}.html · 문구 {len(kk)}')
