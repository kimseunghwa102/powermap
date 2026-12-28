W='https://en.wikipedia.org/wiki/'
META=dict(cc='au',pre='au',name='호주',iso3='AUS',en='AUSTRALIA',en_short='호주',lat=-35.28,lon=149.13,capital='캔버라',market='ASX',
 asof='2026-12-26',asofk='2026년 12월 26일',stkasof='2025~2026 공시',cmc='https://companiesmarketcap.com/australia/largest-companies-in-australia-by-market-cap/',
 title='호주 증시는 어떤 가문이 쥐고 있을까',total_n=1687,total_cap=2000,
 doc='호주 기업: CompaniesMarketCap 기준 호주 본사 상장사 시가총액 상위 99곳(약 29억 달러 이상, rank=시가총액 순위)과 비상장 주요 회사. mcapE=억 달러, 2026.12.26 시세.',
 gdoc='호주 기업집단. 정부 지정 명단이 없어 지배 가문·창업자·외국 모회사·정부 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약'
KO={'BHP.AX':('BHP',E),'CBA.AX':('커먼웰스은행',F),'WBC.AX':('웨스트팩',F),'ANZ.AX':('ANZ은행',F),'NAB.AX':('내셔널오스트레일리아은행(NAB)',F),'CSL.AX':('CSL',H),'MQG.AX':('맥쿼리 그룹',F),
'WES.AX':('웨스파머스',X),'WDS.AX':('우드사이드 에너지',E),'GMG.AX':('굿맨 그룹',B),'TLS.AX':('텔스트라',TEL),'TEAM':('아틀라시안',I),'TCL.AX':('트랜스어반',T_),'WOW.AX':('울워스',C),
'FMG.AX':('포테스큐',E),'QBE.AX':('QBE 보험',F),'ALL.AX':('애리스토크랫',M_),'SGH.AX':('세븐 그룹 홀딩스',X),'NST.AX':('노던 스타',E),'COL.AX':('콜스',C),'BXB.AX':('브램블스',T_),
'STO.AX':('산토스',E),'CPU.AX':('컴퓨터셰어',F),'PME.AX':('프로메디쿠스',H),'EVN.AX':('에볼루션 마이닝',E),'SUN.AX':('선코프',F),'IAG.AX':('IAG(호주보험그룹)',F),'ORG.AX':('오리진 에너지',P_),
'REA.AX':('REA 그룹',I),'S32.AX':('사우스32',E),'WTC.AX':('와이즈테크 글로벌',I),'SCG.AX':('센터 그룹(웨스트필드)',B),'SOL.AX':('솔 패츠(워싱턴 H. 솔 패티슨)',X),'LYC.AX':('라이너스(희토류)',E),
'GMD.AX':('제네시스 미네랄스',E),'BSL.AX':('블루스코프 스틸',E),'MPL.AX':('메디뱅크',F),'QAN.AX':('콴타스항공',T_),'1208.HK':('MMG(오충광업)',E),'APA.AX':('APA 그룹',E),'ASX.AX':('ASX(호주증권거래소)',F),
'RHC.AX':('램지 헬스케어',H),'CDA.AX':('코단',S_),'TLC.AX':('로터리 코퍼레이션',M_),'VCX.AX':('비시니티 센터스',B),'SHL.AX':('소닉 헬스케어',H),'SGP.AX':('스톡랜드',B),'CAR.AX':('CAR 그룹(카세일즈)',I),
'COH.AX':('코클리어',H),'ORI.AX':('오리카',E),'TNE.AX':('테크놀로지 원',I),'REH.AX':('리스 그룹',B),'NXT.AX':('넥스트DC',I),'CHC.AX':('차터홀 그룹',B),'GPT.AX':('GPT 그룹',B),'PLS.AX':('필바라 미네랄스',E),
'IREN':('IREN(아이리스 에너지)',I),'MIN.AX':('미네랄 리소시스',E),'AFI.AX':('AFIC(호주파운데이션투자)',F),'TPG.AX':('TPG 텔레콤',TEL),'PRU.AX':('퍼시어스 마이닝',E),'ALQ.AX':('ALS 글로벌',B),
'YAL.AX':('얀콜',E),'ALD.AX':('앰폴',E),'JBH.AX':('JB 하이파이',C),'CGF.AX':('챌린저',F),'MGR.AX':('미르박 그룹',B),'GGP.L':('그레이트랜드 리소시스',E),'RMS.AX':('라멜리우스 리소시스',E),
'CMM.AX':('카프리콘 메탈스',E),'ARG.AX':('아르고 인베스트먼츠',F),'WHC.AX':('화이트헤이븐 콜',E),'DXS.AX':('덱서스',B),'CWY.AX':('클린어웨이',B),'ANN.AX':('안셀',H),'AZJ.AX':('오리존',T_),
'SDF.AX':('스테드패스트',F),'AGL.AX':('AGL 에너지',P_),'BEN.AX':('벤디고 애들레이드은행',F),'ALX.AX':('애틀러스 아르테리아',T_),'HUB.AX':('HUB24',F),'L1G.AX':('L1 그룹',F),
'VAU.AX':('볼트 미네랄스',E),'WGX.AX':('웨스트골드',E),'EDV.AX':('엔데버 그룹',C),'TWE.AX':('트레저리 와인',C),'WOR.AX':('월리',B),'DOW.AX':('다우너 EDI',B),'AMP.AX':('AMP',F),
'RRL.AX':('레지스 리소시스',E),'PDI.AX':('프리딕티브 디스커버리',E),'HVN.AX':('하비 노먼',C),'SEK.AX':('시크(Seek)',I),'NHC.AX':('뉴호프',E),'WAF.AX':('웨스트아프리칸 리소시스',E),
'BOQ.AX':('퀸즐랜드은행',F),'TLX.AX':('텔릭스 제약',H),'BRG.AX':('브레빌',C),'APE.AX':('이거스 오토모티브',A)}
UNLISTED=[('au_hancock','Hancock Prospecting','핸콕 프로스펙팅','에너지·화학·소재','지나 라인하트 가문 소유 광산 회사(철광석 로이힐 등)','rinehart'),
('au_visy','Visy','비지','건설·기계','프랫 가문 소유 포장·재활용 회사','pratt'),
('au_linfox','Linfox','린폭스','운송·물류','폭스 가문 소유 물류 회사','fox'),
('au_mineralogy','Mineralogy','미네랄로지','에너지·화학·소재','클라이브 파머 소유 광산 회사','palmer'),
('au_futurefund','Future Fund','퓨처펀드','금융','연방 정부 국부펀드','commonwealth'),
('au_auspost','Australia Post','호주우정','운송·물류','연방 정부 100% 소유','commonwealth')]
GROUPS=[('forrest','포레스트 가문(타타망)','앤드루 포레스트','에너지·화학·소재',False,['FMG.AX']),
('stokes','스톡스 가문(ACE)','케리 스톡스','지주·종합',False,['SGH.AX']),
('atlassian','아틀라시안 공동창업자','마이크 캐넌브룩스·스콧 파쿼','인터넷·IT·게임',False,['TEAM']),
('murdoch','머독 가문(뉴스코프)','라클런 머독','인터넷·IT·게임',True,['REA.AX']),
('millner','밀너 가문(솔 패츠)','밀너 가문','지주·종합',False,['SOL.AX']),
('wisetech','리처드 화이트(와이즈테크 창업자)','리처드 화이트','인터넷·IT·게임',False,['WTC.AX']),
('promedicus','프로메디쿠스 창업자','샘 후퍼트·앤서니 홀','바이오·제약',False,['PME.AX']),
('yankuang','옌쾅에너지(중국 국유)','산둥에너지그룹','에너지·화학·소재',True,['YAL.AX']),
('minmetals','중국오광그룹(중국 국유)','중국오광그룹','에너지·화학·소재',True,['1208.HK']),
('wilson','윌슨 가문(리스)','윌슨 가문','건설·기계',False,['REH.AX']),
('harvey','하비 가문(하비 노먼)','제리 하비·케이티 페이지','소비재·식품',False,['HVN.AX']),
('rinehart','라인하트 가문(핸콕)','지나 라인하트','에너지·화학·소재',False,['au_hancock']),
('pratt','프랫 가문(비지)','앤서니 프랫','건설·기계',False,['au_visy']),
('fox','폭스 가문(린폭스)','린지 폭스','운송·물류',False,['au_linfox']),
('palmer','클라이브 파머','클라이브 파머','에너지·화학·소재',False,['au_mineralogy']),
('commonwealth','연방 정부','호주 연방 정부','금융',True,['au_futurefund','au_auspost'])]
ENT=[('albanese','앨버니지','정관계','앤서니 앨버니지(총리, 2022~, 노동당)'),
('turnbull','턴불 집안','정관계','맬컴 턴불(총리, 2015~2018, 자유당). 부인 루시 턴불은 시드니 시장을 지냄'),
('govt','총리·내각','당·국가','호주 연방 정부(총리와 장관)'),('parliament','연방 의회','당·국가','호주 연방 하원·상원'),
('labor','노동당','당·국가','중도좌파 정당'),('liberal','자유당','당·국가','중도우파 정당'),('uap','통합호주당','당·국가','클라이브 파머가 세운 정당(옛 파머 연합당)')]
SRC={'w_forrest':('위키백과, 앤드루 포레스트',W+'Andrew_Forrest'),'w_stokes':('위키백과, 케리 스톡스',W+'Kerry_Stokes'),'w_rinehart':('위키백과, 지나 라인하트',W+'Gina_Rinehart'),
'w_murdoch':('위키백과, 루퍼트 머독',W+'Rupert_Murdoch'),'w_lachlan':('위키백과, 라클런 머독',W+'Lachlan_Murdoch'),'w_pratt':('위키백과, 앤서니 프랫',W+'Anthony_Pratt_(businessman)'),
'w_fox':('위키백과, 린지 폭스',W+'Lindsay_Fox'),'w_palmer':('위키백과, 클라이브 파머',W+'Clive_Palmer'),'w_turnbull':('위키백과, 맬컴 턴불',W+'Malcolm_Turnbull'),
'w_albanese':('위키백과, 앤서니 앨버니지',W+'Anthony_Albanese'),'w_atlassian':('위키백과, 아틀라시안',W+'Atlassian'),'w_rea':('위키백과, REA 그룹',W+'REA_Group'),
'w_yancoal':('위키백과, 얀콜',W+'Yancoal'),'w_mmg':('위키백과, MMG',W+'MMG_Limited'),'w_harvey':('위키백과, 제리 하비',W+'Gerry_Harvey')}
REL=[('f01','family','rinehart','랭 핸콕','rinehart','지나 라인하트','w_rinehart','부녀. 아버지가 핸콕 프로스펙팅 창업',None),
('f02','family','murdoch','루퍼트 머독','murdoch','라클런 머독','w_lachlan','부자. 2025년 가족 신탁 분쟁 정리 뒤 라클런이 지배권 승계(보도)',None),
('f03','family','murdoch','키스 머독','murdoch','루퍼트 머독','w_murdoch','부자. 키스 머독은 애들레이드 신문사 경영',None),
('f04','family','stokes','케리 스톡스','stokes','라이언 스톡스','w_stokes','부자. 라이언은 세븐 그룹 CEO',None),
('m01','marriage','forrest','앤드루 포레스트','forrest','니콜라 포레스트','w_forrest','1991년 결혼, 2023년 별거 발표','past'),
('f05','family','pratt','리처드 프랫','pratt','앤서니 프랫','w_pratt','부자',None),
('f06','family','fox','린지 폭스','fox','피터 폭스','w_fox','부자',None),
('pr01','partner','atlassian','마이크 캐넌브룩스','atlassian','스콧 파쿼','w_atlassian','2002년 함께 창업',None),
('m02','marriage','harvey','제리 하비','harvey','케이티 페이지','w_harvey','결혼. 케이티 페이지는 하비 노먼 CEO',None),
('pt01','party','palmer','클라이브 파머','parliament','','w_palmer','연방 하원의원(2013~2016)','past'),
('pt02','party','palmer','클라이브 파머','uap','','w_palmer','정당 창당·대표',None),
('pt03','party','turnbull','맬컴 턴불','govt','','w_turnbull','총리(2015~2018)','past'),
('pt04','party','turnbull','맬컴 턴불','liberal','','w_turnbull','자유당 대표(2015~2018)','past'),
('m03','marriage','turnbull','맬컴 턴불','turnbull','루시 턴불','w_turnbull','1980년 결혼. 루시는 시드니 시장(2003~2004)',None),
('pt05','party','albanese','앤서니 앨버니지','govt','','w_albanese','총리(2022~)',None),
('pt06','party','albanese','앤서니 앨버니지','labor','','w_albanese','노동당 대표',None)]
PROF={'forrest:앤드루 포레스트':('포테스큐 회장',['포테스큐 약 37%(타타망 경유)'],'w_forrest'),'rinehart:지나 라인하트':('핸콕 프로스펙팅 회장',['핸콕 프로스펙팅'],'w_rinehart'),
'stokes:케리 스톡스':('세븐 그룹 회장',['세븐 그룹(ACE 경유)'],'w_stokes'),'murdoch:라클런 머독':('뉴스코프 회장',['뉴스코프(가족 신탁 경유)'],'w_lachlan'),
'atlassian:마이크 캐넌브룩스':('아틀라시안 공동창업자·CEO',['아틀라시안 B주'],'w_atlassian'),'palmer:클라이브 파머':('미네랄로지 소유주, 전 하원의원',['미네랄로지'],'w_palmer'),
'pratt:앤서니 프랫':('비지 회장',['비지'],'w_pratt'),'albanese:앤서니 앨버니지':('총리(2022~)',[],'w_albanese')}
OWN=[('지나 라인하트','rinehart',None,None,'비상장 핸콕 프로스펙팅'),('앤드루 포레스트','forrest',None,None,'포테스큐 약 37%'),
('캐넌브룩스·파쿼','atlassian',None,None,'아틀라시안 의결권 주식'),('프랫 가문','pratt',None,None,'비상장 비지'),('케리 스톡스','stokes',None,None,'세븐 그룹'),
('머독 가문','murdoch',None,None,'뉴스코프 → REA 61%'),('클라이브 파머','palmer',None,None,'비상장 미네랄로지'),('린지 폭스','fox',None,None,'비상장 린폭스')]
HOLD={'h_tattarang':('타타망(포레스트 가문)','holdco','forrest'),'h_ace':('오스트레일리안 캐피털 에쿼티(스톡스 가문)','holdco','stokes'),
'h_newscorp':('뉴스코프(미국, 머독 가문)','holdco','murdoch'),'h_yankuang':('옌쾅에너지(중국)','public','yankuang'),'h_minmetals':('중국오광그룹','public','minmetals')}
STK=[('h_tattarang','FMG.AX',37),('h_ace','SGH.AX',60),('h_newscorp','REA.AX',61),('h_yankuang','YAL.AX',62),('h_minmetals','1208.HK',67)]
SITE=dict(example=['forrest','turnbull'],
groupSrcNote='호주엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(포레스트·스톡스·라인하트·프랫 등), 창업자, 외국 모회사(뉴스코프, 중국 국유기업), 정부 기준으로 묶었어요.',
lead='호주 본사 상장사 상위 {n}곳의 가치 {total} 가운데 {share}만 기업집단 {groups}의 몫이에요. 4대 은행과 BHP는 연기금이 나눠 가진 분산 소유이고, 포테스큐(포레스트), 세븐 그룹(스톡스), 아틀라시안 같은 창업자 회사가 눈에 띄어요. 최고 부자 지나 라인하트의 핸콕은 비상장이에요.',
heroCap='혼인과 혈연, 총리·의회 직책으로 이어진 호주 재계 가문과 정치. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
s3p='머독 가문은 애들레이드 신문사에서 시작해 뉴스코프로 REA 그룹을 지배하고, 지나 라인하트는 아버지 랭 핸콕의 광산 회사를 물려받았어요. 하비 노먼은 제리 하비와 부인 케이티 페이지(CEO)가 함께 이끌어요.',
s6t='{n}개 재계 집안이 총리·의회·정당과 이어져요',s6p='광산 재벌 클라이브 파머는 직접 정당을 세워 하원의원을 지냈고, 맬컴 턴불 전 총리는 투자은행가 출신이에요. 막대는 집안마다 이어진 정부 기구 수예요({npol}곳).',
s7p='포레스트 가문의 타타망이 포테스큐 약 37%, 스톡스 가문이 세븐 그룹 약 60%, 뉴스코프가 REA 61%, 중국 국유기업이 얀콜 62%·MMG 67%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>분산 소유:</b> 4대 은행, BHP, CSL, 웨스파머스 같은 대기업은 퇴직연금(슈퍼애뉴에이션) 기금이 지분을 나눠 가져 지배 가문이 없어요.</li><li><b>자원 재벌:</b> 포레스트(포테스큐), 라인하트(핸콕), 파머(미네랄로지)처럼 철광석으로 부를 쌓은 가문이 많아요. 라인하트와 파머의 회사는 비상장이에요.</li><li><b>중국 국유기업:</b> 얀콜(옌쾅에너지)과 MMG(중국오광그룹)는 중국 국유기업이 지배해요.</li><li><b>미디어:</b> 머독 가문은 호주에서 시작해 미국 뉴스코프로 REA 그룹(부동산 포털)을 지배해요.</li>'
POL='공개 자료로 확인한 직책만 빨간 선으로 넣었어요. 앨버니지 총리, 맬컴 턴불 전 총리(부인 루시는 시드니 시장), 직접 정당을 세워 하원의원을 지낸 클라이브 파머예요.'

# ---- 12-26 보강 ----
KO.update({'SFR.AX':('샌드파이어 리소시스','에너지·화학·소재'),'DNL.AX':('다이노 노벨','에너지·화학·소재'),'EMR.AX':('에메랄드 리소시스','에너지·화학·소재')})
HOLD.update({'h_white':('리처드 화이트','person','wisetech'),'h_pmfounders':('프로메디쿠스 공동창업자(후퍼트·홀)','person','promedicus'),
'h_harvey':('제리 하비·케이티 페이지','person','harvey'),'h_wilsonfam':('윌슨 가문','holdco','wilson'),'h_atlassianf':('캐넌브룩스·파쿼(의결권)','person','atlassian')})
STK+=[('h_white','WTC.AX',35),('h_pmfounders','PME.AX',47),('h_harvey','HVN.AX',35),('h_wilsonfam','REH.AX',60)]
