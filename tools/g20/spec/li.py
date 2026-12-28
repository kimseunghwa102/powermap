import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('li','리히텐슈타인','LIE','LIECHTENSTEIN',47.14,9.52,'파두츠','SIX','https://en.wikipedia.org/wiki/Economy_of_Liechtenstein','리히텐슈타인에는 누구의 돈이 있을까',0,None,' 상장사가 스위스에 있어 주요 회사와 대공 가문 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('li_lgt','LGT Group','LGT 그룹',F,'대공 가문 100% 소유 프라이빗 은행','princely'),('li_llb','Liechtensteinische Landesbank','리히텐슈타인 주립은행(LLB)',F,'스위스 상장. 정부 약 57%','state'),('li_vp','VP Bank','VP 은행',F,'스위스 상장 프라이빗 은행','vp'),
('li_hilti','Hilti','힐티',B,'건설 공구 회사. 마르틴 힐티 가문 신탁 소유','hilti'),('li_ivoclar','Ivoclar','이보클라',H,'치과 재료 회사. 가문 소유','ivoclar')]
GROUPS=[('princely','대공 가문(LGT)','한스아담 2세',F,False,['li_lgt']),('state','국가','리히텐슈타인 정부',F,True,['li_llb']),('vp','VP 은행','VP 은행',F,False,['li_vp']),('hilti','힐티 가문 신탁','마르틴 힐티 가문 신탁',B,False,['li_hilti']),('ivoclar','이보클라 가문','이보클라 소유 가문',H,False,['li_ivoclar'])]
ENT=[('govt','총리·내각','당·국가','리히텐슈타인 정부'),('house','리히텐슈타인 대공 가문','정관계','대공 한스아담 2세, 섭정 알로이스 세자'),('leaks','2008년 리히텐슈타인 조세 스캔들','재계','LGT 고객 자료 유출'),('bnd','독일 정보기관(BND)','당·국가','유출 자료 구매'),('zumwinkel','클라우스 춤빙켈','재계','전 도이체포스트 CEO')]
SRC={'w_li':('위키백과, 리히텐슈타인 경제',W+'Economy_of_Liechtenstein'),'w_lgt':('위키백과, LGT 그룹',W+'LGT_Group'),'w_tax':('위키백과, 2008 리히텐슈타인 조세 사건',W+'2008_Liechtenstein_tax_affair'),'w_ha2':('위키백과, 한스아담 2세',W+'Hans-Adam_II'),'w_al':('위키백과, 알로이스 세자',W+'Alois,_Hereditary_Prince_of_Liechtenstein'),'w_hilti':('위키백과, 힐티',W+'Hilti')}
REL=[('f01','family','house','한스아담 2세','house','알로이스 세자','w_al','부자. 2004년부터 아들이 섭정',None),('o01','org','princely','','house','','w_lgt','대공 가문 재단이 LGT를 100% 소유',None),
('o02','org','princely','','leaks','','w_tax','2008년 LGT 트로이한트 직원 하인리히 키버가 고객 자료를 독일 BND에 넘김',None),('o03','org','leaks','','bnd','','w_tax','BND가 자료를 사들여 독일 탈세 수사',None),('o04','org','leaks','','zumwinkel','','w_tax','춤빙켈 도이체포스트 CEO가 사임하고 2009년 탈세 유죄',None),('o05','org','state','','govt','','w_li','정부가 LLB 약 57%를 보유',None)]
PROF={}
OWN=[('대공 가문','princely',None,None,'LGT'),('힐티 가문 신탁','hilti',None,None,'힐티')]
HOLD={'h_govt':('리히텐슈타인 정부','public','state')}
STK=[('h_govt','li_llb',57)]
SITE=site(['princely','house'],'리히텐슈타인엔 정부가 지정한 기업집단 명단이 없어요. 대공 가문, 국가, 가문 신탁 기준으로 묶었어요.',
 '대공 가문이 세계적 프라이빗 은행 LGT를 직접 가져요.','대공 가문과 유출 자료의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '2008년 LGT 고객 자료가 독일 정보기관에 팔려 유럽 탈세 수사가 이어졌어요.','대공 가문과 2008년 사건을 넣었어요.','정부가 LLB 약 57%를 가져요.')
FEAT='<li><b>군주가 은행 소유:</b> 대공 가문이 LGT를 100% 가져요.</li><li><b>재단·신탁:</b> 가문 재산을 지키는 재단 제도로 유명해요.</li>'
POL='공개 자료로 확인한 내용만 넣었어요.'
