# 제품 상세 공통 틀(<ProductDetail>) — 옛 홈페이지 제품 상세를 우리 틀로 옮긴다(12/09). 첫 제품: 닷 모듈 2.0(module.html)
# 짜임(참고 · 모양과 문장은 우리 것):
#   - Baymard «Product Spec Sheet»(2026-09): 사양은 한 칸 표(이름 왼쪽 · 값 오른쪽) · 묶음 제목 · 중요한 것 먼저 · 단위 붙이기 · 전문 용어 풀이 · 같은 종류 제품은 같은 이름 · 순서.
#   - Apple · Stripe 제품 페이지: 첫 화면 한 문장 + 제품 한 장 + 핵심 숫자 줄 → 사양 → 쓰임 → 관련 제품 → 마무리 띠.
#   - GOV.UK: 읽기 폭 · 쉬운 이름.
# 부품: <ProductHero> · <KeyFacts> · <SpecSheet groups notes> · <CellAnatomy> · <BenefitGrid> · <IsoTile>(iso-ill + 장면 파일) · <RelatedProducts> · <CtaBand>
#   모양 assets/hub.css «제품 상세» 묶음(.pdx-*) · 장면 assets/<제품>-ill.js · 동작 site.js / hub.js 그대로.
# 문장: dotincorp.com/ko/product/<이름> 그대로(띄어쓰기 · 합니다체만 다듬음). 새 문장은 «시안» 표시 → 대표님 확인.
# 생성 뒤: python3 work/sync-all.py
import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ gen_product.py 은퇴(12/17): kiosk · module · nemonic.html 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_hub as H
e, DRAFT, ROOT, CtaBand, SectionHead = H.e, H.DRAFT, H.ROOT, H.CtaBand, H.SectionHead
ILL_V = '1210a'

# Tabler 아이콘(이 생성기에서만 쓰는 것 · path 그대로). 공용 스프라이트(assets/icons.svg)에 없는 것만 여기
TI = {
 'pill': '<path d="M4.5 12.5l8 -8a4.94 4.94 0 0 1 7 7l-8 8a4.94 4.94 0 0 1 -7 -7" /> <path d="M8.5 8.5l7 7" />',
 'book': '<path d="M3 19a9 9 0 0 1 9 0a9 9 0 0 1 9 0" /> <path d="M3 6a9 9 0 0 1 9 0a9 9 0 0 1 9 0" /> <path d="M3 6l0 13" /> <path d="M12 6l0 13" /> <path d="M21 6l0 13" />',
 'file-text': '<path d="M14 3v4a1 1 0 0 0 1 1h4" /> <path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2z" /> <path d="M9 9l1 0" /> <path d="M9 13l6 0" /> <path d="M9 17l6 0" />',
 'sign-right': '<path d="M8 21h4" /> <path d="M10 21v-10" /> <path d="M10 6v-3" /> <path d="M6 6h10l2 2.5l-2 2.5h-10z" />',
 'braille': '<path d="M15 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z" /> <path d="M7 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z" /> <path d="M7 19a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z" /> <path d="M16 12h.01" /> <path d="M8 12h.01" /> <path d="M16 19h.01" />',
 'grid-dots': '<path d="M5 5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M12 5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M19 5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M5 12m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M12 12m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M19 12m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M5 19m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M12 19m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M19 19m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" />',
 'hand-love-you': '<path d="M11 11.5v-1a1.5 1.5 0 0 1 3 0v1.5" /> <path d="M17 12v-6.5a1.5 1.5 0 0 1 3 0v10.5a6 6 0 0 1 -6 6h-2h.208a6 6 0 0 1 -5.012 -2.7a69.74 69.74 0 0 1 -.196 -.3c-.312 -.479 -1.407 -2.388 -3.286 -5.728a1.5 1.5 0 0 1 .536 -2.022a1.867 1.867 0 0 1 2.28 .28l1.47 1.47" /> <path d="M14 10.5a1.5 1.5 0 0 1 3 0v1.5" /> <path d="M8 13v-8.5a1.5 1.5 0 0 1 3 0v7.5" />',
 'volume': '<path d="M15 8a5 5 0 0 1 0 8" /> <path d="M17.7 5a9 9 0 0 1 0 14" /> <path d="M6 15h-2a1 1 0 0 1 -1 -1v-4a1 1 0 0 1 1 -1h2l3.5 -4.5a.8 .8 0 0 1 1.5 .5v14a.8 .8 0 0 1 -1.5 .5l-3.5 -4.5" />',
 'text-size': '<path d="M3 7v-2h13v2" /> <path d="M10 5v14" /> <path d="M12 19h-4" /> <path d="M15 13v-1h6v1" /> <path d="M18 12v7" /> <path d="M17 19h2" />',
 'wheelchair': '<path d="M8 16m-5 0a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /> <path d="M19 19m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /> <path d="M19 17a3 3 0 0 0 -3 -3h-3.4" /> <path d="M3 3h1a2 2 0 0 1 2 2v6" /> <path d="M6 8h11" /> <path d="M15 8v6" />',
 'old': '<path d="M11 21l-1 -4l-2 -3v-6" /> <path d="M5 14l-1 -3l4 -3l3 2l3 .5" /> <path d="M8 4m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /> <path d="M7 17l-2 4" /> <path d="M16 21v-8.5a1.5 1.5 0 0 1 3 0v.5" />',
 'eye-off': '<path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /> <path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /> <path d="M3 3l18 18" />',
 'code': '<path d="M7 8l-4 4l4 4" /> <path d="M17 8l4 4l-4 4" /> <path d="M14 4l-4 16" />',
 'map-pin': '<path d="M9 11a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /> <path d="M17.657 16.657l-4.243 4.243a2 2 0 0 1 -2.827 0l-4.244 -4.243a8 8 0 1 1 11.314 0z" />',
 'users-group': '<path d="M10 13a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /> <path d="M8 21v-1a2 2 0 0 1 2 -2h4a2 2 0 0 1 2 2v1" /> <path d="M15 5a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /> <path d="M17 10h2a2 2 0 0 1 2 2v1" /> <path d="M5 5a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /> <path d="M3 13v-1a2 2 0 0 1 2 -2h2" />',
}


def ti(n, w=24):
    return f'<svg aria-hidden="true" class="ti" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{TI[n]}</svg>'


def ProductHero(p):                                                     # <ProductHero> — 왼쪽 이름 · 한 문장 · 버튼 · 핵심 숫자 / 오른쪽 제품 한 장
    facts = ''.join(f'<div><dt>{e(k)}</dt><dd>{v}</dd></div>' for k, v in p['facts'])
    return f'''  <section class="pdx-hero" aria-labelledby="pTitle">
    <div class="rail pdx-hero-in">
      <div class="pdx-copy">
        <span class="chip-o">{p['en']}</span>
        <h1 id="pTitle" data-words>{p['name']}</h1>
        <p class="lead">{p['lead']}</p>
        <p>{p['sub']}</p>
        <div class="actions"><a class="btn btn-ink" href="contact.html?type={p.get('cta', ('구매 문의', 'purchase'))[1]}">{p.get('cta', ('구매 문의', 'purchase'))[0]}</a><a class="obtn" href="{p.get('jump', ('사양 보기', '#spec'))[1]}">{p.get('jump', ('사양 보기', '#spec'))[0]} <svg aria-hidden="true" class="ti" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-{'down' if p.get('jump', ('', '#'))[1].startswith('#') else 'right'}"/></svg></a></div>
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


def Intro(p):                                                          # <Statement> — «무엇인가»(Twelve Labs 식: 짧은 선언 한 줄 크게 + 설명 작게 + 오른쪽 근거 목록)
    i = p['intro']
    if not i.get('access'):
        return f'''  <section class="rail pdx-intro" aria-labelledby="introTitle">
    <span class="chip-o">{i['chip']}</span>
    <h2 id="introTitle" class="sr">{i['title']}</h2>
    <p class="big">{i['text']}</p>
    <p class="sub">{i['sub']}</p>
  </section>'''
    acc = ''.join(f'<li><span class="n">{n:02d}</span><span class="ic">{ti(ic, 26)}</span><b>{k}</b><span class="en">{en}</span></li>' for n, (ic, k, en) in enumerate(i['access'], 1))
    who = ''.join(f'<li>{ti(ic, 18)}{k}</li>' for ic, k in i.get('who', []))
    return f'''  <section class="rail pdx-intro is-split" aria-labelledby="introTitle">
    <div class="pdx-intro-in">
      <div class="st">
        <span class="chip-o">{i['chip']}</span>
        <h2 id="introTitle" class="head" data-words>{i['head']}</h2>
        <p class="body">{i['text']}</p>
        {f'<ul class="who" aria-label="함께 쓰는 사람">{who}</ul>' if who else ''}
      </div>
      <div class="acc-box">
        <p class="acc-k">{i['acc_title']}</p>
        <ol class="acc">{acc}</ol>
      </div>
    </div>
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


def StatFeature(p):                                                    # <StatFeature> — 큰 숫자 하나(전 → 후) + 장면 + 요점 셋 (Twelve Labs 식 숫자 강조 · Figure 식 큰 장면)
    f = p['stat']
    pts = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in f['points'])
    return f'''  <section class="rail pdx-stat" id="{f['id']}" aria-labelledby="statTitle">
{SectionHead(f['chip'], 'statTitle', f['title'], f['lead'], sweep='once')}
    <div class="pdx-stat-in">
      <div class="ill" data-ill="{f['scene']}"></div>
      <div class="num">
        <p class="k">{f['k']}</p>
        <p class="big" aria-label="{e(f['aria'])}"><span class="from">{f['from']}</span><svg aria-hidden="true" class="ti" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 18l6 -6"/><path d="M13 6l6 6"/></svg><span class="to">{f['to']}</span></p>
        <p class="cap">{f['cap']}</p>
        <ul class="pts">{pts}</ul>
      </div>
    </div>
  </section>'''


def PartnerPair(p):                                                    # <PartnerPair> — 함께 만든 두 회사 + 기술 한 문단
    t = p['tech']
    cards = ''.join(f'<li><span class="k">{k}</span><h3>{n}</h3><p>{d}</p></li>' for n, k, d in t['partners'])
    return f'''  <section class="rail pdx-tech" aria-labelledby="techTitle">
{SectionHead(t['chip'], 'techTitle', t['title'], t['lead'], sweep='once')}
    <div class="pdx-tech-in">
      <ul class="pair">{cards}</ul>
      <p class="note">{t['note']}</p>
    </div>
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


def BenefitGrid(p):                                                    # <BenefitGrid> — 번호 · 제목 · 요점 · 설명 (ben_head 로 제목 바꿈 · 6개면 3열)
    lis = []
    chip, title = p.get('ben_head', ('Benefits', '기대 효과'))
    for i, (t, pts, d) in enumerate(p['benefits'], 1):
        ul = ('<ul>' + ''.join(f'<li>{x}</li>' for x in pts) + '</ul>') if pts else ''
        lis.append(f'<li class="up"><span class="no">{i:02d}</span><h3>{t}</h3>{ul}<p>{d}</p></li>')
    return f'''  <section class="rail pdx-ben" id="{p.get('ben_id', 'benefits')}" aria-labelledby="benTitle">
{SectionHead(chip, 'benTitle', title, p['ben_lead'], sweep='once')}
    <ol class="pdx-ben-list{' c3' if len(p['benefits']) % 3 == 0 else ''}">{''.join(lis)}</ol>
  </section>'''


def UseTiles(p):                                                       # <IsoTile> 목록 — 장면 파일 assets/<제품>-ill.js
    tiles = '\n'.join(f'      <li class="up"><div class="ill" data-ill="{k}"></div><span class="k">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (k, t, d) in enumerate(p['uses']))
    return f'''  <section class="rail pdx-use" aria-labelledby="useTitle">
{SectionHead(p.get('use_chip', f'Use cases · {len(p["uses"])}'), 'useTitle', p.get('use_title', '활용 사례'), p['use_lead'], sweep='once')}
    <ul class="ill-list">
{tiles}
    </ul>
  </section>'''


def Related(items):                                                    # <RelatedProducts>
    def ph(img):                                                       # 사진이 없는 곳은 빌린 사진 대신 아이콘 판(12/09 · 같은 사진 되풀이 줄이기)
        if img.startswith('icon:'):
            return f'<span class="ph ic">{ti(img[5:], 44)}</span>'
        if '.svg' in img:                                       # 제품 선화(work/iso/*) — 사진과 섞어 쓴다
            return f'<span class="ph ill"><img src="{img}" alt="" loading="lazy"></span>'
        return f'<span class="ph"><img src="{img}" alt="" loading="lazy"></span>'
    lis = ''.join(f'<li><a href="{h}"{H.link_attrs(h)}>{ph(img)}<span class="k">{k}</span><b>{t}</b><span class="d">{d if d.endswith('다.') else d.rstrip('.')}</span><span class="go">{H.go("자세히", h)}</span></a></li>' for t, k, d, h, img in items)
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
  'spec_lead': '키오스크와 ATM에 넣기 위한 크기와 연결 방식입니다. 길이 단위는 mm입니다.',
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
   ('닷 셀', 'Dot Cell', '세계에서 가장 작고 가벼운 촉각 액추에이터.', 'dotcell.html', 'assets/dotcell-iso.svg?v=1209b'),
   ('배리어프리 키오스크', 'Barrier-free Kiosk', '점자로 읽는 무인 안내 단말기.', 'kiosk.html', 'assets/kiosk-iso.svg'),
   ('개발자 허브', 'Developers', '연결 방식과 데이터 형식 안내.', 'developers.html', 'assets/dev-iso.svg?v=1209b'),
  ],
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
            'head': '닷 키오스크를 통해 장벽 없이 다양한 정보에 접근할 수 있는 포용적인 세상으로',
            'text': '사회적 약자(장애인, 휠체어 사용자, 노약자 등)⁠를 포함한 모든 사용자들의 장벽을 없애고자 점자, 촉각 그래픽, 수어, 음성 안내, 큰글씨 기능 등을 포함한 정보접근성을 높여줄 수 있는 배리어프리 키오스크입니다.',
            'acc_title': '정보 접근 5가지',
            'access': [('braille', '점자', 'Braille'), ('grid-dots', '촉각 그래픽', 'Tactile graphics'), ('hand-love-you', '수어', 'Sign language'), ('volume', '음성 안내', 'Voice guide'), ('text-size', '큰 글씨', 'Large text')],
            'who': [('users-group', '장애인'), ('wheelchair', '휠체어 사용자'), ('old', '노약자')]},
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
   ('닷 모듈 2.0', 'Dot Module 2.0', '키오스크에 넣는 디지털 점자 부품.', 'module.html', 'assets/module-iso.svg'),
   ('Tactile Worlds', 'Tactile Worlds', '촉각 그래픽을 찾고 만들고 나누는 곳.', 'tactileworlds.html', 'assets/tw-iso.svg?v=1209b'),
   ('설치 사례', 'Use cases', '전국에 설치된 닷 배리어프리 키오스크.', 'usecase.html#barrier-free', 'assets/usecase-iso.svg?v=1209b'),
  ],
 },


 'nemonic': {
  'file': 'nemonic.html', 'name': '네모닉 닷', 'en': 'Nemonic Dot', 'old': 'https://www.dotincorp.com/ko/product/nemonic-dot',
  'desc': '음성으로 말하면 AI가 점자로 바꿔, 휴대용으로 라벨을 간편하게 출력하는 점자 프린터 네모닉 닷. 약국 · 길안내 · 학교에서 바로 쓰는 점자 라벨.',
  'lead': '음성으로 말하면 AI가 점자로 바꿔, 휴대용으로 라벨을 간편하게 출력하는 점자 프린터',
  'sub': '누구나 지금 바로 전문적인 촉각 라벨을 만들 수 있습니다. 복잡한 점자 지식 없이도 쉽고 빠르게 출력해 보세요.',
  'img': 'assets/prd-nemonic.webp', 'img_alt': '네모닉 닷. 흰 정육면체 모양 프린터의 윗면 버튼을 손가락으로 누르자, 옆 출구로 점자가 찍힌 라벨이 나옵니다.',
  'cta': ('시연 신청', 'demo'), 'jump': ('기능 보기', '#features'),
  'facts': [('점자', '<b>6 · 8</b><small>점</small>'), ('크기', '<b>4.5</b><small>인치</small>'), ('카트리지당', '<b>3</b><small>m</small>'), ('수상', '<b class="t">CES 2026 Best of Innovation</b>')],
  'intro': {'chip': 'Why it matters', 'title': '네모닉 닷이 필요한 이유',
            'head': '네모닉 닷은 음성으로 말하면 점자 라벨을 바로 만들어 주는 세계 최초의 음성 점자 라벨 제작기입니다.',
            'acc_title': '점자가 빠지기 쉬운 정보',
            'access': [('pill', '맞춤 처방전', 'Prescriptions'), ('book', '수업 자료', 'Class materials'), ('file-text', '업무 자료', 'Work documents'), ('sign-right', '임시 표지판', 'Temporary signs')],
            'text': '전 세계 약 2.2억 명의 시각장애인에게 맞춤 처방전, 수업 · 업무 자료, 임시 표지판처럼 가장 필요한 정보에는 대부분 점자가 없습니다. 네모닉 닷은 직원과 사용자 누구나 쉽고 빠르게 라벨을 만들어, 더 안전하고 당당하게 길을 찾고 구분하게 합니다.'},
  'stat': {'id': 'pharmacy', 'chip': 'Healthcare &amp; Pharmacy', 'title': '더 안전한 복약, 내가 확인하는 복용 정보', 'scene': 'pharmacy',
           'lead': '모든 환자는 약을 제대로 이해할 권리가 있습니다. 시각장애가 있는 환자에게는 개인별 복용량 안내가 빠지기 쉬워, 더 확실한 안내가 필요합니다.',
           'k': '약물 오류율', 'from': '46%', 'to': '5%', 'aria': '약물 오류율 46%에서 5%로',
           'cap': '연구 결과, 점자 라벨링은 약물 오류를 46%에서 5%로 낮출 수 있는 것으로 나타났습니다.',
           'points': [('현장에서 바로 쓰는 라벨링', '전문 지식 없이도 필요한 정보는 빠르게. 복잡한 절차 없이 투약 정보부터 챙깁니다.'),
                      ('더 안전한 개인정보 보호', '민감한 의료 안내를 다른 사람의 도움 없이 직접 확인합니다.')]},
  'uses_first': True, 'use_chip': 'Spaces · 3', 'use_title': '포용이 곧 자립으로 이어지는 공간',
  'use_lead': '약국에서 강의실, 회의장까지 누구나 쉽게 찾을 수 있도록 점자 라벨을 붙입니다.',
  'uses': [
   ('counter', '약국 카운터', '복용량 · 빈도 · 경고 문구를 몇 초 만에 바로 인쇄합니다.'),
   ('wayfinding', '길안내와 공간 탐색', '관람객이 오가는 곳에는 표준 접착 테이프와 내구성 높은 금속 테이프 중 목적에 맞게 고릅니다.'),
   ('school', '학교 · 교육기관', '교실 장비, 도서관 서가, 개인 소지품까지 한 번에 깔끔하게 라벨을 붙입니다.'),
  ],
  'ben_head': ('Key features', '당신이 느낄 수 있는 혁신'), 'ben_id': 'features',
  'ben_lead': '최첨단 AI와 직관적인 디자인, 촉각 기술을 누구나 어디서나 쓸 수 있는 기기 하나에 담았습니다.',
  'benefits': [
   ('음성 → 점자 변환', [], 'iOS · Android 앱에서 라벨을 말하거나 입력하면, AI가 6점 또는 8점 점자 표준으로 바꿉니다.'),
   ('손쉬운 연동', [], '기업 사용자를 위한 오픈 SDK로 기존 시스템과 업무에 쉽게 붙입니다.'),
   ('휴대성 · 무선', [], '배터리나 전원으로 쓰고 블루투스로 연결합니다. 4.5인치 크기라 주머니에도, 약국 카운터에도 자리를 차지하지 않습니다.'),
   ('다양한 소재 인쇄', [], '실내외에 맞게 고품질 플라스틱이나 내구성 있는 금속 테이프에 인쇄합니다. 여러 색도 고를 수 있습니다.'),
   ('교체형 카트리지', [], '카트리지를 쉽게 갈아 끼웁니다. 카트리지 하나로 최대 3 m(10피트)까지 인쇄합니다.'),
   ('글로벌 표준', [], '여러 언어와 지역별 점자 규칙을 지원해, 각 지역의 규정을 지킵니다.'),
  ],
  'tech': {'chip': 'The Technology', 'title': '탁월한 협업', 'lead': 'Mangoslab 과 닷의 전략적 파트너십으로 2026년 수상 경력의 네모닉 닷을 만들었습니다.',
           'partners': [('Mangoslab', '라벨 소프트웨어 · 하드웨어', '직관적인 라벨 제작 소프트웨어와 하드웨어의 선구자로, 사용자 친화적인 디자인과 앱 연동을 맡습니다.'),
                        ('Dot Inc.', '촉각 디스플레이 기술', '촉각 디스플레이 기술의 세계적 리더로, 시각장애인을 위한 넓은 글로벌 유통 파트너 네트워크를 갖추고 있습니다.')],
           'note': '기존 점자 라벨 프린터와 달리 네모닉 닷의 엠보싱 방식은 점자의 촉각 표준을 충족합니다. 읽기 쉽고, 까다로운 환경에서도 오래갑니다.'},
  'ills': ['nemonic'],
  'related': [
   ('닷 셀', 'Dot Cell', '세계에서 가장 작고 가벼운 촉각 액추에이터.', 'dotcell.html', 'assets/dotcell-iso.svg?v=1209b'),
   ('닷 모듈 2.0', 'Dot Module 2.0', '키오스크에 넣는 디지털 점자 부품.', 'module.html', 'assets/module-iso.svg'),
   ('배리어프리 키오스크', 'Barrier-free Kiosk', '점자로 읽는 무인 안내 단말기.', 'kiosk.html', 'assets/kiosk-iso.svg'),
  ],
 },
}
CONTENT = {}


def build(key):
    p = PRODUCTS[key]
    CONTENT[key] = {k: v for k, v in p.items() if k not in ('cell',)}
    secs = [ProductHero(p)]
    if p.get('intro'): secs.append(Intro(p))
    if p.get('models'): secs.append(ModelRows(p))
    if p.get('stat'): secs.append(StatFeature(p))
    if p.get('uses') and p.get('uses_first'): secs.append(UseTiles(p))   # 쓰임이 이야기의 앞에 오는 제품(네모닉 닷)
    if p.get('spec'): secs.append(SpecSheet(p))
    if p.get('benefits'): secs.append(BenefitGrid(p))
    if p.get('uses') and not p.get('uses_first'): secs.append(UseTiles(p))
    if p.get('tech'): secs.append(PartnerPair(p))
    secs.append(Related(p['related']))
    secs.append(CtaBand('pEnd', '차이를 느껴 보고, 직접 차이를 만드세요', '구매와 프로젝트 문의 모두 빠르게 답변드리겠습니다. 닷과 함께 다양한 프로젝트를 만들 수 있습니다.', [('구매 문의', 'contact.html?type=purchase'), ('프로젝트 문의', 'contact.html?type=b2b')], p.get('end_img'), '60% 50%'))
    main = '<main id="main">\n' + '\n\n'.join(secs) + '\n'
    n = H.page(p['file'], p['name'], p['desc'], main)
    # 장면 파일: iso-ill.js(공용) 다음에 이 제품 장면
    path = ROOT + p['file']
    s = open(path, encoding='utf-8').read()
    ills = ''.join(f'<script src="assets/{n}-ill.js?v={ILL_V}"></script>\n' for n in p.get('ills', [key]))
    s = s.replace('<script src="assets/site.js', '<script src="assets/iso-ill.js?v=1209e"></script>\n' + ills + '<script src="assets/site.js', 1)
    open(path, 'w', encoding='utf-8').write(s)
    return n


if __name__ == '__main__':
    for k in PRODUCTS:
        print(k, build(k))
    json.dump(CONTENT, open(ROOT + 'work/product-content.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
