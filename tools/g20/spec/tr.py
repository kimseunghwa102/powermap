W='https://en.wikipedia.org/wiki/'
META=dict(cc='tr',pre='tr',name='튀르키예',iso3='TUR',en='TÜRKIYE',en_short='튀르키예',lat=39.93,lon=32.86,capital='앙카라',market='BIST',
 asof='2026-12-26',asofk='2026년 12월 26일',stkasof='2025~2026 공시',cmc='https://stockanalysis.com/list/largest-companies-in-turkey/',srcname='StockAnalysis',
 title='튀르키예 경제는 어떤 가문과 국가가 쥐고 있을까',total_n=625,total_cap=298,
 doc='튀르키예 기업: StockAnalysis 기준 튀르키예 본사 상장사 시가총액 상위 100곳(약 3.8억 달러 이상, 상장사 가치의 약 85%, rank=시가총액 순위)과 비상장 주요 회사. mcapE=억 달러, 2026.12.26 시세.',
 gdoc='튀르키예 기업집단. 정부 지정 명단이 없어 지배 가문(코치·사반즈 등), 국가(국부펀드·재무부), 군 관련 재단, 외국 모회사 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약'
R='건설·기계'
KO={'ASELS.IS':('아셀산',S_),'QNBTR.IS':('QNB 핀ansbank',F),'TUPRS.IS':('튀프라시(정유)',E),'GARAN.IS':('가란티 BBVA',F),'BIMAS.IS':('빔(BİM)',C),'THYAO.IS':('튀르키예항공',T_),
'ENKAI.IS':('엔카',B),'KCHOL.IS':('코치 홀딩',X),'ISCTR.IS':('이시은행(İş Bankası)',F),'AKBNK.IS':('악방크',F),'HALKB.IS':('할크방크',F),'YKBNK.IS':('야프크레디',F),'CCOLA.IS':('코카콜라 이체제크',C),
'FROTO.IS':('포드 오토산',A),'EREGL.IS':('에르데미르',E),'TCELL.IS':('투르크셀',TEL),'VAKBN.IS':('바크프방크',F),'SAHOL.IS':('사반즈 홀딩',X),'ISDMR.IS':('이스데미르',E),'TOASO.IS':('토파시',A),
'TTKOM.IS':('튀르크 텔레콤',TEL),'ENJSA.IS':('에네르지사',P_),'TRALT.IS':('튀르크 알튼(금광)',E),'TAVHL.IS':('TAV 공항',T_),'SISE.IS':('시셰잠(유리)',E),'GUBRF.IS':('귀브레타시(비료)',E),
'AEFES.IS':('아나돌루 에페스',C),'PGSUS.IS':('페가수스항공',T_),'OYAKC.IS':('OYAK 시멘트',B),'AKSEN.IS':('악사 에네르지',P_),'MGROS.IS':('미그로스',C),'SASA.IS':('사사 폴리에스테르',E),
'QNBFK.IS':('QNB 금융리스',F),'KLNMA.IS':('튀르키예 개발투자은행',F)}
KO['QNBTR.IS']=('QNB 핀스방크',F)
UNLISTED=[('tr_tvf','Türkiye Wealth Fund','튀르키예 국부펀드(TVF)','금융','2016년 설립. 대통령이 이사회 의장(2018~)','state'),
('tr_ziraat','Ziraat Bankası','지라앗 은행','금융','국가 100% 소유 은행(국부펀드)','state'),('tr_botas','BOTAŞ','보타시(가스·송유관)','에너지·화학·소재','국영 에너지 회사','state'),
('tr_baykar','Baykar','바이카르','조선·방산·항공','바이락타르 가문 소유 드론 회사','baykar'),('tr_calik','Çalık Holding','찰르크 홀딩','지주·종합','찰르크 가문 소유. 에너지·건설·섬유','calik'),
('tr_limak','Limak Holding','리막 홀딩','건설·기계','리막 가문 건설 그룹. 이스탄불 신공항 컨소시엄 참여','limak')]
GROUPS=[('state','국가(국부펀드·재무부)','튀르키예 정부','금융',True,['THYAO.IS','HALKB.IS','VAKBN.IS','TTKOM.IS','TCELL.IS','TRALT.IS','KLNMA.IS','tr_tvf','tr_ziraat','tr_botas']),
('koc','코치 가문','외메르 코치','지주·종합',False,['KCHOL.IS','TUPRS.IS','FROTO.IS','TOASO.IS','YKBNK.IS']),
('sabanci','사반즈 가문','귈레르 사반즈','지주·종합',False,['SAHOL.IS','AKBNK.IS','ENJSA.IS']),
('tskgv','군 강화재단(TSKGV)','튀르키예군 강화재단','조선·방산·항공',True,['ASELS.IS']),
('oyak','OYAK(군인연금)','OYAK','에너지·화학·소재',True,['EREGL.IS','ISDMR.IS','OYAKC.IS']),
('isbank','이시은행 그룹','이시은행(연금재단·공화인민당 지분)','금융',False,['ISCTR.IS','SISE.IS']),
('anadolu','아나돌루 그룹(야즈즈·외질한 가문)','야즈즈·외질한 가문','소비재·식품',False,['AEFES.IS','CCOLA.IS','MGROS.IS']),
('bbva','BBVA(스페인)','BBVA','금융',True,['GARAN.IS']),('qnb','QNB(카타르)','카타르국립은행','금융',True,['QNBTR.IS','QNBFK.IS']),
('tara','타라 가문(엔카)','타라 가문','건설·기계',False,['ENKAI.IS']),('topbas','톱바시 가문(빔)','톱바시 가문','소비재·식품',False,['BIMAS.IS']),
('esas','에사스 홀딩(셰브켓 사반즈 가문)','셰브켓 사반즈 가문','운송·물류',False,['PGSUS.IS']),('adp','ADP(프랑스 공항공사)','파리공항공사','운송·물류',True,['TAVHL.IS']),
('kazanci','카잔즈 가문(악사)','카잔즈 가문','전력·전선',False,['AKSEN.IS']),('erdemoglu','에르데모을루 가문(사사)','에르데모을루 가문','에너지·화학·소재',False,['SASA.IS']),
('baykar','바이락타르 가문(바이카르)','셀추크 바이락타르','조선·방산·항공',False,['tr_baykar']),('calik','찰르크 가문','아흐메트 찰르크','지주·종합',False,['tr_calik']),
('limak','리막 가문','니하트 외즈데미르','건설·기계',False,['tr_limak'])]
ENT=[('erdogan','에르도안 집안','정관계','레제프 타이이프 에르도안(대통령 2014~, 총리 2003~2014, 정의개발당)'),
('govt','대통령·내각','당·국가','튀르키예 대통령과 장관'),('akp','정의개발당(AKP)','당·국가','집권 여당. 에르도안이 창당'),('chp','공화인민당(CHP)','당·국가','아타튀르크가 세운 제1야당')]
SRC={'w_erdogan':('위키백과, 레제프 타이이프 에르도안',W+'Recep_Tayyip_Erdo%C4%9Fan'),'w_albayrak':('위키백과, 베라트 알바이라크',W+'Berat_Albayrak'),'w_bayraktar':('위키백과, 셀추크 바이락타르',W+'Sel%C3%A7uk_Bayraktar'),
'w_tvf':('위키백과, 튀르키예 국부펀드',W+'T%C3%BCrkiye_Wealth_Fund'),'w_isbank':('위키백과, 이시은행',W+'T%C3%BCrkiye_%C4%B0%C5%9F_Bankas%C4%B1'),'w_koc':('위키백과, 코치 가문',W+'Ko%C3%A7_family'),
'w_sabanci':('위키백과, 사반즈 가문',W+'Sabanc%C4%B1_family'),'w_aselsan':('위키백과, 아셀산',W+'Aselsan'),'w_anadolu':('위키백과, 아나돌루 그룹',W+'Anadolu_Group'),'w_esas':('위키백과, 에사스 홀딩',W+'Esas_Holding'),
'w_koza':('위키백과, 코자 이페크',W+'Koza-%C4%B0pek_Holding')}
REL=[('pt01','party','erdogan','레제프 타이이프 에르도안','govt','','w_erdogan','대통령(2014~), 총리(2003~2014)',None),('pt02','party','erdogan','레제프 타이이프 에르도안','akp','','w_erdogan','정의개발당 창당·대표',None),
('o01','org','erdogan','레제프 타이이프 에르도안','state','','w_tvf','국부펀드(TVF) 이사회 의장(2018~)',None),
('m01','marriage','baykar','셀추크 바이락타르','erdogan','쉬메이예 에르도안','w_bayraktar','2016년 결혼. 바이락타르는 드론 회사 바이카르 이사회 의장',None),
('m02','marriage','calik','베라트 알바이라크','erdogan','에스라 에르도안','w_albayrak','2004년 결혼',None),
('pt03','party','calik','베라트 알바이라크','govt','','w_albayrak','에너지장관(2015~2018), 재무장관(2018~2020). 그 전 찰르크 홀딩 CEO(2007~2013)','past'),
('o02','org','isbank','','chp','','w_isbank','아타튀르크가 남긴 이시은행 지분(약 28%)의 권리를 공화인민당이 행사',None),
('f01','family','koc','베흐비 코치','koc','라흐미 코치','w_koc','부자. 베흐비 코치가 1926년 창업',None),('f02','family','koc','라흐미 코치','koc','외메르 코치','w_koc','부자. 외메르가 코치 홀딩 회장',None),
('f03','family','sabanci','사크프 사반즈','sabanci','귈레르 사반즈','w_sabanci','삼촌–조카. 귈레르가 사반즈 홀딩 회장',None),
('f04','family','sabanci','하즈 외메르 사반즈','esas','셰브켓 사반즈','w_esas','부자(분가). 셰브켓 사반즈 가문의 에사스 홀딩이 페가수스 대주주',None),
('pr01','partner','anadolu','카밀 야즈즈','anadolu','이제트 외질한','w_anadolu','1950년대 함께 창업한 두 가문이 공동 경영',None),
('o03','org','state','','govt','','w_koza','튀르크 알튼(옛 코자 알튼)은 2016년부터 정부 기관(예금보험기금 TMSF)이 관리','past')]
PROF={'erdogan:레제프 타이이프 에르도안':('대통령(2014~), 국부펀드 이사회 의장',[],'w_erdogan'),'koc:외메르 코치':('코치 홀딩 회장',['코치 홀딩(가문 지분)'],'w_koc'),
'sabanci:귈레르 사반즈':('사반즈 홀딩 회장',['사반즈 홀딩(가문 지분)'],'w_sabanci'),'baykar:셀추크 바이락타르':('바이카르 이사회 의장',['바이카르'],'w_bayraktar'),'calik:베라트 알바이라크':('전 재무장관',[],'w_albayrak')}
OWN=[('코치 가문','koc',None,None,'코치 홀딩 → 튀프라시·포드 오토산·야프크레디'),('사반즈 가문','sabanci',None,None,'사반즈 홀딩 → 악방크'),('야즈즈·외질한 가문','anadolu',None,None,'아나돌루 그룹'),
('바이락타르 가문','baykar',None,None,'비상장 바이카르'),('타라 가문','tara',None,None,'엔카')]
HOLD={'h_tvf':('튀르키예 국부펀드(TVF)','public','state'),'h_tr':('재무부','public','state'),'h_tskgv':('군 강화재단(TSKGV)','public','tskgv'),'h_chp':('공화인민당(아타튀르크 지분)','holdco','isbank'),
'h_ispf':('이시은행 직원 연금재단','holdco','isbank'),'h_ford':('포드(미국)','holdco',None),'h_stla':('스텔란티스','holdco',None),'h_eon':('E.ON(독일)','holdco',None),
'h_bbva':('BBVA(스페인)','holdco','bbva'),'h_qnb':('QNB(카타르)','holdco','qnb'),'h_oyak':('OYAK(군인연금)','public','oyak'),'h_ko':('코카콜라(미국)','holdco',None),'h_adp':('ADP(프랑스)','holdco','adp')}
STK=[('h_tvf','THYAO.IS',49),('h_tvf','TTKOM.IS',62),('h_tvf','HALKB.IS',91),('h_tvf','TCELL.IS',26),('h_tr','VAKBN.IS',75),('h_tskgv','ASELS.IS',74),('h_chp','ISCTR.IS',28),('h_ispf','ISCTR.IS',37),
('ISCTR.IS','SISE.IS',51),('KCHOL.IS','TUPRS.IS',51),('KCHOL.IS','FROTO.IS',41),('h_ford','FROTO.IS',41),('KCHOL.IS','TOASO.IS',38),('h_stla','TOASO.IS',38),('KCHOL.IS','YKBNK.IS',61),
('SAHOL.IS','AKBNK.IS',41),('SAHOL.IS','ENJSA.IS',40),('h_eon','ENJSA.IS',40),('h_bbva','GARAN.IS',86),('h_qnb','QNBTR.IS',99),('h_oyak','EREGL.IS',49),('EREGL.IS','ISDMR.IS',95),
('AEFES.IS','CCOLA.IS',50),('h_ko','CCOLA.IS',20),('h_adp','TAVHL.IS',46)]
SITE=dict(example=['koc','erdogan'],
groupSrcNote='튀르키예엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(코치·사반즈·아나돌루 등), 국가(국부펀드·재무부), 군 관련 재단(TSKGV·OYAK), 외국 모회사 기준으로 묶었어요.',
lead='튀르키예 본사 상장사 상위 {n}곳의 가치 {total} 가운데 {share}가 기업집단 {groups}의 몫이에요. 국부펀드가 튀르키예항공·할크방크·튀르크 텔레콤을, 군 재단이 아셀산(방산)과 에르데미르(철강)를 갖고, 코치·사반즈 가문이 민간 대기업을 이끌어요.',
heroCap='혼인과 대통령·정당으로 이어진 튀르키예 재계 가문과 정치. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
s3p='드론 회사 바이카르의 셀추크 바이락타르와 전 재무장관 베라트 알바이라크는 에르도안 대통령의 사위예요. 사반즈 가문은 페가수스항공의 에사스 홀딩으로 분가했어요.',
s6t='{n}개 재계 집안이 대통령·정당과 이어져요',s6p='에르도안 대통령은 국부펀드 이사회 의장이고, 제1야당 공화인민당은 아타튀르크가 남긴 이시은행 지분 약 28%의 권리를 행사해요. 막대는 집안마다 이어진 정부 기구 수예요({npol}곳).',
s7p='국부펀드가 할크방크 91%·튀르크 텔레콤 약 62%·튀르키예항공 49%, 군 강화재단이 아셀산 74%, OYAK가 에르데미르 49%를 가져요. 코치 홀딩은 튀프라시 51%(지주회사 경유)·야프크레디 61%예요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>국가와 군:</b> 국부펀드(TVF)와 재무부가 은행·항공·통신을, 군 강화재단(TSKGV)과 군인연금(OYAK)이 방산·철강·시멘트를 가져요.</li><li><b>가문 재벌(홀딩):</b> 코치(정유·자동차·은행·가전)와 사반즈(은행·에너지·시멘트)가 양대 재벌이고, 외국 자동차 회사와 합작사를 50:50 가깝게 나눠 가져요.</li><li><b>정당 지분:</b> 공화인민당이 아타튀르크의 유언에 따라 이시은행 지분 권리를 행사하는 특이한 구조예요.</li><li><b>외국 은행:</b> 가란티(스페인 BBVA), QNB 핀스방크(카타르)는 외국 은행이 지배해요.</li>'
POL='공개 자료로 확인한 직책만 빨간 선으로 넣었어요. 에르도안 대통령(국부펀드 의장)과 사위 셀추크 바이락타르(바이카르)·베라트 알바이라크(전 재무장관, 찰르크 홀딩 CEO 출신), 이시은행 지분을 가진 공화인민당이에요.'

MINCAP=0
KO.update({'ENPRA.IS':('엔파라 은행',F),'ENERY.IS':('에네리아 에네르지',P_),'INVES.IS':('인베스트코 홀딩',X),'AHGAZ.IS':('아흘라트즈 가스',P_),'ASTOR.IS':('아스토르 에네르지',P_),
'BRSAN.IS':('보루산 보루(강관)',E),'ZRGYO.IS':('지라앗 부동산투자',R),'PKENT.IS':('페트로켄트 투리즘',C),'MPARK.IS':('메디컬파크(MLP 사을륵)',H),'KTLEV.IS':('카틀름에빔',F),
'RYGYO.IS':('레이사스 부동산투자',R),'TRGYO.IS':('토룬라르 부동산투자',R),'SELEC.IS':('셀추크 엑자(의약품 유통)',H),'KENT.IS':('켄트 식품',C),'TKFEN.IS':('테크펜 홀딩',B),
'AGHOL.IS':('AG 아나돌루 그루부 홀딩',X),'EKGYO.IS':('엠라크 코누트 부동산투자',R),'AKFIS.IS':('아크펜 건설',B),'AYGAZ.IS':('아이가스',E),'TURSG.IS':('튀르키예 시고르타',F),
'RGYAS.IS':('뢰네산스 부동산',R),'DOHOL.IS':('도안 홀딩',X),'VEYAS.IS':('튀르케르 반괼뤼 에네르지',P_),'ANSGR.IS':('아나돌루 시고르타',F),'RYSAS.IS':('레이사스 물류',T_),
'ALARK.IS':('알라르코 홀딩',X),'TABGD.IS':('TAB 식품',C),'CVKMD.IS':('CVK 광산',E),'YGGYO.IS':('예니 기마트 부동산투자',R),'GLRMK.IS':('귈레르마크',B),'TRMET.IS':('TR 아나돌루 금속광산',E),
'ISMEN.IS':('이시 야트름(증권)',F),'AGESA.IS':('아게사 생명·연금',F),'HEPS.US':('헵시부라다',I),'PETKM.IS':('페트킴',E),'ARCLK.IS':('아르첼리크',C),'AKSA.IS':('악사 아크릴릭',E),
'KRDMD.IS':('카르데미르',E),'CIMSA.IS':('침사 시멘트',B),'ANHYT.IS':('아나돌루 하야트 연금',F),'OTKAR.IS':('오토카르',S_),'TTRAK.IS':('튀르크 트락퇴르',B),'VERUS.IS':('베루사 홀딩',X),
'EFOR.IS':('에포르 야트름',X),'DSTKF.IS':('데스테크 팩토링',F),'TBORG.IS':('튀르크 투보르그',C),'ECILC.IS':('엑자즈바시 일라치',H),'BRYAT.IS':('보루산 야트름',X),'GLYHO.IS':('글로벌 야트름 홀딩',X),
'KARCL.IS':('카르데미르 첼리크',E),'CLEBI.IS':('첼레비 항공서비스',T_),'AKCNS.IS':('악찬사 시멘트',B),'QUICK.IS':('퀵 시고르타',F),'NUHCM.IS':('누흐 시멘트',B),'ORZAX.IS':('오르작스 제약',H),
'TSKB.IS':('튀르키예 산업개발은행',F),'BASGZ.IS':('바슈켄트 가스',P_),'ADGYO.IS':('아드라 부동산투자',R),'KLSER.IS':('칼레세라믹',B),'KLRHO.IS':('킬레르 홀딩',X),'GRSEL.IS':('귀르셀 관광운송',T_),
'GENIL.IS':('겐 제약',H),'SOKM.IS':('쇼크 마켓',C),'ULKER.IS':('윌케르 비스퀴',C),'DOAS.IS':('도우시 오토모티브',A),'BRISA.IS':('브리사 브리지스톤',A),'QNBTR.IS':('QNB 은행',F)})
def _addg(gid,ts):
    for i,g in enumerate(GROUPS):
        if g[0]==gid: GROUPS[i]=g[:5]+(g[5]+ts,)
_addg('koc',['AYGAZ.IS','ARCLK.IS','OTKAR.IS','TTRAK.IS'])
_addg('sabanci',['CIMSA.IS','AKCNS.IS','BRISA.IS','AGESA.IS'])
_addg('anadolu',['AGHOL.IS'])
_addg('isbank',['ANSGR.IS','ANHYT.IS','TSKB.IS','ISMEN.IS'])
_addg('state',['TURSG.IS','ZRGYO.IS','EKGYO.IS'])
_addg('qnb',['ENPRA.IS'])
GROUPS+=[('dogan','도안 가문','아이든 도안','지주·종합',False,['DOHOL.IS']),('alarko','알라르코(가리흐·알라톤 가문)','가리흐·알라톤 가문','건설·기계',False,['ALARK.IS']),
('tekfen','테크펜(창업 가문)','테크펜 창업 3가문','건설·기계',False,['TKFEN.IS']),('eczacibasi','엑자즈바시 가문','뷜렌트 엑자즈바시','바이오·제약',False,['ECILC.IS']),
('borusan','보루산(코자브익 가문)','아흐메트 코자브익','에너지·화학·소재',False,['BRSAN.IS','BRYAT.IS']),('yildiz','이을드즈 홀딩(윌케르 가문)','무라트 윌케르','소비재·식품',False,['ULKER.IS']),
('dogus','도우시 그룹(샤헨크 가문)','페리트 샤헨크','자동차',False,['DOAS.IS']),('socar','SOCAR(아제르바이잔 국영)','SOCAR','에너지·화학·소재',True,['PETKM.IS']),
('kaspi','카스피(카자흐스탄)','카스피','인터넷·IT·게임',True,['HEPS.US']),('tarimkredi','타름 크레디 협동조합','타름 크레디','에너지·화학·소재',False,['GUBRF.IS'])]
HOLD.update({'h_koc':('코치 가문(코치 홀딩 지분)','holdco','koc'),'h_cnh':('CNH 인더스트리얼','holdco',None),'h_heid':('하이델베르크 머티리얼즈','holdco',None),'h_bridgestone':('브리지스톤','holdco',None),
'h_ageas':('에이지스(벨기에)','holdco',None),'h_aeh':('아나돌루 엔뒤스트리 홀딩','holdco','anadolu'),'h_adilbey':('아딜베이 홀딩(도안 가문)','holdco','dogan'),'h_socar':('SOCAR','holdco','socar'),
'h_kaspi':('카스피','holdco','kaspi'),'h_tk':('타름 크레디','holdco','tarimkredi'),'h_toki':('주택개발청(TOKİ)','public','state'),'h_pladis':('이을드즈 홀딩·플라디스','holdco','yildiz'),'h_dogus':('도우시 홀딩','holdco','dogus')})
STK+=[('KCHOL.IS','AYGAZ.IS',41),('KCHOL.IS','ARCLK.IS',41),('KCHOL.IS','OTKAR.IS',45),('KCHOL.IS','TTRAK.IS',38),('h_cnh','TTRAK.IS',38),('SAHOL.IS','CIMSA.IS',55),('SAHOL.IS','AKCNS.IS',40),
('h_heid','AKCNS.IS',40),('SAHOL.IS','BRISA.IS',44),('h_bridgestone','BRISA.IS',44),('SAHOL.IS','AGESA.IS',40),('h_ageas','AGESA.IS',40),('h_aeh','MGROS.IS',50),('AGHOL.IS','AEFES.IS',43),
('ISCTR.IS','ANSGR.IS',57),('ISCTR.IS','TSKB.IS',50),('ISCTR.IS','ISMEN.IS',66),('h_tvf','TURSG.IS',81),('h_toki','EKGYO.IS',49),('h_adilbey','DOHOL.IS',64),('h_socar','PETKM.IS',51),
('h_kaspi','HEPS.US',65),('h_tk','GUBRF.IS',76),('h_pladis','ULKER.IS',51)]
SRC.update({'w_dogan':('위키백과, 아이든 도안',W+'Ayd%C4%B1n_Do%C4%9Fan'),'w_vuslat':('위키백과, 부슬라트 도안 사반즈',W+'Vuslat_Do%C4%9Fan_Sabanc%C4%B1'),'w_hanzade':('위키백과, 한자데 도안 보이네르',W+'Hanzade_Do%C4%9Fan_Boyner'),
'w_kaspi':('카스피, 헵시부라다 인수 발표(2025)','https://ir.kaspi.kz/'),'w_ulker':('위키백과, 이을드즈 홀딩',W+'Y%C4%B1ld%C4%B1z_Holding'),'w_dogus':('위키백과, 도우시 그룹',W+'Do%C4%9Fu%C5%9F_Group'),
'w_borusan':('위키백과, 보루산 홀딩',W+'Borusan_Holding'),'w_ecza':('위키백과, 엑자즈바시 홀딩',W+'Eczac%C4%B1ba%C5%9F%C4%B1_Holding'),'w_petkim':('위키백과, 페트킴',W+'Petkim')})
REL+=[('m03','marriage','dogan','부슬라트 도안','esas','알리 사반즈','w_vuslat','부슬라트 도안 사반즈(아이든 도안의 딸)와 페가수스 회장 알리 사반즈의 혼인',None),
('f05','family','dogan','아이든 도안','dogan','부슬라트 도안 사반즈','w_dogan','부녀. 부슬라트는 휘리예트 신문 대표를 지냄',None),
('f06','family','dogan','아이든 도안','kaspi','한자데 도안 보이네르','w_hanzade','부녀. 한자데가 헵시부라다를 창업했고 2025년 카스피가 경영권을 인수',None),
('f07','family','yildiz','사비트 윌케르','yildiz','무라트 윌케르','w_ulker','부자. 무라트 윌케르가 이을드즈 홀딩 회장',None),
('f08','family','dogus','아이훈 샤헨크','dogus','페리트 샤헨크','w_dogus','부자. 페리트 샤헨크가 도우시 그룹 회장',None),
('f09','family','borusan','아시르 코자브익','borusan','아흐메트 코자브익','w_borusan','부자. 보루산 창업 가문',None),
('f10','family','eczacibasi','네자트 엑자즈바시','eczacibasi','뷜렌트 엑자즈바시','w_ecza','부자. 엑자즈바시 그룹 창업 가문',None)]
PROF.update({'dogan:아이든 도안':('도안 홀딩 창업자·명예회장',['도안 홀딩(가문 지분 약 64%)'],'w_dogan'),'esas:알리 사반즈':('페가수스항공 회장',['에사스 홀딩'],'w_vuslat'),
'yildiz:무라트 윌케르':('이을드즈 홀딩 회장',['윌케르 비스퀴(이을드즈 경유)'],'w_ulker'),'dogus:페리트 샤헨크':('도우시 그룹 회장',[],'w_dogus'),'kaspi:한자데 도안 보이네르':('헵시부라다 창업자',[],'w_hanzade')})
OWN+=[('도안 가문','dogan',None,None,'도안 홀딩 약 64%'),('윌케르 가문','yildiz',None,None,'이을드즈 홀딩 → 윌케르 비스퀴'),('샤헨크 가문','dogus',None,None,'도우시 그룹')]
