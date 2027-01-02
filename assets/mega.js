/* 메가 메뉴 (12/08 · 12/08 오후: Products 맨 위 링크와 «제품 전체 보기» 는 products.html, 햅틱스 랩 주소 바로잡음) — Products · Software 를 눌러(또는 올려) 여는 넓은 판. 업계 방식: Apple 머리 메뉴 · Stripe · Vercel · Linear.
   메뉴는 2단계까지, 3단계(제품 사양·사례)는 각 페이지 안으로.
   접근성: W3C APG «Disclosure Navigation» — 단추 aria-expanded/aria-controls, Esc 로 닫고 단추로 초점, 판 밖으로 초점이 나가면 닫힘.
   마우스는 올리면 열리고 0.2초 여유 뒤 닫힘. 휴대폰 전체 메뉴(#fmenu)에는 같은 목록을 작은 줄로 붙인다.
   데이터는 아래 MENU 한 곳 — 제품·서비스가 늘면 여기만 고친다. 문장은 dotincorp.com 각 페이지 첫 줄. */
(function(){
/* 말 바꾸기 — 영어 쪽은 React 빌드가 window.DOT_UI(한국어 → 영어 사전)를 넣는다. 없으면 한국어 그대로. 문구는 content/<말>/ui.json(work/ui_extract.py) */
function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}

/* DOT_BASE: 하위 폴더 쪽(영어 en/ 등)에서 그림 주소 앞에 붙는 길(새 저장소가 넣음, 시안은 없음) */
var B=window.DOT_BASE||'';
var OLD='https://www.dotincorp.com/'+(document.documentElement.lang==='en'?'en':'ko')+'/';
var MENU={
  'products.html':{key:'products',label:'Products',all:{t:T('제품 전체 보기'),h:'products.html'},
    groups:[
      {t:T('촉각 디스플레이'),items:[
        {t:T('닷 패드 X'),d:T('300셀 촉각 그래픽과 20셀 점자 디스플레이'),h:'dotpadx.html'},
        {t:T('닷 패드'),d:T('점자와 촉각 그래픽을 동시에 구현'),h:'dotpad.html'}]},
      {t:T('촉각 기술'),items:[
        {t:T('닷 셀'),d:T('세계에서 가장 작고 가벼운 액추에이터'),h:'dotcell.html'},
        {t:T('닷 모듈 2.0'),d:T('데이터를 점자로 출력하는 디지털 점자 안내판'),h:'module.html'},
        {t:T('로보틱스 액추에이터 랩'),d:T('정밀 액추에이터로 만드는 로봇의 손과 촉각 인터페이스'),h:'lab.html#robotics'},
        {t:T('닷 햅틱스 랩'),d:T('햅틱 기술의 새로운 가능성을 탐구하는 연구 센터'),h:'lab.html#haptics'}]},
      {t:T('생활 · 공공'),items:[
        {t:T('네모닉 닷'),d:T('음성으로 말하면 점자 라벨을 출력하는 프린터'),h:'nemonic.html'},
        {t:T('배리어프리 키오스크'),d:T('촉각·점자, 수어와 음성 안내를 갖춘 키오스크'),h:'kiosk.html'}]},
      {t:T('도입'),items:[
        {t:T('기업 도입 (B2B)'),h:'partners.html'},
        {t:T('공공 도입 (B2G)'),h:'solutions.html'},
        {t:T('제품 구매처'),h:'partners.html#resellers'}]}],
    feature:{img:B+'assets/dotcell-act-poster.jpg',chip:'New',t:T('닷 셀'),d:T('20분의 1로 작아진 차세대 촉각 셀'),h:'dotcell.html'}},
  'software.html':{key:'software',label:'Software',
    groups:[
      {t:T('소프트웨어'),items:[
        {t:'Tactile Worlds',d:T('손끝으로 읽는 촉각 학습 자료 플랫폼'),h:'tactileworlds.html'},
        {t:T('베로니카'),d:T('시각장애인을 위한 촉각 AI 에이전트'),h:'veronica.html'},
        {t:'Dot Apps',d:T('촉각 그래픽을 만들고 보관하는 웹 도구'),h:'apps.html'},
        {t:T('점자 번역기'),d:T('닷 AI 점자 번역 엔진'),h:'apps.html#translate'},
        {t:'Dot AI',d:T('모두를 위한 AI, 닷이 함께합니다.'),h:'ai.html'},
        {t:T('스크린리더'),d:T('센스리더, JAWS, NVDA, VoiceOver와 함께 쓰기'),h:'usecase.html#readers'}]}],
    feature:{img:B+'assets/co-tib.webp',t:'Tactile Worlds',d:T('촉각 그래픽, 점자 도서, 게임을 한곳에서'),h:'tactileworlds.html'}},
  'solutions.html':{key:'impact',label:'Impact',
    groups:[
      {t:T('임팩트'),items:[
        {t:T('공공·교육 기관'),d:T('기술로 구현하는 포용적인 스마트 교육 환경'),h:'solutions.html'},
        {t:T('적용사례'),d:T('닷이 꿈꾸는 미래를 더 견고하게 만들겠습니다.'),h:'usecase.html'},
        {t:T('닷과 함께'),d:T('우리들이 사는 세상'),h:'usecase.html#stories'}]}],
    feature:{img:B+'assets/co-story-1.webp',pos:'50% 100%',t:T('닷과 함께'),d:T('장애인들의 삶이 우리와 다르지 않음을 이야기합니다.'),h:'usecase.html#stories'}},
  'company.html':{key:'company',label:'Company',
    groups:[
      {t:T('회사'),items:[
        {t:T('회사 소개'),d:T('모두가 동등하게 경험하는 미래를 꿈꿉니다'),h:'company.html'},
        {t:T('회사소식'),d:T('닷의 새 소식과 언론 보도'),h:'news.html'},
        {t:'IR',d:T('공시와 투자 정보'),h:'ir.html'},
        {t:T('브랜딩'),d:T('로고 · 소개서 · 브로슈어'),h:'branding.html'},
        {t:T('인재채용'),d:T('함께 만들 사람을 찾습니다'),h:'careers.html'}]},
      {t:T('지원'),items:[
        {t:T('문의하기'),d:T('구매, 시연, 도입, 개발 협력 문의'),h:'contact.html'},
        {t:T('가이드와 자료'),d:T('사용 안내, 교육 자료, 백서'),h:'guides.html'},
        {t:T('개발자 허브'),d:T('MCP 연결과 핀 데이터'),h:'developers.html'},
        {t:T('파트너 · 구매처'),d:T('함께하는 기관과 공식 구매처'),h:'partners.html'}]}],
    feature:{img:B+'assets/co-two-people.webp',t:T('인재채용'),d:T('손끝으로 읽는 기술을 함께 만들 동료'),h:'careers.html'}}
};
var EXT='<svg class="mg-ext" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 7l-10 10"/><path d="M8 7l9 0l0 9"/></svg>';
var ARW='<svg class="mg-ext" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l14 0"/><path d="M13 18l6 -6"/><path d="M13 6l6 6"/></svg>';
var CHEV='<svg class="mg-chev" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6l6 -6"/></svg>';
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function isExt(h){return /^https?:/.test(h)}
function link(it,cls){var x=isExt(it.h);return '<a class="'+cls+'" href="'+esc(it.h)+'"'+(x?' target="_blank" rel="noopener"':'')+'><span class="mg-t">'+esc(it.t)+(x?EXT+'<span class="sr">'+T('(새 창)')+'</span>':'')+'</span>'+(it.d?'<span class="mg-d">'+esc(it.d)+'</span>':'')+'</a>'}
function panelHTML(m,id){var g=m.groups.map(function(gr){return '<div class="mg-col"><p class="mg-h">'+esc(gr.t)+'</p><ul>'+gr.items.map(function(it){return '<li>'+link(it,'mg-a')+'</li>'}).join('')+'</ul></div>'}).join('');
  var f=m.feature?'<a class="mg-feat" href="'+esc(m.feature.h)+'"><span class="mg-fimg"><img src="'+esc(m.feature.img)+'" alt="" loading="lazy"'+(m.feature.pos?' style="object-position:'+esc(m.feature.pos)+'"':'')+'></span>'+(m.feature.chip?'<span class="mg-chip">'+esc(m.feature.chip)+'</span>':'')+'<span class="mg-t">'+esc(m.feature.t)+'</span><span class="mg-d">'+esc(m.feature.d)+'</span></a>':'';
  var all=m.all?'<a class="mg-all" href="'+esc(m.all.h)+'"'+(isExt(m.all.h)?' target="_blank" rel="noopener"':'')+'>'+esc(m.all.t)+(isExt(m.all.h)?EXT:ARW)+'</a>':'';
  return '<div class="mg-panel'+(m.groups.length===1?' mg-one':'')+'" id="'+id+'" hidden><div class="mg-in"><div class="mg-cols">'+g+'</div>'+f+'</div>'+all+'</div>'}
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function init(){
  var head=document.querySelector('.fhead'),nav=head&&head.querySelector('.flinks');if(!nav||nav.__mg)return;nav.__mg=1;
  var here=(location.pathname.split('/').pop()||'index.html');
  var open=null,timer=0,openedAt=0;
  /* 【12/08 부드럽게】 닫을 때 0.22초 동안 위로 접히며 사라진 뒤 숨긴다(움직임 줄이기면 바로). 다른 판으로 넘어갈 때는 바로 바꾼다(깜빡임 없게). */
  function close(fo,swap){if(!open)return;var o=open;open=null;o.b.setAttribute('aria-expanded','false');
    if(swap||reduce){o.p.classList.remove('mg-out');o.p.hidden=true}else{o.p.classList.add('mg-out');clearTimeout(o.t);o.t=setTimeout(function(){if(open!==o){o.p.hidden=true;o.p.classList.remove('mg-out')}},220)}
    if(!swap)head.classList.remove('mg-on');if(fo)o.b.focus()}
  function show(o){if(open===o)return;var swap=!!open;close(false,swap);clearTimeout(o.t);o.p.classList.remove('mg-out');o.p.classList.toggle('mg-swap',swap);open=o;o.b.setAttribute('aria-expanded','true');o.p.hidden=false;openedAt=Date.now();head.classList.add('mg-on');head.classList.remove('hide')}
  [].slice.call(nav.querySelectorAll('a')).forEach(function(a){var m=MENU[a.getAttribute('href')];if(!m)return;
    var id='mg-'+m.key,b=document.createElement('button');b.type='button';b.className='mg-btn';b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls',id);
    var cur=a.getAttribute('aria-current')==='page'||m.groups.some(function(g){return g.items.some(function(it){return it.h===here})});
    if(cur)b.classList.add('is-cur');b.innerHTML=esc(m.label)+CHEV;a.replaceWith(b);
    head.insertAdjacentHTML('beforeend',panelHTML(m,id));var p=document.getElementById(id),o={b:b,p:p};
    p.querySelectorAll('a').forEach(function(x){if(x.getAttribute('href')===here)x.setAttribute('aria-current','page')});
    b.addEventListener('click',function(){if(open===o&&Date.now()-openedAt<500)return;open===o?close():show(o)});
    [b,p].forEach(function(el){el.addEventListener('mouseenter',function(){if(!matchMedia('(hover:hover)').matches)return;clearTimeout(timer);show(o)});
      el.addEventListener('mouseleave',function(){if(!matchMedia('(hover:hover)').matches)return;clearTimeout(timer);timer=setTimeout(function(){if(open===o&&!p.contains(document.activeElement))close()},200)})});
    p.addEventListener('focusout',function(e){if(!p.contains(e.relatedTarget)&&e.relatedTarget!==b)close()});
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&open)close(true)});
  document.addEventListener('click',function(e){if(open&&!head.contains(e.target))close()});
  window.addEventListener('scroll',function(){if(open&&!open.p.contains(document.activeElement))close()},{passive:true});
  /* 휴대폰 전체 메뉴 — 같은 목록을 Products · Software 줄 아래 작은 링크로 */
  var fm=document.getElementById('fmenu');
  if(fm)[].slice.call(fm.querySelectorAll('.f-nav > li > a')).forEach(function(a){var m=MENU[a.getAttribute('href')];if(!m||a.parentNode.querySelector('.mg-sub'))return;
    var items=[];m.groups.forEach(function(g){g.items.forEach(function(it){if(it.d)items.push(it)})});
    a.insertAdjacentHTML('afterend','<ul class="mg-sub">'+items.map(function(it){var x=isExt(it.h);return '<li><a href="'+esc(it.h)+'"'+(x?' target="_blank" rel="noopener"':'')+'>'+esc(it.t)+(x?EXT+'<span class="sr">'+T('(새 창)')+'</span>':'')+'</a></li>'}).join('')+'</ul>')});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
/* 메인(index)은 머리를 템플릿이 그린 뒤라 늦게 생길 수 있어 몇 번 더 본다 */
var n=0,iv=setInterval(function(){init();if(++n>10)clearInterval(iv)},400);
})();
