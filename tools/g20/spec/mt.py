import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('mt','몰타','MLT','MALTA',35.90,14.51,'발레타','MSE_MT','https://stockanalysis.com/list/largest-companies-in-malta/','몰타에는 누구의 돈이 있을까',45,None)
MINCAP=0
KO={'UIE.CO':('UIE',C),'BOV.MT':('발레타 은행',F),'LTE.JO':('라이트하우스 프로퍼티스',X),'MIA.MT':('몰타 국제공항',T_),'MSP.JO':('MAS',X),'HSB.MT':('HSBC 몰타',F),'KAMBI.ST':('캄비(베팅)',C),'IHI.MT':('IHI 호텔',C),'APS.MT':('APS 은행',F),'GO.MT':('GO(통신)',TEL),'SFC.MT':('시몬즈 판손스 치스크',C),'PG.MT':('PG',C),'FIM.MT':('FIM 은행',F)}
UNLISTED=[('mt_tumas','Tumas Group','투마스 그룹',X,'페네크 가문 그룹','fenech'),('mt_electrogas','Electrogas','일렉트로가스',P_,'가스 발전소 컨소시엄. 투마스 참여','fenech'),('mt_17black','17 Black (Dubai)','17 블랙(두바이 법인)',F,'요르겐 페네크 소유로 드러난 두바이 회사','fenech')]
GROUPS=[('state','국가','몰타 정부',F,True,['BOV.MT']),('fenech','페네크 가문(투마스)','요르겐 페네크',X,False,['mt_tumas','mt_electrogas','mt_17black']),('hsbc','HSBC(영국)','HSBC',F,False,['HSB.MT'])]
ENT=[('govt','총리·내각','당·국가','몰타 총리와 장관'),('labour','노동당','당·국가','2013년부터 집권'),('muscat','조지프 무스카트','정관계','전 총리(2013~2020)'),('mizzi','콘라드 미치','정관계','전 에너지·관광 장관'),('schembri','키스 셈브리','정관계','전 총리 비서실장'),
('abela','아벨라 가문','정관계','조지 아벨라 전 대통령과 아들 로버트 아벨라 총리'),('daphne','다프네 카루아나 갈리치아','정관계','탐사보도 기자. 2017년 차량 폭탄으로 피살'),('leaks','역외 유출 문서(ICIJ)','재계','파나마 페이퍼스')]
SRC={'w_dcg':('위키백과, 다프네 카루아나 갈리치아',W+'Daphne_Caruana_Galizia'),'w_yf':('위키백과, 요르겐 페네크',W+'Yorgen_Fenech'),'w_km':('위키백과, 콘라드 미치',W+'Konrad_Mizzi'),'w_ks':('위키백과, 키스 셈브리',W+'Keith_Schembri'),
'w_jm':('위키백과, 조지프 무스카트',W+'Joseph_Muscat'),'w_ra':('위키백과, 로버트 아벨라',W+'Robert_Abela'),'w_ga':('위키백과, 조지 아벨라',W+'George_Abela'),'w_pan':('위키백과, 파나마 페이퍼스',W+'Panama_Papers')}
REL=[('o01','org','mizzi','','leaks','','w_km','파나마 페이퍼스: 장관 재임 중 파나마 회사와 뉴질랜드 신탁을 가진 것이 드러남',None),('o02','org','schembri','','leaks','','w_ks','파나마 페이퍼스: 비서실장 재임 중 파나마 회사를 가진 것이 드러남',None),
('o03','org','fenech','','leaks','','w_yf','미치·셈브리의 파나마 회사가 돈을 받을 곳으로 두바이 법인 17 블랙을 적었고, 17 블랙은 페네크 소유로 밝혀짐(2018 보도)',None),('o04','org','fenech','','daphne','','w_yf','2019년 페네크가 카루아나 갈리치아 살해 공모 혐의로 기소. 재판 진행 중',None),
('o05','org','muscat','','schembri','','w_jm','무스카트 총리의 비서실장. 2019년 사임, 무스카트도 2020년 1월 사임',None),('pt01','party','muscat','조지프 무스카트','labour','','w_jm','노동당 대표(2008~2020)',None),
('f01','family','abela','故 조지 아벨라','abela','로버트 아벨라','w_ra','부자. 아버지는 대통령(2009~2014), 아들은 총리(2020~)',None),('pt02','party','abela','로버트 아벨라','govt','','w_ra','총리(2020~)',None),('pt03','party','abela','로버트 아벨라','labour','','w_ra','노동당 대표',None)]
PROF={'fenech:요르겐 페네크':('투마스 그룹 전 회장. 살해 공모 혐의 기소',[],'w_yf')}
OWN=[('페네크 가문','fenech',None,None,'투마스 그룹')]
HOLD={}
STK=[]
SITE=site(['fenech','daphne'],'몰타엔 정부가 지정한 기업집단 명단이 없어요. 국가와 가문 그룹 기준으로 묶었어요.',
 '온라인 도박·금융·관광 회사가 몰타에 몰려 있어요.','정치인·기업인과 유출 문서의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '파나마 페이퍼스로 장관과 비서실장의 파나마 회사가 드러났고, 이를 파던 기자 카루아나 갈리치아가 2017년 피살됐어요. 사업가 페네크가 공모 혐의로 기소됐어요.','무스카트 전 총리, 미치·셈브리, 아벨라 부자를 넣었어요.',
 '지분 자료가 적어 그룹 소유만 표시했어요.')
FEAT='<li><b>파나마 페이퍼스와 기자 살해:</b> 유출 문서를 추적하던 기자가 피살돼 총리가 물러났어요.</li><li><b>황금 여권:</b> 투자 이민으로 EU 시민권을 팔아 EU 법원이 2025년 위법 판결을 냈어요.</li>'
POL='공개 자료, 기소 내용, ICIJ 보도로 확인한 것만 넣었어요. 페네크 재판은 진행 중이에요.'
