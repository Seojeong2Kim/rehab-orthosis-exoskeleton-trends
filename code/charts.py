import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for p in ["/usr/share/fonts/truetype/sand-box/google/Nanum Gothic/NanumGothic-Bold.ttf"]:
    pass
import glob
fp=[f for f in glob.glob("/usr/share/fonts/**/NanumGothic-Regular.ttf",recursive=True)] or glob.glob("/usr/share/fonts/**/NanumGothic*.ttf",recursive=True)
fm.fontManager.addfont(fp[0]); plt.rcParams["font.family"]=fm.FontProperties(fname=fp[0]).get_name()
plt.rcParams["axes.unicode_minus"]=False
D="data/"; C="charts/"

# 1 market trend global
m=pd.read_csv(D+"market_size.csv")
fig,ax=plt.subplots(figsize=(9,5.2))
for src,seg,st,mk in [("GM Insights","정형 보조기·지지대 전체","-","o"),("The Business Research Company","보조기(오소틱스) 전체","--","s")]:
    d=m[(m.source==src)&(m.segment==seg)&(m.region=="세계")].sort_values("year")
    ax.plot(d.year,d.value_usd_million,st,marker=mk,label=f"{src}")
ax.set_title("세계 보조기 시장 규모: 조사기관별 비교 (단위: 백만 달러)")
ax.set_ylabel("백만 달러"); ax.grid(alpha=.3); ax.legend()
ax.text(0, -0.16, "조사기관 추정치이며 시장 정의가 달라 수치가 다릅니다. 출처: gminsights.com, thebusinessresearchcompany.com", transform=ax.transAxes, fontsize=8)
fig.tight_layout(); fig.savefig(C+"01_market_global_trend.png",dpi=150)

# 2 by body part 2025
b=m[(m.source=="GM Insights")&(m.year==2025)&(m.segment.isin(["무릎 보조기","발목·발 보조기","손·손목 보조기","어깨 보조기","척추·허리 보조기"]))].sort_values("value_usd_million")
fig,ax=plt.subplots(figsize=(8,4.8))
bars=ax.barh(b.segment,b.value_usd_million,color=["#c9c9c9","#c9c9c9","#e07a5f","#3d7ea6","#3d7ea6"])
for r,v,t in zip(bars,b.value_usd_million,b.type): ax.text(v+15,r.get_y()+r.get_height()/2,f"{v:,.0f}" + (" (계산)" if "derived" in t else ""),va="center")
ax.set_title("부위별 세계 보조기 시장 규모, 2025년 (백만 달러)"); ax.set_xlim(0,1600)
ax.text(0,-0.18,"발목·발은 원문 비중 20%에 전체 52.5억 달러를 곱한 계산값. 출처: GM Insights",transform=ax.transAxes,fontsize=8)
fig.tight_layout(); fig.savefig(C+"02_market_by_body_part.png",dpi=150)

# 3 korea
k=m[(m.region=="한국")&(m.segment=="정형 보조기·지지대")]
fig,ax=plt.subplots(figsize=(8,4.8))
for src,mk in [("MarketsandMarkets","o"),("Grand View Research Horizon","s")]:
    d=k[k.source==src].sort_values("year"); ax.plot(d.year,d.value_usd_million,marker=mk,label=src)
ax.set_title("한국 정형 보조기·지지대 시장 (백만 달러)"); ax.grid(alpha=.3); ax.legend()
ax.text(0,-0.16,"2025년: 마켓앤마켓 3,020만 달러, 그랜드뷰 4,450만 달러로 조사기관마다 다름",transform=ax.transAxes,fontsize=8)
fig.tight_layout(); fig.savefig(C+"03_market_korea.png",dpi=150)

# 4 exoskeleton / rehab robots
e=m[m.segment.isin(["의료용 외골격","재활 외골격","재활 로봇(치료 로봇·외골격)","외골격 전체(산업·군·의료 포함)"])&(m.region=="세계")]
fig,ax=plt.subplots(figsize=(9,5.2))
for (src,seg),d in e.groupby(["source","segment"]):
    d=d.sort_values("year"); ax.plot(d.year,d.value_usd_million,marker="o",linestyle="--" if d.type.iloc[-1]=="forecast" else "-",label=f"{seg} ({src})")
ax.set_title("외골격·재활 로봇 세계 시장: 조사기관별 (백만 달러)"); ax.grid(alpha=.3); ax.legend(fontsize=8)
ax.text(0,-0.16,"시장 정의가 달라 기관 간 차이가 큼. 출처: futuremarketinsights.com, grandviewresearch.com",transform=ax.transAxes,fontsize=8)
fig.tight_layout(); fig.savefig(C+"04_exoskeleton_market.png",dpi=150)

# 5 publications
p=pd.read_csv(D+"publications_by_year.csv")
fig,axes=plt.subplots(1,2,figsize=(13,5.2))
for q in ["발목 외골격","무릎 외골격","손 외골격","손 외골격 + 뇌졸중","하지 외골격 재활","상지 외골격","동력 보조기"]:
    d=p[p.query_ko==q]; axes[0].plot(d.year,d["count"],marker="o",ms=3,label=q)
for q in ["족관절 보조기(AFO)","손목 보조기","무릎 보조기","뇌졸중 재활 로봇"]:
    d=p[p.query_ko==q]; axes[1].plot(d.year,d["count"],marker="o",ms=3,label=q)
axes[0].set_title("외골격·동력 보조기 논문 수 (OpenAlex)"); axes[1].set_title("일반 보조기·뇌졸중 재활 로봇 논문 수 (OpenAlex)")
for a in axes: a.grid(alpha=.3); a.legend(fontsize=8); a.set_xlabel("연도"); a.set_ylabel("논문 수")
fig.text(0.01,-0.02,"제목·초록 검색 기준. 2025년은 색인 지연으로 과소일 수 있음. 출처: OpenAlex",fontsize=8)
fig.tight_layout(); fig.savefig(C+"05_publications_by_year.png",dpi=150,bbox_inches="tight")

# 6 growth index 2010=... use 2010-2012 avg to avoid small base
fig,ax=plt.subplots(figsize=(9,5.2))
for q in ["발목 외골격","무릎 외골격","손 외골격","하지 외골격 재활","족관절 보조기(AFO)"]:
    d=p[p.query_ko==q].sort_values("year"); base=d["count"].iloc[:3].mean()
    ax.plot(d.year,d["count"]/base,marker="o",ms=3,label=q)
ax.set_title("논문 수 증가 배수 (2010~2012년 평균 = 1)"); ax.grid(alpha=.3); ax.legend()
fig.tight_layout(); fig.savefig(C+"06_publications_growth_index.png",dpi=150)

# 7 themes
t=pd.read_csv(D+"research_themes.csv")
qs=["발목 외골격","무릎 외골격","손 외골격 + 뇌졸중"]
fig,axes=plt.subplots(1,3,figsize=(15,5))
for a,q in zip(axes,qs):
    d=t[t.query_ko==q].sort_values("share_pct")
    a.barh(d.topic_en,d.share_pct,color="#3d7ea6"); a.set_title(q); a.set_xlabel("해당 주제 비중(%)"); a.tick_params(labelsize=8)
fig.suptitle("연구 주제 분포 (OpenAlex 주제 분류, 2015~2025년)")
fig.tight_layout(); fig.savefig(C+"07_research_themes.png",dpi=150)

# 8 companies
c=pd.read_csv(D+"companies.csv")
c["grp"]=c.powered.apply(lambda s: "혼합" if ("비동력" in s and s.replace("비동력","").find("동력")>=0) or "마이크로" in s else ("비동력" if "비동력" in s else "동력"))
ct=pd.crosstab(c.country,c.grp)
fig,ax=plt.subplots(figsize=(8,4.8)); ct.plot(kind="barh",stacked=True,ax=ax,color={"동력":"#e07a5f","비동력":"#3d7ea6","혼합":"#b5a642"})
ax.set_title("주요 회사: 나라별 · 동력 여부별 수 (조사한 12곳)"); ax.set_xlabel("회사 수")
fig.tight_layout(); fig.savefig(C+"08_companies_country_powered.png",dpi=150)
print("done")
