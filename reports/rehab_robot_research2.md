# 재활로봇 연구 ②: 세계 동향, 도달 수준, 국내외 기술력 비교, 남은 과제

작성: 2026년 12월 16일 (한국 시간)
범위: 뇌졸중 재활 중심. 보행(하지 외골격, 엔드이펙터형 보행 로봇)과 팔·손(상지 로봇, 손 외골격, 소프트 로봇 장갑), 그리고 인공지능·데이터(근전도·뇌파 의도 인식, 뇌-컴퓨터 인터페이스, 개인 맞춤)
앞선 작업: 이 저장소의 보조기·외골격 산업 분석과 OpenAlex 논문 수, 한국 회사 자료를 출처와 함께 다시 썼어요.

## 요약

- **세계 연구 동향**: 재활 로봇 연구는 계속 늘고 있어요. 뇌-컴퓨터 인터페이스, 가상현실, 유연한 착용형 기기, 외골격이 최근 연구의 중심이고, 앞으로는 기계학습과 개인 맞춤, 저가·대량생산이 과제로 꼽혀요. ([Frontiers 계량서지 분석](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2021.806723/full))
- **도달 수준**: 보행·상지 재활 로봇은 이미 상용 제품과 허가(미국 식품의약국, 유럽, 한국 식약처)가 있고, 한국은 뇌졸중 로봇 보행훈련에 건강보험 급여도 있어요. 다만 임상 근거는 "기존 치료보다 확실히 낫다"가 아니라 "기존 치료에 더하면 도움이 될 수 있다" 수준이에요. ([코크란 보행](https://www.cochrane.org/evidence/CD006185_do-electronic-or-robotic-gait-training-devices-help-people-walk-better-after-stroke), [코크란 팔](https://www.cochrane.org/evidence/CD006876_electromechanical-assisted-training-improving-arm-function-and-disability-after-stroke))
- **국내외 비교**: 논문 수로는 미국과 중국이 앞서고 한국은 6위예요(2010~2020년). 한국 기업은 병원용 보행 재활 로봇과 가벼운 엉덩관절 보조 로봇을 상용화했고, 삼성전자 젬스(GEMS-H)는 뇌졸중 보행용으로 미국 식품의약국 허가를 받았어요. 반면 팔·손 재활 로봇은 한국 상용 제품이 적게 확인됐어요.
- **남은 과제**: 얼마나 자주, 얼마나 오래 써야 하는지, 환자 스스로 힘을 쓰게 하는 제어, 사람마다 다른 신호에 강한 의도 인식, 집에서 쓸 수 있는 싸고 안전한 기기, 근거를 쌓는 표준화된 평가가 남아 있어요. 이 가운데 의도 인식, 개인 맞춤, 사용 데이터 분석은 데이터·인공지능 역량과 바로 이어져요.

## 1. 세계적인 연구 동향

**결론: 재활 로봇 연구는 2010년대 이후 꾸준히 늘었고, 연구의 중심이 "로봇이 대신 움직여 주는 것"에서 "환자의 의도를 읽고 필요한 만큼만 돕는 것", 즉 뇌-컴퓨터 인터페이스, 생체 신호, 유연한 착용형 기기, 인공지능 쪽으로 옮겨 가고 있어요.**

### 1.1 논문 수 추세 (기존 OpenAlex 자료 재사용)

| 검색어 | 2010년 | 2020년 | 2024년 | 2025년 | 2010~2025 합계 |
|---|---|---|---|---|---|
| 재활 로봇 rehabilitation robot | 447 | 1,459 | 2,096 | 2,969 | 21,558 |
| 뇌졸중 재활 로봇 stroke rehabilitation robot | 136 | 407 | 579 | 771 | 6,187 |
| 외골격 재활 exoskeleton rehabilitation | 80 | 524 | 884 | 1,210 | 7,514 |
| 하지 외골격 재활 "lower limb exoskeleton" rehabilitation | 5 | 65 | 142 | 199 | 1,007 |
| 손 외골격 "hand exoskeleton" | 12 | 70 | 93 | 115 | 951 |

- 출처: OpenAlex 제목·초록 검색, 기존 자료 data/publications_by_year.csv 와 data/korea/korea_publications_by_year.csv. 2025년은 색인 지연으로 실제와 다를 수 있어요.
- 하지 외골격 재활 논문은 2010~2012년 평균 5.3편에서 2024년 142편으로 약 27배, 손 외골격 논문은 13.7편에서 93편으로 약 6.8배가 됐어요(계산, 기존 보고서 02_orthosis/report_ko.md).

### 1.2 연구 주제의 흐름

- 2010~2020년 재활 로봇 논문 3,194편을 분석한 계량서지 연구는 뇌-컴퓨터 인터페이스, 가상현실, 유연한 착용형 기기, 과제 분석, 외골격을 연구 동향이자 중심 주제로 꼽았어요. 2014년 이후 급부상한 말로는 "컴퓨터 인터페이스"(뇌-컴퓨터 인터페이스), "트레드밀 치료", "직렬 탄성 구동기", "의지·외골격" 등이 있었어요. ([Frontiers in Public Health, 2022](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2021.806723/full))
- 기존 분석(OpenAlex 주제 분류, 2015~2025년)에서도 손 외골격+뇌졸중 연구는 뇌졸중 재활, 재활 로봇, 뇌파·뇌-컴퓨터 인터페이스, 소프트 로봇, 근전도 순이었고, 발목·무릎 외골격은 근전도·근육 활성, 뇌졸중 재활, 소프트 로봇이 상위였어요. 뇌파 기반 의도 인식이 상위에 있는 점이 손 쪽의 특징이에요. (data/research_themes.csv)
- 표면 근전도로 움직임 의도를 알아내는 연구는 적응력이 높고 분류 정확도가 높은 알고리즘을 찾는 것이 현재 초점이며, 앞으로는 뇌파·근전도·기준 신호를 함께 쓰는 다중 정보 융합 딥러닝이 방향으로 제시됐어요. ([표면 근전도 외골격 고찰, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12031416/))
- 손 외골격은 관절이 어긋나거나 크고 무거운 단단한 구조에서, 재료 자체가 유연해 몸에 맞춰지는 소프트·혼합형 구조로 옮겨 가는 흐름이에요. ([지능형 소프트 손 외골격 체계적 문헌 고찰](https://www.mdpi.com/2218-6581/15/5/99), [손 재활 로봇 과거·현재·미래, Technologies 2025](https://doi.org/10.3390/technologies13010037))

### 1.3 개인 맞춤과 데이터

- 실제 환경에서 외골격 보조를 개인 맞춤으로 최적화한 연구는 웨어러블 센서 데이터로 1시간 보행 중 최적화를 해서 걷는 속도가 9±4% 빨라졌다고 보고했어요(Slade 외, Nature 2022). ([링크](https://doi.org/10.1038/s41586-022-05191-1))
- 국내에서는 서울대·카이스트 공동 연구팀이 안경에 단 카메라 영상만으로 사용자가 물체를 잡으려는 의도를 딥러닝으로 예측해 장갑형 손 로봇(엑소 글로브)을 움직이는 방법을 발표했어요(Science Robotics, 2019). 생체 신호 대신 영상 데이터를 쓴 사례예요. ([서울대학교 연구성과](https://www.snu.ac.kr/research/highlights?bbsidx=125887&md=v))
- 미국 재활 지침(미국심장협회·미국뇌졸중협회 2016)은 로봇 기기가 사람 검사자가 얻기 어려운 데이터를 포함해 신체 기능 손실을 수치로 재는 데 점점 주목받는다고 적었어요. ([지침 원문 PDF](https://northeastrehab.com/wp-content/uploads/2017/08/AHA-ASA-Adult-Stroke-Rehabilitation-and-Recovery-2016.pdf))

## 2. 현재 어디까지 왔는지 (도달 수준)

**결론: 병원용 보행 재활 로봇과 상지 재활 로봇은 이미 여러 나라에서 허가받아 팔리고 있고, 미국은 근전도로 움직이는 팔 보조기에 보험 급여도 적용돼요. 하지만 임상 근거는 "재활 로봇이 기존 치료를 확실히 앞선다"가 아니라 "기존 치료와 함께 쓰면 일부 지표가 좋아질 수 있다" 수준이고, 뇌-컴퓨터 인터페이스 손 로봇은 아직 상당수가 시제품·전임상 단계예요.**

### 2.1 상용 제품과 허가

| 제품 | 회사 (나라) | 부위·형태 | 허가·상용 현황 | 출처 |
|---|---|---|---|---|
| EksoNR | 엑소 바이오닉스 (미국) | 하지 외골격, 병원 재활 | 2022년 6월 미국 식품의약국 510(k) 허가, 뇌졸중 환자 포함 | [미국 식품의약국 510(k) 요약](https://fda.innolitics.com/device/K220988) |
| ReStore | 라이프워드, 옛 리워크 (이스라엘·미국) | 뇌졸중 편마비용 소프트 발목 엑소수트 | 2019년 6월 미국 식품의약국 510(k) 허가. 44명 다기관 시험 포함 임상 근거, 기기로 인한 중대한 이상반응·낙상 0건 | [미국 식품의약국 510(k) 요약](https://fda.innolitics.com/device/K190337) |
| ReWalk 7 | 라이프워드 (이스라엘·미국) | 개인용 하지 외골격 (척수손상) | 2025년 3월 미국 식품의약국 허가 | [Lifeward](https://ir.rewalk.com/news-releases/news-release-details/fda-issues-clearance-rewalk-7-exoskeleton) |
| Medical HAL 하지형 | 사이버다인 (일본) | 생체 전기 신호로 의도 파악하는 하지 외골격 | 유럽연합·미국에서 의료기기로 허가, 뇌졸중·척수손상 등 | [CYBERDYNE](https://www.cyberdyne.jp/en/products/hal-lowerlimb-medical) |
| Lokomat | 호코마 (스위스) | 트레드밀형 하지 외골격 보행 로봇 | 상용 제품. 허가 번호는 확인 못 함 | [Lokomat 효과 메타분석](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2023.1260652/full) |
| InMotion ARM | 바이오닉 (미국) | 엔드이펙터형 팔 재활 로봇 (MIT-MANUS의 상용판) | 미국 식품의약국 2등급, 510(k) 면제 품목으로 등록 | [Edgepedia](https://www.edgepedia.org/inmotion-arm) |
| MyoPro | 마이오모 (미국) | 근전도 기반 팔·손 동력 보조기 | 2026년 기준 조건이 맞는 환자는 미국 메디케어 파트 B 급여 대상 | [Myomo](https://myomo.com/myopro-insurance-coverage-2026/) |
| Harmony SHR | 하모닉 바이오닉스 (미국) | 양팔 상지 외골격 | 2023년 미국 식품의약국 2등급 510(k) 면제 기기로 등록, 상용 출시 | [Harmonic Bionics](https://harmonicbionics.com/about/news/harmonic-bionics-announces-commercial-launch-of-the-harmony-shr-robotic-rehabilitation-system-following-fda-registration/) |
| 소프트 로봇 장갑 | 하버드 위스 연구소, 이마고 리햅 (미국) | 가정용 손 재활 소프트 장갑 | 2021년 이마고 리햅이 상용화를 위해 출범 | [Wyss Institute](https://wyss.harvard.edu/technology/soft-robotic-glove/) |
| Syrebo 손 재활 장갑 | 상하이 쓰이 (중국) | 공기압 소프트 손 재활 장갑 | 2021년 회사가 미국 식품의약국 등록을 발표 | [Syrebo](https://www.syrebo.com/news/congratulations-syrebo-obtained-fda-certifica-44529873) |
| 엔젤렉스 M20 | 엔젤로보틱스 (한국) | 착용형 보행 재활 로봇 | 2022년 12월 식약처 3등급 허가, 국내 100여 곳 넘는 병원 공급, 태국·베트남·말레이시아 의료기기 인증 | [전자신문](https://www.etnews.com/20221228000155), [메디파나뉴스](https://www.medipana.com/news/articleView.html?idxno=417507) |
| 모닝워크 MW-S200 | 큐렉소 (한국) | 엔드이펙터형 보행재활로봇 | 국내 허가, 미국 식품의약국 인증, 2026년 3월 유럽 MDR CE 인증 | [뉴스핌](https://www.newspim.com/news/view/20260309000770) |
| 젬스 GEMS-H | 삼성전자 (한국) | 엉덩관절 보조 외골격 | 2022년 4월 미국 식품의약국 510(k) 허가, 보행 속도 초속 0.4미터 이상인 뇌졸중 환자의 재활기관 보행 보조 | [미국 식품의약국 510(k) 요약](https://fda.innolitics.com/device/K213452) |
| EAM | 코스모로보틱스 (한국) | 웨어러블 의료재활로봇 | 2018년 8월 식약처 인증 (2등급) | [식약처 허가 기록 정리](https://www.aesthetic-intelligence.ai/registry/device/2018004759) |
| X-ble MEX | 현대자동차 (한국) | 의료용 하지 외골격 | 2025년 11월 식약처 3등급 허가, 미국 인증 추진 | [Mobility Management](https://mobilitymgmt.com/hyundai-exoskeleton-receives-south-korean-clearance-seeks-us-certification/) |
| 라파엘 스마트 글러브 | 네오펙트 (한국) | 손 움직임 센서 장갑과 재활 게임 (로봇 구동은 아님) | 2014년 식약처 2등급 허가, 미국 식품의약국 승인 | [네오펙트 연혁](https://www.neofect.com/kr/history) |

- 미국 식품의약국 동력 외골격(제품 코드 PHL) 510(k) 허가 목록에는 26건이 있고, 리워크, 엑소, 인데고, 사이버다인 HAL, 혼다, 삼성 GEMS-H, 엑소아틀레트 아시아(현 코스모로보틱스), 리워크 리스토어, 완더크래프트 등이 들어 있어요. ([510kdb PHL 목록](https://510kdb.com/product-code/phl/)) 이 목록에서 엔젤로보틱스 제품은 보이지 않았고, 엔젤로보틱스는 2026년 9월에도 미국 식품의약국 인허가와 유럽 CE를 중장기 목표로 설명했어요. ([메디파나뉴스](https://www.medipana.com/news/articleView.html?idxno=417507))
- 한국 제도: 로봇을 쓴 뇌졸중 환자 보행훈련 선별급여가 2022년 2월 신설됐고, 2026년 7월 31일부터 대상이 18세 이하 뇌성마비 등 중추신경계 질환으로 넓어졌어요. ([전자신문](https://www.etnews.com/20221228000155), [뉴스핌](https://www.newspim.com/news/view/20260803000081))

### 2.2 임상 근거

| 근거 | 대상·규모 | 결과 | 출처 |
|---|---|---|---|
| 코크란 고찰: 뇌졸중 후 보행을 위한 전기기계·로봇 훈련 (2025, 2023년 12월까지 근거) | 101개 연구, 성인 4,224명 | 물리치료와 함께 쓰면 독립 보행을 하는 사람이 아마 늘어남(9명 치료 시 1명 추가). 평균 보행 속도는 아마 늘지 않고, 6분 보행 거리는 늘지 않음. 추적 관찰에서는 독립 보행 효과도 없을 수 있음. 얼마나 자주, 얼마나 오래 써야 하는지는 더 연구 필요 | [Cochrane](https://www.cochrane.org/evidence/CD006185_do-electronic-or-robotic-gait-training-devices-help-people-walk-better-after-stroke) |
| 코크란 고찰: 뇌졸중 후 팔 기능 (2018년 1월까지 근거) | 45개 연구, 1,619명, 기기 24종 | 일상생활 동작, 팔 기능, 팔 근력이 좋아짐(근거 질 높음). 다만 훈련 강도·기간·방법이 연구마다 달라 언제, 얼마나 써야 하는지는 모름 | [Cochrane](https://www.cochrane.org/evidence/CD006876_electromechanical-assisted-training-improving-arm-function-and-disability-after-stroke) |
| 미국심장협회·미국뇌졸중협회 지침 (2016) | 지침 | 로봇 보조 운동 훈련은 기존 치료와 함께 고려할 수 있고, 중등도~중증 팔 마비 환자에게 더 많은 반복 연습을 제공하는 데 합리적 (권고 등급 IIa, 근거 수준 A) | [지침 권고 정리 (Eur J Phys Rehabil Med 2021)](https://flore.unifi.it/retrieve/894e23ec-8c87-4f79-9c97-5397741efde9/R33Y2021N02A0238.pdf) |
| Lokomat 메타분석 (2023) | 21개 연구, 709명 | 균형(버그 균형 척도)은 좋아졌지만, 기능적 보행 분류는 기존 치료보다 낮았고 보행 속도 등은 차이 없음. 균형 외에는 기존 치료보다 낫지 않다고 결론 | [Frontiers in Neurology](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2023.1260652/full) |
| 소프트 로봇 장갑 메타분석 (2023) | 8개 연구, 309명 | 기존 재활보다 상지 운동 기능 점수(푸글마이어 상지) 등이 더 좋아짐. 발병 6개월 이상, 30분 넘는 훈련에서 효과가 더 좋았음 | [Brain Sciences](https://www.mdpi.com/2076-3425/13/6/900) |
| 뇌-컴퓨터 인터페이스 손 로봇 체계적 고찰 (2021) | 30개 연구 중 뇌졸중 환자 대상 11개 | 대조군 대비 운동 평가 점수의 유의한 개선은 3개 연구에서 관찰. 30개 중 19개는 시제품·전임상 단계. 대부분 운동 상상으로 쥐기·집기 동작을 시작시키는 수준 | [J NeuroEngineering Rehabil](https://link.springer.com/article/10.1186/s12984-021-00820-8) |
| EksoNR 관찰 연구 (2023) | 뇌졸중 환자 19명, 4주, 대조군 없음 | 걷기 등 기능 지표와 TUG 검사 개선 | [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10355131/) |

## 3. 기술력 국내외 비교

**결론: 연구 규모는 미국과 중국이 앞서고 한국은 상위권이지만 격차가 있어요. 제품으로는 한국이 병원용 보행 재활 로봇(엔젤렉스 M20, 모닝워크, 워크봇)과 가벼운 엉덩관절 보조 로봇(젬스, 엔젤슈트 H10, 윔)을 상용화했고, 미국·유럽·일본 쪽은 상지·손 로봇과 개인용 외골격, 생체 신호 제어에서 상용 제품과 보험 적용이 더 앞서 있어요.**

### 3.1 나라별 연구 규모

- 2010~2020년 재활 로봇 논문(웹 오브 사이언스) 수는 미국 819, 중국 603, 이탈리아 444, 일본 221, 영국 208, 한국 187, 독일 181편 순이었어요. 한국은 6위예요. 기관별로는 미국 노스웨스턴대(161편), 일본 쓰쿠바대(133편)가 상위였어요. ([Frontiers in Public Health, 2022](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2021.806723/full))

| 주제 (OpenAlex, 2010~2025) | 세계 | 한국 기관 저자 포함 | 한국 비중 (계산) |
|---|---|---|---|
| 재활 로봇 | 21,558 | 768 | 3.6% |
| 뇌졸중 재활 로봇 | 6,187 | 293 | 4.7% |
| 외골격 재활 | 7,514 | 193 | 2.6% |
| 손 외골격 | 951 | 47 | 4.9% |
| 하지 외골격 재활 | 1,007 | 23 | 2.3% |

- 출처: 기존 자료 data/korea/korea_publications_by_year.csv. 한국 기관 소속 저자가 한 명이라도 있으면 센 값이에요. 나라별(미국·중국·일본·유럽) OpenAlex 수치는 이번에 OpenAlex 요청 한도에 걸려 새로 받지 못했어요(확인 못 함). 그래서 나라 비교는 위 계량서지 연구 수치를 썼어요.

### 3.2 국내외 비교 표

| 회사 | 나라 | 대표 제품 | 부위·방식 | 허가·보급 | 기술 특징 | 출처 |
|---|---|---|---|---|---|---|
| 엔젤로보틱스 | 한국 | 엔젤렉스 M20, 엔젤슈트 H10 | 하지 보행 재활, 엉덩관절 보조 | 식약처 3등급, 뇌졸중 급여, 국내 100여 곳 병원, 동남아 인증 | 힘 제어 방식(환자가 힘을 줘야 로봇이 움직임), 센서·행동 예측으로 의도 파악, H10은 온디바이스 인공지능. 뇌 신호를 읽는 Brain-to-Robot 국책 과제(2032년까지) 초기 단계 | [파이낸스스코프](https://www.finance-scope.com/article/view/scp202503210007), [메디파나뉴스](https://www.medipana.com/news/articleView.html?idxno=417507) |
| 큐렉소 | 한국 | 모닝워크 MW-S200 | 엔드이펙터형 보행재활로봇 | 국내 허가, 미국 식품의약국 인증, 유럽 MDR CE (2026) | 환자 보행 패턴에 맞춘 훈련 | [뉴스핌](https://www.newspim.com/news/view/20260309000770) |
| 피앤에스로보틱스 | 한국 | 워크봇 | 보행재활 훈련 로봇 시스템 | 식약처 로봇보조정형용운동장치 허가 | 기술 세부 확인 못 함 | [식약처 허가 기록 정리](https://www.aesthetic-intelligence.ai/registry/device/2015002172), [피앤에스로보틱스](https://www.walkbot.co.kr/kr/product-introduction.php) |
| 코스모로보틱스 | 한국 | EAM | 웨어러블 의료재활 외골격 | 식약처 2018년 인증. 미국 목록에 엑소아틀레트 아시아 명의 ExoAtlet-II 허가(2021) | 기술 세부 확인 못 함 | [식약처 허가 기록 정리](https://www.aesthetic-intelligence.ai/registry/device/2018004759), [510kdb](https://510kdb.com/product-code/phl/) |
| 삼성전자 | 한국 | 젬스 GEMS-H, 봇핏 | 엉덩관절 보조 | GEMS-H 미국 식품의약국 허가(2022, 뇌졸중 보행). 봇핏은 2024년 12월 기업 대상 판매 시작 | 허리·허벅지에 착용, 약 2.1킬로그램 | [미국 식품의약국 510(k) 요약](https://fda.innolitics.com/device/K213452), [Edgepedia](https://www.edgepedia.org/samsung-gems), [아시아투데이](https://www.asiatoday.co.kr/kn/view.php?key=20241224010013149) |
| 현대자동차 | 한국 | X-ble MEX | 의료용 하지 외골격 | 식약처 3등급(2025년 11월), 미국 인증 추진 | 휠체어에 앉은 채로 착용 가능, 걷기·서기·계단 | [Mobility Management](https://mobilitymgmt.com/hyundai-exoskeleton-receives-south-korean-clearance-seeks-us-certification/) |
| 헥사휴먼케어(헥사로보틱스) | 한국 | HECTOR H30A, RESILION | 엉덩관절 근력 보조, 무릎·상지 재활기기 | 헥사로보틱스 명의 식약처 허가 6건(2019~2025, RESILION 등) | 보행자 의도에 따른 자동 제어, 인공지능·빅데이터 맞춤 재활을 목표로 밝힘 | [한국로봇산업협회](https://www.k-robot.co.kr/k-robot/view.php?idx=146130), [식약처 허가 기록 정리](https://www.aesthetic-intelligence.ai/registry/manufacturer/(%EC%A3%BC)%ED%97%A5%EC%82%AC%EB%A1%9C%EB%B3%B4%ED%8B%B1%EC%8A%A4) |
| 위로보틱스 | 한국 | 윔 WIM S | 엉덩관절 보행 보조 | 2026년 4월 기준 의료기기 허가 심사 준비 중, 운동 보조용으로 판매 | 여러 보행 모드, 한쪽 다리를 더 돕는 밸런스 모드 | [위로보틱스 보도](https://www.wirobotics.com/media/newsDetail?idx=164) |
| 네오펙트 | 한국 | 라파엘 스마트 글러브 | 손 재활 (센서 장갑과 게임) | 식약처 2등급, 미국 식품의약국 승인(2014) | 로봇 구동이 아닌 센서·게임 기반 | [네오펙트 연혁](https://www.neofect.com/kr/history) |
| 맨엔텔 | 한국 | 가밀로 | 상지 재활 로봇 | 식약처 허가 기록(2018) | 기술 세부 확인 못 함 | [식약처 허가 기록 정리](https://www.aesthetic-intelligence.ai/registry/device/2018001202) |
| 엑소 바이오닉스 | 미국 | EksoNR | 하지 외골격, 병원 재활 | 미국 식품의약국 허가(2022), 뇌졸중 포함 | 사용 세션·걸음 데이터 축적 | [미국 식품의약국 510(k) 요약](https://fda.innolitics.com/device/K220988), [Future Market Insights](https://www.futuremarketinsights.com/reports/rehabilitation-exoskeletons-market) |
| 라이프워드 (옛 리워크) | 이스라엘·미국 | ReStore, ReWalk 7 | 소프트 발목 엑소수트, 개인용 외골격 | ReStore 미국 식품의약국 허가(2019, 뇌졸중 편마비), ReWalk 7 (2025) | 양쪽 발 관성 센서로 보행 시점 감지, 케이블 구동 | [미국 식품의약국 510(k) 요약](https://fda.innolitics.com/device/K190337) |
| 바이오닉 | 미국 | InMotion ARM | 엔드이펙터형 팔 로봇 | 미국 식품의약국 2등급 510(k) 면제 등록 | 필요한 만큼만 돕는 방식의 평면 팔 뻗기 훈련 | [Edgepedia](https://www.edgepedia.org/inmotion-arm) |
| 마이오모 | 미국 | MyoPro | 팔꿈치·손목·손 동력 보조기 | 미국 메디케어 파트 B 급여(2026) | 근전도로 사용자의 근육 신호를 읽어 움직임 | [Myomo](https://myomo.com/myopro-insurance-coverage-2026/) |
| 하모닉 바이오닉스 | 미국 | Harmony SHR | 양팔 상지 외골격 | 미국 식품의약국 등록(2023) | 어깨뼈와 위팔뼈의 자연스러운 움직임을 따라감 | [Harmonic Bionics](https://harmonicbionics.com/about/news/harmonic-bionics-announces-commercial-launch-of-the-harmony-shr-robotic-rehabilitation-system-following-fda-registration/) |
| 이마고 리햅 (하버드 위스) | 미국 | 소프트 로봇 장갑 | 손 재활 소프트 장갑 | 2021년 상용화 목적 출범, 허가 여부 확인 못 함 | 공기 주머니로 손가락을 굽히고 펴며, 가정·원격 재활 목표 | [Wyss Institute](https://wyss.harvard.edu/technology/soft-robotic-glove/) |
| 호코마 | 스위스 | Lokomat | 트레드밀형 하지 외골격 | 상용 제품, 허가 번호 확인 못 함 | 체중 지지 트레드밀 보행 훈련 | [Lokomat 메타분석](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2023.1260652/full) |
| 사이버다인 | 일본 | Medical HAL 하지형 | 하지 외골격 | 유럽연합·미국 의료기기 허가 | 피부 표면의 생체 전기 신호로 착용자 의도를 읽어 제어 | [CYBERDYNE](https://www.cyberdyne.jp/en/products/hal-lowerlimb-medical) |
| 상하이 쓰이 (Syrebo) | 중국 | 손 재활 로봇 장갑 | 공기압 소프트 장갑 | 회사가 미국 식품의약국 등록 발표(2021) | 공기압 인공 근육 구동 | [Syrebo](https://www.syrebo.com/news/congratulations-syrebo-obtained-fda-certifica-44529873) |
| 푸리에 인텔리전스 | 중국 | ExoMotus M4 | 하지 보행 재활 장비 | 유럽 의료기기 데이터베이스 등록 기록(2026) | 기술 세부 확인 못 함 | [deviCERTS](https://devicerts.com/devices/fourier-rehab-m4l02g-m4l02m) |

### 3.3 비교에서 보이는 점

- **보행(하지)**: 한국은 병원용 보행 재활 로봇과 가벼운 엉덩관절 보조 로봇에서 상용 제품과 국내 허가를 갖췄고, 큐렉소 모닝워크는 미국·유럽 인증, 삼성 GEMS-H는 미국 식품의약국 허가를 받았어요. 미국·이스라엘 쪽은 개인용 외골격과 뇌졸중용 소프트 엑소수트까지 허가받았어요.
- **팔·손**: 미국은 InMotion ARM, MyoPro, Harmony SHR, 소프트 로봇 장갑처럼 상지·손 상용 제품이 여럿 확인됐고, MyoPro는 보험 급여도 있어요. 한국은 상지 재활 로봇 가밀로와 센서 장갑인 라파엘 스마트 글러브가 확인됐고, 국내 상용 손 외골격·소프트 로봇 장갑은 이번 조사에서 확인 못 했어요. 연구로는 서울대 엑소 글로브 같은 소프트 손 로봇 연구가 있어요. ([서울대학교 연구성과](https://www.snu.ac.kr/research/highlights?bbsidx=125887&md=v))
- **의도 인식·인공지능**: 일본 HAL은 생체 전기 신호로 의도를 읽는 방식을 상용 제품에 넣었고, 미국 MyoPro는 근전도를 써요. 한국 엔젤로보틱스는 센서와 행동 예측, 온디바이스 인공지능으로 의도를 파악한다고 밝히고, 뇌 신호를 로봇 동작으로 잇는 Brain-to-Robot 연구를 초기 단계로 진행 중이에요.

## 4. 더 연구해야 할 부분 (남은 과제)

**결론: 로봇이 "움직이는 것"은 이미 상용화됐지만, "누구에게, 얼마나, 어떻게 도와야 회복이 더 잘 되는가"와 "환자 스스로 움직이려는 의도를 정확히 읽는 것", "병원 밖 집에서도 쓸 수 있게 하는 것"이 아직 남아 있어요.**

1. **훈련 용량과 적용 방법**: 코크란 보행 고찰은 기기를 얼마나 자주, 얼마나 오래 써야 하는지 더 연구가 필요하다고 했고, 팔 고찰도 언제, 얼마나 써야 하는지 모른다고 했어요. Lokomat 메타분석은 적용 방식을 강화하거나 더 민감한 평가 기준이 필요하다고 했어요. ([코크란 보행](https://www.cochrane.org/evidence/CD006185_do-electronic-or-robotic-gait-training-devices-help-people-walk-better-after-stroke), [코크란 팔](https://www.cochrane.org/evidence/CD006876_electromechanical-assisted-training-improving-arm-function-and-disability-after-stroke), [Lokomat 메타분석](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2023.1260652/full))
2. **스스로 힘을 쓰게 하는 제어**: 현재 로봇 제어는 환자의 자발적 운동 노력을 충분히 끌어내지 못한다는 지적이 있고, 뇌파 기반 중심 의도 방식과 근전도 기반 말초 노력 방식 모두 한계가 있다고 정리됐어요. ([Frontiers 관점 논문](https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2023.1329927/full))
3. **의도 인식의 신뢰성**: 뇌파·근전도를 함께 쓰는 방식은 잡음, 사람 사이의 차이와 측정 회차 사이의 차이, 과적합, 부족한 임상 데이터, 해석 가능성, 동기화 오차, 기기 안 연산 한계가 임상 적용을 막고 있어요. ([뇌파-근전도 융합 뇌-컴퓨터 인터페이스 비평 고찰](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609253/)) 뇌-컴퓨터 인터페이스 손 로봇 연구는 기술·임상 결과를 평가하는 표준 절차가 필요하다고 했어요. ([J NeuroEngineering Rehabil](https://link.springer.com/article/10.1186/s12984-021-00820-8))
4. **개인 맞춤과 기계학습**: 재활 로봇 계량서지 연구는 앞으로 기계학습, 차원 축소, 특징 공학을 적용해 알고리즘의 속도와 정확도를 높여야 한다고 했어요. ([Frontiers in Public Health](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2021.806723/full))
5. **가정용·저가·안전**: 효과가 검증된 로봇 대부분은 크고 전문가가 기관에서 조작해야 하며, 원격 재활에 맞게 검증된 기기는 적다고 했어요. 가정용 기기는 고장 나도 안전하고 대부분의 환자가 살 수 있는 가격이어야 해요. ([Frontiers 관점 논문](https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2023.1329927/full)) 가정용 상지 재활 기기 설계 38종을 본 고찰에서는 26종이 대상 환자의 기능이나 목표 과제를 밝히지 않았고, 보상 동작을 감지하는 설계는 3종뿐이었어요. ([가정용 상지 재활 메카트로닉스 주제범위 고찰](https://pmc.ncbi.nlm.nih.gov/articles/PMC10329803/)) 계량서지 연구도 대량생산과 저비용을 과제로 꼽았어요.
6. **진료 지침과의 간격**: 상지 로봇 재활 관련 지침들을 검토한 연구는 연구 근거와 실제 진료 사이에 간격이 있고, 지침의 적용 가능성을 개선해야 한다고 했어요. ([Eur J Phys Rehabil Med 2021](https://flore.unifi.it/retrieve/894e23ec-8c87-4f79-9c97-5397741efde9/R33Y2021N02A0238.pdf))

### 데이터·인공지능 쪽에서 이어 갈 만한 주제 (제안)

- 근전도·뇌파 신호로 손 동작 의도를 분류하는 모델 비교와 평가 (사람 간 차이, 회차 간 차이에 강한지)
- 재활 로봇 사용 기록(걸음 수, 보조력, 속도)으로 회복 정도를 예측하거나 개인별 보조를 맞추는 분석
- 카메라 영상으로 손 동작 의도를 읽는 방식처럼 생체 신호 없이 데이터를 쓰는 접근
- 가정용 재활 데이터와 보상 동작 감지

## 출처

1. Cochrane, Electromechanical-assisted training for walking after stroke (2025): https://www.cochrane.org/evidence/CD006185_do-electronic-or-robotic-gait-training-devices-help-people-walk-better-after-stroke
2. Cochrane, Electromechanical and robot-assisted arm training after stroke: https://www.cochrane.org/evidence/CD006876_electromechanical-assisted-training-improving-arm-function-and-disability-after-stroke
3. 미국심장협회·미국뇌졸중협회 2016 뇌졸중 재활 지침 PDF: https://northeastrehab.com/wp-content/uploads/2017/08/AHA-ASA-Adult-Stroke-Rehabilitation-and-Recovery-2016.pdf
4. 상지 로봇 재활 지침 체계적 고찰, Eur J Phys Rehabil Med 2021: https://flore.unifi.it/retrieve/894e23ec-8c87-4f79-9c97-5397741efde9/R33Y2021N02A0238.pdf
5. 재활 로봇 계량서지 분석 2010~2020, Frontiers in Public Health 2022: https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2021.806723/full
6. Lokomat 체계적 고찰·메타분석, Frontiers in Neurology 2023: https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2023.1260652/full
7. 소프트 로봇 장갑 메타분석, Brain Sciences 2023: https://www.mdpi.com/2076-3425/13/6/900
8. 뇌-컴퓨터 인터페이스 손 로봇 체계적 고찰, J NeuroEngineering Rehabil 2021: https://link.springer.com/article/10.1186/s12984-021-00820-8
9. 뇌파-근전도 융합 뇌-컴퓨터 인터페이스 비평 고찰: https://pmc.ncbi.nlm.nih.gov/articles/PMC13609253/
10. 표면 근전도 외골격 의도 인식 고찰: https://pmc.ncbi.nlm.nih.gov/articles/PMC12031416/
11. 개인 맞춤 원격 재활 로봇 관점 논문, Frontiers 2023: https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2023.1329927/full
12. 가정용 상지 재활 메카트로닉스 주제범위 고찰: https://pmc.ncbi.nlm.nih.gov/articles/PMC10329803/
13. 지능형 소프트 손 외골격 체계적 문헌 고찰: https://www.mdpi.com/2218-6581/15/5/99
14. 손 재활 로봇 시스템 과거·현재·미래, Technologies 2025: https://doi.org/10.3390/technologies13010037
15. 뇌졸중 회복을 위한 손 외골격 체계적 고찰, Scientific African 2025: https://doi.org/10.1016/j.sciaf.2025.e03133
16. Slade 외, 개인 맞춤 외골격 보조 최적화, Nature 2022: https://doi.org/10.1038/s41586-022-05191-1
17. EksoNR 관찰 연구, Med Sci Monit 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC10355131/
18. 서울대·카이스트 착용형 손 로봇 의도 예측: https://www.snu.ac.kr/research/highlights?bbsidx=125887&md=v
19. 미국 식품의약국 동력 외골격 PHL 510(k) 목록: https://510kdb.com/product-code/phl/
20. EksoNR 510(k) K220988: https://fda.innolitics.com/device/K220988
21. ReWalk Restore 510(k) K190337: https://fda.innolitics.com/device/K190337
22. Samsung GEMS-H 510(k) K213452: https://fda.innolitics.com/device/K213452
23. Samsung GEMS 정리, Edgepedia: https://www.edgepedia.org/samsung-gems
24. ReWalk 7 미국 식품의약국 허가, Lifeward: https://ir.rewalk.com/news-releases/news-release-details/fda-issues-clearance-rewalk-7-exoskeleton
25. CYBERDYNE Medical HAL 하지형: https://www.cyberdyne.jp/en/products/hal-lowerlimb-medical
26. InMotion ARM, Edgepedia: https://www.edgepedia.org/inmotion-arm
27. Myomo 보험 급여 안내 2026: https://myomo.com/myopro-insurance-coverage-2026/
28. Harmonic Bionics Harmony SHR 상용 출시: https://harmonicbionics.com/about/news/harmonic-bionics-announces-commercial-launch-of-the-harmony-shr-robotic-rehabilitation-system-following-fda-registration/
29. 하버드 위스 연구소 소프트 로봇 장갑: https://wyss.harvard.edu/technology/soft-robotic-glove/
30. Syrebo 미국 식품의약국 등록 발표: https://www.syrebo.com/news/congratulations-syrebo-obtained-fda-certifica-44529873
31. 푸리에 ExoMotus M4 유럽 등록, deviCERTS: https://devicerts.com/devices/fourier-rehab-m4l02g-m4l02m
32. 전자신문, 로봇 보행훈련 선별급여·엔젤렉스 M20: https://www.etnews.com/20221228000155
33. 뉴스핌, 로봇 보행 급여 대상 확대: https://www.newspim.com/news/view/20260803000081
34. 메디파나뉴스, 엔젤로보틱스 사업 전략 (2026.09): https://www.medipana.com/news/articleView.html?idxno=417507
35. 파이낸스스코프, 엔젤렉스 M20 (2025.03): https://www.finance-scope.com/article/view/scp202503210007
36. 뉴스핌, 큐렉소 모닝워크 유럽 MDR (2026.03): https://www.newspim.com/news/view/20260309000770
37. 코스모로보틱스 EAM 식약처 허가 기록: https://www.aesthetic-intelligence.ai/registry/device/2018004759
38. 현대 X-ble MEX 식약처 허가, Mobility Management: https://mobilitymgmt.com/hyundai-exoskeleton-receives-south-korean-clearance-seeks-us-certification/
39. 헥사휴먼케어 HECTOR H30A, 한국로봇산업협회: https://www.k-robot.co.kr/k-robot/view.php?idx=146130
40. 헥사로보틱스 식약처 허가 기록: https://www.aesthetic-intelligence.ai/registry/manufacturer/(%EC%A3%BC)%ED%97%A5%EC%82%AC%EB%A1%9C%EB%B3%B4%ED%8B%B1%EC%8A%A4
41. 위로보틱스 윔 보도 (2026.04): https://www.wirobotics.com/media/newsDetail?idx=164
42. 네오펙트 연혁: https://www.neofect.com/kr/history
43. 맨엔텔 가밀로 식약처 허가 기록: https://www.aesthetic-intelligence.ai/registry/device/2018001202
44. 피앤에스로보틱스 식약처 허가 기록: https://www.aesthetic-intelligence.ai/registry/device/2015002172
45. 피앤에스로보틱스 워크봇: https://www.walkbot.co.kr/kr/product-introduction.php
46. 봇핏 기업 판매, 아시아투데이: https://www.asiatoday.co.kr/kn/view.php?key=20241224010013149
47. 재활 외골격 시장, Future Market Insights: https://www.futuremarketinsights.com/reports/rehabilitation-exoskeletons-market
48. 기존 작업: report_ko.md, data/publications_by_year.csv, data/korea/korea_publications_by_year.csv, data/research_themes.csv, data/korea/korea_companies.csv
