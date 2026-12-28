import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('be','벨기에','BEL','BELGIUM',50.85,4.35,'브뤼셀','EBR','https://stockanalysis.com/list/largest-companies-in-belgium/','벨기에 경제는 어떤 가문이 쥐고 있을까',128,None)
MINCAP=0
KO={'ABI.BR':('AB 인베브',C),'ARGX.BR':('아젠엑스',H),'UCB.BR':('UCB',H),'KBC.BR':('KBC',F),'AGS.BR':('에이지스 보험',F),'ELI.BR':('엘리아(송전)',P_),'LOTB.BR':('로터스 베이커리스',C),'TUB.BR':('피낭시에르 드 튀비즈',X),
'SOF.BR':('소피나',X),'GBLB.BR':('GBL(브뤼셀 람베르)',X),'DIE.BR':('디테렌',A),'ACKB.BR':('아커만스 앤 반 하런',X),'SYENS.BR':('시엔스코',E),'KBCA.BR':('KBC 앙코라',X),'COLR.BR':('콜뤼트',C),'UMI.BR':('유미코아',E),
'VIO.BR':('비오할코',E),'TITC.AT':('티탄 시멘트',B),'CENER.BR':('세너지',P_),'DEME.BR':('DEME',B),'SOLB.BR':('솔베이',E),'PROX.BR':('프록시무스',TEL),'BEKB.BR':('베카에르트',E),'SOLV.BR':('솔박',X)}
UNLISTED=[('be_stich','Stichting AB InBev','AB 인베브 재단',X,'벨기에 가문과 브라질 3G 창업자가 공동 지배','abi'),('be_belfius','Belfius','벨피우스 은행',F,'정부 100% 은행','state'),('be_cera','Cera','세라 협동조합',F,'KBC 앙코라를 통한 KBC 대주주','kbc'),
('be_frere','Frère-Bourgeois / CNP','프레르 가문 지주',X,'GBL 공동 지배','frere'),('be_publit','Publi-T','퍼블리티(지자체)',P_,'엘리아 대주주','state')]
GROUPS=[('abi','AB 인베브 재단(벨기에 가문·3G)','AB 인베브 재단',C,False,['ABI.BR','be_stich']),('janssen','얀센 가문(UCB)','얀센 가문',H,False,['UCB.BR','TUB.BR']),('kbc','KBC 핵심주주(세라·보에렌본트)','KBC 앙코라',F,False,['KBC.BR','KBCA.BR','be_cera']),
('frere','프레르 가문(GBL)','프레르·데마레 가문',X,False,['GBLB.BR','be_frere']),('boel','뵐 가문(소피나)','뵐 가문',X,False,['SOF.BR']),('dieteren','디테렌 가문','디테렌 가문',A,False,['DIE.BR']),('solvay','솔베이 가문(솔박)','솔베이 가문',E,False,['SOLV.BR','SOLB.BR','SYENS.BR']),
('colruyt','콜뤼트 가문','콜뤼트 가문',C,False,['COLR.BR']),('boone','부네 가문(로터스)','부네 가문',C,False,['LOTB.BR']),('stassinopoulos','스타시노풀로스 가문(비오할코)','스타시노풀로스 가문',E,False,['VIO.BR','CENER.BR']),('ackermans','AvH','아커만스 앤 반 하런',X,False,['ACKB.BR','DEME.BR']),
('state','국가(연방·지자체)','벨기에 정부',TEL,True,['PROX.BR','ELI.BR','be_belfius','be_publit'])]
ENT=[('govt','총리·내각','당·국가','벨기에 연방 총리와 장관'),('royal','벨기에 왕실','정관계','국왕 필리프(2013~)'),('nva','신플랑드르연대(N-VA)','당·국가','플랑드르 민족주의 정당'),('dewever','바르트 더 베버르','정관계','총리(2025~)'),
('desmarais','데마레 가문(캐나다 파워 코퍼레이션)','재계','GBL을 프레르 가문과 공동 지배')]
SRC={'w_abi':('위키백과, AB 인베브',W+'AB_InBev'),'w_ucb':('위키백과, UCB',W+'UCB_(company)'),'w_kbc':('위키백과, KBC 은행',W+'KBC_Bank'),'w_gbl':('위키백과, 브뤼셀 람베르',W+'Groupe_Bruxelles_Lambert'),'w_frere':('위키백과, 알베르 프레르',W+'Albert_Fr%C3%A8re'),
'w_gall':('위키백과, 이안 갈리엔',W+'Ian_Gallienne'),'w_sofina':('위키백과, 소피나',W+'Sofina'),'w_solvay':('위키백과, 솔베이',W+'Solvay_S.A.'),'w_phil':('위키백과, 필리프 국왕',W+'Philippe_of_Belgium'),'w_dw':('위키백과, 바르트 더 베버르',W+'Bart_De_Wever'),'w_prox':('위키백과, 프록시무스',W+'Proximus_Group')}
REL=[('m01','marriage','frere','세골렌 프레르','frere','이안 갈리엔','w_gall','부부. 알베르 프레르의 사위 이안 갈리엔이 GBL CEO',None),('f01','family','frere','故 알베르 프레르','frere','제라르 프레르','w_frere','부자',None),
('o01','org','frere','','desmarais','','w_gbl','프레르 가문과 캐나다 데마레 가문이 GBL을 공동 지배',None),('m02','marriage','royal','필리프 국왕','royal','마틸드 왕비','w_phil','1999년 결혼',None),('f02','family','royal','필리프 국왕','royal','엘리자베트 왕세녀','w_phil','부녀',None),
('pt01','party','dewever','바르트 더 베버르','govt','','w_dw','총리(2025.2~)',None),('pt02','party','dewever','바르트 더 베버르','nva','','w_dw','N-VA 대표',None),('o02','org','state','','govt','','w_prox','정부가 프록시무스 약 54%, 벨피우스 100%를 보유',None)]
PROF={'frere:이안 갈리엔':('GBL CEO',['GBL(가문 지분 경유)'],'w_gall')}
OWN=[('프레르 가문','frere',None,None,'GBL→SGS·아디다스 등 지분'),('얀센 가문','janssen',None,None,'튀비즈→UCB'),('뵐 가문','boel',None,None,'소피나'),('디테렌 가문','dieteren',None,None,'디테렌'),('콜뤼트 가문','colruyt',None,None,'콜뤼트')]
HOLD={'h_govt':('벨기에 정부','public','state')}
STK=[('be_stich','ABI.BR',33),('TUB.BR','UCB.BR',36),('KBCA.BR','KBC.BR',19),('be_frere','GBLB.BR',29),('h_govt','PROX.BR',54),('be_publit','ELI.BR',44),('SOLV.BR','SOLB.BR',30),('SOLV.BR','SYENS.BR',30),('ACKB.BR','DEME.BR',62),('VIO.BR','CENER.BR',80)]
SITE=site(['frere','abi'],'벨기에엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(프레르·얀센·뵐·솔베이 등), 주주 재단·협동조합, 국가 기준으로 묶었어요.',
 '가문이 지주회사를 통해 큰 회사를 지배하는 구조가 흔해요.','왕실·총리와 재계 가문의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 'GBL은 알베르 프레르 가문과 캐나다 데마레 가문이 함께 지배하고, 프레르의 사위 이안 갈리엔이 이끌어요.','더 베버르 총리(N-VA)와 왕실을 넣었어요.',
 'AB 인베브 재단이 AB 인베브 약 33%, 튀비즈(얀센 가문)가 UCB 약 36%, 정부가 프록시무스 약 54%, 솔박이 솔베이·시엔스코 약 30%씩을 가져요.')
FEAT='<li><b>가문 지주회사:</b> 튀비즈·솔박·소피나처럼 상장 지주회사로 가문이 지배해요.</li><li><b>AB 인베브:</b> 벨기에 양조 가문과 브라질 3G가 재단으로 함께 지배해요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 더 베버르 총리와 국왕 필리프예요.'
