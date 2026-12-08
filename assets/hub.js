/* 지원·회사 허브 동작 (contact · careers · guides · developers) — 12/08
   모든 동작은 data-* 속성으로 켠다. React 때: 아래 함수 하나 = 훅/컴포넌트 하나.
   filterGroup → <FilterChips>/<SideFilter> + useQueryParam · tabs → <Tabs> · copy → <CopyButton>
   contactForm → <ContactForm> · dotField → <DotField> · strip → <PhotoStrip> */
(function(){
'use strict';
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
var I_PAUSE='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/><path d="M14 6a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/></svg>';
var I_PLAY='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 4v16l13 -8z"/></svg>';
function pauseBtn(btn,on,label){btn.innerHTML=on?I_PLAY:I_PAUSE;btn.setAttribute('aria-label',label+(on?' 재생':' 멈춤'));btn.setAttribute('aria-pressed',on?'true':'false')}

/* ---- 거르기: [data-filter="이름"] 안의 button[data-f] 가 [data-filter-item="이름"] 들을 거른다.
   묶음(section)을 통째로 거를 때는 data-f 값과 data-key 를 맞춘다. ?type= 로 처음 값을 받는다. ---- */
function filterGroup(box){
  var name=box.getAttribute('data-filter'),param=box.getAttribute('data-param');
  var btns=$$('button[data-f]',box),items=$$('[data-filter-item="'+name+'"]');
  var status=document.getElementById(box.getAttribute('data-status')||'');
  var empty=document.getElementById(box.getAttribute('data-empty')||'');
  var unit=box.getAttribute('data-unit')||'개',csel=box.getAttribute('data-count-sel');
  function apply(v,push){
    btns.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-f')===v?'true':'false')});
    var n=0;
    items.forEach(function(it){
      var keys=(it.getAttribute('data-key')||'').split(' ');
      var on=v==='all'||keys.indexOf(v)>-1;
      var was=!it.hidden;it.hidden=!on;
      if(on){n+=csel?it.querySelectorAll(csel).length:1;if(!was&&!reduce){it.classList.remove('in');void it.offsetWidth;it.classList.add('in')}}
    });
    if(status){var cur=btns.filter(function(b){return b.getAttribute('data-f')===v})[0];
      status.textContent=(cur&&cur.getAttribute('data-label')||'전체')+' · '+n+unit}
    if(empty)empty.hidden=n>0;
    if(push&&param&&history.replaceState){var u=new URL(location.href);if(v==='all')u.searchParams.delete(param);else u.searchParams.set(param,v);history.replaceState(null,'',u)}
  }
  btns.forEach(function(b){b.addEventListener('click',function(){apply(b.getAttribute('data-f'),true)})});
  var start=param&&new URLSearchParams(location.search).get(param);
  if(start&&btns.some(function(b){return b.getAttribute('data-f')===start}))apply(start,false);
}

/* ---- 탭: [data-tabs] 안의 role=tab / role=tabpanel. 화살표 · Home · End 로 옮긴다. ---- */
function tabs(box){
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
  var bs=$$('button[data-v]',box),cs=$$('.code[data-v]',box);
  bs.forEach(function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');
    bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
    cs.forEach(function(c){c.hidden=c.getAttribute('data-v')!==v})})});
}

/* ---- 복사: button.copy 가 같은 .code 의 pre 글자를 복사하고, 결과를 읽어 준다 ---- */
function copy(btn){
  btn.addEventListener('click',function(){
    var pre=btn.closest('.code').querySelector('pre');var txt=$$('.l',pre).map(function(l){return l.textContent}).join('\n');
    var live=document.getElementById('copyLive');
    function ok(){var lab=btn.querySelector('.t');if(lab){lab.textContent='복사했습니다';setTimeout(function(){lab.textContent='복사'},1800)}if(live)live.textContent='코드를 복사했습니다.'}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,function(){if(live)live.textContent='복사하지 못했습니다. 직접 선택해서 복사해 주세요.'})}
  });
}

/* ---- 사진 띠: 멈춤 버튼 ---- */
function strip(box){
  var b=box.querySelector('.vctl');if(!b)return;var on=reduce;
  if(reduce)box.classList.add('paused');pauseBtn(b,on,'사진 띠 움직임');
  b.addEventListener('click',function(){on=!on;box.classList.toggle('paused',on);pauseBtn(b,on,'사진 띠 움직임')});
}

/* ---- 추상 핀 배경(<DotField>): 닷패드 핀처럼 촘촘한 점. 물결이 지나가며 핀이 솟고(밝고 커짐) 색은 주황→보라.
   보일 때만 그리고, 탭이 숨으면 멈춘다. 움직임 줄이기면 한 장면만. 장식이므로 aria-hidden. ---- */
function dotField(cv){
  var ctx=cv.getContext('2d');if(!ctx)return;
  var dpr=Math.min(window.devicePixelRatio||1,2),W=0,H=0,gap=14,cols=0,rows=0,t0=performance.now(),raf=0,vis=true,stopped=reduce;
  var btn=document.querySelector('[data-dotfield-ctl]');
  var A=[247,119,69],B=[180,98,243];
  function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);gap=W<700?11:14;cols=Math.ceil(W/gap)+1;rows=Math.ceil(H/gap)+1}
  function draw(t){
    ctx.clearRect(0,0,W,H);
    var s=t/1000;
    for(var y=0;y<rows;y++){for(var x=0;x<cols;x++){
      var px=x*gap+(y%2?gap/2:0),py=y*gap;
      var nx=px/W,ny=py/H;
      // 두 물결이 겹쳐 지나간다 — 솟은 핀(h 0~1)
      var w1=Math.sin(nx*6.2-s*.9+ny*2.4),w2=Math.sin(ny*7.5+s*.6-nx*3.1);
      var h=Math.max(0,(w1*.6+w2*.4))*Math.max(0,1.15-nx*.2);h=h*h;
      var r=1.1+h*2.3,a=.28+h*.72;
      var m=Math.min(1,Math.max(0,nx*1.1-ny*.2)),c=[A[0]+(B[0]-A[0])*m|0,A[1]+(B[1]-A[1])*m|0,A[2]+(B[2]-A[2])*m|0];
      ctx.fillStyle=h>.05?'rgba('+c[0]+','+c[1]+','+c[2]+','+a.toFixed(3)+')':'rgba(255,255,255,'+(.11+h*1.5).toFixed(3)+')';
      ctx.beginPath();ctx.arc(px,py,r,0,6.2832);ctx.fill();
    }}
  }
  function loop(now){draw(now-t0);raf=requestAnimationFrame(loop)}
  function go(){cancelAnimationFrame(raf);if(!stopped&&vis&&!document.hidden)raf=requestAnimationFrame(loop);else draw(stopped?2600:performance.now()-t0)}
  size();draw(2600);
  window.addEventListener('resize',function(){size();go()});
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting;go()}).observe(cv);
  document.addEventListener('visibilitychange',go);
  if(btn){pauseBtn(btn,stopped,'배경 움직임');btn.addEventListener('click',function(){stopped=!stopped;pauseBtn(btn,stopped,'배경 움직임');go()})}
  go();
}

/* ---- 문의 양식(<ContactForm>): 브라우저 검사 + 한국어 안내, 오류 요약(링크) → 첫 오류로 초점.
   시안이라 보내지 않는다. React 때 onSubmit 에서 Supabase(공개 키 + 정책) 또는 서버 함수로 보낸다. ---- */
var MSG={valueMissing:'{f}{을} 입력해 주세요.',typeMismatch:'{f} 형식을 확인해 주세요. 예: name@example.com',tooShort:'{f}{을} {n}자 이상 써 주세요.',patternMismatch:'{f} 형식을 확인해 주세요.'};
/* 받침에 맞춰 을/를 · 에 */
function josa(w){var c=w.charCodeAt(w.length-1);return (c>=0xAC00&&c<=0xD7A3&&(c-0xAC00)%28)?'을':'를'}
function contactForm(f){
  var sum=f.querySelector('.esum'),done=f.querySelector('.done');
  var q=new URLSearchParams(location.search).get('type');
  if(q){var r=f.querySelector('input[name=type][value="'+q+'"]');if(r)r.checked=true}
  var ta=f.querySelector('textarea'),cnt=f.querySelector('[data-count]');
  if(ta&&cnt){var mx=ta.getAttribute('maxlength');function upd(){cnt.textContent=ta.value.length+' / '+mx}ta.addEventListener('input',upd);upd()}
  function label(el){return el.getAttribute('data-name')||el.name}
  function check(el){
    var box=el.closest('[data-field]'),err=box&&box.querySelector('.err');var v=el.validity,m='';
    if(el.type==='radio'){var any=f.querySelector('input[name="'+el.name+'"]:checked');if(el.required&&!any)m='{f}{을} 골라 주세요.'}
    else if(el.type==='checkbox'){if(el.required&&!el.checked)m='{f}에 동의해 주세요.'}
    else if(!v.valid){for(var k in MSG){if(v[k]){m=MSG[k];break}}}
    var nm=label(el);m=m.replace('{f}',nm).replace('{을}',josa(nm)).replace('{n}',el.getAttribute('minlength')||'');
    var grp=el.type==='radio'?$$('input[name="'+el.name+'"]',f):[el];
    grp.forEach(function(g){if(m)g.setAttribute('aria-invalid','true');else g.removeAttribute('aria-invalid')});
    if(err)err.textContent=m;return m;
  }
  $$('input,select,textarea',f).forEach(function(el){el.addEventListener(el.type==='radio'||el.type==='checkbox'?'change':'blur',function(){if(el.getAttribute('aria-invalid')||el.value)check(el)})});
  f.addEventListener('submit',function(e){
    e.preventDefault();done.textContent='';
    var seen={},errs=[];
    $$('[required]',f).forEach(function(el){if(el.type==='radio'){if(seen[el.name])return;seen[el.name]=1}
      var m=check(el);if(m)errs.push({el:el,m:m})});
    var em=f.querySelector('input[type=email]');if(em&&em.value&&!em.required){var m2=check(em);if(m2)errs.push({el:em,m:m2})}
    if(errs.length){
      sum.hidden=false;
      sum.querySelector('ul').innerHTML=errs.map(function(x){var id=x.el.id||(x.el.closest('fieldset')||{}).id;return '<li><a href="#'+id+'">'+x.m+'</a></li>'}).join('');
      sum.querySelector('h3').textContent='확인할 항목이 '+errs.length+'개 있습니다';
      sum.focus();
      $$('a',sum).forEach(function(a,i){a.addEventListener('click',function(ev){ev.preventDefault();errs[i].el.focus()})});
      return;
    }
    sum.hidden=true;
    done.textContent='입력하신 내용을 확인했습니다. 지금은 시안 페이지라 실제로 보내지지 않습니다. 정식 페이지에서는 담당자에게 바로 전달됩니다.';
    done.focus();
  });
}

/* ---- 자주 묻는 질문(<Faq>): .fq button 하나만 펼친다 (제품 페이지와 같은 모양) ---- */
function faq(box){
  var bs=$$('.fq button',box);
  bs.forEach(function(b){b.addEventListener('click',function(){var open=b.getAttribute('aria-expanded')==='true';
    bs.forEach(function(o){o.setAttribute('aria-expanded','false');var p=document.getElementById(o.getAttribute('aria-controls'));if(p)p.hidden=true});
    if(!open){b.setAttribute('aria-expanded','true');document.getElementById(b.getAttribute('aria-controls')).hidden=false}})});
}

function init(){
  $$('[data-faq]').forEach(faq);
  $$('[data-filter]').forEach(filterGroup);
  $$('[data-tabs]').forEach(tabs);
  $$('[data-variants]').forEach(variants);
  $$('.code .copy').forEach(copy);
  $$('.pstrip').forEach(strip);
  $$('canvas.dotfield').forEach(dotField);
  $$('form.cform').forEach(contactForm);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
