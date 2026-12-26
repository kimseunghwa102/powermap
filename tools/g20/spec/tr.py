W='https://en.wikipedia.org/wiki/'
META=dict(cc='tr',pre='tr',name='튀르키예',iso3='TUR',en='TÜRKIYE',en_short='튀르키예',lat=39.93,lon=32.86,capital='앙카라',market='BIST',
 asof='2026-12-26',asofk='2026년 12월 26일',stkasof='2025~2026 공시',cmc='https://companiesmarketcap.com/turkey/largest-companies-in-turkey-by-market-cap/',
 title='튀르키예 경제는 어떤 가문과 국가가 쥐고 있을까',total_n=48,total_cap=184,
 doc='튀르키예 기업: CompaniesMarketCap 기준 튀르키예 본사 상장사 시가총액 상위 34곳(10억 달러 이상, rank=시가총액 순위)과 비상장 주요 회사. mcapE=억 달러, 2026.12.26 시세.',
 gdoc='튀르키예 기업집단. 정부 지정 명단이 없어 지배 가문(코치·사반즈 등), 국가(국부펀드·재무부), 군 관련 재단, 외국 모회사 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약'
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
