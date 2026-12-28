import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('mc','모나코','MCO','MONACO',43.73,7.42,'모나코','EPA','https://en.wikipedia.org/wiki/Economy_of_Monaco','모나코에는 누구의 돈이 있을까',0,None,' 자체 증권거래소가 없어 주요 회사와 공국 기관 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('mc_sbm','Société des Bains de Mer','소시에테 데 뱅 드 메르(SBM)',C,'몬테카를로 카지노·호텔 운영. 유로넥스트 파리 상장, 정부가 대주주','state'),('mc_asm','AS Monaco','AS 모나코(축구)',M_,'리볼로블레프가 2011년 인수한 축구 구단','rybolovlev'),('mc_cmb','Compagnie Monégasque de Banque','모나코 은행(CMB)',F,'모나코 은행','state')]
GROUPS=[('state','공국 정부','모나코 정부',C,True,['mc_sbm','mc_cmb']),('rybolovlev','리볼로블레프 가문','드미트리 리볼로블레프',M_,False,['mc_asm'])]
ENT=[('govt','공국 정부','당·국가','모나코 정부'),('grimaldi','그리말디 가문','정관계','모나코 대공 가문(1297~)'),('leaks','역외 유출 문서(ICIJ)','재계','파나마·판도라 페이퍼스')]
SRC={'w_mc':('위키백과, 모나코 경제',W+'Economy_of_Monaco'),'w_a2':('위키백과, 알베르 2세',W+'Albert_II,_Prince_of_Monaco'),'w_r3':('위키백과, 레니에 3세',W+'Rainier_III,_Prince_of_Monaco'),'w_sbm':('위키백과, SBM',W+'Soci%C3%A9t%C3%A9_des_bains_de_mer_de_Monaco'),'w_ryb':('위키백과, 드미트리 리볼로블레프',W+'Dmitry_Rybolovlev')}
REL=[('f01','family','grimaldi','故 레니에 3세','grimaldi','알베르 2세','w_r3','부자. 어머니는 배우 그레이스 켈리',None),('m01','marriage','grimaldi','故 레니에 3세','grimaldi','故 그레이스 켈리','w_r3','1956년 결혼',None),('m02','marriage','grimaldi','알베르 2세','grimaldi','샤를렌 왕비','w_a2','2011년 결혼. 남아공 수영 선수 출신',None),
('o01','org','grimaldi','','state','','w_sbm','대공 가문이 다스리는 정부가 SBM 지분 약 60%를 보유',None),('o02','org','rybolovlev','','grimaldi','','w_ryb','러시아 비료 재벌 리볼로블레프가 모나코에 살며 AS 모나코를 인수. 미술품 거래상 부비에와의 분쟁이 모나코 사법 스캔들로 번짐',None)]
PROF={'rybolovlev:드미트리 리볼로블레프':('AS 모나코 대주주',['AS 모나코'],'w_ryb')}
OWN=[('리볼로블레프 가문','rybolovlev',None,None,'AS 모나코')]
HOLD={'h_govt':('모나코 정부','public','state')}
STK=[('h_govt','mc_sbm',60)]
SITE=site(['grimaldi','rybolovlev'],'모나코엔 상장 대기업이 거의 없어요. 공국 정부와 부호 기준으로 묶었어요.',
 '소득세가 없어 부호들이 거주지로 삼아요.','대공 가문과 회사·부호의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '그리말디 가문이 700년 넘게 다스리고, 정부가 몬테카를로 카지노 회사 SBM의 대주주예요.','알베르 2세 대공 집안을 넣었어요.','정부가 SBM 약 60%를 가져요.')
FEAT='<li><b>개인 소득세 없음:</b> 부호들의 거주지로 쓰여요.</li><li><b>대공 가문:</b> 그리말디 가문이 1297년부터 다스려요.</li>'
POL='공개 자료로 확인한 가족 관계만 넣었어요.'
