# 회사소식 상세(news-N.html) — 12/17 HP-next ⑥. 언론 보도 199건 중 198건은 언론사 기사로 바로 감(TwelveLabs /press 와 같은 관행),
#   옛 dotincorp.com 안에만 글이 있던 /ko/news/7 하나를 우리 쪽 상세로 옮김.
#   틀: IR 공고 상세(gen_irn.py · irn.css)와 같은 짜임 — 머리(빵 부스러기 · 출처 칩 · 제목 · 날짜/보도) → 왼쪽 «회사소식 목록» | 본문 → 다른 소식(이전 · 다음) → 미디어 문의
#   본문: 언론사 기사 전문을 그대로 옮기지 않고(저작권) 우리 말로 줄인 요약 + 핵심 사실 목록 + 출처 표시. 원문을 실을 권리가 확인되면 관리자 쪽에서 글을 바꿀 수 있음
#   python3 work/gen_nwn.py && python3 work/sync-all.py
import html, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'work'))
import i18n_extract as X
e = html.escape
S3 = 'https://dot-nas-us.s3.us-east-1.amazonaws.com/dot-saas-sys/S250122001/C220121001/'

src = open(os.path.join(ROOT, 'ir.html'), encoding='utf-8').read()
HEAD = src[:src.index('</style></head>')]
BODY_TOP = src[src.index('</style></head>'):src.index('<main id="main">')]
TAIL = src[src.index('</main>'):]
TAIL = re.sub(r'<script>\n\(function\(\)\{function T.*?</script>\n', '', TAIL, flags=re.S)
nw = open(os.path.join(ROOT, 'news.html'), encoding='utf-8').read()
MEDIA = re.search(r'  <section class="ps" aria-labelledby="ps-media">.*?</section>\n', nw, re.S).group(0)
ICON = lambda i, s=20: (f'<svg aria-hidden="true" class="ti" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                        f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#{i}"/></svg>')

UI = dict(
 ko=dict(crumb='위치', news='회사소식', press='언론 보도', list='회사소식 목록', date='보도일', src='보도', prev='이전 소식', next='다음 소식',
         other='다른 소식', title='{t} · 회사소식 · Dot Inc. (시안)', facts='핵심 내용', newwin='(새 창)'),
 en=dict(crumb='Breadcrumb', news='Newsroom', press='Press', list='All news', date='Published', src='Source', prev='Previous', next='Next',
         other='More news', title='{t} · Newsroom · Dot Inc. (draft)', facts='Key facts', newwin='(opens in a new tab)'),
)
N = {
 7: dict(date='2018-10-25', img='20250822234349000160.jpg',
   prev=dict(date='2018-05-31', u='https://www.news2day.co.kr/article/20180531104912',
             ko='[뉴스투데이] 3번 창업 실패 후 시각장애인용 IT기기 시장 개척', en='[News Today] After three failed startups, opening a market for blind users'),
   next=dict(date='2018-12-29', u='https://news.sbs.co.kr/news/endPage.do?news_id=N1005076180',
             ko='[SBS] 시각장애인들에게 희망을…기특한 ‘점자 스마트워치’', en='[SBS] A braille smartwatch bringing hope to blind people'),
   ko=dict(source='지디넷코리아', title='케어플러스, 시청각장애인 점자 스마트워치 ‘닷워치’ 전달',
     body=['이베이코리아 옥션의 장애용품 전문관 케어플러스가 시청각장애인 30명에게 닷의 점자 스마트워치 닷워치를 전달했습니다.',
           '닷워치는 화면 대신 점자 셀 4개(핀 24개)로, 블루투스로 이어진 스마트폰의 시간 · 문자 · 앱 알림을 점자로 보여 줍니다. 전달식에는 닷과 이베이코리아, 시청각장애인 대표가 함께했습니다.'],
     facts=[('전달한 곳', '이베이코리아 옥션 케어플러스'), ('받은 분', '시청각장애인 30명'), ('제품', '닷워치 — 점자 셀 4개 · 핀 24개, 블루투스 연결'),
            ('할 수 있는 것', '시간 · 문자 메시지 · 앱 알림 · 전화 발신자 확인, 점자 배우기')],
     cite='지디넷코리아 2018년 10월 25일 보도를 닷이 요약했습니다.',
     alt='옥션 케어플러스 점자 스마트워치 지원 전달식 현수막 앞에서 네 사람이 전달식 기념 사진을 찍고 있습니다.'),
   en=dict(source='ZDNet Korea', title='Care Plus delivers the Dot Watch braille smartwatch to deafblind people',
     body=['Care Plus, the accessibility store of eBay Korea’s Auction, delivered Dot’s braille smartwatch, Dot Watch, to 30 deafblind people.',
           'Instead of a screen, Dot Watch uses four braille cells (24 pins) to show the time, messages and app notifications from a Bluetooth-connected smartphone. Dot, eBay Korea and representatives of deafblind people attended the handover.'],
     facts=[('Delivered by', 'Care Plus, eBay Korea Auction'), ('Recipients', '30 deafblind people'), ('Product', 'Dot Watch — 4 braille cells · 24 pins, Bluetooth'),
            ('What it does', 'Time, messages, app notifications, caller ID and braille practice')],
     cite='Summarized by Dot from a ZDNet Korea report of October 25, 2018.',
     alt='Four people pose in front of a banner for the Auction Care Plus braille smartwatch handover ceremony.')),
}


def page(n, lang):
    d, u = N[n], UI[lang]
    t = d[lang]
    pn = ''
    for lab, m in ((u['prev'], d['prev']), (u['next'], d['next'])):
        pn += (f'<li><a href="{m["u"]}" target="_blank" rel="noopener"><span class="pn"><small>{e(lab)}</small>{e(m[lang])}</span>'
               f'<span class="sr">{e(u["newwin"])}</span> {ICON("i-arrow-up-right")}</a></li>')
    # 목록으로 가는 길은 왼쪽 «회사소식 목록» 버튼과 빵 부스러기에 있으니 여기는 이전 · 다음 두 칸만(제목이 길어 세 칸이면 네 줄로 꺾임)
    head = HEAD.replace('<title>IR · Dot Inc. (시안)</title>', f'<title>{e(u["title"].format(t=t["title"]))}</title>')
    head = re.sub(r'(<link rel="stylesheet" href="assets/site\.css\?v=[0-9a-z]+">)', r'\1\n<link rel="stylesheet" href="assets/irn.css?v=1217a">', head, count=1)
    facts = '<ol class="irn-list nwn-facts">' + ''.join(f'<li><b class="k">{e(a)}</b><span class="v">{e(b)}</span></li>' for a, b in t['facts']) + '</ol>'
    y, mo, dd = d['date'].split('-')
    main = f'''<main id="main">
  <section class="sh ih aura irn-h" aria-labelledby="nTitle">
    <div class="rail">
      <nav class="irn-crumb" aria-label="{e(u["crumb"])}"><ol><li><a href="news.html">{e(u["news"])}</a></li><li><a href="news.html#press">{e(u["press"])}</a></li></ol></nav>
      <div class="irn-tags"><span class="chip-o">{e(t["source"])}</span></div>
      <h1 id="nTitle" data-words>{e(t["title"])}</h1>
      <dl class="irn-meta"><div><dt>{e(u["date"])}</dt><dd><time datetime="{d["date"]}">{y}.{mo}.{dd}</time></dd></div><div><dt>{e(u["src"])}</dt><dd>{e(t["source"])}</dd></div></dl>
    </div>
  </section>

  <section class="ps irn" aria-labelledby="nTitle">
    <div class="rail ps-in">
      <div class="ps-h irn-side"><a class="obtn" href="news.html#press">{e(u["list"])} {ICON("i-arrow-right", 16)}</a></div>
      <article class="irn-body nwn-body">
        <figure class="nwn-fig"><img src="{S3}{d["img"]}" alt="{e(t["alt"])}" width="450" height="240" loading="lazy" decoding="async"></figure>
        {"".join(f"<p>{e(x)}</p>" for x in t["body"])}
        <h2 class="nwn-h">{e(u["facts"])}</h2>
        {facts}
        <p class="nwn-cite">{e(t["cite"])}</p>
      </article>
    </div>
  </section>

  <div class="rail irn-more">
    <nav class="qlinks" aria-labelledby="nMore"><h2 id="nMore">{e(u["other"])}</h2><ul>{pn}</ul></nav>
  </div>

{MEDIA}  <div class="ir-end"></div>
'''
    return head + BODY_TOP + main + TAIL


def page_keys(s):
    tree = X.Tree(s); segs = X.collect(tree, s); keys = X.keys_for(segs)
    return {k: s[a:b] for (a, b, kind, part, anchor), k in zip(segs, keys) if not part}


if __name__ == '__main__':
    nko = json.load(open(os.path.join(ROOT, 'content/ko/news.json'), encoding='utf-8'))
    nen = json.load(open(os.path.join(ROOT, 'content/en/news.json'), encoding='utf-8'))
    iko = json.load(open(os.path.join(ROOT, 'content/ko/ir.json'), encoding='utf-8'))
    ien = json.load(open(os.path.join(ROOT, 'content/en/ir.json'), encoding='utf-8'))
    back = {v: ien[k] for k, v in iko.items() if ien.get(k)}
    back.update({v: nen[k] for k, v in nko.items() if nen.get(k)})   # 미디어 문의 · 머리말 같은 공통 문구는 기존 영어
    for n in N:
        ko, en = page(n, 'ko'), page(n, 'en')
        open(os.path.join(ROOT, f'news-{n}.html'), 'w', encoding='utf-8').write(ko)
        kk, ek = page_keys(ko), page_keys(en)
        assert list(kk) == list(ek), (n, [k for k in kk if k not in ek])
        out = {k: (back.get(kk[k], ek[k]) if ek[k] == kk[k] else ek[k]) for k in kk}
        json.dump(out, open(os.path.join(ROOT, f'content/en/news-{n}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        open(os.path.join(ROOT, f'content/en/news-{n}.json'), 'a').write('\n')
        left = [k for k in out if re.search('[가-힣]', out[k])]
        print(f'news-{n}.html · 문구 {len(kk)} · 영어에 한글 남음 {left[:8]}')
