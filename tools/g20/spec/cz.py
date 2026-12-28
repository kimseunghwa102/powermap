import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('cz','체코','CZE','CZECHIA',50.08,14.44,'프라하','PX','https://stockanalysis.com/list/largest-companies-in-the-czech-republic/','체코 경제는 누가 쥐고 있을까',28,None,' 체코 대기업 다수는 비상장 재벌 그룹(PPF·EPH·아그로페르트)이라 비상장 주요 회사를 함께 넣음.')
MINCAP=0
KO={'CEZ.PR':('ČEZ 전력',P_),'CSG.AS':('CSG(체코슬로바크 그룹)',S_),'KOMB.PR':('코메르치니 은행',F),'MONET.PR':('모네타 은행',F),'COLT.PR':('콜트 CZ(체스카 즈브로요프카)',S_),'TABAK.PR':('필립모리스 ČR',C),'DSPW.PR':('두산 슈코다 파워',P_),'KOFOL.PR':('코폴라',C)}
UNLISTED=[('cz_ppf','PPF Group','PPF 그룹',X,'故 페트르 켈네르가 세운 투자 그룹. 통신·금융','kellner'),('cz_eph','EP Group (EPH)','EP 그룹(EPH)',P_,'다니엘 크르제틴스키의 에너지 그룹','kretinsky'),('cz_agrofert','Agrofert','아그로페르트',C,'안드레이 바비시가 세운 농식품·화학 그룹. 2017년부터 신탁에 넣음','babis'),
('cz_skoda','Škoda Auto','슈코다 자동차',A,'폭스바겐 그룹 100%','vw'),('cz_eph_wh','West Ham / Sparta Praha (stakes)','웨스트햄·스파르타 프라하 지분',M_,'크르제틴스키의 축구 구단 지분','kretinsky')]
GROUPS=[('state','국가','체코 정부',P_,True,['CEZ.PR']),('kellner','켈네르 가문(PPF)','레나타 켈네로바',X,False,['MONET.PR','cz_ppf']),('kretinsky','크르제틴스키(EPH)','다니엘 크르제틴스키',P_,False,['cz_eph','cz_eph_wh']),
('babis','바비시(아그로페르트)','안드레이 바비시',C,False,['cz_agrofert']),('strnad','스트르나드 가문(CSG)','미하우 스트르나드',S_,False,['CSG.AS']),('socgen','소시에테제네랄(프랑스)','소시에테제네랄',F,False,['KOMB.PR']),
('vw','폭스바겐(독일)','폭스바겐',A,False,['cz_skoda']),('pm','필립모리스(미국)','필립모리스',C,False,['TABAK.PR']),('doosan','두산(한국)','두산에너빌리티',P_,False,['DSPW.PR'])]
ENT=[('govt','총리·내각','당·국가','체코 총리와 장관'),('ano','ANO','당·국가','바비시가 세운 정당. 2025년 총선 1위'),('babisp','안드레이 바비시','정관계','총리(2017~2021, 2025.12~). 아그로페르트 창업자'),('pavel','페트르 파벨','정관계','대통령(2023~)')]
SRC={'w_ppf':('위키백과, PPF 그룹',W+'PPF_Group'),'w_kel':('위키백과, 페트르 켈네르',W+'Petr_Kellner'),'w_kret':('위키백과, 다니엘 크르제틴스키',W+'Daniel_K%C5%99et%C3%ADnsk%C3%BD'),'w_babis':('위키백과, 안드레이 바비시',W+'Andrej_Babi%C5%A1'),
'w_agro':('위키백과, 아그로페르트',W+'Agrofert'),'w_csg':('위키백과, CSG',W+'Czechoslovak_Group'),'w_cez':('위키백과, ČEZ',W+'%C4%8CEZ_Group'),'w_pavel':('위키백과, 페트르 파벨',W+'Petr_Pavel'),'w_pp':('위키백과, 판도라 페이퍼스',W+'Pandora_Papers')}
REL=[('m01','marriage','kellner','故 페트르 켈네르','kellner','레나타 켈네로바','w_kel','부부. 2021년 켈네르 사망 뒤 아내가 PPF 지분 상속',None),('o01','org','babis','','babisp','','w_babis','바비시가 아그로페르트를 세우고 2017년 신탁에 넣음. EU 감사가 이해충돌 판단',None),
('pt01','party','babisp','안드레이 바비시','govt','','w_babis','총리(2025.12~)',None),('pt02','party','babisp','안드레이 바비시','ano','','w_babis','ANO 대표',None),('pt03','party','pavel','페트르 파벨','govt','','w_pavel','대통령(2023~)',None),
('o02','org','state','','govt','','w_cez','정부가 ČEZ 약 70%를 보유',None)]
PROF={'kretinsky:다니엘 크르제틴스키':('EPH 회장. 카지노·로열메일·웨스트햄 지분',['EPH 과반'],'w_kret'),'kellner:레나타 켈네로바':('PPF 최대주주',['PPF 과반 상속'],'w_ppf'),'strnad:미하우 스트르나드':('CSG 소유주',['CSG 과반'],'w_csg')}
OWN=[('켈네르 가문','kellner',None,None,'PPF'),('크르제틴스키','kretinsky',None,None,'EPH'),('바비시(신탁)','babis',None,None,'아그로페르트'),('스트르나드 가문','strnad',None,None,'CSG')]
HOLD={'h_govt':('체코 정부','public','state'),'h_sg':('소시에테제네랄','holdco','socgen'),'h_pm':('필립모리스','holdco','pm'),'h_ppf':('PPF 그룹','holdco','kellner'),'h_vw':('폭스바겐','holdco','vw'),'h_doosan':('두산에너빌리티','holdco','doosan')}
STK=[('h_govt','CEZ.PR',70),('h_sg','KOMB.PR',61),('h_pm','TABAK.PR',77),('h_ppf','MONET.PR',29),('h_vw','cz_skoda',100),('h_doosan','DSPW.PR',70)]
SITE=site(['kellner','babis'],'체코엔 정부가 지정한 기업집단 명단이 없어요. 비상장 재벌 그룹(PPF·EPH·아그로페르트·CSG), 국가, 외국 모회사 기준으로 묶었어요.',
 '체코의 큰 재산은 비상장 재벌 그룹에 있어요.','총리·대통령과 재계의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '아그로페르트를 세운 바비시가 2025년 12월 다시 총리가 됐어요. PPF는 켈네르 사망 뒤 아내가 이어받았어요.','바비시 총리(ANO)와 파벨 대통령을 넣었어요.',
 '정부가 ČEZ 약 70%, 소시에테제네랄이 코메르치니 은행 약 61%, PPF가 모네타 은행 약 29%를 가져요.')
FEAT='<li><b>재벌 총리:</b> 아그로페르트 창업자 바비시가 총리라 이해충돌 논란이 계속돼요.</li><li><b>비상장 재벌:</b> PPF·EPH 같은 투자 그룹이 유럽 전역에 투자해요.</li>'
POL='공개 자료로 확인한 직책과 공식 판단만 넣었어요. 바비시 총리와 파벨 대통령이에요.'
