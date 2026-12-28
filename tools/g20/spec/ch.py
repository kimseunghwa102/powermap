import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('ch','스위스','CHE','SWITZERLAND',46.95,7.45,'베른','SIX','https://stockanalysis.com/list/largest-companies-in-switzerland/','스위스 경제는 어떤 가문과 재단이 쥐고 있을까',264,None)
META['defmk']='USL'
MINCAP=0
KO={'ROP.SW':('로슈',H),'NOVN.SW':('노바티스',H),'NESN.SW':('네슬레',C),'ABBN.SW':('ABB',P_),'CB':('처브',F),'UBSG.SW':('UBS',F),'ZURN.SW':('취리히 보험',F),'CFR.SW':('리치몬트',C),'GLEN.L':('글렌코어',E),
'LONN.SW':('론자',H),'SREN.SW':('스위스 리',F),'GALD.SW':('갈더마',H),'HOLN.SW':('홀심',B),'GIVN.SW':('지보단',E),'SCMN.SW':('스위스콤',TEL),'SDZ.SW':('산도스',H),'STMPA.PA':('ST마이크로일렉트로닉스',SEMI),
'ALC.SW':('알콘',H),'SCHN.SW':('쉰들러',B),'SIKA.SW':('시카',E),'SLHN.SW':('스위스 라이프',F),'KNIN.SW':('퀴네앤드나겔',T_),'LISN.SW':('린트 앤 슈프륑글리',C),'EMSN.SW':('엠스케미',E),
'PGHN.SW':('파트너스 그룹',F),'BAER.SW':('율리우스 베어',F),'LOGN.SW':('로지텍',I),'UHR.SW':('스와치 그룹',C),'BARN.SW':('배리 칼리보',C),'ONON':('온 러닝',C),'FHZN.SW':('취리히 공항',T_)}
UNLISTED=[('ch_roche_fam','Hoffmann-Oeri family pool','호프만·외리 가문 주주연합',X,'로슈 의결권주 과반을 가진 창업 가문','hoffmann'),('ch_kuehne','Kühne Holding','퀴네 홀딩',X,'클라우스미하엘 퀴네의 지주회사','kuehne'),
('ch_snb','Swiss National Bank','스위스 국립은행',F,'중앙은행(주식회사, 주주는 주정부·주립은행 등)','state'),('ch_hayek','Hayek family pool','하이에크 가문 주주연합',X,'스와치 그룹 창업 가문','hayek')]
GROUPS=[('hoffmann','호프만·외리 가문(로슈)','호프만·외리 가문',H,False,['ROP.SW','ch_roche_fam']),('rupert','루퍼트 가문(남아공·리치몬트)','요한 루퍼트',C,True,['CFR.SW']),('blocher','블로허 가문(엠스케미)','마그달레나 마르툴로-블로허',E,False,['EMSN.SW']),
('kuehne','퀴네 가문','클라우스미하엘 퀴네',T_,False,['KNIN.SW','ch_kuehne']),('hayek','하이에크 가문(스와치)','닉 하이에크',C,False,['UHR.SW','ch_hayek']),('schindler','쉰들러·보날리 가문','쉰들러·보날리 가문',B,False,['SCHN.SW']),
('state','연방·주정부(스위스콤 등)','스위스 연방',TEL,True,['SCMN.SW','ch_snb','FHZN.SW'])]
ENT=[('govt','연방평의회(내각)','당·국가','스위스 7인 연방평의회'),('svp','스위스 국민당(SVP)','당·국가','우파 정당. 제1당'),('blocher_p','크리스토프 블로허','정관계','전 연방평의원(법무장관 2004~2007), 국민당 지도자. 엠스케미 소유주였음')]
SRC={'w_roche':('위키백과, 로슈',W+'Roche'),'w_blocher':('위키백과, 크리스토프 블로허',W+'Christoph_Blocher'),'w_mmb':('위키백과, 마그달레나 마르툴로-블로허',W+'Magdalena_Martullo-Blocher'),'w_kuehne':('위키백과, 클라우스미하엘 퀴네',W+'Klaus-Michael_Kühne'),
'w_hayek':('위키백과, 니콜라스 하이에크',W+'Nicolas_Hayek'),'w_swisscom':('위키백과, 스위스콤',W+'Swisscom'),'w_richemont':('위키백과, 리치몬트',W+'Richemont'),'w_glencore':('위키백과, 글렌코어',W+'Glencore')}
REL=[('f01','family','blocher_p','크리스토프 블로허','blocher','마그달레나 마르툴로-블로허','w_mmb','부녀. 딸이 엠스케미 최고경영자·국민당 연방하원의원',None),('pt01','party','blocher_p','크리스토프 블로허','govt','','w_blocher','연방평의원(2004~2007)',None),
('pt02','party','blocher_p','크리스토프 블로허','svp','','w_blocher','국민당 지도자',None),('pt03','party','blocher','마그달레나 마르툴로-블로허','svp','','w_mmb','국민당 연방하원의원(2015~)',None),
('f02','family','hayek','故 니콜라스 하이에크','hayek','닉 하이에크','w_hayek','부자. 닉 하이에크가 스와치 그룹 CEO',None),('f03','family','hayek','故 니콜라스 하이에크','hayek','나일라 하이에크','w_hayek','부녀. 나일라 하이에크가 스와치 그룹 이사회 의장',None),
('o01','org','state','','govt','','w_swisscom','연방이 스위스콤 과반(약 51%)을 보유',None)]
PROF={'kuehne:클라우스미하엘 퀴네':('퀴네앤드나겔 명예회장',['퀴네앤드나겔 약 54%(퀴네 홀딩)'],'w_kuehne'),'blocher:마그달레나 마르툴로-블로허':('엠스케미 CEO, 연방하원의원',['엠스케미(가문 과반)'],'w_mmb')}
OWN=[('호프만·외리 가문','hoffmann',None,None,'로슈 의결권주 과반'),('블로허 가문','blocher',None,None,'엠스케미 과반'),('클라우스미하엘 퀴네','kuehne',None,None,'퀴네앤드나겔 약 54%'),('하이에크 가문','hayek',None,None,'스와치 그룹 주주연합'),('요한 루퍼트','rupert',None,None,'리치몬트 의결권 지배')]
HOLD={'h_conf':('스위스 연방','public','state'),'h_roche':('호프만·외리 가문 주주연합','holdco','hoffmann'),'h_kuehne':('퀴네 홀딩','holdco','kuehne'),'h_blocher':('블로허 가문','holdco','blocher')}
STK=[('h_conf','SCMN.SW',51),('h_roche','ROP.SW',50),('h_kuehne','KNIN.SW',54),('h_blocher','EMSN.SW',70)]
SITE=site(['hoffmann','blocher'],'스위스엔 정부가 지정한 기업집단 명단이 없어요. 창업 가문(호프만·외리·블로허·퀴네·하이에크), 연방·주정부, 외국 가문 기준으로 묶었어요.',
 '제약 로슈·노바티스와 네슬레가 가장 크고, 로슈는 창업 가문이 의결권주 과반을 쥐어요.','창업 가문과 연방평의회·정당의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '엠스케미는 국민당 지도자 크리스토프 블로허의 회사였고, 지금은 딸 마그달레나가 경영하며 연방하원의원도 맡아요.','블로허 부녀와 국민당, 연방평의회를 넣었어요.',
 '호프만·외리 가문이 로슈 의결권주 약 50%, 퀴네 홀딩이 퀴네앤드나겔 약 54%, 블로허 가문이 엠스케미 약 70%, 연방이 스위스콤 약 51%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>의결권주:</b> 로슈·쉰들러·린트처럼 가문이 의결권주로 지배하는 회사가 많아요.</li><li><b>원자재 무역 중심지:</b> 글렌코어·트라피구라 같은 원자재 회사가 스위스에 모여 있어요.</li><li><b>은행 비밀주의:</b> 프라이빗뱅킹 중심지라 유출 문서에 스위스 법인이 자주 나와요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 크리스토프 블로허 전 연방평의원과 딸 마그달레나(국민당)예요.'
