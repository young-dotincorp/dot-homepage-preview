/* 교과서 그림 → 60×40 핀 띠(.tstrip) — 숫자 띠 첫 칸(12/16, 홈 인라인 코드를 독립 모듈로 · work/build-tstrip.py 가 만듦)
   - 작은 교과서 그림 타일 3줄이 천천히 흐르고, 주황 선이 지나간 타일부터 60×40 핀 화면으로 바뀝니다(5.2초마다)
   - 화면에 보일 때만 그림(IntersectionObserver) · 탭이 숨으면 멈춤 · 동작 줄이기면 반쯤 바뀐 한 장만
   - 그림 안 글자는 window.DOT_UI 사전으로 영어(content/<말>/ui.json, 홈과 같은 열쇠)
   - 쓰는 곳: <canvas class="tstrip" aria-hidden="true"> (장식 그림 — 같은 뜻을 옆 글이 말함) */
(function(){
  var cvs=document.querySelectorAll('canvas.tstrip');if(!cvs.length)return;
  function T(s){var d=window.DOT_UI;return d&&d[s]||s}
  var reduce=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
  var work=document.createElement('canvas');work.width=60;work.height=40;var wctx=work.getContext('2d',{willReadFrequently:true});
var S = {
  sine: function (c, W, H) { c.strokeStyle = '#000'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(4, H / 2); c.lineTo(W - 3, H / 2); c.moveTo(6, 3); c.lineTo(6, H - 3); c.stroke(); c.beginPath(); for (var x = 6; x <= W - 4; x += 0.5) { var y = H / 2 - Math.sin((x - 6) / (W - 10) * Math.PI * 2) * (H * 0.36); if (x === 6) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); },
  shapes: function (c) { c.strokeStyle = '#000'; c.lineWidth = 1.3; c.beginPath(); c.arc(14, 20, 10, 0, Math.PI * 2); c.stroke(); c.strokeRect(29, 10, 13, 20); c.beginPath(); c.moveTo(51, 9); c.lineTo(58, 31); c.lineTo(44, 31); c.closePath(); c.stroke(); },
  bars: function (c, W, H) { c.strokeStyle = '#000'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(4, H - 4); c.lineTo(W - 3, H - 4); c.moveTo(4, 3); c.lineTo(4, H - 4); c.stroke(); [12, 22, 17, 30, 26].forEach(function (h, i) { c.strokeRect(9 + i * 10, H - 4 - h, 6, h); }); }
};
var LIB = [
  { d: S.sine },
  { d: function (c, W, H) { c.strokeStyle = '#000'; c.lineWidth = 1.4; c.beginPath(); c.arc(W / 2, H / 2, 15, 0, Math.PI * 2); c.stroke(); } },
  { d: S.bars },
  { d: function (c) { c.strokeStyle = '#000'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(30, 5); c.lineTo(52, 35); c.lineTo(8, 35); c.closePath(); c.stroke(); } },
  { d: function (c, W, H) { c.strokeStyle = '#000'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(4, H - 6); c.lineTo(W - 4, H - 6); c.moveTo(W / 2, 3); c.lineTo(W / 2, H - 3); c.stroke(); c.beginPath(); for (var x = 6; x < W - 5; x += 0.5) { var y = H - 6 - ((x - W / 2) * (x - W / 2)) / 28; if (y < 3) continue; c.lineTo(x, y); } c.stroke(); } },
  { d: function (c) { c.strokeStyle = '#000'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(30, 34); c.bezierCurveTo(4, 18, 14, 2, 30, 13); c.bezierCurveTo(46, 2, 56, 18, 30, 34); c.stroke(); } },
  { d: function (c) { c.strokeStyle = '#000'; c.lineWidth = 1.4; c.strokeRect(14, 7, 32, 26); } },
  { d: function (c) { c.strokeStyle = '#000'; c.lineWidth = 1.3; c.beginPath(); for (var i = 0; i < 11; i++) { var r = i % 2 ? 7 : 16, a = -Math.PI / 2 + i * Math.PI / 5; c.lineTo(30 + r * Math.cos(a), 21 + r * Math.sin(a)); } c.stroke(); } },
  { d: function (c, W, H) { c.strokeStyle = '#000'; c.lineWidth = 1; for (var x = 6; x < W; x += 8) { c.beginPath(); c.moveTo(x, 3); c.lineTo(x, H - 3); c.stroke(); } for (var y = 4; y < H; y += 8) { c.beginPath(); c.moveTo(3, y); c.lineTo(W - 3, y); c.stroke(); } } },
  { d: function (c) { c.strokeStyle = '#000'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(14, 18); c.lineTo(30, 5); c.lineTo(46, 18); c.stroke(); c.strokeRect(17, 18, 26, 17); c.strokeRect(27, 25, 6, 10); } },
  { d: function (c) { c.strokeStyle = '#000'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(8, 20); c.lineTo(50, 20); c.moveTo(40, 10); c.lineTo(51, 20); c.lineTo(40, 30); c.stroke(); } },
  { d: function (c) { c.strokeStyle = '#000'; c.lineWidth = 1.3; c.beginPath(); c.arc(30, 20, 15, 0, Math.PI * 2); c.moveTo(30, 20); c.lineTo(30, 5); c.moveTo(30, 20); c.lineTo(44, 26); c.moveTo(30, 20); c.lineTo(18, 30); c.stroke(); } }
];
var ART = {
  cell: function (c, W, H, full) { c.lineWidth = full ? 0.35 : 1.1; c.strokeStyle = '#111';
    if (full) { c.fillStyle = '#111'; c.font = '600 3.4px Inter, Pretendard, sans-serif'; c.fillText(T('식물 세포'), 3, 5.2); }
    c.beginPath(); c.ellipse(30, 22, 23, 12.5, 0, 0, Math.PI * 2); if (full) { c.fillStyle = '#f3f7ee'; c.fill(); } c.stroke();
    c.beginPath(); c.ellipse(30, 22, 20.5, 10.2, 0, 0, Math.PI * 2); c.setLineDash(full ? [1, .8] : []); c.stroke(); c.setLineDash([]);
    c.beginPath(); c.arc(36, 21, 5, 0, Math.PI * 2); c.fillStyle = full ? '#e0745a' : '#000'; c.fill(); if (!full) c.stroke();
    [[19, 18], [22, 27], [27, 15]].forEach(function (p) { c.beginPath(); c.ellipse(p[0], p[1], 2.6, 1.4, .4, 0, Math.PI * 2); if (full) { c.fillStyle = '#7fb069'; c.fill(); } c.stroke(); }); },
  graph: function (c, W, H, full) { c.lineWidth = full ? 0.3 : 1; c.strokeStyle = '#111';
    if (full) { c.fillStyle = '#111'; c.font = '600 3.2px Inter, Pretendard, sans-serif'; c.fillText('y = x² − 4', 3, 5); c.strokeStyle = '#d5d8da'; for (var g = 6; g < 60; g += 6) { c.beginPath(); c.moveTo(g, 2); c.lineTo(g, 38); c.stroke(); } c.strokeStyle = '#111'; }
    c.beginPath(); c.moveTo(3, 30); c.lineTo(57, 30); c.moveTo(30, 2); c.lineTo(30, 38); c.stroke();
    c.lineWidth = full ? 0.6 : 1.2; c.strokeStyle = full ? '#e0745a' : '#000'; c.beginPath();
    var on = false; for (var x = 8; x <= 52; x += 0.25) { var u = (x - 30) / 5, y = 30 - (u * u - 4) * 1.6; if (y < 2 || y > 38) { on = false; continue; } if (!on) { c.moveTo(x, y); on = true; } else c.lineTo(x, y); } c.stroke(); },
  house: function (c, W, H, full) { c.lineWidth = full ? 0.4 : 1.2; c.strokeStyle = '#111';
    if (full) { c.fillStyle = '#111'; c.font = '600 3.2px Inter, Pretendard, sans-serif'; c.fillText(T('넓이 = ½ × 밑변 × 높이'), 3, 5); }
    c.beginPath(); c.moveTo(10, 34); c.lineTo(50, 34); c.lineTo(34, 9); c.closePath(); if (full) { c.fillStyle = '#fdeee7'; c.fill(); } c.stroke();
    c.setLineDash(full ? [1, .8] : [1.5, 1.5]); c.beginPath(); c.moveTo(34, 9); c.lineTo(34, 34); c.stroke(); c.setLineDash([]);
    c.strokeRect(34, 31, 3, 3); }
};
  /* 그림 → 60×40 켜진 핀(검은 선을 핀으로) */
  function edges(draw){var C=60,R=40,i;wctx.setTransform(1,0,0,1,0,0);wctx.fillStyle='#fff';wctx.fillRect(0,0,C,R);draw(wctx,C,R);
    var d=wctx.getImageData(0,0,C,R).data,out=new Uint8Array(C*R);
    for(i=0;i<C*R;i++)out[i]=(d[i*4]*0.299+d[i*4+1]*0.587+d[i*4+2]*0.114)/255<0.55?1:0;return out}
  function pins(cv,on,bg){var c=cv.getContext('2d'),W=cv.width,H=cv.height,C=60,R=40,cw=W/C,ch=H/R,r=Math.min(cw,ch)*0.3;
    c.fillStyle=bg;c.fillRect(0,0,W,H);
    for(var y=0;y<R;y++)for(var x=0;x<C;x++){var cx=x*cw+cw/2,cy=y*ch+ch/2;c.beginPath();
      if(on[y*C+x]){c.arc(cx,cy,r,0,Math.PI*2);c.fillStyle='rgb(243,244,242)';}else{c.arc(cx,cy,r*0.5,0,Math.PI*2);c.fillStyle='#262b2e';}c.fill();}}
  var arts=[ART.cell,ART.graph,ART.house].map(function(f){return{o:function(c){f(c,60,40,true)},p:function(w,W,H){f(w,W,H,false)}}});
  LIB.forEach(function(it){arts.push({o:function(c){c.lineWidth=1.1;it.d(c,60,40)},p:function(w,W,H){it.d(w,W,H)}})});
  var tiles=arts.map(function(a){var o=document.createElement('canvas');o.width=180;o.height=120;var c=o.getContext('2d');c.fillStyle='#fff';c.fillRect(0,0,180,120);c.setTransform(3,0,0,3,0,0);a.o(c);
    var p=document.createElement('canvas');p.width=180;p.height=120;pins(p,edges(a.p),'#15191b');return{o:o,p:p}});
  function draw(cv,now,t0){var dpr=Math.min(2,window.devicePixelRatio||1),W=cv.clientWidth,H=cv.clientHeight;if(!W||!H)return;
    if(cv.width!==Math.round(W*dpr)){cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr)}
    var c=cv.getContext('2d');c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,W,H);
    var rows=3,gap=6,th=(H-gap*(rows-1))/rows,tw=th*1.5,cols=Math.ceil(W/(tw+gap))+2;
    var t=reduce?0.45:((now-t0)/5200)%1.25,scan=Math.min(t,1)*W,drift=reduce?0:((now/1000)*6)%(tw+gap),n=tiles.length;
    for(var r=0;r<rows;r++)for(var k=-1;k<cols;k++){var x=k*(tw+gap)-drift+(r%2?(tw+gap)/2:0),y=r*(th+gap),Tl=tiles[((k+50)*3+r*7)%n];
      c.save();c.beginPath();c.roundRect?c.roundRect(x,y,tw,th,4):c.rect(x,y,tw,th);c.clip();
      if(x+tw<=scan)c.drawImage(Tl.p,x,y,tw,th);else if(x>=scan)c.drawImage(Tl.o,x,y,tw,th);
      else{c.drawImage(Tl.o,x,y,tw,th);c.beginPath();c.rect(x,y,scan-x,th);c.clip();c.drawImage(Tl.p,x,y,tw,th)}
      c.restore()}
    if(t<=1&&!reduce){c.fillStyle='#f15b2b';c.fillRect(scan-1,0,2,H);c.fillStyle='rgba(241,91,43,.25)';c.fillRect(scan-6,0,12,H)}}
  [].forEach.call(cvs,function(cv){
    var vis=false,raf=0,t0=0;
    function loop(now){if(!t0)t0=now;draw(cv,now,t0);raf=vis&&!document.hidden?requestAnimationFrame(loop):0}
    function go(){if(!raf)raf=requestAnimationFrame(loop)}
    if(reduce||!('IntersectionObserver' in window)){var one=function(){draw(cv,0,0)};requestAnimationFrame(one);window.addEventListener('resize',one);return}
    new IntersectionObserver(function(es){vis=es[0].isIntersecting;if(vis)go()}).observe(cv);
    document.addEventListener('visibilitychange',function(){if(!document.hidden&&vis)go()});
  });
})();
