W='https://en.wikipedia.org/wiki/'
META=dict(cc='br',pre='br',name='브라질',iso3='BRA',en='BRAZIL',en_short='브라질',lat=-15.79,lon=-47.88,capital='브라질리아',market='B3',defmk='B3',
 asof='2026-12-26',asofk='2026년 12월 26일',stkasof='2025~2026 공시',cmc='https://stockanalysis.com/list/largest-companies-in-brazil/',srcname='StockAnalysis',
 title='브라질 증시는 어떤 가문과 국가가 쥐고 있을까',total_n=368,total_cap=973,
 doc='브라질 기업: StockAnalysis 기준 브라질 본사 상장사 시가총액 상위 100곳에 미국 상장 브라질 기업(JBS·XP 등)을 더한 105곳(전체 가치의 약 95%, rank=시가총액 순위)과 비상장 주요 회사. 미국에만 상장한 회사는 미국 상장으로 표시. mcapE=억 달러, 2026.12.26 시세.',
 gdoc='브라질 기업집단. 정부 지정 명단이 없어 지배 가문·연방·주 정부·외국 모회사 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약'
KO={'PBR':('페트로브라스',E),'ITUB':('이타우 우니방코',F),'NU.US':('누뱅크(Nu 홀딩스)',F),'JBS.US':('JBS',C),'VALE':('발리',E),'ABEV':('암베브',C),'BPAC3.SA':('BTG 팍투알',F),
'BSBR':('산탄데르 브라질',F),'WEGE3.SA':('WEG',P_),'BBD':('브라데스쿠',F),'ITSA3.SA':('이타우사',X),'AXIA3.SA':('악시아 에네르지아(옛 엘레트로브라스)',P_),'VIV':('텔레포니카 브라질(비보)',TEL),
'KLBN11.SA':('클라빈',E),'SBS':('사베스프(상파울루 수도)',P_),'EMBJ':('엠브라에르',S_),'BBAS3.SA':('방쿠 두 브라질',F),'RDOR3.SA':('헤지 도르',H),'B3SA3.SA':('B3(브라질증권거래소)',F),
'BBSE3.SA':('BB 세구리다지',F),'SUZ':('수자누',E),'TIMB':('TIM 브라질',TEL),'CPFE3.SA':('CPFL 에네르지아',P_),'GGB':('제르다우',E),'XP.US':('XP',F),'ELPC':('코펠(파라나 전력)',P_),
'PRIO3.SA':('프리우',E),'EQTL3.SA':('에콰토리알',P_),'TAEE11.SA':('타에자',P_),'EGIE3.SA':('엔지 브라질',P_),'UGP':('울트라파르',E),'RENT3.SA':('로칼리자',T_),'CIG':('세미그(미나스제라이스 전력)',P_),
'ENGI3.SA':('에네르지자',P_),'RAIL3.SA':('후무',T_),'RADL3.SA':('하이아드로가실',C),'CMIN3.SA':('CSN 미네라상',E),'PSSA3.SA':('포르투 세구루',F),'MBRF3.SA':('MBRF(마르프리그·BRF)',C),
'TOTS3.SA':('토트브스',I),'CGAS5.SA':('콤가스',E),'MULT3.SA':('물치플란',B),'ASAI3.SA':('아사이 아타카지스타',C),'PAGS.US':('파그세구루',F),'CSAN3.SA':('코잔',X),'INTR.US':('인테르',F),
'SAPR4.SA':('사네파르(파라나 수도)',P_),'STNE.US':('스톤',F),'ODPV3.SA':('오돈토프레브',H),'LREN3.SA':('로자스 헤네르',C),'AGBK.US':('아지방크',F),'MGLU3.SA':('마가지니 루이자',C),
'CLSC4.SA':('셀레스크(산타카타리나 전력)',P_),'IMC.US':('IMC 희토류',E),'AFYA.US':('아피아(의학교육)',H)}
UNLISTED=[('br_globo','Grupo Globo','그루푸 글로부','엔터·미디어','마리뉴 가문 소유 방송·신문 그룹','marinho'),
('br_votorantim','Votorantim','보토란칭','지주·종합','에르미리우 지 모라이스 가문 소유. 시멘트·금속·에너지','votorantim'),
('br_safra','Banco Safra','방쿠 사프라','금융','사프라 가문 소유 은행','safra'),
('br_cbmm','CBMM','CBMM(니오브)','에너지·화학·소재','모레이라 살레스 가문 지배. 세계 니오브 생산의 대부분','moreirasalles'),
('br_novonor','Novonor (Odebrecht)','노보노르(옛 오데브레시트)','건설·기계','오데브레시트 가문 지배. 2014년부터 세차 작전(라바 자투) 부패 수사 대상','odebrecht'),
('br_record','Record TV','헤지 헤코르','엔터·미디어','에지르 마세두 소유 방송사(보도)','macedo'),
('br_bndes','BNDES','브라질 국가개발은행(BNDES)','금융','연방 정부 100% 소유 개발은행. 자회사 BNDESPar가 상장사 지분 보유','uniao'),
('br_caixa','Caixa Econômica Federal','카이샤 이코노미카 페데랄','금융','연방 정부 100% 소유 은행','uniao')]
GROUPS=[('uniao','연방 정부','브라질 연방 정부','에너지·화학·소재',True,['PBR','BBAS3.SA','BBSE3.SA','AXIA3.SA','br_bndes','br_caixa']),
('states','주 정부','상파울루·미나스제라이스·파라나·산타카타리나주','전력·전선',True,['SBS','CIG','ELPC','SAPR4.SA','CLSC4.SA']),
('itausa','세투발·빌렐라 가문(이타우사)','세투발·빌렐라 가문','금융',False,['ITSA3.SA','ITUB']),
('3g','3G 캐피털(레만·텔레스·시쿠피라)','조르즈 파울루 레만','소비재·식품',False,['ABEV']),
('batista','바치스타 가문(J&F)','조에즐레이·웨즐레이 바치스타','소비재·식품',False,['JBS.US']),
('santander','산탄데르(스페인)','방코 산탄데르','금융',True,['BSBR']),
('telefonica','텔레포니카(스페인)','텔레포니카','통신',True,['VIV']),
('tim','TIM(이탈리아)','텔레콤 이탈리아','통신',True,['TIMB']),
('engie','엔지(프랑스)','엔지','전력·전선',True,['EGIE3.SA']),
('stategrid','국가전망(중국 국유)','국가전망공사','전력·전선',True,['CPFE3.SA']),
('btg','BTG 팍투알 파트너(에스테베스)','안드레 에스테베스','금융',False,['BPAC3.SA']),
('weg','WEG 창업 가문','보이트·다시우바·베르닝하우스 가문','전력·전선',False,['WEGE3.SA']),
('bradesco','브라데스쿠 재단','브라데스쿠 재단(시다지 지 데우스)','금융',False,['BBD','ODPV3.SA']),
('cosan','후벤스 오메투(코잔)','후벤스 오메투','지주·종합',False,['CSAN3.SA','RAIL3.SA','CGAS5.SA']),
('feffer','페페르 가문(수자누)','페페르 가문','에너지·화학·소재',False,['SUZ']),
('klabin','클라빈 가문','클라빈 이르망스','에너지·화학·소재',False,['KLBN11.SA']),
('gerdau','제르다우 가문','제르다우 요한페터 가문','에너지·화학·소재',False,['GGB']),
('steinbruch','스테인브루크 가문(CSN)','벤자민 스테인브루크','에너지·화학·소재',False,['CMIN3.SA']),
('moll','몰 가문(헤지 도르)','조르즈 몰','바이오·제약',False,['RDOR3.SA']),
('garfinkel','가르핑켈 가문(포르투 세구루)','자이미 가르핑켈','금융',False,['PSSA3.SA']),
('trajano','트라자누 가문(마가지니 루이자)','루이자 트라자누','소비재·식품',False,['MGLU3.SA']),
('menin','메닌 가문(인테르)','후벤스 메닌','금융',False,['INTR.US']),
('frias','프리아스 가문(UOL·폴랴)','루이스 프리아스','금융',False,['PAGS.US']),
('velez','다비드 벨레스(누뱅크 창업자)','다비드 벨레스','금융',False,['NU.US']),
('mattar','로칼리자 창업자','살링 마타르 등','운송·물류',False,['RENT3.SA']),
('botelho','보텔류 가문(에네르지자)','보텔류 가문','전력·전선',False,['ENGI3.SA']),
('marinho','마리뉴 가문(글로부)','마리뉴 형제','엔터·미디어',False,['br_globo']),
('votorantim','에르미리우 지 모라이스 가문','에르미리우 지 모라이스 가문','지주·종합',False,['br_votorantim']),
('safra','사프라 가문','사프라 가문','금융',False,['br_safra']),
('moreirasalles','모레이라 살레스 가문','페드루 모레이라 살레스','금융',False,['br_cbmm']),
('odebrecht','오데브레시트 가문','오데브레시트 가문','건설·기계',False,['br_novonor']),
('macedo','에지르 마세두','에지르 마세두','엔터·미디어',False,['br_record'])]
ENT=[('lula','룰라','정관계','루이스 이나시우 룰라 다시우바(대통령, 2003~2010·2023~, 노동자당)'),
('bolsonaro','보우소나루 집안','정관계','자이르 보우소나루(대통령, 2019~2022, 자유당). 2025년 쿠데타 모의로 대법원 유죄 판결'),
('temer','테메르','정관계','미셰우 테메르(대통령, 2016~2018)'),
('meirelles','메이렐리스','정관계','엔히키 메이렐리스(중앙은행 총재 2003~2010, 재무장관 2016~2018)'),
('govt','대통령·내각','당·국가','브라질 연방 정부(대통령과 장관)'),('senate','상원','당·국가','브라질 연방 상원'),
('pt','노동자당(PT)','당·국가','중도좌파 정당. 룰라가 창당'),('pl','자유당(PL)','당·국가','우파 정당. 보우소나루 소속'),
('iurd','하나님의 왕국 보편교회','종교계','1977년 에지르 마세두가 세운 교회 조직')]
SRC={'w_petro':('위키백과, 페트로브라스',W+'Petrobras'),'w_itausa':('위키백과, 이타우사',W+'Ita%C3%BAsa'),'w_olavo':('위키백과, 올라부 세투발',W+'Olavo_Setubal'),
'w_wms':('위키백과, 바우테르 모레이라 살레스',W+'Walther_Moreira_Salles'),'w_lemann':('위키백과, 조르즈 파울루 레만',W+'Jorge_Paulo_Lemann'),'w_jbs':('위키백과, JBS',W+'JBS_S.A.'),
'w_joesley':('위키백과, 조에즐레이 바치스타',W+'Joesley_Batista'),'w_meirelles':('위키백과, 엔히키 메이렐리스',W+'Henrique_Meirelles'),'w_guedes':('위키백과, 파울루 게지스',W+'Paulo_Guedes'),
'w_mattar':('위키백과, 살링 마타르',W+'Salim_Mattar'),'w_lula':('위키백과, 룰라',W+'Luiz_In%C3%A1cio_Lula_da_Silva'),'w_bolsonaro':('위키백과, 자이르 보우소나루',W+'Jair_Bolsonaro'),
'w_globo':('위키백과, 그루푸 글로부',W+'Grupo_Globo'),'w_odebrecht':('위키백과, 오데브레시트',W+'Novonor'),'w_record':('위키백과, 헤지 헤코르',W+'RecordTV'),
'w_ermirio':('위키백과, 주제 에르미리우 지 모라이스',W+'Jos%C3%A9_Erm%C3%ADrio_de_Moraes'),'w_ambev':('위키백과, 암베브',W+'Ambev'),'w_cpfl':('위키백과, CPFL 에네르지아',W+'CPFL_Energia')}
REL=[('pt01','party','lula','룰라','govt','','w_lula','대통령(2003~2010, 2023~)',None),('pt02','party','lula','룰라','pt','','w_lula','노동자당 창당',None),
('pt03','party','bolsonaro','자이르 보우소나루','govt','','w_bolsonaro','대통령(2019~2022)','past'),('pt04','party','bolsonaro','자이르 보우소나루','pl','','w_bolsonaro','자유당 소속',None),
('pt05','party','btg','파울루 게지스','govt','','w_guedes','경제장관(2019~2022). 1983년 방쿠 팍투알 공동 창업','past'),
('pt06','party','mattar','살링 마타르','govt','','w_mattar','민영화 특별장관(2019~2020). 로칼리자 공동 창업자','past'),
('pt07','party','itausa','올라부 세투발','govt','','w_olavo','외무장관(1985~1986), 상파울루 시장(1975~1979)','past'),
('pt08','party','moreirasalles','바우테르 모레이라 살레스','govt','','w_wms','재무장관(1961~1962), 주미 대사. 우니방코 창업자','past'),
('pt09','party','votorantim','주제 에르미리우 지 모라이스','senate','','w_ermirio','상원의원, 농업장관(1963)','past'),
('pt10','party','meirelles','엔히키 메이렐리스','govt','','w_meirelles','재무장관(2016~2018), 중앙은행 총재(2003~2010)','past'),
('o01','org','meirelles','엔히키 메이렐리스','batista','','w_meirelles','J&F 지주회사 이사회 의장(2012~2016)','past'),
('o02','org','batista','조에즐레이 바치스타','temer','미셰우 테메르','w_joesley','2017년 테메르 대통령과의 대화를 녹음해 검찰에 제출(사법 거래, 보도)','past'),
('f01','family','batista','조에즐레이 바치스타','batista','웨즐레이 바치스타','w_jbs','형제',None),
('pr01','partner','3g','조르즈 파울루 레만','3g','마르셀 텔레스','w_lemann','3G 캐피털 공동 창업(카를루스 시쿠피라와 함께)',None),
('f02','family','moreirasalles','바우테르 모레이라 살레스','moreirasalles','페드루 모레이라 살레스','w_wms','부자. 페드루는 이타우 우니방코 이사회 공동 의장',None),
('o03','org','moreirasalles','페드루 모레이라 살레스','itausa','','w_itausa','2008년 이타우와 우니방코 합병, 두 가문이 공동 지배',None),
('f03','family','marinho','호베르투 마리뉴','marinho','주앙 호베르투 마리뉴','w_globo','부자. 세 아들이 글로부를 공동 경영',None),
('o04','org','iurd','에지르 마세두','macedo','','w_record','교회 창립자 에지르 마세두가 1989년 헤지 헤코르를 인수(보도)',None)]
PROF={'lula:룰라':('브라질 대통령(2023~)',[],'w_lula'),'batista:조에즐레이 바치스타':('J&F 공동 소유주',['JBS(J&F 경유)'],'w_joesley'),
'3g:조르즈 파울루 레만':('3G 캐피털 공동 창업자',['AB 인베브 → 암베브(3G 주주 경유)'],'w_lemann'),'btg:파울루 게지스':('전 경제장관, 방쿠 팍투알 공동 창업자',[],'w_guedes'),
'moreirasalles:페드루 모레이라 살레스':('이타우 우니방코 이사회 공동 의장',['이타우 우니방코(IUPAR 경유)','CBMM'],'w_wms'),'meirelles:엔히키 메이렐리스':('전 재무장관',[],'w_meirelles'),
'bolsonaro:자이르 보우소나루':('전 대통령(2019~2022)',[],'w_bolsonaro'),'macedo:에지르 마세두':('하나님의 왕국 보편교회 창립자, 헤지 헤코르 소유주(보도)',['헤지 헤코르'],'w_record')}
OWN=[('세투발·빌렐라 가문','itausa',None,None,'이타우사 → 이타우 우니방코'),('모레이라 살레스 가문','moreirasalles',None,None,'이타우 우니방코 공동 지배, CBMM'),
('레만·텔레스·시쿠피라','3g',None,None,'AB 인베브 → 암베브'),('바치스타 가문','batista',None,None,'J&F → JBS'),('사프라 가문','safra',None,None,'비상장 방쿠 사프라'),
('에르미리우 지 모라이스 가문','votorantim',None,None,'비상장 보토란칭'),('마리뉴 가문','marinho',None,None,'비상장 글로부'),('후벤스 오메투','cosan',None,None,'코잔 → 후무·콤가스'),
('안드레 에스테베스','btg',None,None,'BTG 팍투알 파트너'),('다비드 벨레스','velez',None,None,'누뱅크 의결권 주식')]
HOLD={'h_uniao':('연방 정부(우니앙)','public','uniao'),'h_bb':('방쿠 두 브라질','public','uniao'),'h_abi':('AB 인베브(벨기에, 3G 주주들이 핵심 주주)','holdco','3g'),
'h_jf':('J&F 인베스치멘투스(바치스타 가문)','holdco','batista'),'h_san':('방코 산탄데르(스페인)','holdco','santander'),'h_tef':('텔레포니카(스페인)','holdco','telefonica'),
'h_tim':('텔레콤 이탈리아','holdco','tim'),'h_engie':('엔지(프랑스)','holdco','engie'),'h_sgcc':('국가전망공사(중국)','public','stategrid'),'h_wegpar':('WEG 파르치시파상이스(창업 가문)','holdco','weg'),
'h_suzhold':('수자누 홀딩(페페르 가문)','holdco','feffer'),'h_csn':('CSN(스테인브루크 가문)','holdco','steinbruch')}
STK=[('h_uniao','PBR',37),('h_uniao','BBAS3.SA',50),('BBAS3.SA','BBSE3.SA',67),('h_uniao','AXIA3.SA',40),('ITSA3.SA','ITUB',37),('h_abi','ABEV',62),('h_jf','JBS.US',48),
('h_san','BSBR',89),('h_tef','VIV',74),('h_tim','TIMB',67),('h_engie','EGIE3.SA',69),('h_sgcc','CPFE3.SA',84),('h_wegpar','WEGE3.SA',51),('h_suzhold','SUZ',47),('h_csn','CMIN3.SA',79),('CSAN3.SA','RAIL3.SA',30)]
SITE=dict(example=['itausa','lula'],
groupSrcNote='브라질엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(이타우사·바치스타·3G·사프라 등), 연방·주 정부, 외국 모회사(산탄데르·텔레포니카·국가전망 등) 기준으로 묶었어요.',
lead='브라질 본사 상장사 상위 {n}곳의 가치 {total} 가운데 {share}가 기업집단 {groups}의 몫이에요. 연방 정부가 페트로브라스·방쿠 두 브라질을 지배하고, 이타우(세투발·모레이라 살레스), 암베브(3G), JBS(바치스타) 같은 가문 재벌과 외국 모회사가 나머지를 나눠 가져요.',
heroCap='혈연과 대통령·장관 직책으로 이어진 브라질 재계 가문과 정치. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
s3p='이타우와 우니방코는 2008년 합병해 세투발·빌렐라 가문과 모레이라 살레스 가문이 함께 지배해요. JBS의 바치스타 형제는 2017년 테메르 대통령과의 대화를 녹음해 검찰에 넘겼어요.',
s6t='{n}개 재계 집안이 대통령·내각과 이어져요',s6p='보우소나루 정부의 경제장관 파울루 게지스는 BTG 팍투알 공동 창업자, 민영화 장관 살링 마타르는 로칼리자 창업자예요. 이타우의 올라부 세투발은 외무장관, 우니방코의 바우테르 모레이라 살레스는 재무장관을 지냈어요. 막대는 집안마다 이어진 정부 기구 수예요({npol}곳).',
s7p='연방 정부가 페트로브라스 약 37%(의결권 약 50%)·방쿠 두 브라질 50%, AB 인베브가 암베브 62%, J&F가 JBS 약 48%, 중국 국가전망이 CPFL 84%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>국가 지분:</b> 연방 정부가 페트로브라스·방쿠 두 브라질·BNDES·카이샤를 지배하고, 주 정부가 전력·수도 회사를 가져요. 엘레트로브라스(지금 악시아)는 2022년 민영화됐지만 정부가 지분 약 40%를 남겼어요(의결권 10% 상한).</li><li><b>가문 재벌:</b> 이타우사, 바치스타(J&F), 사프라, 보토란칭, 글로부처럼 가문 지주회사가 많고, 사프라·보토란칭·글로부는 비상장이에요.</li><li><b>3G 캐피털:</b> 레만·텔레스·시쿠피라는 AB 인베브(암베브), 캐나다의 레스토랑 브랜즈, 미국 크래프트하인즈까지 지배권을 넓혔어요.</li><li><b>외국 모회사:</b> 산탄데르, 텔레포니카, TIM, 엔지, 중국 국가전망이 자회사를 상장시켜 지배해요.</li>'
POL='공개 자료로 확인한 직책만 빨간 선으로 넣었어요. 룰라·보우소나루·테메르 대통령, BTG 공동 창업자 파울루 게지스와 로칼리자 창업자 살링 마타르(보우소나루 정부 장관), J&F 이사회 의장 출신 엔히키 메이렐리스(재무장관), 올라부 세투발(외무장관), 바우테르 모레이라 살레스(재무장관)예요.'
REL_NOTE='하나님의 왕국 보편교회를 세운 에지르 마세두가 방송사 헤지 헤코르를 소유하고 있어(보도) 조직 관계로 넣었어요. 개인의 신앙은 추정하지 않아요.'

# ---- 12-26 확대: StockAnalysis 상위 100곳 ----
MINCAP=0
R='건설·기계'
KO.update({'CXSE3.SA':('카이샤 세구리다지',F),'ENEV3.SA':('에네바',E),'SAUD3.SA':('브라드사우지',F),'VBBR3.SA':('비브라 에네르지아',E),'MOTV3.SA':('모치바(옛 CCR)',T_),
'CEGR3.SA':('나투르지 CEG(리우 가스)',E),'CSMG3.SA':('코파사(미나스 수도)',P_),'ISAE4.SA':('ISA 에네르지아 브라질',P_),'MRSA3B.SA':('MRS 로지스치카(철도)',T_),'HYPE3.SA':('이페라(제약)',H),
'PASS3.SA':('콤파스 가스·에너지',E),'GOAU4.SA':('메탈루르지카 제르다우',X),'ALOS3.SA':('알로스(쇼핑몰)',R),'ASAI3.SA':('아사이(센다스)',C),'REDE3.SA':('헤지 에네르지아',P_),
'AURE3.SA':('아우렌 에네르지아',P_),'SMFT3.SA':('스마트핏',C),'FLRY3.SA':('플뢰리(진단)',H),'CEEB3.SA':('코엘바(바이아 전력)',P_),'ALUP3.SA':('알루파르',P_),
'BNBR3.SA':('방쿠 두 노르데스치',F),'EQPA3.SA':('에콰토리알 파라',P_),'ORVR3.SA':('오리존(폐기물)',B),'GMAT3.SA':('그루푸 마테우스',C),'CYRE3.SA':('시렐라',R),
'SLCE3.SA':('SLC 아그리콜라',C),'CURY3.SA':('쿠리 건설',R),'GGPS3.SA':('GPS(시설관리)',B),'EKTR4.SA':('엘렉트루',P_),'CBAV3.SA':('CBA(브라질 알루미늄)',E),
'BTLG11.SA':('BTG 물류 리츠',R),'IGTI11.SA':('이과테미(쇼핑몰)',R),'JHSF3.SA':('JHSF',R),'ABCB4.SA':('방쿠 ABC 브라질',F),'ALPA4.SA':('아우파르가타스(아바이아나스)',C),
'BRSR6.SA':('반히술(히우그란지두술 은행)',F),'CASN3.SA':('카산(산타카타리나 수도)',P_),'BRAP3.SA':('브라데스파르',X),'TTEN3.SA':('트레스 텐투스(곡물)',C),'ENMT4.SA':('에네르지자 마투그로수',P_),
'BMEB4.SA':('방쿠 메르칸칠',F),'NATU3.SA':('나투라',C),'FRAS3.SA':('프라슬리 모빌리티',A),'USIM5.SA':('우지미나스',E),'SMTO3.SA':('상마르치뉴(설탕·에탄올)',C),
'SHUL4.SA':('슐츠',A),'INTB3.SA':('인텔브라스',I),'MDIA3.SA':('M. 지아스 브랑쿠(식품)',C),'EQMA3B.SA':('에콰토리알 마라냥',P_),'BRAV3.SA':('브라바 에네르지아',E),'DIRR3.SA':('지레시오나우(건설)',R)})
def _addg(g,ts):
    for i,x in enumerate(GROUPS):
        if x[0]==g: GROUPS[i]=x[:5]+(x[5]+ts,)
_addg('uniao',['CXSE3.SA','BNBR3.SA'])
_addg('states',['CSMG3.SA','BRSR6.SA','CASN3.SA'])
_addg('bradesco',['SAUD3.SA','BRAP3.SA'])
_addg('cosan',['PASS3.SA'])
_addg('gerdau',['GOAU4.SA'])
_addg('botelho',['REDE3.SA','ENMT4.SA'])
_addg('votorantim',['AURE3.SA','CBAV3.SA'])
_addg('itausa',['ALPA4.SA'])
_addg('btg',['BTLG11.SA'])
GROUPS+=[('iberdrola','이베르드롤라(스페인, 네오에네르지아)','이베르드롤라','전력·전선',True,['CEEB3.SA','EKTR4.SA']),
('isa','ISA(콜롬비아)','인테르코넥시온 엘렉트리카','전력·전선',True,['ISAE4.SA']),
('naturgy','나투르지(스페인)','나투르지','에너지·화학·소재',True,['CEGR3.SA']),
('ternium','테르니움(테친트, 아르헨티나 로카 가문)','테르니움','에너지·화학·소재',True,['USIM5.SA']),
('equatorial','에콰토리알 계열','에콰토리알','전력·전선',False,['EQPA3.SA','EQMA3B.SA']),
('queiroz','케이로스 가문(이페라)','주앙 아우베스 지 케이로스 필류','바이오·제약',False,['HYPE3.SA']),
('mateus','이우송 마테우스','이우송 마테우스','소비재·식품',False,['GMAT3.SA']),
('horn','엘리 오른(시렐라)','엘리 오른','건설·기계',False,['CYRE3.SA']),
('logemann','로게만 가문(SLC)','로게만 가문','소비재·식품',False,['SLCE3.SA']),
('jereissati','제레이사치 가문(이과테미)','제레이사치 가문','건설·기계',False,['IGTI11.SA']),
('natura','나투라 창업자(세아브라·레아우·파수스)','루이스 세아브라','소비재·식품',False,['NATU3.SA']),
('randon','한동 가문(프라슬리)','한동 가문','자동차',False,['FRAS3.SA']),
('saomartinho','오메투 가문(상마르치뉴)','주앙 길례르미 오메투 가문','소비재·식품',False,['SMTO3.SA']),
('diasbranco','지아스 브랑쿠 가문','지아스 브랑쿠 가문','소비재·식품',False,['MDIA3.SA'])]
STK+=[('GOAU4.SA','GGB',32)]
SRC.update({'w_votorantim':('위키백과, 보토란칭 그룹',W+'Votorantim_Group'),'w_natura':('위키백과, 나투라',W+'Natura_%26Co'),'w_usiminas':('위키백과, 우지미나스',W+'Usiminas'),
'w_cyrela':('위키백과, 시렐라',W+'Cyrela_Brazil_Realty'),'w_hypera':('위키백과, 이페라',W+'Hypera_Pharma')})
