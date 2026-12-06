/* Tactile Worlds 첫 화면 배경 — 차분한 시네마 장면 (영훈님 12/06 참고 영상: 남색 한 빛, 느린 카메라, 장면 전개 + 작은 영문 자막).
   한 장의 핀 판(닷패드 핀 격자) 위에서 다섯 장면이 이어진다. 영상 파일 없음, Canvas2D.
   1 핀 판 위로 빛 한 줄이 지나감 · 2 가장자리에서 실이 모여 TW 심볼로 · 3 서비스가 둥근 다리로 이어짐
   4 이미지 뱅크 하트가 핀으로 솟음 · 5 손끝이 닿은 듯 물결이 퍼지고 로고.
   화면 밖·탭 뒤 멈춤, 멈춤 버튼, 움직임 줄이기면 마지막 장면 한 장. */
const ICONS = {"photo":["M15 8h.01","M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12z","M3 16l5 -5c.928 -.893 2.072 -.893 3 0l5 5","M14 14l1 -1c.928 -.893 2.072 -.893 3 0l3 3"],"pencil":["M4 20h4l10.5 -10.5a2.828 2.828 0 1 0 -4 -4l-10.5 10.5v4","M13.5 6.5l4 4"],"books":["M5 4m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z","M9 4m0 1a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-2a1 1 0 0 1 -1 -1z","M5 8h4","M9 16h4","M13.803 4.56l2.184 -.53c.562 -.135 1.133 .19 1.282 .732l3.695 13.418a1.02 1.02 0 0 1 -.634 1.219l-.133 .041l-2.184 .53c-.562 .135 -1.133 -.19 -1.282 -.732l-3.695 -13.418a1.02 1.02 0 0 1 .634 -1.219l.133 -.041z","M14 9l4 -1","M16 16l3.923 -.98"],"device-gamepad-2":["M12 5h3.5a5 5 0 0 1 0 10h-5.5l-4.015 4.227a2.3 2.3 0 0 1 -3.923 -2.035l1.634 -8.173a5 5 0 0 1 4.904 -4.019h3.4z","M14 15l4.07 4.284a2.3 2.3 0 0 0 3.925 -2.023l-1.6 -8.232","M8 9v2","M7 10h2","M14 10h2"],"map-2":["M12 18.5l-3 -1.5l-6 3v-13l6 -3l6 3l6 -3v7.5","M9 4v13","M15 7v5.5","M21.121 20.121a3 3 0 1 0 -4.242 0c.418 .419 1.125 1.045 2.121 1.879c1.051 -.89 1.759 -1.516 2.121 -1.879z","M19 18v.01"],"school":["M22 9l-10 -4l-10 4l10 4l10 -4v6","M6 10.6v5.4a6 3 0 0 0 12 0v-5.4"],"tools-kitchen-2":["M19 3v12h-5c-.023 -3.681 .184 -7.406 5 -12zm0 12v6h-1v-3m-10 -14v17m-3 -17v3a3 3 0 1 0 6 0v-3"],"sparkles":["M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2zm-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6z"],"user":["M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0","M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2"],"users":["M9 7m-4 0a4 4 0 1 0 8 0a4 4 0 1 0 -8 0","M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2","M16 3.13a4 4 0 0 1 0 7.75","M21 21v-2a4 4 0 0 0 -3 -3.85"],"chalkboard":["M8 19h-3a2 2 0 0 1 -2 -2v-10a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v11a1 1 0 0 1 -1 1","M11 16m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v1a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z"],"braille":["M15 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M7 5a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M7 19a1 1 0 1 0 2 0a1 1 0 0 0 -2 0z","M16 12h.01","M8 12h.01","M16 19h.01"],"palette":["M12 21a9 9 0 0 1 0 -18c4.97 0 9 3.582 9 8c0 1.06 -.474 2.078 -1.318 2.828c-.844 .75 -1.989 1.172 -3.182 1.172h-2.5a2 2 0 0 0 -1 3.75a1.3 1.3 0 0 1 -1 2.25","M8.5 10.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0","M12.5 7.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0","M16.5 10.5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0"],"device-tablet":["M5 4a1 1 0 0 1 1 -1h12a1 1 0 0 1 1 1v16a1 1 0 0 1 -1 1h-12a1 1 0 0 1 -1 -1v-16z","M11 17a1 1 0 1 0 2 0a1 1 0 0 0 -2 0"]};
const LOGO = ["M38.3 17.05 L38.3 39.65 L55.3 39.65 L55.3 62.25 L77.9 62.25 L77.9 39.65 L83.9 39.65 L70.6 17.05 L38.3 17.05Z", "M121.8,62.25l26.7-45.2h-75.8l13.3,22.6,13.3,22.5,10.2-17-4.3-7.3,1.3-1.3c5.1,8.7,10.2,17,15.3,25.7h0Z", "M157.8 31.93 L167.49 31.93 L167.49 56.5 L174.5 56.5 L174.5 31.93 L184.19 31.93 L184.19 26.22 L157.8 26.22 L157.8 31.93Z", "M203.96,35.39c-1.96-1.67-4.71-2.51-8.26-2.51-1.850,0-3.66.25-5.45.74-1.79.49-3.32,1.18-4.59,2.08l2.42,4.71c.84-.66,1.85-1.19,3.05-1.58,1.2-.39,2.42-.58,3.650-.58,1.82,0,3.17.4,4.05,1.21.88.81,1.32,1.930,1.32,3.37h-5.36c-2.36,0-4.28.3-5.75.89-1.47.59-2.55,1.41-3.22,2.44s-1.02,2.25-1.02,3.63.35,2.52,1.04,3.59c.69,1.07,1.69,1.91,2.98,2.53,1.3.62,2.86.93,4.67.93,2.05,0,3.72-.39,5.02-1.17.88-.53,1.57-1.24,2.08-2.11v2.93h6.32v-13.28c0-3.55-.98-6.16-2.94-7.83ZM198.2,51.51c-.89.53-1.9.8-3.03.8-1.18,0-2.11-.25-2.79-.76-.68-.5-1.02-1.19-1.02-2.06,0-.78.3-1.43.89-1.95s1.68-.78,3.27-.78h4.63v2.38c-.4,1.04-1.05,1.82-1.95,2.36Z", "M221.26,39.2c.92-.52,1.96-.78,3.11-.78,1.07,0,2.06.26,2.96.78.91.52,1.67,1.33,2.27,2.42l5.23-2.81c-.87-1.9-2.21-3.37-4.02-4.39-1.82-1.02-3.95-1.54-6.4-1.54s-4.74.51-6.71,1.54c-1.96,1.02-3.5,2.44-4.61,4.24-1.11,1.8-1.67,3.87-1.67,6.21s.56,4.37,1.67,6.19c1.11,1.82,2.65,3.24,4.61,4.26,1.96,1.02,4.2,1.54,6.71,1.54s4.58-.51,6.4-1.54c1.820-1.02,3.16-2.47,4.02-4.35l-5.23-2.85c-.61,1.12-1.36,1.94-2.27,2.44-.91.5-1.9.76-2.96.76-1.15,0-2.19-.26-3.11-.78-.92-.52-1.65-1.25-2.18-2.21-.53-.95-.8-2.11-.8-3.46s.27-2.51.8-3.46c.53-.95,1.26-1.69,2.18-2.21Z", "M249.55,51.48c-.89,0-1.6-.27-2.12-.8-.52-.53-.78-1.29-.78-2.27v-9.99h5.8v-5.19h-5.8v-5.15h-6.75v5.15h-3.59v5.19h3.59v10.08c0,2.77.76,4.85,2.29,6.25,1.53,1.4,3.66,2.1,6.4,2.1,1.04,0,2.04-.12,3.01-.37.97-.24,1.8-.61,2.49-1.1l-1.82-4.76c-.75.58-1.66.87-2.72.87Z", "M261.28,22.46c-1.24,0-2.25.36-3.03,1.08-.78.72-1.17,1.62-1.17,2.68s.39,1.96,1.17,2.68c.78.72,1.79,1.08,3.03,1.08s2.29-.37,3.05-1.1,1.15-1.67,1.15-2.79c0-1.07-.39-1.94-1.17-2.62-.78-.68-1.79-1.02-3.03-1.02Z", "M257.9 33.23h6.75v23.27h-6.75Z", "M270.92 24.4h6.75v32.1h-6.75Z", "M300.79,34.33c-1.83-.97-3.89-1.45-6.16-1.45s-4.48.51-6.36,1.54c-1.88,1.02-3.35,2.44-4.43,4.24-1.08,1.8-1.62,3.87-1.62,6.21s.55,4.36,1.64,6.16c1.1,1.8,2.65,3.22,4.65,4.26,2,1.04,4.33,1.56,6.99,1.56,2.11,0,3.97-.32,5.58-.97,1.62-.65,2.96-1.58,4.02-2.79l-3.59-3.89c-.78.75-1.64,1.31-2.57,1.69-.94.38-2.03.56-3.27.56-1.38,0-2.59-.25-3.61-.76-1.02-.5-1.82-1.24-2.38-2.21-.3-.52-.52-1.1-.66-1.71h17.6c.03-.29.06-.6.09-.93.03-.33.04-.63.04-.89,0-2.51-.53-4.66-1.6-6.47-1.07-1.8-2.52-3.19-4.35-4.15ZM291.62,38.74c.88-.5,1.9-.76,3.05-.76s2.16.25,3.03.76c.87.5,1.54,1.2,2.03,2.1.32.59.53,1.26.64,1.99h-11.44c.11-.72.31-1.38.63-1.97.49-.91,1.18-1.610,2.06-2.12Z", "M342.69 52.44 L333.73 26.22 L330.79 26.22 L321.76 52.32 L313.01 26.22 L309.73 26.22 L319.94 56.5 L323.27 56.5 L332.18 30.72 L341.05 56.5 L344.42 56.5 L354.63 26.22 L351.56 26.22 L342.69 52.44Z", "M373.34,35.05c-1.74-.98-3.74-1.47-5.99-1.47s-4.2.49-5.93,1.47c-1.73.98-3.1,2.34-4.11,4.07-1.01,1.73-1.51,3.74-1.51,6.01s.5,4.25,1.51,5.99c1.01,1.75,2.39,3.12,4.13,4.11,1.74,1,3.71,1.49,5.91,1.49s4.21-.5,5.97-1.49c1.76-.99,3.14-2.36,4.13-4.11.99-1.74,1.49-3.74,1.49-5.99s-.5-4.28-1.49-6.01c-1-1.73-2.37-3.09-4.11-4.07ZM374.72,49.77c-.74,1.34-1.74,2.38-3.01,3.12-1.27.74-2.73,1.1-4.37,1.1s-3.010-.37-4.28-1.1c-1.27-.74-2.28-1.77-3.03-3.12s-1.12-2.89-1.12-4.65.37-3.35,1.12-4.67c.75-1.33,1.76-2.36,3.03-3.09,1.27-.74,2.71-1.1,4.33-1.1s3.06.37,4.33,1.1c1.27.74,2.27,1.77,3.01,3.09.74,1.33,1.1,2.88,1.1,4.67s-.37,3.31-1.1,4.65Z", "M388.15,38.23v-4.44h-2.94v22.71h3.07v-11.59c0-2.68.68-4.75,2.03-6.21,1.35-1.46,3.23-2.18,5.62-2.18.11,0,.23,0,.35.02.11.01.23.02.35.02v-2.98c-2.22,0-4.08.45-5.58,1.36-1.3.79-2.25,1.9-2.9,3.29Z", "M402.21 24.4h3.07v32.1h-3.07Z", "M431.54,38.11c-.88-1.36-1.97-2.43-3.31-3.19-1.57-.89-3.35-1.34-5.34-1.34-2.16,0-4.1.48-5.82,1.45-1.72.97-3.06,2.31-4.04,4.04-.98,1.73-1.47,3.75-1.47,6.06s.49,4.29,1.47,6.03c.98,1.75,2.33,3.11,4.04,4.09,1.72.98,3.66,1.47,5.82,1.47,2.02,0,3.81-.45,5.39-1.36,1.39-.8,2.51-1.95,3.4-3.4v4.54h2.94V24.4h-3.07v13.71ZM430.48,49.77c-.74,1.34-1.74,2.38-3.03,3.12-1.28.74-2.73,1.1-4.35,1.1s-3.01-.37-4.28-1.1c-1.27-.74-2.28-1.77-3.03-3.12s-1.12-2.89-1.12-4.65.37-3.35,1.12-4.67c.75-1.33,1.76-2.36,3.03-3.09,1.27-.74,2.7-1.1,4.28-1.1s3.06.37,4.35,1.1,2.29,1.77,3.03,3.09c.74,1.33,1.1,2.88,1.1,4.67s-.37,3.31-1.1,4.65Z", "M457.87,47.22c-.53-.76-1.24-1.36-2.12-1.77s-1.85-.75-2.9-1c-1.05-.24-2.11-.45-3.16-.63-1.05-.17-2.02-.4-2.9-.67-.88-.27-1.59-.66-2.12-1.15-.53-.49-.8-1.17-.8-2.030,0-1.1.48-2,1.45-2.7.97-.71,2.47-1.06,4.52-1.06,1.15,0,2.31.15,3.46.45,1.15.3,2.23.8,3.24,1.49l1.34-2.47c-.95-.63-2.16-1.15-3.63-1.54-1.47-.39-2.94-.58-4.41-.58-1.93,0-3.57.28-4.91.84-1.34.56-2.36,1.33-3.05,2.31-.69.98-1.04,2.09-1.04,3.33s.27,2.34.8,3.11c.53.78,1.23,1.39,2.1,1.84.87.45,1.82.79,2.88,1.02,1.05.23,2.11.43,3.18.61,1.07.17,2.03.38,2.9.63.87.25,1.56.61,2.1,1.08.53.48.8,1.13.8,1.97,0,1.12-.48,2.03-1.43,2.7-.95.68-2.51,1.02-4.67,1.02-1.59,0-3.1-.25-4.54-.76-1.44-.5-2.62-1.1-3.550-1.8l-1.38,2.42c.95.81,2.26,1.48,3.94,2.01,1.67.53,3.45.8,5.32.8,1.99,0,3.68-.27,5.08-.8,1.4-.53,2.47-1.28,3.2-2.25.74-.97,1.1-2.11,1.1-3.44,0-1.24-.27-2.24-.8-3.01Z"];
const HEART = "0000000000000080c8cccccccccc8880c8cccccccccc8800000000000000000000000080ec3791c8cccccc98313791c8cccccc9831e78c00000000000000000000fe03e83f11000010316766371100001031ef08f30e000000000000000000ff00ff0000000000000000000000000000f00ff00f000000000000000000ff08f38e00000000000000000000000080fe03f80f00000000000000000030e78c31e78c000000000000000080ec3781ec3700000000000000000000000031e78c31e78c0000000080ec3781ec370100000000000000000000000000000031e78c31e78c80ec3781ec37010000000000000000000000000000000000000031e78c313781ec370100000000000000000000000000000000000000000000003123223301000000000000000000000000";
const SCENES = [
  { a: 'WHEN LEARNING', b: 'MEETS TOUCH', cam: [-.48, 1.12, 1.30] },
  { a: 'EVERY TACTILE GRAPHIC', b: 'IN ONE PLACE', cam: [-.20, .96, 1.02] },
  { a: 'SHARED FOR FREE', b: 'MADE TOGETHER', cam: [.06, .86, .96] },
  { a: 'READ', b: 'BY FINGERTIPS', cam: [-.12, .78, 1.22] },
  { a: 'A WORLD CONNECTED', b: 'BY TOUCH', cam: [-.26, 1.0, 1.06] },
];
const DUR = 6.8, TR = 1.6, N = SCENES.length, LOOP = DUR * N;

function heartPins() {
  const g = []; for (let r = 0; r < 40; r++) g.push(new Array(60).fill(0));
  for (let i = 0; i < 300; i++) {
    const R = parseInt(HEART[i * 2], 16), L = parseInt(HEART[i * 2 + 1], 16), cx = i % 30, cy = (i / 30) | 0;
    for (let r = 0; r < 4; r++) { if (L >> r & 1) g[cy * 4 + r][cx * 2] = 1; if (R >> r & 1) g[cy * 4 + r][cx * 2 + 1] = 1; }
  }
  const s = new Set(); /* 2×2 → 핀 하나 (30×20) */
  for (let r = 0; r < 20; r++) for (let c = 0; c < 30; c++) { let v = 0; for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) v += g[r * 2 + a][c * 2 + b]; if (v >= 2) s.add((c - 15) + ',' + (r - 10)); }
  return s;
}

export function mountNet(box) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cv = document.createElement('canvas'), ctx = cv.getContext('2d');
  if (!ctx) return null;
  box.prepend(cv);
  const P = {}; for (const k in ICONS) P[k] = ICONS[k].map(d => new Path2D(d));
  const LG = LOGO.map(d => new Path2D(d)), SYM = LG.slice(0, 2);
  const HP = heartPins();
  const STEP = 22, GX = 36, GZ = 24;
  const svc = [['IMAGE BANK', 'photo'], ['STUDIO', 'pencil'], ['LIBRARY', 'books'], ['PREP', 'school'], ['GAMES', 'device-gamepad-2'], ['MAPS', 'map-2'], ['MATE', 'tools-kitchen-2'], ['YOUR AI', 'sparkles']]
    .map(([label, icon], i) => { const a = -Math.PI / 2 + i / 8 * Math.PI * 2 + .2; return { label, icon, x: Math.cos(a) * 310, z: Math.sin(a) * 220, i }; });
  /* 실: 큰 타원 가장자리 → 가운데 */
  const threads = []; for (let i = 0; i < 56; i++) { const a = i / 56 * Math.PI * 2 + (i % 3) * .03, r = 820 + (i * 37 % 120); threads.push({ x: Math.cos(a) * r, z: Math.sin(a) * r * .72, bend: ((i * 53) % 21 - 10) / 10, sp: .18 + (i * 29 % 10) / 60, ph: (i * 0.137) % 1 }); }

  let W = 0, H = 0, dpr = 1, mobile = false;
  function size() { dpr = Math.min(2, devicePixelRatio || 1); W = box.clientWidth; H = box.clientHeight; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cv.style.width = W + 'px'; cv.style.height = H + 'px'; mobile = W < 760; }
  size(); addEventListener('resize', () => { size(); if (!running) draw(); });

  /* 카메라 */
  let yaw = 0, pitch = 1, zoom = 1, cx = 0, cy = 0; const F = 1600;
  function P2(x, z, h = 0) {
    const cY = Math.cos(yaw), sY = Math.sin(yaw), cP = Math.cos(pitch), sP = Math.sin(pitch);
    const x1 = x * cY - z * sY, z1 = x * sY + z * cY, s = zoom * F / (F - z1 * sP * .8);
    return { x: cx + x1 * s, y: cy + z1 * cP * s - h * sP * s, s };
  }
  function affine(x, z, h = 0) { const o = P2(x, z, h), a = P2(x + 1, z, h), b = P2(x, z + 1, h); return [a.x - o.x, a.y - o.y, b.x - o.x, b.y - o.y, o.x, o.y]; }
  const sm = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);
  const ease = u => u <= 0 ? 0 : u >= 1 ? 1 : 1 - Math.pow(1 - u, 3);
  /* 장면 무게: 들어올 때·나갈 때 TR 동안 겹침 */
  function weights(T) {
    const t = ((T % LOOP) + LOOP) % LOOP, k = Math.floor(t / DUR), f = t - k * DUR, w = new Array(N).fill(0), loc = new Array(N).fill(0);
    w[k] = 1; loc[k] = f;
    if (f > DUR - TR) { const u = sm((f - (DUR - TR)) / TR), n = (k + 1) % N; w[k] = 1 - u; w[n] = u; loc[n] = f - DUR; }
    return { w, loc, k };
  }
  function camera(T, wt) {
    let y = 0, p = 0, z = 0;
    wt.w.forEach((w, i) => { if (!w) return; const c = SCENES[i].cam, drift = wt.loc[i] / DUR; y += w * (c[0] + drift * .08); p += w * (c[1] - drift * .03); z += w * (c[2] + drift * .05); });
    yaw = y; pitch = p; zoom = z * (mobile ? Math.min(W / 900, H / 1300) : Math.min(W / 1650, H / 900));
    cx = mobile ? W * .5 : W * .64; cy = mobile ? H * .32 : H * .46;
  }

  const blue = (a) => `rgba(120,150,255,${a})`;
  function roundRect(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
  function setT(m) { ctx.setTransform(m[0] * dpr, m[1] * dpr, m[2] * dpr, m[3] * dpr, m[4] * dpr, m[5] * dpr); }

  let t = 0;
  function draw() {
    const T = reduce ? DUR * 4 + 4.5 : t, wt = weights(T), w = wt.w, L = wt.loc;
    camera(T, wt);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalCompositeOperation = 'source-over';
    let g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#060a1c'); g.addColorStop(.6, '#05081a'); g.addColorStop(1, '#05060a');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    const hp = P2(0, 0);
    g = ctx.createRadialGradient(hp.x, hp.y, 0, hp.x, hp.y, Math.max(W, H) * .6);
    g.addColorStop(0, 'rgba(60,95,255,.16)'); g.addColorStop(.5, 'rgba(40,60,200,.05)'); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    /* 위쪽 옅은 빛 띠(참고 영상의 윗가장자리 빛) */
    g = ctx.createLinearGradient(0, 0, 0, H * .25); g.addColorStop(0, 'rgba(90,120,255,.10)'); g.addColorStop(1, 'rgba(90,120,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H * .25);

    /* 장면별 핀 높이 */
    const scanX = -900 + ((L[0] + 1.6) / (DUR + 1.6)) * 1800;
    const heartU = L[3] > 0 ? ease((L[3] - .4) / 2.6) : 0;
    const ripT = L[4] > 0 ? L[4] : 0;
    ctx.globalCompositeOperation = 'lighter';
    for (let gz = -GZ; gz <= GZ; gz++) for (let gx = -GX; gx <= GX; gx++) {
      const x = gx * STEP, z = gz * STEP, r = Math.hypot(x, z * 1.35), edge = sm(1 - r / 900); if (edge <= 0) continue;
      let lift = 0, hi = 0;
      if (w[0]) { const d = Math.abs(x * .8 + z * .6 - scanX); if (d < 90) { const v = (1 - d / 90); lift += v * v * .8 * w[0]; hi += v * v * w[0]; } }
      if (w[3] && HP.has(Math.round(x / STEP) + ',' + Math.round(z / STEP))) { const row = (z / STEP + 10) / 20, u = sm((heartU * 1.4 - row * .4)); lift += u * 1.2 * w[3]; hi += u * w[3]; }
      if (w[4]) { for (let k = 0; k < 3; k++) { const rr = (ripT - .3 - k * 1.2) * 200; if (rr <= 0) continue; const d = Math.abs(r - rr); if (d < 60) { const v = (1 - d / 60) * Math.max(0, 1 - rr / 1000); lift += v * 1.1 * w[4]; hi += v * 1.3 * w[4]; } } }
      const p = P2(x, z, lift * 12), a = (.2 + hi * .7) * edge, rr = Math.max(.7, 1.15 * p.s / Math.max(.4, zoom) * Math.min(1.2, zoom * 1.2)) * (1 + hi * .5);
      ctx.fillStyle = hi > .05 ? `rgba(${160 + hi * 80 | 0},${185 + hi * 60 | 0},255,${Math.min(1, a + .08)})` : `rgba(95,120,205,${a})`;
      ctx.fillRect(p.x - rr, p.y - rr * .62, rr * 2, rr * 1.24);
    }

    /* 2 실 — 가장자리에서 가운데로 모임 */
    if (w[1] > .01) {
      const grow = ease((L[1] + .3) / 2.4);
      for (const th of threads) {
        const pts = []; for (let k = 0; k <= 30; k++) { const u = k / 30 * grow, v = 1 - u; const mx = th.x * .5 - th.z * th.bend * .25, mz = th.z * .5 + th.x * th.bend * .25; pts.push(P2(v * v * th.x + 2 * v * u * mx, v * v * th.z + 2 * v * u * mz, Math.sin(u * Math.PI) * 30)); }
        ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q.x, q.y) : ctx.moveTo(q.x, q.y));
        ctx.strokeStyle = blue(.16 * w[1]); ctx.lineWidth = .8; ctx.stroke();
        /* 실을 타고 들어가는 빛 */
        const u = ((T * th.sp + th.ph) % 1), i0 = Math.floor(u * 30 * grow); const q = pts[Math.min(pts.length - 1, i0)];
        if (q) { const rg = ctx.createRadialGradient(q.x, q.y, 0, q.x, q.y, 7); rg.addColorStop(0, `rgba(200,215,255,${.75 * w[1]})`); rg.addColorStop(1, 'rgba(120,150,255,0)'); ctx.fillStyle = rg; ctx.fillRect(q.x - 7, q.y - 7, 14, 14); }
      }
    }

    /* 3 서비스 — 둥근 다리 */
    if (w[2] > .01) {
      svc.forEach((s, i) => {
        const u = ease((L[2] - .2 - i * .12) / 1.2); if (u <= 0) return;
        const pts = []; for (let k = 0; k <= 32; k++) { const f = k / 32 * u; pts.push(P2(s.x * f, s.z * f, Math.sin(f * Math.PI) * 70)); }
        ctx.beginPath(); pts.forEach((q, j) => j ? ctx.lineTo(q.x, q.y) : ctx.moveTo(q.x, q.y)); ctx.strokeStyle = blue(.4 * w[2]); ctx.lineWidth = 1; ctx.stroke();
        const f = ((T * .32 + i * .21) % 1), q = pts[Math.round(f * 32 * u)];
        if (q && u >= 1) { ctx.fillStyle = `rgba(225,232,255,${.9 * w[2]})`; ctx.beginPath(); ctx.arc(q.x, q.y, 1.8, 0, 7); ctx.fill(); }
      });
    }
    ctx.globalCompositeOperation = 'source-over';

    /* 서비스 원 + 이름 */
    if (w[2] > .01) svc.forEach((s, i) => {
      const u = ease((L[2] - .6 - i * .12) / .9); if (u <= 0) return; const a = u * w[2];
      const m = affine(s.x, s.z, 2); ctx.save(); setT(m); ctx.globalAlpha = a;
      ctx.beginPath(); ctx.arc(0, 0, 30, 0, 7); ctx.fillStyle = 'rgba(20,30,70,.85)'; ctx.fill(); ctx.strokeStyle = blue(.7); ctx.lineWidth = 1.2; ctx.stroke();
      ctx.beginPath(); ctx.arc(0, 0, 40, 0, 7); ctx.strokeStyle = blue(.18); ctx.lineWidth = 1; ctx.stroke();
      ctx.translate(-12 * 1.1, -12 * 1.1); ctx.scale(1.1, 1.1); ctx.strokeStyle = 'rgba(215,225,255,.95)'; ctx.lineWidth = 1.6; ctx.lineCap = ctx.lineJoin = 'round'; for (const p of P[s.icon] || []) ctx.stroke(p);
      ctx.restore();
      const lp = P2(s.x, s.z + 62); ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = a * .8; ctx.fillStyle = '#c9d4ff';
      ctx.font = `600 ${mobile ? 9 : 11}px "Space Grotesk", Pretendard, sans-serif`; ctx.letterSpacing = '0.18em'; ctx.textAlign = 'center'; ctx.fillText(s.label, lp.x, lp.y); ctx.restore();
    });

    /* 가운데 TW 심볼 판 (2·3장면) */
    const hubW = Math.max(w[1] * ease((L[1] - 1.4) / 1.2), w[2]);
    if (hubW > .01) {
      const m = affine(0, 0, 10); ctx.save(); setT(m); ctx.globalAlpha = hubW;
      ctx.shadowColor = 'rgba(90,130,255,.9)'; ctx.shadowBlur = 40 * zoom;
      roundRect(-62, -62, 124, 124, 18); ctx.fillStyle = 'rgba(28,44,120,.75)'; ctx.fill(); ctx.shadowBlur = 0;
      ctx.strokeStyle = 'rgba(170,190,255,.75)'; ctx.lineWidth = 1.2; ctx.stroke();
      roundRect(-50, -50, 100, 100, 12); ctx.strokeStyle = 'rgba(170,190,255,.22)'; ctx.stroke();
      ctx.translate(-42, -20); ctx.scale(.75, .75); ctx.translate(-38, -17); ctx.fillStyle = 'rgba(240,244,255,.96)'; for (const p of SYM) ctx.fill(p);
      ctx.restore();
    }

    /* 5 로고 — 화면에 똑바로 */
    if (w[4] > .01) {
      const u = ease((L[4] - 1.2) / 1.6) * w[4];
      if (u > 0) { const q = P2(0, 0, 40), ls = (mobile ? .42 : .56) * Math.min(1.2, zoom * 1.1); ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = u;
        ctx.translate(q.x - 420 * ls / 2, q.y - 45 * ls / 2 - (1 - u) * 10); ctx.scale(ls, ls); ctx.translate(-38, -17);
        ctx.shadowColor = 'rgba(110,150,255,.8)'; ctx.shadowBlur = 30; ctx.fillStyle = '#f2f5ff'; for (const p of LG) ctx.fill(p); ctx.restore(); }
    }

    /* 자막 — 가운데 대상 양옆에 작게, 앞말 다음 뒷말 */
    ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.font = `600 ${mobile ? 11 : 13}px "Space Grotesk", Pretendard, sans-serif`; ctx.letterSpacing = '0.24em'; ctx.textBaseline = 'middle';
    const capY = SCENES.map((_, i) => i === 4 ? P2(0, 0, 40).y + (mobile ? 40 : 54) : mobile ? H * .12 : i === 2 ? P2(0, -330, 0).y - 40 : P2(0, 0, 0).y);
    w.forEach((wi, i) => {
      if (wi < .01) return; const s = SCENES[i], f = L[i];
      const a1 = ease((f - .5) / .8) * wi, a2 = ease((f - 1.5) / .8) * wi, gap = i === 3 ? 230 * Math.min(1, zoom * 1.4) : i === 4 ? 0 : 120;
      if (mobile || i === 4 || i === 2) { ctx.textAlign = 'center'; ctx.fillStyle = `rgba(232,238,255,${a1 * .95})`; ctx.fillText(s.a, cx, capY[i]); ctx.fillStyle = `rgba(180,195,255,${a2 * .75})`; ctx.fillText(s.b, cx, capY[i] + 22); }
      else { const y = capY[i] - (i === 3 ? 0 : 0); ctx.textAlign = 'right'; ctx.fillStyle = `rgba(232,238,255,${a1 * .95})`; ctx.fillText(s.a, cx - gap, y); ctx.textAlign = 'left'; ctx.fillStyle = `rgba(180,195,255,${a2 * .7})`; ctx.fillText(s.b, cx + gap, y); }
    });
    ctx.restore();
  }

  let t0 = performance.now(), tPause = 0, raf = 0, running = false, paused = false, vis = false;
  function loop(now) { t = (now - t0) / 1000; draw(); if (running) raf = requestAnimationFrame(loop); }
  function start() { if (running || paused || reduce || !vis) return; running = true; t0 = performance.now() - tPause * 1000; raf = requestAnimationFrame(loop); }
  function stop() { if (running) tPause = t; running = false; cancelAnimationFrame(raf); }
  new IntersectionObserver(es => es.forEach(e => { vis = e.isIntersecting; vis ? start() : stop(); }), { threshold: .05 }).observe(box);
  document.addEventListener('visibilitychange', () => document.hidden ? stop() : start());
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => { if (!running) draw(); });
  draw();
  return { pause() { paused = true; stop(); }, play() { paused = false; start(); }, get paused() { return paused; } };
}
