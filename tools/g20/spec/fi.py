import sys;sys.path.insert(0,'/home/user/tools/g20/spec')
from _common import *
META=meta('fi','핀란드','FIN','FINLAND',60.17,24.94,'헬싱키','HEL','https://stockanalysis.com/list/largest-companies-in-finland/','핀란드 경제는 누가 쥐고 있을까',190,None)
MINCAP=0
KO={'NDA.FI.HE':('노르디아 은행',F),'NOKIA.HE':('노키아',TEL),'KNEBV.HE':('코네(엘리베이터)',B),'SAMPO.HE':('삼포 보험',F),'FORTUM.HE':('포르툼',P_),'NESTE.HE':('네스테',E),'AS':('아머 스포츠',C),'WRT1V.HE':('바르질라',S_),
'ORNBV.HE':('오리온 제약',H),'METSO.HE':('메초',B),'KESKOB.HE':('케스코',C),'UPM.HE':('UPM',E),'KCR.HE':('코네크레인스',B),'STERV.HE':('스토라엔소',E),'ELISA.HE':('엘리사',TEL),'VALMT.HE':('발멧',B),'HUH1V.HE':('후타마키',C),
'KEMIRA.HE':('케미라',E),'TIETO.HE':('티에토',I),'TYRES.HE':('노키안 타이어',A),'OUT1V.HE':('오우토쿰푸',E),'SANOMA.HE':('사노마',M_),'FIA1S.HE':('핀에어',T_),'METSB.HE':('메차 보드',E),'FSKRS.HE':('피스카스',C)}
UNLISTED=[('fi_solidium','Solidium','솔리디움(국가 투자회사)',X,'정부 100% 투자회사. 상장사 지분 관리','state'),('fi_hc','Holding Manutas (Herlin family)','헤를린 가문 지주(홀딩 마누타스)',X,'코네 의결권 과반','herlin'),
('fi_supercell','Supercell','슈퍼셀',I,'모바일 게임사. 텐센트 약 80%','tencent'),('fi_metsaliitto','Metsäliitto','메차리토 협동조합',E,'산림 소유자 협동조합. 메차 그룹 모회사','metsa')]
GROUPS=[('state','국가(솔리디움 등)','핀란드 정부',P_,True,['FORTUM.HE','NESTE.HE','FIA1S.HE','fi_solidium','ELISA.HE','KEMIRA.HE']),('herlin','헤를린 가문(코네)','안티 헤를린',B,False,['KNEBV.HE','KCR.HE','fi_hc']),
('wallenberg','발렌베리 가문(스웨덴)','인베스터 AB',X,False,['WRT1V.HE']),('anta','안타(중국)','딩스중',C,False,['AS']),('metsa','메차 그룹','메차리토 협동조합',E,False,['METSB.HE','fi_metsaliitto']),('tencent','텐센트(중국)','텐센트',I,False,['fi_supercell']),
('ahlstrom','알스트룀 가문','알스트룀 가문',X,False,['FSKRS.HE'])]
ENT=[('govt','총리·내각','당·국가','핀란드 총리와 장관'),('president','대통령','당·국가','외교·안보를 맡는 국가원수'),('ncp','국민연합당','당·국가','중도우파. 2023년부터 집권'),('orpo','페테리 오르포','정관계','총리(2023~)'),('stubb','알렉산데르 스투브','정관계','대통령(2024~)')]
SRC={'w_sol':('위키백과, 솔리디움',W+'Solidium'),'w_fortum':('위키백과, 포르툼',W+'Fortum'),'w_neste':('위키백과, 네스테',W+'Neste'),'w_kone':('위키백과, 코네',W+'Kone'),'w_herlin':('위키백과, 안티 헤를린',W+'Antti_Herlin'),
'w_amer':('위키백과, 아머 스포츠',W+'Amer_Sports'),'w_super':('위키백과, 슈퍼셀',W+'Supercell_(video_game_company)'),'w_orpo':('위키백과, 페테리 오르포',W+'Petteri_Orpo'),'w_stubb':('위키백과, 알렉산데르 스투브',W+'Alexander_Stubb'),'w_wart':('위키백과, 바르질라',W+'W%C3%A4rtsil%C3%A4'),'w_finnair':('위키백과, 핀에어',W+'Finnair')}
REL=[('f01','family','herlin','故 페카 헤를린','herlin','안티 헤를린','w_herlin','부자. 4대째 코네를 이끔',None),('pt01','party','orpo','페테리 오르포','govt','','w_orpo','총리(2023~)',None),('pt02','party','orpo','페테리 오르포','ncp','','w_orpo','국민연합당 대표',None),
('pt03','party','stubb','알렉산데르 스투브','president','','w_stubb','대통령(2024~). 국민연합당 출신 전 총리',None),('o01','org','state','','govt','','w_fortum','정부가 포르툼 약 51%, 네스테 약 44%, 핀에어 약 56%를 보유',None)]
PROF={'herlin:안티 헤를린':('코네 이사회 의장',['코네 의결권 과반(홀딩 마누타스 경유)'],'w_herlin')}
OWN=[('헤를린 가문','herlin',None,None,'코네·코네크레인스')]
HOLD={'h_govt':('핀란드 정부','public','state'),'h_inv':('인베스터 AB(스웨덴)','holdco','wallenberg'),'h_anta':('안타 스포츠(중국)','holdco','anta'),'h_tencent':('텐센트(중국)','holdco','tencent')}
STK=[('h_govt','FORTUM.HE',51),('h_govt','NESTE.HE',44),('h_govt','FIA1S.HE',56),('fi_solidium','ELISA.HE',10),('fi_solidium','KEMIRA.HE',10),('fi_hc','KNEBV.HE',22),('h_inv','WRT1V.HE',17),('h_anta','AS',37),('h_tencent','fi_supercell',80)]
SITE=site(['state','herlin'],'핀란드엔 정부가 지정한 기업집단 명단이 없어요. 국가(솔리디움 포함), 지배 가문(헤를린), 외국 대주주(발렌베리·안타·텐센트) 기준으로 묶었어요.',
 '국가가 포르툼·네스테·핀에어의 최대주주예요.','대통령·총리와 기업의 연결. 원이 클수록 연결이 많고, 누르면 지도에서 열려요.',
 '헤를린 가문이 4대째 코네를 이끌어요. 아머 스포츠는 중국 안타가, 슈퍼셀은 텐센트가 대주주예요.','오르포 총리와 스투브 대통령(국민연합당)을 넣었어요.',
 '정부가 포르툼 약 51%, 핀에어 약 56%, 네스테 약 44%를 가져요. 스웨덴 인베스터 AB가 바르질라 약 17%, 안타가 아머 스포츠 약 37%를 가져요.')
FEAT='<li><b>국가 지분:</b> 국가 투자회사 솔리디움이 상장사 지분을 관리해요.</li><li><b>스웨덴 자본:</b> 발렌베리 가문이 바르질라·노르디아 등에 오래 투자했어요.</li>'
POL='공개 자료로 확인한 직책만 넣었어요. 오르포 총리와 스투브 대통령이에요.'
