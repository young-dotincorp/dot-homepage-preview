# 뉴스룸(news.html) · 파트너(partners.html) 만들기 — 머리·메뉴·바닥은 solutions.html 에서 그대로 가져온다.
# 내용은 dotincorp.com/ko/news · /sales/b2b · /customer/reseller 문장(새 문구는 ※ 표시, 대표님 확인).
import re, html
ROOT = '/home/claude/hp/'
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
:focus-visible{outline:2px solid #2f7bff;outline-offset:3px;border-radius:6px}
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
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 24px;padding:0;list-style:none}
.chips button{height:36px;padding:0 16px;border:1px solid var(--line);border-radius:999px;background:transparent;color:var(--ink-2);font:500 14px/1 var(--f-body);cursor:pointer;transition:background .2s,color .2s,border-color .2s}
.chips button:hover{border-color:var(--ink)}
.chips button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:#fff}
.chips .n{margin-left:6px;font:500 12px/1 var(--f-mono);opacity:.6}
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

rows = ''
for d, o, t, u, img, k in NEWS:
    rows += (f'<li class="nr" data-k="{k}"><a href="{esc(u)}" target="_blank" rel="noopener">'
             f'<time datetime="{d}">{dk(d)}</time><span class="src">{esc(o)}<em>{KIND[k]}</em></span>'
             f'<span class="tt">{esc(t)}<span class="sr">(새 창)</span></span>'
             f'<span class="th"><img src="{S3}{img}" alt="" loading="lazy"></span>{EXT}</a></li>\n')
counts = {k: sum(1 for n in NEWS if n[5] == k) for k in KIND}
chips = f'<li><button type="button" data-k="all" aria-pressed="true">전체<span class="n">{len(NEWS)}</span></button></li>' + ''.join(
    f'<li><button type="button" data-k="{k}" aria-pressed="false">{v}<span class="n">{counts[k]}</span></button></li>' for k, v in KIND.items())

news_css = '''
/* 뉴스룸 — TwelveLabs newsroom 짜임: 나뉜 첫 화면 → 굵직한 소식 두 장 → 거르기 + 날짜·매체·제목 목록 */
.hl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(16px,2vw,24px);padding:0 var(--g) clamp(8px,2vh,16px)}
.hl a{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:48px;min-height:clamp(280px,34vw,420px);padding:clamp(24px,3vw,40px);border-radius:var(--r-card);text-decoration:none;color:#fff;overflow:hidden;isolation:isolate;background:var(--grad-deep)}
.hl a::after{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(70% 60% at 85% 10%,rgba(240,138,99,.45),transparent 70%),radial-gradient(60% 60% at 10% 100%,rgba(196,138,240,.35),transparent 70%);transition:opacity .4s}
.hl a:hover::after{opacity:.75}
.hl .k{font:500 12px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:rgba(255,255,255,.75)}
.hl b{display:block;margin-top:14px;font:400 clamp(30px,3.4vw,52px)/1.05 var(--f-display);letter-spacing:-.025em}
.hl p{margin:0;max-width:44ch;color:rgba(255,255,255,.82);word-break:keep-all}
.hl .go{display:inline-flex;align-items:center;gap:8px;margin-top:16px;font-weight:500}
.nl{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.nr a{display:grid;grid-template-columns:120px 160px minmax(0,1fr) 132px 20px;gap:clamp(16px,2vw,32px);align-items:center;padding:22px 0;border-bottom:1px solid var(--line);text-decoration:none;transition:background .25s,padding .25s var(--ease-out)}
.nr a:hover{background:rgba(255,255,255,.6);padding-inline:16px}
.nr time{font:500 13px/1 var(--f-mono);color:var(--muted);letter-spacing:.04em}
.nr .src{display:flex;flex-direction:column;gap:6px;font-weight:600}
.nr .src em{font:500 12px/1 var(--f-body);font-style:normal;color:var(--muted)}
.nr .tt{font:400 clamp(17px,1.35vw,21px)/1.45 var(--f-body);word-break:keep-all}
.nr .th{aspect-ratio:16/10;border-radius:10px;overflow:hidden;background:#e7e7e3}
.nr .th img{width:100%;height:100%;object-fit:cover;transition:transform .5s var(--ease-out)}
.nr a:hover .th img{transform:scale(1.05)}
.nr svg{color:var(--muted)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.more{display:flex;justify-content:center;padding:clamp(40px,6vh,64px) 0 clamp(96px,14vh,160px)}
@media (max-width:860px){
 .hl{grid-template-columns:1fr}
 .nr a{grid-template-columns:minmax(0,1fr) 96px;grid-template-areas:"m th" "tt th";row-gap:8px}
 .nr time,.nr .src{grid-area:m}.nr .src{display:none}.nr .tt{grid-area:tt}.nr .th{grid-area:th}.nr svg{display:none}
 .nr a:hover{padding-inline:0}
}
@media (prefers-reduced-motion:reduce){.nr a,.nr .th img{transition:none}}
'''
news_main = f'''  <section class="sh" aria-labelledby="nTitle">
    <div class="rail">
      <div><span class="chip-o">Newsroom</span><h1 id="nTitle" data-words>회사소식</h1></div>
      <div class="r"><p>닷의 최신 소식을 확인해보세요.</p><a class="obtn" href="#list">최근 소식 {len(NEWS)}건 <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5l0 14"/> <path d="M18 13l-6 6"/> <path d="M6 13l6 6"/></svg></a></div>
    </div>
  </section>

  <section class="hls" aria-label="주요 소식">
    <div class="rail"><div class="hl">
      <a class="up" href="https://kr.aving.net/news/articleView.html?idxno=1816980" target="_blank" rel="noopener"><div><span class="k">CES 2027 · Innovation Award</span><b>CES 2027 혁신상</b></div><div><p>닷 · 모트렉스 공동 개발 로보택시 인포테인먼트 인터페이스 GAM(Greater Accessible Mobility)</p><span class="go">기사 보기 {EXT}</span></div></a>
      <a class="up" href="https://www.ablenews.co.kr/news/articleView.html?idxno=233833" target="_blank" rel="noopener"><div><span class="k">Helen Keller Foundation</span><b>2026 AccessAbility Awards</b></div><div><p>한 줄 점자 넘어 촉각 그래픽까지, 국내 접근성 기술 미국서 수상</p><span class="go">기사 보기 {EXT}</span></div></a>
    </div></div>
  </section>

  <section class="blk" id="list" aria-labelledby="lTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Press</span><h2 id="lTitle">언론 보도</h2></div><p>기사 제목을 누르면 매체 페이지가 새 창으로 열립니다.</p></div>
      <div class="inner">
        <ul class="chips" role="group" aria-label="소식 거르기" data-filter="#nl" data-live="nLive">{chips}</ul>
        <p class="sr" id="nLive" role="status"></p>
        <ol class="nl" id="nl">
{rows}        </ol>
        <div class="more"><a class="obtn" href="https://www.dotincorp.com/ko/news" target="_blank" rel="noopener">지난 소식 더 보기 {EXT}</a></div>
      </div>
    </div>
  </section>'''
open(ROOT + 'news.html', 'w', encoding='utf-8').write(page('회사소식', 'company.html', news_css, news_main, filt_js('#nl', '.nr')))

# ─────────────────────────── 파트너 ───────────────────────────
TECH = [
 ('apple', 'Apple', '기술 생태계', 'iOS 연동 API로 촉각 생태계 구축', 'Dot Pad 택타일 API - iOS 공식 연동으로 촉각 앱 생태계 확장'),
 ('microsoft', 'Microsoft', 'AI 기술', 'AI 기반 촉각 변환 기술 (Dot Vista)', 'MS Build 2025 컨퍼런스에서 AI 기술 시연, 개발자 생태계 공략'),
 ('google', 'Google', '접근성', '구글 교육 플랫폼의 파트너, 닷 패드', '구글(Google)과 파트너십 체결 이후 닷 패드 크롬 OS 네이티브 연동으로 포용적 교육 생태계 및 웹 접근성 솔루션 확대'),
]
tech = ''.join(f'<li class="tc glass up"><div class="lg"><img src="assets/partners/{k}.svg" alt="{n}" loading="lazy"></div><span class="k">닷 × {n} · {c}</span><h3>{t}</h3><p>{d}</p></li>' for k, n, c, t, d in TECH)
WALL = [('aph', 'APH (American Printing House)'), ('johns_hopkins', 'Johns Hopkins University'), ('columbia', 'Columbia University'), ('hanyang_erica', '한양대학교 ERICA'), ('dongascience', '동아사이언스'), ('motrex', '모트렉스'), ('mangoslab', '망고슬래브'), ('nmk', 'NMK'), ('pps', '조달청')]
wall = ''.join(f'<li><img src="assets/partners/{k}.svg" alt="{n}" loading="lazy"></li>' for k, n in WALL)
BIZ = [
 ('Dot Apps', '귀사의 핵심 디지털 콘텐츠(STEM)를 촉각 기반으로 재창조해 보세요. Dot Apps는 귀사의 콘텐츠 자산을 점자와 촉각 그래픽으로 변환하여, 새로운 시장과 사용자층에게 도달할 수 있는 강력한 솔루션입니다.'),
 ('Dot Vista', '닷의 강력한 AI 엔진, Dot Vista를 경험해 보세요. 이미지, 도형, UI 등 모든 시각 정보를 실시간으로 분석하여 Dot Pad에 완벽하게 자동 변환합니다.'),
 ('Dot Cane', 'Dot AI 엔진이 교과서 속 복잡한 그래프와 다이어그램, 이미지를 실시간으로 분석하여 만질 수 있는 촉각 그래픽으로 자동 변환합니다.'),
]
biz = ''.join(f'<li class="up"><span class="no">0{i+1}</span><h3>{n}</h3><p>{d}</p></li>' for i, (n, d) in enumerate(BIZ))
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
for c in order:
    ns = ''.join(f'<li>{esc(n)}</li>' for n in groups[c])
    cards += f'<li class="cty" data-k="{reg_of[c]}" data-c="{len(groups[c])}"><h3>{KO[c]}<span lang="en">{esc(c)}</span></h3><ul>{ns}</ul></li>\n'
rc = {k: sum(len(groups[c]) for c in groups if reg_of[c] == k) for k in REG}
rchips = f'<li><button type="button" data-k="all" aria-pressed="true">전체<span class="n">{len(RES)}</span></button></li>' + ''.join(f'<li><button type="button" data-k="{k}" aria-pressed="false">{v[0]}<span class="n">{rc[k]}</span></button></li>' for k, v in REG.items())

part_css = '''
/* 파트너 — TwelveLabs /partners 짜임: 나뉜 첫 화면 → 기술 파트너 큰 카드 → 함께하는 곳 로고 벽 → 사업 솔루션 → 나라별 유통사(지역 거르기) → 마무리 */
.tl{list-style:none;margin:0;padding:0 var(--g);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2vw,24px)}
.tc{display:flex;flex-direction:column;gap:14px;padding:clamp(24px,2.6vw,36px);min-height:340px}
.tc .lg{height:56px;display:flex;align-items:center;margin-bottom:auto}
.tc .lg img{height:36px;width:auto}
.tc .k{margin-top:40px;font:500 12px/1 var(--f-mono);letter-spacing:.06em;color:var(--muted)}
.tc h3{margin:0;font:400 clamp(22px,1.8vw,28px)/1.25 var(--f-display);letter-spacing:-.01em;word-break:keep-all}
.tc p{margin:0;color:var(--ink-2);word-break:keep-all}
.wall{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--line)}
.wall li{display:flex;align-items:center;justify-content:center;height:clamp(120px,11vw,168px);border-bottom:1px solid var(--line)}
.wall li:not(:nth-child(3n)){border-right:1px solid var(--line)}
.wall img{max-height:40px;max-width:60%;width:auto;filter:grayscale(1);opacity:.7;transition:filter .3s,opacity .3s}
.wall li:hover img{filter:none;opacity:1}
.bz{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--line)}
.bz li{padding:clamp(28px,3vw,40px) clamp(20px,2.4vw,32px) clamp(36px,4vw,56px) 0}
.bz li+li{border-left:1px solid var(--line);padding-left:clamp(20px,2.4vw,32px)}
.bz .no{font:500 13px/1 var(--f-mono);color:var(--muted)}
.bz h3{margin:24px 0 14px;font:400 clamp(26px,2.4vw,36px)/1.1 var(--f-display);letter-spacing:-.02em}
.bz p{margin:0;color:var(--ink-2);word-break:keep-all}
.ctys{list-style:none;margin:0;padding:0;columns:4 240px;column-gap:clamp(20px,2.4vw,32px)}
.cty{break-inside:avoid;padding:20px 0 24px;border-top:1px solid var(--line)}
.cty h3{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:0 0 12px;font:600 16px/1.3 var(--f-body)}
.cty h3 span{font:500 11px/1 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);text-align:right}
.cty ul{list-style:none;margin:0;padding:0;display:grid;gap:6px;color:var(--ink-2);font-size:15px}
.res-note{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;margin:clamp(32px,5vh,48px) 0 0;padding:24px 0 clamp(96px,14vh,160px);border-top:1px solid var(--line);color:var(--ink-2)}
.res-note p{margin:0;word-break:keep-all}
.pend{padding:0 0 clamp(80px,12vh,140px)}
.pend .box{position:relative;overflow:hidden;margin:0 var(--g);padding:clamp(40px,6vw,96px);border-radius:var(--r-card);background:var(--grad-deep);color:#fff;isolation:isolate}
.pend .box::after{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(60% 70% at 90% 0%,rgba(240,138,99,.4),transparent 70%),radial-gradient(50% 60% at 0% 100%,rgba(196,138,240,.32),transparent 70%)}
.pend .k{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:rgba(255,255,255,.7)}
.pend h2{margin:18px 0 16px;max-width:18ch;font:400 clamp(32px,3.6vw,56px)/1.12 var(--f-display);letter-spacing:-.02em;word-break:keep-all}
.pend p{margin:0 0 32px;max-width:48ch;color:rgba(255,255,255,.82);word-break:keep-all}
.pend .obtn{color:#fff}.pend .obtn:hover{background:#fff;color:var(--ink);border-color:#fff}
@media (max-width:860px){.tl,.bz{grid-template-columns:1fr}.bz li+li{border-left:0;border-top:1px solid var(--line);padding-left:0}.wall{grid-template-columns:repeat(2,minmax(0,1fr))}.wall li:not(:nth-child(3n)){border-right:0}.wall li:nth-child(odd){border-right:1px solid var(--line)}.tc{min-height:0}}
@media (prefers-reduced-motion:reduce){.wall img{transition:none}}
'''
part_main = f'''  <section class="sh" aria-labelledby="pTitle">
    <div class="rail">
      <div><span class="chip-o">Partnership</span><h1 id="pTitle" data-words>하드웨어 유통부터 기술 솔루션 연동까지</h1></div>
      <div class="r"><p>닷의 B2B 유통 파트너 프로그램은 파트너사의 수익성 높은 비즈니스를 위해 설계되었습니다. 매력적인 B2B 단가(MOQ 기반)를 제공하며, 즉각적인 판매 활동을 위한 전문 영업 및 마케팅 키트를 지원합니다.</p><a class="obtn" href="https://www.dotincorp.com/ko/contact" target="_blank" rel="noopener">제휴 문의 {EXT}</a></div>
    </div>
  </section>

  <section class="blk first" aria-labelledby="tTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Trusted by industry leaders</span><h2 id="tTitle">선도 기업들이 선택한 포용적 사업 파트너, Dot Inc.</h2></div><p>글로벌 기업들과 함께, 모두를 위한 기술 혁신을 실현하고 있습니다.</p></div>
      <ul class="tl">{tech}</ul>
    </div>
  </section>

  <section class="blk" aria-labelledby="wTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">With us</span><h2 id="wTitle">함께하는 곳</h2></div><p>기업 · 대학 · 기관 파트너</p></div>
      <ul class="wall">{wall}</ul>
    </div>
  </section>

  <section class="blk" aria-labelledby="bTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Dot for business</span><h2 id="bTitle">Dot의 기술과 소프트웨어로, 더 나은 미래로.</h2></div><p>파트너십을 통해 기술의 가치를 확장하고, 모두가 함께하는 미래를 설계합니다.</p></div>
      <div class="inner"><ol class="bz">{biz}</ol></div>
    </div>
  </section>

  <section class="blk" id="resellers" aria-labelledby="rTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Resellers</span><h2 id="rTitle">제품 구매처</h2></div><p>전세계 믿을 수 있는 유통사에서 닷 패드를 구매하실 수 있습니다. 가장 가까운 구매처를 확인해 보세요.</p></div>
      <div class="inner">
        <ul class="chips" role="group" aria-label="지역 거르기" data-filter="#ctys" data-live="rLive">{rchips}</ul>
        <p class="sr" id="rLive" role="status"></p>
        <ul class="ctys" id="ctys">
{cards}        </ul>
        <div class="res-note"><p>유통사 연락처와 취급 품목은 구매처 페이지에서 확인하실 수 있습니다. 닷 패드 외 다른 제품에 대한 구매 문의는 info@dotincorp.com으로 문의 주시기 바랍니다.</p><a class="obtn" href="https://www.dotincorp.com/ko/customer/reseller" target="_blank" rel="noopener">구매처 연락처 보기 {EXT}</a></div>
      </div>
    </div>
  </section>

  <section class="pend" aria-labelledby="eTitle">
    <div class="box up"><span class="k">OUR PARTNERSHIP</span><h2 id="eTitle">혁신을 넘어, 포용으로. 닷과 함께 만드는 비즈니스 임팩트</h2><p>CSR, 콘텐츠, 기술 연동까지 기업을 위한 맞춤형 협력 모델을 설계해드립니다.</p><a class="obtn" href="https://www.dotincorp.com/ko/contact" target="_blank" rel="noopener">제휴 문의 {EXT}</a></div>
  </section>'''
open(ROOT + 'partners.html', 'w', encoding='utf-8').write(page('파트너', None, part_css, part_main, filt_js('#ctys', '.cty').replace("+'건'", "+'곳'")))
print('ok')
