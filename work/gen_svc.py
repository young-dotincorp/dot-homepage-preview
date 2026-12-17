# 소프트웨어 상세 세 쪽 — veronica.html · apps.html · ai.html (12/17 HP-next 2-2 ④)
#   옛 dotincorp.com /service/veronica · dot-apps(+translate) · ai 를 우리 디자인 시스템으로 다시 짠 쪽. 문장은 work/svc-content.py.
#   업계 비교: Apple(앱마다 한 쪽 — 첫 화면 한 문장 → 기능 둘셋 → 쓰는 장면 → 다운로드) · Microsoft Copilot/Seeing AI(말로 부탁하는 예시를 크게)
#     · Google for Education(협업 사례 한 덩어리 + 기술 네 가지) → 세 쪽 모두 «무엇 → 어떻게 → 어디에» 순서, 마지막은 함께 보면 좋은 것 + 마무리 띠
#   강약: 밝은(.aura 첫 화면) → 흰(기능) → 어두운 띠(.night) → 그라데이션/흰 → 함께 보면 좋은 것 → 핀 격자 마무리
#   사진: 옛 사이트 사진은 아직 못 받음(내려받기 막힘) → 이미 가진 것(sol-apps · logo_google)과 핀 그림(.pinart)만. 같은 사진 되풀이 없음
#   python3 work/gen_svc.py && python3 work/sync-all.py
import html, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'work'))
C = {}
exec(open(os.path.join(ROOT, 'work', 'svc-content.py'), encoding='utf-8').read(), C)
import i18n_extract as X
import gen_hub as H
e = html.escape
V = '1217d'
TAB = '/tmp/claude-0/s/547966584017/scratchpad/tab/package/icons/outline/'

src = open(os.path.join(ROOT, 'dotpadx.html'), encoding='utf-8').read()
HEAD0 = src[:src.index('<main')]
TAIL = src[src.index('</main>'):]
TAIL = TAIL[:TAIL.index('<script src="assets/site.js')] + '<script src="assets/site.js?v=1215e" defer></script>\n<script src="assets/footer.js?v=1208a" defer></script>\n<script src="assets/mega.js?v=1217b" defer></script>\n</body>\n</html>\n'
HEAD0 = HEAD0.replace('<link rel="stylesheet" href="assets/product.css?v=1215b">', f'<link rel="stylesheet" href="assets/product.css?v=1215b"><link rel="stylesheet" href="assets/hub.css?v=1216a"><link rel="stylesheet" href="assets/svc.css?v={V}">', 1)
assert 'svc.css' in HEAD0

_IC = {}
def tb(n, w=24):   # Tabler 바깥선 아이콘(원본 SVG 경로 그대로)
    if n not in _IC:
        s = open(TAB + n + '.svg', encoding='utf-8').read()
        _IC[n] = ''.join(f'<path d="{d}"/>' for d in re.findall(r' d="([^"]+)"', s) if d != 'M0 0h24v24H0z')
    return f'<svg aria-hidden="true" class="ti" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{_IC[n]}</svg>'

ARR = '<svg aria-hidden="true" class="ti" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-right"/></svg>'
EXT = '<svg aria-hidden="true" class="ti" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-up-right"/></svg>'
NW = {'ko': '(새 창)', 'en': '(opens in a new window)'}
def xbtn(lang, label, h, cls='obtn'):
    return f'<a class="{cls}" href="{h}" target="_blank" rel="noopener">{e(label)} {EXT}<span class="sr">{NW[lang]}</span></a>'

# 베로니카 핀 그림 — 소프트웨어 쪽 두 갈래 카드에 쓰던 그림(마이크 → 화산 단면 핀) 그대로
sw = open(os.path.join(ROOT, 'software.html'), encoding='utf-8').read()
_a = sw.index('<svg class="pinart"'); PIN = sw[_a:sw.index('</svg>', sw.index('</foreignObject>', _a)) + 6]

# 함께 보면 좋은 것 — 이름 · 설명은 전체 메뉴 문구 그대로(※ Dot Apps · Dot AI 설명만 새로)
R = {
 'ko': {'veronica': ('베로니카', 'Veronica', '시각장애인을 위한 촉각 AI 에이전트', 'veronica.html', 'assets/veronica-iso.svg?v=1217a'),
        'apps': ('Dot Apps', 'Dot Apps', '촉각 그래픽을 만들고 보관하는 웹 도구', 'apps.html', 'assets/apps-iso.svg?v=1217b'),
        'ai': ('Dot AI', 'Dot AI', '모두를 위한 AI, 닷이 함께합니다.', 'ai.html', 'assets/ai-iso.svg?v=1217a'),
        'tw': ('Tactile Worlds', 'Tactile Worlds', '손끝으로 읽는 촉각 학습 자료 플랫폼', 'tactileworlds.html', 'assets/tw-iso.svg?v=1209b'),
        'sw': ('소프트웨어 전체', 'Software', '기관에는 베로니카, 개인에게는 내 AI', 'software.html', 'assets/dev-iso.svg')},
 'en': {'veronica': ('Veronica', 'Veronica', 'A tactile AI agent for blind and low-vision users', 'veronica.html', 'assets/veronica-iso.svg?v=1217a'),
        'apps': ('Dot Apps', 'Dot Apps', 'Web tools to make and keep tactile graphics', 'apps.html', 'assets/apps-iso.svg?v=1217b'),
        'ai': ('Dot AI', 'Dot AI', 'AI for All, by Dot.', 'ai.html', 'assets/ai-iso.svg?v=1217a'),
        'tw': ('Tactile Worlds', 'Tactile Worlds', 'A tactile learning platform you read with your fingertips', 'tactileworlds.html', 'assets/tw-iso.svg?v=1209b'),
        'sw': ('All software', 'Software', 'Veronica for institutions, your own AI for individuals', 'software.html', 'assets/dev-iso.svg')},
}
END = {'ko': ('차이를 느껴 보고, 직접 차이를 만드세요', '구매와 프로젝트 문의 모두 빠르게 답변드리겠습니다. 닷과 함께 다양한 프로젝트를 만들 수 있습니다.', [('구매 문의', 'contact.html?type=purchase'), ('프로젝트 문의', 'contact.html?type=b2b')]),
       'en': ('Feel the difference, then make one', 'We respond quickly to purchase and project inquiries. Let’s build something together with Dot.', [('Purchase inquiry', 'contact.html?type=purchase'), ('Project inquiry', 'contact.html?type=b2b')])}


def rel(lang, keys):
    out = ''
    for k in keys:
        t, kk, d, h, img = R[lang][k]
        ph = f'<span class="ph ill"><img src="{img}" alt="" loading="lazy"></span>' if img.startswith('assets/') else f'<span class="ph ic">{tb(img, 44)}</span>'
        out += f'<li><a href="{h}">{ph}<span class="k">{e(kk)}</span><b>{e(t)}</b><span class="d">{e(d)}</span><span class="go">{"자세히" if lang == "ko" else "Learn more"} {ARR}</span></a></li>'
    return f'''  <section class="rail pdx-rel" aria-labelledby="relTitle">
    <h2 id="relTitle">{'함께 보면 좋은 것' if lang == 'ko' else 'You may also like'}</h2>
    <ul>{out}</ul>
  </section>
'''


def hero(cls, hid, chip, h, p, extra=''):
    return f'''  <section class="ptitle aura sv-top {cls}" aria-labelledby="{hid}">
    <div class="rail pt-in">
      <div><span class="chip-o">{e(chip)}</span><h1 id="{hid}" data-words>{e(h)}</h1></div>
      <div class="r lined"><p>{e(p)}</p>{extra}</div>
    </div>
  </section>
'''


def head(lang, P, slug):
    hd = re.sub(r'<title>.*?</title>', f'<title>{e(P["title"])}</title>', HEAD0)
    return re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{e(P["desc"])}"', hd)


def end(lang, hid):
    et, ep, eb = END[lang]
    return H.CtaBand(hid, e(et), e(ep), eb, None)


def veronica(lang):
    P = C['V'][lang]
    pin = PIN.replace('“화산 단면을 그려 줘”', e(P['say']))
    two = ''.join(f'''<li><span class="sv-ic">{tb('microphone' if ic == 'mic' else 'hand-finger', 24)}</span><div><span class="sv-k">{e(k)}</span><h3>{e(t)}</h3><p>{e(pts[0])}</p></div></li>''' for ic, k, t, pts in P['two'])
    use = ''.join(f'<li class="up"><span class="lab">{e(k)}</span><b>{e(t)}</b><p>{e(d)}</p><span class="sv-m"><em>{e(m)}</em><small>{e(mc)}</small></span></li>' for k, t, d, m, mc in P['use'])
    ws = ''.join(f'<li class="up"><span class="no">{i:02d}</span><span class="uc-by">{e(k)}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (k, t, d) in enumerate(P['ws'], 1))
    lab = ''.join(f'<li class="up"><span class="ic">{tb(ic, 28)}</span><h3>{e(t)}</h3></li>' for ic, t in P['lab'])
    get = f'<div class="sv-get"><span class="sv-k">{e(P["on_k"])}</span><b>{e(P["on"])}</b>{xbtn(lang, P["dl"], C["STORE"], "btn btn-ink")}</div>'
    main = f'''<main id="main">
{hero('sv-vr', 'svTitle', P['chip'], P['h'], P['p'], get)}
  <!-- 말로 부탁하는 예(핀 그림) + 두 가지 — 목소리 · 손끝 -->
  <section class="rail sv-sec" id="agent" aria-labelledby="agTitle">
{H.SectionHead(e(P['two_chip']), 'agTitle', e(P['two_h']), e(P['two_p']), sweep='once')}
    <div class="sv-say up">
      <figure class="sv-pin">{pin}</figure>
      <div class="sv-say-b"><span class="sv-k">{e(P['say_k'])}</span><p class="sv-q">{e(P['say'])}</p><p>{e(P['say_p'])}</p>
        <ul class="sv-two">{two}</ul></div>
    </div>
  </section>

  <!-- 쓰는 장면 — 선생님 · 누구나(어두운 띠) -->
  <section class="night sv-dk" id="use" data-tone="dark" aria-label="{'쓰는 장면' if lang == 'ko' else 'How it is used'}">
    <ul class="stmt c2">{use}</ul>
  </section>

  <!-- 작업 공간 세 가지 -->
  <section class="aura sv-sec" id="workspace" aria-labelledby="wsTitle">
    <div class="rail">
{H.SectionHead(e(P['ws_chip']), 'wsTitle', e(P['ws_h']), e(P['ws_p']))}
      <ol class="pdx-ben-list c3 sv-ws">{ws}</ol>
    </div>
  </section>

  <!-- 실험실 -->
  <section class="rail sv-sec" id="lab" aria-labelledby="lbTitle">
{H.SectionHead(e(P['lab_chip']), 'lbTitle', e(P['lab_h']), e(P['lab_p']), sweep='once')}
    <ul class="sv-feat">{lab}</ul>
  </section>

{rel(lang, ['tw', 'apps', 'ai'])}
{end(lang, 'svEnd')}
'''
    return head(lang, P, 'veronica') + main + TAIL


def apps(lang):
    P = C['A'][lang]
    modes = f'<div class="sv-get"><span class="sv-k">{e(P["modes_k"])}</span><ul class="sv-chips">' + ''.join(f'<li>{e(m)}</li>' for m in P['modes']) + '</ul></div>'
    cards = ''.join(f'''<li class="sv-card up" id="{['canvas', 'public-drive', 'my-drive'][i]}"><span class="sv-ic">{tb(ic, 26)}</span><span class="prd-en">{e(en)}</span><h3>{e(n)}</h3><p class="sv-lead">{e(t)}</p><ul>{''.join(f'<li>{e(x)}</li>' for x in pts)}</ul>{xbtn(lang, P['more'], C['APPS'][u])}</li>''' for i, (u, ic, en, n, t, pts) in enumerate(P['apps']))
    stats = ''.join(f'<li class="up"><b>{e(n)}</b><p>{e(d)}</p></li>' for n, d in P['tr_stats'])
    feat = ''.join(f'<li class="up"><span class="ic">{tb(ic, 26)}</span><h3>{e(t)}</h3></li>' for ic, t in P['tr_feat'])
    steps = ''.join(f'<li class="up"><span class="lab">{i:02d} · {e(k)}</span><b>{e(t)}</b><p>{e(d)}</p></li>' for i, (k, t, d) in enumerate(P['tr_steps'], 1))
    main = f'''<main id="main">
{hero('sv-ap', 'svTitle', P['chip'], P['h'], P['p'], modes)}
  <section class="rail sv-sec sv-apps" id="apps" aria-labelledby="apTitle">
{H.SectionHead(e(P['ap_chip']), 'apTitle', e(P['ap_h']), e(P['ap_p']), sweep='once')}
    <figure class="sv-shot up"><img src="assets/sol-apps-cut.webp" alt="{e(P['img_alt'])}" loading="lazy" decoding="async" width="1600" height="784"></figure>
    <ul class="sv-cards c3">{cards}</ul>
  </section>

  <!-- 점자 번역기 — 옛 /service/translate. 번역 창은 아직 옛 사이트에서(도메인 연결 때 옮김) -->
  <section class="night sv-dk sv-tr" id="translate" data-tone="dark" aria-labelledby="trTitle">
    <div class="rail">
{H.SectionHead(e(P['tr_chip']), 'trTitle', e(P['tr_h']), e(P['tr_p']))}
      <ul class="stmt sv-stat">{stats}</ul>
      <ol class="stmt sv-tr-steps">{steps}</ol>
      <ul class="sv-feat on-dark">{feat}</ul>
      <div class="sv-tr-end"><p>{e(P['tr_end'])}</p>{xbtn(lang, P['tr_go'], C['TRANSLATOR'][lang])}</div>
    </div>
  </section>

{rel(lang, ['veronica', 'tw', 'ai'])}
{end(lang, 'svEnd')}
'''
    return head(lang, P, 'apps') + main + TAIL


def ai(lang):
    P = C['I'][lang]
    core = ''.join(f'<li class="up"><span class="no">{i:02d}</span><span class="sv-ic">{tb(ic, 26)}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (ic, t, d) in enumerate(P['core'], 1))
    jump = ''.join(f'<li><a href="#{a}"><span class="n">{i:02d}</span>{e(t)}<span class="ti">{tb('arrow-down', 18)}</span></a></li>' for i, (a, t) in enumerate(P['jump'], 1))
    flow = ''.join(f'<li><span class="sv-node">{tb(ic, 28)}</span><b>{e(n)}</b><small>{e(d)}</small></li>' for ic, n, d in P['flow'])
    gm = ''.join(f'<li><span class="sv-ic">{tb(ic, 24)}</span><div><span class="sv-k">{e(k)}</span><h4>{e(t)}</h4><p>{e(d)}</p></div></li>' for ic, k, t, d in P['gm'])
    im = ''.join(f'<li class="up"><span class="lab">{e(k)}</span><b>{e(t)}</b><p>{e(d)}</p></li>' for k, t, d in P['im'])
    main = f'''<main id="main">
{hero('sv-ai', 'svTitle', P['chip'], P['h'], P['p'], f'<nav class="sv-jump" aria-label="{e(P["jump_k"])}"><ol>{jump}</ol></nav>')}
  <section class="rail sv-sec" id="google" aria-labelledby="gTitle">
{H.SectionHead(e(P['g_chip']), 'gTitle', e(P['g_h']), e(P['g_p']), sweep='once')}
    <div class="sv-gm up">
      <figure class="sv-flow"><span class="sv-k">{e(P['flow_k'])}</span><ol>{flow}</ol></figure>
      <div><h3>{e(P['gm_h'])}</h3><ul class="sv-two">{gm}</ul></div>
    </div>
  </section>

  <section class="aura sv-sec" id="learn" aria-labelledby="lgTitle">
    <div class="rail">
{H.SectionHead(e(P['lg_chip']), 'lgTitle', e(P['lg_h']), e(P['lg_p']))}
      <ol class="pdx-ben-list sv-core">{core}</ol>
    </div>
  </section>

  <section class="night sv-dk" id="impact" data-tone="dark" aria-labelledby="imTitle">
    <div class="rail">
{H.SectionHead(e(P['im_chip']), 'imTitle', e(P['im_h']), e(P['im_p']))}
      <ul class="stmt">{im}</ul>
    </div>
  </section>

{rel(lang, ['veronica', 'apps', 'tw'])}
{end(lang, 'svEnd')}
'''
    return head(lang, P, 'ai') + main + TAIL


def page_keys(s):
    tree = X.Tree(s); segs = X.collect(tree, s); keys = X.keys_for(segs)
    return {k: s[a:b] for (a, b, kind, part, anchor), k in zip(segs, keys) if not part}


for name, fn in (('veronica', veronica), ('apps', apps), ('ai', ai)):
    ko, en = fn('ko'), fn('en')
    open(os.path.join(ROOT, name + '.html'), 'w', encoding='utf-8').write(ko)
    kk, ek = page_keys(ko), page_keys(en)
    miss = [k for k in kk if k not in ek]
    _p = os.path.join(ROOT, f'content/en/{name}.json')
    old = json.load(open(_p, encoding='utf-8')) if os.path.exists(_p) else {}   # 12/17: sync 가 넣은 칸(본문 바로 가기 등)의 영어를 지킨다
    ek = {k: ek[k] if k in ek and ek[k] != kk[k] else old.get(k, ek.get(k, kk[k])) for k in kk}   # 영어 판이 한국어 그대로인 칸도 기존 영어 우선
    with open(_p, 'w', encoding='utf-8') as f:
        json.dump(ek, f, ensure_ascii=False, indent=1); f.write('\n')
    print(name, '· 문구', len(kk), '· 영어 판에 없는 열쇠', miss[:6], '· 영어=한국어 칸', sum(1 for k in kk if ek[k] == kk[k]))
