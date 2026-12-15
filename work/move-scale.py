# work/move-scale.py — 홈의 숫자 띠(손끝을 위해, 정밀하게)를 닷 패드 X 쪽으로 옮긴다(12/16 · M0 4단계)
#   - 문구 · 아이콘 · 세 칸은 홈 섹션(index.html section.scale) 그대로(승인된 문구, 영어도 홈 영어 그대로)
#   - 마크업은 다른 쪽 규칙으로: 제목을 <h2>(홈은 <p>) + data-words + fx-sweep, 패널 .up, 손 줄바꿈 없음
#   - 첫 칸 핀 띠: 홈 상태 관리(ref) 대신 assets/tstrip.js (work/build-tstrip.py 가 홈 그림 정의로 만듦)
#   - 스타일은 공용 부품 assets/scale.css (홈 8섹션 적용 때 홈도 같은 파일)
#   - 자리: 기능 소개(사양 표) 바로 앞 — 주요 기능 → 큰 숫자 셋(요약) → 사양 표(전체). 긴 밝은 구간 가운데 어두운 패널로 강약
#   다시 돌려도 같은 결과(표시 주석 사이를 바꿈)
#   python3 work/move-scale.py
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
home = open(ROOT + 'index.html', encoding='utf-8').read()
sec = re.search(r'<section class="scale wrap".*?</section>', home, re.S).group(0)
words = re.findall(r'<span class="hw"[^>]*>(.*?)</span>', re.search(r'<p class="big-line[^"]*" id="numTitle">.*?</p>', sec, re.S).group(0))
lead = re.search(r'<p class="scale-lead">(.*?)</p>', sec, re.S).group(1)
panel = re.search(r'(<div class="scale-panel">.*</div>)\s*</div>\s*</section>', sec, re.S).group(1)
panel = re.sub(r'<canvas class="tstrip"[^>]*></canvas>', '<canvas class="tstrip" aria-hidden="true"></canvas>', panel)
panel = panel.replace('<div class="scale-panel">', '<div class="scale-panel up">', 1)
assert len(words) == 3 and panel.count('class="sc-col"') == 3 and '{{' not in panel, (words, panel.count('sc-col'))
panel = '\n'.join('      ' + l.strip() for l in panel.split('\n') if l.strip())

html = f'''<!-- scale:start -->
  <section class="scale" id="precision" aria-labelledby="numTitle">
    <div class="rail">
      <h2 id="numTitle" class="big-line fx-sweep" data-words>{' '.join(words)}</h2>
      <p class="scale-lead">{lead}</p>
{panel}
    </div>
  </section>
<!-- scale:end -->
'''

p = ROOT + 'dotpadx.html'
s = open(p, encoding='utf-8').read()
if '<!-- scale:start -->' in s:
    s = re.sub(r'<!-- scale:start -->.*?<!-- scale:end -->\n', lambda m: html, s, flags=re.S)
else:
    anchor = '  <section class="rail pd-table"'
    assert anchor in s
    s = s.replace(anchor, html + '\n' + anchor, 1)
css = '<link rel="stylesheet" href="assets/scale.css?v=1216a">'
if 'assets/scale.css' not in s:
    s = re.sub(r'(<link rel="stylesheet" href="assets/site\.css\?v=[^"]+">)', r'\1\n' + css, s, count=1)
else:
    s = re.sub(r'<link rel="stylesheet" href="assets/scale\.css\?v=[^"]+">', css, s)
js = '<script src="assets/tstrip.js?v=1216a" defer></script>'
if 'assets/tstrip.js' not in s:
    s = re.sub(r'(<script src="assets/site\.js\?v=[^"]+" defer></script>)', r'\1\n' + js, s, count=1)
else:
    s = re.sub(r'<script src="assets/tstrip\.js\?v=[^"]+" defer></script>', js, s)
open(p, 'w', encoding='utf-8').write(s)
print('dotpadx.html ← 숫자 띠')
