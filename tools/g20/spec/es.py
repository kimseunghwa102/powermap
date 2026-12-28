import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('es','스페인','ESP','SPAIN',40.42,-3.70,'마드리드','BME','https://stockanalysis.com/list/largest-companies-in-spain/','스페인 경제는 어떤 가문과 국가가 쥐고 있을까',317,None)
META['defmk']='USL'
MINCAP=0
KO={'ITX.MC':('인디텍스(자라)',C),'IBE.MC':('이베르드롤라',P_),'SAN.MC':('산탄데르 은행',F),'BBVA.MC':('BBVA',F),'CABK.MC':('카이샤뱅크',F),'ELE.MC':('엔데사',P_),'AENA.MC':('아에나(공항)',T_),
'REP.MC':('렙솔',E),'NTGY.MC':('나투르지',P_),'AMS.MC':('아마데우스',I),'ACS.MC':('ACS 건설',B),'TEF.MC':('텔레포니카',TEL),'CLNX.MC':('셀넥스',TEL),'SAB.MC':('사바델 은행',F),'EDPR.LS':('EDP 재생에너지',P_),
'MAP.MC':('마프레',F),'IDR.MC':('인드라',S_),'PUIG.MC':('푸이그',C),'BKT.MC':('방킨테르',F),'ANA.MC':('아시오나',B),'RED.MC':('레데이아(전력망)',P_),'UNI.MC':('우니카하 은행',F),'GRF.MC':('그리폴스',H),
'FCC.MC':('FCC 건설',B),'ENG.MC':('에나가스',E),'SCYR.MC':('사시르',B),'CIRSA.MC':('시르사',C),'EBRO.MC':('에브로 푸즈',C),'MEL.MC':('멜리아 호텔',C),'ANE.MC':('아시오나 에네르히아',P_)}
UNLISTED=[('es_pontegadea','Pontegadea Inversiones','폰테가데아',X,'아만시오 오르테가의 투자회사. 인디텍스 대주주','ortega'),('es_criteria','CriteriaCaixa','크리테리아카이샤',X,'라카이샤 은행재단의 투자회사','caixa'),
('es_sepi','SEPI','국가산업지분공사(SEPI)',X,'국가 지분을 관리하는 정부 지주회사','state'),('es_mercadona','Mercadona','메르카도나',C,'후안 로이그 가문의 비상장 슈퍼마켓 체인(스페인 최대)','roig'),('es_elcorte','El Corte Inglés',"엘코르테잉글레스",C,'비상장 백화점 그룹','')]
GROUPS=[('ortega','오르테가 가문(인디텍스)','아만시오 오르테가',C,False,['ITX.MC','es_pontegadea']),('caixa','라카이샤 재단(크리테리아)','라카이샤 은행재단',F,False,['CABK.MC','es_criteria']),
('botin','보틴 가문(산탄데르)','아나 보틴',F,False,['SAN.MC']),('state','국가(SEPI·에나이레)','스페인 정부',X,True,['AENA.MC','RED.MC','IDR.MC','es_sepi']),('entrecanales','엔트레카날레스 가문(아시오나)','호세 마누엘 엔트레카날레스',B,False,['ANA.MC','ANE.MC']),
('perez','플로렌티노 페레스(ACS)','플로렌티노 페레스',B,False,['ACS.MC']),('puig','푸이그 가문','마르크 푸이그',C,False,['PUIG.MC']),('slim','슬림 가문(멕시코)','카를로스 슬림',B,True,['FCC.MC']),
('mapfre','마프레 재단','마프레 재단',F,False,['MAP.MC']),('grifols','그리폴스 가문','그리폴스 가문',H,False,['GRF.MC']),('roig','로이그 가문(메르카도나)','후안 로이그',C,False,['es_mercadona']),('escarrer','에스카레르 가문(멜리아)','가브리엘 에스카레르',C,False,['MEL.MC'])]
ENT=[('govt','총리·내각','당·국가','스페인 총리와 장관'),('psoe','사회노동당(PSOE)','당·국가','중도좌파 정당. 2018년부터 집권'),('pp','국민당(PP)','당·국가','중도우파 제1야당'),
('sanchez','산체스 집안','정관계','페드로 산체스(총리 2018~)'),('royal','스페인 왕실(부르봉 가문)','정관계','국왕 펠리페 6세(2014~). 부친 후안 카를로스 1세(재위 1975~2014)'),('rato','로드리고 라토','정관계','전 부총리·경제장관, 전 IMF 총재')]
SRC={'w_ortega':('위키백과, 아만시오 오르테가',W+'Amancio_Ortega'),'w_botin':('위키백과, 아나 보틴',W+'Ana_Botín'),'w_criteria':('위키백과, 크리테리아카이샤',W+'CriteriaCaixa'),'w_sepi':('위키백과, SEPI',W+'Sociedad_Estatal_de_Participaciones_Industriales'),
'w_tef':('위키백과, 텔레포니카',W+'Telefónica'),'w_sanchez':('위키백과, 페드로 산체스',W+'Pedro_Sánchez'),'w_felipe':('위키백과, 펠리페 6세',W+'Felipe_VI'),'w_jc':('위키백과, 후안 카를로스 1세',W+'Juan_Carlos_I'),
'w_cristina':('위키백과, 크리스티나 공주',W+'Infanta_Cristina_of_Spain'),'w_perez':('위키백과, 플로렌티노 페레스',W+'Florentino_Pérez'),'w_acciona':('위키백과, 아시오나',W+'Acciona'),'w_aena':('위키백과, 아에나',W+'Aena'),'w_mapfre':('위키백과, 마프레',W+'Mapfre'),'w_fcc':('위키백과, FCC',W+'FCC_(company)')}
REL=[('f01','family','ortega','아만시오 오르테가','ortega','마르타 오르테가','w_ortega','부녀. 마르타 오르테가는 인디텍스 회장(2022~)',None),('m01','marriage','ortega','아만시오 오르테가','ortega','故 로살리아 메라','w_ortega','인디텍스 공동 창업자. 1986년 이혼','divorced'),
('f02','family','ortega','故 로살리아 메라','ortega','산드라 오르테가 메라','w_ortega','모녀',None),('f03','family','botin','故 에밀리오 보틴','botin','아나 보틴','w_botin','부녀. 아나 보틴은 산탄데르 회장(2014~)',None),
('m02','marriage','royal','펠리페 6세','royal','레티시아 왕비','w_felipe','2004년 결혼',None),('f04','family','royal','후안 카를로스 1세','royal','펠리페 6세','w_jc','부자',None),('m03','marriage','royal','후안 카를로스 1세','royal','소피아 왕비','w_jc','1962년 결혼',None),
('f05','family','royal','후안 카를로스 1세','royal','크리스티나 공주','w_cristina','부녀',None),('m04','marriage','royal','크리스티나 공주','royal','이냐키 우르단가린','w_cristina','1997년 결혼, 2024년 이혼','divorced'),
('m05','marriage','sanchez','페드로 산체스','sanchez','베고냐 고메스','w_sanchez','2006년 결혼',None),('pt01','party','sanchez','페드로 산체스','govt','','w_sanchez','총리(2018~)',None),('pt02','party','sanchez','페드로 산체스','psoe','','w_sanchez','사회노동당 사무총장',None),
('pt03','party','rato','로드리고 라토','govt','','w_sepi','부총리·경제장관(1996~2004)',None),('pt04','party','rato','로드리고 라토','pp','','w_sepi','국민당 소속',None),('o01','org','state','','govt','','w_sepi','SEPI는 재무부 산하 국가 지주회사',None)]
PROF={'ortega:아만시오 오르테가':('인디텍스 창업자',['인디텍스 약 59%(폰테가데아 등)'],'w_ortega'),'botin:아나 보틴':('산탄데르 회장',[],'w_botin'),'perez:플로렌티노 페레스':('ACS 회장, 레알 마드리드 회장',['ACS 약 14%'],'w_perez'),'sanchez:페드로 산체스':('총리',[],'w_sanchez')}
OWN=[('아만시오 오르테가','ortega',None,None,'인디텍스 약 59%'),('보틴 가문','botin',None,None,'산탄데르'),('엔트레카날레스 가문','entrecanales',None,None,'아시오나 과반'),('플로렌티노 페레스','perez',None,None,'ACS'),('푸이그 가문','puig',None,None,'푸이그 의결권 과반'),('후안 로이그','roig',None,None,'메르카도나(비상장)')]
HOLD={'h_sepi':('국가산업지분공사(SEPI)','public','state'),'h_enaire':('에나이레(국영 항공관제)','public','state'),'h_frob':('은행구조조정기금(FROB)','public','state'),'h_criteria':('크리테리아카이샤','foundation','caixa'),
'h_pontegadea':('폰테가데아·파르틀레르(오르테가)','holdco','ortega'),'h_stc':('사우디텔레콤(STC)','holdco',None),'h_fmapfre':('마프레 재단','foundation','mapfre'),'h_carso':('인베르소라 카르소(슬림)','holdco','slim')}
STK=[('h_pontegadea','ITX.MC',59),('h_criteria','CABK.MC',31),('h_frob','CABK.MC',17),('h_criteria','NTGY.MC',26),('h_criteria','TEF.MC',10),('h_sepi','TEF.MC',10),('h_stc','TEF.MC',9.97),
('h_enaire','AENA.MC',51),('h_sepi','RED.MC',20),('h_sepi','ENG.MC',5),('h_sepi','IDR.MC',28),('h_fmapfre','MAP.MC',70),('h_carso','FCC.MC',70)]
SITE=site(['ortega','royal'],'스페인엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(오르테가·보틴·엔트레카날레스 등), 은행재단(라카이샤), 국가(SEPI) 기준으로 묶었어요.',
 '인디텍스 한 곳이 가장 크고, 국가 지주회사 SEPI와 라카이샤 재단이 통신·전력·은행 지분을 나눠 가져요.','왕실·총리·정당과 재계 가문의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '아만시오 오르테가는 인디텍스를 첫 부인 로살리아 메라와 함께 세웠고, 딸 마르타가 회장이에요. 크리스티나 공주와 이냐키 우르단가린은 2024년 이혼했어요.','산체스 총리(사회노동당), 왕실, 라토 전 부총리를 넣었어요.',
 '폰테가데아 등이 인디텍스 약 59%, 라카이샤 재단이 카이샤뱅크 약 31%·나투르지 약 26%, SEPI·STC·라카이샤가 텔레포니카 약 10%씩, 국영 에나이레가 아에나 51%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>은행재단:</b> 라카이샤 재단이 투자회사 크리테리아로 은행·가스·통신 지분을 가져요.</li><li><b>국가 지주회사 SEPI:</b> 텔레포니카·인드라·레데이아 지분을 정부가 관리해요.</li><li><b>왕실:</b> 후안 카를로스 1세는 해외 자산 의혹 속에 2020년 아랍에미리트로 떠났고, 2021년 판도라 페이퍼스에도 이름이 나왔어요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 산체스 총리(사회노동당), 펠리페 6세와 왕실, 라토 전 부총리예요.'
