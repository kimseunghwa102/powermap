import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('pe','페루','PER','PERU',-12.05,-77.04,'리마','BVL','https://stockanalysis.com/list/largest-companies-in-peru/','페루 경제는 어떤 가문이 쥐고 있을까',112,None)
MINCAP=0
KO={'BAP':('크레디코프',F),'CVERDEC1.LM':('세로 베르데 광산',E),'BACKUSI1.LM':('바쿠스(맥주)',C),'BBVAC1.LM':('BBVA 페루',F),'BUENAVC1.LM':('부에나벤투라 광산',E),'IFS.LM':('인터코프 파이낸셜',F),'MINSURI1.LM':('민수르',E),'SCOTIAC1.LM':('스코샤뱅크 페루',F),
'INRETC1.LM':('인리테일 페루',C),'SPCCPI2.LM':('서던 페루 코퍼',E),'SHPC1.LM':('서우강 페루 철광',E),'ALICORC1.LM':('알리코프',C),'LUSURC1.LM':('루스 델 수르(전력)',P_),'PACIFIC1.LM':('파시피코 보험',F),'GLORIAI1.LM':('레체 글로리아',C),
'VOLCABC1.LM':('볼칸 광산',E),'FERREYC1.LM':('페레이코프',B),'RIMSEGC1.LM':('리막 보험',F),'UNACEMC1.LM':('UNACEM(시멘트)',B),'CPACASC1.LM':('파카스마요 시멘트',B),'IPCHAC1.LM':('찬카이 항만',T_),'SAGAC1.LM':('사가 팔라벨라',C),'NEXAPEC1.LM':('넥사 페루',E),'ORYGENC1.LM':('오리헨 페루',P_)}
UNLISTED=[('pe_breca','Breca','브레카 그룹',X,'브레시아 가문 지주. 민수르·리막·TASA','brescia'),('pe_romero','Grupo Romero','로메로 그룹',X,'로메로 가문. 알리코프·크레디코프 지분','romero'),('pe_intercorp','Intercorp','인터코프',X,'카를로스 로드리게스파스토르 그룹','rodpastor'),
('pe_gloria','Grupo Gloria','글로리아 그룹',C,'로드리게스 로드리게스 가문','gloria'),('pe_petroperu','Petroperú','페트로페루',E,'국영 석유','state')]
GROUPS=[('romero','로메로 가문','디오니시오 로메로 파올레티',F,False,['BAP','ALICORC1.LM','PACIFIC1.LM','pe_romero']),('brescia','브레시아 가문(브레카)','브레시아 가문',E,False,['MINSURI1.LM','RIMSEGC1.LM','pe_breca']),
('rodpastor','로드리게스파스토르(인터코프)','카를로스 로드리게스파스토르',F,False,['IFS.LM','INRETC1.LM','pe_intercorp']),('benavides','베나비데스 가문(부에나벤투라)','로케 베나비데스',E,False,['BUENAVC1.LM']),('gloria','로드리게스 가문(글로리아)','로드리게스 가문',C,False,['GLORIAI1.LM','pe_gloria']),
('rizopatron','리소파트론 가문(UNACEM)','리소파트론 가문',B,False,['UNACEMC1.LM']),('hochschild','호흐실트 가문','에두아르도 호흐실트',B,False,['CPACASC1.LM']),('gmexico','그루포 멕시코','헤르만 라레아',E,False,['SPCCPI2.LM']),('freeport','프리포트(미국)','프리포트맥모런',E,False,['CVERDEC1.LM']),
('abi','AB 인베브','AB 인베브',C,False,['BACKUSI1.LM']),('cosco','코스코(중국)','코스코',T_,False,['IPCHAC1.LM']),('shougang','서우강(중국)','서우강그룹',E,False,['SHPC1.LM']),('ctg','중국 싼샤','중국 싼샤',P_,False,['LUSURC1.LM']),('state','국가','페루 정부',E,True,['pe_petroperu'])]
ENT=[('govt','대통령·내각','당·국가','페루 대통령과 장관'),('fujimori','후지모리 가문','정관계','알베르토 후지모리 전 대통령 집안'),('fp','민중의힘(Fuerza Popular)','당·국가','게이코 후지모리가 이끄는 우파 정당'),('odebrecht','오데브레시트(브라질 건설사)','재계','중남미 정치인 뇌물 사건 회사')]
SRC={'w_cred':('위키백과, 크레디코프',W+'Credicorp'),'w_romero':('위키백과, 로메로 그룹',W+'Grupo_Romero'),'w_breca':('위키백과, 브레카',W+'Breca'),'w_cpr':('위키백과, 카를로스 로드리게스파스토르',W+'Carlos_Rodr%C3%ADguez-Pastor'),
'w_bvn':('위키백과, 부에나벤투라',W+'Compa%C3%B1%C3%ADa_de_Minas_Buenaventura'),'w_af':('위키백과, 알베르토 후지모리',W+'Alberto_Fujimori'),'w_kf':('위키백과, 게이코 후지모리',W+'Keiko_Fujimori'),'w_ode':('위키백과, 오데브레시트 사건',W+'Odebrecht%E2%80%93Car_Wash_leniency_agreement'),
'w_chancay':('위키백과, 찬카이 항',W+'Port_of_Chancay'),'w_cv':('위키백과, 세로 베르데',W+'Cerro_Verde_mine')}
REL=[('f01','family','fujimori','故 알베르토 후지모리','fujimori','게이코 후지모리','w_af','부녀. 아버지는 대통령(1990~2000), 인권 범죄로 복역 뒤 2024년 사망',None),('f02','family','fujimori','故 알베르토 후지모리','fujimori','겐지 후지모리','w_af','부자. 전 국회의원',None),
('pt01','party','fujimori','게이코 후지모리','fp','','w_kf','민중의힘 대표. 대선 세 번 결선 진출',None),('o01','org','romero','','fujimori','','w_kf','디오니시오 로메로가 2011년 게이코 후지모리 캠프에 거액을 전달했다고 2019년 진술. 검찰 수사 대상',None),
('o02','org','fujimori','','odebrecht','','w_ode','오데브레시트가 게이코 후지모리 캠프 등에 불법 자금을 줬다는 혐의로 기소(재판은 2025년 헌법재판소 결정으로 중단)',None),('f03','family','benavides','故 알베르토 베나비데스','benavides','로케 베나비데스','w_bvn','부자. 아버지가 부에나벤투라 창업(1953)',None)]
PROF={'romero:디오니시오 로메로 파올레티':('크레디코프·알리코프 회장',['크레디코프 약 14%(가문 합계)'],'w_romero'),'rodpastor:카를로스 로드리게스파스토르':('인터코프 회장. 페루 최고 부자권',['인터코프 과반'],'w_cpr')}
OWN=[('로메로 가문','romero',None,None,'크레디코프·알리코프'),('브레시아 가문','brescia',None,None,'민수르·리막'),('로드리게스파스토르','rodpastor',None,None,'인터코프·인리테일'),('베나비데스 가문','benavides',None,None,'부에나벤투라')]
HOLD={'h_fcx':('프리포트맥모런','holdco','freeport'),'h_cosco':('코스코 해운','holdco','cosco'),'h_rom':('로메로 가문','holdco','romero')}
STK=[('h_fcx','CVERDEC1.LM',53.6),('BUENAVC1.LM','CVERDEC1.LM',19.6),('h_cosco','IPCHAC1.LM',60),('VOLCABC1.LM','IPCHAC1.LM',40),('h_rom','BAP',14),('pe_intercorp','IFS.LM',70)]
SITE=site(['romero','fujimori'],'페루엔 정부가 지정한 기업집단 명단이 없어요. 가문 그룹(로메로·브레카·인터코프·베나비데스), 외국 광산·항만 회사 기준으로 묶었어요.',
 '광산은 미국·멕시코·중국 회사, 은행·식품은 로메로 같은 리마 가문이 쥐고 있어요.','정치 가문과 재계의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '후지모리 집안은 아버지가 대통령, 딸 게이코가 대선 후보로 30년 넘게 정치 중심에 있어요. 로메로 회장은 게이코 캠프 자금 제공을 진술했어요.','후지모리 집안과 정치 자금 사건을 넣었어요.',
 '프리포트가 세로 베르데 약 54%, 중국 코스코가 찬카이 항 약 60%, 로메로 가문이 크레디코프 약 14%를 가져요.')
FEAT='<li><b>광산 외국자본:</b> 구리·금 광산 다수는 미국·멕시코·중국 회사 소유예요.</li><li><b>대통령 수난:</b> 최근 대통령 여럿이 탄핵·수사를 받았어요.</li>'
POL='공개 자료로 확인한 가족 관계와 공식 수사·기소만 넣었어요. 후지모리 집안과 오데브레시트 사건이에요.'
