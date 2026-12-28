import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('ae','아랍에미리트','ARE','UNITED ARAB EMIRATES',24.45,54.38,'아부다비','ADX','https://stockanalysis.com/list/largest-companies-in-the-uae/','아랍에미리트 경제는 어떤 왕가가 쥐고 있을까',173,None)
MINCAP=0
KO={'IHC.AD':('인터내셔널 홀딩 컴퍼니(IHC)',X),'ADNOCGAS.AD':('ADNOC 가스',E),'EMIRATESNBD.DU':('에미레이트 NBD',F),'FAB.AD':('퍼스트 아부다비 은행',F),'ETISALAT.AD':('e&(에티살랏)',TEL),'ADCB.AD':('아부다비 상업은행',F),
'DEWA.DU':('두바이 전력수도청',P_),'EMAAR.DU':('에마르 부동산',R),'ADNOCDRILL.AD':('ADNOC 드릴링',E),'ADIB.AD':('아부다비 이슬람은행',F),'DIB.DU':('두바이 이슬람은행',F),'ALDAR.AD':('알다르 부동산',R),
'BOROUGE.AD':('보루즈',E),'ALPHADHABI.AD':('알파 다비',X),'ADNOCLS.AD':('ADNOC 물류',T_),'DU.DU':('du(EITC)',TEL),'MASQ.DU':('마슈레크 은행',F),'EMAARDEV.DU':('에마르 디벨롭먼트',R),'MODON.AD':('모돈',R),
'ADNOCDIST.AD':('ADNOC 주유소',E),'SALIK.DU':('살릭(도로 통행료)',T_),'PUREHEALTH.AD':('퓨어헬스',H),'AIRARABIA.DU':('에어아라비아',T_),'TALABAT.DU':('탈라바트',I),'NMDC.AD':('NMDC',B),'PRESIGHT.AD':('프리사이트 AI',I)}
UNLISTED=[('ae_adia','Abu Dhabi Investment Authority','아부다비투자청(ADIA)',F,'아부다비 국부펀드','nahyan'),('ae_mubadala','Mubadala','무바달라',F,'아부다비 국부펀드','nahyan'),('ae_adq','ADQ','ADQ',X,'아부다비 국부펀드','nahyan'),
('ae_adnoc','ADNOC','아부다비국영석유(ADNOC)',E,'아부다비 국영 석유 회사','nahyan'),('ae_royalgroup','Royal Group','로열 그룹',X,'셰이크 타흐눈 빈 자이드의 투자 그룹. IHC 지배','nahyan'),('ae_icd','Investment Corporation of Dubai','두바이투자공사(ICD)',X,'두바이 정부 투자회사','maktoum'),
('ae_emirates','Emirates Group','에미레이트 항공 그룹',T_,'두바이 정부 소유(ICD)','maktoum'),('ae_dpworld','DP World','DP 월드',T_,'두바이 정부 소유 항만 회사','maktoum')]
GROUPS=[('nahyan','아부다비 왕가(알나흐얀)','무함마드 빈 자이드',X,False,['IHC.AD','ALPHADHABI.AD','ADNOCGAS.AD','ADNOCDRILL.AD','ADNOCLS.AD','ADNOCDIST.AD','BOROUGE.AD','FAB.AD','ETISALAT.AD','ADCB.AD','ALDAR.AD','MODON.AD','PUREHEALTH.AD','PRESIGHT.AD','NMDC.AD','ae_adia','ae_mubadala','ae_adq','ae_adnoc','ae_royalgroup']),
('maktoum','두바이 왕가(알막툼)','무함마드 빈 라시드',X,False,['EMIRATESNBD.DU','DEWA.DU','EMAAR.DU','DIB.DU','SALIK.DU','EMAARDEV.DU','ae_icd','ae_emirates','ae_dpworld']),('ghurair','알구라이르 가문(마슈레크)','압둘아지즈 알구라이르',F,False,['MASQ.DU'])]
ENT=[('govt','연방 정부(대통령·내각)','당·국가','UAE 연방 대통령과 총리'),('zayed','자이드 집안(아부다비)','정관계','故 셰이크 자이드 빈 술탄(건국 대통령 1971~2004)의 아들들'),('rashid','라시드 집안(두바이)','정관계','두바이 통치자 가문')]
SRC={'w_mbz':('위키백과, 무함마드 빈 자이드',W+'Mohamed_bin_Zayed_Al_Nahyan'),'w_mansour':('위키백과, 만수르 빈 자이드',W+'Mansour_bin_Zayed_Al_Nahyan'),'w_tahnoun':('위키백과, 타흐눈 빈 자이드',W+'Tahnoun_bin_Zayed_Al_Nahyan'),
'w_mbr':('위키백과, 무함마드 빈 라시드',W+'Mohammed_bin_Rashid_Al_Maktoum'),'w_ihc':('위키백과, 인터내셔널 홀딩 컴퍼니',W+'International_Holding_Company'),'w_icd':('위키백과, 두바이투자공사',W+'Investment_Corporation_of_Dubai'),'w_khalifa':('위키백과, 칼리파 빈 자이드',W+'Khalifa_bin_Zayed_Al_Nahyan'),'w_alabbar':('위키백과, 무함마드 알아바르',W+'Mohamed_Alabbar')}
REL=[('f01','family','zayed','무함마드 빈 자이드','zayed','만수르 빈 자이드','w_mansour','형제. 만수르는 부통령, 맨체스터 시티 소유주',None),('f02','family','zayed','무함마드 빈 자이드','zayed','타흐눈 빈 자이드','w_tahnoun','형제. 타흐눈은 국가안보보좌관, IHC·ADIA 회장',None),
('f03','family','zayed','故 칼리파 빈 자이드','zayed','무함마드 빈 자이드','w_khalifa','형제(이복). 칼리파는 대통령(2004~2022)',None),('pt01','party','zayed','무함마드 빈 자이드','govt','','w_mbz','대통령(2022~), 아부다비 통치자',None),
('pt02','party','rashid','무함마드 빈 라시드','govt','','w_mbr','부통령 겸 총리(2006~), 두바이 통치자',None),('o01','org','zayed','타흐눈 빈 자이드','nahyan','IHC·로열 그룹','w_ihc','IHC 회장, 로열 그룹 소유',None),
('o02','org','zayed','만수르 빈 자이드','nahyan','무바달라','w_mansour','무바달라 회장, 중앙은행 총재 역임',None),('o03','org','rashid','무함마드 빈 라시드','maktoum','ICD','w_icd','두바이 정부 투자회사 ICD 소유',None),
('o04','org','zayed','무함마드 빈 자이드','nahyan','ADNOC·ADQ','w_mbz','최고석유평의회 의장',None),('o05','org','maktoum','무함마드 알아바르','maktoum','에마르','w_alabbar','에마르 창업자',None)]
PROF={'zayed:무함마드 빈 자이드':('대통령, 아부다비 통치자',[],'w_mbz'),'zayed:타흐눈 빈 자이드':('국가안보보좌관, IHC·ADIA 회장',['IHC(로열 그룹 경유)'],'w_tahnoun'),'zayed:만수르 빈 자이드':('부통령, 맨체스터 시티 소유주',[],'w_mansour'),'rashid:무함마드 빈 라시드':('부통령·총리, 두바이 통치자',[],'w_mbr')}
OWN=[('알나흐얀 왕가','nahyan',None,None,'ADNOC·국부펀드·IHC'),('알막툼 왕가','maktoum',None,None,'ICD → 에미레이트 NBD·DEWA·에마르')]
HOLD={'h_adnoc':('ADNOC','public','nahyan'),'h_icd':('두바이투자공사(ICD)','public','maktoum'),'h_eia':('에미리트투자청','public','nahyan'),'h_dubai':('두바이 정부','public','maktoum'),'h_royal':('로열 그룹(타흐눈)','holdco','nahyan')}
STK=[('h_adnoc','ADNOCGAS.AD',90),('h_adnoc','ADNOCDRILL.AD',83),('h_icd','EMIRATESNBD.DU',56),('h_eia','ETISALAT.AD',60),('h_dubai','DEWA.DU',75),('h_dubai','SALIK.DU',75),('h_icd','EMAAR.DU',24),('h_royal','IHC.AD',61),('h_icd','DIB.DU',28)]
SITE=site(['nahyan','zayed'],'UAE엔 정부가 지정한 기업집단 명단이 없어요. 아부다비 왕가(알나흐얀)와 두바이 왕가(알막툼)가 국부펀드·국영기업으로 대부분을 가져서 두 왕가 기준으로 묶었어요.',
 '상장사 대부분이 두 왕가의 국영기업·국부펀드 계열이에요.','왕가·국부펀드·대형 상장사의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '무함마드 빈 자이드 대통령의 형제 타흐눈(IHC·ADIA 회장)과 만수르(무바달라 회장, 맨체스터 시티 소유)가 아부다비 자금을 맡아요.','대통령·부통령 겸 총리와 왕가 형제들을 넣었어요.',
 'ADNOC가 ADNOC 가스 약 90%, 두바이투자공사가 에미레이트 NBD 약 56%, 에미리트투자청이 e& 약 60%, 두바이 정부가 DEWA·살릭 약 75%, 로열 그룹이 IHC 약 61%를 가져요. 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>왕가가 곧 국가:</b> 통치 가문이 국부펀드(ADIA·무바달라·ADQ·ICD)로 경제 대부분을 쥐어요.</li><li><b>역외 금융 중심지:</b> 두바이·아부다비 자유구역은 유출 문서에 자주 나오는 법인 소재지예요.</li>'
POL='공개 자료로 확인한 직위와 가족 관계만 넣었어요. 연방 대통령 무함마드 빈 자이드와 형제들, 두바이 통치자 무함마드 빈 라시드예요.'
