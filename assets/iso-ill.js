/* 아이소메트릭 선화 타일 공용 부품 (12/08) — tactileworlds.html 세 장면에서 뽑아 낸 공통 부분.
   쓰는 법: <div class="ill" data-ill="이름"></div> 를 두고, 이 파일 다음에
   IsoIll.add('이름', function(svg, K){ …그리기…; return function(t){ …t초 장면… } }); IsoIll.run();
   K = 그리기 도구(E·iso·rr·slab·post·bg·chip·pins·INK·SOFT·DOT·FILL·OFF).
   평면 좌표로 그리고 iso() 로 눕힌다. 선은 잉크 1px, 배경은 점선 판, 강조는 닷 주황 하나.
   화면에 보일 때만 움직이고(8초 반복), 움직임 줄이기면 끝 장면에서 멈춘다. */
(function(){
var NS='http://www.w3.org/2000/svg',reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var INK='#2a2a2c',SOFT='#b9b7b2',DOT='#f15b2b',FILL='#f4f3f0',OFF='#d6d3cd';
function E(t,a,p){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
function iso(g,cx,cy,z){g.setAttribute('transform','translate('+cx+' '+(cy-(z||0))+') matrix(0.866 0.5 -0.866 0.5 0 0)');return g}
function rr(p,x,y,w,h,r,a){var o={x:x,y:y,width:w,height:h,rx:r,fill:'none',stroke:INK,'stroke-width':1,'vector-effect':'non-scaling-stroke'};for(var k in a)o[k]=a[k];return E('rect',o,p)}
function sx(cx,x,y){return cx+(x-y)*.866}function sy(cy,x,y,z){return cy+(x+y)*.5-z}
/* 판 두께: 아래 판 + 실루엣 세로선(왼·앞·오른) + 위 판 */
var SID=0;
function slab(svg,cx,cy,x,y,w,h,r,z,th,topFill,botFill){
  var k=1.2247*r,e=E('g',{},svg),L=[[sx(cx,x+r,y+h-r)-k,sy(cy,x+r,y+h-r,0)],[sx(cx,x+w-r,y+h-r),sy(cy,x+w-r,y+h-r,0)+.7071*r],[sx(cx,x+w-r,y+r)+k,sy(cy,x+w-r,y+r,0)]];
  /* 옆면을 채워 속이 비쳐 보이지 않게(12/09): 앞 두 면 모두 흰 면(그림자처럼 보여 12/09 뺌), 아래 테두리는 앞쪽 반만 */
  var b=function(q){return q[0]+' '+(q[1]-z+th)},t=function(q){return q[0]+' '+(q[1]-z)};
  var gb=iso(E('g',{},svg),cx,cy,z-th);rr(gb,x,y,w,h,r,{fill:botFill||FILL,stroke:'none'});
  E('path',{d:'M'+b(L[0])+' L'+b(L[1])+' L'+t(L[1])+' L'+t(L[0])+'Z',fill:'#fff'},e);
  E('path',{d:'M'+b(L[1])+' L'+b(L[2])+' L'+t(L[2])+' L'+t(L[1])+'Z',fill:'#fff'},e);
  var id='slc'+(++SID),cp=E('clipPath',{id:id},svg);E('path',{d:'M'+(L[0][0]-2)+' '+(L[0][1]-z+th-1)+' L'+b(L[1])+' L'+(L[2][0]+2)+' '+(L[2][1]-z+th-1)+' V2000 H-2000Z'},cp);
  var go=iso(E('g',{},E('g',{'clip-path':'url(#'+id+')'},svg)),cx,cy,z-th);rr(go,x,y,w,h,r,{fill:'none'});
  L.forEach(function(q){E('line',{x1:q[0],y1:q[1]-z+th,x2:q[0],y2:q[1]-z,stroke:INK,'stroke-width':1},e)});
  var gt=iso(E('g',{},svg),cx,cy,z);rr(gt,x,y,w,h,r,{fill:topFill});return gt}
function post(svg,cx,cy,x,y,z0,z1){E('line',{x1:sx(cx,x,y),y1:sy(cy,x,y,z0),x2:sx(cx,x,y),y2:sy(cy,x,y,z1),stroke:INK,'stroke-width':1},svg)}
function bg(svg){var g=iso(E('g',{},svg),210,40,0);
  [[-180,-40,170,120],[120,-170,190,110],[-210,190,150,110],[250,160,170,120],[60,330,180,100]].forEach(function(b){rr(g,b[0],b[1],b[2],b[3],22,{stroke:SOFT,'stroke-dasharray':'5 5'})})}
var MC=document.createElement('canvas').getContext('2d');function tw(s){MC.font='13px "JetBrains Mono", Pretendard, monospace';return MC.measureText(s).width+s.length*0.26}
/* 이름표 — 그림이 작아져도 글자는 화면에서 13px 아래로 내려가지 않게 fit() 이 그만큼 키운다 */
function chip(svg,x,y,txt){var g=E('g',{class:'i-chip',transform:'translate('+x+' '+y+')'},svg);var r=E('rect',{x:0,y:0,height:26,rx:6,fill:'#fff',stroke:INK,'stroke-width':1},g);var t=E('text',{x:0,y:18,'text-anchor':'middle','font-size':13,'font-family':'JetBrains Mono, Pretendard, monospace','letter-spacing':'.02em',fill:INK},g);var cur=null;g.set=function(s){if(s===cur)return;cur=s;t.textContent=s;g.setAttribute('opacity',s?1:0);var w=Math.max(44,Math.ceil(tw(s.replace('|',''))+22));r.setAttribute('width',w);r.setAttribute('x',-w/2)};function fit(){var m=svg.getScreenCTM(),k=m&&m.a>0?Math.min(1.6,Math.max(1,1/m.a)):1;g.setAttribute('transform','translate('+x+' '+(y+13)+') scale('+k.toFixed(3)+') translate(0 -13)')}fit();if('ResizeObserver' in window)new ResizeObserver(fit).observe(svg);g.set(txt||'');if(document.fonts)document.fonts.ready.then(function(){var s=cur;cur=null;g.set(s)});return g}
/* 핀 격자: 판(평면 좌표 g) 위에 cols×rows 핀. 반환 배열의 .set(i, 0|1|2) — 0 내림 · 1 올림 · 2 올림(주황) */
function pins(g,ox,oy,cols,rows,s,r0,r1){var a=[],c,r;r0=r0||1.1;r1=r1||2;for(r=0;r<rows;r++)for(c=0;c<cols;c++)a.push(E('circle',{cx:ox+c*s,cy:oy+r*s,r:r0,fill:OFF},g));
  a.cols=cols;a.rows=rows;a.at=function(c,r){return a[r*cols+c]};
  a.put=function(e,v){e.setAttribute('fill',v===2?DOT:v?INK:OFF);e.setAttribute('r',v?r1:r0)};return a}
var K={E:E,iso:iso,rr:rr,slab:slab,post:post,bg:bg,chip:chip,pins:pins,sx:sx,sy:sy,INK:INK,SOFT:SOFT,DOT:DOT,FILL:FILL,OFF:OFF};
var SC={};
function run(){[].slice.call(document.querySelectorAll('[data-ill]')).forEach(function(box){if(box.__ill||!SC[box.dataset.ill])return;box.__ill=1;
  var svg=E('svg',{viewBox:'0 0 420 420',role:'presentation','aria-hidden':'true'},box);var f=SC[box.dataset.ill](svg,K),D=8,t0=null,raf=0,vis=false;
  function tick(now){if(t0===null)t0=now;var t=((now-t0)/1000)%D;f(t);raf=requestAnimationFrame(tick)}
  if(reduce){f(D-.5);return}
  f(0);
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!vis){vis=true;t0=null;raf=requestAnimationFrame(tick)}else if(!e.isIntersecting&&vis){vis=false;cancelAnimationFrame(raf)}})},{threshold:.2}).observe(box);
  else f(D-.5)})}
window.IsoIll={add:function(n,f){SC[n]=f},run:run,K:K};
})();
