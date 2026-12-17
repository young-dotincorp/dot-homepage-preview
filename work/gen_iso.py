# 아이소 선화 네 장(12/17) — 함께 보면 좋은 것 카드에서 아이콘 하나만 있던 칸을 다른 카드(키오스크 · Tactile Worlds)와 같은 선화로.
#   선 #2a2a2c 1.2 · 윗면/왼면 흰색 · 오른면 #f1efea · 강조 주황 #ff4f00(핀) — assets/*-iso.svg 와 같은 규칙
#   sol-iso(공공·교육: 책상 위 닷패드 + 책 + 학사모) · veronica-iso(노트북 말풍선 + 닷패드 화산 핀) · apps-iso(태블릿 캔버스 + 폴더) · ai-iso(칩 + 반짝임 + 닷패드)
#   python3 work/gen_iso.py
import math, os
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
INK, SIDE, ORG, GRID = '#2a2a2c', '#f1efea', '#ff4f00', '#c9c6c0'
C30, S30 = math.cos(math.pi / 6), 0.5


class Iso:
    def __init__(s, ox=320, oy=120, k=1.0):
        s.ox, s.oy, s.k, s.els = ox, oy, k, []

    def p(s, x, y, z=0):
        return (s.ox + (x - y) * C30 * s.k, s.oy + (x + y) * S30 * s.k - z * s.k)

    def poly(s, pts, fill='#ffffff', sw=1.2, extra=''):
        d = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)
        s.els.append(f'<polygon points="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"{extra}/>')

    def box(s, x, y, z, w, d, h, top='#ffffff'):
        P = s.p
        s.poly([P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x, y + d, z + h)])           # 앞 왼면
        s.poly([P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x + w, y, z + h)], SIDE)     # 오른면
        s.poly([P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)], top)     # 윗면

    def slab_v(s, x, y, z, w, h, t=3):   # 세운 판(노트북 화면 · 액자) — y 쪽 두께 t
        s.box(x, y, z, w, t, h)

    def dots_top(s, x, y, z, w, d, n, m, on=(), r=1.6):
        for i in range(n):
            for j in range(m):
                cx, cy = s.p(x + (i + .5) * w / n, y + (j + .5) * d / m, z)
                hit = (i, j) in on
                s.els.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * (1.5 if hit else 1):.1f}" fill="{ORG if hit else GRID}"/>')

    def dots_front(s, x, y, z, w, h, n, m, on=(), r=1.5):   # 세운 판의 앞면(y+d) 점
        for i in range(n):
            for j in range(m):
                cx, cy = s.p(x + (i + .5) * w / n, y, z + h - (j + .5) * h / m)
                hit = (i, j) in on
                s.els.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * (1.5 if hit else 1):.1f}" fill="{ORG if hit else GRID}"/>')

    def line_front(s, x, y, z, pts, stroke=INK, sw=1.2):
        d = ' '.join(('M' if i == 0 else 'L') + '%.1f %.1f' % s.p(x + a, y, z - b) for i, (a, b) in enumerate(pts))
        s.els.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')

    def shadow(s, x, y, w, d):
        P = s.p
        pts = ' '.join(f'{a:.1f},{b:.1f}' for a, b in [P(x, y), P(x + w, y), P(x + w, y + d), P(x, y + d)])
        s.els.insert(0, f'<polygon points="{pts}" fill="#ebe8e2"/>')

    def svg(s, label, vb):
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">' + ''.join(s.els) + '</svg>\n'


def tri(n, m):   # 닷패드 위 화산 모양 핀(가로 n · 세로 m 격자에서 삼각형 외곽)
    on = set()
    for j in range(m):
        half = j * (n // 2 - 1) / max(m - 1, 1)
        on.add((round(n / 2 - 1 - half), j)); on.add((round(n / 2 + half), j))
    return on


def dotpad(I, x, y, z, w=150, d=96, on=None):
    I.box(x, y, z, w, d, 8)
    n, m = 15, 9
    I.dots_top(x + 12, y + 10, z + 8, w - 24, d - 30, n, m, tri(n, m) if on is None else on)
    I.box(x + 14, y + d - 16, z + 8, w - 28, 8, 1.5)   # 앞쪽 점자 줄


def sol():
    # 공공·교육 기관(12/17 다시) — 교실: 뒤 칠판(점자 핀 판에 주황 삼각형) + 책상 두 개(각자 닷패드) + 앞 책 · 학사모 없이 «교실» 한 장면
    I = Iso(330, 60, 1.0)
    I.shadow(-14, -14, 360, 260)
    I.box(0, 0, 0, 340, 240, 8)                          # 교실 바닥
    # 칠판(세운 판) + 받침
    I.box(40, 14, 8, 230, 10, 6)
    I.box(48, 16, 14, 214, 6, 118, '#ffffff')
    fx, fy = 48, 22                                      # 칠판 앞면(y=22)
    P = I.p
    I.poly([P(fx + 8, fy, 126), P(fx + 206, fy, 126), P(fx + 206, fy, 22), P(fx + 8, fy, 22)], '#2a2a2c')
    # 칠판: 흐린 핀 격자 위에 점자 «dot»(⠙⠕⠞) 세 칸이 주황으로 올라옴 — 마무리 띠(EndPins)와 같은 낱말
    BR = {'d': (1, 4, 5), 'o': (1, 3, 5), 't': (2, 3, 4, 5)}
    n, m = 20, 9
    on = set()
    for ci, ch in enumerate('dot'):
        for k in BR[ch]:
            col, row = (0 if k <= 3 else 1), (k - 1) % 3
            on.add((5 + ci * 4 + col, 3 + row))
    for i in range(n):
        for j in range(m):
            cx, cy = P(fx + 14 + i * 192 / n, fy, 118 - j * 92 / m)
            hit = (i, j) in on
            I.els.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{3.2 if hit else 1.2:.1f}" fill="{ORG if hit else "#5d5d62"}"/>')
    # 책상 두 개(다리 넷 + 상판) · 각자 닷패드
    def desk(x, y, shape):
        for lx, ly in ((4, 4), (82, 4), (4, 54), (82, 54)):
            I.box(x + lx, y + ly, 8, 4, 4, 40)
        I.box(x, y, 48, 90, 62, 6)
        I.box(x + 14, y + 12, 54, 62, 40, 4)
        nn, mm = 8, 5
        I.dots_top(x + 18, y + 15, 58, 54, 26, nn, mm, shape, 1.5)
        I.box(x + 20, y + 44, 58, 50, 4, 1)
    tri = {(3, 0), (4, 0), (2, 1), (5, 1), (1, 2), (6, 2), (0, 3), (7, 3)} | {(i, 4) for i in range(8)}   # 책상 1: 삼각형(수학)
    sq = {(i, j) for i in range(8) for j in range(5) if (i in (1, 6) and j <= 4) or (j in (0, 4) and 1 <= i <= 6)}       # 책상 2: 네모
    desk(60, 120, tri)
    desk(200, 110, sq)
    I.box(22, 196, 8, 40, 28, 5); I.box(24, 198, 13, 36, 24, 5, '#fff4ee')   # 앞 바닥 책 두 권
    return I.svg('공공·교육 기관 선화. 교실 뒤 칠판의 핀 판에 점자 dot 세 칸이 주황으로 올라와 있고, 앞 책상 두 개에 놓인 닷패드에도 각각 삼각형과 네모가 주황 핀으로 올라와 있습니다.', '0 0 700 500')


def veronica():
    I = Iso(320, 90, 1.15)
    I.shadow(-10, -10, 330, 170)
    I.box(0, 30, 0, 140, 100, 6)                        # 노트북 바닥
    I.slab_v(0, 26, 6, 140, 92)                         # 화면
    I.box(8, 29, 14, 124, 0.01, 76)
    # 화면 속 말풍선 · 마이크
    I.line_front(20, 29, 80, [(0, 0), (70, 0), (70, 22), (24, 22), (14, 32), (14, 22), (0, 22), (0, 0)])
    I.line_front(30, 29, 88, [(0, 0), (40, 0)], GRID, 2.4)
    I.line_front(30, 29, 80, [(0, 0), (28, 0)], GRID, 2.4)
    I.line_front(92, 29, 52, [(0, 0), (0, 14), (6, 20), (12, 14), (12, 0), (6, -6), (0, 0)], ORG, 1.6)
    I.line_front(98, 29, 46, [(0, 0), (0, 8)], ORG, 1.6)
    dotpad(I, 170, 40, 0)
    return I.svg('베로니카 선화. 노트북 화면에 말풍선과 주황 마이크가 있고, 옆 닷패드에 같은 그림이 주황 핀으로 올라와 있습니다.', '40 30 580 380')


HOUSE = ['....#....',
         '...#.#...',
         '..#...#..',
         '.#######.',
         '.#.....#.',
         '.#..#..#.',
         '.#######.']
def house(n, m):   # 집 모양 픽셀 그림(9×7)을 n×m 핀 판 가운데에 — 닷 캔버스에서 그린 그림이 닷패드에 그대로
    ox, oy = (n - 9) // 2, (m - 7) // 2
    return {(ox + i, oy + j) for j, row in enumerate(HOUSE) for i, ch in enumerate(row) if ch == '#'}


def apps():
    # Dot Apps(12/17 다시) — 세운 앱 창(닷 캔버스: 왼쪽 도구 · 가운데 그림판에 집) → 앞 닷패드에 같은 집이 실시간으로 + 왼쪽 앞 드라이브(폴더와 문서)
    I = Iso(330, 70, 1.0)
    I.shadow(-20, -20, 370, 250)
    P = I.p
    # 앱 창(세운 판) + 받침
    I.box(30, 8, 0, 230, 16, 6)
    I.box(36, 12, 6, 218, 6, 150)
    fy = 18; z0, z1 = 12, 150
    I.poly([P(42, fy, z1), P(248, fy, z1), P(248, fy, z0), P(42, fy, z0)])
    I.line_front(42, fy, z1 - 16, [(0, 0), (206, 0)])                       # 제목 줄
    for k in range(3):
        cx, cy = P(52 + k * 9, fy, z1 - 8)
        I.els.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2" fill="{ORG if k == 0 else GRID}"/>')
    for k in range(5):                                                       # 왼쪽 도구 칸
        I.poly([P(50, fy, z1 - 26 - k * 20), P(62, fy, z1 - 26 - k * 20), P(62, fy, z1 - 38 - k * 20), P(50, fy, z1 - 38 - k * 20)], '#ffffff' if k else '#fff4ee', 1)
    I.line_front(70, fy, z1 - 16, [(0, 0), (0, 122)], GRID, 1)
    n, m = 15, 9
    I.dots_front(80, fy, z0 + 10, 156, 100, n, m, house(n, m), 1.5)
    # 실시간 연결(점선 곡선) — 창 그림판 → 닷패드
    ax, ay = P(240, fy, 40); bx, by = P(250, 120, 12)
    I.els.append(f'<path d="M{ax:.1f} {ay:.1f} C{ax + 40:.1f} {ay + 10:.1f} {bx + 30:.1f} {by - 40:.1f} {bx:.1f} {by:.1f}" fill="none" stroke="{ORG}" stroke-width="1.4" stroke-dasharray="3 5" stroke-linecap="round"/><circle cx="{bx:.1f}" cy="{by:.1f}" r="3" fill="{ORG}"/>')
    # 닷패드(같은 집)
    dotpad(I, 150, 110, 0, 150, 96, house(15, 9))
    # 드라이브 — 폴더(탭) + 문서 두 장이 삐죽
    I.box(-6, 140, 0, 96, 70, 6, '#ffffff')
    I.box(2, 136, 6, 78, 58, 3, '#ffffff')
    I.box(8, 132, 9, 72, 56, 3, '#fff4ee')
    I.box(-6, 146, 12, 96, 64, 5, '#ffffff')
    I.box(-6, 140, 17, 34, 12, 3, '#ffffff')
    return I.svg('Dot Apps 선화. 세운 앱 창의 그림판에 주황 핀으로 집을 그리고, 점선으로 이어진 앞 닷패드에 같은 집이 올라와 있으며, 왼쪽 앞에는 문서가 든 폴더가 놓여 있습니다.', '0 0 700 500')


def ai():
    I = Iso(320, 90, 1.15)
    I.shadow(-10, -10, 330, 170)
    I.box(10, 30, 0, 96, 96, 4)
    for k in range(5):                                   # 칩 다리
        for side in (0, 1):
            x0 = 22 + k * 16
            I.box(x0, 26 + side * 100, 0, 6, 4, 4) if False else None
    I.box(24, 44, 4, 68, 68, 16)                         # 칩
    I.dots_top(30, 50, 20, 56, 56, 6, 6, {(1, 1), (4, 1), (2, 3), (3, 3), (1, 4), (4, 4)}, 1.8)
    # 반짝임
    sx, sy = I.p(58, 78, 70)
    star = f'M{sx:.1f} {sy - 22:.1f} C{sx + 3:.1f} {sy - 6:.1f} {sx + 6:.1f} {sy - 3:.1f} {sx + 22:.1f} {sy:.1f} C{sx + 6:.1f} {sy + 3:.1f} {sx + 3:.1f} {sy + 6:.1f} {sx:.1f} {sy + 22:.1f} C{sx - 3:.1f} {sy + 6:.1f} {sx - 6:.1f} {sy + 3:.1f} {sx - 22:.1f} {sy:.1f} C{sx - 6:.1f} {sy - 3:.1f} {sx - 3:.1f} {sy - 6:.1f} {sx:.1f} {sy - 22:.1f}Z'
    I.els.append(f'<path d="{star}" fill="#fff4ee" stroke="{ORG}" stroke-width="1.6" stroke-linejoin="round"/>')
    ax, ay = I.p(58, 78, 22); I.els.append(f'<path d="M{ax:.1f} {ay:.1f} L{sx:.1f} {sy + 26:.1f}" stroke="{ORG}" stroke-width="1.2" stroke-dasharray="3 4"/>')
    dotpad(I, 160, 40, 0)
    return I.svg('Dot AI 선화. 칩 위로 주황 반짝임이 떠 있고, 옆 닷패드에 결과가 주황 핀으로 올라와 있습니다.', '40 0 580 400')


# 12/17: 그림 둘레에 꼭 맞춘 viewBox(카드 판에서 선화 크기를 맞추려고 실제 그림 범위로 다듬은 값) — 다시 만들어도 같게
FIT = {'sol-iso': ('94.8 -50.0 557.0 416.0', 557, 416), 'veronica-iso': ('140.7 -17.7 518.0 393.7', 518, 394),
       'apps-iso': ('103.5 -72.0 556.9 442.0', 557, 442), 'ai-iso': ('140.7 55.7 518.0 320.3', 518, 320)}
import re as _re
for name, fn in (('sol-iso', sol), ('veronica-iso', veronica), ('apps-iso', apps), ('ai-iso', ai)):
    vb, w, h = FIT[name]
    svg = _re.sub(r'viewBox="[^"]*"', f'viewBox="{vb}" width="{w}" height="{h}"', fn(), count=1)
    open(os.path.join(ROOT, 'assets', name + '.svg'), 'w', encoding='utf-8').write(svg)
    print(name)
