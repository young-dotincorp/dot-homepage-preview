# 닷 패드(Dot Pad · DPA320A) 상세 dotpad.html — 12/17 G12. 옛 dotincorp.com/ko·en/product/pad 를 우리 제품 상세 틀로.
#   대표님 12/17: 남은 결정은 옛 사이트 기준으로 먼저 → 옛 사이트처럼 닷 패드 X 와 따로 쪽.
#   틀(닷 패드 X 와 같은 부품): 첫 화면(.pd-hero) → 큰 숫자 사양(.pd-spec) → 함께 쓰는 세 가지(어두운 띠 .night .stmt) → 사양 표(.pd-table)
#     → 사진이 촉각 그래픽이 되기까지(.aura 세 대 그림 + 번호 카드) → 쓰이는 곳(.idx 타일) → 자료와 지원(.qlinks) → 함께 보면 좋은 것 → 마무리(핀 격자, 같은 영상 되풀이 안 함)
#   문장: 옛 쪽 한·영 그대로 다듬음. ※ 쓰이는 곳 설명 네 줄 · 사진 변환 세 단계 · 머리 설명은 새 문장(옛 쪽은 이름만)
#   사진: 이미 가진 것만(prd-pad · pad-front-pro). 닷패드 그림은 손대지 않음.
#   python3 work/gen_dotpad.py && python3 work/sync-all.py
import html, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'work'))
import i18n_extract as X
import gen_hub as H
e = html.escape
TAB = '/tmp/claude-0/s/547966584017/scratchpad/tab/package/icons/outline/'

src = open(os.path.join(ROOT, 'dotpadx.html'), encoding='utf-8').read()
HEAD0 = src[:src.index('<main')]
HEAD0 = HEAD0.replace('<link rel="stylesheet" href="assets/product.css?v=1215b">',
                      '<link rel="stylesheet" href="assets/product.css?v=1215b"><link rel="stylesheet" href="assets/hub.css?v=1216a"><link rel="stylesheet" href="assets/svc.css?v=1217e">', 1)
HEAD0 = HEAD0.replace('<link rel="stylesheet" href="assets/scale.css?v=1216a">\n', '')
assert 'svc.css' in HEAD0
TAIL = src[src.index('</main>'):]
TAIL = TAIL[:TAIL.index('<script src="assets/site.js')] + '<script src="assets/site.js?v=1215e" defer></script>\n<script src="assets/footer.js?v=1208a" defer></script>\n<script src="assets/icon-sprite.js?v=1216a" defer></script>\n<script src="assets/mega.js?v=1217b" defer></script>\n</body>\n</html>\n'

_IC = {}
def tb(n, w=24):
    if n not in _IC:
        s = open(TAB + n + '.svg', encoding='utf-8').read()
        _IC[n] = ''.join(f'<path d="{d}"/>' for d in re.findall(r' d="([^"]+)"', s) if d != 'M0 0h24v24H0z')
    return f'<svg aria-hidden="true" class="ti" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{_IC[n]}</svg>'
ARR = '<svg aria-hidden="true" class="ti" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-right"/></svg>'

P = {
 'ko': dict(
  title='Dot Pad · Dot Inc. (시안)', desc='시각장애인을 위한 최초의 스마트 촉각 디스플레이 닷 패드. 300셀 촉각 그래픽과 20셀 점자를 닷 캔버스 · NVDA · VoiceOver와 함께 씁니다.',
  chip='Products · Dot Pad', h='Dot Pad', p='시각장애인을 위한 최초의 스마트 촉각 디스플레이입니다. 점자부터 그래픽, 데이터 시각화까지 손끝으로 한꺼번에 경험합니다.',
  buy='구매 문의', x='닷 패드 X 보기', hero_alt='책상 위 닷 패드 핀 화면에 두 손을 올리고, 옆에 세운 아이패드를 함께 쓰는 모습.',
  spec_h='닷 패드 핵심 사양', spec_alt='닷패드 정면. 위쪽에 60×40 핀으로 된 촉각 그래픽 영역, 가운데 버튼 6개, 아래쪽에 20셀 점자 디스플레이가 있다.',
  spec=[('촉각 그래픽 디스플레이', '300', '셀'), ('점자 디스플레이', '20', '셀'), ('무게 · 273.5 × 228.5 × 31 mm', '1.2', 'kg'), ('완충 시 사용 시간', '8~11', '시간')],
  w_chip='Works with', w_h='닷 패드와 함께 쓰는 세 가지', w_p='만들 때는 닷 캔버스, 윈도에서는 NVDA, 애플 기기에서는 VoiceOver와 연결합니다.',
  w=[('Dot Canvas', '닷 캔버스로 만들고 나눕니다', '다중 점자 · PDF · 이미지로 300셀과 20셀에 보일 콘텐츠를 만들고, 고치고, 저장하고, 공유합니다.'),
     ('NVDA', 'NVDA로 윈도를 탐색합니다', 'NV Access가 만든 NVDA의 음성과 점자 출력으로 윈도 앱을 살펴보고 다룹니다.'),
     ('VoiceOver', 'VoiceOver로 그림을 만집니다', '애플 스크린리더 VoiceOver와 연결해 그림 · 사진 · 아이콘 · 앱 모양을 촉각으로 출력합니다.')],
  t_chip='Specs', t_h='기능 소개', t_cap='닷 패드 사양',
  t=[('촉각 그래픽 디스플레이', '300셀 다중 점자 그래픽 디스플레이'), ('점자 디스플레이', '20셀 점자 디스플레이'), ('크기', '273.5 × 228.5 × 31 mm'),
     ('무게', '1.2 kg'), ('배터리', '내장 10,000 mAh / 3.7 V, 완충 시 8~11시간(사용량에 따라 다름)'), ('통신', '저전력 블루투스(BLE) 5.0'),
     ('함께 쓰는 소프트웨어', '닷 캔버스 · NVDA · VoiceOver')],
  f_h='그림과 점자를 한 기기에서', f_p='위쪽 300셀 핀 화면은 그림을, 아래쪽 20셀 점자 줄은 글을 보여 줍니다.', vctl='배경 영상 멈춤',
  c_chip='Dot Image', c_h='사진이 촉각 그래픽이 되기까지', c_p='닷 AI 엔진이 사진과 이미지를 닷 패드 해상도에 맞춘 촉각 그래픽으로 바꿉니다.',
  c=[('Upload', '사진 올리기', '확인하고 싶은 사진이나 이미지를 올립니다.'), ('Analyze', 'AI 분석', '닷 AI 엔진이 윤곽과 구조를 분석합니다.'),
     ('Tactile', '촉각 그래픽', '닷 패드 해상도에 맞춰 손끝에 올라옵니다.')],
  c_go='Tactile Worlds에서 해 보기', c_alt='닷 패드 세 대의 핀 화면에 각각 분수 1/2, 주가 차트, 글자 a가 촉각 그래픽으로 올라와 있습니다.',
  u_chip='Use cases', u_h='닷 패드가 쓰이는 곳', u_p='닷 캔버스에서 만든 촉각 콘텐츠를 교실에서, 일터에서, 일상에서 만집니다.',
  u=[('교육', '수업의 그림 · 도표 · 지도를 손끝으로 읽습니다.'), ('재활', '점자 익히기와 촉각 탐색 훈련에 씁니다.'),
     ('고용', '문서와 화면을 여러 줄 점자로 읽으며 일합니다.'), ('일상', '사진 · 그림 · 앱 화면을 만져서 확인합니다.')],
  q_h='자료와 지원', q=[('사용 설명서 · 보증서', 'support.html#s-res'), ('자주 묻는 질문', 'support.html#s-faq'), ('제품 구매처', 'partners.html#resellers')],
  rel_h='함께 보면 좋은 것', more='자세히',
  rel=[('dotpadx.html', 'assets/prd-padx.webp', 'Dot Pad X', '닷패드 X', '300셀 촉각 그래픽과 20셀 점자 디스플레이'),
       ('tactileworlds.html', 'assets/tw-iso.svg?v=1209b', 'Tactile Worlds', 'Tactile Worlds', '촉각 그래픽을 찾고 만들고 나누는 곳'),
       ('developers.html', 'assets/dev-iso.svg?v=1209b', 'Developers', '개발자 허브', '연결 방식과 데이터 형식 안내')],
  e_h='차이를 느껴 보고, 직접 차이를 만드세요', e_p='구매와 시연, 기관 도입은 닷이 빠르게 답변합니다.', e_b=[('구매 문의', 'contact.html?type=purchase'), ('제품 구매처', 'partners.html#resellers')],
 ),
 'en': dict(
  title='Dot Pad · Dot Inc. (draft)', desc='Dot Pad, the world’s first smart tactile display for the visually impaired. A 300-cell tactile graphic display and 20-cell braille, used with Dot Canvas, NVDA and VoiceOver.',
  chip='Products · Dot Pad', h='Dot Pad', p='The world’s first smart tactile display for the visually impaired. Experience braille, graphics and data visualization together at your fingertips.',
  buy='Purchase inquiry', x='See Dot Pad X', hero_alt='Two hands on the pin display of a Dot Pad on a desk, used together with an iPad standing beside it.',
  spec_h='Dot Pad key specs', spec_alt='Front of Dot Pad: a tactile graphics area of 60×40 pins at the top, six buttons in the middle and a 20-cell braille display at the bottom.',
  spec=[('Tactile graphic display', '300', 'cells'), ('Braille display', '20', 'cells'), ('Weight · 273.5 × 228.5 × 31 mm', '1.2', 'kg'), ('On a full charge', '8–11', 'hours')],
  w_chip='Works with', w_h='Three ways to use Dot Pad', w_p='Create with Dot Canvas, explore Windows with NVDA, and connect to Apple devices with VoiceOver.',
  w=[('Dot Canvas', 'Create and share with Dot Canvas', 'Use multi-line braille, PDFs and images to create, edit, save and share content for the 300-cell and 20-cell displays.'),
     ('NVDA', 'Explore Windows with NVDA', 'With speech and braille output from NV Access’s NVDA, explore and manage Windows applications.'),
     ('VoiceOver', 'Touch images with VoiceOver', 'Connect Apple’s VoiceOver screen reader to output images, photos, icons and apps as tactile information.')],
  t_chip='Specs', t_h='Product Specifications', t_cap='Dot Pad specifications',
  t=[('Tactile graphic display', '300-cell multi-braille graphic display'), ('Braille display', '20-cell braille display'), ('Dimensions', '273.5 × 228.5 × 31 mm'),
     ('Weight', '1.2 kg'), ('Battery', 'Built-in 10,000 mAh / 3.7 V, 8–11 hours on a full charge (varies by usage)'), ('Communication', 'Low-energy Bluetooth (BLE) 5.0'),
     ('Works with', 'Dot Canvas · NVDA · VoiceOver')],
  f_h='Graphics and braille in one device', f_p='The 300-cell pin display shows images, and the 20-cell braille line below shows text.', vctl='Pause background video',
  c_chip='Dot Image', c_h='From photo to tactile graphic', c_p='Dot’s AI engine converts photos and images into tactile graphics optimized for Dot Pad’s resolution.',
  c=[('Upload', 'Upload a photo', 'Upload the photo or image you want to explore.'), ('Analyze', 'AI analysis', 'Dot’s AI engine analyzes outlines and structure.'),
     ('Tactile', 'Tactile graphic', 'It rises under your fingertips at Dot Pad’s resolution.')],
  c_go='Try it on Tactile Worlds', c_alt='Three Dot Pads showing tactile graphics on their pin displays: the fraction 1/2, a stock chart and the letter a.',
  u_chip='Use cases', u_h='Where Dot Pad is used', u_p='Touch tactile content made in Dot Canvas in classrooms, at work and in daily life.',
  u=[('Education', 'Read lesson images, diagrams and maps by touch.'), ('Rehabilitation', 'Practice braille and tactile exploration.'),
     ('Employment', 'Work with documents and screens in multi-line braille.'), ('Daily life', 'Check photos, pictures and app screens by touch.')],
  q_h='Resources and support', q=[('User manuals · warranty', 'support.html#s-res'), ('FAQ', 'support.html#s-faq'), ('Where to buy', 'partners.html#resellers')],
  rel_h='You may also like', more='Learn more',
  rel=[('dotpadx.html', 'assets/prd-padx.webp', 'Dot Pad X', 'Dot Pad X', 'A 300-cell tactile graphic display and 20-cell braille display'),
       ('tactileworlds.html', 'assets/tw-iso.svg?v=1209b', 'Tactile Worlds', 'Tactile Worlds', 'Find, make and share tactile graphics'),
       ('developers.html', 'assets/dev-iso.svg?v=1209b', 'Developers', 'Developer Hub', 'Connection methods and data formats')],
  e_h='Feel the difference, then make one', e_p='Dot responds quickly to purchase, demo and institutional inquiries.', e_b=[('Purchase inquiry', 'contact.html?type=purchase'), ('Where to buy', 'partners.html#resellers')],
 ),
}


def page(lang):
    p = P[lang]
    spec = ''.join(f'<div class="up"><dt>{e(a)}</dt><dd><b>{e(b)}</b><span>{e(c)}</span></dd></div>' for a, b, c in p['spec'])
    w = ''.join(f'<li class="up"><span class="lab">{e(k)}</span><b>{e(t)}</b><p>{e(d)}</p></li>' for k, t, d in p['w'])
    rows = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in p['t'])
    steps = ''.join(f'<li class="up"><span class="no">{i:02d}</span><span class="uc-by">{e(k)}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (k, t, d) in enumerate(p['c'], 1))
    tiles = ''.join(f'<div class="tile up"><span class="chip-o">{i:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(p['u'], 1))
    rel = ''.join(f'<li><a href="{h}"><span class="ph ill"><img src="{img}" alt="" loading="lazy"></span><span class="k">{e(en)}</span><b>{e(n)}</b><span class="d">{e(d)}</span><span class="go">{e(p["more"])} {ARR}</span></a></li>' for h, img, en, n, d in p['rel'])
    hd = re.sub(r'<title>.*?</title>', f'<title>{e(p["title"])}</title>', HEAD0)
    hd = hd.replace('<meta name="robots" content="noindex,nofollow">', f'<meta name="robots" content="noindex,nofollow">\n<meta name="description" content="{e(p["desc"])}">', 1)
    main = f'''<main id="main">
  <!-- 제품 첫 화면 — 닷 패드 X 와 같은 짜임(왼쪽 제품 사진 · 오른쪽 이름 + 한 줄 + 버튼). 옛 /product/pad -->
  <section class="pd-hero" aria-labelledby="pdTitle">
    <div class="rail pd-hero-in">
      <figure class="pd-shot"><img src="assets/with-ipad.webp" alt="{e(p["hero_alt"])}" width="1920" height="1080" fetchpriority="high"></figure>
      <div class="pd-copy">
        <span class="chip-o">{e(p["chip"])}</span>
        <h1 id="pdTitle" data-words>{e(p["h"])}</h1>
        <p>{e(p["p"])}</p>
        <div class="actions"><a class="pbtn" href="contact.html?type=purchase">{e(p["buy"])} {ARR}</a><a class="obtn" href="dotpadx.html">{e(p["x"])} {ARR}</a></div>
      </div>
    </div>
  </section>

  <section class="rail pd-spec" aria-labelledby="specTitle">
    <div class="pd-spec-img"><img src="assets/pad-front-pro.webp" alt="{e(p["spec_alt"])}" width="1600" height="1345" loading="lazy"></div>
    <div class="pd-spec-list">
      <h2 id="specTitle" class="sr">{e(p["spec_h"])}</h2>
      <dl>{spec}</dl>
    </div>
  </section>

  <!-- 함께 쓰는 세 가지 — 어두운 띠(강약) -->
  <section class="night sv-dk" id="works" data-tone="dark" aria-labelledby="wTitle">
    <div class="rail">
{H.SectionHead(e(p["w_chip"]), 'wTitle', e(p["w_h"]), e(p["w_p"]))}
      <ul class="stmt">{w}</ul>
    </div>
  </section>

  <section class="rail pd-table" aria-labelledby="tblTitle">
    <div class="split sec-split pd-table-in">
      <div><span class="chip-o">{e(p["t_chip"])}</span><h2 id="tblTitle" data-words>{e(p["t_h"])}</h2></div>
      <table>
        <caption class="sr">{e(p["t_cap"])}</caption>
        <tbody>{rows}</tbody>
      </table>
    </div>
  </section>

  <!-- 제품 무대 영상(12/17) — 닷 패드 X 의 .media.pd-film 과 같은 부품. 회사 CG 렌더(dotpad-showcase) 중 한 장면을 앞뒤로 이어 7초 반복(잘라 붙이기만, 그림 수정 없음) -->
  <section class="media pd-film dp-stage" data-tone="dark" aria-labelledby="filmTitle">
    <video src="assets/dotpad-stage.mp4" poster="assets/dotpad-stage-poster.jpg" muted loop playsinline preload="none" data-auto aria-hidden="true"></video>
    <div class="pd-film-shade" aria-hidden="true"></div>
    <div class="rail pd-film-copy">
      <h2 id="filmTitle">{e(p["f_h"])}</h2>
      <p>{e(p["f_p"])}</p>
    </div>
    <button class="vctl" type="button" aria-label="{e(p["vctl"])}"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" class="ti"><use href="assets/icons.svg?v=1209a#i-player-pause"/></svg></button>
  </section>

  <section class="aura sv-sec" id="image" aria-labelledby="cTitle">
    <div class="rail">
{H.SectionHead(e(p["c_chip"]), 'cTitle', e(p["c_h"]), e(p["c_p"]), sweep='once')}
      <figure class="sv-shot dp-shot up"><img src="assets/sol-pads.webp" alt="{e(p["c_alt"])}" width="1600" height="791" loading="lazy" decoding="async"></figure>
      <ol class="pdx-ben-list c3 sv-ws">{steps}</ol>
      <p class="dp-go"><a class="obtn" href="tactileworlds.html">{e(p["c_go"])} {ARR}</a></p>
    </div>
  </section>

  <section class="rail idx pd-who" id="uses" aria-labelledby="uTitle">
    <div class="idx-head"><span class="chip-o">{e(p["u_chip"])}</span><h2 id="uTitle" data-words>{e(p["u_h"])}</h2><p>{e(p["u_p"])}</p></div>
    <div class="idx-body">{tiles}</div>
  </section>

{H.QLinks('qTitle', e(p["q_h"]), p["q"])}

  <section class="rail pdx-rel" aria-labelledby="relTitle">
    <h2 id="relTitle">{e(p["rel_h"])}</h2>
    <ul>{rel}</ul>
  </section>

{H.CtaBand('pEnd', e(p["e_h"]), e(p["e_p"]), p["e_b"], None)}
'''
    return hd + main + TAIL


def page_keys(s):
    tree = X.Tree(s); segs = X.collect(tree, s); keys = X.keys_for(segs)
    return {k: s[a:b] for (a, b, kind, part, anchor), k in zip(segs, keys) if not part}


if __name__ == '__main__':
    ko, en = page('ko'), page('en')
    open(os.path.join(ROOT, 'dotpad.html'), 'w', encoding='utf-8').write(ko)
    kk, ek = page_keys(ko), page_keys(en)
    assert list(kk) == list(ek), [k for k in kk if k not in ek]
    ref_ko = json.load(open(os.path.join(ROOT, 'content/ko/dotpadx.json'), encoding='utf-8'))
    ref_en = json.load(open(os.path.join(ROOT, 'content/en/dotpadx.json'), encoding='utf-8'))
    back = {v: ref_en[k] for k, v in ref_ko.items() if ref_en.get(k)}
    out = {k: (back.get(kk[k], ek[k]) if ek[k] == kk[k] else ek[k]) for k in kk}
    json.dump(out, open(os.path.join(ROOT, 'content/en/dotpad.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(ROOT, 'content/en/dotpad.json'), 'a').write('\n')
    print('dotpad · 문구', len(kk), '· 영어에 한글 남음', [k for k in out if re.search('[가-힣]', out[k])][:10])
