# 고객지원(support.html) 내용 — 옛 dotincorp.com 고객센터 네 쪽을 한 쪽으로(12/17).
#   /ko·en/faq(자주하는 질문 · 탭 닷 패드 9 · 닷 키오스크 2) · /payment(A/S 요금) · /policy(유무상 기준) · /request(A/S 접수) · /resources(자료실 49개)
#   문장은 옛 사이트 그대로. 영어 원문이 없는 문장(※)만 새로 옮김 — 대표님 확인.
#   자료실 파일은 아직 옛 사이트(www.dotincorp.com/guide/resources/…)에 있음 → 도메인 옮길 때 파일도 옮겨야 함(내려받기 승인 필요).
OLD = 'https://www.dotincorp.com/guide/resources/'

PAGE = dict(
  ko=dict(title='고객지원 · Dot Inc. (시안)', chip='Support', h1='고객지원',
          lead='자주하는 질문, A/S 안내, 자료실을 한곳에 모았습니다.',   # ※ 새 문장
          side='Support', all='전체'),
  en=dict(title='Support · Dot Inc. (draft)', chip='Support', h1='Support',
          lead='FAQ, A/S service and resources in one place.',          # ※ 새 문장
          side='Support', all='All'),
)

FAQ = dict(
  ko=dict(chip='FAQ', h='자주하는 질문', p='자주하는 질문을 확인해보세요.', side='자주하는 질문'),
  en=dict(chip='FAQ', h='FAQ', p='Frequently Asked Questions.', side='FAQ'),
)
# (묶음 이름, [(질문, [블록])]) — 블록: ('p', 글) · ('ol', [줄]) · ('a', 글, 주소)
FAQ_ITEMS = dict(
  ko=[('닷 패드', [
    ('닷 패드를 완전히 충전해도 최대 4칸까지 밖에 충전되지 않습니다.', [
      ('p', '배터리 레벨을 측정하는 하드웨어 칩에서 오차가 누적되며 간혹 생기는 현상입니다.'),
      ('p', '닷 패드 전원이 켜진 상태에서 한 번 완전히 충전해주시면 손쉽게 해결됩니다.'),
      ('p', '이미 완전히 충전된 상태라면 전원이 켜진 상태로 5분 정도 충전해주시면 됩니다.'),
      ('p', '이 작업을 통해 누적된 오차가 재설정 됩니다.')]),
    ('닷 패드가 닷 캔버스에 USB로 연결이 되지 않습니다.', [
      ('p', '닷 패드가 PC에 USB 케이블로 연결되면 닷 패드의 파란색 LED 불빛이 깜빡이지 않고 유지됩니다.'),
      ('p', '만약 USB 케이블이 연결되었음에도 불빛의 깜빡임이 지속된다면 아래의 방법들을 시도해보실 수 있습니다.'),
      ('ol', ['다른 포트에 케이블 연결을 시도해보세요.', 'PC 재부팅을 시도해보세요.', 'USB 드라이버가 설치 되지 않았을 수 있습니다. USB 드라이버를 설치 후 다시 시도해보세요.'])]),
    ('닷 패드 X 매뉴얼은 어디에서 다운로드 받을 수 있나요?', [
      ('a', '상단 고객센터 탭의 자료실 메뉴에서 다운로드 받으실 수 있습니다.', '#s-res')]),
    ('닷패드가 무엇인가요?', [
      ('p', '닷 패드(Dot Pad)는 시각장애인을 위해 개발된 촉각 디스플레이 장치로, 기존의 점자 정보 단말기들과 달리 여러 줄의 점자 출력이 가능합니다. 이로써 텍스트뿐만 아니라 이미지, 도표 등 다양한 시각 정보를 점자로 변환하여 표현할 수 있으며 보다 풍부하고 직관적인 정보 전달이 가능합니다. 또한, 블루투스 연결을 통해 노트북, 아이폰, 아이패드 등의 스마트 기기와 연동하여 다양한 환경에서 편리하게 사용할 수 있습니다.')]),
    ('닷 패드A와 닷패드X는 어떻게 다른가요?', [
      ('p', '닷패드X는 기존 닷패드A보다 훨씬 빨라진 핀 구동 속도와 향상된 핀 구동 성능으로 더욱 매끄럽고 속도감 있는 데이터의 탐색이 가능합니다. 뿐만 아니라 보다 편리해진 인디케이터, 업그레이드된 펌웨어로 한층 더 높은 수준의 사용 경험을 즐기실 수 있습니다.')]),
    ('300셀 디스플레이와 20셀 디스플레이의 차이점은 무엇인가요?', [
      ('p', '300셀 디스플레이는 텍스트 정보 뿐만 아니라 이미지나 그래프도 촉각 그래픽으로 표시할 수 있는 혁신적인 디스플레이입니다. 20셀 디스플레이는 표준 점자 규격에 딱 맞게 설계되어 텍스트 정보를 표시하는 데 최적화되어있습니다.')]),
    ('닷패드X는 주로 어떤 기관에서 구매하나요?', [
      ('p', '닷패드X의 활용도는 무궁무진합니다. 학교를 비롯한 다양한 교육 기관, 전시회장이나 미술관, 박물관, 회사 등의 업무 환경, 그리고 도서관 등 접근성이 필요한 곳 어디에서나 이용자에게 무척 만족도 높은 활용성을 제공합니다.')]),
    ('닷패드는 어디서 구매할 수 있을까요?', [
      ('ol', ['공공기관 또는 지자체의 경우 조달청 산하 혁신장터몰에서 구매할 수 있습니다.', '개인 또는 기업의 경우 dot@dotincorp.com으로 문의 메일을 보내주시면 답변드리겠습니다.'])]),
    ('닷 점자 모듈을 구매하고 싶어요.', [
      ('p', '닷 점자 모듈의 경우 별도의 개발이 더 필요한 제품으로서, 구매 문의를 남겨주시면 답변드리겠습니다.')]),
  ]), ('닷 키오스크', [
    ('닷 키오스크는 어떤 종류가 있을까요?', [
      ('p', '닷의 배리어프리 키오스크는 길안내 키오스크가 있으며, 결제, 발권 등 그 외 별도 기능이 적용된 키오스크의 경우 문의를 남겨주시면 담당자를 통해 안내드리겠습니다.')]),
    ('닷 키오스크의 가격이 궁금해요.', [
      ('p', '키오스크마다 기능과 사용환경이 달라 해당 내용은 문의를 남겨주시면 담당자를 통해 안내드리겠습니다.')]),
  ])],
  en=[('Dot Pad', [
    ('Why is my Dot Pad only charging to 4 bars?', [
      ('p', 'This issue arises from the accumulation of battery indicator signals.'),
      ('p', 'Good news is this is not indicative of battery degradation and can be resolved by fully charging the Dot Pad while it is powered on.'),
      ('p', 'To do this, simply turn on the Dot Pad and charge it to full capacity or for at least 5 minutes if it is already fully charged.'),
      ('p', 'This will reset the battery indicator.')]),
    ('Dot Pad Does Not Connect to Dot Canvas via USB', [
      ('p', 'When the Dot Pad is connected to a PC using a USB cable, the blue LED light on the Dot Pad should remain solid and stop blinking.'),
      ('p', 'If the LED continues to blink even though the USB cable is connected, please try the following steps'),
      ('ol', ['Try connecting the cable to a different port.', 'Restart your PC and try again.', 'The USB driver may not be installed. Please install the USB driver and try again.'])]),
    ('Where can I download the Dot Pad X Manual?', [
      ('a', 'You can download the Dot Pad X manual from the Resources menu under the Customer Center tab at the top.', '#s-res')]),
    ('What is Dot Pad?', [
      ('p', 'The Dot Pad is an innovative tactile display designed for individuals with visual impairments. Unlike conventional braille devices limited to single-line output, the Dot Pad features multi-line braille support, enabling it to render not just text but also images, graphs, and other visual content in a tactile format. This expanded functionality offers users richer, more intuitive access to information. Seamlessly integrating with smartphones, tablets, and laptops via Bluetooth, the Dot Pad provides flexible and convenient usability across diverse settings.')]),
    ('How is Dot Pad X different from DOT PAD 320A?', [
      ('p', 'Dot Pad X offers significantly faster pin actuation speed and improved pin performance compared to Dot Pad320A, enabling smoother and more responsive navigation through data. In addition, the more convenient indicators and upgraded firmware provide an enhanced user experience.')]),
    ('What is the difference between the 300-cell display and the 20-cell display?', [
      ('p', 'The 300-cell display is an innovative tactile display that can present not only text but also images and graphs as tactile graphics. The 20-cell display is designed to align precisely with standard Braille formats and is optimized for presenting text information.')]),
    ('Who primarily purchases Dot Pad X?', [
      ('p', 'Dot Pad X appeals to a diverse range of users thanks to its remarkable versatility. It is widely adopted in educational institutions, libraries, exhibitions, art galleries, museums, and professional workplaces - any setting where accessibility is paramount. Its ability to deliver intuitive tactile output results in a high level of user satisfaction within these environments.')]),
    ('Where can I buy a dotpad?', [
      ('ol', ['Public institutions or local governments can purchase it through the Innovation Market Mall under the Public Procurement Service.', 'For individuals or companies, please send an inquiry email to dot@dotincorp.com, and we will respond to you.'])]),
    ('I would like to purchase the Dot Braille Module.', [
      ('p', 'The Dot Braille Module is a product that requires additional development. Please leave your inquiry, and we will get back to you.')]),
  ]), ('Dot Kiosk', [
    ('What types of Dot Kiosks are available?', [
      ('p', 'Barrier-free kiosks include wayfinding kiosks. For kiosks with additional features such as payment or ticketing, please leave an inquiry, and we will guide you through the appropriate contact person.')]),
    ('I’m curious about the price of Dot Kiosks.', [
      ('p', 'Since the features and usage environments vary for each kiosk, please leave an inquiry, and we will provide guidance through the appropriate contact person.')]),
  ])],
)

AS = dict(
  ko=dict(chip='Service', h='닷패드 A/S 안내', p='닷에서 제공하는 전문 수리서비스를 통해 안심하고 제품을 이용하세요.', side='A/S 안내',
    fee_h='A/S 요금 안내', fee_p='A/S 비용은 부품비, 공임비, 운송료(택배비)의 합계액으로 구성되며 각 요금의 결정은 다음과 같습니다.',
    fee=[('부품비', '수리 시 부품 교체를 할 경우 소요되는 부품가격을 말합니다.'),
         ('공임비', '유상 수리 시 부품비를 제외한 기술료를 말하며 수리 시 소요시간, 난이도 등을 감안하여 산정한 공임비 조견표를 따릅니다.'),
         ('운송료', '수리 완료된 제품을 사용자에서 배송하기 위한 택배 서비스 비용을 말합니다.'),
         ('A/S 비용', 'A/S 비용은 부품비, 공임비, 운송비를 모두 포함한 금액입니다.')],
    pol_h='유무상 A/S 기준 안내', free_h='무상 A/S 대상',
    free=['무상 A/S는 보증기간 내 정상적인 사용 중에 발생한 Dot Pad의 제조 결함으로 인한 기능적 문제에 대해 당사가 무상으로 수리를 약속하는 것을 말합니다.',
          'Dot Pad는 구매일로부터 2년간 제조 결함에 대한 무상 A/S를 제공합니다.',
          '배터리는 소모품 특성상 구매일로부터 6개월간 제조 결함에 대한 무상 A/S를 제공합니다.',
          '제품을 영업 용도로 전환하여 사용할 경우 보증기간은 절반으로 단축됩니다.',
          '수리한 날로부터 1년 이내에 교체한 부품(배터리, 닷 셀, 전자회로부품 등 소모성 부품은 제외)에 대하여 고장이 재발할 경우 무상 A/S를 제공합니다.',
          '이 보증은 Dot Pad의 기술 사양과 사용설명서(안전 수칙 포함)를 준수한 정상적인 사용 중 발생한 기능적 문제에 한하여 적용됩니다.'],
    paid_h='유상 A/S 대상',
    paid=[('보증기간', ['제품의 무상 보증기간이 경과된 경우']),
          ('타사제품', ['권장되지 않은, 당사에서 미지정한 충전기, 배터리 등의 부속 액세서리에 의해 고장이 발생한 경우']),
          ('소모성', ['정상적인 사용으로 인한 마모 및 소모성 부품이 노화된 경우(표면 스크래치, 외관 소재의 변색, 햇빛 노출 혹은 화학물질 접촉으로 인한 색상 변화, 먼지 유입 등)']),
          ('천재지변', ['자연재해 및 천재지변(낙뢰, 화재, 지진, 풍수해 등)으로 인해 제품이 손상된 경우']),
          ('고객부주의', ['사용자 과실/부주의의 문제로 고장 및 파손이 발생된 경우', '셀프 수리 과정 중 사용자 과실로 인해 고장 및 파손이 발생된 경우',
                      '사용자 혹은 비공식적인 수리로 인해 자가 수리 가이드에서 지정한 부품 (베젤, 셀 보호 필름) 이외의 부품이 임의로 분해된 경우',
                      '부적절한 취급으로 인해 Dot Pad 내부에 물이나 기타 화학물질이 유입된 경우', '제품이 고온 또는 극한 환경에 노출된 경우',
                      '고의적인 제품 손상, 과전압 또는 전기 충격에 의해 고장이 발생한 경우', '제품 소프트웨어를 임의로 수정하려 한 경우',
                      '그 외 올바른 제품 사용 주의사항을 지키지 않은 비정상적 사용으로 인해 고장이 발생한 경우'])],
    req_h='A/S 접수',
    req=['제품의 A/S는 전화 또는 E-Mail을 통해 접수하실 수 있습니다.',
         'A/S 접수 시 제품의 구매 정보(구매처, 구매 날짜, 시리얼 넘버 등) 및 제품의 고장 상태를 확인할 수 있는 사진이나 영상 등을 미리 준비하시면 담당 직원이 더욱 빠르게 도와드릴 수 있습니다.'],
    mail_k='메일 문의', tel_k='대표 전화', btn='A/S 접수하기', subject='A/S 접수',
    form_h='메일에 함께 적어 주세요',   # ※ 새 문장(옛 접수 양식 항목을 메일 안내로)
    form=['제품명', '시리얼 넘버', '구매처', '구매 날짜', '고장 내용', '문제 현상', '추정 원인', '첨부파일(사진 · 영상)']),
  en=dict(chip='Service', h='Dot Pad A/S Service', p='Feel confident using your product with Dot’s reliable and professional repair service.', side='A/S Service',
    fee_h='Service Fees', fee_p='The service fee consists of the total cost of parts, labor, and shipping (delivery) fees. Each fee is determined as follows:',
    fee=[('Parts Cost', 'The cost of components replaced during repair.'),
         ('Labor Cost', 'Technical service fee excluding parts. It is determined based on a standard labor cost chart, considering time and complexity of the repair.'),
         ('Shipping Cost', 'The cost of courier service to deliver the repaired product to the customer.'),
         ('After-sales service fee', 'The after-sales service fee covers all associated costs, including parts, labor, and shipping.')],
    pol_h='Service Policy', free_h='Warranty Conditions',
    free=['Free A/S refers to repair services provided at no charge for functional issues caused by manufacturing defects that arise during normal usage within the warranty period.',
          'The Dot Pad is eligible for free repair service for manufacturing defects for two (2) years from the date of purchase.',
          'Due to its consumable nature, the battery is covered under warranty for six (6) months from the date of purchase for manufacturing defects.',
          'If the product is converted to commercial use, the warranty period is reduced by half.',   # ※ 영어 원문 없음
          'If a failure recurs within one (1) year of the repair date in a part replaced during that repair (excluding consumable parts such as the battery, Dot cells and electronic circuit components), the repair is free of charge.',   # ※ 영어 원문 없음
          'This warranty applies only to functional issues that occur under normal usage in accordance with the Dot Pad’s technical specifications and user manual (including safety precautions).'],
    paid_h='Out-of-Warranty Service',
    paid=[('Out of Warranty Period', ['The warranty period has expired.']),
          ('Third-Party Products', ['Damage caused by unapproved accessories such as non-recommended chargers or batteries']),
          ('Consumables', ['Natural wear and tear or aging of consumable parts due to normal usage (e.g., surface scratches, discoloration of exterior materials, changes in color from sun or chemical exposure, dust ingress, etc.).']),
          ('Acts of God', ['Damage caused by natural disasters or force majeure events (e.g., lightning, fire, earthquakes, storms).']),
          ('Customer Negligence', ['Defects or damage resulting from user negligence or misuse.', 'Damage or malfunction resulting from user negligence during self-repair.',
                                  'In cases where parts other than those specified in the self-repair guide (bezel, cell protector) have been disassembled or modified arbitrarily by the user or unauthorized repair providers.',
                                  'Internal damage caused by exposure to water or chemicals due to improper handling.', 'Exposure to high temperatures or extreme environmental conditions.',
                                  'Intentional damage or damage from overvoltage or electric shock.', 'Attempts to modify the device software.',
                                  'Any other malfunction arising from abnormal use or failure to follow proper usage guidelines.'])],
    req_h='Service Request',
    req=['You can submit an A/S request by phone or email.',   # ※ 영어 원문 없음
         'When submitting an A/S request, please have your purchase details ready (such as the place of purchase, purchase date, and serial number). This will help us provide you with quicker and more accurate support. Thank you.'],
    mail_k='A/S Inquiries', tel_k='Call us', btn='Submit an A/S request', subject='A/S request',
    form_h='Please include in your email',   # ※ 새 문장
    form=['Product Name', 'Serial No.', 'Place of Purchase', 'Purchase Date', 'Description of Malfunction', 'Detailed problem description', 'Cause of Issue', 'Attachment (e.g., photos, videos, etc.)']),
)

RES = dict(
  ko=dict(chip='Resources', h='자료실', p='매뉴얼부터 보증서, 서비스 가이드까지 닷의 모든 자료를 확인하세요.', side='자료실', files='개'),
  en=dict(chip='Resources', h='Resources', p='Check out all of Dot’s resources, from manuals and warranty documents to service guides.', side='Resources', files=' files'),
)
X_MAN = [('User Manual', 'English', 'English'), ('Manual de usuario', 'Español (España)', 'Spanish-Spain'), ('Manual do Usuário', 'Português (Portugal)', 'Portuguese-Portugal'),
         ('Bedienungsanleitung', 'Deutsch', 'German'), ("Manuel de l'utilisateur", 'Français', 'French'), ('Manuale utente', 'Italiano', 'Italian'),
         ('Gebruikershandleiding', 'Nederlands', 'Dutch'), ('Användarmanual', 'Svenska', 'Swedish'), ('Instrukcja obsługi', 'Polski', 'Polish'),
         ('Руководство пользователя', 'Русский', 'Russian'), ('Упутство за употребу', 'Српски', 'Serbian'), ('Lámhleabhar Úsáideora', 'Gaeilge', 'Irish'),
         ('사용자 매뉴얼', '한국어', 'Korean'), ('ユーザーマニュアル', '日本語', 'Japanese'), ('用户手册', '简体中文', 'Chinese-Simplified'),
         ('使用者手冊', '繁體中文', 'Chinese-Traditional'), ('دليل المستخدم', 'العربية', 'Arabic'), ('Käyttöopas', 'Suomi', 'Finnish'),
         ('Manual de utilizare', 'Română', 'Romanian'), ('Felhasználói kézikönyv', 'Magyar', 'Hungarian'), ('Manual de usuario', 'Español (Latinoamérica)', 'Spanish-LatinAmerica')]
X_WAR = [('English', 'ENG'), ('한국어', 'KOR'), ('简体中文', 'CHN'), ('繁體中文', 'TWN'), ('Deutsch', 'DEU'), ('Français', 'FRA'), ('日本語', 'JPN'), ('Português', 'PRT'), ('Español', 'ESP')]
A_WAR = [('English', 'ENG'), ('한국어', 'KOR'), ('العربية', 'ARA'), ('Deutsch', 'DEU'), ('Français', 'FRA'), ('Indonesia', 'IDN'), ('日本語', 'JPN'), ('қазақ', 'KAZ'),
         ('ខ្មែរ', 'KHM'), ('Português', 'PRT'), ('русский', 'RUS'), ('Español', 'ESP'), ("o'zbek", 'UZB')]
# 묶음: (열쇠, 한국어 이름, 영어 이름, 날짜, [(언어 이름, 파일 경로, 형식)])
GROUPS = [
  ('xman', 'DotPad X 매뉴얼', 'DotPad X Manual', '2026-06-25', [(l, f'products/DPA320X-UserManual-{f}.docx', 'DOCX') for _, l, f in X_MAN]),
  ('xwar', 'DotPad X 보증서', 'DotPad X Warranty', '2026-04-24', [(l, f'DotpadXWarranty/Warranty_DPA320X_{c}.docx', 'DOCX') for l, c in X_WAR]),
  ('xifu', '사용 설명서', 'Instruction For Use', '2026-04-15', [('English', 'products/DPA320X-MDR_IFU_Eng.docx', 'DOCX')]),
  ('aman', 'DotPad A 매뉴얼', 'DotPad A Manual', '2026-01-22', [('English', 'products/DPA320A-UserManual-English.docx', 'DOCX'), ('한국어', 'products/DPA320A-UserManual-Korean.docx', 'DOCX')]),
  ('awar', 'DotPad A 보증서', 'DotPad A Warranty', '2024-12-20', [(l, f'DotpadAWarranty/Warranty_DPA320A_{c}.docx', 'DOCX') for l, c in A_WAR]),
  ('xad', 'DotPad X 홍보자료', 'DotPad X Advertisements', '2025-06-26', [('Flyer · English', 'Etc/DPA320X_flyer.zip', 'ZIP'), ('Ads · English', 'Etc/DPA320X_AD.zip', 'ZIP')]),
  ('co', '기업 소개서', 'Company Profile', '2024-11-06', [('한국어', 'Etc/Dot_inc_닷_기업소개서(한국어).pdf', 'PDF')]),
]
MORE = dict(ko=dict(h='더 알아보기', items=[('contact.html', '문의하기'), ('guides.html', '가이드와 자료'), ('partners.html#resellers', '제품 구매처'), ('developers.html', '개발자 허브')]),
            en=dict(h='Learn more', items=[('contact.html', 'Contact us'), ('guides.html', 'Guides and resources'), ('partners.html#resellers', 'Where to buy'), ('developers.html', 'Developer hub')]))
