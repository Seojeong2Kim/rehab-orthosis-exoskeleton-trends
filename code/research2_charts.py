import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import pandas as pd
for f in ['/usr/share/fonts/truetype/sand-box/google/Nanum Gothic/NanumGothic-Regular.ttf','/usr/share/fonts/truetype/sand-box/google/Nanum Gothic/NanumGothic-Bold.ttf']:
    try: fm.fontManager.addfont(f)
    except Exception as e: print(e)
plt.rcParams['font.family']='NanumGothic'
plt.rcParams['axes.unicode_minus']=False
TEAL='#1f6f78'; LIGHT='#9cc5c9'; ORANGE='#e08a3c'; GREY='#6b7280'
D='data/rehab_research/'

# 1 country
c=pd.read_csv(D+'나라별_논문수_2010_2020.csv')
fig,ax=plt.subplots(figsize=(8,3.6))
cols=[ORANGE if x=='한국' else TEAL for x in c['나라']]
b=ax.barh(c['나라'][::-1],c['논문 수'][::-1],color=cols[::-1])
for i,(n,v,r) in enumerate(zip(c['나라'][::-1],c['논문 수'][::-1],c['순위'][::-1])):
    ax.text(v+8,i,f'{v:,}편 ({r}위)',va='center',fontsize=9)
ax.set_xlim(0,980); ax.set_xlabel('논문 수 (편)')
ax.set_title('나라별 재활 로봇 논문 수, 2010~2020년 (웹 오브 사이언스)',fontsize=12,fontweight='bold')
for s in ['top','right']: ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig('charts/research2/chart_country.png',dpi=200); plt.close()

# 2 yearly trend
y=pd.read_csv(D+'연도별_논문수.csv')
fig,ax=plt.subplots(figsize=(8,4))
styles={'재활 로봇':(TEAL,'o'),'외골격 재활':('#3b82a0','s'),'뇌졸중 재활 로봇':(ORANGE,'^'),'하지 외골격 재활':('#8b5cf6','D'),'손 외골격':('#c2410c','v')}
for t,(col,m) in styles.items():
    s=y[(y['주제']==t)&(y['구분']=='세계')].sort_values('연도')
    ax.plot(s['연도'],s['논문 수'],label=t,color=col,marker=m,markersize=4,linewidth=1.8)
ax.set_title('주제별 세계 논문 수 추이, 2010~2025년 (OpenAlex)',fontsize=12,fontweight='bold')
ax.set_ylabel('논문 수 (편)'); ax.set_xticks(range(2010,2026,2))
ax.legend(fontsize=8,loc='upper left')
for s in ['top','right']: ax.spines[s].set_visible(False)
ax.grid(axis='y',alpha=.3)
plt.tight_layout(); plt.savefig('charts/research2/chart_trend.png',dpi=200); plt.close()

# 3 korea share
k=pd.read_csv(D+'한국_논문_비중.csv')
fig,ax=plt.subplots(figsize=(8,3.4))
import numpy as np
x=np.arange(len(k)); w=.38
ax.bar(x-w/2,k['세계 논문 수'],w,label='세계',color=TEAL)
ax.bar(x+w/2,k['한국 기관 저자 포함 논문 수'],w,label='한국 기관 저자 포함',color=ORANGE)
for i,r in k.iterrows():
    ax.text(i-w/2,r['세계 논문 수']+300,f"{r['세계 논문 수']:,}",ha='center',fontsize=8)
    ax.text(i+w/2,r['한국 기관 저자 포함 논문 수']+300,f"{r['한국 기관 저자 포함 논문 수']:,}\n({r['한국 비중(%)']}%)",ha='center',fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(k['주제']); ax.set_ylim(0,26000)
ax.set_title('주제별 세계 논문 수와 한국 기관 저자 포함 논문 수, 2010~2025년 (OpenAlex)',fontsize=11,fontweight='bold')
ax.legend(fontsize=8, loc='upper right')
for s in ['top','right']: ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig('charts/research2/chart_koreashare.png',dpi=200); plt.close()

# 4 companies by country x body part
co=pd.read_csv(D+'회사_비교.csv')
def grp(p):
    if p=='하지·상지': return '하지·상지'
    if p.startswith('하지'): return '하지'
    if p.startswith('상지·손'): return '상지·손'
    if p.startswith('상지'): return '상지'
    if p.startswith('손'): return '손'
    return '하지·상지'
co['g']=co['부위 분류'].map(grp)
order=['한국','미국','이스라엘·미국','스위스','일본','중국']
pv=pd.crosstab(co['나라'],co['g']).reindex(order).fillna(0)
parts=[p for p in ['하지','하지·상지','상지','상지·손','손'] if p in pv.columns]
pc={'하지':TEAL,'하지·상지':'#5aa0a8','상지':ORANGE,'상지·손':'#f0b97a','손':'#8b5cf6'}
fig,ax=plt.subplots(figsize=(8,3.4))
left=np.zeros(len(pv))
for p in parts:
    ax.barh(pv.index[::-1],pv[p][::-1],left=left,label=p,color=pc[p])
    left+=pv[p][::-1].values
for i,v in enumerate(left): ax.text(v+0.08,i,f'{int(v)}곳',va='center',fontsize=9)
ax.set_xlim(0,12); ax.set_xlabel('회사 수')
ax.set_title('비교 표 20개 회사: 나라별·부위별 회사 수',fontsize=12,fontweight='bold')
ax.legend(fontsize=8,ncol=5,loc='lower right')
for s in ['top','right']: ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig('charts/research2/chart_companies.png',dpi=200); plt.close()
print(pv)

# 5 BCI stage
fig,ax=plt.subplots(figsize=(4.2,3.2))
vals=[19,11]
ax.pie(vals,labels=['시제품·전임상 단계\n19개','그 밖의 단계\n11개'],colors=[ORANGE,LIGHT],startangle=90,counterclock=False,wedgeprops=dict(width=.45),textprops={'fontsize':9})
ax.set_title('뇌-컴퓨터 인터페이스 손 로봇\n연구 30개의 단계 (2021 고찰)',fontsize=11,fontweight='bold')
plt.tight_layout(); plt.savefig('charts/research2/chart_bci.png',dpi=200); plt.close()
