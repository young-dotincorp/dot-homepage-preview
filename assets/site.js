/* 공용 동작 — 디자인 기준 v2(12/04). 메인과 같은 규칙을 새 페이지들이 함께 쓴다.
   머리(.fhead) 어두운 면 자동 · 내려가면 숨김 · 전체 메뉴 · 맨 위로 · 영상 멈춤 단추 · 제목 단어 리빌 · 떠오름 · 사진 흐름 · 구독 칸 */
(function(){
/* 말 바꾸기 — 영어 쪽은 React 빌드가 window.DOT_UI(한국어 → 영어 사전)를 넣는다. 없으면 한국어 그대로. 문구는 content/<말>/ui.json(work/ui_extract.py) */
function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}

  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* 말 바꾸기 링크(a.lang · 12/15 Mergel M7): 같은 쪽의 다른 말 주소로. 한국어 쪽 → en/<쪽>, 영어 쪽(/en/) → ../<쪽>.
     시안 맨 위 폴더(한국어 원본)에는 en/ 이 없어 React 미리보기(react/en/)로 보낸다 */
  (function(){var path=location.pathname,file=path.split('/').pop()||'index.html';
    var onEn=/\/en\/[^\/]*$/.test(path),root=/\/dot-homepage-preview\/[^\/]*$/.test(path);
    [].forEach.call(document.querySelectorAll('a.lang'),function(a){a.setAttribute('href',(onEn?'../':(root?'react/en/':'en/'))+file);});})();
  var DARK='.ch,.stage,.duo,.media,.end,[data-tone="dark"]';
  /* 제목 단어 나누기: data-words → .hw 낱말(메인 fx-reveal 과 같은 마크업). <em> 은 fx-grad 낱말 */
  [].forEach.call(document.querySelectorAll('[data-words]'),function(h){
    var i=0,frag=document.createDocumentFragment();
    [].slice.call(h.childNodes).forEach(function(n){
      if(n.nodeType===3){n.textContent.split(/(\s+)/).forEach(function(w){if(!w)return;if(/^\s+$/.test(w)){frag.appendChild(document.createTextNode(w));return;}var s=document.createElement('span');s.className='hw';s.style.setProperty('--i',i++);s.textContent=w;frag.appendChild(s);});}
      else if(n.nodeName==='BR'){frag.appendChild(n.cloneNode());}
      /* <em> 도 낱말마다 나눈다(12/14): 여러 낱말이 한 줄 상자로 두 줄에 걸치면 clip-path 가 첫 조각만 보여 둘째 줄 낱말이 사라진다(영어 your own AI) */
      else{var g=n.nodeName==='EM';n.textContent.split(/(\s+)/).forEach(function(w){if(!w)return;if(/^\s+$/.test(w)){frag.appendChild(document.createTextNode(w));return;}var s=document.createElement('span');s.className='hw'+(g?' fx-grad':'');s.style.setProperty('--i',i++);s.textContent=w;frag.appendChild(s);});}
    });
    h.textContent='';h.appendChild(frag);h.classList.add('hrv','hrv-auto');
  });
  /* 화면에 들어오면 .rv-in(리빌·떠오름·사진 확대), 리빌이 끝나면 fx-sweep 에 .lit */
  var watch=document.querySelectorAll('.hrv-auto,.up,.ch .poster');
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var el=e.target;el.classList.add('rv-in');io.unobserve(el);
      var sw=el.querySelector('.fx-sweep')||(el.classList.contains('fx-sweep')?el:null);if(sw){var n=el.querySelectorAll('.hw').length;setTimeout(function(){sw.classList.add('lit')},950+n*90);}});},{threshold:.18,rootMargin:'0px 0px -8% 0px'});
    [].forEach.call(watch,function(el){io.observe(el)});
  } else {[].forEach.call(watch,function(el){el.classList.add('rv-in')});}
  /* 사진 흐름: 트랙을 두 번 이어 붙이고 길이에 맞춰 속도(약 45px/초) */
  [].forEach.call(document.querySelectorAll('.ticker-track'),function(t){
    var kids=[].slice.call(t.children);kids.forEach(function(k){var c=k.cloneNode(true);c.setAttribute('aria-hidden','true');var im=c.querySelector('img');if(im)im.alt='';t.appendChild(c);});
    function sp(){t.style.setProperty('--dur',Math.max(30,(t.scrollWidth/2)/45)+'s');}sp();window.addEventListener('load',sp);
  });
  /* <Media> 영상 틀(12/09 · HP-ui-system 3-2): 화면에 보일 때만 재생 · 멈춤 버튼(.vctl) · 동작 줄이기면 처음부터 멈춤.
     버튼 이름은 문맥을 지킨다 — data-label(없으면 처음 이름에서 «멈춤/재생»을 뗀 말) + «멈춤/재생». 아이콘은 스프라이트. */
  var ICON=(window.DOT_BASE||'')+'assets/icons.svg?v=1209a#i-';  /* DOT_BASE: 하위 폴더 쪽(영어 en/ 등)에서 그림 주소 앞에 붙는 길(새 저장소가 넣음, 시안은 없음) */
  var vids=[].slice.call(document.querySelectorAll('video[data-auto]'));
  /* 휴대폰 세로판(12/10): data-src-m(+ data-poster-m) 이 있으면 세로 화면(가로세로비 4:5 이하)에서 그 영상을 쓴다.
     가로 영상을 세로 틀에 꽉 채우면 양옆이 잘려 화면 안 글자까지 잘리기 때문. 화면을 돌리면 다시 고른다. */
  var PORT=window.matchMedia&&matchMedia('(max-aspect-ratio: 4/5)');
  function pickSrc(v){var m=PORT&&PORT.matches,d=v.dataset;
    if(!d.srcL){d.srcL=v.getAttribute('src')||'';d.posterL=v.getAttribute('poster')||''}
    var src=m?d.srcM:d.srcL,po=m?(d.posterM||d.posterL):d.posterL;
    if(v.getAttribute('src')===src)return;var was=!v.paused;
    if(po)v.setAttribute('poster',po);v.setAttribute('src',src);if(was)v.play().catch(function(){});}
  vids.forEach(function(v){if(v.dataset.srcM)pickSrc(v)});
  if(PORT&&PORT.addEventListener)PORT.addEventListener('change',function(){vids.forEach(function(v){if(v.dataset.srcM)pickSrc(v)})});
  function btnOf(v){var s=v.closest('[data-ui="media"],.ch,.vbox,.media,.end,.sg-full,.prd-film');return s&&s.querySelector('.vctl');}
  function nounOf(b){if(!b.dataset.label)b.dataset.label=(b.getAttribute('aria-label')||'').replace(/\s*(멈춤|재생)\s*$/,'').replace(/^(Pause|Play)\s+/i,'')||T('영상');return b.dataset.label;}
  function setBtn(v){var b=btnOf(v);if(!b)return;var on=!v.paused,n=nounOf(b);
    b.innerHTML='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><use href="'+ICON+(on?'player-pause':'player-play')+'"/></svg>';
    b.setAttribute('aria-label',on?T('{n} 멈춤',{n:n}):T('{n} 재생',{n:n}));}
  vids.forEach(function(v){var b=btnOf(v);if(b)b.addEventListener('click',function(){if(v.paused){v.__held=false;v.play().catch(function(){});}else{v.__held=true;v.pause();}});
    v.addEventListener('play',function(){setBtn(v)});v.addEventListener('pause',function(){setBtn(v)});if(reduce)v.__held=true;setBtn(v);});
  if('IntersectionObserver' in window){var vio=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(!v.__held){if(v.preload==='none')v.preload='auto';v.play().catch(function(){});}}else if(!v.paused)v.pause();});},{threshold:.25});vids.forEach(function(v){vio.observe(v)});}
  /* 대표 이야기(.sx): 번호 줄 = 탭(WAI-ARIA Tabs). 사진 겹쳐 바꾸기 + 인용문 단어 리빌 다시 */
  if(!(window.DOT_REACT&&window.DOT_REACT.tabs))[].forEach.call(document.querySelectorAll('[data-sx]'),function(box){
    var tabs=[].slice.call(box.querySelectorAll('[role="tab"]')),imgs=[].slice.call(box.querySelectorAll('.sx-media img'));
    function sel(i,focus){tabs.forEach(function(t,k){var on=k===i;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;var p=document.getElementById(t.getAttribute('aria-controls'));p.hidden=!on;
        if(on){var q=p.querySelector('.hrv-auto');if(q){q.classList.remove('rv-in');void q.offsetWidth;q.classList.add('rv-in');}}});
      imgs.forEach(function(im,k){im.classList.toggle('on',k===i)});if(focus)tabs[i].focus();}
    tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(i)});
      t.addEventListener('keydown',function(e){var n=tabs.length,j={ArrowDown:i+1,ArrowRight:i+1,ArrowUp:i-1,ArrowLeft:i-1,Home:0,End:n-1}[e.key];if(j===undefined)return;e.preventDefault();sel((j+n)%n,true);});});
  });
  /* 머리 */
  var head=document.querySelector('.fhead');if(!head)return;var lastY=scrollY,tt=document.querySelector('.to-top'),menu=document.getElementById('fmenu');
  function tone(){var y=Math.min(40,head.offsetHeight/2);head.style.visibility='hidden';var el=document.elementFromPoint(innerWidth/2,y);head.style.visibility='';head.classList.toggle('dark',!!(el&&el.closest(DARK)));}
  function onScroll(){var y=scrollY;if(y>lastY+4&&y>160&&!head.contains(document.activeElement)&&(!menu||menu.hidden))head.classList.add('hide');else if(y<lastY-4||y<=160)head.classList.remove('hide');lastY=y;tone();
    if(tt){var on=y>innerHeight*1.5;tt.classList.toggle('show',on);tt.tabIndex=on?0:-1;}}
  window.addEventListener('scroll',onScroll,{passive:true});window.addEventListener('resize',tone);onScroll();
  head.addEventListener('focusin',function(){head.classList.remove('hide')});
  if(tt)tt.addEventListener('click',function(e){e.preventDefault();window.scrollTo({top:0,behavior:reduce?'auto':'smooth'});var f=head.querySelector('a');if(f)f.focus({preventScroll:true});});
  /* 전체 메뉴(메인 .fmenu · .in/.out) */
  var burger=head.querySelector('.fburger');
  if(menu&&burger){var bl=burger.querySelector('.bl'),mT,fT;
    function openM(){clearTimeout(mT);menu.hidden=false;menu.className='fmenu';requestAnimationFrame(function(){requestAnimationFrame(function(){menu.classList.add('in');bl.classList.add('in');})});burger.setAttribute('aria-expanded','true');burger.setAttribute('aria-label',T('전체 메뉴 닫기'));document.documentElement.style.overflow='hidden';fT=setTimeout(function(){if(burger.getAttribute('aria-expanded')!=='true')return;var x=menu.querySelector('.fm-x');if(x)x.focus();},50);}
    function closeM(){if(menu.hidden)return;clearTimeout(fT);menu.classList.remove('in');menu.classList.add('out');bl.classList.remove('in');burger.setAttribute('aria-expanded','false');burger.setAttribute('aria-label',T('전체 메뉴 열기'));document.documentElement.style.overflow='';/* 12/15 QA: 닫는 즉시 초점을 메뉴 버튼으로(애니메이션 0.8초 동안 숨겨지는 닫기 버튼에 남지 않게) */if(menu.contains(document.activeElement))burger.focus({preventScroll:true});mT=setTimeout(function(){menu.hidden=true;menu.className='fmenu';if(menu.contains(document.activeElement)||document.activeElement===document.body)burger.focus({preventScroll:true});},reduce?0:800);}
    burger.addEventListener('click',function(){menu.hidden?openM():closeM();});
    menu.addEventListener('click',function(e){if(e.target.closest('a,.fm-x'))closeM();});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')closeM();});}
  /* 바닥글 큰 메뉴 밑줄은 assets/footer.js(<SiteFooter>) 에서 */
  /* 구독 칸(시안 — 저장하지 않음) */
  var sf=document.querySelector('.sub-form'),sm=document.querySelector('.sub-msg');
  /* 새 저장소(React)에서 섬이 이 칸을 맡으면(window.DOT_REACT.subscribe) 여기서는 손대지 않는다 */
  if(sf&&!(window.DOT_REACT&&window.DOT_REACT.subscribe))sf.addEventListener('submit',function(e){e.preventDefault();var inp=sf.querySelector('input');if(!inp.value||!inp.checkValidity()){inp.setAttribute('aria-invalid','true');sm.textContent=T('이메일 주소를 확인해 주세요. 예: name@example.com');inp.focus();return;}inp.removeAttribute('aria-invalid');sm.textContent=T('시안이라 실제로 저장되지는 않습니다. 개발 단계에서 구독 서비스와 연결합니다.');});
})();
/* 두 칸 전환 링크판(.seg-pill > a) — 누르면 진한 알약을 먼저 미끄러뜨리고(0.5초 중 0.32초) 그 문서로 간다. 새 탭·움직임 줄이기는 바로 이동 */
(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  [].forEach.call(document.querySelectorAll('.seg-pill'),function(box){
    var links=[].slice.call(box.querySelectorAll(':scope > a'));if(links.length!==2)return;
    links.forEach(function(a,i){a.addEventListener('click',function(e){
      if(a.getAttribute('aria-current')==='page'){e.preventDefault();return}
      if(reduce||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button)return;
      e.preventDefault();box.classList.add('to-'+i);a.classList.add('is-on');
      setTimeout(function(){location.href=a.href},320)})});
  });
  /* 뒤로 가기로 돌아왔을 때(bfcache) 미끄러진 상태를 되돌린다 */
  window.addEventListener('pageshow',function(){[].forEach.call(document.querySelectorAll('.seg-pill'),function(b){b.classList.remove('to-0','to-1');[].forEach.call(b.querySelectorAll('a.is-on'),function(a){a.classList.remove('is-on')})})});
})();
