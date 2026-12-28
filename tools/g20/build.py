# G20 공통 생성기: python3 build.py gb
import json,sys,re,importlib.util,math
cc=sys.argv[1];T='/home/user/tools/g20/';D=f'/home/user/site/data/{cc}/'
import os;os.makedirs(D,exist_ok=True)
sp=importlib.util.spec_from_file_location('s',T+f'spec/{cc}.py');S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
_swp=T+f'spec/{cc}_sws.json'
if os.path.exists(_swp):
    _sw=json.load(open(_swp))
    for _k,_v in _sw['hold'].items():
        if _k not in S.HOLD: S.HOLD[_k]=tuple(_v)
    for _f,_t,_p in _sw['stk']:
        if any(x[1]==_t and abs(x[2]-_p)<1.5 for x in S.STK): continue
        S.STK.append((_f,_t,_p,'sws'))
_ofp=T+f'spec/{cc}_off.json';OFF=None
if os.path.exists(_ofp):
    OFF=json.load(open(_ofp))
    for _k,_v in OFF['hold'].items():
        if _k not in S.HOLD: S.HOLD[_k]=tuple(_v)
    for _e in OFF['stk']:
        _f,_t,_p,_d=_e[:4];_rep=_e[4] if len(_e)>4 else None
        if _rep: S.STK=[x for x in S.STK if not (x[0]==_rep and x[1]==_t)]
        S.STK=[x for x in S.STK if not (x[0]==_f and x[1]==_t)]
        S.STK.append((_f,_t,_p,'off',_d))
M=S.META;P=M['pre']
SUF={'.L':'LSE','.PA':'EPA','.DE':'XETRA','.F':'XETRA','.MI':'MIL','.TO':'TSX','.V':'TSXV','.AX':'ASX','.SA':'B3','.MX':'BMV','.BA':'BYMA','.ME':'MOEX','.SR':'TADAWUL','.IS':'BIST','.JO':'JSE','.HK':'HKEX','.AS':'AMS','.WA':'WSE','.VI':'VIE','.SW':'SIX','.CO':'CPH','.NE':'NEO','.SN':'BCS','.LM':'BVL','.TA':'TASE','.NZ':'NZX','.MC':'BME','.LS':'ELI','.ST':'STO','.BK':'SET','.SI':'SGX','.PS':'PSE','.AD':'ADX','.DU':'DFM','.OL':'OSL','.BR':'EBR','.LU':'LUXSE','.AT':'ATHEX','.HE':'HEL','.IR':'ISE','.PR':'PX','.BD':'BET','.RO':'BVB','.CN':'BVC','.CY':'CSE_CY','.MT':'MSE_MT','.MU':'SEM'}
def mk(t):
    m=re.search(r'(\.[A-Z]+)$',t);return SUF.get(m.group(1),'USL') if m else M.get('defmk','USL')
def cid(t): return P+re.sub(r'\.[A-Z]+$','',t).replace('-','').replace('.','').replace('&','')
KW=[('반도체',r'semicon|micro(?!soft)|aixtron|soitec|technoprobe|asm'),('바이오·제약',r'pharm|therap|bio|health|medic|diagnost|clinic|life ?scien|labs?\b|genom|hospital'),
('금융',r'bank|banca|banco|bancorp|credit|financ|insur|assur|assicur|versicher|rück|\bre\b|capital|invest|asset|wealth|exchange|börse|fund|lending|mortgage|trust|holding|abrdn|quilter|bourse|brokerage|payments?'),
('통신',r'telecom|tel[ei]|mobile|vodafone|orange|\bbt\b|towers?|wireless|communications'),
('인터넷·IT·게임',r'software|tech|digital|data|systems|internet|online|cloud|games?|cyber|computer|ionos|sap\b|dassault sys|scout|zalando|rightmove|auto trader|delivery'),
('자동차',r'auto|motor|car\b|cars\b|truck|tyre|tire|vehicle|automotive'),('조선·방산·항공',r'aero|defen[cs]|aviation|airbus|rheinmetall|hensoldt|renk|bae|leonardo|thales|safran|fincantieri|shipbuild|space|satellite'),
('전력·전선',r'electric|power|utilit|grid|energie|energy(?! fuels)|water|wind|renewable|nuclear|cable|wire'),
('에너지·화학·소재',r'oil|petrol|gas|mining|metal|steel|gold|copper|iron|chem|cement|material|paper|coal|resource|minerals|aluminium|aluminum|lithium|uranium|silver|nickel|zinc|fertili|potash|glass'),
('운송·물류',r'logistic|airline|airport|shipping|transport|rail|freight|post|dhl|lloyd|cargo|ports?\b|toll|highway|infra'),
('건설·기계',r'construct|build|engineer|homes|propert|real estate|reit|land|housing|immobil|machin|industr|equipment|cement|wohnen|vonovia|realty|developments?|ventures'),
('엔터·미디어',r'media|entertain|publish|music|broadcast|film|tv\b|itv|news|advert|publicis|wpp|sport'),
('소비재·식품',r'food|beverage|brew|beer|wine|spirit|tobacco|retail|fashion|luxury|cosmetic|supermarket|store|apparel|shoe|sugar|dairy|meat|grocery|hotel|restaurant|consumer|brands?|clothing|tesco|sainsbury|marks|carrefour')]
def ind(n):
    s=n.lower()
    for k,r in KW:
        if re.search(r,s): return k
    return '기타'
IND=json.load(open('/home/user/site/data/hk/companies.json'))['industries']
rows=[];seen=set()
for i,l in enumerate(open(T+f'raw/{cc}.txt')):
    n,t,v=l.rstrip('\n').split('|');v=float(v)
    if v<getattr(S,'MINCAP',1.0) and i>=40: continue
    c=cid(t)
    if c in seen: c+=str(i)
    seen.add(c)
    ko,ii=S.KO.get(t,(None,None))
    rows.append({"id":c,"code":t,"ja":n,"name":ko or n,"mcapE":round(v*10,1),"industry":ii or getattr(S,'INDO',{}).get(t) or ind(n),"rank":len(rows)+1,"market":mk(t)})
code2id={r['code']:r['id'] for r in rows}
for e in getattr(S,'EXT',[]):  # (ticker,name_en,ko,industry,mcapB,note)
    t,n,ko,ii,v,note=e;c=cid(t);code2id[t]=c
    rows.append({"id":c,"code":t,"ja":n,"name":ko,"mcapE":round(v*10,1),"industry":ii,"market":'EXT',"note":note})
for u in S.UNLISTED: # (id,en,ko,industry,note,group)
    i,n,ko,ii,note,g=u;code2id[i]=i
    r={"id":i,"ja":n,"name":ko,"market":"UNLISTED","mcapE":0,"mcap":"비상장","industry":ii,"note":note,"asof":"회사 발표·위키백과"}
    if g:r['group']=g
    rows.append(r)
def R(t):
    if t in code2id: return code2id[t]
    raise SystemExit('unknown ticker '+t)
gids=set()
for g in S.GROUPS:
    gid=g[0];gids.add(gid)
    for t in g[5]:
        r=next(x for x in rows if x['id']==R(t));
        if r.get('group') and r['group']!=gid: print('dup group',t,r['group'],gid)
        r['group']=gid
for r in rows:
    if r['market']!='UNLISTED': r['mcap']=f"{r['mcapE']/10:,.1f}0억 달러".replace('.0','') if False else (f"{r['mcapE']:,.0f}억 달러")
mc={};cnt={}
for r in rows:
    g=r.get('group')
    if g: mc[g]=mc.get(g,0)+r['mcapE'];cnt[g]=cnt.get(g,0)+1
G=sorted(S.GROUPS,key=lambda x:-mc.get(x[0],0))
groups=[{"id":g[0],"rank":i+1,"name":g[1],"owner":g[2],"ownerCorp":g[4],"affiliates":cnt.get(g[0],0),"assets":None,"sector":g[3],"cap":None} for i,g in enumerate(G)]
own=[]
for o in S.OWN: # (name, org, tickers|None, forbes|None, note)
    n,org,ts,fb,note=o
    cs=[R(t) for t in ts] if ts else [r['id'] for r in rows if r.get('group')==org][:6]
    x={"name":n,"org":org if org in gids else R(org),"companies":cs,"note":note}
    if fb: x['forbes']=fb
    own.append(x)
listed=[r for r in rows if r['market'] not in('UNLISTED','EXT')]
tot=sum(r['mcapE'] for r in listed)
json.dump({"_doc":M['doc'],"asOf":M['asof'],"defMarket":M['market'],"defAsof":M['asof']+" 시세","source":{"name":M.get('srcname','CompaniesMarketCap')+", "+M['en_short']+" 본사 상장사 시가총액 ("+M['asofk']+")","url":M['cmc']},
 "industries":IND,"newGroups":[],"companies":rows,
 "owners":{"_doc":"상장사·그룹을 지배하는 가문·창업자(공개 자료). 재산 수치는 아직 넣지 않음","source":{"name":"회사 공시·위키백과","url":"https://en.wikipedia.org/"},"list":own}},open(D+'companies.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({"_doc":M['gdoc'],"asOf":M['asof'],"totals":{"groups":len(groups)},"sources":[],"extraSectors":{},"groups":groups},open(D+'groups2026.json','w'),ensure_ascii=False,indent=0)
SEC=json.load(open('/home/user/site/data/jp/entities.json'))['sectors']
ents=[]
for e in S.ENT: # (id,name,sector,note)
    i,n,s,note=e;x={"id":i,"name":n,"kind":"family","sector":s,"count":None,"note":note,"pol":True}
    if s=='당·국가':x['party']=True
    ents.append(x)
eids={e['id'] for e in ents}
json.dump({"_doc":M['name']+" 정치 가문·정치 기구. 기업집단은 groups2026.json.","sectors":SEC,"entities":ents},open(D+'entities.json','w'),ensure_ascii=False,indent=1)
rels=[]
for r in S.REL: # (id,type,a,ap,b,bp,src,note,status)
    i,ty,a,ap,b,bp,src,note,st=r
    for z in (a,b): assert z in gids or z in eids,(i,z)
    assert src in S.SRC,(i,src)
    x={"id":i,"type":ty,"a":{"entity":a,"person":ap},"b":{"entity":b,"person":bp},"status":st or "current","source":src}
    if note:x['note']=note
    rels.append(x)
json.dump({"_doc":M['name']+" 재계·정계 관계. 공개 자료(위키백과·보도)로 확인한 것만.","relations":rels},open(D+'relations.json','w'),ensure_ascii=False,indent=0)
srcs=[{"id":k,"name":v[0],"url":v[1]} for k,v in S.SRC.items()]
json.dump({"sources":srcs},open(D+'sources.json','w'),ensure_ascii=False,indent=0)
prof={}
for k,(role,hold,src) in S.PROF.items():
    assert k.split(':')[0] in gids or k.split(':')[0] in eids,k
    prof[k]={"role":role,"holdings":hold,"src":src,"checked":False}
json.dump({"_doc":"인물 파일(공개 경영·공직 정보만).","sources":{k:{"name":v[0],"url":v[1]} for k,v in S.SRC.items()},"profiles":prof},open(D+'profiles.json','w'),ensure_ascii=False,indent=0)
H={}
for k,(n,kd,g) in S.HOLD.items():
    if g: assert g in gids,(k,g)
    H[k]={"name":n,"kind":kd,"group":g,"ja":""}
st=[]
for _x in S.STK:
    f,t,p=_x[:3];_src=_x[3] if len(_x)>3 else 'pub'
    if f.startswith('P|'): assert f.split('|')[1] in gids or f.split('|')[1] in eids,f
    elif f in H: pass
    else: f=R(f)
    st.append({"from":f,"to":R(t),"pct":p,"asof":('2026-12 Simply Wall St' if _src=='sws' else (OFF['label']+' '+_x[4] if _src=='off' else M['stkasof'])),"src":_src})
used={s['from'] for s in st}
json.dump({"_doc":M['name']+" 상장사 주요주주. "+((OFF['label']+"(공식 공시) 기준값을 우선하고, ") if OFF else "")+"회사 연차보고서·지분 공시·위키백과 등 공개 자료와 Simply Wall St 주주 명단(2026.12, 5% 이상, 운용사 제외)으로 확인한 대주주(가문·국가·지주회사·개인 10% 이상)만 넣음. 비율은 공시 시점 기준 대략값.","asOf":M['asof'],"source":{"name":"회사 연차보고서·지분 공시(공개 자료)","url":"https://en.wikipedia.org/"},
"holders":{k:v for k,v in H.items() if k in used},"stakes":st,"totals":{}},open(D+'stakes.json','w'),ensure_ascii=False,separators=(',',':'))
if not os.path.exists(D+'photos.json'): json.dump({"_doc":"자유 라이선스 사진만","photos":{}},open(D+'photos.json','w'))
top=max([r['mcapE'] for r in listed] or [10])
SITE=dict(S.SITE)
SITE.setdefault('cur',' 달러');SITE['sizeScale']=round(19**2*1e4/top);SITE['topN']=len(listed);SITE['mapN']=max(300,len(listed))
SITE.update({"rankBadge":"그룹","headLabel":"오너","affLabel":"지도 속 계열사","rankTitle":"기업집단 순위 (상장 계열사 시가총액 합계)",
"cta":"관계 지도에서 두 그룹·집안을 고르면 누구와 누구의 혼인·혈연·직책으로 몇 다리 건너 이어지는지 보여 줘요.",
"asof":f"데이터 기준: 상장사 시가총액 {M['asofk']} 시세 · 주주 구성은 회사 공시(대략) · 관계는 공개 자료","mcapAsof":M['asofk']+" 시세",
"statLabels":{"G":"기업집단","A":"지도 속 계열사","C":"기업(상장·비상장)"},"s7t":"{name}이(가) 상장사 {n}곳의 대주주",
"footer":f"출처: {M.get('srcname','CompaniesMarketCap')}({M['asofk']} 시세), 회사 연차보고서·공시, 위키백과·보도. 자세한 출처와 주의할 점은 <a href=\"#about\">소개</a>에 있어요.",
"asideFooter":"출처: "+M.get('srcname','CompaniesMarketCap')+" 시가총액, 회사 공시, 공개 자료. 관계는 공개된 자료로 확인한 것만 넣었어요."})
share=sum(mc.values())/tot*100 if tot else 0
mar=sum(1 for r in rels if r['type']=='marriage')
nl=len(listed);cov=round(tot/10/M['total_cap']*100) if M.get('total_cap') else None
ext=[r for r in rows if r['market']=='EXT'];unl=[r for r in rows if r['market']=='UNLISTED']
gl=', '.join(g['name'] for g in groups[:12])
srcli=''.join(f'<li><a href="{v[1]}" target="_blank" rel="noopener">{v[0]}</a></li>' for v in S.SRC.values())
SITE['about']=f"""<h1 class="big">{M['name']} 파워맵은 이렇게 만들었어요</h1><p class="hlead">공개된 자료만으로 {M['name']} 증시를 쥔 가문·국가·지주회사와 그 뒤의 정치 연결을 보여 주는 지도예요.</p>
<h2>무엇이 들어 있나</h2><ul>
<li><b>기업 {len(rows)}곳:</b> {M.get('srcname','CompaniesMarketCap')} 기준 {M['name']}에 본사를 둔 상장사 중 시가총액 상위 {nl}곳{' (10억 달러 미만 제외)' if getattr(S,'MINCAP',1.0)>0 else ''}{f', 다른 나라에 본사를 둔 관련 상장사 {len(ext)}곳({", ".join(r["name"] for r in ext)})' if ext else ''}, 비상장 주요 회사 {len(unl)}곳이에요. 회사 이름(한국어·영문)이나 종목코드로 검색하면 나와요.</li>
<li><b>기준:</b> {M['name']}엔 정부가 지정한 대기업 명단이 없어서 상장사를 시가총액 순으로 넣었어요. {M.get('srcname','CompaniesMarketCap')}에 잡힌 {M['name']} 본사 상장사 {M['total_n']}곳{('(합계 '+format(M['total_cap']*10,',')+'억 달러) 중 이번에 넣은 '+str(nl)+'곳이 가치의 약 '+str(cov)+'%예요.') if M.get('total_cap') else ' 가운데 시가총액 상위 '+str(nl)+'곳을 넣었어요.'} 해외에 상장한 {M['name']} 본사 회사도 포함돼요.</li>
<li><b>시가총액:</b> {M['asofk']} 시세({M.get('srcname','CompaniesMarketCap')}, 미국 달러)예요.</li>
<li><b>기업집단 {len(groups)}곳:</b> {gl}이에요.</li>
<li><b>지분 {len(st)}건:</b> {(OFF['about']+' ') if OFF else ''}회사 연차보고서·지분 공시·위키백과에 나온 가문·국가·지주회사 대주주만 넣었어요. 비율은 공시 시점 기준 대략값이고, 운용사·연기금 지분은 넣지 않았어요.</li>
<li><b>관계 {len(rels)}건(혼인 {mar}건), 인물 파일 {len(prof)}명:</b> 위키백과·보도로 확인한 것만 넣었어요.</li></ul>
<h2>{M['name']}만의 특징</h2><ul>{S.FEAT}</ul>
<h2>정부·정치</h2><p>{S.POL}</p>
<h2>종교</h2><p>{getattr(S,'REL_NOTE','종교 단체가 상장사의 대주주라는 공시나 보도를 찾지 못해 넣지 않았어요. 개인의 신앙은 추정하지 않아요.')}</p>
<h2>담지 않는 정보</h2><p>집 주소·거주지, 사생활, 임원이 아닌 가족의 개인 재산은 넣지 않아요.</p>
<h2>주의할 점</h2><ul><li>지분율은 공개 자료에 나온 대략값이에요. 최신 공시와 다를 수 있어요.</li><li>포브스 부자 순위와 재산은 아직 넣지 않았어요.</li><li>한국어 이름은 주요 회사만 직접 옮겼고, 나머지는 영문 이름 그대로예요. 업종은 일부 회사 이름으로 자동 분류했어요.</li><li>정부가 기업집단 자산을 공시하는 제도가 없어 자산총액은 비워 두고, 상장 계열사 시가총액 합계로 순위를 매겼어요.</li></ul>
<h2>업데이트 기록</h2><ul><li>2026.12.26 {M['name']}판 첫 공개: 기업 {len(rows)}곳, 기업집단 {len(groups)}곳, 지분 {len(st)}건, 관계 {len(rels)}건.</li></ul>
<h2>출처</h2><ul><li><a href="{M['cmc']}" target="_blank" rel="noopener">{M.get('srcname','CompaniesMarketCap')}, {M['name']} 시가총액 순위 ({M['asofk']})</a></li>{('<li><a href="'+OFF['url']+'" target="_blank" rel="noopener">'+OFF['label']+'</a></li>') if OFF else ''}{srcli}</ul>"""
json.dump(SITE,open(D+'site.json','w'),ensure_ascii=False,indent=1)
c=json.load(open('/home/user/site/data/countries.json'))
x=next((x for x in c['countries'] if x['id']==cc),None)
if not x: x={"id":cc};c['countries'].append(x)
mar=sum(1 for r in rels if r['type']=='marriage')
x.update({"name":M['name'],"status":"ready","data":f"data/{cc}/","title":M['title'],"iso3":M['iso3'],"en":M['en'],"lat":M['lat'],"lon":M['lon'],"capital":M['capital'],"n":{"co":len(rows),"stk":len(st),"rel":len(rels),"mar":mar}})
json.dump(c,open('/home/user/site/data/countries.json','w'),ensure_ascii=False,indent=1)
print(cc,len(rows),len(listed),'tot',tot,'grp share',round(share,1),'groups',len(groups),'stk',len(st),'rel',len(rels),'mar',mar,'prof',len(prof),'own',len(own))
print('top groups',[(g['name'],round(mc.get(g['id'],0)/(tot or 1)*100,1)) for g in groups[:10]])
from collections import Counter;print(Counter(r['industry'] for r in listed).most_common())
print('기타:',[r['ja'] for r in listed if r['industry']=='기타'][:40])
