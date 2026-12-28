import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('mu','모리셔스','MUS','MAURITIUS',-20.16,57.50,'포트루이스','SEM','https://stockanalysis.com/list/largest-companies-in-mauritius/','모리셔스에는 누구의 돈이 지나갈까',89,None,' 인도·아프리카 투자의 경유지라 역외 기관도 함께 넣음.')
MINCAP=0
KO={'MCBG.MU':('MCB 그룹',F),'AFM.V':('알파민 리소시스',E),'BAT.JO':('브레이트',X),'SBMH.MU':('SBM 홀딩스',F),'CIEL.MU':('CIEL',X),'IBLL.MU':('IBL',X),'MBL.MU':('피닉스 베버리지스',C),'ERL.MU':('ER 그룹',X),'EMTL.MU':('엠텔(통신)',TEL),'SUN.MU':('선 리조트',C),'CIM.MU':('CIM 파이낸셜',F),'NMHL.MU':('뉴 모리셔스 호텔스',C),'MSE.MU':('메딘',X),'TERA.MU':('테라 모리시아',C)}
UNLISTED=[('mu_mt','Mauritius Telecom','모리셔스 텔레콤',TEL,'정부 계열과 프랑스 오랑주(40%) 소유','state'),('mu_airmu','Air Mauritius','에어 모리셔스',T_,'국영 항공사','state'),('mu_conyers','Conyers Dill & Pearman (Mauritius)','코니어스 모리셔스 사무소',F,'모리셔스 리크스(2019) 출처','conyers'),('mu_fsc','Financial Services Commission','모리셔스 금융서비스위원회',F,'역외 법인(GBC) 감독','state')]
GROUPS=[('state','국가','모리셔스 정부',F,True,['mu_mt','mu_airmu','mu_fsc']),('conyers','코니어스','코니어스',F,False,['mu_conyers'])]
ENT=[('govt','총리·내각','당·국가','모리셔스 총리와 장관'),('ramgoolam','람굴람 가문','정관계','초대 총리 시우사구르 람굴람과 아들 나빈 람굴람'),('jugnauth','주그노트 가문','정관계','아네루드 주그노트와 아들 프라빈드 주그노트'),('leaks','역외 유출 문서(ICIJ)','재계','모리셔스 리크스'),('india','인도행 투자 경로','재계','인도-모리셔스 조세조약을 이용한 투자')]
SRC={'w_ml':('위키백과, 모리셔스 리크스',W+'Mauritius_Leaks'),'w_nr':('위키백과, 나빈 람굴람',W+'Navin_Ramgoolam'),'w_sr':('위키백과, 시우사구르 람굴람',W+'Seewoosagur_Ramgoolam'),'w_aj':('위키백과, 아네루드 주그노트',W+'Anerood_Jugnauth'),'w_pj':('위키백과, 프라빈드 주그노트',W+'Pravind_Jugnauth'),
'w_mu':('위키백과, 모리셔스 경제',W+'Economy_of_Mauritius'),'w_mt':('위키백과, 모리셔스 텔레콤',W+'Mauritius_Telecom')}
REL=[('f01','family','ramgoolam','故 시우사구르 람굴람','ramgoolam','나빈 람굴람','w_nr','부자. 아버지는 초대 총리, 아들은 총리(1995~2000, 2005~2014, 2024~)',None),('f02','family','jugnauth','故 아네루드 주그노트','jugnauth','프라빈드 주그노트','w_pj','부자. 2017년 아버지가 아들에게 총리직을 넘김',None),
('pt01','party','ramgoolam','나빈 람굴람','govt','','w_nr','총리(2024.11~)',None),('o01','org','conyers','','leaks','','w_ml','2019년 ICIJ 모리셔스 리크스: 아프리카·아시아 투자가 모리셔스 법인을 거쳐 세금을 줄인 구조',None),('o02','org','state','','india','','w_mu','인도 외국인 직접투자의 큰 몫이 모리셔스를 거쳐 들어감(2016년 조약 개정 전까지)',None),('o03','org','state','','govt','','w_mt','국가가 모리셔스 텔레콤 지분 다수를 보유',None)]
PROF={}
OWN=[]
HOLD={'h_orange':('오랑주(프랑스)','holdco',None)}
STK=[('h_orange','mu_mt',40)]
SITE=site(['ramgoolam','conyers'],'모리셔스엔 정부가 지정한 기업집단 명단이 없어요. 국가, 역외 서비스 기관, 정치 가문 기준으로 묶었어요.',
 '인도·아프리카로 가는 투자가 모리셔스 법인을 거쳐 가요.','정치 가문과 역외 기관의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '람굴람·주그노트 두 집안이 아버지와 아들로 이어 총리를 냈어요.','두 정치 가문과 람굴람 총리를 넣었어요.','프랑스 오랑주가 모리셔스 텔레콤 약 40%를 가져요.')
FEAT='<li><b>투자 경유지:</b> 인도·아프리카 투자의 통로로 쓰여요.</li><li><b>정치 세습:</b> 두 집안의 부자가 총리를 이어 왔어요.</li>'
POL='공개 자료와 ICIJ 보도로 확인한 내용만 넣었어요.'
