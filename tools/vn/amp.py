# 회장님 요청(12-28): AMP Legal(하노이 법률 회사)을 베트남판에 추가. ent.py 뒤에 실행(멱등).
import json
D='/home/user/site/data/vn/'
E=json.load(open(D+'entities.json'));E['entities']=[e for e in E['entities'] if e['id']!='amplegal']
E['entities'].append({"id":"amplegal","name":"AMP 리걸(AMP Legal)","kind":"family","sector":"금융","count":None,"note":"하노이의 기업 법률 자문 회사(Công ty Luật TNHH AMP Legal). 금융·은행, 기업 분쟁, 투자, 부동산·건설, 증권, 에너지·광물 자문. 회사 사이트 기준"})
json.dump(E,open(D+'entities.json','w'),ensure_ascii=False,indent=1)
R=json.load(open(D+'relations.json'));R['relations']=[r for r in R['relations'] if not r['id'].startswith('amp')]
R['relations']+= [{"id":"amp1","type":"org","a":{"entity":"amplegal","person":""},"b":{"entity":"pvn","person":""},"status":"current","source":"amplegal_proj","note":"회사 사이트의 자문 실적: 페트로베트남(PVN)의 비핵심 기업 구조조정 때 비나신에서 넘어온 회사들의 법률 실사, PVN 국내 석유 사업 투자 규정 검토"},
 {"id":"amp2","type":"org","a":{"entity":"amplegal","person":""},"b":{"entity":"tkv","person":""},"status":"current","source":"amplegal_proj","note":"회사 사이트의 자문 실적: 석탄광물 그룹(비나코민)이 투자한 사업의 운영 계약 작성·협상"}]
json.dump(R,open(D+'relations.json','w'),ensure_ascii=False,indent=1)
S=json.load(open(D+'sources.json'));S['sources']=[s for s in S['sources'] if not s['id'].startswith('amplegal')]
S['sources']+= [{"id":"amplegal","name":"AMP Legal 회사 사이트","url":"https://amplegal.com.vn/"},{"id":"amplegal_proj","name":"AMP Legal, 주요 프로젝트","url":"https://amplegal.com.vn/du-an/"}]
json.dump(S,open(D+'sources.json','w'),ensure_ascii=False,indent=1)
print('ok')
