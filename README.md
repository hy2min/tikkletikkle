# 💸 티끌 티끌 (TikkleTikkle)

> "당신의 재테크 파트너, 티끌티끌 🤝 작은 금융정보도 소중히, 하나하나 쌓아드립니다."

---

## 🔗 프로젝트 실행

### 🌐 배포 URL
- **서비스 주소**: [http://tikkle.r-e.kr](http://tikkle.r-e.kr)

---
### 🖥️ 로컬 실행 방법

> `release/local` 브랜치의 코드를 기준으로 진행합니다.


```bash
cd final_pjt_back
python -m venv venv
source venv/Script/activate
pip install -r requirements.txt
```
```python
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
```bash
cd sneat-1.0.0
npm i
npm run dev
```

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
## 🧭 와이어프레임

![와이어프레임](images/userflow.png)

---
## 🖥️ 서버 아키텍처 구성
    
 -  **EC2**: 클라우드 서버 호스팅  
 - **Nginx**: 정적 파일 서빙   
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

## 👨‍🔧 팀원별 역할 분담

### 🧑‍💻 신진우

- **담당 영역**: 사용자 인증, 자산 기반 정보 서비스, 인프라 및 배포
- **백엔드**
  - 사용자 계정 기능 구현  + 소셜 로그인 연동
  - 프로필 모델 및 금융 추천 알고리즘용 정보 설계 (나이, 자산, 연봉 등)
  - YouTube 관심 영상 저장 기능 구현 및 API 구성
  - 주식/코인 실시간 가격 데이터 수집 및 API 구성
- **프론트엔드**
  - 로그인/회원가입 페이지
  - 사용자 프로필 페이지 (조회/수정, 찜 목록, 저장 영상 등)
  - 유튜브 영상 검색 페이지
  - 주식/코인 실시간 가격 그래프 구현
- **배포**
  - AWS EC2 기반 전체 인프라 구성 (Docker, Nginx, Gunicorn)
  - HTTPS 인증서 설정 및 CORS 대응

---

### 🧑‍💻 이혜민

- **담당 영역**: 금융상품 추천 서비스 및 커뮤니티 콘텐츠
- **백엔드**
  - 예금/적금 상품 데이터 수집 및 필터링 로직 설계
  - 게시판 및 댓글 CRUD 기능 + 권한 처리
  - OpenAI,LangChain 기반 챗봇 연동 및 프롬프트 설계
  - Kakao Map API 기반 주변 은행 탐색 기능 구현
- **프론트엔드**
  - 예적금 목록 필터링/정렬 및 상세 페이지
  - 커뮤니티 게시판 및 댓글 작성/수정 UI
  - 챗봇 대화 인터페이스 및 추천 결과 출력
  - 은행 지도 검색 페이지

---

## 🤖 금융 상품 추천 알고리즘

**Langchain** 과 **OpenAI API**를 활용하여 사용자 맞춤형 금융 상품을 추천하는 챗봇을 구현
해당 알고리즘은 다음과 같은 방식으로 작동

#### LangChain 기반 대화 흐름 구성
- 사용자로부터 입력된 질문(`user_message`)을 수신하고, 이를 LangChain의 `RunnableWithMessageHistory`를 통해 처리합니다.
- 세션별 대화 기록은 `InMemoryChatMessageHistory`로 관리되어, 사용자별 맞춤 대화 흐름을 유지합니다.

#### 프롬프트 설계 (Prompt Engineering)
- 챗봇은 다음과 같은 템플릿 프롬프트를 기반으로 작동합니다:
  > “당신은 금융 전문가이며, 사용자 프로필과 페이지 기능을 고려해 질문에 응답합니다.  
  > 예금/적금 비교, 금융상품 추천, 주변 은행 검색 등의 기능을 안내하거나 추천을 제공합니다.”
- 이 프롬프트는 실제 사용자 입력과 결합되어 LLM(`gpt-3.5-turbo` 또는 `gpt-4o-mini`)으로 전달됩니다.

#### OpenAI API를 통한 응답 생성
- `ChatOpenAI` 객체를 통해 OpenAI의 GPT 모델이 질문에 대한 적절한 응답을 생성합니다.
- 모델은 `temperature=0.7`로 설정되어 비교적 창의적이면서도 일관된 답변을 생성하도록 조정되어 있습니다.

#### 프롬프트 코드 예시
![프롬프트 코드 예시](images/chatbot_prompts.png.png)

#### 사용자별 추천 제공
- 사용자 프로필 정보(나이, 연봉, 가입 상품 등)를 기반으로 GPT가 조건에 맞는 금융상품을 자연어로 추천합니다.
- 예:  
  > “고정 금리를 선호하는 30대 직장인이라면, 12개월 단리형 예금 상품(3.8%)을 추천드립니다.”

#### 실제 응답 예시
![챗봇 응답 예시](images/chatbot_example.png)

---

## 🧩 주요 기능 소개 (담당자 포함)

### 🧠 추천 시스템 & 챗봇 - *이혜민*

- OpenAI + LangChain 연동 챗봇   
  → 자연어 입력을 기반으로 사용자 맞춤 금융상품 추천  
- 유저 프로필 기반 추천   
  → 나이, 자산, 연봉 등의 정보를 바탕으로 추천

### 💸 금융 기능 - *이혜민*

- 예적금 상품 목록 필터링 및 정렬   
  → 예치 기간, 은행명, 금리 등을 기준으로 탐색 
- Kakao Map API 기반 주변 은행 찾기   
  → 사용자의 검색 기반으로 주변 금융기관 정보 제공
- 예적금 찜하기 기능   
  → 관심 있는 금융상품을 사용자별로 관리 

### 📈 데이터 시각화 - *신진우*

- 주식/코인 자산 차트 구현  
  → 실시간 시세 데이터 반영
- YouTube 관심 영상  
  → 관심 영상 조회 및 저장 

### 🧑‍💻 커뮤니티 - *이혜민*

- 게시글 및 댓글 CRUD 
- 권한 기반 접근 제어  
  → 본인만 수정/삭제 가능
- CBV를 이용한 페이지네이션

### 👥 인증 시스템 - *신진우*

- 소셜 로그인(Google, GitHub) 
- `dj-rest-auth` 기반 토큰 인증   
  → RESTful API와 프론트엔드 간 유연한 사용자 인증 
- 사용자 프로필 생성 및 수정 

### 🌐 인프라 구성
- EC2 + Docker + Nginx + Gunicorn 기반 실서비스 인프라 구축    
  → HTTPS 보안 및 CORS 대응 

---
## 🤖 생성형 AI 활용

프로젝트 중 발생한 예상치 못한 에러나 원인 불명의 동작에 대해 **생성형 AI** 를 디버깅 도구로 적극 활용하였습니다.  
콘솔 출력이나 로그로 파악하기 어려운 **오타, 변수명 오류, 논리적 문제**를 AI 분석을 통해 빠르게 발견하고 수정할 수 있어 개발 속도와 안정성이 향상되었습니다.

### 📌 활용 사례

- **로고 및 캐릭터 이미지 생성**  
  서비스 정체성을 표현할 수 있는 로고 및 마스코트 캐릭터 이미지를 생성형 AI에게 의뢰하여 제작.  

- **추천 알고리즘 설계 보조**  
  사용자 정보를 기반으로 금융 상품을 추천하는 로직을 기획할 때, 다양한 구조와 아이디어를 생성형 AI를 통해 브레인스토밍함

- **더미 데이터 자동 생성**  
  테스트용 가상의 금융 상품 데이터를 생성하여 추천 시스템과 페이지네이션 테스트에 활용

- **에러 메시지 해석 및 해결 전략 탐색**  
  Django, Vue, API 통신 오류 등 다양한 예외 상황에 대해 해결 방향이 잡히지 않을 경우 AI에게 질문하여 빠르게 접근

- **UI 및 문서 개선**  
  사용자 친화적인 UI 구현과 README 등의 문서 작성에 활용

---

## 🧪 트러블슈팅 및 회고

### 🔧 API 키 노출 (.env 파일)

- **문제**: Vue 빌드 시 `.env`에 직접 작성한 API 키가 `dist` 결과물에 포함되어 공개 노출됨  
- **배운 점**: 프론트엔드 환경변수는 빌드 시 정적으로 포함되므로, 민감 정보는 반드시 백엔드에서 관리해야 함

### 🔧 CORS 정책 문제 (배포 시)

- **문제**: 배포 후 프론트엔드에서 백엔드 API 요청 시 CORS 오류 발생  
- **해결**: `CORS_ALLOWED_ORIGINS`에 프론트 기존 aws 주소에서 (`https://tikkle.r-e.kr`)로 명시하여 해결  
- **배운 점**: HTTPS 주소와 정확한 포트까지 포함해야 허용됨

### 🔧 소셜 로그인 Redirect 오류

- **문제**: Google/GitHub 로그인 후 콜백시 토큰 발급 오류 발생
- **해결**: Django `LOGIN_REDIRECT_URL`을 백엔드 주소로 작성하여 로그인 성공시 토큰 발급하여 프론트 주소로 리다이렉트하도록 뷰 함수 작성
- **배운 점**: 라이브러리를 사용하여도 적절한 수준에서의 custom과 공식문서의 중요성 재고 

### 🔧 정적 파일 미출력 (배포 시)

- **문제**: 배포서버 Vue 빌드 과정에서 서버 CPU 사용률이 과도하게 상승하여 인스턴스가 다운되는 현상  
- **해결**: 로컬에서 Vue 빌드 후 dist폴더 EC2로 전송, Nginx 컨테이너의 정적 파일 경로(`/usr/share/nginx/html`)에 수동 배포
- **배운 점**: 클라우드 인스턴스의 리소스 한계를 고려한 초기 빌드 전략 수립의 중요성 체감 

### 🔧 Kakao Map API 인증 오류 (401 에러)

- **문제**: 지도 사용 시 인증 실패(401 에러) 발생  
- **해결**: Kakao Developers에 실제 배포 도메인(`https://tikkle.r-e.kr`) 등록  
- **배운 점**: 외부 API 사용 시 도메인 인증/등록은 필수 절차이며, 개발과 배포 환경 분리를 명확히 해야 함

### 🔧 JWT 인증 적용 실패

- **문제**: 소셜 로그인과 JWT 방식을 병행할 때 토큰 발급과 갱신 과정에서 오류 다수 발생  
- **해결**: JWT 대신 `dj-rest-auth`의 기본 TokenAuthentication 방식으로 전환  
- **배운 점**: 인증 방식은 프로젝트 초기 설계 단계에서 명확히 통일하고, 인증 흐름에 맞는 라이브러리 선택이 중요

### 🔧 닉네임 중복 확인 로직 오류

- **문제**: 닉네임 변경 시 기존 닉네임과 동일한 값에도 중복 확인 API가 호출되어 중복으로 처리됨  
- **해결**: 기존 닉네임을 `originalNickname`으로 저장하고, 현재 입력값과 비교하여 동일하면 API 호출 생략  
- **배운 점**: 불필요한 API 호출을 막기 위해 사용자 입력값과 기존 상태를 비교하는 로직이 필요


### 🔧 자산 비교 차트 미표시

- **문제**: 주식/코인 데이터는 정상 조회되었지만 차트가 렌더링되지 않음  
- **해결**: 데이터를 `ref`로 감싸고, `onMounted` 이후 데이터가 로딩된 시점에 차트 그리도록 비동기 처리  
- **배운 점**: 외부 데이터를 사용하는 경우 데이터 로딩 타이밍을 정확히 제어해야 함

### 🔧 404 페이지 미작동

- **문제**: 존재하지 않는 경로에서도 네비게이션 바만 뜨고 오류 페이지가 표시되지 않음  
- **해결**: Vue Router에 `path: '/:pathMatch(.*)*'` 형태의 라우트를 추가하여 404 컴포넌트 연결  
- **배운 점**: SPA 구조에서는 존재하지 않는 경로를 감지하는 404 라우팅 설정이 필수

### 🔧 정렬 및 필터링 로직 버그

- **문제**: 예적금 리스트에서 조건별 정렬이 제대로 적용되지 않음  
- **해결**: Vue에서 reactive 상태 관리 방식(`ref` → `computed` → `watch`)을 적절히 수정  
- **배운 점**: 사용자 입력과 렌더링 시점의 타이밍 차이를 고려한 데이터 흐름 설계 필요

### 🔧 AI 추천 결과 부정확

- **문제**: 챗봇의 금융 상품 추천이 모호하거나 존재하지 않는 상품 출력  
- **해결**: LangChain 프롬프트 조건을 구체화하고 사용자 입력 데이터를 명확히 전달  
- **배운 점**: 프롬프트 엔지니어링의 중요성과 사용자 질문 가이딩의 필요성 체감


### 🔧 예적금 세부 데이터 무한 로딩

- **문제**: 예적금 상세 페이지 진입 시, 관련 데이터가 무한 로딩되는 현상 발생  
- **원인**: Pinia store에서 `ref`로 선언한 데이터를 컴포넌트에서 `const xxx = store.xxx`로 직접 할당하면 반응성이 끊겨 갱신이 감지되지 않음  
- **해결**: `storeToRefs()`를 사용하여 store 내 `ref` 속성을 구조 분해 할당 → 반응성 유지  

### 🔧 CBV 전환 시 URL 파라미터 처리 오류
- **문제**: 댓글 삭제 API 호출 시 `post_pk`가 `serializer`에서 참조되지 않아 오류 발생  
- **해결**: `get_queryset()` 내부에서 `self.kwargs['post_pk']`를 명시적으로 지정하여 처리  
- **배운 점**: CBV 사용 시 URL 파라미터는 `self.kwargs`를 통해 명확히 전달해야 하며, View와 Serializer 간 역할 분리가 중요


### 🔧 금융감독원 API 로딩 지연

- **문제**: 상품 상세 페이지 진입 시 API 응답 지연으로 사용자 경험 저하  
- **해결**: 최초 진입 시 전체 데이터를 일괄 호출 후, 프론트 라우팅으로 세부 페이지 구성  
- **배운 점**: 외부 API 연동 시 성능을 고려한 캐싱 전략과 클라이언트 측 데이터 분할 로직이 필요


### 🔧 찜하기 기능 오류 (프로필 없음)

- **문제**: 프로필 생성 전 사용자의 찜 기능 동작 실패  
- **해결**: 프로필이 없는 경우 알림 후 프로필 설정 페이지로 자동 리다이렉트  
- **배운 점**: 필수 연관 모델의 존재 여부 확인 및 예외 처리는 사용자 흐름을 고려한 설계의 기본

### 🔧 챗봇 세션 정보 유지 문제

- **문제**: 로그아웃 후 다른 계정으로 로그인해도 이전 유저의 챗봇 대화 내용이 남아 있음  
- **해결**: 사용자 ID 기반 세션 키를 분리하고, 로그인 시점에 세션 초기화 로직 추가  
- **배운 점**: 대화형 서비스에서 유저 상태와 세션/캐시 연동 처리는 보안과 UX 측면 모두에서 중요

### 🔧 커뮤니티 무한 스크롤 실패

- **문제**: 페이지네이션 적용 후 무한 스크롤 이벤트가 작동하지 않음  
- **해결**: 무한 스크롤을 제거하고 명시적인 페이지네이션 버튼 방식으로 변경  
- **배운 점**: 무한 스크롤과 일반 페이지네이션은 로직 구조가 달라, 초기 기획 시 목적에 맞는 UX 패턴을 선택해야 함

---

## ✨ 프로젝트를 통해 배운 점

- **Django + Vue 통합 프로젝트**를 통해 프론트엔드와 백엔드를 직접 연동하며, 전체적인 웹 애플리케이션 구조를 실전으로 익혔습니다.

- **공공 금융 데이터를 연동한 API 설계 및 모델링** 경험을 통해, 외부 데이터 흐름과 백엔드 구조 설계에 대한 이해를 높일 수 있었습니다.

- **OpenAI 기반 챗봇과 추천 알고리즘**을 직접 설계하고 연동하면서, 생성형 AI 기능을 실서비스에 적용하는 경험을 쌓았습니다.

- OpenAI 외에도 HuggingFace 등 다양한 AI 도구를 충분히 활용하지 못해 **AI 적용의 확장성 측면에서 아쉬움**이 남았습니다.

- **AWS + Docker + Nginx + Gunicorn을 활용한 배포** 경험을 통해 DevOps 역량을 키웠습니다.

- 설정 변경 및 인증 구현 과정에서 **공식 문서를 먼저 참고하는 개발 습관**의 중요성을 체감했습니다.

- 함수명과 URL오류 등 설계 문제를 겪으며, **구현보다 선행되는 구조 설계와 역할 분담의 필요성**을 명확히 느꼈습니다.

- 협업 과정에서 팀원 간의 **의사소통의 중요성**을 다시금 실감했고, 원활한 커뮤니케이션이 프로젝트 완성도에 직접적인 영향을 미침을 깨달았습니다.

