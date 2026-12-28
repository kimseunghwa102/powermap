import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('cr','코스타리카','CRI','COSTA RICA',9.93,-84.08,'산호세','BNV','https://en.wikipedia.org/wiki/Bolsa_Nacional_de_Valores','코스타리카 경제는 누가 쥐고 있을까',0,None,' 코스타리카 증권거래소(BNV) 주식 시장이 작아 비상장 주요 기관 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('cr_ice','Instituto Costarricense de Electricidad','ICE(국영 전력·통신)',P_,'국가 100% 전력·통신','state'),('cr_bn','Banco Nacional de Costa Rica','코스타리카 국립은행',F,'국영 최대 은행','state'),('cr_bcr','Banco de Costa Rica','코스타리카 은행',F,'국영 은행','state'),
('cr_ins','Instituto Nacional de Seguros','국립보험공사(INS)',F,'국영 보험','state'),('cr_recope','RECOPE','레코페(국영 석유)',E,'국영 석유 수입·정제','state'),('cr_fifco','Florida Ice and Farm (FIFCO)','피프코',C,'BNV 상장. 2025년 음료 사업을 하이네켄에 매각','fifco'),
('cr_dospinos','Dos Pinos','도스 피노스',C,'낙농 협동조합','dospinos'),('cr_purdy','Grupo Purdy','그루포 푸르디',A,'푸르디 가문 자동차 유통(토요타)','purdy')]
GROUPS=[('state','국가','코스타리카 정부',P_,True,['cr_ice','cr_bn','cr_bcr','cr_ins','cr_recope']),('fifco','피프코','피프코',C,False,['cr_fifco']),('dospinos','도스 피노스 협동조합','도스 피노스',C,False,['cr_dospinos']),('purdy','푸르디 가문','푸르디 가문',A,False,['cr_purdy'])]
ENT=[('govt','대통령·내각','당·국가','코스타리카 대통령과 장관'),('chaves','로드리고 차베스','정관계','대통령(2022~2026)'),('figueres','피게레스 가문','정관계','대통령 2명을 낸 집안'),('arias','오스카르 아리아스','정관계','대통령(1986~1990, 2006~2010). 1987년 노벨 평화상'),('pln','민족해방당(PLN)','당·국가','호세 피게레스가 세운 정당')]
SRC={'w_ice':('위키백과, ICE',W+'Instituto_Costarricense_de_Electricidad'),'w_chaves':('위키백과, 로드리고 차베스',W+'Rodrigo_Chaves_Robles'),'w_jff':('위키백과, 호세 피게레스 페레르',W+'Jos%C3%A9_Figueres_Ferrer'),'w_jmf':('위키백과, 호세 마리아 피게레스',W+'Jos%C3%A9_Mar%C3%ADa_Figueres'),
'w_arias':('위키백과, 오스카르 아리아스',W+'%C3%93scar_Arias'),'w_fifco':('위키백과, 피프코',W+'Florida_Ice_and_Farm_Company'),'w_bnv':('위키백과, BNV',W+'Bolsa_Nacional_de_Valores')}
REL=[('f01','family','figueres','故 호세 피게레스 페레르','figueres','호세 마리아 피게레스','w_jmf','부자. 아버지는 1948년 군대를 없앤 대통령, 아들도 대통령(1994~1998)',None),('pt01','party','figueres','故 호세 피게레스 페레르','pln','','w_jff','민족해방당 창당',None),
('pt02','party','arias','오스카르 아리아스','pln','','w_arias','민족해방당 출신 대통령',None),('pt03','party','chaves','로드리고 차베스','govt','','w_chaves','대통령(2022.5~2026.5)',None),('o01','org','state','','govt','','w_ice','국가가 ICE·국립은행·INS를 100% 보유',None)]
PROF={}
OWN=[('푸르디 가문','purdy',None,None,'그루포 푸르디')]
HOLD={}
STK=[]
SITE=site(['state','figueres'],'코스타리카엔 대형 상장사가 거의 없어요. 국영기업, 협동조합, 가문 기업 기준으로 묶었어요.',
 '전력·통신·은행·보험의 핵심을 국가가 쥐고 있어요.','대통령 집안과 정당의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '피게레스 집안은 아버지와 아들이 모두 대통령이었어요.','차베스 대통령, 피게레스 집안, 아리아스 전 대통령을 넣었어요.',
 '상장사 지분 자료가 거의 없어 국가·가문 소유만 표시했어요.')
FEAT='<li><b>국가 독점 전통:</b> 전력·통신·보험을 오래 국가가 독점했어요.</li><li><b>군대 없는 나라:</b> 1948년 피게레스 정부가 군대를 없앴어요.</li>'
POL='공개 자료로 확인한 직책과 가족 관계만 넣었어요. 차베스·피게레스·아리아스 대통령이에요.'
