# 닷 셀 제품 페이지(dotcell.html) 만들기 — 머리·메뉴·바닥·공용 <style> 은 dotpadx.html 에서 그대로 가져온다(같은 제품 페이지 짜임).
# 문장은 dotincorp.com/ko/product/dotcell 그대로(띄어쓰기·합니다체만 다듬음 — ※ 표시, 대표님 확인).
# 영상: assets/dotcell-act.mp4 (팀원 작업 «act motion» 3840 → 1920 웹용) · 그림: assets/dotcell-explode.webp(같은 영상 7초 장면).
# 활용 사례 그림: assets/iso-ill.js(공용 아이소 선화 부품) + assets/dotcell-ill.js(이 페이지 6장면).
import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ gen_dotcell.py 은퇴(12/17): dotcell.html 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
from genlib import put_css
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'   # 12/10: 고정 경로(/home/claude/hp) 대신 저장소 기준
src = open(ROOT + 'dotpadx.html', encoding='utf-8').read()
HEAD = src[:src.index('<main')]
FOOT = src[src.index('</main>'):]
# 제품 페이지 전용 스크립트(FAQ·이야기 탭)는 빼고 site.js 만 남긴다
FOOT = FOOT[:FOOT.index('<script src="assets/site.js')] + '<script src="assets/site.js?v=1215e" defer></script>\n<script src="assets/footer.js?v=1208a" defer></script>\n<script src="assets/iso-ill.js?v=1208a"></script>\n<script src="assets/dotcell-ill.js?v=1210a"></script>\n<script src="assets/mega.js?v=1217b" defer></script>\n</body>\n</html>\n'
HEAD = re.sub(r'<title>.*?</title>', '<title>닷 셀 · Dot Inc. (시안)</title>', HEAD)
HEAD = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="소재의 혁신으로 사이즈도 줄이고 가격까지 낮춘 차세대 촉각 셀, 닷 셀."', HEAD)

PAUSE = '<button class="vctl" type="button" aria-label="배경 영상 멈춤"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M6 5m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/> <path d="M14 5m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/></svg></button>'

CSS = '''
/* ===== 닷 셀 (gen_dotcell.py) ===== */
.dc-hero{background:#000}
.dc-hero video{object-fit:contain;background:#000}
.dc-hero .pd-film-shade{background:linear-gradient(90deg,rgba(0,0,0,.72) 0%,rgba(0,0,0,.35) 38%,rgba(0,0,0,0) 60%)}
.dc-hero .pd-film-copy{top:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start}
.dc-hero h1{margin:14px 0 0;font:400 clamp(48px,6vw,96px)/1 var(--f-display);letter-spacing:-.035em}
.dc-hero p{margin:20px 0 0;max-width:30ch;font-size:clamp(17px,1.35vw,21px);color:rgba(243,244,242,.86);word-break:keep-all}
.dc-hero .chip-o{color:#fff;border-color:rgba(255,255,255,.5)}
.dc-spec .pd-spec-img img{border-radius:var(--r-media);background:#000}
.pd-spec dd b.w{font-size:clamp(34px,3.6vw,56px);line-height:1.05;letter-spacing:-.02em;text-align:right;word-break:keep-all}
/* 마무리 띠 — 셀을 오른쪽으로(4K 원본에서 만든 dotcell-cta.webp), 글은 왼쪽 가운데. 위아래 여백 같게, 바닥 메뉴와 사이 빈 띠 없음 */
.sol-end{padding-top:0;padding-bottom:0}
.sol-end .dc-end-bg{object-position:50% 50%}
.sol-end .end .copy{min-height:680px;max-width:min(820px,58vw);justify-content:center;padding-top:clamp(80px,11vh,120px);padding-bottom:clamp(80px,11vh,120px)}
.sol-end .end h2{font-size:clamp(40px,4.6vw,76px)}
.sol-end .end p{max-width:46ch}
@media (max-width:860px){.sol-end .end .copy{min-height:560px;max-width:none;padding-top:72px;padding-bottom:72px}}
/* 활용 사례 — tactileworlds 선화 타일과 같은 판 */
.dc-use{border-top:1px solid var(--line);padding-bottom:clamp(72px,11vh,128px)}
.dc-use .ill-head{padding-top:clamp(72px,11vh,128px);padding-bottom:clamp(48px,7vh,80px)}
.dc-use .ill-head h2{margin:18px 0 0;font:400 clamp(30px,3.4vw,52px)/1.12 var(--f-display);letter-spacing:-.02em;word-break:keep-all;text-wrap:balance}
.dc-use .ill-head .r{align-self:end;display:flex;flex-direction:column;align-items:flex-start;gap:20px;max-width:480px}
.dc-use .ill-head .r p{margin:0;color:var(--ink-2);word-break:keep-all}
.ill-list{list-style:none;margin:0;padding:0 var(--g);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,1.6vw,24px);row-gap:clamp(40px,6vh,64px)}
.ill{aspect-ratio:1;border-radius:var(--r-card);background:rgba(14,17,19,.04);overflow:hidden}
.ill svg{display:block;width:100%;height:100%}
.ill-list .k{display:block;margin-top:22px;font:500 13px/1 var(--f-mono,var(--f-body));letter-spacing:.08em;color:var(--muted)}
.ill-list h3{margin:10px 0 10px;font:400 clamp(22px,1.9vw,30px)/1.2 var(--f-display);letter-spacing:-.01em;word-break:keep-all}
.ill-list p{margin:0;max-width:36ch;color:var(--ink-2);word-break:keep-all}
@media (max-width:1080px){.ill-list{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.ill-list{grid-template-columns:1fr}.dc-hero .pd-film-shade{background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(0,0,0,.75) 100%)}.dc-hero video{object-fit:cover}}
'''
HEAD = put_css(HEAD, CSS)

USES = [
 ('beauty', '뷰티', '피부 마사지기', '주름 개선용 안면 마스크에 촉각 셀을 활용하는 등의 방식으로 뷰티 산업에 적용될 수 있습니다.'),
 ('finance', '금융', '점자 OTP', '점자 셀을 통해 일회용 비밀번호를 생성하는 OTP 또는 ATM 등 금융 관련 기기에 활용할 수 있습니다.'),
 ('health', '헬스케어', '혈당측정기', '혈당계 및 혈압계 측정 시 해당 내용을 점자로 출력해, 공공장소에서도 자유롭게 정보를 확인할 수 있습니다.'),
 ('car', '자동차', '스티어링 촉각 기능', '차량 스티어링 휠에 통합된 촉각 셀을 통해 자동차 운전자에게 졸음운전 및 차선 이탈에 대한 경고를 제공할 수 있습니다.'),
 ('media', '미디어', '그래픽 디스플레이', '입체적으로 시각과 촉각 효과를 동시에 보여줄 수 있도록 촉각 디스플레이를 활용할 수 있습니다.'),
 ('edu', '교육', '교육용 디스플레이', '시각장애인이 문자, 이미지 및 수학 그래프를 이해하는 데 도움을 줄 수 있는 교육 보조재로 사용할 수 있습니다.'),
]
tiles = '\n'.join(f'      <li class="up"><div class="ill" data-ill="{k}"></div><span class="k">{i+1:02d} · {f}</span><h3>{t}</h3><p>{d}</p></li>' for i, (k, f, t, d) in enumerate(USES))

MAIN = f'''<main id="main">
  <!-- 첫 화면 — 팀원 작업 닷 셀 영상(윤곽 빛 → 분해 → 조립 → 핀) 화면 가득 + 왼쪽 아래 이름. 문장은 dotincorp.com/ko/product/dotcell -->
  <section class="media pd-film dc-hero" data-tone="dark" aria-labelledby="dcTitle">
    <video src="assets/dotcell-act.mp4" poster="assets/dotcell-act-poster.jpg" muted loop playsinline preload="auto" data-auto aria-hidden="true"></video>
    <div class="pd-film-shade" aria-hidden="true"></div>
    <div class="rail pd-film-copy">
      <span class="chip-o">Dot Cell</span>
      <h1 id="dcTitle">닷 셀</h1>
      <p>소재의 혁신으로 사이즈도 줄이고 가격까지 낮춘 차세대 촉각 셀</p>
    </div>
    {PAUSE}
  </section>

  <!-- 큰 숫자 — 왼쪽 분해 장면(같은 영상 7초) · 오른쪽 사양 줄 -->
  <section class="rail pd-spec dc-spec" aria-labelledby="specTitle">
    <div class="pd-spec-img"><img src="assets/dotcell-explode.webp" alt="닷 셀 분해 모습. 핀, 구동 부품, 틀이 한 줄로 펼쳐져 있습니다." width="1600" height="1200" loading="lazy"></div>
    <div class="pd-spec-list">
      <h2 id="specTitle" class="sr">닷 셀 핵심 사양</h2>
      <dl>
        <div class="up"><dt>가장 작고 · 20분의 1로 작아진 사이즈</dt><dd><b>1/20</b></dd></div>
        <div class="up"><dt>가장 가벼우며</dt><dd><b class="w">세계에서 가장 작고 가벼운 엑츄에이터</b></dd></div>
        <div class="up"><dt>한국과 해외 등록 기술 특허</dt><dd><b>110</b><span>개</span></dd></div>
      </dl>
    </div>
  </section>

  <!-- 활용 사례 6 — 아이소 선화 타일(tactileworlds 와 같은 화풍) -->
  <section class="rail dc-use" aria-labelledby="useTitle">
    <div class="split ill-head">
      <div><span class="chip-o">Use cases · 6</span><h2 id="useTitle" class="fx-sweep" data-words>다양한 곳에서 사용 가능한 닷 셀</h2></div>
      <div class="r lined"><p>점자 보조기기뿐만 아니라, 촉각을 활용한 다양한 분야에 적용할 수 있습니다.</p><p>닷이 개발한 닷 셀은 한국 및 해외에서도 기술 특허를 등록해, 현재까지 총 110개의 기술 특허를 보유하고 있습니다. 기존 경쟁 기술에 비해 더 자유로운 배열, 더 자유로운 확장과 함께 크기는 1/20로 낮췄습니다.</p></div>
    </div>
    <ul class="ill-list">
{tiles}
    </ul>
  </section>

  <section class="sol-end" id="contact" aria-labelledby="endTitle">
    <div class="end media">
      <div class="copy">
        <h2 id="endTitle">차이를 느껴 보고,<br>직접 차이를 만드세요</h2>
        <p>구매와 프로젝트 문의 모두 빠르게 답변드리겠습니다. 닷과 함께 다양한 프로젝트를 만들 수 있습니다.</p>
        <div class="actions"><a class="btn btn-light" href="contact.html?type=purchase">구매 문의</a><a class="btn btn-ghost" href="contact.html?type=b2b">프로젝트 문의</a></div>
        <span class="contact">TEL 02-864-1113 · FAX 02-864-1989</span>
      </div>
      <picture><source media="(max-width:860px)" srcset="assets/dotcell-act-poster.jpg"><img class="end-bg dc-end-bg" src="assets/dotcell-cta.webp" alt="" aria-hidden="true" loading="lazy" width="3840" height="2160"></picture>
      <div class="end-blur" aria-hidden="true"></div>
      <div class="end-shade" aria-hidden="true"></div>
    </div>
  </section>
'''
out = HEAD + MAIN + FOOT
# 현재 쪽 표시: Products(dotpadx) 를 그대로 «현재» 로 둔다 — 같은 제품 묶음
open(ROOT + 'dotcell.html', 'w', encoding='utf-8').write(out)
print('dotcell ok', len(out))
