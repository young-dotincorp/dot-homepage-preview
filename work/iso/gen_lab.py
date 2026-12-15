# 로보틱스 · 햅틱스 랩 아이소메트릭 선화 — 로봇 손가락(마디 셋 + 검은 관절) 끝마디 윗면의 액추에이터 핀 패드.
# 핀 일부가 올라와(주황) 쥐는 면을 만든다 — dotincorp.com «초박형 액추에이터 … 맞춤형 파지면»
# 화풍은 닷 셀 선화와 같음: 같은 lib · 원기둥 핀(cyl) · 선 굵기 · 바닥 그림자 · 주황(ACC) 하나만 강조
from lib import *
from gen_more import cyl, svg
I = Iso(2.6)
I.poly([(-4, -4, 0), (112, -4, 0), (112, 36, 0), (-4, 36, 0)], '#ebe8e2', 'none', 0)
# 뿌리 마디 → 관절 → 가운데 마디 → 관절 → 끝마디 (끝으로 갈수록 살짝 얇게)
I.box(0, 26, 3, 29, 2, 20)
I.box(26, 31, 6, 26, 5, 17, top=DARK2, front=DARK, side=DARK2)
I.box(31, 55, 4, 28, 3, 18)
I.box(55, 60, 7, 25, 6, 16, top=DARK2, front=DARK, side=DARK2)
x0, x1, y0, y1, top = 60, 108, 4, 28, 17
I.box(x0, x1, y0, y1, 3, top)
# 핀 패드(검은 판) + 5 × 3 원기둥 핀: 올라온 핀은 주황, 나머지는 회색 머리
I.poly([(x0 + 4, y0 + 3, top), (x1 - 4, y0 + 3, top), (x1 - 4, y1 - 3, top), (x0 + 4, y1 - 3, top)], DARK)
up = {(1, 0): 5, (2, 0): 6, (1, 1): 6, (2, 1): 8, (3, 1): 5, (2, 2): 5}
pins = [(c, r) for r in range(3) for c in range(5)]
for c, r in sorted(pins, key=lambda p: p[0] + p[1] * .9):
    x, y = x0 + 10 + c * 7, y0 + 7 + r * 5
    h = up.get((c, r), 0)
    if h: cyl(I, x, y, top, top + h, 1.9, ACC, side='#c8461d')
    else: cyl(I, x, y, top, top + .8, 1.9, '#d9d6cf', side='#9a9893')
open('lab-iso.svg', 'w').write(svg(I, '로보틱스 · 햅틱스 랩 선화. 마디 세 개로 된 로봇 손가락 끝마디 윗면에 핀 패드가 있고, 핀 몇 개가 주황색으로 올라와 쥐는 면을 만듭니다.'))
print('ok')
