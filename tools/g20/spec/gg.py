import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('gg','건지','GGY','GUERNSEY',49.45,-2.54,'세인트피터포트','TISE','https://en.wikipedia.org/wiki/Economy_of_Guernsey','건지에는 누구의 돈이 있을까',0,None,' 영국 왕실령. 펀드·신탁 중심이라 비상장 기관 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('gg_tise','The International Stock Exchange (TISE)','인터내셔널 증권거래소(TISE)',F,'건지에 본사를 둔 역외 채권·펀드 상장소','tise'),('gg_careyolsen','Carey Olsen','캐리 올슨',F,'역외 법률 회사','careyolsen'),('gg_gfsc','Guernsey Financial Services Commission','건지 금융서비스위원회',F,'감독 기관','state'),
('gg_ravenscroft','Ravenscroft','레이븐스크로프트',F,'건지 자산운용사','ravenscroft')]
GROUPS=[('state','건지 자치정부','건지 정부',F,True,['gg_gfsc']),('tise','TISE','TISE',F,False,['gg_tise']),('careyolsen','캐리 올슨','캐리 올슨',F,False,['gg_careyolsen']),('ravenscroft','레이븐스크로프트','레이븐스크로프트',F,False,['gg_ravenscroft'])]
ENT=[('govt','정책자원위원회','당·국가','건지 자치정부'),('uk','영국 왕실','당·국가','본국'),('leaks','역외 유출 문서(ICIJ)','재계','파라다이스 페이퍼스 등')]
SRC={'w_gg':('위키백과, 건지 경제',W+'Economy_of_Guernsey'),'w_tise':('위키백과, TISE',W+'The_International_Stock_Exchange')}
REL=[('o01','org','state','','uk','','w_gg','영국 왕실령. 법인세 0%(일부 금융업 10%)',None),('o02','org','tise','','leaks','','w_tise','역외 채권·펀드를 상장하는 거래소',None)]
PROF={}
OWN=[]
HOLD={}
STK=[]
SITE=site(['tise','careyolsen'],'건지엔 상장 대기업이 없어요. 펀드·신탁·법률 기관 기준으로 묶었어요.',
 '사모펀드와 신탁이 모이는 곳이에요.','자치정부와 역외 기관의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '건지는 펀드·신탁 관리가 주력이에요.','자치정부와 영국 왕실의 관계를 넣었어요.','지분 자료가 없어 기관만 표시했어요.')
FEAT='<li><b>펀드 관리:</b> 사모펀드·신탁 관리가 주력 산업이에요.</li>'
POL='공개 자료로 확인한 내용만 넣었어요.'
