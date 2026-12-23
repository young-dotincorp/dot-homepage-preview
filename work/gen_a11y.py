# 접근성 정책 accessibility.html (12/17 HP-next ⑤) — 옛 사이트에 없는 쪽이라 새로 쓴 초안(법무 · 대표님 확인 전, 머리에 «시안» 표시)
#   틀: 약관 두 쪽과 같은 부품(gen_legal: PageTitle · AtAGlance · LegalBody · ContactCard · ChangeLog · QLinks) — 문서 셋이 한 묶음(.seg-pill)
#   내용 참고(구성만): W3C WAI 접근성 성명 생성기 · GOV.UK 접근성 성명 모범(약속 → 기준 → 지금 상태 · 알려진 한계 → 평가 → 의견 → 변경)
#     · 한국 KWCAG 2.2(네 원칙). «한 일» 은 12/14~12/17 실제로 고친 것(본문 바로 가기 · Esc 초점 · 초점 기준 · 글자 기준 · 멈춤 · 대체 텍스트)만
#   python3 work/gen_a11y.py && python3 work/sync-all.py
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_legal as L
import i18n_extract as X
import genlib as G
H, e, p, ul = L.H, L.e, L.p, L.ul
ROOT = L.ROOT
UP, UP_ISO = '2026. 12. 17.', '2026-12-17'
L.DOCS[:] = [('privacy.html', '개인정보 처리방침'), ('terms.html', '이용약관'), ('accessibility.html', '접근성 정책')]

T = {
 'ko': dict(
  chip='Accessibility', h='접근성 정책', title='접근성 정책', desc='닷 홈페이지가 따르는 웹 접근성 기준과 지금 상태, 알려진 한계, 의견을 보내는 방법을 안내합니다.',
  lead='누구나 닷 홈페이지를 불편 없이 쓸 수 있도록, 우리가 지키는 기준과 지금 상태, 의견을 보내는 방법을 알려 드립니다.',
  g_h='한눈에 보기', g_p='아래 본문을 줄인 것입니다. 항목을 누르면 해당 내용으로 갑니다.',
  glance=[('target', '기준', 'WCAG 2.2 AA · KWCAG 2.2', 'standard'), ('shield', '지금 상태', '부분 준수 · 남은 항목 공개', 'limits'),
          ('clock', '평가', '자체 평가 · 실사용 테스트 예정', 'review'), ('mail', '의견', '메일 · 전화 · 온라인 문의', 'feedback')],
  toc='접근성 정책 목차',
  commit=['닷은 시각장애인이 정보에 닿는 방법을 만드는 회사입니다. 그래서 우리 홈페이지도 화면낭독기, 점자 디스플레이, 키보드, 화면 확대처럼 저마다 쓰는 방법으로 불편 없이 쓸 수 있어야 한다고 믿습니다.',
          '이 정책은 dotincorp.com 과 그 아래 한국어 · 영어 쪽에 적용됩니다. Tactile Worlds, Dot Apps 같은 서비스는 각 서비스의 안내를 따릅니다.'],
  std_p='웹 접근성 국제 표준인 W3C 웹 콘텐츠 접근성 지침(WCAG) 2.2 의 AA 수준과, 이를 바탕으로 한 한국형 웹 콘텐츠 접근성 지침(KWCAG) 2.2 를 목표로 합니다.',
  std_cap='네 가지 원칙과 지키는 방법', std_th=('원칙', '이렇게 지킵니다'),
  std=[('인식의 용이성', '사진 · 그림에 대체 텍스트, 글과 바탕 명도 대비 4.5:1 이상'),
       ('운용의 용이성', '키보드만으로 모든 기능 사용, 보이는 초점 표시, 움직이는 콘텐츠 멈춤'),
       ('이해의 용이성', '쪽마다 언어 지정, 같은 자리 같은 메뉴, 입력 칸 레이블과 오류 안내'),
       ('견고성', '표준 HTML 과 ARIA 로 화면낭독기 등 보조기술과 호환')],
  done_p='지금까지 이 사이트에 적용한 것입니다.',
  done=['모든 쪽 맨 앞에 본문 바로 가기 링크',
        '키보드로 메뉴 · 탭 · 영상 창을 열고 닫기(Esc 로 닫으면 초점이 제자리로)',
        '밝은 바탕은 검정, 어두운 바탕은 흰색 2px 초점 테두리',
        '문장 14px · 라벨 12px 이상, 글자 간격을 넓혀도 잘리지 않는 배치',
        '로고 흐름 · 영상에 멈춤 버튼, 동작 줄이기 설정을 따르는 움직임',
        '사진과 그림에 대체 텍스트, 꾸밈 그림은 화면낭독기에서 숨김'],
  lim_p='아래 내용은 아직 기준에 못 미치거나 확인 중입니다. 고치는 대로 이 쪽을 고칩니다.',
  lim=['자료실의 PDF · 매뉴얼 파일 일부는 접근성 태그가 없을 수 있습니다. 필요하면 다른 형식으로 보내 드립니다.',
       '점자 번역기 창과 자료실 파일은 아직 옛 사이트에서 열립니다.',
       '영상의 자막과 음성 해설은 영상마다 다를 수 있습니다.',
       '유튜브 · 온라인 스토어 같은 외부 서비스는 해당 제공사의 접근성 기준을 따릅니다.'],
  rev_p='출시 전과 큰 변경 때마다 자체 평가로 확인합니다.',
  rev=['자동 검사 도구로 명도 대비 · 이름 · 구조 확인',
       '키보드만으로 쪽마다 모든 기능 확인',
       '화면 너비 320px · 확대 200% · 글자 간격 넓힘에서 잘림 확인',
       '화면낭독기와 점자 디스플레이 실사용자 테스트(예정)'],
  env='최신 Chrome · Safari · Edge 와 VoiceOver · NVDA · TalkBack 에서 쓰는 것을 목표로 합니다.',
  fb_p='쓰기 어려운 곳이나 다른 형식이 필요한 자료가 있으면 알려 주세요. 쪽 주소와 쓰신 환경(기기 · 브라우저 · 보조기술)을 함께 적어 주시면 빨리 확인할 수 있습니다.',
  fb=[('이메일', '<a href="mailto:info@dotincorp.com">info@dotincorp.com</a>'), ('전화', '<a href="tel:+8228641113">+82 2-864-1113</a>'),
      ('온라인 문의', '<a href="contact.html?type=etc">문의하기</a>'), ('답변', '영업일 기준 5일 안에 답변드립니다.')],
  chg_p='기준이나 사이트가 바뀌면 이 정책을 고치고, 아래 이력에 남깁니다.', log_h='변경 이력', log=('접근성 정책 초안', '초안'),
  secs=[('commit', '우리의 약속'), ('standard', '따르는 기준'), ('done', '이 사이트에서 한 일'), ('limits', '알려진 한계'),
        ('review', '평가 방법'), ('feedback', '의견 보내기'), ('changes', '정책의 변경')],
  more='관련 문서', ql=[('개인정보 처리방침', 'privacy.html'), ('이용약관', 'terms.html'), ('고객지원', 'support.html')],
 ),
 'en': dict(
  chip='Accessibility', h='Accessibility Policy', title='Accessibility Policy', desc='The web accessibility standards the Dot website follows, where it stands today, known limitations, and how to send feedback.',
  lead='The standards we follow so everyone can use the Dot website, where we stand today, and how to tell us when something doesn’t work.',
  g_h='At a glance', g_p='A summary of the policy below. Select an item to go to that section.',
  glance=[('target', 'Standard', 'WCAG 2.2 AA · KWCAG 2.2', 'standard'), ('shield', 'Status', 'Partially conformant · issues listed', 'limits'),
          ('clock', 'Evaluation', 'Self-assessment · user testing planned', 'review'), ('mail', 'Feedback', 'Email · phone · online form', 'feedback')],
  toc='Accessibility policy contents',
  commit=['Dot builds ways for blind and low-vision people to reach information. We believe our own website should work just as well for everyone, whether they use a screen reader, a braille display, a keyboard or screen magnification.',
          'This policy covers dotincorp.com and its pages in Korean and English. Services such as Tactile Worlds and Dot Apps follow their own guidance.'],
  std_p='We aim for Level AA of the W3C Web Content Accessibility Guidelines (WCAG) 2.2 and the Korean Web Content Accessibility Guidelines (KWCAG) 2.2 based on it.',
  std_cap='Four principles and how we meet them', std_th=('Principle', 'How we meet it'),
  std=[('Perceivable', 'Text alternatives for photos and images, text contrast of at least 4.5:1'),
       ('Operable', 'Every feature works by keyboard, visible focus, pause for moving content'),
       ('Understandable', 'Language set on every page, consistent menus, labels and error messages for inputs'),
       ('Robust', 'Standard HTML and ARIA that work with screen readers and other assistive technology')],
  done_p='What we have applied to this site so far.',
  done=['A skip-to-content link at the start of every page',
        'Menus, tabs and video dialogs open and close by keyboard (Esc returns focus to where you were)',
        'A 2px focus outline: black on light backgrounds, white on dark',
        'Body text 14px and labels 12px or larger, layouts that don’t clip when text spacing increases',
        'Pause buttons for the logo strip and videos, motion that follows the reduced-motion setting',
        'Text alternatives for photos and images, decorative images hidden from screen readers'],
  lim_p='The items below don’t yet meet the standard or are being checked. We’ll update this page as we fix them.',
  lim=['Some PDF and manual files in the download center may lack accessibility tags. We can send them in another format on request.',
       'The braille translator and download files still open on our previous site.',
       'Captions and audio description may vary between videos.',
       'External services such as YouTube and online stores follow their providers’ accessibility standards.'],
  rev_p='We check with a self-assessment before launch and after major changes.',
  rev=['Automated tools for contrast, names and structure',
       'Every feature on every page using only a keyboard',
       'Clipping at 320px width, 200% zoom and increased text spacing',
       'Testing with screen reader and braille display users (planned)'],
  env='We aim to support the latest Chrome, Safari and Edge with VoiceOver, NVDA and TalkBack.',
  fb_p='Let us know if something is hard to use or you need content in another format. Including the page address and your setup (device, browser, assistive technology) helps us check quickly.',
  fb=[('Email', '<a href="mailto:info@dotincorp.com">info@dotincorp.com</a>'), ('Phone', '<a href="tel:+8228641113">+82 2-864-1113</a>'),
      ('Online', '<a href="contact.html?type=etc">Contact us</a>'), ('Response', 'We reply within 5 business days.')],
  chg_p='When our standards or the site change, we update this policy and record it below.', log_h='Change history', log=('Accessibility policy draft', 'Draft'),
  secs=[('commit', 'Our commitment'), ('standard', 'Standards we follow'), ('done', 'What we have done'), ('limits', 'Known limitations'),
        ('review', 'How we evaluate'), ('feedback', 'Send feedback'), ('changes', 'Changes to this policy')],
  more='Related documents', ql=[('Privacy Policy', 'privacy.html'), ('Terms of Use', 'terms.html'), ('Support', 'support.html')],
 ),
}

def build(lang):
    P = T[lang]
    L.UPDATED, L.UPDATED_ISO = UP, UP_ISO
    tbl = (f'<table class="lg-tbl"><caption class="sr">{P["std_cap"]}</caption><thead><tr><th scope="col">{P["std_th"][0]}</th><th scope="col">{P["std_th"][1]}</th></tr></thead><tbody>'
           + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in P['std']) + '</tbody></table>')
    body = {
     'commit': ''.join(p(x) for x in P['commit']),
     'standard': p(P['std_p']) + L.ContactCard(P['std']),   # 표(.lg-tbl 은 짧은 값용 — 좁은 화면에서 넘침) 대신 담당자 카드와 같은 두 칸 목록
     'done': p(P['done_p']) + ul(P['done']),
     'limits': p(P['lim_p']) + ul(P['lim']),
     'review': p(P['rev_p']) + ul(P['rev']) + p(P['env']),
     'feedback': p(P['fb_p']) + L.ContactCard(P['fb']),
     'changes': p(P['chg_p']) + f'<h3>{P["log_h"]}</h3>' + L.ChangeLog([(UP_ISO, UP, P['log'][0], P['log'][1])]),
    }
    secs = [(k, t, body[k]) for k, t in P['secs']]
    main = f'''<main id="main">
{L.PageTitle(P['chip'], 'lgTitle', P['h'], P['lead'], 'accessibility.html')}

{L.AtAGlance('lgGlance', P['g_h'], P['glance'], P['g_p'])}

{L.LegalBody('a11y', P['toc'], secs)}

{H.QLinks('lgMore', P['more'], P['ql'])}
'''
    return main

def page_keys(s):
    tree = X.Tree(s); segs = X.collect(tree, s); keys = X.keys_for(segs)
    return {k: s[a:b] for (a, b, kind, part, anchor), k in zip(segs, keys) if not part}

if __name__ == '__main__':
    P = T['ko']
    H.page('accessibility.html', P['title'], P['desc'], build('ko'))
    # 머리(head)는 BASE_HEAD(dotpadx — scale.css · 안쪽 style 이 딸려 옴) 대신 약관 쪽 머리를 그대로 쓰고 제목 · 설명만 바꿈
    ko = open(ROOT + 'accessibility.html', encoding='utf-8').read()
    pv = open(ROOT + 'privacy.html', encoding='utf-8').read()
    hd = pv[:pv.index('<main')]
    hd = re.sub(r'<title>[^<]*</title>', lambda m: m.group(0).replace(re.search(r'<title>([^<·|]*)', m.group(0)).group(1).strip(), P['title']), hd, count=1)
    hd = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + P['desc'], hd, count=1)
    hd = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + P['title'] + ' · Dot Inc.', hd, count=1)
    hd = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + P['desc'], hd, count=1)
    ko = G.fresh(hd + ko[ko.index('<main'):])
    open(ROOT + 'accessibility.html', 'w', encoding='utf-8').write(ko)
    # 영어 판: 같은 틀에 영어 본문을 넣고(머리 · 바닥 공용 문구는 다른 쪽 영어에서), 열쇠를 맞춰 content/en 에
    mk, me = build('ko'), build('en')
    en = ko.replace(mk, me)
    kk, ek = page_keys(ko), page_keys(en)
    ref = json.load(open(ROOT + 'content/en/privacy.json', encoding='utf-8'))
    refko = json.load(open(ROOT + 'content/ko/privacy.json', encoding='utf-8'))
    bytext = {v: ref[k] for k, v in refko.items() if k in ref}
    out = {}
    for k, v in kk.items():
        if ek.get(k, v) != v: out[k] = ek[k]
        else: out[k] = bytext.get(v, v)
    out['meta@title.1'] = 'Accessibility Policy · Dot Inc. (draft)' if 'meta@title.1' in out else out.get('meta@title.1')
    same = [k for k in kk if out[k] == kk[k] and re.search('[가-힣]', kk[k])]
    json.dump(out, open(ROOT + 'content/en/accessibility.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(ROOT + 'content/en/accessibility.json', 'a').write('\n')
    print('accessibility · 문구', len(kk), '· 영어에 한글 남음', same[:12])
    # data-label(목차 버튼) · 문서 전환 셋째 링크는 위 대응에서 빠짐 → 직접
    d = json.load(open(ROOT + 'content/en/accessibility.json', encoding='utf-8'))
    for i, (k, t) in enumerate(T['en']['secs'], 1): d[f'main@data-label.{i}'] = t
    d['main.7'] = 'Accessibility Policy'
    json.dump(d, open(ROOT + 'content/en/accessibility.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(ROOT + 'content/en/accessibility.json', 'a').write('\n')
