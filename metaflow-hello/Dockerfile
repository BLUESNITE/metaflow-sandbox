FROM python:3.11-slim AS runtime

WORKDIR /app

# (선택) 기본 유틸
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl tini \
    && rm -rf /var/lib/apt/lists/*

# 파이썬 의존성
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 플로우 소스
COPY flow.py ./

# Metaflow 실행
ENTRYPOINT ["/usr/bin/tini", "--"]
CMD ["python", "flow.py", "run"]
