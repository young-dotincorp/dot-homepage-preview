/* Tactile Worlds 첫 화면 배경 — 촉각으로 연결하는 세상.
   비스듬히 누운 핀 판(닷패드 핀 격자) 위에 가운데 Tactile Worlds 카드가 솟고,
   점선이 서비스(이미지 뱅크·Studio·Library·Games·Maps·Prep·Mate·내 AI)로 뻗어 나가며,
   바깥의 사람·닷패드가 서비스와 이어진다. 이어진 뒤엔 빛 알갱이가 선을 따라 오가고
   지나가는 자리의 핀이 잠깐 솟는다. 한 번 짜인 뒤에는 되감지 않고 계속 흐른다(이음매 없음).
   그림은 그 자리에서 Canvas2D 로 그림 — 영상 파일 없음. 아이콘은 Tabler.
   화면 밖·탭 뒤 멈춤, 멈춤 버튼, 움직임 줄이기면 다 짜인 한 장면. */
const ICONS = {"photo":["M15 8h.01","M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12z","M3 16l5 -5c.928 -.893 2.072 -.893 3 0l5 5","M14 14l1 -1c.928 -.893 2.072 -.893 3 0l3 3"],"pencil":["M4 20h4l10.5 -10.5a2.828 2.828 0 1 0 -4 -4l-10.5 10.5v4","M13.5 6.5l4 4"],"books":["M5 4m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z","M9 4m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z","M5 8h4","M9 16h4","M13.803 4.56l2.184 -.53c.562 -.135 1.133 .19 1.282 .732l3.695 13.418a1.02 1.02 0 0 1 -.634 1.219l-.133 .041l-2.184 .53c-.562 .135 -1.133 -.19 -1.282 -.732l-3.695 -13.418a1.02 1.02 0 0 1 .634 -1.219l.133 -.041z","M14 9l4 -1","M16 16l3.923 -.98"],"device-gamepad-2":["M12 5h3.5a5 5 0 0 1 0 10h-5.5l-4.015 4.227a2.3 2.3 0 0 1 -3.923 -2.035l1.634 -8.173a5 5 0 0 1 4.904 -4.019h3.4z","M14 15l4.07 4.284a2.3 2.3 0 0 0 3.925 -2.023l-1.6 -8.232","M8 9v2","M7 10h2","M14 10h2"],"map-2":["M12 18.5l-3 -1.5l-6 3v-13l6 -3l6 3l6 -3v7.5","M9 4v13","M15 7v5.5","M21.121 20.121a3 3 0 1 0 -4.242 0c.418 .419 1.125 1.045 2.121 1.879c1.051 -.89 1.759 -1.516 2.121 -1.879z","M19 18v.01"],"school":["M22 9l-10 -4l-10 4l10 4l10 -4v6","M6 10.6v5.4a6 3 0 0 0 12 0v-5.4"],"tools-kitchen-2":["M19 3v12h-5c-.023 -3.681 .184 -7.406 5 -12zm0 12v6h-1v-3m-10 -14v17m-3 -17v3a3 3 0 1 0 6 0v-3"],"sparkles":["M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6z"],"user":["M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0","M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2"],"users":["M9 7m-4 0a4 4 0 1 0 8 0a4 4 0 1 0 -8 0","M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2","M16 3.13a4 4 0 0 1 0 7.75","M21 21v-2a4 4 0 0 0 -3 -3.85"],"chalkboard":["M8 19h-3a2 2 0 0 1 -2 -2v-10a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v11a1 1 0 0 1 -1 1","M11 16m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v1a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z"],"braille":["M15 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M7 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M7 19a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M16 12h.01","M8 12h.01","M16 19h.01"],"palette":["M12 21a9 9 0 0 1 0 -18c4.97 0 9 3.582 9 8c0 1.06 -.474 2.078 -1.318 2.828c-.844 .75 -1.989 1.172 -3.182 1.172h-2.5a2 2 0 0 0 -1 3.75a1.3 1.3 0 0 1 -1 2.25","M8.5 10.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0","M12.5 7.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0","M16.5 10.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0"],"device-tablet":["M5 4a1 1 0 0 1 1 -1h12a1 1 0 0 1 1 1v16a1 1 0 0 1 -1 1h-12a1 1 0 0 1 -1 -1v-16z","M11 17a1 1 0 1 0 2 0a1 1 0 0 0 -2 0"]};
const TW_T = 'M38.3,17.05V39.65H55.3V62.25H77.9V39.65H83.9L70.6,17.05Z';
const TW_W = 'M121.8,62.25l26.7-45.2h-75.8l13.3,22.6,13.3,22.5,10.2-17-4.3-7.3,1.3-1.3c5.1,8.7,10.2,17,15.3,25.7h0Z';
/* aura-fresh + 닷 주황 */
const HUES = [[155, 227, 107], [245, 219, 168], [255, 205, 110], [255, 150, 205], [242, 96, 46]];

export function mountNet(box, opts = {}) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cv = document.createElement('canvas');
  const ctx = cv.getContext('2d');
  if (!ctx) return null;
  box.prepend(cv);
  const P = {}; for (const k in ICONS) P[k] = ICONS[k].map(d => new Path2D(d));
  const pT = new Path2D(TW_T), pW = new Path2D(TW_W);

  /* ── 짜임(세계 좌표, 판 위 x·z; 가운데 = 0,0) ── */
  const hub = { x: 0, z: 0 };
  const svc = [
    ['이미지 뱅크', 'photo'], ['Tactile Studio', 'pencil'], ['Dot Library', 'books'], ['Dot Prep', 'school'],
    ['Dot Games', 'device-gamepad-2'], ['Dot Maps', 'map-2'], ['Dot Mate', 'tools-kitchen-2'], ['내 AI', 'sparkles'],
  ].map(([label, icon], i) => {
    const a = -Math.PI / 2 + i / 8 * Math.PI * 2 + .2;
    return { label, icon, x: Math.cos(a) * 300, z: Math.sin(a) * 210, i };
  });
  const ppl = [
    ['학습자', 'user', [0, 2, 4]], ['부모님', 'users', [2, 6]], ['특수교사', 'chalkboard', [3, 1]],
    ['점역사', 'braille', [2, 0]], ['디자이너', 'palette', [1, 0]], ['닷패드', 'device-tablet', [7, 4, 5]],
  ].map(([label, icon, to], i) => {
    const a = -Math.PI / 2 + (i + .5) / 6 * Math.PI * 2 + .2;
    return { label, icon, to, x: Math.cos(a) * 490, z: Math.sin(a) * 330, i };
  });
  /* 선: 가운데 → 서비스, 사람 → 서비스. 판 위 곡선(살짝 휘게) */
  const edges = [];
  svc.forEach((s, i) => edges.push({ a: hub, b: s, t0: 2.0 + i * .32, dur: .9, kind: 0 }));
  ppl.forEach((p, i) => p.to.forEach((k, j) => edges.push({ a: p, b: svc[k], t0: 5.4 + i * .28 + j * .14, dur: .9, kind: 1 })));
  for (const e of edges) {
    const mx = (e.a.x + e.b.x) / 2, mz = (e.a.z + e.b.z) / 2, dx = e.b.x - e.a.x, dz = e.b.z - e.a.z;
    const bend = e.kind ? .16 : .08;
    e.c = { x: mx - dz * bend, z: mz + dx * bend };
    e.pts = []; for (let k = 0; k <= 40; k++) { const u = k / 40, v = 1 - u; e.pts.push({ x: v * v * e.a.x + 2 * v * u * e.c.x + u * u * e.b.x, z: v * v * e.a.z + 2 * v * u * e.c.z + u * u * e.b.z }); }
  }
  const STEP = 26, GX = 34, GZ = 26; /* 핀 판 */

  /* ── 카메라(비스듬한 판, 아주 천천히 돎) ── */
  let W = 0, H = 0, dpr = 1, cx = 0, cy = 0, zoom = 1, mobile = false;
  function size() {
    dpr = Math.min(2, devicePixelRatio || 1); W = box.clientWidth; H = box.clientHeight;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cv.style.width = W + 'px'; cv.style.height = H + 'px';
    mobile = W < 760;
    cx = mobile ? W * .5 : W * .655; cy = mobile ? H * .3 : H * .47;
    zoom = mobile ? Math.min(W / 830, H / 1250) : Math.min(W / 1600, H / 860);
  }
  size(); addEventListener('resize', () => { size(); if (!running) draw(); });
  let yaw = -.24, pitch = .9;
  const F = 1500;
  /* 판 위 점(x,z, 높이 h) → 화면. z 가 클수록 앞(아래·크게) */
  function P2(x, z, h = 0) {
    const cY = Math.cos(yaw), sY = Math.sin(yaw), cP = Math.cos(pitch), sP = Math.sin(pitch);
    const x1 = x * cY - z * sY, z1 = x * sY + z * cY;
    const s = zoom * F / (F - z1 * sP * .7);
    return { x: cx + x1 * s, y: cy + z1 * cP * s - h * sP * s, s };
  }
  /* 판 위 한 점에서 로컬 x·z 방향 → 화면 아핀(카드·원이 판에 눕도록) */
  function affine(x, z, h = 0) {
    const o = P2(x, z, h), ax = P2(x + 1, z, h), az = P2(x, z + 1, h);
    return [ax.x - o.x, ax.y - o.y, az.x - o.x, az.y - o.y, o.x, o.y];
  }

  /* ── 시간 ── */
  const ease = u => u <= 0 ? 0 : u >= 1 ? 1 : 1 - Math.pow(1 - u, 3);
  const clamp = (u, a = 0, b = 1) => Math.max(a, Math.min(b, u));
  const BUILT = 8.6; /* 이 뒤로는 다 짜인 상태로 흐름 */
  let pulses = [];
  let nextPulse = 0;
  function spawn(t) {
    /* 사람 → 서비스 → 가운데 → 다른 서비스 → 다른 사람 (연결 한 번) */
    const p = ppl[Math.floor(Math.random() * ppl.length)];
    const k = p.to[Math.floor(Math.random() * p.to.length)];
    const e1 = edges.find(e => e.kind && e.a === p && e.b === svc[k]);
    const e2 = edges.find(e => !e.kind && e.b === svc[k]);
    let k2 = Math.floor(Math.random() * 8); if (k2 === k) k2 = (k2 + 3) % 8;
    const e3 = edges.find(e => !e.kind && e.b === svc[k2]);
    const outs = edges.filter(e => e.kind && e.b === svc[k2]);
    const e4 = outs.length ? outs[Math.floor(Math.random() * outs.length)] : null;
    const hue = HUES[Math.floor(Math.random() * HUES.length)];
    const legs = [[e1, 1], [e2, -1], [e3, 1]]; if (e4) legs.push([e4, -1]);
    pulses.push({ t0: t, legs, hue, spd: .55 + Math.random() * .2 });
  }
  function pulsePos(pl, t) {
    let u = (t - pl.t0) * pl.spd; const n = pl.legs.length;
    if (u >= n) return null;
    const li = Math.floor(u), f = u - li, [e, dir] = pl.legs[li];
    const q = dir > 0 ? f : 1 - f, idx = q * 40, i0 = Math.floor(idx), i1 = Math.min(40, i0 + 1), w = idx - i0;
    return { x: e.pts[i0].x * (1 - w) + e.pts[i1].x * w, z: e.pts[i0].z * (1 - w) + e.pts[i1].z * w, leg: li, f, e, dir };
  }

  /* ── 그리기 ── */
  const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
  function hueAt(x, z, t) { const v = ((x * .0011 - z * .0016 + t * .02) % 1 + 1) % 1 * 4, i = Math.floor(v), f = v - i, a = HUES[i], b = HUES[(i + 1) % 5]; return [a[0] + (b[0] - a[0]) * f | 0, a[1] + (b[1] - a[1]) * f | 0, a[2] + (b[2] - a[2]) * f | 0]; }
  function roundRect(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
  function icon(name, x, y, s, col, lw = 1.8) {
    ctx.save(); ctx.translate(x - 12 * s, y - 12 * s); ctx.scale(s, s);
    ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (const p of P[name] || []) ctx.stroke(p); ctx.restore();
  }

  let t = 0;
  function draw() {
    const T = reduce ? 30 : t;
    if (!reduce) { yaw = -.24 + Math.sin(T * .07) * .06; }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.fillStyle = '#05060a'; ctx.fillRect(0, 0, W, H);
    /* 가장자리 빛(aura-fresh, 아주 옅게) */
    const hp = P2(0, 0);
    let g = ctx.createRadialGradient(hp.x, hp.y, 0, hp.x, hp.y, Math.max(W, H) * .55);
    g.addColorStop(0, 'rgba(245,219,168,.10)'); g.addColorStop(.45, 'rgba(155,227,107,.035)'); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    g = ctx.createLinearGradient(0, H, 0, H * .62);
    g.addColorStop(0, 'rgba(255,150,205,.10)'); g.addColorStop(1, 'rgba(255,150,205,0)');
    ctx.fillStyle = g; ctx.fillRect(0, H * .62, W, H * .38);

    /* 빛 알갱이 위치(핀을 솟게 하려고 먼저 계산) */
    const live = [];
    if (T > BUILT - 1) for (const pl of pulses) { const q = pulsePos(pl, T); if (q) live.push([q, pl]); }

    /* 1. 핀 판 — 가운데서 물결로 깨어남 */
    const wake = T * 260;
    for (let gz = -GZ; gz <= GZ; gz++) for (let gx = -GX; gx <= GX; gx++) {
      const x = gx * STEP, z = gz * STEP, r = Math.hypot(x, z * 1.3);
      const on = clamp((wake - r) / 160); if (on <= 0) continue;
      const edge = clamp(1 - r / 1050); if (edge <= 0) continue;
      let lift = 0;
      const ring = wake - r; if (ring > 0 && ring < 140) lift += Math.sin(ring / 140 * Math.PI) * .9;
      for (const [q] of live) { const d2 = (q.x - x) ** 2 + (q.z - z) ** 2; if (d2 < 9000) lift += (1 - d2 / 9000) * 1.1; }
      /* 가운데 카드 밑 핀은 솟아 있음 */
      const hubOn = ease((T - 1.2) / .8); const dh = Math.hypot(x, z); if (dh < 120) lift += hubOn * (1 - dh / 120) * .6;
      lift = Math.min(1.4, lift);
      const p = P2(x, z, lift * 10);
      const a = (.30 + lift * .55) * on * edge;
      const rr = (1.3 + lift * 1.6) * Math.max(.75, p.s / zoom * Math.min(1, zoom * 1.3));
      if (lift > .05) { const c = hueAt(x, z, T); ctx.fillStyle = rgba(c, Math.min(1, a + .1)); }
      else ctx.fillStyle = `rgba(150,160,180,${a * .8})`;
      ctx.fillRect(p.x - rr, p.y - rr * .7, rr * 2, rr * 1.4);
    }

    /* 2. 점선 */
    ctx.lineCap = 'round';
    for (const e of edges) {
      const u = ease((T - e.t0) / e.dur); if (u <= 0) continue;
      const n = Math.max(1, Math.round(u * 40));
      ctx.beginPath();
      for (let k = 0; k <= n; k++) { const q = P2(e.pts[k].x, e.pts[k].z); k ? ctx.lineTo(q.x, q.y) : ctx.moveTo(q.x, q.y); }
      ctx.setLineDash(e.kind ? [2, 5] : [4, 5]); ctx.lineDashOffset = -T * 14;
      ctx.strokeStyle = e.kind ? 'rgba(230,232,240,.34)' : 'rgba(245,232,201,.55)'; ctx.lineWidth = e.kind ? 1 : 1.3; ctx.stroke();
      /* 그려지는 끝의 빛 */
      if (u < 1) { const q = P2(e.pts[n].x, e.pts[n].z); ctx.setLineDash([]); ctx.fillStyle = 'rgba(255,240,210,.95)'; ctx.beginPath(); ctx.arc(q.x, q.y, 2.6, 0, 7); ctx.fill(); }
    }
    ctx.setLineDash([]);

    /* 3. 빛 알갱이 */
    for (const [q, pl] of live) {
      const p = P2(q.x, q.z, 4);
      const gr = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, 16);
      gr.addColorStop(0, rgba(pl.hue, .95)); gr.addColorStop(.25, rgba(pl.hue, .5)); gr.addColorStop(1, rgba(pl.hue, 0));
      ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(p.x, p.y, 16, 0, 7); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(p.x, p.y, 2, 0, 7); ctx.fill();
    }

    /* 4. 사람·닷패드 — 판 위에 누운 원 + 아래 이름 */
    const nodes = [];
    ppl.forEach(p => nodes.push({ k: 'p', n: p, appear: 5.0 + p.i * .28 }));
    svc.forEach(s => nodes.push({ k: 's', n: s, appear: 2.5 + s.i * .32 }));
    nodes.push({ k: 'h', n: hub, appear: 1.0 });
    /* 먼 것부터 */
    nodes.forEach(o => o.depth = P2(o.n.x, o.n.z).y);
    nodes.sort((a, b) => a.depth - b.depth);
    const hit = s => { let v = 0; for (const [q, pl] of live) { if (q.e.b === s || q.e.a === s) { const near = (q.dir > 0 ? q.f : 1 - q.f); const at = q.e.b === s ? near : 1 - near; if (at > .85) v = Math.max(v, (at - .85) / .15); } } return v; };

    for (const o of nodes) {
      const u = ease((T - o.appear) / .7); if (u <= 0) continue;
      const lift = (1 - u) * 30;
      const m = affine(o.n.x, o.n.z, 8 + lift);
      ctx.save(); ctx.globalAlpha = u;
      if (o.k === 'h') {
        const glow = .6 + .4 * Math.sin(T * 1.6);
        ctx.setTransform(m[0] * dpr, m[1] * dpr, m[2] * dpr, m[3] * dpr, m[4] * dpr, m[5] * dpr);
        ctx.shadowColor = `rgba(245,219,168,${.45 * glow})`; ctx.shadowBlur = 40 * zoom;
        roundRect(-118, -42, 236, 84, 14); ctx.fillStyle = 'rgba(245,240,228,.97)'; ctx.fill(); ctx.shadowBlur = 0;
        ctx.save(); ctx.translate(-100, -21); ctx.scale(.36, .36); ctx.translate(-35, -13); ctx.fillStyle = '#0b0c10'; ctx.fill(pT); ctx.fill(pW); ctx.restore();
        ctx.fillStyle = '#0b0c10'; ctx.font = '600 21px Pretendard, system-ui, sans-serif'; ctx.textBaseline = 'middle';
        ctx.fillText('Tactile Worlds', -50, 1);
      } else if (o.k === 's') {
        const h = hit(o.n), c = HUES[o.n.i % 5];
        ctx.setTransform(m[0] * dpr, m[1] * dpr, m[2] * dpr, m[3] * dpr, m[4] * dpr, m[5] * dpr);
        ctx.font = '600 18px Pretendard, system-ui, sans-serif'; const tw = ctx.measureText(o.n.label).width;
        const w = tw + 62;
        if (h > 0) { ctx.shadowColor = rgba(c, .8 * h); ctx.shadowBlur = 26 * zoom; }
        roundRect(-w / 2, -24, w, 48, 10); ctx.fillStyle = `rgba(28,30,38,${.92})`; ctx.fill(); ctx.shadowBlur = 0;
        ctx.strokeStyle = h > 0 ? rgba(c, .5 + .5 * h) : 'rgba(255,255,255,.16)'; ctx.lineWidth = 1.2; ctx.stroke();
        roundRect(-w / 2 + 8, -16, 32, 32, 7); ctx.fillStyle = rgba(c, .16 + .5 * h); ctx.fill();
        icon(o.n.icon, -w / 2 + 24, 0, .82, rgba(c, 1), 2);
        ctx.fillStyle = 'rgba(243,244,242,.95)'; ctx.textBaseline = 'middle'; ctx.fillText(o.n.label, -w / 2 + 50, 1);
      } else {
        const h = hit(o.n);
        ctx.setTransform(m[0] * dpr, m[1] * dpr, m[2] * dpr, m[3] * dpr, m[4] * dpr, m[5] * dpr);
        if (h > 0) { ctx.shadowColor = `rgba(255,255,255,${.7 * h})`; ctx.shadowBlur = 22 * zoom; }
        ctx.beginPath(); ctx.arc(0, 0, 30, 0, 7); ctx.fillStyle = 'rgba(243,244,242,.95)'; ctx.fill(); ctx.shadowBlur = 0;
        ctx.beginPath(); ctx.arc(0, 0, 36, 0, 7); ctx.strokeStyle = `rgba(243,244,242,${.18 + .5 * h})`; ctx.lineWidth = 1; ctx.stroke();
        icon(o.n.icon, 0, 0, 1.15, '#0b0c10', 1.9);
        ctx.fillStyle = 'rgba(243,244,242,.9)'; ctx.font = '600 17px Pretendard, system-ui, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
        ctx.fillText(o.n.label, 0, 46);
      }
      ctx.restore();
    }
  }

  /* ── 돌리기 ── */
  let t0 = performance.now(), tPause = 0, raf = 0, running = false, paused = false, vis = false;
  function loop(now) {
    t = (now - t0) / 1000;
    if (t > BUILT - 1 && t > nextPulse) { spawn(t); nextPulse = t + .55 + Math.random() * .6; }
    pulses = pulses.filter(pl => (t - pl.t0) * pl.spd < pl.legs.length);
    draw(); if (running) raf = requestAnimationFrame(loop);
  }
  function start() { if (running || paused || reduce || !vis) return; running = true; t0 = performance.now() - tPause * 1000; raf = requestAnimationFrame(loop); }
  function stop() { if (running) tPause = t; running = false; cancelAnimationFrame(raf); }
  if (reduce) { t = 30; }
  new IntersectionObserver(es => es.forEach(e => { vis = e.isIntersecting; vis ? start() : stop(); }), { threshold: .05 }).observe(box);
  document.addEventListener('visibilitychange', () => document.hidden ? stop() : start());
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => { if (!running) draw(); });
  draw();
  return { pause() { paused = true; stop(); }, play() { paused = false; start(); }, get paused() { return paused; } };
}
