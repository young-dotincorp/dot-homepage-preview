/* 나라별 사례(solutions.html #cases) — 왼쪽 글이 화면 가운데에 오면 오른쪽 고정 무대의 그림 · 아래 나라 표시를 바꿈. 12/17
   IntersectionObserver(가운데 한 줄 rootMargin) · 동작 줄이기면 전환 효과만 끔(CSS) · 넓은 화면에서만 무대가 보임 */
(function () {
  var sec = document.getElementById('cases'); if (!sec) return;
  sec.classList.add('sc-js');   /* 스크립트가 있을 때만 그림을 숨겼다가 차례로 그림(없으면 다 보임) */
  var rows = [].slice.call(sec.querySelectorAll('.sc-row'));
  var figs = [].slice.call(sec.querySelectorAll('.sc-pin .sc-fig'));
  var dots = [].slice.call(sec.querySelectorAll('.sc-dots li'));
  function set(k) {
    rows.forEach(function (r) { r.classList.toggle('on', r.getAttribute('data-k') === k); });
    figs.forEach(function (f) { f.classList.toggle('on', f.getAttribute('data-k') === k); });
    dots.forEach(function (d) { d.classList.toggle('on', d.getAttribute('data-k') === k); });
  }
  if (rows[0]) set(rows[0].getAttribute('data-k'));
  if (!('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (en) { if (en.isIntersecting) set(en.target.getAttribute('data-k')); });
  }, { rootMargin: '-45% 0px -45% 0px' });
  rows.forEach(function (r) { io.observe(r); });
})();
