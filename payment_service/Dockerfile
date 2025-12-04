FROM python:3.11-bookworm

WORKDIR /app

# 必要なパッケージのインストール
RUN apt-get update && apt-get install -y curl

# Pythonライブラリのインストール
# (FastAPI, Uvicorn, DB接続用, HTTPリクエスト用)
RUN pip install fastapi uvicorn psycopg2-binary requests httpx

# ソースコードはマウントされるので、ここでのCOPYは不要ですが
# ディレクトリだけ作っておきます
COPY . /app