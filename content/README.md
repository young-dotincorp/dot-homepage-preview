# content — 페이지 문구 파일 (React 전환 1단계, 12/10)

- `ko/<page>.json` · `ko/common.json`: 지금 HTML 에서 뽑은 한국어 문구. **직접 고치지 않는다** — HTML 을 고치고 `python3 work/sync-all.py`(마지막에 `work/i18n_extract.py`)를 돌리면 다시 만들어진다.
- `en/*.json`: 영어 자리. 열쇠는 ko 와 같고, 빈 값 = 아직 번역 안 함. 다시 뽑아도 써 둔 영어는 지우지 않는다(새 열쇠만 빈 값으로 더함).
- 열쇠: `<가까운 id|page>.<순번>` · 속성은 `<…>@aria-label.<순번>` · 공통 부품은 `head.` `menu.` `foot.`.
- 문구 안의 꾸밈 태그(`<b>` `<a>` `<span>`)는 그대로 둔다 — 번역할 때 태그는 남기고 글만 바꾼다.
- 검사(`work/i18n_extract.py --check`): ① 뽑은 글로 다시 그린 HTML = 원본 ② 뽑지 못한 한글 0 ③ 공통 부품 글이 모든 페이지에서 같음 ④ content/ko 파일만으로 21쪽을 다시 그려도 원본과 같음.
- 아직 안 뺀 것: `<script>` 안의 동적 문구(메인 · Tactile Worlds 가 대부분) — React 단계에서 컴포넌트로 옮기며 뺀다.
- 계획: 프로젝트 문서 `HP-react-i18n-plan-1210.md`.
