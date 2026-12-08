/* 닷 셀 첫 화면 배경 효과 (12/08) — 영상 위에 «핀 격자 + 빛 물결»을 얇게 겹친다(screen 섞기).
   가운데(셀 자리)는 비우고 바깥쪽에만: 촘촘한 점 격자 위로 주황→보라 빛 고리가 천천히 퍼지고,
   가끔 한 줄씩 핀이 오르는 «스캔 선»이 지나간다. 화면에 보일 때만 움직이고, 움직임 줄이기면 정지 한 장. */
(function(){
var c=document.querySelector('.dc-fx');if(!c)return;
var x=c.getContext('2d'),W=0,H=0,dpr=Math.min(2,window.devicePixelRatio||1),pts=[],raf=0,vis=false,t0=0;
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function size(){var r=c.getBoundingClientRect();W=r.width;H=r.height;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);
  var g=Math.max(16,Math.round(Math.min(W,H)/46));pts=[];var cx=W*0.5,cy=H*0.5;
  for(var y=g/2;y<H;y+=g)for(var X=g/2;X<W;X+=g){var dx=(X-cx)/(W*0.5),dy=(y-cy)/(H*0.5),d=Math.hypot(dx*1.15,dy);pts.push([X,y,d,Math.random()])}}
function col(k){/* 주황 → 분홍 → 보라 */var a=[240,138,99],b=[255,79,139],c2=[176,108,255];var A=k<.5?a:b,B=k<.5?b:c2,f=k<.5?k*2:(k-.5)*2;return [A[0]+(B[0]-A[0])*f|0,A[1]+(B[1]-A[1])*f|0,A[2]+(B[2]-A[2])*f|0]}
function draw(t){x.clearRect(0,0,W,H);
  var ring=((t*0.09)%1.6),scan=((t*0.12)%1.4)-0.2;
  for(var i=0;i<pts.length;i++){var p=pts[i],d=p[2];
    var hole=Math.max(0,Math.min(1,(d-0.34)/0.28));            /* 가운데 셀 자리는 비움 */
    if(hole<=0)continue;
    var base=0.07+0.05*Math.sin(t*0.8+p[3]*6.28);
    var w=Math.exp(-Math.pow((d-ring)/0.07,2));                  /* 퍼지는 빛 고리 */
    var s=Math.exp(-Math.pow((p[1]/H-scan)/0.015,2))*(p[3]>.55?1:0); /* 스캔 선에서 일부 핀이 오름 */
    var a=(base+w*0.75+s*0.6)*hole;if(a<0.02)continue;
    var k=Math.min(1,d/1.3),rgb=w+s>0.15?col(k):[220,225,235];
    x.fillStyle='rgba('+rgb[0]+','+rgb[1]+','+rgb[2]+','+a.toFixed(3)+')';
    var r=1+w*1.6+s*1.2;x.beginPath();x.arc(p[0],p[1],r,0,6.283);x.fill()}}
function tick(now){if(!t0)t0=now;draw((now-t0)/1000);raf=requestAnimationFrame(tick)}
size();window.addEventListener('resize',function(){size();if(reduce||!vis)draw(4)});
if(reduce){draw(4);return}
draw(0);
if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){vis=e.isIntersecting;cancelAnimationFrame(raf);if(vis)raf=requestAnimationFrame(tick)})},{threshold:.05}).observe(c);
/* 영상 멈춤 단추를 누르면 효과도 멈춘다 */
var hero=c.closest('section'),btn=hero&&hero.querySelector('.vctl');if(btn)btn.addEventListener('click',function(){setTimeout(function(){var v=hero.querySelector('video');if(v&&v.paused){cancelAnimationFrame(raf);vis=false}else if(!vis){vis=true;raf=requestAnimationFrame(tick)}},50)});
})();
