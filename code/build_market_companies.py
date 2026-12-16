import csv
GMI="https://www.gminsights.com/industry-analysis/orthopedic-braces-and-support-market"
TBRC="https://www.thebusinessresearchcompany.com/report/orthotics-global-market-report"
EMBLA="https://media.ossur.com/image/upload/embla-investor-relations/financial-reports/2025/annual-report-2025/annual-report-2025.pdf"
MNM="https://www.marketsandmarkets.com/Market-Reports/geography/orthopedic-braces-support-market/South-Korea"
GVK="https://www.grandviewresearch.com/horizon/outlook/orthopedic-braces-and-supports-market/south-korea"
GVX="https://www.grandviewresearch.com/industry-analysis/exoskeleton-market-report"
FMIM="https://www.futuremarketinsights.com/reports/medical-exoskeleton-market"
FMIR="https://www.futuremarketinsights.com/reports/rehabilitation-exoskeletons-market"
GVR="https://www.grandviewresearch.com/industry-analysis/rehabilitation-robots-market-report"
GVRK="https://www.grandviewresearch.com/horizon/outlook/rehabilitation-robots-market/south-korea"
MYO="https://myomo.com/myomo-reports-fourth-quarter-and-full-year-2025-financial-and-operating-results/"
NRC="https://medicalfocus.kr/article/%EA%B5%AD%EB%A6%BD%EC%9E%AC%ED%99%9C%EC%9B%90-%EB%B3%B4%EC%A1%B0%EA%B8%B0%EA%B8%B0-%EC%82%B0%EC%97%85-%EC%8B%A4%ED%83%9C%EC%A1%B0%EC%82%AC-%EC%8B%A4%EC%8B%9C%EC%8B%9C%EC%9E%A5-%EA%B7%9C%EB%AA%A8-%EB%B6%84%EC%84%9D"
# source, region, segment, year, value_usd, type, url, note
M=[
("GM Insights","세계","정형 보조기·지지대 전체",2023,4.85e9,"actual(조사기관 추정)",GMI,""),
("GM Insights","세계","정형 보조기·지지대 전체",2025,5.25e9,"actual(조사기관 추정)",GMI,""),
("GM Insights","세계","정형 보조기·지지대 전체",2026,5.51e9,"forecast",GMI,""),
("GM Insights","세계","정형 보조기·지지대 전체",2035,9.00e9,"forecast",GMI,"연평균 5.54%(2026~2035)"),
("The Business Research Company","세계","보조기(오소틱스) 전체",2025,4.32e9,"actual(조사기관 추정)",TBRC,"시장 정의가 GM Insights와 달라 수치가 다름"),
("The Business Research Company","세계","보조기(오소틱스) 전체",2026,4.70e9,"forecast",TBRC,""),
("The Business Research Company","세계","보조기(오소틱스) 전체",2030,6.53e9,"forecast",TBRC,"연평균 8.6%(2026~2030)"),
("Embla Medical(옛 외수르) 연차보고서","세계","브레이싱·서포트",2025,3.0e9,"company estimate",EMBLA,"약 30억 달러, 성장률 2~3% 추정"),
("Embla Medical(옛 외수르) 연차보고서","세계","신경 보조기(뇌졸중 등 AFO·KAFO 관절)",2025,0.5e9,"company estimate",EMBLA,"약 5억 달러, 성장률 10~12% 추정"),
("GM Insights","세계","무릎 보조기",2025,1.31e9,"actual(조사기관 추정)",GMI,""),
("GM Insights","세계","무릎 보조기",2035,2.25e9,"forecast",GMI,""),
("GM Insights","세계","발목·발 보조기",2025,1.05e9,"derived(비중 20% x 전체)",GMI,"원문: 2025년 비중 20.00%. 5.25e9 x 0.20"),
("GM Insights","세계","발목·발 보조기",2035,1.80e9,"forecast",GMI,""),
("GM Insights","세계","손·손목 보조기",2025,4.72e8,"actual(조사기관 추정)",GMI,""),
("GM Insights","세계","어깨 보조기",2025,4.72e8,"actual(조사기관 추정)",GMI,""),
("GM Insights","세계","어깨 보조기",2035,8.09e8,"forecast",GMI,""),
("GM Insights","세계","척추·허리 보조기",2025,1.31e9,"actual(조사기관 추정)",GMI,""),
("GM Insights","북미","정형 보조기·지지대 전체",2025,1.99e9,"actual(조사기관 추정)",GMI,""),
("GM Insights","미국","정형 보조기·지지대 전체",2025,1.90e9,"actual(조사기관 추정)",GMI,""),
("GM Insights","독일","정형 보조기·지지대 전체",2025,2.79e8,"actual(조사기관 추정)",GMI,""),
("GM Insights","영국","정형 보조기·지지대 전체",2025,1.54e8,"actual(조사기관 추정)",GMI,""),
("GM Insights","중국","정형 보조기·지지대 전체",2025,3.20e8,"actual(조사기관 추정)",GMI,""),
("MarketsandMarkets","한국","정형 보조기·지지대",2025,3.02e7,"actual(조사기관 추정)",MNM,""),
("MarketsandMarkets","한국","정형 보조기·지지대",2030,4.00e7,"forecast",MNM,"연평균 5.8%"),
("Grand View Research Horizon","한국","정형 보조기·지지대",2025,4.45e7,"actual(조사기관 추정)",GVK,"MarketsandMarkets(3,020만 달러)와 차이 있음"),
("Grand View Research Horizon","한국","정형 보조기·지지대",2026,4.74e7,"forecast",GVK,""),
("Grand View Research Horizon","한국","정형 보조기·지지대",2033,7.78e7,"forecast",GVK,"연평균 7.3%"),
("Grand View Research","세계","외골격 전체(산업·군·의료 포함)",2025,5.90e8,"actual(조사기관 추정)",GVX,"의료 전용이 아님"),
("Grand View Research","세계","외골격 전체(산업·군·의료 포함)",2026,6.945e8,"forecast",GVX,""),
("Grand View Research","세계","외골격 전체(산업·군·의료 포함)",2033,1.79e9,"forecast",GVX,"연평균 14.5%"),
("Future Market Insights","세계","의료용 외골격",2020,2.124e8,"actual(조사기관 추정)",FMIM,""),
("Future Market Insights","세계","의료용 외골격",2025,5.09e8,"actual(조사기관 추정)",FMIM,"동력식 비중 87.8%"),
("Future Market Insights","세계","의료용 외골격",2035,2.9233e9,"forecast",FMIM,"연평균 19.1%"),
("Future Market Insights","세계","재활 외골격",2026,1.2e9,"forecast",FMIR,"연평균 23.0%(2026~2036)"),
("Future Market Insights","세계","재활 외골격",2036,9.5e9,"forecast",FMIR,""),
("Grand View Research","세계","재활 로봇(치료 로봇·외골격)",2024,4.28e8,"actual(조사기관 추정)",GVR,""),
("Grand View Research","세계","재활 로봇(치료 로봇·외골격)",2026,5.979e8,"forecast",GVR,""),
("Grand View Research","세계","재활 로봇(치료 로봇·외골격)",2030,1.0312e9,"forecast",GVR,"연평균 15.2%"),
("Grand View Research Horizon","한국","재활 로봇(치료 로봇·외골격)",2024,4.1e6,"actual(조사기관 추정)",GVRK,""),
("Grand View Research Horizon","한국","재활 로봇(치료 로봇·외골격)",2030,1.33e7,"forecast",GVRK,"연평균 19.5%"),
("Myomo 실적 발표(회사 매출)","세계","Myomo 회사 매출(팔 동력 보조기 MyoPro)",2025,4.09e7,"actual(회사 실적)",MYO,"시장 규모가 아니라 회사 매출"),
("국립재활원 보조기기 산업 실태조사(언론 인용)","한국","보조기기 전체(휠체어 등 포함)",2023,None,"actual(조사기관 추정)",NRC,"1조 3,307억 원. 달러 환산하지 않음. 보조기만의 시장이 아님"),
]
with open("data/market_size.csv","w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(["source","region","segment","year","value_usd","value_usd_million","type","url","note"])
    for r in M: w.writerow(list(r[:5])+[round(r[4]/1e6,2) if r[4] else ""]+list(r[5:]))
C=[
("외수르(현 엠블라 메디컬)","아이슬란드","보조기(비동력)·신경 보조기 관절","발목·무릎·손·척추 등","비동력(센서 없음, 기계식 관절 포함)","AFO, 무릎 보조기, 피오르 앤 겐츠 신경 보조기 관절",EMBLA+" ; https://www.ossur.com/en-us/bracing-and-supports/foot-and-ankle/afo-dynamic"),
("오토복","독일","보조기(비동력) + 마이크로프로세서 무릎·발목·발 보조기","발목·무릎","C-Brace는 센서 기반 저항 제어(마이크로프로세서), 모터 동력 아님","WalkOn 탄소 AFO, C-Brace","https://www.ottobock.com/en-us/product/28U11-60863 ; https://www.ottobock.com/en-us/c-brace"),
("이노비스(DJO)","미국","보조기(비동력)","무릎·발목·척추 등","비동력","DonJoy, Aircast, ProCare, Exos. 시장 점유율 12.87%(2025, GM Insights)",GMI),
("바우어파인드","독일","보조기·서포트(비동력)","무릎·손목·발목 등","비동력","SecuTec Genu 무릎 보조기 등",GMI),
("행어(Hanger)","미국","보조기·의지 제작·클리닉 서비스","전신","비동력 중심","의지·보조기 클리닉망","https://www.oregon.gov/oha/HPA/HP/HCMOPageDocs/095-Hanger-2025-Annual-Financials-redacted.pdf"),
("엑소 바이오닉스","미국","재활 외골격·개인용 외골격","하지(엉덩이·무릎)","동력","EksoNR(병원 재활, 뇌졸중 포함 FDA 적응증), Ekso Indego Personal","https://eksobionics.com/en/eksonr-and-stroke-rehabilitation/ ; https://fda.innolitics.com/device/K220988 ; https://eksobionics.com/en/medicare/"),
("라이프워드(옛 리워크)","이스라엘·미국","개인용 하지 외골격·뇌졸중용 소프트 발목 엑소수트","하지·발목","동력","ReWalk 7(척수손상), ReStore 엑소수트(편마비 뇌졸중 보행 재활)","https://ir.rewalk.com/news-releases/news-release-details/fda-issues-clearance-rewalk-7-exoskeleton ; https://golifeward.com/products/restore-exo-suit/"),
("사이버다인","일본","의료용 하지 외골격 HAL","하지","동력(생체 전기 신호 기반)","Medical HAL Lower Limb(뇌졸중·척수손상 등)","https://www.cyberdyne.jp/en/products/hal-lowerlimb-medical"),
("엔젤로보틱스","한국","재활 보행 로봇·엉덩관절 보조 로봇","하지·엉덩관절","동력","엔젤렉스 M20(3등급 의료기기, 뇌졸중 건강보험 급여, 2026.7 소아 뇌성마비로 확대), 엔젤슈트 H10(2.8kg)","https://www.angel-robotics.com/ko/products/angel-medi/m20 ; https://www.angel-robotics.com/ko/products/angel-suit/h10 ; https://www.newspim.com/news/view/20260803000081"),
("현대자동차그룹 로보틱스랩","한국","의료용 보행 재활 외골격, 산업용 어깨 보조 로봇","하지(MEX), 어깨(숄더)","MEX 동력, 숄더 비동력","X-ble MEX(의료용), X-ble Shoulder(산업용)","https://www.hyundaimotorgroup.com/ko/infographics/CONT0000000000161647 ; https://robotics.hyundai.com/en/unveiled-robots/wearable/xBleShoulder.do"),
("삼성전자","한국","보행 운동 보조 웨어러블 로봇","엉덩관절·허벅지","동력","봇핏(2024년 12월 기업 대상 판매 시작, 재활·의료센터 대상)","https://www.asiatoday.co.kr/kn/view.php?key=20241224010013149"),
("마이오모","미국","팔 동력 보조기(근전도 기반)","팔꿈치·손목·손","동력","MyoPro(뇌졸중 후 팔·손 마비). 2025년 매출 4,090만 달러","https://myomo.com/ ; "+MYO),
]
with open("data/companies.csv","w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(["company","country","category","body_part","powered","products","url"])
    w.writerows(C)
print("ok")
