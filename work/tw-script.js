(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
/* 대화 판 — 장(.ask-row)이 화면 가운데에 오면 그 장의 장면을 다시 재생.
   그림은 택타일 이미지 뱅크 실제 핀 데이터(60×40 · 셀 300개, 셀마다 두 자리: 오른쪽 열 4핀 | 왼쪽 열 4핀).
   그래프는 Tactile Studio 처럼 y = x² − 2 를 핀 격자에 계산해 그림. 움직임 줄이기면 끝 장면만. */
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var PINS={
  cat1:"0000000000000000000000000000c08c080080c800000000000000000000000000000000000000000000000000cf342177f70e0000000000000000000000000000000000000000000000000f0000002010e3cc2e02000000000000000000804c26c600000000000080cb000000802c126295110000000000000000003e00803c00000000cc26113d0000003c00000000000000000000000000000ff01100000000f813006801000c000f0000000000000000000000000000703c8c000000e013ce1a0000000f000f0000000000000000000000000000001072a5ce4cde368015c300000f000f00000000000000000000000000000000000000004744454456444447440700000000000000000000000022002200220022002200220022002200220022002200220022000000",
  cat2:"000000000000cccccc8c0000000000000000000088cccccc0800000000000000000000f01f808c3973ce6e6666666666ce7e13898c10ff00000000000000000000f00ff01f73cecc6e66373367e6cccc7e13ff00ff00000000000000000000f00ff00f00000000000000000000000000ff00ff00000000000000000000f00ff00f0000ffffff0000f0ffff0e0000ff00ff00000000000000000000f00ff08f8888989901eeee3e9199888888ff00ff000000000000000000e0bf890011999999ff00737703f09f9999190190fb0f0000000000000000001171cf18737f3733fb0f00ff3b33777f13c87f110100000000000000000000ec370188882077f7ccccfc772780881833e70c0000000000000000000000333333133133222222222222323311332333030000000000",
  cat3:"0000000000000000000000000000000000cccc08000080cc0c00000000000000000000000000000000000000000000ff30e7ccec37f10f00000000000000000000c07e3367e68c000000000000ff80ec8ceccef00f000000000000000000001073e68c00ff000000888888ff0c31013113f80f00000000000000000000000000ff00ffc86e3713111173ffefeeee7e130000000000000000000000000000ff007313000000000000001111f10f000000000000000000000000000000ff000000000000000000808c00f00f000000000000000000000000000000ff00000000000000c86e37ff00f00f000000000000000000000000000000f70c00000000007277e60cff00f00f00000000000000000000000000000010332222222222222232033322320300000000000000",
  heart:"0000000000000080c8cccccccccc8880c8cccccccccc8800000000000000000000000080ec3791c8cccccc98313791c8cccccc9831e78c00000000000000000000fe03e83f11000010316766371100001031ef08f30e000000000000000000ff00ff0000000000000000000000000000f00ff00f000000000000000000ff08f38e00000000000000000000000080fe03f80f00000000000000000030e78c31e78c000000000000000080ec3781ec3700000000000000000000000031e78c31e78c0000000080ec3781ec370100000000000000000000000000000031e78c31e78c80ec3781ec37010000000000000000000000000000000000000031e78c313781ec370100000000000000000000000000000000000000000000003123223301000000000000000000000000"
};
function decode(h){var g=[],i,r;for(r=0;r<40;r++)g.push(new Array(60).fill(0));
  for(i=0;i<300;i++){var R=parseInt(h[i*2],16),L=parseInt(h[i*2+1],16),cx=i%30,cy=(i/30)|0;
    for(r=0;r<4;r++){if(L>>r&1)g[cy*4+r][cx*2]=1;if(R>>r&1)g[cy*4+r][cx*2+1]=1;}}return g}
function parabola(){var g=[],r,c;for(r=0;r<40;r++)g.push(new Array(60).fill(0));
  var ox=30,oy=26,sx=4.2,sy=4.2;           /* 원점 · 칸당 핀 수 */
  for(c=2;c<58;c++){g[oy][c]=1;g[oy+1][c]=1}  /* x 축 — 굵게 두 줄 */
  for(r=2;r<38;r++){g[r][ox]=1;g[r][ox+1]=1}  /* y 축 */
  for(c=ox-1;c>=1;c-=Math.round(sx)){if(oy+2<40)g[oy+2][c]=1}for(c=ox+2;c<59;c+=Math.round(sx)){if(oy+2<40)g[oy+2][c]=1}
  var prev=null;for(var px=4;px<=56;px+=.25){var x=(px-ox-.5)/sx,y=x*x-2,py=Math.round(oy-y*sy);
    if(py>=1&&py<39){var p=[Math.round(px),py];if(prev){var dy=p[1]-prev[1],s=dy>0?1:-1;for(var k=prev[1];k!==p[1];k+=s)if(k>=0&&k<40)g[k][prev[0]]=1}g[py][p[0]]=1;prev=p}else prev=null}
  return g}
var G={cat1:decode(PINS.cat1),cat2:decode(PINS.cat2),cat3:decode(PINS.cat3),heart:decode(PINS.heart),graph:parabola()};
var css=getComputedStyle(document.documentElement);
function pinCanvas(grid,big){var c=document.createElement('canvas'),p=big?8:4,d=Math.min(2,window.devicePixelRatio||1);
  c.width=60*p*d;c.height=40*p*d;c.__g=grid;c.__p=p*d;c.setAttribute('aria-hidden','true');drawPins(c,1);return c}
function drawPins(c,t){var x=c.getContext('2d'),p=c.__p,g=c.__g,rows=Math.round(40*t),r,k;
  x.clearRect(0,0,c.width,c.height);
  for(r=0;r<40;r++)for(k=0;k<60;k++){var on=g[r][k]&&r<rows;x.fillStyle=on?'#1d1d1f':'#e4e1db';x.beginPath();x.arc(k*p+p/2,r*p+p/2,on?p*.36:p*.2,0,6.2832);x.fill()}}
function raise(c,ms){if(reduce){drawPins(c,1);return}var t0=performance.now();drawPins(c,0);
  (function f(now){var t=Math.min(1,(now-t0)/ms);drawPins(c,t);if(t<1)c.__raf=requestAnimationFrame(f)})(t0)}

var IC={check:'{{s:circle-check}}',ext:'{{s:arrow-up-right}}',plus:'{{s:plus}}',up:'{{s:arrow-up}}'};
var S={
  find:{me:T('Tactile Worlds에서 고양이 그림 찾아줘'),tool:T('택타일 이미지 뱅크에서 찾음'),say:T('고양이 그림 3개를 찾았습니다. 모두 60×40 닷 패드에 바로 띄울 수 있습니다.'),
    card:function(){return card(T('택타일 이미지 뱅크'),T('3개'),[['cat1',T('고양이'),T('60×40 · 생물')],['cat2','Cat',T('60×40 · 생물')],['cat3','Cat',T('60×40 · 생물')]])}},
  read:{me:T('하트 그림 하나 열어서 손으로 어떻게 읽으면 되는지 알려줘'),tool:T('그림 열어 봄 · Heart'),say:T('하트 그림을 열었습니다. 이 순서로 짚어 보세요.'),
    card:function(){return big('heart','Heart','60×40',[['1',T('위쪽 두 개의 둥근 봉우리에서 바깥 선을 따라갑니다.')],['2',T('안쪽에 같은 모양의 선이 한 줄 더 있습니다.')],['3',T('두 선은 아래 뾰족한 끝에서 만납니다.')]])}},
  make:{me:T('y = x² − 2 그래프를 닷 패드에 그려줘'),tool:T('Tactile Studio 초안 만듦'),say:T('그래프를 그렸습니다. 좌표축은 굵게, 곡선은 한 줄로 표현했습니다.'),
    card:function(){return big('graph','y = x² − 2',T('60×40 · 수학'),null,T('내 Tactile Studio 초안'),T('저장됨'))}},
  send:{me:T('방금 그린 그래프를 내 닷 패드에 띄워줘'),tool:T('닷 패드 받기 화면으로 보냄'),say:T('닷 패드에 띄웠습니다. 손으로 읽어 보세요.'),
    card:function(){return big('graph','Dot Pad',T('60×40 · 연결됨'),null,T('핀 올리는 중'),'',true)}}
};
function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e}
function card(title,count,rows){var w=el('div','c-card');w.appendChild(el('div','c-card-hd','<b>'+title+'</b><span>'+count+'</span><em>'+T('열기')+' '+IC.ext+'</em>'));
  var rs=el('div','c-rows');rows.forEach(function(r){var row=el('div','c-row');row.appendChild(pinCanvas(G[r[0]]));row.appendChild(el('div','', '<b>'+r[1]+'</b><span>'+r[2]+'</span>'));rs.appendChild(row)});w.appendChild(rs);return w}
function big(key,title,sub,steps,footL,footR,bar){var w=el('div','c-card');w.appendChild(el('div','c-card-hd','<b>'+title+'</b><span>'+sub+'</span><em>'+T('열기')+' '+IC.ext+'</em>'));
  var b=el('div','c-big');b.appendChild(pinCanvas(G[key],true));
  if(steps){var ol=el('ol','c-steps');steps.forEach(function(s){ol.appendChild(el('li','','<i>'+s[0]+'</i><span>'+s[1]+'</span>'))});b.appendChild(ol)}
  if(bar){b.appendChild(el('div','c-bar','<i></i>'))}
  if(footL){b.appendChild(el('div','c-foot','<span>'+footL+'</span><b>'+(footR||'')+'</b>'))}
  w.appendChild(b);return w}
function shell(){var c=el('div','chat');
  c.innerHTML='<div class="c-hd"><span class="mk"><svg viewBox="35 13 117 53" aria-hidden="true"><path fill="#fff" d="M38.3,17.05V39.65H55.3V62.25H77.9V39.65H83.9L70.6,17.05ZM121.8,62.25l26.7-45.2h-75.8l13.3,22.6,13.3,22.5,10.2-17-4.3-7.3,1.3-1.3c5.1,8.7,10.2,17,15.3,25.7h0Z"/></svg></span><b>'+T('내 AI')+'</b><span>Tactile Worlds</span><span class="on">'+T('연결됨')+'</span></div><div class="c-body"></div><div class="c-in"><p>내 AI에게 말하기</p><div>'+IC.plus+'<span class="send">'+IC.up+'</span></div></div>';return c}

var timers=[];function later(fn,ms){timers.push(setTimeout(fn,ms))}
function stop(chat){timers.forEach(clearTimeout);timers=[];chat.querySelectorAll('canvas').forEach(function(c){cancelAnimationFrame(c.__raf)})}
function fill(chat,key,still){var s=S[key],body=chat.querySelector('.c-body'),inp=chat.querySelector('.c-in p');body.innerHTML='';
  var me=el('div','c-me',s.me),tool=el('div','c-tool',IC.check+'<span>'+s.tool+'</span>'),say=el('p','c-say',s.say),cd=s.card();
  [me,tool,say,cd].forEach(function(n){body.appendChild(n)});
  if(still){[me,tool,say,cd].forEach(function(n){n.classList.add('in')});cd.querySelectorAll('.c-row').forEach(function(r){r.classList.add('in')});
    var hi=cd.querySelector('.c-row,.c-steps li');if(hi)hi.classList.add('is-hi');var bi=cd.querySelector('.c-bar i');if(bi){bi.style.width='100%';cd.querySelector('.c-foot span').textContent=T('닷 패드에 표시됨')}
    inp.textContent=T('내 AI에게 말하기');inp.className='';return}
  /* 1 입력칸에 한 글자씩 */
  inp.textContent='';inp.className='typing';var i=0,txt=s.me;
  (function type(){inp.textContent=txt.slice(0,++i);if(i<txt.length)later(type,38);else later(send,420)})();
  function send(){inp.textContent=T('내 AI에게 말하기');inp.className='';me.classList.add('in');
    later(function(){tool.classList.add('in')},520);
    later(function(){say.classList.add('in')},1000);
    later(function(){cd.classList.add('in');var rows=cd.querySelectorAll('.c-row');
      if(rows.length){rows.forEach(function(r,k){later(function(){r.classList.add('in');raise(r.querySelector('canvas'),700)},k*170)});cycle(rows,900)}
      else{var cv=cd.querySelector('canvas');var bi=cd.querySelector('.c-bar i');
        if(bi){drawPins(cv,0);later(function(){bi.style.width='100%';raise(cv,1600)},300);later(function(){cd.querySelector('.c-foot span').textContent=T('닷 패드에 표시됨')},2000)}
        else raise(cv,key==='make'?1400:900);
        var li=cd.querySelectorAll('.c-steps li');if(li.length)cycle(li,1100)}},1500)}
  function cycle(list,start){var n=0;later(function step(){list.forEach(function(x){x.classList.remove('is-hi')});list[n%list.length].classList.add('is-hi');n++;if(n<list.length*3)later(step,1700)},start)}
}

var side=document.getElementById('chat'),rows=[].slice.call(document.querySelectorAll('.ask-row'));
if(side){var live=shell();side.replaceWith(live);live.id='chat';side=live}
rows.forEach(function(r){var m=r.querySelector('.ask-m');if(m){var c=shell();m.appendChild(c);fill(c,r.dataset.scene,true)}});
var cur=null;
function show(key){if(key===cur||!side)return;cur=key;var sd=document.querySelector('.ask-side');if(sd)sd.dataset.scene=key;stop(side);
  if(reduce){fill(side,key,true);return}
  side.classList.add('fade');later(function(){side.classList.remove('fade');fill(side,key,false)},260)}
if('IntersectionObserver' in window&&side){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)show(e.target.dataset.scene)})},{rootMargin:'-45% 0px -45% 0px'});
  rows.forEach(function(r){io.observe(r)})}
if(side){fill(side,'find',true);var sd0=document.querySelector('.ask-side');if(sd0)sd0.dataset.scene='find';}

/* FAQ — 하나만 열림 */
var fq=[].slice.call(document.querySelectorAll('.fq button'));
fq.forEach(function(b){b.addEventListener('click',function(){var open=b.getAttribute('aria-expanded')==='true';
  fq.forEach(function(o){o.setAttribute('aria-expanded','false');document.getElementById(o.getAttribute('aria-controls')).hidden=true});
  if(!open){b.setAttribute('aria-expanded','true');document.getElementById(b.getAttribute('aria-controls')).hidden=false}})});

/* 대화 판 맞춤: 고정 판(화면 높이) 안에 480×600 판이 다 들어가도록 비율 그대로 줄임 */
function fitChat(){var st=document.querySelector('.ask-sticky');if(!st)return;var c=st.querySelector('.chat');if(!c)return;
  var cs=getComputedStyle(st),w=st.querySelector('.works'),wh=w?w.offsetHeight+parseFloat(cs.rowGap||cs.gap||0):0;
  var availH=st.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)-wh,availW=st.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
  var k=Math.min(1,availH/600,availW/480);k=Math.max(.5,k);
  c.style.transform=k<1?'scale('+k.toFixed(3)+')':'';var m=k<1?-(600*(1-k))/2:0,mx=k<1?-(480*(1-k))/2:0;c.style.margin=m+'px '+mx+'px'}
fitChat();addEventListener('resize',fitChat);
})();
/* 서비스 무대 — 탭·진행 줄·영상 하나 (12/07) */
(function(){function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s;return v?r.replace(/{([A-Za-z0-9_]+)}/g,function(_,k){return v[k]==null?'':v[k]}):r}
  var root=document.querySelector('.tw-stage');if(!root)return;
  var data=JSON.parse(document.getElementById('stgData').textContent);
  var tabs=[].slice.call(root.querySelectorAll('[role=tab]')),stg=root.querySelector('.stg'),v=stg.querySelector('video'),wait=stg.querySelector('.stg-wait'),btn=stg.querySelector('.stg-play');
  var info=stg.querySelector('.stg-info'),link=info.querySelector('a');
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,cur=0,inView=false,paused=reduce,t0=0,STILL=6000;
  var PAUSE=btn.innerHTML,PLAY='{{s:player-play}}';
  function setBtn(){btn.innerHTML=paused?PLAY:PAUSE;btn.setAttribute('aria-label',paused?T('영상 재생'):T('영상 멈춤'));}
  function fill(i){var d=data[i];
    info.querySelector('.k').textContent=T(d.k);info.querySelector('h3').textContent=T(d.n);info.querySelector('p').textContent=T(d.d);link.href=d.h;link.querySelector('span').textContent=T(d.g);
    if(d.v){wait.hidden=true;v.hidden=false;btn.hidden=false;if(v.getAttribute('src')!==d.v){v.src=d.v;}v.setAttribute('aria-label',T(d.a));v.currentTime=0;if(inView&&!paused)v.play().catch(function(){});}
    else{v.pause();v.removeAttribute('src');v.load();v.hidden=true;btn.hidden=true;wait.hidden=false;wait.querySelector('b').textContent=T(d.n);wait.querySelector('p').textContent=T('시연 영상을 준비하고 있습니다.');}
    t0=performance.now();}
  function show(i,focus){if(i===cur&&!focus)return;cur=i;
    tabs.forEach(function(t,j){var on=j===i;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;t.style.setProperty('--p',0);});
    stg.setAttribute('aria-labelledby',tabs[i].id);if(focus)tabs[i].focus();
    var tl=tabs[i].parentNode;if(tl.scrollWidth>tl.clientWidth)tl.scrollTo({left:tabs[i].offsetLeft-tl.offsetLeft,behavior:reduce?'auto':'smooth'});
    if(reduce){fill(i);return;}
    stg.classList.add('sw');setTimeout(function(){fill(i);stg.classList.remove('sw');},220);}
  function next(){show((cur+1)%tabs.length);}
  tabs.forEach(function(t,j){t.addEventListener('click',function(){show(j);});});
  root.querySelector('[role=tablist]').addEventListener('keydown',function(e){var k=e.key,n=null;if(k==='ArrowRight')n=(cur+1)%tabs.length;else if(k==='ArrowLeft')n=(cur+tabs.length-1)%tabs.length;else if(k==='Home')n=0;else if(k==='End')n=tabs.length-1;if(n!==null){e.preventDefault();show(n,true);}});
  btn.addEventListener('click',function(){paused=!paused;setBtn();if(paused)v.pause();else{if(inView)v.play().catch(function(){});t0=performance.now();}});
  v.addEventListener('ended',function(){if(!paused&&inView)next();});
  new IntersectionObserver(function(es){inView=es[0].isIntersecting;if(data[cur].v){if(inView&&!paused)v.play().catch(function(){});else v.pause();}t0=performance.now();},{threshold:.35}).observe(stg);
  (function tick(now){var t=tabs[cur],d=data[cur],p=0;
    if(d.v&&v.duration)p=v.currentTime/v.duration;
    else if(!d.v){if(paused||!inView)t0=now-(parseFloat(t.style.getPropertyValue('--p'))||0)*STILL;p=Math.min(1,(now-t0)/STILL);if(p>=1&&!paused&&inView){next();}}
    t.style.setProperty('--p',p.toFixed(4));requestAnimationFrame(tick);})(performance.now());
  setBtn();fill(0);
})();
