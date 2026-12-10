/* 닷 셀 활용 사례 6장면 — assets/iso-ill.js 공용 부품으로 그린다(tactileworlds 세 장면과 같은 화풍).
   공통 줄거리: 사물 위에 닷 셀 핀이 있고, 장면마다 핀이 올라와 정보를 손끝으로 전한다. 강조는 주황 하나. */
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
if(!window.IsoIll)return;
var A=IsoIll.add;
function cl(v){return Math.max(0,Math.min(1,v))}
/* 점자 숫자(수표 ⠼ 뒤 a–j): 점 번호 1–6 → [열,행] */
var BR={'#':[3,4,5,6],'1':[1],'2':[1,2],'3':[1,4],'4':[1,4,5],'5':[1,5],'6':[1,2,4],'7':[1,2,4,5],'8':[1,2,5],'9':[2,4],'0':[2,4,5]};
function dotsOf(ch){return (BR[ch]||[]).map(function(n){return [n>3?1:0,(n-1)%3]})}
/* 점자 칸 줄: g 위 (ox,oy)부터 칸 n개 · 칸 간격 cw · 점 간격 d */
function cells(K,g,ox,oy,n,cw,d){var out=[];for(var i=0;i<n;i++){var c=[];for(var col=0;col<2;col++)for(var row=0;row<3;row++){var e=K.E('circle',{cx:ox+i*cw+col*d,cy:oy+row*d,r:1.1,fill:K.OFF},g);e._k=col+','+row;c.push(e)}out.push(c)}return out}
function showCell(K,cell,ch,hot){var on={};dotsOf(ch).forEach(function(p){on[p[0]+','+p[1]]=1});cell.forEach(function(e){var v=on[e._k];e.setAttribute('fill',v?(hot?K.DOT:K.INK):K.OFF);e.setAttribute('r',v?2:1.1)})}

/* 뷰티 — 둥근 마사지 판 · 가운데서 바깥으로 핀 물결 */
A('beauty',function(svg,K){K.bg(svg);
  var top=K.slab(svg,210,236,-120,-100,240,200,90,14,14,'#fff');
  var P=K.pins(top,-96,-78,17,14,12,1.1,2.2),list=[];
  P.forEach(function(e,i){var c=i%17,r=(i/17)|0,x=-96+c*12,y=-78+r*12,d=Math.hypot(x,y-0);if((x*x)/(108*108)+((y-0)*(y-0))/(88*88)>1){e.setAttribute('opacity',0)}else list.push({e:e,d:d})});
  var ch=K.chip(svg,210,384,'');
  return function(t){var w=((t-.6)%2.3)*70,on=t>.6;list.forEach(function(p){var k=Math.abs(p.d-w);P.put(p.e,on&&k<9?2:on&&k<22?1:0)});ch.set(t<.3?'':T('피부 마사지'))}});

/* 금융 — 점자 OTP 토큰 · 숫자 여섯 자리가 한 칸씩 올라옴 */
A('finance',function(svg,K){K.bg(svg);
  var top=K.slab(svg,210,232,-110,-70,220,140,20,12,16,'#fff');
  K.rr(top,-92,-52,184,46,8,{stroke:K.SOFT});K.rr(top,-30,20,60,34,17,{stroke:K.SOFT});
  var C=cells(K,top,-80,-42,7,25,9),code='#482913';
  var ch=K.chip(svg,210,384,'');
  return function(t){var n=Math.floor((t-.6)/.45);C.forEach(function(c,i){if(i<=n&&n>=0)showCell(K,c,code[i],i===n&&n<7);else showCell(K,c,'')});
    var shown=code.slice(1,Math.max(1,Math.min(7,n+1)));ch.set(t<.4?'':'OTP '+(shown||'·'))}});

/* 헬스케어 — 혈당 측정기 · 측정 뒤 결과가 점자로 */
A('health',function(svg,K){K.bg(svg);
  var top=K.slab(svg,210,226,-70,-110,140,210,26,10,22,'#fff');
  K.rr(top,-50,-90,100,70,10,{stroke:K.SOFT});
  var C=cells(K,top,-40,0,4,26,10);
  /* 검사지 */
  var strip=K.E('g',{},svg);var sg=K.iso(K.E('g',{},strip),210,226,10);K.rr(sg,-14,100,28,60,4,{fill:'#fff'});K.E('rect',{x:-6,y:140,width:12,height:12,rx:6,fill:'none',stroke:K.DOT,'stroke-width':1.5,'vector-effect':'non-scaling-stroke'},sg);
  var ch=K.chip(svg,210,384,'');
  return function(t){var res=t>2.2,code='#120';C.forEach(function(c,i){showCell(K,c,res&&t>2.2+i*.3?code[i]:'',res&&t<2.2+i*.3+.4)});
    ch.set(t<.4?'':t<2.2?T('측정 중'):T('점자로 결과 읽기'))}});

/* 자동차 — 운전대 테두리의 핀이 깜박이며 경고 */
A('car',function(svg,K){K.bg(svg);
  var cx=210,cy=230,z=30;
  var g0=K.iso(K.E('g',{},svg),cx,cy,z-14),g1=K.iso(K.E('g',{},svg),cx,cy,z);
  [g0,g1].forEach(function(g,i){K.E('circle',{cx:0,cy:0,r:128,fill:i?'#fff':K.FILL,stroke:K.INK,'stroke-width':1,'vector-effect':'non-scaling-stroke'},g);K.E('circle',{cx:0,cy:0,r:100,fill:i?'none':'none',stroke:K.INK,'stroke-width':1,'vector-effect':'non-scaling-stroke'},g)});
  K.E('circle',{cx:0,cy:0,r:30,fill:'#fff',stroke:K.INK,'stroke-width':1,'vector-effect':'non-scaling-stroke'},g1);
  [[30,0,100,0],[-30,0,-100,0],[0,30,0,100]].forEach(function(l){K.E('line',{x1:l[0],y1:l[1],x2:l[2],y2:l[3],stroke:K.INK,'stroke-width':1,'vector-effect':'non-scaling-stroke'},g1)});
  /* 잡는 곳 두 군데(왼·오른) 핀 띠 */
  var L=[],R=[];for(var a=0;a<9;a++){for(var rr=0;rr<2;rr++){var ang=(150+a*7)*Math.PI/180,rad=106+rr*12;L.push(K.E('circle',{cx:Math.cos(ang)*rad,cy:Math.sin(ang)*rad,r:1.2,fill:K.OFF},g1));
    ang=(-30-a*7+60)*Math.PI/180;R.push(K.E('circle',{cx:Math.cos(ang)*rad,cy:Math.sin(ang)*rad,r:1.2,fill:K.OFF},g1))}}
  var ch=K.chip(svg,210,384,'');
  function put(arr,v){arr.forEach(function(e){e.setAttribute('fill',v===2?K.DOT:v?K.INK:K.OFF);e.setAttribute('r',v?2.2:1.2)})}
  return function(t){var warn=t>1.4&&t<7.8,blink=warn&&Math.floor((t-1.4)/.3)%2===0;put(L,warn?(blink?2:1):0);put(R,warn?(blink?2:1):0);ch.set(t<.4?'':warn?T('차선 이탈 경고'):T('주행 중'))}});

/* 미디어 — 넓은 촉각 화면 · 물결 무늬가 흐름 */
A('media',function(svg,K){K.bg(svg);
  var top=K.slab(svg,210,232,-140,-96,280,192,18,12,12,'#fff');
  var P=K.pins(top,-124,-80,32,20,8,1,1.9);
  var ch=K.chip(svg,210,384,'');
  return function(t){var ph=t*1.6;P.forEach(function(e,i){var c=i%32,r=(i/32)|0,y=9.5+Math.sin(c/32*Math.PI*2*1.2+ph)*5.5,y2=9.5+Math.sin(c/32*Math.PI*2*1.2+ph+2.4)*4;var on=t>.5&&(Math.abs(r-y)<.6||Math.abs(r-y2)<.6);P.put(e,on?(Math.abs(r-y)<.6&&c===Math.floor((t*6)%32)?2:1):0)});ch.set(t<.3?'':T('그래픽 디스플레이'))}});

/* 교육 — 수학 그래프가 한 핀씩 */
A('edu',function(svg,K){K.bg(svg);
  var top=K.slab(svg,210,232,-130,-88,260,176,18,12,12,'#fff');
  var P=K.pins(top,-109,-69,30,20,7.4,1.1,1.9),axis=[],curve=[],c,r;
  for(c=1;c<29;c++)axis.push(P.at(c,13));for(r=1;r<19;r++)axis.push(P.at(15,r));
  var prev=null;for(c=3;c<=27;c++){var x=(c-15)/2.6,y=x*x-2,q=Math.round(13-y*2.2);if(q>=0&&q<20){curve.push(P.at(c,q));if(prev!==null&&prev!==q){var st=q>prev?1:-1;for(var k=prev+st;k!==q;k+=st)if(k>=0&&k<20)curve.push(P.at(c,k))}prev=q}}
  var ch=K.chip(svg,210,384,'y = x² − 2');
  return function(t){var a=cl((t-.5)/1.2),b=cl((t-1.9)/3);
    P.forEach(function(e){P.put(e,0)});
    axis.forEach(function(e,k){if(k<a*axis.length)P.put(e,1)});
    curve.forEach(function(e,k){var on=k<b*curve.length;if(on)P.put(e,k>b*curve.length-4&&b<1?2:1)});
    ch.setAttribute('opacity',t>.3?1:0)}});

IsoIll.run();
})();
