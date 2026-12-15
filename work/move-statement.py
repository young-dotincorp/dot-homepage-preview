# work/move-statement.py — 홈의 선언 문구(모두에게 열린 세상을, 점 하나씩)를 회사 소개 쪽으로 옮긴다(12/16 · M0 5단계)
#   - 문구는 홈 그대로(승인된 문구, 영어도 홈 ui 사전 그대로). 홈은 «|» 손 줄바꿈 한 문단 → 큰 제목 <h2> + 받침 문장 <p> 로 구조를 나눔
#   - 스타일은 공용 부품 assets/statement.css (홈 8섹션 적용 때 홈도 같은 파일)
#   - 자리: 첫 화면 영상(닷은 … 미래를 꿈꿉니다) 바로 뒤 — 비전 → 미션 → 01 Dot Pad · 02 사람 · 03 Tactile Worlds. 어두운 영상 사이 밝은 쉼표
#   다시 돌려도 같은 결과(표시 주석 사이를 바꿈)
#   python3 work/move-statement.py
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
home = open(ROOT + 'index.html', encoding='utf-8').read()
line = re.search(r"this\.lines = \[\s*T\('([^']+)'\)", home).group(1)
title, sub = [t.strip() for t in line.split('|')]
html = f'''<!-- statement:start -->
  <section class="statement" id="mission" aria-labelledby="missionTitle">
    <h2 id="missionTitle" class="fx-sweep" data-words>{title}</h2>
    <p class="sub up">{sub}</p>
  </section>
<!-- statement:end -->
'''
p = ROOT + 'company.html'
s = open(p, encoding='utf-8').read()
if '<!-- statement:start -->' in s:
    s = re.sub(r'<!-- statement:start -->.*?<!-- statement:end -->\n', lambda m: html, s, flags=re.S)
else:
    anchor = '  <!-- 01 닷패드 -->'
    assert anchor in s
    s = s.replace(anchor, html + '\n' + anchor, 1)
css = '<link rel="stylesheet" href="assets/statement.css?v=1216a">'
if 'assets/statement.css' not in s:
    s = re.sub(r'(<link rel="stylesheet" href="assets/site\.css\?v=[^"]+">)', r'\1\n' + css, s, count=1)
else:
    s = re.sub(r'<link rel="stylesheet" href="assets/statement\.css\?v=[^"]+">', css, s)
open(p, 'w', encoding='utf-8').write(s)
print('company.html ← 선언 문구:', title, '/', sub)
