# 🧭 MoneyCompass (금융나침반)

> **"다람쥐가 도토리를 모으듯, 당신의 자산을 차곡차곡 모으는 길잡이가 되어드립니다."**

## 1. 프로젝트 개요
**MoneyCompass**는 사용자의 금융 데이터를 기반으로 최적의 예적금 상품을 추천하고, 다양한 금융 정보(환율, 주식 뉴스, 현물 자산 등)를 시각화하여 제공하는 금융 상품 비교 및 추천 플랫폼입니다.

단순한 상품 나열을 넘어, **생성형 AI(ChatGPT)**를 도입하여 사용자의 자연어 질문에 맞춰 DB 내의 실제 금융 상품을 분석·추천해주는 **지능형 챗봇 서비스**를 제공합니다.

* **개발 기간**: 2025.12.05 ~ 2025.12.24 (약 3주)

## 2. 팀원 소개 및 역할 분담 (R&R)

| 이름 (직책) | 담당 파트 | 상세 역할 및 기여 |
| :---: | :---: | :--- |
| **김정민**<br>(팀장, FE) | **Frontend**<br>**Data Viz** | • **프론트엔드 아키텍처 설계**: Vue 3 + Pinia 기반 상태 관리 및 컴포넌트 구조화<br>• **금융 상품 서비스**: 예적금 데이터 렌더링, 목록/상세 조회 UI, 필터링 구현<br>• **데이터 시각화**: Chart.js를 활용한 금리 비교 및 현물(금/은) 시세 그래프 구현<br>• **관심 종목 관리**: 찜하기(Like) 기능, 마이페이지 내 관심 상품 포트폴리오 UI<br>• **사용자 경험(UX)**: 프로필 페이지 및 전체적인 UI/UX 디자인 폴리싱 |
| **오주희**<br>(팀원, BE) | **Backend Lead**<br>**AI & Map** | • **백엔드 API 설계**: Django REST Framework 기반 RESTful API 구축<br>• **회원 커스터마이징**: Custom User 모델 기반 투자 성향·연봉·자산 데이터 관리 및 프로필 로직 구현<br>• **지도/위치 서비스**: Kakao Maps/Mobility API 연동, 은행 검색 및 최적 경로 안내<br>• **생성형 AI 챗봇**: OpenAI API 연동, RAG 기반 상품 추천 로직, 페르소나(토리) 설정<br>• **금융 추천 알고리즘**: 사용자 더미 데이터 기반 유사도 추천 알고리즘 구현<br>• **커뮤니티**: 게시판 CRUD 및 댓글 시스템, 마일리지(도토리) 적립 로직 구현 |

## 3. 개발 환경 및 기술 스택

### Backend
![Python](https://img.shields.io/badge/Python-3.11.x-3776AB?style=flat&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?style=flat&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-3.14-a30f2d?style=flat&logo=django&logoColor=white)

### Frontend
![Node.js](https://img.shields.io/badge/Node.js-22.x-339933?style=flat&logo=nodedotjs&logoColor=white)
![Vue.js](https://img.shields.io/badge/Vue.js-3-4FC08D?style=flat&logo=vue.js&logoColor=white)
![Pinia](https://img.shields.io/badge/Pinia-State_Management-yellow?style=flat&logo=vue.js&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-UI-563D7C?style=flat&logo=bootstrap&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-Visualization-F5788D?style=flat&logo=chart.js&logoColor=white)

### APIs & Libraries
* **Finance**: 금융감독원 예적금 API, 한국수출입은행 환율 API
* **Map/Mobility**: Kakao Maps API, Kakao Mobility API
* **AI**: OpenAI API
* **Content**: Youtube Data API v3, Naver Search API

## 4. 핵심 기능 및 AI 활용 기술

### 🤖 1. 생성형 AI 금융 챗봇 '토리'
단순한 일상 대화뿐만 아니라, **RAG (Retrieval-Augmented Generation)** 방식을 활용하여 우리 서비스 DB에 있는 실제 금융 상품 정보를 기반으로 답변합니다.

* **페르소나(Persona) 부여**: "금융 비서 다람쥐 토리"라는 시스템 프롬프트를 설정하여, 친근한 어조(~해요, 🐿️)로 답변하도록 설계했습니다.
* **RAG (검색 증강 생성) 구현**:
    1. 사용자 질문에서 '적금', '예금', '낮은 금리' 등의 키워드를 추출합니다.
    2. Django ORM을 통해 DB에서 조건에 맞는 상품(예: 금리 상위 3개)을 조회합니다.
    3. 조회된 데이터를 프롬프트에 문맥(Context)으로 주입하여 GPT에게 전달합니다.
    4. GPT가 해당 데이터를 바탕으로 자연스러운 추천 멘트를 생성합니다.
* **상호작용 강화**: 답변 내에 상품 상세 페이지로 이동할 수 있는 `<a>` 링크를 동적으로 생성하여, 사용자가 대화 중 즉시 상품 가입 화면으로 이동할 수 있습니다.

### 🐿️ 2. 맞춤형 금융 상품 추천 알고리즘
* **추천 기능**:
회원의 정보와 비슷한 금융 상품을 추천하기 위해 상품명, 성별, 투자성향, 연봉, 주거래은행, 나이 칼럼인 더미데이터를 만들어 ProductRecommendation 테이블을 생성했습니다. 그리고 더미 데이터의 출처를 머니컴퍼스 사이트로 하기 위해서 생성한 테이블의 유저들을 모두 회원 정보로 등록했습니다.
[추천 프로세스]
후보군 생성 (Candidate Generation): ProductRecommendation 테이블에서 사용자 성향 및 연봉 수준이 유사한 데이터 그룹을 1차 필터링합니다.

다차원 가중치 연산 (Scoring): 추출된 후보군을 대상으로 아래 세 가지 핵심 지표를 수치화합니다.

금리 적합도 (Interest Rate Match): 투자 성향(보수/안정/공격)에 따라 선호 금리 구간을 설정하여 점수를 차등 부여합니다.

운용 기간 최적화 (Duration Alignment): 사용자의 투자 호흡에 맞춰 6개월/12개월 등의 예치 기간별 가중치를 부여합니다.

유사 집단 선호도 (Demographic Popularity): 사용자의 연령대와 상품 가입자 평균 연령의 근접도, 그리고 상품의 누적 인기 점수를 합산합니다.(인기 점수:
나와 비슷한 조건을 가진 사람들이 실제로 얼마나 많이 선택했는가(가입 빈도)"**를 의미하는 척도)

최종 랭킹 (Ranking): 합산 총점이 높은 상위 5개의 상품을 추출하여 사용자에게 최종 제안합니다.

### 🗺️ 3. 위치 기반 은행 서비스
* **은행 찾기**: 현재 위치 또는 지정 위치 주변의 은행을 마커로 시각화
* **경로 안내**: '멀티캠퍼스 역삼' 등 주요 거점에서 선택한 은행까지의 도보/차량 경로를 Polyline으로 지도 위에 표시

## 5. 시스템 설계 (Architecture & ERD)

### 🏗️ 시스템 아키텍처
Client(Vue.js)는 Axios를 통해 Server(Django)와 비동기 통신하며, Server는 외부 금융 API 및 OpenAI API와 통신하여 데이터를 가공 후 전달합니다.
### 📊 ERD (Entity Relationship Diagram)
![MoneyCompass ERD](./assets/ERD.png)

## 6. 사용자 유스케이스 (User Scenarios)
![Use Case Diagram](./assets/UseCaseDiagram.png)

## 7. 프로젝트 후기 및 향후 계획

### 💡 느낀 점
* **김정민**: "계획이 정밀할수록 개발 속도와 안정성이 높아짐을 체감하였고 변수명, 커밋 메시지 등 팀원 간 규칙 합의가 협업 효율에 큰 영향을 미침을 배웠습니다. 또한 프론트엔드 컴포넌트 구조화의 중요성을 깊이 체감했습니다."
* **오주희**: “기능 구현보다 초기 설계와 데이터 신뢰성이 서비스 완성도를 좌우한다는 점을 체감했고, 백엔드는 다양한 기술을 연결하며 사용자 경험에 직접적인 영향을 주는 핵심 역할이라는 것을 배웠습니다. ”

### 🚀 향후 발전 계획
* **AI 고도화**: 랭체인(LangChain)을 도입하여 대화 문맥(Context) 유지 기능 강화
* **마일리지 사용처**: 모은 도토리로 기프티콘 교환 또는 도토리를 활용한 미니 게임 구현, 도토리 보유 랭킹에 따른 실제 혜택 시스템 도입 등
* **배포**: Docker 및 AWS EC2를 활용한 서비스 실제 배포

## 8. 핵심 기능 실행 화면

각 기능의 실제 구현 화면입니다.

### A. 메인 페이지 구성
> 네비게이션 바, 메인 배너, 기타 기능 대시보드가 포함된 메인 화면입니다.
![메인 페이지](./assets/result_A_main_1.JPG)
![메인 페이지](./assets/result_A_main_2.JPG)

### B. 회원 커스터마이징 (회원가입/로그인)
> 회원가입과 로그인, 회원정보수정 화면입니다.
![회원가입](./assets/result_B_signup_2.JPG)
![로그인](./assets/result_B_signup_1.JPG)

### C. 예적금 데이터 저장
> 금융감독원 API로부터 예적금 데이터를 받아와 DB에 저장하는 관리자 기능입니다.
![예적금 데이터 저장](./assets/result_C_data_save.JPG)

### D. 예적금 목록 조회
> 전체 예금 및 적금 상품 목록을 은행별, 검색어로 필터링하여 조회합니다.
![예적금 목록 조회](./assets/result_D_list.JPG)

### E. 예적금 상세 조회
> 특정 상품의 가입 조건, 우대 금리 조건 등 상세 정보를 확인합니다.
![예적금 상세 조회](./assets/result_E_detail.JPG)

### F. 현물 상품 시각화
> 금/은 등 현물 자산의 시세 변동 추이를 Chart.js 그래프로 시각화했습니다.
![현물 상품 시각화](./assets/result_F_chart.JPG)

### G. 관심 종목 검색
> 사용자가 원하는 조건이나 키워드로 특정 금융 상품을 검색합니다.
![관심 종목 검색](./assets/result_G_search_1.JPG)
![관심 종목 검색](./assets/result_G_search_2.JPG)

### H. 관심 종목 상세 보기 (찜하기)
> '찜하기' 버튼을 누른 관심 상품들을 모아보고 상세 내용을 확인합니다.
![관심 종목 상세](./assets/result_H_liked.JPG)

### I. 근처 은행 검색
> Kakao Map API를 활용하여 현재 위치 또는 지정 위치 주변의 은행을 마커로 표시합니다.
![근처 은행 검색](./assets/result_I_map.JPG)

### J. 경로 안내 기능
> 선택한 은행 지점까지의 최적 경로(도보/차량)를 지도 위에 Polyline으로 안내합니다.
![경로 안내](./assets/result_J_route.JPG)

### K. 커뮤니티 기능
> 금융 정보를 공유하는 게시판으로, 게시글 작성/수정/삭제 및 댓글 기능이 구현되어 있습니다.
![커뮤니티](./assets/result_K_community_1.JPG)
![커뮤니티](./assets/result_K_community_2.JPG)

### L. 프로필 페이지
> 사용자의 기본 정보 수정, 찜한 상품 목록 그래프, 보유 도토리(마일리지) 현황을 확인합니다.
![프로필 페이지](./assets/result_L_profile.JPG)

### M. 금융 상품 추천 (알고리즘 & AI 챗봇)
> 사용자 더미 데이터 기반 알고리즘 추천 결과와 AI 챗봇 '토리'의 대화형 추천 화면입니다.
![금융 상품 추천](./assets/result_M_recommend_1.JPG)
![챗봇](./assets/result_M_recommend_2.JPG)
---
Copyright © 2025 MoneyCompass Team. All rights reserved.