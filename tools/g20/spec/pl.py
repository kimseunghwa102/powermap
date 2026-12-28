import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('pl','폴란드','POL','POLAND',52.23,21.01,'바르샤바','WSE','https://stockanalysis.com/list/largest-companies-in-poland/','폴란드 경제는 누가 쥐고 있을까',673,None)
MINCAP=0
KO={'PKN.WA':('오를렌',E),'PKO.WA':('PKO 은행',F),'EBP.WA':('에르스테 폴스카(구 산탄데르)',F),'MBK.WA':('엠뱅크',F),'PEO.WA':('페카오 은행',F),'LPP.WA':('LPP(의류)',C),'ING.WA':('ING 실롱스키',F),'PZU.WA':('PZU 보험',F),
'KGH.WA':('KGHM(구리)',E),'PGE.WA':('PGE 전력',P_),'DNP.WA':('디노 폴스카',C),'CDR.WA':('CD 프로젝트',I),'BNP.WA':('BNP 파리바 폴스카',F),'MIL.WA':('밀레니엄 은행',F),'OPL.WA':('오랑주 폴스카',TEL),'BDX.WA':('부디멕스',B),
'ENG.WA':('에네르가',P_),'ALR.WA':('알리오르 은행',F),'BHW.WA':('한들로비 은행(씨티)',F),'TPE.WA':('타우론',P_),'CAR.WA':('인터카스',A),'XTB.WA':('XTB',F),'ENA.WA':('에네아',P_),'CPS.WA':('치프로비 폴사트',M_),'ACP.WA':('아세코',I),'GPW.WA':('바르샤바 증권거래소',F)}
UNLISTED=[('pl_pfr','Polish Development Fund (PFR)','폴란드 개발기금(PFR)',F,'국가 개발기금','state'),('pl_kulczyk','Kulczyk Investments','쿨치크 인베스트먼츠',X,'쿨치크 가문 투자회사','kulczyk'),('pl_synthos','Synthos','신토스',E,'미하우 솔로보프의 화학 회사','solowow'),
('pl_tvp','Telewizja Polska','폴란드 공영방송 TVP',M_,'국가 소유 방송','state')]
GROUPS=[('state','국가(국고부)','폴란드 정부',E,True,['PKN.WA','PKO.WA','PZU.WA','KGH.WA','PGE.WA','PEO.WA','ENG.WA','ALR.WA','TPE.WA','ENA.WA','GPW.WA','pl_pfr','pl_tvp']),
('solorz','솔로시 가문(폴사트)','지그문트 솔로시',M_,False,['CPS.WA']),('lpp','LPP 창업자','마레크 피에호츠키',C,False,['LPP.WA']),('biernacki','비에르나츠키(디노)','토마시 비에르나츠키',C,False,['DNP.WA']),
('cdp','CD 프로젝트 창업자','마르친 이빈스키',I,False,['CDR.WA']),('kulczyk','쿨치크 가문','도미니카·세바스티안 쿨치크',X,False,['pl_kulczyk']),('solowow','솔로보프','미하우 솔로보프',E,False,['pl_synthos']),
('commerzbank','코메르츠방크(독일)','코메르츠방크',F,False,['MBK.WA']),('ing','ING(네덜란드)','ING',F,False,['ING.WA']),('erste','에르스테(오스트리아)','에르스테',F,False,['EBP.WA']),('ferrovial','페로비알(스페인)','페로비알',B,False,['BDX.WA']),('orange','오랑주(프랑스)','오랑주',TEL,False,['OPL.WA'])]
ENT=[('govt','총리·내각','당·국가','폴란드 총리와 장관. 국고부가 국영기업 지분 관리'),('president','대통령','당·국가','국가원수'),('ko','시민연합(KO)','당·국가','중도. 2023년부터 집권 연정'),('pis','법과정의당(PiS)','당·국가','보수. 2015~2023 집권'),
('tusk','도날드 투스크','정관계','총리(2007~2014, 2023~)'),('nawrocki','카롤 나브로츠키','정관계','대통령(2025~). 법과정의당 지지'),('kaczynski','야로스와프 카친스키','정관계','법과정의당 대표'),('lech','故 레흐 카친스키','정관계','대통령(2005~2010)')]
SRC={'w_orlen':('위키백과, 오를렌',W+'Orlen'),'w_soe':('위키백과, 폴란드 국고부',W+'Ministry_of_State_Assets'),'w_solorz':('위키백과, 지그문트 솔로시',W+'Zygmunt_Solorz'),'w_kul':('위키백과, 얀 쿨치크',W+'Jan_Kulczyk'),'w_lpp':('위키백과, LPP',W+'LPP_(company)'),
'w_dino':('위키백과, 디노 폴스카',W+'Dino_Polska'),'w_cdp':('위키백과, CD 프로젝트',W+'CD_Projekt'),'w_tusk':('위키백과, 도날드 투스크',W+'Donald_Tusk'),'w_naw':('위키백과, 카롤 나브로츠키',W+'Karol_Nawrocki'),'w_kacz':('위키백과, 야로스와프 카친스키',W+'Jaros%C5%82aw_Kaczy%C5%84ski'),
'w_sol':('위키백과, 미하우 솔로보프',W+'Micha%C5%82_So%C5%82owow'),'w_obajtek':('위키백과, 다니엘 오바이텍',W+'Daniel_Obajtek')}
REL=[('f01','family','kulczyk','故 얀 쿨치크','kulczyk','도미니카 쿨치크','w_kul','부녀',None),('f02','family','kulczyk','故 얀 쿨치크','kulczyk','세바스티안 쿨치크','w_kul','부자',None),('f03','family','solorz','지그문트 솔로시','solorz','토비아시·표트르·알렉산드라 솔로시','w_solorz','부자녀. 2024년 지배권을 두고 자녀들과 분쟁',None),
('f04','family','lech','故 레흐 카친스키','kaczynski','야로스와프 카친스키','w_kacz','쌍둥이 형제. 레흐는 대통령 재임 중 2010년 스몰렌스크 비행기 사고로 숨짐',None),
('pt01','party','tusk','도날드 투스크','govt','','w_tusk','총리(2023.12~)',None),('pt02','party','tusk','도날드 투스크','ko','','w_tusk','시민연합 대표',None),('pt03','party','nawrocki','카롤 나브로츠키','president','','w_naw','대통령(2025.8~)',None),('pt04','party','kaczynski','야로스와프 카친스키','pis','','w_kacz','법과정의당 대표',None),
('o01','org','state','','govt','','w_soe','국고부가 오를렌 약 49.9%, PKO 약 29%, PZU 약 34%, KGHM 약 32%, PGE 약 60%를 보유',None),('o02','org','state','','pis','','w_obajtek','법과정의당 정부 시기 다니엘 오바이텍 오를렌 CEO가 언론사 인수(폴스카 프레스) 등을 이끌어 정치 개입 논란',None)]
PROF={'solorz:지그문트 솔로시':('폴사트 창업자',['치프로비 폴사트 약 57%(재단 경유)'],'w_solorz'),'biernacki:토마시 비에르나츠키':('디노 창업자',['디노 폴스카 약 51%'],'w_dino')}
OWN=[('솔로시 가문','solorz',None,None,'폴사트'),('쿨치크 가문','kulczyk',None,None,'쿨치크 인베스트먼츠'),('비에르나츠키','biernacki',None,None,'디노 폴스카'),('LPP 창업자','lpp',None,None,'LPP')]
HOLD={'h_govt':('폴란드 정부','public','state'),'h_cmz':('코메르츠방크','holdco','commerzbank'),'h_ing':('ING 그룹','holdco','ing'),'h_erste':('에르스테 그룹','holdco','erste'),'h_fer':('페로비알','holdco','ferrovial'),'h_or':('오랑주','holdco','orange'),'h_bier':('토마시 비에르나츠키','person','biernacki'),'h_sol':('솔로시 재단','foundation','solorz')}
STK=[('h_govt','PKN.WA',49.9),('h_govt','PKO.WA',29),('h_govt','PZU.WA',34),('h_govt','KGH.WA',32),('h_govt','PGE.WA',60),('h_govt','ENA.WA',52),('h_govt','TPE.WA',30),('PKN.WA','ENG.WA',90),('PZU.WA','ALR.WA',32),('PZU.WA','PEO.WA',20),('pl_pfr','PEO.WA',13),
('h_cmz','MBK.WA',69),('h_ing','ING.WA',75),('h_erste','EBP.WA',49),('h_fer','BDX.WA',50),('h_or','OPL.WA',51),('h_bier','DNP.WA',51),('h_sol','CPS.WA',57)]
SITE=site(['state','solorz'],'폴란드엔 정부가 지정한 기업집단 명단이 없어요. 국가(국고부), 창업 가문(솔로시·쿨치크·비에르나츠키), 외국 은행·기업 모회사 기준으로 묶었어요.',
 '국가가 오를렌·PKO·PZU·KGHM·PGE 같은 최대 기업을 쥐고 있어요.','정당·정부와 기업의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '방송·통신 재벌 솔로시는 2024년 자녀들과 지배권 분쟁을 벌였어요. 얀 쿨치크의 재산은 딸과 아들이 이어받았어요.','투스크 총리(시민연합), 나브로츠키 대통령, 카친스키 법과정의당 대표를 넣었어요.',
 '정부가 오를렌 약 49.9%, PGE 약 60%, PZU 약 34%, PKO 약 29%를 가져요. 은행 다수는 독일·네덜란드·오스트리아 은행이 대주주예요.')
FEAT='<li><b>국영기업 정치:</b> 정권이 바뀔 때마다 오를렌·PZU 같은 국영기업 경영진이 바뀌어요.</li><li><b>외국 은행:</b> 상위 은행 여럿의 대주주가 외국 은행이에요.</li>'
POL='공개 자료로 확인한 직책과 공식 보도된 논란만 넣었어요. 투스크 총리, 나브로츠키 대통령, 카친스키 대표예요.'
