# 파워맵 — 데이터 구조

- `data/countries.json` : 국가 목록(ready/planned). 새 나라는 `data/<국가코드>/` 폴더에 같은 파일 이름으로 데이터를 넣고 status를 ready로 바꾸면 됨.
- 아래 파일은 모두 `data/kr/` 안에 있음 (한국).

- `data/entities.json` : 노드. `kind` = group(대기업집단) | family(언론·중견 가문) | person(앞으로 개별 인물). `sector`로 색.
- `data/relations.json` : 엣지. `type` = marriage(혼맥)부터 시작해 school(학연)·region(지연)·career(직장)·politics(정계) 등으로 늘림. `a`/`b`에 `{entity, person}`, `status`, `uncertain`, `source`.
- `data/ontology.json` : 온톨로지 스키마(객체 종류: 기업집단·가문·인물 / 링크 종류: 소속·혼인·이혼). 인물 객체는 relations.json에서 자동 생성.
- `data/groups2026.json` : 공정위 2026 공시대상기업집단 102곳(순위·동일인·소속회사 수·확인된 자산). `tools/groups.py`로 만듦.
- `data/companies.json` : 상장 기업 객체(코스피·코스닥 시총 상위 각 100, 2026.12.18 종가) — 업종, 소속 그룹(102곳 기준), minor(그룹 밖·시총 3조 미만, 지도에서 제외), 오너(포브스 2026). `tools/companies.py`로 다시 만듦.
- `data/profiles.json` : 인물 파일(직책·보유 상장사·재산 지표·출처·확인 여부). 공개 경영 정보만, 주소·사생활 제외.
- `data/photos.json` + `photos/` : 인물 사진(자유 이용 가능한 것만, 출처 표기). 페이지에서 직접 넣은 사진은 그 브라우저에만 저장됨.
- `data/sources.json` : 출처 목록. 관계마다 source id로 연결.
- `index.html` : 위 JSON을 읽어 그리는 페이지 (d3 force). 데이터만 고치고 다시 올리면 됨.

확장 순서 제안: ① 그룹 노드를 인물 노드(person)로 쪼개 같은 그룹은 묶음 표시 ② 정·관계 가문 추가 ③ 학연·경력 관계 추가 후 관계 종류 필터.
공인(재벌 총수 일가·공직자)의 공개 정보만 넣는다.

- `data/kr/stakes.json` : 주요주주 지분(holders, stakes, totals). tools/sh/raw.txt(원자료)를 tools/sh/build.py로 변환. 기준: 2025년 말 사업보고서·5% 대량보유 신고.
