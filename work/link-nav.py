# work/link-nav.py — 페이지끼리 잇기(12/07). 빌드 뒤에 모든 페이지에 돌린다. 되풀이해도 안전.
#   Products → dotpadx.html · Tactile Worlds → tactileworlds.html (머리띠 · 전체 메뉴 · 바닥 목록)
#   Software 는 아직 페이지가 없어 홈의 제품 구역 그대로.
import glob, re
MAP = {"Products": "dotpadx.html", "Tactile Worlds": "tactileworlds.html"}
for f in glob.glob("*.html"):
    s = open(f, encoding="utf8").read(); o = s
    for label, url in MAP.items():
        s = re.sub(r'<a href="(?:index\.html)?#products"( aria-current="page")?>' + re.escape(label) + '</a>',
                   lambda m: f'<a href="{url}"{m.group(1) if f == url else ""}>{label}</a>', s)
        s = re.sub(r'<a href="(?:index\.html)?#products"((?: onClick="\{\{ closeMenu \}\}")?)><span class="n">(\d\d)</span><span class="t">' + re.escape(label) + '</span>',
                   lambda m: f'<a href="{url}"{m.group(1)}><span class="n">{m.group(2)}</span><span class="t">{label}</span>', s)
    if f == "index.html":
        s = s.replace('<a class="btn btn-light" href="#">Dot Pad 살펴보기', '<a class="btn btn-light" href="dotpadx.html">Dot Pad 살펴보기')
    if s != o:
        open(f, "w", encoding="utf8").write(s); print("linked", f)

# 12/08 — Products 맨 위 메뉴는 제품 전체 보기(products.html) 로. 닷 패드 X 는 메가 메뉴·제품 카드에서 간다.
#   머리띠 · 전체 메뉴 · 바닥 목록의 «Products» 링크만 바꾸고, 본문 «Dot Pad 살펴보기» 단추는 dotpadx.html 그대로.
for f in glob.glob("*.html"):
    s = open(f, encoding="utf8").read(); o = s
    cur = ' aria-current="page"' if f == "products.html" else ""
    s = re.sub(r'<a href="dotpadx\.html"(?: aria-current="page")?>Products</a>', f'<a href="products.html"{cur}>Products</a>', s)
    s = re.sub(r'<a href="dotpadx\.html"(?: aria-current="page")?((?: onClick="\{\{ closeMenu \}\}")?)><span class="n">(\d\d)</span><span class="t">Products</span>',
               lambda m: f'<a href="products.html"{cur}{m.group(1)}><span class="n">{m.group(2)}</span><span class="t">Products</span>', s)
    if s != o:
        open(f, "w", encoding="utf8").write(s); print("products-linked", f)
