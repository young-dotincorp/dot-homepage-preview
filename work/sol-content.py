# 공공·교육 기관(solutions.html) 새 구역 문장 — 12/17 다시 짜기(work/sol-rework.py)
# 영어는 지금 영어판 문장을 그대로 쓰고(제목 · 단계 · 숫자 설명), 나라별 글만 옛 영어 사이트를 줄임
# 출처: 옛 dotincorp.com /ko·en/sales/b2g (나라별 탭 다섯 · OUR APPROACH 네 단계). 나라별 글은 카드 균형에 맞춰 두 문장으로 줄임(※ 대표님 피드백으로 고침)

CASES = {
 'ko': dict(chip='Global projects', h='다섯 나라의 교실에서 시작된 변화', p='단순한 보급을 넘어, 교육 시스템을 바꾸는 혁신. 나라마다 다른 교실에서 닷이 함께 만든 변화를 소개합니다.', nav='나라별 사례',
  rows=[('kr', '한국', 'Korea', '교실에서 증명된 혁신, 대한민국 공교육의 변화', '인천혜광학교의 사례는 닷패드 도입이 기술을 넘어 교육의 평등을 실현하는 과정임을 보여줍니다. 시각장애 학생들이 동등한 출발선에서 미래를 설계하는 교실이 이곳에서 만들어지고 있습니다.', ['인천혜광학교', '공교육']),
        ('us', '미국', 'United States', '미국 공교육이 선택한 기준, 이제 세계의 표준으로', '닷의 기술과 Humanware, APH의 파트너십으로 탄생한 모나크 프로젝트가 시각장애 교육의 새로운 국제 표준을 제시합니다. 북미의 성공을 발판 삼아 아시아와 전 세계 공교육 현장으로 넓어지고 있습니다.', ['Monarch', 'Humanware · APH']),
        ('py', '파라과이', 'Paraguay', '라틴아메리카, 교육의 새로운 미래를 선언하다', '파라과이 정부와의 300대 공급 계약은 남미 23개국 의회 협의체 PARLATINO의 공식 파트너십으로 이어졌습니다. 이제 100만 불 규모의 프로젝트로 라틴아메리카의 교육 환경을 바꿉니다.', ['300대 공급', 'PARLATINO']),
        ('kh', '캄보디아', 'Cambodia', '기술을 넘어, 교육으로 캄보디아의 교실을 바꾸다', '캄보디아 교육부 차관과의 기증식은 교실 변화의 시작이었습니다. 조달청 · KOICA와 함께 만든 점자 기반 디지털 교육 모델이 현지 교사들의 손에서 학생들의 잠재력을 깨우고 있습니다.', ['조달청 · KOICA', '교사 연수']),
        ('uz', '우즈베키스탄', 'Uzbekistan', '기술을 넘어, 교사와 함께 완성되는 교육 혁신', 'KOICA 혁신제품사업 파트너로 사마르칸트 특수학교에 닷패드를 도입했습니다. 교사가 직접 디지털 촉각 자료를 만들도록 역량을 높여, 교육 효과와 교사 만족도를 함께 입증했습니다.', ['KOICA', '사마르칸트 특수학교'])]),
 'en': dict(chip='Global projects', h='Change that began in classrooms in five countries', p='Beyond supplying devices, innovation that changes education systems. Here is what Dot built with classrooms in each country.', nav='Projects by country',
  rows=[('kr', 'Korea', 'Korea', 'Innovation proven in classrooms: Korea’s public education', 'Incheon Hyekwang School shows that bringing in Dot Pad is not just a technology upgrade but a way to realize educational equality. Here, students who are blind design their futures from an equal starting line.', ['Incheon Hyekwang School', 'Public education']),
        ('us', 'United States', 'United States', 'The standard chosen by US public education, now a global standard', 'Born from Dot’s technology and partnerships with Humanware and APH, the Monarch Project sets a new global standard for education for the visually impaired. Building on North America, it is expanding across Asia and beyond.', ['Monarch', 'Humanware · APH']),
        ('py', 'Paraguay', 'Paraguay', 'Latin America declares a new future for education', 'A 300-unit supply contract with the Paraguayan government led to an official partnership with PARLATINO, the parliamentary alliance of 23 Latin American countries. A million-dollar project now aims to transform education across the region.', ['300 units', 'PARLATINO']),
        ('kh', 'Cambodia', 'Cambodia', 'Beyond technology: transforming classrooms in Cambodia', 'A donation ceremony with Cambodia’s Vice Minister of Education marked the start of change. The braille-based digital education model built with the Public Procurement Service of Korea and KOICA now helps local teachers unlock students’ potential.', ['PPS · KOICA', 'Teacher training']),
        ('uz', 'Uzbekistan', 'Uzbekistan', 'Beyond technology: innovation empowered by teachers', 'As a KOICA Innovative Product Program partner, Dot brought Dot Pad to the Samarkand School for the Visually Impaired. Teachers learned to create their own digital tactile materials, and both learning outcomes and teacher satisfaction were proven.', ['KOICA', 'Samarkand School'])]),
}
# 나라별 그림 — 같은 쪽에서 사진 되풀이 없음(옛 사진 띠는 이 구역으로 합침). 미국은 모나크 관계도(기존 flowmap)
PHOTO = {'kr': ('assets/sol-f1.webp', 1120, 1200), 'py': ('assets/sol-f2.webp', 840, 960), 'kh': ('assets/sol-f3.webp', 1280, 840), 'uz': ('assets/sol-f6.webp', 800, 920)}
ALT = {'ko': {'kr': '닷 패드 핀 화면을 손끝으로 읽으며 웃는 학생', 'py': '정부 관계자들이 지켜보는 가운데 닷 패드를 읽는 학생', 'kh': '교실에서 학생들이 각자 닷 패드로 수업을 듣는 모습', 'uz': '교실에서 닷 패드를 함께 살펴보는 사람들'},
       'en': {'kr': 'A student smiling while reading the Dot Pad pin display by touch', 'py': 'A student reading Dot Pad as government officials look on', 'kh': 'Students in a classroom each following a lesson on their own Dot Pad', 'uz': 'People in a classroom exploring a Dot Pad together'}}

APPROACH = {
 'ko': dict(chip='Our approach', h='각국 교육 환경에 맞춘 맞춤형 촉각 교육 컨설팅', p='우리는 기술을 넘어, 스스로 성장하고 발전하는 지속 가능한 촉각 교육 생태계를 구축합니다.',
  steps=[('사전 진단', '각국의 특수교육 정책, 예산 구조, 디지털 격차, 기기 도입 현황과 교사 역량을 종합적으로 분석합니다. 공공기관 및 교육기관과 협력하여, 촉각 디바이스 도입의 필요성과 실행 가능성을 진단합니다.', ['정책 · 예산', '디지털 격차', '교사 역량']),
         ('현지화 전략 수립', '각국의 교육 커리큘럼과 고유한 문화적 특성까지 존중하며, 현지에 최적화된 솔루션을 함께 설계합니다.', ['현지 커리큘럼', '문화 맞춤', '점자 체계']),
         ('연수 및 실행', '시각장애 교육 현장의 교사와 실무자 대상 연수를 통해 촉각 디바이스의 실제 활용법과 교수 설계 역량을 강화합니다. 닷의 하드웨어와 소프트웨어가 수업 현장에 자연스럽게 연결되도록 현장 밀착형 지원을 제공합니다.', ['교사 연수', '수업 설계', '현장 지원']),
         ('성과 관리 및 제도화', '교육 효과를 모니터링하고 데이터를 기반으로 정책 반영, 예산 편성, 제도화 전략을 수립합니다. 정부 및 교육부와 연계한 확산 모델을 통해 지속 가능한 촉각 교육 체계를 구축합니다.', ['성과 데이터', '정책 반영', '확산 모델'])]),
 'en': dict(chip='Our approach', h='Tactile education consulting tailored to each country', p='Beyond technology, we build a sustainable tactile education ecosystem that grows on its own.',
  steps=[('Needs assessment', 'We analyze each country’s special education policy, budget structure, digital divide, device adoption and teacher capacity. Working with public and education institutions, we assess the need for tactile devices and how feasible adoption is.', ['Policy · Budget', 'Digital divide', 'Teacher capacity']),
         ('Localization strategy', 'We design solutions optimized for each country together, respecting its curriculum and cultural character.', ['Local curriculum', 'Cultural fit', 'Braille system']),
         ('Training and rollout', 'Training for teachers and practitioners in visual impairment education builds practical skills with tactile devices and instructional design. Hands-on support on site helps Dot hardware and software fit naturally into lessons.', ['Teacher training', 'Lesson design', 'On-site support']),
         ('Outcome tracking and policy', 'We monitor learning outcomes and use the data to shape policy, budgets and institutional strategy. A scale-up model linked with governments and education ministries builds a sustainable tactile education system.', ['Outcome data', 'Policy', 'Scale-up model'])]),
}
STEPIMG = ['sol-step1', 'sol-step2', 'sol-step3', 'sol-step4']

STATS = {
 'ko': dict(h='시각장애인을 위한 교육, 기술로 설계합니다.', p='모두가 동등하게 배우는 교실을 위해, 기술이 교육의 문턱을 낮춥니다.',
  items=[('5', '개국', '한국 · 미국 · 파라과이 · 캄보디아 · 우즈베키스탄의 교육 현장'), ('300', '대', '파라과이 정부 공급 계약'), ('23', '개국', 'PARLATINO 공식 파트너십'), ('2,400', '핀', '모두를 위한 촉각 · 점자 교육')]),
 'en': dict(h='Education for blind learners, designed with technology.', p='Technology lowers the barriers to learning, for classrooms where everyone learns equally.',
  items=[('5', 'countries', 'Classrooms in Korea · the US · Paraguay · Cambodia · Uzbekistan'), ('300', 'units', 'Supply contract with the government of Paraguay'), ('23', 'countries', 'Official partnership with PARLATINO'), ('2,400', 'pins', 'Tactile and braille education for all')]),
}

# 미국 = 모나크 관계도(12/17 대표님: 의미가 처음 내용보다 약함 → 함께 만든 곳 → 모나크 → 넓어지는 곳 순서로 그려지는 그림)
MONARCH = {
 'ko': dict(aria='Dot · Humanware · APH 파트너십에서 모나크 프로젝트로, 북미에서 아시아 · 전 세계 공교육으로 확장', top='함께 만든 곳', bot='넓어지는 곳', core='국제 표준', partners=['Dot', 'Humanware', 'APH'], dests=['북미', '아시아', '전 세계']),
 'en': dict(aria='From the Dot · Humanware · APH partnership to the Monarch project, expanding from North America to public education in Asia and worldwide', top='Built together', bot='Expanding to', core='Global standard', partners=['Dot', 'Humanware', 'APH'], dests=['North America', 'Asia', 'Worldwide']),
}
