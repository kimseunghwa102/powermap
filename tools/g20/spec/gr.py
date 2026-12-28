import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('gr','그리스','GRC','GREECE',37.98,23.73,'아테네','ATHEX','https://stockanalysis.com/list/largest-companies-in-greece/','그리스 경제는 어떤 가문이 쥐고 있을까',169,None,' 해운 회사는 미국·노르웨이에 상장된 곳이 많음.')
MINCAP=0
KO={'EUROB.AT':('유로뱅크',F),'ETE.AT':('그리스 국립은행',F),'PPC.AT':('PPC 전력',P_),'TPEIR.AT':('피레우스 은행',F),'ALPHA.AT':('알파 은행',F),'HTO.AT':('OTE 텔레콤',TEL),'MTLN.AT':('메틀렌',E),'MOH.AT':('모터 오일',E),
'ELPE.AT':('헬레니크 에너지',E),'GEKTERNA.AT':('GEK 테르나',B),'AIA.AT':('아테네 국제공항',T_),'BELA.AT':('점보',C),'OET.OL':('오케아니스 에코 탱커스',T_),'SBLK':('스타 벌크',T_),'DAC':('다나오스',T_),'NMM':('나비오스 마리타임',T_),
'CAPT.OL':('캐피털 탱커스',T_),'AEGN.AT':('에게안 항공',T_),'GSL':('글로벌 쉽 리스',T_),'TEN':('차코스 에너지 내비게이션',T_),'CCEC':('캐피털 클린 에너지',T_),'CMFC.AT':('캐피털 마리타임 파이낸스',T_),'PPA.AT':('피레우스 항만공사',T_),'ADMIE.AT':('ADMIE(송전)',P_),'ELHA.AT':('엘발할코르',E)}
UNLISTED=[('gr_capital','Capital Maritime Group','캐피털 마리타임 그룹',T_,'에반겔로스 마리나키스 가문 해운. 올림피아코스·노팅엄 포레스트 구단주','marinakis'),('gr_latsis','Latsis Group','라치스 그룹',X,'라치스 가문. 헬레니크 에너지 대주주','latsis'),
('gr_superfund','Hellenic Corporation of Assets and Participations (Superfund)','그리스 국부펀드(슈퍼펀드)',X,'국가 자산 지주회사','state'),('gr_angelicoussis','Angelicoussis Shipping Group','안젤리쿠시스 해운',T_,'그리스 최대급 비상장 선단','angelicoussis')]
GROUPS=[('state','국가(슈퍼펀드)','그리스 정부',P_,True,['PPC.AT','ELPE.AT','AIA.AT','EYDAP.AT','ADMIE.AT','gr_superfund']),('latsis','라치스 가문','라치스 가문',E,False,['ELPE.AT','gr_latsis']),('vardinoyannis','바르디노야니스 가문','바르디노야니스 가문',E,False,['MOH.AT']),
('mytilineos','미틸리네오스(메틀렌)','에반겔로스 미틸리네오스',E,False,['MTLN.AT']),('marinakis','마리나키스 가문(캐피털)','에반겔로스 마리나키스',T_,False,['CAPT.OL','CCEC','CMFC.AT','gr_capital']),('frangou','프랑구(나비오스)','안젤리키 프랑구',T_,False,['NMM']),
('coustas','쿠스타스 가문(다나오스)','존 쿠스타스',T_,False,['DAC']),('tsakos','차코스 가문','차코스 가문',T_,False,['TEN']),('alafouzos','알라푸조스 가문(오케아니스)','알라푸조스 가문',T_,False,['OET.OL']),('vassilakis','바실라키스 가문(에게안)','바실라키스 가문',T_,False,['AEGN.AT']),
('dt','도이체텔레콤(독일)','도이체텔레콤',TEL,False,['HTO.AT']),('fairfax','페어팩스(캐나다)','프렘 왓사',F,False,['EUROB.AT']),('cosco','코스코(중국)','코스코',T_,False,['PPA.AT']),('angelicoussis','안젤리쿠시스 가문','마리아 안젤리쿠시스',T_,False,['gr_angelicoussis'])]
ENT=[('govt','총리·내각','당·국가','그리스 총리와 장관'),('nd','신민주주의당(ND)','당·국가','중도우파. 2019년부터 집권'),('pasok','범그리스사회주의운동(PASOK)','당·국가','중도좌파'),
('kmitsotakis','키리아코스 미초타키스','정관계','총리(2019~)'),('mitsofam','미초타키스 가문','정관계','콘스탄티노스 미초타키스 전 총리 집안'),('papandreou','파판드레우 가문','정관계','총리 3명을 낸 집안'),('karamanlis','카라만리스 가문','정관계','총리 2명을 낸 집안')]
SRC={'w_km':('위키백과, 키리아코스 미초타키스',W+'Kyriakos_Mitsotakis'),'w_kom':('위키백과, 콘스탄티노스 미초타키스',W+'Konstantinos_Mitsotakis'),'w_dora':('위키백과, 도라 바코야니',W+'Dora_Bakoyannis'),'w_pap':('위키백과, 파판드레우 가문',W+'Papandreou_family'),
'w_kar':('위키백과, 코스타스 카라만리스',W+'Kostas_Karamanlis'),'w_mar':('위키백과, 에반겔로스 마리나키스',W+'Evangelos_Marinakis'),'w_latsis':('위키백과, 스피로스 라치스',W+'Spiro_Latsis'),'w_vard':('위키백과, 모터 오일 헬라스',W+'Motor_Oil_Hellas'),
'w_myt':('위키백과, 메틀렌',W+'Metlen_Energy_%26_Metals'),'w_fr':('위키백과, 안젤리키 프랑구',W+'Angeliki_Frangou'),'w_ppa':('위키백과, 피레우스 항만공사',W+'Piraeus_Port_Authority'),'w_ote':('위키백과, OTE',W+'OTE'),'w_ang':('위키백과, 존 안젤리쿠시스',W+'John_Angelicoussis'),'w_hf':('위키백과, 그리스 슈퍼펀드',W+'Hellenic_Corporation_of_Assets_and_Participations')}
REL=[('f01','family','mitsofam','故 콘스탄티노스 미초타키스','kmitsotakis','키리아코스 미초타키스','w_kom','부자. 아버지도 총리(1990~1993)',None),('f02','family','mitsofam','故 콘스탄티노스 미초타키스','mitsofam','도라 바코야니','w_dora','부녀. 딸은 전 아테네 시장·외무장관',None),
('f03','family','mitsofam','도라 바코야니','mitsofam','코스타스 바코야니스','w_dora','모자. 아들도 전 아테네 시장',None),('f04','family','papandreou','故 게오르기오스 파판드레우','papandreou','故 안드레아스 파판드레우','w_pap','부자. 둘 다 총리',None),
('f05','family','papandreou','故 안드레아스 파판드레우','papandreou','요르요스 파판드레우','w_pap','부자. 3대 총리',None),('f06','family','karamanlis','故 콘스탄티노스 카라만리스','karamanlis','코스타스 카라만리스','w_kar','큰아버지와 조카. 둘 다 총리',None),
('f07','family','angelicoussis','故 존 안젤리쿠시스','angelicoussis','마리아 안젤리쿠시스','w_ang','부녀. 딸이 선단을 이어받음',None),('pt01','party','kmitsotakis','키리아코스 미초타키스','govt','','w_km','총리(2019~)',None),('pt02','party','kmitsotakis','키리아코스 미초타키스','nd','','w_km','신민주주의당 대표',None),
('pt03','party','papandreou','요르요스 파판드레우','pasok','','w_pap','전 PASOK 대표·총리(2009~2011)',None),('o01','org','state','','govt','','w_hf','국가 자산 지주회사(슈퍼펀드)가 PPC·헬레니크 에너지·아테네 공항 지분을 관리',None)]
PROF={'marinakis:에반겔로스 마리나키스':('캐피털 마리타임 회장. 올림피아코스·노팅엄 포레스트 구단주',['캐피털 계열 상장사'],'w_mar'),'frangou:안젤리키 프랑구':('나비오스 CEO',['나비오스 마리타임'],'w_fr'),'mytilineos:에반겔로스 미틸리네오스':('메틀렌 회장',['메틀렌 약 15%'],'w_myt')}
OWN=[('라치스 가문','latsis',None,None,'헬레니크 에너지'),('바르디노야니스 가문','vardinoyannis',None,None,'모터 오일'),('마리나키스 가문','marinakis',None,None,'캐피털 해운'),('안젤리쿠시스 가문','angelicoussis',None,None,'비상장 선단')]
HOLD={'h_dt':('도이체텔레콤','holdco','dt'),'h_fx':('페어팩스','holdco','fairfax'),'h_cosco':('코스코 해운','holdco','cosco'),'h_vard':('바르디노야니스 가문(페트로스타)','holdco','vardinoyannis'),'h_myt':('에반겔로스 미틸리네오스','person','mytilineos')}
STK=[('h_dt','HTO.AT',53),('h_fx','EUROB.AT',33),('h_cosco','PPA.AT',67),('gr_latsis','ELPE.AT',41),('gr_superfund','ELPE.AT',31),('gr_superfund','PPC.AT',34),('h_vard','MOH.AT',40),('h_myt','MTLN.AT',15)]
SITE=site(['marinakis','mitsofam'],'그리스엔 정부가 지정한 기업집단 명단이 없어요. 해운·정유 가문, 국가(슈퍼펀드), 외국 대주주 기준으로 묶었어요.',
 '해운 가문이 세계 최대급 선단을 가졌고, 많은 회사가 뉴욕·오슬로에 상장했어요.','정치 가문과 재계의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '미초타키스·파판드레우·카라만리스 세 집안이 총리 7명을 냈어요. 해운 재벌 마리나키스는 축구 구단도 가졌어요.','미초타키스 총리와 정치 가문 세 곳을 넣었어요.',
 '중국 코스코가 피레우스 항만 약 67%, 도이체텔레콤이 OTE 약 53%, 라치스 가문이 헬레니크 에너지 약 41%, 캐나다 페어팩스가 유로뱅크 약 33%를 가져요.')
FEAT='<li><b>해운 가문:</b> 그리스 선주들이 세계 선대의 약 5분의 1을 가져요.</li><li><b>정치 왕조:</b> 미초타키스·파판드레우·카라만리스 집안이 대를 이어 총리를 냈어요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 미초타키스·파판드레우·카라만리스 집안이에요.'
