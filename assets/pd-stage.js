/* assets/pd-stage.js — 스크롤 제품 무대(12/17). 업계 방식(Apple 제품 페이지): 한 번에 이어 찍은 장면을 낱장 그림으로 나눠
   고정된 판(sticky) 안 canvas 에 «스크롤 비율 → 장 번호»로 그린다(동영상 currentTime 보다 끊김 없고 되감기도 매끄럽다).
   - 그림은 무대가 화면 한 장 거리 안에 오면 받기 시작(첫 화면 무게 0) · 아직 안 온 장은 가까운 받은 장으로
   - 사양 줄은 data-at 비율을 지나면 켜짐. 글은 처음부터 문서에 있어 낭독기는 그대로 읽는다(그림은 aria-hidden)
   - 움직임 줄이기 · JS 없음 → 가운데 한 장(img)과 사양 목록만
   - 세로 화면(폭 < 높이)은 그림을 contain 으로(가운데가 빈 장면이라 cover 면 기기가 잘림) */
(function () {
  var st = document.querySelector('.pd-stage');
  if (!st) return;
  var facts = [].slice.call(st.querySelectorAll('.pd-stage-facts li'));
  var mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  st.classList.add('is-js');
  if (mq.matches) { facts.forEach(function (li) { li.classList.add('on'); }); return; }
  var cv = st.querySelector('.pd-stage-cv'), ctx = cv.getContext('2d');
  var N = +st.getAttribute('data-frames'), base = st.getAttribute('data-stage');
  var frames = new Array(N), started = false, raf = 0, drawn = null;
  function pad(i) { return ('00' + (i + 1)).slice(-3); }
  function prog() {
    var r = st.getBoundingClientRect(), h = r.height - window.innerHeight;
    return h > 0 ? Math.min(1, Math.max(0, -r.top / h)) : 0;
  }
  function ready(im) { return im && im.complete && im.naturalWidth > 0; }
  function pick(i) {
    if (ready(frames[i])) return frames[i];
    for (var d = 1; d < N; d++) {
      if (ready(frames[i - d])) return frames[i - d];
      if (ready(frames[i + d])) return frames[i + d];
    }
    return null;
  }
  function draw() {
    raf = 0;
    var p = prog();
    facts.forEach(function (li) { li.classList.toggle('on', p >= +li.getAttribute('data-at')); });
    var im = pick(Math.round(p * (N - 1)));
    if (!im || im === drawn) return;
    var cw = cv.width, ch = cv.height, iw = im.naturalWidth, ih = im.naturalHeight;
    var s = (cw < ch ? Math.min : Math.max)(cw / iw, ch / ih);
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, cw, ch);
    ctx.drawImage(im, (cw - iw * s) / 2, (ch - ih * s) / 2, iw * s, ih * s);
    drawn = im;
    st.classList.add('is-live');
  }
  function ask() { if (!raf) raf = requestAnimationFrame(draw); }
  function size() {
    var d = Math.min(2, window.devicePixelRatio || 1);
    cv.width = Math.round(cv.clientWidth * d); cv.height = Math.round(cv.clientHeight * d);
    drawn = null; ask();
  }
  function load() {
    if (started) return;
    started = true;
    // 가운데 → 처음 → 끝 순서로 받되, 받은 장이 생길 때마다 다시 그림
    var order = [], mid = Math.floor(N / 2);
    order.push(0, mid, N - 1);
    for (var i = 0; i < N; i++) if (order.indexOf(i) < 0) order.push(i);
    order.forEach(function (k) {
      var im = new Image();
      im.decoding = 'async';
      im.onload = ask;
      im.src = base + 'f' + pad(k) + '.webp';
      frames[k] = im;
    });
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { load(); io.disconnect(); } });
  }, { rootMargin: '100% 0px' });
  io.observe(st);
  window.addEventListener('scroll', ask, { passive: true });
  window.addEventListener('resize', size);
  size();
  mq.addEventListener && mq.addEventListener('change', function (e) { if (e.matches) location.reload(); });
})();
