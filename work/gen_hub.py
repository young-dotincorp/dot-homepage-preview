# 지원·회사 허브 네 페이지 만들기 — contact · careers · guides · developers (12/08)
# 참고(구성만, 디자인·문장은 우리 것): TwelveLabs contact · careers · guides · developer-hub · marengo, Figure, Zapier.
# 머리·메뉴·바닥·공통 <style> 은 dotpadx.html 그대로, 이 네 페이지 부품은 assets/hub.css · assets/hub.js 한 벌.
# React 때: 아래 함수 하나 = 컴포넌트 하나(이름은 주석 <> ), 내용은 work/hub-content.json 으로 빼 둠 → content/*.json → CMS.
# 문장: 연락처·비전·연혁·제품 문장은 dotincorp.com 그대로. 그 밖의 새 문장, 채용 공고·복지·과정은 «시안» — 대표님 확인 전.
import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ gen_hub.py 은퇴(12/17): careers · contact · developers · guides.html 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
from genlib import put_css
import re, html, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
OLD = 'https://www.dotincorp.com/ko/'
TW = 'https://tactileworlds.com'
V_CSS, V_JS = '1215e', '1210a'

src = open(ROOT + 'dotpadx.html', encoding='utf-8').read()
BASE_HEAD = src[:src.index('<main')]
FOOT = src[src.index('</main>'):]
FOOT = FOOT[:FOOT.index('<script src="assets/site.js')]
MEGA_V = re.search(r'mega\.js\?v=([0-9a-z]+)', src).group(1)
FOOT += f'<script src="assets/site.js?v=1215e" defer></script>\n<script src="assets/footer.js?v=1208a" defer></script>\n<script src="assets/mega.js?v={MEGA_V}" defer></script>\n<script src="assets/count-up.js?v=1210a" defer></script>\n<script src="assets/hub.js?v={V_JS}" defer></script>\n</body>\n</html>\n'

def head(title, desc):
    h = re.sub(r'<title>.*?</title>', f'<title>{title} · Dot Inc. (시안)</title>', BASE_HEAD)
    h = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{html.escape(desc)}"', h)
    return h.replace('</head>', f'<link rel="stylesheet" href="assets/hub.css?v={V_CSS}">\n</head>', 1)

e = html.escape
def ti(paths, size=20, cls='ti'):
    return (f'<svg aria-hidden="true" class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{p}"/>' for p in paths) + '</svg>')
IC = {
 'arr': ['M5 12l14 0', 'M13 18l6 -6', 'M13 6l6 6'], 'ext': ['M17 7l-10 10', 'M8 7l9 0l0 9'], 'down': ['M12 5l0 14', 'M18 13l-6 6', 'M6 13l6 6'],
 'copy': ['M7 9.667a2.667 2.667 0 0 1 2.667 -2.667h8.666a2.667 2.667 0 0 1 2.667 2.667v8.666a2.667 2.667 0 0 1 -2.667 2.667h-8.666a2.667 2.667 0 0 1 -2.667 -2.667z', 'M4.012 16.737a2.005 2.005 0 0 1 -1.012 -1.737v-10c0 -1.1 .9 -2 2 -2h10c.75 0 1.158 .385 1.5 1'],
 'send': ['M10 14l11 -11', 'M21 3l-6.5 18a.55 .55 0 0 1 -1 0l-3.5 -7l-7 -3.5a.55 .55 0 0 1 0 -1l18 -6.5'],
 'pause': ['M6 6a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z', 'M14 6a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z'],
 'plus': ['M12 5l0 14', 'M5 12l14 0'],
 'clip': ['M15 7l-6.5 6.5a1.5 1.5 0 0 0 3 3l6.5 -6.5a3 3 0 0 0 -6 -6l-6.5 6.5a4.5 4.5 0 0 0 9 9l6.5 -6.5'],
 'users': ['M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0', 'M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2', 'M16 3.13a4 4 0 0 1 0 7.75', 'M21 21v-2a4 4 0 0 0 -3 -3.85'],
 'target': ['M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0', 'M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0', 'M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0'],
 'heart': ['M19.5 12.572l-7.5 7.428l-7.5 -7.428a5 5 0 1 1 7.5 -6.566a5 5 0 1 1 7.5 6.572'],
 'bulb': ['M3 12h1m8 -9v1m8 8h1m-15.4 -6.4l.7 .7m12.1 -.7l-.7 .7', 'M9 16a5 5 0 1 1 6 0a3.5 3.5 0 0 0 -1 3a2 2 0 0 1 -4 0a3.5 3.5 0 0 0 -1 -3', 'M9.7 17l4.6 0'],
 'book': ['M3 19a9 9 0 0 1 9 0a9 9 0 0 1 9 0', 'M3 6a9 9 0 0 1 9 0a9 9 0 0 1 9 0', 'M3 6l0 13', 'M12 6l0 13', 'M21 6l0 13'],
 'laptop': ['M3 19l18 0', 'M5 7a1 1 0 0 1 1 -1h12a1 1 0 0 1 1 1v8a1 1 0 0 1 -1 1h-12a1 1 0 0 1 -1 -1z'],
 'clock': ['M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0', 'M12 7v5l3 3'],
 'file': ['M14 3v4a1 1 0 0 0 1 1h4', 'M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2z', 'M9 9l1 0', 'M9 13l6 0', 'M9 17l6 0'],
 'bt': ['M7 8l10 8l-5 4l0 -16l5 4l-10 8'],
 'usb': ['M10 19a2 2 0 1 0 4 0a2 2 0 1 0 -4 0', 'M12 17v-11.5', 'M7 10v3l5 3', 'M12 14.5l5 -2v-2.5', 'M16 10h2v-2h-2z', 'M6 9a1 1 0 1 0 2 0a1 1 0 1 0 -2 0', 'M10 5.5h4l-2 -2.5z'],
 'desktop': ['M3 5a1 1 0 0 1 1 -1h16a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-16a1 1 0 0 1 -1 -1v-10z', 'M7 20h10', 'M9 16v4', 'M15 16v4'],
}
def I(k, size=20): return ti(IC[k], size)
ARR, EXT = I('arr'), I('ext')
def isext(h): return h.startswith('http') or h.startswith('mailto:') or h.startswith('tel:')
def link_attrs(h): return ' target="_blank" rel="noopener"' if h.startswith('http') else ''
def go(label, h):
    return f'{label} {EXT}<span class="sr">(새 창)</span>' if h.startswith('http') else f'{label} {ARR}'

DRAFT = '<span class="draft">시안 · 내용 확인 중</span>'

# ---------- 공용 부품 ----------
def SectionHead(chip, hid, title, lead='', sweep=False, extra=''):   # <SectionHead>
    # sweep='once' = 나타날 때 빛 띠 한 번(한 페이지에 여러 구역 제목이 함께 쓸 때) · True = 계속(페이지에 한 곳)
    cls = ' class="fx-sweep fx-once"' if sweep == 'once' else (' class="fx-sweep"' if sweep else '')
    lead_html = f'<p class="lined">{lead}</p>' if lead else ''
    return f'''    <div class="split">
      <div><span class="chip-o">{chip}</span><h2 id="{hid}"{cls} data-words>{title}</h2>{extra}</div>
      {lead_html}
    </div>'''

def EndPins(word='dot'):                                             # <EndPins> — 사진이 없는 마무리 띠 바탕: 핀 격자 + 주황으로 올라온 점자(⠙⠕⠞ dot)
    BR = {'d': (1, 4, 5), 'o': (1, 3, 5), 't': (2, 3, 4, 5)}
    s, ox, oy, dots = 24, 46, 9, []
    for i, ch in enumerate(word):
        for n in BR[ch]:
            col, row = (0 if n <= 3 else 1), (n - 1) % 3
            dots.append(f'<circle cx="{(ox + i * 3 + col) * s + 12}" cy="{(oy + row) * s + 12}" r="6"/>')
    return ('<svg class="end-bg end-pins" viewBox="0 0 1600 680" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<defs><pattern id="endPin" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="2.2" fill="#fff" fill-opacity=".14"/></pattern></defs>'
            f'<rect width="1600" height="680" fill="url(#endPin)"/><g fill="#ff4f00">{"".join(dots)}</g></svg>')


def CtaBand(hid, title, lead, buttons, img, pos='70% 50%'):         # <CtaBand> — img=None 이면 사진 대신 핀 격자(EndPins). 같은 사진을 여러 쪽에 되풀이하지 않기 위해(12/09)
    bs = ''.join(f'<a class="btn {"btn-light" if i == 0 else "btn-ghost"}" href="{h}"{link_attrs(h)}>{e(t)}{"<span class=sr>(새 창)</span>" if h.startswith("http") else ""}</a>' for i, (t, h) in enumerate(buttons))
    bg = EndPins() if img is None else f'<img class="end-bg" src="{img}" alt="" aria-hidden="true" loading="lazy" width="1920" height="1080" style="object-position:{pos}">'
    return f'''  <section class="sol-end hub-end" aria-labelledby="{hid}">
    <div class="end media{' pins' if img is None else ''}">
      <div class="copy">
        <h2 id="{hid}">{title}</h2>
        <p>{lead}</p>
        <div class="actions">{bs}</div>
        <span class="contact">TEL 02-864-1113 · info@dotincorp.com</span>
      </div>
      {bg}
      <div class="end-blur" aria-hidden="true"></div>
      <div class="end-shade" aria-hidden="true"></div>
    </div>
  </section>'''

def QLinks(hid, title, items):                                       # <QuickLinkPanel>
    lis = ''.join(f'<li><a href="{h}"{link_attrs(h)}>{go(t, h)}</a></li>' for t, h in items)
    return f'''  <div class="rail hub-ql">
    <nav class="qlinks" aria-labelledby="{hid}"><h2 id="{hid}">{title}</h2><ul>{lis}</ul></nav>
  </div>'''

def Faq(items, pfx):                                                  # <Faq>
    out = []
    for i, (q, a) in enumerate(items, 1):
        out.append(f'<div class="fq"><h3><button type="button" aria-expanded="false" aria-controls="{pfx}a{i}" id="{pfx}b{i}">{e(q)}<span class="pm" aria-hidden="true">{I("plus")}</span></button></h3>'
                   f'<div class="fa" id="{pfx}a{i}" role="region" aria-labelledby="{pfx}b{i}" hidden><p>{a}</p></div></div>')
    return '<div class="faq" data-faq>' + ''.join(out) + '</div>'

HUB_CSS_PAGE = '''
/* 허브 네 페이지 공통 — 마무리 띠 높이는 메인 기준(680 · 560), 바로가기 판 간격 */
.hub-end{padding-top:0;padding-bottom:0}
.hub-end .end .copy{min-height:680px;max-width:min(820px,58vw);justify-content:center;padding-top:clamp(80px,11vh,120px);padding-bottom:clamp(80px,11vh,120px)}
.hub-end .end h2{font-size:clamp(40px,4.6vw,76px)}
.hub-end .end p{max-width:46ch}
.hub-end .end .end-shade{background:linear-gradient(90deg,rgba(11,13,14,.94) 0%,rgba(11,13,14,.78) 38%,rgba(11,13,14,.25) 72%,rgba(11,13,14,.1) 100%)}
.hub-ql{padding:0 var(--g) clamp(72px,11vh,128px)}
.k-top{padding-bottom:clamp(56px,9vh,104px)}
.k-top .ticker{padding-block:clamp(8px,2vh,24px) 0}
@media (max-width:860px){.hub-end .end .copy{min-height:560px;max-width:none;padding-top:72px;padding-bottom:72px}.hub-end .end .end-shade{background:linear-gradient(180deg,rgba(11,13,14,.55) 0%,rgba(11,13,14,.9) 60%)}}
'''
def page(name, title, desc, main):
    h = put_css(head(title, desc), HUB_CSS_PAGE)
    out = h + main + '\n' + FOOT
    open(ROOT + name, 'w', encoding='utf-8').write(out)
    return len(out)

CONTENT = {}

# ======================================================================
# 1. 문의하기 contact.html — 어두운 추상 핀 배경(<DotField>) + 흰 판 양식(<ContactForm>)
# ======================================================================
TYPES = [('purchase', '구매 · 견적'), ('demo', '시연 요청'), ('b2b', '기업 · 공공 도입'), ('dev', '개발 · 제휴'), ('press', '언론 · IR'), ('etc', '기타')]
PRODS = ['닷 패드 X', '닷 패드', '닷 셀', '닷 모듈 2.0', '네모닉 닷', '배리어프리 키오스크', 'Tactile Worlds', '베로니카']
REGIONS = ['대한민국', '미국 · 캐나다', '유럽', '일본', '중국', '그 밖의 지역']
CWAYS = [('Tel', '02-864-1113', 'tel:+8228641113'), ('Email', 'info@dotincorp.com', 'mailto:info@dotincorp.com'), ('Fax', '02-864-1989', '')]
CFAQ = [
 ('제품을 직접 써 볼 수 있나요?', '문의 유형에서 시연 요청을 골라 주세요. 일정과 장소를 맞춰 안내해 드립니다.'),
 ('닷 패드 외 다른 제품도 이 양식으로 문의하나요?', '네. 모든 제품을 이 양식으로 문의할 수 있습니다. 메일로 보내시려면 info@dotincorp.com으로 보내 주세요.'),
 ('개발이나 SDK 협력은 어디로 문의하나요?', '문의 유형에서 개발 · 제휴를 골라 주세요. <a href="developers.html">개발자 허브</a>에서 연결 방법을 먼저 살펴볼 수 있습니다.'),
 ('쓰고 있는 제품의 사용법이 궁금합니다.', '<a href="guides.html">가이드와 자료</a>에서 사용 안내를 먼저 확인해 주세요. 해결되지 않으면 기타 유형으로 문의해 주세요.'),
]
CONTENT['contact'] = {'types': TYPES, 'products': PRODS, 'regions': REGIONS, 'ways': CWAYS, 'faq': CFAQ}

def ContactForm():                                                     # <ContactForm>
    types = ''.join(f'<label><input type="radio" name="type" value="{v}" required data-name="문의 유형"{" id=fType0" if i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate(TYPES))
    prods = ''.join(f'<label class="ck"><input type="checkbox" name="product" value="{e(p)}"><span>{e(p)}</span></label>' for p in PRODS)
    regs = ''.join(f'<option>{r}</option>' for r in REGIONS)
    R = '<span class="req" aria-hidden="true">*</span>'
    return f'''      <form class="cform" novalidate aria-labelledby="formTitle" data-q="type" data-done="입력하신 내용을 확인했습니다. 지금은 시안 페이지라 실제로 보내지지 않습니다. 정식 페이지에서는 담당자에게 바로 전달됩니다.">
        <div style="display:flex;justify-content:space-between;gap:12px;align-items:center;flex-wrap:wrap"><h2 id="formTitle">문의 내용을 알려 주세요</h2>{'<span class="draft">시안 · 실제로 보내지지 않습니다</span>'}</div>
        <p class="req-note"><span aria-hidden="true">*</span> 표시는 꼭 써야 하는 항목입니다.</p>
        <div class="esum" tabindex="-1" hidden><h3></h3><ul></ul></div>
        <fieldset id="fType" data-field><legend>문의 유형{R}</legend><div class="types">{types}</div><span class="err" aria-live="polite"></span></fieldset>
        <div class="row2">
          <div data-field><label class="lb" for="fName">이름{R}</label><input id="fName" name="name" type="text" required autocomplete="name" data-name="이름" aria-describedby="eName"><span class="err" id="eName"></span></div>
          <div data-field><label class="lb" for="fOrg">회사 · 기관</label><input id="fOrg" name="org" type="text" autocomplete="organization"></div>
        </div>
        <div class="row2">
          <div data-field><label class="lb" for="fEmail">이메일{R}</label><input id="fEmail" name="email" type="email" required autocomplete="email" data-name="이메일" aria-describedby="eEmail"><span class="err" id="eEmail"></span></div>
          <div data-field><label class="lb" for="fTel">연락처</label><input id="fTel" name="tel" type="tel" autocomplete="tel" inputmode="tel"></div>
        </div>
        <div data-field><label class="lb" for="fRegion">국가 · 지역</label><select id="fRegion" name="region" class="csel" autocomplete="country-name">{regs}</select></div>
        <fieldset data-field><legend>관심 제품 · 서비스</legend><div class="prods">{prods}</div></fieldset>
        <div data-field><label class="lb" for="fMsg">문의 내용{R}</label><textarea id="fMsg" name="message" required minlength="10" maxlength="2000" data-name="문의 내용" aria-describedby="eMsg fMsgHint"></textarea><span class="hint" id="fMsgHint"><span>쓰실 곳, 수량, 일정처럼 알려 주시면 더 빨리 답변드릴 수 있습니다.</span><span data-count aria-hidden="true"></span></span><span class="err" id="eMsg"></span></div>
        <div class="agree" data-field><label class="ck"><input id="fAgree" name="agree" type="checkbox" required data-name="개인정보 수집 · 이용" aria-describedby="eAgree fAgreeD"><span>개인정보 수집 · 이용에 동의합니다. (필수)</span></label>
          <p id="fAgreeD" style="margin:8px 0 0 30px;font-size:13px;color:var(--muted);line-height:1.55">이름, 이메일, 연락처, 회사 · 기관을 문의에 답변하는 데만 씁니다. 자세한 내용은 <a href="{OLD}privacy" target="_blank" rel="noopener">개인정보처리방침<span class="sr">(새 창)</span></a>을 확인해 주세요.</p><span class="err" id="eAgree"></span></div>
        <div class="sub"><button type="submit">문의 보내기 {I('send')}</button></div>
        <div class="done" role="status" tabindex="-1"></div>
      </form>'''

# 함께하는 곳 로고 띠(<LogoWall>) — gen_np.py 의 LOGOS 와 같은 목록·높이(눈에 보이는 크기 × .72). 승인된 문구만 씀
LOGOS = [('google','Google',39),('apple','Apple',42),('microsoft','Microsoft',33),('aph','APH (American Printing House)',50),('johns_hopkins','Johns Hopkins University',42),('columbia','Columbia University',43),('hanyang_erica','한양대학교 ERICA',33),('dongascience','동아사이언스',46),('motrex','모트렉스',29),('mangoslab','망고슬래브',28),('nmk','국립중앙박물관',46),('pps','조달청',56)]
def LogoWall(hid):
    tr = lambda alt: ''.join(f'<li class="logo"><img src="assets/partners/{k}.svg" alt="{n if alt else ""}" style="--h:{h}px" loading="lazy"></li>' for k, n, h in LOGOS)
    return f'''  <section class="rail hsec ctrust" aria-labelledby="{hid}">
    <div class="trust-head"><h2 id="{hid}">함께하는 곳</h2><p>기업 · 대학 · 기관 파트너</p></div>
    <div class="marquee"><ul class="track" aria-label="함께하는 곳">{tr(True)}</ul><ul class="track" aria-hidden="true">{tr(False)}</ul></div>
  </section>

'''

def contact():
    ways = ''.join((f'<li><a href="{h}"><span class="k">{k}</span><b>{v}</b></a></li>' if h else f'<li><span class="v"><span class="k">{k}</span><b>{v}</b></span></li>') for k, v, h in CWAYS)
    tiles = [
        ('기업 도입 (B2B)', '교육 기관과 기업에 맞는 제품 구성과 도입 방법을 안내합니다.', 'partners.html'),
        ('공공 도입 (B2G)', '조달 등록 제품과 공공시설 도입 절차를 확인합니다.', OLD + 'sales/b2g'),
        ('제품 구매처', '국내외 공식 구매처에서 닷 제품을 살 수 있습니다.', OLD + 'customer/reseller'),
    ]
    tl = ''.join(f'<a class="tile up" href="{h}"{link_attrs(h)}><h3>{t}</h3><p>{d}</p><span class="go">{go("바로 가기", h)}</span></a>' for t, d, h in tiles)
    main = f'''<main id="main">
  <!-- 첫 화면(<ContactHero>) — 밝은 바탕 + 큰 점자 칸 추상(점 여섯 중 1·4·5 점이 솟은 «d» = Dot). 제목·연락처(왼쪽) + 흰 판 양식(오른쪽).
       배경은 장식(aria-hidden) · 들어올 때 한 번만 떠오름(움직임 줄이기면 없음) -->
  <section class="chero2 aura" aria-labelledby="cTitle">
    <!-- 12/08: 점자 칸 큰 번짐(.cbraille) 대신 다른 페이지와 같은 .aura 그라데이션 -->
    <div class="rail">
      <div class="l">
        <span class="chip-o">Contact</span>
        <h1 id="cTitle" data-words>닷과 이야기를 시작하세요</h1>
        <p>구매와 프로젝트 문의 모두 빠르게 답변드리겠습니다. 닷과 함께 다양한 프로젝트를 만들 수 있습니다.</p>
        <ul class="cways" aria-label="바로 연락하기">{ways}</ul>
      </div>
{ContactForm()}
    </div>
  </section>

  <!-- 함께하는 곳 로고 띠 -->
{LogoWall('ctTitle')}  <!-- 다른 길 — 도입 · 구매처 -->
  <section class="rail idx hsec" aria-labelledby="wayTitle" style="padding-top:clamp(72px,11vh,128px)">
    <div class="idx-head"><span class="chip-o">Other ways</span><h2 id="wayTitle" data-words>도입과 구매</h2><p>도입 방법과 구매처를 먼저 확인할 수 있습니다.</p></div>
    <div class="idx-body">{tl}</div>
  </section>

  <!-- 자주 묻는 질문 -->
  <section class="rail hsec" aria-labelledby="cfaqTitle">
    <div class="split" style="padding-top:clamp(72px,11vh,128px)">
      <div><span class="chip-o">FAQ</span><h2 id="cfaqTitle" data-words>자주 묻는 질문</h2></div>
      {Faq(CFAQ, 'c')}
    </div>
  </section>

{QLinks('cqlTitle', '더 알아보기', [('가이드와 자료', 'guides.html'), ('개발자 허브', 'developers.html'), ('인재채용', 'careers.html'), ('회사 소개', 'company.html')])}
'''
    return page('contact.html', '문의하기', '제품 구매와 시연, 기업 · 공공 도입, 개발 협력을 닷에 문의합니다.', main)

# ======================================================================
# 2. 인재채용 careers.html
# ======================================================================
# 사진 띠 = Impact(solutions.html) 와 같은 공용 부품 .ticker(site.css · site.js 가 복제·속도·초점 멈춤 처리)
# 크기 리듬도 Impact 와 같게: (가로, 세로, 큰 판 여부)
SIZES = [(560, 600, 1), (420, 480, 0), (640, 420, 0), (540, 560, 1), (400, 460, 0), (460, 400, 0), (600, 440, 0), (420, 520, 1)]
PHOTOS = [
 ('assets/co-two-people.webp', '두 사람이 책상에 앉아 닷 패드를 함께 만지며 웃고 있습니다.'),
 ('assets/co-story-0.webp', '선글라스를 쓴 사람이 소파에 앉아 노트북 옆 닷 패드를 읽고 있습니다.'),
 ('assets/pins-graph.webp', '닷 패드 핀으로 솟은 그림을 손가락으로 읽고 있습니다.'),
 ('assets/co-story-1.webp', '한 사람이 두 손으로 닷 패드를 읽고 있습니다.'),
 ('assets/co-people.jpg', '여러 사람이 닷 패드를 둘러싸고 시연을 보고 있습니다.'),
 ('assets/iai-desk-v4.webp', '노트북 옆 닷 패드에 손을 올려 그림을 읽고 있습니다.'),
 ('assets/co-story-2.webp', '대회 상패와 닷 제품 상자를 든 학생이 웃고 있습니다.'),
 ('assets/co-demo.webp', '탁자 위 닷 패드를 두 손으로 읽고 있습니다.'),
]
PILLARS = [
 ('사용자 곁에서 시작합니다', '시각장애 사용자와 교사, 점역사와 함께 만들고 손끝으로 직접 확인합니다.', 'assets/co-two-people.webp'),
 ('작게 만들고 빨리 확인합니다', '작은 팀이 기획부터 출시까지 함께 움직입니다. 빠르게 만들어 보고 확인한 것을 바로 고칩니다.', 'assets/iai-desk-v4.webp'),
 ('기술로 새로운 기준을 만듭니다', '점자 셀과 액추에이터, 촉각 콘텐츠까지 직접 만들며 접근성의 기준을 넓힙니다.', 'assets/dotcell-act-poster.jpg'),
]
STMT = [('Vision', '세상의 모든 이가 동등하게 경험할 수 있는 미래를 꿈꿉니다', False),
        ('Mission', '손끝으로 읽는 기술과 콘텐츠로 정보 접근의 차이를 줄입니다', False),  # 12/08 확정
        ('Foundation', '기술 특허 110개, 세계 무대에서 인정받은 촉각 기술', False)]
VTABS = [
 ('values', '가치', [('heart', 'Accessibility', '접근성을 먼저 생각합니다', '모든 결정에서 손끝으로 쓰는 사람을 먼저 생각합니다.'),
                    ('target', 'Evidence', '확인한 것으로 판단합니다', '말보다 사용자와 함께한 시험 결과로 판단합니다.'),
                    ('users', 'Together', '경계 없이 함께 풉니다', '직군의 경계 없이 같은 문제를 함께 풉니다.')]),
 ('ways', '일하는 방식', [('bulb', 'AI', 'AI와 함께 일합니다', '반복 작업은 AI에게 맡기고 사람은 판단과 품질에 집중합니다.'),
                       ('file', 'Open', '기록하고 나눕니다', '진행 상황과 결정을 문서로 남겨 누구나 이어서 일할 수 있게 합니다.'),
                       ('users', 'Test', '함께 써 보고 고칩니다', '출시 전 시각장애 사용자와 함께 직접 써 보고 고칩니다.')]),
 ('grow', '성장과 복지', [('laptop', 'Tools', '장비와 도구', '일에 필요한 장비와 소프트웨어를 지원합니다.'),
                       ('book', 'Learning', '배움 지원', '교육과 학회, 전시 참여를 돕습니다.'),
                       ('clock', 'Flexible', '유연한 근무', '팀과 맞춰 일하는 시간을 조정합니다.')]),
]
# 지원 분야 = dotincorp.com/ko/career 지원하기 양식의 분야 그대로(BXT · Hardware Engineer · Software Engineer · International Sales)
TEAMS = [('bxt', 'BXT'), ('hw', 'Hardware Engineer'), ('sw', 'Software Engineer'), ('sales', 'International Sales')]
LOCS = [('seoul', '서울')]
ROLES = [  # 시안용 예시 공고 — 실제 공고로 바꿀 것 (제목, 분야, 형태, 경력, 근무지)
 ('브랜드 경험 디자이너', 'bxt', '정규직', '경력', 'seoul'),
 ('임베디드 펌웨어 엔지니어', 'hw', '정규직', '경력', 'seoul'),
 ('기구 설계 엔지니어', 'hw', '정규직', '경력', 'seoul'),
 ('프론트엔드 엔지니어 (React)', 'sw', '정규직', '경력', 'seoul'),
 ('AI 엔지니어', 'sw', '정규직', '경력 · 신입', 'seoul'),
 ('해외 영업 (교육 시장)', 'sales', '정규직', '경력', 'seoul'),
]
ROLE_TEAMS = TEAMS
STEPS = [('서류 검토', '이력서와 포트폴리오를 보고 결과를 메일로 알려 드립니다.'),
         ('실무 인터뷰', '함께 일할 팀과 해 온 일, 하고 싶은 일을 이야기합니다.'),
         ('최종 인터뷰', '닷이 가는 방향과 일하는 방식을 함께 나눕니다.'),
         ('처우 협의 · 입사', '조건을 맞추고 첫 출근을 준비합니다.')]
CONTENT['careers'] = {'photos': PHOTOS, 'pillars': PILLARS, 'statements': STMT, 'tabs': VTABS, 'teams': TEAMS, 'locations': LOCS, 'roles_example': ROLES, 'steps': STEPS}

def careers():
    strip = ''.join(f'<figure class="ticker-item{" big" if b else ""}" style="--w:{w}px;--h:{h}px;margin:0"><img src="{src}" alt="{e(a)}" loading="lazy" decoding="async"></figure>' for (src, a), (w, h, b) in zip(PHOTOS, SIZES))
    pills = ''.join(f'<li class="up"><span class="no">0{i}</span><h3>{t}</h3><p>{d}</p><span class="ph"><img src="{img}" alt="" loading="lazy" decoding="async"></span></li>' for i, (t, d, img) in enumerate(PILLARS, 1))
    stmt = ''.join(f'<li><span class="lab">{l}{" · 시안" if dr else ""}</span><b>{t}</b></li>' for l, t, dr in STMT)
    tablist = ''.join(f'<button type="button" role="tab" id="vt-{k}" aria-controls="vp-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{n}</button>' for i, (k, n, _) in enumerate(VTABS))
    panels = ''.join(f'<div role="tabpanel" id="vp-{k}" aria-labelledby="vt-{k}" tabindex="0"{"" if i == 0 else " hidden"}><ul class="vgrid">' +
                     ''.join(f'<li>{I(ic, 26)}<span class="tg">{tg}</span><h3>{t}</h3><p>{d}</p></li>' for ic, tg, t, d in cards) + '</ul></div>'
                     for i, (k, n, cards) in enumerate(VTABS))
    tname, lname = dict(TEAMS), dict(LOCS)
    opt_t = '<option value="all">전체</option>' + ''.join(f'<option value="{k}">{n}</option>' for k, n in TEAMS)
    opt_l = '<option value="all">전체</option>' + ''.join(f'<option value="{k}">{n}</option>' for k, n in LOCS)
    groups = ''
    for k, n in TEAMS:
        rs = [r for r in ROLES if r[1] == k]
        if not rs: continue
        cards = ''.join(f'<li data-role data-team="{k}" data-loc="{lo}"><a class="rcard" href="#apply" data-pick="{k}"><span class="t">{e(t)}</span><span class="m">{ty} · {lv} · {lname[lo]} <span class="ex">예시</span></span><span class="ap">지원하기 {I("arr")}</span></a></li>' for t, kk, ty, lv, lo in rs)
        groups += f'<section class="rgroup" data-rgroup="{k}" aria-labelledby="rg-{k}"><h3 id="rg-{k}">{n}</h3><ul>{cards}</ul></section>'
    R = '<span class="req" aria-hidden="true">*</span>'
    teams_r = ''.join(f'<label class="ck rad"><input type="radio" name="team" value="{k}" required data-name="지원 분야"><span>{n}</span></label>' for k, n in TEAMS)
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in STEPS)
    main = f'''<main id="main">
  <!-- 첫 화면 — 큰 제목 + 세로선 + 설명(<PageTitle>). 비전 문장은 dotincorp.com 회사소개 -->
  <!-- 첫 화면 + 사진 띠를 한 오로라 바탕(.aura) 안에 — Impact 와 같은 기준 -->
  <div class="aura k-top">
  <section class="ptitle" aria-labelledby="kTitle">
    <div class="rail pt-in">
      <div><span class="chip-o">Careers</span><h1 id="kTitle" data-words>함께 만들 사람을 찾습니다</h1></div>
      <div class="r lined"><p>닷은 세상의 모든 이가 동등하게 경험할 수 있는 미래를 꿈꿉니다. 손끝으로 읽는 기술과 콘텐츠를 함께 만들어 갈 동료를 기다립니다.</p>
        <div class="actions"><a class="pbtn" href="#roles">채용 중인 자리 {I('down')}</a><a class="obtn" href="#apply">지원하기 {I('arr')}</a></div></div>
    </div>
  </section>

  <!-- 사진 띠(<Ticker>) — Impact 와 같은 공용 부품. 실제 사진만, 키보드 초점이 오면 멈춤 -->
  <div class="ticker" tabindex="0" aria-label="닷 제품을 쓰는 사람들 사진 — 키보드 초점을 두면 멈춥니다"><div class="ticker-track">{strip}</div></div>
  </div>

  <!-- 일하는 방식 01–03(<Pillars>) -->
  <section class="rail hsec" aria-labelledby="howTitle">
{SectionHead('How we work', 'howTitle', '우리가 일하는 방식', '시각장애 사용자의 손끝에서 시작해, 작은 팀이 빠르게 만들고 확인합니다.', True, '<p style="margin:16px 0 0">' + DRAFT + '</p>')}
    <ol class="pill3">{pills}</ol>
  </section>

  <!-- 비전 · 미션 · 기반(<Statements>) — 검은 그라데이션 띠 -->
  <section class="night" data-tone="dark" aria-label="비전과 미션">
    <div class="rail"><ul class="stmt">{stmt}</ul></div>
  </section>

  <!-- 닷에서 일한다는 것(<ValueTabs>) -->
  <section class="rail hsec" aria-labelledby="cultTitle">
{SectionHead('Culture', 'cultTitle', '닷에서 일한다는 것', '닷이 지키는 가치와 일하는 방식, 함께 자라는 방법입니다.', False, '<p style="margin:16px 0 0">' + DRAFT + '</p>')}
    <div class="vtabs" data-tabs><div role="tablist" aria-label="닷에서 일한다는 것">{tablist}</div>{panels}</div>
  </section>

  <!-- 채용 중인 자리(<RoleGroups> + <SelectFilter>) — 분야 · 근무지로 거르고, 분야별로 묶음. 지금 공고는 예시 -->
  <section class="rail hsec" id="roles" aria-labelledby="roleTitle">
{SectionHead('Job openings', 'roleTitle', '채용 중인 자리', '아래 공고는 시안용 예시입니다. 지원하기를 누르면 분야가 골라진 지원서로 이동합니다.')}
    <div class="rsel" data-rolefilter data-status="roleStatus" data-empty="roleEmpty">
      <div><label class="lb" for="rsTeam">지원 분야</label><select id="rsTeam" class="csel" data-by="team">{opt_t}</select></div>
      <div><label class="lb" for="rsLoc">근무지</label><select id="rsLoc" class="csel" data-by="loc">{opt_l}</select></div>
      <p role="status" aria-live="polite" id="roleStatus">전체 · {len(ROLES)}개 자리</p>
    </div>
    <div class="rgroups">{groups}</div>
    <p class="roles-empty" id="roleEmpty" hidden>조건에 맞는 자리가 없습니다. 아래 지원서로 관심 분야를 알려 주세요.</p>
  </section>

  <!-- 지원하기(<ApplyForm>) — dotincorp.com 지원 양식과 같은 항목(분야 · 이름 · 이메일 · 연락처 · 이력서 · 포트폴리오 · 개인정보 동의). 시안이라 보내지 않음 -->
  <section class="rail hsec" id="apply" aria-labelledby="apTitle">
    <div class="apply">
      <div class="apply-l">
        <span class="chip-o">Apply</span>
        <h2 id="apTitle">지원하기</h2>
        <p class="tag">Making the world accessible, dot by Dot.</p>
        <!-- 채용 과정(<Steps compact>) — 양식 옆에 두어 지원 뒤 흐름을 함께 보여 줌 -->
        <div class="ap-steps"><h3 id="stepTitle">채용 과정 {DRAFT}</h3><ol aria-labelledby="stepTitle">{steps}</ol></div>
      </div>
      <form class="cform apply-f" novalidate aria-labelledby="apTitle" data-q="team" data-done="입력하신 지원서를 확인했습니다. 지금은 시안 페이지라 실제로 보내지지 않습니다. 정식 페이지에서는 채용 담당자에게 바로 전달됩니다.">
        <span class="draft">시안 · 실제로 보내지지 않습니다</span>
        <p class="req-note"><span aria-hidden="true">*</span> 표시는 꼭 써야 하는 항목입니다.</p>
        <div class="esum" tabindex="-1" hidden><h3></h3><ul></ul></div>
        <fieldset id="aTeam" data-field><legend>지원 분야{R}</legend><div class="teams">{teams_r}</div><span class="err" aria-live="polite"></span></fieldset>
        <div data-field><label class="lb" for="aName">이름{R}</label><input id="aName" name="name" type="text" required autocomplete="name" data-name="이름"><span class="err"></span></div>
        <div class="row2">
          <div data-field><label class="lb" for="aEmail">이메일{R}</label><input id="aEmail" name="email" type="email" required autocomplete="email" data-name="이메일"><span class="err"></span></div>
          <div data-field><label class="lb" for="aTel">연락처{R}</label><input id="aTel" name="tel" type="tel" required autocomplete="tel" inputmode="tel" data-name="연락처"><span class="err"></span></div>
        </div>
        <div data-field><label class="lb" for="aCv">이력서{R}</label><div class="fpick"><input id="aCv" name="cv" type="file" required accept=".pdf,.doc,.docx,.hwp" data-max-mb="20" data-name="이력서" aria-describedby="aCvN aFileNote" class="fin"><label class="fbtn" for="aCv" aria-hidden="true">{I("clip", 18)}파일 선택</label><span class="fname" id="aCvN">선택된 파일 없음</span></div><span class="err"></span></div>
        <div data-field><label class="lb" for="aPf">포트폴리오 (해당하는 경우)</label><div class="fpick"><input id="aPf" name="portfolio" type="file" accept=".pdf,.ppt,.pptx,.zip" data-max-mb="20" data-name="포트폴리오" aria-describedby="aPfN aFileNote" class="fin"><label class="fbtn" for="aPf" aria-hidden="true">{I("clip", 18)}파일 선택</label><span class="fname" id="aPfN">선택된 파일 없음</span></div><span class="err"></span></div>
        <p class="fnote" id="aFileNote">첨부 파일은 하나에 20MB까지 올릴 수 있습니다. 더 큰 파일은 dot@dotincorp.com으로 보내 주세요.</p>
        <div class="consent" role="region" aria-label="개인정보 동의서" tabindex="0">
          <h3>개인정보 동의서</h3>
          <p>닷은 개인정보보호법 등 관련 법령을 지키며, 지원자의 개인정보와 권익을 보호하기 위해 아래와 같이 개인정보를 처리합니다.</p>
          <h4>1. 수집 · 이용 목적</h4><p>입사 지원, 전형 진행과 안내, 앞으로의 채용 기회 안내와 본인 확인</p>
          <h4>2. 수집 항목</h4><p>필수: 이메일, 이름, 휴대폰 번호, 이력서 · 선택: 포트폴리오</p>
          <h4>3. 보유 · 이용 기간</h4><p>보유 기간과 파기 절차는 <a href="{OLD}privacy" target="_blank" rel="noopener">개인정보처리방침<span class="sr">(새 창)</span></a>을 따릅니다.</p>
        </div>
        <div class="agree" data-field><label class="ck"><input id="aAgree" name="agree" type="checkbox" required data-name="개인정보 동의서"><span>위 개인정보 동의서의 내용에 모두 동의합니다. (필수)</span></label><span class="err"></span></div>
        <div class="sub"><button type="submit">지원서 보내기 {I('send')}</button></div>
        <div class="done" role="status" tabindex="-1"></div>
      </form>
    </div>
  </section>

{CtaBand('kEnd', '찾는 자리가 없나요?', '관심 있는 분야를 알려 주시면 맞는 자리가 생길 때 먼저 연락드리겠습니다.', [('인재채용 페이지', OLD + 'career'), ('문의하기', 'contact.html?type=etc')], 'assets/co-people.jpg', '60% 40%')}
'''
    return page('careers.html', '인재채용', '세상의 모든 이가 동등하게 경험할 수 있는 미래를 함께 만들 동료를 찾습니다.', main)

# ======================================================================
# 3. 가이드와 자료 guides.html — 왼쪽 유형 거르기(<SideFilter>) + 묶음별 그라데이션 카드(<GuideCard>)
# ======================================================================
GTYPES = [
 ('start', '시작하기', 'Getting started', '처음 연결하고 써 보는 순서를 단계별로 안내합니다.', [
   ('내 AI로 Tactile Worlds 쓰기', 'Claude, ChatGPT 같은 내 AI에 연결해 말로 찾고 만들고 닷패드로 보냅니다.', 'https://www.youtube.com/watch?v=Qwl0_LwE3wA', 'How-to'),
   ('닷패드 연결하기', '블루투스, USB, Dot Tunes로 닷패드를 연결하고 그림을 받습니다.', 'https://www.youtube.com/watch?v=4z6ksRg6a9w', 'How-to'),
   ('촉각 그래픽 찾아 보내기', '주제와 크기로 찾고, 미리 보기를 확인한 뒤 닷패드로 바로 보냅니다.', 'https://www.youtube.com/watch?v=Ak5lE0hJpf0', 'How-to'),
   ('Tactile Studio로 직접 만들기', '사진과 그림을 불러와 촉각 그래픽으로 바꾸고 펜과 지우개로 다듬습니다.', 'https://www.youtube.com/watch?v=TFyiqbMdchE', 'How-to')]),
 ('use', '사용 안내', 'Product guides', '제품별 기능과 함께 쓰는 소프트웨어를 확인합니다.', [
   ('닷 패드 X 알아보기', '300셀 촉각 그래픽과 20셀 점자 디스플레이의 기능과 사양입니다.', 'dotpadx.html', 'Product'),
   ('닷 패드 알아보기', '점자와 촉각 그래픽을 동시에 구현하는 스마트 촉각 디스플레이입니다.', OLD + 'product/pad', 'Product'),
   ('닷 셀 알아보기', '세계에서 가장 작고 가벼운 액추에이터의 구조와 쓰임새입니다.', 'dotcell.html', 'Product'),
   ('스크린리더와 함께 쓰기', '센스리더, JAWS, NVDA, VoiceOver와 닷 제품을 함께 쓰는 방법입니다.', OLD + 'service/sr', 'Guide')]),
 ('edu', '교육 자료', 'For classrooms', '교실과 집에서 바로 쓰는 촉각 학습 자료입니다.', [
   ('Dot Library for Education', '교육 기관을 위한 점자 도서와 교재를 한곳에서 씁니다.', TW + '/edu', 'Library'),
   ('촉각 놀이', '도형, 숫자, 한글, 국기를 손끝으로 맞히는 놀이입니다.', TW + '/games', 'Play'),
   ('어린이 그림책', '동화와 웹툰을 한 쪽씩 닷패드로 읽습니다.', TW + '/dotlibrary/kids', 'Books'),
   ('Dot Prep', '공인 시험 문항을 점자와 촉각 도표로 옮겨 연습합니다.', TW + '/prep', 'Practice')]),
 ('paper', '백서 · 연구', 'Whitepapers', '촉각 그래픽과 촉각 기술에 대한 닷의 연구를 정리합니다.', [
   ('60×40 핀으로 읽히는 촉각 그래픽', '제한된 핀 안에서 손끝으로 의미가 읽히도록 다듬는 기준을 정리합니다.', '', 'Whitepaper'),
   ('닷 셀 액추에이터 기술 개요', '작고 가벼운 촉각 셀의 구조와 쓰임새를 정리합니다.', '', 'Whitepaper')]),
 ('video', '영상', 'Videos', '제품과 서비스를 영상으로 살펴봅니다.', [
   ('닷 유튜브 채널', '제품 소개와 사용 이야기를 영상으로 봅니다.', 'https://www.youtube.com/@DotIncorporation', 'Video'),
   ('Tactile Worlds 둘러보기', '촉각 그래픽을 찾고 만들고 닷패드로 보내는 모습을 봅니다.', 'https://www.youtube.com/playlist?list=PLMauXi0S2OzI', 'Video')]),
]
CONTENT['guides'] = {'types': GTYPES}

def guides():
    total = sum(len(g[4]) for g in GTYPES)
    side = f'<li><button type="button" data-f="all" data-label="전체" aria-pressed="true">전체<span class="n" aria-hidden="true">{total}</span><span class="sr"> ({total}개)</span></button></li>' + \
           ''.join(f'<li><button type="button" data-f="{k}" data-label="{n}" aria-pressed="false">{n}<span class="n" aria-hidden="true">{len(items)}</span><span class="sr"> ({len(items)}개)</span></button></li>' for k, n, en, d, items in GTYPES)
    secs, v = [], 0
    for k, n, en, d, items in GTYPES:
        cards = []
        for t, dd, h, kind in items:
            v = v % 6 + 1
            viz = f'<span class="gviz gv{v}"><span class="kind">{kind}</span><b>{e(t)}</b></span>'
            if h:
                cards.append(f'<li class="gcard up"><a href="{h}"{link_attrs(h)}>{viz}<h3>{e(t)}</h3><p>{e(dd)}</p><span class="go">{go("보기", h)}</span></a></li>')
            else:
                cards.append(f'<li class="gcard soon up"><span>{viz}<h3>{e(t)}</h3><p>{e(dd)}</p><span class="go">준비 중입니다</span></span></li>')
        secs.append(f'''      <section class="lib-sec" data-filter-item="guides" data-key="{k}" aria-labelledby="g-{k}">
        <span class="chip-o">{en}</span>
        <h2 id="g-{k}" tabindex="-1" style="margin-top:16px">{n}</h2><p>{d}</p>
        <ul class="cgrid{' c2' if len(items) % 3 else ''}">{''.join(cards)}</ul>
      </section>''')
    main = f'''<main id="main">
  <!-- 첫 화면 — 큰 제목 | 세로선 | 설명(<PageTitle>) -->
  <section class="ptitle" aria-labelledby="gTitle">
    <div class="rail pt-in">
      <div><span class="chip-o">Guides · {total}</span><h1 id="gTitle" data-words>가이드와 자료</h1></div>
      <div class="r lined"><p>닷 제품과 Tactile Worlds를 처음 쓰는 방법부터 교실에서 쓰는 교육 자료까지 한곳에 모았습니다.</p></div>
    </div>
  </section>

  <!-- 왼쪽 목차(<SideNav>) + 오른쪽 묶음. 누르면 그 묶음으로 내려가고, 내리면 목차 표시가 따라 움직임. ?type= 으로 바로 감 -->
  <div class="rail lib">
    <aside class="lib-side" aria-label="자료 유형">
      <div class="in" data-filter="guides" data-spy data-param="type">
        <span class="lab" id="gLab">Guide type</span>
        <ul aria-labelledby="gLab">{side}</ul>
      </div>
    </aside>
    <div class="lib-main">
{chr(10).join(secs)}
    </div>
  </div>

{CtaBand('gEnd', '찾는 자료가 없나요?', '필요한 자료를 알려 주시면 함께 찾고, 없으면 만들어 보겠습니다.', [('문의하기', 'contact.html?type=etc'), ('개발자 허브', 'developers.html')], 'assets/pad-life.webp', '60% 50%')}
'''
    return page('guides.html', '가이드와 자료', '닷 제품과 Tactile Worlds 사용 안내, 교육 자료, 백서와 영상을 한곳에 모았습니다.', main)

# ======================================================================
# 4. 개발자 허브 developers.html — 검은 그라데이션 첫 화면 + 숫자 넷 + 코드 탭(Marengo · developer-hub)
# ======================================================================
def code_lines(src):
    # 아주 작은 색칠: 주석(#, //) · 문자열 · 키워드. 글자는 그대로 둔다.
    out = []
    for ln in src.split('\n'):
        t = e(ln)
        if ln.lstrip().startswith(('#', '//')):
            t = f'<span class="c">{t}</span>'
        else:
            t = re.sub(r'(&quot;[^&]*?&quot;|&#x27;[^&]*?&#x27;)', r'<span class="s">\1</span>', t)
            t = re.sub(r'\b(const|let|import|from|await|return)\b', r'<span class="k">\1</span>', t)
        out.append(f'<span class="l">{t if t else " "}</span>')
    return ''.join(out)

CODE = {
 'claude': ('Terminal', '# 찾기 · 만들기 · 놀이 · 그림책 (로그인 없이)\nclaude mcp add --transport http tactile-worlds ' + TW + '/mcp\n\n# 닷패드로 보내기 · 저장까지 (로그인 연결)\nclaude mcp add --transport http tactile-worlds-me ' + TW + '/mcp/me'),
 'gemini': ('~/.gemini/settings.json', '{\n  "mcpServers": {\n    "tactile-worlds": { "httpUrl": "' + TW + '/mcp" }\n  }\n}'),
 'codex': ('~/.codex/config.toml', '[mcp_servers.tactile_worlds]\nurl = "' + TW + '/mcp/me"'),
 'http': ('Terminal', '# MCP는 JSON-RPC입니다. 도구 이름과 인자만 바꿔 부릅니다.\ncurl -s ' + TW + '/mcp \\\n  -H "content-type: application/json" \\\n  -H "accept: application/json, text/event-stream" \\\n  -d \'{"jsonrpc":"2.0","id":1,"method":"tools/call",\n       "params":{"name":"search_graphics",\n                 "arguments":{"query":"world map","limit":3}}}\''),
 'pins': ('pins.js', '// 닷패드 60×40 핀 = 30×10 셀, 셀 하나(2×4 핀) = 1바이트\n// 그래픽 한 장은 600자리 16진수(300바이트)로 오갑니다.\nconst hex = "…";  // 600자리\nconst cells = Uint8Array.from(hex.match(/../g), (h) => parseInt(h, 16));\nconsole.log(cells.length);  // 300\n\n// 큰 화면(96×64) = 48×16 셀 = 768바이트'),
}
CONTENT['developers'] = {'code': CODE}

def code_block(key, v=None, hidden=False):
    fn, src = CODE[key]
    va = f' data-v="{v}"' if v else ''
    return (f'<div class="code"{va}{" hidden" if hidden else ""}><div class="fn"><span>{e(fn)}</span>'
            f'<button type="button" class="cbtn">{I("copy")}<span class="t">복사</span></button></div><pre tabindex="0"><code>{code_lines(src)}</code></pre></div>')

def developers():
    stats = [('2,400', '핀', '닷 패드 60×40', '셀 300개로 그리는 기본 화면'),
             ('6,144', '핀', '96×64 큰 화면', '더 자세한 그림과 지도'),
             ('21', '도구', 'Tactile Worlds MCP', '찾기 · 만들기 · 놀이 · 보내기'),
             ('3', '가지', '연결 방식', '블루투스 · USB · Dot Tunes')]
    # 숫자 = 메인 스펙 숫자와 같은 카운트업(0 → 값, 1.3초) 뒤 그라데이션 빛 띠가 한 번 지나감(<CountUp>, hub.js countUp)
    st = ''.join(f'<li class="up"><b><span class="cnt" data-count>{n}</span><small>{u}</small></b><span>{l}</span><em>{d}</em></li>' for i, (n, u, l, d) in enumerate(stats))
    ql = [('AI 연결 안내', TW + '/ai'), ('닷패드 받기 화면', TW + '/dotpad'), ('촉각 그래픽 둘러보기', TW + '/browse'), ('가이드와 자료', 'guides.html'), ('개발 협력 문의', 'contact.html?type=dev')]
    qrow = ''.join(f'<li><a href="{h}"{link_attrs(h)}>{e(t)} {EXT if h.startswith("http") else ARR}{"<span class=sr>(새 창)</span>" if h.startswith("http") else ""}</a></li>' for t, h in ql)
    tabs = [('mcp', 'AI 앱에 연결', 'AI 앱 설정의 연결(커넥터)에 주소를 넣습니다. 찾기와 만들기는 로그인 없이, 닷패드로 보내기와 저장은 로그인 주소로 연결합니다.'),
            ('http', 'HTTP로 부르기', '서비스에서 직접 부를 수도 있습니다. 로그인 없이 쓰는 도구는 키가 필요 없습니다.'),
            ('pins', '핀 데이터', '닷패드 그림은 셀 단위 바이트로 오갑니다. 크기만 알면 어떤 언어로도 다룰 수 있습니다.')]
    tl = ''.join(f'<button type="button" role="tab" id="ct-{k}" aria-controls="cp-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{n}</button>' for i, (k, n, d) in enumerate(tabs))
    sub = '<div class="sub" role="group" aria-label="AI 앱 고르기"><button type="button" data-v="claude" aria-pressed="true">Claude Code</button><button type="button" data-v="gemini" aria-pressed="false">Gemini CLI</button><button type="button" data-v="codex" aria-pressed="false">Codex</button></div>'
    p_mcp = f'<p class="pdesc">{tabs[0][2]}</p><div data-variants>{sub}{code_block("claude", "claude")}{code_block("gemini", "gemini", True)}{code_block("codex", "codex", True)}</div>'
    panels = (f'<div role="tabpanel" id="cp-mcp" aria-labelledby="ct-mcp" tabindex="0">{p_mcp}</div>'
              f'<div role="tabpanel" id="cp-http" aria-labelledby="ct-http" tabindex="0" hidden><p class="pdesc">{tabs[1][2]}</p>{code_block("http")}</div>'
              f'<div role="tabpanel" id="cp-pins" aria-labelledby="ct-pins" tabindex="0" hidden><p class="pdesc">{tabs[2][2]}</p>{code_block("pins")}</div>')
    builds = [('AI 촉각 그림', 'Draw', '말로 설명하면 AI가 핀 위에 그림을 그리고, 품질 점수와 고칠 점을 함께 돌려줍니다.', TW + '/ai', 'assets/pins-graph.webp', '닷 패드 핀으로 솟은 그림을 손가락으로 읽는 모습.'),
              ('촉각 놀이와 그림책', 'Play', '아이와 그림을 손끝으로 맞히고, 그림책을 한 쪽씩 닷패드로 읽습니다.', TW + '/games', 'assets/co-two-people.webp', '두 사람이 닷 패드를 함께 만지며 웃는 모습.'),
              ('수식 그래프와 차트', 'Learn', '수식과 숫자를 넣으면 축과 눈금이 있는 촉각 그래프로 바꿉니다.', TW + '/ai', 'assets/iai-desk-v4.webp', '노트북 옆 닷 패드에 손을 올려 그림을 읽는 모습.')]
    def mc(items):
        return ''.join(f'<li class="up"><a href="{h}"{link_attrs(h)}><span class="ph{' fit' if '/prd-' in img else ''}"><img src="{img}" alt="{e(alt)}" loading="lazy" decoding="async"></span><span class="bd"><span class="en">{en}</span><h3>{t}</h3><p>{d}</p><span class="go">{go("자세히 보기", h)}</span></span></a></li>' for t, en, d, h, img, alt in items)
    conns = [('bt', 'Bluetooth', '블루투스', '브라우저에서 바로 닷패드를 찾아 연결합니다.'),
             ('usb', 'USB', 'USB 케이블', '케이블로 연결해 안정적으로 보냅니다.'),
             ('desktop', 'Dot Tunes', 'Dot Tunes', '데스크톱 앱으로 여러 닷패드를 관리하고 하나를 골라 보냅니다.')]
    cn = ''.join(f'<li class="up">{I(ic, 26)}<span class="tg">{tg}</span><h3>{t}</h3><p>{d}</p></li>' for ic, tg, t, d in conns)
    prods = [('닷 패드 X', 'Dot Pad X', '300셀 촉각 그래픽과 20셀 점자. 앱과 서비스를 연결하는 기본 화면입니다.', 'dotpadx.html', 'assets/prd-padx.webp', '닷 패드 X 정면.'),
             ('닷 셀', 'Dot Cell', '가로와 세로 배열을 자유롭게 구성하는 작은 액추에이터. 새 기기에 넣을 수 있습니다.', 'dotcell.html', 'assets/dotcell-act-poster.jpg', '검은 바탕 위 닷 셀 촉각 셀 배열.'),
             ('닷 모듈 2.0', 'Dot Module 2.0', '데이터를 점자로 출력하는 디지털 점자 안내판. ATM과 키오스크에 넣습니다.', OLD + 'product/module', 'assets/prd-module.webp', '가로로 긴 닷 모듈 2.0.')]
    main = f'''<main id="main">
  <!-- 첫 화면 — 검은 그라데이션(<NightSection>) + 큰 제목 + 숫자 넷(<StatRow4>) + 바로가기 줄 -->
  <section class="ptitle night" data-tone="dark" aria-labelledby="dTitle">
    <div class="rail pt-in">
      <div><span class="chip-o">Developers</span><h1 id="dTitle" data-words>손끝에 닿는 서비스를 만드세요</h1></div>
      <div class="r lined"><p>Tactile Worlds MCP로 내 AI와 서비스를 닷패드에 연결합니다. 촉각 그래픽을 찾고 만들고, 핀 화면에 바로 보여 줍니다.</p>
        <div class="actions"><a class="btn btn-light" href="#try">바로 해 보기</a><a class="btn btn-ghost" href="contact.html?type=dev">개발 협력 문의</a></div></div>
    </div>
    <div class="rail"><ul class="stat4">{st}</ul></div>
    <div class="rail" style="padding-top:clamp(40px,6vh,64px)"><ul class="qrow" aria-label="바로가기">{qrow}</ul></div>

    <!-- 바로 해 보기(<CodeTabs>) -->
    <div class="rail" id="try" style="padding:clamp(72px,11vh,128px) 0 clamp(72px,11vh,128px)">
{SectionHead('Try it', 'tryTitle', '바로 해 보기', '주소 하나로 연결하고, 도구 이름과 인자만 바꿔 부릅니다.')}
      <div style="padding:0 var(--g)"><div class="ctabs" data-tabs><div role="tablist" aria-label="연결 예시">{tl}</div>{panels}</div></div>
      <p class="sr" aria-live="polite" id="copyLive"></p>
    </div>
  </section>

  <!-- 만들 수 있는 것(<MediaCard>) -->
  <section class="rail hsec" aria-labelledby="bTitle">
{SectionHead('What you can build', 'bTitle', '만들 수 있는 것', 'Tactile Worlds가 쓰는 도구를 그대로 씁니다. 모두 같은 품질 기준으로 핀에 맞춥니다.', 'once')}
    <ul class="mcard">{mc(builds)}</ul>
  </section>

  <!-- 연결 방식(<IconCards>) + 스크린리더 -->
  <section class="rail hsec" aria-labelledby="nTitle">
{SectionHead('Connect', 'nTitle', '닷패드 연결 방식', 'VoiceOver, NVDA, JAWS, 센스리더와 함께 씁니다. 닷은 2024년 Apple 보조기기 부문 Tactile Graphics Display 공식 서드파티 파트너로 등록되었습니다.', 'once')}
    <ul class="vgrid" style="padding:0 var(--g)">{cn}</ul>
  </section>

  <!-- 제품별로 보기 -->
  <section class="rail hsec" aria-labelledby="pTitle">
{SectionHead('By product', 'pTitle', '제품별로 보기', '화면으로 쓰거나, 기기 안에 넣거나, 안내판으로 씁니다.', 'once')}
    <ul class="mcard">{mc(prods)}</ul>
  </section>

{QLinks('dqlTitle', '도움 받기', [('개발 협력 문의', 'contact.html?type=dev'), ('가이드와 자료', 'guides.html'), ('MCP 연결 안내', TW + '/ai'), ('고객지원', OLD + 'contact')])}

{CtaBand('dEnd', '닷패드와 함께 만들 아이디어가 있나요?', 'SDK와 기기 연동, 공동 개발까지 함께 이야기합니다.', [('개발 협력 문의', 'contact.html?type=dev'), ('가이드 보기', 'guides.html')], 'assets/nvda-code.webp', '70% 50%')}
'''
    return page('developers.html', '개발자 허브', 'Tactile Worlds MCP와 닷패드 연결 방식, 핀 데이터 형식을 안내합니다.', main)

if __name__ == '__main__':
    for f in (contact, careers, guides, developers):
        print(f.__name__, f())
    json.dump(CONTENT, open(ROOT + 'work/hub-content.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('content json ok')
