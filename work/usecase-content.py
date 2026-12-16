# work/usecase-content.py — 적용사례(usecase.html) 내용 · 12/17
# 12/17 스크린리더 네 카드: 대표님 피드백(글 양 들쭉날쭉) → 카드마다 한 줄 머리 + 짧은 두 줄로 맞춤(옛 사이트 문장을 줄임)
# 출처(문장 그대로): dotincorp.com/ko·en/usecase(Dot Vista · 배리어-프리 관람공간 · 키오스크 설치 20곳) ·
#   /ko·en/story(닷과 함께 — 교육 · 게임 · 엔터테인먼트) · /ko·en/service/sr(스크린리더 4종 + JAWS 자세히 창)
# 쓰임새 카드 이름(고용 · 일상)과 문장은 우리 홈 쓰임새 카드 그대로. ※ = 새 문장(대표님 확인 — 12/17 «먼저 진행 · 뒤에 고침»)
L = {
 'ko': dict(
  title='적용사례 · Dot Inc. (시안)',
  desc='스크린리더와 함께 일하고, 촉각으로 보고, 모두를 위한 공간을 만듭니다. 닷의 적용사례와 닷과 함께하는 이야기.',  # ※ meta 설명
  hero_nav='이 쪽에서', hero_jump=[('readers','스크린리더'),('jaws','JAWS 자세히'),('barrier-free','배리어-프리 공간'),('stories','닷과 함께')],
  hero_facts=[('스크린리더','4','종'),('배리어-프리 공간','20','곳'),('닷과 함께','3','편'),('쓰는 곳',None,'일터 · 일상')],
  rd_p='센스리더, JAWS, NVDA, VoiceOver와 함께 닷패드를 씁니다. 일터에서는 코드와 문서를, 일상에서는 iPhone · iPad의 그림까지 손끝으로 읽습니다.',   # ※ 12/17 새 문장(구역 머리 짜임 맞춤)
  jw_p='닷패드의 여러 줄 점자로 JAWS 화면을 한 번에 더 넓게 읽고, 표와 스프레드시트를 보이는 그대로 탐색합니다.',   # ※
  hero_chip='Use cases', hero_h='적용사례', hero_p='닷이 꿈꾸는 미래를 더 견고하게 만들겠습니다.',
  # 스크린리더 — 일터 · 일상
  rd_chip='Screen readers', rd_h='스크린 리더와의 완벽한 호환! 더욱 업그레이드 된 접근성',
  uses=[('employment', '고용', 'Employment', '멀티라인 점자로 코드 리뷰.', 'assets/nvda-code.webp', '노트북 옆 닷패드에서 코드를 점자로 읽는 손'),
        ('daily', '일상', 'Daily life', 'iPhone, iPad와 함께.', 'assets/with-ipad.webp', '닷패드를 읽으며 iPad를 함께 쓰는 모습')],
  readers=[('센스리더', 'Sense Reader', 'employment', '국내에서 가장 많이 쓰는 스크린리더', ['닷패드와 자유롭게 호환', '점자 출력을 닷패드로 편리하게']), ('JAWS', 'Freedom Scientific', 'employment', '전 세계가 신뢰하는 스크린리더', ['Split Braille로 여러 줄 점자 출력', '표와 스프레드시트를 한눈에 탐색']), ('NVDA', 'NV Access', 'employment', '더 스마트해진 문서 탐색', ['Excel·Word의 그래프와 표를 촉각으로', '음성·점자 출력을 닷패드 X로 빠르게']), ('VoiceOver', 'Apple', 'daily', '텍스트 너머 이미지까지', ['그림과 사진을 촉각 그래픽으로', '아이콘 모양까지 손끝으로 확인'])],
  # JAWS 자세히(옛 사이트 «더 알아보기» 창)
  jw_chip='JAWS · Split Braille', jw_h='전세계에서 가장 사랑받는 스크린 리더와 닷패드의 반가운 만남!',
  jw=[('더 넓은 화면을 한 번에', '멀티라인 디스플레이로 문서와 웹사이트를 한 번에 더 많이 읽어, 스크롤이 줄어듭니다.'),
      ('표와 스프레드시트를 더 쉽게', '똑똑하게 정리된 표로, 화면에 보이는 그대로 세로 줄을 맞춰 데이터를 읽습니다.'),
      ('닷패드 버튼으로 완벽한 제어', '닷패드 기능 키로 페이지·표·분할 점자 보기를 바로 바꿔, 읽던 자리에서 손을 떼지 않습니다.')],
  jw_q='“닷패드와의 만남으로 가능해진 Jaws의 멀티 라인 점자 기능은, 스크린 리더와 점자 디스플레이의 사용 방식을 획기적으로 바꿔놓을 것입니다.”', jw_by='Gary, 前 영국 왕립 시각장애인 연구소(RNIB) 소속',
  # Dot Vista
  vs_chip='Accessibility for the next generation', vs_k='AI기반 이미지 변환의 새로운 시대', vs_h='상상했던 이미지를 실제로, Dot Vista',
  vs_p=['Dot Vista는 NPU 연산을 활용한 AI 기술로 상상했던 이미지를 닷패드에서 현실로 구현합니다.',
        '텍스트와 이미지를 분석해 자동으로 점자와 촉각 그래픽을 생성하며, 설명과 이미지를 동시에 닷패드에서 빠르게 확인할 수 있습니다. Dot Vista로 시각장애인 사용자가 정보를 더 쉽고 직관적으로 이해할 수 있는 새로운 차원의 경험을 선사합니다.'],
  vs_demo=[('apple', 'Fruits Classification'), ('paw', 'Accessible Zoo')],
  vs_q='닷은 지난 10년간, 접근성 분야에서 촉각 디스플레이 기술의 선구자로 자리 잡았습니다. Microsoft와 한양대학교가 함께 출시한 Dot Vista는 교실과 직장에서 시각적 개념에 대한 이해를 돕는 데 크게 기여할 것으로 기대됩니다.', vs_by='Baldwin NG, Microsoft 수석연구원',
  # 배리어-프리 관람공간
  bf_chip='Barrier-free space', bf_k='배리어-프리 관람공간', bf_h='모두를 위한 미술관/박물관 설계',
  bf_p='관람 공간을 찾는 사람들의 다양한 신체 능력, 성별, 나이, 국적 등 모든 것을 고려하여 누구나 문화 예술을 감상할 수 있도록 ‘배려를 담아낸 공간’은 더 많은 사람들에게 관람의 기회를 제공할 수 있습니다.',
  bf=[('grid-dots', '전용 점자패드 3D 출력물'), ('map-pin', '디지털 촉지도'), ('volume', 'AI인공지능 음성 안내')],
  ks_h='전국 110여 곳에 설치된 닷 배리어-프리 키오스크를 확인해보세요!', ks_more='자세히 보기',
  sites=['한국지식재산보호원', '태백라온학교', '안성시 스마트 전통시장', '안성시청', '서대문구의회', '노원구청', '남원항공우주천문대', '남원시청', '강동구의회', '강남구청 사회복지과', '강남구의회', '환기미술관', '국립현대미술관(서울)', '국립현대미술관(과천)', '전주국립무형유산원', '우민아트센터', '김포다도박물관', '국립중앙박물관', '교동미술관', '상주박물관'],
  ks_alt='닷 배리어프리 키오스크. 큰 터치 화면 아래에 키패드와 촉각 패드가 있고, 위에 안내 표지판이 달려 있습니다.',
  # 닷과 함께
  st_chip='With Dot, We Become Us', st_h='우리들이 사는 세상',
  st_p='장애인들의 삶이 우리와 다르지 않음을 이야기합니다. 모두가 공감할 수 있고 또 그들이 삶을 즐기는 방법, 한계를 이겨내는 방법에 대하여 전달합니다.',
  stories=[('Education', '“배우고 싶다는 마음, Dot이 열어줬어요.”', ['“처음엔 알파벳도 점자로 배웠어요.” 어릴 적, 다른 친구들보다 느린 속도로 따라가야 했죠. 책을 넘기는 데도, 문제를 푸는 데도 시간이 걸렸어요.', '그런 우리에게 Dot Pad는 ‘더 빠르고, 더 정확하게 배우는’ 방법이 되었어요. 이젠 수업 시간에 선생님의 설명을 실시간으로 따라가고, 혼자서도 복습할 수 있어요.', '교육은 기다림이 아니라, 가능성의 시작이 되었습니다.'], 'assets/co-story-1.webp', '한 사람이 두 손으로 닷 패드를 읽고 있습니다.'),
           ('Game', '“게임은 더 이상 구경하는 게 아니에요.”', ['“그냥 버튼 하나 누른 거였는데, 그 순간부터 완전히 달라졌어요.” Dot Pad는 게임의 장벽을 없앴어요.', '화면을 촉각으로 느끼고, 사운드와 함께 반응하면서 우리는 게임 속 주인공이 될 수 있었죠.', '도전하고, 경쟁하고, 친구들과 함께 웃을 수 있는 진짜 플레이어의 경험. 이제 우리는 게임 속 한 명의 ‘유저’입니다.'], 'assets/co-story-2.webp', '대회 상패와 닷 제품 상자를 든 학생이 웃고 있습니다.'),
           ('Entertainment', '“웹툰, 생애 처음으로 촉각으로 읽는 순간”', ['이제야 내 취향의 이야기를 내 방식으로 즐길 수 있게 됐어요. 처음엔 그냥 선 하나였어요.', '하지만 버튼을 누를 때마다 캐릭터의 표정이, 말풍선 속 감정이 전해졌어요.', '화면을 보는 대신, 우리는 촉각으로 그 감정을 느꼈어요. 주인공이 울고 웃는 순간, 우리도 함께 숨을 고르고, 웃었죠.', 'Dot Pad는 더 이상 정보를 ‘읽는 도구’가 아니에요. 이제 우리는 ‘이야기’를 감각으로 경험하고 있어요.'], 'assets/co-story-0.webp', '선글라스를 쓴 사람이 소파에 앉아 노트북 옆 닷 패드를 읽고 있습니다.')],
  st_end_h='보이지 않아도, 느낄 수 있도록',
  st_end_p='우리는 기술을 만들지 않습니다. 가능성을 만듭니다. 보고, 느끼고, 선택하고, 그 모든 경험 속에 ‘우리’가 있습니다. 기술이 닿지 못한 곳에, 우리는 감각으로 길을 냅니다. 이것은 닷의 이야기이자, 우리 모두의 이야기입니다.',
  st_more='자세히 보기',
 ),
 'en': dict(
  title='Use cases · Dot Inc. (draft)',
  desc='Work with screen readers, see by touch, and build spaces for everyone. Dot use cases and stories with Dot.',
  hero_nav='On this page', hero_jump=[('readers','Screen readers'),('jaws','JAWS in detail'),('barrier-free','Barrier-free spaces'),('stories','With Dot')],
  hero_facts=[('Screen readers','4','readers'),('Barrier-free spaces','20','sites'),('With Dot stories','3','stories'),('Where it’s used',None,'Work · Daily life')],
  rd_p='Use Dot Pad with Sense Reader, JAWS, NVDA and VoiceOver: code and documents at work, pictures on iPhone and iPad in daily life.',
  jw_p='With Dot Pad’s multi-line braille, JAWS shows more of the screen at once and lets you explore tables just as they appear.',
  hero_chip='Use cases', hero_h='Application', hero_p='We will strengthen the future Dot envisions.',
  rd_chip='Screen readers', rd_h='Perfectly compatible with the screen readers you use',   # ※ 12/17 영어 줄임(네 줄 → 두 줄)
 
  uses=[('employment', 'Employment', 'Employment', 'Code review in multi-line braille.', 'assets/nvda-code.webp', 'A hand reading code in braille on a Dot Pad next to a laptop'),
        ('daily', 'Daily life', 'Daily life', 'With iPhone and iPad.', 'assets/with-ipad.webp', 'Reading a Dot Pad while using an iPad')],
  readers=[('Sense Reader', 'Sense Reader', 'employment', 'Korea’s most-used screen reader', ['Works freely with Dot Pad', 'Braille output, right on Dot Pad']), ('JAWS', 'Freedom Scientific', 'employment', 'The world’s most trusted screen reader', ['Multiline braille with Split Braille', 'Tables and spreadsheets at a glance']), ('NVDA', 'NV Access', 'employment', 'Smarter document navigation', ['Excel and Word charts and tables by touch', 'Faster speech and braille on Dot Pad X']), ('VoiceOver', 'Apple', 'daily', 'Beyond text, into images', ['Pictures and photos as tactile graphics', 'Even icon shapes, by touch'])],
  jw_chip='JAWS · Split Braille', jw_h='Perfect compatibility with the world’s most trusted screen reader',
  jw=[('See more at once', 'JAWS uses Dot Pad’s full multi-line display to show more of a document or website at once, with less panning.'),
      ('Tables and spreadsheets, made easy', 'Smartly formatted tables let you feel data in clear, aligned columns, just as it appears on screen.'),
      ('Full control from Dot Pad', 'Move through pages, tables and Split Braille views with Dot Pad’s keys, without lifting your hands.')],
  jw_q='“The coming multi-line features of Jaws will be a game changer in using Braille with a screen reader.”', jw_by='Gary, former member of RNIB',
  vs_chip='Accessibility for the next generation', vs_k='A new era of AI-based image conversion', vs_h='Imagined images made real, Dot Vista',
  vs_p=['Dot Vista turns imagined images into reality on the Dot Pad using AI technology and NPU computing.',
        'Dot Pad analyzes text and images, automatically generating corresponding Braille and tactile graphics. Users can quickly view both the description and image on the Dot Pad. Dot Vista offers visually impaired users a new level of intuitive and accessible information.'],
  vs_demo=[('apple', 'Fruits Classification'), ('paw', 'Accessible Zoo')],
  vs_q='Over the last 10 years, DOT has established itself as a leader in tactile display technology for accessibility. The new Dot Vista, a joint effort by DOT, Microsoft, and Hanyang University, is expected to make a significant contribution to the understanding of visual concepts in educational and professional environments.', vs_by='Baldwin NG, Senior Researcher at Microsoft',
  bf_chip='Barrier-free space', bf_k='Barrier-Free Exhibition Spaces', bf_h='Designing Museums and Galleries for Everyone',
  bf_p='A space designed with consideration for everyone — regardless of physical ability, gender, age, or nationality — can provide more people with the opportunity to appreciate arts and culture.',
  bf=[('grid-dots', 'Exclusive Braille Pad 3D Prints'), ('map-pin', 'Digital Tactile Maps'), ('volume', 'AI-generated voice guidance')],
  ks_h='Installed in over 110 locations nationwide — Dot’s barrier-free kiosks. Check them out!', ks_more='Learn more',
  sites=['Korea Intellectual Property Protection Agency', 'Taebaek Raon School', 'Anseong Smart Traditional Market', 'Anseong City Hall', 'Seodaemun District Council', 'Nowon District Office', 'Namwon Aerospace and Astronomy Observatory', 'Namwon City Hall', 'Gangdong District Council', 'Gangnam District Office (Social Welfare Division)', 'Gangnam District Council', 'Whanki Museum', 'National Museum of Modern and Contemporary Art (Seoul)', 'National Museum of Modern and Contemporary Art (Gwacheon)', 'Jeonju National Intangible Heritage Center', 'Woomin Art Center', 'Gimpo Dado Museum', 'National Museum of Korea', 'Gyodong Art Museum', 'Sangju Museum'],
  ks_alt='Dot barrier-free kiosk. A large touch screen with a keypad and tactile pad below, and a guide sign on top.',
  st_chip='With Dot, We Become Us', st_h='The world we live in',
  st_p='It emphasizes our shared humanity, regardless of disability. It inspires all to embrace life and conquer limits.',
  stories=[('Education', '“Dot sparked my desire to learn.”', ['“I first learned even the alphabet in Braille.” I always worked slower than classmates turning pages and solving problems took extra time.', 'Dot Pad became our faster, more accurate way to learn. Now I follow lessons in real time and review on my own.', 'Education is no longer a wait it’s a gateway to possibility.'], 'assets/co-story-1.webp', 'A person reading a Dot Pad with both hands.'),
           ('Game', '“Games aren’t just for watching anymore.”', ['“It was just a button press, but from that moment, everything changed. Dot Pad removed gaming barriers.', 'Feeling the screen and reacting with sound let us become the heroes of the game.', 'We gained the true player experience: challenging, competing, and laughing with friends. Now, we’re simply ‘users’ in the game.”'], 'assets/co-story-2.webp', 'A student smiling, holding a competition plaque and a Dot product box.'),
           ('Entertainment', '“First time reading a webtoon through touch.”', ['With Dot Pad, I finally enjoy stories my way. It began as a simple line,', 'but each press unveiled characters’ emotions.', 'We felt, rather than saw, their joy and sorrow, sharing every moment.', 'Dot Pad isn’t a reading tool; it’s how we sensually experience stories.'], 'assets/co-story-0.webp', 'A person in sunglasses sitting on a sofa, reading a Dot Pad next to a laptop.')],
  st_end_h='So we can feel, even without sight.',
  st_end_p='We create possibility, not just technology. See, feel, choose our experiences center on “us.” Where tech can’t reach, we pave paths with senses. This is Dot’s story—and all of ours.',
  st_more='Read More',
 ),
}
PODCAST = 'https://www.podbbang.com/channels/1792426'
