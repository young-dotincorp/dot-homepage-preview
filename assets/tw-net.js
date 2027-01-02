/* Tactile Worlds 첫 화면 배경 — 촉각으로 연결하는 세상.
   비스듬히 누운 핀 판(닷 패드 핀 격자) 위에 가운데 Tactile Worlds 카드가 솟고,
   점선이 서비스(이미지 뱅크·Studio·Library·Games·Maps·Prep·Mate·내 AI)로 뻗어 나가며,
   바깥의 사람·닷 패드가 서비스와 이어진다. 이어진 뒤엔 빛 알갱이가 선을 따라 오가고
   지나가는 자리의 핀이 잠깐 솟는다. 한 번 짜인 뒤에는 되감지 않고 계속 흐른다(이음매 없음).
   그림은 그 자리에서 Canvas2D 로 그림 — 영상 파일 없음. 아이콘은 Tabler.
   화면 밖·탭 뒤 멈춤, 멈춤 버튼, 움직임 줄이기면 다 짜인 한 장면. */
const ICONS = {"photo":["M15 8h.01","M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12z","M3 16l5 -5c.928 -.893 2.072 -.893 3 0l5 5","M14 14l1 -1c.928 -.893 2.072 -.893 3 0l3 3"],"pencil":["M4 20h4l10.5 -10.5a2.828 2.828 0 1 0 -4 -4l-10.5 10.5v4","M13.5 6.5l4 4"],"books":["M5 4m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z","M9 4m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z","M5 8h4","M9 16h4","M13.803 4.56l2.184 -.53c.562 -.135 1.133 .19 1.282 .732l3.695 13.418a1.02 1.02 0 0 1 -.634 1.219l-.133 .041l-2.184 .53c-.562 .135 -1.133 -.19 -1.282 -.732l-3.695 -13.418a1.02 1.02 0 0 1 .634 -1.219l.133 -.041z","M14 9l4 -1","M16 16l3.923 -.98"],"device-gamepad-2":["M12 5h3.5a5 5 0 0 1 0 10h-5.5l-4.015 4.227a2.3 2.3 0 0 1 -3.923 -2.035l1.634 -8.173a5 5 0 0 1 4.904 -4.019h3.4z","M14 15l4.07 4.284a2.3 2.3 0 0 0 3.925 -2.023l-1.6 -8.232","M8 9v2","M7 10h2","M14 10h2"],"map-2":["M12 18.5l-3 -1.5l-6 3v-13l6 -3l6 3l6 -3v7.5","M9 4v13","M15 7v5.5","M21.121 20.121a3 3 0 1 0 -4.242 0c.418 .419 1.125 1.045 2.121 1.879c1.051 -.89 1.759 -1.516 2.121 -1.879z","M19 18v.01"],"school":["M22 9l-10 -4l-10 4l10 4l10 -4v6","M6 10.6v5.4a6 3 0 0 0 12 0v-5.4"],"tools-kitchen-2":["M19 3v12h-5c-.023 -3.681 .184 -7.406 5 -12zm0 12v6h-1v-3m-10 -14v17m-3 -17v3a3 3 0 1 0 6 0v-3"],"sparkles":["M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6z"],"user":["M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0","M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2"],"users":["M9 7m-4 0a4 4 0 1 0 8 0a4 4 0 1 0 -8 0","M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2","M16 3.13a4 4 0 0 1 0 7.75","M21 21v-2a4 4 0 0 0 -3 -3.85"],"chalkboard":["M8 19h-3a2 2 0 0 1 -2 -2v-10a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v11a1 1 0 0 1 -1 1","M11 16m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v1a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z"],"braille":["M15 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M7 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M7 19a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M16 12h.01","M8 12h.01","M16 19h.01"],"palette":["M12 21a9 9 0 0 1 0 -18c4.97 0 9 3.582 9 8c0 1.06 -.474 2.078 -1.318 2.828c-.844 .75 -1.989 1.172 -3.182 1.172h-2.5a2 2 0 0 0 -1 3.75a1.3 1.3 0 0 1 -1 2.25","M8.5 10.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0","M12.5 7.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0","M16.5 10.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0"],"device-tablet":["M5 4a1 1 0 0 1 1 -1h12a1 1 0 0 1 1 1v16a1 1 0 0 1 -1 1h-12a1 1 0 0 1 -1 -1v-16z","M11 17a1 1 0 1 0 2 0a1 1 0 0 0 -2 0"]};
const LOGO = ["M38.3 17.05 L38.3 39.65 L55.3 39.65 L55.3 62.25 L77.9 62.25 L77.9 39.65 L83.9 39.65 L70.6 17.05 L38.3 17.05Z", "M121.8,62.25l26.7-45.2h-75.8l13.3,22.6,13.3,22.5,10.2-17-4.3-7.3,1.3-1.3c5.1,8.7,10.2,17,15.3,25.7h0Z", "M157.8 31.93 L167.49 31.93 L167.49 56.5 L174.5 56.5 L174.5 31.93 L184.19 31.93 L184.19 26.22 L157.8 26.22 L157.8 31.93Z", "M203.96,35.39c-1.96-1.67-4.71-2.51-8.26-2.51-1.850,0-3.66.25-5.45.74-1.79.49-3.32,1.18-4.59,2.08l2.42,4.71c.84-.66,1.85-1.19,3.05-1.58,1.2-.39,2.42-.58,3.650-.58,1.82,0,3.17.4,4.05,1.21.88.81,1.32,1.930,1.32,3.37h-5.36c-2.36,0-4.28.3-5.75.89-1.47.59-2.55,1.41-3.22,2.44s-1.02,2.25-1.02,3.63.35,2.52,1.04,3.59c.69,1.07,1.69,1.91,2.98,2.53,1.3.62,2.86.93,4.67.93,2.05,0,3.72-.39,5.02-1.17.88-.53,1.57-1.24,2.08-2.11v2.93h6.32v-13.28c0-3.55-.98-6.16-2.94-7.83ZM198.2,51.51c-.89.53-1.9.8-3.03.8-1.18,0-2.11-.25-2.79-.76-.68-.5-1.02-1.19-1.02-2.06,0-.78.3-1.43.89-1.95s1.68-.78,3.27-.78h4.63v2.38c-.4,1.04-1.05,1.82-1.95,2.36Z", "M221.26,39.2c.92-.52,1.96-.78,3.11-.78,1.07,0,2.06.26,2.96.78.91.52,1.67,1.33,2.27,2.42l5.23-2.81c-.87-1.9-2.21-3.37-4.02-4.39-1.82-1.02-3.95-1.54-6.4-1.54s-4.74.51-6.71,1.54c-1.96,1.02-3.5,2.44-4.61,4.24-1.11,1.8-1.67,3.87-1.67,6.21s.56,4.37,1.67,6.19c1.11,1.82,2.65,3.24,4.61,4.26,1.96,1.02,4.2,1.54,6.71,1.54s4.58-.51,6.4-1.54c1.820-1.02,3.16-2.47,4.02-4.35l-5.23-2.85c-.61,1.12-1.36,1.94-2.27,2.44-.91.5-1.9.76-2.96.76-1.15,0-2.19-.26-3.11-.78-.92-.52-1.65-1.25-2.18-2.21-.53-.95-.8-2.11-.8-3.46s.27-2.51.8-3.46c.53-.95,1.26-1.69,2.18-2.21Z", "M249.55,51.48c-.89,0-1.6-.27-2.12-.8-.52-.53-.78-1.29-.78-2.27v-9.99h5.8v-5.19h-5.8v-5.15h-6.75v5.15h-3.59v5.19h3.59v10.08c0,2.77.76,4.85,2.29,6.25,1.53,1.4,3.66,2.1,6.4,2.1,1.04,0,2.04-.12,3.01-.37.97-.24,1.8-.61,2.49-1.1l-1.82-4.76c-.75.58-1.66.87-2.72.87Z", "M261.28,22.46c-1.24,0-2.25.36-3.03,1.08-.78.72-1.17,1.62-1.17,2.68s.39,1.96,1.17,2.68c.78.72,1.79,1.08,3.03,1.08s2.29-.37,3.05-1.1,1.15-1.67,1.15-2.79c0-1.07-.39-1.94-1.17-2.62-.78-.68-1.79-1.02-3.03-1.02Z", "M257.9 33.23h6.75v23.27h-6.75Z", "M270.92 24.4h6.75v32.1h-6.75Z", "M300.79,34.33c-1.83-.97-3.89-1.45-6.16-1.45s-4.48.51-6.36,1.54c-1.88,1.02-3.35,2.44-4.43,4.24-1.08,1.8-1.62,3.87-1.62,6.21s.55,4.36,1.64,6.16c1.1,1.8,2.65,3.22,4.65,4.26,2,1.04,4.33,1.56,6.99,1.56,2.11,0,3.97-.32,5.58-.97,1.62-.65,2.96-1.58,4.02-2.79l-3.59-3.89c-.78.75-1.64,1.31-2.57,1.69-.94.38-2.03.56-3.27.56-1.38,0-2.59-.25-3.61-.76-1.02-.5-1.82-1.24-2.38-2.21-.3-.52-.52-1.1-.66-1.71h17.6c.03-.29.06-.6.09-.93.03-.33.04-.63.04-.89,0-2.51-.53-4.66-1.6-6.47-1.07-1.8-2.52-3.19-4.35-4.15ZM291.62,38.74c.88-.5,1.9-.76,3.05-.76s2.16.25,3.03.76c.87.5,1.54,1.2,2.03,2.1.32.59.53,1.26.64,1.99h-11.44c.11-.72.31-1.38.63-1.97.49-.91,1.18-1.610,2.06-2.12Z", "M342.69 52.44 L333.73 26.22 L330.79 26.22 L321.76 52.32 L313.01 26.22 L309.73 26.22 L319.94 56.5 L323.27 56.5 L332.18 30.72 L341.05 56.5 L344.42 56.5 L354.63 26.22 L351.56 26.22 L342.69 52.44Z", "M373.34,35.05c-1.74-.98-3.74-1.47-5.99-1.47s-4.2.49-5.93,1.47c-1.73.98-3.1,2.34-4.11,4.07-1.01,1.73-1.51,3.74-1.51,6.01s.5,4.25,1.51,5.99c1.01,1.75,2.39,3.12,4.13,4.11,1.74,1,3.71,1.49,5.91,1.49s4.21-.5,5.97-1.49c1.76-.99,3.14-2.36,4.13-4.11.99-1.74,1.49-3.74,1.49-5.99s-.5-4.28-1.49-6.01c-1-1.73-2.37-3.09-4.11-4.07ZM374.72,49.77c-.74,1.34-1.74,2.38-3.01,3.12-1.27.74-2.73,1.1-4.37,1.1s-3.010-.37-4.28-1.1c-1.27-.74-2.28-1.77-3.03-3.12s-1.12-2.89-1.12-4.65.37-3.35,1.12-4.67c.75-1.33,1.76-2.36,3.03-3.09,1.27-.74,2.71-1.1,4.33-1.1s3.06.37,4.33,1.1c1.27.74,2.27,1.77,3.01,3.09.74,1.33,1.1,2.88,1.1,4.67s-.37,3.31-1.1,4.65Z", "M388.15,38.23v-4.44h-2.94v22.71h3.07v-11.59c0-2.68.68-4.75,2.03-6.21,1.35-1.46,3.23-2.18,5.62-2.18.11,0,.23,0,.35.02.11.01.23.02.35.02v-2.98c-2.22,0-4.08.45-5.58,1.36-1.3.79-2.25,1.9-2.9,3.29Z", "M402.21 24.4h3.07v32.1h-3.07Z", "M431.54,38.11c-.88-1.36-1.97-2.43-3.31-3.19-1.57-.89-3.35-1.34-5.34-1.34-2.16,0-4.1.48-5.82,1.45-1.72.97-3.06,2.31-4.04,4.04-.98,1.73-1.47,3.75-1.47,6.06s.49,4.29,1.47,6.03c.98,1.75,2.33,3.11,4.04,4.09,1.72.98,3.66,1.47,5.82,1.47,2.02,0,3.81-.45,5.39-1.36,1.39-.8,2.51-1.95,3.4-3.4v4.54h2.94V24.4h-3.07v13.71ZM430.48,49.77c-.74,1.34-1.74,2.38-3.03,3.12-1.28.74-2.73,1.1-4.35,1.1s-3.01-.37-4.28-1.1c-1.27-.74-2.28-1.77-3.03-3.12s-1.12-2.89-1.12-4.65.37-3.35,1.12-4.67c.75-1.33,1.76-2.36,3.03-3.09,1.27-.74,2.7-1.1,4.28-1.1s3.06.37,4.35,1.1,2.29,1.77,3.03,3.09c.74,1.33,1.1,2.88,1.1,4.67s-.37,3.31-1.1,4.65Z", "M457.87,47.22c-.53-.76-1.24-1.36-2.12-1.77s-1.85-.75-2.9-1c-1.05-.24-2.11-.45-3.16-.63-1.05-.17-2.02-.4-2.9-.67-.88-.27-1.59-.66-2.12-1.15-.53-.49-.8-1.17-.8-2.030,0-1.1.48-2,1.45-2.7.97-.71,2.47-1.06,4.52-1.06,1.15,0,2.31.15,3.46.45,1.15.3,2.23.8,3.24,1.49l1.34-2.47c-.95-.63-2.16-1.15-3.63-1.54-1.47-.39-2.94-.58-4.41-.58-1.93,0-3.57.28-4.91.84-1.34.56-2.36,1.33-3.05,2.31-.69.98-1.04,2.09-1.04,3.33s.27,2.34.8,3.11c.53.78,1.23,1.39,2.1,1.84.87.45,1.82.79,2.88,1.02,1.05.23,2.11.43,3.18.61,1.07.17,2.03.38,2.9.63.87.25,1.56.61,2.1,1.08.53.48.8,1.13.8,1.97,0,1.12-.48,2.03-1.43,2.7-.95.68-2.51,1.02-4.67,1.02-1.59,0-3.1-.25-4.54-.76-1.44-.5-2.62-1.1-3.550-1.8l-1.38,2.42c.95.81,2.26,1.48,3.94,2.01,1.67.53,3.45.8,5.32.8,1.99,0,3.68-.27,5.08-.8,1.4-.53,2.47-1.28,3.2-2.25.74-.97,1.1-2.11,1.1-3.44,0-1.24-.27-2.24-.8-3.01Z"]; /* tactileworlds.com 머리 로고(심볼 + 글자) 그대로, viewBox 약 38 17 420 45 */
/* aura-fresh + 닷 주황 */
const HUES = [[155, 227, 107], [245, 219, 168], [255, 205, 110], [255, 150, 205], [242, 96, 46]];

export function mountNet(box, opts = {}) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cv = document.createElement('canvas');
  const ctx = cv.getContext('2d');
  if (!ctx) return null;
  box.prepend(cv);
  const P = {}; for (const k in ICONS) P[k] = ICONS[k].map(d => new Path2D(d));
  const LG = LOGO.map(d => new Path2D(d));

  /* ── 짜임(세계 좌표, 판 위 x·z; 가운데 = 0,0) ── */
  const hub = { x: 0, z: 0 };
  const svc = [
    ['Image Bank', 'photo'], ['Tactile Studio', 'pencil'], ['Dot Library', 'books'], ['Dot Prep', 'school'],
    ['Dot Games', 'device-gamepad-2'], ['Dot Maps', 'map-2'], ['Dot Mate', 'tools-kitchen-2'], ['Your AI', 'sparkles'],
  ].map(([label, icon], i) => {
    const a = -Math.PI / 2 + i / 8 * Math.PI * 2 + .2;
    return { label, icon, x: Math.cos(a) * 300, z: Math.sin(a) * 210, i };
  });
  const ppl = [
    ['Learners', 'user', [0, 2, 4]], ['Parents', 'users', [2, 6]], ['Teachers', 'chalkboard', [3, 1]],
    ['Transcribers', 'braille', [2, 0]], ['Designers', 'palette', [1, 0]], ['DotPad', 'device-tablet', [7, 4, 5]],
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
    g = ctx.createLinearGradient(0, H, 0, H * .55);
    g.addColorStop(0, 'rgba(255,150,205,0)'); g.addColorStop(.45, 'rgba(255,150,205,.07)'); g.addColorStop(1, 'rgba(255,150,205,0)');
    ctx.fillStyle = g; ctx.fillRect(0, H * .55, W, H * .45);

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

    /* 4. 사람·닷 패드 — 판 위에 누운 원 + 아래 이름 */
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
        roundRect(-158, -40, 316, 80, 14); ctx.fillStyle = 'rgba(245,240,228,.97)'; ctx.fill(); ctx.shadowBlur = 0;
        ctx.save(); const ls = .62; ctx.translate(-420 * ls / 2, -45 * ls / 2); ctx.scale(ls, ls); ctx.translate(-38, -17); ctx.fillStyle = '#0b0c10'; for (const p of LG) ctx.fill(p); ctx.restore();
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
