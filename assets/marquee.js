/* 로고 흐름(.marquee) 멈춤 · 재생 버튼(12/15 Mergel M6 · WCAG 2.2.2) — 마우스 올림 · 키보드 초점 말고도 버튼으로 멈춘다.
   버튼 이름은 영상 버튼과 같은 틀: «파트너 로고 멈춤 / 재생». 영어는 window.DOT_UI 사전(content/<말>/ui.json). 동작 줄이기면 원래 멈춰 있으니 버튼 없음 */
(function(){
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
  var ICON=(window.DOT_BASE||'')+'assets/icons.svg?v=1209a#i-';
  [].forEach.call(document.querySelectorAll('.marquee'),function(m){
    if(m.nextElementSibling&&m.nextElementSibling.classList.contains('mq-ctl'))return;
    var b=document.createElement('button');b.type='button';b.className='mq-ctl';
    function set(){var on=!m.classList.contains('paused'),n=T('파트너 로고');
      b.innerHTML='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><use href="'+ICON+(on?'player-pause':'player-play')+'"/></svg>';
      b.setAttribute('aria-label',on?T('{n} 멈춤',{n:n}):T('{n} 재생',{n:n}));}
    b.addEventListener('click',function(){m.classList.toggle('paused');set();});
    set();m.parentNode.insertBefore(b,m.nextSibling);
    /* 어두운 구역에서도 보이게 — 같은 구역 제목의 글자색을 따른다 */
    var sec=m.closest('section,.sec,[data-tone]')||m.parentNode,h=sec.querySelector('h2,h3');if(h)b.style.color=getComputedStyle(h).color;
  });
})();
