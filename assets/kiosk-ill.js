/* 배리어프리 키오스크 장면 — assets/iso-ill.js 공용 부품. 길안내 · 주문은 module-ill.js 의 guide · order 를 같이 쓴다.
   museum: 키오스크 앞판의 촉각 패드에 전시품(항아리) 윤곽이 핀으로 한 줄씩 올라오고, 키패드로 고른다. 강조는 주황 하나. */
(function(){
if(!window.IsoIll)return;
IsoIll.add('museum',function(svg,K){K.bg(svg);
  var top=K.slab(svg,210,226,-120,-100,240,200,16,12,18,'#fff');
  /* 화면 · 키패드 */
  K.rr(top,-104,-84,120,64,8,{stroke:K.SOFT});
  var keys=[];for(var r=0;r<2;r++)for(var c=0;c<3;c++)keys.push(K.rr(top,30+c*24,-84+r*30,18,22,4,{stroke:K.SOFT}));
  /* 촉각 패드: 핀 격자 20×10 */
  K.rr(top,-104,-8,208,92,8,{});
  var P=K.pins(top,-96,0,20,8,10,1,2),cols=20,rows=8;
  /* 항아리 윤곽(가운데 x=9.5, 행별 반폭) */
  var half=[2,3,4,5,5,4,3,2],on=[];
  for(var r=0;r<rows;r++){var h=half[r];for(var c=0;c<cols;c++){var d=Math.abs(c-9.5);var edge=Math.abs(d-h)<.6||(r===0&&d<h)||(r===rows-1&&d<h);if(edge)on.push({e:P.at(c,r),r:r})}}
  var ch=K.chip(svg,210,384,'');
  return function(t){var sel=Math.floor(Math.max(0,t-.3)/.45);keys.forEach(function(k,i){var hot=t>.3&&t<1.4&&i===Math.min(sel,1);k.setAttribute('stroke',hot?K.DOT:K.SOFT)});
    var n=Math.floor((t-1.4)/.35);on.forEach(function(p){P.put(p.e,n>=p.r?(n===p.r?2:1):0)});
    ch.set(t<.3?'':t<1.4?'전시품 고르기':'손으로 감상')}});
IsoIll.run();
})();
