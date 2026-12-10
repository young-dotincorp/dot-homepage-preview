/* 숫자 카운트업 한 벌(12/10) — 메인 스펙 숫자(index) · 허브 숫자 띠(hub.js .stat4) 가 같이 쓴다. React 때: <CountUp>.
   0에서 실제 값까지 빠르게 올라감(Figure 방식). 자릿수·쉼표·소수점은 그대로, 폭은 미리 고정해 흔들림 없음.
   DotCountUp(els, {
     watch:   화면에 들어오면(절반) 시작할 요소. 없으면 바로(또는 wait 뒤) 시작
     wait:    시작 전 기다림(ms). watch 가 있으면 들어온 뒤부터 잰다
     skip:    function(text) → true 면 그 숫자는 세지 않는다(예: 버전 번호 BLE 5.0)
     sweep:   true 면 끝난 숫자에 .lit 를 잠깐(빛 띠)
     exact:   true 면 자리 폭을 올림 없이 그대로(메인 스펙 — 예전 값 그대로)
   })
   움직임 줄이기 · IntersectionObserver 없음 → 아무것도 안 함(처음 글자 그대로). */
(function(){
'use strict';
function DotCountUp(els,o){
  o=o||{};els=[].slice.call(els||[]);
  if(!els.length)return;
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  if(o.watch&&typeof IntersectionObserver!=='function')return;
  function fmt(n,f){var s=n.toFixed(f.dec);if(f.comma)s=s.replace(/\B(?=(\d{3})+(?!\d))/g,',');return s}
  function txt(j,e){return j.parts.map(function(p,i){return i%2?fmt(j.nums[i].v*e,j.nums[i]):p}).join('')}
  function sweep(j,idx){setTimeout(function(){var el=j.el;el.classList.add('lit');
    el.addEventListener('animationend',function f(){el.removeEventListener('animationend',f);el.classList.remove('lit')})},idx*120)}
  var jobs=null;
  /* 자리 고정·숫자 나누기. watch 가 있으면 처음 부를 때 바로(허브: 보이기 전부터 고정폭), 없으면 시작할 때(메인) */
  function prep(){if(jobs)return;jobs=[];
    els.forEach(function(el,idx){
      var fin=el.textContent,parts=fin.split(/(\d[\d,]*(?:\.\d+)?)/);
      if(parts.length<2||(o.skip&&o.skip(fin)))return;
      /* 숫자 폭이 매 프레임 바뀌지 않게: 고정폭 숫자 + 최종 폭으로 자리 고정 */
      var w=el.getBoundingClientRect().width;el.style.minWidth=(o.exact?w:Math.ceil(w))+'px';el.style.fontVariantNumeric='tabular-nums';
      var nums=parts.map(function(p,i){if(i%2===0)return null;return{v:parseFloat(p.replace(/,/g,'')),dec:(p.split('.')[1]||'').length,comma:p.indexOf(',')>=0}});
      jobs.push({el:el,fin:fin,parts:parts,nums:nums,delay:idx*90,last:'',done:false,idx:idx});
    });
  }
  function run(){
    prep();if(!jobs.length)return;
    var dur=1300,t0=null;
    jobs.forEach(function(j){j.el.textContent=txt(j,0)});
    /* 하나의 rAF 로 여러 숫자를 함께 — 글자가 바뀔 때만 DOM 을 건드린다 */
    function step(t){if(t0===null)t0=t;var left=0;
      jobs.forEach(function(j){if(j.done)return;
        var k=Math.min(1,Math.max(0,(t-t0-j.delay)/dur)),e=k===1?1:1-Math.pow(2,-10*k);
        var s=k===1?j.fin:txt(j,e);if(s!==j.last){j.el.textContent=s;j.last=s}
        if(k===1){j.done=true;if(o.sweep)sweep(j,j.idx)}else left++});
      if(left)requestAnimationFrame(step)}
    requestAnimationFrame(step)}
  function later(){if(o.wait)setTimeout(run,o.wait);else run()}
  if(o.watch){
    prep();
    var io=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting})){io.disconnect();later()}},{threshold:.5});
    io.observe(o.watch);
  }else later();
}
window.DotCountUp=DotCountUp;
})();
