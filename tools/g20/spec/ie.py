import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('ie','아일랜드','IRL','IRELAND',53.35,-6.26,'더블린','ISE','https://stockanalysis.com/list/largest-companies-in-ireland/','아일랜드 경제는 누가 쥐고 있을까',70,None,' 세금 때문에 본사만 아일랜드에 둔 미국계 회사(액센츄어·재즈 등)가 많음.')
META['defmk']='USL'
MINCAP=0
KO={'ACN':('액센츄어',I),'CRH':('CRH',B),'EXPN.L':('익스피리언',I),'RYA.IR':('라이언에어',T_),'AER':('에어캡',F),'A5G.IR':('AIB',F),'SW':('스머핏 웨스트록',E),'KRZ.IR':('케리 그룹',C),'BIRG.IR':('아일랜드은행',F),'KRX.IR':('킹스팬',B),
'ICLR':('ICON',H),'JAZZ':('재즈 파마',H),'ALLE':('얼리전',B),'JHX':('제임스 하디',B),'ALKS':('알커메스',H),'DCC.L':('DCC',E),'GL9.IR':('글랜비아',C),'GNC.L':('그린코어',C),'PRGO':('페리고',H),'PTSB.IR':('퍼머넌트 TSB',F)}
UNLISTED=[('ie_stripe','Stripe','스트라이프',I,'콜리슨 형제가 세운 결제 회사. 본사 더블린·샌프란시스코','collison'),('ie_dunnes','Dunnes Stores','더니스 스토어스',C,'헤퍼넌 가문 유통 회사','dunne'),
('ie_musgrave','Musgrave Group','머스그레이브',C,'머스그레이브 가문 식품 유통','musgrave'),('ie_communicorp','Communicorp / Digicel','커뮤니코프·디지셀',TEL,'데니스 오브라이언의 미디어·통신 회사','obrien'),
('ie_kerryco','Kerry Co-operative','케리 협동조합',C,'케리 그룹 최대주주','kerry'),('ie_glanco','Tirlán (Glanbia Co-op)','티를란(글랜비아 협동조합)',C,'글랜비아 대주주','glanbia')]
GROUPS=[('state','국가','아일랜드 정부',F,True,['PTSB.IR']),('collison','콜리슨 형제(스트라이프)','패트릭·존 콜리슨',I,False,['ie_stripe']),('dunne','더니 가문','마거릿 헤퍼넌',C,False,['ie_dunnes']),
('musgrave','머스그레이브 가문','머스그레이브 가문',C,False,['ie_musgrave']),('obrien','데니스 오브라이언','데니스 오브라이언',TEL,False,['ie_communicorp']),('kerry','케리 협동조합','케리 협동조합',C,False,['KRZ.IR','ie_kerryco']),
('glanbia','글랜비아 협동조합','티를란',C,False,['GL9.IR','ie_glanco']),('murtagh','머타 가문(킹스팬)','유진 머타',B,False,['KRX.IR']),('smurfit','스머핏 가문','스머핏 가문',E,False,['SW'])]
ENT=[('govt','총리(타냐스테)·내각','당·국가','아일랜드 총리와 장관'),('ff','공화당(피어너 팔)','당·국가','중도. 2025년부터 피너 게일과 연정'),('fg','통일아일랜드당(피너 게일)','당·국가','중도우파'),('martin','미할 마틴','정관계','총리(2020~2022, 2025~)'),
('oleary','마이클 오리어리','정관계','라이언에어 CEO')]
SRC={'w_stripe':('위키백과, 스트라이프',W+'Stripe,_Inc.'),'w_coll':('위키백과, 패트릭 콜리슨',W+'Patrick_Collison'),'w_dunnes':('위키백과, 더니스 스토어스',W+'Dunnes_Stores'),'w_dob':('위키백과, 데니스 오브라이언',W+"Denis_O%27Brien"),
'w_mor':('위키백과, 모리아티 재판소',W+'Moriarty_Tribunal'),'w_ptsb':('위키백과, 퍼머넌트 TSB',W+'Permanent_TSB'),'w_martin':('위키백과, 미할 마틴',W+'Miche%C3%A1l_Martin'),'w_kingspan':('위키백과, 킹스팬',W+'Kingspan_Group'),'w_smurfit':('위키백과, 스머핏 카파',W+'Smurfit_Kappa'),'w_ryan':('위키백과, 라이언에어',W+'Ryanair')}
REL=[('f01','family','collison','패트릭 콜리슨','collison','존 콜리슨','w_coll','형제. 2010년 스트라이프 공동 창업',None),('f02','family','dunne','故 벤 더니','dunne','마거릿 헤퍼넌','w_dunnes','부녀. 아버지가 더니스 스토어스 창업',None),
('f03','family','smurfit','故 마이클 스머핏 경','smurfit','토니 스머핏','w_smurfit','부자. 토니 스머핏이 스머핏 웨스트록 CEO',None),('f04','family','murtagh','유진 머타','murtagh','진 머타','w_kingspan','부자. 아버지가 킹스팬 창업, 아들이 CEO',None),
('o01','org','obrien','데니스 오브라이언','govt','','w_mor','모리아티 재판소(2011)가 1990년대 이동통신 면허 과정에 장관의 부당한 개입이 있었다고 결론. 오브라이언은 부인',None),
('pt01','party','martin','미할 마틴','govt','','w_martin','총리(2025.1~)',None),('pt02','party','martin','미할 마틴','ff','','w_martin','공화당 대표',None),('o02','org','state','','govt','','w_ptsb','정부가 퍼머넌트 TSB 약 57%를 보유',None)]
PROF={'collison:패트릭 콜리슨':('스트라이프 CEO',['스트라이프 지분(형제 합쳐 상당 부분)'],'w_coll'),'obrien:데니스 오브라이언':('디지셀 창업자',['디지셀·커뮤니코프'],'w_dob'),'oleary:마이클 오리어리':('라이언에어 CEO',['라이언에어 약 4%'],'w_ryan')}
OWN=[('콜리슨 형제','collison',None,None,'스트라이프(비상장)'),('더니 가문','dunne',None,None,'더니스 스토어스'),('데니스 오브라이언','obrien',None,None,'디지셀·커뮤니코프'),('머타 가문','murtagh',None,None,'킹스팬')]
HOLD={'h_govt':('아일랜드 정부','public','state'),'h_mur':('유진 머타','person','murtagh')}
STK=[('h_govt','PTSB.IR',57),('ie_kerryco','KRZ.IR',11),('ie_glanco','GL9.IR',11),('h_mur','KRX.IR',15)]
SITE=site(['collison','obrien'],'아일랜드엔 정부가 지정한 기업집단 명단이 없어요. 창업 가문(콜리슨·더니·머타·스머핏), 협동조합, 국가 기준으로 묶었어요.',
 '시가총액 상위는 액센츄어·CRH처럼 본사만 아일랜드에 둔 다국적 기업이에요.','총리와 재계의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '콜리슨 형제의 스트라이프, 헤퍼넌 가문의 더니스 같은 큰 회사는 비상장이에요.','마틴 총리(공화당)와 오브라이언 관련 재판소 결론을 넣었어요.',
 '정부가 퍼머넌트 TSB 약 57%, 유진 머타가 킹스팬 약 15%를 가져요. 협동조합이 케리·글랜비아 약 11%씩을 가져요.')
FEAT='<li><b>법인세 본사:</b> 12.5% 법인세로 다국적 기업 본사가 몰려 있어요.</li><li><b>협동조합 기업:</b> 농민 협동조합이 케리·글랜비아를 키웠어요.</li>'
POL='공개 자료로 확인한 직책과 공식 재판소 결론만 넣었어요. 마틴 총리와 모리아티 재판소예요.'
