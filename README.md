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

* [예금 API](https://finlife.fss.or.kr/finlife/api/fdrmDpstApi/list.do?menuNo=700052)
* [적금 API](https://finlife.fss.or.kr/finlife/api/fdrmEntyApi/list.do?menuNo=700053)
* [카카오 지도 API](https://apis.map.kakao.com/)
* [OpenAI GPT API](https://platform.openai.com/)
* [Binance API (암호화폐 시세 조회)](https://binance-docs.github.io/apidocs/spot/en/#public-rest-api)  
* [YouTube Data API v3](https://developers.google.com/youtube/v3)  
* 네이버 금융 크롤링 (비공식, HTML 파싱 기반, bs4)
---
## 🤖 금융 상품 추천 알고리즘



## 🧩 주요 기능 소개

### 🧠 추천 시스템 & 챗봇

- OpenAI + LangChain 연동 챗봇: 자연어 기반 금융상품 추천
- 유저 프로필 기반 추천: 나이, 자산, 연봉 등 객관적 기준으로 상품 추천

### 💸 금융 기능

- 예적금 비교/검색/정렬: 조건 필터링 및 금리 비교
- 은행 찾기 지도: Kakao Map 기반 주변 은행 위치 제공
- 상품 찜 기능: 나만의 관심 금융상품 저장

### 📈 데이터 시각화

- 주식/코인 자산 비교 차트: 마우스 오버로 특정 시점 가격 확인
- 관심 영상 제공: YouTube API 기반 관심 종목 최신 영상 제공

### 🧑‍💻 커뮤니티

- 게시판 기능: 게시글 CRUD + 댓글 기능
- 권한 분리: 작성자만 글/댓글 수정 및 삭제 가능

### 👥 인증 시스템

- 소셜 로그인: Google / GitHub
- JWT 기반 인증: 보안성과 모바일 친화성 확보

### 🌐 인프라 구성

- EC2 + Docker + Nginx + Gunicorn 기반 실서비스 인프라 구축
- HTTPS 보안 및 CORS 대응 완료
- 404, 500 등 에러 페이지 처리


---

## 🧪 트러블슈팅 및 회고

### 🔧 CORS 정책 문제

- **문제**: 프론트엔드에서 백엔드 API 요청 시 CORS 오류 발생  
- **해결**: `CORS_ALLOWED_ORIGINS`에 프론트 기존 aws 주소에서 (`https://tikkle.r-e.kr`)로 명시하여 해결  
- **배운 점**: HTTPS 주소와 정확한 포트까지 포함해야 허용됨



### 🔧 소셜 로그인 Redirect 오류

- **문제**: Google/GitHub 로그인 후 콜백시 토큰 발급 오류 발생
- **해결**: Django `LOGIN_REDIRECT_URL`을 백엔드 주소로 작성하여 로그인 성공시 토큰 발급하여 프론트 주소로 리다이렉트하도록 뷰 함수 작성
- **배운 점**: 라이브러리를 사용하여도 적절한 수준에서의 custom과 공식문서의 중요성 재고 



### 🔧 정렬 및 필터링 로직 버그

- **문제**: 예적금 리스트에서 조건별 정렬이 제대로 적용되지 않음  
- **해결**: Vue에서 reactive 상태 관리 방식(`ref` → `computed` → `watch`)을 적절히 수정  
- **배운 점**: 사용자 입력과 렌더링 시점의 타이밍 차이를 고려한 데이터 흐름 설계 필요



### 🔧 AI 추천 결과 부정확

- **문제**: 챗봇의 금융 상품 추천이 모호하거나 존재하지 않는 상품 출력  
- **해결**: LangChain 프롬프트 조건을 구체화하고 사용자 입력 데이터를 명확히 전달  
- **배운 점**: 프롬프트 엔지니어링의 중요성과 사용자 질문 가이딩의 필요성 체감



### 🔧 정적 파일 미출력 (배포 시)

- **문제**: 배포서버 Vue 빌드 과정에서 서버 CPU 사용률이 과도하게 상승하여 인스턴스가 다운되는 현상  
- **해결**: 로컬에서 Vue 빌드 후 dist폴더 EC2로 전송, Nginx 컨테이너의 정적 파일 경로(`/usr/share/nginx/html`)에 수동 배포
- **배운 점**: 클라우드 인스턴스의 리소스 한계를 고려한 초기 빌드 전략 수립의 중요성 체감 
