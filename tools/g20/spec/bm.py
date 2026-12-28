import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('bm','버뮤다','BMU','BERMUDA',32.29,-64.78,'해밀턴','BSX','https://en.wikipedia.org/wiki/Economy_of_Bermuda','버뮤다에는 누구의 돈이 있을까',0,None,' 영국 해외영토. 재보험사·지주회사가 법인을 두지만 대부분 뉴욕·런던에 상장해 비상장 항목으로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('bm_appleby','Appleby','애플비',F,'버뮤다에서 출발한 역외 법률 회사. 파라다이스 페이퍼스 출처','appleby'),('bm_conyers','Conyers Dill & Pearman','코니어스 딜 앤 피어먼',F,'역외 법률 회사. 모리셔스 리크스 출처','conyers'),
('bm_bacardi','Bacardi Limited','바카디',C,'바카디 가문 소유 주류 회사. 본사 해밀턴','bacardi'),('bm_jardine','Jardine Matheson Holdings','자딘 매시선(버뮤다 법인)',X,'케직 가문이 이끄는 홍콩 재벌. 법적 본사는 버뮤다','keswick'),
('bm_arch','Arch Capital Group','아치 캐피털(재보험)',F,'버뮤다 법인 재보험사','reins'),('bm_everest','Everest Group','에베레스트 그룹(재보험)',F,'버뮤다 법인 재보험사','reins'),('bm_renre','RenaissanceRe','르네상스리(재보험)',F,'버뮤다 법인 재보험사','reins'),('bm_bma','Bermuda Monetary Authority','버뮤다 통화청',F,'금융 감독 기관','state')]
GROUPS=[('state','버뮤다 자치정부','버뮤다 정부',F,True,['bm_bma']),('appleby','애플비','애플비',F,False,['bm_appleby']),('conyers','코니어스','코니어스',F,False,['bm_conyers']),('bacardi','바카디 가문','바카디 가문',C,False,['bm_bacardi']),
('keswick','케직 가문(자딘)','케직 가문',X,False,['bm_jardine']),('reins','재보험 법인','버뮤다 재보험사',F,False,['bm_arch','bm_everest','bm_renre'])]
ENT=[('govt','자치정부 총리·내각','당·국가','버뮤다 자치정부'),('uk','영국 정부','당·국가','본국'),('leaks','역외 유출 문서(ICIJ)','재계','파라다이스 페이퍼스·모리셔스 리크스'),('burt','데이비드 버트','정관계','버뮤다 총리(2017~)')]
SRC={'w_bm':('위키백과, 버뮤다 경제',W+'Economy_of_Bermuda'),'w_app':('위키백과, 애플비',W+'Appleby_(law_firm)'),'w_pp':('위키백과, 파라다이스 페이퍼스',W+'Paradise_Papers'),'w_con':('위키백과, 코니어스',W+'Conyers_Dill_%26_Pearman'),
'w_ml':('위키백과, 모리셔스 리크스',W+'Mauritius_Leaks'),'w_bac':('위키백과, 바카디',W+'Bacardi'),'w_jm':('위키백과, 자딘 매시선',W+'Jardine_Matheson'),'w_burt':('위키백과, 데이비드 버트',W+'David_Burt_(politician)')}
REL=[('o01','org','appleby','','leaks','','w_pp','2017년 파라다이스 페이퍼스는 애플비 내부 문서 약 680만 건에서 나옴',None),('o02','org','conyers','','leaks','','w_ml','2019년 모리셔스 리크스는 코니어스 모리셔스 사무소 문서에서 나옴',None),
('pt01','party','burt','데이비드 버트','govt','','w_burt','총리(2017~)',None),('o03','org','state','','uk','','w_bm','영국 해외영토. 법인세가 없다가 2025년부터 대기업에 15% 법인세 도입',None),('o04','org','keswick','','state','','w_jm','자딘 매시선은 1984년 홍콩 반환 전에 법적 본사를 버뮤다로 옮김',None)]
PROF={}
OWN=[('바카디 가문','bacardi',None,None,'바카디'),('케직 가문','keswick',None,None,'자딘 매시선')]
HOLD={}
STK=[]
SITE=site(['appleby','keswick'],'버뮤다엔 상장 대기업이 없어요. 역외 법률 회사, 가문 기업, 재보험 법인 기준으로 묶었어요.',
 '세계 재보험사와 홍콩 재벌 자딘이 법적 본사를 버뮤다에 둬요.','유출 문서와 역외 회사의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '파라다이스 페이퍼스는 버뮤다 법률 회사 애플비에서 나왔어요. 자딘 매시선은 홍콩 반환을 앞두고 버뮤다로 옮겼어요.','버트 총리를 넣었어요.',
 '지분 자료가 없어 등록 구조만 표시했어요.')
FEAT='<li><b>재보험 수도:</b> 세계 재보험사 다수가 버뮤다 법인이에요.</li><li><b>파라다이스 페이퍼스:</b> 애플비 문서가 유출됐어요.</li>'
POL='공개 자료와 ICIJ 보도로 확인한 내용만 넣었어요.'
