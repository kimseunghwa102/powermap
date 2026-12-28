W='https://en.wikipedia.org/wiki/'
META=dict(cc='za',pre='za',name='남아공',iso3='ZAF',en='SOUTH AFRICA',en_short='남아공',lat=-25.75,lon=28.19,capital='프리토리아',market='JSE',defmk='JSE',
 asof='2026-12-26',asofk='2026년 12월 26일',stkasof='2025~2026 공시',cmc='https://stockanalysis.com/list/largest-companies-in-south-africa/',srcname='StockAnalysis',
 title='남아공 경제는 어떤 가문과 국가가 쥐고 있을까',total_n=203,total_cap=482,
 doc='남아공 기업: StockAnalysis 기준 남아공 본사 상장사 시가총액 상위 97곳(약 3.5억 달러 이상)과 2025년 본사를 옮긴 앵글로골드 아샨티, 비상장 주요 회사. mcapE=억 달러, 2026.12.26 시세.',
 gdoc='남아공 기업집단. 정부 지정 명단이 없어 지배 가문(루퍼트·오펜하이머·모체페 등), 국가(국영기업·공공투자공사), 외국 모회사 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H,R='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약','건설·기계'
KO={'ANG.JO':('앵글로골드 아샨티',E),'GFI.JO':('골드필즈',E),'NPN.JO':('내스퍼스',I),'CPI.JO':('캐피텍 은행',F),'FSR.JO':('퍼스트랜드',F),'SBK.JO':('스탠더드은행',F),'MTN.JO':('MTN 그룹',TEL),
'VOD.JO':('보다콤',TEL),'DSY.JO':('디스커버리',F),'SHP.JO':('쇼프라이트',C),'SLM.JO':('산람',F),'IMP.JO':('임팔라 플래티넘',E),'BID.JO':('비드코프',C),'HAR.JO':('하모니 골드',E),'OUT.JO':('아웃슈어런스',F),
'NED.JO':('네드뱅크',F),'SOL.JO':('사솔',E),'REM.JO':('렘그로',X),'SSW.JO':('시바니에-스틸워터',E),'BVT.JO':('비드베스트',X),'APN.JO':('아스펜 제약',H),'PPH.JO':('펩코르',C),'OMU.JO':('올드뮤추얼',F),
'GRT.JO':('그로스포인트',R),'SNT.JO':('산탐',F),'CLS.JO':('클릭스',C),'MTM.JO':('모멘텀 메트로폴리탄',F),'EXX.JO':('엑사로',E),'TBS.JO':('타이거 브랜즈',C),'MRP.JO':('미스터프라이스',C),'RDF.JO':('리디파인',R),
'TKG.JO':('텔콤',TEL),'N91.L':('나인티원',F),'DRD.JO':('DRD골드',E),'FFB.JO':('포트리스 리츠',R),'ARI.JO':('아프리칸 레인보우 미네랄스',E),'AVI.JO':('AVI',C),'DCP.JO':('디스켐',C),'PIK.JO':('픽앤페이',C)}
UNLISTED=[('za_eskom','Eskom','에스콤(전력)','전력·전선','국가 100% 전력 회사','state'),('za_transnet','Transnet','트랜스넷(철도·항만)','운송·물류','국가 100% 운송 회사','state'),
('za_pic','Public Investment Corporation','공공투자공사(PIC)','금융','공무원 연금을 운용하는 국영 투자사. 상장사 다수의 대주주','state'),
('za_oppgen','Oppenheimer Generations','오펜하이머 제너레이션스','지주·종합','오펜하이머 가문 투자회사. 2012년 드비어스 지분을 앵글로아메리칸에 매각','oppenheimer'),
('za_arc','African Rainbow Capital','아프리칸 레인보우 캐피털','금융','패트리스 모체페의 투자회사','motsepe'),('za_rupertbel','Rupert Beleggings','루퍼트 벨레깅스','지주·종합','루퍼트 가문 지주회사. 렘그로 의결권 지배','rupert')]
GROUPS=[('rupert','루퍼트 가문','요한 루퍼트','지주·종합',False,['REM.JO','za_rupertbel']),
('naspers','내스퍼스(쿠스 베커)','내스퍼스','인터넷·IT·게임',False,['NPN.JO']),
('state','국가(국영기업·PIC)','남아공 정부','금융',True,['TKG.JO','za_eskom','za_transnet','za_pic']),
('vodafone','보다폰(영국)','보다폰','통신',True,['VOD.JO']),('sanlam','산람 그룹','산람','금융',False,['SLM.JO','SNT.JO']),
('motsepe','모체페 가문','패트리스 모체페','에너지·화학·소재',False,['ARI.JO','za_arc']),('wiese','비세 가문','크리스토 비세','소비재·식품',False,['SHP.JO']),
('oppenheimer','오펜하이머 가문','니키 오펜하이머','지주·종합',False,['za_oppgen']),('icbc','ICBC(중국)','중국공상은행','금융',True,['SBK.JO']),('ackerman','애커먼 가문','애커먼 가문','소비재·식품',False,['PIK.JO'])]
ENT=[('ramaphosa','라마포사 집안','정관계','시릴 라마포사(대통령 2018~, 아프리카민족회의 대표). 정계 복귀 전 MTN 회장·샨두카 그룹 창업'),
('govt','대통령·내각','당·국가','남아공 대통령과 장관'),('anc','아프리카민족회의(ANC)','당·국가','1994년부터 집권. 2024년 총선 뒤 연립정부'),('da','민주동맹(DA)','당·국가','제1야당. 2024년부터 연립정부 참여')]
SRC={'w_ramaphosa':('위키백과, 시릴 라마포사',W+'Cyril_Ramaphosa'),'w_motsepe':('위키백과, 패트리스 모체페',W+'Patrice_Motsepe'),'w_rupert':('위키백과, 요한 루퍼트',W+'Johann_Rupert'),
'w_naspers':('위키백과, 내스퍼스',W+'Naspers'),'w_firstrand':('위키백과, 퍼스트랜드',W+'FirstRand'),'w_opp':('위키백과, 오펜하이머 가문',W+'Oppenheimer_family'),'w_wiese':('위키백과, 크리스토 비세',W+'Christo_Wiese'),
'w_pic':('위키백과, 공공투자공사',W+'Public_Investment_Corporation'),'w_vodacom':('위키백과, 보다콤',W+'Vodacom'),'w_sbk':('위키백과, 스탠더드은행',W+'Standard_Bank'),'w_capitec':('위키백과, 캐피텍 은행',W+'Capitec_Bank'),
'w_pnp':('위키백과, 픽앤페이',W+'Pick_n_Pay_Stores'),'w_telkom':('위키백과, 텔콤',W+'Telkom_(South_Africa)')}
REL=[('pt01','party','ramaphosa','시릴 라마포사','govt','','w_ramaphosa','대통령(2018~)',None),('pt02','party','ramaphosa','시릴 라마포사','anc','','w_ramaphosa','아프리카민족회의 대표(2017~)',None),
('m01','marriage','ramaphosa','시릴 라마포사','motsepe','촐로포 모체페','w_ramaphosa','1996년 결혼. 촐로포는 패트리스 모체페의 누나',None),
('f01','family','motsepe','패트리스 모체페','motsepe','촐로포 모체페','w_motsepe','남매',None),
('f02','family','rupert','안톤 루퍼트','rupert','요한 루퍼트','w_rupert','부자. 안톤 루퍼트가 렘브란트 그룹 창업',None),
('f03','family','oppenheimer','해리 오펜하이머','oppenheimer','니키 오펜하이머','w_opp','부자. 앵글로아메리칸·드비어스를 3대째 경영',None),
('f04','family','ackerman','레이먼드 애커먼','ackerman','개러스 애커먼','w_pnp','부자. 레이먼드가 픽앤페이 창업',None),
('o01','org','state','','govt','','w_pic','PIC는 정부 공무원연금을 운용하는 국영 투자사',None)]
PROF={'ramaphosa:시릴 라마포사':('대통령(2018~), 전 MTN 회장',[],'w_ramaphosa'),'motsepe:패트리스 모체페':('ARM 회장, 아프리칸 레인보우 캐피털 창업',['ARM(약 40%)'],'w_motsepe'),
'rupert:요한 루퍼트':('렘그로·리치몬트 회장',['렘그로(의결권 지배)'],'w_rupert'),'oppenheimer:니키 오펜하이머':('오펜하이머 제너레이션스',[],'w_opp'),'wiese:크리스토 비세':('쇼프라이트 전 회장',['쇼프라이트'],'w_wiese')}
OWN=[('루퍼트 가문','rupert',None,None,'렘그로(의결권 지배), 스위스 리치몬트'),('패트리스 모체페','motsepe',None,None,'ARM 약 40%'),('오펜하이머 가문','oppenheimer',None,None,'비상장 투자회사'),
('크리스토 비세','wiese',None,None,'쇼프라이트 대주주'),('애커먼 가문','ackerman',None,None,'픽앤페이')]
HOLD={'h_vodafone':('보다폰(영국)','holdco','vodafone'),'h_icbc':('ICBC(중국)','holdco','icbc'),'h_pic':('공공투자공사(PIC)','public','state'),'h_govt':('남아공 정부','public','state'),
'h_ubuntu':('우분투-보토(모체페)','holdco','motsepe'),'h_prosus':('프로서스','holdco','naspers'),'h_naspersb':('내스퍼스 베페르크(N주)','holdco','naspers')}
STK=[('h_vodafone','VOD.JO',65),('h_icbc','SBK.JO',20),('h_govt','TKG.JO',40),('h_pic','TKG.JO',15),('h_pic','MTN.JO',13),('h_pic','SOL.JO',15),('SLM.JO','SNT.JO',62),
('h_ubuntu','SLM.JO',14),('za_arc','ARI.JO',40),('ARI.JO','HAR.JO',11)]
STK=[s for s in STK if s[2]]
SITE=dict(example=['motsepe','ramaphosa'],
groupSrcNote='남아공엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(루퍼트·오펜하이머·모체페·비세 등), 국가(국영기업·공공투자공사 PIC), 외국 모회사 기준으로 묶었어요.',
lead='남아공 본사 상장사 상위 {n}곳의 가치 {total} 가운데 {share}가 기업집단 {groups}의 몫이에요. 금광·은행·통신 대형사는 연기금과 운용사 분산 소유가 많고, 국영 투자사 PIC가 여러 회사의 대주주예요.',
heroCap='혼인과 대통령·정당으로 이어진 남아공 재계 가문과 정치. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
s3p='시릴 라마포사 대통령의 부인 촐로포는 광산 재벌 패트리스 모체페(ARM 회장)의 누나예요. 루퍼트·오펜하이머 가문은 대를 이어 그룹을 이끌어요.',
s6t='{n}개 재계 집안이 대통령·정당과 이어져요',s6p='라마포사 대통령은 정계 복귀 전 MTN 회장과 투자회사 샨두카 창업자였어요. 막대는 집안마다 이어진 정부 기구 수예요({npol}곳).',
s7p='보다폰이 보다콤 약 65%, 중국공상은행이 스탠더드은행 약 20%, 정부가 텔콤 약 40%(PIC 별도 약 15%)를 가져요. 산람은 산탐 약 62%, 모체페 투자회사는 ARM 약 40%예요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>분산 소유와 연기금:</b> 금광·은행 대형사는 PIC 같은 연기금과 운용사가 나눠 가져, 한국식 재벌 지배는 드물어요.</li><li><b>흑인 경제력 강화(BEE):</b> 모체페의 우분투-보토처럼 흑인 기업가 지분이 법 제도로 들어가 있어요.</li><li><b>국영기업:</b> 에스콤(전력)·트랜스넷(철도·항만)은 비상장 국가 100%예요.</li><li><b>해외로 나간 대기업:</b> 앵글로아메리칸·리치몬트·프로서스는 런던·스위스·암스테르담에 본사를 두어 이 목록엔 일부만 있어요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 빨간 선으로 넣었어요. 라마포사 대통령(아프리카민족회의 대표)과 처남 패트리스 모체페예요.'

MINCAP=0
KO.update({'VAL.JO':('발테라 플래티넘',E),'ABG.JO':('압사 그룹',F),'INL.JO':('인베스텍',F),'NPH.JO':('노섬 플래티넘',E),'KIO.JO':('쿰바 철광석',E),'PAF.L':('팬아프리칸 리소시스',E),
'BOX.JO':('박서 리테일',C),'KST.JO':('PSG 금융서비스',F),'VKE.JO':('부킬레 부동산',R),'PMR.JO':('프리미어 그룹',C),'ADH.JO':('ADvTECH(교육)',C),'WHL.JO':('울워스 홀딩스',C),
'RES.JO':('레질리언트 리츠',R),'DTC.JO':('데이터텍',I),'HYP.JO':('하이프롭',R),'NTC.JO':('넷케어',H),'GND.JO':('그린드로드',T_),'OMN.JO':('옴니아',E),'TGA.JO':('퉁겔라 리소시스',E),
'MTH.JO':('모투스',A),'TRU.JO':('트루워스',C),'FTA.JO':('페어베스트',R),'EQU.JO':('에퀴테스 부동산',R),'TFG.JO':('포스치니 그룹',C),'SSU.JO':('서던선 호텔',C),'CML.JO':('코로네이션 자산운용',F),
'SDO.JO':('스타디오(교육)',C),'ATT.JO':('어택 부동산',R),'PPC.JO':('PPC 시멘트',B),'JSE.JO':('요하네스버그 증권거래소',F),'SPP.JO':('SPAR 그룹',C),'HCI.JO':('호스켄 컨솔리데이티드(HCI)',X),
'WBC.JO':('위바이카스',A),'AEL.JO':('알트론',I),'SUI.JO':('선 인터내셔널',C),'AFH.JO':('알렉산더 포브스',F),'AFE.JO':('AECI',E),'CVW.JO':('캐슬뷰 부동산',R),'SAC.JO':('SA 코퍼레이트 부동산',R),
'ITE.JO':('이탈타일',B),'CCD.JO':('셀C',TEL),'BLU.JO':('블루레이블',TEL),'HET.JO':('헤리엇 리츠',R),'EXP.JO':('엑셈플라 리츠',R),'SSS.JO':('스토어에이지 리츠',R),'OCE.JO':('오셔나 그룹',C),
'WBO.JO':('WBHO 건설',B),'DIB.JO':('디풀라 부동산',R),'RLO.JO':('뢰너트',I),'ARL.JO':('아스트랄 식품',C),'BTN.JO':('버스톤 그룹',R),'EMI.JO':('에미라 부동산',R),'RBX.JO':('라우벡스',B),
'SEA.JO':('스피어 리츠',R),'TSG.JO':('초고선',C),'KAP.JO':('KAP',X),'SBP.JO':('사브베스트',X),'RCL.JO':('RCL 푸즈',C)})
def _addg(gid,ts):
    for i,g in enumerate(GROUPS):
        if g[0]==gid: GROUPS[i]=g[:5]+(g[5]+ts,)
_addg('rupert',['RCL.JO'])
_addg('ackerman',['BOX.JO'])
_addg('sanlam',[])
GROUPS+=[('anglo','앵글로아메리칸(영국)','앵글로아메리칸','에너지·화학·소재',True,['KIO.JO']),('hci','HCI(코펠린·의류노조 투자회사)','조니 코펠린','지주·종합',False,['HCI.JO','TSG.JO','SSU.JO'])]
HOLD.update({'h_anglo':('앵글로아메리칸(영국)','holdco','anglo'),'h_hci':('HCI','holdco','hci')})
STK+=[('REM.JO','RCL.JO',80),('h_anglo','KIO.JO',70),('h_anglo','VAL.JO',20),('PIK.JO','BOX.JO',65),('HCI.JO','TSG.JO',49),('HCI.JO','SSU.JO',41)]
ENT+=[('jonas','음체비시 요나스','정관계','전 재무부 차관(2014~2016), MTN 회장(2022~)'),('manuel','트레버 마누엘','정관계','전 재무장관(1996~2009), 올드뮤추얼 회장(2016~)'),
('copelyn','조니 코펠린','정관계','전 아프리카민족회의 국회의원(1994~1997), HCI 최고경영자')]
SRC.update({'w_jonas':('위키백과, 음체비시 요나스',W+'Mcebisi_Jonas'),'w_manuel':('위키백과, 트레버 마누엘',W+'Trevor_Manuel'),'w_copelyn':('위키백과, 조니 코펠린',W+'Johnny_Copelyn'),
'w_anglo':('위키백과, 쿰바 철광석',W+'Kumba_Iron_Ore'),'w_cafm':('위키백과, 아프리카축구연맹',W+'Confederation_of_African_Football')})
REL+=[('pt04','party','jonas','음체비시 요나스','govt','','w_jonas','재무부 차관(2014~2016). MTN 그룹 회장(2022~)','past'),
('pt05','party','manuel','트레버 마누엘','govt','','w_manuel','재무장관(1996~2009). 올드뮤추얼 회장(2016~)','past'),
('pt06','party','copelyn','조니 코펠린','anc','','w_copelyn','아프리카민족회의 국회의원(1994~1997)','past'),
('o02','org','copelyn','조니 코펠린','hci','','w_copelyn','HCI 최고경영자. HCI는 의류노조(SACTWU) 투자회사에서 출발',None)]
PROF.update({'hci:조니 코펠린':('HCI 최고경영자, 전 국회의원',['HCI'],'w_copelyn'),'jonas:음체비시 요나스':('MTN 그룹 회장',[],'w_jonas'),'manuel:트레버 마누엘':('올드뮤추얼 회장',[],'w_manuel')})
