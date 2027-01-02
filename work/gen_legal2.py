#!/usr/bin/env python3
"""법률 문서 네 쪽 만들기(2027-01-02) — privacy · terms(버전 2.0) · privacy-2017 · terms-2017(이전 버전 보관).

원본은 work/legal/*.txt 한 곳이다. 회사 홈페이지(dotincorp.com /ko · /en)의 시행 중인 글을 그대로 옮긴 것이라 문장은 여기서 다듬지 않는다.
  줄 머리: «# » 제목 · «- » 번호 목록 · «| » 표 한 줄(칸은 ¦, 첫 줄이 머리글) · 그 밖은 문단. ko 와 en 은 줄 수와 종류가 같아야 한다.
고치는 법: txt 를 고치고  python3 work/gen_legal2.py && python3 work/sync-all.py  → React 는 dot-homepage 에서 tools/port_page.py.
바뀌기 쉬운 값(책임자 · 연락처 · 시행일)은 txt 안에서 «김주윤» · «Eric Ju Yoon Kim» 과 아래 VER 를 찾으면 된다.

짜임의 근거: 개인정보보호위원회 작성지침(요약 라벨) · ICO 계층형 안내(요약 → 본문, 해당 조항으로 바로) · GOV.UK(쉬운 제목 · 읽기 폭) · WCAG 2.2(표 머리글 · 320px 에서 가로 밀림 없음)
"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import i18n_extract as X

VER = {'ver': '2.0', 'eff': '2026-12-21', 'old': '2027-01-21', 'prev': '2017-02-24'}
e = html.escape
SVG = '<svg aria-hidden="true" class="ti" width="{0}" height="{0}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-{1}"/></svg>'
def ic(n, s=20): return SVG.format(s, n)
def day(iso, lang):
    y, m, d = map(int, iso.split('-'))
    t = f'{y}. {m}. {d}.' if lang == 'ko' else iso
    return f'<time datetime="{iso}">{t}</time>'

T = {
 'ko': dict(ver='버전', eff='시행일', old='기존 회원 시행일', docs='약관 문서', privacy='개인정보 처리방침', terms='이용약관', a11y='접근성 정책',
    p_lead='닷이 어떤 정보를 왜 모으고, 얼마나 보관하며, 어떻게 지키는지 알려 드립니다.', t_lead='닷 홈페이지와 앱, 소프트웨어를 쓰는 데 필요한 권리와 의무, 책임을 정합니다.',
    p_sum='주요 내용 요약', p_note='항목을 누르면 해당 조항으로 갑니다.', t_sum='요약', t_note='전문을 대체하지 않습니다. 항목을 누르면 해당 조항으로 갑니다.',
    hist='버전 기록', h_ver='버전', h_eff='시행일', h_state='상태', now='현재 버전', prev='이전 버전',
    p_prev='이전 개인정보 처리방침 보기 (2017년 2월 24일 시행)', t_prev='이전 이용약관 보기 (2017년 2월 24일 시행)', v17='2017년 판',
    p_old='이전 개인정보 처리방침', t_old='이전 이용약관', old_lead='2026년 12월 20일까지 적용된 내용입니다. 기록을 위해 그대로 보관합니다.',
    p_cur='현재 개인정보 처리방침 보기', t_cur='현재 이용약관 보기', old_note='지금은 적용되지 않는 이전 버전입니다.', intro='안내', more='관련 문서',
    titles={'privacy': '개인정보 처리방침', 'terms': '이용약관', 'privacy-2017': '이전 개인정보 처리방침 (2017)', 'terms-2017': '이전 이용약관 (2017)'}),
 'en': dict(ver='Version', eff='Effective', old='Existing accounts', docs='Policy documents', privacy='Privacy Policy', terms='Terms of Use', a11y='Accessibility Policy',
    p_lead='What information Dot collects and why, how long we keep it, and how we protect it.', t_lead='Your rights, obligations and responsibilities when you use the Dot website, apps and software.',
    p_sum='Key points', p_note='Select an item to go to that section.', t_sum='Summary', t_note='Not a substitute for the full terms. Select an item to go to that article.',
    hist='Version history', h_ver='Version', h_eff='Effective', h_state='Status', now='Current version', prev='Previous version',
    p_prev='View the previous Privacy Policy (effective February 24, 2017)', t_prev='View the previous Terms of Service (effective February 24, 2017)', v17='2017 version',
    p_old='Previous Privacy Policy', t_old='Previous Terms of Use', old_lead='This applied until December 20, 2026. We keep it here unchanged for the record.',
    p_cur='View the current Privacy Policy', t_cur='View the current Terms of Use', old_note='This is a previous version and no longer applies.', intro='Introduction', more='Related documents',
    titles={'privacy': 'Privacy Policy', 'terms': 'Terms of Use', 'privacy-2017': 'Previous Privacy Policy (2017)', 'terms-2017': 'Previous Terms of Use (2017)'}),
}
CHIP = {'privacy': 'Privacy policy', 'terms': 'Terms of use'}
# 요약 줄 → 해당 조항
P_TO = [('a2', 2), ('a2', 2), ('a3', 3), ('a4', 4), ('a10', 10), ('a6', 6), ('a13', 13)]
T_TO = ['a1', 'a8', 'annex-b', 'a3', 'a16']
T_LAB = {'ko': ['적용 범위', '내 콘텐츠', '크레딧 환불', '약관 변경', '적용 법률'], 'en': ['Scope', 'Your content', 'Credit refunds', 'Changes', 'Governing law']}
# 이용약관은 조가 많아 차례를 묶음으로 보여 준다(원문의 조 순서 · 번호는 그대로)
GROUPS = [('basics', '약관 안내', 'Basics', 0, 3, '제1–3조', 'Articles 1–3'), ('account', '계정과 서비스', 'Account and services', 3, 7, '제4–7조', 'Articles 4–7'),
          ('content', '콘텐츠와 이용 규칙', 'Content and rules', 7, 10, '제8–10조', 'Articles 8–10'), ('paid', '유료서비스와 탈퇴', 'Paid services and closing', 10, 13, '제11–13조', 'Articles 11–13'),
          ('liability', '책임과 분쟁', 'Liability and disputes', 13, 18, '제14–18조', 'Articles 14–18'), ('annexes', '부속서와 부칙', 'Annexes', 18, 23, 'A–D', 'A–D')]


def read(name, lang):
    """txt → (머리 글 블록들, [(제목, 블록들)]). 블록 = ('p', 글) · ('ol', [글]) · ('table', [[칸]])"""
    secs = [(None, [])]
    for line in open(os.path.join(HERE, 'legal', f'{name}.{lang}.txt'), encoding='utf-8').read().strip().split('\n'):
        k, body = line[:2], line[2:]
        if k == '# ': secs.append((body, [])); continue
        b = secs[-1][1]
        if k in ('- ', '| '):
            kind, item = ('ol', body) if k == '- ' else ('table', [c.strip() for c in body.split('¦')])
            if b and b[-1][0] == kind: b[-1][1].append(item)
            else: b.append((kind, [item]))
        elif k == '= ': b.append(('h', body))
        else: b.append(('p', line))
    return secs[0][1], secs[1:]


def rich(s):
    s = e(s, quote=False)
    s = re.sub(r'https://[^\s)]+', lambda m: f'<a href="{m.group(0)}" target="_blank" rel="noopener">{m.group(0)}</a>', s)
    return re.sub(r'[\w.]+@[\w.]+\.com', lambda m: f'<a href="mailto:{m.group(0)}">{m.group(0)}</a>', s)


def xref(s, pairs):
    for a, b in pairs:
        if s.count(a) != 1: raise SystemExit(f'조항 연결 자리 «{a}» {s.count(a)}곳')
        s = s.replace(a, b)
    return s


def contact(s):  # 표 첫 칸의 «(주소)» 는 이름 아래 작은 글로. 긴 주소는 빗금 뒤에서만 줄이 바뀌게 한다
    return re.sub(r' (\(<a [^>]*>)([^<]*)(</a>\))$', lambda m: f' <span class="src">{m.group(1)}' + re.sub(r'(?<=[^/:])/(?=\w)', '/<wbr>', m.group(2)) + f'{m.group(3)}</span>', s)


def blocks(bs, cap, lst='ol', cls='cir'):
    out = []
    for kind, v in bs:
        if kind == 'p': out.append(f'<p>{rich(v)}</p>')
        elif kind == 'h': out.append(f'<h4>{rich(v)}</h4>')
        elif kind == 'ol': out.append(f'<{lst}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>' + ''.join(f'<li>{rich(i)}</li>' for i in v) + f'</{lst}>')
        else:
            head, rows = v[0], v[1:]; wide = len(head) > 2
            # 좁은 화면에서는 한 줄이 카드 하나가 된다. display 를 바꾸면 표 뜻이 사라지는 브라우저가 있어 role 을 함께 적는다.
            th = ''.join(f'<th role="columnheader" scope="col">{e(h)}</th>' for h in head)
            tr = ''.join('<tr role="row">' + f'<th role="rowheader" scope="row">{contact(rich(r[0]))}</th>'
                         + ''.join(f'<td role="cell">' + (f'<span class="th" aria-hidden="true">{e(h)}</span>' if wide else '') + f'<span class="v">{rich(c)}</span></td>' for h, c in zip(head[1:], r[1:])) + '</tr>' for r in rows)
            out.append(f'<table role="table" class="lg-tbl{" wide" if wide else " two"}"><caption class="sr">{e(cap)}</caption><thead role="rowgroup"><tr role="row">{th}</tr></thead><tbody role="rowgroup">{tr}</tbody></table>')
    return ''.join(out)


def short(h):  # 차례에 쓰는 짧은 이름: 제3조(민감정보) → 민감정보 · 5. Processors (위탁) → Processors
    m = re.match(r'제\d+조\((.+)\)$', h)
    return m.group(1) if m else re.sub(r'\s*\((?:위탁|Korea|PIPA[^)]*)\)$', '', re.sub(r'^\d+\. ', '', h))


def top(t, chip, h1, lead, meta, nav):
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in meta)
    return f'''  <section class="ptitle lg-top" aria-labelledby="lgTitle">
    <div class="rail pt-in">
      <div><span class="chip-o">{chip}</span><h1 id="lgTitle" data-words>{h1}</h1></div>
      <div class="r lined"><p>{lead}</p><dl class="lg-meta">{dl}</dl>{nav}</div>
    </div>
  </section>'''


def switch(t, cur):
    return f'<nav class="seg-pill" aria-label="{t["docs"]}">' + ''.join(f'<a href="{h}.html"{" aria-current=page" if h == cur else ""}>{t[k]}</a>' for h, k in (('privacy', 'privacy'), ('terms', 'terms'), ('accessibility', 'a11y'))) + '</nav>'


def summary(title, note, rows):
    li = ''.join(f'<li><a href="#{to}"><span class="lb">{e(lb)}</span><b>{e(v)}</b><span class="go">{ic("arrow-down")}</span></a></li>' for lb, v, to in rows)
    return f'''  <section class="rail lg-glance rows" aria-labelledby="lgGlance">
    <div class="lg-gh"><h2 id="lgGlance">{title}</h2><p>{note}</p></div>
    <ul>{li}</ul>
  </section>'''


def body(name, lab, secs, many=False):
    side = ''.join(f'<li><button type="button" data-f="{k}" data-label="{e(s)}"><span class="no" aria-hidden="true">{i:02d}</span>{e(s)}</button></li>' for i, (k, s, h, b) in enumerate(secs, 1))
    main = '\n'.join(f'''      <section class="lib-sec lg-sec" id="{k}" data-filter-item="{name}" data-key="{k}" aria-labelledby="h-{k}">
        <h2 id="h-{k}" tabindex="-1">{h}</h2>
        <div class="lg-body">{b}</div>
      </section>''' for k, s, h, b in secs)
    return f'''  <div class="rail lib lg{" many" if many else ""}">
    <aside class="lib-side" aria-label="{lab}">
      <div class="in" data-filter="{name}" data-spy>
        <span class="lab" id="{name}Lab">Contents</span>
        <ul aria-labelledby="{name}Lab">{side}</ul>
      </div>
    </aside>
    <div class="lib-main">
{main}
    </div>
  </div>'''


def history(t, lang, prev, href):
    return (f'<table class="lg-log"><caption class="sr">{t["hist"]}</caption><thead><tr><th scope="col">{t["h_ver"]}</th><th scope="col">{t["h_eff"]}</th><th scope="col">{t["h_state"]}</th></tr></thead><tbody>'
            f'<tr><td>{VER["ver"]}</td><td>{day(VER["eff"], lang)}</td><td>{t["now"]}</td></tr><tr><td>{t["v17"]}</td><td>{day(VER["prev"], lang)}</td><td>{t["prev"]}</td></tr></tbody></table>'
            f'<p><a class="obtn" href="{href}">{prev} {ic("arrow-right")}</a></p>')


def qlinks(t, lang, links):
    return f'''  <div class="rail hub-ql">
    <nav class="qlinks" aria-labelledby="lgMore"><h2 id="lgMore">{t["more"]}</h2><ul>''' + ''.join(f'<li><a href="{h}">{n} {ic("arrow-right")}</a></li>' for n, h in links) + '''</ul></nav>
  </div>'''


def privacy(lang):
    t = T[lang]; _, S = read('privacy-v2', lang)
    rows = [(r[0], r[1], to) for r, (to, _) in zip(S[0][1][0][1][1:], P_TO)]
    X5 = {15: [('제5조', '<a href="#a5">제5조</a>'), ('제6조', '<a href="#a6">제6조</a>')] if lang == 'ko' else [('Sections 5 and 6', 'Sections <a href="#a5">5</a> and <a href="#a6">6</a>')],
          6: [('개인정보 보호책임자에게', '<a href="#a13">개인정보 보호책임자</a>에게')] if lang == 'ko' else [('contacting the Chief Privacy Officer', 'contacting the <a href="#a13">Chief Privacy Officer</a>')]}
    secs = [(f'a{i}', short(h), e(h), xref(blocks(b, h), X5.get(i, []))) for i, (h, b) in enumerate(S[1:], 1)]
    secs.append(('versions', t['hist'], t['hist'], history(t, lang, t['p_prev'], 'privacy-2017.html')))
    meta = [(t['ver'], VER['ver']), (t['eff'], day(VER['eff'], lang)), (t['old'], day(VER['old'], lang))]
    more = {'ko': [('이용약관', 'terms.html'), ('문의하기', 'contact.html?type=etc'), ('고객지원', 'support.html')], 'en': [('Terms of Use', 'terms.html'), ('Contact us', 'contact.html?type=etc'), ('Support', 'support.html')]}[lang]
    return '\n\n'.join([top(t, CHIP['privacy'], t['privacy'], t['p_lead'], meta, switch(t, 'privacy')), summary(t['p_sum'], t['p_note'], rows), body('privacy', t['privacy'], secs, True), qlinks(t, lang, more)])


def terms(lang):
    t = T[lang]; intro, S = read('terms-v2', lang)
    s = re.split(r'(?<=\.) ', intro[0][1].split(': ', 1)[1]); assert len(s) == 5, s
    rows = list(zip(T_LAB[lang], s, T_TO))
    ids = [f'a{i}' for i in range(1, 19)] + ['annex-a', 'annex-b', 'annex-c', 'annex-d', 'addendum']
    B = '부속서 B' if lang == 'ko' else 'Annex B'; link = lambda a, to: (a, f'<a href="#{to}">{a}</a>')
    XR = {'a11': [link(B, 'annex-b')], 'a13': [link(B, 'annex-b'), ('처리방침에 따라', '<a href="privacy.html">처리방침</a>에 따라') if lang == 'ko' else ('the Privacy Policy', 'the <a href="privacy.html">Privacy Policy</a>')],
          'annex-a': [link('제9조' if lang == 'ko' else 'Article 9', 'a9')]}
    arts = [f'<h3 id="{k}">{e(h)}</h3>' + xref(blocks(b, h), XR.get(k, [])) for k, (h, b) in zip(ids, S)]
    secs = [(k, ko if lang == 'ko' else en, f'{ko if lang == "ko" else en}<span class="rg">{rk if lang == "ko" else re_}</span>', ''.join(arts[a:b])) for k, ko, en, a, b, rk, re_ in GROUPS]
    secs.append(('versions', t['hist'], t['hist'], history(t, lang, t['t_prev'], 'terms-2017.html')))
    meta = [(t['ver'], VER['ver']), (t['eff'], day(VER['eff'], lang)), (t['old'], day(VER['old'], lang))]
    more = {'ko': [('개인정보 처리방침', 'privacy.html'), ('문의하기', 'contact.html?type=etc'), ('고객지원', 'support.html')], 'en': [('Privacy Policy', 'privacy.html'), ('Contact us', 'contact.html?type=etc'), ('Support', 'support.html')]}[lang]
    return '\n\n'.join([top(t, CHIP['terms'], t['terms'], t['t_lead'], meta, switch(t, 'terms')), summary(t['t_sum'], t['t_note'], rows), body('terms', t['terms'], secs), qlinks(t, lang, more)])


def old_top(t, lang, which):
    cur = f'<div class="actions"><a class="pbtn" href="{which}.html">{t[which[0] + "_cur"]} {ic("arrow-right")}</a></div>'
    return top(t, CHIP[which], t[which[0] + '_old'], t['old_lead'], [(t['eff'], day(VER['prev'], lang))], cur)


def privacy_2017(lang):
    t = T[lang]; intro, S = read('privacy-2017', lang)
    secs = [('intro', t['intro'], t['intro'], blocks(intro, ''))] + [(f's{i}', re.sub(r'^\d+\. ', '', h), e(h), blocks(b, h, 'ul', '')) for i, (h, b) in enumerate(S, 1)]
    return '\n\n'.join([old_top(t, lang, 'privacy'), body('privacy', t['p_old'], secs)])


def terms_2017(lang):
    """본문은 12/09 에 옮겨 둔 2017년 판 조각(work/legal/terms-2017.<말>.html)을 그대로 쓴다"""
    t = T[lang]
    return '\n\n'.join([old_top(t, lang, 'terms'), open(os.path.join(HERE, 'legal', f'terms-2017.{lang}.html'), encoding='utf-8').read().rstrip()])


PAGES = {'privacy': privacy, 'terms': terms, 'privacy-2017': privacy_2017, 'terms-2017': terms_2017}


def main():
    shell = {p: open(os.path.join(ROOT, p.split('-')[0] + '.html'), encoding='utf-8').read() for p in PAGES}
    for p, f in PAGES.items():
        src = shell[p]; a = src.index('<main'); a = src.index('>', a) + 1; z = src.index('</main>')
        docs = {}
        for l in ('ko', 'en'):
            d = src[:a] + '\n' + f(l) + '\n\n' + src[z:]
            title = T[l]['titles'][p] + ' · Dot Inc. ' + ('(시안)' if l == 'ko' else '(draft)')
            docs[l] = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', d, count=1)
        tab = {}
        for l, d in docs.items():
            if l == 'en': d = re.sub(r'(data-label="[^"]*)"', r'\1ㅎ"', d)   # 추출 규칙이 data-* 는 한글이 있을 때만 뽑으므로 표시를 달았다가 뗀다
            tree = X.Tree(d); segs = X.collect(tree, d); tab[l] = {k: d[s:x] for (s, x, _, part, _a), k in zip(segs, X.keys_for(segs)) if not part}
        if list(tab['ko']) != list(tab['en']):
            raise SystemExit(f'{p}: 한국어와 영어의 짜임이 다름 {sorted(set(tab["ko"]) ^ set(tab["en"]))[:6]}')
        tab['en'] = {k: v.removesuffix('ㅎ') for k, v in tab['en'].items()}
        old = json.load(open(os.path.join(ROOT, 'content', 'en', p.split('-')[0] + '.json'), encoding='utf-8'))
        for k in tab['en']:
            if k.startswith('page'): tab['en'][k] = old.get(k, tab['en'][k])
        open(os.path.join(ROOT, p + '.html'), 'w', encoding='utf-8').write(docs['ko'])
        with open(os.path.join(ROOT, 'content', 'en', p + '.json'), 'w', encoding='utf-8') as fh:
            json.dump(tab['en'], fh, ensure_ascii=False, indent=1); fh.write('\n')
        print('✓', p, len(tab['ko']))


if __name__ == '__main__':
    main()
