/* 배리어프리 키오스크 장면 — assets/iso-ill.js 공용 부품. 길안내 · 주문은 module-ill.js 의 guide · order 를 같이 쓴다.
   museum: 키오스크 앞판의 촉각 패드에 전시품(항아리) 윤곽이 핀으로 한 줄씩 올라오고, 키패드로 고른다. 강조는 주황 하나. */
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
if(!window.IsoIll)return;
IsoIll.add('museum',function(svg,K){
  if(!IsoIll.kiosk)return function(){};
  /* 선 단말기(module-ill.js 와 같은 모양): 위 화면 · 가운데 키패드 · 아래 촉각 패드 */
  var k=IsoIll.kiosk(svg,K,{w:220,h:250,sh:64,n:0}),top=k.top;
  var keys=[];for(var c=0;c<3;c++)keys.push(K.rr(top,-40+c*28,k.my-4,20,16,4,{stroke:K.SOFT}));
  K.rr(top,-94,k.my+28,188,96,8,{});
  var cols=20,rows=8,P=K.pins(top,-85,k.my+38,cols,rows,9.4,1,2);
  /* 항아리 윤곽(가운데 x=9.5, 행별 반폭) */
  var half=[2,3,4,5,5,4,3,2],on=[];
  for(var r=0;r<rows;r++){var h=half[r];for(var c2=0;c2<cols;c2++){var d=Math.abs(c2-9.5);var edge=Math.abs(d-h)<.6||(r===0&&d<h)||(r===rows-1&&d<h);if(edge)on.push({e:P.at(c2,r),r:r})}}
  var ch=K.chip(svg,210,384,'');
  return function(t){var sel=Math.floor(Math.max(0,t-.3)/.45);keys.forEach(function(e,i){var hot=t>.3&&t<1.4&&i===Math.min(sel,1);e.setAttribute('stroke',hot?K.DOT:K.SOFT)});
    var n=Math.floor((t-1.4)/.35);on.forEach(function(p){P.put(p.e,n>=p.r?(n===p.r?2:1):0)});
    ch.set(t<.3?'':t<1.4?T('전시품 고르기'):T('손으로 감상'))}});
IsoIll.run();
})();
