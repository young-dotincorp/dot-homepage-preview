# 뉴스룸(news.html) · 파트너(partners.html) 만들기 — 머리·메뉴·바닥은 solutions.html 에서 그대로 가져온다.
# 내용은 dotincorp.com/ko/news · /sales/b2b · /customer/reseller 문장(새 문구는 ※ 표시, 대표님 확인).
import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ gen_np.py 은퇴(12/17): news.html · partners.html 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
import re, html
ROOT = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))) + '/'
sol = open(ROOT + 'solutions.html', encoding='utf-8').read()
head_end = sol.index('<style>')
HEAD = sol[:head_end]
body_start = sol.index('<body>')
TOP = sol[body_start:sol.index('<main id="main">')]
FOOT = sol[sol.index('</main>') + len('</main>'):]
TOP = TOP.replace(' aria-current="page"', '')
FOOT = FOOT.replace(' aria-current="page"', '')
EXT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 7l-10 10"/> <path d="M8 7l9 0l0 9"/></svg>'

BASE_CSS = ''':root{--line:rgba(14,17,19,.1);--ease-out:cubic-bezier(.22,1,.36,1);--g:var(--gut)}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--f-body);font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}a{color:inherit}
:focus-visible{outline:var(--focus-w) solid var(--focus);outline-offset:3px;border-radius:6px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:#000;padding:8px 14px;border-radius:8px;z-index:50}.skip:focus{left:8px}
.sh{padding-top:72px}
.sh .rail{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:var(--g);padding:clamp(56px,8vh,96px) var(--g) clamp(48px,7vh,80px)}
.sh h1{margin:20px 0 0;font:400 clamp(36px,4.4vw,64px)/1.1 var(--f-display);letter-spacing:-.025em;word-break:keep-all;text-wrap:balance}
.sh .r{align-self:end;display:flex;flex-direction:column;align-items:flex-start;gap:28px;max-width:480px}
.sh .r p{margin:0;font-size:clamp(16px,1.2vw,18px);color:var(--ink-2);word-break:keep-all}
.blk{padding:0}.blk>.rail{padding-top:clamp(80px,12vh,140px)}.blk.first>.rail{padding-top:0}
.blk .split{padding-bottom:clamp(40px,6vh,64px)}
.blk h2{margin:16px 0 0;font:400 clamp(30px,3.2vw,48px)/1.15 var(--f-display);letter-spacing:-.02em;word-break:keep-all;text-wrap:balance}
.blk .split p{margin:0;align-self:end;color:var(--ink-2);word-break:keep-all}
.inner{padding:0 var(--g)}
@media (max-width:860px){.sh .rail{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

def filt_js(list_sel, item_sel):
    return '''<script>
document.querySelectorAll('[data-filter]').forEach(function(bar){
  var list=document.querySelector(bar.dataset.filter), items=list.querySelectorAll('%s'), live=document.getElementById(bar.dataset.live);
  bar.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
    bar.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
    var k=b.dataset.k,n=0;items.forEach(function(it){var on=k==='all'||(' '+it.dataset.k+' ').indexOf(' '+k+' ')>-1;it.hidden=!on;if(on)n+=+(it.dataset.c||1)});
    if(live)live.textContent=b.textContent.replace(/\\d+$/,'').trim()+' '+n+'건';});
});
</script>''' % item_sel


def page(title, cur_href, css, main, extra=''):
    top = TOP.replace(f'href="{cur_href}"', f'href="{cur_href}" aria-current="page"') if cur_href else TOP
    foot = FOOT.replace(f'href="{cur_href}"', f'href="{cur_href}" aria-current="page"') if cur_href else FOOT
    h = HEAD.replace(re.search(r'<title>.*?</title>', HEAD).group(0), f'<title>{title} · Dot Inc. (시안)</title>')
    h = h.replace('assets/site.css?v=1209c', 'assets/site.css?v=1209c')
    return h + '<style>\n' + BASE_CSS + css + '\n</style></head>\n' + top + '<main id="main">\n' + main + '\n</main>' + foot.replace('</body>', extra + '\n</body>')

# ─────────────────────────── 뉴스룸 ───────────────────────────
S3 = 'https://dot-nas-us.s3.us-east-1.amazonaws.com/dot-saas-sys/S250122001/C220121001/'
NEWS = [
 ('2026-11-13', '한스경제', '닷 “모트렉스 공동개발 로보택시 IVI ‘GAM’, CES 혁신상 수상”', 'https://v.daum.net/v/20261113115113940', '20261115051304000820.png', 'award'),
 ('2026-11-12', '에이빙', '운전기사 없는 로보택시, 손끝으로 길 읽는다… 주식회사 닷 · 모트렉스 공동 개발 인포테인먼트 인터페이스 GAM(Greater Accessible Mobility) ‘CES 2027 혁신상’ 수상', 'https://kr.aving.net/news/articleView.html?idxno=1816980', '20261115051736000823.png', 'award'),
 ('2026-11-01', '장애인과 일터', '‘닷 패드’로 세상의 장벽을 낮추다', 'https://www.kead-webzine.or.kr/2026/vol379/pc/sub_01_02.html', '20261027055422000634.png', 'story'),
 ('2026-10-26', 'BK', '18개국 사회적경제 리더들, ‘닷’의 배리어프리 기술에 주목', 'https://www.businesskorea.co.kr/news/articleView.html?idxno=279720', '20261027061208000637.jpeg', 'event'),
 ('2026-10-23', '워크투데이', '닷, 18개국 사회적경제 리더에 접근성 기술 소개', 'https://www.worktoday.co.kr/news/articleView.html?idxno=91010', '20261027060103000636.jpeg', 'event'),
 ('2026-10-22', 'Thebell', '글로벌 리더 40명, 소셜벤처 닷 본사 방문 ‘닷패드 체험’', 'https://naver.me/Fc6GgYnZ', '20261027055944000635.jpeg', 'event'),
 ('2026-10-16', '에이블뉴스', '닷, 미국 헬렌 켈러재단 ‘2026 AccessAbility Awards’ 수상', 'https://www.ablenews.co.kr/news/articleView.html?idxno=233833', '20261019064251000476.png', 'award'),
 ('2026-10-14', '플래텀', '한 줄 점자 넘어 촉각 그래픽까지, 국내 접근성 기술 미국서 수상', 'https://platum.kr/archives/296241', '20261019064309000477.png', 'award'),
 ('2026-10-12', '한스경제', '닷, 美헬렌 켈러재단 ‘AccessAbility Awards’ 수상', 'https://www.hansbiz.co.kr/news/articleView.html?idxno=872613', '20261019065030000485.png', 'award'),
]
KIND = {'award': '수상', 'event': '방문 · 행사', 'story': '이야기'}
def esc(s): return html.escape(s, quote=True)
def dk(d): return d.replace('-', '.')

# 【12/07 v3】 첫 화면 = TwelveLabs /research(핀 무늬 판 + 아이콘 문장) · 아래 = TwelveLabs /press 짜임
#   왼쪽 붙박이 이름표(제목·한 줄) | 오른쪽 3칸 카드 — 수상 · 행사와 방문 · 이야기 → 미디어 문의 띠 → 소셜 타일
def ichip(paths):   # 문장 속 작은 아이콘 칩(Tabler)
    return '<span class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{d}"/>' for d in paths) + '</svg></span>'
I_HAND = ['M8 13v-7.5a1.5 1.5 0 0 1 3 0v6.5', 'M11 5.5v-2a1.5 1.5 0 1 1 3 0v8.5', 'M14 5.5a1.5 1.5 0 0 1 3 0v6.5', 'M17 7.5a1.5 1.5 0 0 1 3 0v8.5a6 6 0 0 1 -6 6h-2h.208a6 6 0 0 1 -5.012 -2.7a69.74 69.74 0 0 1 -.196 -.3c-.312 -.479 -1.407 -2.388 -3.286 -5.728a1.5 1.5 0 0 1 .536 -2.022a1.867 1.867 0 0 1 2.28 .28l1.47 1.47']
I_SCHOOL = ['M22 9l-10 -4l-10 4l10 4l10 -4v6', 'M6 10.6v5.4a6 3 0 0 0 12 0v-5.4']
I_CAR = ['M5 17a2 2 0 1 0 4 0a2 2 0 1 0 -4 0', 'M15 17a2 2 0 1 0 4 0a2 2 0 1 0 -4 0', 'M5 17h-2v-6l2 -5h9l4 5h1a2 2 0 0 1 2 2v4h-2m-4 0h-6m-6 -6h15m-6 0v-5']
I_AWARD = ['M6 9a6 6 0 1 0 12 0a6 6 0 1 0 -12 0', 'M12 15l3.4 5.89l1.598 -3.233l3.598 .232l-3.4 -5.889', 'M6.802 12l-3.4 5.89l3.598 -.233l1.598 3.232l3.4 -5.889']

SECS = [
 ('award', '수상', '닷의 기술이 받은 상과 인정을 모았습니다.'),
 ('event', '행사 · 방문', '닷을 찾아온 사람들과 함께한 자리입니다.'),
 ('story', '이야기', '닷 패드가 바꾼 일상을 전하는 글입니다.'),
]
def card(n):
    d, o, t, u, img, k = n
    return (f'<li class="pc"><a href="{esc(u)}" target="_blank" rel="noopener">'
            f'<span class="th"><img src="{S3}{img}" alt="" loading="lazy"></span>'
            f'<span class="mt"><span class="tg">{esc(o)}</span><time datetime="{d}">{dk(d)}</time></span>'
            f'<span class="tt">{esc(t)}<span class="sr">(새 창)</span></span></a></li>')
secs = ''
for k, name, desc in SECS:
    items = [n for n in NEWS if n[5] == k]
    if not items: continue
    secs += (f'''  <section class="ps" aria-labelledby="ps-{k}">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-{k}">{name}</h2><p>{desc}</p><span class="cnt">{len(items)}건</span></div>
      <ol class="ps-g">{''.join(card(n) for n in items)}</ol>
    </div>
  </section>
''')
# 【12/07 저녁】 언론 보도 전체(dotincorp.com/ko/news 199건 · work/news-all.json) — TwelveLabs /press 의 Load More:
#   처음 6장 · 누를 때마다 6장 · 다 보이면 버튼이 사라진다. 우리는 + 연도 거르기 · 새 카드 떠오름(.6s) · 첫 새 카드로 초점 · 읽어 주기.
import json as _json
ARCH = _json.load(open(ROOT + 'work/news-all.json', encoding='utf-8'))
def acard(x, i):
    m = re.match(r'\[([^\]]+)\]\s*(.*)', x['t']); src, tt = (m.group(1), m.group(2)) if m else ('', x['t'])
    th = f'<img src="{S3}{x["img"]}" alt="" loading="lazy">' if x['img'] else ''
    return (f'<li class="pc" data-y="{x["d"][:4]}"{" hidden" if i >= 6 else ""}><a href="{esc(x["u"])}" target="_blank" rel="noopener">'
            f'<span class="th">{th}</span><span class="mt"><span class="tg">{esc(src) or "보도"}</span><time datetime="{x["d"]}">{dk(x["d"])}</time></span>'
            f'<span class="tt">{esc(tt)}<span class="sr">(새 창)</span></span></a></li>')
yrs = sorted({x['d'][:4] for x in ARCH}, reverse=True)
ychips = f'<li><button type="button" data-y="all" aria-pressed="true">전체<span class="n">{len(ARCH)}</span></button></li>' + ''.join(
    f'<li><button type="button" data-y="{y}" aria-pressed="false">{y}<span class="n">{sum(1 for x in ARCH if x["d"][:4] == y)}</span></button></li>' for y in yrs)
arch = f'''  <section class="ps" id="press" aria-labelledby="ps-press">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-press">언론 보도</h2><p>세상이 전한 닷의 이야기를 모두 모았습니다.</p><span class="cnt">{len(ARCH)}건</span></div>
      <div class="ps-r">
        <ul class="chips yr-chips" role="group" aria-label="연도 거르기">{ychips}</ul>
        <ol class="ps-g" id="arch" data-step="6">{''.join(acard(x, i) for i, x in enumerate(ARCH))}</ol>
        <div class="lm"><button type="button" class="obtn lm-btn" aria-controls="arch">더 보기</button><span class="lm-n" aria-hidden="true"></span></div>
        <p class="sr" id="archLive" role="status"></p>
      </div>
    </div>
  </section>
'''
SOC = re.findall(r'<a href="(https://[^"]+)" target="_blank" rel="noopener" aria-label="([^"]+)">(<svg.*?</svg>)</a>', FOOT, re.S)
social = ''.join(f'<li><a href="{h}" target="_blank" rel="noopener"><span class="si">{sv.replace("width=\"22\" height=\"22\"", "width=\"40\" height=\"40\"")}</span><span class="sn">{n}</span></a></li>' for h, n, sv in SOC)

news_css = """
/* 회사소식 v3 — 첫 화면 TwelveLabs /research · 아래 TwelveLabs /press 짜임(12/07) */
.nh{padding-top:72px}.nh .rail{padding-top:clamp(16px,2vw,24px)}
.nh .pane{position:relative;margin:0 var(--g);padding:clamp(72px,11vh,128px) clamp(20px,6vw,96px);border-radius:var(--r-frame);background:#fbfbfa;overflow:hidden;isolation:isolate;text-align:center}
.nh .pane::before{content:"";position:absolute;inset:0;z-index:-1;background-image:radial-gradient(circle,rgba(14,17,19,.22) 1.1px,transparent 1.3px);background-size:9px 9px;-webkit-mask:radial-gradient(60% 70% at 50% 50%,transparent 30%,#000 100%);mask:radial-gradient(60% 70% at 50% 50%,transparent 30%,#000 100%)}
.nh .chip-o{margin-bottom:clamp(20px,3vh,32px)}
.nh h1{margin:0 auto;max-width:22ch;font:400 clamp(30px,3.6vw,54px)/1.32 var(--f-display);letter-spacing:-.02em;word-break:keep-all;text-wrap:balance}
.nh .ic{display:inline-flex;align-items:center;justify-content:center;width:1.15em;height:1.15em;margin:0 .12em;vertical-align:-.14em;border-radius:.28em;background:#fff;box-shadow:0 1px 0 rgba(14,17,19,.06),0 0 0 1px rgba(14,17,19,.08);color:var(--ink)}
.nh .ic svg{width:.62em;height:.62em}.nh .nw{white-space:nowrap}
@media (max-width:420px){.nh .pane{padding-inline:14px}.nh h1{font-size:24px;max-width:none}.nh .nw{white-space:normal}}
/* 구역 — 왼쪽 붙박이 이름표 | 세로선 | 오른쪽 3칸 */
.ps-in{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,9fr);padding:clamp(56px,9vh,104px) 0 0}
.ps:last-of-type .ps-in{padding-bottom:clamp(56px,9vh,104px)}
.ps-h{position:sticky;top:96px;align-self:start;display:flex;flex-direction:column;gap:12px;padding:0 var(--g);border-right:1px solid rgba(14,17,19,.12);min-height:100%}
.ps-h h2{margin:0;font:400 clamp(24px,2.2vw,32px)/1.2 var(--f-display);letter-spacing:-.015em}
.ps-h p{margin:0;max-width:28ch;color:var(--ink-2);font-size:15px;word-break:keep-all}
.ps-h .cnt{font:500 12px/1 var(--f-mono);letter-spacing:.04em;color:var(--muted)}
.ps-g{list-style:none;margin:0;padding:0 var(--g);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(32px,5vh,48px) clamp(14px,1.6vw,22px);align-content:start}
.pc a{display:flex;flex-direction:column;gap:14px;text-decoration:none;color:inherit}
.pc .th{display:block;aspect-ratio:4/3;border-radius:var(--r-card);overflow:hidden;background:#ebebe8}
.pc .th img{width:100%;height:100%;object-fit:cover;transition:transform .6s var(--ease-out)}
.pc a:hover .th img{transform:scale(1.04)}
.pc .mt{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:0 4px}
.pc .mt time{white-space:nowrap;flex:none}
.pc .tg{padding:3px 8px;border:1px solid rgba(14,17,19,.5);border-radius:6px;font:500 12px/1.3 var(--f-body);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:70%}
.pc time{font:500 12px/1 var(--f-mono);letter-spacing:.04em;color:var(--muted)}
.pc .tt{padding:0 4px;font:400 clamp(17px,1.3vw,20px)/1.42 var(--f-display);letter-spacing:-.01em;word-break:keep-all;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.pc a:hover .tt{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
/* 미디어 문의 띠 — press kit 자리. 오른쪽 끝이 사이트 그라데이션으로 번진다 */
.mk{position:relative;display:flex;align-items:center;min-height:200px;margin:0 var(--g);padding:clamp(28px,3vw,44px);border-radius:var(--r-frame);background:#ebebe8;overflow:hidden;isolation:isolate}
.mk::after{content:"";position:absolute;inset:0 0 0 45%;z-index:-1;background:linear-gradient(90deg,rgba(235,235,232,0),rgba(247,119,69,.55) 55%,rgba(180,98,243,.65));}
.mk p{margin:0 0 20px;font:400 clamp(22px,2vw,30px)/1.3 var(--f-display);letter-spacing:-.01em;word-break:keep-all}
.mk .pbtn{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 20px;border-radius:999px;background:var(--ink);color:#fff;text-decoration:none;font-weight:500}
.so{list-style:none;margin:0;padding:0 var(--g);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,1.6vw,22px);align-content:start}
.so a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;aspect-ratio:2/1;border-radius:var(--r-card);background:#ebebe8;color:var(--ink);text-decoration:none;transition:background .3s,transform .5s var(--ease-out)}
.so a:hover{background:#e3e3df;transform:translateY(-3px)}
.so .sn{font-size:14px;color:var(--ink-2)}
.ps-r{padding:0 var(--g);min-width:0}.ps-r .ps-g{padding:0}
.yr-chips{margin:0 0 clamp(24px,4vh,36px)}
.pc[hidden]{display:none}
.pc .th:empty{background:#ebebe8 radial-gradient(circle,rgba(14,17,19,.16) 1px,transparent 1.2px) 0 0/9px 9px}
.pc.in{animation:pcIn .6s var(--ease-out) both;animation-delay:calc(var(--i,0) * 60ms)}
@keyframes pcIn{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.lm{display:flex;flex-direction:column;align-items:center;gap:10px;padding-top:clamp(40px,6vh,56px)}
.lm[hidden]{display:none}
.lm-n{font:500 12px/1 var(--f-mono);letter-spacing:.04em;color:var(--muted)}
@media (prefers-reduced-motion:reduce){.pc.in{animation:none}}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.more{display:flex;justify-content:center;padding:clamp(40px,6vh,64px) 0 clamp(96px,14vh,160px)}
@media (max-width:1024px){.ps-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:860px){.ps-in{grid-template-columns:1fr}.ps-h{position:static;border-right:0;padding-bottom:28px}.ps-g,.so{grid-template-columns:1fr 1fr}.mk::after{inset:55% 0 0 0;background:linear-gradient(180deg,rgba(235,235,232,0),rgba(247,119,69,.5),rgba(180,98,243,.6))}}
@media (max-width:560px){.ps-g{grid-template-columns:1fr}.nh .pane{padding:64px 20px}}
@media (prefers-reduced-motion:reduce){.pc .th img,.so a{transition:none}}
"""
MAIL = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10z"/><path d="M3 7l9 6l9 -6"/></svg>'
news_main = f"""  <section class="nh" aria-labelledby="nTitle">
    <div class="rail"><div class="pane">
      <span class="chip-o">Newsroom</span>
      <h1 id="nTitle">닷은 <span class="nw">손끝{ichip(I_HAND)}으로</span> 읽는 기술을 만들고, <span class="nw">교실{ichip(I_SCHOOL)}과</span> <span class="nw">거리{ichip(I_CAR)}에서</span> 그 <span class="nw">가치{ichip(I_AWARD)}를</span> 증명합니다</h1>
    </div></div>
  </section>

{secs}{arch}

  <section class="ps" aria-labelledby="ps-media">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-media">미디어 문의</h2><p>취재와 인터뷰, 자료 요청은 메일로 보내 주세요.</p></div>
      <div class="mk"><div><p>닷의 이야기를 함께 전해 주세요.</p><a class="pbtn" href="mailto:info@dotincorp.com">{MAIL} info@dotincorp.com</a></div></div>
    </div>
  </section>

  <section class="ps" aria-labelledby="ps-social">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-social">소셜 채널</h2><p>새 소식과 현장의 모습을 가장 먼저 만나 보세요.</p></div>
      <ul class="so">{social}</ul>
    </div>
  </section>"""
news_js = """<script>
/* 더 보기(Load More) — 6장씩. 연도 거르기를 바꾸면 처음 6장부터 */
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}var list=document.getElementById('arch');if(!list)return;var step=+list.dataset.step||6,items=[].slice.call(list.children),btn=document.querySelector('.lm-btn'),wrap=btn.parentNode,cnt=wrap.querySelector('.lm-n'),live=document.getElementById('archLive'),bar=document.querySelector('.yr-chips'),year='all',shown=0;
function pool(){return items.filter(function(li){return year==='all'||li.dataset.y===year;});}
function render(add){var p=pool(),from=shown;shown=Math.min(p.length,add?shown+step:step);
  items.forEach(function(li){li.hidden=true;li.classList.remove('in');});
  p.slice(0,shown).forEach(function(li,i){li.hidden=false;if(add&&i>=from){li.style.setProperty('--i',i-from);li.classList.add('in');}});
  wrap.hidden=shown>=p.length;cnt.textContent=shown+' / '+p.length;
  if(add&&p[from]){p[from].querySelector('a').focus({preventScroll:true});live.textContent=T('{a}건을 더 보여 드립니다. {b}건 중 {c}건',{a:shown-from,b:p.length,c:shown});}}
btn.addEventListener('click',function(){render(true);});
bar.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;bar.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});year=b.dataset.y;shown=0;render(false);live.textContent=T('{c} {n}건',{c:b.firstChild.textContent.trim(),n:pool().length});});
render(false);})();
</script>"""

open(ROOT + 'news.html', 'w', encoding='utf-8').write(page('회사소식', 'company.html', news_css, news_main, news_js))

# ─────────────────────────── 파트너 (v2 · TwelveLabs /partners 짜임 + 우리 모듈) ───────────────────────────
# 짜임: 첫 화면(.aura + 칩·큰 제목 | 설명·단추) + 생태계 흐름 그림(.flowmap, 유리판) → 함께하는 곳 로고 띠(.marquee)
#       → 기술 파트너(.idx + .tile) → 핵심 서비스 Tactile Worlds · 베로니카(.wf-card + .pinart 핀 그림, 60×40) → 파트너 유형 두 판(.glass, .aura)
#       → 큰 숫자 셋(.nums) + 나라별 구매처(.chips 거르기 + 찾기) → 마무리 띠(.end, 솔루션과 같음)
# 둥글기는 site.css 토큰만(--r-card · --r-panel · --r-frame). 새 문구는 ※.
def ti(paths, size=18, cls='ti'):
    return f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ''.join(f'<path d="{p}"/>' for p in paths) + '</svg>'
IC = {
 'mobile': ['M6 5a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v14a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2v-14z', 'M11 4h2', 'M12 17v.01'],
 'sparkles': ['M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6z'],
 'browser': ['M4 5a1 1 0 0 1 1 -1h14a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-14a1 1 0 0 1 -1 -1z', 'M4 8h16', 'M8 4v4'],
 'school': ['M22 9l-10 -4l-10 4l10 4l10 -4v6', 'M6 10.6v5.4a6 3 0 0 0 12 0v-5.4'],
 'store': ['M3 21l18 0', 'M3 7v1a3 3 0 0 0 6 0v-1m0 1a3 3 0 0 0 6 0v-1m0 1a3 3 0 0 0 6 0v-1h-18l2 -4h14l2 4', 'M5 21l0 -10.15', 'M19 21l0 -10.15', 'M9 21v-4a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v4'],
 'book': ['M3 19a9 9 0 0 1 9 0a9 9 0 0 1 9 0', 'M3 6a9 9 0 0 1 9 0a9 9 0 0 1 9 0', 'M3 6l0 13', 'M12 6l0 13', 'M21 6l0 13'],
 'pad': ['M5 4a1 1 0 0 1 1 -1h12a1 1 0 0 1 1 1v16a1 1 0 0 1 -1 1h-12a1 1 0 0 1 -1 -1v-16z', 'M11 17a1 1 0 1 0 2 0a1 1 0 0 0 -2 0'],
 'photo': ['M15 8h.01', 'M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12z', 'M3 16l5 -5c.928 -.893 2.072 -.893 3 0l5 5', 'M14 14l1 -1c.928 -.893 2.072 -.893 3 0l3 3'],
 'chart': ['M4 19l16 0', 'M4 15l4 -6l4 2l4 -5l4 4'],
 'mic': ['M9 5a3 3 0 0 1 6 0v5a3 3 0 0 1 -6 0z', 'M5 10a7 7 0 0 0 14 0', 'M8 21l8 0', 'M12 17l0 4'],
 'search': ['M10 10m-7 0a7 7 0 1 0 14 0a7 7 0 1 0 -14 0', 'M21 21l-6 -6'],
}

# 1) 생태계 흐름 그림 — 위: 기술 파트너 3 → 가운데 Dot Pad → 아래: 기관·유통·콘텐츠
flow = ('<figure class="flowmap wide" aria-label="Apple·Microsoft·Google 기술 연동이 닷 패드로 모이고, Tactile Worlds와 베로니카, 교육·유통 파트너로 이어지는 그림">'
        '<svg class="fm-lines" viewBox="0 0 1000 440" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M200 70 C200 160 500 140 500 190"/><path d="M500 70 C500 140 500 150 500 190"/><path d="M800 70 C800 160 500 140 500 190"/>'
        '<path class="out" d="M500 250 C500 300 200 280 200 370"/><path class="out" d="M500 250 C500 300 500 300 500 370"/><path class="out" d="M500 250 C500 300 800 280 800 370"/></svg>'
        f'<span class="fm-chip" style="left:20%;top:16%">{ti(IC["mobile"])}Apple · iOS</span>'
        f'<span class="fm-chip" style="left:50%;top:16%">{ti(IC["sparkles"])}Microsoft · AI</span>'
        f'<span class="fm-chip" style="left:80%;top:16%">{ti(IC["browser"])}Google · Chrome OS</span>'
        f'<span class="fm-core" style="left:50%;top:50%">{ti(IC["pad"], 34)}<b>Dot Pad</b></span>'
        f'<span class="fm-chip is-dot" style="left:20%;top:84%">{ti(IC["book"])}Tactile Worlds</span>'
        f'<span class="fm-chip is-dot" style="left:50%;top:84%">{ti(IC["mic"])}베로니카</span>'
        f'<span class="fm-chip is-dot" style="left:80%;top:84%">{ti(IC["store"])}교육 · 유통 파트너</span>'
        '</figure>')

# 2) 로고 띠 — 솔루션과 같은 .marquee (두 줄로 이어 붙여 끊김 없이)
# 높이는 «눈에 보이는 크기»로 맞춘 값(12/07 YOUNG) — 잉크 상자 비율·획 굵기·두 줄 로고를 보고 조정. 화면 높이 = 값 × .72
LOGOS = [('google','Google',39),('apple','Apple',42),('microsoft','Microsoft',33),('aph','APH (American Printing House)',50),('johns_hopkins','Johns Hopkins University',42),('columbia','Columbia University',43),('hanyang_erica','한양대학교 ERICA',33),('dongascience','동아사이언스',46),('motrex','모트렉스',29),('mangoslab','망고슬래브',28),('nmk','국립중앙박물관',46),('pps','조달청',56)]
def track(alt=True):
    return ''.join(f'<li class="logo"><img src="assets/partners/{k}.svg" alt="{n if alt else ""}" style="--h:{h}px" loading="lazy"></li>' for k, n, h in LOGOS)
marquee = f'<div class="marquee"><ul class="track" aria-label="함께하는 곳">{track()}</ul><ul class="track" aria-hidden="true">{track(False)}</ul></div>'

# 3) 기술 파트너 — .idx + .tile
TECH = [
 ('apple', 'Apple', '기술 생태계', 'iOS 연동 API로 촉각 생태계 구축', 'Dot Pad 택타일 API - iOS 공식 연동으로 촉각 앱 생태계 확장'),
 ('microsoft', 'Microsoft', 'AI 기술', 'AI 기반 촉각 변환 기술', 'MS Build 2025 컨퍼런스에서 AI 기술 시연, 개발자 생태계 공략'),
 ('google', 'Google', '접근성', '구글 교육 플랫폼의 파트너, 닷 패드', '구글(Google)과 파트너십 체결 이후 닷 패드 크롬 OS 네이티브 연동으로 포용적 교육 생태계 및 웹 접근성 솔루션 확대'),
]
tiles = ''.join(f'<article class="tile tp up" style="transition-delay:{i*90}ms"><div class="tp-lg"><img src="assets/partners/{k}.svg" alt="{n}" loading="lazy"></div><span class="chip-o">{c}</span><h3>{t}</h3><p>{d}</p></article>' for i, (k, n, c, t, d) in enumerate(TECH))

# 4) Dot for business — 핀 그림(.pinart): 왼쪽 원본(아이콘) → 점선 → 오른쪽 핀 격자에 솟은 모양
C, R = 60, 40
FLOWER60 = ['000000000000000000000000000000000000000000000000000000000000', '000000000000000000000000000000000000000000000000000000000000', '000000000000000000000000000001111100000000000000000000000000', '000000000000000000000000000010000010000000000000000000000000', '000000000000000000000000000100000001000000000000000000000000', '000000000000000000000000000100000001000000000000000000000000', '000000000000000000000000111100000001111000000000000000000000', '000000000000000000000011000100000001000110000000000000000000', '000000000000000000000010000010000010000010000000000000000000', '000000000000000000000100000011000110000001000000000000000000', '000000000000000000000100000001111100000001000000000000000000', '000000000000000000000100000001000100000001000000000000000000', '000000000000000000000100000001000100000001000000000000000000', '000000000000000000000010000011000110000010000000000000000000', '000000000000000000000001111100111001111100000000000000000000', '000000000000000000000000100000010000001000000000000000000000', '000000000000000000000001000000010000000100000000000000000000', '000000000000000000000001000000010000000100000000000000000000', '000000000000000000000001000000010000000100000000000000000000', '000000000000000000000000100000010000001000000000000000000000', '000000000000000000000000110000111000011000000000000000000000', '000000000000000000000000001111010111100000000000000000000000', '000000000000000000000000000000010000000000000000000000000000', '000000000000000000000000000000010000000000000000000000000000', '000000000000000000000000000000010000000000000000000000000000', '000000000000000000000000000000010000000000000000000000000000', '000000000000000000000000000000010000000000000000000000000000', '000000000000000000111100000000010000000001111000000000000000', '000000000000000000100111110000010000011111001000000000000000', '000000000000000000111100011000010000110001111000000000000000', '000000000000000000010110001100010001100011010000000000000000', '000000000000000000011001100110010011001100110000000000000000', '000000000000000000001100110011010110011001100000000000000000', '000000000000000000000110001101010101100011000000000000000000', '000000000000000000000011000111111111000110000000000000000000', '000000000000000000000001111100111001111100000000000000000000', '000000000000000000000000000111111111000000000000000000000000', '000000000000000000000000000000010000000000000000000000000000', '000000000000000000000000000000010000000000000000000000000000', '000000000000000000000000000000000000000000000000000000000000']
def shape(kind):
    on = set()
    if kind == 'tri':          # 도형(STEM) — 삼각형
        a, b, c = (11, 1), (3, 12), (19, 12)
        def ln(p, q):
            n = max(abs(q[0]-p[0]), abs(q[1]-p[1]))
            for t in range(n+1): on.add((round(p[0]+(q[0]-p[0])*t/n), round(p[1]+(q[1]-p[1])*t/n)))
        ln(a, b); ln(b, c); ln(c, a)
    elif kind == 'mtn':        # 사진 → 산과 해 윤곽
        for x in range(C):
            y = 12 - max(0, 7 - abs(x - 8)) if x < 14 else 12 - max(0, 5 - abs(x - 16))
            on.add((x, max(2, y)))
        for dx in range(-1, 2):
            for dy in range(-1, 2):
                if abs(dx) + abs(dy) < 2: on.add((18 + dx, 3 + dy))
    elif kind == 'graph':      # 그래프 → 축 + 포물선
        for x in range(1, C): on.add((x, 12))
        for y in range(1, 13): on.add((2, y))
        for x in range(3, C):
            t = (x - 11.5) / 8.5
            y = round(11 - 9 * (1 - t*t))
            if 1 <= y <= 11: on.add((x, y))
    elif kind == 'flower':     # Tactile Worlds — 홈페이지 사진의 닷패드·태블릿과 같은 꽃(60×40 그대로)
        for y, row in enumerate(FLOWER60):
            for x, v in enumerate(row):
                if v == '1': on.add((x, y))
    elif kind == 'volcano':    # 베로니카 — «화산 단면을 그려 줘» (60×40)
        import math
        def ln(p, q):
            n = int(max(abs(q[0]-p[0]), abs(q[1]-p[1]))*1.5) + 1
            for i in range(n+1):
                t = i/n; on.add((round(p[0]+(q[0]-p[0])*t), round(p[1]+(q[1]-p[1])*t)))
        ln((4, 37), (55, 37))                       # 땅
        ln((5, 37), (24, 12)); ln((35, 12), (54, 37)) # 비탈
        ln((24, 12), (27, 14)); ln((35, 12), (32, 14)) # 분화구
        ln((28, 15), (28, 30)); ln((31, 15), (31, 30)) # 화도
        for i in range(48):                          # 마그마 방
            t = 2*math.pi*i/48; on.add((round(29.5 + 9*math.cos(t)), round(33 + 3*math.sin(t))))
        for x, y in ((26,7),(29,4),(33,7),(24,3),(35,3),(31,1),(28,0),(22,6),(37,6)): on.add((x, y))
    return on
def pinart(kind, icon, label):
    W, H = 640, 400
    gx0, gy0, p = 262, 84, 5.9
    on = shape(kind)
    pts = sorted(on, key=lambda q: (q[1], q[0])); tot = max(1, len(pts))
    dots = ''.join(f'<circle class="r" cx="{gx0 + x*p:.1f}" cy="{gy0 + y*p:.1f}" r="2.35" style="--d:{round(i*55/tot)}"/>' for i, (x, y) in enumerate(pts) if 0 <= x < C and 0 <= y < R)
    grid = (f'<pattern id="pinF" x="{gx0 - p/2:.2f}" y="{gy0 - p/2:.2f}" width="{p}" height="{p}" patternUnits="userSpaceOnUse"><circle class="f" cx="{p/2}" cy="{p/2}" r=".8"/></pattern>'
            f'<rect x="{gx0 - p/2:.2f}" y="{gy0 - p/2:.2f}" width="{C*p:.1f}" height="{R*p:.1f}" fill="url(#pinF)"/>')
    ic = ''.join(f'<path d="{d}"/>' for d in IC[icon])
    return (f'<svg class="pinart" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" aria-hidden="true">'
            f'<defs><linearGradient id="pinG" gradientUnits="userSpaceOnUse" x1="260" y1="60" x2="610" y2="280"><stop offset="0" stop-color="#f77745"/><stop offset=".5" stop-color="#b462f3"/><stop offset="1" stop-color="#fb8e60"/></linearGradient></defs>'
            f'<g transform="translate(64 140) scale(4.2)"><g class="ln" style="stroke-width:.4">{ic}</g></g>'
            f'<foreignObject x="0" y="283" width="228" height="64"><div xmlns="http://www.w3.org/1999/xhtml" style="font:500 13px/1.5 var(--f-mono);letter-spacing:.06em;color:#6e6e73;text-align:center;word-break:keep-all;text-wrap:pretty">{label}</div></foreignObject>'
            f'<path class="ar" d="M178 190 C205 190 220 190 250 190"/>'
            f'{grid}{dots}</svg>')
BIZ = [
 ('Tactile Worlds', 'flower', 'book', 'TIB · STUDIO · LIBRARY', '촉각 콘텐츠 플랫폼',
  '손끝으로 읽히는 학습 자료를 한곳에 모으고, 무료로 나누고, 함께 만듭니다. 점역사 검수를 거친 촉각 그래픽과 점자 도서를 찾고, Tactile Studio에서 직접 만들어 닷 패드로 바로 읽습니다.',
  ['촉각 그래픽 · 점자 도서 무료', 'Tactile Studio', '지금 쓰는 AI로 연결'], 'tactileworlds.html', 'Tactile Worlds 살펴보기'),
 ('베로니카', 'volcano', 'mic', '“화산 단면을 그려 줘”', '촉각 AI 에이전트',
  '말로 묻고, 듣고, 손끝으로 확인하세요. 음성으로 일상 작업을 돕고, 사진·그림·PDF를 점형 그래픽으로 바꿔 닷패드에서 직접 만져 읽습니다. 한 시간 수업 분량도 10분이면 준비할 수 있어요.',
  ['음성 우선', '사진·PDF → 촉각 그래픽', 'macOS · Windows · Android'], 'https://www.dotincorp.com/ko/service/veronica', '베로니카 살펴보기'),
]
wf = ''.join(f'<li class="wf-card glass up" style="--k:{i+1}"><div class="wf-txt"><span class="wf-no">0{i+1} · {kicker}</span><h3>{n}</h3><p>{d}</p><ul class="pts">' + ''.join(f'<li>{p}</li>' for p in pts) + f'</ul><a class="obtn" href="{href}"' + (' target="_blank" rel="noopener"' if href.startswith('http') else '') + f'>{go} {EXT}</a></div><div class="wf-vis">{pinart(kind, icon, lab)}</div></li>' for i, (n, kind, icon, lab, kicker, d, pts, href, go) in enumerate(BIZ))

# 5) 구매처 데이터(나라별)
RES = [('Australia','Royal Society'),('Austria','fluSoft GbR'),('Bahrain','Topland for People of Determination'),('Belgium','Sensotec Belgium'),('Canada','CNIB'),('Croatia','Tiflo globus'),('Cyprus','VisionAid Technologies Ltd'),('Egypt','Topland for People of Determination'),('Finland','AVIRIS'),('France','Ceciaa'),('France','AVH'),('Germany','fluSoft GbR'),('Germany','Help Tech GmbH'),('Hungary','ALKO-SOFT Nonprofit Bt'),('Ireland','VisionAid Technologies Ltd'),('Italy','Vision Dept srl'),('Japan','Nippon Telesoft'),('Jordan','Topland for People of Determination'),('Kuwait','Topland for People of Determination'),('Luxembourg','Sensotec Belgium'),('Oman','Topland for People of Determination'),('Poland','Harpo Sp. z.o.o.'),('Qatar','Topland for People of Determination'),('Republic of China','Foresight Assistive Technology Inc'),('Romania','Assistive Support SRL'),('Saudi Arabia','Topland for People of Determination'),('Slovakia','KVANT'),('South Africa','Editmicro'),('Sweden','Insyn Scandinavia AB'),('South Korea','Dot incorp.'),('South Korea','파라다이스복지재단'),('South Korea','셀바스헬스케어'),('Switzerland','Accesstech AG'),('Taiwan','Foresight Assistive Technology'),('The Netherlands','Sensotec The Netherlands')] + [('The United States of America', n) for n in ['A.T. Guys','Ability2Access','Advanced Low Vision Technology','Alpha Sensory','Boundless Assistive Tech','Christal Vision','Digital Apex','Dream Vision Group','Florida Vision Technologies','Leading Edge Vision','Louisiana Association for the Blind','LS&S','Magnifiers and More','Mountain View Low Vision','Nanopac','Palmer Vision','Selvas BLV','Sterling Adaptives, LLC','Sweetman Systems','US Computers Inc.','Woodlake Technologies']] + [('United Kingdom','VisionAid Technologies Ltd'),('United Arab Emirates','Topland for People of Determination')]
assert len(RES) == 58, len(RES)
KO = {'Australia':'호주','Austria':'오스트리아','Bahrain':'바레인','Belgium':'벨기에','Canada':'캐나다','Croatia':'크로아티아','Cyprus':'키프로스','Egypt':'이집트','Finland':'핀란드','France':'프랑스','Germany':'독일','Hungary':'헝가리','Ireland':'아일랜드','Italy':'이탈리아','Japan':'일본','Jordan':'요르단','Kuwait':'쿠웨이트','Luxembourg':'룩셈부르크','Oman':'오만','Poland':'폴란드','Qatar':'카타르','Republic of China':'중화민국','Romania':'루마니아','Saudi Arabia':'사우디아라비아','Slovakia':'슬로바키아','South Africa':'남아프리카공화국','Sweden':'스웨덴','South Korea':'대한민국','Switzerland':'스위스','Taiwan':'대만','The Netherlands':'네덜란드','The United States of America':'미국','United Kingdom':'영국','United Arab Emirates':'아랍에미리트'}
REG = {'asia':('아시아·태평양',['Australia','Japan','Republic of China','South Korea','Taiwan']),
       'eu':('유럽',['Austria','Belgium','Croatia','Cyprus','Finland','France','Germany','Hungary','Ireland','Italy','Luxembourg','Poland','Romania','Slovakia','Sweden','Switzerland','The Netherlands','United Kingdom']),
       'am':('아메리카',['Canada','The United States of America']),
       'mea':('중동·아프리카',['Bahrain','Egypt','Jordan','Kuwait','Oman','Qatar','Saudi Arabia','South Africa','United Arab Emirates'])}
reg_of = {c: k for k, (_, cs) in REG.items() for c in cs}
assert all(c in reg_of for c, _ in RES)
groups = {}
for c, n in RES: groups.setdefault(c, []).append(n)
order = sorted(groups, key=lambda c: (list(REG).index(reg_of[c]), KO[c]))
cards = ''
for rk,(rname,cs) in REG.items():
    cs_ = [c for c in groups if reg_of[c]==rk]
    merged = {}                                   # 같은 유통사 목록을 가진 나라끼리 한 카드
    for c in cs_: merged.setdefault(tuple(groups[c]), []).append(c)
    blocks = sorted(merged.items(), key=lambda kv: (-len(kv[0]), -len(kv[1]), KO[sorted(kv[1], key=lambda c: KO[c])[0]]))
    items = ''
    for names, ctys in blocks:
        ctys = sorted(ctys, key=lambda c: KO[c])
        ko = ' · '.join(KO[c] for c in ctys); en = ' · '.join(esc(c) for c in ctys)
        big = ' wide' if len(names) > 6 else ''
        many = ' many' if len(ctys) > 2 else ''
        ns = ''.join(f'<li>{esc(n)}</li>' for n in names)
        items += (f'<li class="rc{big}{many}" data-k="{rk}" data-c="{len(names)}" data-n="{len(ctys)}">'
                  f'<div class="rc-h"><b>{ko}</b><span lang="en">{en}</span></div>'
                  f'<ul class="rc-n">{ns}</ul>' + (f'<span class="rc-c">{len(names)}곳</span>' if len(names) > 1 else '') + '</li>')
    cnt = sum(len(groups[c]) for c in cs_)
    cards += (f'<li class="rg" data-k="{rk}"><div class="rg-h"><h3>{rname}</h3><span>{len(cs_)}개 나라 · {cnt}곳</span></div>'
              f'<ul class="rgrid">{items}</ul></li>\n')
rc = {k: sum(len(groups[c]) for c in groups if reg_of[c] == k) for k in REG}
rchips = f'<li><button type="button" data-k="all" aria-pressed="true">전체<span class="n">{len(RES)}</span></button></li>' + ''.join(f'<li><button type="button" data-k="{k}" aria-pressed="false">{v[0]}<span class="n">{rc[k]}</span></button></li>' for k, v in REG.items())

n_cty = len(groups)
search = f'<label class="rs-find">{ti(IC["search"], 18)}<span class="sr">나라 또는 유통사 이름으로 찾기</span><input type="search" id="rsQ" placeholder="나라 또는 유통사 이름" autocomplete="off"></label>'

part_css = """
.sh{padding-top:72px}
.p-hero .rail{display:block;padding:clamp(56px,8vh,96px) 0 clamp(64px,9vh,104px)}
.p-hero .split{padding-bottom:clamp(40px,6vh,64px)}
.p-hero .r{display:flex;flex-direction:column;align-items:flex-start;gap:28px}
.p-hero .r p{margin:0}
.p-hero .panel{margin:0 var(--g);padding:clamp(16px,2vw,28px)}
.flowmap.wide{aspect-ratio:1000/440;border-radius:calc(var(--r-panel) - clamp(16px,2vw,28px))}
.p-trust .rail{padding:clamp(56px,8vh,96px) var(--g) clamp(24px,4vh,40px)}
.marquee .logo{display:flex;align-items:center;height:80px;padding:0 clamp(28px,3vw,48px)}
.marquee .logo img{height:calc(var(--h,32px) * .72);width:auto;max-width:none;filter:grayscale(1);opacity:.72;transition:filter .3s,opacity .3s}
.marquee .logo:hover img{filter:none;opacity:1}
.p-idx{border-top:1px solid rgba(255,255,255,.1)}
/* 어두운 구역(Tactile Worlds 페이지 .ask 와 같은 #1d1c1b) — 로고 띠 + 기술 파트너 */
.p-dark{position:relative;background:#1d1c1b;color:var(--on-night);overflow:hidden;isolation:isolate}
.p-dark .rail{border-color:rgba(255,255,255,.1)}
.p-trust.p-dark::before{content:"";position:absolute;inset:-20% -10% auto;height:120%;z-index:-1;background:radial-gradient(40% 50% at 15% 10%,rgba(247,119,69,.22),transparent 70%),radial-gradient(40% 50% at 90% 30%,rgba(180,98,243,.2),transparent 70%)}
.p-dark .trust-head{border-top-color:rgba(255,255,255,.14)}
.p-dark .trust-head p,.p-dark .idx-head p,.p-dark .tile p{color:rgba(243,244,242,.68)}
.p-dark .marquee .logo img,.p-dark .tp-lg img{filter:brightness(0) invert(1);opacity:.78}
.p-dark .marquee .logo:hover img{filter:brightness(0) invert(1);opacity:1}
.p-dark .idx-head{border-right-color:rgba(255,255,255,.12)}
.p-dark .tile{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08)}
.p-dark .tile.tp:hover{background:rgba(255,255,255,.09)}
.p-idx.p-dark .idx{padding-bottom:clamp(80px,12vh,140px)}
.tp-lg{height:48px;display:flex;align-items:center;margin-bottom:clamp(24px,4vh,48px)}
.tp-lg img{height:24px;width:auto}
.tile.tp{transition:background .3s,transform .5s var(--ease-out)}
.tile.tp:hover{background:rgba(14,17,19,.07);transform:translateY(-4px)}
.p-types{padding:clamp(80px,12vh,140px) 0}
.p-types .split{padding-bottom:clamp(40px,6vh,64px)}
.duo2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(16px,2vw,24px);padding:0 var(--g)}
.duo2 .glass{display:flex;flex-direction:column;gap:16px;padding:clamp(28px,3.6vw,56px);min-height:340px}
.duo2 h3{margin:0;font:400 clamp(28px,2.6vw,40px)/1.15 var(--f-display);letter-spacing:-.015em}
.duo2 p{margin:0;max-width:44ch;color:var(--ink-2)}
.duo2 ul{list-style:none;margin:auto 0 0;padding:20px 0 0;display:flex;flex-wrap:wrap;gap:8px;border-top:1px solid rgba(14,17,19,.1)}
.duo2 li{padding:8px 14px;border-radius:999px;background:rgba(255,255,255,.7);font-size:14px}
.p-biz{padding:clamp(80px,12vh,140px) 0}
.p-biz .split{padding-bottom:clamp(48px,7vh,80px)}
.wf-card .pts{list-style:none;margin:24px 0 28px;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.wf-card .pts li{padding:8px 14px;border-radius:999px;background:rgba(255,255,255,.7);font-size:14px;color:var(--ink-2)}
.p-res .rail{padding:clamp(80px,12vh,140px) 0 clamp(80px,12vh,120px)}
.p-res .inner{padding:0 var(--g)}
.p-res h2.big{margin:16px 0 0;font:400 clamp(34px,3.8vw,56px)/1.12 var(--f-display);letter-spacing:-.02em}
.rs-lead{margin:18px 0 0;max-width:56ch;color:var(--ink-2)}.rs-lead b{font-weight:600;color:var(--ink)}
.rs-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;margin:clamp(40px,6vh,64px) 0 clamp(32px,5vh,48px)}
.rs-find{display:flex;align-items:center;gap:10px;height:44px;min-width:min(320px,100%);padding:0 16px;border:1px solid rgba(14,17,19,.14);border-radius:999px;background:rgba(255,255,255,.7);color:var(--muted)}
.rs-find:focus-within{border-color:var(--ink);color:var(--ink)}
.rs-find input{flex:1;min-width:0;border:0;background:transparent;font:400 15px/1 var(--f-body);color:var(--ink);outline:none}
.ctys{list-style:none;margin:0;padding:0;display:grid;gap:clamp(40px,6vh,64px)}
.rg-h{display:flex;align-items:baseline;justify-content:space-between;gap:16px;padding-bottom:16px;margin-bottom:20px;border-bottom:1px solid rgba(14,17,19,.14)}
.rg-h h3{margin:0;font:400 clamp(24px,2.2vw,32px)/1.15 var(--f-display);letter-spacing:-.015em}
.rg-h span{font:500 13px/1 var(--f-mono);letter-spacing:.04em;color:var(--muted)}
.rgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:clamp(12px,1.4vw,16px);grid-auto-flow:row dense}
.rc{position:relative;display:flex;flex-direction:column;gap:14px;padding:clamp(20px,1.8vw,26px);border-radius:var(--r-card);background:rgba(255,255,255,.62);border:1px solid rgba(14,17,19,.06);transition:background .25s,transform .4s var(--ease-out)}
.rc:hover{background:#fff;transform:translateY(-2px)}
.rc.wide{grid-column:1/-1}
.rc.many{grid-column:span 2}
.rc-h{display:flex;flex-direction:column;gap:6px;padding-right:48px}
.rc-h b{font:600 17px/1.35 var(--f-body);word-break:keep-all}
.rc-h span{font:500 var(--fs-label)/1.5 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.rc-n{list-style:none;margin:0;padding:14px 0 0;border-top:1px solid rgba(14,17,19,.08);display:grid;gap:6px;color:var(--ink-2);font-size:15px;line-height:1.45}
.rc.wide .rc-n{grid-template-columns:repeat(auto-fill,minmax(220px,1fr));column-gap:24px}
.rc-c{position:absolute;top:clamp(20px,1.8vw,26px);right:clamp(20px,1.8vw,26px);font:500 12px/1 var(--f-mono);color:var(--muted)}
@media (max-width:640px){.rc.many{grid-column:auto}}
@media (prefers-reduced-motion:reduce){.rc{transition:none}.rc:hover{transform:none}}
.rs-none{margin:24px 0 0;color:var(--muted)}
.rs-note{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;margin-top:clamp(32px,5vh,48px);padding-top:24px;border-top:1px solid rgba(14,17,19,.1);color:var(--ink-2)}
.rs-note p{margin:0;max-width:64ch}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.sol-end{padding:0}
/* 둥글기 — 메인(index) 카드와 같게: 큰 판 --r-frame 28, 카드 --r-card 20 (12/07 YOUNG) */
.p-hero .panel.glass,.duo2 .glass,.wf-card.glass{border-radius:var(--r-frame)}
.flowmap.wide{border-radius:calc(var(--r-frame) - clamp(16px,2vw,28px) + 8px)}
.p-idx .tile{border-radius:var(--r-card)}
.wf-vis{border-radius:var(--r-card)}

.sol-end .end{max-width:none;margin:0;border-radius:0}
@media (max-width:860px){.duo2{grid-template-columns:1fr}.duo2 .glass{min-height:0}.flowmap.wide{aspect-ratio:1/1}.marquee .logo{height:72px}}
@media (prefers-reduced-motion:reduce){.tile.tp,.marquee .logo img{transition:none}.tile.tp:hover{transform:none}}
"""
end_media = sol[sol.index('<section class="sol-end"'):sol.index('</section>', sol.index('<section class="sol-end"')) + len('</section>')]
end_html = (end_media.replace('aria-labelledby="endTitle"', 'aria-labelledby="pEnd"').replace('id="endTitle"', 'id="pEnd"')
            .replace(re.search(r'<h2 id="pEnd">.*?</h2>', end_media.replace('id="endTitle"', 'id="pEnd"'), re.S).group(0), '<h2 id="pEnd">혁신을 넘어, 포용으로.</h2>'))
end_html = re.sub(r'(<h2 id="pEnd">.*?</h2>\s*)<p>.*?</p>', r'\1<p>닷과 함께 만드는 비즈니스 임팩트. CSR, 콘텐츠, 기술 연동까지 기업을 위한 맞춤형 협력 모델을 설계해드립니다.</p>', end_html, flags=re.S)
end_html = end_html.replace('>도입 문의</a>', '>제휴 문의</a>')

part_main = f"""  <section class="sh aura p-hero" aria-labelledby="pTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Partnership</span><h1 id="pTitle" data-words>하드웨어 유통부터 기술 솔루션 연동까지</h1></div><div class="r"><p>닷의 B2B 유통 파트너 프로그램은 파트너사의 수익성 높은 비즈니스를 위해 설계되었습니다. 매력적인 B2B 단가(MOQ 기반)를 제공하며, 즉각적인 판매 활동을 위한 전문 영업 및 마케팅 키트를 지원합니다.</p><a class="obtn" href="contact.html?type=dev">제휴 문의 <svg aria-hidden="true" class="ti" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-right"/></svg></a></div></div>
      <div class="panel glass up">{flow}</div>
    </div>
  </section>

  <section class="p-trust p-dark" data-tone="dark" aria-labelledby="wTitle">
    <div class="rail">
      <div class="trust-head"><h2 id="wTitle">함께하는 곳</h2><p>기업 · 대학 · 기관 파트너</p></div>
      {marquee}
    </div>
  </section>

  <section class="p-idx p-dark" data-tone="dark" aria-labelledby="tTitle">
    <div class="rail idx">
      <div class="idx-head"><span class="chip-o" style="align-self:flex-start">Trusted by industry leaders</span><h2 id="tTitle" data-words>선도 기업들이 선택한 포용적 사업 파트너, Dot Inc.</h2><p>글로벌 기업들과 함께, 모두를 위한 기술 혁신을 실현하고 있습니다.</p></div>
      <div class="idx-body">{tiles}</div>
    </div>
  </section>

  <section class="p-biz" aria-labelledby="bTitle">
    <div class="rail"><div class="split"><div><span class="chip-o">Core services</span><h2 id="bTitle" data-words>닷 패드 위의 두 가지 <em>핵심 서비스</em></h2></div><p>콘텐츠는 Tactile Worlds가, 일상 작업은 베로니카가 맡습니다. 파트너십을 통해 기술의 가치를 확장하고, 모두가 함께하는 미래를 설계합니다.</p></div></div>
    <ol class="wf-list">{wf}</ol>
  </section>

  <section class="p-types aura" aria-labelledby="yTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Partnership</span><h2 id="yTitle" class="fx-sweep" data-words>귀사의 비즈니스에 맞는 파트너십을 선택하세요.</h2></div><p>B2G(기관 맞춤형 솔루션)와 달리, 파트너사가 하드웨어 유통에 집중하여 빠르고 명확하게 시장을 선점할 수 있도록 돕는 최적화된 프로그램입니다.</p></div>
      <div class="duo2">
        <article class="glass up"><span class="chip-o" style="align-self:flex-start">Business partner</span><h3>비즈니스 파트너</h3><p>경쟁력 있는 B2B 단가(하드웨어 기준)와 MOQ 정책, 전문 영업 및 마케팅 자료를 지원받아 귀사의 비즈니스를 빠르고 효율적으로 성장시켜 보세요.</p><ul><li>B2B 단가</li><li>MOQ 정책</li><li>영업 · 마케팅 자료</li></ul></article>
        <article class="glass up" style="transition-delay:90ms"><span class="chip-o" style="align-self:flex-start">Solution &amp; tech partner</span><h3>솔루션 &amp; 기술 파트너</h3><p>귀사의 기술과 콘텐츠로 포용 교육을 실현해보세요. Tactile Worlds와 베로니카, 닷 패드 연동으로 핵심 목표를 함께 이룹니다.</p><ul><li>Tactile Worlds 콘텐츠</li><li>베로니카</li><li>닷 패드 연동</li></ul></article>
      </div>
    </div>
  </section>

  <section class="p-res aura" id="resellers" aria-labelledby="rTitle">
    <div class="rail"><div class="inner">
      <span class="chip-o">Resellers</span><h2 class="big" id="rTitle" data-words>제품 구매처</h2>
      <p class="rs-lead">전세계 믿을 수 있는 유통사에서 닷 패드를 구매하실 수 있습니다. <b>{n_cty}개 나라 · {len(RES)}곳</b></p>
      <div class="rs-bar"><ul class="chips" role="group" aria-label="지역 거르기" data-filter="#ctys" data-live="rLive">{rchips}</ul>{search}</div>
      <p class="sr" id="rLive" role="status"></p>
      <ul class="ctys" id="ctys">
{cards}      </ul>
      <p class="rs-none" id="rsNone" hidden>찾는 구매처가 없습니다. info@dotincorp.com으로 문의 주시기 바랍니다.</p>
      <div class="rs-note"><p>닷 패드 외 다른 제품에 대한 구매 문의는 info@dotincorp.com으로 문의 주시기 바랍니다.</p><a class="obtn" href="https://www.dotincorp.com/ko/customer/reseller" target="_blank" rel="noopener">구매처 연락처 보기 {EXT}</a></div>
    </div></div>
  </section>

{end_html}"""

res_js = """<script>
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
  var bar=document.querySelector('[data-filter="#ctys"]'),q=document.getElementById('rsQ'),items=[].slice.call(document.querySelectorAll('#ctys .rc')),groupsEl=[].slice.call(document.querySelectorAll('#ctys .rg')),live=document.getElementById('rLive'),none=document.getElementById('rsNone'),reg='all';
  items.forEach(function(it){it._t=it.textContent.toLowerCase();});
  function run(){var s=(q.value||'').trim().toLowerCase(),n=0,c=0;
    items.forEach(function(it){var on=(reg==='all'||it.dataset.k===reg)&&(!s||it._t.indexOf(s)>-1);it.hidden=!on;if(on){c+=+(it.dataset.n||1);n+=+(it.dataset.c||1);}});
    groupsEl.forEach(function(g){g.hidden=!g.querySelector('.rc:not([hidden])');});none.hidden=c>0;live.textContent=c?T('나라 {c}곳, 유통사 {n}곳',{c:c,n:n}):T('찾는 구매처가 없습니다');}
  bar.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
    bar.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});reg=b.dataset.k;run();});
  q.addEventListener('input',run);
  // 핀 그림: 카드가 화면에 들어오면 핀이 솟음(.up 이 rv-in 을 받음). 움직임 줄이기면 CSS가 바로 보여줌
})();
</script>"""
html_out = page('파트너', None, part_css, part_main, res_js)
open(ROOT + 'partners.html', 'w', encoding='utf-8').write(html_out)
print('partners ok', n_cty)
