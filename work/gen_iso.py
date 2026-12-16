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


def dotpad(I, x, y, z, w=150, d=96):
    I.box(x, y, z, w, d, 8)
    n, m = 15, 9
    I.dots_top(x + 12, y + 10, z + 8, w - 24, d - 30, n, m, tri(n, m))
    I.box(x + 14, y + d - 16, z + 8, w - 28, 8, 1.5)   # 앞쪽 점자 줄


def sol():
    I = Iso(330, 70, 1.15)
    I.shadow(-10, -10, 300, 190)
    I.box(0, 0, 0, 280, 170, 14)                        # 책상 판
    for k, (yy, hh) in enumerate([(20, 10), (20, 20), (20, 30)]):
        pass
    I.box(16, 18, 14, 70, 96, 9); I.box(20, 22, 23, 66, 90, 9); I.box(18, 20, 32, 68, 92, 8)   # 책 세 권
    dotpad(I, 112, 46, 14)
    # 학사모 — 책 위
    I.box(34, 46, 40, 32, 32, 8)
    I.poly([I.p(22, 34, 52), I.p(78, 34, 52), I.p(78, 90, 52), I.p(22, 90, 52)])
    cx, cy = I.p(50, 62, 52); ex, ey = I.p(80, 62, 52)
    I.els.append(f'<path d="M{cx:.1f} {cy:.1f} L{ex:.1f} {ey:.1f} L{ex:.1f} {ey + 18:.1f}" fill="none" stroke="{ORG}" stroke-width="1.6" stroke-linecap="round"/><circle cx="{ex:.1f}" cy="{ey + 20:.1f}" r="2.6" fill="{ORG}"/>')
    return I.svg('공공·교육 선화. 책상 위에 책 세 권과 학사모, 그 옆 닷패드에 주황 핀으로 화산 모양이 올라와 있습니다.', '20 40 600 400')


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


def apps():
    I = Iso(320, 80, 1.15)
    I.shadow(-10, -10, 320, 180)
    for k in range(3):                                   # 폴더 세 장(드라이브)
        I.box(10 + k * 6, 10 + k * 6, k * 7, 110, 80, 6, '#ffffff' if k < 2 else '#fff4ee')
    I.box(150, 20, 0, 140, 150, 7)                       # 태블릿
    n, m = 12, 13
    on = {(i, j) for i in range(n) for j in range(m) if (i in (3, 8) and 3 <= j <= 9) or (j in (3, 9) and 3 <= i <= 8)}
    I.dots_top(162, 32, 7, 116, 126, n, m, on, 1.4)
    return I.svg('Dot Apps 선화. 태블릿 캔버스에 주황 핀으로 네모를 그리고 있고, 옆에 폴더 세 장이 겹쳐 있습니다.', '30 40 590 390')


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


for name, fn in (('sol-iso', sol), ('veronica-iso', veronica), ('apps-iso', apps), ('ai-iso', ai)):
    open(os.path.join(ROOT, 'assets', name + '.svg'), 'w', encoding='utf-8').write(fn())
    print(name)
