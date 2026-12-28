# 회장님 요청(12-28): 베트남 회사 다양하게. build.py·ent.py·amp.py 뒤에 실행(멱등).
import json
D='/home/user/site/data/vn/'
VW='https://vi.wikipedia.org/wiki/';W='https://en.wikipedia.org/wiki/'
UNL=[('vn_brg','BRG Group','BRG 그룹','지주·종합','brg','응우옌티응아가 세운 부동산·골프·유통 그룹. 동남아은행(SeABank) 계열. 비상장'),
('vn_th','TH Group','TH 그룹(TH 트루밀크)','소비재·식품','th','타이흐엉이 세운 우유·식품 그룹. 타이흐엉은 TH 전략위원회 의장이자 박아은행 대표. 비상장'),
('vn_vnpt','VNPT','VNPT(베트남우정통신)','통신','state','국영 통신 그룹. 비상장'),('vn_mobifone','MobiFone','모비폰','통신','state','국영 이동통신사. 비상장'),
('vn_vtphat','Van Thinh Phat Group','반틴팟 그룹','건설·기계','vtphat','쯔엉미란의 부동산 그룹. 2022년 사이공상업은행(SCB) 횡령 사건으로 해체 수순'),
('vn_scb','Saigon Commercial Bank (SCB)','사이공상업은행(SCB)','금융','vtphat','반틴팟이 사실상 지배했던 은행. 2022년부터 중앙은행 특별 관리'),
('vn_thp','Tan Hiep Phat','떤히엡팟(음료)','소비재·식품','thp','쩐뀌타인 가문의 음료 회사(티엔 녹차 등). 비상장'),
('vn_flc','FLC Group','FLC 그룹','건설·기계','flc','찐반뀌옛의 부동산·리조트 그룹. 뱀부항공을 세움')]
GR=[('brg','BRG 그룹','응우옌티응아(Nguyễn Thị Nga)','지주·종합',['vSSB','vn_brg']),('th','TH 그룹','타이흐엉(Thái Hương)','소비재·식품',['vBAB','vn_th']),('nova','노바 그룹','부이타인년(Bùi Thành Nhơn)','건설·기계',['vNVL']),
('vtphat','반틴팟 그룹','쯔엉미란(Trương Mỹ Lan)','건설·기계',['vn_vtphat','vn_scb']),('thp','떤히엡팟','쩐뀌타인(Trần Quí Thanh)','소비재·식품',['vn_thp']),('flc','FLC 그룹','찐반뀌옛(Trịnh Văn Quyết)','건설·기계',['vn_flc'])]
ENT=[('lohoi','반부패 운동("불타는 화로")','정관계','응우옌푸쫑 전 총비서가 이끈 반부패 운동. 기업인·고위 관료 다수가 기소됨')]
SRC=[('vi_brg','위키백과(베트남어), BRG 그룹',VW+'T%E1%BA%ADp_%C4%91o%C3%A0n_BRG'),('vi_nga','위키백과(베트남어), 응우옌티응아',VW+'Nguy%E1%BB%85n_Th%E1%BB%8B_Nga_(doanh_nh%C3%A2n)'),('vi_th','위키백과(베트남어), 타이흐엉',VW+'Th%C3%A1i_H%C6%B0%C6%A1ng'),
('w_tml','위키백과, 쯔엉미란',W+'Tr%C6%B0%C6%A1ng_M%E1%BB%B9_Lan'),('w_scb','위키백과, 사이공상업은행',W+'Sai_Gon_Joint_Stock_Commercial_Bank'),('vi_thp','위키백과(베트남어), 떤히엡팟',VW+'T%C3%A2n_Hi%E1%BB%87p_Ph%C3%A1t'),
('vi_tvq','위키백과(베트남어), 찐반뀌옛',VW+'Tr%E1%BB%8Bnh_V%C4%83n_Quy%E1%BA%BFt'),('vi_bthn','위키백과(베트남어), 부이타인년',VW+'B%C3%B9i_Th%C3%A0nh_Nh%C6%A1n'),('vi_lo','위키백과(베트남어), 불타는 화로 운동',VW+'Chi%E1%BA%BFn_d%E1%BB%8Bch_%C4%91%E1%BB%91t_l%C3%B2'),
('w_vnpt','위키백과, VNPT',W+'Vietnam_Posts_and_Telecommunications_Group'),('w_mobi','위키백과, 모비폰',W+'MobiFone')]
REL=[('x01','family','brg','응우옌티응아(Nguyễn Thị Nga)','brg','레투투이(Lê Thu Thủy)','vi_nga','모녀. 딸이 2018년 SeABank 대표가 됨',None),('x02','family','brg','응우옌티응아(Nguyễn Thị Nga)','brg','레뚜언아인(Lê Tuấn Anh)','vi_nga','모자. 아들은 SeABank 부회장(2018~)',None),
('x04','org','vtphat','쯔엉미란(Trương Mỹ Lan)','lohoi','','w_tml','SCB 횡령(약 125억 달러)으로 2024년 4월 사형 선고. 2025년 횡령죄 사형 폐지로 무기징역으로 감형',None),
('x05','org','thp','쩐뀌타인(Trần Quí Thanh)','lohoi','','vi_thp','2024년 4월 쩐뀌타인과 두 딸이 공안부에 체포됨',None),('x06','org','flc','찐반뀌옛(Trịnh Văn Quyết)','lohoi','','vi_tvq','주가 조작·사기로 2024년 8월 1심 징역 21년, 2025년 6월 항소심',None),
('x07','org','lohoi','','cpv','','vi_lo','공산당 반부패 운동. 2024년 응우옌푸쫑 사망 뒤에도 이어짐',None)]
C=json.load(open(D+'companies.json'));L=[c for c in C['companies'] if c['id'] not in {u[0] for u in UNL}]
gm={m:g[0] for g in GR for m in g[4]}
for c in L:
    if c['id'] in gm: c['group']=gm[c['id']]
for i,ja,k,ind,g,note in UNL: L.append(dict(id=i,ja=ja,name=k,market='UNLISTED',mcapE=0,mcap='비상장',industry=ind,note=note,asof='회사 공시·보도',group=g))
C['companies']=L;json.dump(C,open(D+'companies.json','w'),ensure_ascii=False,separators=(',',':'))
G=json.load(open(D+'groups2026.json'));ids={g[0] for g in GR};G['groups']=[g for g in G['groups'] if g['id'] not in ids]
n=len(G['groups'])
for j,(i,nm,ow,sec,ms) in enumerate(GR):
    cap=sum(c['mcapE'] for c in L if c.get('group')==i)
    G['groups'].append({"id":i,"rank":n+j+1,"name":nm,"owner":ow,"ownerCorp":False,"affiliates":len(ms),"assets":None,"sector":sec,"cap":None})
G['totals']['groups']=len(G['groups']);json.dump(G,open(D+'groups2026.json','w'),ensure_ascii=False,indent=0)
E=json.load(open(D+'entities.json'));E['entities']=[e for e in E['entities'] if e['id']!='lohoi']
for i,n_,s,note in ENT:E['entities'].append({"id":i,"name":n_,"kind":"family","sector":s,"count":None,"note":note,"pol":True})
json.dump(E,open(D+'entities.json','w'),ensure_ascii=False,indent=1)
R=json.load(open(D+'relations.json'));R['relations']=[r for r in R['relations'] if not r['id'].startswith('x0')]
for i,ty,a,ap,b,bp,src,note,st in REL:R['relations'].append({"id":i,"type":ty,"a":{"entity":a,"person":ap},"b":{"entity":b,"person":bp},"status":st or "current","source":src,"note":note})
json.dump(R,open(D+'relations.json','w'),ensure_ascii=False,indent=1)
S=json.load(open(D+'sources.json'));k={s[0] for s in SRC};S['sources']=[s for s in S['sources'] if s['id'] not in k]+[{"id":a,"name":b,"url":c} for a,b,c in SRC]
json.dump(S,open(D+'sources.json','w'),ensure_ascii=False,indent=1)
print(len(L),len(G['groups']),len(R['relations']))
