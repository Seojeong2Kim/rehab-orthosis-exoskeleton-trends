# Rehab Orthosis & Exoskeleton Industry and Research Trends | 재활 보조기·외골격 산업 및 연구 동향

**Seojeong Kim (김서정)** · Market, company and publication-trend analysis with Tableau · Step 2 of a rehabilitation-robot portfolio

## Overview | 개요

**English.** This project maps the industry and research landscape of wrist, ankle and knee orthoses (braces) and rehabilitation wearable robots (exoskeletons), with a focus on stroke rehabilitation. It combines market-size estimates from several research firms, a survey of global and Korean companies and their locations, and yearly publication counts from OpenAlex. A second part looks at rehabilitation robots more broadly: global research trends, how far the technology has come, Korea compared with other countries, and remaining challenges. The results are shown in Tableau Public dashboards in Korean and English.

**한국어.** 손목·발목·무릎 보조기와 재활 착용형 로봇(외골격)의 산업과 연구 흐름을 뇌졸중 재활을 중심으로 정리했습니다. 여러 조사기관의 시장 규모 추정, 국내외 회사와 위치 조사, OpenAlex 연도별 논문 수를 모았습니다. 두 번째 부분에서는 재활 로봇 전체의 세계 연구 동향, 도달 수준, 국내외 비교, 남은 과제를 살펴봤습니다. 결과는 한국어·영어 타블로 퍼블릭 대시보드로 만들었습니다.

![Tableau dashboard overview (EN)](images/dashboard_en_overview.png)

## Dashboards and posts | 대시보드와 게시물

| Dashboard | 한국어 | English |
|---|---|---|
| Overview 전체 개요 | https://public.tableau.com/views/_17973216295690/sheet5 | https://public.tableau.com/views/RehabOrthosisExoskeletonIndustryandResearchTrendsEN/sheet5 |
| Korean industry 한국 산업 | https://public.tableau.com/views/_17973216295690/sheet11 | https://public.tableau.com/views/RehabOrthosisExoskeletonIndustryandResearchTrendsEN/sheet11 |
| Korean company locations 한국 회사 위치 | https://public.tableau.com/views/_17973216295690/sheet14 | https://public.tableau.com/views/RehabOrthosisExoskeletonIndustryandResearchTrendsEN/sheet14 |

- LinkedIn post (한국어): https://www.linkedin.com/posts/seojeong-kim-0b991b2a4_tableau-svaupqrxgruf-qzustwtpsrxasol-share-7538525388633931776-115S/
- LinkedIn post (English): https://www.linkedin.com/feed/update/urn:li:activity:7538714650369048576/
- Tableau Public profile: https://public.tableau.com/app/profile/.28237968

![Korean industry dashboard (EN)](images/dashboard_en_korea.png)
![Korean company locations dashboard (EN)](images/dashboard_en_locations.png)

## Data sources | 데이터 출처

- Market size | 시장 규모: GM Insights, The Business Research Company, Embla Medical (formerly Össur) annual report, Grand View Research, Future Market Insights, MarketsandMarkets. Estimates differ by firm because each defines the market differently. 조사기관마다 시장 정의가 달라 수치가 다름
- Publications | 논문 수: [OpenAlex](https://openalex.org/) title/abstract search, 2010–2025, and OpenAlex topic classification
- Country comparison | 나라별 비교: bibliometric study in Frontiers in Public Health (Web of Science, 2010–2020)
- Companies | 회사: company websites, press releases and public listings (sources are in the CSV files)
- Clinical evidence | 임상 근거: Cochrane reviews on robot-assisted gait and arm training after stroke

## Method | 방법

1. Collected market-size figures with source links into `data/market_size.csv` (`code/build_market_companies.py`).
2. Counted publications per year for 11 search terms with the OpenAlex API (`code/openalex.py`, `code/themes.py`).
3. Listed global and Korean companies, their body part, powered/passive type, region and location (`code/korea.py`).
4. Built preview charts (`code/charts.py`) and Tableau workbooks (Korean and English).
5. Summarized rehabilitation-robot research trends, maturity, country comparison and open challenges (`reports/`).

## Key findings | 주요 결과

**Part 1. Orthoses and exoskeletons | 1부. 보조기와 외골격**
- Conventional (passive) braces are a large, slow-growing market: the global orthopedic braces and supports market is estimated at USD 5.25 billion in 2025 and USD 9.0 billion in 2035 (GM Insights). | 세계 정형 보조기·지지대 시장 2025년 52.5억 달러, 2035년 90억 달러 전망
- Medical exoskeletons are forecast to grow from USD 509 million (2025) to USD 2.92 billion (2035), about 19.1% a year, much faster than braces. | 의료용 외골격 2025년 5.09억 달러 → 2035년 29.2억 달러, 연 19.1%
- Research on exoskeletons grew quickly: ankle exoskeleton papers rose from about 3 per year (2010–2012 average) to 74 in 2024 (about 25×), while ankle-foot orthosis papers grew only about 1.6× (OpenAlex). | 발목 외골격 논문 약 25배 증가, 족관절 보조기 논문은 약 1.6배
- Korean brace market estimates for 2025: USD 30.2 million (MarketsandMarkets) and USD 44.5 million (Grand View Research). | 한국 보조기 시장 2025년 3,020만~4,450만 달러

**Part 2. Rehabilitation robot research | 2부. 재활 로봇 연구**
- Research is shifting from robots that move the patient to systems that read the patient's intent: brain-computer interfaces, EMG/EEG signals, soft wearables and AI. | 환자 의도를 읽는 연구(뇌-컴퓨터 인터페이스, 생체 신호, 소프트 착용형, 인공지능)로 이동
- Gait and arm rehabilitation robots are approved and sold in the US, Europe and Korea. The Cochrane gait review found robot training added to usual therapy probably helps more people walk independently. | 보행·팔 재활 로봇은 상용화·허가 단계, 코크란 근거는 기존 치료에 더하면 도움이 될 수 있다는 수준
- Publications 2010–2020: US 819, China 603, Italy 444, Japan 221, UK 208, **Korea 187 (6th)**. | 재활 로봇 논문 수 한국 6위
- Korea is strong in hospital gait robots and hip-assist robots; commercial arm and hand products are mostly from overseas companies. | 한국은 병원용 보행 재활 로봇과 엉덩관절 보조 로봇에 강함
- Remaining challenges: training dose, control that encourages the patient's own effort, intent recognition across individuals, affordable and safe home devices, and standardized evaluation. | 남은 과제: 훈련량, 환자 스스로 힘을 쓰게 하는 제어, 개인차 있는 의도 인식, 가정용 기기, 표준 평가

![Publications by year](charts/05_publications_by_year.png)

## Folder structure | 폴더 구조

```
.
├── README.md
├── data/
│   ├── market_size.csv, companies.csv, publications_by_year.csv, research_themes.csv
│   ├── korea/             # Korean companies, counts, locations, milestones, publications
│   ├── en/                # English versions of the Tableau data
│   └── rehab_research/    # Part 2 data: countries, companies, clinical evidence, open challenges
├── code/                  # data collection and chart scripts | 데이터 수집·그래프 코드
├── charts/                # preview charts; charts/research2/ for Part 2
├── reports/               # Korean reports for Part 1 and Part 2 | 보고서
├── tableau/               # Tableau workbooks (xlsx, twbx), Korean and English
└── images/                # Tableau dashboard screenshots | 대시보드 화면
```

## How to run | 실행 방법

Run from the repository root. The OpenAlex scripts need internet access.
저장소 최상위 폴더에서 실행하세요. OpenAlex 코드는 인터넷 연결이 필요합니다.

```bash
pip install pandas matplotlib openpyxl requests
python code/build_market_companies.py
python code/openalex.py
python code/themes.py
python code/korea.py
python code/charts.py
python code/research2_charts.py
```
