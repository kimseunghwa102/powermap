import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('nl','네덜란드','NLD','NETHERLANDS',52.37,4.90,'암스테르담','AEX','https://stockanalysis.com/list/largest-companies-in-the-netherlands/','네덜란드 경제는 어떤 가문과 국가가 쥐고 있을까',126,None)
META['defmk']='USL'
MINCAP=0
KO={'ASML.AS':('ASML',SEMI),'INGA.AS':('ING 그룹',F),'PRX.AS':('프로서스',I),'NXPI':('NXP 반도체',SEMI),'HEIA.AS':('하이네켄',C),'FER.MC':('페로비알',B),'UMG.AS':('유니버설 뮤직',M_),'AD.AS':('아홀드 델하이즈',C),
'ABN.AS':('ABN 암로 은행',F),'ASM.AS':('ASM 인터내셔널',SEMI),'ADYEN.AS':('아디옌',F),'PHIA.AS':('필립스',H),'NN.AS':('NN 그룹',F),'HEIO.AS':('하이네켄 홀딩',X),'WKL.AS':('볼터스 클루버',M_),'ENX.PA':('유로넥스트',F),
'KPN.AS':('KPN',TEL),'HAL.AS':('HAL 트러스트',X),'EXO.AS':('엑소르(아녤리 가문)',X),'STLAM.MI':('스텔란티스',A),'AKZA.AS':('아크조노벨',E),'BESI.AS':('BE 세미컨덕터',SEMI),'RAND.AS':('란스타드',C),'AGN.AS':('에곤',F),'JBS':('JBS',C),'VPK.AS':('보팍',T_)}
UNLISTED=[('nl_lagerwerk','L\'Arche Green','라르시 그린(하이네켄 가문)',X,'샤를렌 데카르발류-하이네켄 가문 지주회사. 하이네켄 홀딩 대주주','heineken'),('nl_giovanni','Giovanni Agnelli B.V.','조반니 아녤리 B.V.',X,'아녤리 가문 지주회사. 엑소르 대주주','agnelli'),
('nl_vdbergh','Van der Vorm (HAL)','판데르포름 가문',X,'HAL 트러스트 대주주 가문','vandervorm'),('nl_shell','Shell plc','셸(영국 본사 이전)',E,'2022년 본사·주소를 런던으로 옮김. 상장은 런던','')]
GROUPS=[('heineken','하이네켄 가문','샤를렌 데카르발류-하이네켄',C,False,['HEIA.AS','HEIO.AS','nl_lagerwerk']),('agnelli','아녤리 가문(엑소르)','존 엘칸',X,False,['EXO.AS','STLAM.MI','nl_giovanni']),
('naspers','내스퍼스(남아공)','내스퍼스',I,True,['PRX.AS']),('state','국가(NLFI)','네덜란드 정부',F,True,['ABN.AS']),('vandervorm','판데르포름 가문(HAL)','판데르포름 가문',X,False,['HAL.AS','nl_vdbergh']),
('delpino','델피노 가문(페로비알)','라파엘 델피노',B,False,['FER.MC']),('batista','바티스타 가문(브라질 JBS)','바티스타 형제',C,True,['JBS'])]
ENT=[('govt','총리·내각','당·국가','네덜란드 총리와 장관'),('royal','네덜란드 왕실(오라녜나사우 가문)','정관계','국왕 빌럼알렉산더르(2013~)'),('schoof','딕 스호프','정관계','총리(2024.7 취임). 2025년 연정이 무너진 뒤 과도 내각'),('rutte','마르크 뤼터','정관계','전 총리(2010~2024), NATO 사무총장(2024~)'),
('hoekstra','봅커 훅스트라','정관계','전 재무장관·부총리, EU 기후 담당 집행위원(2023~). 판도라 페이퍼스에 이름이 나옴')]
SRC={'w_heineken':('위키백과, 샤를렌 데카르발류-하이네켄',W+'Charlene_de_Carvalho-Heineken'),'w_exor':('위키백과, 엑소르',W+'Exor_(company)'),'w_prosus':('위키백과, 프로서스',W+'Prosus'),'w_abn':('위키백과, ABN 암로',W+'ABN_AMRO'),
'w_wa':('위키백과, 빌럼알렉산더르',W+'Willem-Alexander_of_the_Netherlands'),'w_rutte':('위키백과, 마르크 뤼터',W+'Mark_Rutte'),'w_schoof':('위키백과, 딕 스호프',W+'Dick_Schoof'),'w_hal':('위키백과, HAL 인베스트먼츠',W+'HAL_Investments')}
REL=[('f01','family','heineken','故 프레디 하이네켄','heineken','샤를렌 데카르발류-하이네켄','w_heineken','부녀. 샤를렌은 하이네켄 홀딩 지배주주',None),('m01','marriage','royal','빌럼알렉산더르 국왕','royal','막시마 왕비','w_wa','2002년 결혼. 막시마 왕비는 아르헨티나 출신',None),
('f02','family','royal','베아트릭스 전 여왕','royal','빌럼알렉산더르 국왕','w_wa','모자',None),('f03','family','agnelli','故 잔니 아녤리','agnelli','존 엘칸','w_exor','외조부·외손자. 존 엘칸이 엑소르 최고경영자',None),
('pt01','party','schoof','딕 스호프','govt','','w_schoof','총리(2024.7 취임)',None),('pt02','party','rutte','마르크 뤼터','govt','','w_rutte','총리(2010~2024)',None),('pt03','party','hoekstra','봅커 훅스트라','govt','','w_rutte','재무장관(2017~2022)·부총리',None),
('o01','org','state','','govt','','w_abn','NLFI가 2008년 국유화한 ABN 암로 지분을 정부 대신 관리',None)]
PROF={'heineken:샤를렌 데카르발류-하이네켄':('하이네켄 홀딩 지배주주·이사',['하이네켄 홀딩 과반(라르시 그린)'],'w_heineken'),'agnelli:존 엘칸':('엑소르 CEO, 스텔란티스 회장',['엑소르(조반니 아녤리 B.V. 경유)'],'w_exor')}
OWN=[('하이네켄 가문','heineken',None,None,'하이네켄 홀딩 과반 → 하이네켄 약 50%'),('아녤리 가문','agnelli',None,None,'엑소르 → 스텔란티스·페라리'),('판데르포름 가문','vandervorm',None,None,'HAL 트러스트')]
HOLD={'h_nlfi':('NLFI(국가 금융지분 관리)','public','state'),'h_lag':('라르시 그린(하이네켄 가문)','holdco','heineken'),'h_naspers':('내스퍼스','holdco','naspers'),'h_gab':('조반니 아녤리 B.V.','holdco','agnelli')}
STK=[('h_lag','HEIO.AS',52),('HEIO.AS','HEIA.AS',50),('h_naspers','PRX.AS',43),('h_nlfi','ABN.AS',30),('h_gab','EXO.AS',55),('EXO.AS','STLAM.MI',14)]
SITE=site(['heineken','royal'],'네덜란드엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(하이네켄·아녤리·판데르포름), 국가(NLFI), 외국 모회사 기준으로 묶었어요.',
 'ASML 한 곳이 가장 크고 지분이 흩어져 있어요. 하이네켄·엑소르처럼 가문이 지주회사로 지배하는 회사도 있어요.','왕실·총리와 재계 가문의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '샤를렌 데카르발류-하이네켄은 부친 프레디 하이네켄에게 지주회사를 물려받았어요. 이탈리아 아녤리 가문의 엑소르는 네덜란드 법인이에요.','스호프·뤼터 전 총리, 왕실, 훅스트라 전 재무장관을 넣었어요.',
 '하이네켄 가문이 하이네켄 홀딩 약 52%, 홀딩이 하이네켄 약 50%, 남아공 내스퍼스가 프로서스 약 43%, 정부(NLFI)가 ABN 암로 약 30%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>외국 기업의 법인 주소:</b> 엑소르·스텔란티스·페로비알·JBS처럼 지주회사 주소만 네덜란드에 둔 회사가 많아요(세금·지배구조 이유).</li><li><b>가문 지주회사:</b> 하이네켄 가문은 지주회사 두 단계로 하이네켄을 지배해요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 스호프·뤼터 전 총리, 국왕 빌럼알렉산더르와 왕실이에요.'
