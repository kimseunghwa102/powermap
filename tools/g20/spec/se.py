import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('se','스웨덴','SWE','SWEDEN',59.33,18.07,'스톡홀름','STO','https://stockanalysis.com/list/largest-companies-in-sweden/','스웨덴 경제는 어떤 가문이 쥐고 있을까',828,None)
META['defmk']='USL'
MINCAP=0
KO={'SPOT':('스포티파이',M_),'INVE.A.ST':('인베스터 AB(발렌베리)',X),'ATCO.A.ST':('아트라스콥코',B),'VOLV.B.ST':('볼보 그룹',A),'SWED.A.ST':('스웨드뱅크',F),'ASSA.B.ST':('아사아블로이',B),'SAND.ST':('산드비크',B),
'SAAB.B.ST':('사브',S_),'SEB.A.ST':('SEB 은행',F),'EQT.ST':('EQT',F),'ERIC.B.ST':('에릭슨',TEL),'SHB.A.ST':('한델스방켄',F),'HEXA.B.ST':('헥사곤',I),'HM.B.ST':('H&M',C),'EPI.A.ST':('에피록',B),
'INDU.A.ST':('인두스트리베르덴',X),'ALFA.ST':('알파라발',B),'TELIA.ST':('텔리아',TEL),'ESSITY.B.ST':('에시티',C),'EVO.ST':('에볼루션',C),'LUND.B.ST':('룬드베리',X),'SKA.B.ST':('스칸스카',B),'BOL.ST':('볼리덴',E),
'SKF.B.ST':('SKF',B),'TEL2.B.ST':('텔레2',TEL),'SSAB.A.ST':('SSAB',E),'ALV':('오토리브',A),'GETI.B.ST':('게팅게',H),'SCA.B.ST':('SCA',E),'LATO.B.ST':('라투르',X),'SECU.B.ST':('세큐리타스',C)}
UNLISTED=[('se_fam_wall','Knut and Alice Wallenberg Foundation','크누트·알리세 발렌베리 재단',X,'발렌베리 가문 재단. 인베스터 AB 의결권 대주주','wallenberg'),('se_ikea','Ingka / Inter IKEA','이케아(잉카·인터 이케아)',C,'잉바르 캄프라드가 세운 재단 소유 구조(비상장)','kamprad'),
('se_ramsbury','Ramsbury Invest','람스버리 인베스트(페르손 가문)',X,'H&M 페르손 가문 지주회사','persson'),('se_kinnevik','Kinnevik','키네빅(스텐베크 가문)',X,'스텐베크 가문 투자회사','stenbeck')]
GROUPS=[('wallenberg','발렌베리 가문','야코브·마르쿠스 발렌베리',X,False,['INVE.A.ST','ATCO.A.ST','EPI.A.ST','SEB.A.ST','SAAB.B.ST','ERIC.B.ST','ALFA.ST','se_fam_wall']),
('handelsbanken','한델스방켄 계열(인두스트리베르덴)','인두스트리베르덴',X,False,['INDU.A.ST','SHB.A.ST','SCA.B.ST','ESSITY.B.ST','SKA.B.ST','SSAB.A.ST']),('persson','페르손 가문(H&M)','스테판 페르손',C,False,['HM.B.ST','se_ramsbury']),
('lundberg','룬드베리 가문','프레드리크 룬드베리',X,False,['LUND.B.ST']),('douglas','더글러스 가문(라투르)','구스타프 더글러스',X,False,['LATO.B.ST','SECU.B.ST','ASSA.B.ST']),('kamprad','캄프라드 가문(이케아)','캄프라드 가문',C,False,['se_ikea']),
('stenbeck','스텐베크 가문(키네빅)','크리스티나 스텐베크',X,False,['TEL2.B.ST','se_kinnevik']),('state','국가(텔리아)','스웨덴 정부',TEL,True,['TELIA.ST']),('ek','에크 가문(스포티파이)','다니엘 에크',M_,False,['SPOT'])]
ENT=[('govt','총리·내각','당·국가','스웨덴 총리와 장관'),('royal','스웨덴 왕실(베르나도테 가문)','정관계','국왕 칼 16세 구스타프(1973~)'),('moderates','온건당','당·국가','중도우파 정당. 2022년부터 집권'),('kristersson','울프 크리스테르손','정관계','총리(2022~)')]
SRC={'w_wall':('위키백과, 발렌베리 가문',W+'Wallenberg_family'),'w_investor':('위키백과, 인베스터 AB',W+'Investor_AB'),'w_indu':('위키백과, 인두스트리베르덴',W+'Industrivärden'),'w_persson':('위키백과, 스테판 페르손',W+'Stefan_Persson'),
'w_kamprad':('위키백과, 잉바르 캄프라드',W+'Ingvar_Kamprad'),'w_stenbeck':('위키백과, 키네빅',W+'Kinnevik'),'w_telia':('위키백과, 텔리아',W+'Telia_Company'),'w_cg':('위키백과, 칼 16세 구스타프',W+'Carl_XVI_Gustaf'),'w_kris':('위키백과, 울프 크리스테르손',W+'Ulf_Kristersson'),'w_ek':('위키백과, 다니엘 에크',W+'Daniel_Ek')}
REL=[('f01','family','wallenberg','야코브 발렌베리','wallenberg','마르쿠스 발렌베리','w_wall','사촌. 5대째 가문 기업을 이끔',None),('f02','family','persson','얼링 페르손','persson','스테판 페르손','w_persson','부자. 얼링 페르손이 H&M 창업(1947)',None),
('f03','family','persson','스테판 페르손','persson','칼요한 페르손','w_persson','부자. 칼요한 페르손은 H&M 이사회 의장',None),('f04','family','kamprad','故 잉바르 캄프라드','kamprad','요나스·페테르·마티아스 캄프라드','w_kamprad','부자',None),
('f05','family','stenbeck','故 얀 스텐베크','stenbeck','크리스티나 스텐베크','w_stenbeck','부녀',None),('m01','marriage','royal','칼 16세 구스타프','royal','실비아 왕비','w_cg','1976년 결혼',None),
('f06','family','royal','칼 16세 구스타프','royal','빅토리아 왕세녀','w_cg','부녀',None),('pt01','party','kristersson','울프 크리스테르손','govt','','w_kris','총리(2022~)',None),('pt02','party','kristersson','울프 크리스테르손','moderates','','w_kris','온건당 대표',None),
('o01','org','state','','govt','','w_telia','정부가 텔리아 약 40%를 보유',None)]
PROF={'wallenberg:야코브 발렌베리':('인베스터 AB 회장',['인베스터 AB(재단 경유 의결권 과반)'],'w_investor'),'persson:스테판 페르손':('H&M 대주주',['H&M 과반(람스버리 경유)'],'w_persson'),'ek:다니엘 에크':('스포티파이 창업자',['스포티파이 약 15%'],'w_ek')}
OWN=[('발렌베리 가문','wallenberg',None,None,'인베스터 AB → 아트라스콥코·SEB·사브·에릭슨 등'),('페르손 가문','persson',None,None,'H&M 과반'),('룬드베리 가문','lundberg',None,None,'룬드베리→인두스트리베르덴·한델스방켄'),('더글러스 가문','douglas',None,None,'라투르→아사아블로이·세큐리타스'),('캄프라드 가문','kamprad',None,None,'이케아(재단 소유)')]
HOLD={'h_wf':('발렌베리 재단','foundation','wallenberg'),'h_govt':('스웨덴 정부','public','state'),'h_ramsbury':('람스버리(페르손 가문)','holdco','persson')}
STK=[('h_wf','INVE.A.ST',50),('INVE.A.ST','ATCO.A.ST',22),('INVE.A.ST','SAAB.B.ST',30),('INVE.A.ST','SEB.A.ST',21),('INVE.A.ST','ERIC.B.ST',24),('INVE.A.ST','EPI.A.ST',22),('h_govt','TELIA.ST',40),('h_ramsbury','HM.B.ST',60),
('LUND.B.ST','INDU.A.ST',30),('INDU.A.ST','ESSITY.B.ST',29),('INDU.A.ST','SCA.B.ST',29),('LATO.B.ST','ASSA.B.ST',29),('LATO.B.ST','SECU.B.ST',30)]
SITE=site(['wallenberg','royal'],'스웨덴엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(발렌베리·페르손·룬드베리·더글러스), 은행 계열(한델스방켄·인두스트리베르덴), 국가 기준으로 묶었어요.',
 '발렌베리 가문이 재단과 인베스터 AB를 통해 큰 회사 여럿을 의결권으로 지배해요.','왕실·총리와 재계 가문의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '발렌베리 가문은 5대째 인베스터 AB로 아트라스콥코·SEB·에릭슨·사브를 지배해요. H&M은 창업자 얼링 페르손의 아들·손자가 이끌어요.','크리스테르손 총리(온건당)와 왕실을 넣었어요.',
 '발렌베리 재단이 인베스터 AB 의결권 약 50%, 인베스터가 사브 약 30%·에릭슨·아트라스콥코 의결권 20%대, 정부가 텔리아 약 40%, 페르손 가문이 H&M 의결권 약 60%를 가져요. 비율은 의결권 기준 대략값이에요.')
FEAT='<li><b>차등의결권(A·B주):</b> 가문이 의결권이 10배인 A주로 적은 돈으로 지배해요.</li><li><b>재단 소유:</b> 발렌베리 재단, 이케아의 잉카 재단처럼 재단이 기업을 소유해요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 크리스테르손 총리(온건당)와 국왕 칼 16세 구스타프예요.'
