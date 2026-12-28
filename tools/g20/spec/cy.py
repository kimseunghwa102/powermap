import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('cy','키프로스','CYP','CYPRUS',35.17,33.36,'니코시아','CSE_CY','https://stockanalysis.com/list/largest-companies-in-cyprus/','키프로스에는 누구의 돈이 있을까',78,None,' 키프로스 법인 상장사(해외 상장 포함)와 역외 서비스 기관을 함께 넣음.')
MINCAP=0
KO={'TCSG.ME':('T-뱅크(구 틴코프, 러시아)',F),'FRO':('프론트라인(유조선)',T_),'BOCH.CY':('키프로스 은행',F),'THEON.AS':('테온 인터내셔널',S_),'YODA.CY':('요다',X),'ASB.WA':('ASBIS',I),'PE.RO':('프리미어 에너지',E),'VCW.CY':('바실리코 시멘트',B),'THA.JO':('타리사',E),'DEM.CY':('데메트라',X),'LOG.CY':('로지콤',I),'KEO.CY':('KEO',C),'PHL.CY':('페트롤리나',E)}
UNLISTED=[('cy_geveran','Geveran Trading','게베란 트레이딩',X,'존 프레드릭센의 키프로스 법인','fredriksen'),('cy_providers','Cyprus corporate service providers','키프로스 역외 서비스 회사들',F,'키프로스 컨피덴셜(2023)로 드러난 법인 설립 회사들','providers'),('cy_cbc','Central Bank of Cyprus','키프로스 중앙은행',F,'중앙은행','state')]
GROUPS=[('state','국가','키프로스 정부',F,True,['cy_cbc']),('fredriksen','프레드릭센 가문','존 프레드릭센',T_,False,['FRO','cy_geveran']),('interros','인테로스(포타닌)','블라디미르 포타닌',F,False,['TCSG.ME']),('providers','역외 서비스 회사','키프로스 법인 설립 업계',F,False,['cy_providers'])]
ENT=[('govt','대통령·내각','당·국가','키프로스 대통령과 장관'),('christodoulides','니코스 흐리스토둘리디스','정관계','대통령(2023~)'),('leaks','역외 유출 문서(ICIJ)','재계','키프로스 컨피덴셜'),('passports','투자 이민(황금 여권)','당·국가','2007~2020 투자자 시민권 제도. 2020년 폐지'),
('syllouris','디미트리스 실루리스','정관계','전 국회의장. 2020년 보도 뒤 사임')]
SRC={'w_cc':('위키백과, 키프로스 컨피덴셜',W+'Cyprus_Confidential'),'w_fro':('위키백과, 프론트라인',W+'Frontline_plc'),'w_fred':('위키백과, 존 프레드릭센',W+'John_Fredriksen'),'w_tb':('위키백과, T-뱅크',W+'T-Bank_(Russia)'),
'w_gp':('위키백과, 키프로스 투자 이민',W+'Cypriot_investment_program'),'w_nc':('위키백과, 니코스 흐리스토둘리디스',W+'Nikos_Christodoulides'),'w_boc':('위키백과, 키프로스 은행',W+'Bank_of_Cyprus')}
REL=[('o01','org','providers','','leaks','','w_cc','2023년 ICIJ 키프로스 컨피덴셜: 키프로스 회사들이 러시아 재벌의 역외 자산을 관리',None),('o02','org','fredriksen','','state','','w_fred','노르웨이 출신 선박왕 프레드릭센은 키프로스 국적. 프론트라인·게베란이 키프로스 법인',None),
('o03','org','interros','','leaks','','w_tb','2022년 포타닌의 인테로스가 틴코프 은행 지주 지분 약 35%를 인수',None),('o04','org','passports','','syllouris','','w_gp','2020년 알자지라 보도(키프로스 페이퍼스)로 범죄 전력자 여권 발급 알선 의혹이 나와 실루리스 의장 사임, 제도 폐지',None),
('pt01','party','christodoulides','니코스 흐리스토둘리디스','govt','','w_nc','대통령(2023~)',None),('o05','org','state','','govt','','w_boc','2013년 은행 위기 때 예금 일부를 손실 처리(베일인)',None)]
PROF={'fredriksen:존 프레드릭센':('선박왕. 프론트라인 대주주',['프론트라인 약 40%(헤멘 경유)'],'w_fro')}
OWN=[('프레드릭센 가문','fredriksen',None,None,'프론트라인')]
HOLD={'h_hemen':('헤멘 홀딩(프레드릭센)','holdco','fredriksen'),'h_interros':('인테로스','holdco','interros')}
STK=[('h_hemen','FRO',40),('h_interros','TCSG.ME',35)]
SITE=site(['fredriksen','providers'],'키프로스엔 정부가 지정한 기업집단 명단이 없어요. 키프로스 법인을 둔 대주주와 역외 서비스 업계 기준으로 묶었어요.',
 '러시아·동유럽 자본이 키프로스 법인을 거쳐 유럽으로 들어왔어요.','유출 문서와 회사·정치인의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '2023년 키프로스 컨피덴셜은 러시아 재벌 자산을 관리한 회사들을 밝혔어요. 투자 이민 제도는 2020년 의장 사임과 함께 폐지됐어요.','흐리스토둘리디스 대통령과 실루리스 전 의장을 넣었어요.',
 '헤멘(프레드릭센)이 프론트라인 약 40%, 인테로스가 T-뱅크 지주 약 35%를 가져요.')
FEAT='<li><b>러시아 자금 통로:</b> 키프로스 법인이 러시아 자본의 유럽 창구였어요.</li><li><b>황금 여권:</b> 2020년까지 투자 이민으로 시민권을 팔았어요.</li>'
POL='공개 자료와 ICIJ·알자지라 보도로 확인한 내용만 넣었어요.'
