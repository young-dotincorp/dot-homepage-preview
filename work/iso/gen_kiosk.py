# 닷 배리어프리 키오스크 아이소메트릭 선화 — 제품 사진(assets/prd-kiosk.webp) 비례를 따라 그림. iso-ill.js 와 같은 화풍(잉크 1.2 · 흰 면 · 옆면 모래색 · 주황 강조 하나)
import math
INK, SIDE, TOP, DARK, DARK2, ACC, SCR = '#2a2a2c', '#f1efea', '#ffffff', '#2a2a2c', '#3a3a3d', '#f15b2b', '#eef1f4'
C, S = math.cos(math.radians(30)), 0.5
K = 2.0
OX, OY = 300, 500
def P(x, y, z): return (OX + (x - y) * C * K, OY + (x + y) * S * K - z * K)
out = []
def poly(pts, fill, stroke=INK, sw=1.2, extra=''):
    d = ' '.join(f'{a:.1f},{b:.1f}' for a, b in (P(*p) for p in pts))
    out.append(f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{extra}/>')
def line(a, b, stroke=INK, sw=1.2):
    (x1, y1), (x2, y2) = P(*a), P(*b)
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>')
def box(x0, x1, y0, y1, z0, z1, top=TOP, front=TOP, side=SIDE):
    poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top)          # 윗면
    poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], front)        # 앞면(+y)
    poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], side)         # 옆면(+x)
def leg(x0, x1):
    outer = [(0, 0), (70, 0), (70, 7), (58, 72), (26, 72), (8, 7)]
    hole = [(22, 13), (54, 13), (44, 60), (32, 60)]
    for x, f in ((x0, DARK2), (x1, DARK)):
        poly([(x, y, z) for y, z in outer], f)
    for (ya, za), (yb, zb) in zip(outer, outer[1:] + outer[:1]):
        pass
    # 앞쪽 두께 모서리(+y 쪽으로 보이는 면)
    for (ya, za), (yb, zb) in [((70, 0), (70, 7)), ((70, 7), (58, 72))]:
        poly([(x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)], DARK)
    poly([(x1, y, z) for y, z in hole], '#ffffff')
    poly([(x1, y, z) for y, z in outer], DARK)
    poly([(x1, y, z) for y, z in hole], '#f7f6f3')
# 바닥 그림자
poly([(-6, -6, 0), (108, -6, 0), (108, 78, 0), (-6, 78, 0)], '#ebe8e2', 'none', 0)
# 받침 판
box(14, 86, 6, 40, 0, 3)
# 왼쪽 다리(뒤)
leg(6, 14)
# 뒤 몸체
box(14, 86, 2, 30, 3, 132)
line((86, 26, 70), (86, 26, 92), '#b9b7b2', 1)          # 옆면 카드 투입구
line((86, 24, 70), (86, 24, 92), '#b9b7b2', 1)
# 위 상자 · 기둥 · 안내판
box(34, 66, 6, 26, 132, 142)
box(48, 52, 14, 18, 142, 168)
box(34, 66, 8, 24, 168, 190)
for zz in (182, 177):
    line((40, 24, zz), (54 if zz == 182 else 60, 24, zz), INK, 1.6 if zz == 182 else 1)
    line((66, 21, zz), (66, 14 if zz == 182 else 11, zz), INK, 1.6 if zz == 182 else 1)
# 오른쪽 다리
leg(86, 94)
# 선반(키패드 띠): 윗면 흰색, 앞 · 옆 진회색
box(0, 100, 30, 72, 72, 80, TOP, DARK, DARK2)
for xx in (10, 32, 54):
    poly([(xx, 72, 74.5), (xx + 7, 72, 74.5), (xx + 7, 72, 77), (xx, 72, 77)], '#111', '#111', 0.6)
# 선반 위 촉각 패드(주황 핀) · 방향 버튼
for i in range(10):
    for j in range(4):
        x, y = 30 + i * 2.6, 60.5 + j * 2.4
        a, b = P(x, y, 80)
        hot = (i in (3, 4, 5, 6)) and (j in (1, 2))
        out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{1.6 if hot else 1}" fill="{ACC if hot else "#c9c6c0"}"/>')
poly([(76, 68, 80), (82, 68, 80), (79, 62, 80)], '#ffffff')
poly([(86, 62, 80), (92, 62, 80), (89, 68, 80)], '#ffffff')
# 화면: 아래 모서리 (y 58, z 82) → 위 모서리 (y 36, z 132), 뒤로 기운 판
def scr(x, t):  # t 0(아래) → 1(위)
    return (x, 58 - 22 * t, 82 + 50 * t)
fr = [scr(2, 0), scr(98, 0), scr(98, 1), scr(2, 1)]
# 판 두께(옆) : 오른쪽 모서리를 뒤로 4
poly([scr(98, 0), (98, 54, 80), (98, 32, 130), scr(98, 1)], DARK2)
poly(fr, '#ffffff')
inner = [scr(7, .12), scr(93, .12), scr(93, .86), scr(7, .86)]
poly(inner, SCR)
# 화면 속: 길안내 — 건물 선 두 줄 + 경로 + 위치 핀(주황)
def sp(u, v): return scr(7 + 86 * u, .12 + .74 * v)
for v in (.3, .55, .8):
    line(sp(.08, v), sp(.55, v), '#b9b7b2', 1)
route = [sp(.15, .2), sp(.15, .45), sp(.6, .45), sp(.6, .7)]
for a, b in zip(route, route[1:]): line(a, b, ACC, 2.2)
px, py = P(*sp(.78, .62))
out.append(f'<path d="M{px:.1f} {py-14:.1f}a7 7 0 0 1 7 7c0 6-7 12-7 12s-7-6-7-12a7 7 0 0 1 7-7z" fill="{ACC}"/><circle cx="{px:.1f}" cy="{py-7:.1f}" r="2.4" fill="#fff"/>')
# 화면 위 카메라 · 스피커
for u in (.25, .5, .75):
    a = scr(7 + 86 * u - 2, .93); b = scr(7 + 86 * u + 2, .93)
    line(a, b, INK, 2)
xs = [p[0] for s in [out] for p in []]
import re
nums=[tuple(map(float,m)) for m in re.findall(r'(-?[\d.]+),(-?[\d.]+)',' '.join(out))]
X=[a for a,b in nums];Y=[b for a,b in nums]
vb=f'{min(X)-12:.0f} {min(Y)-12:.0f} {max(X)-min(X)+24:.0f} {max(Y)-min(Y)+24:.0f}'
w, h = vb.split()[2:]
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" role="img" aria-label="닷 배리어프리 키오스크 선화. 기운 화면 아래 선반에 촉각 패드와 방향 버튼이 있고, 검은 아치형 다리 둘이 받치며, 위에 안내판이 달려 있습니다.">{"".join(out)}</svg>'
open('kiosk-iso.svg', 'w').write(svg)
