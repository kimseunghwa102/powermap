W='https://en.wikipedia.org/wiki/'
F,E,P_,I,T_,C,B,S_,A,M_,TEL,X,H,R,SEMI='금융','에너지·화학·소재','전력·전선','인터넷·IT·게임','운송·물류','소비재·식품','건설·기계','조선·방산·항공','자동차','엔터·미디어','통신','지주·종합','바이오·제약','건설·기계','반도체'
def meta(cc,name,iso3,en,lat,lon,capital,market,cmc,title,total_n,total_cap,extra=''):
    return dict(cc=cc,pre=cc,name=name,iso3=iso3,en=en,en_short=name,lat=lat,lon=lon,capital=capital,market=market,defmk=market,
      asof='2026-12-28',asofk='2026년 12월 28일',stkasof='2024~2026 공시·보도',cmc=cmc,srcname='StockAnalysis',title=title,total_n=total_n,total_cap=total_cap,
      doc=f'{name} 기업: StockAnalysis 기준 {name} 본사 상장사 시가총액 상위와 비상장 주요 회사. mcapE=억 달러, 2026.12.28 시세.'+extra,
      gdoc=f'{name} 기업집단. 정부 지정 명단이 없어 지배 가문, 국가, 외국 모회사 기준으로 묶음. 순위=상장 계열사 시가총액 합계.')
def site(example,gnote,lead_tail,hero,s3p,s6p,s7p):
    return dict(example=example,groupSrcNote=gnote,
      lead='본사 상장사 상위 {n}곳의 가치 {total} 가운데 {share}가 기업집단 {groups}의 몫이에요. '+lead_tail,
      heroCap=hero,s3p=s3p,s6t='{n}개 재계 집안이 정부·정당과 이어져요',s6p=s6p+' 막대는 집안마다 이어진 정부 기구 수예요({npol}곳).',s7p=s7p)
