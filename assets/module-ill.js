/* 닷 모듈 2.0 활용 사례 6장면 — assets/iso-ill.js 공용 부품(닷 셀 · Tactile Worlds 와 같은 화풍).
   공통 줄거리: 바닥에 선 무인 단말기 앞판에 닷 모듈(8점 점자 칸 줄)이 있고, 화면의 정보가 점자로 한 칸씩 올라온다. 강조는 주황 하나.
   점자는 실제 점형(수표 ⠼ + a–j 숫자). 8점 칸의 7 · 8번 점은 쓰지 않으면 내려 둔다. */
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
if(!window.IsoIll)return;
var A=IsoIll.add;
/* 점 번호 1–8 → [열,행] (1·2·3·7 왼쪽 열, 4·5·6·8 오른쪽 열) */
var BR={'#':[3,4,5,6],'1':[1],'2':[1,2],'3':[1,4],'4':[1,4,5],'5':[1,5],'6':[1,2,4],'7':[1,2,4,5],'8':[1,2,5],'9':[2,4],'0':[2,4,5]};
function pos(n){return n===7?[0,3]:n===8?[1,3]:[n>3?1:0,(n-1)%3]}
/* 8점 칸 n개 줄 · 칸 간격 cw · 점 간격 d */
function cells8(K,g,ox,oy,n,cw,d){var out=[];for(var i=0;i<n;i++){var c=[];for(var col=0;col<2;col++)for(var row=0;row<4;row++){var e=K.E('circle',{cx:ox+i*cw+col*d,cy:oy+row*d,r:1,fill:K.OFF},g);e._k=col+','+row;c.push(e)}out.push(c)}return out}
function show(K,cell,ch,hot){var on={};(BR[ch]||[]).forEach(function(n){var p=pos(n);on[p[0]+','+p[1]]=1});cell.forEach(function(e){var v=on[e._k];e.setAttribute('fill',v?(hot?K.DOT:K.INK):K.OFF);e.setAttribute('r',v?1.9:1)})}
/* 단말기 앞판(눕힌 판) + 화면 + 아래쪽 닷 모듈 띠. 반환: 판 g · 칸 줄 · 화면 g */
/* 단말기: 바닥 판 위에 «서 있는» 앞판(네모닉 닷 장면과 같은 화법 — 세운 면 + 바닥).
   앞판 좌표는 가운데가 0(가로 -w/2…w/2, 세로 -h/2…h/2, 아래로 +), 장면들은 이 좌표로 그린다.
   두께: 같은 판을 뒤로 10 밀어 회색으로 먼저 그림 → 위 · 오른쪽 옆면이 보인다. 크기는 화면에 맞게 줄임(s). */
function kiosk(svg,K,o){K.bg(svg);
  var w=o.w,h=o.h,s=Math.min(1,290/(h+.5*w)),cx=210,cy=178,y0=-20,fy=cy+.5*s*h-y0,d=12;
  K.slab(svg,210,fy,-s*w/2+y0-26,-36,s*w+44,62,14,0,10,'#fff');
  function face(dx,dy){return K.E('g',{transform:'translate('+(cx+dx)+' '+(cy+dy)+') matrix('+(.866*s)+' '+(.5*s)+' 0 '+s+' 0 0)'},svg)}
  K.rr(face(.866*d,-.5*d),-w/2,-h/2,w,h,10,{fill:K.FILL});
  var top=face(0,0);K.rr(top,-w/2,-h/2,w,h,10,{fill:'#fff'});
  var sx=-w/2+16,sy=-h/2+16,sw=w-32,sh=o.sh;
  K.rr(top,sx,sy,sw,sh,6,{stroke:K.SOFT});
  /* 닷 모듈 띠 — 칸 줄 */
  var my=sy+sh+14,mw=o.n*16+20;if(o.n)K.rr(top,-mw/2,my,mw,30,6,{});
  var C=cells8(K,top,-mw/2+12,my+7,o.n,16,5);
  return {top:top,C:C,sx:sx,sy:sy,sw:sw,sh:sh,my:my}}
IsoIll.kiosk=function(svg,K,o){return kiosk(svg,K,o)};   /* 다른 장면 파일(kiosk-ill.js)도 같은 단말기를 쓴다 */
function play(K,k,code,t,t0,step){var n=Math.floor((t-t0)/step);k.C.forEach(function(c,i){if(n>=0&&i<=n&&i<code.length)show(K,c,code[i],i===n);else show(K,c,'')});return Math.min(code.length,Math.max(0,n+1))}

/* 인증서 자동발급기 — 종이가 나오고, 발급 매수가 점자로 */
A('cert',function(svg,K){var k=kiosk(svg,K,{w:220,h:220,sh:84,n:5});
  K.rr(k.top,k.sx+14,k.sy+14,k.sw-28,12,4,{stroke:K.SOFT});K.rr(k.top,k.sx+14,k.sy+34,(k.sw-28)*.6,12,4,{stroke:K.SOFT});
  var slot=K.rr(k.top,-40,k.my+44,80,8,4,{}),paper=K.rr(k.top,-30,k.my+48,60,0,2,{fill:'#fff'});
  var ch=K.chip(svg,210,384,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.4)/1.2));paper.setAttribute('height',p*34);
    var n=play(K,k,'#2',t,1.8,.5);ch.set(t<.4?'':t<1.8?T('발급 중'):T('발급 2장'))}});

/* 은행 ATM — 카드를 넣고, 잔액 숫자가 한 칸씩 */
A('atm',function(svg,K){var k=kiosk(svg,K,{w:230,h:200,sh:70,n:7});
  for(var r=0;r<3;r++)for(var c=0;c<3;c++)K.rr(k.top,k.sx+k.sw-74+c*22,k.sy+6+r*20,16,14,3,{stroke:K.SOFT});
  K.rr(k.top,k.sx+10,k.sy+12,k.sw-100,10,3,{stroke:K.SOFT});K.rr(k.top,k.sx+10,k.sy+30,(k.sw-100)*.7,10,3,{stroke:K.SOFT});
  var card=K.rr(k.top,58,k.my+44,40,26,4,{fill:'#fff'});
  var ch=K.chip(svg,210,384,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.3)/.8));card.setAttribute('y',k.my+44+(1-p)*30);card.setAttribute('opacity',p>0?1:0);
    var n=play(K,k,'#50000',t,1.4,.42);ch.set(t<.3?'':t<1.4?T('카드 읽는 중'):T('잔액 {n}',{n:'50000'.slice(0,Math.max(0,n-1))||'·'}))}});

/* 주문 키오스크 — 메뉴를 고르면 주문 번호가 점자로 */
A('order',function(svg,K){var k=kiosk(svg,K,{w:210,h:220,sh:110,n:4});
  var tiles=[];for(var r=0;r<2;r++)for(var c=0;c<3;c++)tiles.push(K.rr(k.top,k.sx+10+c*((k.sw-20)/3),k.sy+10+r*48,(k.sw-20)/3-8,40,6,{stroke:K.SOFT}));
  var ch=K.chip(svg,210,384,'');
  return function(t){var pick=Math.floor(Math.max(0,t-.3)/.5);tiles.forEach(function(e,i){var on=t>.3&&t<1.8&&i===Math.min(pick,5)%6;e.setAttribute('stroke',on?K.DOT:K.SOFT);e.setAttribute('stroke-width',on?1.6:1)});
    play(K,k,'#127',t,1.9,.5);ch.set(t<.3?'':t<1.9?T('메뉴 고르기'):T('주문 번호 127'))}});

/* 티켓 발권기 — 표가 나오고 좌석 번호가 점자로 */
A('ticket',function(svg,K){var k=kiosk(svg,K,{w:200,h:200,sh:80,n:3});
  for(var r=0;r<3;r++)for(var c=0;c<6;c++)K.rr(k.top,k.sx+10+c*((k.sw-20)/6),k.sy+12+r*20,(k.sw-20)/6-6,14,3,{stroke:K.SOFT});
  var tk=K.rr(k.top,-70,k.my+44,0,22,4,{fill:'#fff'});
  var ch=K.chip(svg,210,384,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.4)/1));tk.setAttribute('width',p*56);
    play(K,k,'#12',t,1.6,.5);ch.set(t<.4?'':t<1.6?T('발권 중'):T('좌석 12'))}});

/* 디지털 사이니지 — 큰 화면의 층 안내가 점자로 */
A('signage',function(svg,K){var k=kiosk(svg,K,{w:170,h:250,sh:150,n:2,cy:216});
  var rows=[];for(var r=0;r<5;r++)rows.push(K.rr(k.top,k.sx+12,k.sy+14+r*26,k.sw-24,16,4,{stroke:K.SOFT}));
  var ch=K.chip(svg,210,384,'');
  return function(t){var hi=Math.floor(Math.max(0,t-.3)/.35)%5;rows.forEach(function(e,i){var on=t>.3&&t<1.9&&i===hi;e.setAttribute('stroke',on?K.DOT:K.SOFT)});
    play(K,k,'#3',t,1.9,.5);ch.set(t<.3?'':t<1.9?T('층별 안내'):T('3층'))}});

/* 안내 키오스크 — 층 안내도에서 지금 위치 → 출구까지 길이 그려지고, 출구 번호가 점자로.
   안내도는 화면 안 여백 8 안쪽에만(방 5칸 · 복도 2줄). 길은 복도 가운데 선을 그대로 따라간다. */
A('guide',function(svg,K){var k=kiosk(svg,K,{w:230,h:210,sh:100,n:2});
  var g=k.top,x0=k.sx,y0=k.sy,W=k.sw,H=k.sh,pad=8,cy=y0+48,cx=x0+104;
  function ln(a,b,c,d,o){return K.E('line',Object.assign({x1:a,y1:b,x2:c,y2:d,stroke:K.SOFT,'stroke-width':1,'vector-effect':'non-scaling-stroke'},o||{}),g)}
  /* 방: 위 3칸 · 아래 2칸(복도 너비 14) */
  [[pad,pad,56,cy-7-y0-pad],[pad+62,pad,62,cy-7-y0-pad],[pad+130,pad,W-pad*2-130,cy-7-y0-pad],
   [pad,cy+7-y0,cx-7-x0-pad,H-pad-(cy+7-y0)],[cx+7-x0,cy+7-y0,W-pad-(cx+7-x0),H-pad-(cy+7-y0)]]
   .forEach(function(r){K.rr(g,x0+r[0],y0+r[1],r[2],r[3],4,{stroke:K.SOFT})});
  /* 출구 표시(아래 복도 끝) */
  var ex=K.rr(g,cx-8,y0+H-pad-2,16,4,2,{stroke:K.INK});
  /* 길: 지금 위치(왼쪽 복도) → 갈림길 → 아래 출구 */
  var P=[[x0+pad+10,cy],[cx,cy],[cx,y0+H-pad-4]],L=0,seg=[];for(var i=1;i<P.length;i++){var d=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);seg.push(d);L+=d}
  var route=K.E('polyline',{points:'',fill:'none',stroke:K.DOT,'stroke-width':2,'stroke-linecap':'round','stroke-linejoin':'round','vector-effect':'non-scaling-stroke'},g);
  K.E('circle',{cx:P[0][0],cy:P[0][1],r:3.5,fill:K.INK},g);
  var head=K.E('circle',{cx:P[0][0],cy:P[0][1],r:4.5,fill:'#fff',stroke:K.DOT,'stroke-width':1.5,'vector-effect':'non-scaling-stroke'},g);
  var ch=K.chip(svg,210,384,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.3)/1.5)),d=p*L,a=0,i=0;
    while(i<seg.length-1&&d>a+seg[i]){a+=seg[i];i++}var f=seg[i]?Math.min(1,(d-a)/seg[i]):0;
    /* 지나온 길만 그린다(점선 길이 계산은 눕힌 좌표에서 어긋나서 점을 직접 잇는다) */
    var hx=P[i][0]+(P[i+1][0]-P[i][0])*f,hy=P[i][1]+(P[i+1][1]-P[i][1])*f;
    route.setAttribute('points',P.slice(0,i+1).concat([[hx,hy]]).map(function(q){return q.join(',')}).join(' '));
    head.setAttribute('cx',hx);head.setAttribute('cy',hy);
    ex.setAttribute('stroke',p>=1?K.DOT:K.INK);
    play(K,k,'#2',t,1.9,.5);ch.set(t<.3?'':t<1.9?T('길 찾는 중'):T('2번 출구'))}});

IsoIll.run();
})();
