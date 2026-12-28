import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('je','저지','JEY','JERSEY',49.19,-2.11,'세인트헬리어','JE','https://en.wikipedia.org/wiki/Economy_of_Jersey','저지에는 누구의 회사가 있을까',0,None,' 영국 왕실령. 법인을 둔 대기업은 런던에 상장해 비상장 항목으로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('je_glencore','Glencore plc','글렌코어(저지 법인)',E,'세계 최대 원자재 무역사. 법인은 저지, 본사는 스위스 바르','glencore'),('je_wpp','WPP plc','WPP(저지 법인)',M_,'세계 최대 광고 그룹. 저지 법인','wpp'),('je_ferguson','Ferguson','퍼거슨(저지 법인)',B,'배관 유통사. 저지 법인','ferg'),
('je_ogier','Ogier','오지에',F,'저지에서 출발한 역외 법률 회사','ogier'),('je_mourant','Mourant','무랑',F,'역외 법률 회사','mourant'),('je_appleby','Appleby (Jersey)','애플비 저지',F,'애플비 저지 사무소','appleby'),('je_jfsc','Jersey Financial Services Commission','저지 금융서비스위원회',F,'감독 기관','state')]
GROUPS=[('state','저지 자치정부','저지 정부',F,True,['je_jfsc']),('glencore','글렌코어','글렌코어',E,False,['je_glencore']),('wpp','WPP','WPP',M_,False,['je_wpp']),('ferg','퍼거슨','퍼거슨',B,False,['je_ferguson']),
('ogier','오지에','오지에',F,False,['je_ogier']),('mourant','무랑','무랑',F,False,['je_mourant']),('appleby','애플비','애플비',F,False,['je_appleby'])]
ENT=[('govt','수석장관·내각','당·국가','저지 자치정부'),('uk','영국 왕실','당·국가','국방·외교를 맡는 본국'),('leaks','역외 유출 문서(ICIJ)','재계','파라다이스 페이퍼스 등'),('glasenberg','이반 글라센버그','재계','글렌코어 전 CEO·대주주')]
SRC={'w_je':('위키백과, 저지 경제',W+'Economy_of_Jersey'),'w_gl':('위키백과, 글렌코어',W+'Glencore'),'w_pp':('위키백과, 파라다이스 페이퍼스',W+'Paradise_Papers'),'w_ig':('위키백과, 이반 글라센버그',W+'Ivan_Glasenberg'),'w_wpp':('위키백과, WPP',W+'WPP_plc')}
REL=[('o01','org','glencore','','leaks','','w_pp','파라다이스 페이퍼스에서 글렌코어가 애플비의 큰 고객이었고 콩고 광산 거래 관련 문서가 나옴(글렌코어는 위법을 부인)',None),('o02','org','glencore','','glasenberg','','w_ig','글라센버그가 CEO(2002~2021)이자 대주주',None),
('o03','org','appleby','','leaks','','w_pp','애플비 저지 사무소 문서도 파라다이스 페이퍼스에 포함',None),('o04','org','state','','uk','','w_je','영국 왕실령. 법인세 0%(금융업 10%)',None)]
PROF={'glencore:이반 글라센버그':('글렌코어 전 CEO',['글렌코어 약 9%'],'w_ig')}
OWN=[]
HOLD={'h_ig':('이반 글라센버그','person','glencore')}
STK=[('h_ig','je_glencore',9)]
SITE=site(['glencore','ogier'],'저지엔 상장 대기업이 없어요. 저지에 법인을 둔 대기업과 역외 법률 회사 기준으로 묶었어요.',
 '런던 상장 대기업 여럿이 법적으로는 저지 회사예요.','유출 문서와 역외 회사의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '글렌코어와 WPP는 저지 법인이에요. 파라다이스 페이퍼스엔 글렌코어의 콩고 거래 문서가 있었어요.','자치정부와 영국 왕실의 관계를 넣었어요.',
 '이반 글라센버그가 글렌코어 약 9%를 가져요.')
FEAT='<li><b>법인세 0%:</b> 일반 회사 법인세가 0%예요.</li><li><b>런던 상장 법인:</b> 대기업이 법인은 저지에, 상장은 런던에 둬요.</li>'
POL='공개 자료와 ICIJ 보도로 확인한 내용만 넣었어요.'
