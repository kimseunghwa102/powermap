import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('no','노르웨이','NOR','NORWAY',59.91,10.75,'오슬로','OSL','https://stockanalysis.com/list/largest-companies-in-norway/','노르웨이 경제는 누가 쥐고 있을까',233,None)
MINCAP=0
KO={'EQNR.OL':('에퀴노르',E),'DNB.OL':('DNB 은행',F),'KOG.OL':('콩스베르그 그루펜',S_),'AKRBP.OL':('아커 BP',E),'TEL.OL':('텔레노르',TEL),'GJF.OL':('귀엔시디게 보험',F),'NHY.OL':('노르스크 하이드로',E),'VAR.OL':('바르 에너지',E),
'MOWI.OL':('모위(연어)',C),'ORK.OL':('오르클라',C),'YAR.OL':('야라(비료)',E),'STB.OL':('스토어브란',F),'WAWI.OL':('발레니우스 빌헬름센',T_),'SALM.OL':('살마르(연어)',C),'AKER.OL':('아커',X),'AUTO.OL':('오토스토어',B),
'KMAR.OL':('콩스베르그 마리타임',S_),'VEND.OL':('벤드(구 십스테드)',M_),'WWI.OL':('빌헬름 빌헬름센',T_),'NOD.OL':('노르딕 세미컨덕터',SEMI),'HAUTO.OL':('회그 오토라이너스',T_),'LSG.OL':('레뢰위 시푸드',C),'AUSS.OL':('아우스테볼 시푸드',C),'AKSO.OL':('아커 솔루션스',B),'TOM.OL':('톰라',B)}
UNLISTED=[('no_nbim','Government Pension Fund Global (NBIM)','노르웨이 국부펀드(GPFG)',F,'세계 최대 국부펀드. 세계 상장주식의 약 1.5%를 가짐','state'),('no_statkraft','Statkraft','스타트크래프트',P_,'국가 100% 전력 회사','state'),
('no_trg','TRG (The Resource Group)','TRG(뢰케 지주회사)',X,'셸 인게 뢰케의 지주회사. 아커 ASA 약 68%','aker'),('no_geveran','Geveran Trading','게베란 트레이딩(프레드릭센)',X,'존 프레드릭센의 키프로스 법인. 모위 지분','fredriksen'),
('no_canica','Canica','카니카(하겐 가문)',X,'스테인 에리크 하겐의 투자회사. 오르클라 대주주','hagen'),('no_kverva','Kverva','크베르바(비트쇠 가문)',X,'살마르 대주주','witzoe'),('no_laco','Laco','라코(뫼그스테르 가문)',X,'아우스테볼·레뢰위 지배','mogster'),
('no_tinius','Tinius Trust','티니우스 트러스트',X,'십스테드 가문이 세운 재단. 벤드(십스테드) 최대주주','schibsted')]
GROUPS=[('state','국가(산업부·국부펀드)','노르웨이 정부',E,True,['EQNR.OL','DNB.OL','TEL.OL','NHY.OL','KOG.OL','YAR.OL','no_nbim','no_statkraft']),
('aker','뢰케 가문(아커)','셸 인게 뢰케',X,False,['AKER.OL','AKRBP.OL','AKSO.OL','no_trg']),('fredriksen','프레드릭센 가문','존 프레드릭센',T_,False,['MOWI.OL','no_geveran']),
('hagen','하겐 가문','스테인 에리크 하겐',C,False,['ORK.OL','no_canica']),('witzoe','비트쇠 가문','구스타브 비트쇠',C,False,['SALM.OL','no_kverva']),('mogster','뫼그스테르 가문','헬게 뫼그스테르',C,False,['AUSS.OL','LSG.OL','no_laco']),
('wilhelmsen','빌헬름센 가문','빌헬름 빌헬름센',T_,False,['WWI.OL','WAWI.OL']),('schibsted','십스테드(티니우스 재단)','티니우스 트러스트',M_,False,['VEND.OL','no_tinius']),('gjensidige','귀엔시디게 재단','귀엔시디게 재단',F,False,['GJF.OL'])]
ENT=[('govt','총리·내각','당·국가','노르웨이 총리와 장관. 산업부가 국영기업 지분을 관리'),('royal','노르웨이 왕실','정관계','국왕 하랄 5세(1991~)'),('labour','노동당','당·국가','중도좌파. 2021년부터 집권'),('store','요나스 가르 스퇴레','정관계','총리(2021~). 철물 회사로 부를 모은 집안 출신')]
SRC={'w_eq':('위키백과, 에퀴노르',W+'Equinor'),'w_gpfg':('위키백과, 노르웨이 국부펀드',W+'Government_Pension_Fund_of_Norway'),'w_rokke':('위키백과, 셸 인게 뢰케',W+'Kjell_Inge_R%C3%B8kke'),'w_fred':('위키백과, 존 프레드릭센',W+'John_Fredriksen'),
'w_hagen':('위키백과, 스테인 에리크 하겐',W+'Stein_Erik_Hagen'),'w_salmar':('위키백과, 살마르',W+'SalMar'),'w_aus':('위키백과, 아우스테볼 시푸드',W+'Austevoll_Seafood'),'w_wil':('위키백과, 빌헬름센',W+'Wilh._Wilhelmsen'),'w_sch':('위키백과, 십스테드',W+'Schibsted'),
'w_h5':('위키백과, 하랄 5세',W+'Harald_V'),'w_haakon':('위키백과, 호콘 왕세자',W+'Haakon,_Crown_Prince_of_Norway'),'w_store':('위키백과, 요나스 가르 스퇴레',W+'Jonas_Gahr_St%C3%B8re'),'w_soe':('위키백과, 노르웨이 국영기업',W+'List_of_state-owned_enterprises_of_Norway')}
REL=[('f01','family','fredriksen','존 프레드릭센','fredriksen','캐트린·세실리에 프레드릭센','w_fred','부녀. 쌍둥이 딸이 가문 회사 이사로 활동',None),('f02','family','royal','하랄 5세','royal','호콘 왕세자','w_h5','부자',None),
('m01','marriage','royal','호콘 왕세자','royal','메테마리트 왕세자비','w_haakon','2001년 결혼',None),('m02','marriage','royal','하랄 5세','royal','소냐 왕비','w_h5','1968년 결혼. 평민 출신 왕비',None),
('pt01','party','store','요나스 가르 스퇴레','govt','','w_store','총리(2021~)',None),('pt02','party','store','요나스 가르 스퇴레','labour','','w_store','노동당 대표',None),
('o01','org','state','','govt','','w_soe','산업부가 에퀴노르 약 67%, 텔레노르 약 54%, DNB 약 34%를 보유',None)]
PROF={'aker:셸 인게 뢰케':('아커 최대주주',['아커 ASA 약 68%(TRG 경유)'],'w_rokke'),'fredriksen:존 프레드릭센':('선박왕. 모위·프론트라인 대주주',['모위 약 14%(게베란 경유)'],'w_fred'),'hagen:스테인 에리크 하겐':('오르클라 회장',['오르클라 약 25%(카니카 경유)'],'w_hagen')}
OWN=[('뢰케 가문','aker',None,None,'TRG→아커→아커 BP·아커 솔루션스'),('프레드릭센 가문','fredriksen',None,None,'모위·해운'),('하겐 가문','hagen',None,None,'오르클라'),('비트쇠 가문','witzoe',None,None,'살마르'),('뫼그스테르 가문','mogster',None,None,'아우스테볼·레뢰위')]
HOLD={'h_govt':('노르웨이 정부','public','state')}
STK=[('h_govt','EQNR.OL',67),('h_govt','TEL.OL',54),('h_govt','DNB.OL',34),('h_govt','NHY.OL',34),('h_govt','KOG.OL',50),('h_govt','YAR.OL',36),('no_trg','AKER.OL',68),('AKER.OL','AKRBP.OL',21),('no_geveran','MOWI.OL',14),
('no_canica','ORK.OL',25),('no_kverva','SALM.OL',43),('no_laco','AUSS.OL',55),('AUSS.OL','LSG.OL',53),('no_tinius','VEND.OL',26),('WWI.OL','WAWI.OL',37)]
SITE=site(['state','aker'],'노르웨이엔 정부가 지정한 기업집단 명단이 없어요. 국가(산업부·국부펀드), 지배 가문(뢰케·프레드릭센·하겐 등), 재단 기준으로 묶었어요.',
 '국가가 에퀴노르·텔레노르·DNB 같은 대표 기업의 최대주주예요.','국가·왕실과 재계 가문의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '어부 출신 셸 인게 뢰케가 아커를, 선박왕 존 프레드릭센이 연어 회사 모위를 쥐고 있어요. 프레드릭센은 키프로스 국적이에요.','스퇴레 총리(노동당)와 왕실을 넣었어요.',
 '정부가 에퀴노르 약 67%, 텔레노르 약 54%, 콩스베르그 약 50%, DNB 약 34%를 가져요. 뢰케의 TRG가 아커 약 68%, 아커가 아커 BP 약 21%를 가져요.')
FEAT='<li><b>석유 국가자본:</b> 북해 석유 수입을 쌓은 국부펀드(GPFG)가 세계 최대예요.</li><li><b>연어 재벌:</b> 모위·살마르·레뢰위 같은 양식 회사가 가문 손에 있어요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 스퇴레 총리(노동당)와 국왕 하랄 5세예요.'
