import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('pa','파나마','PAN','PANAMA',8.98,-79.52,'파나마시티','BVPA','https://stockanalysis.com/stocks/cpa/','파나마의 돈과 권력은 어디로 흐를까',1,None,' 파나마는 대형 상장사가 거의 없어 코파 홀딩스(뉴욕 상장)와 비상장 주요 기관을 넣음.')
META['defmk']='USL'
MINCAP=0
KO={'CPA':('코파 홀딩스(코파 항공)',T_)}
UNLISTED=[('pa_acp','Panama Canal Authority','파나마운하청(ACP)',T_,'국가 소유. 운하 통행료가 국가 재정의 큰 몫','state'),('pa_bg','Banco General','방코 헤네랄',F,'파나마 최대 민간 은행(그루포 피난시에로 BG)','motta'),
('pa_motta','Grupo Motta','모타 그룹',X,'모타 가문 투자 그룹. 코파 홀딩스 대주주','motta'),('pa_mossack','Mossack Fonseca','모색 폰세카(2018 폐업)',F,'역외회사 설립 법률회사. 2016년 파나마 페이퍼스 유출의 출처','mossack'),
('pa_bnp','Banco Nacional de Panamá','파나마 국립은행',F,'국영 은행','state'),('pa_colon','Colón Free Zone','콜론 자유무역지대',T_,'세계 최대급 자유무역지대','state')]
GROUPS=[('motta','모타 가문','스탠리 모타',T_,False,['CPA','pa_motta','pa_bg']),('state','국가(운하청 등)','파나마 정부',T_,True,['pa_acp','pa_bnp','pa_colon']),('mossack','모색 폰세카(법률회사)','위르겐 모색·라몬 폰세카',F,False,['pa_mossack'])]
ENT=[('govt','대통령·내각','당·국가','파나마 대통령과 장관'),('mulino','호세 라울 물리노','정관계','대통령(2024~). 마르티넬리 전 대통령의 지지로 당선'),('martinelli','마르티넬리 집안','정관계','리카르도 마르티넬리(대통령 2009~2014). 슈퍼마켓 체인 수퍼99 창업자. 돈세탁 유죄 판결'),
('fonseca','라몬 폰세카 모라','정관계','모색 폰세카 공동 창업자, 전 바렐라 대통령 고문·파나메냐당 대표'),('varela','후안 카를로스 바렐라','정관계','대통령(2014~2019). 럼주 회사 바렐라 에르마노스 가문')]
SRC={'w_mf':('위키백과, 모색 폰세카',W+'Mossack_Fonseca'),'w_pp':('위키백과, 파나마 페이퍼스',W+'Panama_Papers'),'w_martinelli':('위키백과, 리카르도 마르티넬리',W+'Ricardo_Martinelli'),'w_mulino':('위키백과, 호세 라울 물리노',W+'José_Raúl_Mulino'),
'w_varela':('위키백과, 후안 카를로스 바렐라',W+'Juan_Carlos_Varela'),'w_copa':('위키백과, 코파 홀딩스',W+'Copa_Holdings'),'w_acp':('위키백과, 파나마운하청',W+'Panama_Canal_Authority')}
REL=[('pt01','party','mulino','호세 라울 물리노','govt','','w_mulino','대통령(2024.7~)',None),('pt02','party','martinelli','리카르도 마르티넬리','govt','','w_martinelli','대통령(2009~2014)',None),('pt03','party','varela','후안 카를로스 바렐라','govt','','w_varela','대통령(2014~2019)',None),
('p01','partner','mulino','호세 라울 물리노','martinelli','리카르도 마르티넬리','w_mulino','마르티넬리 정부 안보장관. 마르티넬리가 출마 자격을 잃자 대신 후보가 됨',None),('o01','org','fonseca','라몬 폰세카 모라','mossack','라몬 폰세카 모라','w_mf','모색 폰세카 공동 창업',None),
('o02','org','mossack','위르겐 모색','mossack','라몬 폰세카 모라','w_mf','1977~1986년 함께 회사 설립',None),('o03','org','state','','govt','','w_acp','파나마운하청은 헌법상 독립 국가 기관',None)]
PROF={'mossack:위르겐 모색':('모색 폰세카 공동 창업자',[],'w_mf'),'martinelli:리카르도 마르티넬리':('전 대통령, 수퍼99 창업자',[],'w_martinelli'),'motta:스탠리 모타':('코파 홀딩스 회장, 모타 그룹',[],'w_copa')}
OWN=[('모타 가문','motta',None,None,'코파 홀딩스·방코 헤네랄')]
HOLD={'h_govt':('파나마 정부','public','state')}
STK=[('h_govt','pa_acp',100)]
SITE=site(['mossack','martinelli'],'파나마엔 대형 상장사가 거의 없어요. 모타 가문, 국가(운하청), 파나마 페이퍼스의 출처인 법률회사 모색 폰세카를 묶었어요.',
 '파나마는 역외회사 설립 중심지라 회사 수보다 법인 등록과 유출 문서 연결이 더 중요해요.','대통령·법률회사·역외 유출 문서의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '파나마 페이퍼스는 법률회사 모색 폰세카에서 유출됐고, 공동 창업자 라몬 폰세카는 바렐라 대통령의 고문이었어요.','물리노·마르티넬리·바렐라 대통령과 폰세카를 넣었어요.',
 '파나마운하청은 국가 소유예요. 모타 가문이 코파 홀딩스와 방코 헤네랄의 대주주예요.')
FEAT='<li><b>역외회사 중심지:</b> 2016년 파나마 페이퍼스로 모색 폰세카가 만든 역외회사 21만여 곳이 드러났어요.</li><li><b>운하 경제:</b> 파나마운하 통행료가 국가 수입의 큰 몫이에요.</li>'
POL='공개 자료로 확인한 직책과 관계만 넣었어요. 물리노·마르티넬리·바렐라 대통령과 모색 폰세카 공동 창업자예요.'
