import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('fj','피지','FJI','FIJI',-18.14,178.44,'수바','SPSE','https://en.wikipedia.org/wiki/South_Pacific_Stock_Exchange','피지 경제는 누가 쥐고 있을까',0,None,' 피지 증권거래소(SPSE) 상장사는 모두 작아 비상장 주요 기관 위주로 넣음.')
MINCAP=0
KO={}
UNLISTED=[('fj_fnpf','Fiji National Provident Fund','피지 국민연금(FNPF)',F,'국가 연금기금. 통신·호텔·전력 지분 다수','state'),('fj_airways','Fiji Airways','피지항공',T_,'정부 약 51%, 콴타스 약 46%','state'),('fj_efl','Energy Fiji Limited','에너지 피지(EFL)',P_,'전력 회사. 정부·FNPF·일본 간사이전력 공동 소유','state'),
('fj_fsc','Fiji Sugar Corporation','피지 설탕공사',C,'국가 소유 설탕 회사','state'),('fj_ath','Amalgamated Telecom Holdings','아말가메이티드 텔레콤(ATH)',TEL,'SPSE 상장 통신 지주회사. FNPF가 대주주','state'),('fj_rbf','Reserve Bank of Fiji','피지 준비은행',F,'중앙은행','state'),
('fj_tappoo','Tappoo Group','타푸 그룹',C,'인도계 가문 유통 그룹','tappoo'),('fj_motibhai','Motibhai Group','모티바이 그룹',C,'인도계 가문 유통·무역 그룹','motibhai')]
GROUPS=[('state','국가(FNPF·국영기업)','피지 정부',F,True,['fj_fnpf','fj_airways','fj_efl','fj_fsc','fj_ath','fj_rbf']),('tappoo','타푸 가문','타푸 가문',C,False,['fj_tappoo']),('motibhai','모티바이 가문','모티바이 가문',C,False,['fj_motibhai'])]
ENT=[('govt','총리·내각','당·국가','피지 총리와 장관'),('rabuka','시티베니 라부카','정관계','총리(1992~1999, 2022~). 1987년 두 차례 쿠데타 주도'),('bainimarama','프랭크 바이니마라마','정관계','총리(2007~2022). 2006년 쿠데타 주도')]
SRC={'w_fnpf':('위키백과, 피지 국민연금',W+'Fiji_National_Provident_Fund'),'w_fa':('위키백과, 피지항공',W+'Fiji_Airways'),'w_rabuka':('위키백과, 시티베니 라부카',W+'Sitiveni_Rabuka'),'w_bai':('위키백과, 프랭크 바이니마라마',W+'Frank_Bainimarama'),'w_spse':('위키백과, 남태평양 증권거래소',W+'South_Pacific_Stock_Exchange')}
REL=[('pt01','party','rabuka','시티베니 라부카','govt','','w_rabuka','총리(2022.12~)',None),('pt02','party','bainimarama','프랭크 바이니마라마','govt','','w_bai','총리(2007~2022)',None),('o01','org','state','','govt','','w_fnpf','FNPF는 정부가 이사를 임명하는 국가 연금기금',None)]
PROF={'rabuka:시티베니 라부카':('총리',[],'w_rabuka')}
OWN=[]
HOLD={'h_govt':('피지 정부','public','state'),'h_qantas':('콴타스(호주)','holdco',None)}
STK=[('h_govt','fj_airways',51),('h_qantas','fj_airways',46)]
SITE=site(['state','rabuka'],'피지엔 대형 상장사가 없어요. 국가 연금기금 FNPF와 국영기업, 인도계 유통 가문 기준으로 묶었어요.',
 '국가 연금기금 FNPF가 통신·호텔·전력 지분을 가장 많이 가져요.','국영기업과 총리의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '라부카 총리와 바이니마라마 전 총리는 모두 쿠데타를 이끈 군인 출신이에요.','라부카·바이니마라마 총리를 넣었어요.',
 '정부가 피지항공 약 51%, 호주 콴타스가 약 46%를 가져요.')
FEAT='<li><b>국가 연금기금 중심:</b> 상장사가 작아서 FNPF가 사실상 최대 투자자예요.</li><li><b>쿠데타 정치:</b> 1987·2000·2006년 쿠데타가 있었어요.</li>'
POL='공개 자료로 확인한 직책만 넣었어요. 라부카 총리와 바이니마라마 전 총리예요.'
