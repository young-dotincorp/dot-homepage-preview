# work/reseller-content.py — 제품 구매처 연락처 · 구매 안내 (12/17)
# 출처: dotincorp.com/ko/customer/reseller · /en/customer/reseller («연락처 보기» 안의 메일 · 전화 · 누리집, 취급 품목, 구매 안내 4문항)
# 이름은 partners.html 카드에 쓰인 이름 그대로가 열쇠. 같은 유통사가 여러 나라를 맡으면 연락처도 같다.
# p: 취급 품목(X = Dot Pad X, N = Nemonic Dot — 카드에 묶인 나라 중 하나라도 맡으면 표시) · e: 메일 · t: 전화(옛 사이트 표기 그대로) · w: 누리집(https)

C = {
    'Royal Society': dict(p='XN', e=['info@rsb.org.au'], t=['+61 1300 944 306'], w='seedifferently.org.au'),
    'fluSoft GbR': dict(p='X', e=['info@flusoft.de'], t=['+49 351 404570'], w='flusoft.de/produkte/dotpad/'),
    'Topland for People of Determination': dict(p='XN', e=['Sales@topland.me'], t=[], w='toplandpod.me'),
    'Sensotec Belgium': dict(p='XN', e=['verkoop@sensotec.com'], t=['+31 33 494 37 87'], w='pro.sensotec.com'),
    'CNIB': dict(p='XN', e=['sales@cnib.ca'], t=['+1-800-563-2642'], w='cnibsmartlife.ca'),
    'Tiflo globus': dict(p='X', e=['info@tifloglobus.hr'], t=['+385 40 492 285'], w='tifloglobus.hr'),
    'VisionAid Technologies Ltd': dict(p='XN', e=['info@visionaid.co.uk'], t=['+44 1775 711977'], w='www.visionaid.co.uk'),
    'AVIRIS': dict(p='X', e=['info@aviris.fi'], t=['+358 9 3960 4700'], w='aviris.fi'),
    'Ceciaa': dict(p='X', e=['service.commercial@ceciaa.com'], t=['+33 (0)1 43 62 14 62'], w='ceciaa.com'),
    'AVH': dict(p='XN', e=['avh@avh.asso.fr'], t=['+33 01 44 49 27 27'], w='avh.asso.fr'),
    'Help Tech GmbH': dict(p='XN', e=['info@helptech.de'], t=['+49 (0) 7451 5546-0'], w='helptech.eu'),
    'ALKO-SOFT Nonprofit Bt': dict(p='X', e=['info@alkosoft.hu'], t=['+36(1) 8555 333'], w='alkosoft.hu'),
    'Vision Dept srl': dict(p='X', e=['info@visiondept.it'], t=['+39 0229534862'], w='visiondept.it'),
    'Nippon Telesoft': dict(p='X', e=[], t=[], w='nippontelesoft.com/english.html'),
    'Harpo Sp. z.o.o.': dict(p='XN', e=['iss-info@harpo.com.pl'], t=['+48 61 853 1425'], w='int.harpo.com.pl'),
    'Foresight Assistive Technology Inc': dict(p='X', e=['unayu81@gmail.com'], t=['+886-2-2370-8988'], w='shinemed.com.tw'),
    'Foresight Assistive Technology': dict(p='XN', e=['unayu81@gmail.com'], t=['+886-2-2370-8988'], w='shinemed.com.tw'),
    'Assistive Support SRL': dict(p='X', e=['office@eaccesibil.ro'], t=['+40 721 519 042'], w='eaccesibil.ro'),
    'KVANT': dict(p='X', e=['radoslav.mach@kvant.sk'], t=['+421 915 586 123'], w='kvant.com'),
    'Editmicro': dict(p='X', e=['info@editmicro.co.za', 'sales@editmicro.co.za'], t=['+27 086 111 3973'], w='editmicro.co.za'),
    'Insyn Scandinavia AB': dict(p='X', e=['info@insyn.se'], t=['+46 10 455 04 00'], w='insyn.se'),
    'Dot incorp.': dict(p='XN', e=['info@dotincorp.com'], t=['+82 2 864 1113'], w='dotincorp.com'),
    '파라다이스복지재단': dict(p='X', e=['kimwc1009@paradian.com'], t=['+82 70 8630 9678'], w='paradise.or.kr/front/site/main.asp'),
    '셀바스헬스케어': dict(p='X', e=[], t=['+82 42. 879. 3000'], w='himsintl.com/kr'),
    'Accesstech AG': dict(p='X', e=['info@accesstech.ch'], t=['+41 41 227 41 27'], w='accesstech.ch'),
    'Sensotec The Netherlands': dict(p='X', e=['verkoop@sensotec.com'], t=['+31 33 494 37 87'], w='pro.sensotec.com'),
    'A.T. Guys': dict(p='XN', e=['support@atguys.com'], t=['+1 (269) 216-4798'], w='atguys.com'),
    'Ability2Access': dict(p='X', e=['products@ability2access.com'], t=['+1 (540) 639-9732'], w='ability2access.com'),
    'Advanced Low Vision Technology': dict(p='X', e=['dennis@advancedlowvisiontechnology.com'], t=['+1 (765) 994-5639'], w='advancedlowvisiontechnology.com'),
    'Alpha Sensory': dict(p='X', e=['pete@alpha-sensory.com'], t=['+1 (716) 998-2594'], w='alpha-sensory.com/contact'),
    'Boundless Assistive Tech': dict(p='X', e=['Sales@BoundlessAT.com'], t=['+1 866 606 8551'], w='boundlessat.com'),
    'Christal Vision': dict(p='X', e=['sales@christal-vision.com'], t=[], w='christal-vision.com'),
    'Digital Apex': dict(p='X', e=['mark@mydigitalapex.com'], t=[], w='mydigitalapex.com'),
    'Dream Vision Group': dict(p='X', e=['info@dvg-llc.com'], t=['1 (512) 662-1629'], w='dvg-llc.com'),
    'Florida Vision Technologies': dict(p='X', e=['headquarters@floridareading.com'], t=['+1 (800) 981-5119'], w='floridareading.com'),
    'Leading Edge Vision': dict(p='X', e=['leadingedgevision@outlook.com'], t=['1 (877) 551.6658'], w='leadingedgevision.com'),
    'Louisiana Association for the Blind': dict(p='X', e=['bmason@lablind.com'], t=['318-698-2300'], w='lablind.com'),
    'LS&S': dict(p='XN', e=['LSSinfo@Lssproducts.com'], t=['+1 (800) 468-4789'], w='lssproducts.com'),
    'Magnifiers and More': dict(p='X', e=['info@magnifiersandmore.net'], t=['1 (440) 946-3363'], w='magnifiersandmore.net'),
    'Mountain View Low Vision': dict(p='X', e=['Cheryl.Saucier@lviamerica.com'], t=['1 (423) 763-7118'], w='mvlvs.com'),
    'Nanopac': dict(p='XN', e=['info@nanopac.com'], t=[], w='nanopac.com'),
    'Palmer Vision': dict(p='X', e=['info@palmervision.com'], t=['+1 (888) 645-9898'], w='palmervision.com'),
    'Selvas BLV': dict(p='XN', e=['sales@selvasblv.com'], t=['512-837-2000'], w='selvasblv.com'),
    'Sterling Adaptives, LLC': dict(p='X', e=['admin@sterlingadaptives.com'], t=['+1 (415) 878-2922'], w='sterlingadaptives.com'),
    'Sweetman Systems': dict(p='X', e=['sue@sweetmansystems.com'], t=[], w='sweetmansystems.com'),
    'US Computers Inc.': dict(p='X', e=['info@uscomputersinc.com'], t=['1 (800) 550-8783'], w='uscomputersinc.com'),
    'Woodlake Technologies': dict(p='X', e=['info@woodlaketechnologies.com'], t=['1 (800) 253-4391'], w='woodlaketechnologies.com'),
}

# 나라 번호 없는 미국 번호는 +1 로, 괄호 속 (0) · 국내 앞자리 0 은 국제 전화에서 뺀다
def tel(t):
    import re
    s = t.replace('(0)', '')
    d = re.sub(r'\D', '', s)
    if not s.strip().startswith('+'):
        return '+' + (d if d.startswith('1') and len(d) == 11 else '1' + d)
    for cc in ('33', '27'):
        if d.startswith(cc + '0'):
            d = cc + d[len(cc) + 1:]
    return '+' + d

# 아래 구매 안내 · 유통사 되기 — 옛 사이트 문장 그대로(한 · 영)
GUIDE = {
    'ko': dict(
        apply_k='신규 파트너', apply_h='유통사 등록 신청', apply_f=['회사명', '국가', '비즈니스 이메일'], apply_b='신청하기', apply_s='유통사 등록 신청 · Distributor application',
        upd_k='기존 닷 유통사', upd_h='유통사 정보 업데이트', upd_p='유통사 정보 변경은 이메일로 요청해 주세요.',
        faq_h='닷 유통사 구매 안내',
        faq=[('닷 패드는 어떻게 구매하나요?', '위 목록에서 거주 국가를 검색한 뒤 가까운 공식 유통사에 직접 문의해 주세요. 가격, 통화, 시연, 배송은 각 유통사에서 안내합니다.'),
             ('가격은 얼마인가요?', '가격은 유통사별로 지역, 통화, 교육·지원 포함 여부에 따라 다릅니다. 가까운 유통사에 견적을 문의하시거나 info@dotincorp.com로 문의해 주세요.'),
             ('유통사를 통해 구매하면 더 비싼가요?', '꼭 그렇지는 않습니다. 유통사 가격은 닷 가격에 마진을 더한 것이 아니라 현지 통화, 수입 관세, 부가세 등을 반영해 현지에서 정해집니다. 해당 비용이 이미 포함되어 있어 직접 수입하는 것보다 간편한 경우가 많습니다.'),
             ('거주 국가에 유통사가 없으면 어떻게 하나요?', 'info@dotincorp.com로 문의해 주시면 파트너를 연결해 드리거나 직접 지원해 드립니다. 닷은 해외 배송도 가능합니다.'),
             ('닷 유통사가 되려면 어떻게 하나요?', '위 신청 양식을 작성해 주세요. 파트너십 담당 팀이 영업일 기준 5일 이내에 안내드립니다.')]),
    'en': dict(
        apply_k='For new partners', apply_h='Apply to Become a Distributor', apply_f=['Company name', 'Country', 'Business email'], apply_b='Apply now', apply_s='Apply to Become a Distributor',
        upd_k='Already a Dot reseller', upd_h='Update Your Listing', upd_p='Email us to update your listing.',
        faq_h='Buying From a Dot Reseller',
        faq=[('How do I buy a Dot Pad?', 'Search the directory above for your country, then contact your nearest authorized reseller directly. They handle pricing, currency, demos, and shipping for your region.'),
             ('What does it cost?', "Pricing is set locally by each reseller and can vary by region, currency, and any bundled training or support. Contact your nearest reseller for a quote, or email info@dotincorp.com and we'll point you in the right direction."),
             ('Is buying through a reseller more expensive?', "Not necessarily. Reseller pricing isn't a markup added on top of Dot's price — it's set locally and reflects things like local currency, import duties, and taxes such as VAT. Buying through a reseller often works out simpler, since those local costs are already built into the price they quote you."),
             ('What do I do if no reseller is listed in my country?', "Email us at info@dotincorp.com and we'll connect you with a partner or support you directly — Dot ships internationally too."),
             ('How do I apply to become a Dot distributor?', 'Use the application form above. Our partnerships team typically responds within five business days with next steps.')]),
}
