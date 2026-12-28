W='https://en.wikipedia.org/wiki/'
META=dict(cc='ru',pre='ru',name='러시아',iso3='RUS',en='RUSSIA',en_short='러시아',lat=55.75,lon=37.62,capital='모스크바',market='MOEX',
 asof='2026-12-26',asofk='2026년 12월 26일',stkasof='2022~2026 공시·보도',cmc='https://stockanalysis.com/list/largest-companies-in-russia/',srcname='StockAnalysis·CompaniesMarketCap',
 title='러시아 경제는 국가와 어떤 재벌이 쥐고 있을까',total_n=181,total_cap=426,
 doc='러시아 기업: CompaniesMarketCap 상위 14곳에 StockAnalysis의 러시아 상장사(시가총액 약 1억 달러 이상) 62곳을 더한 76곳과 비상장 국영·민간 주요 회사. 두 출처의 시가총액 기준이 달라 대략값이에요. mcapE=억 달러, 2026.12.26 시세. 얀덱스·T-뱅크·X5는 두 출처에 없어 빠졌어요.',
 gdoc='러시아 기업집단. 정부 지정 명단이 없어 국가와 지배 재벌(공개 보도 기준) 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약'
KO={'SBER.ME':('스베르방크',F),'LKOH.ME':('루코일',E),'ROSN.ME':('로스네프트',E),'NVTK.ME':('노바텍',E),'GAZP.ME':('가스프롬',E),'GMKN.ME':('노릴스크 니켈',E),'TATN.ME':('타트네프트',E),
'PLZL.ME':('폴류스',E),'PHOR.ME':('포스아그로',E),'SNGS.ME':('수르구트네프테가스',E),'CHMF.ME':('세베르스탈',E),'NLMK.ME':('노보리페츠크 제철(NLMK)',E),'MTSS.ME':('MTS',TEL),'MGNT.ME':('마그니트',C)}
UNLISTED=[('ru_rostec','Rostec','로스테크','조선·방산·항공','국영 방산·첨단기술 지주회사','state'),('ru_rosatom','Rosatom','로사톰','전력·전선','국영 원자력 회사','state'),
('ru_rzd','Russian Railways','러시아철도(RZD)','운송·물류','국가 100% 소유','state'),('ru_gpb','Gazprombank','가스프롬방크','금융','가스프롬 계열 은행','state'),
('ru_veb','VEB.RF','대외경제은행(VEB.RF)','금융','국영 개발은행','state'),('ru_rng','Rosneftegaz','로스네프테가스','지주·종합','국가 소유 지주회사. 로스네프트·가스프롬 지분 보유','state'),
('ru_interros','Interros','인테로스','지주·종합','블라디미르 포타닌 지주회사','potanin'),('ru_sibur','Sibur','시부르','에너지·화학·소재','석유화학 회사. 미헬손·팀첸코 등이 주주(보도)','mikhelson'),
('ru_alfa','Alfa Group','알파 그룹','금융','프리드만·아벤 등이 세운 금융·투자 그룹','alfa')]
GROUPS=[('state','국가(연방 정부)','러시아 연방 정부','에너지·화학·소재',True,['SBER.ME','ROSN.ME','GAZP.ME','ru_rostec','ru_rosatom','ru_rzd','ru_gpb','ru_veb','ru_rng']),
('tatarstan','타타르스탄 공화국','타타르스탄 정부','에너지·화학·소재',True,['TATN.ME']),
('mikhelson','미헬손(노바텍)','레오니트 미헬손','에너지·화학·소재',False,['NVTK.ME','ru_sibur']),
('potanin','포타닌(인테로스)','블라디미르 포타닌','에너지·화학·소재',False,['GMKN.ME','ru_interros']),
('alekperov','알렉페로프(루코일)','바기트 알렉페로프','에너지·화학·소재',False,['LKOH.ME']),
('kerimov','케리모프 가문(폴류스)','케리모프 가문','에너지·화학·소재',False,['PLZL.ME']),
('guryev','구리예프 가문(포스아그로)','구리예프 가문','에너지·화학·소재',False,['PHOR.ME']),
('mordashov','모르다쇼프(세베르스탈)','알렉세이 모르다쇼프','에너지·화학·소재',False,['CHMF.ME']),
('lisin','리신(NLMK)','블라디미르 리신','에너지·화학·소재',False,['NLMK.ME']),
('yevtushenkov','옙투셴코프(AFK 시스테마)','블라디미르 옙투셴코프','통신',False,['MTSS.ME']),
('timchenko','팀첸코(볼가 그룹)','겐나디 팀첸코','에너지·화학·소재',False,[]),
('alfa','알파 그룹','미하일 프리드만 등','금융',False,['ru_alfa'])]
ENT=[('putin','푸틴','정관계','블라디미르 푸틴(대통령 2000~2008·2012~, 총리 2008~2012)'),
('govt','대통령·정부','당·국가','러시아 연방 대통령실과 정부(총리·장관)'),('fedcouncil','연방평의회(상원)','당·국가','러시아 연방 상원'),
('duma','국가두마','당·국가','러시아 연방 하원'),('ur','통합러시아당','당·국가','집권 여당')]
SRC={'w_putin':('위키백과, 블라디미르 푸틴',W+'Vladimir_Putin'),'w_sechin':('위키백과, 이고르 세친',W+'Igor_Sechin'),'w_gref':('위키백과, 게르만 그레프',W+'Herman_Gref'),
'w_miller':('위키백과, 알렉세이 밀레르',W+'Alexei_Miller'),'w_chemezov':('위키백과, 세르게이 체메조프',W+'Sergey_Chemezov'),'w_potanin':('위키백과, 블라디미르 포타닌',W+'Vladimir_Potanin'),
'w_kerimov':('위키백과, 술레이만 케리모프',W+'Suleyman_Kerimov'),'w_timchenko':('위키백과, 겐나디 팀첸코',W+'Gennady_Timchenko'),'w_mikhelson':('위키백과, 레오니트 미헬손',W+'Leonid_Mikhelson'),
'w_novatek':('위키백과, 노바텍',W+'Novatek'),'w_nornickel':('위키백과, 노릴스크 니켈',W+'Norilsk_Nickel'),'w_alekperov':('위키백과, 바기트 알렉페로프',W+'Vagit_Alekperov'),
'w_mordashov':('위키백과, 알렉세이 모르다쇼프',W+'Alexei_Mordashov'),'w_rosneft':('위키백과, 로스네프트',W+'Rosneft'),'w_sber':('위키백과, 스베르방크',W+'Sberbank_of_Russia'),
'w_tatneft':('위키백과, 타트네프트',W+'Tatneft'),'w_fridman':('위키백과, 미하일 프리드만',W+'Mikhail_Fridman')}
REL=[('pt01','party','putin','블라디미르 푸틴','govt','','w_putin','대통령(2000~2008, 2012~), 총리(2008~2012)',None),
('pt02','party','state','이고르 세친','govt','','w_sechin','부총리(2008~2012). 2012년부터 로스네프트 CEO','past'),
('pt03','party','state','게르만 그레프','govt','','w_gref','경제개발무역부 장관(2000~2007). 2007년부터 스베르방크 CEO','past'),
('o01','org','state','알렉세이 밀레르','putin','','w_miller','2001년부터 가스프롬 CEO. 1990년대 상트페테르부르크 시청에서 푸틴과 함께 근무',None),
('o02','org','state','세르게이 체메조프','putin','','w_chemezov','로스테크 CEO. 1980년대 동독 드레스덴에서 푸틴과 함께 근무(보도)',None),
('pt04','party','potanin','블라디미르 포타닌','govt','','w_potanin','제1부총리(1996~1997)','past'),
('pt05','party','kerimov','술레이만 케리모프','fedcouncil','','w_kerimov','연방평의회 의원(다게스탄 대표, 2008~)',None),
('pt06','party','kerimov','술레이만 케리모프','duma','','w_kerimov','국가두마 의원(1999~2007)','past'),
('o03','org','timchenko','겐나디 팀첸코','putin','','w_timchenko','2014년 미국 재무부가 푸틴 측근으로 지목해 제재',None),
('pr01','partner','timchenko','겐나디 팀첸코','mikhelson','레오니트 미헬손','w_novatek','노바텍·시부르 공동 대주주',None),
('pt07','party','alekperov','바기트 알렉페로프','govt','','w_alekperov','소련 석유가스산업부 제1차관(1990~1991). 2022년 루코일 대표 사임','past')]
PROF={'putin:블라디미르 푸틴':('러시아 대통령',[],'w_putin'),'state:이고르 세친':('로스네프트 CEO, 전 부총리',[],'w_sechin'),'state:게르만 그레프':('스베르방크 CEO, 전 경제장관',[],'w_gref'),
'potanin:블라디미르 포타닌':('인테로스 회장, 노릴스크 니켈 CEO',['노릴스크 니켈 약 37%(인테로스 경유)'],'w_potanin'),'mikhelson:레오니트 미헬손':('노바텍 회장',['노바텍 약 25%'],'w_mikhelson'),
'timchenko:겐나디 팀첸코':('볼가 그룹 소유주',['노바텍 약 23%'],'w_timchenko'),'mordashov:알렉세이 모르다쇼프':('세베르스탈 회장',['세베르스탈 약 77%'],'w_mordashov'),
'kerimov:술레이만 케리모프':('연방평의회 의원',['폴류스(가문 재단, 보도)'],'w_kerimov')}
OWN=[('블라디미르 포타닌','potanin',None,None,'노릴스크 니켈'),('레오니트 미헬손','mikhelson',None,None,'노바텍·시부르'),('알렉세이 모르다쇼프','mordashov',None,None,'세베르스탈'),
('블라디미르 리신','lisin',None,None,'NLMK'),('겐나디 팀첸코','timchenko',['NVTK.ME'],None,'노바텍 약 23%'),('바기트 알렉페로프','alekperov',None,None,'루코일'),
('케리모프 가문','kerimov',None,None,'폴류스'),('블라디미르 옙투셴코프','yevtushenkov',None,None,'AFK 시스테마 → MTS')]
HOLD={'h_nwf':('재무부·국부펀드','public','state'),'h_rng':('로스네프테가스(국가)','public','state'),'h_bp':('BP(영국, 2022년 철수 발표)','holdco',None),'h_qia':('카타르투자청(QIA)','public',None),
'h_tat':('타타르스탄 정부(스뱌즈인베스트네프테힘)','public','tatarstan'),'h_mikh':('레오니트 미헬손','holdco','mikhelson'),'h_volga':('볼가 그룹(팀첸코)','holdco','timchenko'),
'h_total':('토탈에너지(프랑스)','holdco',None),'h_interros':('인테로스(포타닌)','holdco','potanin'),'h_rusal':('루살(데리파스카 측)','holdco',None),'h_mord':('모르다쇼프','holdco','mordashov'),
'h_fletcher':('플레처 그룹(리신)','holdco','lisin'),'h_afk':('AFK 시스테마(옙투셴코프)','holdco','yevtushenkov')}
STK=[('h_nwf','SBER.ME',50),('h_rng','ROSN.ME',40),('h_bp','ROSN.ME',20),('h_qia','ROSN.ME',18),('h_rng','GAZP.ME',50),('h_tat','TATN.ME',36),('h_mikh','NVTK.ME',25),('h_volga','NVTK.ME',23),
('h_total','NVTK.ME',19),('h_interros','GMKN.ME',37),('h_rusal','GMKN.ME',27),('h_mord','CHMF.ME',77),('h_fletcher','NLMK.ME',79),('h_afk','MTSS.ME',42)]
SITE=dict(example=['potanin','putin'],
groupSrcNote='러시아엔 정부가 지정한 기업집단 명단이 없어요. 국가와 지배 재벌(공개 보도 기준) 기준으로 묶었어요. 많은 인물이 미국·EU 제재 대상이라 지분이 바뀌었을 수 있어요.',
lead='러시아 상장사 상위 {n}곳의 가치 {total} 가운데 {share}가 기업집단 {groups}의 몫이에요. 국가가 스베르방크·가스프롬·로스네프트의 최대주주이고, 포타닌(노릴스크 니켈), 미헬손(노바텍), 모르다쇼프(세베르스탈), 리신(NLMK) 같은 재벌이 나머지를 쥐어요. 방산·원자력·철도는 비상장 국영기업이에요.',
heroCap='대통령·정부 직책과 측근 관계로 이어진 러시아 국가 기업과 재벌. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
s3p='로스네프트의 이고르 세친은 부총리, 스베르방크의 게르만 그레프는 경제장관을 지냈고, 포타닌은 1990년대 제1부총리였어요. 미헬손과 팀첸코는 노바텍·시부르를 함께 가져요.',
s6t='{n}개 재계 집안이 대통령·정부·의회와 이어져요',s6p='가스프롬의 알렉세이 밀레르와 로스테크의 세르게이 체메조프는 푸틴과 함께 일한 경력이 있고, 술레이만 케리모프는 연방평의회 의원이에요. 막대는 집안마다 이어진 정부 기구 수예요({npol}곳).',
s7p='국가가 스베르방크 50%·가스프롬 약 50%·로스네프트 40%(로스네프테가스)를 갖고, 인테로스가 노릴스크 니켈 약 37%, 모르다쇼프가 세베르스탈 약 77%, 리신이 NLMK 약 79%를 가져요. 제재 이후 바뀐 곳이 있어 대략값이에요.')
FEAT='<li><b>국가 자본:</b> 스베르방크·가스프롬·로스네프트는 국가가 최대주주이고, 방산(로스테크)·원자력(로사톰)·철도는 비상장 국영기업이에요.</li><li><b>재벌(올리가르히):</b> 1990년대 민영화로 큰 포타닌·모르다쇼프·리신·미헬손 같은 재벌이 금속·비료·가스를 지배해요.</li><li><b>제재:</b> 2022년 이후 미국·EU·영국이 많은 회사와 인물을 제재했고, BP·토탈 같은 외국 주주는 철수를 발표했어요. 지분은 마지막으로 공개된 값이에요.</li><li><b>빠진 회사:</b> 모스크바거래소 자료를 열 수 없어 VTB·얀덱스·X5·알로사 같은 상장사는 아직 없어요.</li>'
POL='공개 자료로 확인한 직책만 빨간 선으로 넣었어요. 푸틴 대통령, 국영기업 CEO가 된 전직 고위 관료(세친·그레프), 푸틴과 함께 일했던 밀레르·체메조프, 1990년대 제1부총리였던 포타닌, 연방평의회 의원 케리모프, 미국 재무부가 측근으로 지목한 팀첸코예요.'

MINCAP=0
KO.update({'SIBN.ME':('가스프롬네프트',E),'VSMO.ME':('VSMPO-아비스마(티타늄)',E),'AKRN.ME':('아크론(비료)',E),'PIKK.ME':('PIK 그룹',B),'ALRS.ME':('알로사(다이아몬드)',E),
'MAGN.ME':('마그니토고르스크 제철(MMK)',E),'HYDR.ME':('루스하이드로',P_),'0486.HK':('루살(알루미늄)',E),'IRKT.ME':('야코블레프(이르쿠트)',S_),'UNAC.ME':('통합항공기제작사(UAC)',S_),
'IRAO.ME':('인테르 RAO',P_),'VTBR.ME':('VTB 은행',F),'RTKM.ME':('로스텔레콤',TEL),'TRNFP.ME':('트란스네프트',E),'RASP.ME':('라스파드스카야(석탄)',E),'MOEX.ME':('모스크바 거래소',F),
'BANE.ME':('바시네프트',E),'SMLT.ME':('사몰룟 그룹',B),'CBOM.ME':('모스크바 신용은행',F),'NKNC.ME':('니즈네캄스크네프테힘',E),'AFKS.ME':('AFK 시스테마',X),'SGZH.ME':('세게자 그룹(목재)',E),
'KZOS.ME':('카잔오르그신테즈',E),'MGTS.ME':('MGTS(모스크바 전화)',TEL),'FEES.ME':('로세티(연방송전망)',P_),'GCHE.ME':('체르키조보(육가공)',C),'NMTP.ME':('노보로시스크 상업항',T_),
'APTK.ME':('약국 체인 36.6',C),'UPRO.ME':('우니프로(발전)',P_),'FLOT.ME':('소브콤플로트(해운)',T_),'YAKG.ME':('야쿠츠크 연료에너지',E),'FESH.ME':('FESCO(극동해운)',T_),
'MSNG.ME':('모스에네르고',P_),'LSNG.ME':('로세티 렌에네르고',P_),'AVAN.ME':('아방가르드 은행',F),'KAZT.ME':('쿠이비셰프아조트',E),'IRGZ.ME':('이르쿠츠크에네르고',P_),'LENT.ME':('렌타(유통)',C),
'AFLT.ME':('아에로플로트',T_),'OGKB.ME':('OGK-2(발전)',P_),'KMAZ.ME':('카마즈',A),'TRMK.ME':('TMK(강관)',E),'RGSS.ME':('로스고스스트라흐(보험)',F),'POSI.ME':('포지티브 테크놀로지스',I),
'LSRG.ME':('LSR 그룹',B),'MTLR.ME':('메첼',E),'AQUA.ME':('이나르크티카(양식)',C),'MSRS.ME':('로세티 모스크바 지역',P_),'SELG.ME':('셀리그다르(금광)',E),'UKUZ.ME':('남쿠즈바스 석탄',E),
'MVID.ME':('M.비디오',C),'BSPB.ME':('상트페테르부르크 은행',F),'TGKA.ME':('TGK-1(발전)',P_),'BELU.ME':('노바베브 그룹',C),'SFIN.ME':('SFI 투자',F),'UTAR.ME':('유테이르 항공',T_),
'RENI.ME':('르네상스 보험',F),'RNFT.ME':('루스네프트',E),'MSTT.ME':('모스토트레스트(교량 건설)',B),'SPBE.ME':('SPB 거래소',F),'ABRD.ME':('아브라우-듀르소(와인)',C),'RKKE.ME':('RSC 에네르기야(우주)',S_)})
def _addg(gid,ts):
    for i,g in enumerate(GROUPS):
        if g[0]==gid: GROUPS[i]=g[:5]+(g[5]+ts,)
_addg('state',['SIBN.ME','ALRS.ME','HYDR.ME','IRKT.ME','UNAC.ME','IRAO.ME','VTBR.ME','RTKM.ME','TRNFP.ME','FEES.ME','AFLT.ME','FLOT.ME','KMAZ.ME','RKKE.ME','BANE.ME',
 'MSNG.ME','OGKB.ME','TGKA.ME','FESH.ME','NMTP.ME','UPRO.ME','LSNG.ME','MSRS.ME','VSMO.ME'])
_addg('yevtushenkov',['AFKS.ME','SGZH.ME','MGTS.ME'])
_addg('tatarstan',['NKNC.ME','KZOS.ME'])
_addg('mordashov',['LENT.ME'])
GROUPS+=[('deripaska','데리파스카(En+·루살)','올레크 데리파스카','에너지·화학·소재',False,['0486.HK']),('rashnikov','라시니코프(MMK)','빅토르 라시니코프','에너지·화학·소재',False,['MAGN.ME']),
('kantor','칸토르(아크론)','뱌체슬라프 칸토르','에너지·화학·소재',False,['AKRN.ME']),('evraz','에브라즈 주주(아브라모비치·아브라모프 등)','로만 아브라모비치 등','에너지·화학·소재',False,['RASP.ME']),
('gordeev','고르데예프(PIK)','세르게이 고르데예프','건설·기계',False,['PIKK.ME']),('babaev','바바예프 가문(체르키조보)','바바예프 가문','소비재·식품',False,['GCHE.ME']),
('gutseriev','구체리예프 가문(사프마르)','미하일 구체리예프','에너지·화학·소재',False,['RNFT.ME','MVID.ME']),('zyuzin','쥬진(메첼)','이고르 쥬진','에너지·화학·소재',False,['MTLR.ME','UKUZ.ME']),
('pumpyansky','품퍈스키(TMK)','드미트리 품퍈스키','에너지·화학·소재',False,['TRMK.ME']),('avdeev','압데예프(모스크바 신용은행)','로만 압데예프','금융',False,['CBOM.ME']),
('rotenberg','로텐베르크 가문','아르카디 로텐베르크','건설·기계',False,['MSTT.ME'])]
HOLD.update({'h_gazprom':('가스프롬','holdco','state'),'h_gpeh':('가스프롬 에네르고홀딩','holdco','state'),'h_rostec':('로스텍','public','state'),'h_rosim':('연방국유재산청','public','state'),
'h_rosseti':('로세티','public','state'),'h_yakutia':('사하(야쿠티야) 공화국','public','state'),'h_cbr':('러시아 중앙은행','public','state'),'h_roscosmos':('로스코스모스','public','state'),
'h_enplus':('En+ 그룹(데리파스카)','holdco','deripaska'),'h_rashnikov':('빅토르 라시니코프','holdco','rashnikov'),'h_kantor':('뱌체슬라프 칸토르','holdco','kantor'),'h_zyuzin':('쥬진 가문','holdco','zyuzin')})
STK+=[('h_gazprom','SIBN.ME',96),('ROSN.ME','BANE.ME',57),('h_rosim','ALRS.ME',33),('h_yakutia','ALRS.ME',33),('h_rosim','HYDR.ME',62),('h_rostec','KMAZ.ME',47),('h_rosim','VTBR.ME',61),
('h_rosim','AFLT.ME',73),('h_rosim','FLOT.ME',82),('h_rosseti','FEES.ME',80),('h_rosim','RTKM.ME',38),('h_cbr','MOEX.ME',12),('SBER.ME','MOEX.ME',10),('h_roscosmos','RKKE.ME',38),
('h_gpeh','MSNG.ME',54),('h_gpeh','OGKB.ME',80),('h_gpeh','TGKA.ME',52),('UNAC.ME','IRKT.ME',93),('h_rostec','UNAC.ME',92),('AFKS.ME','MTSS.ME',42),('AFKS.ME','SGZH.ME',62),('MTSS.ME','MGTS.ME',95),
('h_enplus','0486.HK',57),('h_rashnikov','MAGN.ME',80),('h_kantor','AKRN.ME',93),('h_zyuzin','MTLR.ME',49)]
SRC.update({'w_shamalov':('위키백과, 키릴 샤말로프',W+'Kirill_Shamalov'),'w_rotenberg':('위키백과, 아르카디 로텐베르크',W+'Arkady_Rotenberg'),'w_deripaska':('위키백과, 올레크 데리파스카',W+'Oleg_Deripaska'),
'w_kovalchuk':('위키백과, 유리 코발추크',W+'Yury_Kovalchuk'),'w_mostotrest':('위키백과, 모스토트레스트',W+'Mostotrest'),'w_chemezov':('위키백과, 세르게이 체메조프',W+'Sergey_Chemezov'),'w_kostin':('위키백과, 안드레이 코스틴',W+'Andrey_Kostin')})
ENT+=[('shamalov','샤말로프 가문','정관계','니콜라이 샤말로프(로시야 은행 주주)와 아들 키릴(전 시부르 주주)'),('kovalchuk','코발추크 가문','정관계','유리 코발추크(로시야 은행 최대주주)')]
REL+=[('m10','marriage','shamalov','키릴 샤말로프','putin','카테리나 티호노바','w_shamalov','2013년 결혼, 2018년 이혼 보도. 크렘린은 티호노바와 대통령의 관계를 확인하지 않음','uncertain'),
('pr10','partner','rotenberg','아르카디 로텐베르크','putin','블라디미르 푸틴','w_rotenberg','어린 시절 유도를 함께 한 친구로 알려짐(보도)',None),
('pr11','partner','kovalchuk','유리 코발추크','putin','블라디미르 푸틴','w_kovalchuk','1990년대 별장 협동조합(오제로) 공동 설립(보도)',None),
('o10','org','rotenberg','아르카디 로텐베르크','rotenberg','','w_mostotrest','모스토트레스트 대주주였음(보도)','past')]
PROF.update({'state:세르게이 체메조프':('로스텍 CEO',[],'w_chemezov'),'state:안드레이 코스틴':('VTB 은행 회장',[],'w_kostin'),'deripaska:올레크 데리파스카':('En+·루살 창업자',['En+ 그룹(약 35%, 보도)'],'w_deripaska'),
'rotenberg:아르카디 로텐베르크':('기업인',[],'w_rotenberg'),'kovalchuk:유리 코발추크':('로시야 은행 최대주주',[],'w_kovalchuk')})
OWN+=[('올레크 데리파스카','deripaska',None,None,'En+ → 루살'),('빅토르 라시니코프','rashnikov',None,None,'MMK 약 80%'),('뱌체슬라프 칸토르','kantor',None,None,'아크론 약 93%')]
