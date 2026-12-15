# work/sync-all.py — 공통 부품을 모든 페이지에 다시 넣는다(12/09). 생성기(build.py · gen_*.py)를 돌린 뒤 이것 하나만 돌린다.
#   순서: 옛 문의 링크(link-contact) → 옛 링크 중 우리 페이지가 생긴 것(link-old) → 머리말(sync-header) → 바닥글(sync-footer) → 공용 CSS 링크(sync-css) → 아이콘(sync-icons) → 링크 화살표 기준(sync-arrows: ↗ 다른 사이트 · → 우리 다른 페이지 · ↓ 같은 페이지) → 문구 파일(i18n_extract: content/ko·en, 12/10) → 스크립트 문구(ui_extract: T('…') → content/ko·en/ui.json)
#   python3 work/sync-all.py
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
for name in ('link-contact.py', 'link-old.py', 'sync-header.py', 'sync-footer.py', 'sync-css.py', 'sync-icons.py', 'sync-arrows.py', 'sync-related.py', 'i18n_extract.py', 'ui_extract.py'):
    print('▶', name)
    subprocess.run([sys.executable, os.path.join(here, name)], check=True)
