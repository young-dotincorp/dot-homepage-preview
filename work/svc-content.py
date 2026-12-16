# 소프트웨어 상세 세 쪽(veronica.html · apps.html · ai.html) 문장 — 12/17 HP-next 2-2 ④
# 옛 dotincorp.com /ko|en/service/veronica · dot-apps · translate · ai 문장을 그대로 옮김.
# ※ 표시만 새 문장(대표님 12/17 결정: 옛 사이트 기준으로 먼저 반영 → 피드백으로 고침)
# 12/17 카드 글 양 맞춤(대표님: 들쭉날쭉 말고 기준에 맞춰 함축) — 앱 카드 두 줄씩 · 임팩트 세 문장 비슷한 길이
# Dot AI 의 Microsoft · Dot Vista 협업은 빼기로 함(12/17 대표님: Dot Vista 는 이제 없어도 되는 내용)

STORE = 'https://store.dotincorp.com/'
APPS = {'canvas': 'https://apps-dotincorp.com/canvas', 'cloud': 'https://apps-dotincorp.com/cloud'}
TRANSLATOR = {'ko': 'https://www.dotincorp.com/ko/service/translate', 'en': 'https://www.dotincorp.com/en/service/translate'}

V = {
 'ko': dict(
  title='베로니카 | 닷', desc='시각장애인을 위한 촉각 AI 에이전트 베로니카. 말로 묻고 답을 들으며, 사진과 그림은 닷패드에서 직접 만져 읽습니다.',
  chip='Veronica', h='말 한마디로, 수업 자료가 닷패드 위에 올라옵니다.',
  p='시각장애인을 위한 촉각 AI 에이전트, 베로니카. 말로 묻고 답을 들으며 일상 작업을 수행합니다. 사진과 그림은 닷패드에서 직접 만져 읽습니다. 화면 없이도 온전히 사용할 수 있도록 설계되었습니다.',
  say_k='Say to Veronica', say='“화산 단면을 그려 줘”', say_p='의도를 이해하고, 닷패드에서 읽을 수 있는 촉각 그래픽으로 생성합니다.',
  on_k='Available on', on='macOS · Windows · Android', dl='베로니카 다운로드',
  two_chip='Tactile AI Agent', two_h='말로 묻고, 듣고, 손끝으로 확인하세요.',
  two_p='베로니카는 시각장애인을 위한 촉각 AI 에이전트입니다. 음성으로 일상 작업을 돕고, 결과를 말로 안내합니다. 사진과 그림은 닷패드 촉각 디스플레이에서 직접 만져 읽을 수 있어요.',
  two=[('mic', 'Voice first', '말로 묻고, 답을 듣습니다.', ['음성으로 요청하고, 대화 흐름과 결과를 소리로 안내받습니다.']),
       ('hand', 'DotPad tactile', '사진과 그림을 손끝으로 읽습니다.', ['사진·그림·PDF를 점형 그래픽으로 바꿔 닷패드에서 탐색합니다.'])],
  use=[('For teachers', '사진과 PDF가 수업 자료가 됩니다.', '외부 제작을 기다리지 않아도 됩니다. 사진이나 PDF를 올리면, 베로니카가 수업에 맞는 촉각 그래픽으로 바꿉니다.', '10분', '한 시간 수업 자료를 준비하는 시간'),
       ('For everyone', '말로 묻고, 귀로 듣고, 손으로 확인합니다.', '베로니카가 화면을 대신 보고 지금 상황을 소리로 알려 줍니다. 사진·그림은 닷패드에서 만지고, 복잡한 웹사이트도 말로 탐색해요.', '“베로니카”', '단축키나 호출어 한마디로 시작')],
  ws_chip='Veronica Workspace', ws_h='대화하고, 만들고, 다시 탐색하세요.', ws_p='음성 대화부터 촉각 그래픽·자료 관리까지, 베로니카의 작업 흐름입니다.',
  ws=[('Voice conversation', '대화로 시작하는 촉각 작업', '요청부터 생성 과정과 결과까지, 음성 중심의 흐름으로 안내합니다.'),
      ('Tactile graphic', '그림을 점형으로 바꾸는 과정', '이미지의 핵심 윤곽을 점형 그래픽으로 바꾸고 닷패드에서 확인합니다.'),
      ('Content library', '대화 기록을 언제든 다시', '이전에 만든 콘텐츠와 대화를 기록에서 이어 탐색하고 다시 활용합니다.')],
  lab_chip='Veronica Lab', lab_h='베로니카를 내게 맞게, 더 확장하세요.', lab_p='필요한 기능을 켜고, 나만의 작업 흐름을 만들어 보세요. 베로니카는 실험실에서 더 다양한 촉각 경험으로 확장됩니다.',
  lab=[('device-gamepad-2', '촉각 게임 만들기'), ('chart-bar', '주간 차트 읽기'), ('brand-youtube', '유튜브 장면 촉각화')],
 ),
 'en': dict(
  title='Veronica | Dot', desc='Veronica, a tactile AI agent for blind and low-vision users. Ask by voice, hear the answers, and feel photos and images directly on Dot Pad.',
  chip='Veronica', h='Say it, and lesson materials appear on Dot Pad.',
  p='Veronica, a Tactile AI Agent for Blind and Low-Vision Users. Ask by voice, hear the answers, and get everyday tasks done. Feel photos and images directly on Dot Pad. Designed to be fully usable without a screen.',
  say_k='Say to Veronica', say='“Draw a volcano cutaway”', say_p='Veronica understands what you mean and creates a tactile graphic you can read on Dot Pad.',
  on_k='Available on', on='macOS · Windows · Android', dl='Download Veronica',
  two_chip='Tactile AI Agent', two_h='Ask, listen, and confirm by touch.',
  two_p='Veronica is a tactile AI agent for people who are blind or have low vision. It helps with everyday tasks by voice and reads the results aloud. Photos and images can be explored by touch on Dot Pad.',
  two=[('mic', 'Voice first', 'Ask by voice, hear the answer.', ['Ask by voice and hear the conversation and results read aloud.']),
       ('hand', 'DotPad tactile', 'Read photos and images with your fingertips.', ['Turn photos, images, and PDFs into dot graphics to explore on Dot Pad.'])],
  use=[('For teachers', 'Photos and PDFs become lesson materials.', 'No more waiting for outside production. Upload a photo or PDF, and Veronica turns it into tactile graphics that fit your lesson.', '10 min', 'to prepare an hour-long lesson'),
       ('For everyone', 'Ask by voice, listen, and confirm by hand.', 'Veronica looks at the screen for you and describes what’s happening aloud. Touch images on Dot Pad and navigate complex websites by voice.', '“Veronica”', 'One shortcut or wake word to start')],
  ws_chip='Veronica Workspace', ws_h='Talk, create, and explore.', ws_p='From voice conversations to tactile graphics and content management, this is how Veronica works.',
  ws=[('Voice conversation', 'Tactile Work by Conversation', 'From request to creation and results, every step is guided by voice.'),
      ('Tactile graphic', 'Turning Images into Dot Graphics', 'Turns an image’s key outlines into dot graphics you can check on Dot Pad.'),
      ('Content library', 'Revisit Conversations Anytime', 'Pick up past content and conversations from your history and use them again.')],
  lab_chip='Veronica Lab', lab_h='Make Veronica your own and go further.', lab_p='Turn on the features you need and build your own workflow. In the Lab, Veronica expands into even more tactile experiences.',
  lab=[('device-gamepad-2', 'Create tactile games'), ('chart-bar', 'Read weekly charts'), ('brand-youtube', 'Turn YouTube scenes into tactile graphics')],
 ),
}

A = {
 'ko': dict(
  title='Dot Apps · 점자 번역기 | 닷', desc='촉각 그래픽을 만드는 닷 캔버스, 촉각 콘텐츠를 찾고 보관하는 공용·개인 드라이브, 그리고 닷 AI 점자 번역 엔진.',
  chip='Dot Apps', h='촉각 그래픽을 웹에서 만들고 나눕니다.', p='Dot Apps는 촉각 그래픽 제작부터 자료 탐색·보관까지 한곳에서 잇는 웹 서비스입니다. 만든 그림은 닷 패드에서 바로 확인합니다.',   # ※ 12/17 새 문구(옛 제목 Dot Apps · 다양한 Dot Apps 서비스를 이용해보세요)
  ap_chip='Three apps', ap_h='그림부터 보관까지, 세 가지 앱', ap_p='그림을 그리는 닷 캔버스, 자료를 찾는 공용 드라이브, 내 파일을 두는 개인 드라이브가 하나로 이어집니다.',
  img_alt='노트북과 태블릿 두 대에 닷 캔버스, 촉각 그래픽 편집 화면, 드라이브 목록이 떠 있는 모습',
  apps=[('canvas', 'pencil', 'Dot Canvas', '닷 캔버스', '촉각 그래픽을 쉽고 빠르게 제작하세요.', ['접근성 높은 도구로 쉽고 빠르게 제작', '만든 그림은 닷 패드에서 바로 확인']),
        ('cloud', 'folders', 'Public Drive', '공용 드라이브', '다양한 촉각 콘텐츠를 탐색해보세요.', ['촉각 동화·웹툰·STEM 교육 자료', '주제별로 정리돼 찾기 쉬운 구성']),
        ('cloud', 'lock', 'My Drive', '개인 드라이브', '개인 파일을 안전하게 관리하세요.', ['만든 그래픽과 점자 자료를 안전하게 보관', '언제든 고치고 닷 패드로 바로 출력'])],
  modes_k='화면 두 가지', modes=['표준모드 UI', '간편모드 UI'],
  more='자세히 보기',
  tr_chip='Braille Translator', tr_h='닷, 점자 번역 소프트웨어', tr_p='닷에서 개발한 점자 번역 엔진으로 글자를 점자로 번역할 수 있어요.',
  tr_steps=[('Problem', '점자 자료는 늘 부족합니다', '비장애인에게 당연한 책과 자료가 시각장애인에게는 쉽게 닿지 않습니다. 점역은 복잡하고, 점자책 제작에는 많은 시간과 비용이 듭니다.'),
            ('Research', '원인부터 다시 연구했습니다', '글로벌 에이전시 서비스플랜과 함께 기존 번역 소프트웨어가 놓친 언어 규칙과 분야를 살피고, AI 머신러닝과 문법 기반 방식을 함께 시험했습니다.'),
            ('Engine', '스스로 규칙을 배우는 점역 엔진', '검증된 번역 문장으로 훈련한 알고리즘을 규칙 기반 도구와 견주며 다듬고, 점자 규칙에 맞춘 RNN 신경망으로 웹 점역기를 완성했습니다.')],   # ※ 12/17 대표님: 왜/어떻게 두 칸 글 양이 안 맞음 → 세 칸으로 줄임
  tr_why=['전세계적으로 대략 2억 8천 5백만 명의 시각장애인이 살고 있어요. 비장애인들에게는 어쩌면 자연스럽고 당연한 책과 방대한 자료들이 시각장애인 분들에게는 쉽게 접근하기 어려운 상황이에요.',
          '점자 번역은 복잡하고 많은 노력을 필요로 하며, 점자책 제작 과정은 복잡하고, 많은 노력과 비용이 들죠. 한 권의 점자책은 일반 책보다 약 5배 높은 가격으로 제작되기 때문에, 점자책과 촉각 자료가 많이 부족해요.'],
  tr_stats=[('2억 8천 5백만', '전 세계 시각장애인'), ('약 5배', '일반 책 대비 점자책 제작비'), ('60만 문장', '검증된 번역물로 훈련')],
  tr_how_k='AI Braille Translation Engine · Collaborate with Serviceplan',
  tr_how=['닷은 이를 해결하고자 글로벌 에이전시 서비스플랜과 함께 기존의 번역 소프트웨어가 실패하게 된 원인들인 언어의 규칙과 분야들을 연구했어요. 가능한 최상의 결과를 도출하고자 여러 방식으로 연구했으며, 여기에는 AI 머신 러닝 방식 뿐만 아니라 문법 기반 번역 방식도 포함되었어요.',
          '해당 분야의 연구는 큰 주목을 받지 못하고 있었고, 정확하고 잘 구성된 영어-점자 간 번역물을 찾는 것도 굉장히 어려웠어요. 그래서 닷은 훈련할 수 있는 알고리즘을 자체 개발하였고 검증된 번역물로 이루어진 60만 문장을 훈련 알고리즘에 입력하여, 기존 규칙기반 오픈 소스 툴에서 얻은 동일한 번역물과 비교 대조하며 수정하는 과정을 진행했어요.',
          '이후 점자의 복잡한 규칙에 맞춘 RNN 기반의 아키텍처를 가진 신경망을 구축하였고 훈련의 결과를 바탕으로 규칙을 단독으로 학습하는 것이 가능해 졌고, 더 나아가 특별히 설계한 웹 인터페이스는 점자 번역기 기능을 가지게 되었어요.'],
  tr_feat=[('file-upload', 'PDF·텍스트 파일을 끌어다 놓아 점역'),   # ※ 12/17 세 칸 길이 맞춤
           ('edit', '직접 또는 자동으로 점역 결과 수정'),
           ('world-www', '웹 주소를 넣어 홈페이지 내용 점역')],
  tr_end='닷 점자 번역 엔진은 기존 AI·규칙 기반 번역보다 정확하고 빠릅니다. 책·웹사이트·PDF를 짧은 시간에 점역하고, 쓸 때마다 배우며 정확도를 높여 갑니다.',   # ※ 12/17 줄임
  tr_go='점자 번역기 열기',
 ),
 'en': dict(
  title='Dot Apps · Braille Translator | Dot', desc='Dot Canvas for making tactile graphics, Public and My Drive for finding and keeping tactile content, and Dot’s AI braille translation engine.',
  chip='Dot Apps', h='Create and share tactile graphics on the web.', p='Dot Apps brings tactile graphic creation, browsing and storage together in one web service. See what you make on Dot Pad right away.',
  ap_chip='Three apps', ap_h='From drawing to storage, three apps', ap_p='Dot Canvas for drawing, Public Drive for finding content and My Drive for your own files, all connected.',
  img_alt='A laptop and two tablets showing Dot Canvas, a tactile graphic editor and a drive list',
  apps=[('canvas', 'pencil', 'Dot Canvas', 'Dot Canvas', 'Create Tactile Graphics Easily and Quickly', ['Accessible tools for quick creation', 'See your work live on Dot Pad']),
        ('cloud', 'folders', 'Public Drive', 'Public Drive', 'Explore a Variety of Tactile Content', ['Tactile storybooks, webtoons and STEM', 'Organized by topic for easy browsing']),
        ('cloud', 'lock', 'My Drive', 'My Drive', 'Securely Manage Your Personal Files', ['Keep your graphics and braille safe', 'Edit anytime, send straight to Dot Pad'])],
  modes_k='Two interfaces', modes=['Standard Mode UI', 'Accessible Mode UI'],
  more='Read More',
  tr_chip='Braille Translator', tr_h='Dot, Braille translation software', tr_p='Dot’s braille translation engine converts text into braille.',
  tr_steps=[('Problem', 'Braille materials are always scarce', 'Books and information that sighted readers take for granted rarely reach blind readers. Braille translation is complex, and braille books take much time and money to make.'),
            ('Research', 'We started from why others failed', 'With global agency Serviceplan, we studied the language rules and fields that existing translation software missed, testing AI machine learning and grammar-based methods together.'),
            ('Engine', 'An engine that learns the rules itself', 'We refined an algorithm trained on verified translations against rule-based tools, then built an RNN neural network tailored to braille rules into a web translator.')],
  tr_why=['Around 285 million visually impaired individuals live around the world. Access to books and information, which is readily available to sighted individuals, is limited for visually impaired individuals.',
          'Braille’s complexity and high production costs (5x print books) lead to a scarcity of braille and tactile materials.'],
  tr_stats=[('285 million', 'Visually impaired people worldwide'), ('5x', 'Cost of a braille book vs. print'), ('600,000 sentences', 'Verified translations used in training')],
  tr_how_k='AI Braille Translation Engine · Collaborate with Serviceplan',
  tr_how=['To overcome the limitations of existing translation software in handling language nuances and diverse fields, DOT partnered with Serviceplan, a global agency. Their research explored AI machine learning and grammar-based translation to achieve optimal results.',
          'Recognizing the lack of research in accurate English-to-Braille translation, DOT developed a trainable algorithm. By inputting 600,000 verified sentences, they refined the algorithm’s output against existing rule-based open-source tools.',
          'With this foundation, they designed a neural network architecture featuring an RNN tailored to Braille’s complex rules. This allowed the system to learn the rules independently and ultimately led to a custom-built web interface with Braille translation capabilities.'],
  tr_feat=[('file-upload', 'Drag and drop PDF or text files'),
           ('edit', 'Edit results manually or automatically'),
           ('world-www', 'Enter a URL to translate a web page')],
  tr_end='Dot’s braille engine is faster and more accurate than earlier AI and rule-based systems. It translates books, websites and PDFs quickly and improves with every use.',
  tr_go='Open the Braille Translator',
 ),
}

I = {
 'ko': dict(
  title='Dot AI | 닷', desc='모두를 위한 AI, 닷이 함께합니다. Google 크롬북 · Gemini 협업과 AI 기반 촉각 학습 기술.',
  chip='Dot AI', h='모두를 위한 AI, 닷이 함께합니다.', p='AI 선도 기업들과 함께, 시각장애인을 위한 AI 기반 촉각 학습의 미래를 제시합니다.',
  jump_k='이 쪽에서', jump=[('google', 'Google 협업'), ('learn', '맞춤형 학습 가이드'), ('impact', '테크 임팩트')],
  g_chip='Google', g_h='크롬북과 Gemini로 넓히는 정보 접근성',   # ※ 12/17 제목 · 설명 줄임
  g_p='닷은 Google과 함께 Chromebook의 접근성 기능과 Gemini AI를 닷 패드와 잇습니다. 학생들은 어디서든 정보를 쉽게 탐색하고, 학습의 효율과 창의력을 함께 높입니다.',
  flow_k='Google × Dot', flow=[('device-laptop', 'Chromebook', '웹·PPT 자료'), ('sparkles', 'Gemini', '요약·분석'), ('braille', 'Dot Pad', '점자 출력')],
  gm_h='실시간으로 요약하고, 점자로 바로 읽습니다.',
  gm=[('world', 'Web', '웹 정보와 학습 자료', 'Chromebook 접근성 기능과 Gemini가 실시간으로 요약하고 분석해 점자로 바꿔 닷 패드로 출력합니다.'),
      ('presentation', 'PPT', 'PPT 파일', '파일을 올리면 핵심 요약과 구조 분석을 자동으로 하고, 점자로 바꿔 닷 패드로 출력합니다.')],
  lg_chip='Dot AI', lg_h='AI가 도와주는 나만의 맞춤형 학습 가이드', lg_p='복잡한 학습 자료도 AI가 요약하고 정리해, 닷 패드에서 쉽게 이해할 수 있습니다.',
  core=[('cpu', '콘텐츠 자동 인식', 'NPU 기반 AI가 글·이미지·인포그래픽을 찾아 분석합니다.'),   # ※ 12/17 네 칸 길이 맞춤
        ('braille', '요약과 점자 변환', 'LLM이 핵심 내용을 요약하고 바로 점자로 바꿉니다.'),
        ('layout-board', '구조 분석 자동화', '글·이미지·도형 사이의 시각적 구조를 정밀하게 분석합니다.'),
        ('chart-pie', '복합 정보 촉각 출력', '스마트아트·차트 같은 시각 데이터를 촉각 정보로 전합니다.')],
  im_chip='Tech Impact', im_h='기술은 혁신을 넘어, 변화를 만들어야 합니다.',
  im_p='닷은 AI와 촉각 기술을 통해 시각장애인의 정보 접근성을 혁신하고, 모두가 동등하게 소통하는 사회를 위한 진정한 임팩트 테크를 실현합니다.',
  im=[('Innovation Award', '혁신상', 'CES·레드닷·iF 수상과 함께, 단순한 보조기기를 넘어 정보 접근성의 새 기준으로 인정받았습니다.'),
      ('Groundbreaking', '최초', '세계 최초로 점자 촉각 디스플레이를 상용화하고, AI 점자 디스플레이를 이끄는 글로벌 기업입니다.'),
      ('Accessibility', '접근성', '이미지·글·영상 무엇이든 AI로 바꿔 촉각·점자·음성 중 가장 알맞은 방식으로 전합니다.')],
 ),
 'en': dict(
  title='Dot AI | Dot', desc='AI for All, by Dot. Chromebook and Gemini with Google, and AI-powered tactile learning.',
  chip='Dot AI', h='AI for All, by Dot.', p='Pioneering the future of tactile learning for the visually impaired, powered by leading AI.',
  jump_k='On this page', jump=[('google', 'With Google'), ('learn', 'Personalized learning'), ('impact', 'Tech impact')],
  g_chip='Google', g_h='Chromebooks and Gemini, opening up information',
  g_p='Dot and Google connect Chromebook accessibility and Gemini AI with Dot Pad. Students can explore information anywhere and learn more efficiently and creatively.',
  flow_k='Google × Dot', flow=[('device-laptop', 'Chromebook', 'Web & PPT'), ('sparkles', 'Gemini', 'Summary'), ('braille', 'Dot Pad', 'Braille')],
  gm_h='Summarized in real time, read in braille right away.',
  gm=[('world', 'Web', 'Web content and course materials', 'Chromebook accessibility and Gemini summarize and analyze in real time, then send braille to Dot Pad.'),
      ('presentation', 'PPT', 'PPT files', 'Upload a file for an automatic summary and structure analysis, converted to braille for Dot Pad.')],
  lg_chip='Dot AI', lg_h='Your Personalized Learning Guide with AI', lg_p='To easily grasp complex learning materials, AI summarizes and organizes them into a smart learning experience in partnership with the Dot Pad.',
  core=[('cpu', 'Content recognition', 'NPU-based AI detects and analyzes text, images and infographics.'),
        ('braille', 'Summary & braille', 'An LLM summarizes key points and converts them into braille.'),
        ('layout-board', 'Structure analysis', 'Precisely analyzes the visual structure of text, images and shapes.'),
        ('chart-pie', 'Tactile output', 'Renders visual data like SmartArt and charts as tactile information.')],
  im_chip='Tech Impact', im_h='Technology must go beyond innovation and create change.',   # ※ 영어 새 문장(옛 영어 판엔 제목 없음)
  im_p='Dot pioneers true Impact Tech, using AI and tactile solutions to revolutionize accessibility and build a world where everyone communicates as equals.',
  im=[('Innovation Award', 'Innovation Award', 'More than an assistive device—it’s the new standard in accessibility, acclaimed by CES, Red Dot, and iF.'),
      ('Groundbreaking', 'Groundbreaking', 'The pioneer of the world’s first tactile display, now the global leader in AI-powered Braille technology.'),
      ('Accessibility', 'Accessibility', 'Whether images, text, or videos, content is converted via AI into the optimal format for each user: tactile feedback, Braille, or voice.')],
 ),
}
