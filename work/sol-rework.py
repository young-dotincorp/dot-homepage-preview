# 공공·교육 기관(solutions.html) 다시 짜기 — 12/17 대표님(«적용사례처럼 강약 · 짜임새, 찍어내기 말고 섹션마다 디테일, 다이나믹하지만 절제되고 정갈하게»)
#   참고: TwelveLabs /solutions/news-and-broadcasting — 가운데 머리 + 번호 붙은 좌우 교차 행(왼쪽 세로선 글 | 그림 카드, 띠 바탕 교차) ·
#         어두운 숫자 띠(둥근 판 안 칸 나눔) · Tactile Worlds 쪽 «왼쪽 글을 내리면 오른쪽 그림이 바뀌는» 고정 무대
#   순서(강약): 첫 화면(밝음) → 영상(어두움) → 함께하는 곳(밝음) → 컨설팅 네 단계(교차 띠, 선화) → 숫자 띠(어두움) → 나라별 사례(흰 · 고정 무대) → 마무리(어두움)
#   옛 사진 띠(ticker)와 모나크 이야기 블록은 나라별 사례로 합침(같은 쪽 사진 되풀이 없음 · 미국 = 모나크 관계도)
#   다시 돌려도 같음: 이미 바뀐 쪽이면 원본(git HEAD 의 solutions.html)에서 다시 시작하지 않고, 표시(<!-- sol-rework -->)를 보고 건너뜀
#   python3 work/sol-rework.py [--en 파일]  (영어 판은 같은 짜임을 영어로 그려 i18n 열쇠를 뽑을 때만)
import html, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
C = {}
exec(open(os.path.join(ROOT, 'work', 'sol-content.py'), encoding='utf-8').read(), C)
e = html.escape
V = '1217c'
TAB = '/tmp/claude-0/s/547966584017/scratchpad/tab/package/icons/outline/'
_IC = {}
def tb(n, w=20):
    if n not in _IC:
        s = open(TAB + n + '.svg', encoding='utf-8').read()
        _IC[n] = ''.join(f'<path d="{d}"/>' for d in re.findall(r' d="([^"]+)"', s) if d != 'M0 0h24v24H0z')
    return f'<svg aria-hidden="true" class="ti" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{_IC[n]}</svg>'

STEP_IC = ['search', 'world', 'school', 'chart-bar']
ALT_STEP = {'ko': ['사전 진단 그림: 정책·예산·디지털 격차 진단에서 정책, 예산, 기기 현황, 교사 역량, 학습자, 격차 여섯 항목으로 나뉘는 선 그림',
                   '현지화 전략 수립 그림: 지구본에서 현지 커리큘럼·문화 맞춤을 거쳐 점자 문서로 이어지는 선 그림',
                   '연수 및 실행 그림: 교사 연수·현장 밀착 지원 아래 핀 격자에 삼각형이 올라온 선 그림',
                   '성과 관리 및 제도화 그림: 교육 성과 데이터 막대그래프가 정책 반영·예산 편성·제도화로 이어지는 선 그림'],
            'en': ['Needs assessment illustration: a line drawing that branches from policy, budget and digital-divide assessment into six items — policy, budget, devices, teacher capacity, learners and gaps',
                   'Localization strategy illustration: a line drawing from a globe through local curriculum and culture to a braille document',
                   'Training and rollout illustration: a line drawing of a triangle raised on a pin grid under teacher training and on-site support',
                   'Outcome tracking and policy illustration: a line drawing of a bar chart of learning outcomes leading to policy, budget and institutionalization']}


def approach(lang, flow=None):
    P = C['APPROACH'][lang]
    rows = ''
    for i, (t, d, tags) in enumerate(P['steps']):
        img = C['STEPIMG'][i] + ('.webp?v=1204b' if lang == 'ko' else '-en.webp?v=1215a')
        rows += f'''
      <li class="ap-row{' is-alt' if i % 2 else ''}">
        <div class="rail ap-in">
          <div class="ap-txt up"><span class="ap-no"><span class="ic">{tb(STEP_IC[i], 18)}</span>0{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p><ul class="ap-tags">{''.join(f'<li>{e(x)}</li>' for x in tags)}</ul></div>
          <figure class="ap-fig up"><img src="assets/{img}" alt="{e(ALT_STEP[lang][i])}" loading="lazy" decoding="async" width="1200" height="800"></figure>
        </div>
      </li>'''
    return f'''<section class="ap" id="approach" aria-labelledby="apTitle">
    <div class="rail ap-head"><span class="chip-o">{e(P['chip'])}</span><h2 id="apTitle" class="fx-sweep fx-once" data-words>{e(P['h'])}</h2><p>{e(P['p'])}</p></div>
    <ol class="ap-list">{rows}
    </ol>
  </section>'''


def monarch(lang):
    # 미국 사례 그림 — 위 세 곳(함께 만든 곳)의 선이 가운데 모나크로 모이고, 아래 세 곳(넓어지는 곳)으로 차례로 퍼짐. .on 이 되면 그려짐(CSS)
    M = C['MONARCH'][lang]
    xs = [140, 350, 560]
    top_ic = ['braille', 'users', 'school']; bot_ic = ['map-pin', 'route', 'world']
    lines = ''.join(f'<path class="mn-up" style="--i:{i}" pathLength="1" d="M{x} 138 C{x} 220 350 200 350 262"/>' for i, x in enumerate(xs))
    lines += ''.join(f'<path class="mn-dn" style="--i:{i}" pathLength="1" d="M350 338 C350 390 {x} 360 {x} 428"/>' for i, x in enumerate(xs))
    flows = ''.join(f'<path class="mn-flow" style="--i:{i}" d="M350 338 C350 390 {x} 360 {x} 428"/>' for i, x in enumerate(xs))
    chips = ''.join(f'<span class="mn-chip mn-t{" is-dot" if i == 0 else ""}" style="--x:{x / 7}%;--y:{108 / 6}%;--i:{i}">{tb(top_ic[i], 18)}{e(n)}</span>' for i, (x, n) in enumerate(zip(xs, M['partners'])))
    chips += ''.join(f'<span class="mn-chip mn-b" style="--x:{x / 7}%;--y:{456 / 6}%;--i:{i}">{tb(bot_ic[i], 18)}{e(n)}</span>' for i, (x, n) in enumerate(zip(xs, M['dests'])))
    return (f'<div class="mn" role="img" aria-label="{e(M["aria"])}">'
            f'<span class="mn-lab mn-lab-t">{e(M["top"])}</span><span class="mn-lab mn-lab-b">{e(M["bot"])}</span>'
            f'<svg class="mn-svg" viewBox="0 0 700 600" preserveAspectRatio="none" aria-hidden="true">{lines}{flows}</svg>'
            f'{chips}<span class="mn-core">{tb("device-tablet", 28)}<b>Monarch</b><small>{e(M["core"])}</small></span></div>')


def stats(lang):
    P = C['STATS'][lang]
    cells = ''.join(f'<li class="up"><b><span class="n">{e(n)}</span><small>{e(u)}</small></b><span class="d">{e(d)}</span></li>' for n, u, d in P['items'])
    return f'''<section class="sol-st" data-tone="dark" aria-labelledby="stTitle">
    <div class="rail">
      <div class="st-head"><h2 id="stTitle" data-words>{e(P['h'])}</h2><p>{e(P['p'])}</p></div>
      <ul class="st-board">{cells}</ul>
    </div>
  </section>'''


def cases(lang, flow):
    P = C['CASES'][lang]
    rows, stage, dots = '', '', ''
    for i, (k, name, en, t, d, tags) in enumerate(P['rows']):
        if k == 'us':
            fig = f'<figure class="sc-fig is-map">{monarch(lang)}</figure>'
            sfig = f'<figure class="sc-fig is-map" data-k="{k}">{monarch(lang)}</figure>'
        else:
            src, w, h = C['PHOTO'][k]
            fig = f'<figure class="sc-fig"><img src="{src}" alt="{e(C["ALT"][lang][k])}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>'
            sfig = f'<figure class="sc-fig" data-k="{k}"><img src="{src}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>'
        rows += f'''
        <article class="sc-row" id="case-{k}" data-k="{k}" aria-labelledby="sc-{k}">
          <span class="sc-k"><span class="n">0{i + 1}</span>{e(name)}</span>
          <h3 id="sc-{k}">{e(t)}</h3>
          <p>{e(d)}</p>
          <ul class="sc-tags">{''.join(f'<li>{e(x)}</li>' for x in tags)}</ul>
          {fig}
        </article>'''
        stage += sfig
        dots += f'<li data-k="{k}"><span class="n">0{i + 1}</span>{e(name)}</li>'
    return f'''<section class="sc" id="cases" aria-labelledby="scTitle">
    <div class="rail">
      <div class="split sc-head"><div><span class="chip-o">{e(P['chip'])}</span><h2 id="scTitle" data-words>{e(P['h'])}</h2></div><p class="lined">{e(P['p'])}</p></div>
      <div class="sc-body">
        <div class="sc-rows">{rows}
        </div>
        <div class="sc-stage" aria-hidden="true">
          <div class="sc-pin">{stage}<ol class="sc-dots">{dots}</ol></div>
        </div>
      </div>
    </div>
  </section>'''


def rework(h, lang='ko'):
    if '<!-- sol-rework -->' in h and lang == 'ko':
        print('이미 바뀜 — 건너뜀'); return h
    # 모나크 관계도(그대로 옮김)
    a = h.index('<figure class="flowmap"'); b = h.index('</figure>', a) + len('</figure>')
    flow = h[a:b]
    def cut(cls):
        nonlocal h
        a = h.index(f'<section class="{cls}"'); b = h.index('</section>', a) + len('</section>')
        h = h[:a] + '@@' + cls + '@@' + h[b:]
    for cls in ('wf aura', 'stats', 'gp aura'):
        cut(cls)
    h = h.replace('@@wf aura@@', '<!-- sol-rework -->\n  ' + approach(lang))
    h = h.replace('@@stats@@', stats(lang))
    h = h.replace('@@gp aura@@', cases(lang, flow))
    # 마무리 제목 손 줄바꿈 없앰
    h = re.sub(r'(<h2 id="endTitle">[^<]*)<br>', r'\1 ', h)
    # 이 쪽 CSS · 스크립트
    if 'assets/sol.css' not in h:
        h = h.replace('</head>', f'<link rel="stylesheet" href="assets/sol.css?v={V}">\n</head>', 1)
    if 'assets/sol-cases.js' not in h:
        h = h.replace('</body>', f'<script src="assets/sol-cases.js?v={V}" defer></script>\n</body>', 1)
    return h


if __name__ == '__main__':
    p = os.path.join(ROOT, 'solutions.html')
    if len(sys.argv) > 2 and sys.argv[1] == '--en':
        src = open(p, encoding='utf-8').read()
        import subprocess
        base = open(os.path.join(ROOT, '..', 'sol-base.html'), encoding='utf-8').read()   # rework 전 원본(scratchpad/sol-base.html)
        open(sys.argv[2], 'w', encoding='utf-8').write(rework(base, 'en'))
    else:
        src = open(p, encoding='utf-8').read()
        out = rework(src)
        open(p, 'w', encoding='utf-8').write(out)
        print('solutions.html 다시 짬')
