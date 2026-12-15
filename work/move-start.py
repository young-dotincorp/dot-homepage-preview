# work/move-start.py — 홈의 시작하기(찾고, 만들고, 손끝으로 나누세요)를 Tactile Worlds 쪽으로 옮긴다(12/16 · M0 3단계)
#   - 문구 · 사진 · 링크는 홈 섹션(index.html section.start) 그대로(승인된 문구, 영어도 홈 영어 그대로)
#   - 마크업은 다른 쪽 규칙으로: 제목 data-words(낱말 리빌) + fx-sweep(.lit 뒤 빛 띠), 사진 .up, 손 줄바꿈 없음
#   - 스타일은 공용 부품 assets/start.css (홈 8섹션 적용 때 홈도 같은 파일)
#   - 자리: 어두운 두 구역(첫 화면 · 내 AI 에 부탁) 바로 뒤 — 밝은 쪽으로 넘어가는 첫 구역. 개요(무료로 시작 · 서비스 바로가기) → 읽는 법 → 서비스 자세히 → 질문
#   다시 돌려도 같은 결과(표시 주석 사이를 바꿈)
#   python3 work/move-start.py
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
home = open(ROOT + 'index.html', encoding='utf-8').read()
sec = re.search(r'<section class="start wrap".*?</section>', home, re.S).group(0)

chip = re.search(r'<span class="start-chip">(.*?)</span>', sec).group(1)
lead = re.search(r'<p class="start-lead">(.*?)</p>', sec, re.S).group(1)
acts = re.search(r'<div class="start-actions">(.*?)</div>', sec, re.S).group(1)
img = re.search(r'<img src="([^"]+)" alt="([^"]+)"', sec)
label = re.search(r'<span class="start-label">(.*?)</span>', sec).group(1)
nav = re.search(r'(<nav aria-label="[^"]+">.*?</nav>)', sec, re.S).group(1)
words = re.findall(r'<span class="hw[^"]*"[^>]*>(.*?)</span>', re.search(r'<h2 id="startTitle".*?</h2>', sec, re.S).group(0))
assert len(words) == 4 and nav.count('<a ') == 7, (words, nav.count('<a '))

html = f'''<!-- start:start -->
  <section class="start" id="start" aria-labelledby="startTitle">
    <div class="start-in">
      <span class="start-chip">{chip}</span>
      <span class="start-rule" aria-hidden="true"></span>
      <h2 id="startTitle" class="start-h fx-sweep" data-words>{' '.join(words)}</h2>
      <p class="start-lead">{lead}</p>
      <div class="start-actions">{acts}</div>
      <figure class="start-photo up"><img src="{img.group(1)}" alt="{img.group(2)}" loading="lazy" decoding="async"></figure>
      <div class="start-links">
        <span class="start-label">{label}</span>
        {nav}
      </div>
    </div>
  </section>
<!-- start:end -->
'''

p = ROOT + 'tactileworlds.html'
s = open(p, encoding='utf-8').read()
if '<!-- start:start -->' in s:
    s = re.sub(r'<!-- start:start -->.*?<!-- start:end -->\n', lambda m: html, s, flags=re.S)
else:
    anchor = '  <section class="rail tw-ill"'
    assert anchor in s
    s = s.replace(anchor, html + '\n' + anchor, 1)
link = '<link rel="stylesheet" href="assets/start.css?v=1216a">'
if 'assets/start.css' not in s:
    s = re.sub(r'(<link rel="stylesheet" href="assets/site\.css\?v=[^"]+">)', r'\1\n' + link, s, count=1)
else:
    s = re.sub(r'<link rel="stylesheet" href="assets/start\.css\?v=[^"]+">', link, s)
open(p, 'w', encoding='utf-8').write(s)
print('tactileworlds.html ← 시작하기')
