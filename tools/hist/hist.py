# 역사적 인물·창업자·정치 가문을 위키데이터 혼인·혈연 기록으로 잇기.
# 입력: raw/all.txt -> conv.py -> /home/user/tools/hist/raw/{cc}.json (t2q, keep[[s,p,o]], L{q:[ko,en,g,dead]}, end{"s|o":"div"}), seeds.py
# 다른 나라 빌드(build.py 등)가 entities/relations를 다시 쓰면 이 스크립트를 다시 돌릴 것.
import json,os,sys,re
sys.path.insert(0,os.path.dirname(__file__));from seeds import S
D='/home/user/site/data/';RAW=os.path.dirname(__file__)+'/raw/'
REL={'P22':'아버지','P25':'어머니','P40':'자녀','P3373':'형제자매','P26':'배우자'}
NAMES={}
HXEN={'hx_royal':'British royal family','hx_qing':'Qing imperial house (Aisin-Gioro)','hx_nguyendyn':'Nguyễn dynasty','hx_savoy':'House of Savoy','hx_braganza':'House of Braganza','hx_romanov':'House of Romanov','hx_saud':'House of Saud','hx_habsburg':'House of Habsburg','hx_hohenzollern':'House of Hohenzollern','hx_joseon':'Joseon royal family / Korean Imperial House','hx_nehru':'Nehru–Gandhi family','hx_soong':'Soong family','hx_soongtw':'Soong family','hx_rong':'Rong family','hx_hcm':'Ho Chi Minh family','hx_ngo':'Ngô family','hx_tunku':'Tunku Abdul Rahman family','hx_daimler':'Daimler & Benz families','hx_sulzberger':'Ochs–Sulzberger family','hx_rothschildus':'Longworth–Whitney families','hx_kochfam':'Koch family','hx_churchill':'Churchill / Spencer-Churchill family','hx_cavendish':'Cavendish family (Dukes of Devonshire)','hx_grosvenor':'Grosvenor family (Dukes of Westminster)','hx_harmsworth':'Harmsworth family (Daily Mail)','hx_astorgb':'Astor family (UK)','hx_vdl':'von der Leyen / Albrecht family','hx_murthy':'Murthy family (Infosys)','hx_shoda':'Shōda family (Nisshin Seifun)','hx_giscard':'Giscard d\'Estaing family','hx_deklerk':'de Klerk family','hx_mulayam':'Mulayam Singh Yadav family','hx_lalu':'Lalu Prasad Yadav family','hx_gusdur':'Wahid family','hx_wanda':'Wang Jianlin family','hx_aleman':'Alemán family','hx_pena':'Peña Nieto family','hx_noah':'Noah family'}
def jo(w,a,b):
    c=w[-1:] if w else ''
    if '가'<=c<='힣':return w+(b if (ord(c)-0xAC00)%28 else a)
    return w+a+'('+b+')'
def strip(n):return re.sub(r'^(故|†)\s*','',n).strip()
tot={}
for cc,groups in S.items():
    f=RAW+cc+'.json'
    if not os.path.exists(f):continue
    R=json.load(open(f));t2q=R['t2q'];L=R['L'];END=R.get('end',{})
    Ej=json.load(open(D+cc+'/entities.json'));Rj=json.load(open(D+cc+'/relations.json'));Sj=json.load(open(D+cc+'/sources.json'))
    Ej['entities']=[e for e in Ej['entities'] if not e.get('hist')]
    Rj['relations']=[r for r in Rj['relations'] if not r.get('hist')]
    Sj['sources']=[s for s in Sj['sources'] if s.get('id')!='wikidata_hx']
    G={g['id'] for g in json.load(open(D+cc+'/groups2026.json')).get('groups',[])}
    EID={e['id'] for e in Ej['entities']}|G
    # 기존 인물: 이름 -> (엔티티, 원래 표기)
    ex={}
    for r in Rj['relations']:
        for s in 'ab':
            n=r[s]['person'];k=strip(n)
            if k and k not in ex:ex[k]=(r[s]['entity'],n)
    have=set()
    for r in Rj['relations']:have.add('|'.join(sorted([strip(r['a']['person']),strip(r['b']['person'])])))
    qent={};newents={}
    for eid,nm,sec,pol,ts in groups:
        for t in ts:
            q=t2q.get(t)
            if q and q not in qent:qent[q]=eid
        if eid not in EID and eid not in newents:newents[eid]=(nm or eid,sec or '정관계',pol)
    keep=R['keep']
    # 혈연으로 엔티티 퍼뜨리기
    adj={}
    for s,p,o in keep:
        adj.setdefault(s,[]).append((o,p));adj.setdefault(o,[]).append((s,p))
    def name(q):
        ko,en,g,dead=L.get(q,['','','',0]);n=ko or en or q
        return n,en,g,dead
    pent={};pname={}
    for q in set(x for e in keep for x in (e[0],e[2]))|set(qent):
        n,en,g,dead=name(q);k=strip(n)
        if k in ex:pent[q],pname[q]=ex[k]
        elif q in qent:pent[q]=qent[q];pname[q]=('故 ' if dead and not n.startswith('故') else '')+n
        else:pname[q]=('故 ' if dead and not n.startswith('故') else '')+n
        if en and pname[q]!=en:NAMES.setdefault(cc,{})[pname[q]]=('† ' if dead else '')+en
    for _ in range(6):
        for q in list(pname):
            if q in pent:continue
            blood=[o for o,p in adj.get(q,[]) if p!='P26' and o in pent];sp=[o for o,p in adj.get(q,[]) if p=='P26' and o in pent]
            if blood:pent[q]=pent[blood[0]]
    for q in list(pname):
        if q not in pent:
            sp=[o for o,p in adj.get(q,[]) if o in pent]
            if sp:pent[q]=pent[sp[0]]
    out=[];n=0;used=set()
    for s,p,o in keep:
        if s not in pent or o not in pent:continue
        a,b=pname[s],pname[o];k='|'.join(sorted([strip(a),strip(b)]))
        if k in have or s==o:continue
        if re.match(r'^Q\d+$',strip(a)) or re.match(r'^Q\d+$',strip(b)):continue
        have.add(k)
        t='marriage' if p=='P26' else 'family'
        _,_,g,_=name(o);w=REL[p]
        if p=='P40':w={'m':'아들','f':'딸'}.get(g,'자녀')
        if p=='P26':note=f"{jo(strip(a),'와','과')} {jo(strip(b),'는','은')} 부부"
        elif p=='P3373':note=f"{jo(strip(a),'와','과')} {jo(strip(b),'는','은')} 형제자매"
        else:note=f'{strip(a)}의 {w} {strip(b)}'
        div=END.get(s+'|'+o) or END.get(o+'|'+s)
        n+=1;out.append({'id':f'hx{n:03d}','type':t,'a':{'entity':pent[s],'person':a},'b':{'entity':pent[o],'person':b},'status':'divorced' if div=='div' else 'current','source':'wikidata_hx','note':note+' (위키데이터)','wd':[s,o],'hist':1})
        used.add(pent[s]);used.add(pent[o])
    for eid,(nm,sec,pol) in newents.items():
        if eid in used and not re.search(r'가문|집안|왕실|황실|왕가|왕조',nm):nm=nm+' 가문'
        if eid in used:
            en=HXEN.get(eid)
            if not en:
                t=next(g[4][0] for g in groups if g[0]==eid);t=re.sub(r'\s*\(.*?\)','',t).split(',')[0].strip()
                w=t.split();en=(w[-1] if len(w)>1 and w[-1] not in ('II','III','Jr.','Sr.') else t)+' family'
            NAMES.setdefault(cc,{})[nm]=en
        if eid in used:Ej['entities'].append({'id':eid,'name':nm,'kind':'family','sector':sec,'count':None,'note':'역사 인물·정치 가문(위키데이터 혼인·혈연 기록으로 연결)','pol':bool(pol),'hist':1})
    Rj['relations']+=out
    Sj['sources'].append({'id':'wikidata_hx','name':'위키데이터(Wikidata), 인물 사이의 혼인·부모·자녀·형제 관계 (2026.12.28 조회)','url':'https://www.wikidata.org/'})
    for x,fn in ((Ej,'entities'),(Rj,'relations'),(Sj,'sources')):json.dump(x,open(D+cc+f'/{fn}.json','w'),ensure_ascii=False,indent=1)
    tot[cc]=(len(out),sum(1 for e in newents if e in used))
json.dump(NAMES,open(D+'i18n/hist_names.json','w'),ensure_ascii=False,separators=(',',':'))
for cc,(r,e) in tot.items():print(cc,'관계',r,'새 가문',e)
