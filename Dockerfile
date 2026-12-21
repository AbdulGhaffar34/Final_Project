FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    ENVIRONMENT=production \
    GATEWAY_PORT=18080

WORKDIR /app
COPY requirements.txt requirements.backend.txt requirements.constraints.txt ./
RUN python -m pip install --no-cache-dir -c requirements.constraints.txt -r requirements.backend.txt \
    && groupadd --gid 10001 smartedu \
    && useradd --uid 10001 --gid 10001 --create-home smartedu

COPY libs/python /app/libs/python
COPY services /app/services
COPY api /app/api

USER 10001:10001
EXPOSE 18080

HEALTHCHECK --interval=15s --timeout=5s --start-period=60s --retries=5 \
    CMD python -c "import os, urllib.request; port = int(os.getenv('PORT') or os.environ['GATEWAY_PORT']); urllib.request.urlopen(f'http://127.0.0.1:{port}/api/health', timeout=4).close()"

CMD ["sh", "-c", "exec python -m uvicorn api.index:app --host 0.0.0.0 --port \"${PORT:-$GATEWAY_PORT}\""]
