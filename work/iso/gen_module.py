# 닷 모듈 2.0 아이소메트릭 선화 — 사진(prd-module.webp): 흰 띠 · 가운데 8점 칸 20개(검은 창) · 양쪽 위/아래 버튼
from lib import *
I = Iso(1.9)
L, D, H = 196, 36, 12
I.poly([(-6, -6, 0), (L + 6, -6, 0), (L + 6, D + 8, 0), (-6, D + 8, 0)], '#ebe8e2', 'none', 0)
I.box(0, L, 0, D, 0, H)
# 칸 창(검은 띠)
I.poly([(34, 8, H), (162, 8, H), (162, 28, H), (34, 28, H)], DARK)
raised = {3: (1, 4, 5), 4: (1, 3, 5), 5: (2, 3, 4, 5)}  # ⠙⠕⠞ (dot) 을 가운데 칸에
for c in range(20):
    x0 = 37 + c * 6.2
    I.poly([(x0, 10, H), (x0 + 4.6, 10, H), (x0 + 4.6, 26, H), (x0, 26, H)], '#1a1a1c', '#1a1a1c', 0.5)
    for n, (col, row) in BR8.items():
        hot = n in raised.get(c - 5, ())
        I.dot((x0 + 1.3 + col * 2.1, 12 + row * 3.9, H), 1.7 if hot else 0.9, ACC if hot else '#9a9893')
# 양쪽 버튼(위/아래 삼각)
for xc in (16, 180):
    I.poly([(xc - 6, 14, H), (xc + 6, 14, H), (xc, 6, H)], '#ffffff')
    I.poly([(xc - 6, 22, H), (xc + 6, 22, H), (xc, 30, H)], '#ffffff')
open('module-iso.svg', 'w').write(I.svg('닷 모듈 2.0 선화. 흰 띠 가운데에 8점 점자 칸 20개가 한 줄로 있고, 양쪽 끝에 위아래 버튼이 있습니다.'))
