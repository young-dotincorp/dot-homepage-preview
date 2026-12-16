# 브랜딩 branding.html — 12/17 G13. 옛 dotincorp.com/ko·en/branding(CI 안내 + 자료 8건)을 우리 회사 쪽 틀로.
#   업계 표준(브랜드 · 보도 자료실 — Apple Newsroom 자료 · Stripe 프레스 키트 · GOV.UK 문서 목록): 쓰는 규칙 먼저 → 자료를 종류별로 묶고
#     줄마다 «이름 · 형식 · 날짜 · 열기» → 언어별 문서는 표 → 문의. 카드 썸네일(옛 쪽 SVG) 대신 Tabler 아이콘(우리 디자인 체계).
#   틀: 회사소식 · IR 상세와 같은 머리(.sh.ih.aura + 빵 부스러기) · 왼쪽 붙박이 이름표 | 오른쪽(.ps) · 미디어 문의 띠.
#   주소: 옛 쪽에 있던 그대로(구글 드라이브 · 유튜브 · 10주년 쪽). ※ 옛 «CI 다운로드»(guide/dot_brand_guideline_out)는 403 이라 로고 폴더로 이음 — 확인 필요.
#   접근성: 링크 이름에 자료 이름 + 형식, 새 창은 화면낭독기 안내 + 화살표, 날짜 <time>, 브로슈어는 caption · th scope 표.
#   python3 work/gen_branding.py && python3 work/sync-all.py
import html, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'work'))
import i18n_extract as X
e = html.escape
TAB = '/tmp/claude-0/s/547966584017/scratchpad/tab/package/icons/outline/'

src = open(os.path.join(ROOT, 'ir.html'), encoding='utf-8').read()
HEAD = src[:src.index('</style></head>')]
BODY_TOP = src[src.index('</style></head>'):src.index('<main id="main">')]
TAIL = src[src.index('</main>'):]
TAIL = re.sub(r'<script>\n\(function\(\)\{function T.*?</script>\n', '', TAIL, flags=re.S)
nw = open(os.path.join(ROOT, 'news.html'), encoding='utf-8').read()
MEDIA = re.search(r'  <section class="ps" aria-labelledby="ps-media">.*?</section>\n', nw, re.S).group(0)
_IC = {}
def tb(n, w=22):
    if n not in _IC:
        s = open(TAB + n + '.svg', encoding='utf-8').read()
        _IC[n] = ''.join(f'<path d="{d}"/>' for d in re.findall(r' d="([^"]+)"', s) if d != 'M0 0h24v24H0z')
    return f'<svg aria-hidden="true" class="ti" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{_IC[n]}</svg>'
EXT = '<svg aria-hidden="true" class="ti" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><use href="assets/icons.svg?v=1209a#i-arrow-up-right"/></svg>'
GD = 'https://drive.google.com/drive/folders/'
LINKS = dict(profile=GD + '19SgmygacYKDf8vR-3SUzxwmGpqQaVeqW', impact=GD + '1iUURiUW3yMReFDEfRzCKdWOp71rwws2P', logo=GD + '1uoko0lb7Nc10dg7CDNfEB8MYhpAwPdS6',
             photo=GD + '1uuJpIYz_RBRrxHLuvbQ0D11GTYbx8lcl', video='https://www.youtube.com/channel/UC6T63bRBc2cKE35NlfYcC_A', kiosk=GD + '1l4WgnfA2YgHs3E2xz_NqJyEv9cF_hJjF',
             ten={'ko': 'https://www.dotincorp.com/ko/event', 'en': 'https://www.dotincorp.com/en/event'},
             pad_ko_pdf='https://drive.google.com/file/d/1nCiP5AdeKWixxufD2qSVF1VlKVerXJRX/view',
             pad_ko_doc='https://docs.google.com/document/d/e/2PACX-1vRtUZMFL74790Db5IkGdEB7mUEBMHCbNErIsQZiIfBMlha_5AHa4zkJh9UDXX8v6A/pub',
             pad_en_pdf='https://drive.google.com/file/d/1PSyPfUdy0CjA8lWjjH87Yg3_5qDdTY1n/view',
             pad_en_doc='https://docs.google.com/document/d/e/2PACX-1vRZLCd6HRueE699ZZ5tHDNA_BMG69WrbGkSW31JS4MWoK-pSMwBeC3SX1TcjvEDGg/pub')

T = {
 'ko': dict(title='브랜딩 · Dot Inc. (시안)', crumb='위치', company='회사 소개', page='브랜딩', chip='Branding', h='브랜딩',
   lead='사용자 중심의 디자인과 혁신적인 기술을 확인해 보세요. 닷의 로고와 소개서, 사진 · 영상 · 브로슈어를 한곳에 모았습니다.',
   jump='이 쪽에서', j=[('ci', 'CI 사용 원칙'), ('assets', '브랜드 자료'), ('brochure', '브로슈어')],
   ci_h='CI', ci_p='로고를 쓰기 전에 꼭 읽어 주세요.',
   ci=['CI는 브랜드 커뮤니케이션에서 핵심이 되는 대표적인 디자인 상징물이자 중요한 자산입니다.',
       '임의로 변경하거나 왜곡하는 것을 금지하며, 구현되는 환경에 최적화되도록 신중하게 관리해야 합니다.'],
   ci_go='CI 다운로드',
   a_h='브랜드 자료', a_p='회사 소개 자료와 로고 · 사진 · 영상을 받을 수 있습니다.',
   groups=[('회사 소개', [('file-description', '닷 기업소개서', 'Google Drive 폴더', '2025-04-03', 'profile'),
                          ('heart-handshake', '소셜 임팩트', 'Google Drive 폴더', '2023-03-03', 'impact'),
                          ('confetti', '10주년 랜딩페이지', '웹 페이지', '2025-05-07', 'ten')]),
           ('로고 · 사진 · 영상', [('vector-bezier', '닷 로고', 'Google Drive 폴더', '2023-03-03', 'logo'),
                                 ('photo', '닷 공식 사진', 'Google Drive 폴더', '2023-03-03', 'photo'),
                                 ('brand-youtube', '닷 공식 영상', 'YouTube 채널', '2023-03-03', 'video')])],
   b_h='브로슈어', b_p='제품 브로슈어를 PDF와 Word로 받습니다.',
   b_cap='닷 패드 브로슈어 — 언어별 마지막 업데이트와 파일', b_th=('언어', '마지막 업데이트', 'PDF', 'Word'), b_name='닷 패드 브로슈어',
   b_rows=[('한국어', '2023-08-30', 'pad_ko_pdf', 'pad_ko_doc'), ('영어', '2024-05-09', 'pad_en_pdf', 'pad_en_doc')],
   b_pdf='PDF 보기', b_doc='Word 문서', b_kiosk=('device-desktop', '닷 키오스크 브로슈어', 'Google Drive 폴더', '2023-03-03', 'kiosk'),
   open='열기', nw='(새 창)'),
 'en': dict(title='Branding · Dot Inc. (draft)', crumb='Breadcrumb', company='Company', page='Branding', chip='Branding', h='Branding',
   lead='Experience user-centric design and innovative technology. Dot’s logo, company profile, photos, videos and brochures in one place.',
   jump='On this page', j=[('ci', 'CI guidelines'), ('assets', 'Brand assets'), ('brochure', 'Brochures')],
   ci_h='CI', ci_p='Please read before using our logo.',
   ci=['A CI is a fundamental design element and a valuable asset in brand communication.',
       'Any unauthorized modification or distortion is prohibited, and careful management is required to ensure optimal implementation across all environments.'],
   ci_go='Download CI',
   a_h='Brand assets', a_p='Download company materials, logos, photos and videos.',
   groups=[('Company', [('file-description', 'Dot Company Profile', 'Google Drive folder', '2025-04-03', 'profile'),
                        ('heart-handshake', 'Social Impact', 'Google Drive folder', '2023-03-03', 'impact'),
                        ('confetti', '10th Anniversary Landing Page', 'Web page', '2025-05-07', 'ten')]),
           ('Logo · photos · video', [('vector-bezier', 'Dot Logo', 'Google Drive folder', '2023-03-03', 'logo'),
                                      ('photo', 'Dot Official Photo', 'Google Drive folder', '2023-03-03', 'photo'),
                                      ('brand-youtube', 'Dot Official Video', 'YouTube channel', '2023-03-03', 'video')])],
   b_h='Brochures', b_p='Get product brochures as PDF and Word.',
   b_cap='Dot Pad brochure — last update and files by language', b_th=('Language', 'Last updated', 'PDF', 'Word'), b_name='Dot Pad Brochure',
   b_rows=[('Korean', '2023-08-30', 'pad_ko_pdf', 'pad_ko_doc'), ('English', '2024-05-09', 'pad_en_pdf', 'pad_en_doc')],
   b_pdf='View PDF', b_doc='Word document', b_kiosk=('device-desktop', 'Dot Kiosk Brochure', 'Google Drive folder', '2023-03-03', 'kiosk'),
   open='Open', nw='(opens in a new window)'),
}


def dt(d):
    y, m, dd = d.split('-')
    return f'<time datetime="{d}">{y}.{m}.{dd}</time>'


def url(k, lang):
    v = LINKS[k]
    return v[lang] if isinstance(v, dict) else v


def row(t, lang, item):
    ic, name, kind, d, k = item
    return (f'<li><a href="{url(k, lang)}" target="_blank" rel="noopener"><span class="br-ic">{tb(ic)}</span>'
            f'<span class="br-t"><b>{e(name)}</b><span class="br-m">{e(kind)} · {dt(d)}</span></span>'
            f'<span class="br-go">{e(t["open"])} {EXT}</span><span class="sr">{e(t["nw"])}</span></a></li>')


def page(lang):
    t = T[lang]
    jump = ''.join(f'<li><a href="#{a}"><span class="n">{i:02d}</span>{e(n)}<span class="ti-d" aria-hidden="true">↓</span></a></li>' for i, (a, n) in enumerate(t['j'], 1))
    groups = ''.join(f'<h3 class="br-gh">{e(g)}</h3><ul class="br-list">{"".join(row(t, lang, it) for it in items)}</ul>' for g, items in t['groups'])
    trs = ''.join(f'<tr><th scope="row">{e(lg)}</th><td>{dt(d)}</td>'
                  f'<td><a href="{LINKS[pdf]}" target="_blank" rel="noopener">{e(t["b_pdf"])}<span class="sr"> · {e(t["b_name"])} {e(lg)} {e(t["nw"])}</span> {EXT}</a></td>'
                  f'<td><a href="{LINKS[doc]}" target="_blank" rel="noopener">{e(t["b_doc"])}<span class="sr"> · {e(t["b_name"])} {e(lg)} {e(t["nw"])}</span> {EXT}</a></td></tr>'
                  for lg, d, pdf, doc in t['b_rows'])
    head = HEAD.replace('<title>IR · Dot Inc. (시안)</title>', f'<title>{e(t["title"])}</title>')
    head = re.sub(r'(<link rel="stylesheet" href="assets/site\.css\?v=[0-9a-z]+">)', r'\1\n<link rel="stylesheet" href="assets/irn.css?v=1217c">', head, count=1)
    ci = ''.join(f'<p>{e(x)}</p>' for x in t['ci'])
    main = f'''<main id="main">
  <section class="sh ih aura irn-h br-h" aria-labelledby="bTitle">
    <div class="rail">
      <div class="br-top">
        <div class="l"><nav class="irn-crumb" aria-label="{e(t["crumb"])}"><ol><li><a href="company.html">{e(t["company"])}</a></li><li><a href="branding.html" aria-current="page">{e(t["page"])}</a></li></ol></nav>
        <div><div class="irn-tags"><span class="chip-o">{e(t["chip"])}</span></div>
        <h1 id="bTitle" data-words>{e(t["h"])}</h1></div></div>
        <div class="r"><p class="br-lead">{e(t["lead"])}</p>
        <nav class="br-jump" aria-label="{e(t["jump"])}"><ol>{jump}</ol></nav></div>
      </div>
    </div>
  </section>

  <section class="ps" id="ci" aria-labelledby="ps-ci">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-ci">{e(t["ci_h"])}</h2><p>{e(t["ci_p"])}</p></div>
      <div class="br-ci">{ci}<a class="obtn" href="{LINKS["logo"]}" target="_blank" rel="noopener">{e(t["ci_go"])} {EXT}<span class="sr">{e(t["nw"])}</span></a></div>
    </div>
  </section>

  <section class="ps" id="assets" aria-labelledby="ps-assets">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-assets">{e(t["a_h"])}</h2><p>{e(t["a_p"])}</p></div>
      <div class="br-body">{groups}</div>
    </div>
  </section>

  <section class="ps" id="brochure" aria-labelledby="ps-brochure">
    <div class="rail ps-in">
      <div class="ps-h"><h2 id="ps-brochure">{e(t["b_h"])}</h2><p>{e(t["b_p"])}</p></div>
      <div class="br-body">
        <h3 class="br-gh">{e(t["b_name"])}</h3>
        <table class="br-tbl"><caption class="sr">{e(t["b_cap"])}</caption><thead><tr>{"".join(f'<th scope="col">{e(x)}</th>' for x in t["b_th"])}</tr></thead><tbody>{trs}</tbody></table>
        <ul class="br-list">{row(t, lang, t["b_kiosk"])}</ul>
      </div>
    </div>
  </section>

{MEDIA}  <div class="ir-end"></div>
'''
    return head + BODY_TOP + main + TAIL


def page_keys(s):
    tree = X.Tree(s); segs = X.collect(tree, s); keys = X.keys_for(segs)
    return {k: s[a:b] for (a, b, kind, part, anchor), k in zip(segs, keys) if not part}


if __name__ == '__main__':
    ko, en = page('ko'), page('en')
    open(os.path.join(ROOT, 'branding.html'), 'w', encoding='utf-8').write(ko)
    kk, ek = page_keys(ko), page_keys(en)
    assert list(kk) == list(ek), [k for k in kk if k not in ek]
    back = {}
    for n in ('ir', 'news'):
        rk = json.load(open(os.path.join(ROOT, f'content/ko/{n}.json'), encoding='utf-8'))
        re_ = json.load(open(os.path.join(ROOT, f'content/en/{n}.json'), encoding='utf-8'))
        back.update({v: re_[k] for k, v in rk.items() if re_.get(k)})
    out = {k: (back.get(kk[k], ek[k]) if ek[k] == kk[k] else ek[k]) for k in kk}
    json.dump(out, open(os.path.join(ROOT, 'content/en/branding.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(ROOT, 'content/en/branding.json'), 'a').write('\n')
    print('branding · 문구', len(kk), '· 영어에 한글 남음', [k for k in out if re.search('[가-힣]', out[k])][:10])
