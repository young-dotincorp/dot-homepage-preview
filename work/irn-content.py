# IR 공고 상세(ir-notice-N.html) 내용 — 옛 dotincorp.com/ko·en/ir/N 원문 그대로(12/16 실제 화면에서 옮김).
#   번호 N 은 한국어 원문 주소 번호. 영어 원문 주소는 EN_ID 에(옛 사이트가 영어를 다른 번호로 올림).
#   글은 원문 그대로 두고, 띄어쓰기 · 문장 부호만 고침(예: «상법 418조에 제4항에» 는 원문대로 둠 — 법적 공고라 문장을 고치지 않는다).
#   블록: ('p', 글) · ('mark', 글) 가운데 «아 래» · ('ol', [(이름, 값 또는 [하위 줄])]) · ('choice', 머리 2, [(항목, 선택?)]) · ('sign', [줄])
CAT = {'capital': ('유상증자', 'Capital increase'), 'meeting': ('주주총회', 'Shareholders’ meeting'), 'share': ('주식 안내', 'Share information')}
EN_ID = {19: 21, 15: 16, 9: 9, 8: 8, 7: 7}
ORDER = [19, 15, 9, 8, 7]          # 최신 → 옛 (IR 목록과 같은 차례)

N = {}

N[19] = dict(date='2026-09-11', cat='capital', pin=True, ko=dict(
  title='제3자 배정 유상증자 결정 공고',
  body=[
    ('p', '주주 및 이해관계자 여러분께 알려드립니다.'),
    ('p', '당사는 상법 418조에 제4항에 따라, 2026년 9월 11일 개최된 이사회에서 제3자 배정 방식의 유상증자를 결의하였기에 아래와 같이 공고합니다.'),
    ('mark', '아 래'),
    ('ol', [
      ('신주의 종류와 수', '보통주 105,657주'),
      ('신주의 발행방법', '제3자 배정 방식'),
      ('1주당 액면가액', '금 100원'),
      ('1주당 발행가액', '금 14,197원'),
      ('발행총액', '금 1,500,012,429원'),
      ('납입기일', '2026년 10월 06일'),
      ('주금납입 금융기관', '하나은행 강남구청역 지점'),
      ('신주 배정 대상자', '케이디비티피엘케이오픈이노베이션5호 신기술사업투자조합'),
      ('신주 인수방법', '정관 제10조(신주인수권) 및 관계 법령에 의거하여 이사회 결의로 주주 외에 자에게 신주를 배정함'),
      ('기타', '본 유상증자와 관련된 발행 주식수, 발행가액, 발행금액, 납입기일 등 제반 사항은 관계 법령, 투자 조건 및 이사회 결의에 따라 변경될 수 있습니다.'),
    ]),
    ('sign', ['2026년 9월 11일', '본 유상증자와 관련하여 문의사항이 있는 경우 당사 IR팀으로 문의주시기 바랍니다.', '주식회사 닷 (직인 생략)']),
  ]), en=dict(
  title='Notice of Resolution on Third-Party Allotment Paid-in Capital Increase',
  body=[
    ('p', 'Dear Shareholders and Stakeholders,'),
    ('p', 'We hereby announce that, in accordance with Article 418, Paragraph 4 of the Commercial Act, the Board of Directors resolved on September 11, 2026, to conduct a paid-in capital increase through a third-party allotment, as detailed below.'),
    ('mark', 'Details'),
    ('ol', [
      ('Type and Number of New Shares', '105,657 Common Shares'),
      ('Method of Issuance', 'Third-Party Allotment'),
      ('Par Value per Share', 'KRW 100'),
      ('Issue Price per Share', 'KRW 14,197'),
      ('Total Amount Raised', 'KRW 1,500,012,429'),
      ('Payment Date', 'October 6th, 2026'),
      ('Depository Institution for Payment', 'Hana Bank, Gangnam-gu Office Station Branch'),
      ('Allottee (Recipient)', 'KDB TPLK Open Innovation No. 5 New Technology Business Investment Association'),
      ('Method of Share Subscription', 'Allocated to a non-shareholder third party by resolution of the Board of Directors pursuant to Article 10 (Preemptive Rights) of the Articles of Incorporation and relevant laws and regulations.'),
      ('Other Matters', 'Details regarding this paid-in capital increase, including the number of shares, issue price, total amount, and payment date, are subject to change based on relevant laws, investment terms, and resolutions of the Board of Directors.'),
    ]),
    ('sign', ['September 11, 2026', 'For any inquiries regarding this paid-in capital increase, please contact our IR team.', 'Dot Inc. (Official Seal Omitted)']),
  ]))

N[15] = dict(date='2026-05-28', cat='capital', ko=dict(
  title='제3자 배정 유상증자 결정 공고',
  body=[
    ('p', '주주 및 이해관계자 여러분께 알려드립니다.'),
    ('p', '당사는 2026년 5월 29일 개최된 이사회에서 제3자 배정 방식의 유상증자를 결의하였기에 아래와 같이 공고합니다.'),
    ('mark', '아 래'),
    ('ol', [
      ('신주의 종류와 수', '보통주 35,218주'),
      ('신주의 발행방법', '제3자 배정 방식'),
      ('1주당 액면가액', '금 100원'),
      ('1주당 발행가액', '금 14,197원'),
      ('발행총액', '499,989,946원'),
      ('납입기일', '2026년 6월 15일'),
      ('주금납입 금융기관', '하나은행 강남구청역 지점'),
      ('신주 배정 대상자 및 배정 내역', ['신주배정대상자: 기술보증기금', '주식 종류: 보통주', '배정주식 수(주): 35,218주', '발행가액(원): 14,197원', '배정금액(원): 499,989,946원']),
      ('신주 인수방법', '정관 제10조(신주인수권) 및 관계 법령에 의거하여 이사회 결의로 주주 외에 자에게 신주를 배정함'),
      ('기타', '투자자가 납입기일까지 인수 및 인수금액 전액을 납입하지 않을 경우, 해당 주식은 대표이사의 결정에 따라 실권 처리되며 실권주에 대해서는 재모집하지 않습니다.'),
    ]),
    ('sign', ['2026년 5월 29일', '본 유상증자와 관련하여 문의사항이 있는 경우 당사 IR팀으로 문의주시기 바랍니다.', '주식회사 닷 (직인 생략)']),
  ]), en=dict(
  title='Announcement of Resolution on a Paid-In Capital Increase by Third-Party Allotment',
  body=[
    ('p', 'To our shareholders and stakeholders,'),
    ('p', 'At a meeting of the Board of Directors held on May 29, 2026, the Company resolved to carry out a paid-in capital increase by way of third-party allotment. The details are announced as follows.'),
    ('mark', 'Details'),
    ('ol', [
      ('Class and number of new shares', '35,218 shares of common stock'),
      ('Method of issuance', 'Third-party allotment'),
      ('Par value per share', 'KRW 100'),
      ('Issue price per share', 'KRW 14,197'),
      ('Total issue amount', 'KRW 499,989,946'),
      ('Payment date', 'June 15, 2026'),
      ('Receiving financial institution for share payment', 'Hana Bank, Gangnam-gu Office Station Branch'),
      ('Allottee(s) of the new shares and allocation details', ['Allottee: Korea Technology Finance Corporation (KIBO)', 'Share class: Common stock', 'Shares allotted: 35,218', 'Issue price (KRW): 14,197', 'Allotment amount (KRW): 499,989,946']),
      ('Method of subscription for the new shares', 'Pursuant to Article 10 (Preemptive Rights) of the Articles of Incorporation and relevant laws and regulations, the new shares are allotted by resolution of the Board of Directors to a party other than the existing shareholders.'),
      ('Other', 'If the investor fails to subscribe for the shares and pay the full subscription amount by the payment date, the relevant shares shall be treated as forfeited at the discretion of the Representative Director, and such forfeited shares will not be re-offered.'),
    ]),
    ('sign', ['May 29, 2026', 'For any inquiries regarding this paid-in capital increase, please contact the Company’s IR team.', 'Dot Inc. (Corporate seal omitted)']),
  ]))

N[9] = dict(date='2025-05-15', cat='meeting', ko=dict(
  title='임시주주총회 소집계획 통보',
  body=[
    ('p', '주주님 여러분의 행복과 평안하심을 기원합니다.'),
    ('p', '상법 제363조 및 당사 정관 제22조 및 제24조 규정에 의거, 임시주주총회를 아래와 같이 개최코자 하오니 참석하여 주시기 바랍니다.'),
    ('mark', '아 래'),
    ('ol', [
      ('일시', '2025년 06월 30일(월요일) 오전 11시 00분'),
      ('장소', '서울시 금천구 가산디지털로 146 403호 (주)닷 대회의실'),
      ('주주총회 문의처', '전화번호 02) 6335 – 0075 재무팀 성시현 대리'),
      ('기준일', '2025년 05월 30일'),
      ('명의개서정지기간', '2025년 05월 30일 ~ 2025년 06월 30일'),
      ('부의안건', ['제1호 의안: 이사 보수 한도 사후 추인의 건', '제2호 의안: 주식매수선택권 계약서 일부 변경의 건', '제3호 의안: 주식매수선택권 부여의 건']),
      ('소집통지방법', ('choice', ('통지방법', '선택'), [('전체 주주에 대해 하나은행에서 우편 통지', True), ('전체 주주에 대해 당사에서 직접 통지', False)])),
      ('주식매수청구권(합병, 교환, 영업양수도 등)에 관한 사항', '해당 없음'),
    ]),
    ('sign', ['2025년 5월 15일', '주식회사 닷', '대표이사 김주윤 · 성기광 (직인 생략)']),
  ]), en=dict(
  title='Notice of Convocation of Extraordinary General Meeting of Shareholders',
  body=[
    ('p', 'We sincerely wish for the happiness and well-being of all our shareholders.'),
    ('p', 'In accordance with Article 363 of the Korean Commercial Act and Articles 22 and 24 of the Articles of Incorporation of the Company, we hereby notify you of the convening of an Extraordinary General Meeting of Shareholders as follows, and kindly request your attendance.'),
    ('mark', 'Details'),
    ('ol', [
      ('Date and Time', 'June 30, 2025 (Monday), 11:00 AM (KST)'),
      ('Location', 'Main Conference Room, Dot Inc., #403, 146, Gasan Digital-ro, Geumcheon-gu, Seoul, Republic of Korea'),
      ('Shareholders’ Meeting Contact', 'Finance Team – Kevin Sung (Deputy Manager), Tel: +82-2-6335-0075'),
      ('Record Date', 'May 30, 2025'),
      ('Share Transfer Suspension Period', 'May 30, 2025 – June 30, 2025'),
      ('Agenda Items', ['Agenda Item 1: Ex post facto ratification of the director compensation ceiling', 'Agenda Item 2: Partial amendment to the stock option agreement', 'Agenda Item 3: Granting of stock options']),
      ('Method of Notice of Convocation', ('choice', ('Method of Notice of Convocation', 'Option'), [('Notification by mail through Hana Bank to all shareholders', True), ('Direct notification by the Company to all shareholders', False)])),
      ('Matters Related to Appraisal Rights (in the event of merger, share exchange, business transfer, etc.)', 'Not applicable'),
    ]),
    ('sign', ['May 15, 2025', 'Dot Inc.', 'Co-CEOs: Eric Ju Yoon Kim, Ki Sung Ki Kwang (Seal omitted)']),
  ]))

N[8] = dict(date='2025-03-25', cat='share', ko=dict(
  title='전자증권 전환 대상 주권 권리자(주주) 보호 및 조치사항 안내',
  body=[
    ('p', '2019.09.16 「주식·사채 등의 전자등록에 관한 법률(이하 “전자증권법”)」이 시행됨에 따라 당사의 전자증권 전환 대상 주권 권리자를 보호하기 위하여 전자증권법 제27조 1항에 근거하여 아래의 사항을 통지합니다.'),
    ('ol', [
      (None, '전자등록일(2025년 4월 30일)부터 주주(권리자)가 소유중인 실물증권(전환 대상 주권)은 효력을 잃게 됩니다.'),
      (None, '따라서, 주주(권리자)는 당사의 전자등록일 5영업일 전까지 소유중인 실물증권을 제출하고, 증권회사 계좌로 입고 신청하시기 바랍니다.'),
    ]),
    ('note', ('참고', '당사(발행인)는 전자등록일(2025년 4월 30일)의 직전영업일에 주주명부에 기재된 권리자를 기준으로 전자등록이 되도록 전자등록기관(한국예탁결제원)에 요청할 예정입니다.')),
  ]), en=dict(
  title='Guidance on Protection and Measures for Shareholders (Rights Holders) of Eligible Securities for Conversion to Electronic Securities',
  body=[
    ('p', 'With the enforcement of the 「Act on Electronic Registration of Stocks, Bonds, etc.」 (hereinafter referred to as the ‘Electronic Securities Act’) on September 16, 2019, and in order to protect the rights holders (shareholders) of our company’s eligible securities for conversion to electronic securities, we hereby notify the following matters in accordance with Article 27 (1) of the Electronic Securities Act.'),
    ('ol', [
      (None, 'From the Electronic Registration Date (April 30, 2025), physical securities (eligible securities for conversion) held by shareholders (rights holders) will lose their validity.'),
      (None, 'Therefore, shareholders (rights holders) are requested to submit their physical securities and apply for deposit into a securities account no later than 5 business days prior to the company’s electronic registration date.'),
    ]),
    ('note', ('Reference', 'Our company (the issuer) plans to request the electronic registration agency (Korea Securities Depository) to electronically register the rights holders based on the shareholder register as of the business day immediately preceding the electronic registration date (April 30, 2025).')),
  ]))

N[7] = dict(date='2025-03-17', cat='meeting', ko=dict(
  title='제10기 정기주주총회 소집통지서',
  body=[
    ('p', '주주님 여러분의 행복과 평안하심을 기원합니다.'),
    ('p', '상법 제363조 및 당사 정관 제22조 및 제24조 규정에 의거, 제10기 정기주주총회를 아래와 같이 개최코자 하오니 참석하여 주시기 바랍니다.'),
    ('mark', '아 래'),
    ('ol', [
      ('일시', '2025년 3월 31일 오전 11시'),
      ('장소', '회사 본점 대회의실 (서울 금천구 가산디지털1로 146, 대륭테크노타운22차 403호)'),
      ('회의목적사항', ['가. 보고사항: 사업보고', '나. 부의안건', '제1호 의안: 제10기 재무제표 승인의 건', '제2호 의안: 이사 보수 한도 승인의 건', '제3호 의안: 감사 보수 한도 승인의 건', '제4호 의안: 이사 중임의 건', '제5호 의안: 정관변경 승인의 건', '제6호 의안: 규정 개정의 건']),
      ('주주총회 참석시 준비물', ['직접행사: 주총 참석장, 신분증', '대리행사: 주총 위임장(주주인감날인필), 대리인의 신분증, 주주인감증명서']),
    ]),
    ('sign', ['2025년 3월 17일', '주식회사 닷', '대표이사 김주윤 · 성기광 (직인 생략)']),
  ]), en=dict(
  title='Notice of Convocation for the 10th Regular General Meeting of Shareholders',
  body=[
    ('p', 'Dear Shareholders, we sincerely wish you happiness and well-being.'),
    ('p', 'In accordance with Article 363 of the Commercial Act and Articles 22 and 24 of our company’s Articles of Incorporation, we hereby notify you that the 10th Regular General Meeting of Shareholders will be held as follows. We kindly request your attendance.'),
    ('mark', 'Details'),
    ('ol', [
      ('Date and Time', 'March 31, 2025, at 11:00 AM'),
      ('Venue', 'Main Conference Room at the Company Headquarters (403, Daerung Techno Town 22nd, 146, Gasan Digital 1-ro, Geumcheon-gu, Seoul, Korea)'),
      ('Agenda Items', ['A. Report Items: Business Report', 'B. Proposed Agenda Items', 'Proposal No. 1: Approval of the 10th Financial Statements', 'Proposal No. 2: Approval of the Limit on Directors’ Remuneration', 'Proposal No. 3: Approval of the Limit on Auditors’ Remuneration', 'Proposal No. 4: Reappointment of Directors', 'Proposal No. 5: Approval of Amendments to the Articles of Incorporation', 'Proposal No. 6: Revision of Regulations']),
      ('Documents Required for Attendance', ['In-Person Attendance: Meeting attendance card, ID', 'Proxy Attendance: Proxy form (with shareholder seal impression), proxy’s ID, shareholder seal certificate']),
    ]),
    ('sign', ['March 17, 2025', 'Dot Inc.', 'CEO and Cofounders: Kim Ju Yoon, Sung Ki-Kwang (Seal omitted)']),
  ]))

# 화면 글(새 문구 — 대표님 확인 필요): 목록 · 이전/다음 · 게시일 · 분류 · 원문
UI = dict(
  ko=dict(crumb='위치', ir='IR', notice='공고', list='공고 목록', date='게시일', cat='분류', prev='이전 공고', next='다음 공고',
          other='다른 공고', pin='공지', title='{t} · IR · Dot Inc. (시안)', note='법적 공고 원문을 그대로 옮겼습니다.'),
  en=dict(crumb='Breadcrumb', ir='IR', notice='Notices', list='All notices', date='Posted', cat='Category', prev='Previous notice', next='Next notice',
          other='More notices', pin='Notice', title='{t} · IR · Dot Inc. (draft)', note='This is the original text of the legal notice.'),
)
