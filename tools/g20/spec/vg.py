import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('vg','영국령 버진아일랜드','VGB','BRITISH VIRGIN ISLANDS',18.43,-64.62,'로드타운','BVISE','https://en.wikipedia.org/wiki/Economy_of_the_British_Virgin_Islands','BVI에는 누구의 페이퍼컴퍼니가 있을까',0,None,' 영국 해외영토. 등록 법인은 수십만 곳이지만 상장사가 거의 없어 역외 서비스 회사 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('vg_mf','Mossack Fonseca (BVI office)','모색 폰세카 BVI 사무소',F,'파나마 페이퍼스 법인의 절반 이상을 BVI에 등록','mossack'),('vg_trident','Trident Trust','트라이던트 트러스트',F,'판도라 페이퍼스 자료가 나온 신탁 회사 중 하나','trident'),
('vg_harneys','Harneys','하니스',F,'BVI 역외 법률 회사','harneys'),('vg_fsc','BVI Financial Services Commission','BVI 금융서비스위원회',F,'법인 등록·감독 기관','state')]
GROUPS=[('state','BVI 자치정부','BVI 정부',F,True,['vg_fsc']),('mossack','모색 폰세카','모색 폰세카',F,False,['vg_mf']),('trident','트라이던트 트러스트','트라이던트 트러스트',F,False,['vg_trident']),('harneys','하니스','하니스',F,False,['vg_harneys'])]
ENT=[('govt','자치정부 총리·내각','당·국가','BVI 자치정부'),('uk','영국 정부','당·국가','본국'),('leaks','역외 유출 문서(ICIJ)','재계','파나마·판도라 페이퍼스'),('fahie','앤드루 파히','정관계','전 BVI 총리(2019~2022)'),('wheatley','나탈리오 휘틀리','정관계','BVI 총리(2022~)')]
SRC={'w_bvi':('위키백과, BVI 경제',W+'Economy_of_the_British_Virgin_Islands'),'w_panama':('위키백과, 파나마 페이퍼스',W+'Panama_Papers'),'w_pandora':('위키백과, 판도라 페이퍼스',W+'Pandora_Papers'),'w_fahie':('위키백과, 앤드루 파히',W+'Andrew_Fahie'),'w_wh':('위키백과, 나탈리오 휘틀리',W+'Natalio_Wheatley')}
REL=[('o01','org','mossack','','leaks','','w_panama','파나마 페이퍼스(2016)의 회사 약 21만 곳 가운데 11만 곳 이상이 BVI 법인',None),('o02','org','trident','','leaks','','w_pandora','판도라 페이퍼스(2021) 자료를 낸 14개 역외 서비스 회사 중 하나',None),
('pt01','party','fahie','앤드루 파히','govt','','w_fahie','2022년 4월 마이애미에서 마약 밀매·자금세탁 공모로 체포. 2024년 미국 법원에서 유죄, 징역 11년 3개월',None),('pt02','party','wheatley','나탈리오 휘틀리','govt','','w_wh','총리(2022~)',None),('o03','org','state','','uk','','w_bvi','영국 해외영토. 2022년 영국 조사위원회가 통치 실패를 지적',None)]
PROF={}
OWN=[]
HOLD={}
STK=[]
SITE=site(['mossack','fahie'],'BVI엔 상장 대기업이 없어요. 역외 법률·신탁 회사 기준으로 묶었어요.',
 '세계 페이퍼컴퍼니가 가장 많이 등록된 곳 가운데 하나예요.','유출 문서와 역외 서비스 회사, 정치인의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '파나마 페이퍼스 회사의 절반 이상이 BVI 법인이었어요. 전 총리 파히는 미국에서 마약 자금 공모로 유죄를 받았어요.','파히 전 총리와 휘틀리 총리를 넣었어요.',
 '지분 자료가 없어 등록 구조만 표시했어요.')
FEAT='<li><b>페이퍼컴퍼니 공장:</b> 활성 법인이 수십만 곳으로 인구보다 훨씬 많아요.</li><li><b>유출 문서의 중심:</b> 파나마·판도라 페이퍼스 모두 BVI 법인이 가장 많았어요.</li>'
POL='공개 자료와 미국 법원 판결로 확인한 내용만 넣었어요.'
