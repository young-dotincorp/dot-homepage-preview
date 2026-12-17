# 로보틱스 · 햅틱스 랩 페이지(lab.html) 만들기 — 12/15 첫 화면 재구성(M0)에서 첫 화면 «연구소» 구역을 옮겨 온 새 페이지.
#   머리·메뉴·바닥·공용 <style> 은 dotpadx.html 에서 그대로(gen_dotcell.py 와 같은 제품 페이지 짜임).
#   흐름: 첫 화면(이름) → 두 연구소 한눈에(제품 목록 카드와 같은 판) → 연구 8가지 탐색 상자(첫 화면에 있던 것 그대로) → 적용 분야 → 마무리 문의.
#   문장: 첫 화면 연구소 구역 · 제품 목록 카드 · 전체 메뉴 설명에 이미 있던 것만 쓴다. 새 문장은 ※ 표시(대표님 확인).
#   탐색 상자 마크업: work/parts/lab-box.html(첫 화면 템플릿을 첫 항목 상태로 풀어 둔 정적 HTML) · 동작: assets/lab.js
#   python3 work/gen_lab.py && python3 work/sync-all.py
from genlib import put_css, pinart_svg
import re, os, json
import gen_hub as H                      # 공용 부품: SectionHead(구역 머리 B)
import gen_product as GP                  # 제품 상세 부품: Intro(선언 + 오른쪽 번호 목록) · BenefitGrid(번호 카드)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
src = open(ROOT + 'dotpadx.html', encoding='utf-8').read()
HEAD = src[:src.index('<main')]
FOOT = src[src.index('</main>'):]
FOOT = FOOT[:FOOT.index('<script src="assets/site.js')] + '<script src="assets/site.js?v=1215e" defer></script>\n<script src="assets/footer.js?v=1208a" defer></script>\n<script src="assets/lab.js?v=1215a" defer></script>\n<script src="assets/mega.js?v=1217b" defer></script>\n</body></html>\n'
HEAD = HEAD.replace('<link rel="stylesheet" href="assets/product.css?v=1215b">', '<link rel="stylesheet" href="assets/product.css?v=1215b"><link rel="stylesheet" href="assets/hub.css?v=1216a">', 1)   # 제품 상세 부품(.pdx-*) · .night · .stmt 는 hub.css
HEAD = re.sub(r'<title>.*?</title>', '<title>로보틱스 · 햅틱스 랩 · Dot Inc. (시안)</title>', HEAD)
HEAD = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="정밀 액추에이터로 만드는 로봇의 손과 촉각 인터페이스. 닷의 로보틱스 액추에이터 랩과 닷 햅틱스 랩."', HEAD)

LAB_CSS = open(ROOT + 'work/parts/lab-box.css', encoding='utf-8').read()
CSS = '''
/* ===== 로보틱스 · 햅틱스 랩 (gen_lab.py) ===== */
/* 첫 화면 — 사진 한 장(로봇 손), 왼쪽 아래 이름. 닷 셀 첫 화면과 같은 판 */
.lb-hero{background:#000}
.lb-hero > img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:62% 50%}
.lb-hero .pd-film-shade{background:linear-gradient(90deg,rgba(0,0,0,.72) 0%,rgba(0,0,0,.35) 38%,rgba(0,0,0,0) 60%)}
.lb-hero .pd-film-copy{top:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start}
.lb-hero h1{margin:14px 0 0;font:400 clamp(44px,5.6vw,88px)/1.02 var(--f-display);letter-spacing:-.035em;word-break:keep-all}
.lb-hero p{margin:20px 0 0;max-width:30ch;text-wrap:pretty;font-size:clamp(17px,1.35vw,21px);color:rgba(243,244,242,.86);word-break:keep-all}
.lb-hero .chip-o{color:#fff;border-color:rgba(255,255,255,.5)}
/* 두 연구소 — 제품 목록(products.html) 카드와 같은 판 */
.lb-two{padding-bottom:clamp(72px,11vh,128px)}
.prd-list{list-style:none;margin:0;padding:0 var(--g);display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(14px,1.6vw,24px)}
.prd-a{display:flex;flex-direction:column;height:100%;border-radius:var(--r-card);background:rgba(14,17,19,.04);color:inherit;text-decoration:none;overflow:hidden;transition:background .3s}
.prd-a:hover{background:rgba(14,17,19,.07)}
.prd-a:focus-visible{outline:var(--focus-w) solid var(--focus);outline-offset:3px}
.prd-media{position:relative;display:block;aspect-ratio:16/10;overflow:hidden;background:#0b0c0d;border-radius:var(--r-card) var(--r-card) 8px 8px}
.prd-media img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--ease-out)}
.prd-a:hover .prd-media img{transform:scale(1.035)}
.prd-body{display:flex;flex-direction:column;gap:10px;flex:1;padding:clamp(20px,2.2vw,32px)}
.prd-en{font:500 12px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.prd-body h3{margin:0;font:400 clamp(24px,2vw,32px)/1.15 var(--f-display);letter-spacing:-.015em;word-break:keep-all}
.prd-d{color:var(--ink-2);word-break:keep-all;line-height:1.6;text-wrap:pretty}
.prd-d{margin-bottom:14px}
.prd-spec{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px 18px;font:500 14px/1.4 var(--f-body);color:var(--ink);min-width:0}
.prd-spec li{position:relative;padding-left:12px}
.prd-spec li::before{content:"";position:absolute;left:0;top:.6em;width:4px;height:4px;border-radius:50%;background:var(--dot)}
/* 카드 아래 한 줄: 왼쪽 주요 연구 · 오른쪽 자세히 보기 — 제품 목록 카드 아래 줄(쓰임새 · 자세히 보기)과 같은 짜임 */
.prd-foot{margin-top:auto;padding-top:16px;border-top:1px solid var(--line);display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:end;gap:12px 24px}
.prd-foot .go{justify-self:end}
.prd .go{display:inline-flex;align-items:center;gap:8px;font-weight:500;white-space:nowrap}
.prd .go svg{width:16px;height:16px;transition:transform .3s var(--ease-out)}
.prd-a:hover .go svg{transform:translateY(3px)}
/* 두 카드 아래 줄의 선 높이를 맞춘다: 칩 자리를 두 줄로 잡아 둠(칩이 한 줄인 카드도 같은 높이) */
@media (min-width:641px){.prd-spec{min-height:calc(2.8em + 6px);align-content:flex-end}}
@media (max-width:640px){.prd-list{grid-template-columns:1fr}.prd-foot{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.prd-media img,.prd .go svg{transition:none}}
/* 구역 머리(B) 여백 — 제품 상세(.pdx-ben)와 같은 값 */
.lb-two .split,.lab .split,.lb-act .split{padding:clamp(72px,11vh,128px) var(--g) clamp(40px,6vh,64px)}
.lb-two{padding-bottom:clamp(72px,11vh,128px)}
/* 닷 액추에이터 어두운 띠 — 세 칸 선언(.stmt) 아래 설명 */
.lb-act{padding-bottom:clamp(56px,9vh,96px)}
.lb-act .stmt{border-top:1px solid rgba(255,255,255,.12)}
.lb-act .stmt p{margin:0;font-size:15px;line-height:1.7;word-break:keep-all;text-wrap:pretty}
/* 연구 8가지 상자 */
section.lab{border-top:1px solid var(--line);padding:0 0 clamp(72px,11vh,128px);overflow-x:clip}
.lab .lab-in{padding:0 var(--g)}
/* 포용적 모션 기술 — .aura 구역 안 선언 + 핀 그림 판 */
.lb-inc .pdx-intro{border-top:0}
.lb-inc .pdx-intro-in{align-items:center}
.lb-pin{padding:0;overflow:hidden}
.lb-pin .pinart{display:block;width:100%;height:auto;aspect-ratio:16/10}
/* 연구 8가지 — 첫 화면에 있던 탐색 상자 그대로. 위 카드와 줄 맞춤(--g) */
.lab-list[hidden]{display:none}
.lab-d:focus{outline:none}
.lab-d:focus-visible{outline:var(--focus-w) solid var(--focus);outline-offset:2px}
.sol-end{padding-top:0;padding-bottom:0}
.sol-end .lb-end-bg{object-position:50% 42%}
.sol-end .end .end-shade{background:linear-gradient(90deg,rgba(11,13,14,.94) 0%,rgba(11,13,14,.78) 38%,rgba(11,13,14,.25) 72%,rgba(11,13,14,.1) 100%)}
.sol-end .end .copy{min-height:640px;max-width:min(820px,58vw);justify-content:center;padding-top:clamp(80px,11vh,120px);padding-bottom:clamp(80px,11vh,120px)}
.sol-end .end h2{font-size:clamp(40px,4.6vw,76px);word-break:keep-all;text-wrap:balance}
.sol-end .end p{max-width:46ch}
@media (max-width:860px){.sol-end .end .copy{min-height:520px;max-width:none;padding-top:72px;padding-bottom:72px}.sol-end .end .end-shade{background:linear-gradient(180deg,rgba(11,13,14,.55) 0%,rgba(11,13,14,.9) 60%)}}
@media (max-width:640px){.lb-hero .pd-film-shade{background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(0,0,0,.78) 100%)}.lb-hero > img{object-position:58% 50%}}
'''
HEAD = put_css(HEAD, LAB_CSS + CSS)

ARR_DN = '<svg aria-hidden="true" class="ti" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-down"/></svg>'
# 두 연구소 카드 — 문장은 제품 목록(gen_products.py) 카드 그대로
LABS = [
 ('robotics', 'r', 'Robotics · 4', '로보틱스 액추에이터 랩', '닷은 정밀 액추에이터 기술로 로봇의 손과 촉각 인터페이스를 만듭니다.',
  ['Fingertip Actuation', '전력 없이 그립 유지'], 'assets/rb-actuator-tip.jpg', '로봇 손가락 끝에 촘촘히 박힌 닷 액추에이터.', '50% 50%'),
 ('haptics', 'h', 'Haptics · 4', '닷 햅틱스 랩', '햅틱 기술의 새로운 가능성을 탐구하는 연구 센터입니다. 점자 액추에이터로 촉각 경험의 미래를 설계합니다.',
  ['두피 케어 헬멧', '햅틱 글러브', '햅틱 핑거팁', '서비스 로봇'], 'assets/rb-gloves-v3.webp', '손등과 손가락에 액추에이터가 달린 햅틱 글러브.', '45% 70%'),
]
cards = '\n'.join(f'''      <li class="prd up" id="{i}">
        <a class="prd-a" href="#explore" data-lab="{k}">
          <span class="prd-media"><img src="{img}" alt="{alt}" loading="lazy" decoding="async" style="object-position:{pos}"></span>
          <span class="prd-body">
            <span class="prd-en">{en}</span>
            <h3>{ko}</h3>
            <span class="prd-d">{d}</span>
            <span class="prd-foot"><ul class="prd-spec" aria-label="{ko} 주요 사양">{''.join(f'<li>{x}</li>' for x in spec)}</ul><span class="go">자세히 보기 {ARR_DN}</span></span>
          </span>
        </a>
      </li>''' for i, k, en, ko, d, spec, img, alt, pos in LABS)

# Tabler 아이콘(이 쪽에서만 · path 그대로) — gen_product 의 TI 에 더해 Intro 가 쓴다
GP.TI.update({k: ' '.join(f'<path d="{d}" />' for d in v) for k, v in json.loads('{"arrows-move-vertical": ["M9 18l3 3l3 -3", "M12 15v6", "M15 6l-3 -3l-3 3", "M12 3v6"], "manual-gearbox": ["M5 6m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0", "M12 6m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0", "M19 6m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0", "M5 18m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0", "M12 18m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0", "M5 8l0 8", "M12 8l0 8", "M19 8v2a2 2 0 0 1 -2 2h-12"], "radar": ["M21 12h-8a1 1 0 1 0 -1 1v8a9 9 0 0 0 9 -9", "M16 9a5 5 0 1 0 -7 7", "M20.486 9a9 9 0 1 0 -11.482 11.495"], "adjustments": ["M4 10a2 2 0 1 0 4 0a2 2 0 0 0 -4 0", "M6 4v4", "M6 12v8", "M10 16a2 2 0 1 0 4 0a2 2 0 0 0 -4 0", "M12 4v10", "M12 18v2", "M16 7a2 2 0 1 0 4 0a2 2 0 0 0 -4 0", "M18 4v1", "M18 9v11"]}').items()})

# 로봇 손의 네 가지 핵심 기술 — <Intro is-split>(왼쪽 선언 · 오른쪽 번호 목록, 네모닉 닷 · 키오스크와 같은 부품)
INTRO = {'intro': {
  'chip': 'Robot hand', 'head': '로봇 손은 네 가지 핵심 기술로 구성됩니다.',
  'text': '이러한 요소들은 물체를 안정적으로 파지하고 정밀하게 조작하기 위해 유기적으로 결합됩니다. 닷의 Fingertip Actuation 기술은 손가락 단위의 정밀 제어를 구현하여, 복잡한 환경에서도 섬세한 조작과 안정적인 그립을 가능하게 합니다.',
  'acc_title': 'Core technology · 4',
  'access': [('arrows-move-vertical', '정밀 액추에이션', 'Actuation'), ('manual-gearbox', '구동 전달 메커니즘', 'Transmission'),
             ('radar', '센싱', 'Sensing'), ('adjustments', '제어', 'Control')]}}

# 닷 액추에이터 세 가지 — 어두운 띠(.night) + 세 칸 선언(.stmt, 채용 쪽 비전 · 미션과 같은 부품). 문장은 dotincorp.com 핵심 기술 구역
ACT = [('Edge AI', '엣지 AI로 완성한 새로운 그리핑',   # 12/17 대표님: 세 칸 글 양 맞춤 — 옛 문장을 줄임
        '연산을 액추에이터 어레이로 나눠, 사물의 굴곡을 바로 감지하고 맞춤형 파지면으로 감싸 쥡니다.'),
       ('Zero-power hold', '전력 없이도 유지되는 효율적인 설계', '한 번 잡은 상태를 별도의 전력 없이 유지해 발열은 줄이고 배터리는 더 오래 사용할 수 있습니다.'),
       ('Soft · Strong', '부드러움과 힘을 모두 갖춘 안정적인 그립', '물체를 섬세하게 다루면서도, 필요한 힘은 안정적으로 지탱합니다.')]
act = ''.join(f'<li class="up"><span class="lab">{i+1:02d} · {en}</span><b>{t}</b><p>{d}</p></li>' for i, (en, t, d) in enumerate(ACT))

# 적용 분야 — <BenefitGrid>(흰 카드 · 번호 · 제목 · 설명, 모듈 · 네모닉과 같은 부품). 이름은 첫 화면에서 쓰던 것, 설명은 dotincorp.com
APPS = {'ben_head': ('Applications · 4', '적용 분야'), 'ben_id': 'apps', 'ben_lead': '학습되지 않은 비정형 사물도 즉각적으로 조작합니다.',
        'benefits': [('스마트 물류', [], '얇은 비닐부터 울퉁불퉁한 상자까지 형태와 상관없이 바로 잡습니다.'),
                     ('식품 · 농업', [], '상처 나기 쉬운 식재료도 파손 없이 부드럽고 단단하게 다룹니다.'),
                     ('우주 · 극한 환경', [], '연산력과 전력이 극도로 제한된 환경을 위한 생존형 로봇 손입니다.'),
                     ('가정용 휴머노이드', [], '깨지기 쉬운 유리잔부터 청소 도구까지, 일상의 예측할 수 없는 사물을 사람처럼 섬세하게 다룹니다.')]}

# 포용적 모션 기술 — 화사한 그라데이션 구역(.aura) + 오른쪽 핀 그림(.pinart: 점자 → 닷패드 60×40 핀에 솟은 손, 파트너 · 소프트웨어 쪽과 같은 그림)
HAND = json.loads('["000000000000000000000000000000000000000000000000000000000000", "000000000000000000000000000000000000000000000000000000000000", "000000000000000000000000000000000000000000000000000000000000", "000000000000000000000000000000000000000000000000000000000000", "000000000000000000000000000000000000000000000000000000000000", "000000000000000000000000000001111000000000000000000000000000", "000000000000000000000000000010001000000000000000000000000000", "000000000000000000000000000010000100000000000000000000000000", "000000000000000000000000111110001011100000000000000000000000", "000000000000000000000000100010001000010000000000000000000000", "000000000000000000000001000010001000010000000000000000000000", "000000000000000000000001000010001000011111000000000000000000", "000000000000000000000001000010001000010001000000000000000000", "000000000000000000000001000010001000010000100000000000000000", "000000000000000000000001000010001000010001000000000000000000", "000000000000000000000001000010001000010001000000000000000000", "000000000000000000000001000010001000010001000000000000000000", "000000000000000000000001000010001000010001000000000000000000", "000000000000000000111001000010001000010001000000000000000000", "000000000000000001000101000010001100010001000000000000000000", "000000000000000001000011000000000000000001000000000000000000", "000000000000000001000001100000000000000001000000000000000000", "000000000000000001000000000000000000000001000000000000000000", "000000000000000000100000000000000000000001000000000000000000", "000000000000000000110000000000000000000001000000000000000000", "000000000000000000010000000000000000000001100000000000000000", "000000000000000000001000000000000000000001000000000000000000", "000000000000000000001000000000000000000001000000000000000000", "000000000000000000000100000000000000000001000000000000000000", "000000000000000000000100000000000000000001000000000000000000", "000000000000000000000010000000000000000010000000000000000000", "000000000000000000000001000000000000000100000000000000000000", "000000000000000000000000100000000000001100000000000000000000", "000000000000000000000000010000000000010000000000000000000000", "000000000000000000000000001111101111100000000000000000000000", "000000000000000000000000000000111000000000000000000000000000", "000000000000000000000000000000000000000000000000000000000000", "000000000000000000000000000000000000000000000000000000000000", "000000000000000000000000000000000000000000000000000000000000", "000000000000000000000000000000000000000000000000000000000000"]')
hand_on = {(x, y) for y, row in enumerate(HAND) for x, v in enumerate(row) if v == '1'}
PIN = pinart_svg(hand_on, json.loads('{"braille": ["M15 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z", "M7 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z", "M7 19a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z", "M16 12h.01", "M8 12h.01", "M16 19h.01"]}')['braille'], 'DOT PAD PIN → ROBOT HAND')

BOX = open(ROOT + 'work/parts/lab-box.html', encoding='utf-8').read().rstrip()

MAIN = f'''<main id="main">
  <!-- 첫 화면 — 로봇 손 사진 + 왼쪽 아래 이름. 설명은 전체 메뉴(mega.js) 그대로 -->
  <section class="media pd-film lb-hero" data-tone="dark" aria-labelledby="lbTitle">
    <img src="assets/rb-finger-v3.webp" alt="" width="2000" height="1169" fetchpriority="high">
    <div class="pd-film-shade" aria-hidden="true"></div>
    <div class="rail pd-film-copy">
      <span class="chip-o">Robotics · Haptics Lab</span>
      <h1 id="lbTitle">로보틱스 · 햅틱스 랩</h1>
      <p>정밀 액추에이터로 만드는 로봇의 손과 촉각 인터페이스</p>
    </div>
  </section>

  <!-- 두 연구소 한눈에 — 구역 머리(B: 왼쪽 이름표 · 제목, 오른쪽 설명) + 제품 목록과 같은 카드. 카드를 누르면 아래 상자에서 그 묶음이 열린다 -->
  <section class="rail lb-two" aria-labelledby="twoTitle">
{H.SectionHead('Dot technology', 'twoTitle', '점자를 움직이던 기술로, <em>로봇의 손끝을</em> 만듭니다.', '닷패드의 핀을 움직이는 초소형 액추에이터가, 이제 로봇의 손과 촉각 기기로 넓어집니다.')}
    <ul class="prd-list">
{cards}
    </ul>
  </section>

{GP.Intro(INTRO)}

  <!-- 닷 액추에이터 — 어두운 띠로 강약(채용 쪽 비전 · 미션 띠와 같은 부품) -->
  <section class="night lb-act" data-tone="dark" aria-labelledby="actTitle">
    <div class="rail">
{H.SectionHead('Core technology · Dot Actuator', 'actTitle', '로봇의 완성도는 보이지 않는 디테일에서 시작됩니다.', '닷의 원천 기술이 휴머노이드의 정밀한 움직임을 만듭니다.')}
      <ul class="stmt">{act}</ul>
    </div>
  </section>

  <!-- 연구 8가지 — 첫 화면에 있던 탐색 상자(로보틱스 4 · 햅틱 4) -->
  <section class="rail lab" id="explore" aria-labelledby="exTitle">
{H.SectionHead('Research · 8', 'exTitle', '연구 살펴보기')}
    <div class="lab-in">
      {BOX}
    </div>
  </section>

{GP.BenefitGrid(APPS)}

  <!-- 포용적 모션 기술 — 그라데이션 구역 + 핀 그림. dotincorp.com 수상 구역 문장 -->
  <section class="aura lb-inc" aria-labelledby="incTitle">
    <div class="rail pdx-intro is-split">
      <div class="pdx-intro-in">
        <div class="st">
          <span class="chip-o">Award for Inclusive Motion Technology</span>
          <h2 id="incTitle" class="head" data-words>시각장애인을 위해 탄생한 닷의 액추에이터 혁신이, 이제 휴머노이드에 이식되어 세상을 어루만집니다.</h2>
          <p class="body">상처 없이 부드럽고 단단하게 사물을 쥐어내는 하드웨어 기술력은 장애인과 노약자 등 사회적 약자를 더욱 섬세하고 안전하게 돕는 포용적 로봇 기술(Inclusive Robotics)의 시대를 엽니다. 세계 무대에서 인정받은 차세대 액추에이터로 모두를 위한 더 따뜻한 내일을 향해 움직임을 시작합니다.</p>
        </div>
        <div class="acc-box lb-pin up">{PIN}</div>
      </div>
    </div>
  </section>

  <section class="sol-end" id="contact" aria-labelledby="endTitle">
    <div class="end media">
      <div class="copy">
        <h2 id="endTitle">협력의 시작</h2>
        <p>로보틱스의 마지막 퍼즐, 닷의 액추에이터 기술로 완성하십시오.</p>
        <div class="actions"><a class="btn btn-light" href="contact.html?type=dev">협력 및 도입 문의</a><a class="btn btn-ghost" href="contact.html?type=b2b">프로젝트 문의</a></div>
        <span class="contact">TEL 02-864-1113 · FAX 02-864-1989</span>
      </div>
      <img class="end-bg lb-end-bg" src="assets/rb-lab-v4.webp" alt="" aria-hidden="true" loading="lazy" width="1600" height="1600">
      <div class="end-blur" aria-hidden="true"></div>
      <div class="end-shade" aria-hidden="true"></div>
    </div>
  </section>
'''
# 12/17: 지금 lab.html 과 같게 — 랩은 scale.css(숫자 띠)를 쓰지 않음 · 아이콘 스프라이트(icon-sprite.js)는 문서 안에
HEAD = re.sub(r'<link rel="stylesheet" href="assets/scale\.css\?v=[^"]*">\n?', '', HEAD)
if 'icon-sprite.js' not in FOOT: FOOT = FOOT.replace('<script src="assets/mega.js', '<script src="assets/icon-sprite.js?v=1216a" defer></script>\n<script src="assets/mega.js', 1)
out = HEAD + MAIN + FOOT
open(ROOT + 'lab.html', 'w', encoding='utf-8').write(out)
print('lab ok', len(out))
