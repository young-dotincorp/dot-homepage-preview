/* lab.js — 로보틱스 · 햅틱스 랩 페이지(lab.html) 연구 탐색 상자 (12/15)
   첫 화면 index 의 같은 상자(런타임 rb* 상태)를 런타임 없이 옮긴 것. 마크업은 8개 항목이 모두 들어 있는 정적 HTML이고,
   여기서는 고른 번호(rb 0–7)만 바꿔 클래스·aria 를 맞춘다. 스크립트가 없어도 첫 항목과 8개 설명은 모두 읽힌다.
   · 로보틱스(0–3) / 햅틱(4–7) 두 묶음 · 위아래 버튼은 묶음 안에서만 · 모바일 좌우 버튼은 8개를 돌아간다
   · 주소 #robotics · #haptics 로 들어오면 그 묶음을 고른다(제품 목록 · 전체 메뉴 링크)
   · 묶음 버튼 미끄러지는 표시 · 6초 자동 넘김(누르거나 키를 쓰면 멈춤, 동작 줄이기면 없음) · 무대 테두리 선 · 영상은 고른 것만 재생 */
(function () {
  var box = document.querySelector('.lab-box');
  if (!box) return;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var sec = box.closest('section');
  var seg = sec.querySelector('.lab-seg');
  var segB = [].slice.call(seg.querySelectorAll(':scope > button'));
  var lists = [].slice.call(sec.querySelectorAll('.lab-list'));
  var items = [].slice.call(sec.querySelectorAll('.lab-list > li'));
  var media = [].slice.call(sec.querySelectorAll('.lab-stage .lab-img'));
  var caps = [].slice.call(sec.querySelectorAll('.lab-cap > span'));
  var nav = sec.querySelectorAll('.lab-nav button');
  var mc = sec.querySelector('.lab-mc');
  var groupName = [segB[0].textContent.trim(), segB[1].textContent.trim()];
  var rb = 0;

  function set(i, focus) {
    rb = (i + 8) % 8;
    var h = rb > 3;
    segB[0].setAttribute('aria-pressed', h ? 'false' : 'true');
    segB[1].setAttribute('aria-pressed', h ? 'true' : 'false');
    lists[0].hidden = h; lists[1].hidden = !h;
    items.forEach(function (li, k) {
      var on = k === rb;
      li.classList.toggle('on', on);
      li.querySelector('.lab-pill').setAttribute('aria-expanded', on ? 'true' : 'false');
    });
    media.forEach(function (m, k) { m.classList.toggle('on', k === rb); });
    caps.forEach(function (c, k) { c.classList.toggle('on', k === rb); });
    nav[0].setAttribute('aria-disabled', rb % 4 === 0 ? 'true' : 'false');
    nav[1].setAttribute('aria-disabled', rb % 4 === 3 ? 'true' : 'false');
    if (mc) {
      var li = items[rb];
      mc.querySelector('p').innerHTML = li.querySelector('.lab-d p').innerHTML;
      mc.querySelector('.lab-mi').textContent = groupName[h ? 1 : 0] + ' · ' + (rb % 4 + 1) + ' / 4';
      mc.classList.remove('a0', 'a1'); void mc.offsetWidth; mc.classList.add('a' + (rb % 2));
    }
    /* 고른 알약은 설명 상자로 바뀌어 사라진다 — 초점을 설명 상자로 옮겨 키보드 위치를 잃지 않게 */
    if (focus) items[rb].querySelector('.lab-d').focus({ preventScroll: true });
    sync();
  }

  items.forEach(function (li, k) {
    li.querySelector('.lab-pill').addEventListener('click', function () { set(k, true); });
  });
  segB[0].addEventListener('click', function () { if (rb > 3) set(0); });
  segB[1].addEventListener('click', function () { if (rb < 4) set(4); });
  nav[0].addEventListener('click', function () { if (rb % 4 > 0) set(rb - 1, true); });
  nav[1].addEventListener('click', function () { if (rb % 4 < 3) set(rb + 1, true); });
  var arr = sec.querySelectorAll('.lab-arr');
  if (arr[0]) arr[0].addEventListener('click', function () { set(rb - 1); });
  if (arr[1]) arr[1].addEventListener('click', function () { set(rb + 1); });

  /* 위쪽 두 연구소 카드(data-lab) — 그 묶음을 고르고 상자로 내려간다 */
  [].forEach.call(document.querySelectorAll('[data-lab]'), function (a) {
    a.addEventListener('click', function () { set(a.getAttribute('data-lab') === 'h' ? 4 : 0); stopAuto(); });
  });
  function fromHash() {
    if (location.hash === '#haptics') set(4);
    else if (location.hash === '#robotics') set(0);
  }
  window.addEventListener('hashchange', fromHash);

  /* 영상: 고른 것만, 화면 안에서만, 동작 줄이기면 재생 안 함(WCAG 2.2.2) */
  var stage = sec.querySelector('.lab-stage'), vis = false;
  function sync() {
    [].forEach.call(stage.querySelectorAll('video.lab-vid'), function (v) {
      if (v.classList.contains('on') && vis && !reduce) { if (v.preload === 'none') v.preload = 'auto'; v.play().catch(function () {}); }
      else if (!v.paused) v.pause();
    });
  }
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { vis = es[0].isIntersecting; sync(); }, { threshold: .2 }).observe(stage);
  else { vis = true; sync(); }

  /* 묶음 버튼 미끄러지는 표시(.slide-pill) — index 와 같은 방식 */
  seg.classList.add('has-pill');
  var pill = document.createElement('span');
  pill.className = 'slide-pill'; pill.setAttribute('aria-hidden', 'true');
  seg.insertBefore(pill, seg.firstChild);
  function place() {
    var on = seg.querySelector(':scope > [aria-pressed="true"]'); if (!on) return;
    pill.style.setProperty('--px', on.offsetLeft + 'px'); pill.style.setProperty('--py', on.offsetTop + 'px');
    pill.style.setProperty('--pw', on.offsetWidth + 'px'); pill.style.setProperty('--ph', on.offsetHeight + 'px');
    if (!pill.classList.contains('pill-on')) requestAnimationFrame(function () { pill.classList.add('pill-on'); });
  }
  new MutationObserver(place).observe(seg, { subtree: true, attributes: true, attributeFilter: ['aria-pressed'] });
  if ('ResizeObserver' in window) new ResizeObserver(place).observe(seg);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(place);

  /* 6초 자동 넘김 — 화면에 다 보이고, 마우스가 상자 밖이고, 초점이 묶음 버튼에 없을 때만. 한 번 누르거나 키를 쓰면 멈춘다 */
  var stopped = reduce, el = 0, last = 0, hover = false, segVis = false, DUR = 6000;
  function stopAuto() { stopped = true; pill.style.setProperty('--pp', 0); }
  if (!reduce) {
    seg.classList.add('seg-auto');
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { segVis = es[0].isIntersecting; }, { threshold: .9 }).observe(seg); else segVis = true;
    sec.addEventListener('mouseenter', function () { hover = true; });
    sec.addEventListener('mouseleave', function () { hover = false; });
    box.addEventListener('pointerdown', function (e) { if (e.isTrusted !== false) stopAuto(); }, true);
    box.addEventListener('keydown', function (e) { if (e.isTrusted !== false) stopAuto(); }, true);
    var tick = function (now) {
      var dt = last ? now - last : 0; last = now;
      if (stopped) return;
      if (segVis && !hover && !document.hidden && !box.contains(document.activeElement)) {
        el += dt;
        if (el >= DUR) { el = 0; set(rb > 3 ? 0 : 4); }
      }
      pill.style.setProperty('--pp', Math.min(1, el / DUR));
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }

  /* 무대 테두리 선(.dk-frame) — 처음 보일 때 · 묶음이 바뀔 때 한 번 그린다 */
  if (!reduce && 'IntersectionObserver' in window) {
    var NS = 'http://www.w3.org/2000/svg', host = stage.parentNode;
    if (getComputedStyle(host).position === 'static') host.style.position = 'relative';
    var sv = document.createElementNS(NS, 'svg');
    sv.setAttribute('class', 'dk-frame'); sv.setAttribute('aria-hidden', 'true'); sv.setAttribute('focusable', 'false');
    sv.innerHTML = '<defs><linearGradient id="dkgL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f77745"/><stop offset=".5" stop-color="#b462f3"/><stop offset="1" stop-color="#fb8e60"/></linearGradient></defs>';
    var r = document.createElementNS(NS, 'rect'); r.setAttribute('pathLength', '1'); r.style.stroke = 'url(#dkgL)'; sv.appendChild(r); host.appendChild(sv);
    var size = function () {
      var g = 6, w = stage.offsetWidth + g * 2, hh = stage.offsetHeight + g * 2, rad = (parseFloat(getComputedStyle(stage).borderTopLeftRadius) || 0) + g;
      sv.style.left = (stage.offsetLeft - g) + 'px'; sv.style.top = (stage.offsetTop - g) + 'px'; sv.style.width = w + 'px'; sv.style.height = hh + 'px';
      sv.setAttribute('viewBox', '0 0 ' + w + ' ' + hh);
      r.setAttribute('x', .75); r.setAttribute('y', .75); r.setAttribute('width', Math.max(0, w - 1.5)); r.setAttribute('height', Math.max(0, hh - 1.5)); r.setAttribute('rx', Math.max(0, rad - .75));
    };
    var played = false, lastGroup = 0;
    var draw = function () { played = true; size(); stage.classList.remove('dk-on'); sv.classList.remove('on'); void stage.offsetWidth; stage.classList.add('dk-on'); sv.classList.add('on'); };
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { draw(); io.disconnect(); } }, { threshold: .3, rootMargin: '0px 0px -6% 0px' });
    io.observe(stage);
    if ('ResizeObserver' in window) new ResizeObserver(size).observe(stage);
    new MutationObserver(function () { var g = rb > 3 ? 1 : 0; if (played && g !== lastGroup) draw(); lastGroup = g; }).observe(seg, { attributes: true, subtree: true, attributeFilter: ['aria-pressed'] });
  }

  fromHash();
})();
