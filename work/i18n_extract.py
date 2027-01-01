#!/usr/bin/env python3
"""페이지 글을 문구 파일(content/ko/*.json)로 뺀다 — React 전환 1단계 (HP-react-i18n-plan-1210 §2-1).

원칙
- HTML 이 여전히 원본이다. 이 스크립트는 글만 뽑아 JSON 으로 두고, 그 JSON 으로 페이지를 «다시 그려도»
  원래 파일과 한 글자도 다르지 않은지(round-trip) 확인한다. 디자인·구조는 손대지 않는다.
- 문구 단위 = 번역하는 사람이 읽는 한 덩어리. 형제 사이에 이어진 글 + 글 꾸밈 태그(b·strong·em·a·span·br…)를
  한 덩어리로 묶는다. 아이콘(svg)·블록 태그가 나오면 끊는다. 덩어리 안의 꾸밈 태그는 그대로(HTML) 둔다.
- 속성 문구: alt · aria-label · title · placeholder · meta description/og:title/og:description · <title>.
- 공통 부품(머리말 header.fhead · 전체 메뉴 #fmenu · 바닥글 footer.site-foot)의 글은 content/ko/common.json 한 곳에 둔다.
  페이지마다 같은 열쇠의 글이 다르면 «공통인데 다름»으로 알린다(어긋남 찾기).
- 빼지 않는 것: <script> · <style> · 주석. 스크립트 안의 한글(동적 문구)은 따로 세어 알린다(React 단계에서 옮김).

검사(하나라도 틀리면 종료 코드 1)
  ① round-trip: 뽑은 글로 다시 그린 HTML == 원래 HTML(바이트 단위)
  ② 남은 한글 0: 뽑은 자리를 지운 HTML 에서 script·style·주석 밖에 한글이 남지 않음
  ③ 공통 부품 글이 모든 페이지에서 같음(다르면 목록)
  ④ content/ko 파일(common + 페이지)만으로 다시 그려도 21쪽이 원본과 같음 — 페이지를 고치고 다시 뽑지 않으면 여기서 걸린다

쓰기: python3 work/i18n_extract.py            # 검사 + content/ko·en 쓰기
      python3 work/i18n_extract.py --check    # 검사만(쓰지 않음)
"""
import html.parser, json, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'content')
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
RAW = {'script', 'style'}
INLINE = {'a', 'b', 'strong', 'em', 'span', 'br', 'sup', 'sub', 'small', 'mark', 'u', 's', 'code', 'abbr', 'time', 'kbd', 'q', 'cite', 'dfn', 'wbr', 'bdi'}
ATTRS = ('alt', 'aria-label', 'title', 'placeholder')
META_NAMES = {'description', 'og:title', 'og:description', 'twitter:title', 'twitter:description'}
SKIP = {'admin.html'}           # 관리자 시안 — 사이트 페이지가 아니다
HANGUL = re.compile(r'[가-힣ㄱ-ㅎㅏ-ㅣ]')
TEMPLATE = re.compile(r'^\s*\{\{.*\}\}\s*$', re.S)
WORDY = re.compile(r'[^\W\d_]', re.U)          # 글자(어느 말이든)가 하나라도 있어야 문구로 친다


class Node:
    __slots__ = ('tag', 'attrs', 'start', 'open_end', 'close_start', 'end', 'kids', 'parent', 'text')

    def __init__(self, tag, attrs=None, start=0, open_end=0, parent=None):
        self.tag, self.attrs, self.start, self.open_end = tag, attrs or {}, start, open_end
        self.close_start = self.end = None
        self.kids, self.parent, self.text = [], parent, None


class Tree(html.parser.HTMLParser):
    """html.parser 로 나무를 만들되, 모든 마디에 원문 위치(문자 offset)를 단다."""

    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.line_off = [0]
        for m in re.finditer('\n', src):
            self.line_off.append(m.end())
        self.root = Node('#root', start=0, open_end=0)
        self.cur = self.root
        self.comments = []
        self.feed(src)
        self.close()
        self.root.close_start = self.root.end = len(src)

    def off(self):
        ln, col = self.getpos()
        return self.line_off[ln - 1] + col

    def handle_starttag(self, tag, attrs):
        s = self.off()
        raw = self.get_starttag_text()
        n = Node(tag, dict(attrs), s, s + len(raw), self.cur)
        self.cur.kids.append(n)
        if tag in VOID or raw.endswith('/>'):
            n.close_start = n.end = n.open_end
        else:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        s = self.off()
        raw = self.get_starttag_text()
        n = Node(tag, dict(attrs), s, s + len(raw), self.cur)
        n.close_start = n.end = n.open_end
        self.cur.kids.append(n)

    def handle_endtag(self, tag):
        s = self.off()
        e = self.src.index('>', s) + 1
        n = self.cur
        while n is not self.root and n.tag != tag:      # 닫는 태그를 빠뜨린 마디는 여기서 함께 닫는다
            n.close_start = n.end = s
            n = n.parent
        if n is self.root:
            return
        n.close_start, n.end = s, e
        self.cur = n.parent

    def _text(self, data):
        s = self.off()
        t = Node('#text', start=s, open_end=s, parent=self.cur)
        t.close_start = t.end = s + len(data)
        t.text = data
        self.cur.kids.append(t)

    handle_data = _text
    handle_entityref = lambda self, name: self._text('&' + name + ';')
    handle_charref = lambda self, name: self._text('&#' + name + ';')

    def handle_comment(self, data):
        s = self.off()
        self.comments.append((s, s + len(data) + 7))

    def handle_decl(self, decl):
        pass


def has_class(n, c):
    return c in (n.attrs.get('class') or '').split()


def part_of(n):
    """공통 부품이면 그 이름, 아니면 None"""
    p = n
    while p is not None:
        if p.tag == 'header' and has_class(p, 'fhead'):
            return 'head'
        if p.attrs.get('id') == 'fmenu' or (p.tag == 'div' and has_class(p, 'fmenu') and p.attrs.get('role') == 'dialog'):
            return 'menu'                    # 메인은 틀 안이라 id 없이 같은 전체 메뉴(12/10 React 에서 공통 부품으로 합침)
        if p.tag == 'footer' and has_class(p, 'site-foot'):
            return 'foot'
        p = p.parent
    return None


def anchor_of(n):
    """열쇠의 앞부분 — 가장 가까운 id, 없으면 가장 가까운 section 의 순번"""
    p = n.parent
    while p is not None and p.tag != '#root':
        if p.attrs.get('id'):
            return p.attrs['id']
        p = p.parent
    return 'page'


def is_inline_run_member(n):
    if n.tag == '#text':
        return True
    if n.tag in INLINE:
        return all(is_inline_run_member(k) for k in n.kids)
    if n.tag == 'i':                                  # 글이 든 <i> 만 꾸밈으로 본다(빈 <i> 는 장식 — 덩어리를 끊지 않게 함께 둔다)
        return all(k.tag == '#text' for k in n.kids)
    return False


def visible_text(n):
    if n.tag == '#text':
        return n.text
    return ''.join(visible_text(k) for k in n.kids)


def groups(parent):
    """parent 의 자식을 이어진 «꾸밈 무리»와 그 밖의 마디로 나눈다 → [('run', [nodes]) | ('node', node)]"""
    out, cur = [], []
    for k in parent.kids:
        if is_inline_run_member(k):
            cur.append(k)
        else:
            if cur:
                out.append(('run', cur)); cur = []
            out.append(('node', k))
    if cur:
        out.append(('run', cur))
    return out


def direct_words(ns):
    """무리 바로 아래 글(꾸밈 태그 밖)에 글자가 있는가 — 없으면 링크 목록 같은 «요소만 늘어선» 무리"""
    return any(n.tag == '#text' and WORDY.search(n.text) for n in ns)


def visible_text_list(ns):
    return ''.join(visible_text(n) for n in ns)


def collect(tree, src):
    """[(start, end, kind, part, anchor)] — 글 덩어리와 속성 값의 원문 위치"""
    segs = []

    def trim(s, e):
        sub = src[s:e]
        ls = len(sub) - len(sub.lstrip())
        rs = len(sub) - len(sub.rstrip())
        return s + ls, e - rs

    def walk(n):
        if n.tag in RAW:
            return
        if n.tag != '#text':
            # 속성 문구
            raw = src[n.start:n.open_end]
            data_attrs = tuple(sorted({m.group(1) for m in re.finditer(r'\s(data-[\w-]+)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', raw) if HANGUL.search(m.group(2) or m.group(3) or '')}))
            vals = ('value',) if n.tag in ('input', 'option', 'button') and HANGUL.search(n.attrs.get('value') or '') else ()
            for a in ATTRS + data_attrs + vals + (('content',) if n.tag == 'meta' and (n.attrs.get('name') in META_NAMES or n.attrs.get('property') in META_NAMES) else ()):
                for m in re.finditer(r'\s' + re.escape(a) + r'\s*=\s*("([^"]*)"|\'([^\']*)\')', raw):
                    g = 2 if m.group(2) is not None else 3
                    val = m.group(g)
                    if val.strip() and WORDY.search(val) and not TEMPLATE.match(val):
                        segs.append((n.start + m.start(g), n.start + m.end(g), 'attr:' + a, part_of(n), anchor_of(n)))
            # 글 덩어리(이 마디의 자식들 가운데)
            if n.tag == 'title':
                s, e = trim(n.open_end, n.close_start)
                if e > s:
                    segs.append((s, e, 'title', None, 'head'))
                return
            for kind, g in groups(n):
                if kind == 'node':
                    walk(g)
                    continue
                if direct_words(g) or (len(g) == 1 and g[0].tag != '#text' and not any(k.tag != '#text' for k in g[0].kids)):
                    ns = [x for x in g]
                    while ns and not visible_text(ns[0]).strip():
                        ns.pop(0)
                    while ns and not visible_text(ns[-1]).strip():
                        ns.pop()
                    if ns and WORDY.search(visible_text_list(ns)) and not TEMPLATE.match(visible_text_list(ns)):
                        s, e = trim(ns[0].start, ns[-1].end)
                        segs.append((s, e, 'text', part_of(n), n.attrs.get('id') or anchor_of(n)))
                        for x in ns:             # 덩어리에 든 꾸밈 태그의 속성 문구(aria-label 등)는 덩어리 글에 함께 들어 있다
                            pass
                        continue
                for x in g:                      # 요소만 늘어선 무리(링크 목록 등) — 하나씩 들어가 본다
                    if x.tag != '#text':
                        walk(x)

    for k in tree.root.kids:
        walk(k)
    segs.sort()
    # 겹침 검사
    for a, b in zip(segs, segs[1:]):
        if b[0] < a[1]:
            raise SystemExit(f'겹친 문구 위치: {a} / {b}')
    return segs


def keys_for(segs):
    """열쇠 = <부품|앵커>.<순번> — 같은 앵커 안에서 나온 차례대로"""
    count, out = {}, []
    for s, e, kind, part, anchor in segs:
        base = (part or anchor or 'page').replace('.', '-')
        if kind.startswith('attr:'):
            base += '@' + kind[5:]
        elif kind == 'title':
            base = 'meta@title'
        count[base] = count.get(base, 0) + 1
        out.append(f'{base}.{count[base]}')
    return out


def render(src, segs, keys, table):
    parts, last = [], 0
    for (s, e, *_), k in zip(segs, keys):
        parts.append(src[last:s])
        parts.append(table[k])
        last = e
    parts.append(src[last:])
    return ''.join(parts)


def leftover_hangul(src, tree, segs):
    blank = list(src)
    for s, e, *_ in segs:
        for i in range(s, e):
            blank[i] = ' '
    for s, e in tree.comments:
        for i in range(s, min(e, len(blank))):
            blank[i] = ' '

    def wipe_raw(n):
        if n.tag in RAW:
            for i in range(n.start, n.end or n.open_end):
                blank[i] = ' '
            return
        for k in n.kids:
            wipe_raw(k)
    wipe_raw(tree.root)
    s = ''.join(blank)
    hits = []
    for m in HANGUL.finditer(s):
        a = max(0, m.start() - 40)
        hits.append(src[a:m.start() + 40].replace('\n', ' '))
        if len(hits) >= 5:
            break
    return hits


def script_hangul(tree, src):
    n_found = 0

    def w(n):
        nonlocal n_found
        if n.tag == 'script':
            n_found += len(re.findall(r'[가-힣]+', src[n.open_end:n.close_start]))
            return
        for k in n.kids:
            w(k)
    w(tree.root)
    return n_found


def pages():
    return sorted(f for f in os.listdir(ROOT) if f.endswith('.html') and f not in SKIP)


# React 쪽이 원본인 쪽(12/18 apps 첫 구역부터) — 시안 <쪽>.html 은 React 가 그린 결과를 옮겨 둔 것이고,
# 문구 열쇠(hero.cta1 …)는 사람이 이름 붙여 content/<말>/<쪽>.json 에서 손으로 관리한다. 번호 열쇠로 다시 뽑으면 그 이름이 사라지므로
# 뽑거나 덮어쓰지 않고, 대신 «파일의 글이 쪽에 있고, 쪽의 한글이 파일에 있는가 · 한·영 열쇠가 같은가»만 본다.
REACT_FIRST = {'apps.html'}


def react_first_problems(f):
    """React 가 원본인 쪽 검사 — 어긋난 점 목록(없으면 빈 목록)"""
    import html as H
    squash = lambda t: re.sub(r'\s+', '', H.unescape(re.sub(r'<[^>]+>', '', t)))
    load = lambda lang, name: json.load(open(os.path.join(OUT, lang, name + '.json'), encoding='utf-8'))
    name = f[:-5]
    src = open(os.path.join(ROOT, f), encoding='utf-8').read()
    ko, en, cm = load('ko', name), load('en', name), load('ko', 'common')
    bad = []
    if set(ko) != set(en):
        bad.append('한·영 열쇠가 다름: ' + ', '.join(sorted(set(ko) ^ set(en))))
    bad += [f'영어 빈칸: {k}' for k, v in en.items() if not v.strip()]
    body = re.sub(r'<(script|style)\b.*?</\1>|<!--.*?-->', ' ', src, flags=re.S)
    attrs = [H.unescape(v) for v in re.findall(r'(?:alt|aria-label|title|placeholder|content)="([^"]*)"', body)]
    whole = squash(body) + '\n' + '\n'.join(re.sub(r'\s+', '', v) for v in attrs)
    bad += [f'쪽에 없는 문구: {k}' for k, v in ko.items() if squash(v) not in whole]
    have = '\n'.join(squash(v) for v in [*ko.values(), *cm.values()])
    texts = re.findall(r'>([^<>]+)<', body) + attrs
    bad += [f'파일에 없는 글: {t.strip()[:40]}' for t in texts if re.search('[가-힣]', t) and squash(t) not in have]
    return bad


def main():
    write = '--check' not in sys.argv
    ok = True
    common, common_src, report = {}, {}, []
    per_page = {}
    for f in pages():
        if f in REACT_FIRST:
            for b in react_first_problems(f):
                print(f'✗ {f}: {b}'); ok = False
            continue
        src = open(os.path.join(ROOT, f), encoding='utf-8').read()
        tree = Tree(src)
        segs = collect(tree, src)
        keys = keys_for(segs)
        table = {k: src[s:e] for (s, e, *_), k in zip(segs, keys)}
        if len(table) != len(keys):
            print(f'✗ {f}: 열쇠 겹침'); ok = False
        # ① round-trip
        if render(src, segs, keys, table) != src:
            print(f'✗ {f}: 다시 그린 HTML 이 원본과 다름'); ok = False
        # ② 남은 한글
        left = leftover_hangul(src, tree, segs)
        if left:
            print(f'✗ {f}: 뽑지 못한 한글 — ' + ' | '.join(left)); ok = False
        page_tab, n_common = {}, 0
        for (s, e, kind, part, anchor), k in zip(segs, keys):
            if part:
                n_common += 1
                if k in common and common[k] != table[k]:
                    common_src.setdefault(k, {common[k]: [common_src.get(k + '#first', '?')]})
                    common_src[k].setdefault(table[k], []).append(f)
                else:
                    common.setdefault(k, table[k]); common_src.setdefault(k + '#first', f)
            else:
                page_tab[k] = table[k]
        per_page[f[:-5]] = page_tab
        report.append((f, len(segs), n_common, script_hangul(tree, src)))
    # ③ 공통 부품 어긋남
    drift = {k: v for k, v in common_src.items() if not k.endswith('#first')}
    for k, v in drift.items():
        print(f'△ 공통 부품 «{k}» 페이지마다 다름: ' + ' / '.join(f'{t[:30]!r} ← {",".join(p)}' for t, p in v.items()))

    print(f"{'페이지':<20}{'문구':>6}{'공통':>6}{'스크립트 속 한글 낱말':>14}")
    for f, n, c, sh in report:
        print(f'{f:<20}{n:>6}{c:>6}{sh:>14}')
    print(f'공통 부품 문구 {len(common)}개 · 페이지 문구 {sum(len(t) for t in per_page.values())}개')

    if write and ok:
        for lang in ('ko', 'en'):
            os.makedirs(os.path.join(OUT, lang), exist_ok=True)
        def dump(path, obj):
            with open(path, 'w', encoding='utf-8') as fh:
                json.dump(obj, fh, ensure_ascii=False, indent=1)
                fh.write('\n')
        dump(os.path.join(OUT, 'ko', 'common.json'), common)
        for p, t in per_page.items():
            dump(os.path.join(OUT, 'ko', p + '.json'), t)
        # 영어 자리 — 이미 있으면 그대로 두고, 새 열쇠만 빈 값으로 더한다(번역한 문장을 지우지 않는다)
        for name, t in [('common', common)] + list(per_page.items()):
            path = os.path.join(OUT, 'en', name + '.json')
            old = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
            dump(path, {k: old.get(k, '') for k in t})
        print('✓ content/ko · content/en 썼음')
    # ④ 파일에서 다시 그리기 — content/ko/common.json + <page>.json 만으로 21쪽이 원본과 같은가
    if os.path.exists(os.path.join(OUT, 'ko', 'common.json')):
        cm = json.load(open(os.path.join(OUT, 'ko', 'common.json'), encoding='utf-8'))
        for f in pages():
            if f in REACT_FIRST:
                continue
            src = open(os.path.join(ROOT, f), encoding='utf-8').read()
            tree = Tree(src); segs = collect(tree, src); keys = keys_for(segs)
            pth = os.path.join(OUT, 'ko', f[:-5] + '.json')
            pg = json.load(open(pth, encoding='utf-8')) if os.path.exists(pth) else {}
            try:
                same = render(src, segs, keys, {**cm, **pg}) == src
            except KeyError as e:
                same = False
            if not same:
                print(f'✗ {f}: content/ko 파일로 다시 그린 HTML 이 원본과 다름 — work/i18n_extract.py 를 다시 실행하세요'); ok = False
    print('✓ 검사 통과' if ok else '✗ 검사 실패')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
