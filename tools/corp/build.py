# 기업 간 관계지도 데이터: data/corp/corp.json
# 1) 나라별 stakes.json에서 회사·지주회사·재단→회사 지분(사람 제외)  2) curated.py 공개 자료 연결
# 3) 상호출자(서로 지분), 순환출자(A→B→C→A) 표시
import json,os,sys,statistics,collections
ROOT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/powermap'
D=ROOT+'/data'
sys.path.insert(0,os.path.dirname(__file__));from curated import R
CC=[c['id'] for c in json.load(open(D+'/countries.json'))['countries'] if c['id']!='world']
CN={c['id']:c for c in json.load(open(D+'/countries.json'))['countries']}
NM=json.load(open(D+'/i18n/names.json'))
W={c['id']:c for c in json.load(open(D+'/world/companies.json'))['companies']}
nodes={};edges=[];SRC={}
def en(cc,name,ja=None):return (NM.get(cc,{}) or {}).get(name) or ja or name
comp={}
for cc in CC:
    try:C=json.load(open(f'{D}/{cc}/companies.json'))['companies']
    except Exception:continue
    rs=[W[cc+'_'+c['id']]['mcapE']/c['mcapE'] for c in C if cc+'_'+c['id'] in W and c.get('mcapE')]
    f=statistics.median(rs) if rs else None
    for c in C:comp[cc+'_'+c['id']]=(cc,c,f)
def addc(nid):
    if nid in nodes:return True
    if nid not in comp:return False
    cc,c,f=comp[nid];usd=round(c['mcapE']*f,1) if f and c.get('mcapE') else None
    nodes[nid]=[nid,cc,c['name'],en(cc,c['name'],c.get('ja')),usd,(cc+'_'+c['group']) if c.get('group') else '',c.get('industry',''),'c']
    return True
def addh(cc,hid,h):
    nid=cc+'_'+hid
    if nid not in nodes:nodes[nid]=[nid,cc,h['name'],en(cc,h['name'],h.get('ja')),None,(cc+'_'+h['group']) if h.get('group') else '','',h.get('kind','holdco')[0]]
    return nid
for cc in CC:
    try:S=json.load(open(f'{D}/{cc}/stakes.json'))
    except Exception:continue
    if not isinstance(S,dict):continue
    H=S.get('holders') or {}
    try:PS=json.load(open(f'{D}/{cc}/sources.json'));PS=PS.get('sources',PS)
    except Exception:PS={}
    if isinstance(PS,list):PS={x.get('id'):x for x in PS if isinstance(x,dict)}
    if S.get('source'):SRC['stk:'+cc]=[S['source'].get('name',''),S['source'].get('url','')]
    for s in S.get('stakes',[]):
        a,b=s.get('from',''),s.get('to','')
        if a.startswith('P|'):continue
        if not addc(cc+'_'+b):continue
        if cc+'_'+a in comp:addc(cc+'_'+a);na=cc+'_'+a
        elif a in H and H[a].get('kind')!='person':na=addh(cc,a,H[a])
        else:continue
        k='stk:'+cc
        if s.get('src') and isinstance(PS,dict) and isinstance(PS.get(s['src']),dict):
            k=f"s:{cc}:{s['src']}";SRC[k]=[PS[s['src']].get('name',''),PS[s['src']].get('url','')]
        edges.append([na,cc+'_'+b,'stake',s.get('pct'),s.get('asof',''),k,s.get('note',''),0])
# 공개 자료 연결
def ref(x):
    if x.startswith('x:'):
        e,k=x[2:].split('|');nid='x_'+''.join(ch for ch in e.lower() if ch.isalnum())
        nodes.setdefault(nid,[nid,'x',k,e,None,'','','x']);return nid
    cc,i=x.split(':');nid=cc+'_'+i
    if not addc(nid):raise SystemExit('없는 회사 '+x)
    return nid
for t,a,b,note,wt,kw in R:
    na,nb=ref(a),ref(b);k='w:'+wt
    SRC[k]=[wt+' (Wikipedia)','https://en.wikipedia.org/wiki/'+wt.replace(' ','_')]
    edges.append([na,nb,t,None,'공개 자료',k,note,1])
# 중복 합치기(같은 a,b,type은 최신 하나)
seen={};E=[]
for e in edges:
    key=(e[0],e[1],e[2])
    if key in seen:continue
    seen[key]=1;E.append(e)
# 상호출자
st={(e[0],e[1]) for e in E if e[2]=='stake'}
cross=sorted({tuple(sorted(p)) for p in st if (p[1],p[0]) in st})
for e in E:
    if e[2]=='stake' and (e[1],e[0]) in st:e[2]='cross'
# 순환출자(같은 나라, 회사끼리, 3단계)
out=collections.defaultdict(set)
for a,b in st:
    if nodes[a][7]=='c' and nodes[b][7]=='c' and nodes[a][1]==nodes[b][1]:out[a].add(b)
cyc=set()
for a in out:
    for b in out[a]:
        for c in out.get(b,()):
            if c!=a and a in out.get(c,()):
                cyc.add(tuple(sorted((a,b,c))))
xb=sum(1 for e in E if nodes[e[0]][1]!=nodes[e[1]][1])
G={}
for cc in CC:
    try:
        for g in json.load(open(f'{D}/{cc}/entities.json')).get('entities',[]):
            if g.get('type') in ('group','family',None) and g.get('id'):G[cc+'_'+g['id']]=g.get('name','')
    except Exception:pass
used={n[5] for n in nodes.values() if n[5]}
out={'_doc':'기업 간 관계: 지분(나라별 공시 자료)·합작·공급·제휴(공개 자료). 사람 지분은 빼고 회사·지주회사·재단·국가기관만.',
 'asOf':'2026-12-30','nodes':list(nodes.values()),'edges':E,'cross':cross,'cycles':sorted(cyc),'groups':{g:G[g] for g in used if g in G},
 'countries':{c:[CN[c]['name'],CN[c].get('iso3','')] for c in {n[1] for n in nodes.values()} if c in CN},'sources':SRC,
 'stats':{'nodes':len(nodes),'edges':len(E),'cross':len(cross),'cycles':len(cyc),'xborder':xb,'curated':sum(e[7] for e in E)}}
os.makedirs(D+'/corp',exist_ok=True)
json.dump(out,open(D+'/corp/corp.json','w'),ensure_ascii=False,separators=(',',':'))
print(out['stats'],os.path.getsize(D+'/corp/corp.json'))
