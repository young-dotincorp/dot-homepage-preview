# Dot 홈페이지 리뉴얼 시안 (검토용 · 미확정)

팀 미팅 검토용 시안 A+C입니다. 확정된 디자인·문구가 아니며 검색 엔진에 노출하지 않습니다.

## 작업 방법(12/17 정리)

- 공통 부품(머리말 · 바닥글 · 공용 CSS 버전 · 아이콘 · 링크 · 문구 파일)은 `python3 work/sync-all.py` 하나로 다시 넣는다. 두 번 돌려도 결과가 같다(멱등).
- 원본은 하나만(단일 원천): 쪽마다 아래 둘 중 하나가 원본이다.
  - **생성기가 원본** — 돌리면 지금 html 과 똑같이 나온다: `gen_support` · `gen_usecase` · `gen_svc`(베로니카 · Dot AI) · `gen_dotpad` · `gen_branding` · `gen_a11y` · `gen_irn` · `gen_nwn` · `gen_lab` · `gen_iso`. 이 쪽은 생성기(와 `*-content.py`)를 고치고 다시 돌린다.
  - **html 이 원본** — 생성 뒤 html 을 직접 다듬어 온 쪽: `gen_ir` · `gen_np` · `gen_sw` · `gen_history` · `gen_products` · `gen_dotcell` · `gen_hub` · `gen_legal` · `gen_product` · `build` · `apply-m0`(은퇴 표시 — `--force` 없이는 돌지 않는다) · `apps.html`(12/19 새 첫 구역 — `gen_svc` 가 건너뛴다). 이 쪽은 html 을 직접 고친다.
- 공용 CSS(`assets/*.css`)를 고치면 `?v=` 버전을 올린다(site.css 는 `work/sync-css.py` 의 `V_SITE`). 생성기는 번호를 지금 html 에서 읽으므로 고치지 않아도 된다(`genlib.fresh`). `.pdx-rel`(함께 보면 좋은 것) 본 규칙은 `product.css` 에만 있다.
- 홈 검토본 `home-m0.html` 은 은퇴(홈은 `index.html` 이 원본).
