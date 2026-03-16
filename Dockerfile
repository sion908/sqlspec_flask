FROM python:3.12-slim

WORKDIR /app

# アプリコードと設定をコピー
COPY pyproject.toml .
COPY app/ ./app/

# 依存関係インストール
RUN pip install --no-cache-dir flask "sqlspec[sqlite]"

# データ保存ディレクトリを作成
RUN mkdir -p /data

ENV PYTHONPATH=/app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

EXPOSE 5000

CMD ["python", "-c", "from app import create_app; app = create_app(); app.run(host='0.0.0.0', port=5000)"]
