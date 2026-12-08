/* <SiteFooter> 동작 — 모든 페이지 공통(index 포함). 마크업은 work/parts/footer.html, 넣기는 work/sync-footer.py
   큰 메뉴 밑줄: 제목이 여러 줄로 꺾이면 마지막 줄 아래에만 왼쪽부터 그음(Figure 방식). 모양은 site.css .f-nav .tu */
(function(){
  function tuLay(t){var txt=t.getAttribute('data-txt');if(txt==null){txt=t.textContent.replace(/\s+/g,' ').trim();t.setAttribute('data-txt',txt);}
    var ws=txt.split(' ');t.textContent='';var sp=ws.map(function(w,i){var e=document.createElement('span');e.textContent=w;t.appendChild(e);if(i<ws.length-1)t.appendChild(document.createTextNode(' '));return e;});
    var top=sp[sp.length-1].offsetTop,k=sp.length-1;while(k>0&&Math.abs(sp[k-1].offsetTop-top)<2)k--;
    t.textContent='';if(k>0)t.appendChild(document.createTextNode(ws.slice(0,k).join(' ')+' '));var u=document.createElement('span');u.className='tu';u.textContent=ws.slice(k).join(' ');t.appendChild(u);t.classList.add('has-tu');}
  /* index 는 runtime.js 가 화면을 다시 그리므로 매번 새로 찾고, 불러오기 끝·글꼴 준비·창 크기 바뀜 때 다시 맞춤 */
  function tuAll(){[].forEach.call(document.querySelectorAll('.f-nav .t'),tuLay);}
  tuAll();addEventListener('load',tuAll);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(tuAll);
  var tuT,tuW=innerWidth;addEventListener('resize',function(){if(innerWidth===tuW)return;tuW=innerWidth;clearTimeout(tuT);tuT=setTimeout(tuAll,150);});
})();
