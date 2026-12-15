# work/apply-m0.py — 홈 재구성(M0) 6단계: 검토 시안 home-m0.html 을 실제 홈(index.html)으로(12/16)
#   - 8섹션: Dot Pad 사양 → 영상 첫 화면 → Dot Pad 자세히 보기 → 쓰임새(카드 + 영상) → 제품 탭 → 수상 · 함께하는 곳 → 소식 → 문의
#   - 옮긴 섹션(랩 · Inclusive AI · 시작하기 · 숫자 띠 · 선언)은 각 쪽에 이미 있음(#187 · #192~#195) → 홈에서 그 자리로 가는 링크:
#       Dot Pad 사양 «자세히 보기» → dotpadx.html#precision(숫자 띠)
#       제품 탭 Tactile Worlds → tactileworlds.html#start(시작하기) · Dot Veronica → software.html#inclusive-ai(DOT Inclusive AI)
#   - 검토용 꼬리표(m0-note) · 이중 noindex 줄을 빼고, m0-* 이름을 쓰임새 이름(uses-*)으로
#   python3 work/apply-m0.py   (home-m0.html 을 읽어 index.html 을 쓴다. 다시 돌려도 같은 결과)
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
s = open(ROOT + 'home-m0.html', encoding='utf-8').read()
def sub(old, new, cnt=1):
    global s
    assert s.count(old) >= 1, old[:60]
    s = s.replace(old, new, cnt)
sub('<meta name="robots" content="noindex">\n', '')
s = re.sub(r'<div class="m0-note"[^\n]*</div>\n', '', s)
s = re.sub(r'\.m0-note[^\n]*\n', '', s)
s = re.sub(r'\.m0-start[^\n]*\n', '', s)
sub('</style>\n<style id="m0">', '/* 홈 8섹션(12/16 M0): 쓰임새 머리 · 영상을 쓰임새 안으로 · Dot Pad 사양 «자세히 보기» — 앞 style 에 이어 붙임(React 쪽 인라인 파일 번호가 바뀌지 않게) */')
s = s.replace('m0-head', 'uses-head').replace('m0-film', 'uses-film')
sub('#products h2.big-line{margin-top:0;margin-bottom:0}',
    '#products h2.big-line{margin-top:0;margin-bottom:0}\n'
    '.spec .more{display:inline-flex;align-items:center;gap:6px;margin-top:20px;padding:6px 2px;color:var(--ink);font:500 15px var(--f-body);text-decoration:underline 1px;text-underline-offset:5px}\n'
    '.spec .more:hover{text-decoration-thickness:2px}\n'
    '.spec .more svg{transition:transform .15s ease-out}.spec .more:hover svg{transform:translateX(2px)}')
# Dot Pad 사양 → 숫자 띠
dl_end = s.index('</dl>', s.index('id="specTitle"')) + len('</dl>')
s = s[:dl_end] + '\n      <a class="more" href="dotpadx.html#precision">자세히 보기 <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><use href="assets/icons.svg?v=1209a#i-arrow-right"/></svg></a>' + s[dl_end:]
# 제품 탭 → 옮긴 섹션
sub('<a class="btn btn-light" href="https://tactileworlds.com/">Tactile Worlds 가기', '<a class="btn btn-light" href="tactileworlds.html#start">Tactile Worlds 가기')
sub('<a class="btn btn-light" href="https://store.dotincorp.com/">Dot Veronica 살펴보기', '<a class="btn btn-light" href="software.html#inclusive-ai">Dot Veronica 살펴보기')
sub('<!-- M0: DOT Inclusive AI → AI 쪽(software.html) · 시작하기(찾고, 만들고…) → Tactile Worlds 쪽 -->',
    '<!-- M0(12/16): 옮긴 섹션 — 랩 → lab.html · DOT Inclusive AI → software.html#inclusive-ai · 시작하기 → tactileworlds.html#start · 숫자 띠 → dotpadx.html#precision · 선언 → company.html#mission -->')
open(ROOT + 'index.html', 'w', encoding='utf-8').write(s)
print('index.html ← home-m0.html (8섹션)')
