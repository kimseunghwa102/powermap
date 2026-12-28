import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('il','이스라엘','ISR','ISRAEL',31.77,35.21,'예루살렘','TASE','https://stockanalysis.com/list/largest-companies-in-israel/','이스라엘 경제는 어떤 가문과 국가가 쥐고 있을까',641,None)
META['defmk']='USL'
MINCAP=0
KO={'TEVA':('테바 제약',H),'ESLT.TA':('엘빗 시스템스',S_),'LUMI.TA':('레우미 은행',F),'POLI.TA':('하포알림 은행',F),'CHKP':('체크포인트 소프트웨어',I),'MZTF.TA':('미즈라히 테파홋 은행',F),
'TSEM':('타워 세미컨덕터',SEMI),'PHOE.TA':('피닉스 파이낸셜',F),'AZRG.TA':('아즈리엘리 그룹',R),'DSCT.TA':('이스라엘 디스카운트 은행',F),'HARL.TA':('하렐 보험',F),'ENLT.TA':('엔라이트 재생에너지',P_),
'OPCE.TA':('OPC 에너지',P_),'MMHD.TA':('메노라 미브타힘',F),'NVMI':('노바',SEMI),'CLIS.TA':('클랄 보험',F),'MGDL.TA':('미그달 보험',F),'FIBI.TA':('퍼스트 인터내셔널 은행',F),'GLBE':('글로벌-e',I),
'BEZQ.TA':('베제크 통신',TEL),'BIG.TA':('빅 쇼핑센터',R),'NWMD.TA':('뉴메드 에너지',E),'ICL':('ICL 그룹',E),'MLSR.TA':('멜리스론',R),'NICE.TA':('나이스',I),'DLEKG.TA':('델렉 그룹',E),
'MBLY':('모빌아이',A),'STRS.TA':('슈트라우스 그룹',C),'ZIM':('짐 해운',T_),'ELAL.TA':('엘알 이스라엘 항공',T_),'TASE.TA':('텔아비브 증권거래소',F),'MNDY':('먼데이닷컴',I),'WIX':('윅스',I),
'FTAL.TA':('파탈 호텔',C),'ELTR.TA':('일렉트라',B),'SAE.TA':('슈퍼살',C),'PAZ.TA':('파즈 정유',E),'PTNR.TA':('파트너 커뮤니케이션스',TEL),'SKBN.TA':('시쿤 앤 비누이',B)}
UNLISTED=[('il_iai','Israel Aerospace Industries','이스라엘 항공우주산업(IAI)',S_,'국가 100% 방산·항공 회사','state'),('il_rafael','Rafael Advanced Defense Systems','라파엘 첨단방위시스템',S_,'국가 100% 방산 회사(아이언돔 개발)','state'),
('il_iec','Israel Electric Corporation','이스라엘 전력공사',P_,'국가 약 99.85% 전력 회사','state'),('il_israelcorp','Israel Corporation','이스라엘 코퍼레이션',X,'오페르 가문(이단 오페르) 지주회사. ICL 대주주','ofer'),
('il_kenon','Kenon Holdings','케넌 홀딩스',X,'이단 오페르가 지배하는 지주회사(뉴욕·텔아비브 상장). OPC 에너지·짐 해운 지분','ofer'),('il_federmann','Federmann Enterprises','페더만 엔터프라이즈',X,'페더만 가문 지주회사. 엘빗 시스템스 대주주','federmann')]
GROUPS=[('ofer','오페르 가문(이단 오페르)','이단 오페르',E,False,['ICL','OPCE.TA','il_israelcorp','il_kenon']),('federmann','페더만 가문','미하엘 페더만',S_,False,['ESLT.TA','il_federmann']),
('azrieli','아즈리엘리 가문','다나 아즈리엘리',R,False,['AZRG.TA']),('tshuva','츄바 가문(델렉)','이츠하크 츄바',E,False,['DLEKG.TA','NWMD.TA']),('strauss','슈트라우스 가문','오프라 슈트라우스',C,False,['STRS.TA']),
('fattal','파탈 가문','다비드 파탈',C,False,['FTAL.TA']),('state','국가(국영 방산·전력)','이스라엘 정부',S_,True,['il_iai','il_rafael','il_iec'])]
ENT=[('govt','총리·내각','당·국가','이스라엘 총리와 장관'),('knesset','크네세트(의회)','당·국가','이스라엘 단원제 의회(120석)'),('likud','리쿠드당','당·국가','우파 정당. 베냐민 네타냐후가 대표'),
('netanyahu','네타냐후 집안','정관계','베냐민 네타냐후(총리 1996~1999, 2009~2021, 2022~). 부친 벤시온 네타냐후는 역사학자'),('gallant','요아브 갈란트','정관계','전 국방장관(2022~2024)')]
SRC={'w_ofer':('위키백과, 이단 오페르',W+'Idan_Ofer'),'w_eofer':('위키백과, 에얄 오페르',W+'Eyal_Ofer'),'w_federmann':('위키백과, 미하엘 페더만',W+'Michael_Federmann'),'w_azrieli':('위키백과, 다비드 아즈리엘리',W+'David_Azrieli'),
'w_tshuva':('위키백과, 이츠하크 츄바',W+'Yitzhak_Tshuva'),'w_strauss':('위키백과, 오프라 슈트라우스',W+'Ofra_Strauss'),'w_netanyahu':('위키백과, 베냐민 네타냐후',W+'Benjamin_Netanyahu'),'w_icl':('위키백과, ICL 그룹',W+'ICL_Group'),
'w_elbit':('위키백과, 엘빗 시스템스',W+'Elbit_Systems'),'w_iai':('위키백과, 이스라엘 항공우주산업',W+'Israel_Aerospace_Industries')}
REL=[('f01','family','ofer','이단 오페르','ofer','에얄 오페르','w_ofer','형제. 해운 재벌 새미 오페르(1922~2011)의 아들들',None),('f02','family','ofer','새미 오페르','ofer','이단 오페르','w_ofer','부자',None),
('f03','family','azrieli','다비드 아즈리엘리','azrieli','다나 아즈리엘리','w_azrieli','부녀. 다비드 아즈리엘리(1922~2014)가 그룹 창업',None),('f04','family','federmann','사무엘 페더만','federmann','미하엘 페더만','w_federmann','부자',None),
('m01','marriage','netanyahu','베냐민 네타냐후','netanyahu','사라 네타냐후','w_netanyahu','1991년 결혼',None),('f05','family','netanyahu','베냐민 네타냐후','netanyahu','야이르 네타냐후','w_netanyahu','부자',None),
('pt01','party','netanyahu','베냐민 네타냐후','govt','','w_netanyahu','총리(2022~, 통산 6번째 임기)',None),('pt02','party','netanyahu','베냐민 네타냐후','likud','','w_netanyahu','리쿠드당 대표',None),
('pt03','party','gallant','요아브 갈란트','govt','','w_netanyahu','국방장관(2022.12~2024.11)',None),('o01','org','state','','govt','','w_iai','IAI·라파엘은 국방부 산하 국영 방산 회사',None)]
PROF={'ofer:이단 오페르':('이스라엘 코퍼레이션·케넌 지배주주',['ICL(이스라엘 코퍼레이션 경유)','OPC 에너지(케넌 경유)'],'w_ofer'),'federmann:미하엘 페더만':('엘빗 시스템스 회장',['엘빗 시스템스 약 44%(페더만 엔터프라이즈)'],'w_federmann'),
'azrieli:다나 아즈리엘리':('아즈리엘리 그룹 회장',['아즈리엘리 그룹(가문 지배)'],'w_azrieli'),'tshuva:이츠하크 츄바':('델렉 그룹 지배주주',['델렉 그룹'],'w_tshuva'),'netanyahu:베냐민 네타냐후':('총리',[],'w_netanyahu')}
OWN=[('이단 오페르','ofer',None,None,'이스라엘 코퍼레이션·케넌 경유'),('페더만 가문','federmann',None,None,'엘빗 시스템스 약 44%'),('아즈리엘리 가문','azrieli',None,None,'아즈리엘리 그룹'),('이츠하크 츄바','tshuva',None,None,'델렉 그룹'),('슈트라우스 가문','strauss',None,None,'슈트라우스 그룹')]
HOLD={'h_govt':('이스라엘 정부','public','state')}
STK=[('il_federmann','ESLT.TA',44),('il_israelcorp','ICL',44),('h_govt','il_iai',100),('h_govt','il_rafael',100),('h_govt','il_iec',99.85)]
SITE=site(['ofer','netanyahu'],'이스라엘엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(오페르·페더만·아즈리엘리·츄바 등)과 국가(국영 방산·전력) 기준으로 묶었어요.',
 '테바·체크포인트 같은 기술 대형사는 지분이 흩어져 있고, 은행·보험은 기관이 나눠 가져요.','오페르·아즈리엘리 같은 재계 가문과 네타냐후 총리·정당의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '이단·에얄 오페르 형제는 해운 재벌 새미 오페르의 아들들이에요. 다나 아즈리엘리는 부친 다비드 아즈리엘리가 세운 그룹을 이끌어요.','네타냐후 총리와 리쿠드당, 전 국방장관 요아브 갈란트를 넣었어요.',
 '페더만 엔터프라이즈가 엘빗 시스템스 약 44%, 오페르 가문의 이스라엘 코퍼레이션이 ICL 약 44%를 가져요. 방산 회사 IAI·라파엘과 전력공사는 국가 소유예요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>방산은 국가 소유:</b> IAI·라파엘은 국영, 엘빗만 민간(페더만 가문)이에요.</li><li><b>가문 지주회사:</b> 오페르 가문은 이스라엘 코퍼레이션·케넌을 통해 화학·전력·해운을 쥐어요.</li><li><b>미국 상장 기술 기업:</b> 체크포인트·윅스·먼데이닷컴은 나스닥에 상장돼 있어요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 네타냐후 총리(리쿠드당 대표)와 부인 사라 네타냐후예요.'
