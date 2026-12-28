import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('im','맨섬','IMN','ISLE OF MAN',54.15,-4.48,'더글러스','IOM','https://en.wikipedia.org/wiki/Economy_of_the_Isle_of_Man','맨섬에는 누구의 돈이 있을까',0,None,' 영국 왕실령. 상장사가 없어 비상장 주요 기관 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('im_reg','Isle of Man Aircraft & Ship Registry','맨섬 항공기·선박 등록소',T_,'개인 제트기·요트 등록','state'),('im_fsa','Isle of Man Financial Services Authority','맨섬 금융서비스청',F,'감독 기관','state'),('im_gaming','Online gambling operators (Isle of Man)','맨섬 온라인 도박 업체',C,'온라인 도박 면허 회사들','gaming')]
GROUPS=[('state','맨섬 자치정부','맨섬 정부',F,True,['im_reg','im_fsa']),('gaming','온라인 도박 업계','맨섬 도박 업계',C,False,['im_gaming'])]
ENT=[('govt','수석장관·내각','당·국가','맨섬 자치정부'),('uk','영국 왕실','당·국가','본국'),('leaks','역외 유출 문서(ICIJ)','재계','파라다이스 페이퍼스 등'),('jets','개인 제트기 VAT 환급 구조','재계','파라다이스 페이퍼스가 밝힌 맨섬 경유 제트기 수입')]
SRC={'w_im':('위키백과, 맨섬 경제',W+'Economy_of_the_Isle_of_Man'),'w_pp':('위키백과, 파라다이스 페이퍼스',W+'Paradise_Papers')}
REL=[('o01','org','state','','jets','','w_pp','파라다이스 페이퍼스: 개인 제트기를 맨섬으로 들여와 유럽 부가세를 환급받는 구조가 드러남(루이스 해밀턴 등). 영국은 2018년 관행을 조사',None),('o02','org','jets','','leaks','','w_pp','애플비 문서',None),('o03','org','state','','uk','','w_im','영국 왕실령. 법인세 0%',None)]
PROF={}
OWN=[]
HOLD={}
STK=[]
SITE=site(['state','jets'],'맨섬엔 상장 대기업이 없어요. 등록소·감독 기관과 도박 업계 기준으로 묶었어요.',
 '제트기·요트 등록과 온라인 도박이 주력이에요.','자치정부와 유출 문서의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '파라다이스 페이퍼스는 부자들이 개인 제트기를 맨섬 경유로 들여와 세금을 돌려받은 구조를 밝혔어요.','자치정부와 영국 왕실의 관계를 넣었어요.','지분 자료가 없어 기관만 표시했어요.')
FEAT='<li><b>제트기·요트 등록:</b> 세금 혜택이 있는 등록소로 쓰여요.</li>'
POL='공개 자료와 ICIJ 보도로 확인한 내용만 넣었어요.'
