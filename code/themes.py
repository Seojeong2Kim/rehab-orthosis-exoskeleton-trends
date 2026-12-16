import requests, csv
qs=[("발목 외골격",'"ankle exoskeleton"'),("무릎 외골격",'"knee exoskeleton"'),("손 외골격 + 뇌졸중",'hand exoskeleton stroke'),("하지 외골격 재활",'"lower limb exoskeleton" rehabilitation'),("족관절 보조기(AFO)",'"ankle foot orthosis"')]
rows=[]
for ko,q in qs:
    d=requests.get("https://api.openalex.org/works",params={"filter":f'title_and_abstract.search:{q},publication_year:2015-2025',"group_by":"topics.id","per-page":8},timeout=60).json()
    tot=d["meta"]["count"]
    print("##",ko,tot)
    for rank,g in enumerate(d["group_by"],1):
        rows.append([ko,q,rank,g["key_display_name"],g["count"],tot,round(g["count"]/tot*100,1),g["key"]])
        print("  ",g["key_display_name"],g["count"])
with open("data/research_themes.csv","w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(["query_ko","openalex_query","rank","topic_en","count","query_total_2015_2025","share_pct","topic_url","source","note"])
    for r in rows: w.writerow(r+["OpenAlex","논문 하나에 주제 여러 개가 붙을 수 있어 비중 합은 100%가 아님. 2015~2025년"])
