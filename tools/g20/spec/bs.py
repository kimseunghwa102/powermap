import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('bs','바하마','BHS','BAHAMAS',25.05,-77.35,'나소','BISX','https://en.wikipedia.org/wiki/Economy_of_the_Bahamas','바하마에는 누구의 돈이 있을까',0,None,' 바하마 증권거래소(BISX)가 작아 비상장 주요 기관 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('bs_reg','Bahamas Corporate Registry','바하마 법인 등록소',F,'바하마 리크스(2016)로 공개된 등록부','state'),('bs_ftx','FTX Trading Ltd','FTX(바하마 본사)',F,'샘 뱅크먼프리드의 가상자산 거래소. 2022년 파산','ftx'),('bs_bisx','BISX','바하마 증권거래소',F,'바하마 국제증권거래소','state'),('bs_cb','Central Bank of The Bahamas','바하마 중앙은행',F,'중앙은행','state')]
GROUPS=[('state','바하마 정부','바하마 정부',F,True,['bs_reg','bs_bisx','bs_cb']),('ftx','FTX','샘 뱅크먼프리드',F,False,['bs_ftx'])]
ENT=[('govt','총리·내각','당·국가','바하마 총리와 장관'),('davis','필립 데이비스','정관계','총리(2021~)'),('leaks','역외 유출 문서(ICIJ)','재계','바하마 리크스·파나마 페이퍼스'),('sbf','샘 뱅크먼프리드','재계','FTX 창업자. 2023년 미국에서 사기 유죄, 징역 25년'),
('kroes','넬리 크루스','정관계','전 EU 집행위원. 바하마 리크스에서 바하마 회사 이사로 이름이 나옴')]
SRC={'w_bs':('위키백과, 바하마 경제',W+'Economy_of_the_Bahamas'),'w_bl':('위키백과, 바하마 리크스',W+'Bahamas_Leaks'),'w_ftx':('위키백과, FTX',W+'FTX'),'w_sbf':('위키백과, 샘 뱅크먼프리드',W+'Sam_Bankman-Fried'),'w_davis':('위키백과, 필립 데이비스',W+'Philip_Davis_(Bahamian_politician)'),'w_kroes':('위키백과, 넬리 크루스',W+'Neelie_Kroes')}
REL=[('o01','org','state','','leaks','','w_bl','2016년 ICIJ가 바하마 법인 등록부 약 17만 5천 건을 공개(바하마 리크스)',None),('o02','org','ftx','','sbf','','w_sbf','2022년 12월 나소에서 체포돼 미국으로 송환. 2023년 사기 유죄',None),
('o03','org','kroes','','leaks','','w_kroes','EU 경쟁담당 집행위원 시절 신고하지 않은 바하마 회사 이사직이 드러남(본인은 운영된 적 없다고 해명)',None),('pt01','party','davis','필립 데이비스','govt','','w_davis','총리(2021~)',None)]
PROF={'ftx:샘 뱅크먼프리드':('FTX 창업자. 사기 유죄',[],'w_sbf')}
OWN=[]
HOLD={}
STK=[]
SITE=site(['ftx','state'],'바하마엔 상장 대기업이 적어요. 등록소·감독 기관과 바하마에 본사를 둔 큰 회사 기준으로 묶었어요.',
 '법인 등록부가 바하마 리크스로 공개됐고, 가상자산 거래소 FTX가 본사를 뒀어요.','유출 문서와 회사·정치인의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 'FTX 창업자 뱅크먼프리드는 나소에서 체포됐어요. 바하마 리크스엔 전 EU 집행위원의 이름이 나왔어요.','데이비스 총리를 넣었어요.','지분 자료가 없어 기관만 표시했어요.')
FEAT='<li><b>바하마 리크스:</b> 2016년 법인 등록부가 통째로 공개됐어요.</li><li><b>FTX:</b> 2022년 파산한 가상자산 거래소의 본사가 나소였어요.</li>'
POL='공개 자료, 법원 판결, ICIJ 보도로 확인한 내용만 넣었어요.'
