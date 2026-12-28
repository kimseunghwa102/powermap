W='https://en.wikipedia.org/wiki/'
META=dict(cc='mx',pre='mx',name='멕시코',iso3='MEX',en='MEXICO',en_short='멕시코',lat=19.43,lon=-99.13,capital='멕시코시티',market='BMV',defmk='BMV',
 asof='2026-12-26',asofk='2026년 12월 26일',stkasof='2025~2026 공시',cmc='https://stockanalysis.com/list/largest-companies-in-mexico/',srcname='StockAnalysis',
 title='멕시코 증시는 어떤 가문이 쥐고 있을까',total_n=132,total_cap=628,
 doc='멕시코 기업: StockAnalysis 기준 멕시코 본사 상장사 시가총액 상위 100곳(전체 132곳 가치의 약 99.6%, rank=시가총액 순위)과 비상장 주요 회사. mcapE=억 달러, 2026.12.26 시세.',
 gdoc='멕시코 기업집단. 정부 지정 명단이 없어 지배 가문·연방 정부·외국 모회사 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약'
KO={'GMEXICOB.MX':('그루포 멕시코',E),'AMXB.MX':('아메리카 모빌',TEL),'FEMSAUBD.MX':('펨사(FEMSA)',C),'WALMEX.MX':('월멕스(월마트 멕시코)',C),'GFNORTEO.MX':('바노르테',F),
'KOFUBL.MX':('코카콜라 펨사',C),'FRES.L':('프레스니요',E),'AC.MX':('아르카 콘티넨탈',C),'GCARSOA1.MX':('그루포 카르소',X),'BIMBOA.MX':('그루포 빔보',C),'PE&OLES.MX':('페뇰레스',E),
'GAPB.MX':('태평양공항그룹(GAP)',T_),'CEMEXCPO.MX':('세멕스',B),'GFINBURO.MX':('인부르사',F),'TBBB.US':('BBB 푸드(티엔다스 3B)',C),'ASURB.MX':('동남부공항그룹(ASUR)',T_),
'VISTAA.MX':('비스타 에너지',E),'KIMBERA.MX':('킴벌리클라크 멕시코',C),'GRUMAB.MX':('그루마(마세카)',C),'OMAB.MX':('중북부공항그룹(OMA)',T_),'SIMECB.MX':('그루포 시멕',E),
'VESTA.MX':('베스타',B),'BBAJIOO.MX':('방코 델바히오',F),'GENTERA.MX':('헨테라',F),'MEGACPO.MX':('메가케이블',TEL),'AEROMEX.MX':('아에로멕시코',T_),'CUERVO.MX':('베클레(호세 쿠에르보)',C),
'ESENTIAII.MX':('에센티아 에너지',E),'BOLSAA.MX':('멕시코증권거래소(BMV)',F),'TLEVISACPO.MX':('텔레비사',M_)}
UNLISTED=[('mx_pemex','Pemex','페멕스','에너지·화학·소재','연방 정부 100% 소유 석유회사','state'),
('mx_cfe','CFE','연방전력위원회(CFE)','전력·전선','연방 정부 100% 소유 전력회사','state'),
('mx_salinas','Grupo Salinas','그루포 살리나스','지주·종합','리카르도 살리나스 플리에고 소유. 엘렉트라·TV 아스테카·방코 아스테카','salinas'),
('mx_gnp','GNP Seguros','GNP 보험','금융','바예레스 가문(그루포 발) 소유 보험사','bailleres'),
('mx_bal','Grupo Bal','그루포 발','지주·종합','바예레스 가문 지주회사. 페뇰레스·팔라시오 데이에로·GNP','bailleres')]
GROUPS=[('slim','슬림 가문','카를로스 슬림','통신',False,['AMXB.MX','GCARSOA1.MX','GFINBURO.MX']),
('larrea','라레아 가문(그루포 멕시코)','헤르만 라레아','에너지·화학·소재',False,['GMEXICOB.MX']),
('bailleres','바예레스 가문(그루포 발)','알레한드로 바예레스','에너지·화학·소재',False,['PE&OLES.MX','FRES.L','mx_gnp','mx_bal']),
('femsa','가르사·페르난데스 가문(펨사)','호세 안토니오 페르난데스 카르바할','소비재·식품',False,['FEMSAUBD.MX','KOFUBL.MX']),
('walmart','월마트(미국)','월마트','소비재·식품',True,['WALMEX.MX']),
('hank','앙크 가문(바노르테)','카를로스 앙크 곤살레스','금융',False,['GFNORTEO.MX']),
('arca','아르카 창업 가문','바라간·페르난데스·아리스페 가문','소비재·식품',False,['AC.MX']),
('servitje','세르비체 가문(빔보)','다니엘 세르비체','소비재·식품',False,['BIMBOA.MX']),
('kimberly','킴벌리클라크(미국)','킴벌리클라크','소비재·식품',True,['KIMBERA.MX']),
('gruma','곤살레스 모레노 가문(그루마)','곤살레스 모레노 가문','소비재·식품',False,['GRUMAB.MX']),
('beckmann','베크만 가문(쿠에르보)','후안 베크만 비달','소비재·식품',False,['CUERVO.MX']),
('azcarraga','아스카라가 가문(텔레비사)','에밀리오 아스카라가 진','엔터·미디어',False,['TLEVISACPO.MX']),
('salinas','리카르도 살리나스','리카르도 살리나스 플리에고','지주·종합',False,['mx_salinas']),
('state','연방 정부','멕시코 연방 정부','에너지·화학·소재',True,['mx_pemex','mx_cfe'])]
ENT=[('sheinbaum','셰인바움','정관계','클라우디아 셰인바움(대통령, 2024~, 모레나)'),
('amlo','로페스 오브라도르','정관계','안드레스 마누엘 로페스 오브라도르(대통령, 2018~2024, 모레나)'),
('salinasg','살리나스 데고르타리','정관계','카를로스 살리나스 데고르타리(대통령, 1988~1994, 제도혁명당)'),
('govt','대통령·내각','당·국가','멕시코 연방 정부(대통령과 장관)'),('morena','모레나','당·국가','국가재건운동. 로페스 오브라도르가 창당'),
('pri','제도혁명당(PRI)','당·국가','2000년까지 71년간 집권한 정당'),('pan','국민행동당(PAN)','당·국가','중도우파 정당')]
SRC={'w_slim':('위키백과, 카를로스 슬림',W+'Carlos_Slim'),'w_telmex':('위키백과, 텔멕스',W+'Telmex'),'w_hank':('위키백과, 카를로스 앙크 곤살레스',W+'Carlos_Hank_Gonz%C3%A1lez'),
'w_hankrhon':('위키백과, 카를로스 앙크 론',W+'Carlos_Hank_Rhon'),'w_femsa':('위키백과, 펨사',W+'FEMSA'),'w_fernandez':('위키백과, 호세 안토니오 페르난데스 카르바할',W+'Jos%C3%A9_Antonio_Fern%C3%A1ndez_Carbajal'),
'w_azcarraga':('위키백과, 에밀리오 아스카라가 밀모',W+'Emilio_Azc%C3%A1rraga_Milmo'),'w_bailleres':('위키백과, 알베르토 바예레스',W+'Alberto_Bailleres'),'w_bimbo':('위키백과, 그루포 빔보',W+'Grupo_Bimbo'),
'w_sheinbaum':('위키백과, 클라우디아 셰인바움',W+'Claudia_Sheinbaum'),'w_amlo':('위키백과, 로페스 오브라도르',W+'Andr%C3%A9s_Manuel_L%C3%B3pez_Obrador'),'w_salinasg':('위키백과, 카를로스 살리나스 데고르타리',W+'Carlos_Salinas_de_Gortari'),
'w_larrea':('위키백과, 헤르만 라레아',W+'Germ%C3%A1n_Larrea_Mota-Velasco'),'w_walmex':('위키백과, 월멕스',W+'Walmart_de_M%C3%A9xico_y_Centroam%C3%A9rica'),'w_salinas':('위키백과, 리카르도 살리나스 플리에고',W+'Ricardo_Salinas_Pliego')}
REL=[('pt01','party','sheinbaum','클라우디아 셰인바움','govt','','w_sheinbaum','대통령(2024~)',None),('pt02','party','sheinbaum','클라우디아 셰인바움','morena','','w_sheinbaum','모레나 소속',None),
('pt03','party','amlo','로페스 오브라도르','govt','','w_amlo','대통령(2018~2024)','past'),('pt04','party','amlo','로페스 오브라도르','morena','','w_amlo','모레나 창당',None),
('pt05','party','salinasg','카를로스 살리나스 데고르타리','govt','','w_salinasg','대통령(1988~1994)','past'),('pt06','party','salinasg','카를로스 살리나스 데고르타리','pri','','w_salinasg','제도혁명당 소속','past'),
('o01','org','slim','카를로스 슬림','salinasg','','w_telmex','1990년 살리나스 정부가 국영 통신사 텔멕스를 슬림 컨소시엄에 민영화',None),
('f01','family','slim','카를로스 슬림','slim','카를로스 슬림 도미트','w_slim','부자. 아들이 아메리카 모빌·카르소 회장',None),
('pt07','party','hank','카를로스 앙크 곤살레스(1927~2001)','govt','','w_hank','멕시코주 지사(1969~1975), 멕시코시티 시장(1976~1982), 장관','past'),
('pt08','party','hank','카를로스 앙크 곤살레스(1927~2001)','pri','','w_hank','제도혁명당 핵심 정치인','past'),
('f02','family','hank','카를로스 앙크 곤살레스(1927~2001)','hank','카를로스 앙크 론','w_hankrhon','부자',None),
('f03','family','hank','카를로스 앙크 론','hank','카를로스 앙크 곤살레스(바노르테 회장)','w_hankrhon','부자. 할아버지와 같은 이름',None),
('m01','marriage','femsa','호세 안토니오 페르난데스 카르바할','femsa','에바 가르사 라게라','w_fernandez','결혼. 장인 에우헤니오 가르사 라게라가 펨사를 이끎',None),
('f04','family','azcarraga','에밀리오 아스카라가 밀모','azcarraga','에밀리오 아스카라가 진','w_azcarraga','부자',None),
('o02','org','azcarraga','에밀리오 아스카라가 밀모','pri','','w_azcarraga','"나는 PRI의 병사"라고 말한 일로 유명(보도)','past'),
('f05','family','bailleres','알베르토 바예레스','bailleres','알레한드로 바예레스','w_bailleres','부자. 알베르토는 2022년 별세',None),
('f06','family','servitje','로렌소 세르비체','servitje','다니엘 세르비체','w_bimbo','부자. 로렌소가 빔보 공동 창업',None)]
PROF={'slim:카를로스 슬림':('그루포 카르소 명예회장',['아메리카 모빌·카르소·인부르사(가문 지분)'],'w_slim'),'larrea:헤르만 라레아':('그루포 멕시코 회장',['그루포 멕시코'],'w_larrea'),
'bailleres:알레한드로 바예레스':('그루포 발 회장',['페뇰레스·GNP(그루포 발 경유)'],'w_bailleres'),'femsa:호세 안토니오 페르난데스 카르바할':('펨사 회장',['펨사(기술위원회 신탁 경유)'],'w_fernandez'),
'hank:카를로스 앙크 곤살레스(바노르테 회장)':('바노르테 이사회 의장',['바노르테'],'w_hankrhon'),'azcarraga:에밀리오 아스카라가 진':('텔레비사 회장',['텔레비사'],'w_azcarraga'),
'sheinbaum:클라우디아 셰인바움':('멕시코 대통령(2024~)',[],'w_sheinbaum'),'salinas:리카르도 살리나스 플리에고':('그루포 살리나스 회장',['그루포 살리나스'],'w_salinas')}
OWN=[('카를로스 슬림 가문','slim',None,None,'아메리카 모빌·카르소·인부르사'),('헤르만 라레아','larrea',None,None,'그루포 멕시코'),('바예레스 가문','bailleres',None,None,'그루포 발'),
('가르사·페르난데스 가문','femsa',None,None,'펨사'),('앙크 가문','hank',None,None,'바노르테'),('세르비체 가문','servitje',None,None,'빔보'),('리카르도 살리나스','salinas',None,None,'비상장 그루포 살리나스'),
('아스카라가 가문','azcarraga',None,None,'텔레비사')]
HOLD={'h_slim':('슬림 가문','holdco','slim'),'h_walmart':('월마트(미국)','holdco','walmart'),'h_ko':('코카콜라(미국)','holdco',None),'h_kmb':('킴벌리클라크(미국)','holdco','kimberly')}
STK=[('h_slim','AMXB.MX',47),('PE&OLES.MX','FRES.L',75),('h_walmart','WALMEX.MX',70),('FEMSAUBD.MX','KOFUBL.MX',47),('h_ko','KOFUBL.MX',28),('h_kmb','KIMBERA.MX',47)]
SITE=dict(example=['slim','salinasg'],
groupSrcNote='멕시코엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(슬림·라레아·바예레스·가르사 등), 연방 정부, 외국 모회사(월마트·킴벌리클라크) 기준으로 묶었어요.',
lead='멕시코 본사 상장사 상위 {n}곳의 가치 {total} 가운데 {share}가 기업집단 {groups}의 몫이에요. 카를로스 슬림(아메리카 모빌·카르소), 헤르만 라레아(그루포 멕시코), 바예레스(페뇰레스·프레스니요), 펨사 같은 가문이 증시 대부분을 쥐고, 석유·전력은 국영 페멕스·CFE가 맡아요.',
heroCap='혼인과 혈연, 대통령·정당으로 이어진 멕시코 재계 가문과 정치. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
s3p='펨사의 호세 안토니오 페르난데스 카르바할은 가르사 라게라 가문의 사위이고, 바노르테 회장은 제도혁명당 정치인이던 할아버지와 이름이 같아요.',
s6t='{n}개 재계 집안이 대통령·정당과 이어져요',s6p='카를로스 슬림은 1990년 살리나스 정부의 텔멕스 민영화로 통신 제국을 세웠고, 앙크 가문은 제도혁명당의 핵심 정치 가문이에요. 막대는 집안마다 이어진 정부 기구 수예요({npol}곳).',
s7p='슬림 가문이 아메리카 모빌 약 47%, 페뇰레스가 프레스니요 75%, 월마트가 월멕스 70%, 펨사가 코카콜라 펨사 47%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>가문 재벌:</b> 슬림(통신·건설·금융), 라레아(구리·철도), 바예레스(은·보험·백화점), 가르사(펨사)처럼 소수 가문이 증시 가치 대부분을 지배해요. 그루포 멕시코는 미국 상장 서던 코퍼의 대주주이기도 해요.</li><li><b>국영기업:</b> 석유(페멕스)와 전력(CFE)은 연방 정부가 100% 가진 비상장 회사예요.</li><li><b>민영화:</b> 1990년대 국영 통신사 텔멕스, 은행 등이 민영화되며 지금의 재벌이 커졌어요.</li><li><b>외국 모회사:</b> 월마트와 킴벌리클라크가 멕시코 법인을 상장시켜 지배해요.</li>'
POL='공개 자료로 확인한 직책만 빨간 선으로 넣었어요. 셰인바움·로페스 오브라도르 대통령(모레나), 텔멕스를 민영화한 살리나스 데고르타리 전 대통령, 제도혁명당 정치인 카를로스 앙크 곤살레스(바노르테 앙크 가문), 텔레비사의 에밀리오 아스카라가 밀모예요.'

# ---- 12-26 확대: StockAnalysis 상위 100곳 ----
MINCAP=0
R='건설·기계'
KO.update({'GMXT.MX':('GMXT(멕시코 철도)',T_),'FIBRAPL14.MX':('피브라 프롤로지스',R),'LIVEPOLC1.MX':('엘푸에르토 데리버풀',C),'FUNO11.MX':('피브라 우노',R),
'PINFRA.MX':('핀프라(도로 인프라)',B),'SIGMAFA.MX':('시그마 푸드(구 알파)',C),'IDEALB1.MX':('IDEAL(인프라)',B),'CHDRAUIB.MX':('체드라우이',C),'FSITES20.MX':('옵시멕스(통신탑 신탁)',TEL),
'FMTY14.MX':('피브라 몬테레이',R),'Q.MX':('콸리타스(자동차보험)',F),'CMOCTEZ.MX':('모크테수마 시멘트',B),'SORIANAB.MX':('소리아나',C),'ICHB.MX':('인두스트리아스 CH',E),
'EDUCA18.MX':('피브라 에두카',R),'GCC.MX':('GCC(치와와 시멘트)',B),'RA.MX':('레히오날(은행)',F),'DANHOS13.MX':('피브라 단호스',R),'ALSEA.MX':('알세아(외식)',C),
'FRAGUAB.MX':('프라과(약국)',C),'SOMA21.MX':('피브라 소마',R),'NEXT25.MX':('피브라 넥스트',R),'FIBRAMQ12.MX':('피브라 맥쿼리',R),'SIND.US':('신다',I),
'GPROFUT.MX':('그루포 프로푸투로(연금)',F),'ORBIA.MX':('오르비아',E),'LACOMERUBC.MX':('라코메르',C),'GIGANTE.MX':('그루포 히간테',X),'LASITE.MX':('시티오스 라티노아메리카(통신탑)',TEL),
'ALPEKA.MX':('알펙(석유화학)',E),'GBMO.MX':('GBM(증권)',F),'LAMOSA.MX':('라모사(타일)',B),'FCFE18.MX':('FCFE18(에너지 신탁)',E),'FNOVA17.MX':('피브라 노바',R),
'FVIA16.MX':('인프라 비아블레(도로 신탁)',B),'FEXI21.MX':('멕시코 인프라 파트너스',B),'KUOB.MX':('KUO',X),'GNP.MX':('GNP 보험',F),'VOLARA.MX':('볼라리스',T_),
'RLHA.MX':('RLH 프로퍼티스(호텔)',R),'CIEB.MX':('CIE(엔터테인먼트)',M_),'INVEXA.MX':('인벡스',F),'HERDEZ.MX':('그루포 에르데스',C),'CYDSASAA.MX':('시드사',E),
'GPH1.MX':('팔라시오 데이에로',C),'DINEB.MX':('DINE(부동산)',R),'POSADASA.MX':('그루포 포사다스(호텔)',C),'LABB.MX':('헤놈마 랩',H),'ACTINVRB.MX':('악틴베르',F),
'AXTELCPO.MX':('악스텔',TEL),'BWMX.US':('베터웨어',C),'FMX23.MX':('FMX23(신탁)',R),'FSHOP13.MX':('피브라 숍',R),'VINTE.MX':('빈테(주택)',B),
'NEMAKA.MX':('네막(자동차 부품)',A),'AGUILASCPO.MX':('올라마니(아길라스·아스테카 경기장)',M_),'GAVA.MX':('아코스타 베르데',R),'AGUA.MX':('로토플라스',B),'TRAXIONA.MX':('트락시온(물류)',T_),
'CULTIBAB.MX':('쿨티바',C),'STORAGE18.MX':('피브라 스토리지',R),'FIHO12.MX':('피브라 오텔레라',R),'ARA.MX':('콘소르시오 ARA(주택)',B),'CTAXTELA.MX':('콘트롤라도라 악스텔',TEL),
'PASAB.MX':('PASA(환경)',B),'FHIPO14.MX':('FHipo(주택담보 신탁)',F),'MEDICAB.MX':('메디카 수르(병원)',H),'GISSAA.MX':('GISSA',A),'FPLUS16.MX':('피브라 플러스',R),'GICSAB.MX':('힉사',R)})
UNLISTED=[u for u in UNLISTED if u[0]!='mx_gnp']
def _addg(g,ts):
    for i,x in enumerate(GROUPS):
        if x[0]==g: GROUPS[i]=x[:5]+([t for t in x[5] if t!='mx_gnp']+ts,)
_addg('slim',['IDEALB1.MX','LASITE.MX'])
_addg('larrea',['GMXT.MX'])
_addg('bailleres',['GNP.MX','GPH1.MX','GPROFUT.MX'])
_addg('azcarraga',['AGUILASCPO.MX'])
GROUPS+=[('alfa','가르사 사다 가문(알파)','가르사 사다 가문','에너지·화학·소재',False,['SIGMAFA.MX','ALPEKA.MX','NEMAKA.MX','AXTELCPO.MX','CTAXTELA.MX']),
('chedraui','체드라우이 가문','체드라우이 가문','소비재·식품',False,['CHDRAUIB.MX']),
('soriana','마르틴 브링가스 가문(소리아나)','마르틴 브링가스 가문','소비재·식품',False,['SORIANAB.MX']),
('lacomer','곤살레스 노바 가문(라코메르)','곤살레스 노바 가문','소비재·식품',False,['LACOMERUBC.MX']),
('vigil','비힐 가문(인두스트리아스 CH)','루피노 비힐 곤살레스 가문','에너지·화학·소재',False,['ICHB.MX','SIMECB.MX']),
('senderos','센데로스 가문(KUO)','센데로스 가문','지주·종합',False,['KUOB.MX','DINEB.MX']),
('delvalle','델바예 가문(칼루스)','안토니오 델바예 가문','에너지·화학·소재',False,['ORBIA.MX']),
('losada','로사다 가문(히간테)','앙헬 로사다 모레노','지주·종합',False,['GIGANTE.MX']),
('vinci','뱅시(프랑스)','뱅시 공항','운송·물류',True,['OMAB.MX'])]
HOLD.update({'h_vinci':('뱅시 공항(프랑스)','holdco','vinci')})
STK+=[('GMEXICOB.MX','GMXT.MX',70),('h_vinci','OMAB.MX',30)]
SRC.update({'w_alfa':('위키백과, 알파(멕시코)',W+'Alfa_(Mexican_company)'),'w_gmxt':('위키백과, 그루포 멕시코',W+'Grupo_M%C3%A9xico'),'w_oma':('위키백과, OMA',W+'Grupo_Aeroportuario_Centro_Norte'),
'w_orbia':('위키백과, 오르비아',W+'Orbia'),'w_gph':('위키백과, 엘팔라시오 데이에로',W+'El_Palacio_de_Hierro')})
