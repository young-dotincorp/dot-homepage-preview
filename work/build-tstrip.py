# work/build-tstrip.py — 홈(index.html) 인라인 코드의 그림 정의를 읽어 assets/tstrip.js 를 만든다(12/16)
#   그림(교과서 3 + 도형 12)은 홈과 한 벌 — 홈 그림을 고치면 이것을 다시 돌린다. 홈 8섹션 적용 뒤에는 이 파일이 원본
#   python3 work/build-tstrip.py
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
src = open(ROOT + 'index.html', encoding='utf-8').read()
def block(start, end):
    i = src.index(start); j = src.index(end, i) + len(end); return src[i:j]
samples = block('this.samples = {', '\n};').replace('this.samples =', 'var S =', 1)
lib = re.sub(r"k: T\('[^']*'\), ", '', block('this.lib = [', '\n];')).replace('this.lib =', 'var LIB =', 1)
art = block('this.cmpArt = {', '\n};').replace('this.cmpArt =', 'var ART =', 1)
HEAD = r"""/* 교과서 그림 → 60×40 핀 띠(.tstrip) — 숫자 띠 첫 칸(12/16, 홈 인라인 코드를 독립 모듈로 · work/build-tstrip.py 가 만듦)
   - 작은 교과서 그림 타일 3줄이 천천히 흐르고, 주황 선이 지나간 타일부터 60×40 핀 화면으로 바뀝니다(5.2초마다)
   - 화면에 보일 때만 그림(IntersectionObserver) · 탭이 숨으면 멈춤 · 동작 줄이기면 반쯤 바뀐 한 장만
   - 그림 안 글자는 window.DOT_UI 사전으로 영어(content/<말>/ui.json, 홈과 같은 열쇠)
   - 쓰는 곳: <canvas class="tstrip" aria-hidden="true"> (장식 그림 — 같은 뜻을 옆 글이 말함) */
(function(){
  var cvs=document.querySelectorAll('canvas.tstrip');if(!cvs.length)return;
  function T(s){var d=window.DOT_UI;return d&&d[s]||s}
  var reduce=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
  var work=document.createElement('canvas');work.width=60;work.height=40;var wctx=work.getContext('2d',{willReadFrequently:true});
"""
TAIL = r"""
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
"""
open(ROOT + 'assets/tstrip.js', 'w', encoding='utf-8').write(HEAD + samples + '\n' + lib + '\n' + art + TAIL)
print('assets/tstrip.js')
