# work/sync-related.py — 새로 만든 상세 쪽끼리 서로 잇는 «함께 보면 좋은 것» 띠(12/15). 되풀이해도 안전.
#   모듈 · 키오스크 · 네모닉 쪽은 gen_product.py 가 같은 마크업(.pdx-rel)을 이미 만든다. 여기서는 생성기가 다른
#   쪽(닷패드 X · 닷 셀 · 랩)에 같은 띠를 마무리 문의(.sol-end) 바로 앞에 넣거나 바꾼다 → 상세 쪽 6개가 같은 부품으로 서로 이어진다.
#   CSS 는 제품 공용(work/pd-style.css → assets/product.css)에 있다.
#   카드 이름 · 설명은 이미 쓰는 문구(제품 쪽 · 전체 메뉴)만 쓴다.
#   python3 work/sync-related.py
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ARR = '<svg aria-hidden="true" class="ti" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-right"/></svg>'
CARD = {   # 열쇠: (주소, 그림, 영어 이름, 이름, 설명) — 그림이 .svg 면 선화 판(ph ill), 아니면 사진(ph)
 'dotpadx': ('dotpadx.html', 'assets/prd-padx.webp', 'Dot Pad X', '닷패드 X', '300셀 촉각 그래픽과 20셀 점자 디스플레이'),
 'dotcell': ('dotcell.html', 'assets/dotcell-iso.svg?v=1209b', 'Dot Cell', '닷 셀', '세계에서 가장 작고 가벼운 촉각 액추에이터'),
 'module': ('module.html', 'assets/module-iso.svg', 'Dot Module 2.0', '닷 모듈 2.0', '키오스크에 넣는 디지털 점자 부품'),
 'nemonic': ('nemonic.html', 'assets/nemonic-iso.svg', 'Nemonic Dot', '네모닉 닷', '음성으로 말하면 점자 라벨을 출력하는 프린터'),
 'lab': ('lab.html', 'assets/rb-actuator-tip.jpg', 'Robotics · Haptics Lab', '로보틱스 · 햅틱스 랩', '정밀 액추에이터로 만드는 로봇의 손과 촉각 인터페이스'),
 'tw': ('tactileworlds.html', 'assets/tw-iso.svg?v=1209b', 'Tactile Worlds', 'Tactile Worlds', '촉각 그래픽을 찾고 만들고 나누는 곳'),
 'dev': ('developers.html', 'assets/dev-iso.svg?v=1209b', 'Developers', '개발자 허브', '연결 방식과 데이터 형식 안내'),
}
PAGES = {   # 쪽: 이어 줄 3곳 — 같은 기술 줄기(닷 셀 → 모듈 · 랩) · 같이 쓰는 것(Tactile Worlds · 개발자 허브)
 'dotpadx.html': ['tw', 'dotcell', 'dev'],
 'dotcell.html': ['lab', 'module', 'nemonic'],
 'lab.html': ['dotcell', 'module', 'dev'],
}


def li(k):
    h, img, en, ko, d = CARD[k]
    ph = f'<span class="ph ill"><img src="{img}" alt="" loading="lazy"></span>' if ('.svg' in img or '/prd-' in img) else f'<span class="ph"><img src="{img}" alt="" loading="lazy"></span>'
    return f'<li><a href="{h}">{ph}<span class="k">{en}</span><b>{ko}</b><span class="d">{d}</span><span class="go">자세히 {ARR}</span></a></li>'


def section(keys):
    return ('  <section class="rail pdx-rel" aria-labelledby="relTitle">\n    <h2 id="relTitle">함께 보면 좋은 것</h2>\n'
            f'    <ul>{"".join(li(k) for k in keys)}</ul>\n  </section>\n\n')


for f, keys in PAGES.items():
    s = open(f, encoding='utf-8').read()
    s2 = re.sub(r'  <section class="rail pdx-rel".*?</section>\n\n', '', s, flags=re.S)
    i = s2.index('  <section class="sol-end"')
    s2 = s2[:i] + section(keys) + s2[i:]
    if s2 != s:
        open(f, 'w', encoding='utf-8').write(s2)
        print('related', f)
