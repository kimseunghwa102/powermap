import json,re,sys
sys.path.insert(0,'.')
from norm import cc
D='/home/user/site/data/'
OURS='kr jp us gb de fr it ca au br mx ar ru sa tr za in cn tw hk sg my id vn'.split()
DROP=set("Shahbaz Sharif~Ali Abu al-Ragheb~Darío Loperfido~Newton Cardoso Jr~Zsolt Horváth (politician, 1964)~Dov Weissglass~Olubuse II~Muhammad bin Fahd~Ignacio González González~Carmen Cervera~Milo Đukanović~Binali Yıldırım~Igor Sechin~Néstor Kirchner~Andrés Manuel López Obrador~Viktor Sheiman~Azali Assoumani~Gianni De Michelis~Aleksandar Vučić~Ana Brnabić~Comoros~Swedish House Mafia~Robbie Santos~Éric Fiorile~Lee Jae-yong (businessman)".split('~'))
def base(s): return re.sub(r'\s*[\(（].*?[\)）]','',s).replace('故','').replace('†','').strip()
def rows():
    out=[]
    for l in open('/home/user/tools/offshore/all.txt'):
        if not l.strip(): continue
        p=l.rstrip('\n').split('|')
        while len(p)<6: p.append('')
        src,fl,t,cat,ko,d=p[:6]
        if t in DROP: continue
        out.append(dict(src=src,cc=cc(fl,t),t=t,cat=cat,ko=ko,d=d.strip()))
    return out
def index(c):
    N=json.load(open(D+'i18n/names.json')).get(c,{})
    H=json.load(open(D+'i18n/hist_names.json')).get(c,{}) if True else {}
    en2ko={}
    for k,v in list(N.items())+list(H.items() if isinstance(H,dict) else []):
        if isinstance(v,str): en2ko.setdefault(base(v).lower(),k)
    R=json.load(open(D+c+'/relations.json'))['relations']
    E=json.load(open(D+c+'/entities.json'))['entities']
    per={}
    for r in R:
        for s in ('a','b'):
            p=r[s]['person']; per.setdefault(base(p),(r[s]['entity'],p))
    try:
        P=json.load(open(D+c+'/profiles.json'))['profiles']
        for k in P:
            if ':' in k:
                e,p=k.split(':',1); per.setdefault(base(p),(e,p))
    except Exception: pass
    ent={base(e['name']):e['id'] for e in E}
    return en2ko,per,ent
def match(r,ix):
    en2ko,per,ent=ix
    t=base(r['t'].replace(':ko:',''))
    cands=[]
    if r['ko']: cands.append(base(r['ko']))
    k=en2ko.get(t.lower())
    if k: cands.append(base(k))
    cands.append(t)
    for c in cands:
        if c in per: return ('person',)+per[c]
    for c in cands:
        if c in ent: return ('entity',ent[c],c)
    return None
if __name__=='__main__':
    R=rows();IX={c:index(c) for c in OURS}
    m=u=0
    for r in R:
        if r['cc'] in OURS and r['cat']!='OR':
            x=match(r,IX[r['cc']])
            if x: m+=1;print('M',r['cc'],r['t'],'->',x)
            else: u+=1;print('U',r['cc'],r['cat'],r['t'],r['ko'])
    print(m,u)
