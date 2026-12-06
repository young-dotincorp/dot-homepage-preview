/* Tactile Worlds 첫 화면 배경 — 칩과 회로 (영훈님 12/06 참고 영상: 가운데 AI 칩에서 회로가 사방으로 뻗고 빛이 흐름).
   AI 글자 대신 TW 심볼. 가장 단순하게: 장면 전환 없이, 처음에 회로가 칩에서 바깥으로 그려지고 그 뒤로는 빛 알갱이만 오감(이음매 없음).
   배경 #1d1c1b, 선은 밝은 회색, 빛은 흰 푸른빛 + 가끔 닷 주황. 회로는 한 번 그려 두고(offscreen) 빛만 매 프레임.
   화면 밖·탭 뒤 멈춤, 멈춤 버튼, 움직임 줄이기면 다 그려진 한 장. */
const LOGO = ["M38.3 17.05 L38.3 39.65 L55.3 39.65 L55.3 62.25 L77.9 62.25 L77.9 39.65 L83.9 39.65 L70.6 17.05 L38.3 17.05Z", "M121.8,62.25l26.7-45.2h-75.8l13.3,22.6,13.3,22.5,10.2-17-4.3-7.3,1.3-1.3c5.1,8.7,10.2,17,15.3,25.7h0Z", "M157.8 31.93 L167.49 31.93 L167.49 56.5 L174.5 56.5 L174.5 31.93 L184.19 31.93 L184.19 26.22 L157.8 26.22 L157.8 31.93Z", "M203.96,35.39c-1.96-1.67-4.71-2.51-8.26-2.51-1.850,0-3.66.25-5.45.74-1.79.49-3.32,1.18-4.59,2.08l2.42,4.71c.84-.66,1.85-1.19,3.05-1.58,1.2-.39,2.42-.58,3.650-.58,1.82,0,3.17.4,4.05,1.21.88.81,1.32,1.930,1.32,3.37h-5.36c-2.36,0-4.28.3-5.75.89-1.47.59-2.55,1.41-3.22,2.44s-1.02,2.25-1.02,3.63.35,2.52,1.04,3.59c.69,1.07,1.69,1.91,2.98,2.53,1.3.62,2.86.93,4.67.93,2.05,0,3.72-.39,5.02-1.17.88-.53,1.57-1.24,2.08-2.11v2.93h6.32v-13.28c0-3.55-.98-6.16-2.94-7.83ZM198.2,51.51c-.89.53-1.9.8-3.03.8-1.18,0-2.11-.25-2.79-.76-.68-.5-1.02-1.19-1.02-2.06,0-.78.3-1.43.89-1.95s1.68-.78,3.27-.78h4.63v2.38c-.4,1.04-1.05,1.82-1.95,2.36Z", "M221.26,39.2c.92-.52,1.96-.78,3.11-.78,1.07,0,2.06.26,2.96.78.91.52,1.67,1.33,2.27,2.42l5.23-2.81c-.87-1.9-2.21-3.37-4.02-4.39-1.82-1.02-3.95-1.54-6.4-1.54s-4.74.51-6.71,1.54c-1.96,1.02-3.5,2.44-4.61,4.24-1.11,1.8-1.67,3.87-1.67,6.21s.56,4.37,1.67,6.19c1.11,1.82,2.65,3.24,4.61,4.26,1.96,1.02,4.2,1.54,6.71,1.54s4.58-.51,6.4-1.54c1.820-1.02,3.16-2.47,4.02-4.35l-5.23-2.85c-.61,1.12-1.36,1.94-2.27,2.44-.91.5-1.9.76-2.96.76-1.15,0-2.19-.26-3.11-.78-.92-.52-1.65-1.25-2.18-2.21-.53-.95-.8-2.11-.8-3.46s.27-2.51.8-3.46c.53-.95,1.26-1.69,2.18-2.21Z", "M249.55,51.48c-.89,0-1.6-.27-2.12-.8-.52-.53-.78-1.29-.78-2.27v-9.99h5.8v-5.19h-5.8v-5.15h-6.75v5.15h-3.59v5.19h3.59v10.08c0,2.77.76,4.85,2.29,6.25,1.53,1.4,3.66,2.1,6.4,2.1,1.04,0,2.04-.12,3.01-.37.97-.24,1.8-.61,2.49-1.1l-1.82-4.76c-.75.58-1.66.87-2.72.87Z", "M261.28,22.46c-1.24,0-2.25.36-3.03,1.08-.78.72-1.17,1.62-1.17,2.68s.39,1.96,1.17,2.68c.78.72,1.79,1.08,3.03,1.08s2.29-.37,3.05-1.1,1.15-1.67,1.15-2.79c0-1.07-.39-1.94-1.17-2.62-.78-.68-1.79-1.02-3.03-1.02Z", "M257.9 33.23h6.75v23.27h-6.75Z", "M270.92 24.4h6.75v32.1h-6.75Z", "M300.79,34.33c-1.83-.97-3.89-1.45-6.16-1.45s-4.48.51-6.36,1.54c-1.88,1.02-3.35,2.44-4.43,4.24-1.08,1.8-1.62,3.87-1.62,6.21s.55,4.36,1.64,6.16c1.1,1.8,2.65,3.22,4.65,4.26,2,1.04,4.33,1.56,6.99,1.56,2.11,0,3.97-.32,5.58-.97,1.62-.65,2.96-1.58,4.02-2.79l-3.59-3.89c-.78.75-1.64,1.31-2.57,1.69-.94.38-2.03.56-3.27.56-1.38,0-2.59-.25-3.61-.76-1.02-.5-1.82-1.24-2.38-2.21-.3-.52-.52-1.1-.66-1.71h17.6c.03-.29.06-.6.09-.93.03-.33.04-.63.04-.89,0-2.51-.53-4.66-1.6-6.47-1.07-1.8-2.52-3.19-4.35-4.15ZM291.62,38.74c.88-.5,1.9-.76,3.05-.76s2.16.25,3.03.76c.87.5,1.54,1.2,2.03,2.1.32.59.53,1.26.64,1.99h-11.44c.11-.72.31-1.38.63-1.97.49-.91,1.18-1.610,2.06-2.12Z", "M342.69 52.44 L333.73 26.22 L330.79 26.22 L321.76 52.32 L313.01 26.22 L309.73 26.22 L319.94 56.5 L323.27 56.5 L332.18 30.72 L341.05 56.5 L344.42 56.5 L354.63 26.22 L351.56 26.22 L342.69 52.44Z", "M373.34,35.05c-1.74-.98-3.74-1.47-5.99-1.47s-4.2.49-5.93,1.47c-1.73.98-3.1,2.34-4.11,4.07-1.01,1.73-1.51,3.74-1.51,6.01s.5,4.25,1.51,5.99c1.01,1.75,2.39,3.12,4.13,4.11,1.74,1,3.71,1.49,5.91,1.49s4.21-.5,5.97-1.49c1.76-.99,3.14-2.36,4.13-4.11.99-1.74,1.49-3.74,1.49-5.99s-.5-4.28-1.49-6.01c-1-1.73-2.37-3.09-4.11-4.07ZM374.72,49.77c-.74,1.34-1.74,2.38-3.01,3.12-1.27.74-2.73,1.1-4.37,1.1s-3.010-.37-4.28-1.1c-1.27-.74-2.28-1.77-3.03-3.12s-1.12-2.89-1.12-4.65.37-3.35,1.12-4.67c.75-1.33,1.76-2.36,3.03-3.09,1.27-.74,2.71-1.1,4.33-1.1s3.06.37,4.33,1.1c1.27.74,2.27,1.77,3.01,3.09.74,1.33,1.1,2.88,1.1,4.67s-.37,3.31-1.1,4.65Z", "M388.15,38.23v-4.44h-2.94v22.71h3.07v-11.59c0-2.68.68-4.75,2.03-6.21,1.35-1.46,3.23-2.18,5.62-2.18.11,0,.23,0,.35.02.11.01.23.02.35.02v-2.98c-2.22,0-4.08.45-5.58,1.36-1.3.79-2.25,1.9-2.9,3.29Z", "M402.21 24.4h3.07v32.1h-3.07Z", "M431.54,38.11c-.88-1.36-1.97-2.43-3.31-3.19-1.57-.89-3.35-1.34-5.34-1.34-2.16,0-4.1.48-5.82,1.45-1.72.97-3.06,2.31-4.04,4.04-.98,1.73-1.47,3.75-1.47,6.06s.49,4.29,1.47,6.03c.98,1.75,2.33,3.11,4.04,4.09,1.72.98,3.66,1.47,5.82,1.47,2.02,0,3.81-.45,5.39-1.36,1.39-.8,2.51-1.95,3.4-3.4v4.54h2.94V24.4h-3.07v13.71ZM430.48,49.77c-.74,1.34-1.74,2.38-3.03,3.12-1.28.74-2.73,1.1-4.35,1.1s-3.01-.37-4.28-1.1c-1.27-.74-2.28-1.77-3.03-3.12s-1.12-2.89-1.12-4.65.37-3.35,1.12-4.67c.75-1.33,1.76-2.36,3.03-3.09,1.27-.74,2.7-1.1,4.28-1.1s3.06.37,4.35,1.1,2.29,1.77,3.03,3.09c.74,1.33,1.1,2.88,1.1,4.67s-.37,3.31-1.1,4.65Z", "M457.87,47.22c-.53-.76-1.24-1.36-2.12-1.77s-1.85-.75-2.9-1c-1.05-.24-2.11-.45-3.16-.63-1.05-.17-2.02-.4-2.9-.67-.88-.27-1.59-.66-2.12-1.15-.53-.49-.8-1.17-.8-2.030,0-1.1.48-2,1.45-2.7.97-.71,2.47-1.06,4.52-1.06,1.15,0,2.31.15,3.46.45,1.15.3,2.23.8,3.24,1.49l1.34-2.47c-.95-.63-2.16-1.15-3.63-1.54-1.47-.39-2.94-.58-4.41-.58-1.93,0-3.57.28-4.91.84-1.34.56-2.36,1.33-3.05,2.31-.69.98-1.04,2.09-1.04,3.33s.27,2.34.8,3.11c.53.78,1.23,1.39,2.1,1.84.87.45,1.82.79,2.88,1.02,1.05.23,2.11.43,3.18.61,1.07.17,2.03.38,2.9.63.87.25,1.56.61,2.1,1.08.53.48.8,1.13.8,1.97,0,1.12-.48,2.03-1.43,2.7-.95.68-2.51,1.02-4.67,1.02-1.59,0-3.1-.25-4.54-.76-1.44-.5-2.62-1.1-3.550-1.8l-1.38,2.42c.95.81,2.26,1.48,3.94,2.01,1.67.53,3.45.8,5.32.8,1.99,0,3.68-.27,5.08-.8,1.4-.53,2.47-1.28,3.2-2.25.74-.97,1.1-2.11,1.1-3.44,0-1.24-.27-2.24-.8-3.01Z"];
export function mountNet(box) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cv = document.createElement('canvas'), ctx = cv.getContext('2d');
  if (!ctx) return null;
  box.prepend(cv);
  const SYM = LOGO.slice(0, 2).map(d => new Path2D(d));
  let W = 0, H = 0, dpr = 1, mobile = false, cx = 0, cy = 0, S = 1, traces = [], tex = [], cache = null;
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  function build() {
    seed = 7; traces = []; tex = [];
    const c = 62 * S, n = 13, sp = 8.2 * S, far = Math.max(W, H) * 1.2;
    /* 네 변: 바깥 방향 o, 옆 방향 t */
    const sides = [[0, -1, 1, 0], [1, 0, 0, 1], [0, 1, -1, 0], [-1, 0, 0, -1]];
    for (const [ox, oy, tx, ty] of sides) for (let i = 0; i < n; i++) {
      const off = (i - (n - 1) / 2) * sp, sgn = Math.sign(off), a = Math.abs(off) / sp;
      const p = [[cx + ox * c + tx * off, cy + oy * c + ty * off]];
      const L1 = (14 + a * 3) * S; p.push([p[0][0] + ox * L1, p[0][1] + oy * L1]);
      if (a >= 1) {
        /* 대각선으로 벌어졌다가 다시 바깥으로 곧게 */
        const D = (40 + a * a * 9 + rnd() * 30) * S, q = p[1]; p.push([q[0] + ox * D + tx * sgn * D, q[1] + oy * D + ty * sgn * D]);
        if (rnd() < .35) { const q2 = p[2], D2 = (30 + rnd() * 80) * S; p.push([q2[0] + ox * D2, q2[1] + oy * D2]); const q3 = p[3], D3 = (60 + rnd() * 160) * S; p.push([q3[0] + ox * D3 + tx * sgn * D3, q3[1] + oy * D3 + ty * sgn * D3]); }
      }
      const e = p[p.length - 1]; p.push([e[0] + ox * far, e[1] + oy * far]);
      traces.push(mk(p));
      /* 곁가지: 옆으로 꺾여 나가는 가는 선 */
      if (a >= 2 && rnd() < .45) { const b = p[2] || p[1], L = (40 + rnd() * 120) * S, br = [b, [b[0] + tx * sgn * L, b[1] + ty * sgn * L], [b[0] + tx * sgn * L + ox * far, b[1] + ty * sgn * L + oy * far]]; traces.push(mk(br, true)); }
    }
    /* 바탕 결: 가는 가로선 조각 */
    for (let y = 0; y < H; y += 9 * S) { let x = rnd() * 60; while (x < W) { const len = 20 + rnd() * 220; if (rnd() < .55) tex.push([x, y, len, .03 + rnd() * .06]); x += len + 10 + rnd() * 90; } }
  }
  function mk(p, thin) { const seg = []; let L = 0; for (let i = 1; i < p.length; i++) { const d = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); seg.push(d); L += d; } return { p, seg, L, thin, vis: Math.min(L, Math.max(W, H) * .9) }; }
  function at(tr, s) { for (let i = 0; i < tr.seg.length; i++) { if (s <= tr.seg[i]) { const f = s / tr.seg[i], a = tr.p[i], b = tr.p[i + 1]; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f]; } s -= tr.seg[i]; } return tr.p[tr.p.length - 1]; }
  function strokePart(c, tr, upto) {
    c.beginPath(); c.moveTo(tr.p[0][0], tr.p[0][1]); let s = 0;
    for (let i = 0; i < tr.seg.length; i++) { if (s + tr.seg[i] >= upto) { const q = at(tr, upto); c.lineTo(q[0], q[1]); break; } s += tr.seg[i]; c.lineTo(tr.p[i + 1][0], tr.p[i + 1][1]); }
    c.stroke();
  }
  function paintStatic(c, prog) {
    c.fillStyle = '#1d1c1b'; c.fillRect(0, 0, W, H);
    for (const [x, y, len, a] of tex) { c.fillStyle = `rgba(200,205,210,${a * Math.min(1, prog * 1.5)})`; c.fillRect(x, y, len, 1); }
    c.lineCap = 'round'; c.lineJoin = 'round';
    for (const tr of traces) {
      const g = c.createRadialGradient(cx, cy, 40 * S, cx, cy, Math.max(W, H) * .7);
      g.addColorStop(0, `rgba(214,224,232,${tr.thin ? .4 : .62})`); g.addColorStop(.45, `rgba(190,200,210,${tr.thin ? .14 : .26})`); g.addColorStop(1, 'rgba(190,200,210,.06)');
      c.strokeStyle = g; c.lineWidth = tr.thin ? .8 : 1.1; strokePart(c, tr, tr.L * Math.min(1, prog));
    }
  }
  function size() {
    dpr = Math.min(2, devicePixelRatio || 1); W = box.clientWidth; H = box.clientHeight;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cv.style.width = W + 'px'; cv.style.height = H + 'px';
    mobile = W < 760; cx = mobile ? W * .5 : W * .66; cy = mobile ? H * .3 : H * .46; S = mobile ? Math.min(1, W / 520) * .8 : Math.min(1.25, H / 820);
    build();
    cache = document.createElement('canvas'); cache.width = cv.width; cache.height = cv.height; const c = cache.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0); paintStatic(c, 1);
  }
  size(); addEventListener('resize', () => { size(); if (!running) draw(); });

  /* 빛 알갱이 */
  let pulses = [];
  function spawn() { const tr = traces[Math.floor(Math.random() * traces.length)], out = Math.random() < .7; pulses.push({ tr, s: out ? 0 : tr.vis, v: (out ? 1 : -1) * (110 + Math.random() * 170) * S, len: (26 + Math.random() * 40) * S, or: Math.random() < .14 }); }

  let t = 0, last = 0;
  function draw() {
    const T = reduce ? 99 : t, intro = reduce ? 1 : Math.min(1, T / 2.6), dt = Math.min(.05, T - last); last = T;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    if (intro >= 1) ctx.drawImage(cache, 0, 0);
    else { ctx.setTransform(dpr, 0, 0, dpr, 0, 0); paintStatic(ctx, 1 - Math.pow(1 - intro, 2)); }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    /* 칩 둘레 빛 */
    const breath = .75 + .25 * Math.sin(T * 1.4), on = reduce ? 1 : Math.min(1, T / 1.2);
    let g = ctx.createRadialGradient(cx, cy, 30 * S, cx, cy, 260 * S);
    g.addColorStop(0, `rgba(190,215,255,${.16 * breath * on})`); g.addColorStop(1, 'rgba(190,215,255,0)'); ctx.fillStyle = g; ctx.fillRect(cx - 300 * S, cy - 300 * S, 600 * S, 600 * S);

    /* 빛 알갱이 */
    if (!reduce && T > 1.4) { while (pulses.length < (mobile ? 18 : 34)) spawn(); }
    ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
    pulses = pulses.filter(pl => { pl.s += pl.v * dt; return pl.s > -pl.len && pl.s < pl.tr.vis + pl.len; });
    for (const pl of pulses) {
      const head = Math.max(0, Math.min(pl.tr.vis, pl.s)), tail = Math.max(0, Math.min(pl.tr.vis, pl.s - Math.sign(pl.v) * pl.len)), a = at(pl.tr, tail), b = at(pl.tr, head);
      const fade = Math.max(0, 1 - Math.hypot(b[0] - cx, b[1] - cy) / (Math.max(W, H) * .75));
      const lg = ctx.createLinearGradient(a[0], a[1], b[0], b[1]), col = pl.or ? '255,140,95' : '200,228,255';
      lg.addColorStop(0, `rgba(${col},0)`); lg.addColorStop(1, `rgba(${col},${.95 * fade})`);
      ctx.strokeStyle = lg; ctx.lineWidth = pl.tr.thin ? 1.2 : 1.8; ctx.beginPath();
      const s0 = Math.min(head, tail), s1 = Math.max(head, tail); const steps = 6; for (let k = 0; k <= steps; k++) { const q = at(pl.tr, s0 + (s1 - s0) * k / steps); k ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); } ctx.stroke();
      const hg = ctx.createRadialGradient(b[0], b[1], 0, b[0], b[1], 6); hg.addColorStop(0, `rgba(${col},${.9 * fade})`); hg.addColorStop(1, `rgba(${col},0)`); ctx.fillStyle = hg; ctx.fillRect(b[0] - 6, b[1] - 6, 12, 12);
    }
    ctx.globalCompositeOperation = 'source-over';

    /* 칩 */
    const c = 62 * S, n = 13, sp = 8.2 * S;
    ctx.save(); ctx.globalAlpha = on;
    ctx.shadowColor = `rgba(180,210,255,${.35 * breath})`; ctx.shadowBlur = 30 * S;
    ctx.beginPath(); ctx.roundRect(cx - c, cy - c, c * 2, c * 2, 8 * S); ctx.fillStyle = '#242322'; ctx.fill(); ctx.shadowBlur = 0;
    ctx.strokeStyle = 'rgba(235,240,245,.75)'; ctx.lineWidth = 1.3; ctx.stroke();
    ctx.beginPath(); ctx.roundRect(cx - c + 7 * S, cy - c + 7 * S, c * 2 - 14 * S, c * 2 - 14 * S, 5 * S); ctx.strokeStyle = 'rgba(235,240,245,.18)'; ctx.lineWidth = 1; ctx.stroke();
    /* 다리 */
    ctx.strokeStyle = 'rgba(225,232,240,.7)'; ctx.lineWidth = 1.2; ctx.beginPath();
    for (let i = 0; i < n; i++) { const o = (i - (n - 1) / 2) * sp; ctx.moveTo(cx + o, cy - c); ctx.lineTo(cx + o, cy - c - 6 * S); ctx.moveTo(cx + o, cy + c); ctx.lineTo(cx + o, cy + c + 6 * S); ctx.moveTo(cx - c, cy + o); ctx.lineTo(cx - c - 6 * S, cy + o); ctx.moveTo(cx + c, cy + o); ctx.lineTo(cx + c + 6 * S, cy + o); }
    ctx.stroke();
    /* TW 심볼 */
    const ls = .62 * S; ctx.translate(cx - 111.6 * ls / 2, cy - 45.2 * ls / 2); ctx.scale(ls, ls); ctx.translate(-38.3, -17.05);
    ctx.shadowColor = 'rgba(255,255,255,.5)'; ctx.shadowBlur = 12; ctx.fillStyle = '#f4f3f3'; for (const p of SYM) ctx.fill(p);
    ctx.restore();

    /* 왼쪽 제목 뒤는 차분하게 */
    if (!mobile) { g = ctx.createLinearGradient(0, 0, W * .5, 0); g.addColorStop(0, 'rgba(29,28,27,.9)'); g.addColorStop(.6, 'rgba(29,28,27,.55)'); g.addColorStop(1, 'rgba(29,28,27,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W * .5, H); }
  }

  let t0 = performance.now(), tPause = 0, raf = 0, running = false, paused = false, vis = false;
  function loop(now) { t = (now - t0) / 1000; draw(); if (running) raf = requestAnimationFrame(loop); }
  function start() { if (running || paused || reduce || !vis) return; running = true; t0 = performance.now() - tPause * 1000; last = tPause; raf = requestAnimationFrame(loop); }
  function stop() { if (running) tPause = t; running = false; cancelAnimationFrame(raf); }
  new IntersectionObserver(es => es.forEach(e => { vis = e.isIntersecting; vis ? start() : stop(); }), { threshold: .05 }).observe(box);
  document.addEventListener('visibilitychange', () => document.hidden ? stop() : start());
  draw();
  return { pause() { paused = true; stop(); }, play() { paused = false; start(); }, get paused() { return paused; } };
}
