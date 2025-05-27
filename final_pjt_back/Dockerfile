FROM python:3.10-alpine

# 기본 환경 변수 설정
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# 시스템 패키지 설치 (alpine은 빌드 도구 없으면 pip 실패함)
RUN apk update && apk add --no-cache \
    gcc \
    musl-dev \
    libffi-dev \
    postgresql-dev \
    python3-dev \
    jpeg-dev \
    zlib-dev \
    build-base \
    curl \
    bash \
    libxml2-dev \
    libxslt-dev \
    mariadb-dev

# 작업 디렉토리 설정
WORKDIR /app

# requirements 설치
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# 프로젝트 복사
COPY . .

# Django 명령어 및 WSGI 실행
CMD ["sh", "-c", "python manage.py collectstatic --noinput && python manage.py makemigrations && python manage.py migrate && gunicorn final_pjt_back.wsgi:application --bind 0.0.0.0:8000"]

