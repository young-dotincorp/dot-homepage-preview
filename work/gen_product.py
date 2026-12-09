# 제품 상세 공통 틀(<ProductDetail>) — 옛 홈페이지 제품 상세를 우리 틀로 옮긴다(12/09). 첫 제품: 닷 모듈 2.0(module.html)
# 짜임(참고 · 모양과 문장은 우리 것):
#   - Baymard «Product Spec Sheet»(2026-09): 사양은 한 칸 표(이름 왼쪽 · 값 오른쪽) · 묶음 제목 · 중요한 것 먼저 · 단위 붙이기 · 전문 용어 풀이 · 같은 종류 제품은 같은 이름 · 순서.
#   - Apple · Stripe 제품 페이지: 첫 화면 한 문장 + 제품 한 장 + 핵심 숫자 줄 → 사양 → 쓰임 → 관련 제품 → 마무리 띠.
#   - GOV.UK: 읽기 폭 · 쉬운 이름.
# 부품: <ProductHero> · <KeyFacts> · <SpecSheet groups notes> · <CellAnatomy> · <BenefitGrid> · <IsoTile>(iso-ill + 장면 파일) · <RelatedProducts> · <CtaBand>
#   모양 assets/hub.css «제품 상세» 묶음(.pdx-*) · 장면 assets/<제품>-ill.js · 동작 site.js / hub.js 그대로.
# 문장: dotincorp.com/ko/product/<이름> 그대로(띄어쓰기 · 합니다체만 다듬음). 새 문장은 «시안» 표시 → 대표님 확인.
# 생성 뒤: python3 work/sync-all.py
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_hub as H
e, DRAFT, ROOT, CtaBand, SectionHead = H.e, H.DRAFT, H.ROOT, H.CtaBand, H.SectionHead
ILL_V = '1209a'


def ProductHero(p):                                                     # <ProductHero> — 왼쪽 이름 · 한 문장 · 버튼 · 핵심 숫자 / 오른쪽 제품 한 장
    facts = ''.join(f'<div><dt>{e(k)}</dt><dd>{v}</dd></div>' for k, v in p['facts'])
    return f'''  <section class="pdx-hero" aria-labelledby="pTitle">
    <div class="rail pdx-hero-in">
      <div class="pdx-copy">
        <span class="chip-o">{p['en']}</span>
        <h1 id="pTitle" data-words>{p['name']}</h1>
        <p class="lead">{p['lead']}</p>
        <p>{p['sub']}</p>
        <div class="actions"><a class="btn btn-ink" href="contact.html?type={p.get('cta', ('구매 문의', 'purchase'))[1]}">{p.get('cta', ('구매 문의', 'purchase'))[0]}</a><a class="obtn" href="{p.get('jump', ('사양 보기', '#spec'))[1]}">{p.get('jump', ('사양 보기', '#spec'))[0]} <svg aria-hidden="true" class="ti" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-down"/></svg></a></div>
        <dl class="pdx-facts">{facts}</dl>
      </div>
      <figure class="pdx-shot"><img src="{p['img']}" alt="{e(p['img_alt'])}" width="1200" height="900" fetchpriority="high"></figure>
    </div>
  </section>'''


def CellAnatomy(c):                                                     # <CellAnatomy> — 점자 칸 하나를 크게(전문 용어 풀이, Baymard «용어 풀기»)
    dots, nums = [], []
    for n in range(1, 9):
        col, row = (0, n - 1) if n <= 3 else (1, n - 4) if n <= 6 else ((0, 3) if n == 7 else (1, 3))
        x, y = 44 + col * 52, 36 + row * 52
        hot = n in c['raised']
        dots.append(f'<circle cx="{x}" cy="{y}" r="{15 if hot else 9}" class="{"on" if hot else "off"}"/>')
        nums.append(f'<text x="{x + (-34 if col == 0 else 34)}" y="{y + 5}" text-anchor="middle">{n}</text>')
    return f'''<figure class="pdx-cell">
        <svg viewBox="0 0 140 230" role="img" aria-label="{e(c['aria'])}">{''.join(dots)}{''.join(nums)}</svg>
        <figcaption><b>{c['title']}</b><span>{c['text']}</span>{DRAFT}</figcaption>
      </figure>'''


def Intro(p):                                                          # <Statement> — «무엇인가» 한 문단을 크게(Twelve Labs 식 선언 구역)
    i = p['intro']
    return f'''  <section class="rail pdx-intro" aria-labelledby="introTitle">
    <span class="chip-o">{i['chip']}</span>
    <h2 id="introTitle" class="sr">{i['title']}</h2>
    <p class="big">{i['text']}</p>
    <p class="sub">{i['sub']}</p>
  </section>'''


CHECK = '<svg aria-hidden="true" class="ti" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5l10 -10"/></svg>'


def ModelRows(p):                                                      # <ModelRows> — 종류마다 한 줄: 장면 | 이름 · 설명 · 기능 목록(Figure 식 큰 장면 + Zapier 식 기능 목록), 줄마다 좌우 번갈아
    rows = []
    for i, m in enumerate(p['models'], 1):
        feats = ''.join(f'<li>{CHECK}<span>{f}</span></li>' for f in m['features'])
        ex = f'<p class="ex">{m["example"]}</p>' if m.get('example') else ''
        rows.append(f'''    <article class="pdx-model{' rev' if i % 2 == 0 else ''}" id="{m['key']}" aria-labelledby="m-{m['key']}">
      <div class="ill" data-ill="{m['scene']}"></div>
      <div class="txt">
        <span class="k">{i:02d} · {m['en']}</span>
        <h3 id="m-{m['key']}">{m['name']}</h3>
        <p>{m['desc']}</p>
        <ul class="feat">{feats}</ul>
        {ex}
      </div>
    </article>''')
    return f'''  <section class="rail pdx-models" id="models" aria-labelledby="modTitle">
{SectionHead(f'Products · {len(p["models"])}', 'modTitle', p['models_title'], p['models_lead'], sweep='once')}
{chr(10).join(rows)}
  </section>'''


def SpecSheet(p):                                                      # <SpecSheet> — 묶음마다 한 칸 표, 용어는 이름 아래 작은 풀이
    groups = []
    for g, rows in p['spec']:
        tr = ''.join(f'<tr><th scope="row">{e(k)}{f"<small>{hint}</small>" if hint else ""}</th><td>{v}</td></tr>' for k, v, hint in rows)
        groups.append(f'<table class="pdx-tbl"><caption>{g}</caption><tbody>{tr}</tbody></table>')
    notes = ''.join(f'<li>{n}</li>' for n in p['notes'])
    return f'''  <section class="rail pdx-spec" id="spec" aria-labelledby="specTitle">
{SectionHead('Specifications', 'specTitle', '제품 사양', p['spec_lead'], sweep='once')}
    <div class="pdx-spec-in">
      {CellAnatomy(p['cell'])}
      <div class="pdx-tbls">{''.join(groups)}<ul class="pdx-notes">{notes}</ul></div>
    </div>
  </section>'''


def BenefitGrid(p):                                                    # <BenefitGrid> — 번호 · 제목 · 요점 · 설명
    lis = []
    for i, (t, pts, d) in enumerate(p['benefits'], 1):
        ul = ('<ul>' + ''.join(f'<li>{x}</li>' for x in pts) + '</ul>') if pts else ''
        lis.append(f'<li class="up"><span class="no">{i:02d}</span><h3>{t}</h3>{ul}<p>{d}</p></li>')
    return f'''  <section class="rail pdx-ben" aria-labelledby="benTitle">
{SectionHead('Benefits', 'benTitle', '기대 효과', p['ben_lead'], sweep='once')}
    <ol class="pdx-ben-list">{''.join(lis)}</ol>
  </section>'''


def UseTiles(p):                                                       # <IsoTile> 목록 — 장면 파일 assets/<제품>-ill.js
    tiles = '\n'.join(f'      <li class="up"><div class="ill" data-ill="{k}"></div><span class="k">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (k, t, d) in enumerate(p['uses']))
    return f'''  <section class="rail pdx-use" aria-labelledby="useTitle">
{SectionHead(f'Use cases · {len(p["uses"])}', 'useTitle', '활용 사례', p['use_lead'], sweep='once')}
    <ul class="ill-list">
{tiles}
    </ul>
  </section>'''


def Related(items):                                                    # <RelatedProducts>
    lis = ''.join(f'<li><a href="{h}"{H.link_attrs(h)}><span class="ph"><img src="{img}" alt="" loading="lazy"></span><span class="k">{k}</span><b>{t}</b><span class="d">{d}</span><span class="go">{H.go("자세히", h)}</span></a></li>' for t, k, d, h, img in items)
    return f'''  <section class="rail pdx-rel" aria-labelledby="relTitle">
    <h2 id="relTitle">함께 보면 좋은 것</h2>
    <ul>{lis}</ul>
  </section>'''


PRODUCTS = {
 'module': {
  'file': 'module.html', 'name': '닷 모듈 2.0', 'en': 'Dot Module 2.0', 'old': 'https://www.dotincorp.com/ko/product/module',
  'desc': '무인정보단말기(ATM · 키오스크)에 붙여 화면 정보를 디지털 점자로 읽게 하는 닷 키오스크 핵심 부품입니다.',
  'lead': '디지털 점자를 확인할 수 있는 닷 키오스크 핵심 부품',
  'sub': '점자를 읽을 수 있도록 무인정보단말기(ATM · 키오스크)에 적용할 수 있습니다.',
  'img': 'assets/prd-module.webp', 'img_alt': '닷 모듈 2.0 정면. 흰 띠 가운데에 점자 칸 20개가 한 줄로 있고, 양쪽에 위아래 버튼이 있습니다.',
  'facts': [('점자 칸', '<b>20</b><small>셀</small>'), ('칸마다', '<b>8</b><small>점</small>'), ('무게', '<b>108</b><small>g</small>'), ('인증', '<b class="t">KC · 조달 등록</b>')],
  'spec_lead': '키오스크와 ATM 에 넣기 위한 크기와 연결 방식입니다. 길이 단위는 mm 입니다.',
  'cell': {'raised': [1, 4, 5], 'aria': '8점 점자 칸 하나. 왼쪽 열 위에서부터 1 · 2 · 3 · 7번 점, 오른쪽 열 4 · 5 · 6 · 8번 점. 1 · 4 · 5번 점이 올라와 있습니다.',
           'title': '셀 = 점자 한 칸, 핀 = 점 하나', 'text': '닷 모듈 2.0 은 점 8개짜리 칸 20개로 한 줄을 씁니다. 1–6번 점은 일반 점자, 7 · 8번 점은 커서 위치와 컴퓨터 점자에 씁니다.'},
  'spec': [
   ('구성', [('제품 설명', '8핀 × 20셀', '점 8개짜리 점자 칸 20개')]),
   ('크기와 무게', [('치수 (L × W × H)', '195.2 × 35.2 × 20.6 (22.1) mm', ''), ('무게', '108 g ± 10%', '')]),
   ('연결', [('지원 OS', 'Windows<br>Linux (협의) · Android (협의)', ''), ('외부 인터페이스', '전원 입력 · 직렬 통신 (PC-Win 10)', '')]),
   ('인증과 조달', [('인증', 'KC 인증 · 국가종합전자조달 제품 인증', ''), ('물품목록번호', '42211702-24074108', ''), ('물품식별번호', '24074108', ''), ('품명', '장애인용 점자 장치', '')]),
  ],
  'notes': ['주문수량에 따라 포장사양은 변경될 수 있습니다. (기본 1 BOX: 40 ea)', '액세서리 사양은 주문 사양에 따라 변경될 수 있습니다.'],
  'ben_lead': '점자 모듈을 단 무인 기기는 시각장애인이 혼자서 정보를 읽고 서비스를 쓰게 합니다.',
  'benefits': [
   ('시각장애인의 접근성 향상', ['독립적 금융 / 정보 서비스 이용', '서비스 접근성 확대'], '서비스 접근성 증대에 따른 독립적 이용으로 새로운 고객층의 유입과 고객의 충성도를 높이는 데 기여합니다.'),
   ('사회적 책임 실현', ['포용적 서비스 제공', '브랜드 이미지 개선'], '시각장애인을 포함한 다양한 고객층을 포용하는 서비스를 통해 긍정적인 브랜드 이미지를 형성합니다.'),
   ('법적 요구사항 및 규제 준수', ['접근성 법규 준수', '규제 리스크 감소'], '공공장소 및 서비스에 대한 접근성 법규가 강화되고 있는 현재, 점자 모듈이 적용된 무인기기를 활용해 규제 리스크를 최소화합니다.'),
   ('기술 혁신 및 시장 선도', [], '점자 모듈과 같은 차별화된 접근성 기술을 도입함으로써, 제품의 가격 경쟁력 이외의 기술적 경쟁력을 확보할 수 있습니다.'),
  ],
  'use_lead': '화면에 뜨는 정보를 점자로 바꿔, 손끝으로 확인하게 합니다.',
  'uses': [
   ('cert', '인증서 자동발급기', '발급 결과와 매수를 점자로 확인합니다.'),
   ('atm', '은행 ATM', '잔액과 거래 금액을 소리 없이 점자로 읽습니다.'),
   ('order', '주문 키오스크', '고른 메뉴와 주문 번호를 점자로 확인합니다.'),
   ('ticket', '티켓 발권기', '좌석과 시간 정보를 점자로 읽습니다.'),
   ('signage', '디지털 사이니지', '층별 안내와 공지를 점자로 전합니다.'),
   ('guide', '안내 키오스크', '길 안내와 출구 번호를 점자로 알려 줍니다.'),
  ],
  'related': [
   ('닷 셀', 'Dot Cell', '세계에서 가장 작고 가벼운 촉각 액추에이터.', 'dotcell.html', 'assets/dotcell-act-poster.jpg'),
   ('배리어프리 키오스크', 'Barrier-free Kiosk', '점자로 읽는 무인 안내 단말기.', 'kiosk.html', 'assets/prd-kiosk.webp'),
   ('개발자 허브', 'Developers', '연결 방식과 데이터 형식 안내.', 'developers.html', 'assets/prd-padx.webp'),
  ],
  'end_img': 'assets/pad-life.webp',
 },
 'kiosk': {
  'file': 'kiosk.html', 'name': '배리어프리 키오스크', 'en': 'Barrier-free Kiosk', 'old': 'https://www.dotincorp.com/ko/product/kiosk',
  'desc': '점자 · 촉각 그래픽 · 수어 · 음성 안내 · 큰 글씨로 모두가 쓸 수 있는 닷 배리어프리 키오스크. 길안내 · 촉각 전시 · 주문 결제용.',
  'lead': '모두가 접근 가능한 포용적인 디자인의 배리어프리 키오스크',
  'sub': '유니버설 디자인 대상을 수상한, 다양성을 고려해 설계된 배리어프리 키오스크입니다.',
  'img': 'assets/prd-kiosk.webp', 'img_alt': '닷 배리어프리 키오스크. 큰 터치 화면 아래에 키패드와 촉각 패드가 있고, 위에 안내 표지판이 달려 있습니다.',
  'cta': ('도입 문의', 'b2b'), 'jump': ('종류 보기', '#models'),
  'facts': [('종류', '<b>3</b><small>가지</small>'), ('정보 접근', '<b>5</b><small>가지</small>'), ('화면 높이', '<b class="t">사용자에 맞게 조절</b>'), ('수상', '<b class="t">유니버설 디자인 대상</b>')],
  'intro': {'chip': 'What it is', 'title': '배리어프리 키오스크란',
            'text': '사회적 약자(장애인, 휠체어 사용자, 노약자 등)를 포함한 모든 사용자들의 장벽을 없애고자 점자, 촉각 그래픽, 수어, 음성 안내, 큰글씨 기능 등을 포함한 정보접근성을 높여줄 수 있는 배리어프리 키오스크입니다.',
            'sub': '닷 키오스크를 통해 장벽 없이 다양한 정보에 접근할 수 있는 포용적인 세상으로!'},
  'models_title': '쓰임에 맞는 세 가지 키오스크', 'models_lead': '건물 길안내, 박물관 · 미술관 촉각 전시, 매장 주문 · 결제에 맞춰 만듭니다.',
  'models': [
   {'key': 'wayfinding', 'en': 'Barrier-free kiosk for wayfinding', 'name': '길안내용 배리어프리 키오스크', 'scene': 'guide',
    'desc': '건물의 로비나 입구에 설치하여 건물의 동선을 효과적으로 안내할 수 있으며, 촉각 패드를 통해 촉지도 기능을 대신할 수 있습니다.',
    'features': ['사용자에 맞게 화면 높낮이 조절', '사회적 약자를 위한 음성 안내', '이어폰을 통한 개인 정보습득 보장', '사용자가 원하는 음량조절 가능', '화면터치가 어려운 고객을 위한 스마트 키패드', '저시력자와 고령자를 위한 돋보기 기능', '목적지까지 경로확인이 가능한 디지털 촉지도'],
    'example': '설치 예: 국립현대미술관'},
   {'key': 'museum', 'en': 'Tactile display kiosk for museums', 'name': '촉각 체험 · 전시 배리어프리 키오스크', 'scene': 'museum',
    'desc': '비장애인뿐 아니라 휠체어 관람객, 시각 · 청각 장애인 등 모든 관람객이 각자의 방식으로 전시를 즐길 수 있는 기회를 제공합니다.',
    'features': ['사용자에 맞게 화면 높낮이 조절', '촉각 콘텐츠를 부연설명해주는 음성 안내', '콘텐츠를 선택할 수 있는 스마트 키패드', '이어폰을 통한 독립적인 감상', '사용자가 원하는 음량조절 가능', '미술관, 박물관에서 전시품과 유물을 촉각 콘텐츠로 체험'],
    'example': '설치 예: 전주무형유산원'},
   {'key': 'ordering', 'en': 'Barrier-free kiosk for ordering and payment', 'name': '주문 · 결제용 배리어프리 키오스크', 'scene': 'order',
    'desc': '식당, 매점, 백화점, 상점에서 주문을 받을 때, 음성안내와 점자 등의 기능을 활용하여 더욱 편리하게 주문하실 수 있습니다.',
    'features': ['사용자에 맞게 화면 높낮이 조절', '이어폰을 통한 조용한 주문', '사용자가 원하는 음량조절 가능', '주문 / 결제에 대한 정보를 음성안내', '스마트 키패드를 통한 주문목록 확인 및 선택']},
  ],
  'ills': ['module', 'kiosk'],
  'related': [
   ('닷 모듈 2.0', 'Dot Module 2.0', '키오스크에 넣는 디지털 점자 부품.', 'module.html', 'assets/prd-module.webp'),
   ('Tactile Worlds', 'Tactile Worlds', '촉각 그래픽을 찾고 만들고 나누는 곳.', 'tactileworlds.html', 'assets/pad-life.webp'),
   ('설치 사례', 'Use cases', '전국에 설치된 닷 배리어프리 키오스크.', 'https://www.dotincorp.com/ko/usecase', 'assets/co-demo.webp'),
  ],
  'end_img': 'assets/pad-life.webp',
 },

}
CONTENT = {}


def build(key):
    p = PRODUCTS[key]
    CONTENT[key] = {k: v for k, v in p.items() if k not in ('cell',)}
    secs = [ProductHero(p)]
    if p.get('intro'): secs.append(Intro(p))
    if p.get('models'): secs.append(ModelRows(p))
    if p.get('spec'): secs.append(SpecSheet(p))
    if p.get('benefits'): secs.append(BenefitGrid(p))
    if p.get('uses'): secs.append(UseTiles(p))
    secs.append(Related(p['related']))
    secs.append(CtaBand('pEnd', '차이를 느껴 보고,<br>직접 차이를 만드세요', '구매와 프로젝트 문의 모두 빠르게 답변드리겠습니다. 닷과 함께 다양한 프로젝트를 만들 수 있습니다.', [('구매 문의', 'contact.html?type=purchase'), ('프로젝트 문의', 'contact.html?type=b2b')], p['end_img'], '60% 50%'))
    main = '<main id="main">\n' + '\n\n'.join(secs) + '\n'
    n = H.page(p['file'], p['name'], p['desc'], main)
    # 장면 파일: iso-ill.js(공용) 다음에 이 제품 장면
    path = ROOT + p['file']
    s = open(path, encoding='utf-8').read()
    ills = ''.join(f'<script src="assets/{n}-ill.js?v={ILL_V}"></script>\n' for n in p.get('ills', [key]))
    s = s.replace('<script src="assets/site.js', '<script src="assets/iso-ill.js?v=1208a"></script>\n' + ills + '<script src="assets/site.js', 1)
    open(path, 'w', encoding='utf-8').write(s)
    return n


if __name__ == '__main__':
    for k in PRODUCTS:
        print(k, build(k))
    json.dump(CONTENT, open(ROOT + 'work/product-content.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
