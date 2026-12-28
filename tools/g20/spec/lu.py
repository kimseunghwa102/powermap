import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('lu','룩셈부르크','LUX','LUXEMBOURG',49.61,6.13,'룩셈부르크','LuxSE','https://stockanalysis.com/list/largest-companies-in-luxembourg/','룩셈부르크에 주소를 둔 회사는 누가 쥐고 있을까',64,None)
META['defmk']='USL'
MINCAP=0
KO={'MT':('아르셀로미탈',E),'TS':('테나리스',E),'ALE.WA':('알레그로',I),'ERF.PA':('유로핀스',H),'TIGO':('밀리콤(티고)',TEL),'SUBC.OL':('서브시7',E),'TX':('테르니움',E),'ZAB.WA':('자프카',C),'O5G.F':('CPI 프로퍼티',R),
'RRTL.DE':('RTL 그룹',M_),'REINI.JO':('라이넷 인베스트먼츠',X),'CAAP':('코르포라시온 아메리카 공항',T_),'APAM.AS':('아페람',E),'1910.HK':('쌤소나이트',C),'SESG.PA':('SES(위성)',TEL),'GLOB':('글로반트',I),'SCFNS.LU':('소크핀아시아',C),'SOFAF.LU':('소크핀아프',C)}
UNLISTED=[('lu_bertelsmann','Bertelsmann','베르텔스만(독일 모회사)',M_,'모 가문(독일)이 지배. RTL 그룹 약 76%','mohn'),('lu_sanfaustin','San Faustin','산파우스틴(테친트)',X,'로카 가문(아르헨티나·이탈리아) 지주회사. 룩셈부르크 법인','rocca'),('lu_bcee','Spuerkeess (BCEE)','스푸에르케스(국영 저축은행)',F,'국가 100% 은행','state')]
GROUPS=[('mittal','미탈 가문(인도)','락슈미 미탈',E,True,['MT','APAM.AS']),('rocca','로카 가문(테친트)','파올로 로카',E,True,['TS','TX','lu_sanfaustin']),('mohn','모 가문(베르텔스만)','모 가문',M_,True,['RRTL.DE','lu_bertelsmann']),
('rupert','루퍼트 가문(남아공)','요한 루퍼트',X,True,['REINI.JO']),('eurnekian','에우르네키안 가문(아르헨티나)','에두아르도 에우르네키안',T_,True,['CAAP']),('state','룩셈부르크 국가','룩셈부르크 정부',TEL,True,['SESG.PA','lu_bcee']),('fabri','파브리·볼로레 가문(소크핀)','위베르 파브리',C,False,['SCFNS.LU','SOFAF.LU'])]
ENT=[('govt','총리·내각','당·국가','룩셈부르크 총리와 장관'),('ducal','대공 가문(나사우바일부르크)','정관계','대공 기욤 5세(2025.10~). 부친 앙리 대공(재위 2000~2025)'),('juncker','장클로드 융커','정관계','전 총리(1995~2013), 전 EU 집행위원장(2014~2019). 재임 중 다국적 기업 세금 합의(룩스리크스) 논란'),('frieden','뤽 프리든','정관계','총리(2023~)')]
SRC={'w_mittal':('위키백과, 락슈미 미탈',W+'Lakshmi_Mittal'),'w_techint':('위키백과, 테친트',W+'Techint'),'w_rtl':('위키백과, RTL 그룹',W+'RTL_Group'),'w_ses':('위키백과, SES',W+'SES_S.A.'),'w_juncker':('위키백과, 장클로드 융커',W+'Jean-Claude_Juncker'),
'w_luxleaks':('위키백과, 룩스리크스',W+'Luxembourg_Leaks'),'w_guillaume':('위키백과, 기욤 5세',W+'Guillaume_V,_Grand_Duke_of_Luxembourg'),'w_frieden':('위키백과, 뤽 프리든',W+'Luc_Frieden')}
REL=[('f01','family','ducal','앙리 대공','ducal','기욤 5세 대공','w_guillaume','부자. 2025년 10월 왕위 계승',None),('m01','marriage','ducal','기욤 5세 대공','ducal','스테파니 대공비','w_guillaume','2012년 결혼',None),
('pt01','party','juncker','장클로드 융커','govt','','w_juncker','총리(1995~2013)',None),('pt02','party','frieden','뤽 프리든','govt','','w_frieden','총리(2023~)',None),('f02','family','mittal','락슈미 미탈','mittal','아디트야 미탈','w_mittal','부자. 아디트야가 아르셀로미탈 CEO',None),
('o01','org','state','','govt','','w_ses','국가가 SES 의결권 약 3분의 1을 보유',None)]
PROF={'mittal:락슈미 미탈':('아르셀로미탈 회장',['아르셀로미탈 약 40%'],'w_mittal'),'rocca:파올로 로카':('테친트 그룹 회장',['테나리스·테르니움(산파우스틴 경유)'],'w_techint')}
OWN=[('미탈 가문','mittal',None,None,'아르셀로미탈 약 40%'),('로카 가문','rocca',None,None,'테나리스 약 60%·테르니움'),('모 가문','mohn',None,None,'베르텔스만 → RTL 약 76%')]
HOLD={'h_mittal':('미탈 가문 신탁','holdco','mittal'),'h_sanf':('산파우스틴(로카 가문)','holdco','rocca'),'h_bert':('베르텔스만','holdco','mohn'),'h_govt':('룩셈부르크 정부','public','state')}
STK=[('h_mittal','MT',40),('h_sanf','TS',60),('h_sanf','TX',62),('h_bert','RRTL.DE',76),('h_govt','SESG.PA',33)]
SITE=site(['mittal','juncker'],'룩셈부르크엔 정부가 지정한 기업집단 명단이 없어요. 법인 주소만 둔 외국 가문(미탈·로카·모·루퍼트)과 국가 기준으로 묶었어요.',
 '큰 회사 대부분은 세금·지주회사 이유로 룩셈부르크에 법인을 둔 외국 가문 회사예요.','법인 주소를 둔 외국 가문과 대공 가문·총리의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '아르셀로미탈(인도 미탈 가문), 테나리스(아르헨티나·이탈리아 로카 가문), RTL(독일 모 가문)이 룩셈부르크 법인이에요.','융커·프리든 총리와 대공 가문을 넣었어요.',
 '미탈 가문이 아르셀로미탈 약 40%, 로카 가문이 테나리스 약 60%, 베르텔스만이 RTL 약 76%, 국가가 SES 의결권 약 3분의 1을 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>조세 회피 법인 주소:</b> 2014년 룩스리크스 유출로 다국적 기업 수백 곳이 룩셈부르크 세무 당국과 낮은 세율을 합의한 사실이 드러났어요.</li><li><b>외국 가문 지주회사:</b> 남미·인도·독일 가문이 지주회사를 여기에 둬요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 융커 전 총리, 프리든 총리, 기욤 5세 대공이에요.'
