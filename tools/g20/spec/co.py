import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('co','콜롬비아','COL','COLOMBIA',4.71,-74.07,'보고타','BVC','https://stockanalysis.com/list/largest-companies-in-colombia/','콜롬비아 경제는 어떤 가문이 쥐고 있을까',63,None)
MINCAP=0
KO={'NUTRESA.CN':('그루포 누트레사',C),'ECOPETROL.CN':('에코페트롤',E),'CIBEST.CN':('그루포 시베스트(반콜롬비아)',F),'ISA.CN':('ISA(송전)',P_),'GEB.CN':('보고타 에너지 그룹',P_),'GRUPOSURA.CN':('그루포 수라',F),'PFDAVIGRP.CN':('다비비엔다',F),
'GRUPOAVAL.CN':('그루포 아발',F),'GRUPOARGOS.CN':('그루포 아르고스',X),'CEMARGOS.CN':('세멘토스 아르고스',B),'BOGOTA.CN':('보고타 은행',F),'COLTEL.CN':('콜롬비아 텔레코무니카시오네스',TEL),'PROMIGAS.CN':('프로미가스',E),'EXITO.CN':('알마세네스 엑시토',C),
'CORFICOLCF.CN':('코르피콜롬비아나',F),'GRUBOLIVAR.CN':('그루포 볼리바르',F),'RCNTELEVI.CN':('RCN 텔레비시온',M_),'BBVACOL.CN':('BBVA 콜롬비아',F),'CELSIA.CN':('셀시아',P_),'TERPEL.CN':('테르펠',E),'OCCIDENTE.CN':('옥시덴테 은행',F),'POPULAR.CN':('포풀라르 은행',F),'CARACOLTV.CN':('카라콜 TV',M_)}
UNLISTED=[('co_valorem','Grupo Valorem','그루포 발로렘(산토도밍고 가문)',X,'산토도밍고 가문 지주. 카라콜 TV·엘 에스펙타도르','santodomingo'),('co_oal','Organización Ardila Lülle','아르딜라 륄레 그룹',C,'포스토본·RCN','ardila'),
('co_eltiempo','Casa Editorial El Tiempo','엘 티엠포 신문사',M_,'2012년 사르미엔토 앙굴로가 산토스 가문 등에게서 인수','sarmiento'),('co_gilinski','Grupo Gilinski','길린스키 그룹',X,'하이메 길린스키 가문. 2023년부터 누트레사 지배','gilinski')]
GROUPS=[('state','국가','콜롬비아 정부',E,True,['ECOPETROL.CN','ISA.CN']),('bogota','보고타시','보고타시',P_,True,['GEB.CN']),('sarmiento','사르미엔토 앙굴로 가문(아발)','루이스 카를로스 사르미엔토 앙굴로',F,False,['GRUPOAVAL.CN','BOGOTA.CN','OCCIDENTE.CN','POPULAR.CN','CORFICOLCF.CN','PROMIGAS.CN','co_eltiempo']),
('gea','안티오키아 재계(GEA: 수라·아르고스)','그루포 수라',F,False,['GRUPOSURA.CN','GRUPOARGOS.CN','CEMARGOS.CN','CIBEST.CN','CELSIA.CN']),('gilinski','길린스키 가문','하이메 길린스키',C,False,['NUTRESA.CN','co_gilinski']),('bolivar','볼리바르(코르테스 가문)','볼리바르 그룹',F,False,['GRUBOLIVAR.CN','PFDAVIGRP.CN']),
('santodomingo','산토도밍고 가문','산토도밍고 가문',M_,False,['CARACOLTV.CN','co_valorem']),('ardila','아르딜라 륄레 가문','아르딜라 륄레 가문',C,False,['RCNTELEVI.CN','co_oal']),('calleja','칼레하 그룹(엘살바도르)','칼레하 가문',C,False,['EXITO.CN']),('copec','코펙(칠레 안젤리니)','안젤리니 가문',E,False,['TERPEL.CN']),('telefonica','텔레포니카(스페인)','텔레포니카',TEL,False,['COLTEL.CN'])]
ENT=[('govt','대통령·내각','당·국가','콜롬비아 대통령과 장관'),('petro','구스타보 페트로','정관계','대통령(2022~2026). 좌파 첫 대통령'),('santos','산토스 가문','정관계','엘 티엠포 신문 가문. 후안 마누엘 산토스 전 대통령'),('uribe','알바로 우리베','정관계','전 대통령(2002~2010)'),
('pacto','역사적 협약(Pacto Histórico)','당·국가','페트로의 좌파 연합')]
SRC={'w_aval':('위키백과, 그루포 아발',W+'Grupo_Aval'),'w_lcsa':('위키백과, 루이스 카를로스 사르미엔토',W+'Luis_Carlos_Sarmiento'),'w_et':('위키백과, 엘 티엠포',W+'El_Tiempo_(Colombia)'),'w_jms':('위키백과, 후안 마누엘 산토스',W+'Juan_Manuel_Santos'),
'w_petro':('위키백과, 구스타보 페트로',W+'Gustavo_Petro'),'w_eco':('위키백과, 에코페트롤',W+'Ecopetrol'),'w_nut':('위키백과, 그루포 누트레사',W+'Grupo_Nutresa'),'w_gea':('위키백과, 안티오키아 재계 그룹',W+'Grupo_Empresarial_Antioque%C3%B1o'),'w_sd':('위키백과, 산토도밍고 가문',W+'Julio_Mario_Santo_Domingo'),'w_uribe':('위키백과, 알바로 우리베',W+'%C3%81lvaro_Uribe')}
REL=[('f01','family','santos','故 에두아르도 산토스','santos','후안 마누엘 산토스','w_jms','큰할아버지와 조카손자. 에두아르도도 대통령(1938~1942)',None),('o01','org','sarmiento','','santos','','w_et','2012년 사르미엔토 앙굴로가 산토스 가문과 스페인 플라네타에게서 엘 티엠포를 인수',None),
('pt01','party','petro','구스타보 페트로','govt','','w_petro','대통령(2022.8~2026.8)',None),('pt02','party','petro','구스타보 페트로','pacto','','w_petro','역사적 협약 대표 후보',None),('pt03','party','santos','후안 마누엘 산토스','govt','','w_jms','대통령(2010~2018). 2016년 노벨 평화상',None),
('pt04','party','uribe','알바로 우리베','govt','','w_uribe','대통령(2002~2010). 2025년 증인 매수 혐의 1심 유죄, 항소심에서 뒤집힘',None),('o02','org','state','','govt','','w_eco','정부가 에코페트롤 약 88.5%를 보유하고 에코페트롤이 ISA 약 51%를 가짐',None),
('f02','family','santodomingo','故 훌리오 마리오 산토도밍고','santodomingo','알레한드로 산토도밍고','w_sd','부자. 바바리아 맥주를 SAB밀러에 팔고 AB 인베브 대주주가 됨',None)]
PROF={'sarmiento:루이스 카를로스 사르미엔토 앙굴로':('그루포 아발 창업자. 콜롬비아 최고 부자',['그루포 아발 과반'],'w_lcsa'),'gilinski:하이메 길린스키':('길린스키 그룹 회장',['누트레사 약 87%(IHC와 함께)'],'w_nut')}
OWN=[('사르미엔토 앙굴로 가문','sarmiento',None,None,'아발 은행 그룹·엘 티엠포'),('산토도밍고 가문','santodomingo',None,None,'발로렘·AB 인베브 지분'),('아르딜라 륄레 가문','ardila',None,None,'포스토본·RCN'),('길린스키 가문','gilinski',None,None,'누트레사·GNB 수다메리스')]
HOLD={'h_govt':('콜롬비아 정부','public','state'),'h_bogota':('보고타시','public','bogota'),'h_calleja':('칼레하 그룹','holdco','calleja'),'h_copec':('코펙','holdco','copec')}
STK=[('h_govt','ECOPETROL.CN',88.5),('ECOPETROL.CN','ISA.CN',51.4),('h_bogota','GEB.CN',65.7),('co_gilinski','NUTRESA.CN',87),('GRUPOSURA.CN','CIBEST.CN',46),('GRUPOARGOS.CN','CEMARGOS.CN',55),('GRUPOARGOS.CN','CELSIA.CN',52),('h_calleja','EXITO.CN',86),('h_copec','TERPEL.CN',58),('GRUPOAVAL.CN','BOGOTA.CN',69)]
SITE=site(['sarmiento','santos'],'콜롬비아엔 정부가 지정한 기업집단 명단이 없어요. 가문 그룹(사르미엔토·산토도밍고·아르딜라·길린스키), 안티오키아 재계(GEA), 국가 기준으로 묶었어요.',
 '국가가 에코페트롤을, 사르미엔토 앙굴로 가문이 은행 넷과 최대 신문을 쥐고 있어요.','대통령 가문과 재계의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '산토스 집안은 대통령 둘을 낸 신문 가문이었고, 그 신문 엘 티엠포는 2012년 은행 재벌 사르미엔토에게 팔렸어요.','페트로·산토스·우리베 대통령을 넣었어요.',
 '정부가 에코페트롤 약 88.5%, 보고타시가 보고타 에너지 그룹 약 66%, 길린스키 가문이 누트레사 약 87%, 그루포 수라가 반콜롬비아 지주 약 46%를 가져요.')
FEAT='<li><b>안티오키아 재계(GEA):</b> 메데인 재계가 수라·아르고스로 서로 지분을 얽어 왔다가 2024년 풀었어요.</li><li><b>언론 재벌:</b> 방송·신문이 재벌 가문 소유예요.</li>'
POL='공개 자료로 확인한 직책, 가족 관계, 재판 결과만 넣었어요. 페트로·산토스·우리베 대통령이에요.'
