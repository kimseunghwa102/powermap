import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('nz','뉴질랜드','NZL','NEW ZEALAND',-41.29,174.78,'웰링턴','NZX','https://stockanalysis.com/list/largest-companies-in-new-zealand/','뉴질랜드 경제는 누가 쥐고 있을까',117,None)
META['defmk']='USL'
MINCAP=0
KO={'FPH.NZ':('피셔 앤 페이켈 헬스케어',H),'XRO.AX':('제로(회계 소프트웨어)',I),'AIA.NZ':('오클랜드 국제공항',T_),'MEL.NZ':('메리디언 에너지',P_),'IFT.NZ':('인프라틸',X),'FCG.NZ':('폰테라',C),
'MCY.NZ':('머큐리 NZ',P_),'CEN.NZ':('콘택트 에너지',P_),'MFT.NZ':('메인프레이트',T_),'POT.NZ':('타우랑가 항만',T_),'ATM.NZ':('a2 밀크',C),'VCT.NZ':('벡터',P_),'SPK.NZ':('스파크 뉴질랜드',TEL),
'CNU.NZ':('코러스',TEL),'FBU.NZ':('플레처 빌딩',B),'GNE.NZ':('제네시스 에너지',P_),'AIR.NZ':('에어뉴질랜드',T_),'RYM.NZ':('라이먼 헬스케어',H),'SKC.NZ':('스카이시티',C),'NZX.NZ':('뉴질랜드 증권거래소',F),'WHS.NZ':('더 웨어하우스',C)}
UNLISTED=[('nz_rank','Rank Group','랭크 그룹',X,'그레이엄 하트의 비상장 투자회사(포장재 레이놀즈·펙티브 지배)','hart'),('nz_todd','Todd Corporation','토드 코퍼레이션',E,'토드 가문 비상장 에너지·부동산 회사','todd'),
('nz_kiwibank','Kiwibank','키위뱅크',F,'국가 소유 은행','state'),('nz_nzsf','NZ Superannuation Fund','뉴질랜드 연금기금',F,'정부 국부펀드','state')]
GROUPS=[('state','국가(전력 3사·에어뉴질랜드)','뉴질랜드 정부',P_,True,['MEL.NZ','MCY.NZ','GNE.NZ','AIR.NZ','nz_kiwibank','nz_nzsf']),('hart','하트 가문','그레이엄 하트',X,False,['nz_rank']),
('todd','토드 가문','토드 가문',E,False,['nz_todd']),('morrison','모리슨(인프라틸 운용)','모리슨 앤 코',X,False,['IFT.NZ']),('fonterra','폰테라(낙농 조합)','조합원 농가',C,False,['FCG.NZ']),('braid','메인프레이트(돈 브레이드)','돈 브레이드',T_,False,['MFT.NZ'])]
ENT=[('govt','총리·내각','당·국가','뉴질랜드 총리와 장관'),('national','국민당','당·국가','중도우파 정당. 2023년부터 집권'),('labour','노동당','당·국가','중도좌파 정당'),
('luxon','크리스토퍼 럭슨','정관계','총리(2023~). 정계 입문 전 에어뉴질랜드 최고경영자'),('ardern','저신다 아던','정관계','전 총리(2017~2023)'),('key','존 키','정관계','전 총리(2008~2016). 전 메릴린치 외환 트레이더')]
SRC={'w_luxon':('위키백과, 크리스토퍼 럭슨',W+'Christopher_Luxon'),'w_ardern':('위키백과, 저신다 아던',W+'Jacinda_Ardern'),'w_key':('위키백과, 존 키',W+'John_Key'),'w_hart':('위키백과, 그레이엄 하트',W+'Graeme_Hart'),
'w_mixed':('위키백과, 혼합 소유 모델(뉴질랜드)',W+'Mixed-ownership_model'),'w_airnz':('위키백과, 에어뉴질랜드',W+'Air_New_Zealand'),'w_todd':('위키백과, 토드 코퍼레이션',W+'Todd_Corporation')}
REL=[('pt01','party','luxon','크리스토퍼 럭슨','govt','','w_luxon','총리(2023.11~)',None),('pt02','party','luxon','크리스토퍼 럭슨','national','','w_luxon','국민당 대표',None),
('pt03','party','ardern','저신다 아던','labour','','w_ardern','노동당 대표·총리(2017~2023)',None),('pt04','party','key','존 키','national','','w_key','국민당 대표·총리(2008~2016)',None),
('o01','org','luxon','크리스토퍼 럭슨','state','에어뉴질랜드','w_luxon','에어뉴질랜드 최고경영자(2012~2019)',None),('o02','org','state','','govt','','w_mixed','정부가 전력 3사와 에어뉴질랜드 51% 이상을 보유',None)]
PROF={'luxon:크리스토퍼 럭슨':('총리, 전 에어뉴질랜드 CEO',[],'w_luxon'),'hart:그레이엄 하트':('랭크 그룹 소유주',['랭크 그룹 100%'],'w_hart')}
OWN=[('그레이엄 하트','hart',None,None,'랭크 그룹(비상장)'),('토드 가문','todd',None,None,'토드 코퍼레이션(비상장)')]
HOLD={'h_govt':('뉴질랜드 정부','public','state')}
STK=[('h_govt','MEL.NZ',51),('h_govt','MCY.NZ',51),('h_govt','GNE.NZ',51),('h_govt','AIR.NZ',52),('h_govt','nz_kiwibank',100)]
SITE=site(['state','luxon'],'뉴질랜드엔 정부가 지정한 기업집단 명단이 없어요. 국가(혼합 소유 전력 3사·에어뉴질랜드), 가문(하트·토드), 협동조합(폰테라) 기준으로 묶었어요.',
 '정부가 전력 3사와 에어뉴질랜드 과반을 갖고, 가장 큰 부자 그레이엄 하트의 회사는 비상장이에요.','국가 소유 회사와 총리·정당의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '크리스토퍼 럭슨 총리는 정계에 들어오기 전 국가가 과반을 가진 에어뉴질랜드의 최고경영자였어요.','럭슨 총리(국민당), 아던·키 전 총리를 넣었어요.',
 '정부가 메리디언·머큐리·제네시스 에너지 각 51%, 에어뉴질랜드 약 52%를 가져요(혼합 소유 모델). 비율은 공시 시점 기준 대략값이에요.')
FEAT='<li><b>혼합 소유 모델:</b> 정부가 전력 3사와 에어뉴질랜드 과반을 쥐고 나머지만 상장했어요.</li><li><b>협동조합:</b> 최대 수출기업 폰테라는 낙농가 조합이에요.</li><li><b>비상장 부호:</b> 그레이엄 하트(랭크 그룹)·토드 가문은 상장하지 않았어요.</li>'
POL='공개 자료로 확인한 직책만 넣었어요. 럭슨 총리(국민당), 아던·키 전 총리예요.'
