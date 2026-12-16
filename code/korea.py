import pandas as pd, csv
C=[
("엔젤로보틱스","서울 광진구","재활 외골격·보행 보조 로봇","하지·엉덩관절","엔젤렉스 M20, 엔젤슈트 H10","동력","코스닥 (2024.03 상장)","https://www.angel-robotics.com/ko/products/angel-suit/brand ; https://www.yna.co.kr/view/AKR20240326038551008"),
("피앤에스로보틱스(옛 피앤에스미캐닉스)","서울 영등포구","보행 재활 로봇","하지","워크봇(Walkbot) 보행재활로봇 시스템","동력","코스닥 (2024.07.31 상장)","https://comp.wisereport.co.kr/company/c1020001.aspx?cmp_cd=460940&cn="),
("큐렉소","서울 송파구","보행 재활 로봇·수술 로봇","하지","모닝워크(Morning Walk) 보행재활로봇","동력","코스닥","https://wcomp.fnguide.com/CompanyInfo/Information?cmp_cd=060280 ; https://www.curexo.com/"),
("코스모로보틱스(옛 엑소아틀레트아시아)","서울 구로구","재활 외골격","하지","웨어러블 의료재활로봇 EAM (뇌졸중 등)","동력","코스닥 (2026.05.11 상장)","https://www.k-robot.or.kr/k-robot/view.php?idx=54734 ; https://ir.newspim.com/news/view/20260507001314"),
("맨엔텔","경북 구미시","상지 재활 로봇","상지·손","상지재활로봇 가밀로","동력","확인 안 함","https://www.k-robot.co.kr/k-robot/view.php?idx=52371"),
("헥사휴먼케어(헥사로보틱스)","경기 안산시","재활 로봇·웨어러블 로봇","무릎·상지·엉덩관절","무릎·상지 등속성 재활기기, 고관절 근력보조 로봇 HECTOR H30A","동력","비상장 (THE VC 기준)","https://k-robot.co.kr/k-robot/company_booth.php?com=48739 ; https://thevc.kr/hexarrobotics"),
("위로보틱스","충남 천안시(본점)","보행 보조 웨어러블 로봇","엉덩관절","윔(WIM) 보행보조 웨어러블 로봇","동력","비상장 (THE VC 기준)","https://www.wirobotics.com/product/wimInfo ; https://thevc.kr/wirobotics"),
("삼성전자","확인 안 함","보행 운동 보조 웨어러블 로봇","엉덩관절·허벅지","봇핏(2024.12 기업 대상 판매 시작)","동력","코스피·해외 상장 대기업 (삼성전자)","https://www.asiatoday.co.kr/kn/view.php?key=20241224010013149"),
("현대자동차그룹 로보틱스랩","확인 안 함","의료용 보행 재활 외골격","하지","X-ble MEX","동력","현대자동차 코스피 상장","https://www.hyundaimotorgroup.com/ko/infographics/CONT0000000000161647"),
("정립의지보조기","서울 용산구","의지·보조기 제작","여러 부위","맞춤 의지·보조기","비동력","확인 안 함","http://jeonglib.co.kr/companyinfo"),
("국민의지","서울 성동구","의지·보조기","여러 부위","의지, 보조기","비동력","확인 안 함","http://www.kmbrace.co.kr/"),
("도고메디칼","서울 강서구","보호대(보조기)","무릎·발목·손목·허리","무릎·발목·손목 보호대","비동력","확인 안 함","https://company.dogomedical.co.kr/brace"),
("네오메드","부산 사하구","보호대(보조기)","무릎·허리 등","무릎 보호대, 허리 보호대","비동력","확인 안 함","https://neomed.kr/ko"),
]
cols=["회사","지역","분류","부위","대표 제품","동력 여부","상장 여부","출처"]
df=pd.DataFrame(C,columns=cols)
df.to_csv("data/korea/korea_companies.csv",index=False,encoding="utf-8-sig")
def region_group(r):
    if r.startswith("서울"): return "서울"
    if r.startswith("경기"): return "경기"
    if r=="확인 안 함": return "확인 안 함"
    return "그 밖의 지역"
df["지역 묶음"]=df["지역"].apply(region_group)
rows=[]
for kind,col in [("지역 묶음","지역 묶음"),("지역","지역"),("분류","분류"),("동력 여부","동력 여부")]:
    for k,v in df[col].value_counts().items(): rows.append([kind,k,int(v)])
cnt=pd.DataFrame(rows,columns=["집계 기준","항목","회사 수"])
cnt.to_csv("data/korea/korea_company_counts.csv",index=False,encoding="utf-8-sig")
print(cnt.to_string())

M=pd.read_csv("data/market_size.csv",encoding="utf-8-sig")
km=M[(M.region=="한국")][["source","segment","year","value_usd_million","type","url","note"]].copy()
km.columns=["출처","구분","연도","백만 달러","값 종류","링크","비고"]
km.loc[km["백만 달러"].isna(),"백만 달러"]=None

P=pd.read_csv("data/korea/korea_publications_by_year.csv",encoding="utf-8-sig")

MS=[
(2022,"제도","로봇을 사용한 뇌졸중 환자 보행훈련 선별급여 신설(2월). 대상 기기는 로봇보조정형용운동장치(3등급)","https://www.etnews.com/20221228000155"),
(2022,"허가·급여","엔젤로보틱스 엔젤렉스 M20 식약처 3등급 품목허가, 착용형 보행재활로봇 최초 급여 대상 포함(12월)","https://www.etnews.com/20221228000155 ; https://www.newspim.com/news/view/20260803000081"),
(2023,"제품·협력","위로보틱스 보행보조 웨어러블 로봇 윔(WIM) 공개(5월)","https://www.etnews.com/20230524000022"),
(2023,"제품·협력","현대차 의료용 착용로봇, 서울아산병원에서 보행재활 로봇치료 협력 기증식(4월)","https://www.hyundaimotorgroup.com/ko/news/CONT0000000000088142"),
(2024,"상장","엔젤로보틱스 코스닥 상장(3월)","https://www.yna.co.kr/view/AKR20240326038551008"),
(2024,"상장","피앤에스로보틱스 코스닥 상장(7월 31일)","https://comp.wisereport.co.kr/company/c1020001.aspx?cmp_cd=460940&cn="),
(2024,"제품·협력","삼성전자 봇핏 기업 대상 판매 시작(12월)","https://www.asiatoday.co.kr/kn/view.php?key=20241224010013149"),
(2026,"상장","코스모로보틱스 코스닥 상장(5월 11일)","https://ir.newspim.com/news/view/20260507001314"),
(2026,"제도","로봇보조정형용운동장치 급여 대상을 뇌졸중에서 18세 이하 뇌성마비 등으로 확대(7월 31일 시행)","https://www.newspim.com/news/view/20260803000081"),
]
ms=pd.DataFrame(MS,columns=["연도","종류","내용","출처"])
ms.to_csv("data/korea/korea_milestones.csv",index=False,encoding="utf-8-sig")

src="tableau/orthosis_tableau.xlsx"
old=pd.read_excel(src,sheet_name=None)
with pd.ExcelWriter(src,engine="openpyxl") as w:
    for n,d in old.items():
        if not n.startswith("한국_"): d.to_excel(w,sheet_name=n,index=False)
    df.to_excel(w,sheet_name="한국_기업_분포",index=False)
    cnt.to_excel(w,sheet_name="한국_기업_집계",index=False)
    P.to_excel(w,sheet_name="한국_연도별_논문수",index=False)
    km.to_excel(w,sheet_name="한국_시장규모",index=False)
    ms.to_excel(w,sheet_name="한국_주요_이정표",index=False)
x=pd.ExcelFile(src); print([(s,pd.read_excel(src,s).shape) for s in x.sheet_names])
print(km.to_string())
