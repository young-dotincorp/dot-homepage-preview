# 제품 전체 보기(products.html) 만들기 — 12/08. 머리·메뉴·바닥·공통 <style> 은 dotpadx.html 에서 그대로(같은 제품 묶음).
# 짜임(디자인 기준 v3): 나뉜 머리(.sh) → 대표 제품 영상 판 → 쓰임새로 찾기(칩 거르기) + 묶음별 색인(.idx) 제품 카드
#   → 수상 내역 → 함께 쓰는 소프트웨어 → 도입과 구매(.qlinks) → 마무리 띠(.end).
# 문장: dotincorp.com/ko/product · 각 제품 페이지 첫 줄과 사양 그대로(합니다체·띄어쓰기만 다듬음).
#   새로 쓴 말은 구역 이름뿐(쓰임새로 찾기 · 수상 내역 · 함께 쓰는 소프트웨어 · 도입과 구매) — 대표님 확인.
# 사진: 실제 촬영·공식 제품 이미지만. prd-module · prd-kiosk 는 dotincorp.com 공식 이미지의 배경 원(장식)만 흰색으로 정리,
#   prd-nemonic 은 공식 사진을 잘라냄, prd-padx · prd-pad 는 기존 촬영본을 흰 판에 앉힘(제품 자체는 손대지 않음).
import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ gen_products.py 은퇴(12/17): products.html 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
from genlib import put_css
import re, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'   # 12/10: 고정 경로(/home/claude/hp) 대신 저장소 기준
OLD = 'https://www.dotincorp.com/ko/'
src = open(ROOT + 'dotpadx.html', encoding='utf-8').read()
HEAD = src[:src.index('<main')]
FOOT = src[src.index('</main>'):]
FOOT = FOOT[:FOOT.index('<script src="assets/site.js')] + '<script src="assets/site.js?v=1215e" defer></script>\n<script src="assets/footer.js?v=1208a" defer></script>\n<script src="assets/mega.js?v=1217b" defer></script>\n<script src="assets/hub.js?v=1214b" defer></script>\n</body>\n</html>\n'
HEAD = re.sub(r'<title>.*?</title>', '<title>제품 · Dot Inc. (시안)</title>', HEAD)
HEAD = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="전 세계적으로 제품의 우수성과 혁신성을 인정받은 닷 제품을 소개합니다."', HEAD)

def ti(paths, cls='ti', size=20):
    return (f'<svg aria-hidden="true" class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{p}"/>' for p in paths) + '</svg>')
EXT = ti(['M17 7l-10 10', 'M8 7l9 0l0 9'])
ARR = ti(['M5 12l14 0', 'M13 18l6 -6', 'M13 6l6 6'])
PAUSE = ti(['M6 5m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z', 'M14 5m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z'])
I_WORLD = ti(['M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0', 'M3.6 9h16.8', 'M3.6 15h16.8', 'M11.5 3a17 17 0 0 0 0 18', 'M12.5 3a17 17 0 0 1 0 18'], size=28)
I_SPARK = ti(['M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6z'], size=28)
I_VOL = ti(['M15 8a5 5 0 0 1 0 8', 'M17.7 5a9 9 0 0 1 0 14', 'M6 15h-2a1 1 0 0 1 -1 -1v-4a1 1 0 0 1 1 -1h2l3.5 -4.5a.8 .8 0 0 1 1.5 .5v14a.8 .8 0 0 1 -1.5 .5l-3.5 -4.5'], size=28)

USES = [('all', '전체'), ('edu', '교육'), ('daily', '일상'), ('work', '업무'), ('public', '공공시설'), ('dev', '개발 · 연구')]

# (그룹, 이름, 영문, 한 줄, 사양들, 쓰임새, 링크, 사진, 사진 방식, 사진 설명, 표지 칩)
P = [
 ('display', '닷 패드 X', 'Dot Pad X', '이미지, PDF, 그래프를 실시간으로 촉각 콘텐츠로 변환해 표시하는 다중 점자 디스플레이입니다.',
  ['300셀 촉각 그래픽', '20셀 점자', '1.2 kg', '2년 무상 보증'], 'edu daily work', 'dotpadx.html',
  'assets/prd-padx.webp', 'cut', '닷 패드 X 정면. 위쪽 넓은 핀 화면, 기능 키 6개, 아래 점자 한 줄.', ''),
 ('display', '닷 패드', 'Dot Pad', '시각장애인을 위한 최초의 스마트 촉각 디스플레이입니다. 점자와 촉각 그래픽을 동시에 구현합니다.',
  ['300셀 다중 점자 그래픽', '20셀 점자', '완충 시 8~11시간', '블루투스 BLE 5.0'], 'edu daily work', OLD + 'product/pad',
  'assets/prd-pad.webp', 'cut', '닷 패드 정면. 넓은 핀 화면과 점자 한 줄.', 'CES Innovation Awards'),
 ('tech', '닷 셀', 'Dot Cell', '기존 셀 대비 20분의 1로 작아진, 세계에서 가장 작고 가벼운 액추에이터입니다. 가로와 세로 배열을 자유롭게 구성합니다.',
  ['1/20 크기', '기술 특허 110개', '자유로운 배열'], 'dev', 'dotcell.html',
  'assets/dotcell-act-poster.jpg', 'cover', '검은 바탕 위 닷 셀 촉각 셀 배열.', 'New'),
 ('tech', '닷 모듈 2.0', 'Dot Module 2.0', '데이터를 점자로 출력해서 실시간 디지털 점자 안내판을 구현할 수 있습니다. ATM과 키오스크에 적용합니다.',
  ['8핀 × 20셀', '108 g', 'KC 인증', '조달 등록'], 'public', OLD + 'product/module',
  'assets/prd-module.webp', 'cut', '닷 모듈 2.0. 가로로 긴 몸체에 점자 셀 20개와 양쪽 화살표 버튼.', ''),
 ('tech', '로보틱스 액추에이터 랩', 'Robotics Actuator Lab', '닷은 정밀 액추에이터 기술로 로봇의 손과 촉각 인터페이스를 만듭니다.',
  ['Fingertip Actuation', '전력 없이 그립 유지'], 'dev', 'lab.html#robotics',
  'assets/rb-actuator-tip.jpg', 'cover', '로봇 손가락 끝에 촘촘히 박힌 닷 액추에이터.', ''),
 ('tech', '닷 햅틱스 랩', 'Dot Haptics Lab', '햅틱 기술의 새로운 가능성을 탐구하는 연구 센터입니다. 점자 액추에이터로 촉각 경험의 미래를 설계합니다.',
  ['두피 케어 헬멧', '햅틱 글러브', '햅틱 핑거팁', '서비스 로봇'], 'dev', 'lab.html#haptics',
  'assets/rb-gloves-v3.webp', 'cover', '손등과 손가락에 액추에이터가 달린 햅틱 글러브.', ''),
 ('life', '네모닉 닷', 'Nemonic Dot', '음성으로 말하면 AI가 점자로 바꿔, 휴대용으로 라벨을 간편하게 출력하는 점자 프린터입니다.',
  ['음성 → 점자 변환', '6점 · 8점 점자', '카트리지당 최대 3 m'], 'edu daily work public', OLD + 'product/nemonic-dot',
  'assets/prd-nemonic.webp', 'cover', '손가락으로 네모닉 닷 윗면 버튼을 누르자 점자 라벨이 나오는 모습.', 'CES 2026 Best of Innovation'),
 ('life', '배리어프리 키오스크', 'Barrier-free Kiosk', '촉각 · 점자, 수어와 음성 안내, 큰 글씨, 높낮이 조절 등 장애인과 비장애인 모두를 위한 유니버설 기능을 갖췄습니다.',
  ['길안내', '촉각 체험 · 전시', '주문 · 결제'], 'public', OLD + 'product/kiosk',
  'assets/prd-kiosk.webp', 'cut', '길안내용 배리어프리 키오스크. 넓은 화면 아래 촉각 패드와 점자 키패드.', '유니버설 디자인 대상'),
]
GROUPS = [('display', '01', '촉각 디스플레이', 'Tactile displays'), ('tech', '02', '촉각 기술', 'Tactile technology'), ('life', '03', '생활 · 공공', 'Everyday & public')]
USE_NAME = dict(USES)

def card(p, i):
    g, name, en, desc, specs, use, href, img, mode, alt, tag = p
    ext = href.startswith('http')
    attrs = ' target="_blank" rel="noopener"' if ext else ''
    go = (f'자세히 보기 {EXT}<span class="sr">(dotincorp.com 새 창)</span>' if ext else f'자세히 보기 {ARR}')
    uses = ''.join(f'<li>{USE_NAME[u]}</li>' for u in use.split())
    specs_html = ''.join(f'<li>{html.escape(s)}</li>' for s in specs)
    tag_html = f'<span class="prd-tag">{html.escape(tag)}</span>' if tag else ''
    return f'''        <li class="prd up" data-filter-item="prd" data-key="{use}">
          <a class="prd-a" href="{href}"{attrs}>
            <span class="prd-media {mode}"><img src="{img}" alt="{html.escape(alt)}" loading="lazy" decoding="async" width="1200" height="900">{tag_html}</span>
            <span class="prd-body">
              <span class="prd-en">{en}</span>
              <h4>{name}</h4>
              <span class="prd-d">{html.escape(desc)}</span>
              <ul class="prd-spec" aria-label="{name} 주요 사양">{specs_html}</ul>
              <span class="prd-foot"><ul class="prd-use" aria-label="쓰임새">{uses}</ul><span class="go">{go}</span></span>
            </span>
          </a>
        </li>'''

groups_html = ''
for gid, n, gname, gen in GROUPS:
    items = [p for p in P if p[0] == gid]
    cards = '\n'.join(card(p, i) for i, p in enumerate(items))
    groups_html += f'''
    <section class="idx prd-group" data-group="{gid}" aria-labelledby="g-{gid}">
      <div class="idx-head"><span class="chip-o">{n} · {gen}</span><h3 id="g-{gid}" class="prd-gh">{gname}</h3><p class="prd-count"><span data-count>{len(items)}</span>개 제품</p></div>
      <ul class="prd-list">
{cards}
      </ul>
    </section>'''

def cnt(u):
    return len(P) if u == 'all' else sum(1 for p in P if u in p[5].split())
chips = ''.join(f'<li><button type="button" data-f="{u}" aria-pressed="{"true" if u == "all" else "false"}">{l}<span class="n" aria-hidden="true">{cnt(u)}</span><span class="sr"> ({cnt(u)}개)</span></button></li>' for u, l in USES)

AWARDS = [
 ('CES Innovation Awards 2026 · Best of Innovation', '네모닉 닷', '2026'),
 ('iF Design Award 2026', '네모닉 닷', '2026'),
 ('Red Dot Winner 2026 · Innovative Design', '네모닉 닷', '2026'),
 ('GESS Education Awards Winner 2025', '닷 제품', '2025'),
 ('CES Innovation Awards', '닷 패드', '2023'),
 ('Edison Awards Gold', '닷 제품', ''),
 ('혁신제품 지정', '닷 제품', ''),
 ('유니버설 디자인 대상', '배리어프리 키오스크', ''),
]
aw = '\n'.join(f'        <li class="up"><span class="aw-n">{html.escape(a)}</span><span class="aw-p">{p}</span><span class="aw-y">{y}</span></li>' for a, p, y in AWARDS)

CSS = '''
/* ===== 제품 전체 보기 (gen_products.py) ===== */
.prd-sh .r .actions{display:flex;flex-wrap:wrap;gap:10px}
/* 대표 제품 영상 판 — 화면 너비 둥근 큰 판(--r-frame), 왼쪽 아래 이름 + 링크 */
.prd-hero{padding:0 var(--g) clamp(56px,9vh,104px)}
.prd-film{position:relative;height:min(78vh,760px);min-height:440px;border-radius:var(--r-frame);overflow:hidden;background:#000;color:var(--on-night)}
.prd-film video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.prd-film .shade{position:absolute;inset:0;background:linear-gradient(20deg,rgba(0,0,0,.78) 0%,rgba(0,0,0,.35) 38%,rgba(0,0,0,0) 62%)}
.prd-film .copy{position:absolute;left:0;bottom:0;z-index:1;display:flex;flex-direction:column;align-items:flex-start;gap:16px;padding:clamp(28px,4vw,56px);max-width:620px}
.prd-film .chip-o{color:#fff;border-color:rgba(255,255,255,.5)}
.prd-film h2{margin:0;font:400 clamp(40px,5vw,80px)/1 var(--f-display);letter-spacing:-.03em}
.prd-film p{margin:0;color:rgba(243,244,242,.85);font-size:clamp(16px,1.25vw,19px);word-break:keep-all}
.prd-film .actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px}
.prd-film .vctl{right:clamp(20px,2.4vw,32px);bottom:clamp(20px,2.4vw,32px)}
/* 쓰임새로 찾기 — 칩 거르기(.chips), 고르면 해당 카드만 남고 빈 묶음은 접힘 */
.prd-find{border-top:1px solid var(--line)}
.prd-find .split{padding-top:clamp(72px,11vh,128px);padding-bottom:clamp(28px,4vh,40px)}
.prd-find .split h2{font-size:clamp(30px,3.4vw,52px)}
.prd-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;padding:0 var(--g) clamp(8px,2vh,16px)}
.prd-bar .lab{font:500 12px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.prd-bar [role=status]{font-size:14px;color:var(--ink-2)}
.prd-group{border-top:1px solid var(--line);padding:clamp(48px,7vh,88px) 0}
.prd-group[hidden]{display:none}
.prd-group .idx-head .chip-o,.prd-aw .idx-head .chip-o,.prd-sw .idx-head .chip-o{align-self:flex-start}
.prd-gh{margin:0;font:400 clamp(28px,2.8vw,44px)/1.12 var(--f-display);letter-spacing:-.015em;word-break:keep-all}
.prd-count{font:500 13px/1 var(--f-mono);color:var(--muted);letter-spacing:.04em}
.prd-list{list-style:none;margin:0;padding:0 var(--g);display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(14px,1.6vw,24px);align-content:start}
.prd[hidden]{display:none}
.prd-a{display:flex;flex-direction:column;height:100%;border-radius:var(--r-card);background:rgba(14,17,19,.04);color:inherit;text-decoration:none;overflow:hidden;transition:background .3s}
.prd-a:hover{background:rgba(14,17,19,.07)}
.prd-media{position:relative;display:block;aspect-ratio:4/3;overflow:hidden;background:#fff;border-radius:var(--r-card) var(--r-card) 8px 8px}
.prd-media img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--ease-out)}
.prd-media.cut img{object-fit:contain}
.prd-a:hover .prd-media img{transform:scale(1.035)}
.prd-tag{position:absolute;left:16px;top:16px;display:inline-flex;align-items:center;height:26px;padding:0 10px;border-radius:6px;background:rgba(255,255,255,.88);color:var(--ink);font:500 12px/1 var(--f-mono);letter-spacing:.04em;backdrop-filter:blur(6px)}
.prd-body{display:flex;flex-direction:column;gap:10px;flex:1;padding:clamp(20px,2.2vw,32px)}
.prd-en{font:500 12px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.prd-body h4{margin:0;font:400 clamp(24px,2vw,32px)/1.15 var(--f-display);letter-spacing:-.015em;word-break:keep-all}
.prd-d{color:var(--ink-2);word-break:keep-all;line-height:1.6}
.prd-spec{list-style:none;margin:6px 0 0;padding:14px 0 0;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:6px 18px;font:500 14px/1.4 var(--f-body);color:var(--ink)}
.prd-spec li{position:relative;padding-left:12px}
.prd-spec li::before{content:"";position:absolute;left:0;top:.6em;width:4px;height:4px;border-radius:50%;background:var(--dot)}
.prd-foot{margin-top:auto;padding-top:16px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.prd-use{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.prd-use li{height:26px;display:inline-flex;align-items:center;padding:0 10px;border-radius:999px;border:1px solid rgba(14,17,19,.14);font-size:12px;color:var(--ink-2)}
.prd-use li.on{background:var(--ink);border-color:var(--ink);color:#fff}
.prd .go{display:inline-flex;align-items:center;gap:8px;font-weight:500;white-space:nowrap}
.prd .go svg{width:16px;height:16px;transition:transform .3s var(--ease-out)}
.prd-a:hover .go svg{transform:translateX(3px)}
.prd.in{animation:prdin .5s var(--ease-out) both}
@keyframes prdin{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
/* 수상 내역 — 가는 줄 목록 */
.prd-aw{border-top:1px solid var(--line)}
.aw-list{list-style:none;margin:0;padding:0 var(--g)}
.aw-list li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.6fr) 64px;gap:16px;align-items:baseline;padding:20px 0;border-bottom:1px solid var(--line)}
.aw-list li:first-child{border-top:1px solid rgba(14,17,19,.18)}
.aw-n{font:400 clamp(18px,1.5vw,22px)/1.35 var(--f-display);word-break:keep-all}
.aw-p{color:var(--ink-2)}
.aw-y{font:500 13px/1 var(--f-mono);color:var(--muted);text-align:right}
/* 함께 쓰는 소프트웨어 */
.prd-sw{border-top:1px solid var(--line);padding-bottom:clamp(56px,9vh,104px)}
.prd-sw .idx-body{grid-template-columns:repeat(3,minmax(0,1fr))}
.prd-sw .tile svg.ti{width:28px;height:28px;color:var(--dot)}
.prd-sw .tile .go svg{width:16px;height:16px;color:currentColor}
.prd-buy{padding:0 var(--g) clamp(56px,9vh,104px)}
.prd-buy .qlinks a{display:inline-flex;align-items:center;gap:8px}
.prd-buy .qlinks a svg{width:16px;height:16px}
.prd-end{padding-top:0;padding-bottom:0}
.prd-end .end .copy{min-height:680px;max-width:min(820px,58vw);justify-content:center;padding-top:clamp(80px,11vh,120px);padding-bottom:clamp(80px,11vh,120px)}
.prd-end .end h2{font-size:clamp(40px,4.6vw,76px)}
.prd-end .end p{max-width:46ch}
.prd-end .end .end-bg{object-position:70% 50%}
.prd-end .end .end-shade{background:linear-gradient(90deg,rgba(11,13,14,.94) 0%,rgba(11,13,14,.78) 38%,rgba(11,13,14,.25) 72%,rgba(11,13,14,.1) 100%)}
.prd-buy{padding-bottom:clamp(72px,11vh,128px)}
@media (max-width:860px){.prd-end .end .copy{min-height:560px;max-width:none;padding-top:72px;padding-bottom:72px}.prd-end .end .end-shade{background:linear-gradient(180deg,rgba(11,13,14,.55) 0%,rgba(11,13,14,.9) 60%)}}
@media (max-width:1080px){.prd-list{grid-template-columns:1fr 1fr}.prd-sw .idx-body{grid-template-columns:1fr}}
@media (max-width:860px){.prd-list{grid-template-columns:1fr}.prd-film{height:70svh}.aw-list li{grid-template-columns:1fr auto;}.aw-p{grid-column:1}.aw-y{grid-row:1;grid-column:2}}
@media (prefers-reduced-motion:reduce){.prd.in{animation:none}.prd-media img,.prd .go svg{transition:none}}
'''
HEAD = put_css(HEAD, CSS)

MAIN = f'''<main id="main">
  <!-- 첫 화면 — 나뉜 머리(.sh). 문장은 dotincorp.com/ko/product -->
  <section class="sh prd-sh" aria-labelledby="pTitle">
    <div class="rail">
      <div><span class="chip-o">Products · {len(P)}</span><h1 id="pTitle" data-words>정보 접근성의 새로운 세상을 만나다</h1></div>
      <div class="r lined"><p>전 세계적으로 제품의 우수성과 혁신성을 인정받은 닷 제품을 소개합니다.</p>
        <div class="actions"><a class="pbtn" href="#find">제품 찾기 {ARR}</a><a class="obtn" href="{OLD}contact" target="_blank" rel="noopener">구매 문의 {EXT}<span class="sr">(새 창)</span></a></div></div>
    </div>
  </section>

  <!-- 대표 제품 — 실제 렌더 영상(이미 다른 페이지에서 쓰는 dotpad-render) -->
  <div class="rail prd-hero">
    <section class="prd-film vbox" data-tone="dark" aria-labelledby="heroTitle">
      <video src="assets/dotpad-render.mp4" poster="assets/dotpad-render-poster.jpg" muted loop playsinline preload="none" data-auto aria-hidden="true"></video>
      <div class="shade" aria-hidden="true"></div>
      <div class="copy">
        <span class="chip-o">Dot Pad X</span>
        <h2 id="heroTitle">닷 패드 X</h2>
        <p>300셀 촉각 그래픽과 20셀 점자 디스플레이. 이미지, PDF, 그래프를 실시간으로 손끝에 보여 줍니다.</p>
        <div class="actions"><a class="btn btn-light" href="dotpadx.html">자세히 보기</a></div>
      </div>
      <button class="vctl" type="button" aria-label="배경 영상 멈춤">{PAUSE}</button>
    </section>
  </div>

  <!-- 쓰임새로 찾기 + 묶음별 제품 -->
  <section class="rail prd-find" id="find" aria-labelledby="findTitle">
    <div class="split">
      <div><span class="chip-o">Find a product</span><h2 id="findTitle" class="fx-sweep" data-words>쓰임새로 찾기</h2></div>
      <p class="lined">교실과 집, 일터와 공공시설까지. 쓰임새를 고르면 맞는 제품만 남습니다.</p>
    </div>
    <div class="prd-bar" data-filter="prd" data-param="use" data-status="prdStatus" data-fmt="제품 {n}개" data-hash="find" data-group-sel=".prd-group" data-mark-sel=".prd-use li" data-reanim>
      <ul class="chips" aria-label="쓰임새로 거르기">{chips}</ul>
      <p role="status" aria-live="polite" id="prdStatus">제품 {len(P)}개</p>
    </div>
{groups_html}
  </section>

  <!-- 수상 내역 — dotincorp.com 공식 표기만 -->
  <section class="rail idx prd-aw" aria-labelledby="awTitle">
    <div class="idx-head"><span class="chip-o">Awards</span><h2 id="awTitle" data-words>수상 내역</h2><p>세계 무대에서 인정받은 닷의 촉각 기술입니다.</p></div>
    <ul class="aw-list">
{aw}
    </ul>
  </section>

  <!-- 함께 쓰는 소프트웨어 -->
  <section class="rail idx prd-sw" aria-labelledby="swTitle">
    <div class="idx-head"><span class="chip-o">Software</span><h2 id="swTitle" data-words>함께 쓰는 소프트웨어</h2><p>닷 제품은 소프트웨어와 함께 더 넓어집니다.</p><a class="obtn" href="software.html">Software 전체 {ARR}</a></div>
    <div class="idx-body">
      <a class="tile up" href="tactileworlds.html">{I_WORLD}<h3>Tactile Worlds</h3><p>손끝으로 읽는 촉각 학습 자료 플랫폼. 촉각 그래픽, 점자 도서, 게임을 한곳에서 만납니다.</p><span class="go">자세히 보기 {ARR}</span></a>
      <a class="tile up" href="software.html">{I_SPARK}<h3>베로니카</h3><p>시각장애인을 위한 촉각 AI 에이전트입니다.</p><span class="go">자세히 보기 {ARR}</span></a>
      <a class="tile up" href="{OLD}service/sr" target="_blank" rel="noopener">{I_VOL}<h3>스크린리더</h3><p>센스리더, JAWS, NVDA, VoiceOver와 함께 씁니다.</p><span class="go">자세히 보기 {EXT}<span class="sr">(dotincorp.com 새 창)</span></span></a>
    </div>
  </section>

  <!-- 도입과 구매 — 바로가기 판 -->
  <div class="rail prd-buy">
    <nav class="qlinks" aria-labelledby="buyTitle">
      <h2 id="buyTitle">도입과 구매</h2>
      <ul>
        <li><a href="partners.html">기업 도입 (B2B) {ARR}</a></li>
        <li><a href="{OLD}sales/b2g" target="_blank" rel="noopener">공공 도입 (B2G) {EXT}<span class="sr">(새 창)</span></a></li>
        <li><a href="{OLD}customer/reseller" target="_blank" rel="noopener">제품 구매처 {EXT}<span class="sr">(새 창)</span></a></li>
        <li><a href="{OLD}contact" target="_blank" rel="noopener">구매 · 시연 문의 {EXT}<span class="sr">(새 창)</span></a></li>
      </ul>
    </nav>
  </div>

  <section class="sol-end prd-end" id="contact" aria-labelledby="endTitle">
    <div class="end media">
      <div class="copy">
        <h2 id="endTitle">차이를 느껴 보고,<br>직접 차이를 만드세요</h2>
        <p>구매와 프로젝트 문의 모두 빠르게 답변드리겠습니다. 닷과 함께 다양한 프로젝트를 만들 수 있습니다.</p>
        <div class="actions"><a class="btn btn-light" href="{OLD}contact" target="_blank" rel="noopener">구매 문의</a><a class="btn btn-ghost" href="{OLD}contact" target="_blank" rel="noopener">프로젝트 문의</a></div>
        <span class="contact">TEL 02-864-1113 · FAX 02-864-1989</span>
      </div>
      <img class="end-bg" src="assets/dot-promo-poster.jpg" alt="" aria-hidden="true" loading="lazy" width="1920" height="1080">
      <div class="end-blur" aria-hidden="true"></div>
      <div class="end-shade" aria-hidden="true"></div>
    </div>
  </section>
'''
out = HEAD + MAIN + FOOT
open(ROOT + 'products.html', 'w', encoding='utf-8').write(out)
print('products ok', len(out))
