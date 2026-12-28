import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('ky','케이맨 제도','CYM','CAYMAN ISLANDS',19.29,-81.37,'조지타운','CSX_KY','https://en.wikipedia.org/wiki/Economy_of_the_Cayman_Islands','케이맨 제도에는 누구의 돈이 있을까',0,None,' 영국 해외영토. 상장사가 거의 없어 역외 법률 회사와 이곳에 등록한 큰 회사 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('ky_ugland','Ugland House','어글랜드 하우스',X,'건물 한 채에 회사 약 1만 8천 곳이 등록된 주소. 메이플스 사무실','maples'),('ky_maples','Maples Group','메이플스 그룹',F,'케이맨 최대 역외 법률·신탁 회사','maples'),('ky_walkers','Walkers','워커스',F,'역외 법률 회사','walkers'),
('ky_ogier','Ogier','오지에',F,'저지에서 출발한 역외 법률 회사','ogier'),('ky_appleby','Appleby (Cayman)','애플비 케이맨',F,'파라다이스 페이퍼스가 나온 애플비의 케이맨 사무소','appleby'),('ky_cima','Cayman Islands Monetary Authority','케이맨 통화청(CIMA)',F,'금융 감독 기관','state'),
('ky_baba','Alibaba Group Holding (Cayman)','알리바바 그룹 홀딩(케이맨 법인)',I,'케이맨 등록 지주회사. 본사는 중국 항저우','vie'),('ky_tencent','Tencent Holdings (Cayman)','텐센트 홀딩스(케이맨 법인)',I,'케이맨 등록 지주회사. 본사는 중국 선전','vie'),('ky_pdd','PDD Holdings (Cayman)','PDD 홀딩스(케이맨 법인)',I,'테무 운영사. 케이맨 등록','vie')]
GROUPS=[('state','케이맨 자치정부','케이맨 정부',F,True,['ky_cima']),('maples','메이플스 그룹','메이플스 그룹',F,False,['ky_maples','ky_ugland']),('walkers','워커스','워커스',F,False,['ky_walkers']),('ogier','오지에','오지에',F,False,['ky_ogier']),
('appleby','애플비','애플비',F,False,['ky_appleby']),('vie','중국 기업의 케이맨 지주회사','중국 빅테크',I,False,['ky_baba','ky_tencent','ky_pdd'])]
ENT=[('govt','자치정부 총리·내각','당·국가','케이맨 자치정부. 영국이 총독을 임명'),('uk','영국 정부','당·국가','외교·국방을 맡는 본국'),('leaks','역외 유출 문서(ICIJ)','재계','파라다이스·판도라 페이퍼스 등'),('obama','버락 오바마','정관계','전 미국 대통령. 2008년 어글랜드 하우스를 "세계 최대 건물이거나 최대 세금 사기"라고 비판')]
SRC={'w_cay':('위키백과, 케이맨 제도 경제',W+'Economy_of_the_Cayman_Islands'),'w_ug':('위키백과, 어글랜드 하우스',W+'Ugland_House'),'w_maples':('위키백과, 메이플스 그룹',W+'Maples_Group'),'w_pp':('위키백과, 파라다이스 페이퍼스',W+'Paradise_Papers'),
'w_vie':('위키백과, 가변이익실체(VIE)',W+'Variable_interest_entity'),'w_baba':('위키백과, 알리바바 그룹',W+'Alibaba_Group')}
REL=[('o01','org','appleby','','leaks','','w_pp','2017년 파라다이스 페이퍼스는 애플비 내부 문서에서 나옴',None),('o02','org','maples','','obama','','w_ug','오바마가 어글랜드 하우스를 조세 회피의 상징으로 언급(2008)',None),
('o03','org','vie','','leaks','','w_vie','중국 빅테크는 해외 상장을 위해 케이맨 지주회사와 VIE 계약 구조를 씀',None),('o04','org','state','','uk','','w_cay','영국 해외영토. 법인세·소득세가 없음',None)]
PROF={}
OWN=[]
HOLD={}
STK=[]
SITE=site(['maples','appleby'],'케이맨엔 상장 대기업이 없어요. 역외 법률 회사와 이곳에 지주회사를 둔 큰 회사 기준으로 묶었어요.',
 '법인세가 없어 헤지펀드와 해외 상장 지주회사가 몰려 있어요.','유출 문서와 역외 서비스 회사의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '건물 한 채(어글랜드 하우스)에 회사 약 1만 8천 곳이 등록돼 있어요. 알리바바·텐센트도 법적으로는 케이맨 회사예요.','영국 정부와 자치정부, 유출 문서와의 연결을 넣었어요.',
 '지분 자료가 없어 등록 구조만 표시했어요.')
FEAT='<li><b>세금 없음:</b> 법인세·소득세·양도세가 없어요.</li><li><b>VIE 지주회사:</b> 중국 빅테크 다수가 케이맨 법인으로 해외에 상장했어요.</li>'
POL='공개 자료로 확인한 등록 구조와 ICIJ 보도만 넣었어요.'
