# 네모닉 닷 아이소메트릭 선화 — 사진(prd-nemonic.webp): 흰 정육면체 · 오른쪽 세로 기둥 · 윗면 버튼 · 앞면 출구에서 점자 라벨 띠
from lib import *
I = Iso(2.4)
W, D, H = 72, 64, 66
I.poly([(-6, -6, 0), (W + 6, -6, 0), (W + 6, D + 18, 0), (-6, D + 18, 0)], '#ebe8e2', 'none', 0)
I.box(0, W, 0, D, 0, H)
I.line((0, D, 4), (W, D, 4), INK, 1); I.line((W, D, 4), (W, 0, 4), INK, 1)   # 아래 받침 띠
# 앞면: 오른쪽 기둥 나눔선 · 윗면 기둥 · 출구
I.line((52, D, 4), (52, D, H), INK, 1)
I.line((52, 0, H), (52, D, H), INK, 1)
I.poly([(56, D, 56), (68, D, 56), (68, D, 58), (56, D, 58)], DARK, DARK, 0.6)
# 윗면 버튼
I.poly([(55, 44, H), (69, 44, H), (69, 58, H), (55, 58, H)], '#ffffff')
# 앞면 아래 점자(돋을새김) 한 줄
for c in range(6):
    for n in (1, 2, 4, 5):
        col, row = BR8[n]
        I.dot((6 + c * 5 + col * 1.8, D, 14 - row * 2), 0.9, '#b9b7b2')
# 라벨 띠: 출구에서 앞으로 나와 아래로 휨(조각 이음)
path = [(D, 57), (D + 8, 56.6), (D + 15, 54.6), (D + 20, 50.5), (D + 22.5, 45)]
for (y0, z0), (y1, z1) in zip(path, path[1:]):
    I.poly([(58, y0, z0), (66, y0, z0), (66, y1, z1), (58, y1, z1)], '#ffffff', INK, 1)
# 띠 위 점자(주황) — ⠙⠕⠞
cells = [(1, 4, 5), (1, 3, 5), (2, 3, 4, 5)]
for i, dots in enumerate(cells):
    for n in dots:
        col, row = BR8[n]
        t = 2 + i * 4.4 + row * 1.2
        y = D + t; z = 57 - max(0, t - 8) * 0.3
        I.dot((60.4 + col * 1.6, y, z + 0.2), 1.2, ACC)
open('nemonic-iso.svg', 'w').write(I.svg('네모닉 닷 선화. 흰 정육면체 프린터의 앞쪽 출구에서 점자가 찍힌 라벨 띠가 나와 아래로 휘어 있습니다.'))
