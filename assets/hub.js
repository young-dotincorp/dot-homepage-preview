/* 지원·회사 허브 동작 (contact · careers · guides · developers) — 12/08
   모든 동작은 data-* 속성으로 켠다. React 때: 아래 함수 하나 = 훅/컴포넌트 하나.
   filterGroup → <FilterChips> + useQueryParam · spyNav → <SideNav>(따라가는 목차) · countUp → <CountUp> · tabs → <Tabs> · copy → <CopyButton>
   contactForm → <ContactForm> · roleFilter → <SelectFilter> · pick → 지원 분야 미리 고르기 */
(function(){
'use strict';function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
var I_PAUSE='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/><path d="M14 6a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/></svg>';
var I_PLAY='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 4v16l13 -8z"/></svg>';
function pauseBtn(btn,on,label){btn.innerHTML=on?I_PLAY:I_PAUSE;btn.setAttribute('aria-label',on?T('{n} 재생',{n:label}):T('{n} 멈춤',{n:label}));btn.setAttribute('aria-pressed',on?'true':'false')}

/* ---- 거르기: [data-filter="이름"] 안의 button[data-f] 가 [data-filter-item="이름"] 들을 거른다.
   묶음(section)을 통째로 거를 때는 data-f 값과 data-key 를 맞춘다. ?type= 로 처음 값을 받는다.
   12/10 제품 전체 보기(products.html)도 이것 하나로(옛 products.js) — 고를 수 있는 것:
   data-group-sel  항목을 담은 묶음: 남은 게 없으면 숨기고 그 안 [data-count] 에 개수
   data-mark-sel   항목 안 표시(예: 쓰임새 알약) 중 고른 이름과 같은 것에 .on
   data-fmt        상태 줄 틀 «제품 {n}개» → «쓰임새 · 제품 3개»(전체면 «제품 8개»). 없으면 «이름 · 3개»(T('{n}개'))
   data-hash       주소를 바꿀 때 붙일 #(예: find)
   data-reanim     고를 때 남은 항목 모두 다시 등장(.in) + 처음부터 보이게(.rv-in) ---- */
function filterGroup(box){
  if(box.closest&&box.closest('dot-island'))return;  /* React 섬이 맡은 곳(src/islands)은 손대지 않음 */
  if(box.hasAttribute('data-spy'))return spyNav(box);
  var name=box.getAttribute('data-filter'),param=box.getAttribute('data-param');
  var btns=$$('button[data-f]',box),items=$$('[data-filter-item="'+name+'"]');
  var status=document.getElementById(box.getAttribute('data-status')||'');
  var empty=document.getElementById(box.getAttribute('data-empty')||'');
  var csel=box.getAttribute('data-count-sel');
  var gsel=box.getAttribute('data-group-sel'),msel=box.getAttribute('data-mark-sel'),fmt=box.getAttribute('data-fmt');
  var hash=box.getAttribute('data-hash'),reanim=box.hasAttribute('data-reanim');
  var groups=gsel?$$(gsel):[];
  function label(b){if(!b)return '';var l=b.getAttribute('data-label');if(l)return l;var t='';for(var c=b.firstChild;c;c=c.nextSibling)if(c.nodeType===3)t+=c.nodeValue;return t.trim()} /* 단추 바로 아래 글만(.n 숫자 · .sr 읽기 글 빼고). React 가 글 사이에 주석·빈칸을 넣어도 됨 */
  function apply(v,push){
    var cur=btns.filter(function(b){return b.getAttribute('data-f')===v})[0],name=label(cur);
    btns.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-f')===v?'true':'false')});
    var n=0;
    items.forEach(function(it){
      var keys=(it.getAttribute('data-key')||'').split(' ');
      var on=v==='all'||keys.indexOf(v)>-1;
      var was=!it.hidden;it.hidden=!on;
      if(on){n+=csel?it.querySelectorAll(csel).length:1;
        if(reanim){it.classList.add('rv-in');if(push&&!reduce){it.classList.remove('in');void it.offsetWidth;it.classList.add('in')}}
        else if(!was&&!reduce){it.classList.remove('in');void it.offsetWidth;it.classList.add('in')}}
      if(msel)$$(msel,it).forEach(function(m){m.classList.toggle('on',v!=='all'&&m.textContent.trim()===name)});
    });
    groups.forEach(function(g){var k=items.filter(function(it){return !it.hidden&&g.contains(it)}).length;g.hidden=k===0;
      var c=g.querySelector('[data-count]');if(c)c.textContent=k});
    if(status)status.textContent=fmt!=null?(v==='all'?'':name+' · ')+fmt.replace('{n}',n):(cur&&cur.getAttribute('data-label')||T('전체'))+' · '+T('{n}개',{n:n});
    if(empty)empty.hidden=n>0;
    if(push&&param&&history.replaceState){var u=new URL(location.href);if(v==='all')u.searchParams.delete(param);else u.searchParams.set(param,v);if(hash)u.hash=hash;history.replaceState(null,'',u)}
  }
  btns.forEach(function(b){b.addEventListener('click',function(){apply(b.getAttribute('data-f'),true)})});
  var start=param&&new URLSearchParams(location.search).get(param);
  if(start&&btns.some(function(b){return b.getAttribute('data-f')===start}))apply(start,false);
}

/* ---- 따라가는 목차(<SideNav>): [data-filter][data-spy] 안의 button[data-f] = 오른쪽 묶음 [data-key].
   누르면 그 묶음으로 부드럽게 내려가고(제목에 초점), 내리면 지금 보는 묶음에 표시 막대가 미끄러져 따라간다. ---- */
function spyNav(box){
  var name=box.getAttribute('data-filter'),param=box.getAttribute('data-param');
  var btns=$$('button[data-f]',box),secs=$$('[data-filter-item="'+name+'"]'),ul=box.querySelector('ul');
  var wrap=document.createElement('div');wrap.className='lib-nav';ul.parentNode.insertBefore(wrap,ul);wrap.appendChild(ul);
  var ind=document.createElement('span');ind.className='lib-ind';ind.setAttribute('aria-hidden','true');wrap.appendChild(ind);
  var root=box.closest('.lib')||document.body,cur=null;
  btns.forEach(function(b){b.removeAttribute('aria-pressed')});
  function place(){var b=btns.filter(function(x){return x.getAttribute('data-f')===cur})[0];if(!b)return;
    ind.style.width=b.offsetWidth+'px';ind.style.height=b.offsetHeight+'px';
    ind.style.transform='translate('+b.offsetLeft+'px,'+b.offsetTop+'px)'}
  function mark(v){if(v===cur)return;cur=v;
    btns.forEach(function(b){if(b.getAttribute('data-f')===v)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')});
    place();
    /* 좁은 화면(가로 줄)에서는 지금 표시가 보이게 줄을 옆으로 민다 */
    var b=btns.filter(function(x){return x.getAttribute('data-f')===v})[0];
    if(b&&wrap.scrollWidth>wrap.clientWidth+2)wrap.scrollTo({left:b.offsetLeft-24,behavior:reduce?'auto':'smooth'})}
  function at(){var line=innerHeight*.36,v='all';
    secs.forEach(function(s){if(!s.hidden&&s.getBoundingClientRect().top<=line)v=s.getAttribute('data-key')});
    var last=secs[secs.length-1];
    if(last&&innerHeight+scrollY>=document.documentElement.scrollHeight-4&&last.getBoundingClientRect().top<innerHeight)v=last.getAttribute('data-key');
    mark(v)}
  var tick=false;function onS(){if(tick)return;tick=true;requestAnimationFrame(function(){tick=false;at()})}
  window.addEventListener('scroll',onS,{passive:true});window.addEventListener('resize',function(){place();onS()});
  function go(v,smooth){var t=v==='all'?root:secs.filter(function(s){return s.getAttribute('data-key')===v})[0];if(!t)return;
    var head=document.querySelector('.fhead'),off=(head?head.offsetHeight:72)+8;
    window.scrollTo({top:v==='all'?0:Math.max(0,t.getBoundingClientRect().top+scrollY-off+24),behavior:smooth&&!reduce?'smooth':'auto'});
    var h=v==='all'?null:t.querySelector('h2');if(h)h.focus({preventScroll:true})}
  btns.forEach(function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-f');go(v,true);
    if(param&&history.replaceState){var u=new URL(location.href);if(v==='all')u.searchParams.delete(param);else u.searchParams.set(param,v);history.replaceState(null,'',u)}})});
  ind.classList.add('still');at();place();
  requestAnimationFrame(function(){requestAnimationFrame(function(){ind.classList.remove('still')})});
  var start=param&&new URLSearchParams(location.search).get(param);
  if(start&&btns.some(function(b){return b.getAttribute('data-f')===start}))window.addEventListener('load',function(){go(start,false)});
}

/* ---- 숫자 카운트업(<CountUp>): [data-count] — 메인 스펙 숫자와 같은 방식(0 → 값, 1.3초, 차례로 90ms).
   다 세면 .lit 를 붙여 그라데이션 빛 띠가 한 번 지나간다. 움직임 줄이기 = 값 그대로. ---- */
function countUp(list){
  if(list.closest&&list.closest('dot-island'))return;  /* React 섬이 맡은 곳은 손대지 않음(12/19: 남은 부품도 미리 막아 둠) */
  /* 본체는 assets/count-up.js(메인 스펙 숫자와 한 벌). 구역이 다 떠오른 뒤(.up 0.6초) 시작 — 움직임 둘이 겹치지 않게 */
  if(window.DotCountUp)DotCountUp($$('[data-count]',list),{watch:list,wait:650,sweep:true});
}

/* ---- 탭: [data-tabs] 안의 role=tab / role=tabpanel. 화살표 · Home · End 로 옮긴다. ---- */
function tabs(box){
  if(box.closest&&box.closest('dot-island'))return;  /* React 섬이 맡은 곳은 손대지 않음(12/19: 남은 부품도 미리 막아 둠) */
  if(window.DOT_REACT&&window.DOT_REACT.tabs)return;  /* React 섬(src/islands/Tabs.jsx)이 맡으면 손대지 않음 */
  var list=box.querySelector('[role=tablist]');if(!list)return;
  var ts=$$('[role=tab]',list);
  function sel(t,focus){
    ts.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on?'true':'false');x.tabIndex=on?0:-1;
      var p=document.getElementById(x.getAttribute('aria-controls'));if(p){p.hidden=!on;if(on&&!reduce){p.classList.remove('tabpanel-in');void p.offsetWidth;p.classList.add('tabpanel-in')}}});
    if(focus)t.focus();
  }
  ts.forEach(function(t,i){
    t.addEventListener('click',function(){sel(t)});
    t.addEventListener('keydown',function(e){var k=e.key,j=-1;
      if(k==='ArrowRight'||k==='ArrowDown')j=(i+1)%ts.length;else if(k==='ArrowLeft'||k==='ArrowUp')j=(i-1+ts.length)%ts.length;else if(k==='Home')j=0;else if(k==='End')j=ts.length-1;
      if(j>-1){e.preventDefault();sel(ts[j],true)}});
  });
}

/* ---- 코드 묶음 안 언어 바꾸기: [data-variants] 안의 button[data-v] 가 .code[data-v] 를 바꾼다 ---- */
function variants(box){
  if(box.querySelector('dot-island'))return;  /* React 섬(src/islands/CodeVariants.jsx)이 맡으면 손대지 않음 */
  var bs=$$('button[data-v]',box),cs=$$('.code[data-v]',box);
  bs.forEach(function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');
    bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
    cs.forEach(function(c){c.hidden=c.getAttribute('data-v')!==v})})});
}

/* ---- 복사: button.cbtn 가 같은 .code 의 pre 글자를 복사하고, 결과를 읽어 준다 ---- */
function copy(btn){
  if(btn.closest&&btn.closest('dot-island'))return;  /* React 섬(src/islands/CopyButton.jsx)이 맡으면 손대지 않음 */
  btn.addEventListener('click',function(){
    var pre=btn.closest('.code').querySelector('pre');var txt=$$('.l',pre).map(function(l){return l.textContent}).join('\n');
    var live=document.getElementById('copyLive');
    function ok(){var lab=btn.querySelector('.t');if(lab){lab.textContent=T('복사했습니다');setTimeout(function(){lab.textContent=T('복사')},1800)}if(live)live.textContent=T('코드를 복사했습니다.')}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,function(){if(live)live.textContent=T('복사하지 못했습니다. 직접 선택해서 복사해 주세요.')})}
  });
}

/* ---- 공고 고르기(<SelectFilter> + <RoleGroups>): [data-rolefilter] 의 select[data-by] 들(AND)로 [data-role] 을 거른다.
   빈 분야 묶음은 접고, 개수를 읽어 준다. ?team= / ?loc= 로 처음 값을 받는다. ---- */
function roleFilter(box){
  if(box.closest&&box.closest('dot-island'))return;  /* React 섬이 맡은 곳(src/islands)은 손대지 않음 */
  var sels=$$('select[data-by]',box),items=$$('[data-role]'),groups=$$('[data-rgroup]');
  var status=document.getElementById(box.getAttribute('data-status')||''),empty=document.getElementById(box.getAttribute('data-empty')||'');
  var q=new URLSearchParams(location.search);
  sels.forEach(function(s){var v=q.get(s.getAttribute('data-by'));if(v&&[].some.call(s.options,function(o){return o.value===v}))s.value=v});
  function apply(){
    var n=0;
    items.forEach(function(it){var on=sels.every(function(s){return s.value==='all'||it.getAttribute('data-'+s.getAttribute('data-by'))===s.value});it.hidden=!on;if(on)n++});
    groups.forEach(function(g){g.hidden=!g.querySelector('[data-role]:not([hidden])')});
    var lab=sels.map(function(s){return s.value==='all'?'':s.options[s.selectedIndex].text}).filter(Boolean).join(' · ')||T('전체');
    if(status)status.textContent=T('{c} · {n}개 자리',{c:lab,n:n});
    if(empty)empty.hidden=n>0;
  }
  sels.forEach(function(s){s.addEventListener('change',apply)});apply();
}

/* ---- 지원하기 연결: a[data-pick] 을 누르면 지원서의 분야(radio name=team)를 미리 고르고, 이동 뒤 그 칸으로 초점 ---- */
function pick(a){
  if(a.closest&&a.closest('dot-island'))return;  /* React 섬이 맡은 곳은 손대지 않음(12/19: 남은 부품도 미리 막아 둠) */
  a.addEventListener('click',function(){
    var r=document.querySelector('form input[name=team][value="'+a.getAttribute('data-pick')+'"]');if(!r)return;
    r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}));
    setTimeout(function(){r.focus({preventScroll:true})},reduce?0:450);
  });
}

/* ---- 문의 양식(<ContactForm>): 브라우저 검사 + 한국어 안내, 오류 요약(링크) → 첫 오류로 초점.
   시안이라 보내지 않는다. React 때 onSubmit 에서 Supabase(공개 키 + 정책) 또는 서버 함수로 보낸다. ---- */
var MSG={valueMissing:T('{f}{을} 입력해 주세요.'),typeMismatch:T('{f} 형식을 확인해 주세요. 예: name@example.com'),tooShort:T('{f}{을} {n}자 이상 써 주세요.'),patternMismatch:T('{f} 형식을 확인해 주세요.')};
/* 받침에 맞춰 을/를 · 에 */
function josa(w){var c=w.charCodeAt(w.length-1);return (c>=0xAC00&&c<=0xD7A3&&(c-0xAC00)%28)?'을':'를'}
function contactForm(f){
  if(f.closest&&f.closest('dot-island'))return;  /* React 섬이 맡은 곳은 손대지 않음(12/19: 남은 부품도 미리 막아 둠) */
  var sum=f.querySelector('.esum'),done=f.querySelector('.done');
  var qn=f.getAttribute('data-q'),q=qn&&new URLSearchParams(location.search).get(qn);
  if(q){var r=f.querySelector('input[name="'+qn+'"][value="'+q+'"]');if(r)r.checked=true}
  var ta=f.querySelector('textarea'),cnt=f.querySelector('[data-count]');
  if(ta&&cnt){var mx=ta.getAttribute('maxlength');function upd(){cnt.textContent=ta.value.length+' / '+mx}ta.addEventListener('input',upd);upd()}
  function label(el){return el.getAttribute('data-name')||el.name}
  function check(el){
    var box=el.closest('[data-field]'),err=box&&box.querySelector('.err');var v=el.validity,m='';
    if(el.type==='radio'){var any=f.querySelector('input[name="'+el.name+'"]:checked');if(el.required&&!any)m=T('{f}{을} 골라 주세요.')}
    else if(el.type==='checkbox'){if(el.required&&!el.checked)m=T('{f}에 동의해 주세요.')}
    else if(el.type==='file'){var fl=el.files&&el.files[0],mx=+el.getAttribute('data-max-mb')||0;
      if(el.required&&!fl)m=T('{f}{을} 첨부해 주세요.');else if(fl&&mx&&fl.size>mx*1048576)m=T('{f} 파일이 {mb}MB보다 큽니다. 더 큰 파일은 메일로 보내 주세요.').replace('{mb}',mx)}
    else if(!v.valid){for(var k in MSG){if(v[k]){m=MSG[k];break}}}
    var nm=label(el);m=m.replace('{f}',nm).replace('{을}',josa(nm)).replace('{n}',el.getAttribute('minlength')||'');
    var grp=el.type==='radio'?$$('input[name="'+el.name+'"]',f):[el];
    grp.forEach(function(g){if(m)g.setAttribute('aria-invalid','true');else g.removeAttribute('aria-invalid')});
    if(err)err.textContent=m;return m;
  }
  $$('input,select,textarea',f).forEach(function(el){el.addEventListener(el.type==='radio'||el.type==='checkbox'||el.type==='file'?'change':'blur',function(){if(el.getAttribute('aria-invalid')||el.value)check(el)})});
  f.addEventListener('submit',function(e){
    e.preventDefault();done.textContent='';
    var seen={},errs=[];
    $$('[required]',f).forEach(function(el){if(el.type==='radio'){if(seen[el.name])return;seen[el.name]=1}
      var m=check(el);if(m)errs.push({el:el,m:m})});
    $$('input[type=email]:not([required]),input[type=file]:not([required])',f).forEach(function(x){var m2=check(x);if(m2)errs.push({el:x,m:m2})});
    if(errs.length){
      sum.hidden=false;
      sum.querySelector('ul').innerHTML=errs.map(function(x){var id=x.el.id||(x.el.closest('fieldset')||{}).id;return '<li><a href="#'+id+'">'+x.m+'</a></li>'}).join('');
      sum.querySelector('h3').textContent=T('확인할 항목이 {n}개 있습니다',{n:errs.length});
      sum.focus();
      $$('a',sum).forEach(function(a,i){a.addEventListener('click',function(ev){ev.preventDefault();errs[i].el.focus()})});
      return;
    }
    sum.hidden=true;
    done.textContent=f.getAttribute('data-done')||T('입력하신 내용을 확인했습니다.');
    done.focus();
  });
}

/* ---- 자주 묻는 질문(<Faq>): .fq button 하나만 펼친다 (제품 페이지와 같은 모양) ---- */
function faq(box){
  if(box.closest&&box.closest('dot-island'))return;  /* React 섬이 맡은 곳은 손대지 않음(12/19: 남은 부품도 미리 막아 둠) */
  var bs=$$('.fq button',box);
  bs.forEach(function(b){b.addEventListener('click',function(){if(window.DOT_REACT&&window.DOT_REACT.faq)return;var open=b.getAttribute('aria-expanded')==='true';
    bs.forEach(function(o){o.setAttribute('aria-expanded','false');var p=document.getElementById(o.getAttribute('aria-controls'));if(p)p.hidden=true});
    if(!open){b.setAttribute('aria-expanded','true');document.getElementById(b.getAttribute('aria-controls')).hidden=false}})});
}

/* ---- 고르기 상자(<Select>): select.csel 을 우리 모양(버튼 + 목록, Tabler chevron)으로. 값은 원래 select 에 그대로 넣고 change 를 보낸다.
   키보드: 열기 Enter·Space·↓ · 옮기기 ↑↓ Home End · 첫 글자 · 고르기 Enter · 닫기 Esc·Tab. 목록은 role=listbox, 칸은 role=option ---- */
var CHEV='<svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6l6 -6"/></svg>';
var CHECK='<svg class="ok" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5l10 -10"/></svg>';
var selN=0;
function cselect(sel){
  if(sel.closest&&sel.closest('dot-island'))return;  /* React 섬이 맡은 곳(src/islands)은 손대지 않음 */
  var id='cs'+(++selN),lab=document.querySelector('label[for="'+sel.id+'"]');
  var wrap=document.createElement('div');wrap.className='csel-w';
  var btn=document.createElement('button');btn.type='button';btn.className='csel-b';btn.id=id+'b';
  btn.setAttribute('aria-haspopup','listbox');btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-controls',id+'l');
  if(lab){lab.id=lab.id||id+'lab';btn.setAttribute('aria-labelledby',lab.id+' '+id+'b');lab.setAttribute('for',id+'b')}
  var list=document.createElement('ul');list.className='csel-l';list.id=id+'l';list.setAttribute('role','listbox');list.tabIndex=-1;list.hidden=true;
  if(lab)list.setAttribute('aria-labelledby',lab.id);
  var opts=[].map.call(sel.options,function(o,i){var li=document.createElement('li');li.setAttribute('role','option');li.id=id+'o'+i;li.dataset.v=o.value;li.innerHTML='<span>'+o.text+'</span>'+CHECK;list.appendChild(li);return li});
  sel.parentNode.insertBefore(wrap,sel);wrap.appendChild(sel);wrap.appendChild(btn);wrap.appendChild(list);
  sel.classList.add('csel-n');sel.tabIndex=-1;sel.setAttribute('aria-hidden','true');
  var act=0;
  function paint(){var i=sel.selectedIndex;btn.innerHTML='<span>'+sel.options[i].text+'</span>'+CHEV;opts.forEach(function(o,k){o.setAttribute('aria-selected',k===i?'true':'false')})}
  function hi(k){act=Math.max(0,Math.min(opts.length-1,k));opts.forEach(function(o,n){o.classList.toggle('act',n===act)});list.setAttribute('aria-activedescendant',opts[act].id);opts[act].scrollIntoView({block:'nearest'})}
  function open(){list.hidden=false;wrap.classList.add('on');btn.setAttribute('aria-expanded','true');hi(sel.selectedIndex);list.focus()}
  function close(f){list.hidden=true;wrap.classList.remove('on');btn.setAttribute('aria-expanded','false');if(f)btn.focus()}
  function choose(k){if(sel.selectedIndex!==k){sel.selectedIndex=k;sel.dispatchEvent(new Event('change',{bubbles:true}))}paint();close(true)}
  btn.addEventListener('click',function(){list.hidden?open():close(true)});
  btn.addEventListener('keydown',function(e){if(['ArrowDown','ArrowUp','Enter',' '].indexOf(e.key)>-1){e.preventDefault();open()}});
  var typed='',tt=0;
  list.addEventListener('keydown',function(e){var k=e.key;
    if(k==='ArrowDown'){e.preventDefault();hi(act+1)}else if(k==='ArrowUp'){e.preventDefault();hi(act-1)}
    else if(k==='Home'){e.preventDefault();hi(0)}else if(k==='End'){e.preventDefault();hi(opts.length-1)}
    else if(k==='Enter'||k===' '){e.preventDefault();choose(act)}else if(k==='Escape'){e.preventDefault();close(true)}else if(k==='Tab'){close(false)}
    else if(k.length===1){clearTimeout(tt);typed+=k.toLowerCase();tt=setTimeout(function(){typed=''},600);
      var f=opts.findIndex(function(o){return o.textContent.toLowerCase().indexOf(typed)===0});if(f>-1)hi(f)}});
  opts.forEach(function(o,k){o.addEventListener('click',function(){choose(k)});o.addEventListener('mousemove',function(){if(act!==k)hi(k)})});
  document.addEventListener('pointerdown',function(e){if(!wrap.contains(e.target)&&!list.hidden)close(false)});
  sel.addEventListener('change',paint);paint();
}

/* ---- 파일 고르기(<FilePick>): 고른 파일 이름과 크기를 보여 주고 읽어 준다 ---- */
function filePick(inp){
  if(inp.closest&&inp.closest('dot-island'))return;  /* React 섬이 맡은 곳(src/islands)은 손대지 않음 */
  var nm=document.getElementById(inp.id+'N');
  inp.addEventListener('change',function(){var f=inp.files&&inp.files[0];
    nm.textContent=f?f.name+' ('+(f.size>1048576?(f.size/1048576).toFixed(1)+'MB':Math.max(1,Math.round(f.size/1024))+'KB')+')':T('선택된 파일 없음');
    inp.closest('.fpick').classList.toggle('has',!!f)});
}

function init(){
  $$('select.csel').forEach(cselect);
  $$('input.fin').forEach(filePick);
  $$('[data-faq]').forEach(faq);
  $$('[data-filter]').forEach(filterGroup);
  $$('.stat4').forEach(countUp);
  $$('[data-tabs]').forEach(tabs);
  $$('[data-variants]').forEach(variants);
  $$('.code .cbtn').forEach(copy);
  $$('[data-rolefilter]').forEach(roleFilter);
  $$('a[data-pick]').forEach(pick);
  $$('form.cform').forEach(contactForm);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
