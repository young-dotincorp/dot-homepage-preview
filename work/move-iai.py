# work/move-iai.py — 홈의 DOT Inclusive AI 를 소프트웨어 쪽(software.html)으로 옮긴다(12/16 · M0 2단계)
#   - 문구 · 사진 · 아이콘은 홈 섹션(index.html #inclusive-ai) 그대로(이미 승인된 문구, 영어도 홈 영어 그대로)
#   - 마크업은 다른 쪽 규칙으로: 제목 data-words(낱말 리빌) + fx-sweep(.lit 뒤 그라데이션 흐름), 떠오름 .up, 손 줄바꿈 없음
#   - 스타일은 공용 부품 assets/iai.css (홈 8섹션 적용 때 홈도 같은 파일을 씀)
#   - 자리: 첫 화면(두 갈래 소개) 바로 뒤 — 왜(포용 AI 원칙) → 무엇(베로니카 · 내 AI) → 비교 → 연결 순서
#   다시 돌려도 같은 결과(표시 주석 사이를 바꿈)
#   python3 work/move-iai.py
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
home = open(ROOT + 'index.html', encoding='utf-8').read()
sec = re.search(r'<section class="iai wrap" id="inclusive-ai".*?</section>', home, re.S).group(0)

chips = re.findall(r'<li>(<svg.*?</svg>)<span>(.*?)</span></li>', re.search(r'<ul class="iai-chips">(.*?)</ul>', sec, re.S).group(1), re.S)
items = re.findall(r'<li class="iai-r"><span class="ic">(<svg.*?</svg>)</span><div><b>(.*?)</b><span>(.*?)</span></div></li>', sec, re.S)
lead_p = re.search(r'<div class="iai-lead iai-r">.*?<p>(.*?)</p>', sec, re.S).group(1)
head_p = re.search(r'<div class="iai-head iai-r">.*?</h2>\s*<p>(.*?)</p>', sec, re.S).group(1)
fig = re.search(r'<img src="(assets/iai-desk[^"]+)" alt="([^"]+)"', sec)
assert len(chips) == 3 and len(items) == 3, (len(chips), len(items))

def ul(svg):  # 칩 아이콘 24px 그대로, 목록 아이콘 22px 그대로
    return svg

html = f'''<!-- iai:start -->
  <section class="iai" id="inclusive-ai" aria-labelledby="iaiTitle">
    <div class="rail">
      <div class="iai-head">
        <h2 id="iaiTitle" class="fx-sweep" data-words>DOT Inclusive AI</h2>
        <p>{head_p}</p>
        <ul class="iai-chips">''' + ''.join(f'<li>{s}<span>{t}</span></li>' for s, t in chips) + f'''</ul>
      </div>
      <figure class="iai-fig up"><img src="{fig.group(1)}" alt="{fig.group(2)}" loading="lazy" decoding="async"></figure>
      <div class="iai-row">
        <div class="iai-lead up"><h3 data-words>모두를 위한 <em>AI</em>를 만듭니다.</h3><p>{lead_p}</p></div>
        <ol class="iai-list">''' + ''.join(f'<li class="up"><span class="ic">{s}</span><div><b>{b}</b><span>{t}</span></div></li>' for s, b, t in items) + '''</ol>
      </div>
    </div>
  </section>
<!-- iai:end -->
'''

p = ROOT + 'software.html'
sw = open(p, encoding='utf-8').read()
if '<!-- iai:start -->' in sw:
    sw = re.sub(r'<!-- iai:start -->.*?<!-- iai:end -->\n', lambda m: html, sw, flags=re.S)
else:
    anchor = '  <section class="p-biz aura"'
    assert anchor in sw
    sw = sw.replace(anchor, html + '\n' + anchor, 1)
link = '<link rel="stylesheet" href="assets/iai.css?v=1216a">'
if 'assets/iai.css' not in sw:
    sw = re.sub(r'(<link rel="stylesheet" href="assets/site\.css\?v=[^"]+">)', r'\1\n' + link, sw, count=1)
else:
    sw = re.sub(r'<link rel="stylesheet" href="assets/iai\.css\?v=[^"]+">', link, sw)
open(p, 'w', encoding='utf-8').write(sw)
print('software.html ← DOT Inclusive AI')
