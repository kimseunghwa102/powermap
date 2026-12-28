import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('pt','포르투갈','PRT','PORTUGAL',38.72,-9.14,'리스본','ELI','https://stockanalysis.com/list/largest-companies-in-portugal/','포르투갈 경제는 어떤 가문이 쥐고 있을까',47,None)
MINCAP=0
KO={'EDP.LS':('EDP',P_),'BCP.LS':('밀레니엄 BCP',F),'GALP.LS':('갈프 에네르지아',E),'JMT.LS':('제로니무 마르팅스',C),'SON.LS':('소나이',C),'NOS.LS':('NOS',TEL),'RENE.LS':('REN(송전)',P_),'NVG.LS':('나비게이터(제지)',E),
'EGL.LS':('모타엔질',B),'SEM.LS':('세마파',X),'COR.LS':('코르티세이라 아모링(코르크)',C),'SNC.LS':('소나이컴',TEL),'ALTR.LS':('알트리',E),'CTT.LS':('CTT 우정',T_)}
UNLISTED=[('pt_cgd','Caixa Geral de Depósitos','카이샤 제랄 드 데포지투스',F,'국가 100% 은행','state'),('pt_amorimen','Amorim Energia','아모링 에네르지아',X,'아모링 가문과 앙골라 자본이 함께 만든 갈프 대주주','amorim'),
('pt_efanor','Efanor','에파노르(아제베두 가문)',X,'소나이 지배 지주회사','azevedo'),('pt_sfms','Sociedade Francisco Manuel dos Santos','소아레스 두스 산투스 가문 지주',X,'제로니무 마르팅스 대주주','santos')]
GROUPS=[('state','국가','포르투갈 정부',F,True,['pt_cgd','CTT.LS']),('amorim','아모링 가문','아모링 가문',E,False,['GALP.LS','COR.LS','pt_amorimen']),('azevedo','아제베두 가문(소나이)','클라우디아 아제베두',C,False,['SON.LS','SNC.LS','NOS.LS','pt_efanor']),
('santos','소아레스 두스 산투스 가문','소아레스 두스 산투스 가문',C,False,['JMT.LS','pt_sfms']),('queiroz','케이로스 페레이라 가문(세마파)','케이로스 페레이라 가문',E,False,['SEM.LS','NVG.LS']),('mota','모타 가문','모타 가문',B,False,['EGL.LS']),
('ctg','중국 싼샤(CTG)','중국 싼샤그룹',P_,False,['EDP.LS']),('fosun','푸싱(중국)','궈광창',F,False,['BCP.LS']),('sgcc','중국 국가전망','중국 국가전망공사',P_,False,['RENE.LS'])]
ENT=[('govt','총리·내각','당·국가','포르투갈 총리와 장관'),('psd','사회민주당(PSD)','당·국가','중도우파'),('montenegro','루이스 몬테네그루','정관계','총리(2024~)'),('isabel','이자벨 두스 산투스','재계','앙골라 전 대통령 딸. 아모링 에네르지아 지분을 가졌던 사업가'),
('angola','앙골라 국영 석유(소낭골)','재계','아모링 에네르지아 지분')]
SRC={'w_edp':('위키백과, EDP',W+'EDP_Group'),'w_galp':('위키백과, 갈프',W+'Galp_Energia'),'w_amorim':('위키백과, 아메리쿠 아모링',W+'Am%C3%A9rico_Amorim'),'w_sonae':('위키백과, 소나이',W+'Sonae'),'w_belmiro':('위키백과, 벨미루 드 아제베두',W+'Belmiro_de_Azevedo'),
'w_jm':('위키백과, 제로니무 마르팅스',W+'Jer%C3%B3nimo_Martins'),'w_isabel':('위키백과, 이자벨 두스 산투스',W+'Isabel_dos_Santos'),'w_ll':('위키백과, 루안다 리크스',W+'Luanda_Leaks'),'w_mont':('위키백과, 루이스 몬테네그루',W+'Lu%C3%ADs_Montenegro'),'w_bcp':('위키백과, 밀레니엄 BCP',W+'Millennium_BCP'),'w_ren':('위키백과, REN',W+'Redes_Energ%C3%A9ticas_Nacionais')}
REL=[('f01','family','amorim','故 아메리쿠 아모링','amorim','파울라 아모링','w_amorim','부녀. 딸이 갈프 회장',None),('f02','family','azevedo','故 벨미루 드 아제베두','azevedo','파울루 드 아제베두','w_belmiro','부자',None),('f03','family','azevedo','파울루 드 아제베두','azevedo','클라우디아 아제베두','w_sonae','부녀. 딸이 소나이 CEO',None),
('o01','org','amorim','','isabel','','w_ll','이자벨 두스 산투스가 앙골라 국영 소낭골과 함께 아모링 에네르지아 지분을 가졌음. 2020년 루안다 리크스(ICIJ) 보도 뒤 포르투갈에서 자산 동결',None),
('o02','org','amorim','','angola','','w_galp','아모링 에네르지아에 앙골라 자본이 참여',None),('pt01','party','montenegro','루이스 몬테네그루','govt','','w_mont','총리(2024.4~)',None),('pt02','party','montenegro','루이스 몬테네그루','psd','','w_mont','사회민주당 대표',None),
('o03','org','state','','govt','','w_ren','국가가 카이샤 제랄 100%를 보유. REN은 중국 국가전망이 약 25%',None)]
PROF={'amorim:파울라 아모링':('갈프 회장',['아모링 에네르지아 경유 갈프 지분'],'w_galp'),'azevedo:클라우디아 아제베두':('소나이 CEO',['에파노르 경유 소나이 지분'],'w_sonae')}
OWN=[('아모링 가문','amorim',None,None,'갈프·코르크'),('아제베두 가문','azevedo',None,None,'소나이·NOS'),('소아레스 두스 산투스 가문','santos',None,None,'제로니무 마르팅스'),('케이로스 페레이라 가문','queiroz',None,None,'세마파·나비게이터')]
HOLD={'h_ctg':('중국 싼샤그룹','holdco','ctg'),'h_fosun':('푸싱 그룹','holdco','fosun'),'h_sgcc':('중국 국가전망','holdco','sgcc')}
STK=[('h_ctg','EDP.LS',21),('h_fosun','BCP.LS',20),('pt_amorimen','GALP.LS',33),('pt_sfms','JMT.LS',56),('pt_efanor','SON.LS',53),('SEM.LS','NVG.LS',70),('h_sgcc','RENE.LS',25)]
SITE=site(['amorim','azevedo'],'포르투갈엔 정부가 지정한 기업집단 명단이 없어요. 지배 가문(아모링·아제베두·두스 산투스·케이로스 페레이라), 중국 대주주, 국가 기준으로 묶었어요.',
 '중국 자본이 EDP·BCP·REN의 큰 주주예요.','정당과 재계의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '코르크 재벌 아모링 가문이 갈프를, 아제베두 가문이 소나이를 지배해요. 앙골라 전 대통령의 딸 이자벨 두스 산투스가 갈프 지분에 얽혀 있었어요.','몬테네그루 총리(PSD)를 넣었어요.',
 '중국 싼샤가 EDP 약 21%, 푸싱이 BCP 약 20%, 아모링 에네르지아가 갈프 약 33%, 두스 산투스 가문 지주가 제로니무 마르팅스 약 56%를 가져요.')
FEAT='<li><b>중국 자본:</b> 2011년 구제금융 뒤 전력·은행·송전망 지분이 중국 기업에 팔렸어요.</li><li><b>앙골라 연결:</b> 옛 식민지 앙골라 엘리트 자본이 은행·에너지에 들어왔어요.</li>'
POL='공개 자료로 확인한 직책과 ICIJ 보도만 넣었어요. 몬테네그루 총리와 루안다 리크스예요.'
