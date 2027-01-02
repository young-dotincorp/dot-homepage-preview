/* Tactile Worlds 첫 화면 배경 — TwelveLabs Jockey 첫 화면 짜임을 우리 내용으로.
   어두운 아이소메트릭 장면: 긴 트랙 위에 촉각 그래픽 카드(택타일 이미지 뱅크 실제 핀 데이터)가 깔려 있고,
   빛 알갱이로 된 그림(고양이 → 하트 → 나비, 역시 실제 핀 데이터)이 트랙을 따라 달린다.
   지나간 자리의 카드는 핀처럼 솟고 색이 켜진다. 끝에는 선으로 그린 닷 패드.
   영상 파일이 아니라 three.js 로 그 자리에서 그린다(선명 · 가벼움 · 문구·그림 교체 쉬움).
   화면 밖이면 멈춤 · 멈춤 버튼 · 움직임 줄이기면 한 장면에서 정지. */
import * as THREE from './three.module.min.js';

const PINS = {
  cat: "0000000000000000000000000000000000cccc08000080cc0c00000000000000000000000000000000000000000000ff30e7ccec37f10f00000000000000000000c07e3367e68c000000000000ff80ec8ceccef00f000000000000000000001073e68c00ff000000888888ff0c31013113f80f00000000000000000000000000ff00ffc86e3713111173ffefeeee7e130000000000000000000000000000ff007313000000000000001111f10f000000000000000000000000000000ff000000000000000000808c00f00f000000000000000000000000000000ff00000000000000c86e37ff00f00f000000000000000000000000000000f70c00000000007277e60cff00f00f00000000000000000000000000000010332222222222222232033322320300000000000000",
  heart: "0000000000000080c8cccccccccc8880c8cccccccccc8800000000000000000000000080ec3791c8cccccc98313791c8cccccc9831e78c00000000000000000000fe03e83f11000010316766371100001031ef08f30e000000000000000000ff00ff0000000000000000000000000000f00ff00f000000000000000000ff08f38e00000000000000000000000080fe03f80f00000000000000000030e78c31e78c000000000000000080ec3781ec3700000000000000000000000031e78c31e78c0000000080ec3781ec370100000000000000000000000000000031e78c31e78c80ec3781ec37010000000000000000000000000000000000000031e78c313781ec370100000000000000000000000000000000000000000000003123223301000000000000000000000000",
  fly: "00000088cccc8c88000000000000000000000000000088c8cccc880000000000209f9eb9c655f7ce8c3047080000807c03c8ec7f55ec9bebff000000000000710eee7c8c001073e70c300cc013c0fe370100c8c7eee00700000000000000effefe111123c61873ce2ff2ec37814c321191efcbff0000000000000000718e9e111121223263b41ff15b362322121111ebe80300000000000000000011fbf7bf7f7733dbf54ff45f393377bffbffbf0100000000000000000000f06f9b7cccc436c1f2affa6f18e2cc7cc6f9f1040000000000000000000000ef57e6891e809e3e4ff4e7eb00c7f874f5ff00000000000000000000000010f7ffe3ebdb3600311300e3a9bf7cfd7e01000000000000000000000000000010311301000000000000103113010000000000000000",
  cat2: "000000000000cccccc8c0000000000000000000088cccccc0800000000000000000000f01f808c3973ce6e6666666666ce7e13898c10ff00000000000000000000f00ff01f73cecc6e66373367e6cccc7e13ff00ff00000000000000000000f00ff00f00000000000000000000000000ff00ff00000000000000000000f00ff00f0000ffffff0000f0ffff0e0000ff00ff00000000000000000000f00ff08f8888989901eeee3e9199888888ff00ff000000000000000000e0bf890011999999ff00737703f09f9999190190fb0f0000000000000000001171cf18737f3733fb0f00ff3b33777f13c87f110100000000000000000000ec370188882077f7ccccfc772780881833e70c0000000000000000000000333333133133222222222222323311332333030000000000"
};
function grid(h) { const g = []; for (let r = 0; r < 40; r++) g.push(new Uint8Array(60));
  for (let i = 0; i < 300; i++) { const R = parseInt(h[i * 2], 16), L = parseInt(h[i * 2 + 1], 16), cx = i % 30, cy = (i / 30) | 0;
    for (let r = 0; r < 4; r++) { if (L >> r & 1) g[cy * 4 + r][cx * 2] = 1; if (R >> r & 1) g[cy * 4 + r][cx * 2 + 1] = 1; } } return g; }
function parabola() { const g = []; for (let r = 0; r < 40; r++) g.push(new Uint8Array(60)); for (let c = 2; c < 58; c++) g[26][c] = 1; for (let r = 2; r < 38; r++) g[r][30] = 1;
  for (let px = 4; px <= 56; px += .25) { const x = (px - 30) / 4.2, py = Math.round(26 - (x * x - 2) * 4.2); if (py >= 1 && py < 39) g[py][Math.round(px)] = 1; } return g; }
const SYM = 'M38.3,17.05V39.65H55.3V62.25H77.9V39.65H83.9L70.6,17.05ZM121.8,62.25l26.7-45.2h-75.8l13.3,22.6,13.3,22.5,10.2-17-4.3-7.3,1.3-1.3c5.1,8.7,10.2,17,15.3,25.7h0Z';
function symGrid() { const c = document.createElement('canvas'); c.width = 60; c.height = 40; const x = c.getContext('2d'); x.translate(1.5, 8.2); x.scale(.52, .52); x.translate(-38.3, -17); x.fill(new Path2D(SYM)); const d = x.getImageData(0, 0, 60, 40).data, g = []; for (let r = 0; r < 40; r++) { g.push(new Uint8Array(60)); for (let k = 0; k < 60; k++) g[r][k] = d[(r * 60 + k) * 4 + 3] > 110 ? 1 : 0; } return g; }
const G = { cat: grid(PINS.cat), heart: grid(PINS.heart), fly: grid(PINS.fly), cat2: grid(PINS.cat2), graph: parabola() };
G.sym = symGrid();
const pts = g => { const o = []; for (let r = 0; r < 40; r++) for (let c = 0; c < 60; c++) if (g[r][c]) o.push([c, r]); return o; };

export function mountHero(box, opts = {}) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, powerPreference: 'high-performance' }); } catch (e) { box.classList.add('no-gl'); return null; }
  const dpr = Math.min(2, devicePixelRatio || 1);
  renderer.setPixelRatio(dpr);
  renderer.setClearColor(0x17191b, 1);
  box.prepend(renderer.domElement);
  const scene = new THREE.Scene();

  /* ── 카드 그림 모음(4×4 칸): 어두운 카드 + 회색 핀 ── */
  const AT = 4, CS = 256, atlasC = document.createElement('canvas'); atlasC.width = atlasC.height = AT * CS;
  const ax = atlasC.getContext('2d'); ax.fillStyle = '#000'; ax.fillRect(0, 0, AT * CS, AT * CS);
  const cards = [G.cat, G.heart, G.fly, G.cat2, G.graph];
  for (let k = 0; k < AT * AT; k++) {
    const ox = (k % AT) * CS, oy = ((k / AT) | 0) * CS, g = cards[k % cards.length], flip = k >= cards.length && k % 2;
    ax.fillStyle = 'rgb(0,90,0)'; ax.fillRect(ox + 6, oy + 6, CS - 12, CS - 12);             /* g = 카드 판 */
    ax.fillStyle = 'rgb(0,255,0)'; ax.strokeStyle = 'rgb(0,255,0)'; ax.lineWidth = 3; ax.strokeRect(ox + 8, oy + 8, CS - 16, CS - 16); /* 테두리 */
    const p = (CS - 40) / 60;
    for (let r = 0; r < 40; r++) for (let c = 0; c < 60; c++) {
      const on = g[r][flip ? 59 - c : c]; ax.fillStyle = on ? 'rgb(255,90,0)' : 'rgb(70,90,0)';
      ax.beginPath(); ax.arc(ox + 20 + c * p + p / 2, oy + 20 + (CS - 40 - 40 * p) / 2 + r * p + p / 2, on ? p * .38 : p * .16, 0, 6.283); ax.fill(); }
  }
  const atlas = new THREE.CanvasTexture(atlasC); atlas.anisotropy = 4; atlas.colorSpace = THREE.NoColorSpace;

  /* ── 트랙 위 카드 ── */
  const COLS = 70, ROWS = 6, SX = 3.9, SZ = 2.9, X0 = -10;
  const N = COLS * ROWS;
  const cardGeo = new THREE.PlaneGeometry(3.4, 2.4); cardGeo.rotateX(-Math.PI / 2);
  const aCell = new Float32Array(N * 2), aLit = new Float32Array(N), aTint = new Float32Array(N * 3);
  const PAL = [[0.61, 0.89, 0.42], [1.0, 0.83, 0.42], [1.0, 0.56, 0.82], [0.95, 0.36, 0.17], [0.78, 0.62, 1.0]];
  const base = [];
  for (let i = 0; i < N; i++) { const c = i % COLS, r = (i / COLS) | 0, k = (c * 7 + r * 5 + ((c * r) % 3)) % (AT * AT);
    aCell[i * 2] = (k % AT) / AT; aCell[i * 2 + 1] = 1 - (((k / AT) | 0) + 1) / AT;
    const t = PAL[(c + r * 2) % PAL.length]; aTint.set(t, i * 3);
    base.push({ x: X0 + c * SX, z: (r - (ROWS - 1) / 2) * SZ, lit: 0, h: 0 }); }
  cardGeo.setAttribute('aCell', new THREE.InstancedBufferAttribute(aCell, 2));
  const litAttr = new THREE.InstancedBufferAttribute(aLit, 1); litAttr.setUsage(THREE.DynamicDrawUsage); cardGeo.setAttribute('aLit', litAttr);
  cardGeo.setAttribute('aTint', new THREE.InstancedBufferAttribute(aTint, 3));
  const cardMat = new THREE.ShaderMaterial({
    uniforms: { atlas: { value: atlas } },
    vertexShader: `attribute vec2 aCell; attribute float aLit; attribute vec3 aTint; varying vec2 vUv; varying float vLit; varying vec3 vTint;
      void main(){ vUv = uv / ${AT}.0 + aCell; vLit = aLit; vTint = aTint; gl_Position = projectionMatrix * viewMatrix * modelMatrix * instanceMatrix * vec4(position,1.0); }`,
    fragmentShader: `uniform sampler2D atlas; varying vec2 vUv; varying float vLit; varying vec3 vTint;
      void main(){ vec4 t = texture2D(atlas, vUv); float card = t.g; float pin = t.r; if(card < .05) discard;
        vec3 dark = vec3(.13,.145,.155) + vec3(.12) * smoothstep(.5,1.,card) + vec3(.30) * pin;
        vec3 lit = vTint * (.30 + .9 * pin) + vec3(.10) * smoothstep(.5,1.,card);
        gl_FragColor = vec4(mix(dark, lit, vLit), 1.0); }`
  });
  const cardMesh = new THREE.InstancedMesh(cardGeo, cardMat, N);
  const M = new THREE.Matrix4();
  base.forEach((b, i) => { M.makeTranslation(b.x, 0.05, b.z); cardMesh.setMatrixAt(i, M); });
  scene.add(cardMesh);

  /* ── 선: 바닥 판 · 난간 · 기둥 ── */
  const lineMat = new THREE.LineBasicMaterial({ color: 0x3d4245 });
  const quiet = new THREE.LineBasicMaterial({ color: 0x2b2f32 });
  const seg = [];
  const L = X0 - 4, R = X0 + COLS * SX + 4, zA = -(ROWS / 2) * SZ - 1.2, zB = (ROWS / 2) * SZ + 1.2;
  const addLine = (a, b) => seg.push(a[0], a[1], a[2], b[0], b[1], b[2]);
  [zA, zB].forEach(z => { addLine([L, 0, z], [R, 0, z]); addLine([L, 1.6, z + (z < 0 ? -1 : 1)], [R, 1.6, z + (z < 0 ? -1 : 1)]); addLine([L, 1.1, z + (z < 0 ? -1 : 1)], [R, 1.1, z + (z < 0 ? -1 : 1)]);
    for (let x = L; x <= R; x += 7) addLine([x, 0, z + (z < 0 ? -1 : 1)], [x, 1.9, z + (z < 0 ? -1 : 1)]); });
  const segGeo = new THREE.BufferGeometry(); segGeo.setAttribute('position', new THREE.Float32BufferAttribute(seg, 3));
  scene.add(new THREE.LineSegments(segGeo, lineMat));
  /* 바닥 — 트랙 양옆 더 넓은 판과 판 사이 선(어둡게) */
  const fl = [];
  for (let k = -3; k <= 3; k++) { if (k === 0) continue; const z = k * 9; fl.push(L - 40, -0.01, z, R + 40, -0.01, z); }
  for (let x = L - 40; x <= R + 40; x += 18) fl.push(x, -0.01, -30, x, -0.01, 30);
  const flGeo = new THREE.BufferGeometry(); flGeo.setAttribute('position', new THREE.Float32BufferAttribute(fl, 3));
  scene.add(new THREE.LineSegments(flGeo, quiet));

  /* ── 사람(선으로 그린 학습자·교사) — 난간 바깥 ── */
  const ppl = new THREE.Group(), body = new THREE.CylinderGeometry(.42, .5, 2.4, 10), head = new THREE.SphereGeometry(.42, 12, 10);
  const pMat = new THREE.MeshBasicMaterial({ color: 0x1e2123 }), eMat = new THREE.LineBasicMaterial({ color: 0x4a5053 });
  const be = new THREE.EdgesGeometry(body, 30), he = new THREE.EdgesGeometry(head, 40);
  const spots = [[6, 1], [9, 1], [19, 1], [33, -1], [36, -1], [52, 1], [70, -1], [74, -1], [88, 1], [104, -1], [120, 1], [124, 1], [150, -1], [176, 1], [180, 1], [205, -1], [232, 1], [258, -1]];
  spots.forEach(([x, s], i) => { const g = new THREE.Group(); const z = s > 0 ? zB + 3 + (i % 3) : zA - 3 - (i % 3);
    const b = new THREE.Mesh(body, pMat); b.position.y = 1.2; const h = new THREE.Mesh(head, pMat); h.position.y = 2.85;
    const bl = new THREE.LineSegments(be, eMat); bl.position.y = 1.2; const hl = new THREE.LineSegments(he, eMat); hl.position.y = 2.85;
    g.add(b, h, bl, hl); g.position.set(X0 + x, 0, z); ppl.add(g); });
  scene.add(ppl);

  /* ── 간판 — 트랙 시작 «Tactile Worlds» ── */
  const signC = document.createElement('canvas'); signC.width = 1400; signC.height = 360; const sx = signC.getContext('2d');
  sx.fillStyle = '#0d0f10'; sx.fillRect(0, 0, 1400, 360); sx.fillStyle = '#f3f4f2'; sx.font = '500 168px "Space Grotesk", Inter, Pretendard, sans-serif'; sx.textBaseline = 'middle'; sx.fillText('Tactile Worlds', 248, 186);
  sx.save(); sx.translate(70, 152); sx.scale(1.25, 1.25); sx.translate(-38.3, -17); sx.fillStyle = '#f3f4f2'; sx.fill(new Path2D(SYM)); sx.restore();
  const signTex = new THREE.CanvasTexture(signC); signTex.colorSpace = THREE.SRGBColorSpace; signTex.anisotropy = 4;
  const sign = new THREE.Group();
  const signBox = new THREE.Mesh(new THREE.BoxGeometry(28, 7.6, .8), new THREE.MeshBasicMaterial({ color: 0x111314 }));
  const face = new THREE.Mesh(new THREE.PlaneGeometry(27, 6.9), new THREE.MeshBasicMaterial({ map: signTex })); face.position.z = .41;
  sign.add(signBox, face, new THREE.LineSegments(new THREE.EdgesGeometry(signBox.geometry), lineMat));
  [-10, 10].forEach(x => { const leg = new THREE.Mesh(new THREE.BoxGeometry(.6, 6, .6), pMat); leg.position.set(x, -6.6, 0); sign.add(leg, new THREE.LineSegments(new THREE.EdgesGeometry(leg.geometry), lineMat).translateX(x).translateY(-6.6)); });
  sign.position.set(X0 + 2, 9.6, zA - 9); sign.rotation.y = Math.PI / 2 - 0.0; scene.add(sign);
  sign.rotation.y = 0.0;

  /* ── 선으로 그린 닷 패드(트랙 끝) — 핀 화면 + 점자 한 줄 ── */
  const pad = new THREE.Group(), PW = 26, PD = 18;
  const slab = new THREE.Mesh(new THREE.BoxGeometry(PW, 1.4, PD), new THREE.MeshBasicMaterial({ color: 0x1c1f21 }));
  pad.add(slab, new THREE.LineSegments(new THREE.EdgesGeometry(slab.geometry), lineMat));
  const padPins = [], pinGeo = new THREE.CylinderGeometry(.12, .12, .5, 6), pinOff = new THREE.MeshBasicMaterial({ color: 0x3a3f42 });
  const PIN_ON = new THREE.Color(0xf3f4f2), PIN_OFF = new THREE.Color(0x3a3f42);
  const pinMesh = new THREE.InstancedMesh(pinGeo, new THREE.MeshBasicMaterial({ color: 0xffffff }), 60 * 40);
  for (let r = 0; r < 40; r++) for (let c = 0; c < 60; c++) { const i = r * 60 + c; M.makeTranslation(-PW / 2 + 1.4 + c * .39, .75, -PD / 2 + 1.3 + r * .32); pinMesh.setMatrixAt(i, M); pinMesh.setColorAt(i, PIN_OFF); padPins.push({ r, c }); }
  pad.add(pinMesh);
  for (let k = 0; k < 4; k++) { const key = new THREE.Mesh(new THREE.BoxGeometry(2.4, .3, 1), pinOff); key.position.set(-6 + k * 4, .8, PD / 2 - 1.6); pad.add(key); }
  pad.position.set(X0 + COLS * SX + 18, 0, 0); scene.add(pad);

  /* ── 빛 알갱이 그림 ── */
  const P = 1900, ORDER = [G.heart, G.fly, G.sym], shapes = ORDER.map(pts);
  const pPos = new Float32Array(P * 3), pCol = new Float32Array(P * 3), seed = new Float32Array(P);
  const grad = [new THREE.Color(0x9be36b), new THREE.Color(0xffd36b), new THREE.Color(0xff8fd0), new THREE.Color(0xf15b2b)];
  for (let i = 0; i < P; i++) seed[i] = Math.random();
  const pGeo = new THREE.BufferGeometry(); pGeo.setAttribute('position', new THREE.BufferAttribute(pPos, 3)); pGeo.setAttribute('color', new THREE.BufferAttribute(pCol, 3));
  const dotTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.35, 'rgba(255,255,255,.6)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const pMat2 = new THREE.PointsMaterial({ size: 3.6, map: dotTex, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: false });
  pMat2.depthTest = false; const cloud = new THREE.Points(pGeo, pMat2); cloud.frustumCulled = false; cloud.renderOrder = 10; scene.add(cloud);
  /* 꼬리 불꽃 */
  const T = 1400, tPos = new Float32Array(T * 3), tCol = new Float32Array(T * 3), tVel = new Float32Array(T * 3), tLife = new Float32Array(T);
  const tGeo = new THREE.BufferGeometry(); tGeo.setAttribute('position', new THREE.BufferAttribute(tPos, 3)); tGeo.setAttribute('color', new THREE.BufferAttribute(tCol, 3));
  const trail = new THREE.Points(tGeo, new THREE.PointsMaterial({ size: 2.4, map: dotTex, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: false })); trail.frustumCulled = false; scene.add(trail);
  let tHead = 0;

  /* ── 카메라(아이소메트릭) — 천천히 돌고 다가갔다 물러남 ── */
  const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, -500, 500);
  const look = new THREE.Vector3(), camDir = new THREE.Vector3();
  let W = 1, H = 1, mobile = false;
  function size() { W = box.clientWidth; H = box.clientHeight; mobile = W < 700; renderer.setSize(W, H, false); }
  function frustum(vh) { const a = W / H; cam.left = -vh * a / 2; cam.right = vh * a / 2; cam.top = vh / 2; cam.bottom = -vh / 2; cam.updateProjectionMatrix(); }
  size(); addEventListener('resize', size);

  /* ── 움직임 ── */
  const SPEED = 7.5, TRACK = COLS * SX + 24, SHAPE_T = 5.2;
  const tmp = new THREE.Vector3(), right = new THREE.Vector3(), up = new THREE.Vector3(), fwd = new THREE.Vector3(), fig = new THREE.Vector3();
  let t = 0, last = performance.now(), running = false, raf = 0, paused = false;
  function frame(now) {
    const dt = Math.min(.05, (now - last) / 1000); last = now; t += dt; step(t, dt); renderer.render(scene, cam);
    if (running) raf = requestAnimationFrame(frame);
  }
  const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  function step(t, dt) {
    const s = X0 - 4 + (t * SPEED) % TRACK;
    /* 그림이 나는 길 — 트랙을 가로질러 S 자로, 위아래로 출렁 */
    fig.set(s, 8.2 + Math.sin(t * 1.25) * 1.1, Math.sin(t * .42) * 5.2);
    /* 카메라: 방위각·높이·확대가 천천히 바뀜 */
    const az = -2.48 + Math.sin(t * .11) * .3, el = .66 + Math.sin(t * .07 + 1) * .08, vh = (mobile ? 46 : 36) + Math.sin(t * .09) * 4.5;
    camDir.set(Math.cos(az) * Math.cos(el), Math.sin(el), -Math.sin(az) * Math.cos(el)).normalize();
    frustum(vh);
    cam.position.copy(fig).addScaledVector(camDir, 100); cam.lookAt(fig); cam.updateMatrixWorld();
    right.setFromMatrixColumn(cam.matrixWorld, 0); up.setFromMatrixColumn(cam.matrixWorld, 1);
    /* 그림을 화면 오른쪽 위 1/3 에 고정 — 제목(왼쪽 아래)과 겹치지 않게 */
    const fw = vh * W / H, ox = mobile ? 0 : fw * .2, oy = mobile ? vh * .2 : vh * .1;
    look.copy(fig).addScaledVector(right, -ox).addScaledVector(up, -oy);
    cam.position.copy(look).addScaledVector(camDir, 100); cam.lookAt(look);
    /* 카드: 그림 아래를 지난 자리 켜짐 + 핀처럼 솟음 */
    for (let i = 0; i < N; i++) { const b = base[i], d = s - b.x, dz = b.z - fig.z;
      if (d > 0 && d < 2.4 && Math.abs(dz) < 3.6) b.lit = 1; else b.lit = Math.max(0, b.lit - dt * .2);
      const r = Math.hypot(d - 1, dz * .8), hTarget = r < 3.2 ? 1.5 * (1 - r / 3.2) : 0; b.h += (hTarget - b.h) * Math.min(1, dt * 7);
      aLit[i] = b.lit; M.makeTranslation(b.x, .05 + b.h, b.z); cardMesh.setMatrixAt(i, M); }
    litAttr.needsUpdate = true; cardMesh.instanceMatrix.needsUpdate = true;
    /* 그림: 하트 → 나비 → TW 심볼. 바뀔 때 소용돌이로 터졌다가 다시 모임, 일부는 고리로 맴돎 */
    const k = Math.floor(t / SHAPE_T) % shapes.length, ph = (t % SHAPE_T) / SHAPE_T, sh = shapes[k], nk = shapes[(k + 1) % shapes.length];
    const burst = ph < .18 ? 1 - ease(ph / .18) : (ph > .86 ? ease((ph - .86) / .14) : 0);
    const sc = mobile ? .3 : .36, breathe = 1 + Math.sin(t * 2.2) * .025;
    for (let i = 0; i < P; i++) { const sd = seed[i];
      let lx, ly, lz = 0;
      if (i % 11 === 0) { const a = t * (.9 + sd) + i, rx = 12.5 + sd * 2.5; lx = Math.cos(a) * rx; ly = Math.sin(a) * rx * .34 - 1; lz = Math.sin(a) * 3; }
      else { const q = (ph > .86 ? nk : sh)[(i * 7919) % (ph > .86 ? nk : sh).length];
        lx = (q[0] - 30) * sc * breathe + (sd - .5) * .16; ly = (20 - q[1]) * sc * breathe + (seed[(i + 1) % P] - .5) * .16;
        if (burst > 0) { const a = Math.atan2(ly, lx) + burst * 2.4 * (sd - .3), rr = Math.hypot(lx, ly) * (1 + burst * (1.2 + sd * 1.6)) + burst * 4 * sd;
          lx = Math.cos(a) * rr; ly = Math.sin(a) * rr; lz = (sd - .5) * burst * 10; } }
      tmp.copy(fig).addScaledVector(right, lx).addScaledVector(up, ly); tmp.z += lz;
      pPos[i * 3] = tmp.x; pPos[i * 3 + 1] = tmp.y; pPos[i * 3 + 2] = tmp.z;
      const gx = Math.min(.999, Math.max(0, (lx / (60 * sc) + .5) * .95 + (sd - .5) * .12)) * 3, gi = Math.floor(gx), c = grad[gi], c2 = grad[gi + 1], f = gx - gi;
      const tw = (i % 11 === 0 ? .55 : .78) + .22 * Math.sin(t * 9 + i);
      pCol[i * 3] = (c.r + (c2.r - c.r) * f) * tw; pCol[i * 3 + 1] = (c.g + (c2.g - c.g) * f) * tw; pCol[i * 3 + 2] = (c.b + (c2.b - c.b) * f) * tw; }
    pGeo.attributes.position.needsUpdate = true; pGeo.attributes.color.needsUpdate = true;
    /* 꼬리 불꽃 — 뒤로 흘러 카드 위로 내려앉음 */
    const emit = 30 + Math.round(burst * 60);
    for (let e = 0; e < emit; e++) { const i = tHead; tHead = (tHead + 1) % T; const src = (Math.random() * P) | 0;
      tPos[i * 3] = pPos[src * 3]; tPos[i * 3 + 1] = pPos[src * 3 + 1]; tPos[i * 3 + 2] = pPos[src * 3 + 2];
      tVel[i * 3] = -3 - Math.random() * 4; tVel[i * 3 + 1] = -1.2 - Math.random() * 1.6; tVel[i * 3 + 2] = (Math.random() - .5) * 3; tLife[i] = 1;
      tCol[i * 3] = pCol[src * 3]; tCol[i * 3 + 1] = pCol[src * 3 + 1]; tCol[i * 3 + 2] = pCol[src * 3 + 2]; }
    for (let i = 0; i < T; i++) { if (tLife[i] <= 0) continue; tLife[i] -= dt * .7; const f = Math.max(0, tLife[i]);
      tPos[i * 3] += tVel[i * 3] * dt; tPos[i * 3 + 1] = Math.max(.15, tPos[i * 3 + 1] + tVel[i * 3 + 1] * dt); tPos[i * 3 + 2] += tVel[i * 3 + 2] * dt;
      tVel[i * 3] *= .985; tCol[i * 3] *= .982; tCol[i * 3 + 1] *= .982; tCol[i * 3 + 2] *= .982; if (f === 0) { tCol[i * 3] = tCol[i * 3 + 1] = tCol[i * 3 + 2] = 0; } }
    tGeo.attributes.position.needsUpdate = true; tGeo.attributes.color.needsUpdate = true;
    /* 닷 패드 — 그림이 가까워지면 핀이 위에서 한 줄씩 올라 지금 모양을 보여 줌 */
    const near = pad.position.x - s, rowsUp = near < 34 ? Math.floor((34 - near) * 2.2) : -1, gk = ORDER[k];
    for (let i = 0; i < padPins.length; i++) { const pp = padPins[i], on = gk[pp.r][pp.c] && pp.r <= rowsUp;
      M.makeTranslation(-PW / 2 + 1.4 + pp.c * .39, on ? .95 : .72, -PD / 2 + 1.3 + pp.r * .32); pinMesh.setMatrixAt(i, M);
      pinMesh.setColorAt(i, on ? (pp.r > rowsUp - 3 ? tmpC.setRGB(.95, .36, .17) : PIN_ON) : PIN_OFF); }
    pinMesh.instanceMatrix.needsUpdate = true; pinMesh.instanceColor.needsUpdate = true;
  }
  const tmpC = new THREE.Color();
  function start() { if (running || paused || reduce) return; running = true; last = performance.now(); raf = requestAnimationFrame(frame); }
  function stop() { running = false; cancelAnimationFrame(raf); }
  /* 첫 장면 — 그림이 트랙 가운데쯤 */
  t = opts.startAt || 4.6; step(t, .016); for (let i = 0; i < 40; i++) step(t += .016, .016); renderer.render(scene, cam);
  if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? start() : stop()), { threshold: .05 }).observe(box); else start();
  document.addEventListener('visibilitychange', () => document.hidden ? stop() : start());
  return { pause() { paused = true; stop(); }, play() { paused = false; start(); }, get paused() { return paused; } };
}
