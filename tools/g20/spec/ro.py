import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('ro','루마니아','ROU','ROMANIA',44.43,26.10,'부쿠레슈티','BVB','https://stockanalysis.com/list/largest-companies-in-romania/','루마니아 경제는 누가 쥐고 있을까',276,None)
MINCAP=0
KO={'H2O.RO':('히드로엘렉트리카',P_),'SNP.RO':('OMV 페트롬',E),'SNG.RO':('롬가스',E),'TLV.RO':('트란실바니아 은행',F),'BRD.RO':('BRD(소시에테제네랄)',F),'EL.RO':('엘렉트리카',P_),'SNN.RO':('누클레아렐렉트리카',P_),'DIGI.RO':('디지 커뮤니케이션스',TEL),
'TGN.RO':('트란스가스',E),'RRC.RO':('롬페트롤 정유',E),'TEL.RO':('트란스엘렉트리카',P_),'M.RO':('메드라이프',H),'ONE.RO':('원 유나이티드',B),'ARS.RO':('아에로스타르',S_)}
UNLISTED=[('ro_tiriac','Țiriac Holdings','치리악 홀딩스',X,'전 테니스 선수 이온 치리악의 그룹','tiriac'),('ro_dedeman','Dedeman','데데만',C,'파벨 형제의 건자재 유통','pavaloaia')]
GROUPS=[('state','국가(에너지부·재무부)','루마니아 정부',P_,True,['H2O.RO','SNG.RO','SNN.RO','TGN.RO','TEL.RO','EL.RO']),('omv','OMV(오스트리아)','OMV',E,False,['SNP.RO']),('socgen','소시에테제네랄(프랑스)','소시에테제네랄',F,False,['BRD.RO']),
('kmg','카즈무나이가스(카자흐스탄)','카즈무나이가스',E,False,['RRC.RO']),('teszari','테사리 졸탄(디지)','테사리 졸탄',TEL,False,['DIGI.RO']),('tiriac','치리악 가문','이온 치리악',X,False,['ro_tiriac']),('pavaloaia','파벨 형제(데데만)','드라고시·아드리안 파벨',C,False,['ro_dedeman']),('marcu','마르쿠 가문(메드라이프)','마르쿠 가문',H,False,['M.RO'])]
ENT=[('govt','총리·내각','당·국가','루마니아 총리와 장관'),('president','대통령','당·국가','국가원수'),('ndan','니쿠쇼르 단','정관계','대통령(2025~)'),('bolojan','일리에 볼로얀','정관계','총리(2025~). 국민자유당')]
SRC={'w_h2o':('위키백과, 히드로엘렉트리카',W+'Hidroelectrica'),'w_petrom':('위키백과, OMV 페트롬',W+'OMV_Petrom'),'w_digi':('위키백과, 디지 커뮤니케이션스',W+'Digi_Communications'),'w_tiriac':('위키백과, 이온 치리악',W+'Ion_%C8%9Airiac'),
'w_dan':('위키백과, 니쿠쇼르 단',W+'Nicu%C8%99or_Dan'),'w_bol':('위키백과, 일리에 볼로얀',W+'Ilie_Bolojan'),'w_rr':('위키백과, 롬페트롤',W+'Rompetrol')}
REL=[('pt01','party','ndan','니쿠쇼르 단','president','','w_dan','대통령(2025.5~)',None),('pt02','party','bolojan','일리에 볼로얀','govt','','w_bol','총리(2025.6~)',None),('o01','org','state','','govt','','w_h2o','국가가 히드로엘렉트리카 약 80%, 롬가스 약 70%, 누클레아렐렉트리카 약 82%를 보유',None)]
PROF={'tiriac:이온 치리악':('치리악 홀딩스 창업자. 전 테니스 선수',['치리악 홀딩스'],'w_tiriac'),'teszari:테사리 졸탄':('디지 창업자',['디지 약 57%'],'w_digi')}
OWN=[('이온 치리악','tiriac',None,None,'치리악 홀딩스'),('테사리 졸탄','teszari',None,None,'디지'),('파벨 형제','pavaloaia',None,None,'데데만')]
HOLD={'h_govt':('루마니아 정부','public','state'),'h_omv':('OMV','holdco','omv'),'h_sg':('소시에테제네랄','holdco','socgen'),'h_kmg':('카즈무나이가스','holdco','kmg'),'h_tes':('테사리 졸탄','person','teszari')}
STK=[('h_govt','H2O.RO',80),('h_govt','SNG.RO',70),('h_govt','SNN.RO',82),('h_govt','TGN.RO',58.5),('h_govt','TEL.RO',58.7),('h_govt','EL.RO',49.8),('h_govt','SNP.RO',20.6),('h_omv','SNP.RO',51),('h_sg','BRD.RO',60),('h_kmg','RRC.RO',55),('h_tes','DIGI.RO',57)]
SITE=site(['state','tiriac'],'루마니아엔 정부가 지정한 기업집단 명단이 없어요. 국가, 외국 모회사(OMV·소시에테제네랄 등), 창업자 기준으로 묶었어요.',
 '국가가 전력·가스 대형사 대부분의 최대주주예요.','대통령·총리와 기업의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '가장 큰 개인 재산은 테니스 선수 출신 이온 치리악과 건자재 유통 데데만의 파벨 형제가 가졌어요.','단 대통령과 볼로얀 총리를 넣었어요.',
 '국가가 히드로엘렉트리카 약 80%, 롬가스 약 70%를 가져요. 오스트리아 OMV가 OMV 페트롬 약 51%, 테사리 졸탄이 디지 약 57%를 가져요.')
FEAT='<li><b>에너지 국가자본:</b> 수력·원자력·가스 회사 대부분을 국가가 쥐고 있어요.</li><li><b>외국 모회사:</b> 은행·정유는 오스트리아·프랑스·카자흐스탄 자본이 대주주예요.</li>'
POL='공개 자료로 확인한 직책만 넣었어요. 단 대통령과 볼로얀 총리예요.'
