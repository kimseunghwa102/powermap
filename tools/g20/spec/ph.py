import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('ph','필리핀','PHL','PHILIPPINES',14.60,120.98,'마닐라','PSE','https://stockanalysis.com/list/largest-companies-in-the-philippines/','필리핀 경제는 어떤 가문이 쥐고 있을까',273,None)
MINCAP=0
KO={'ICT.PS':('ICTSI(국제컨테이너터미널)',T_),'SM.PS':('SM 인베스트먼츠',X),'BDO.PS':('BDO 유니뱅크',F),'BPI.PS':('필리핀제도은행(BPI)',F),'GCASH.PS':('민트(지캐시)',F),'MER.PS':('메랄코(마닐라 전력)',P_),'SMPH.PS':('SM 프라임',R),
'AP.PS':('아보이티스 파워',P_),'AC.PS':('아얄라 코퍼레이션',X),'MBT.PS':('메트로뱅크',F),'FB.PS':('산미구엘 식음료',C),'EMI.PS':('엠페라도르',C),'VLC.PS':('비야르 랜드',R),'ALI.PS':('아얄라 랜드',R),'TEL.PS':('PLDT',TEL),
'AEV.PS':('아보이티스 에퀴티 벤처스',X),'GLO.PS':('글로브 텔레콤',TEL),'JFC.PS':('졸리비 푸드',C),'LTG.PS':('LT 그룹',X),'SMC.PS':('산미구엘',X),'CBC.PS':('차이나뱅킹',F),'AREIT.PS':('AREIT',R),'JGS.PS':('JG 서밋',X),'PNB.PS':('필리핀 국립은행',F),
'URC.PS':('유니버설 로비나',C),'MONDE.PS':('몬데 닛신',C),'PGOLD.PS':('퓨어골드',C),'GTCAP.PS':('GT 캐피털',X),'ACEN.PS':('ACEN',P_),'PAL.PS':('필리핀항공',T_),'RLC.PS':('로빈슨스 랜드',R),'AGI.PS':('얼라이언스 글로벌',X),'MWC.PS':('마닐라 워터',P_),'MYNLD.PS':('메이닐라드 수도',P_)}
UNLISTED=[('ph_bloomberry','Bloomberry Resorts','블룸베리 리조트(솔레어)',C,'엔리케 라존의 카지노 리조트(상장, 시가총액 작음)','razon'),('ph_mpic','Metro Pacific Investments','메트로 퍼시픽 인베스트먼츠',X,'퍼스트퍼시픽(홍콩) 계열 인프라 지주회사(2023 상장폐지)','pangilinan')]
GROUPS=[('sy','시 가문(SM)','테레시타 시코손',X,False,['SM.PS','SMPH.PS','BDO.PS','CBC.PS']),('ayala','소벨 데 아얄라 가문','하이메 아우구스토 소벨 데 아얄라',X,False,['AC.PS','ALI.PS','BPI.PS','GLO.PS','ACEN.PS','AREIT.PS']),
('razon','라존 가문(ICTSI)','엔리케 라존',T_,False,['ICT.PS','ph_bloomberry']),('aboitiz','아보이티스 가문','사비네 아보이티스',P_,False,['AEV.PS','AP.PS']),('smc','산미구엘(라몬 앙)','라몬 앙',X,False,['SMC.PS','FB.PS']),
('gokongwei','고콩웨이 가문(JG 서밋)','랜스 고콩웨이',X,False,['JGS.PS','URC.PS','RLC.PS']),('tan_l','루시오 탄 가문','루시오 탄',X,False,['LTG.PS','PNB.PS','PAL.PS']),('tan_a','앤드루 탄(얼라이언스 글로벌)','앤드루 탄',C,False,['AGI.PS','EMI.PS']),
('pangilinan','퍼스트퍼시픽(살림 가문·판길리난)','마누엘 판길리난',TEL,True,['MER.PS','TEL.PS','MYNLD.PS','ph_mpic']),('ty','티 가문(메트로뱅크)','티 가문',F,False,['MBT.PS','GTCAP.PS']),('villar','비야르 가문','마누엘 비야르',R,False,['VLC.PS']),('tan_c','탄카크톤 가문(졸리비)','토니 탄 칵티옹',C,False,['JFC.PS'])]
ENT=[('govt','대통령·내각','당·국가','필리핀 대통령과 장관'),('senate','상원','당·국가','필리핀 상원(24석)'),('marcos','마르코스 집안','정관계','페르디난드 마르코스 주니어(대통령 2022~). 부친 페르디난드 마르코스(대통령 1965~1986)'),
('duterte','두테르테 집안','정관계','로드리고 두테르테(대통령 2016~2022), 딸 사라 두테르테(부통령 2022~)'),('villar_p','비야르 집안(정치)','정관계','마누엘 비야르 전 상원의장, 부인 신시아 비야르 상원의원, 아들 마크 비야르 상원의원')]
SRC={'w_sy':('위키백과, 헨리 시',W+'Henry_Sy'),'w_ayala':('위키백과, 아얄라 코퍼레이션',W+'Ayala_Corporation'),'w_razon':('위키백과, 엔리케 라존',W+'Enrique_K._Razon'),'w_smc':('위키백과, 라몬 앙',W+'Ramon_Ang'),'w_jg':('위키백과, 존 고콩웨이',W+'John_Gokongwei'),
'w_lt':('위키백과, 루시오 탄',W+'Lucio_Tan'),'w_mvp':('위키백과, 마누엘 판길리난',W+'Manuel_V._Pangilinan'),'w_villar':('위키백과, 마누엘 비야르',W+'Manny_Villar'),'w_bbm':('위키백과, 봉봉 마르코스',W+'Bongbong_Marcos'),
'w_imelda':('위키백과, 이멜다 마르코스',W+'Imelda_Marcos'),'w_imee':('위키백과, 이미 마르코스',W+'Imee_Marcos'),'w_duterte':('위키백과, 로드리고 두테르테',W+'Rodrigo_Duterte'),'w_sara':('위키백과, 사라 두테르테',W+'Sara_Duterte')}
REL=[('f01','family','sy','故 헨리 시','sy','테레시타 시코손','w_sy','부녀. 헨리 시(1924~2019)가 SM 창업',None),('f02','family','sy','故 헨리 시','sy','한스 시','w_sy','부자',None),
('f03','family','gokongwei','故 존 고콩웨이','gokongwei','랜스 고콩웨이','w_jg','부자',None),('m01','marriage','marcos','故 페르디난드 마르코스','marcos','이멜다 마르코스','w_imelda','1954년 결혼',None),
('f04','family','marcos','故 페르디난드 마르코스','marcos','페르디난드 마르코스 주니어','w_bbm','부자',None),('f05','family','marcos','故 페르디난드 마르코스','marcos','이미 마르코스','w_imee','부녀. 이미 마르코스는 상원의원',None),('m02','marriage','marcos','페르디난드 마르코스 주니어','marcos','리자 아라네타마르코스','w_bbm','1993년 결혼',None),
('f06','family','duterte','로드리고 두테르테','duterte','사라 두테르테','w_sara','부녀',None),('pt01','party','marcos','페르디난드 마르코스 주니어','govt','','w_bbm','대통령(2022~)',None),('pt02','party','duterte','사라 두테르테','govt','','w_sara','부통령(2022~)',None),
('pt03','party','marcos','이미 마르코스','senate','','w_imee','상원의원(2019~)',None),('m03','marriage','villar_p','마누엘 비야르','villar_p','신시아 비야르','w_villar','부부. 신시아 비야르는 상원의원',None),('pt04','party','villar_p','마누엘 비야르','senate','','w_villar','상원의장(2006~2008)',None),
('o01','org','villar_p','마누엘 비야르','villar','마누엘 비야르','w_villar','비야르 랜드·비스타 랜드 창업',None)]
PROF={'razon:엔리케 라존':('ICTSI·블룸베리 회장',['ICTSI 과반'],'w_razon'),'smc:라몬 앙':('산미구엘 회장',[],'w_smc'),'pangilinan:마누엘 판길리난':('퍼스트퍼시픽·PLDT·메랄코 회장',[],'w_mvp'),'marcos:페르디난드 마르코스 주니어':('대통령',[],'w_bbm')}
OWN=[('시 가문','sy',None,None,'SM 인베스트먼츠 → SM 프라임·BDO'),('소벨 데 아얄라 가문','ayala',None,None,'아얄라 코퍼레이션 → BPI·글로브'),('엔리케 라존','razon',None,None,'ICTSI 과반'),('고콩웨이 가문','gokongwei',None,None,'JG 서밋'),('루시오 탄','tan_l',None,None,'LT 그룹 → PNB·필리핀항공')]
HOLD={'h_mermac':('메르맥(아얄라 가문)','holdco','ayala'),'h_fp':('퍼스트퍼시픽(홍콩)','holdco','pangilinan'),'h_ntt':('NTT 도코모(일본)','holdco',None)}
STK=[('h_mermac','AC.PS',47),('AC.PS','ALI.PS',47),('AC.PS','BPI.PS',49),('AC.PS','GLO.PS',30),('SM.PS','SMPH.PS',49),('SM.PS','BDO.PS',45),('h_fp','TEL.PS',26),('h_ntt','TEL.PS',20),('SMC.PS','FB.PS',85),('JGS.PS','URC.PS',55)]
SITE=site(['ayala','marcos'],'필리핀엔 정부가 지정한 기업집단 명단이 없어요. 재벌 가문(시·소벨 데 아얄라·고콩웨이·라존 등)과 외국 계열(퍼스트퍼시픽) 기준으로 묶었어요.',
 '시 가문(SM)과 아얄라 가문이 은행·부동산·통신을 나눠 가져요.','재벌 가문과 마르코스·두테르테·비야르 정치 가문의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '마르코스 주니어 대통령은 독재자 페르디난드 마르코스와 이멜다의 아들이에요. 부동산 재벌 비야르 가문은 부부·아들이 상원의원을 지냈어요.','마르코스 집안(대통령·상원의원), 두테르테 부녀, 비야르 집안을 넣었어요.',
 '아얄라 가문 지주회사 메르맥이 아얄라 코퍼레이션 약 47%, 아얄라가 BPI 약 49%·글로브 약 30%, SM 인베스트먼츠가 BDO 약 45%, 퍼스트퍼시픽이 PLDT 약 26%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>재벌과 정치 가문:</b> 부동산 재벌 비야르 가문처럼 기업과 상원 의석을 함께 가진 집안이 많아요.</li><li><b>화교 재벌:</b> 시·고콩웨이·루시오 탄 가문은 중국계 이민 출신이에요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 마르코스 집안, 두테르테 부녀, 비야르 집안이에요.'
