import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('hu','헝가리','HUN','HUNGARY',47.50,19.04,'부다페스트','BET','https://stockanalysis.com/list/largest-companies-in-hungary/','헝가리 경제는 누가 쥐고 있을까',57,None)
MINCAP=0
KO={'OTP.BD':('OTP 은행',F),'MOL.BD':('MOL',E),'RICHTER.BD':('게데온 리히터',H),'MTELEKOM.BD':('마자르 텔레콤',TEL),'MBHBANK.BD':('MBH 은행',F),'WIZZ.L':('위즈에어',T_),'4IG.BD':('4iG',I),'OPUS.BD':('오푸스 글로벌',X),'GRANIT.BD':('그라니트 은행',F),'ZWACK.BD':('츠바크 우니쿰',C),'RABA.BD':('라바',A)}
UNLISTED=[('hu_mcc','Mathias Corvinus Collegium Foundation','마차시 코르비누스 콜레기움(MCC) 재단',X,'2020년 정부가 MOL·리히터 지분 10%씩을 넘긴 교육 재단','orbanfam'),('hu_mvm','MVM Group','MVM(국영 전력)',P_,'국가 100% 에너지 그룹','state'),
('hu_meszaros','Mészáros Group','메사로시 그룹',B,'메사로시 로린츠의 건설·은행·미디어 회사들','meszaros'),('hu_bdpst','BDPST Group','BDPST 그룹(티보르츠)',B,'오르반 총리 사위 티보르츠 이슈트반의 투자 회사','tiborcz'),('hu_mbh_hold','Magyar Bankholding','마자르 뱅크홀딩',F,'MBH 은행 지주회사','meszaros')]
GROUPS=[('state','국가','헝가리 정부',P_,True,['hu_mvm']),('orbanfam','MCC 재단','마차시 코르비누스 콜레기움',X,False,['hu_mcc']),('meszaros','메사로시 로린츠','메사로시 로린츠',B,False,['OPUS.BD','MBHBANK.BD','hu_meszaros','hu_mbh_hold']),
('tiborcz','티보르츠 이슈트반','티보르츠 이슈트반',B,False,['hu_bdpst']),('csanyi','처니 샨도르(OTP)','처니 샨도르',F,False,['OTP.BD']),('dt','도이체텔레콤(독일)','도이체텔레콤',TEL,False,['MTELEKOM.BD']),('jaszai','야사이 겔레르트(4iG)','야사이 겔레르트',I,False,['4IG.BD']),('varadi','바러디 요제프(위즈에어)','바러디 요제프',T_,False,['WIZZ.L'])]
ENT=[('govt','총리·내각','당·국가','헝가리 총리와 장관'),('fidesz','피데스','당·국가','오르반 빅토르의 우파 정당. 2010년부터 집권'),('orban','오르반 빅토르','정관계','피데스 대표. 2010년부터 총리(2026년 4월 총선 결과는 따로 확인 필요)'),
('borban','오르반 벌라시','정관계','총리 정무국장. MCC 이사회 의장'),('tisza','티서당','당·국가','머저르 페테르가 이끄는 야당')]
SRC={'w_orban':('위키백과, 오르반 빅토르',W+'Viktor_Orb%C3%A1n'),'w_mes':('위키백과, 메사로시 로린츠',W+'L%C5%91rinc_M%C3%A9sz%C3%A1ros'),'w_tib':('위키백과, 티보르츠 이슈트반',W+'Istv%C3%A1n_Tiborcz'),'w_mcc':('위키백과, 마차시 코르비누스 콜레기움',W+'Mathias_Corvinus_Collegium'),
'w_otp':('위키백과, OTP 은행',W+'OTP_Bank'),'w_csanyi':('위키백과, 처니 샨도르',W+'S%C3%A1ndor_Cs%C3%A1nyi'),'w_mol':('위키백과, MOL',W+'MOL_(company)'),'w_mt':('위키백과, 마자르 텔레콤',W+'Magyar_Telekom'),'w_wizz':('위키백과, 위즈에어',W+'Wizz_Air'),'w_4ig':('위키백과, 4iG',W+'4iG')}
REL=[('f01','family','orban','오르반 빅토르','orban','오르반 라헬','w_orban','부녀',None),('m01','marriage','orban','오르반 라헬','tiborcz','티보르츠 이슈트반','w_tib','부부(2013년 결혼). 티보르츠는 오르반 총리의 사위. 그의 옛 회사 엘리오스의 가로등 사업은 EU 부패방지청(OLAF)이 문제를 지적',None),
('o01','org','meszaros','','orban','','w_mes','메사로시는 오르반의 고향 펠추트 친구이자 전 펠추트 시장. 2010년 이후 공공 사업으로 헝가리 최고 부자가 됨',None),('o02','org','orbanfam','','borban','','w_mcc','오르반 벌라시가 MCC 이사회 의장. 2020년 국가가 MOL·리히터 지분 10%씩을 MCC에 넘김',None),
('pt01','party','orban','오르반 빅토르','fidesz','','w_orban','피데스 대표',None),('pt02','party','orban','오르반 빅토르','govt','','w_orban','총리(2010~)',None)]
PROF={'meszaros:메사로시 로린츠':('메사로시 그룹 소유주. 헝가리 최고 부자',['오푸스 글로벌','MBH 은행 지분'],'w_mes'),'csanyi:처니 샨도르':('OTP CEO',['OTP 약 4%'],'w_csanyi'),'tiborcz:티보르츠 이슈트반':('BDPST 소유주. 오르반 총리 사위',['BDPST 그룹'],'w_tib')}
OWN=[('메사로시 로린츠','meszaros',None,None,'오푸스·MBH 은행'),('티보르츠 이슈트반','tiborcz',None,None,'BDPST(호텔·부동산)'),('처니 샨도르','csanyi',None,None,'OTP')]
HOLD={'h_dt':('도이체텔레콤','holdco','dt')}
STK=[('hu_mcc','MOL.BD',10),('hu_mcc','RICHTER.BD',10),('h_dt','MTELEKOM.BD',60),('hu_mbh_hold','MBHBANK.BD',90)]
SITE=site(['orban','meszaros'],'헝가리엔 정부가 지정한 기업집단 명단이 없어요. 정권과 가까운 기업가(메사로시·티보르츠), 재단, 국가, 외국 모회사 기준으로 묶었어요.',
 '집권 세력과 가까운 기업가들이 2010년 이후 건설·은행·미디어로 크게 늘었어요.','총리 가족·측근과 기업의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '오르반 총리의 고향 친구 메사로시가 헝가리 최고 부자가 됐고, 사위 티보르츠도 호텔·부동산 재벌이에요.','오르반 총리, 사위 티보르츠, 측근 메사로시, 오르반 벌라시를 넣었어요.',
 '국가가 2020년 MCC 재단에 MOL·리히터 지분 10%씩을 넘겼어요. 도이체텔레콤이 마자르 텔레콤 약 60%를 가져요.')
FEAT='<li><b>측근 자본:</b> 정권과 가까운 기업가가 공공 사업과 은행으로 컸어요.</li><li><b>재단 이전:</b> 국가가 대학 재단에 국영기업 지분을 넘겼어요.</li>'
POL='공개 보도와 EU 기관 판단으로 확인한 연결만 넣었어요. 2026년 4월 총선 뒤 정부 구성은 따로 확인이 필요해요.'
