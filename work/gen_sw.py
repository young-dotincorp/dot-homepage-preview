# Software(software.html) — 두 갈래: 기관 = 베로니카 / 개인 = Tactile Worlds + 내 AI.
# 머리·메뉴·바닥·공용 모듈·핀 그림은 gen_np.py 앞부분을 그대로 쓴다. 새 문구는 대표님 확인 필요(※).
# 「할 수 있는 일」은 지금 실제로 되는 MCP 도구만 적는다(촉각 놀이 · 사진 변환은 아직 아님 → 넣지 않음).
import json, re
ROOT = '/home/claude/hp/'
src = open(ROOT + 'work/gen_np.py', encoding='utf-8').read()
exec(src[:src.index('# 5) 구매처')])          # HEAD/TOP/FOOT · page() · ti/IC · shape/pinart · BIZ · sol(=solutions.html)

# 핀 그림 'chart' — Tactile Worlds MCP create_chart 가 실제로 낸 60×40 결과(월~금 막대 + 점자 이름표)
CHART60 = json.load(open('/tmp/claude-0/s/547966584017/scratchpad/chart60.json'))['rows']
_shape = shape
def shape(kind):
    if kind == 'chart':
        return {(x, y) for y, row in enumerate(CHART60) for x, v in enumerate(row) if v == '1'}
    return _shape(kind)
IC['msg'] = ['M8 9h8', 'M8 13h6', 'M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12z']
IC['plug'] = ['M9.785 6l8.215 8.215l-2.054 2.054a5.81 5.81 0 1 1 -8.215 -8.215l2.054 -2.054z', 'M4 20l3.5 -3.5', 'M15 4l-3.5 3.5', 'M20 9l-3.5 3.5']
IC['files'] = ['M15 3v4a1 1 0 0 0 1 1h4', 'M18 17h-7a2 2 0 0 1 -2 -2v-10a2 2 0 0 1 2 -2h4l5 5v7a2 2 0 0 1 -2 2z', 'M16 17v2a2 2 0 0 1 -2 2h-7a2 2 0 0 1 -2 -2v-10a2 2 0 0 1 2 -2h2']

# 1) 두 갈래 — partners 의 wf-card 모듈 그대로
PATHS = [
 ('베로니카', 'volcano', 'mic', '“화산 단면을 그려 줘”', '기관 · 시설',
  BIZ[1][5],
  ['음성 우선', '사진·PDF → 촉각 그래픽', 'macOS · Windows · Android'], 'https://www.dotincorp.com/ko/service/veronica', '베로니카 살펴보기'),
 ('Tactile Worlds + 내 AI', 'chart', 'msg', '“요일별 걸음 수를 막대로”', '개인 · 가정',
  '지금 쓰는 AI(ChatGPT, Claude, Gemini, Codex)에 Tactile Worlds를 연결하세요. 말로 부탁하면 수업자료를 촉각 그림과 점자 쪽으로 바꿔 내 Tactile Studio에 저장하고, 닷 패드에 바로 띄웁니다.',
  ['연결 무료', 'Tactile Studio 저장', '닷 패드로 바로'], 'https://tactileworlds.com/ai', '내 AI로 쓰기 안내'),
]
wf = ''.join(f'<li class="wf-card glass up" style="--k:{i+1}"><div class="wf-txt"><span class="wf-no">0{i+1} · {kicker}</span><h3>{n}</h3><p>{d}</p><ul class="pts">' + ''.join(f'<li>{p}</li>' for p in pts) + f'</ul><a class="obtn" href="{href}" target="_blank" rel="noopener">{go} {EXT}</a></div><div class="wf-vis">{pinart(kind, icon, lab)}</div></li>' for i, (n, kind, icon, lab, kicker, d, pts, href, go) in enumerate(PATHS))

# 2) 내 AI로 할 수 있는 일 — 지금 되는 도구만(.idx + .tile)
CAN = [
 ('search', '자료 찾기', 'Tactile Image Bank의 촉각 그래픽과 Dot Library 도서를 찾고, 손끝으로 살피는 순서를 알려 줍니다.'),
 ('chart', '그림 · 그래프 그리기', '도형, 수식 그래프, 막대 · 꺾은선 차트를 핀 그림으로 그리고, 선 간격과 점자 이름표를 스스로 점검합니다.'),
 ('files', '수업자료 묶기', '그림 쪽과 점자 글 쪽을 섞어 20쪽까지 한 묶음으로 내 Tactile Studio에 저장합니다. 나만 보는 초안입니다.'),
 ('pad', '닷 패드에 띄우기', '열려 있는 Tactile Worlds 화면을 거쳐 닷 패드에 바로 보여 줍니다. 블루투스 · USB · Dot Connect Mate.'),
 ('book', '책 읽기', '무료 도서 본문을 점자 쪽으로 나눠 닷 패드로 한 쪽씩 읽습니다.'),
 ('msg', '말로 고치기', '“선을 더 굵게”, “이름표를 줄여 줘”처럼 대화로 고치고 같은 초안에 다시 저장합니다.'),
]
can = ''.join(f'<article class="tile up" style="transition-delay:{i*70}ms"><span class="tl-ic">{ti(IC[k], 22)}</span><h3>{t}</h3><p>{d}</p></article>' for i, (k, t, d) in enumerate(CAN))

# 3) 견주기 — 어두운 구역(강약)
ROWS = [
 ('누가', '학교 · 복지관 · 기관', '시각장애 학습자 · 부모님 · 선생님 개인'),
 ('부르는 법', '음성으로 “베로니카”', '지금 쓰는 AI 대화창에 글이나 말로'),
 ('바꾸는 자료', '사진 · 그림 · PDF', '글 · 수식 · 숫자 · 도형'),
 ('닷 패드', '베로니카 앱에서 바로', 'Tactile Worlds 화면을 거쳐 바로'),
]
cmp_rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in ROWS)

# 4) 연결 방법 — .nums
STEPS = [
 ('01', '연결 추가', 'AI 앱 설정의 연결(커넥터)에 주소를 넣습니다.<br><code>tactileworlds.com/mcp/me</code>'),
 ('02', '로그인 · 허용', 'Tactile Worlds에 로그인하고, 내 AI가 초안을 저장하고 닷 패드에 띄우도록 허용합니다.'),
 ('03', '말로 부탁하기', '<code>tactileworlds.com/dotpad</code>를 열어 닷 패드를 연결하고, “삼각형 넓이 수업자료를 3쪽으로 만들어 닷 패드에 보여 줘”처럼 말합니다.'),
]
steps = ''.join(f'<li><b>{n}</b><div><strong>{t}</strong><span>{d}</span></div></li>' for n, t, d in STEPS)
AIS = ['ChatGPT', 'Claude', 'Gemini CLI', 'Codex']
ais = ''.join(f'<li>{a}</li>' for a in AIS)

sw_css = """
.p-hero .rail{display:block;padding:clamp(56px,8vh,96px) 0 clamp(56px,8vh,96px)}
.p-hero .r{display:flex;flex-direction:column;align-items:flex-start;gap:28px}
.p-hero .r p{margin:0}
.p-biz{padding:0 0 clamp(80px,12vh,140px)}
.wf-card .pts{list-style:none;margin:24px 0 28px;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.wf-card .pts li{padding:8px 14px;border-radius:999px;background:rgba(255,255,255,.7);font-size:14px;color:var(--ink-2)}
.wf-card.glass{border-radius:var(--r-frame)}.wf-vis{border-radius:var(--r-card)}
.s-can .idx{padding:clamp(80px,12vh,140px) 0}
.s-can .tile{border-radius:var(--r-card)}
.s-can .tile h3{margin:8px 0 0;font:500 19px/1.35 var(--f-body);word-break:keep-all}
.s-can .tile p{margin:0;color:var(--ink-2);font-size:15px;word-break:keep-all}
.tl-ic{display:inline-flex;width:44px;height:44px;align-items:center;justify-content:center;border-radius:999px;background:rgba(255,255,255,.75);color:var(--ink)}
/* 어두운 견주기 — Tactile Worlds 페이지 .ask 와 같은 #1d1c1b */
.p-dark{position:relative;background:#1d1c1b;color:var(--on-night);overflow:hidden;isolation:isolate}
.p-dark::before{content:"";position:absolute;inset:-20% -10% auto;height:120%;z-index:-1;background:radial-gradient(40% 50% at 12% 10%,rgba(240,138,99,.2),transparent 70%),radial-gradient(40% 50% at 88% 30%,rgba(196,138,240,.18),transparent 70%)}
.p-dark .rail{border-color:rgba(255,255,255,.1)}
.s-cmp .rail{padding:clamp(80px,12vh,140px) 0}
.s-cmp .split p{color:rgba(243,244,242,.68)}
.cmp-wrap{padding:0 var(--g)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.p-dark h2{color:var(--on-night)}
.cmp{width:100%;table-layout:fixed;border-collapse:collapse;font-size:clamp(15px,1.15vw,17px)}
.cmp th,.cmp td{padding:clamp(18px,2.2vh,26px) clamp(12px,1.6vw,24px);text-align:left;vertical-align:top;border-top:1px solid rgba(255,255,255,.12);word-break:keep-all}
.cmp thead th{border-top:0;padding-top:0;font:500 13px/1.4 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:rgba(243,244,242,.56)}
.cmp thead th b{display:block;margin-top:8px;font:400 clamp(24px,2.2vw,32px)/1.15 var(--f-display);letter-spacing:-.015em;text-transform:none;color:var(--on-night)}
col.c1{width:20%}
.cmp tbody th{font-weight:500;color:rgba(243,244,242,.56)}
.cmp td:last-child,.cmp thead th:last-child{background:rgba(255,255,255,.04)}
.cmp thead th{padding-top:clamp(18px,2.2vh,26px)}
.s-how{padding:clamp(80px,12vh,140px) 0}
.s-how .nums li{justify-content:flex-start;gap:28px}
.s-how .nums div{display:flex;flex-direction:column;gap:10px}
.s-how .nums strong{font:500 19px/1.35 var(--f-body)}
.s-how code{font:500 14px/1.5 var(--f-mono);padding:2px 8px;border-radius:8px;background:rgba(14,17,19,.06);color:var(--ink)}
.ai-row{display:flex;flex-wrap:wrap;align-items:center;gap:16px;margin:clamp(32px,5vh,48px) var(--g) 0;padding-top:24px;border-top:1px solid rgba(14,17,19,.1);color:var(--ink-2)}
.ai-row ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.ai-row li{padding:8px 14px;border-radius:999px;background:rgba(255,255,255,.7);font-size:14px;color:var(--ink)}
.ai-row a{margin-left:auto}
.s-how .nums{margin-left:var(--g);margin-right:var(--g)}
.sol-end{padding:0}
.sol-end .end{max-width:none;margin:0;border-radius:0;min-height:100vh;min-height:100svh}
@media (max-width:860px){.cmp thead th b{font-size:20px}col.c1{width:26%}.cmp th,.cmp td{padding-left:10px;padding-right:10px}.ai-row a{margin-left:0}}
"""

end_media = sol[sol.index('<section class="sol-end"'):sol.index('</section>', sol.index('<section class="sol-end"')) + len('</section>')]
end_html = end_media.replace('aria-labelledby="endTitle"', 'aria-labelledby="sEnd"').replace('id="endTitle"', 'id="sEnd"')
end_html = re.sub(r'(<h2 id="sEnd">.*?</h2>\s*)<p>.*?</p>', r'\1<p>우리에게 맞는 길이 궁금하다면 문의해 주세요. 베로니카 도입과 Tactile Worlds 연결을 함께 안내해 드립니다.</p>', end_html, flags=re.S)

sw_main = f"""  <section class="sh aura p-hero" aria-labelledby="sTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Software</span><h1 id="sTitle" data-words>기관에는 베로니카, 개인에게는 <em>내 AI</em></h1></div><div class="r"><p>닷 패드를 움직이는 소프트웨어는 두 갈래입니다. 학교와 기관은 음성 AI 에이전트 베로니카로, 개인과 가정은 지금 쓰는 AI를 Tactile Worlds에 연결해 촉각 자료를 만들고 닷 패드로 읽습니다.</p><a class="obtn" href="#how">연결 방법 보기 {EXT}</a></div></div>
    </div>
  </section>

  <section class="p-biz aura" aria-label="두 가지 길">
    <ol class="wf-list">{wf}</ol>
  </section>

  <section class="s-can" aria-labelledby="cTitle">
    <div class="rail idx">
      <div class="idx-head"><span class="chip-o" style="align-self:flex-start">Tactile Worlds + AI</span><h2 id="cTitle" data-words>내 AI로 할 수 있는 일</h2><p>대화 한 번으로 찾고, 그리고, 저장하고, 닷 패드에 띄웁니다. 만든 자료는 내 Tactile Studio에 남아 언제든 다시 고칠 수 있습니다.</p><a class="obtn" href="tactileworlds.html">Tactile Worlds 살펴보기 {EXT}</a></div>
      <div class="idx-body">{can}</div>
    </div>
  </section>

  <section class="s-cmp p-dark" data-tone="dark" aria-labelledby="mTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Compare</span><h2 id="mTitle" data-words>같은 닷 패드, <em>쓰는 곳</em>에 맞게</h2></div><p>여럿이 함께 쓰는 곳에는 베로니카를, 집에서 혼자 또는 가족과 쓸 때는 내 AI를 권합니다. 두 길 모두 같은 닷 패드에서 읽습니다.</p></div>
      <div class="cmp-wrap"><table class="cmp"><caption class="sr">베로니카와 Tactile Worlds + 내 AI 견주기</caption><colgroup><col class="c1"><col><col></colgroup>
        <thead><tr><td></td><th scope="col">기관 · 시설<b>베로니카</b></th><th scope="col">개인 · 가정<b>Tactile Worlds + 내 AI</b></th></tr></thead>
        <tbody>{cmp_rows}</tbody></table></div>
    </div>
  </section>

  <section class="s-how aura" id="how" aria-labelledby="hTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">How to connect</span><h2 id="hTitle" data-words>세 단계면 연결됩니다</h2></div><p>연결은 무료입니다. 내 AI는 공개 자료를 찾고 그림을 그리며, 로그인하면 내 Tactile Studio 초안 저장과 닷 패드 표시까지 합니다. 공개 게시는 내가 Tactile Studio에서 직접 합니다.</p></div>
      <ol class="nums">{steps}</ol>
      <div class="ai-row"><span>함께 쓸 수 있는 AI</span><ul>{ais}</ul><a class="obtn" href="https://tactileworlds.com/ai" target="_blank" rel="noopener">자세한 안내 {EXT}</a></div>
    </div>
  </section>

{end_html}"""

out = page('소프트웨어', 'software.html', sw_css, sw_main)
open(ROOT + 'software.html', 'w', encoding='utf-8').write(out)
print('software ok', len(out))
