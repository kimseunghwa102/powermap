import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('cl','칠레','CHL','CHILE',-33.45,-70.67,'산티아고','BCS','https://stockanalysis.com/list/largest-companies-in-chile/','칠레 경제는 어떤 가문이 쥐고 있을까',153,None)
MINCAP=0
KO={'CHILE.SN':('칠레 은행',F),'FALABELLA.SN':('팔라벨라',C),'LTM.SN':('LATAM 항공',T_),'BSANTANDER.SN':('산탄데르 칠레',F),'SQM.B.SN':('SQM(칠레 화학광업)',E),'BCI.SN':('BCI 은행',F),'COPEC.SN':('엠프레사스 코펙',E),
'ENELAM.SN':('에넬 아메리카스',P_),'QUINENCO.SN':('키녠코(룩식)',X),'MALLPLAZA.SN':('몰 플라사',R),'ENELCHILE.SN':('에넬 칠레',P_),'CENCOSUD.SN':('센코수드',C),'ANDINA.B.SN':('안디나 보틀링',C),'ANTARCHILE.SN':('안타르칠레(안헬리니)',X),
'COLBUN.SN':('콜분',P_),'VAPORES.SN':('CSAV(해운)',T_),'CMPC.SN':('CMPC(펄프·제지)',E),'CCU.SN':('CCU(맥주·음료)',C),'ENTEL.SN':('엔텔',TEL),'PARAUCO.SN':('파르케 아라우코',R),'BICE.SN':('비세코프',F),'SK.SN':('시그도 코퍼스',B)}
UNLISTED=[('cl_codelco','Codelco','코델코(국영 구리)',E,'세계 최대 구리 회사. 국가 100%','state'),('cl_enap','ENAP','ENAP(국영 석유)',E,'국가 100%','state'),('cl_bancoestado','BancoEstado','반코에스타도',F,'국영 은행','state'),
('cl_antofagasta','Antofagasta plc','안토파가스타(런던 상장)',E,'룩식 가문 구리 회사. 런던 상장','luksic')]
GROUPS=[('luksic','룩식 가문','안드로니코 룩식',X,False,['QUINENCO.SN','CHILE.SN','VAPORES.SN','CCU.SN','cl_antofagasta']),('angelini','안헬리니 가문','로베르토 안헬리니',E,False,['ANTARCHILE.SN','COPEC.SN']),
('solari','솔라리·델리오 가문(팔라벨라)','솔라리 가문',C,False,['FALABELLA.SN','MALLPLAZA.SN']),('paulmann','파울만 가문(센코수드)','호르스트 파울만',C,False,['CENCOSUD.SN']),('matte','마테 가문','엘리오도로 마테',E,False,['CMPC.SN','COLBUN.SN','BICE.SN']),
('ponce','폰세 레루 가문(SQM)','훌리오 폰세 레루',E,False,['SQM.B.SN']),('enel','에넬(이탈리아 국영)','에넬',P_,True,['ENELAM.SN','ENELCHILE.SN']),('santander','산탄데르(스페인)','산탄데르',F,True,['BSANTANDER.SN']),
('yarur','야루르 가문(BCI)','루이스 엔리케 야루르',F,False,['BCI.SN']),('state','국가(코델코 등)','칠레 정부',E,True,['cl_codelco','cl_enap','cl_bancoestado'])]
ENT=[('govt','대통령·내각','당·국가','칠레 대통령과 장관'),('pinera','피녜라 집안','정관계','세바스티안 피녜라(대통령 2010~2014, 2018~2022, 2024년 사망). 사업가 출신(LAN 항공 대주주였음)'),
('pinochet','피노체트 집안','정관계','아우구스토 피노체트(군사 독재 1973~1990)'),('boric','가브리엘 보리치','정관계','대통령(2022~2026)'),('kast','호세 안토니오 카스트','정관계','대통령(2026.3~), 공화당')]
SRC={'w_luksic':('위키백과, 룩식 그룹',W+'Luksic_Group'),'w_angelini':('위키백과, 안헬리니 그룹',W+'Angelini_Group'),'w_paulmann':('위키백과, 호르스트 파울만',W+'Horst_Paulmann'),'w_matte':('위키백과, 엘리오도로 마테',W+'Eliodoro_Matte'),
'w_ponce':('위키백과, 훌리오 폰세 레루',W+'Julio_Ponce_Lerou'),'w_pinera':('위키백과, 세바스티안 피녜라',W+'Sebastián_Piñera'),'w_boric':('위키백과, 가브리엘 보리치',W+'Gabriel_Boric'),'w_kast':('위키백과, 호세 안토니오 카스트',W+'José_Antonio_Kast'),'w_codelco':('위키백과, 코델코',W+'Codelco')}
REL=[('m01','marriage','ponce','훌리오 폰세 레루','pinochet','베로니카 피노체트','w_ponce','피노체트의 딸과 결혼(이혼). 피노체트 정권 때 국영 SQM을 민영화하며 인수','divorced'),
('f01','family','luksic','故 안드로니코 룩식 아바로아','luksic','안드로니코 룩식','w_luksic','부자. 룩식 가문은 칠레 최대 재벌',None),('f02','family','luksic','故 안드로니코 룩식 아바로아','luksic','장파울로 룩식','w_luksic','부자',None),
('f03','family','angelini','故 아나클레토 안헬리니','angelini','로베르토 안헬리니','w_angelini','삼촌·조카',None),('pt01','party','pinera','세바스티안 피녜라','govt','','w_pinera','대통령(2010~2014, 2018~2022)',None),
('pt02','party','boric','가브리엘 보리치','govt','','w_boric','대통령(2022.3~2026.3)',None),('pt03','party','kast','호세 안토니오 카스트','govt','','w_kast','대통령(2026.3~)',None),
('o02','org','state','','govt','','w_codelco','코델코는 국가 100%',None)]
PROF={'luksic:안드로니코 룩식':('키녠코 회장',['키녠코(가문 지배)'],'w_luksic'),'paulmann:호르스트 파울만':('센코수드 창업자',['센코수드 과반(가문)'],'w_paulmann'),'ponce:훌리오 폰세 레루':('SQM 전 회장',['SQM(파우 지주회사 경유)'],'w_ponce'),'pinera:세바스티안 피녜라':('전 대통령',[],'w_pinera')}
OWN=[('룩식 가문','luksic',None,None,'키녠코 → 칠레 은행·CSAV·CCU, 안토파가스타'),('안헬리니 가문','angelini',None,None,'안타르칠레 → 코펙'),('파울만 가문','paulmann',None,None,'센코수드'),('마테 가문','matte',None,None,'CMPC·콜분'),('폰세 레루 가문','ponce',None,None,'SQM')]
HOLD={'h_tianqi':('톈치리튬(중국)','holdco',None),'h_enel':('에넬(이탈리아)','holdco','enel'),'h_govt':('칠레 정부','public','state'),'h_citi':('씨티그룹','holdco',None)}
STK=[('QUINENCO.SN','CHILE.SN',51),('ANTARCHILE.SN','COPEC.SN',61),('h_tianqi','SQM.B.SN',22),('h_enel','ENELAM.SN',82),('h_enel','ENELCHILE.SN',64),('h_govt','cl_codelco',100),('QUINENCO.SN','VAPORES.SN',66)]
SITE=site(['luksic','pinochet'],'칠레엔 정부가 지정한 기업집단 명단이 없어요. 재벌 가문(룩식·안헬리니·마테·파울만·솔라리), 국가(코델코), 외국 모회사(에넬·산탄데르) 기준으로 묶었어요.',
 '룩식·안헬리니·마테 같은 몇몇 가문이 은행·에너지·제지를 나눠 가져요.','재벌 가문과 대통령·피노체트 집안의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '리튬 회사 SQM을 키운 훌리오 폰세 레루는 피노체트의 사위였어요. 피녜라 전 대통령은 LAN 항공 대주주였던 사업가예요.','피녜라·보리치·카스트 대통령과 피노체트 집안을 넣었어요.',
 '키녠코(룩식)가 칠레 은행 약 51%, 안타르칠레(안헬리니)가 코펙 약 61%, 중국 톈치리튬이 SQM 약 22%, 에넬이 에넬 아메리카스 약 82%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>피노체트 시대 민영화:</b> SQM처럼 군사 정권 때 국영 회사를 사들인 가문이 지금도 지배해요.</li><li><b>구리는 국가:</b> 세계 최대 구리 회사 코델코는 국가 소유예요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 피녜라·보리치·카스트 대통령과 피노체트의 사위 폰세 레루예요.'
