# chatbot/views.py (OpenAI + HuggingFace 혼합 처리 + 실제 LangChain 연동)

import os
import requests
from dotenv import load_dotenv
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

from accounts.models import Profile

load_dotenv()
HF_API_KEY = os.getenv("HF_API_KEY")
OPEN_API_KEY = os.getenv("OPEN_API_KEY")

headers = {
    "Authorization": f"Bearer {HF_API_KEY}"
}

# 사용자 세션별 대화 기록 저장소
user_session_store = {}

def get_session_history(session_id: str) -> InMemoryChatMessageHistory:
    if session_id not in user_session_store:
        user_session_store[session_id] = InMemoryChatMessageHistory()
    return user_session_store[session_id]

# 프롬프트 템플릿 정의 (Profile 모델 기반 세부화)
prompt = PromptTemplate.from_template(
    """
    당신은 금융 전문가이며, 금융 상품 비교 서비스의 AI 챗봇입니다.

    아래는 사용자 프로필과 사용자가 현재 보고 있는 페이지에 대한 설명입니다:

    [유저 프로필 정보]
    - 나이: {age}세
    - 연봉: {salary}원
    - 자산: {asset}원
    - 선호 은행: {preferred_bank}
    - 투자 성향: {risk_type}

    [페이지 기능 설명]
    예금/적금 비교, 주변 은행 검색, 금융 상품 추천, 관심 종목 정보 검색, 커뮤니티 등

    사용자 질문: {input}

    위 정보를 바탕으로 사용자의 상황에 맞는 명확하고 맞춤화된 응답을 제공해주세요.
    - 추천이 필요한 경우 구체적인 상품명, 금리, 조건을 포함해 설명합니다.
    - 단순 질문이라면 기능 설명 또는 금융 지식을 바탕으로 정확히 안내합니다.
    - 너무 포괄적인 질문에는 질문을 구체화하도록 유도합니다.
    """
)

llm = ChatOpenAI(api_key=OPEN_API_KEY, model="gpt-4o-mini", temperature=0.7)
output_parser = StrOutputParser()
chain = prompt | llm | output_parser
chatbot_chain = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)

# # 입력 분류 모델로 뉴스/추천 판단
# def classify_input_type(user_input):
#     url = "https://api-inference.huggingface.co/models/taeminlee/korean-news-vs-advice"
#     payload = {"inputs": user_input}
#     res = requests.post(url, headers=headers, json=payload)
#     if res.status_code == 200:
#         label = res.json()[0]['label'].lower()
#         return 'huggingface' if 'news' in label else 'openai'
#     return 'openai'

# 입력 분류 모델로 뉴스/추천 판단
def classify_input_type(user_input):
    keywords = ['뉴스', '분석', '주가', '시장', '폭락', '상승', '하락']
    return 'huggingface' if any(k in user_input for k in keywords) else 'openai'

# 한→영 번역
def translate_to_english(korean_text):
    url = "https://api-inference.huggingface.co/models/Helsinki-NLP/opus-mt-ko-en"
    payload = {"inputs": korean_text}
    res = requests.post(url, headers=headers, json=payload)
    if res.status_code == 200:
        return res.json()[0]['translation_text']
    return "[번역 실패]"

# 감정 분석
def analyze_sentiment_finbert(english_text):
    url = "https://api-inference.huggingface.co/models/ProsusAI/finbert"
    payload = {"inputs": english_text}
    res = requests.post(url, headers=headers, json=payload)
    if res.status_code == 200:
        results = res.json()
        if isinstance(results, list):
            # 모든 감정 레이블과 그 확률을 딕셔너리로 반환
            return {item['label']: item['score'] for item in results}
        else:
            return {}
    return {}

# 한국어 설명 생성
def generate_korean_response(prompt):
    url = "https://api-inference.huggingface.co/models/beomi/llama-2-ko-7b"
    payload = {"inputs": prompt}
    res = requests.post(url, headers=headers, json=payload)
    if res.status_code == 200:
        return res.json()[0]['generated_text']
    return "[설명 생성 실패]"

# OpenAI 처리
def chat_openai_response(request, message):
    user_id = request.user.id if request.user.is_authenticated else 'anonymous'

    if request.user.is_authenticated:
        try:
            profile = request.user.profile
        except Profile.DoesNotExist:
            return Response({
                "redirect": "/profile/",
                "message": "프로필이 없습니다."
            }, status=status.HTTP_200_OK) 

        context = {
            "age": profile.age,
            "salary": profile.salary,
            "asset": profile.asset,
            "preferred_bank": profile.preferred_bank,
            "risk_type": profile.risk_type,
        }
    else:
        context = {
            "age": "미상",
            "salary": "미상",
            "asset": "미상",
            "preferred_bank": "미상",
            "risk_type": "미상",
        }

    response = chatbot_chain.invoke(
        {"input": message, **context},
        config={"configurable": {"session_id": str(user_id)}}
    )
    return Response({"reply": response})

# Hugging Face 통합 처리
def chat_huggingface_sentiment_explanation(korean_input):
    english = translate_to_english(korean_input)
    sentiment = analyze_sentiment_finbert(english)
    final_prompt = f"문장: '{korean_input}'\n금융 관련 뉴스 또는 발언의 감정은 '{sentiment}' 입니다. 이 결과를 한국어로 친절하게 설명해주세요."
    explanation = generate_korean_response(final_prompt)

    return Response({
        "translated": english,
        "sentiment": sentiment,
        "explanation": explanation
    })

# 메인 뷰
@api_view(['POST'])
def chat_with_bot(request):
    user_input = request.data.get('message')
    engine = request.data.get('engine')

    if not user_input:
        return Response({"error": "message is required"}, status=400)

    if not engine:
        engine = classify_input_type(user_input)

    if engine == 'openai':
        return chat_openai_response(request, user_input)
    elif engine == 'huggingface':
        return chat_huggingface_sentiment_explanation(user_input)
    else:
        return Response({"error": "Unknown engine"}, status=400)
