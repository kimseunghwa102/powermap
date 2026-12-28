# 역외 유출 문서(ICIJ 파나마·파라다이스·판도라 페이퍼스) 연결층. hist.py 다음에 실행. 멱등: off_ 관계·offadd 엔티티를 지우고 다시 넣음.
import json,re,sys
sys.path.insert(0,'/home/user/tools/offshore')
from match import rows,index,match,base,D
LEAK={'PA':'파나마 페이퍼스(2016)','PR':'파라다이스 페이퍼스(2017)','PD':'판도라 페이퍼스(2021)'}
CAT={'HS':'국가원수','HG':'정부 수반','PO':'정치인·공직자','RL':'정치인 가족·측근','BZ':'기업인','SP':'스포츠','MD':'연예·미디어','CR':'범죄 연루 혐의자','OR':'기업·기관','RG':'종교 단체 관계자','OT':'기타'}
SEC={'HS':'정관계','HG':'정관계','PO':'정관계','RL':'정관계','BZ':'금융','SP':'미디어','MD':'미디어','CR':'기타','OR':'기타','RG':'기타','OT':'기타'}
OFFC='#b46cff'
MAN={'Idan Ofer':('il','ofer','이단 오페르'),'Eyal Ofer':('il','ofer','에얄 오페르'),'Khalifa bin Zayed Al Nahyan':('ae','zayed','故 칼리파 빈 자이드'),'Mohammed bin Rashid Al Maktoum':('ae','rashid','무함마드 빈 라시드'),
'Infanta Pilar, Duchess of Badajoz':('es','royal','필라르 공주(후안 카를로스 1세의 누나)'),'Ramón Fonseca Mora':('pa','fonseca','라몬 폰세카 모라'),'Jürgen Mossack':('pa','mossack','위르겐 모색'),'Vinod Adani':('in','adani','비노드 아다니'),'K P Singh':('in','dlf','K. P. 싱'),'Jorge Macri':('ar','macri','호르헤 마크리'),'Mauricio Macri':('ar','macripol','마우리시오 마크리'),
'Zulema María Eva Menem':('ar','hx_menem','술레마 메넴'),'Mohd Nazifuddin Najib':('my','razak','모드 나지푸딘 나집'),'Boris Romanovich Rotenberg':('ru','rotenberg','보리스 로텐베르크'),
'Arkady Rotenberg':('ru','rotenberg','아르카디 로텐베르크'),'Mikhail Gutseriyev':('ru','gutseriev','미하일 구체리예프'),'Siemens':('de','siemens','지멘스'),'Sixt':('de','sixt','식스트'),
'Stephen Bronfman':('ca','hx_bronfman','스티븐 브론프먼'),'Lino Saputo':('ca','saputo','리노 사푸토'),'Nike, Inc.':('us','nike','나이키'),'Amazon (company)':('us','amazon','아마존'),
'Walmart':('us','walton','월마트'),'Blackstone Inc.':('us','blackstone','블랙스톤'),'Stephen A. Schwarzman':('us','blackstone','스티븐 슈워츠먼'),'Bakr bin Laden':('sa','binladin','바크르 빈라덴'),
'Salman bin Abdulaziz Al Saud (born 1982)':('sa','hx_saud','살만 빈 압둘아지즈(1982년생 왕족)'),'Muhammad bin Nayef':('sa','hx_saud','무함마드 빈 나예프'),'Khalid bin Sultan Al Saud':('sa','hx_saud','칼리드 빈 술탄'),
'Salman of Saudi Arabia':('sa','hx_saud','살만 국왕'),'Deng Jiagui':('cn','hx_xi','덩자구이(邓家贵)')}
MAN.update({'Andrej Babiš':('cz','babisp','안드레이 바비시'),'Juan Manuel Santos':('co','santos','후안 마누엘 산토스'),'Luis Carlos Sarmiento':('co','sarmiento','루이스 카를로스 사르미엔토 앙굴로'),'Alejandro Santo Domingo':('co','santodomingo','알레한드로 산토도밍고'),
'Isaac Gilinski Sragowicz':('co','gilinski','이사크 길린스키'),'Ion Țiriac':('ro','tiriac','이온 치리악'),'José María Figueres':('cr','figueres','호세 마리아 피게레스'),'Vardis Vardinogiannis':('gr','vardinoyannis','故 바르디스 바르디노야니스'),'Giannis Vardinogiannis':('gr','vardinoyannis','야니스 바르디노야니스'),
'Nikolas Tsakos':('gr','tsakos','니콜라스 차코스'),'Giannis Alafouzos':('gr','alafouzos','야니스 알라푸조스'),'Konrad Mizzi':('mt','mizzi','콘라드 미치'),'Keith Schembri':('mt','schembri','키스 셈브리'),'Appleby (law firm)':('bm','appleby','애플비')})
SRC={'id':'icij_leaks','name':'ICIJ 파나마·파라다이스·판도라 페이퍼스 (위키백과 명단 정리, 2026.12 확인)','url':'https://en.wikipedia.org/wiki/List_of_people_named_in_the_Pandora_Papers'}
SRCS=[SRC,{'id':'icij_pa','name':'위키백과, 파나마 페이퍼스에 이름이 나온 사람 목록','url':'https://en.wikipedia.org/wiki/List_of_people_named_in_the_Panama_Papers'},
{'id':'icij_pr','name':'위키백과, 파라다이스 페이퍼스에 이름이 나온 사람·기관 목록','url':'https://en.wikipedia.org/wiki/List_of_people_and_organisations_named_in_the_Paradise_Papers'},
{'id':'icij_db','name':'ICIJ 역외 유출 데이터베이스','url':'https://offshoreleaks.icij.org/'}]
def slug(s): return re.sub(r'[^a-z0-9]+','',s.lower())[:18] or 'x'
def note(r):
    L=' · '.join(LEAK[k] for k in ('PA','PR','PD') if k in r['src'])
    return f"{L} 문서에 이름이 나옴(ICIJ 보도). 분류: {CAT.get(r['cat'],'기타')}. 역외회사 보유 자체는 불법이 아님"
def leaks(r): return ' · '.join(LEAK[k].split('(')[0] for k in ('PA','PR','PD') if k in r['src'])
def apply(c,rs):
    E=json.load(open(D+c+'/entities.json'));R=json.load(open(D+c+'/relations.json'));S=json.load(open(D+c+'/sources.json'))
    E['entities']=[e for e in E['entities'] if not e.get('offadd')]
    R['relations']=[r for r in R['relations'] if not r['id'].startswith('off_')]
    if not rs: json.dump(E,open(D+c+'/entities.json','w'),ensure_ascii=False,indent=1);json.dump(R,open(D+c+'/relations.json','w'),ensure_ascii=False,indent=1);return 0,0
    E['sectors']['역외 자금']=OFFC
    gids={g['id'] for g in json.load(open(D+c+'/groups2026.json'))['groups']}
    ix=index(c);eids={e['id'] for e in E['entities']}|gids
    G={base(g['name']):g['id'] for g in json.load(open(D+c+'/groups2026.json'))['groups']}
    E['entities'].append({"id":"icij_leaks","name":"역외 유출 문서(파나마·파라다이스·판도라 페이퍼스)","kind":"family","sector":"역外 자금".replace('外','외'),"count":None,"offadd":True,
      "note":"국제탐사보도언론인협회(ICIJ)가 2016~2021년 공개한 조세회피처 법률·회계 회사 유출 문서. 이 나라에서 이름이 나온 공인·기업을 이었어요. 역외회사를 가진 것 자체는 불법이 아니고, 문서에 이름이 나왔다고 잘못을 했다는 뜻도 아니에요."})
    n=new=0;seen=set()
    for r in rs:
        m=None
        if r['t'] in MAN and MAN[r['t']][0]==c and MAN[r['t']][1] in eids: _,eid,pn=MAN[r['t']];m=(eid,pn)
        else:
            x=match(r,ix)
            if x and x[1] in eids: m=(x[1],x[2] if x[0]=='person' else (r['ko'] or base(r['t'])))
            elif r['cat']=='OR':
                for k in [base(r['ko']),base(r['t'])]:
                    if k and k in G: m=(G[k],k);break
        pn0=base(r['ko']) if r['ko'] else base(r['t'].replace(':ko:',''))
        if not m:
            eid='offp_'+slug(r['t'])
            if eid not in eids:
                E['entities'].append({"id":eid,"name":pn0,"kind":"family","sector":SEC.get(r['cat'],'기타'),"count":None,"offadd":True,"pol":r['cat'] in ('HS','HG','PO','RL'),
                  "note":f"{CAT.get(r['cat'],'')}. {r['d']}".strip()})
                eids.add(eid);new+=1
            m=(eid,pn0)
        key=(m[0],m[1])
        if key in seen: continue
        seen.add(key);n+=1
        R['relations'].append({"id":"off_%03d"%n,"type":"offshore","a":{"entity":m[0],"person":m[1]},"b":{"entity":"icij_leaks","person":leaks(r)},"status":"current","source":"icij_leaks","note":note(r),"en":base(r['t'].replace(':ko:',''))})
    have={s['id'] for s in S['sources']}
    for s in SRCS:
        if s['id'] not in have: S['sources'].append(s)
    for f,o in (('entities.json',E),('relations.json',R),('sources.json',S)): json.dump(o,open(D+c+'/'+f,'w'),ensure_ascii=False,indent=1)
    return n,new
if __name__=='__main__':
    import os
    RS=rows();CS=sorted({c for c in os.listdir(D) if os.path.exists(D+c+'/relations.json')})
    tot=0
    for c in CS:
        n,new=apply(c,[r for r in RS if r['cc']==c])
        if n: print(c,n,'new',new);tot+=n
    print('total',tot)
