ARG PYTHON_IMAGE_TAG
FROM python:${PYTHON_IMAGE_TAG} AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    libjpeg-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --upgrade pip \
    && pip install --prefix=/install -r requirements.txt


FROM python:${PYTHON_IMAGE_TAG}

WORKDIR /app

COPY --from=builder /install /usr/local
COPY . .

RUN python3 Exchange/manage.py collectstatic --noinput

ENV DJANGO_SETTINGS_MODULE=core.settings \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TZ=Asia/Tehran

RUN addgroup --system django && adduser --system --ingroup django django
USER django

EXPOSE 8000