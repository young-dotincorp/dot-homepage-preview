/* 공용 동작 — 디자인 기준 v2(12/04). 메인과 같은 규칙을 새 페이지들이 함께 쓴다.
   머리(.fhead) 어두운 면 자동 · 내려가면 숨김 · 전체 메뉴 · 맨 위로 · 영상 멈춤 단추 · 제목 단어 리빌 · 떠오름 · 사진 흐름 · 구독 칸 */
(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var DARK='.ch,.stage,.duo,.media,.end,[data-tone="dark"]';
  /* 제목 단어 나누기: data-words → .hw 낱말(메인 fx-reveal 과 같은 마크업). <em> 은 fx-grad 낱말 */
  [].forEach.call(document.querySelectorAll('[data-words]'),function(h){
    var i=0,frag=document.createDocumentFragment();
    [].slice.call(h.childNodes).forEach(function(n){
      if(n.nodeType===3){n.textContent.split(/(\s+)/).forEach(function(w){if(!w)return;if(/^\s+$/.test(w)){frag.appendChild(document.createTextNode(w));return;}var s=document.createElement('span');s.className='hw';s.style.setProperty('--i',i++);s.textContent=w;frag.appendChild(s);});}
      else if(n.nodeName==='BR'){frag.appendChild(n.cloneNode());}
      else{var s=document.createElement('span');s.className='hw'+(n.nodeName==='EM'?' fx-grad':'');s.style.setProperty('--i',i++);s.textContent=n.textContent;frag.appendChild(s);}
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
  /* 영상: 화면에 보일 때만 재생, 멈춤 버튼(.vctl) — 아이콘은 Tabler player-pause / player-play */
  var vids=[].slice.call(document.querySelectorAll('video[data-auto]'));
  function btnOf(v){var s=v.closest('.ch,.vbox,.media');return s&&s.querySelector('.vctl');}
  function setBtn(v){var b=btnOf(v);if(!b)return;var on=!v.paused;b.innerHTML=on?'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 5m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/> <path d="M14 5m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z"/></svg>':'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 4v16l13 -8z"/></svg>';b.setAttribute('aria-label',on?'영상 멈춤':'영상 재생');}
  vids.forEach(function(v){var b=btnOf(v);if(b)b.addEventListener('click',function(){if(v.paused){v.__held=false;v.play().catch(function(){});}else{v.__held=true;v.pause();}});
    v.addEventListener('play',function(){setBtn(v)});v.addEventListener('pause',function(){setBtn(v)});if(reduce)v.__held=true;setBtn(v);});
  if('IntersectionObserver' in window){var vio=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(!v.__held){if(v.preload==='none')v.preload='auto';v.play().catch(function(){});}}else if(!v.paused)v.pause();});},{threshold:.25});vids.forEach(function(v){vio.observe(v)});}
  /* 대표 이야기(.sx): 번호 줄 = 탭(WAI-ARIA Tabs). 사진 겹쳐 바꾸기 + 인용문 단어 리빌 다시 */
  [].forEach.call(document.querySelectorAll('[data-sx]'),function(box){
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
  if(menu&&burger){var bl=burger.querySelector('.bl'),mT;
    function openM(){clearTimeout(mT);menu.hidden=false;menu.className='fmenu';requestAnimationFrame(function(){requestAnimationFrame(function(){menu.classList.add('in');bl.classList.add('in');})});burger.setAttribute('aria-expanded','true');burger.setAttribute('aria-label','전체 메뉴 닫기');document.documentElement.style.overflow='hidden';setTimeout(function(){var x=menu.querySelector('.fm-x');if(x)x.focus();},50);}
    function closeM(){if(menu.hidden)return;menu.classList.remove('in');menu.classList.add('out');bl.classList.remove('in');burger.setAttribute('aria-expanded','false');burger.setAttribute('aria-label','전체 메뉴 열기');document.documentElement.style.overflow='';mT=setTimeout(function(){menu.hidden=true;menu.className='fmenu';burger.focus();},reduce?0:800);}
    burger.addEventListener('click',function(){menu.hidden?openM():closeM();});
    menu.addEventListener('click',function(e){if(e.target.closest('a,.fm-x'))closeM();});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')closeM();});}
  /* 바닥글 큰 메뉴: 글자를 span 으로 감싸 밑줄이 왼쪽→오른쪽으로 그어지게(두 줄로 꺾여도 글자 폭만큼) */
  /* 푸터 큰 링크 밑줄: 여러 줄로 꺾이면 마지막 줄 아래에만 그음 */
  var fts=[].slice.call(document.querySelectorAll('.f-nav .t'));
  function tuLay(t){var txt=t.getAttribute('data-txt');if(txt==null){txt=t.textContent.replace(/\s+/g,' ').trim();t.setAttribute('data-txt',txt);}
    var ws=txt.split(' ');t.textContent='';var sp=ws.map(function(w,i){var e=document.createElement('span');e.textContent=w;t.appendChild(e);if(i<ws.length-1)t.appendChild(document.createTextNode(' '));return e;});
    var top=sp[sp.length-1].offsetTop,k=sp.length-1;while(k>0&&Math.abs(sp[k-1].offsetTop-top)<2)k--;
    t.textContent='';if(k>0)t.appendChild(document.createTextNode(ws.slice(0,k).join(' ')+' '));var u=document.createElement('span');u.className='tu';u.textContent=ws.slice(k).join(' ');t.appendChild(u);t.classList.add('has-tu');}
  function tuAll(){fts.forEach(tuLay);}
  if(fts.length){tuAll();if(document.fonts&&document.fonts.ready)document.fonts.ready.then(tuAll);var tuT,tuW=innerWidth;addEventListener('resize',function(){if(innerWidth===tuW)return;tuW=innerWidth;clearTimeout(tuT);tuT=setTimeout(tuAll,150);});}
  /* 구독 칸(시안 — 저장하지 않음) */
  var sf=document.querySelector('.sub-form'),sm=document.querySelector('.sub-msg');
  if(sf)sf.addEventListener('submit',function(e){e.preventDefault();var inp=sf.querySelector('input');if(!inp.value||!inp.checkValidity()){sm.textContent='이메일 주소를 확인해 주세요. 예: name@example.com';inp.focus();return;}sm.textContent='시안이라 실제로 저장되지는 않습니다. 개발 단계에서 구독 서비스와 연결합니다.';});
})();
