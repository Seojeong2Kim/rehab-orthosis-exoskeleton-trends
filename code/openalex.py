import requests, time, csv
qs = [
 ("발목 외골격","ankle exoskeleton",'"ankle exoskeleton"'),
 ("무릎 외골격","knee exoskeleton",'"knee exoskeleton"'),
 ("손 외골격","hand exoskeleton",'"hand exoskeleton"'),
 ("손 외골격 + 뇌졸중","hand exoskeleton stroke",'hand exoskeleton stroke'),
 ("상지 외골격","upper limb exoskeleton",'"upper limb exoskeleton"'),
 ("동력 보조기","powered orthosis",'"powered orthosis"'),
 ("하지 외골격 재활","lower limb exoskeleton rehabilitation",'"lower limb exoskeleton" rehabilitation'),
 ("뇌졸중 재활 로봇","stroke rehabilitation robot",'stroke rehabilitation robot'),
 ("손목 보조기","wrist orthosis",'"wrist orthosis"'),
 ("족관절 보조기(AFO)","ankle foot orthosis",'"ankle foot orthosis"'),
 ("무릎 보조기","knee brace orthosis",'knee brace orthosis'),
]
url="https://api.openalex.org/works"
rows=[]
for ko,qen,q in qs:
    flt=f'title_and_abstract.search:{q},publication_year:2010-2025'
    r=requests.get(url,params={"filter":flt,"group_by":"publication_year","per-page":200},timeout=60); r.raise_for_status(); d=r.json()
    total=d["meta"]["count"]
    by={int(g["key"]):g["count"] for g in d["group_by"] if g["key"].isdigit()}
    for y in range(2010,2026):
        rows.append([ko,qen,q,y,by.get(y,0),total])
    print(ko,"|",q,"|",total,"|",[by.get(y,0) for y in range(2010,2026)])
    time.sleep(0.3)
with open("data/publications_by_year.csv","w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(["query_ko","query_en","openalex_query","year","count","total_2010_2025","source","note"])
    for row in rows:
        w.writerow(row+["OpenAlex","제목·초록 검색. 따옴표는 구문 검색, 따옴표 없는 여러 단어는 모두 포함(AND). 2025년은 색인 지연으로 과소일 수 있음"])
