#!/usr/bin/env python3
"""공유 그림(카카오톡 · 링크드인 · X 미리보기 1200×630)과 사이트 아이콘을 만든다.

- 공유 그림: 이미 쓰는 사진을 자르기만 한다(그림은 고치지 않음). 배경이 비어 있는 제품 사진은 사이트 바탕색 위에 그대로 올린다.
  webp 를 못 읽는 서비스가 있어 jpg 로 낸다. 쪽마다 어느 그림을 쓸지는 dot-homepage src/site/meta.mjs 의 표가 정한다.
- 아이콘: 지금 회사 홈페이지(dotincorp.com) 아이콘과 같은 모양 — 공식 로고 파일의 점자 부분만 주황 바탕에 올린다.

쓰기: python3 work/gen_share.py   (Pillow · cairosvg 필요)
"""
import io, os, re
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A = 'assets/'
W, H = 1200, 630
PAPER = '#ededeb'
# 이름: (원본, 방식, 세로 자리 0~1)  cover = 꽉 채워 자르기 · fit = 바탕색 위에 통째로
SHARE = {
    'pad': ('with-ipad.webp', 'cover', .5), 'people': ('co-two-people.webp', 'cover', .6), 'reading': ('nvda-code.webp', 'cover', .5),
    'worlds': ('co-tib.webp', 'cover', .5), 'apps': ('sol-apps-cut.webp', 'cover', .5), 'padx': ('prd-padx.webp', 'fit', .5),
    'dotcell': ('dotcell-act-poster.jpg', 'cover', .5), 'module': ('prd-module.webp', 'fit', .5), 'nemonic': ('prd-nemonic.webp', 'cover', .75),
    'kiosk': ('prd-kiosk.webp', 'fit', .5), 'lab': ('rb-actuator-tip.jpg', 'cover', .5),
}
os.makedirs(A + 'share', exist_ok=True)
for name, (src, how, pos) in SHARE.items():
    im = Image.open(A + src).convert('RGBA')
    bg = Image.new('RGBA', im.size, PAPER); bg.alpha_composite(im)
    if how == 'cover':
        k = max(W / im.width, H / im.height)
        im = bg.convert('RGB').resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        x, y = (im.width - W) // 2, round((im.height - H) * pos)
        out = im.crop((x, y, x + W, y + H))
    else:
        flat = im.getchannel('A').getextrema()[0] == 255
        out = Image.new('RGB', (W, H), bg.convert('RGB').getpixel((2, 2)) if flat else PAPER)
        box = im.getchannel('A').getbbox(); bg = bg.crop(box).convert('RGB')
        k = min(W * .8 / bg.width, H * (1 if flat else .84) / bg.height)
        bg = bg.resize((round(bg.width * k), round(bg.height * k)), Image.LANCZOS)
        out.paste(bg, ((W - bg.width) // 2, (H - bg.height) // 2))
    out.save(f'{A}share/{name}.jpg', quality=84, optimize=True, progressive=True)
    print('✓', name, os.path.getsize(f'{A}share/{name}.jpg') // 1024, 'KB')

# 아이콘 — 로고의 점자 여섯 점(x 380 오른쪽 path)
import cairosvg
logo = open(A + 'dot_logo_noaccent.svg').read()
dots = [d for d in re.findall(r'<path d="([^"]+)"', logo) if float(re.match(r'M([\d.]+)', d)[1]) > 380]
assert len(dots) == 6
K = .53
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="#f15a2b" d="M0 0h64v64H0z"/>'
       f'<g fill="#fff" transform="translate(32 32) scale({K}) translate(-404.6 -65.4)">' + ''.join(f'<path d="{d}"/>' for d in dots) + '</g></svg>\n')
os.makedirs(A + 'icon', exist_ok=True)
open(A + 'icon/icon.svg', 'w').write(svg)
png = lambda n: Image.open(io.BytesIO(cairosvg.svg2png(svg.encode(), output_width=n, output_height=n))).convert('RGB')
for n, f in ((96, 'icon-96'), (180, 'apple-touch-icon'), (192, 'icon-192'), (512, 'icon-512')):
    png(n).save(f'{A}icon/{f}.png', optimize=True)
png(48).save(A + 'icon/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
print('✓ 아이콘')
