import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('kh','캄보디아','KHM','CAMBODIA',11.56,104.92,'프놈펜','CSX','https://en.wikipedia.org/wiki/Cambodia_Securities_Exchange','캄보디아 경제는 누가 쥐고 있을까',0,None,' 캄보디아 증권거래소(CSX) 상장사가 십여 곳뿐이라 비상장 주요 그룹 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('kh_acleda','ACLEDA Bank','아클레다 은행',F,'CSX 상장 최대 은행(2020)','acleda'),('kh_ppwsa','Phnom Penh Water Supply Authority','프놈펜 수도공사',P_,'CSX 상장 국영 수도 회사','state'),('kh_pas','Sihanoukville Autonomous Port','시아누크빌 항만공사',T_,'CSX 상장 국영 항만','state'),
('kh_royal','Royal Group','로열 그룹',X,'키트 멩 회장의 통신·미디어·은행 그룹','kithmeng'),('kh_lyp','LYP Group','LYP 그룹',X,'리 용 팟 상원의원의 그룹','lyyongphat'),('kh_prince','Prince Holding Group','프린스 그룹',X,'천즈(Chen Zhi)의 부동산·금융 그룹. 2025년 미국·영국 제재','chenzhi'),
('kh_huione','Huione Group','후이원 그룹',F,'결제·환전 그룹. 2025년 미국 재무부가 자금세탁 주요 우려 기관으로 지정','huione'),('kh_canadia','Canadia Bank / OCIC','캐나디아 은행·OCIC',F,'풍 키아브 세 회장의 은행·부동산','pungkheav'),('kh_edc','Electricité du Cambodge','캄보디아 전력공사',P_,'국영 전력','state')]
GROUPS=[('state','국가','캄보디아 정부',P_,True,['kh_ppwsa','kh_pas','kh_edc']),('acleda','아클레다','인 찬니',F,False,['kh_acleda']),('kithmeng','키트 멩(로열 그룹)','키트 멩',X,False,['kh_royal']),('lyyongphat','리 용 팟(LYP)','리 용 팟',X,False,['kh_lyp']),
('chenzhi','천즈(프린스 그룹)','천즈',X,False,['kh_prince']),('huione','후이원 그룹','후이원 그룹',F,False,['kh_huione']),('pungkheav','풍 키아브 세(캐나디아)','풍 키아브 세',F,False,['kh_canadia'])]
ENT=[('govt','총리·내각','당·국가','캄보디아 총리와 장관'),('cpp','캄보디아 인민당(CPP)','당·국가','1979년부터 집권'),('hunsen','훈 센 가문','정관계','훈 센 전 총리(1985~2023)와 자녀'),('sokan','속 안 가문','정관계','故 속 안 전 부총리 집안'),
('yimchhayly','임 차이 리 가문','정관계','임 차이 리 전 부총리 집안'),('hoklundy','혹 룬디 가문','정관계','故 혹 룬디 전 경찰청장 집안'),('pichsophoan','삑 소포안 가문','정관계','삑 소포안 전 노동부 국무장관 집안'),('ustreas','미국 재무부(OFAC·FinCEN)','당·국가','제재·자금세탁 지정 기관')]
SRC={'w_hs':('위키백과, 훈 센',W+'Hun_Sen'),'w_hm':('위키백과, 훈 마넷',W+'Hun_Manet'),'w_hmany':('위키백과, 훈 마니',W+'Hun_Many'),'w_hmanith':('위키백과, 훈 마니트',W+'Hun_Manith'),'w_gw':('글로벌 위트니스, Hostile Takeover(2016)','https://www.globalwitness.org/en/campaigns/cambodia/hostile-takeover/'),
'w_lyp':('미국 재무부, 리 용 팟 제재(2024.9)','https://home.treasury.gov/news/press-releases/jy2581'),'w_prince':('위키백과, 프린스 그룹',W+'Prince_Group'),'w_huione':('위키백과, 후이원 그룹',W+'Huione_Group'),'w_royal':('위키백과, 로열 그룹',W+'Royal_Group_(Cambodia)'),'w_acleda':('위키백과, 아클레다 은행',W+'ACLEDA_Bank')}
REL=[('f01','family','hunsen','훈 센','hunsen','훈 마넷','w_hm','부자. 2023년 아버지에게서 총리직을 물려받음',None),('f02','family','hunsen','훈 센','hunsen','훈 마니','w_hmany','부자. 아들은 공무원부 장관',None),('f03','family','hunsen','훈 센','hunsen','훈 마니트','w_hmanith','부자. 아들은 군 정보 책임자',None),
('m01','marriage','hunsen','훈 마넷','pichsophoan','삑 찬모니','w_gw','부부. 아내는 삑 소포안 전 국무장관의 딸',None),('m02','marriage','hunsen','훈 마니','yimchhayly','임 레악스미','w_gw','부부. 아내는 임 차이 리 전 부총리의 딸',None),
('m03','marriage','hunsen','훈 마니트','hoklundy','혹 첸다비','w_gw','부부. 아내는 故 혹 룬디 전 경찰청장의 딸',None),('m04','marriage','hunsen','훈 마나','sokan','속 푸티붓','w_gw','부부였음(이혼). 남편은 故 속 안 부총리의 아들',None),
('pt01','party','hunsen','훈 마넷','govt','','w_hm','총리(2023~)',None),('pt02','party','hunsen','훈 센','cpp','','w_hs','CPP 대표. 2024년부터 상원의장',None),
('o01','org','lyyongphat','','ustreas','','w_lyp','2024년 9월 미국 재무부가 LYP 그룹 시설의 강제노동·온라인 사기를 이유로 리 용 팟을 제재',None),('o02','org','chenzhi','','ustreas','','w_prince','2025년 10월 미국·영국이 프린스 그룹을 제재하고 천즈를 기소. 미국은 비트코인 약 12만 7천 개 몰수 소송',None),
('o03','org','huione','','ustreas','','w_huione','2025년 미국 재무부(FinCEN)가 후이원을 자금세탁 주요 우려 기관으로 지정',None),('o04','org','huione','','hunsen','','w_huione','훈 마넷 총리의 사촌 훈 토가 후이원 계열 회사 이사로 보도됨','보도'),('o05','org','lyyongphat','','cpp','','w_lyp','리 용 팟은 CPP 상원의원',None)]
PROF={'kithmeng:키트 멩':('로열 그룹 회장',['로열 그룹'],'w_royal'),'lyyongphat:리 용 팟':('LYP 그룹 회장·CPP 상원의원. 2024년 미국 제재',['LYP 그룹'],'w_lyp'),'chenzhi:천즈':('프린스 그룹 회장. 2025년 미국 기소',[],'w_prince')}
OWN=[('키트 멩','kithmeng',None,None,'로열 그룹'),('리 용 팟','lyyongphat',None,None,'LYP 그룹'),('천즈','chenzhi',None,None,'프린스 그룹')]
HOLD={}
STK=[]
SITE=site(['hunsen','chenzhi'],'캄보디아엔 대형 상장사가 거의 없어요. 국영기업, 재벌 그룹(로열·LYP·프린스), 은행 기준으로 묶었어요.',
 '대형 그룹 상당수가 집권 CPP 인사와 가깝고, 2024~2025년 미국 제재 대상이 됐어요.','총리 집안과 재계의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '훈 센의 자녀들은 부총리·경찰청장 같은 고위층 집안과 결혼했어요. 아들 훈 마넷이 2023년 총리직을 물려받았어요.','훈 센 집안의 혼맥과 미국 제재 대상 그룹을 넣었어요.',
 '상장사 지분 자료가 거의 없어 그룹 소유만 표시했어요.')
FEAT='<li><b>세습 정치:</b> 훈 센이 38년 통치한 뒤 장남에게 총리직을 넘겼어요.</li><li><b>사기 단지 제재:</b> 미국·영국이 2024~2025년 온라인 사기와 관련된 그룹을 제재했어요.</li>'
POL='글로벌 위트니스 보고서와 미국 정부 발표 등 공개 자료로 확인한 관계만 넣었어요. 후이원과 훈 토의 관계는 보도 단계예요.'
