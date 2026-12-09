# 함께 보면 좋은 것 — 한 흐름 선화 4종(12/09): 닷 셀 · Tactile Worlds 브라우저 · 개발자 허브 · 설치 사례
# 화풍은 lib.py 와 같음: 잉크 #2a2a2c 1.2 · 흰 면 · 옆면 #f1efea · 주황 #f15b2b 하나만 강조
import math, re
from lib import *

def plane_xz(I, y0):   # 세로 판(y=y0) 위 2D 좌표(u 오른쪽, v 아래) → 화면
    a, b = I.P(0, y0, 0); return f'matrix({C*I.k:.4f} {S*I.k:.4f} 0 {I.k:.4f} {a:.2f} {b:.2f})'
def plane_xy(I, z0):   # 바닥 판(z=z0) 위 2D 좌표(u=x, v=y) → 화면
    a, b = I.P(0, 0, z0); return f'matrix({C*I.k:.4f} {S*I.k:.4f} {-C*I.k:.4f} {S*I.k:.4f} {a:.2f} {b:.2f})'
def cyl(I, x, y, z0, z1, r, top, side='#3a3a3d', sw=1.0):
    rx, ry = r * I.k * math.sqrt(2) * C, r * I.k * math.sqrt(2) * S
    (bx, by), (tx, ty) = I.P(x, y, z0), I.P(x, y, z1)
    if z1 - z0 > .01:
        I.out.append(f'<path d="M{bx-rx:.1f},{by:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {bx+rx:.1f},{by:.1f} L{tx+rx:.1f},{ty:.1f} L{tx-rx:.1f},{ty:.1f} Z" fill="{side}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>')
    I.out.append(f'<ellipse cx="{tx:.1f}" cy="{ty:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{top}" stroke="{INK}" stroke-width="{sw}"/>')
def svg(I, label, pad=14):
    pts=[]
    for o in I.out:
        m=re.search(r'points="([^"]+)"',o)
        if m: pts+= [tuple(map(float,p.split(','))) for p in m.group(1).split() if ',' in p]
        m=re.search(r'x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"',o)
        if m: a=list(map(float,m.groups())); pts+=[(a[0],a[1]),(a[2],a[3])]
        m=re.search(r'cx="([-\d.]+)" cy="([-\d.]+)"',o)
        if m: pts.append(tuple(map(float,m.groups())))
    X=[a for a,b in pts];Y=[b for a,b in pts]
    x0,y0,w,h=min(X)-pad,min(Y)-pad-18,max(X)-min(X)+2*pad,max(Y)-min(Y)+2*pad+18
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" role="img" aria-label="{label}">{"".join(I.out)}</svg>'
SYM = ('<polygon points="38.3 17.05 38.3 39.65 55.3 39.65 55.3 62.25 77.9 62.25 77.9 39.65 83.9 39.65 70.6 17.05 38.3 17.05"/>'
       '<path d="M121.8,62.25l26.7-45.2h-75.8l13.3,22.6,13.3,22.5,10.2-17-4.3-7.3,1.3-1.3c5.1,8.7,10.2,17,15.3,25.7h0Z"/>')

# 1) 닷 셀 — 사진(dotcell-act): 검은 몸체 위 2 × 4 핀. 올라온 핀 셋만 주황
I = Iso(4.2)
W, D, Hh = 24, 44, 26
I.poly([(-4, -4, 0), (W + 4, -4, 0), (W + 4, D + 6, 0), (-4, D + 6, 0)], '#ebe8e2', 'none', 0)
for xx in (5, W - 5):                                        # 아래 다리(핀 단자)
    for yy in (D - 3,):
        I.line((xx, yy + 2, 0), (xx, yy + 2, 2.5), INK, 1.6)
I.box(0, W, 0, D, 2.5, Hh, top=DARK2, front=DARK, side='#1f1f21')
raised = {(0, 0), (1, 1), (0, 2)}
for j in range(4):
    for i in range(2):
        x, y = 6.5 + i * 11, 6.5 + j * 10.3
        up = (i, j) in raised
        cyl(I, x, y, Hh, Hh + (3.0 if up else .7), 3.3, ACC if up else '#d9d6d0', '#b8461f' if up else '#9a9893', .9)
open('dotcell-iso.svg', 'w').write(svg(I, '닷 셀 선화. 검은 몸체 위에 핀 8개가 두 줄로 있고, 그중 세 개가 주황으로 올라와 있습니다.'))

# 2) Tactile Worlds — 세워 둔 브라우저 창: TW 심볼 · 핀 그림(고양이 대신 단순한 하트) · 닷패드로 보내기 버튼
I = Iso(1.7)
BW, BH, T = 200, 140, 5
I.poly([(-8, -8, 0), (BW + 8, -8, 0), (BW + 8, T + 46, 0), (-8, T + 46, 0)], '#ebe8e2', 'none', 0)
I.box(0, BW, 0, T, 0, BH)                                     # 창 판(두께)
I.poly([(0, T, BH - 14), (BW, T, BH - 14)] + [(BW, T, BH), (0, T, BH)], '#f6f4ef')   # 제목 줄
for n, c in enumerate(('#d9d6d0', '#d9d6d0', '#d9d6d0')):
    I.dot((9 + n * 7, T, BH - 7), 2.4, c)
I.poly([(70, T, BH - 10), (140, T, BH - 10), (140, T, BH - 4), (70, T, BH - 4)], '#ffffff')   # 주소 칸
M = plane_xz(I, T)
I.out.append(f'<g transform="{M} translate(14 {-(BH-30)}) scale(.42) translate(-38 -17)" fill="{ACC}">{SYM}</g>')
for k, w in enumerate((70, 56, 64)):                          # 글 줄
    I.line((14, T, BH - 48 - k * 9), (14 + w, T, BH - 48 - k * 9), '#b9b7b2', 1.4 if k == 0 else 1)
I.poly([(14, T, 22), (62, T, 22), (62, T, 34), (14, T, 34)], INK)    # 버튼
I.line((22, T, 28), (54, T, 28), '#ffffff', 1.2)
# 오른쪽: 핀 그림 판(촉각 미리보기)
I.poly([(104, T, 14), (188, T, 14), (188, T, 100), (104, T, 100)], '#f6f4ef')
heart = [(4, 1), (5, 1), (8, 1), (9, 1), (3, 2), (6, 2), (7, 2), (10, 2), (3, 3), (10, 3), (4, 4), (9, 4), (5, 5), (8, 5), (6, 6), (7, 6)]
for gx in range(14):
    for gy in range(9):
        on = (gx, gy) in heart
        I.dot((108 + gx * 5.8, T, 94 - gy * 9.2), 3.2 if on else 1.3, ACC if on else '#c9c6c0')
open('tw-iso.svg', 'w').write(svg(I, 'Tactile Worlds 선화. 세워 둔 브라우저 창 왼쪽에 TW 심볼과 글 줄, 오른쪽에 주황 핀으로 그린 하트가 있습니다.'))

# 3) 개발자 허브 — 눕힌 노트북 대신 떠 있는 코드 창 두 장 + 닷 모듈로 가는 선
I = Iso(1.7)
I.poly([(-10, -10, 0), (190, -10, 0), (190, 120, 0), (-10, 120, 0)], '#ebe8e2', 'none', 0)
I.box(0, 150, 60, 64, 0, 100)                                 # 뒤 창
I.poly([(0, 64, 86), (150, 64, 86), (150, 64, 100), (0, 64, 100)], '#f6f4ef')
for n in range(3): I.dot((9 + n * 7, 64, 93), 2.2, '#d9d6d0')
M2 = plane_xz(I, 64)
I.out.append(f'<g transform="{M2}" fill="none" stroke="{ACC}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 -58 l-10 10 10 10"/><path d="M44 -58 l10 10 -10 10"/><path d="M38 -62 l-10 28"/></g>')
for k, (x0, w) in enumerate(((70, 60), (78, 44), (78, 52), (70, 30), (78, 48))):
    I.line((x0, 64, 76 - k * 10), (x0 + w, 64, 76 - k * 10), '#b9b7b2' if k else INK, 1.2)
# 앞: 닷 모듈(작게) — 선으로 이어짐
I.box(30, 170, 92, 112, 0, 8)
I.poly([(56, 97, 8), (144, 97, 8), (144, 107, 8), (56, 107, 8)], DARK)
for c in range(14):
    for r in range(2):
        hot = c in (6, 7) and r == 0
        I.dot((60 + c * 6, 100 + r * 4, 8), 1.5 if hot else .8, ACC if hot else '#9a9893')
I.line((150, 62, 10), (160, 92, 4), INK, 1.2)
open('dev-iso.svg', 'w').write(svg(I, '개발자 허브 선화. 세워 둔 코드 창에 주황 꺾쇠 기호가 있고, 앞에 놓인 닷 모듈과 선으로 이어져 있습니다.'))

# 4) 설치 사례 — 바닥 판(동네 지도) 위에 키오스크 세 대와 주황 위치 핀
I = Iso(1.55)
G = 220
I.box(0, G, 0, G * .72, 0, 6, top='#ffffff', front='#ffffff', side=SIDE)
MXY = plane_xy(I, 6)
roads = ''.join(f'<path d="M{a}" />' for a in ('0 52 H220', '0 112 H220', '64 0 V158', '150 0 V158'))
I.out.append(f'<g transform="{MXY}" fill="none" stroke="#d9d6d0" stroke-width="7" stroke-linecap="butt">{roads}</g>')
I.out.append(f'<g transform="{MXY}" fill="none" stroke="#b9b7b2" stroke-width=".6" stroke-dasharray="3 3"><path d="M0 52 H220"/><path d="M0 112 H220"/><path d="M64 0 V158"/><path d="M150 0 V158"/></g>')
# 건물 덩어리
for (x0, x1, y0, y1, h) in ((10, 50, 10, 40, 26), (84, 132, 10, 40, 40), (166, 210, 66, 98, 22), (10, 50, 124, 150, 18)):
    I.box(x0, x1, y0, y1, 6, 6 + h)
# 키오스크(작은 선화: 몸체 + 기운 화면)
def mini_kiosk(x, y, hot=False):
    I.box(x, x + 16, y, y + 8, 6, 40)
    I.poly([(x, y + 8, 30), (x + 16, y + 8, 30), (x + 16, y + 16, 26), (x, y + 16, 26)], '#ffffff')
    I.poly([(x + 1.5, y + 8, 39), (x + 14.5, y + 8, 39), (x + 14.5, y + 8, 32), (x + 1.5, y + 8, 32)], '#eef1f4')
    if hot:
        a, b = I.P(x + 8, y + 4, 62)
        I.out.append(f'<path d="M{a:.1f} {b-24:.1f}a12 12 0 0 1 12 12c0 10-12 21-12 21s-12-11-12-21a12 12 0 0 1 12-12z" fill="{ACC}" stroke="{INK}" stroke-width="1.2"/><circle cx="{a:.1f}" cy="{b-12:.1f}" r="4.2" fill="#fff"/>')
        I.out.append(f'<circle cx="{a:.1f}" cy="{b-30:.1f}" r="0" fill="none"/>')
mini_kiosk(96, 62, True)
mini_kiosk(20, 70, True)
mini_kiosk(176, 122, True)
open('usecase-iso.svg', 'w').write(svg(I, '설치 사례 선화. 길과 건물이 있는 동네 지도 위 세 곳에 키오스크가 서 있고, 각각 주황 위치 핀이 꽂혀 있습니다.'))
print('ok')
