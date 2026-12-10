/* 네모닉 닷 장면 4개 — assets/iso-ill.js 공용 부품(닷 모듈 · 키오스크와 같은 화풍).
   공통 줄거리: 말하거나 입력한 정보가 점자 라벨로 나오고, 필요한 곳에 붙는다. 강조는 주황 하나.
   점자는 6점 실제 점형(수표 ⠼ + a–j 숫자). 라벨 띠는 테이프(흰 · 금속 회색) 위 점.
   counter: 휴대폰에 말하기 → 기기 옆 출구로 라벨 띠가 나오며 점이 한 칸씩
   pharmacy: 약병 띠 라벨에 복용 횟수(⠼⠃ = 2)가 올라옴
   wayfinding: 벽의 문 옆 표지판에 금속 테이프 라벨(⠼⠉ = 3)
   school: 서가 세 칸에 라벨이 차례로(⠼⠁ · ⠼⠃ · ⠼⠉) */
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
if(!window.IsoIll)return;
var A=IsoIll.add;
var BR={'#':[3,4,5,6],'1':[1],'2':[1,2],'3':[1,4],'4':[1,4,5],'5':[1,5]};
function pos(n){return [n>3?1:0,(n-1)%3]}
/* 6점 칸 n개 — 평면 g 위 ox,oy 부터, 칸 간격 cw · 점 간격 d */
function cells6(K,g,ox,oy,n,cw,d,r0){var out=[];for(var i=0;i<n;i++){var c=[];for(var col=0;col<2;col++)for(var row=0;row<3;row++){var e=K.E('circle',{cx:ox+i*cw+col*d,cy:oy+row*d,r:r0||.9,fill:K.OFF},g);e._k=col+','+row;c.push(e)}out.push(c)}return out}
function show(K,cell,ch,hot,r1){var on={};(BR[ch]||[]).forEach(function(n){var p=pos(n);on[p[0]+','+p[1]]=1});cell.forEach(function(e){var v=on[e._k];e.setAttribute('fill',v?(hot?K.DOT:K.INK):'none');e.setAttribute('r',v?(r1||1.8):0)})}
function play(K,C,code,t,t0,step,r1){var n=Math.floor((t-t0)/step);C.forEach(function(c,i){if(n>=0&&i<=n&&i<code.length)show(K,c,code[i],i===n,r1);else show(K,c,'',false,r1)});return n}
/* 세운 벽 면: 평면 좌표(u 오른쪽 아래로 · v 아래로) → 화면. 왼쪽 벽(x 축 방향) */
function wall(K,svg,cx,cy){return K.E('g',{transform:'translate('+cx+' '+cy+') matrix(0.866 0.5 0 1 0 0)'},svg)}
/* 바닥 판 + 그 가운데 선 벽(폭 W · 높이 H). 벽 밑변 = 바닥 평면의 y=25 선(판 가운데, x 5-W/2 … 5+W/2) */
function room(K,svg,W,H){K.slab(svg,210,260,-120,-40,250,130,14,0,10,'#fff');
  var x0=5-W/2,bx=K.sx(210,x0,25),by=K.sy(260,x0,25,0);  /* 벽을 판 가운데 줄에 세움(12/09) */var w=wall(K,svg,bx,by-H);K.rr(w,0,0,W,H,0,{fill:'#fff'});return w}

/* 약국 카운터 — 휴대폰에 말하면, 기기 출구로 라벨 띠가 나온다 */
A('counter',function(svg,K){K.bg(svg);
  /* 카운터 판 */
  K.slab(svg,210,236,-120,-100,240,200,18,0,14,'#fff');
  /* 휴대폰(앞 왼쪽) */
  var ph=K.slab(svg,210,236,-100,6,50,86,8,6,5,'#fff');K.rr(ph,-94,14,38,62,4,{stroke:K.SOFT});
  var mic=K.E('circle',{cx:-75,cy:84,r:2.5,fill:K.INK},ph);
  /* 소리 물결: 휴대폰 위 화면 좌표 */
  var wx=K.sx(210,-75,50),wy=K.sy(236,-75,50,6)-26,waves=[];
  for(var i=0;i<3;i++)waves.push(K.E('path',{d:'M'+(wx-10-i*8)+' '+(wy-6-i*5)+' q'+(10+i*8)+' '+(-8-i*4)+' '+(20+i*16)+' 0',fill:'none',stroke:K.INK,'stroke-width':1,'stroke-linecap':'round',opacity:0},svg));
  /* 기기: 정육면체(옆 출구) */
  var dv=K.slab(svg,210,236,-30,-70,84,84,10,72,72,'#fff','#fff');
  K.E('circle',{cx:30,cy:-56,r:6,fill:'none',stroke:K.INK,'stroke-width':1,'vector-effect':'non-scaling-stroke'},dv);
  /* 라벨 띠: 기기 오른쪽 아래 출구에서 바닥을 따라 +x 로 */
  var fl=K.iso(K.E('g',{},svg),210,236,1);
  var L=58,tape=K.rr(fl,54,-16,0,20,3,{fill:'#fff'});
  var C=cells6(K,fl,64,-11,2,16,5);
  var ch=K.chip(svg,210,386,'');
  return function(t){
    waves.forEach(function(w,i){var a=t<1.4?Math.max(0,Math.sin((t*3-i*.6)))*.9:0;w.setAttribute('opacity',a.toFixed(2))});
    mic.setAttribute('fill',t<1.4?K.DOT:K.INK);
    var p=Math.max(0,Math.min(1,(t-1.9)/1.4));tape.setAttribute('width',Math.max(0,p*L));
    var n=play(K,C,p>=1?'#2':'',t,3.3,.45,2);
    ch.set(t<.2?'':t<1.4?T('하루 두 번'):t<3.3?T('점자로 바꾸는 중'):T('라벨 완성'))}});

/* 약병 — 띠 라벨에 복용 횟수가 올라온다(화면 좌표로 그린 세운 원기둥) */
A('pharmacy',function(svg,K){K.bg(svg);var root=svg;svg=K.E('g',{transform:'translate(210 186) scale(.82) translate(-210 -200)'},root);  /* 판 · 약병을 조금 작게 올려 아래 이름표와 띄움 */
  var E=K.E,cx=210,top=118,bot=300,rx=58,ry=22,S={fill:'none',stroke:K.INK,'stroke-width':1};
  function o(a,b){var r={};for(var k in a)r[k]=a[k];for(k in b)r[k]=b[k];return r}
  /* 바닥 그림자 판 */
  K.slab(svg,210,292,-110,-110,220,220,18,0,10,'#fff');
  /* 몸통 */
  E('path',o(S,{d:'M'+(cx-rx)+' '+top+' V'+bot+' A'+rx+' '+ry+' 0 0 0 '+(cx+rx)+' '+bot+' V'+top,fill:'#fff'}),svg);
  E('ellipse',o(S,{cx:cx,cy:top,rx:rx,ry:ry,fill:K.FILL}),svg);
  /* 뚜껑 */
  var ct=top-34,crx=44,cry=16;
  E('path',o(S,{d:'M'+(cx-crx)+' '+ct+' V'+(top-6)+' A'+crx+' '+cry+' 0 0 0 '+(cx+crx)+' '+(top-6)+' V'+ct,fill:'#fff'}),svg);
  E('ellipse',o(S,{cx:cx,cy:ct,rx:crx,ry:cry,fill:'#fff'}),svg);
  for(var i=1;i<6;i++){var x=cx-crx+i*crx*2/6;E('line',{x1:x,y1:ct+cry*Math.sqrt(1-Math.pow((x-cx)/crx,2)),x2:x,y2:top-6+cry*Math.sqrt(1-Math.pow((x-cx)/crx,2))-2,stroke:K.SOFT,'stroke-width':1},svg)}
  /* 띠 라벨(앞면에 감긴 흰 테이프) */
  var ly=196,lh=40,lw=96;
  var lab=E('path',o(S,{d:'M'+(cx-lw/2)+' '+(ly+ry*.55)+' q'+(lw/2)+' '+(ry*.45)+' '+lw+' 0 v'+lh+' q'+(-lw/2)+' '+(ry*.45)+' '+(-lw)+' 0 Z',fill:'#fff',opacity:0}),svg);
  var g=E('g',{},svg),C=cells6(K,g,cx-16,ly+ry*.55+12,2,24,8,1.1);
  /* 글자 줄(눈으로 읽는 처방 줄 — 회색) */
  E('line',{x1:cx-rx+14,y1:262,x2:cx+rx-30,y2:262+8,stroke:K.SOFT,'stroke-width':1},svg);
  E('line',{x1:cx-rx+14,y1:276,x2:cx+rx-46,y2:276+7,stroke:K.SOFT,'stroke-width':1},svg);
  var ch=K.chip(root,210,386,'');
  return function(t){var a=Math.max(0,Math.min(1,(t-.6)/.6));lab.setAttribute('opacity',a);
    play(K,C,a>=1?'#2':'',t,1.4,.55,2.4);ch.set(t<.6?'':t<1.4?T('라벨 붙이기'):T('하루 2번'))}});

/* 길안내 — 벽의 문 옆 표지판에 금속 테이프 라벨 */
A('wayfinding',function(svg,K){K.bg(svg);
  var w=room(K,svg,210,160);
  /* 문(밑변에 닿게) */
  K.rr(w,22,40,70,120,0,{});K.E('circle',{cx:82,cy:104,r:2.5,fill:'none',stroke:K.INK,'stroke-width':1},w);
  /* 표지판 + 금속 테이프 */
  K.rr(w,118,52,70,64,6,{});K.rr(w,128,62,50,16,3,{stroke:K.SOFT});
  var tape=K.rr(w,126,88,0,18,3,{fill:K.FILL});
  var C=cells6(K,w,138,92,2,16,5,1);
  var ch=K.chip(svg,210,386,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.5)/.8));tape.setAttribute('width',p*54);
    play(K,C,p>=1?'#3':'',t,1.5,.55,1.9);ch.set(t<.5?'':t<1.5?T('금속 테이프'):T('강의실 3'))}});

/* 학교 · 교육기관 — 서가 세 칸에 라벨이 차례로 */
A('school',function(svg,K){K.bg(svg);
  var w=room(K,svg,200,168),E=K.E;
  var rows=[],codes=['#1','#2','#3'];
  for(var r=0;r<3;r++){var y=10+r*52;K.rr(w,10,y,180,46,3,{stroke:K.SOFT});
    /* 책 — 칸 바닥에 서고, 라벨 자리(오른쪽 56)는 비운다 */
    var bx=18;[9,7,11,8,10,7,9,11].forEach(function(bw,i){var bh=24+((i*7+r*5)%12);K.rr(w,bx,y+42-bh,bw,bh,1,{});bx+=bw+3});
    var tp=K.rr(w,128,y+14,0,18,2,{fill:'#fff'});var C=cells6(K,w,138,y+18,2,15,5,1);rows.push({tp:tp,C:C})}
  var ch=K.chip(svg,210,386,'');
  return function(t){var k=-1;rows.forEach(function(o,i){var t0=.5+i*1.5,p=Math.max(0,Math.min(1,(t-t0)/.5));o.tp.setAttribute('width',p*50);
      var n=play(K,o.C,p>=1?codes[i]:'',t,t0+.5,.4,1.8);if(p>0)k=i});
    ch.set(k<0?'':T('서가 {n}',{n:k+1}))}});

IsoIll.run();
})();
