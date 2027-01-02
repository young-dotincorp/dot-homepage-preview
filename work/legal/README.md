# 법률 문서 원본 (2027-01-02)

회사 홈페이지(dotincorp.com)에서 시행 중인 글을 그대로 옮긴 원본입니다. 문장은 여기서 다듬지 않습니다.

| 파일 | 쪽 | 버전 |
|---|---|---|
| `privacy-v2.ko.txt` · `.en.txt` | privacy.html | 2.0 (2026-12-21, 기존 회원 2027-01-21) |
| `terms-v2.ko.txt` · `.en.txt` | terms.html | 2.0 (같음) |
| `privacy-2017.*` · `terms-2017.*` | privacy-2017.html · terms-2017.html | 이전 버전(2017-02-24). 검색에는 넣지 않음 |
| `consent.ko.txt` · `.en.txt` | careers.html 의 개인정보 동의서 1–5항 | 2024-11-25 |

## 고치는 법

1. txt 를 고칩니다(한국어와 영어의 줄 수와 종류가 같아야 합니다).
2. 버전이나 시행일이 바뀌면 `work/gen_legal2.py` 의 `VER` 도 고칩니다.
3. `python3 work/gen_legal2.py && python3 work/sync-footer.py && python3 work/i18n_extract.py`
4. React 저장소에서 `tools/port_page.py` 로 네 쪽을 다시 옮기고 목차를 `sidenav` 섬으로 바꿉니다.

## 개인정보 보호책임자를 바꿀 때

이름은 아래 세 곳에만 있습니다.

- `privacy-v2` 요약의 «문의» 줄
- `privacy-v2` 제13조 표
- 이용약관 제18조는 대표이사 이름(책임자가 대표이사가 아니게 되어도 그대로)

채용 동의서는 이름을 적지 않고 처리방침 제13조로 연결하므로 고칠 필요가 없습니다.
