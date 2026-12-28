W='https://en.wikipedia.org/wiki/'
MINCAP=0.5
META=dict(cc='ar',pre='ar',name='아르헨티나',iso3='ARG',en='ARGENTINA',en_short='아르헨티나',lat=-34.60,lon=-58.38,capital='부에노스아이레스',market='BYMA',defmk='BYMA',
 asof='2026-12-26',asofk='2026년 12월 26일',stkasof='2025~2026 공시',cmc='https://stockanalysis.com/list/largest-companies-in-argentina/',srcname='StockAnalysis·CompaniesMarketCap',
 title='아르헨티나 경제는 어떤 가문과 국가가 쥐고 있을까',total_n=73,total_cap=142,
 doc='아르헨티나 기업: StockAnalysis·CompaniesMarketCap 기준 아르헨티나 본사 상장사 시가총액 상위 37곳(전체 73곳 가치의 약 99%, rank=시가총액 순위)과 비상장 주요 회사. 대부분 미국에도 상장했지만 부에노스아이레스 거래소(BYMA)로 표시, 메르카도리브레는 미국 상장. mcapE=억 달러, 2026.12.26 시세.',
 gdoc='아르헨티나 기업집단. 정부 지정 명단이 없어 지배 가문·국가·외국 모회사 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약'
KO={'MELI.US':('메르카도리브레',I),'YPF':('YPF',E),'GGAL':('갈리시아 금융그룹',F),'TEO':('텔레콤 아르헨티나',TEL),'PAM':('팜파 에네르히아',P_),'BMA':('방코 마크로',F),
'TGS':('남부가스수송(TGS)',E),'BBAR':('BBVA 아르헨티나',F),'TXAR.BA':('테르니움 아르헨티나',E),'CEPU':('센트랄 푸에르토',P_),'ALUA.BA':('알루아르',E),'LOMA':('로마 네그라',B),
'IRS':('IRSA',B),'CELU.BA':('셀룰로사 아르헨티나',E),'EDN':('에데노르',P_),'SUPV':('수페르비엘',F)}
UNLISTED=[('ar_techint','Techint Group (San Faustino)','테친트 그룹(산파우스티노)','지주·종합','로카 가문 지주회사. 룩셈부르크 상장 테나리스·테르니움의 최대주주','rocca'),
('ar_ca','Corporación América','코르포라시온 아메리카','운송·물류','에두아르도 에우르네키안 소유. 공항 운영·에너지 등','eurnekian'),
('ar_clarin','Grupo Clarín','그루포 클라린','엔터·미디어','엑토르 마그네토 등이 지배하는 미디어 그룹(클라린은 상장, 지분은 가문 신탁)','clarin'),
('ar_socma','Socma (Grupo Macri)','소크마(마크리 그룹)','건설·기계','프랑코 마크리가 세운 가문 그룹','macri'),
('ar_bna','Banco de la Nación Argentina','아르헨티나 국립은행','금융','연방 정부 100% 소유 은행','state')]
GROUPS=[('state','연방 정부','아르헨티나 연방 정부','에너지·화학·소재',True,['YPF','ar_bna']),
('mindlin','마르셀로 민들린(팜파)','마르셀로 민들린','전력·전선',False,['PAM','TGS']),
('clarin','클라린·핀테크(텔레콤)','엑토르 마그네토·다비드 마르티네스','통신',False,['TEO','ar_clarin']),
('galicia','에스카사니·아예르사·브라운 가문(갈리시아)','에스카사니 가문 등','금융',False,['GGAL']),
('brito','브리토 가문(마크로)','호르헤 파블로 브리토','금융',False,['BMA']),
('bbva','BBVA(스페인)','BBVA','금융',True,['BBAR']),
('rocca','로카 가문(테친트)','파올로 로카','에너지·화학·소재',False,['TXAR.BA','ar_techint']),
('intercement','인테르시멘트(브라질 모타 가문)','인테르시멘트','건설·기계',True,['LOMA']),
('elsztain','에두아르도 엘스타인(IRSA)','에두아르도 엘스타인','건설·기계',False,['IRS']),
('madanes','마다네스 가문(알루아르)','마다네스 가문','에너지·화학·소재',False,['ALUA.BA']),
('eurnekian','에두아르도 에우르네키안','에두아르도 에우르네키안','운송·물류',False,['ar_ca']),
('macri','마크리 가문','마크리 가문','건설·기계',False,['ar_socma'])]
ENT=[('milei','밀레이','정관계','하비에르 밀레이(대통령, 2023~, 자유전진당)'),
('macripol','마우리시오 마크리','정관계','마우리시오 마크리(대통령, 2015~2019, 공화국제안당). 보카 주니어스 회장을 지냄'),
('kirchner','키르치네르 집안','정관계','네스토르 키르치네르(대통령 2003~2007), 크리스티나 페르난데스 데키르치네르(대통령 2007~2015, 부통령 2019~2023). 크리스티나는 2022년 부패로 유죄, 2025년 대법원 확정'),
('govt','대통령·내각','당·국가','아르헨티나 연방 정부(대통령과 장관)'),('lla','자유전진당','당·국가','밀레이가 이끄는 우파 정당'),
('pj','정의당(페론주의)','당·국가','페론주의 정당'),('pro','공화국제안당(PRO)','당·국가','마크리가 세운 중도우파 정당')]
SRC={'w_milei':('위키백과, 하비에르 밀레이',W+'Javier_Milei'),'w_macri':('위키백과, 마우리시오 마크리',W+'Mauricio_Macri'),'w_franco':('위키백과, 프랑코 마크리',W+'Franco_Macri'),
'w_cfk':('위키백과, 크리스티나 페르난데스 데키르치네르',W+'Cristina_Fern%C3%A1ndez_de_Kirchner'),'w_ypf':('위키백과, YPF',W+'YPF'),'w_eurnekian':('위키백과, 에두아르도 에우르네키안',W+'Eduardo_Eurnekian'),
'w_mindlin':('위키백과, 팜파 에네르히아',W+'Pampa_Energ%C3%ADa'),'w_clarin':('위키백과, 그루포 클라린',W+'Grupo_Clar%C3%ADn'),'w_techint':('위키백과, 테친트',W+'Techint'),
'w_galperin':('위키백과, 마르코스 갈페린',W+'Marcos_Galperin'),'w_medialaw':('위키백과, 아르헨티나 방송법(2009)',W+'Audiovisual_Communication_Services_Law')}
REL=[('pt01','party','milei','하비에르 밀레이','govt','','w_milei','대통령(2023~)',None),('pt02','party','milei','하비에르 밀레이','lla','','w_milei','자유전진당 대표',None),
('o01','org','milei','하비에르 밀레이','eurnekian','','w_milei','정치 입문 전 코르포라시온 아메리카 수석 이코노미스트','past'),
('pt03','party','macripol','마우리시오 마크리','govt','','w_macri','대통령(2015~2019)','past'),('pt04','party','macripol','마우리시오 마크리','pro','','w_macri','공화국제안당 창당',None),
('f01','family','macri','프랑코 마크리','macripol','마우리시오 마크리','w_franco','부자. 아버지가 소크마 그룹 창업(2019년 별세)',None),
('pt05','party','kirchner','크리스티나 페르난데스 데키르치네르','govt','','w_cfk','대통령(2007~2015), 부통령(2019~2023)','past'),
('pt06','party','kirchner','크리스티나 페르난데스 데키르치네르','pj','','w_cfk','정의당 대표',None),
('o02','org','kirchner','크리스티나 페르난데스 데키르치네르','state','','w_ypf','2012년 정부가 렙솔 소유 YPF 지분 51%를 국유화','past'),
('o03','org','clarin','엑토르 마그네토','kirchner','','w_medialaw','2009년 방송법을 둘러싸고 키르치네르 정부와 장기 분쟁','past'),
('f02','family','rocca','로베르토 로카','rocca','파올로 로카','w_techint','부자. 할아버지 아고스티노 로카가 1945년 테친트 창업',None)]
PROF={'milei:하비에르 밀레이':('아르헨티나 대통령(2023~)',[],'w_milei'),
'rocca:파올로 로카':('테친트 그룹 회장, 테나리스 CEO',['테나리스·테르니움(산파우스티노 경유)'],'w_techint'),'mindlin:마르셀로 민들린':('팜파 에네르히아 회장',['팜파 에네르히아'],'w_mindlin'),
'eurnekian:에두아르도 에우르네키안':('코르포라시온 아메리카 회장',['코르포라시온 아메리카'],'w_eurnekian'),'macripol:마우리시오 마크리':('전 대통령(2015~2019)',[],'w_macri')}
OWN=[('로카 가문','rocca',None,None,'테친트(테나리스·테르니움)'),('마르코스 갈페린','MELI.US',['MELI.US'],None,'메르카도리브레 창업자·회장, 지분 약 7%'),('에두아르도 에우르네키안','eurnekian',None,None,'비상장 코르포라시온 아메리카'),
('마르셀로 민들린','mindlin',None,None,'팜파 에네르히아'),('에두아르도 엘스타인','elsztain',None,None,'IRSA')]
HOLD={'h_state':('연방 정부','public','state'),'h_bbva':('BBVA(스페인)','holdco','bbva'),'h_ternium':('테르니움(룩셈부르크, 테친트)','holdco','rocca'),
'h_inter':('인테르시멘트(브라질)','holdco','intercement'),'h_cvh':('카블레비시온 홀딩(클라린 측)','holdco','clarin'),'h_fintech':('핀테크(다비드 마르티네스)','holdco','clarin'),'h_ciesa':('CIESA(팜파·시엘레츠키 그룹)','holdco','mindlin')}
STK=[('h_state','YPF',51),('h_bbva','BBAR',66),('h_ternium','TXAR.BA',62),('h_inter','LOMA',52),('h_cvh','TEO',39),('h_fintech','TEO',20),('h_ciesa','TGS',51)]
SITE=dict(example=['macri','milei'],
groupSrcNote='아르헨티나엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문·창업자(로카·갈페린·민들린 등), 국가, 외국 모회사(BBVA 등) 기준으로 묶었어요.',
lead='아르헨티나 본사 상장사 상위 {n}곳의 가치 {total} 가운데 {share}가 기업집단 {groups}의 몫이에요. 메르카도리브레(창업자 마르코스 갈페린, 분산 소유) 한 곳이 증시 가치의 절반이 넘고, 국가가 YPF 51%를 가져요. 테친트(로카 가문)의 테나리스·테르니움은 룩셈부르크에 본사를 둬서 따로 표시했어요.',
heroCap='혈연과 대통령·정당으로 이어진 아르헨티나 재계 가문과 정치. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
s3p='마우리시오 마크리 전 대통령은 건설 재벌 프랑코 마크리의 아들이고, 테친트는 로카 가문이 3대째 이끌어요.',
s6t='{n}개 재계 집안이 대통령·정당과 이어져요',s6p='밀레이 대통령은 에우르네키안의 코르포라시온 아메리카 수석 이코노미스트 출신이고, 키르치네르 정부는 2012년 YPF를 국유화하고 클라린 그룹과 방송법으로 다퉜어요. 막대는 집안마다 이어진 정부 기구 수예요({npol}곳).',
s7p='연방 정부가 YPF 51%, BBVA가 BBVA 아르헨티나 66%, 테르니움이 테르니움 아르헨티나 62%, 클라린 측이 텔레콤 아르헨티나 약 39%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>작은 증시:</b> 아르헨티나 상장사는 18곳 정도이고 메르카도리브레 한 곳이 가치의 절반이 넘어요. 그래서 기준을 5억 달러로 낮췄어요.</li><li><b>국유화:</b> 2012년 정부가 스페인 렙솔에게서 YPF 지분 51%를 국유화했어요.</li><li><b>해외 본사:</b> 아르헨티나 최대 산업 그룹 테친트의 테나리스·테르니움은 룩셈부르크 법인으로 해외 상장해 비상장 지주회사로만 넣었어요.</li><li><b>미디어 권력:</b> 클라린 그룹은 텔레콤 아르헨티나를 지배하고, 키르치네르 정부와 오래 다퉜어요.</li>'
POL='공개 자료로 확인한 직책만 빨간 선으로 넣었어요. 밀레이 대통령(코르포라시온 아메리카 출신), 마크리 전 대통령(마크리 그룹), 키르치네르 집안(YPF 국유화, 클라린과 분쟁)이에요.'

# ---- 12-26 확대: StockAnalysis 상위 37곳 ----
MINCAP=0
KO.update({'BYMA.BA':('BYMA(증권거래소)','금융'),'CVH.BA':('카블레비시온 홀딩','통신'),'TRAN.BA':('트란세네르(송전)','전력·전선'),'METR.BA':('메트로가스','에너지·화학·소재'),
'TGNO4.BA':('북부가스수송(TGN)','에너지·화학·소재'),'BPAT.BA':('방코 파타고니아','금융'),'CRES.BA':('크레수드(농업·부동산)','소비재·식품'),'MOLA.BA':('몰리노스 아그로','소비재·식품'),
'CTIO.BA':('콘술타티오(부동산)','건설·기계'),'RAGH.BA':('RAGHSA(부동산)','건설·기계'),'A3.BA':('A3 메르카도스','금융'),'ECOG.BA':('에코가스','에너지·화학·소재'),'VALO.BA':('방코 데 발로레스','금융'),
'CGPA2.BA':('카무치 가스 팜페아나','에너지·화학·소재'),'CAPX.BA':('카펙스(에너지)','에너지·화학·소재'),'GBAN.BA':('나투르지 BAN','에너지·화학·소재'),'MOLI.BA':('몰리노스 리오 데라플라타','소비재·식품'),
'PATA.BA':('라 아노니마(슈퍼마켓)','소비재·식품'),'EDSH.BA':('EDESA 홀딩(전력)','전력·전선'),'HARG.BA':('올심 아르헨티나','건설·기계'),'BHIP.BA':('방코 이포테카리오','금융')})
def _addg(g,ts):
    for i,x in enumerate(GROUPS):
        if x[0]==g: GROUPS[i]=x[:5]+(x[5]+ts,)
_addg('clarin',['CVH.BA'])
_addg('elsztain',['CRES.BA'])
_addg('state',['METR.BA'])
GROUPS+=[('perezcompanc','페레스 콤판크 가문(몰리노스)','루이스 페레스 콤판크','소비재·식품',False,['MOLA.BA','MOLI.BA']),
('costantini','에두아르도 코스탄티니(콘술타티오)','에두아르도 코스탄티니','건설·기계',False,['CTIO.BA']),
('bdbrasil','방쿠 두 브라질(브라질 국영)','방쿠 두 브라질','금융',True,['BPAT.BA']),
('holcim','올심(스위스)','올심','건설·기계',True,['HARG.BA']),
('naturgy','나투르지(스페인)','나투르지','에너지·화학·소재',True,['GBAN.BA'])]
SRC.update({'w_perezcompanc':('위키백과, 그레고리오 페레스 콤판크',W+'Gregorio_P%C3%A9rez_Companc'),'w_costantini':('위키백과, 에두아르도 코스탄티니',W+'Eduardo_Costantini'),
'w_cresud':('위키백과, 크레수드',W+'Cresud')})
ENT+=[('perezc','그레고리오 페레스 콤판크','재계','그레고리오 페레스 콤판크(1934~). 옛 페레스 콤판크 그룹 창업자, 몰리노스 지배 가문 수장')]
REL+=[('f20','family','perezc','그레고리오 페레스 콤판크','perezcompanc','루이스 페레스 콤판크','w_perezcompanc','부자. 아들 루이스가 몰리노스 회장',None),
('o20','org','elsztain','에두아르도 엘스타인','elsztain','','w_cresud','크레수드가 IRSA의 지배주주',None)]
