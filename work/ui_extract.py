#!/usr/bin/env python3
"""스크립트가 만드는 문구를 content/ko·en/ui.json 으로 뺀다 (12/10).

스크립트 안 한국어는 T('한국어') 로 감싼다(gettext 방식). 열쇠 = 한국어 원문 그대로.
  function T(s,v){var d=window.DOT_UI,r=d&&d[s]||s; ...}   ← 각 스크립트 맨 위 한 줄
  - 한국어 페이지: window.DOT_UI 없음 → 원문 그대로.
  - 영어 페이지(React 빌드): 머리에서 window.DOT_UI = content/en/ui.json 를 먼저 넣는다.
  - 값이 들어가는 문구는 자리표시 {n} 처럼: T('{n} 멈춤',{n:이름})
이 스크립트
  - assets/*.js · 페이지 *.html 의 <script> · work/tw-script.js 에서 T('…') T("…") 문구를 모은다.
  - ko/ui.json = {원문: 원문}. en/ui.json = 써 둔 영어는 그대로, 새 문구는 빈 값
    (페이지 문구 쌍에 같은 한국어가 있으면 그 영어로 미리 채운다).
  - 쓰는 곳(파일 이름)을 ui-where.json 에 남긴다 — 번역할 때 어디 글인지 보려고.
쓰기: python3 work/ui_extract.py        검사만: --check (스크립트 안 감싸지 않은 한글 문구 수를 알림)
"""
import glob, json, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'content')
LIT = re.compile(r"""\bT\(\s*(?:'((?:[^'\\\n]|\\.)*)'|"((?:[^"\\\n]|\\.)*)")""")
KO = re.compile('[가-힣]')
LEAD = re.compile(r'^<b>[^<]*</b>\s*(.+)$', re.S)
TAG = re.compile(r'<[^>]+>')
DATA = re.compile(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', re.S)
SCRIPT = re.compile(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', re.S)


def sources():
    for f in sorted(glob.glob(os.path.join(ROOT, 'assets', '*.js'))):
        yield os.path.relpath(f, ROOT), open(f, encoding='utf-8').read()
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        yield os.path.relpath(f, ROOT), '\n'.join(SCRIPT.findall(open(f, encoding='utf-8').read()))
    # 스크립트가 읽는 자료 묶음(<script type="application/json">)의 한국어 값 — 쓰는 곳에서 T(d.n) 처럼 감싼다
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        for blob in DATA.findall(open(f, encoding='utf-8').read()):
            yield os.path.relpath(f, ROOT) + '#data', blob
    f = os.path.join(ROOT, 'work', 'tw-script.js')
    if os.path.exists(f):
        yield 'work/tw-script.js', open(f, encoding='utf-8').read()


def unesc(s):
    return re.sub(r'\\(.)', r'\1', s)


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values():
            yield from strings(x)


def collect():
    found, where = {}, {}
    for name, js in sources():
        if name.endswith('#data'):
            lits = list(strings(json.loads(js)))
        else:
            lits = [unesc(m.group(1) if m.group(1) is not None else m.group(2)) for m in LIT.finditer(js)]
        for s in lits:
            if not KO.search(s):
                continue
            found.setdefault(s, s)
            where.setdefault(s, [])
            if name not in where[s]:
                where[s].append(name)
    return found, where


def page_pairs():
    """페이지 문구 쌍: 한국어 → 영어 (같은 한국어 문구가 이미 번역돼 있으면 쓴다)."""
    pairs = {}
    for f in glob.glob(os.path.join(OUT, 'ko', '*.json')):
        n = os.path.basename(f)
        if n == 'ui.json':
            continue
        e = os.path.join(OUT, 'en', n)
        if not os.path.exists(e):
            continue
        ko, en = json.load(open(f, encoding='utf-8')), json.load(open(e, encoding='utf-8'))
        for k, v in ko.items():
            if not en.get(k):
                continue
            pairs.setdefault(v.strip(), en[k].strip())
            # 꾸밈 태그만 두른 문구(<small>핵심 기술</small>)는 태그를 벗겨서도 맞춘다
            kv, ev = TAG.sub('', v).strip(), TAG.sub('', en[k]).strip()
            if kv and ev and kv != v.strip():
                pairs.setdefault(kv, ev)
            # <b>이름.</b> 설명 → 설명끼리도 맞춘다(메인 로봇 카드처럼 스크립트가 이름·설명을 따로 쓰는 곳)
            mk, me = LEAD.match(v.strip()), LEAD.match(en[k].strip())
            if mk and me:
                pairs.setdefault(mk.group(1).strip(), me.group(1).strip())
    return pairs


def main():
    check = '--check' in sys.argv
    found, where = collect()
    keys = sorted(found)
    en_path = os.path.join(OUT, 'en', 'ui.json')
    old = json.load(open(en_path, encoding='utf-8')) if os.path.exists(en_path) else {}
    pairs = page_pairs()
    en, pre = {}, 0
    for k in keys:
        if old.get(k):
            en[k] = old[k]
        elif pairs.get(k):
            en[k] = pairs[k]; pre += 1
        else:
            en[k] = ''
    todo = [k for k in keys if not en[k]]
    gone = [k for k in old if k not in found]
    print('ui 문구 %d개 · 영어 있음 %d · 페이지 쌍에서 채움 %d · 빈 값 %d · 더는 안 쓰는 것 %d'
          % (len(keys), len(keys) - len(todo), pre, len(todo), len(gone)))
    if check:
        return 0
    json.dump({k: k for k in keys}, open(os.path.join(OUT, 'ko', 'ui.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(OUT, 'ko', 'ui.json'), 'a', encoding='utf-8').write('\n')
    json.dump(en, open(en_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(en_path, 'a', encoding='utf-8').write('\n')
    json.dump({k: where[k] for k in keys}, open(os.path.join(OUT, 'ui-where.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(OUT, 'ui-where.json'), 'a', encoding='utf-8').write('\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
