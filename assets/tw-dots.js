/* Tactile Worlds 첫 화면 배경 — 화면 전체가 하나의 큰 핀 화면(닷 패드)이 된다.
   TwelveLabs /solutions/physical-ai 첫 화면(영상을 점 격자로 보여 주는 방식)을 우리 식으로:
   실제 촬영본(닷 패드를 손끝으로 읽는 장면, assets/kv-clip.mp4)을 칸마다 점 하나로 다시 그린다.
   밝은 곳일수록 핀이 크게 솟고, 비스듬한 빛 띠(aura-fresh 연두·노랑·분홍·주황)가 천천히 지나며 핀에 색을 입힌다.
   영상 자체는 바꾸지 않는다(점으로 보여 줄 뿐). 화면 밖·탭 뒤면 멈춤, 멈춤 버튼, 움직임 줄이기면 한 장면. */
export function mountDots(box, opts = {}) {
  const src = opts.src || 'assets/kv-clip.mp4';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cv = document.createElement('canvas');
  const gl = cv.getContext('webgl', { antialias: false, premultipliedAlpha: false, alpha: false });
  if (!gl) return null;
  box.prepend(cv);
  const v = document.createElement('video');
  Object.assign(v, { src, muted: true, loop: true, playsInline: true, preload: 'auto', crossOrigin: 'anonymous' });
  v.setAttribute('muted', ''); v.setAttribute('playsinline', '');

  const vs = `attribute vec2 p; varying vec2 uv; void main(){ uv = p * .5 + .5; gl_Position = vec4(p, 0., 1.); }`;
  const fs = `precision mediump float; varying vec2 uv;
    uniform sampler2D tex; uniform vec2 res; uniform vec2 vres; uniform float t; uniform float cell; uniform float ready; uniform float calmY; uniform float shiftY;
    float hash(vec2 q){ return fract(sin(dot(q, vec2(127.1, 311.7))) * 43758.5453); }
    vec3 band(float x){ /* 연두 → 크림 → 노랑 → 분홍 → 닷 주황 */
      vec3 a = vec3(.62,.89,.42), b = vec3(.96,.91,.78), c = vec3(1.,.83,.42), d = vec3(1.,.56,.82), e = vec3(.95,.36,.17);
      x = fract(x) * 4.; if (x < 1.) return mix(a,b,x); if (x < 2.) return mix(b,c,x-1.); if (x < 3.) return mix(c,d,x-2.); return mix(d,e,x-3.); }
    void main(){
      vec2 px = uv * res; vec2 id = floor(px / cell); vec2 cpx = (id + .5) * cell; vec2 cuv = cpx / res;
      /* 영상은 화면을 덮도록(cover) */
      float ra = res.x / res.y, va = vres.x / vres.y; vec2 s = cuv - .5;
      if (ra > va) s.y *= va / ra; else s.x *= ra / va;
      vec3 col = texture2D(tex, vec2(s.x + .5, .5 - s.y + shiftY)).rgb * ready;
      float lum = dot(col, vec3(.299, .587, .114));
      /* 비스듬한 빛 띠 — 화면을 천천히 가로지름 */
      float d = (cuv.x * .9 - cuv.y * .55) - t * .018;
      float bandMask = smoothstep(.32, .0, abs(fract(d) - .5) - .08);
      /* 가운데(글자 뒤)는 어둡게 */
      vec2 cc = (cuv - vec2(.5, calmY)) * vec2(1., res.y / res.x * 1.6);
      float calm = smoothstep(.12, .46, length(cc));
      float h = hash(id);
      float tw = step(.985, hash(id + floor(t * 2.2 + h * 7.)));          /* 반짝이는 핀 */
      float k = min(1., pow(lum, 1.05) * 1.6) * (.6 + .7 * bandMask) * mix(.35, 1., calm) + tw * .55 * calm;
      float r = cell * (.11 + .33 * clamp(k, 0., 1.));
      float dist = length(px - cpx);
      float dot_ = smoothstep(r, r - 1.1, dist);
      vec3 hue = band(d * .9 + h * .45);
      vec3 tint = mix(mix(vec3(.50, .55, .66), hue, .45), hue, bandMask);
      vec3 pin = mix(tint, col * 1.3 + .06, .22) * (.32 + 1.3 * k);
      vec3 base = vec3(.022, .024, .03);
      gl_FragColor = vec4(base + pin * dot_, 1.); }`;
  const sh = (type, code) => { const s = gl.createShader(type); gl.shaderSource(s, code); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const U = n => gl.getUniformLocation(pr, n);
  const tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, 1, 1, 0, gl.RGB, gl.UNSIGNED_BYTE, new Uint8Array([0, 0, 0]));
  let ready = 0, dpr = 1;
  function size() { dpr = Math.min(2, devicePixelRatio || 1); const w = box.clientWidth, h = box.clientHeight; cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); gl.viewport(0, 0, cv.width, cv.height); }
  size(); addEventListener('resize', size);
  let t0 = performance.now(), t = 0, raf = 0, running = false, paused = false, vis = false;
  function draw() {
    if (v.readyState >= 2) { gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, v); ready = Math.min(1, ready + .04); }
    gl.uniform2f(U('res'), cv.width, cv.height); gl.uniform2f(U('vres'), v.videoWidth || 16, v.videoHeight || 9);
    gl.uniform1f(U('t'), t); gl.uniform1f(U('cell'), (innerWidth < 700 ? 6 : 7) * dpr); const d = v.duration || 0, ct = v.currentTime || 0, edge = d ? Math.min(1, Math.min(ct, d - ct) / .6) : 1;
    gl.uniform1f(U('ready'), (reduce ? 1 : ready) * edge); gl.uniform1f(U('calmY'), opts.calmY || .48); gl.uniform1f(U('shiftY'), opts.shiftY || 0);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }
  function loop(now) { t = (now - t0) / 1000; draw(); if (running) raf = requestAnimationFrame(loop); }
  function start() { if (running || paused || reduce || !vis) return; running = true; v.play().catch(() => {}); raf = requestAnimationFrame(loop); }
  function stop() { running = false; cancelAnimationFrame(raf); v.pause(); }
  if (reduce) { v.addEventListener('loadeddata', () => { v.currentTime = opts.still || 1.5; }, { once: true }); v.addEventListener('seeked', () => { ready = 1; draw(); }); }
  v.addEventListener('loadeddata', () => draw(), { once: true });
  new IntersectionObserver(es => es.forEach(e => { vis = e.isIntersecting; vis ? start() : stop(); }), { threshold: .05 }).observe(box);
  document.addEventListener('visibilitychange', () => document.hidden ? stop() : start());
  draw();
  return { pause() { paused = true; stop(); }, play() { paused = false; start(); }, get paused() { return paused; } };
}
