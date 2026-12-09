/* 닷 모듈 2.0 활용 사례 6장면 — assets/iso-ill.js 공용 부품(닷 셀 · Tactile Worlds 와 같은 화풍).
   공통 줄거리: 무인 단말기 앞판에 닷 모듈(8점 점자 칸 줄)이 있고, 화면의 정보가 점자로 한 칸씩 올라온다. 강조는 주황 하나.
   점자는 실제 점형(수표 ⠼ + a–j 숫자). 8점 칸의 7 · 8번 점은 쓰지 않으면 내려 둔다. */
(function(){
if(!window.IsoIll)return;
var A=IsoIll.add;
/* 점 번호 1–8 → [열,행] (1·2·3·7 왼쪽 열, 4·5·6·8 오른쪽 열) */
var BR={'#':[3,4,5,6],'1':[1],'2':[1,2],'3':[1,4],'4':[1,4,5],'5':[1,5],'6':[1,2,4],'7':[1,2,4,5],'8':[1,2,5],'9':[2,4],'0':[2,4,5]};
function pos(n){return n===7?[0,3]:n===8?[1,3]:[n>3?1:0,(n-1)%3]}
/* 8점 칸 n개 줄 · 칸 간격 cw · 점 간격 d */
function cells8(K,g,ox,oy,n,cw,d){var out=[];for(var i=0;i<n;i++){var c=[];for(var col=0;col<2;col++)for(var row=0;row<4;row++){var e=K.E('circle',{cx:ox+i*cw+col*d,cy:oy+row*d,r:1,fill:K.OFF},g);e._k=col+','+row;c.push(e)}out.push(c)}return out}
function show(K,cell,ch,hot){var on={};(BR[ch]||[]).forEach(function(n){var p=pos(n);on[p[0]+','+p[1]]=1});cell.forEach(function(e){var v=on[e._k];e.setAttribute('fill',v?(hot?K.DOT:K.INK):K.OFF);e.setAttribute('r',v?1.9:1)})}
/* 단말기 앞판(눕힌 판) + 화면 + 아래쪽 닷 모듈 띠. 반환: 판 g · 칸 줄 · 화면 g */
function kiosk(svg,K,o){K.bg(svg);
  var top=K.slab(svg,210,o.cy||224,-o.w/2,-o.h/2,o.w,o.h,16,12,18,'#fff');
  var sx=-o.w/2+16,sy=-o.h/2+16,sw=o.w-32,sh=o.sh;
  var scr=K.rr(top,sx,sy,sw,sh,8,{stroke:K.SOFT});
  /* 닷 모듈 띠 — 위아래 버튼 둘 + 칸 줄 */
  var my=sy+sh+14,mw=o.n*16+20;K.rr(top,-mw/2,my,mw,30,6,{});
  var C=cells8(K,top,-mw/2+12,my+7,o.n,16,5);
  return {top:top,C:C,sx:sx,sy:sy,sw:sw,sh:sh,my:my}}
function play(K,k,code,t,t0,step){var n=Math.floor((t-t0)/step);k.C.forEach(function(c,i){if(n>=0&&i<=n&&i<code.length)show(K,c,code[i],i===n);else show(K,c,'')});return Math.min(code.length,Math.max(0,n+1))}

/* 인증서 자동발급기 — 종이가 나오고, 발급 매수가 점자로 */
A('cert',function(svg,K){var k=kiosk(svg,K,{w:220,h:190,sh:84,n:5});
  K.rr(k.top,k.sx+14,k.sy+14,k.sw-28,12,4,{stroke:K.SOFT});K.rr(k.top,k.sx+14,k.sy+34,(k.sw-28)*.6,12,4,{stroke:K.SOFT});
  var slot=K.rr(k.top,-40,k.my+44,80,8,4,{}),paper=K.rr(k.top,-30,k.my+48,60,0,2,{fill:'#fff'});
  var ch=K.chip(svg,210,384,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.4)/1.2));paper.setAttribute('height',p*34);
    var n=play(K,k,'#2',t,1.8,.5);ch.set(t<.4?'':t<1.8?'발급 중':'발급 2장')}});

/* 은행 ATM — 카드를 넣고, 잔액 숫자가 한 칸씩 */
A('atm',function(svg,K){var k=kiosk(svg,K,{w:230,h:200,sh:70,n:7});
  for(var r=0;r<3;r++)for(var c=0;c<3;c++)K.rr(k.top,k.sx+k.sw-74+c*22,k.sy+6+r*20,16,14,3,{stroke:K.SOFT});
  K.rr(k.top,k.sx+10,k.sy+12,k.sw-100,10,3,{stroke:K.SOFT});K.rr(k.top,k.sx+10,k.sy+30,(k.sw-100)*.7,10,3,{stroke:K.SOFT});
  var card=K.rr(k.top,58,k.my+44,40,26,4,{fill:'#fff'});
  var ch=K.chip(svg,210,384,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.3)/.8));card.setAttribute('y',k.my+44+(1-p)*30);card.setAttribute('opacity',p>0?1:0);
    var n=play(K,k,'#50000',t,1.4,.42);ch.set(t<.3?'':t<1.4?'카드 읽는 중':'잔액 '+('50000'.slice(0,Math.max(0,n-1))||'·'))}});

/* 주문 키오스크 — 메뉴를 고르면 주문 번호가 점자로 */
A('order',function(svg,K){var k=kiosk(svg,K,{w:210,h:220,sh:110,n:4});
  var tiles=[];for(var r=0;r<2;r++)for(var c=0;c<3;c++)tiles.push(K.rr(k.top,k.sx+10+c*((k.sw-20)/3),k.sy+10+r*48,(k.sw-20)/3-8,40,6,{stroke:K.SOFT}));
  var ch=K.chip(svg,210,384,'');
  return function(t){var pick=Math.floor(Math.max(0,t-.3)/.5);tiles.forEach(function(e,i){var on=t>.3&&t<1.8&&i===Math.min(pick,5)%6;e.setAttribute('stroke',on?K.DOT:K.SOFT);e.setAttribute('stroke-width',on?1.6:1)});
    play(K,k,'#127',t,1.9,.5);ch.set(t<.3?'':t<1.9?'메뉴 고르기':'주문 번호 127')}});

/* 티켓 발권기 — 표가 나오고 좌석 번호가 점자로 */
A('ticket',function(svg,K){var k=kiosk(svg,K,{w:200,h:200,sh:80,n:3});
  for(var r=0;r<3;r++)for(var c=0;c<6;c++)K.rr(k.top,k.sx+10+c*((k.sw-20)/6),k.sy+12+r*20,(k.sw-20)/6-6,14,3,{stroke:K.SOFT});
  var tk=K.rr(k.top,-70,k.my+44,0,22,4,{fill:'#fff'});
  var ch=K.chip(svg,210,384,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.4)/1));tk.setAttribute('width',p*56);
    play(K,k,'#12',t,1.6,.5);ch.set(t<.4?'':t<1.6?'발권 중':'좌석 12')}});

/* 디지털 사이니지 — 큰 화면의 층 안내가 점자로 */
A('signage',function(svg,K){var k=kiosk(svg,K,{w:170,h:250,sh:150,n:2,cy:216});
  var rows=[];for(var r=0;r<5;r++)rows.push(K.rr(k.top,k.sx+12,k.sy+14+r*26,k.sw-24,16,4,{stroke:K.SOFT}));
  var ch=K.chip(svg,210,384,'');
  return function(t){var hi=Math.floor(Math.max(0,t-.3)/.35)%5;rows.forEach(function(e,i){var on=t>.3&&t<1.9&&i===hi;e.setAttribute('stroke',on?K.DOT:K.SOFT)});
    play(K,k,'#3',t,1.9,.5);ch.set(t<.3?'':t<1.9?'층별 안내':'3층')}});

/* 안내 키오스크 — 지도에서 길을 찾고 출구 번호가 점자로 */
A('guide',function(svg,K){var k=kiosk(svg,K,{w:230,h:210,sh:100,n:2});
  var g=k.top,x0=k.sx+16,y0=k.sy+14;
  [[0,30,80,30],[80,30,80,70],[80,70,170,70],[40,0,40,30],[130,70,130,90]].forEach(function(l){K.E('line',{x1:x0+l[0],y1:y0+l[1],x2:x0+l[2],y2:y0+l[3],stroke:K.SOFT,'stroke-width':1,'vector-effect':'non-scaling-stroke'},g)});
  var dot=K.E('circle',{cx:x0,cy:y0+30,r:5,fill:'none',stroke:K.DOT,'stroke-width':1.5,'vector-effect':'non-scaling-stroke'},g);
  var path=[[0,30],[80,30],[80,70],[170,70]];
  var ch=K.chip(svg,210,384,'');
  return function(t){var p=Math.max(0,Math.min(1,(t-.3)/1.5))*3,i=Math.min(2,Math.floor(p)),f=p-i,a=path[i],b=path[i+1];
    dot.setAttribute('cx',x0+a[0]+(b[0]-a[0])*f);dot.setAttribute('cy',y0+a[1]+(b[1]-a[1])*f);
    play(K,k,'#2',t,1.9,.5);ch.set(t<.3?'':t<1.9?'길 찾는 중':'2번 출구')}});

IsoIll.run();
})();
