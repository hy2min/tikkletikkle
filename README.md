# 💸 티끌 티끌 (TikkleTikkle)

> "당신의 재테크 파트너, 티끌티끌 🤝 작은 금융정보도 소중히, 하나하나 쌓아드립니다."

---

## 🔗 배포 주소

* **배포 URL**: [http://tikkle.r-e.kr](http://tikkle.r-e.kr)


---

## ⏱️ 프로젝트 기간

2025.05.22 \~ 2025.05.27

---

## 👨‍👩‍👧 팀원 소개

|[신진우](https://github.com/sinjinwoo)|[이혜민](https://github.com/hy2min/)|
| :------------------------------------------------------------: | :----------------------------------------------------------: |
| ![sinjinwoo](https://avatars.githubusercontent.com/sinjinwoo?v=4) | ![hy2min](https://avatars.githubusercontent.com/hy2min?v=4) |

---

## 🛠️ 기술 스택

<br>
<img src="https://img.shields.io/badge/vue.js-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white"/> 
<img src="https://img.shields.io/badge/vuetify-1867C0?style=flat-square&logo=vuetify&logoColor=white"/>
<img src="https://img.shields.io/badge/django-092E20?style=flat-square&logo=django&logoColor=white"/> 
<img src="https://img.shields.io/badge/sqlite-003B57?style=flat-square&logo=sqlite&logoColor=white"/> 
<img src="https://img.shields.io/badge/bootstrap-7952B3?style=flat-square&logo=bootstrap&logoColor=white"/> 
<img src="https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white"/>
<img src="https://img.shields.io/badge/LangChain-1e4b75?style=flat-square&logo=python&logoColor=white"/>

<br>


<img src="https://img.shields.io/badge/Amazon%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white"/>
<img src="https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white"/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/>
<img src="https://img.shields.io/badge/Gunicorn-499848?style=flat-square&logo=gunicorn&logoColor=white"/>

---

## 🖥️ 서버 아키텍처 구성
    
 -  **EC2**: 클라우드 서버 호스팅  
 - **Nginx**: 정적 파일 서빙 및 리버스 프록시  
 - **Docker**: 컨테이너 기반 배포  
 - **Gunicorn**: Django WSGI 애플리케이션 실행
 
 ![alt text](images/architecture.png)

---

## 📈 ERD

![ERD](images/erd.png)

---

## 📂 API 

* [예적금 API](https://finlife.fss.or.kr/finlife/api/fdrmDpstApi/list.do?menuNo=700052)
* [적금 API](https://finlife.fss.or.kr/finlife/api/fdrmEntyApi/list.do?menuNo=700053)
* [카카오 지도 API](https://apis.map.kakao.com/)
* [OpenAI GPT API](https://platform.openai.com/)
* [Binance API (암호화폐 시세 조회)](https://binance-docs.github.io/apidocs/spot/en/#public-rest-api)  
* [YouTube Data API v3](https://developers.google.com/youtube/v3)  
* 네이버 금융 크롤링 (비공식, HTML 파싱 기반, bs4)
---

## 🧠 주요 기능

* **예적금 비교**: 조건별 금리 확인 및 우대 금리 정보 표시
* **카카오 지도 기능**: 주소 기반 은행 탐색 
* **금유 상품 추천**: 사용자 프로필 및 채팅 기반 LangChain 맞춤형 추천
* **주식 및 금융 게시판**: 실시간 코인/주식 시세 , 사용자간 금융 정보 공유

### 🤖 AI 채팅 보통

* ChatGPT 기반 프롬포트 시스템
* 사용자 통계 + 채팅 문법 분석 기반 추천

---




## 💡 후기 및 회고

* 사용자 가정에서 실사할만한 금유 플랫폼 구현
* 실시간 데이터 처리, 채팅 프롬포트 최적화, 지도 API 등 다양한 기술 경험 추적
* Vue 컨포넌트 관리, Django Query 최적화, Nginx 배포 자동화 등 백프론트 협업 역량 강화

---

## 📌 향향후 계획

1. 사용자 리뷰 기능 금유 상품 평점 등급 분석합니다
2. 그리고 최적화 : 모든 API 응답에 대한 caching 가용성 고도화
3. 사용자 간 보고 권 기능 강화 (평가, 추천, 시설)
