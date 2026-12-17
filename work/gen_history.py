import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ gen_history.py 은퇴(12/17): company.html 연혁 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
"""회사 소개(company.html) «Our History» 를 데이터(work/history.json)로 다시 만든다.
- 2016–2024 전체(옛 dotincorp.com 더 보기 포함) · 분류 칩(전체·수상·투자·협력·사업·인증) · 더 보기(3개 해씩)
- 공용 부품: .chips(site.css) · .lm/.lm-in(site.css «더 보기» 모듈) — 회사소식 언론 보도와 같은 움직임·접근성
실행: python3 work/gen_history.py  (저장소 루트)"""
import json, html, re
ROOT = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))) + '/'
D = json.load(open(ROOT + 'work/history.json', encoding='utf-8'))
CATS = D['cats']; YEARS = D['years']
esc = html.escape
total = sum(len(it) for _, it in YEARS)
cnt = {k: sum(1 for _, it in YEARS for x in it if x[1] == k) for k in CATS}
chips = ''.join([f'<li><button type="button" data-c="all" aria-pressed="true">전체<span class="n">{total}</span></button></li>'] +
                [f'<li><button type="button" data-c="{k}" aria-pressed="false">{v[0]}<span class="n">{cnt[k]}</span></button></li>' for k, v in CATS.items()])
yrs = []
for i, (y, items) in enumerate(YEARS):
    lis = ''.join(f'<li data-c="{c}"><b>{m}</b><span class="tx">{esc(ko)}</span><i class="tag">{CATS[c][0]}</i></li>' for m, c, ko, en in items)
    yrs.append(f'<div class="yr" data-y="{y}"{"" if i < 3 else " hidden"}><h3 class="y" tabindex="-1">{y}</h3><ol>{lis}</ol></div>')
first, last = YEARS[-1][0], YEARS[0][0]
section = f'''<!-- 07 연혁 (work/gen_history.py 로 만든다 — 직접 고치지 말 것) -->
  <section class="sec" aria-labelledby="hi" style="padding-top:clamp(40px,6vh,80px)">
    <h2 class="big fx-sweep" id="hi" data-words>Our History</h2>
    <div class="hist-top"><ul class="chips hist-chips" role="group" aria-label="연혁 분류 거르기">{chips}</ul><p class="hist-span" aria-label="{first}년부터 {last}년까지">{first} — {last}</p></div>
    <div class="hist" id="hist" data-step="3">
      {"".join(yrs)}
    </div>
    <div class="lm"><button type="button" class="obtn lm-btn" aria-controls="hist">더 보기</button><span class="lm-n" aria-hidden="true"></span></div>
    <p class="sr" id="histLive" role="status"></p>
  </section>
  '''
css = '''/* 연혁 (gen_history.py) */
.hist-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;margin:0 0 clamp(24px,4vh,36px)}
.hist-top .chips{margin:0}
.hist-span{margin:0;font:500 13px/1 var(--f-mono);letter-spacing:.06em;color:var(--muted)}
.hist{border-top:1px solid var(--line)}
.hist .yr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--g);padding:clamp(36px,5vh,60px) 0;border-bottom:1px solid var(--line)}
.hist .yr[hidden]{display:none}
.hist .y{position:sticky;top:clamp(84px,12vh,110px);align-self:start;margin:0;font:400 clamp(48px,5.4vw,88px)/.85 var(--f-display);letter-spacing:-.04em;outline:none}
.hist .y:focus-visible{outline:var(--focus-w) solid var(--focus);outline-offset:6px;border-radius:6px}
.hist ol{list-style:none;margin:0;padding:0}
.hist li{display:grid;grid-template-columns:56px 1fr auto;align-items:baseline;gap:12px;padding:10px 0;font-size:clamp(17px,1.35vw,20px);color:var(--ink-2)}
.hist li[hidden]{display:none}
.hist li b{font:500 15px/1.9 var(--f-display);color:var(--muted)}
.hist li .tag{font:500 var(--fs-label)/1 var(--f-mono);font-style:normal;letter-spacing:.04em;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:5px 9px;white-space:nowrap}
@media (max-width:860px){.hist .yr{grid-template-columns:1fr;gap:18px}.hist .y{position:static}.hist li{grid-template-columns:44px 1fr}.hist li .tag{grid-column:2;justify-self:start}}
'''
js = '''<script>/* 연혁: 분류 거르기 + 더 보기(3개 해씩) — gen_history.py */
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
var box=document.getElementById('hist');if(!box)return;var step=+box.dataset.step||3,yrs=[].slice.call(box.querySelectorAll('.yr')),btn=document.querySelector('#hist ~ .lm .lm-btn'),wrap=btn.parentNode,cnt=wrap.querySelector('.lm-n'),live=document.getElementById('histLive'),bar=document.querySelector('.hist-chips'),cat='all',shown=0,
NAME={all:T('전체')};[].forEach.call(bar.querySelectorAll('button'),function(b){NAME[b.dataset.c]=b.firstChild.textContent;});
function match(){return yrs.filter(function(y){return [].some.call(y.querySelectorAll('li'),function(li){return cat==='all'||li.dataset.c===cat;});});}
function render(add){var m=match(),prev=shown;shown=add?Math.min(m.length,shown+step):Math.min(m.length,step);
 yrs.forEach(function(y){y.hidden=true;y.classList.remove('lm-in');});
 m.forEach(function(y,i){if(i<shown){y.hidden=false;[].forEach.call(y.querySelectorAll('li'),function(li){li.hidden=!(cat==='all'||li.dataset.c===cat);});if(add&&i>=prev){y.style.setProperty('--i',i-prev);y.classList.add('lm-in');}}});
 wrap.hidden=shown>=m.length;cnt.textContent=shown+' / '+m.length;
 if(add&&m[prev]){m[prev].querySelector('.y').focus({preventScroll:false});live.textContent=T('{a}개 해를 더 보여 드립니다. {b}개 해 중 {c}개',{a:shown-prev,b:m.length,c:shown});}}
btn.addEventListener('click',function(){render(true);});
bar.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;cat=b.dataset.c;[].forEach.call(bar.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});render(false);
 var n=yrs.reduce(function(t,y){return t+[].filter.call(y.querySelectorAll('li'),function(li){return cat==='all'||li.dataset.c===cat;}).length;},0);live.textContent=T('{c} {n}건',{c:NAME[cat],n:n});});
render(false);})();
</script>'''
p = ROOT + 'company.html'; s = open(p, encoding='utf-8').read()
a = s.index('<!-- 07 연혁'); b = s.index('<!-- 두 갈래')
s = s[:a] + section + s[b:]
s = re.sub(r'/\* 연혁 \*/.*?(?=\n\n@media)', '', s, flags=re.S) if '/* 연혁 */' in s else s
s = re.sub(r'/\* 연혁 \(gen_history\.py\) \*/.*?\n(?=@media \(max-width:860px\)\{\.hist)', '', s, flags=re.S)
s = re.sub(r'@media \(max-width:860px\)\{\.hist \.yr.*?\n', '', s)
s = s.replace('</style>', css + '</style>', 1)
s = re.sub(r'<script>/\* 연혁:.*?</script>', '', s, flags=re.S)
s = s.replace('</body>', js + '\n</body>', 1)
open(p, 'w', encoding='utf-8').write(s)
print('company.html 연혁', len(YEARS), '개 해', total, '건', cnt)
