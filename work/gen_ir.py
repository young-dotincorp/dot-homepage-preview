# IR(ir.html) — 회사 공고 게시판. 머리·메뉴·바닥·공용 함수는 gen_np.py 앞부분을 그대로 쓴다.
# 내용 = dotincorp.com/ko/ir 실제 공고 5건(제목·날짜·원문 링크 그대로). 새 문구는 대표님 확인.
# 짜임: 업계 표준 «전자공고» 게시판(연도별 묶음 · 분류 거르기 · 번호/분류/제목/게시일 · 원문 새 창)을
#       TwelveLabs /press 의 왼쪽 붙박이 이름표 | 오른쪽 목록 틀에 얹는다.
import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ gen_ir.py 은퇴(12/17): ir.html 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
import re
ROOT = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))) + '/'
src = open(ROOT + 'work/gen_np.py', encoding='utf-8').read()
exec(src[:src.index('# 5) 구매처')])

IR = [   # (번호, 날짜, 분류, 제목, 원문 id)
 ('공지', '2026-09-11', 'capital', '제3자 배정 유상증자 결정 공고', 19),
 ('1', '2026-05-28', 'capital', '제3자 배정 유상증자 결정 공고', 15),
 ('4', '2025-05-15', 'meeting', '임시주주총회 소집계획 통보', 9),
 ('3', '2025-03-25', 'share', '전자증권 전환 대상 주권 권리자(주주) 보호 및 조치사항 안내', 8),
 ('2', '2025-03-17', 'meeting', '제10기 정기주주총회 소집통지서', 7),
]
CAT = {'capital': '유상증자', 'meeting': '주주총회', 'share': '주식 안내'}
cnt = {k: sum(1 for r in IR if r[2] == k) for k in CAT}
chips = f'<li><button type="button" data-k="all" aria-pressed="true">전체<span class="n">{len(IR)}</span></button></li>' + ''.join(
    f'<li><button type="button" data-k="{k}" aria-pressed="false">{v}<span class="n">{cnt[k]}</span></button></li>' for k, v in CAT.items() if cnt[k])
years = sorted({r[1][:4] for r in IR}, reverse=True)
groups = ''
for y in years:
    rows = ''.join(
        f'<li class="ir" data-k="{k}"><a href="https://www.dotincorp.com/ko/ir/{i}" target="_blank" rel="noopener">'
        f'<span class="no{" pin" if no == "공지" else ""}">{no}</span><span class="ct">{CAT[k]}</span>'
        f'<span class="tt">{esc(t)}<span class="sr">(새 창)</span></span><time datetime="{d}">{dk(d)}</time>{EXT}</a></li>'
        for no, d, k, t, i in IR if d[:4] == y)
    groups += f'<li class="yr" data-y="{y}"><h3>{y}</h3><ol class="irl">{rows}</ol></li>'

PHONE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5l-2.5 1.5a11 11 0 0 0 5 5l1.5 -2.5l5 2v4a2 2 0 0 1 -2 2a16 16 0 0 1 -15 -15a2 2 0 0 1 2 -2"/></svg>'
ir_css = """
/* IR — 업계 표준 전자공고 게시판 + TwelveLabs /press 의 왼쪽 이름표 틀(12/07) */
.ih .rail{display:block;padding:clamp(56px,8vh,96px) 0 clamp(40px,6vh,64px)}
.ih .r{display:flex;flex-direction:column;align-items:flex-start;gap:24px}
.ih .r p{margin:0}
.ps-in{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,9fr);padding:clamp(40px,6vh,72px) 0}
.ps-h{position:sticky;top:96px;align-self:start;display:flex;flex-direction:column;gap:12px;padding:0 var(--g);border-right:1px solid rgba(14,17,19,.12)}
.ps-h h2{margin:0;font:400 clamp(24px,2.2vw,32px)/1.2 var(--f-display);letter-spacing:-.015em}
.ps-h p{margin:0;max-width:28ch;color:var(--ink-2);font-size:15px;word-break:keep-all}
.ir-body{padding:0 var(--g)}
.ir-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;margin-bottom:clamp(24px,4vh,36px)}
.ir-bar .cnt{font:500 13px/1 var(--f-mono);letter-spacing:.04em;color:var(--muted)}
.yrs{list-style:none;margin:0;padding:0;display:grid;gap:clamp(32px,5vh,48px)}
.yr h3{margin:0 0 6px;font:500 13px/1 var(--f-mono);letter-spacing:.08em;color:var(--muted)}
.irl{list-style:none;margin:0;padding:0;border-top:1px solid rgba(14,17,19,.14)}
.ir a{display:grid;grid-template-columns:56px 96px minmax(0,1fr) auto 20px;gap:clamp(12px,2vw,28px);align-items:center;padding:22px 4px;border-bottom:1px solid rgba(14,17,19,.08);text-decoration:none;color:inherit;transition:background .25s,padding .35s var(--ease-out)}
.ir a:hover{background:rgba(255,255,255,.7);padding-inline:16px}
.ir .no{font:500 13px/1 var(--f-mono);color:var(--muted)}
.ir .no.pin{justify-self:start;padding:5px 8px;border-radius:6px;background:var(--ink);color:#fff;font:600 13px/1 var(--f-body)}
.ir .ct{justify-self:start;padding:3px 8px;border:1px solid rgba(14,17,19,.4);border-radius:6px;font:500 13px/1.3 var(--f-body);white-space:nowrap}
.ir .tt{font:400 clamp(16px,1.25vw,19px)/1.45 var(--f-body);word-break:keep-all}
.ir time{font:500 13px/1 var(--f-mono);letter-spacing:.04em;color:var(--muted)}
.ir svg{color:var(--muted);transition:transform .3s var(--ease-out)}
.ir a:hover svg{transform:translate(2px,-2px);color:var(--ink)}
.yr[hidden],.ir[hidden]{display:none}
.ir-none{margin:16px 0 0;color:var(--muted)}
/* 안내 카드 — 주주 문의 */
.qa{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(14px,1.6vw,22px);padding:0 var(--g)}
.qa > div{display:flex;flex-direction:column;gap:12px;padding:clamp(24px,2.6vw,36px);border-radius:var(--r-card);background:#ebebe8}
.qa b{font:500 17px/1.35 var(--f-body)}
.qa p{margin:0;color:var(--ink-2);font-size:15px;word-break:keep-all}
.qa a{display:inline-flex;align-items:center;gap:8px;align-self:flex-start;margin-top:auto;height:42px;padding:0 18px;border-radius:999px;background:var(--ink);color:#fff;text-decoration:none;font-weight:500}
.qa a.ln{background:transparent;color:var(--ink);border:1px solid rgba(14,17,19,.2)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.ir-end{height:clamp(56px,9vh,104px)}
@media (max-width:860px){.ps-in{grid-template-columns:1fr}.ps-h{position:static;border-right:0;padding-bottom:24px}
 .ir a{grid-template-columns:auto minmax(0,1fr);grid-template-areas:"ct dt" "tt tt";row-gap:10px}.ir .no,.ir svg{display:none}.ir .ct{grid-area:ct}.ir time{grid-area:dt;justify-self:end}.ir .tt{grid-area:tt}.ir a:hover{padding-inline:4px}
 .qa{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.ir a,.ir svg{transition:none}}
"""
ir_main = f"""  <section class="sh ih aura" aria-labelledby="iTitle">
    <div class="rail">
      <div class="split"><div><span class="chip-o">Investor Relations</span><h1 id="iTitle" data-words>IR</h1></div><div class="r"><p>닷의 지속 가능한 성장과 투자 정보를 확인해 보세요.</p><a class="obtn" href="#notice">공고 {len(IR)}건 <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5l0 14"/><path d="M18 13l-6 6"/><path d="M6 13l6 6"/></svg></a></div></div>
    </div>
  </section>

  <section class="ps" id="notice" aria-labelledby="ps-notice">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-notice">공고</h2><p>주주와 이해관계자께 알려 드리는 회사의 공고입니다.</p></div>
      <div class="ir-body">
        <div class="ir-bar"><ul class="chips" role="group" aria-label="공고 거르기" data-filter="#yrs" data-live="iLive">{chips}</ul><span class="cnt" id="iCnt">{len(IR)}건</span></div>
        <p class="sr" id="iLive" role="status"></p>
        <ol class="yrs" id="yrs">{groups}</ol>
        <p class="ir-none" id="iNone" hidden>해당 공고가 없습니다.</p>
      </div>
    </div>
  </section>

  <section class="ps" aria-labelledby="ps-ask">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-ask">주주 문의</h2><p>공고와 주식에 관한 문의를 받습니다.</p></div>
      <div class="qa">
        <div><b>전화 문의</b><p>평일 업무 시간에 대표 전화로 연락해 주세요.</p><a href="tel:+8228641113">{PHONE} 02-864-1113</a></div>
        <div><b>회사 소개</b><p>닷이 걸어온 길과 하는 일을 소개합니다.</p><a class="ln" href="company.html">회사 소개 보기 {EXT}</a></div>
      </div>
    </div>
  </section>
  <div class="ir-end"></div>"""
ir_js = """<script>
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}var bar=document.querySelector('[data-filter="#yrs"]'),items=[].slice.call(document.querySelectorAll('#yrs .ir')),yrs=[].slice.call(document.querySelectorAll('#yrs .yr')),c=document.getElementById('iCnt'),live=document.getElementById('iLive'),none=document.getElementById('iNone');
bar.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;bar.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
var k=b.dataset.k,n=0;items.forEach(function(it){var on=k==='all'||it.dataset.k===k;it.hidden=!on;if(on)n++;});yrs.forEach(function(y){y.hidden=!y.querySelector('.ir:not([hidden])');});
c.textContent=T('{n}건',{n:n});none.hidden=n>0;live.textContent=T('{c} {n}건',{c:b.textContent.replace(/\\d+$/,'').trim(),n:n});});})();
</script>"""
out = page('IR', 'company.html', ir_css, ir_main, ir_js)
open(ROOT + 'ir.html', 'w', encoding='utf-8').write(out)
print('ir ok', len(out))
