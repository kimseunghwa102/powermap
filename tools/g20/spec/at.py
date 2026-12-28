import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('at','오스트리아','AUT','AUSTRIA',48.21,16.37,'빈','VIE','https://stockanalysis.com/list/largest-companies-in-austria/','오스트리아 경제는 누가 쥐고 있을까',70,None)
MINCAP=0
KO={'EBS.VI':('에르스테 은행',F),'VER.VI':('페어분트',P_),'OMV.VI':('OMV',E),'RBI.VI':('라이파이젠 은행',F),'STR.VI':('슈트라바크',B),'BG.VI':('BAWAG',F),'VIG.VI':('비엔나 보험',F),'ANDR.VI':('안드리츠',B),'UQA.VI':('UNIQA 보험',F),
'TKA.VI':('텔레콤 오스트리아',TEL),'VOE.VI':('푀스트알피네',E),'EVN.VI':('EVN',P_),'FLU.VI':('빈 공항',T_),'ATS.VI':('AT&S',SEMI),'DOC.VI':('두앤코',C),'POST.VI':('오스트리아 우정',T_),'WIE.VI':('비너베르거',B),'BMAG.VI':('바자즈 모빌리티(구 피에러, KTM)',A),'AGR.VI':('아그라나',C)}
UNLISTED=[('at_oebag','ÖBAG','ÖBAG(국가 지주회사)',X,'정부 지분을 관리하는 국가 지주회사','state'),('at_redbull','Red Bull GmbH','레드불',C,'마크 마테시츠 49%, 태국 유위티야 가문 51%','redbull'),
('at_porsche','Porsche Holding Salzburg','포르쉐 홀딩 잘츠부르크',A,'포르쉐·피에히 가문에서 출발한 유럽 최대 자동차 유통사. 폭스바겐 소속','porsche'),('at_swarovski','Swarovski','스와로브스키',C,'스와로브스키 가문 소유','swarovski'),
('at_signa','Signa Holding','시그나 홀딩',B,'르네 벤코의 부동산 그룹. 2023년 파산','benko'),('at_rasperia','Rasperia Trading','라스페리아(데리파스카)',X,'슈트라바크 지분. 러시아 제재로 동결','deripaska')]
GROUPS=[('state','국가(ÖBAG·주정부)','오스트리아 정부',E,True,['OMV.VI','VER.VI','POST.VI','at_oebag','EVN.VI','FLU.VI']),('raiffeisen','라이파이젠 계열','지역 라이파이젠 은행',F,False,['RBI.VI','UQA.VI']),
('haselsteiner','하젤슈타이너 가문','한스 페터 하젤슈타이너',B,False,['STR.VI']),('leitner','라이트너(안드리츠)','볼프강 라이트너',B,False,['ANDR.VI']),('redbull','마테시츠·유위티야 가문(레드불)','마크 마테시츠',C,False,['at_redbull']),
('porsche','포르쉐·피에히 가문','포르쉐·피에히 가문',A,False,['at_porsche']),('swarovski','스와로브스키 가문','스와로브스키 가문',C,False,['at_swarovski']),('benko','르네 벤코(시그나)','르네 벤코',B,False,['at_signa']),
('americamovil','아메리카 모빌(멕시코)','카를로스 슬림',TEL,False,['TKA.VI']),('erste','에르스테 재단','에르스테 재단',F,False,['EBS.VI']),('bajaj','바자즈(인도)','바자즈 가문',A,False,['BMAG.VI'])]
ENT=[('govt','총리·내각','당·국가','오스트리아 총리와 장관'),('president','대통령','당·국가','연방 대통령'),('ovp','국민당(ÖVP)','당·국가','중도우파'),('stocker','크리스티안 슈토커','정관계','총리(2025~)'),
('vdb','알렉산더 판데어벨렌','정관계','대통령(2017~)'),('kurz','제바스티안 쿠르츠','정관계','전 총리(2017~2019, 2020~2021)'),('adnoc','ADNOC(UAE 국영 석유)','재계','OMV 약 25% 보유'),('yoovidhya','유위티야 가문(태국)','재계','레드불 51%. 태국 TCP 그룹'),('deripaska','올레크 데리파스카','재계','러시아 재벌. 라스페리아 경유 슈트라바크 지분')]
SRC={'w_omv':('위키백과, OMV',W+'OMV'),'w_oebag':('위키백과, ÖBAG',W+'%C3%96sterreichische_Beteiligungs_AG'),'w_rb':('위키백과, 레드불',W+'Red_Bull_GmbH'),'w_mm':('위키백과, 마크 마테시츠',W+'Mark_Mateschitz'),'w_dm':('위키백과, 디트리히 마테시츠',W+'Dietrich_Mateschitz'),
'w_ph':('위키백과, 포르쉐 홀딩',W+'Porsche_Holding'),'w_benko':('위키백과, 르네 벤코',W+'Ren%C3%A9_Benko'),'w_kurz':('위키백과, 제바스티안 쿠르츠',W+'Sebastian_Kurz'),'w_stocker':('위키백과, 크리스티안 슈토커',W+'Christian_Stocker'),
'w_vdb':('위키백과, 알렉산더 판데어벨렌',W+'Alexander_Van_der_Bellen'),'w_tka':('위키백과, A1 텔레콤 오스트리아',W+'A1_Telekom_Austria_Group'),'w_str':('위키백과, 슈트라바크',W+'Strabag')}
REL=[('f01','family','redbull','故 디트리히 마테시츠','redbull','마크 마테시츠','w_dm','부자. 아버지가 레드불 공동 창업(1984)',None),('o01','org','redbull','','yoovidhya','','w_rb','태국 유위티야 가문과 공동 소유(51%)',None),
('pt01','party','stocker','크리스티안 슈토커','govt','','w_stocker','총리(2025.3~)',None),('pt02','party','stocker','크리스티안 슈토커','ovp','','w_stocker','국민당 대표',None),('pt03','party','vdb','알렉산더 판데어벨렌','president','','w_vdb','대통령(2017~)',None),
('pt04','party','kurz','제바스티안 쿠르츠','ovp','','w_kurz','전 국민당 대표·총리. 퇴임 뒤 피터 틸 쪽 회사에서 일함',None),('o02','org','state','','adnoc','','w_omv','ÖBAG 약 31.5%와 ADNOC 약 24.9%가 주주 협약으로 OMV를 함께 지배',None),
('o03','org','haselsteiner','','deripaska','','w_str','하젤슈타이너 가문·라이파이젠·UNIQA와 데리파스카의 라스페리아가 슈트라바크 주주(라스페리아 지분은 제재로 동결)',None)]
PROF={'redbull:마크 마테시츠':('레드불 49% 상속',['레드불 49%'],'w_mm'),'benko:르네 벤코':('시그나 창업자. 2023년 그룹 파산',[],'w_benko'),'haselsteiner:한스 페터 하젤슈타이너':('슈트라바크 대주주',['슈트라바크(가문 재단 경유)'],'w_str')}
OWN=[('마테시츠 가문','redbull',None,None,'레드불 49%'),('포르쉐·피에히 가문','porsche',None,None,'포르쉐 홀딩(폭스바겐 경유)'),('스와로브스키 가문','swarovski',None,None,'스와로브스키'),('하젤슈타이너 가문','haselsteiner',None,None,'슈트라바크')]
HOLD={'h_adnoc':('ADNOC(UAE)','holdco',None),'h_amx':('아메리카 모빌','holdco','americamovil'),'h_vienna':('빈시·니더외스터라이히주','public','state')}
STK=[('at_oebag','OMV.VI',31.5),('h_adnoc','OMV.VI',24.9),('at_oebag','VER.VI',51),('at_oebag','POST.VI',52.8),('at_oebag','TKA.VI',28),('h_amx','TKA.VI',60),('h_vienna','FLU.VI',40),('at_rasperia','STR.VI',24)]
SITE=site(['state','redbull'],'오스트리아엔 정부가 지정한 기업집단 명단이 없어요. 국가(ÖBAG·주정부), 라이파이젠 계열, 지배 가문(마테시츠·포르쉐·스와로브스키 등) 기준으로 묶었어요.',
 '국가 지주회사 ÖBAG가 OMV·페어분트·우정 같은 대형사를 쥐고 있어요.','총리·대통령과 재계의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '레드불은 마테시츠 가문과 태국 유위티야 가문이 함께 가져요. 르네 벤코의 시그나는 2023년 파산했어요.','슈토커 총리(국민당), 판데어벨렌 대통령, 쿠르츠 전 총리를 넣었어요.',
 'ÖBAG가 OMV 약 31.5%와 페어분트 약 51%, UAE ADNOC가 OMV 약 24.9%, 멕시코 아메리카 모빌이 텔레콤 오스트리아 약 60%를 가져요.')
FEAT='<li><b>국가 지주회사:</b> ÖBAG가 국가 지분을 관리해요.</li><li><b>라이파이젠:</b> 농민 협동조합 은행이 은행·보험·건설에 걸쳐 있어요.</li>'
POL='공개 자료로 확인한 직책만 넣었어요. 슈토커 총리, 판데어벨렌 대통령, 쿠르츠 전 총리예요.'
