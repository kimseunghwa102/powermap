import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('th','태국','THA','THAILAND',13.76,100.50,'방콕','SET','https://stockanalysis.com/list/largest-companies-in-thailand/','태국 경제는 어떤 가문과 국가가 쥐고 있을까',918,None)
MINCAP=0
KO={'DELTA.BK':('델타 일렉트로닉스(태국)',SEMI),'PTT.BK':('PTT(태국석유공사)',E),'ADVANC.BK':('AIS(어드밴스드 인포 서비스)',TEL),'GULF.BK':('걸프 디벨롭먼트',P_),'AOT.BK':('태국공항공사',T_),'KTB.BK':('끄룽타이 은행',F),
'KBANK.BK':('카시콘 은행',F),'PTTEP.BK':('PTT 탐사생산',E),'SCB.BK':('SCB X(시암상업은행)',F),'CPALL.BK':('CP올(세븐일레븐)',C),'TRUE.BK':('트루 코퍼레이션',TEL),'BBL.BK':('방콕 은행',F),'BDMS.BK':('방콕 두싯 메디컬',H),
'CPN.BK':('센트럴 파타나',R),'BAY.BK':('아유타야 은행(크룽스리)',F),'SCC.BK':('시암 시멘트(SCG)',E),'Y92.SI':('타이베버리지(창 맥주)',C),'TTB.BK':('TMB타나찻 은행',F),'CRC.BK':('센트럴 리테일',C),'PTTGC.BK':('PTT 글로벌 케미컬',E),
'CPAXT.BK':('CP 액스트라(마크로·로터스)',C),'CPF.BK':('CP 푸드(짜런폭판 식품)',C),'BH.BK':('범룽랏 병원',H),'OR.BK':('PTT 오일앤리테일',E),'THAI.BK':('타이항공',T_),'GPSC.BK':('글로벌 파워 시너지',P_),'MINT.BK':('마이너 인터내셔널',C),
'IVL.BK':('인도라마 벤처스',E),'TOP.BK':('타이 오일',E),'BJC.BK':('벌리 유커',C),'AWC.BK':('애셋 월드',C),'SCGP.BK':('SCG 패키징',E)}
UNLISTED=[('th_cpgroup','Charoen Pokphand Group','CP 그룹(짜런폭판)',X,'째라와논 가문 지주회사(비상장)','cp'),('th_tcc','TCC Group','TCC 그룹',X,'시리와타나팍디 가문 지주회사(비상장)','tcc'),('th_cpb','Crown Property Bureau','왕실재산관리국',X,'국왕 재산을 관리. 2018년 법 개정으로 국왕 개인 소유로 바뀜','crown'),
('th_mof','Ministry of Finance (Thailand)','태국 재무부',F,'PTT·태국공항공사 대주주','state'),('th_egat','EGAT','태국전력청(EGAT)',P_,'국영 발전 회사','state')]
GROUPS=[('cp','CP 그룹(째라와논 가문)','타닌 째라와논',C,False,['CPALL.BK','CPAXT.BK','CPF.BK','TRUE.BK','th_cpgroup']),('state','국가(PTT 계열·재무부)','태국 정부',E,True,['PTT.BK','PTTEP.BK','PTTGC.BK','OR.BK','TOP.BK','GPSC.BK','AOT.BK','KTB.BK','THAI.BK','th_mof','th_egat']),
('gulf','걸프(사랏 라따나와디)','사랏 라따나와디',P_,False,['GULF.BK','ADVANC.BK']),('crown','국왕(왕실재산)','국왕 와치랄롱꼰',F,False,['SCC.BK','SCB.BK','SCGP.BK','th_cpb']),('tcc','TCC(시리와타나팍디 가문)','짜른 시리와타나팍디',C,False,['Y92.SI','BJC.BK','AWC.BK','th_tcc']),
('central','센트럴(찌랏티와t 가문)'.replace('t ','트 '),'찌랏티와트 가문',C,False,['CPN.BK','CRC.BK']),('sophonpanich','소폰파닛 가문(방콕은행)','차시리 소폰파닛',F,False,['BBL.BK']),('lamsam','람삼 가문(카시콘)','반톤 람삼',F,False,['KBANK.BK']),
('prasarttong','쁘라삿텅오솟 가문(BDMS)','쁘라셋 쁘라삿텅오솟',H,False,['BDMS.BK']),('mufg','미쓰비시UFJ(일본)','미쓰비시UFJ',F,True,['BAY.BK']),('deltaint','델타 일렉트로닉스(대만)','델타 일렉트로닉스(대만)',SEMI,True,['DELTA.BK']),('lohia','로히아 가문(인도라마)','알록 로히아',E,False,['IVL.BK'])]
ENT=[('govt','총리·내각','당·국가','태국 총리와 장관'),('pheu','프아타이당','당·국가','탁신 친나왓 계열 정당'),('bhum','품짜이타이당','당·국가','아누틴 찬위라꾼이 대표'),
('shinawatra','친나왓 집안','정관계','탁신 친나왓(총리 2001~2006). 통신 재벌 출신(친 코퍼레이션, 2006년 싱가포르 테마섹에 매각)'),('anutin','아누틴 찬위라꾼','정관계','총리(2025.9 취임), 품짜이타이당 대표. 가문 건설사 시노타이 출신'),('royal','태국 왕실(짜끄리 왕조)','정관계','국왕 와치랄롱꼰(라마 10세, 2016~)')]
SRC={'w_cp':('위키백과, 짜런폭판 그룹',W+'Charoen_Pokphand'),'w_dhanin':('위키백과, 타닌 째라와논',W+'Dhanin_Chearavanont'),'w_tcc':('위키백과, 짜른 시리와타나팍디',W+'Charoen_Sirivadhanabhakdi'),'w_cpb':('위키백과, 왕실재산관리국',W+'Crown_Property_Bureau'),
'w_ptt':('위키백과, PTT',W+'PTT_Public_Company_Limited'),'w_thaksin':('위키백과, 탁신 친나왓',W+'Thaksin_Shinawatra'),'w_paetongtarn':('위키백과, 패통탄 친나왓',W+'Paetongtarn_Shinawatra'),'w_yingluck':('위키백과, 잉락 친나왓',W+'Yingluck_Shinawatra'),
'w_anutin':('위키백과, 아누틴 찬위라꾼',W+'Anutin_Charnvirakul'),'w_gulf':('위키백과, 사랏 라따나와디',W+'Sarath_Ratanavadi'),'w_central':('위키백과, 센트럴 그룹',W+'Central_Group'),'w_bbl':('위키백과, 방콕 은행',W+'Bangkok_Bank')}
REL=[('f01','family','shinawatra','탁신 친나왓','shinawatra','패통탄 친나왓','w_paetongtarn','부녀. 패통탄은 총리(2024.8~2025.8, 헌법재판소 해임)',None),('f02','family','shinawatra','탁신 친나왓','shinawatra','잉락 친나왓','w_yingluck','남매. 잉락은 총리(2011~2014)',None),
('pt01','party','shinawatra','탁신 친나왓','govt','','w_thaksin','총리(2001~2006, 군사 쿠데타로 축출)',None),('pt02','party','shinawatra','패통탄 친나왓','pheu','','w_paetongtarn','프아타이당 대표',None),('pt03','party','shinawatra','패통탄 친나왓','govt','','w_paetongtarn','총리(2024~2025)',None),
('pt04','party','anutin','아누틴 찬위라꾼','govt','','w_anutin','총리(2025.9~)',None),('pt05','party','anutin','아누틴 찬위라꾼','bhum','','w_anutin','품짜이타이당 대표',None),
('f03','family','cp','故 짜런폭판 창업 형제','cp','타닌 째라와논','w_dhanin','창업 가문 2세. 타닌이 CP 그룹을 키움',None),('f04','family','cp','타닌 째라와논','cp','수파친 째라와논','w_dhanin','부자. 수파친이 CP 그룹 CEO',None),
('f05','family','tcc','짜른 시리와타나팍디','tcc','타팟 시리와타나팍디','w_tcc','부자. 타팟이 타이베버리지 CEO',None),('o01','org','crown','국왕 와치랄롱꼰','royal','국왕 와치랄롱꼰','w_cpb','2018년 왕실재산이 국왕 개인 명의가 됨',None),('o02','org','state','','govt','','w_ptt','재무부가 PTT 약 51%를 보유',None)]
PROF={'cp:타닌 째라와논':('CP 그룹 선임 회장',['CP 그룹(비상장)'],'w_dhanin'),'tcc:짜른 시리와타나팍디':('TCC 그룹 회장',['타이베버리지 과반'],'w_tcc'),'gulf:사랏 라따나와디':('걸프 디벨롭먼트 CEO',['걸프 과반'],'w_gulf'),'shinawatra:탁신 친나왓':('전 총리, 친 코퍼레이션 창업',[],'w_thaksin')}
OWN=[('째라와논 가문','cp',None,None,'CP올·CP푸드·트루'),('시리와타나팍디 가문','tcc',None,None,'타이베버리지 등'),('사랏 라따나와디','gulf',None,None,'걸프·AIS 지분'),('찌랏티와트 가문','central',None,None,'센트럴 그룹'),('국왕 와치랄롱꼰','crown',None,None,'시암시멘트 약 33%·SCB X 약 23%')]
HOLD={'h_mof':('태국 재무부','public','state'),'h_king':('국왕(왕실재산)','holdco','crown'),'h_mufg':('미쓰비시UFJ','holdco','mufg'),'h_singtel':('싱텔(싱가포르)','holdco',None),'h_fidf':('금융기관개발기금(FIDF)','public','state')}
STK=[('h_mof','PTT.BK',51),('h_mof','AOT.BK',70),('h_fidf','KTB.BK',55),('PTT.BK','PTTEP.BK',65),('PTT.BK','PTTGC.BK',46),('PTT.BK','OR.BK',75),('h_king','SCC.BK',33),('h_king','SCB.BK',23),('h_mufg','BAY.BK',77),('GULF.BK','ADVANC.BK',41),('h_singtel','ADVANC.BK',23),('SCC.BK','SCGP.BK',72)]
SITE=site(['cp','shinawatra'],'태국엔 정부가 지정한 기업집단 명단이 없어요. 화교 재벌 가문(CP·TCC·센트럴), 국가(재무부·PTT), 국왕 재산, 외국 모회사 기준으로 묶었어요.',
 '국영 PTT 계열과 CP 그룹이 크고, 국왕이 시암시멘트·SCB X 대주주예요.','재벌 가문과 친나왓 집안·총리·왕실의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '탁신 친나왓은 통신 재벌 출신 총리였고, 여동생 잉락과 딸 패통탄도 총리가 됐어요. 아누틴 총리는 건설 가문 출신이에요.','친나왓 집안(프아타이당), 아누틴 총리(품짜이타이당), 왕실을 넣었어요.',
 '재무부가 PTT 약 51%·태국공항공사 약 70%, 국왕이 시암시멘트 약 33%·SCB X 약 23%, 미쓰비시UFJ가 아유타야 은행 약 77%, 걸프가 AIS 약 41%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>국왕 재산:</b> 2018년 왕실재산이 국왕 개인 명의로 바뀌어 국왕이 직접 대주주예요.</li><li><b>화교 재벌:</b> CP·TCC·센트럴 같은 화교계 가문이 유통·식품을 쥐어요.</li><li><b>정치 가문:</b> 탁신 친나왓 집안에서 총리가 3명 나왔어요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 친나왓 집안 세 총리, 아누틴 총리, 국왕이에요. 왕실 관련은 공개된 지분과 직위만 넣었어요.'
