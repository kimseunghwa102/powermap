# raw/all.txt(브라우저에서 옮긴 압축본) -> raw/{cc}.json
import json,sys,os,re
sys.path.insert(0,os.path.dirname(__file__));from seeds import S
FIX={'Q7023106':'응우옌신삭'}
cur=None;out={}
for ln in open('raw/all.txt',encoding='utf-8').read().split('\n'):
    if not ln:continue
    if ln.startswith('#'):
        cur=ln[1:];T=sorted(set(t for g in S[cur] for t in g[4]))
        out[cur]={'t2q':{},'keep':[],'L':{},'end':{},'_T':T};continue
    R=out[cur]
    if ln.startswith('T') and not ln.startswith('LQ'):
        i,q=ln[1:].split(' ');R['t2q'][R['_T'][int(i)]]=q
    elif ln.startswith('LQ'):
        q,rest=ln[1:].split(' ',1);nm,fl=rest.rsplit('|',1)
        R['L'][q]=[FIX.get(q,re.sub(r'\s*\([^)]*\)$','',nm)),'',fl[:1],1 if 'd' in fl[1:] else 0]
    elif ln.startswith('DQ'):
        a,b=ln[1:].split('|');R['end'][a+'|'+b]='div'
    else:
        s,p,o=ln.split(' ');R['keep'].append([s,'P'+p,o])
for cc,R in out.items():
    q2t={q:t for t,q in R['t2q'].items()}
    for q,v in R['L'].items():
        if q in q2t:v[1]=re.sub(r'\s*\(.*?\)$','',q2t[q])
    for q in R['t2q'].values():
        R['L'].setdefault(q,['',re.sub(r'\s*\(.*?\)$','',q2t[q]),'',0])
    del R['_T'];json.dump(R,open(f'raw/{cc}.json','w'),ensure_ascii=False)
    print(cc,len(R['t2q']),len(R['keep']),len(R['L']),len(R['end']))
