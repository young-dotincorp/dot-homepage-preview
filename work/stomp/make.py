# Tactile Worlds — word-stomp opener (own design in the "one word per beat" style)
# 1920x1080 30fps. Photos = real Dot Inc. photos from the homepage assets. Pins = real TW library graphics (60x40).
import json, math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

import os
# 12/10 휴대폰 세로판: SIZE=1080x1920 WEB=1 python3 make.py tw-stomp-m.mp4
#   휴대폰 틀(100svh, 세로)은 가로 영상을 꽉 채우며 양옆을 잘라 화면 안 글자가 잘렸다 → 같은 장면을 세로로 다시 그린다.
#   글자는 가로의 SAFE(가운데 76%) 안에 들어가게 크기를 줄이고(넘칠 때만), 핀 격자는 화면 폭에 맞춘다.
W, H = (int(v) for v in os.environ.get('SIZE', '1920x1080').split('x'))
FPS = 30
PORTRAIT = H > W
SAFE = 0.76 if PORTRAIT else 0.92
KNOCK_BG = (20, 20, 22) if os.environ.get('WEB') else (247, 245, 241)  # 웹 배경판: 흰 판 대신 어두운 판(위에 얹힌 흰 제목이 묻히지 않게)
ROOT = '/home/claude/vid/stomp/'
FONT = ROOT + 'Pretendard-ExtraBold.otf'
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT + 'tw-stomp.mp4'
PREVIEW = len(sys.argv) > 2  # write only a few frames as png

random.seed(7)
_img = {}
def src(name):
    if name not in _img:
        _img[name] = Image.open(ROOT + 'img/' + name).convert('RGB')
    return _img[name]

def cover(im, w, h, fx=.5, fy=.5, zoom=1.0):
    iw, ih = im.size
    s = max(w / iw, h / ih) * zoom
    nw, nh = iw * s, ih * s
    x = (nw - w) * fx; y = (nh - h) * fy
    box = (x / s, y / s, (x + w) / s, (y + h) / s)
    return im.resize((w, h), Image.BILINEAR, box=box)

def ease_out(t): return 1 - (1 - t) ** 3

_font = {}
def font(sz):
    if sz not in _font: _font[sz] = ImageFont.truetype(FONT, sz)
    return _font[sz]

def text_mask(word, size, track=-0.02, stroke=0):
    # 2배로 그린 뒤 줄여 가장자리를 매끈하게. 여백을 넉넉히 둬서 잘린 사각형이 생기지 않게 한다.
    SS = 2; sz = size * SS; f = font(sz)
    lines = word.split('\n'); lh = int(sz * 0.98)
    widths = [sum(f.getlength(ch) + sz * track for ch in ln) - sz * track for ln in lines]
    pad = 40 * SS + stroke * SS * 2
    mw = int(max(widths)) + pad * 2; mh = lh * len(lines) + pad * 2
    m = Image.new('L', (mw, mh), 0); d = ImageDraw.Draw(m)
    for i, ln in enumerate(lines):
        x = (mw - widths[i]) / 2; y = pad + i * lh
        for ch in ln:
            d.text((x, y), ch, font=f, fill=255, anchor='lt', stroke_width=stroke * SS, stroke_fill=255)
            x += f.getlength(ch) + sz * track
    m = m.resize((mw // SS, mh // SS), Image.LANCZOS)
    return m

def paste_center(base, layer_rgb, mask, scale=1.0, alpha=1.0, dy=0):
    if scale != 1.0:
        nw, nh = max(1, int(mask.width * scale)), max(1, int(mask.height * scale))
        mask = mask.resize((nw, nh), Image.BILINEAR)
        if layer_rgb is not None and not isinstance(layer_rgb, tuple):
            layer_rgb = layer_rgb.resize((nw, nh), Image.BILINEAR)
    if alpha < 1: mask = mask.point(lambda v: int(v * alpha))
    x = (W - mask.width) // 2; y = (H - mask.height) // 2 + dy
    if isinstance(layer_rgb, tuple):
        base.paste(layer_rgb, (x, y), mask)
    else:
        base.paste(layer_rgb, (x, y), mask)

def fit(word, size):
    """글자 폭이 화면 SAFE 폭을 넘으면 그만큼 줄인다(가로판은 예전 크기 그대로)."""
    lines = word.split('\n'); f = font(size)
    w = max(sum(f.getlength(ch) - size * 0.02 for ch in ln) for ln in lines)
    return size if w <= W * SAFE else int(size * W * SAFE / w)

def shadowed_word(frame, word, size, t_in, echo=False):
    size = fit(word, size)
    m = text_mask(word, size)
    s = 1.0 + 0.32 * (1 - ease_out(min(1, t_in)))
    a = min(1, t_in * 2.2)
    if echo and t_in > 0.25:
        e = min(1, (t_in - 0.25) * 2)
        ol = text_outline(word, size)
        paste_center(frame, (255, 255, 255), ol, 1.0, 0.55 * e, dy=-int(size * 0.95 * e))
        paste_center(frame, (255, 255, 255), ol, 1.0, 0.55 * e, dy=int(size * 0.95 * e))
    paste_center(frame, (255, 255, 255), m, s, a)

_ol = {}
def text_outline(word, size):
    # 고른 두께의 외곽선: 획을 굵게 그린 모양에서 글자 자체를 뺀다
    k = (word, size)
    if k not in _ol:
        outer = np.asarray(text_mask(word, size, stroke=2), np.int16)
        inner = np.asarray(text_mask(word, size, stroke=0), np.int16)
        h = min(outer.shape[0], inner.shape[0]); w = min(outer.shape[1], inner.shape[1])
        oy = (outer.shape[0] - h) // 2; ox = (outer.shape[1] - w) // 2
        iy = (inner.shape[0] - h) // 2; ix = (inner.shape[1] - w) // 2
        ring = np.clip(outer[oy:oy+h, ox:ox+w] - inner[iy:iy+h, ix:ix+w], 0, 255).astype(np.uint8)
        _ol[k] = Image.fromarray(ring)
    return _ol[k]

def darken(im, k):
    return Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), k)

# ---- pins (60x40 from Unicode braille) ----
BITS = [(0, 0, 0x01), (1, 0, 0x02), (2, 0, 0x04), (0, 1, 0x08), (1, 1, 0x10), (2, 1, 0x20), (3, 0, 0x40), (3, 1, 0x80)]
PINS = {}
for k, v in json.load(open(ROOT + 'pins.json')).items():
    g = np.zeros((40, 60), bool)
    for cy, row in enumerate(v.split('\n')):
        for cx, ch in enumerate(row):
            b = ord(ch) - 0x2800
            for r, c, bit in BITS:
                if b & bit: g[cy * 4 + r, cx * 2 + c] = True
    PINS[k] = g

PITCH = 24 if not PORTRAIT else int(W * 0.92 / 59)
PK = PITCH / 24  # 핀 크기 비율
GX0 = (W - 59 * PITCH) // 2; GY0 = (H - 39 * PITCH) // 2
def pin_frame(key, t):  # t = seconds into the beat
    g = PINS[key]
    im = Image.new('RGB', (W, H), (14, 14, 16)); d = ImageDraw.Draw(im)
    glow = Image.new('L', (W, H), 0); dg = ImageDraw.Draw(glow)
    rnd = random.Random(hash(key) & 0xffff)
    for y in range(40):
        for x in range(60):
            cx, cy = GX0 + x * PITCH, GY0 + y * PITCH
            if g[y, x]:
                delay = 0.02 + rnd.random() * 0.22
                p = max(0, min(1, (t - delay) / 0.10))
                r = (3 + 5.5 * ease_out(p)) * PK
                col = int(60 + 190 * p)
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(col, col - 4, col - 10))
                if p > 0: dg.ellipse((cx - 11 * PK, cy - 11 * PK, cx + 11 * PK, cy + 11 * PK), fill=int(70 * p))
            else:
                d.ellipse((cx - 3 * PK, cy - 3 * PK, cx + 3 * PK, cy + 3 * PK), fill=(44, 44, 48))
    glow = glow.filter(ImageFilter.GaussianBlur(8 * PK))
    warm = Image.new('RGB', (W, H), (247, 119, 69))
    im.paste(warm, (0, 0), glow.point(lambda v: int(v * 0.55)))
    return im

# ---- beats ----
B = 15  # frames per beat (0.5s)
S = [  # word, kind, data, frames, opts
    ('TOUCH', 'photo', ('pins-graph.webp', .55, .5), B, {}),
    ('THE', 'strips', ['co-two-people.webp', 'sol-f1.webp', 'with-ipad.webp'], 10, {}),
    ('WORLD', 'knock', ('co-demo.webp', .5, .45), B, {}),
    ('MAPS', 'pins', 'map', B, {}),
    ('MATH', 'pins', 'graph', B, {}),
    ('ANIMALS', 'pins', 'penguin', B, {}),
    ('FIND', 'photo', ('kv-poster.jpg', .5, .4), B, {}),
    ('IT', 'photo', ('sol-f7.webp', .5, .5), 10, {}),
    ('MAKE', 'photo', ('co-tib.webp', .22, .5), B, {}),
    ('IT', 'pins', 'cat', 10, {}),
    ('SHARE', 'photo', ('co-two-people.webp', .5, .5), B, {}),
    ('IT', 'photo', ('sol-f3.webp', .5, .55), 10, {}),
    ('FREE', 'knock', ('sol-f3.webp', .5, .5), B, {}),
    ('FOR', 'strips', ['co-story-0.webp', 'sol-f6.webp', 'co-story-1.webp'], 10, {}),
    ('EVERY', 'photo', ('co-demo.webp', .5, .4), 12, {}),
    ('LEARNER', 'photo', ('co-story-2.webp', .5, .35), B, {'echo': True}),
    ('FEEL', 'pins', 'octopus', B, {}),
    ('THE', 'photo', ('pad-life.webp', .5, .5), 10, {}),
    ('WORLD', 'photo', ('with-ipad.webp', .55, .5), 18, {}),
    ('TACTILE\nWORLDS', 'knock', ('pins-graph.webp', .5, .5), 60, {'size': 250}),
]

def render(word, kind, data, n, opts, i):
    t = i / FPS; tin = i / 5.0  # word pops over 5 frames
    size = opts.get('size', 250 if len(word) <= 5 else 215)
    if kind == 'photo':
        name, fx, fy = data
        z = 1.10 - 0.06 * (i / n)
        fr = darken(cover(src(name), W, H, fx, fy, z), 0.42)
        shadowed_word(fr, word, size, tin, opts.get('echo'))
    elif kind == 'strips':
        fr = Image.new('RGB', (W, H), (0, 0, 0)); sw = W // 3  # 세로판도 세 칸(칸이 좁고 길어진다)
        for k, name in enumerate(data):
            p = ease_out(max(0, min(1, (i - k * 1.5) / 5)))
            panel = darken(cover(src(name), sw + 2, H, .5, .5, 1.12 - .06 * i / n), 0.36)
            fr.paste(panel, (k * sw, int((1 - p) * H * (1 if k % 2 == 0 else -1))))
        shadowed_word(fr, word, size, tin)
    elif kind == 'pins':
        fr = pin_frame(data, t)
        fr = darken(fr, 0.15)
        shadowed_word(fr, word, size, tin, opts.get('echo'))
    elif kind == 'knock':
        name, fx, fy = data
        fr = Image.new('RGB', (W, H), KNOCK_BG)
        m = text_mask(word, fit(word, int(size * 1.25)))
        s = 1.0 + 0.22 * (1 - ease_out(min(1, tin)))
        nw, nh = int(m.width * s), int(m.height * s)
        mm = m.resize((nw, nh), Image.BILINEAR)
        fill = darken(cover(src(name), nw, nh, fx, fy, 1.15 - .08 * i / n), 0.12)
        fr.paste(fill, ((W - nw) // 2, (H - nh) // 2), mm.point(lambda v: int(v * min(1, tin * 2.2))))
    return fr

frames = []
for bi, (word, kind, data, n, opts) in enumerate(S):
    for i in range(n): frames.append((bi, i))

if PREVIEW:
    picks = [sum(s[3] for s in S[:k]) + 8 for k in range(len(S))]
    tiles = []
    acc = 0
    for bi, s in enumerate(S):
        fr = render(*s, i=min(s[3] - 1, 9))
        tiles.append(fr)
    tw, th = (480, 270) if not PORTRAIT else (216, 384)
    tiles = [t.resize((tw, th)) for t in tiles]
    cols = 5 if not PORTRAIT else 10; rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (tw * cols, th * rows), 'black')
    for k, tl in enumerate(tiles): sheet.paste(tl, ((k % cols) * tw, (k // cols) * th))
    sheet.save(OUT); sys.exit(0)

p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for bi, (word, kind, data, n, opts) in enumerate(S):
    for i in range(n):
        p.stdin.write(render(word, kind, data, n, opts, i).tobytes())
p.stdin.close(); p.wait()
print('frames', len(frames), 'sec', len(frames) / FPS)
