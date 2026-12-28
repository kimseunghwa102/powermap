import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('dk','덴마크','DNK','DENMARK',55.68,12.57,'코펜하겐','CPH','https://stockanalysis.com/list/largest-companies-in-denmark/','덴마크 경제는 어떤 재단이 쥐고 있을까',151,None)
MINCAP=0
KO={'NOVO.B.CO':('노보 노디스크',H),'DSV.CO':('DSV',T_),'MAERSK.B.CO':('AP 묄러-머스크',T_),'DANSKE.CO':('단스케 은행',F),'GMAB.CO':('젠맵',H),'NSIS.B.CO':('노보네시스',H),'ORSTED.CO':('외르스테드',P_),'VWS.CO':('베스타스',P_),
'CARL.B.CO':('칼스버그',C),'ASND':('아센디스 파마',H),'COLO.B.CO':('콜로플라스트',H),'TRYG.CO':('트뤼그 보험',F),'DEMANT.CO':('데만트',H),'HLUN.B.CO':('룬드벡',H),'PNDORA.CO':('판도라',C),'ISS.CO':('ISS',C),
'ROCK.B.CO':('록울',B),'FLS.CO':('FL스미스',B),'RBREW.CO':('로열 유니브루',C),'GN.CO':('GN 스토어 노르',H),'DFDS.CO':('DFDS',T_),'KBHL.CO':('코펜하겐 공항',T_),'NKT.CO':('NKT',P_),'JYSK.CO':('유스케 은행',F),'BAKKA.OL':('바카프로스트',C)}
UNLISTED=[('dk_novoh','Novo Holdings (Novo Nordisk Foundation)','노보 홀딩스(노보 노디스크 재단)',X,'세계 최대급 자선재단. 노보 노디스크 의결권 약 77%','novo'),('dk_apmh','A.P. Møller Holding','AP 묄러 홀딩',X,'머스크 가문 지주회사','maersk'),
('dk_carlf','Carlsberg Foundation','칼스버그 재단',X,'칼스버그 의결권 약 76%','carlsberg'),('dk_lundf','Lundbeck Foundation','룬드벡 재단',X,'룬드벡 의결권 약 70%','lundbeck'),('dk_lego','LEGO Group','레고',C,'커크 크리스티안센 가문(KIRKBI 75%)·레고 재단 25%','lego'),
('dk_kirkbi','KIRKBI','커크비(레고 가문)',X,'커크 크리스티안센 가문 투자회사','lego'),('dk_bestseller','Bestseller','베스트셀러',C,'안데르스 홀크 포울센 소유 의류 회사','povlsen'),('dk_heartland','Heartland','하트랜드(포울센)',X,'포울센 투자회사. 자란도·아소스 지분','povlsen'),
('dk_danfoss','Danfoss','단포스',B,'클라우센 가문과 재단 소유','clausen'),('dk_wdi','William Demant Invest','윌리엄 데만트 인베스트',X,'데만트 재단 투자회사','demant')]
GROUPS=[('novo','노보 노디스크 재단','노보 홀딩스',H,False,['NOVO.B.CO','NSIS.B.CO','dk_novoh']),('maersk','머스크 가문(묄러)','로베르트 머스크 우글라',T_,False,['MAERSK.B.CO','DANSKE.CO','dk_apmh']),
('carlsberg','칼스버그 재단','칼스버그 재단',C,False,['CARL.B.CO','dk_carlf']),('lundbeck','룬드벡 재단','룬드벡 재단',H,False,['HLUN.B.CO','ALK.B.CO','dk_lundf']),('lego','커크 크리스티안센 가문(레고)','쇨 커크 크리스티안센',C,False,['dk_lego','dk_kirkbi']),
('povlsen','홀크 포울센 가문(베스트셀러)','안데르스 홀크 포울센',C,False,['dk_bestseller','dk_heartland']),('clausen','클라우센 가문(단포스)','클라우센 가문',B,False,['dk_danfoss']),('demant','데만트 재단','윌리엄 데만트 재단',H,False,['DEMANT.CO','dk_wdi']),
('state','국가','덴마크 정부',P_,True,['ORSTED.CO','KBHL.CO']),('tryg','트뤼그헤드 그룹','트뤼그헤드 그룹(회원 소유)',F,False,['TRYG.CO']),('lh','루이스-한센 가문','루이스-한센 가문',H,False,['COLO.B.CO'])]
ENT=[('govt','총리·내각','당·국가','덴마크 총리와 장관'),('royal','덴마크 왕실','정관계','국왕 프레데리크 10세(2024~)'),('socdem','사회민주당','당·국가','중도좌파. 2019년부터 집권'),('frederiksen','메테 프레데릭센','정관계','총리(2019~)')]
SRC={'w_novo':('위키백과, 노보 노디스크 재단',W+'Novo_Nordisk_Foundation'),'w_maersk':('위키백과, AP 묄러-머스크',W+'A.P._Moller-Maersk'),'w_mmm':('위키백과, 메르스크 맥키니 묄러',W+'M%C3%A6rsk_Mc-Kinney_M%C3%B8ller'),'w_carl':('위키백과, 칼스버그 재단',W+'Carlsberg_Foundation'),
'w_lund':('위키백과, 룬드벡 재단',W+'Lundbeck_Foundation'),'w_lego':('위키백과, 레고 그룹',W+'The_Lego_Group'),'w_kkk':('위키백과, 쇨 커크 크리스티안센',W+'Kjeld_Kirk_Kristiansen'),'w_ahp':('위키백과, 안데르스 홀크 포울센',W+'Anders_Holch_Povlsen'),
'w_dan':('위키백과, 단포스',W+'Danfoss'),'w_f10':('위키백과, 프레데리크 10세',W+'Frederik_X'),'w_mf':('위키백과, 메테 프레데릭센',W+'Mette_Frederiksen'),'w_orsted':('위키백과, 외르스테드',W+'%C3%98rsted_(company)')}
REL=[('f01','family','maersk','故 메르스크 맥키니 묄러','maersk','아네 머스크 묄러 우글라','w_mmm','부녀',None),('f02','family','maersk','아네 머스크 묄러 우글라','maersk','로베르트 머스크 우글라','w_maersk','모자. 아들이 AP 묄러 홀딩 대표·머스크 이사회 의장',None),
('f03','family','lego','故 올레 커크 크리스티안센','lego','쇨 커크 크리스티안센','w_lego','조손. 할아버지가 레고 창업(1932)',None),('f04','family','lego','쇨 커크 크리스티안센','lego','토마스 커크 크리스티안센','w_kkk','부자. 4대째',None),
('f05','family','povlsen','트로엘스 홀크 포울센','povlsen','안데르스 홀크 포울센','w_ahp','부자. 부모가 베스트셀러 창업(1975)',None),('m01','marriage','royal','프레데리크 10세','royal','메리 왕비','w_f10','2004년 결혼. 호주 출신',None),('f06','family','royal','마르그레테 2세','royal','프레데리크 10세','w_f10','모자. 2024년 1월 양위',None),
('pt01','party','frederiksen','메테 프레데릭센','govt','','w_mf','총리(2019~)',None),('pt02','party','frederiksen','메테 프레데릭센','socdem','','w_mf','사회민주당 대표',None),('o01','org','state','','govt','','w_orsted','정부가 외르스테드 약 50%를 보유',None)]
PROF={'povlsen:안데르스 홀크 포울센':('베스트셀러 소유주. 덴마크 최고 부자권',['베스트셀러 100%','자란도·아소스 지분(하트랜드 경유)'],'w_ahp'),'lego:쇨 커크 크리스티안센':('레고 3대 오너',['KIRKBI 경유 레고 75%'],'w_kkk'),'maersk:로베르트 머스크 우글라':('AP 묄러 홀딩 대표',['머스크 의결권 과반(홀딩·재단 경유)'],'w_maersk')}
OWN=[('머스크 가문','maersk',None,None,'AP 묄러 홀딩→머스크·단스케 은행'),('커크 크리스티안센 가문','lego',None,None,'레고(비상장)'),('홀크 포울센 가문','povlsen',None,None,'베스트셀러(비상장)'),('클라우센 가문','clausen',None,None,'단포스(비상장)')]
HOLD={'h_govt':('덴마크 정부','public','state'),'h_trygg':('트뤼그헤드 그룹','foundation','tryg')}
STK=[('dk_novoh','NOVO.B.CO',28),('dk_novoh','NSIS.B.CO',25),('dk_apmh','MAERSK.B.CO',41),('dk_apmh','DANSKE.CO',21),('dk_carlf','CARL.B.CO',30),('dk_lundf','HLUN.B.CO',70),('h_govt','ORSTED.CO',50),('h_trygg','TRYG.CO',46),('dk_kirkbi','dk_lego',75),('dk_wdi','DEMANT.CO',55)]
SITE=site(['novo','maersk'],'덴마크엔 정부가 지정한 기업집단 명단이 없어요. 기업 재단(노보·칼스버그·룬드벡), 지배 가문(머스크·레고·베스트셀러), 국가 기준으로 묶었어요.',
 '노보 노디스크 하나가 덴마크 상장사 가치의 큰 몫이고, 재단이 의결권을 쥐고 있어요.','왕실·총리와 재단·가문의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '머스크는 4대째, 레고는 3~4대째 가문이 이끌어요. 재단이 회사를 소유하는 구조가 흔해요.','프레데릭센 총리(사회민주당)와 왕실을 넣었어요.',
 '노보 재단이 노보 노디스크 자본 약 28%(의결권 약 77%), AP 묄러 홀딩이 머스크 약 41%와 단스케 은행 약 21%, 정부가 외르스테드 약 50%를 가져요.')
FEAT='<li><b>기업 재단 소유:</b> 노보·칼스버그·룬드벡 재단이 A주로 의결권을 쥐어 적대적 인수를 막아요.</li><li><b>비상장 가문 대기업:</b> 레고·베스트셀러·단포스는 상장하지 않았어요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 프레데릭센 총리와 국왕 프레데리크 10세예요.'
