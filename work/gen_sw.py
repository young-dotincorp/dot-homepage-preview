# Software(software.html) — 두 갈래: 기관 = 베로니카 / 개인 = Tactile Worlds + 내 AI.
# 머리·메뉴·바닥·공용 모듈·핀 그림은 gen_np.py 앞부분을 그대로 쓴다. 새 문구는 대표님 확인 필요(※).
# 「할 수 있는 일」은 지금 실제로 되는 MCP 도구만 적는다(촉각 놀이 · 사진 변환은 아직 아님 → 넣지 않음).
import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ gen_sw.py 은퇴(12/17): software.html 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
import json, re
ROOT = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))) + '/'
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
 ('pad', '닷 패드에 띄우기', '열려 있는 Tactile Worlds 화면을 거쳐 닷 패드에 바로 보여 줍니다. 블루투스 · USB · Dot Tunes.'),
 ('book', '책 읽기', '무료 도서 본문을 점자 쪽으로 나눠 닷 패드로 한 쪽씩 읽습니다.'),
 ('msg', '말로 고치기', '“선을 더 굵게”, “이름표를 줄여 줘”처럼 대화로 고치고 같은 초안에 다시 저장합니다.'),
]
can = ''.join(f'<article class="tile up" style="transition-delay:{i*70}ms"><span class="tl-ic">{ti(IC[k], 22)}</span><h3>{t}</h3><p>{d}</p></article>' for i, (k, t, d) in enumerate(CAN))

# 3) 견주기 — 어두운 구역(강약)
ROWS = [
 ('누가', '주로 쓰는 사람', '학교 · 복지관 · 기관', '시각장애 학습자 · 부모님 · 선생님 개인'),
 ('부르는 법', '처음 말을 거는 방법', '음성으로 “베로니카”', '지금 쓰는 AI 대화창에 글이나 말로'),
 ('바꾸는 자료', '촉각 자료로 만드는 재료', '사진 · 그림 · PDF', '글 · 수식 · 숫자 · 도형'),
 ('닷 패드', '손끝으로 읽는 길', '베로니카 앱에서 바로', 'Tactile Worlds 화면을 거쳐 바로'),
]
# 예시 — 각 서비스에서 실제로 되는 요청만(베로니카 문구는 기존 소개에서)
EX = [
 ('그림 그리기', '말 한마디로 촉각 그림', '“화산 단면을 그려 줘”', '“삼각형 안에 원을 그려 줘”'),
 ('자료 바꾸기', '가진 자료를 촉각 그래픽으로', '“이 사진을 촉각 그래픽으로 바꿔 줘”', '“요일별 걸음 수 3, 5, 2, 8, 6을 막대그래프로”'),
 ('수업 준비', '여러 쪽 수업자료', '“이 PDF 수업자료를 촉각 그래픽으로”', '“삼각형 넓이 수업자료를 3쪽으로 만들어 닷 패드에 보여 줘”'),
]
def trs(rows, q=False):
    return ''.join(f'<tr><th scope="row"><b>{a}</b><span>{d}</span></th><td{" class=q" if q else ""}>{b}</td><td class="hl{" q" if q else ""}">{c}<i aria-hidden="true"></i></td></tr>' for a, d, b, c in rows)
cmp_rows = trs(ROWS); ex_rows = trs(EX, True)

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
.p-biz .wf-card.glass{background:none;-webkit-backdrop-filter:none;backdrop-filter:none;padding-left:0;padding-right:0}
.s-can .idx{padding:clamp(80px,12vh,140px) 0}
.s-can .tile{border-radius:var(--r-card)}
.s-can .tile h3{margin:8px 0 0;font:500 19px/1.35 var(--f-body);word-break:keep-all}
.s-can .tile p{margin:0;color:var(--ink-2);font-size:15px;word-break:keep-all}
.tl-ic{display:inline-flex;width:44px;height:44px;align-items:center;justify-content:center;border-radius:999px;background:rgba(255,255,255,.75);color:var(--ink)}
/* 어두운 견주기 — Tactile Worlds 페이지 .ask 와 같은 #1d1c1b */
.p-dark{position:relative;background:#1d1c1b;color:var(--on-night);overflow:hidden;isolation:isolate}
.p-dark::before{content:"";position:absolute;inset:-20% -10% auto;height:120%;z-index:-1;background:radial-gradient(40% 50% at 12% 10%,rgba(247,119,69,.2),transparent 70%),radial-gradient(40% 50% at 88% 30%,rgba(180,98,243,.18),transparent 70%)}
.p-dark .rail{border-color:rgba(255,255,255,.1)}
.s-cmp .rail{padding:clamp(80px,12vh,140px) 0}
.cmp-head{display:flex;flex-direction:column;align-items:center;text-align:center;gap:0;padding:0 var(--g) clamp(40px,6vh,64px)}
.cmp-head h2{margin:16px 0 0;font:400 clamp(34px,3.8vw,56px)/1.12 var(--f-display);letter-spacing:-.02em;word-break:keep-all;text-wrap:balance}
.cmp-head p{margin:18px 0 0;max-width:44ch;color:rgba(243,244,242,.68);word-break:keep-all}
.cmp-head .seg-pill{margin-top:clamp(28px,4vh,40px)}
.cmp-wrap{padding:0 var(--g)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.p-dark h2{color:var(--on-night)}
.cmp{width:100%;table-layout:fixed;border-collapse:collapse;font-size:clamp(15px,1.15vw,17px)}
col.c1{width:30%}
.cmp th,.cmp td{padding:clamp(22px,3vh,32px) clamp(12px,1.6vw,24px);text-align:left;vertical-align:top;border-top:1px solid rgba(255,255,255,.12);word-break:keep-all}
.cmp thead td,.cmp thead th{border-top:0;vertical-align:bottom;padding-top:clamp(18px,2.4vh,26px);padding-bottom:clamp(16px,2.2vh,22px);font:500 13px/1.4 var(--f-mono);letter-spacing:.04em;color:rgba(243,244,242,.56)}
.cmp thead th b{display:block;margin-top:8px;font:400 clamp(20px,1.8vw,26px)/1.2 var(--f-display);letter-spacing:-.01em;color:var(--on-night)}
.cmp thead th.hl b{background:linear-gradient(90deg,#f77745,#b462f3);-webkit-background-clip:text;background-clip:text;color:transparent}
.cmp tbody th{font-weight:400}
.cmp tbody th b{display:block;font:500 17px/1.35 var(--f-body);color:var(--on-night)}
.cmp tbody th span{display:block;margin-top:6px;font-size:14px;color:rgba(243,244,242,.56)}
.cmp td{color:rgba(243,244,242,.86)}
.cmp td.q{font:400 clamp(16px,1.3vw,19px)/1.45 var(--f-display);color:var(--on-night)}
/* 강조 열 — TwelveLabs 벤치마크 표처럼 한 줄기로 이어지는 밝은 기둥 + 칸마다 색 밑줄 */
.cmp .hl{background:rgba(255,255,255,.05)}
.cmp thead th.hl{border-radius:var(--r-card) var(--r-card) 0 0}
.cmp tbody tr:last-child .hl{border-radius:0 0 var(--r-card) var(--r-card)}
.cmp td.hl i{display:block;height:2px;margin-top:16px;border-radius:2px;background:linear-gradient(90deg,#f77745,#b462f3);opacity:.85}
.cmp-note{margin:clamp(20px,3vh,28px) 0 0;font-size:14px;color:rgba(243,244,242,.56)}
@media (max-width:860px){col.c1{width:26%}.cmp th,.cmp td{padding-left:10px;padding-right:10px}.cmp tbody th span{display:none}.cmp thead th b{font-size:18px}}@media (max-width:480px){col.c1{width:28%}.cmp th,.cmp td{padding-left:6px;padding-right:6px}.cmp thead th{letter-spacing:0;font-size:var(--fs-label)}.cmp tbody th b{font-size:15px}.cmp thead th b{font-size:16px}}.cmp th,.cmp td{overflow-wrap:break-word}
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
.sol-end .end{max-width:none;margin:0;border-radius:0}
@media (max-width:860px){.ai-row a{margin-left:0}}
"""

end_media = sol[sol.index('<section class="sol-end"'):sol.index('</section>', sol.index('<section class="sol-end"')) + len('</section>')]
end_html = end_media.replace('aria-labelledby="endTitle"', 'aria-labelledby="sEnd"').replace('id="endTitle"', 'id="sEnd"')
end_html = re.sub(r'(<h2 id="sEnd">.*?</h2>\s*)<p>.*?</p>', r'\1<p>우리에게 맞는 길이 궁금하다면 문의해 주세요. 베로니카 도입과 Tactile Worlds 연결을 함께 안내해 드립니다.</p>', end_html, flags=re.S)

sw_main = f"""  <section class="sh p-hero" aria-labelledby="sTitle">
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
      <div class="cmp-head"><span class="chip-o">Compare</span><h2 id="mTitle" data-words>같은 닷 패드, <em>쓰는 곳</em>에 맞게</h2><p>여럿이 함께 쓰는 곳에는 베로니카를, 집에서 혼자 또는 가족과 쓸 때는 내 AI를 권합니다.</p>
        <div class="seg-pill on-dark" role="tablist" aria-label="견주기 보기"><button type="button" role="tab" id="tb1" aria-controls="pn1" aria-selected="true">견주기</button><button type="button" role="tab" id="tb2" aria-controls="pn2" aria-selected="false" tabindex="-1">예시</button></div></div>
      <div class="cmp-wrap">
        <div role="tabpanel" id="pn1" aria-labelledby="tb1"><table class="cmp"><caption class="sr">베로니카와 Tactile Worlds + 내 AI 견주기</caption><colgroup><col class="c1"><col><col></colgroup>
          <thead><tr><td>항목</td><th scope="col">기관 · 시설<b>베로니카</b></th><th scope="col" class="hl">개인 · 가정<b>Tactile Worlds + 내 AI</b></th></tr></thead>
          <tbody>{cmp_rows}</tbody></table></div>
        <div role="tabpanel" id="pn2" aria-labelledby="tb2" hidden><table class="cmp"><caption class="sr">이렇게 부탁합니다 — 예시</caption><colgroup><col class="c1"><col><col></colgroup>
          <thead><tr><td>하고 싶은 일</td><th scope="col">기관 · 시설<b>베로니카</b></th><th scope="col" class="hl">개인 · 가정<b>Tactile Worlds + 내 AI</b></th></tr></thead>
          <tbody>{ex_rows}</tbody></table></div>
        <p class="cmp-note">두 길 모두 같은 닷 패드(60×40 · 96×64)에서 손끝으로 읽습니다.</p>
      </div>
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

tab_js = '''<script>
(function(){var tl=document.querySelector('.cmp-head .seg-pill');if(!tl)return;var bs=[].slice.call(tl.querySelectorAll('[role=tab]'));
function sel(b){bs.forEach(function(x){var on=x===b;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on;});}
tl.addEventListener('click',function(e){var b=e.target.closest('[role=tab]');if(b)sel(b);});
tl.addEventListener('keydown',function(e){var i=bs.indexOf(document.activeElement);if(i<0)return;if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();var n=bs[(i+(e.key==='ArrowRight'?1:bs.length-1))%bs.length];sel(n);n.focus();}});
})();
</script>'''
out = page('소프트웨어', 'software.html', sw_css, sw_main, tab_js)
open(ROOT + 'software.html', 'w', encoding='utf-8').write(out)
print('software ok', len(out))
