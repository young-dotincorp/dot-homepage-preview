# 12/17 Dot Vista 구역 뺌(대표님: 이제 없어도 되는 내용)
# 적용사례 쪽(usecase.html) 만들기 — 12/17 다음 순서 2-2 ③. 옛 dotincorp.com 적용사례(/usecase) · 닷과 함께(/story) · 스크린리더(/service/sr)를 한 쪽으로.
#   업계 비교: Apple 접근성(쓰임새별 장면 + 함께 쓰는 기능) · Microsoft 고객 사례(사람 이야기 카드) · HumanWare/Freedom Scientific(스크린리더 호환 표)
#     → «어디서 · 무엇으로» 를 먼저(일터 · 일상의 스크린리더) → 공간(배리어-프리 · 키오스크 설치 곳) → 사람 이야기 → 이어지는 쪽
#   12/17 대표님(첫 화면 · 구역 머리 짜임 이상): 첫 화면에 «이 쪽에서» 바로가기 넷 + 핵심 숫자(.pdx-facts, 키오스크 첫 화면과 같은 부품) · 모든 구역 머리를 왼쪽 제목 | 오른쪽 설명(.split)으로 — 랩 · 키오스크 쪽과 같은 짜임
#   강약: 밝은 첫 화면(.aura) → 흰 사진 카드 + 4종 표 → 어두운 띠(JAWS 자세히 · .night .stmt) → 흰(공간 · 키오스크) → 어두운(이야기) → 함께 보면 좋은 것 → 마무리 띠
#   부품: SectionHead · .stmt · .pdx-intro.is-split · .pdx-ben-list · .pdx-rel · CtaBand(핀 격자) — 새 모양은 assets/usecase.css 에만
#   문장은 work/usecase-content.py(옛 사이트 한·영 그대로). 영어는 같은 틀을 영어로 그려 같은 열쇠의 글을 뽑는다(gen_support 방식).
#   python3 work/gen_usecase.py && python3 work/sync-all.py
import html, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'work'))
C = {}
exec(open(os.path.join(ROOT, 'work', 'usecase-content.py'), encoding='utf-8').read(), C)
import i18n_extract as X
import gen_hub as H
import gen_product as GP
e = html.escape
V = '1217b'

src = open(os.path.join(ROOT, 'dotpadx.html'), encoding='utf-8').read()
HEAD0 = src[:src.index('<main')]
TAIL = src[src.index('</main>'):]
TAIL = TAIL[:TAIL.index('<script src="assets/site.js')] + '<script src="assets/site.js?v=1215e" defer></script>\n<script src="assets/footer.js?v=1208a" defer></script>\n<script src="assets/mega.js?v=1217b" defer></script>\n</body>\n</html>\n'
HEAD0 = HEAD0.replace('<link rel="stylesheet" href="assets/product.css?v=1215b">', f'<link rel="stylesheet" href="assets/product.css?v=1215b"><link rel="stylesheet" href="assets/hub.css?v=1216a"><link rel="stylesheet" href="assets/usecase.css?v={V}">', 1)
assert 'usecase.css' in HEAD0

# Tabler 아이콘(이 쪽에서만) — apple · paw (Dot Vista 시연 두 가지)
GP.TI.update({
 'apple': ' '.join(f'<path d="{d}" />' for d in ['M12 14m-7 0a7 7 0 1 0 14 0a7 7 0 1 0 -14 0', 'M12 11v-6a2 2 0 0 1 2 -2h2v1a2 2 0 0 1 -2 2h-2', 'M10 10.5c1.333 .667 2.667 .667 4 0']),
 'paw': ' '.join(f'<path d="{d}" />' for d in ['M14.7 13.5c-1.1 -2 -1.441 -2.5 -2.7 -2.5c-1.259 0 -1.736 .755 -2.836 2.747c-.942 1.703 -2.846 1.845 -3.321 3.291c-.097 .265 -.145 .677 -.143 .962c0 1.176 .787 2 1.8 2c1.259 0 3 -1 4.5 -1s3.241 1 4.5 1c1.013 0 1.8 -.823 1.8 -2c0 -.285 -.049 -.697 -.146 -.962c-.475 -1.451 -2.512 -1.835 -3.454 -3.538z', 'M20.188 8.082a1.039 1.039 0 0 0 -.406 -.082h-.015c-.735 .012 -1.56 .75 -1.993 1.866c-.519 1.335 -.28 2.7 .538 3.052c.129 .055 .267 .082 .406 .082c.739 0 1.575 -.75 2.011 -1.866c.516 -1.335 .273 -2.7 -.54 -3.052z', 'M9.474 9c.055 0 .109 0 .163 -.011c.944 -.128 1.533 -1.346 1.32 -2.722c-.203 -1.297 -1.047 -2.267 -1.932 -2.267c-.055 0 -.109 0 -.163 .011c-.944 .128 -1.533 1.346 -1.32 2.722c.204 1.293 1.048 2.267 1.933 2.267z', 'M16.456 6.733c.214 -1.376 -.375 -2.594 -1.32 -2.722a1.164 1.164 0 0 0 -.162 -.011c-.885 0 -1.728 .97 -1.93 2.267c-.214 1.376 .375 2.594 1.32 2.722c.054 .007 .108 .011 .162 .011c.885 0 1.73 -.974 1.93 -2.267z', 'M5.69 12.918c.816 -.352 1.054 -1.719 .536 -3.052c-.436 -1.124 -1.271 -1.866 -2.009 -1.866c-.14 0 -.277 .027 -.407 .082c-.816 .352 -1.054 1.719 -.536 3.052c.436 1.124 1.271 1.866 2.009 1.866c.14 0 .277 -.027 .407 -.082z']),
})
ARR = '<svg aria-hidden="true" class="ti" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-right"/></svg>'
EXT = '<svg aria-hidden="true" class="ti" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-up-right"/></svg>'
NEWWIN = {'ko': '(새 창)', 'en': '(opens in a new window)'}

# 함께 보면 좋은 것 — 같은 갈래(Impact)의 솔루션 · 키오스크 + 소프트웨어 · 회사(이야기의 다음). 이름 · 설명은 전체 메뉴 · 제품 쪽 문구 그대로
REL = {
 'ko': [('공공·교육 기관', 'B to G', '기술로 구현하는 포용적인 스마트 교육 환경', 'solutions.html', 'assets/sol-iso.svg?v=1217b'),
        ('배리어프리 키오스크', 'Barrier-free Kiosk', '촉각·점자, 수어와 음성 안내를 갖춘 키오스크', 'kiosk.html', 'assets/kiosk-iso.svg'),
        ('Tactile Worlds', 'Tactile Worlds', '촉각 그래픽을 찾고 만들고 나누는 곳', 'tactileworlds.html', 'assets/tw-iso.svg?v=1209b')],
 'en': [('Public · education', 'B to G', 'An inclusive smart learning environment, built with technology', 'solutions.html', 'assets/sol-iso.svg?v=1217b'),
        ('Barrier-free Kiosk', 'Barrier-free Kiosk', 'A kiosk with tactile and braille, sign language and voice guidance', 'kiosk.html', 'assets/kiosk-iso.svg'),
        ('Tactile Worlds', 'Tactile Worlds', 'Find, make and share tactile graphics', 'tactileworlds.html', 'assets/tw-iso.svg?v=1209b')],
}
END = {'ko': ('차이를 느껴 보고, 직접 차이를 만드세요', '구매와 프로젝트 문의 모두 빠르게 답변드리겠습니다. 닷과 함께 다양한 프로젝트를 만들 수 있습니다.', [('구매 문의', 'contact.html?type=purchase'), ('프로젝트 문의', 'contact.html?type=b2b')]),
       'en': ('Feel the difference, then make one', 'We respond quickly to purchase and project inquiries. Let’s build something together with Dot.', [('Purchase inquiry', 'contact.html?type=purchase'), ('Project inquiry', 'contact.html?type=b2b')])}


def page(lang):
    P = C['L'][lang]
    head = re.sub(r'<title>.*?</title>', f'<title>{e(P["title"])}</title>', HEAD0)
    head = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{e(P["desc"])}"', head)
    nw = NEWWIN[lang]
    # 일터 · 일상 — 사진 카드 두 장(홈 쓰임새 카드와 같은 사진 · 문장) + 그 아래 스크린리더 4종(어느 쪽에 쓰는지 표시)
    uses = ''.join(f'''<li class="uc-use up" id="{k}"><figure><img src="{img}" alt="{e(alt)}" loading="lazy" decoding="async" width="1920" height="1080"></figure>
        <div class="uc-use-b"><span class="prd-en">{e(en)}</span><h3>{e(t)}</h3><p class="uc-tag">{e(lab)}</p></div></li>''' for k, lab, en, t, img, alt in P['uses'])
    uselab = {k: lab for k, lab, *_ in P['uses']}
    rd = ''.join(f'''<li class="up"><span class="no">{i:02d}</span><h3>{e(n)}</h3><span class="uc-by">{e(by)} · {e(uselab[w])}</span><p class="uc-lead">{e(head1)}</p><ul>{''.join(f'<li>{e(x)}</li>' for x in pts)}</ul></li>'''
                 for i, (n, by, w, head1, pts) in enumerate(P['readers'], 1))
    jw = ''.join(f'<li class="up"><span class="lab">{i:02d}</span><b>{e(t)}</b><p>{e(d)}</p></li>' for i, (t, d) in enumerate(P['jw'], 1))
    jump = ''.join(f'<li><a href="#{k}"><span class="n">{i:02d}</span>{e(t)}<svg aria-hidden="true" class="ti" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-down"/></svg></a></li>' for i, (k, t) in enumerate(P['hero_jump'], 1))
    facts = ''.join(f'<div><dt>{e(t)}</dt><dd>' + (f'<b>{n}</b>' + (f'<small>{e(u)}</small>' if u else '') if n else f'<b class="t">{e(u)}</b>') + '</dd></div>' for t, n, u in P['hero_facts'])
    bf = ''.join(f'<li class="up"><span class="ic">{GP.ti(ic, 28)}</span><h3>{e(t)}</h3></li>' for ic, t in P['bf'])
    sites = ''.join(f'<li>{e(s)}</li>' for s in P['sites'])
    stories = ''.join(f'''<li class="uc-st up"><figure><img src="{img}" alt="{e(alt)}" loading="lazy" decoding="async"></figure>
        <div class="uc-st-b"><span class="chip-o">{e(k)}</span><h3>{e(q)}</h3><p>{e(' '.join(ps))}</p></div></li>''' for k, q, ps, img, alt in P['stories'])
    rel = ''.join(f'''<li><a href="{h}">{f'<span class="ph ic">{GP.ti(img[5:], 44)}</span>' if img.startswith('icon:') else f'<span class="ph ill"><img src="{img}" alt="" loading="lazy"></span>'}<span class="k">{e(k)}</span><b>{e(t)}</b><span class="d">{e(d)}</span><span class="go">{'자세히' if lang == 'ko' else 'Learn more'} {ARR}</span></a></li>''' for t, k, d, h, img in REL[lang])
    et, ep, eb = END[lang]
    main = f'''<main id="main">
  <!-- 첫 화면 — 밝은 빛(.aura) · 이름 · 한 줄(옛 사이트 첫 줄) -->
  <section class="ptitle aura uc-top" aria-labelledby="ucTitle">
    <div class="rail pt-in">
      <div><span class="chip-o">{e(P['hero_chip'])}</span><h1 id="ucTitle" data-words>{e(P['hero_h'])}</h1></div>
      <div class="r lined"><p>{e(P['hero_p'])}</p>
        <nav class="uc-jump" aria-label="{e(P['hero_nav'])}"><ol>{jump}</ol></nav></div>
    </div>
    <div class="rail uc-facts-w"><dl class="pdx-facts uc-facts">{facts}</dl></div>
  </section>

  <!-- 일터 · 일상 — 스크린리더와 함께(홈 쓰임새 카드 «고용» · «일상» 이 여기로 옴) -->
  <section class="rail uc-rd" id="readers" aria-labelledby="rdTitle">
{H.SectionHead(e(P['rd_chip']), 'rdTitle', e(P['rd_h']), e(P['rd_p']), sweep='once')}
    <ul class="uc-uses">{uses}</ul>
    <ol class="pdx-ben-list uc-readers">{rd}</ol>
  </section>

  <!-- JAWS 자세히 — 어두운 띠 + 세 칸(옛 사이트 «더 알아보기» 창) + 인용 -->
  <section class="night uc-jw" id="jaws" data-tone="dark" aria-labelledby="jwTitle">
    <div class="rail">
{H.SectionHead(e(P['jw_chip']), 'jwTitle', e(P['jw_h']), e(P['jw_p']))}
      <ul class="stmt">{jw}</ul>
      <figure class="uc-q"><blockquote><p>{e(P['jw_q'])}</p></blockquote><figcaption>{e(P['jw_by'])}</figcaption></figure>
    </div>
  </section>

  <!-- 배리어-프리 관람공간 + 키오스크 설치 곳(옛 사이트 목록 20곳) -->
  <section class="rail uc-bf" id="barrier-free" aria-labelledby="bfTitle">
{H.SectionHead(e(P['bf_chip']), 'bfTitle', e(P['bf_h']), e(P['bf_p']), sweep='once')}
    <ul class="uc-feat">{bf}</ul>
    <div class="uc-ks">
      <figure><img src="assets/prd-kiosk.webp" alt="{e(P['ks_alt'])}" loading="lazy" decoding="async" width="1200" height="900"></figure>
      <div class="uc-ks-b">
        <h3>{e(P['ks_h']).replace('배리어-프리', '<span class="nw">배리어-프리</span>')}</h3>
        <ul class="uc-sites">{sites}</ul>
        <a class="obtn" href="kiosk.html">{e(P['ks_more'])} {ARR}</a>
      </div>
    </div>
  </section>

  <!-- 닷과 함께 — 사람 이야기 세 편(어두운 구역) + 맺음 -->
  <section class="night uc-sts" id="stories" data-tone="dark" aria-labelledby="stTitle">
    <div class="rail">
{H.SectionHead(e(P['st_chip']), 'stTitle', e(P['st_h']), e(P['st_p']))}
      <ul class="uc-st-list">{stories}</ul>
      <div class="uc-st-end">
        <h3>{e(P['st_end_h'])}</h3>
        <p>{e(P['st_end_p'])}</p>
        <a class="obtn" href="{C['PODCAST']}" target="_blank" rel="noopener">{e(P['st_more'])} {EXT}<span class="sr">{nw}</span></a>
      </div>
    </div>
  </section>

  <section class="rail pdx-rel" aria-labelledby="relTitle">
    <h2 id="relTitle">{'함께 보면 좋은 것' if lang == 'ko' else 'You may also like'}</h2>
    <ul>{rel}</ul>
  </section>

{H.CtaBand('ucEnd', e(et), e(ep), eb, None)}
'''
    return head + main + TAIL


def page_keys(s):
    tree = X.Tree(s); segs = X.collect(tree, s); keys = X.keys_for(segs)
    return {k: s[a:b] for (a, b, kind, part, anchor), k in zip(segs, keys) if not part}


ko, en = page('ko'), page('en')
open(os.path.join(ROOT, 'usecase.html'), 'w', encoding='utf-8').write(ko)
kk, ek = page_keys(ko), page_keys(en)
miss = [k for k in kk if k not in ek]
_p = os.path.join(ROOT, 'content/en/usecase.json')
old = json.load(open(_p, encoding='utf-8')) if os.path.exists(_p) else {}   # 12/17: sync 가 넣은 칸(본문 바로 가기 등)의 영어를 지킨다
ek = {k: ek[k] if k in ek and ek[k] != kk[k] else old.get(k, ek.get(k, kk[k])) for k in kk}   # 영어 판이 한국어 그대로인 칸도 기존 영어 우선
os.makedirs(os.path.join(ROOT, 'content/en'), exist_ok=True)
with open(os.path.join(ROOT, 'content/en/usecase.json'), 'w', encoding='utf-8') as f:
    json.dump(ek, f, ensure_ascii=False, indent=1); f.write('\n')
print('usecase.html · 문구', len(kk), '· 영어 판에 없는 열쇠', miss[:8], '· 영어가 한국어와 같은 칸', sum(1 for k in kk if ek[k] == kk[k]))
