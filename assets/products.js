/* 제품 전체 보기 — 쓰임새로 거르기 (12/08)
   단추는 aria-pressed 로 하나만 켜짐. 고르면 맞는 카드만 남고, 빈 묶음은 숨김, 남은 개수는 상태 줄(role=status)로 읽어 줌.
   주소 #find?use=edu 처럼 들어오면 그 쓰임새로 시작. 움직임 줄이기면 등장 효과 없음. */
(function(){
  var bar=document.querySelector('.prd-bar');if(!bar)return;
  var btns=[].slice.call(bar.querySelectorAll('button[data-f]'));
  var cards=[].slice.call(document.querySelectorAll('.prd[data-use]'));
  var groups=[].slice.call(document.querySelectorAll('.prd-group'));
  var status=document.getElementById('prdStatus');
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var NAMES={};btns.forEach(function(b){NAMES[b.dataset.f]=b.firstChild.textContent.trim()});
  function apply(f,anim){
    var n=0;
    btns.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.f===f))});
    cards.forEach(function(c){
      var ok=f==='all'||c.dataset.use.split(' ').indexOf(f)>-1;
      var was=!c.hidden;c.hidden=!ok;
      if(ok){n++;c.classList.add('rv-in');
        if(anim&&!still){c.classList.remove('in');void c.offsetWidth;c.classList.add('in')}}
      [].forEach.call(c.querySelectorAll('.prd-use li'),function(li){li.classList.toggle('on',f!=='all'&&li.textContent.trim()===NAMES[f])});
    });
    groups.forEach(function(g){
      var k=g.querySelectorAll('.prd:not([hidden])').length;g.hidden=k===0;
      var c=g.querySelector('[data-count]');if(c)c.textContent=k;
    });
    if(status)status.textContent=(f==='all'?'제품 ':NAMES[f]+' · 제품 ')+n+'개';
  }
  btns.forEach(function(b){b.addEventListener('click',function(){apply(b.dataset.f,true);
    try{history.replaceState(null,'',b.dataset.f==='all'?location.pathname+'#find':location.pathname+'?use='+b.dataset.f+'#find')}catch(e){}})});
  var m=location.search.match(/[?&]use=([a-z]+)/);
  if(m&&btns.some(function(b){return b.dataset.f===m[1]}))apply(m[1],false);
})();
