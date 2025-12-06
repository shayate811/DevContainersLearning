# Microservices POC with Dev Containers

🔗 関連リンク

解説記事 (Zenn):https://zenn.dev/shayate811/articles/dev-container

マイクロサービスアーキテクチャの検証用 Proof of Concept (POC) です。
開発環境には **VS Code Dev Containers** をフル活用しており、ホストマシンを汚さずに、本番環境と同等のネットワーク構成で開発・テストが可能です。

## 🚀 特徴

- **マイクロサービス構成**: 注文サービス (Order) と 決済サービス (Payment) の分離。
- **Saga パターン**: 分散トランザクションの整合性検証。
- **Dev Containers 完全対応**:
  - `localhost` を使わない、コンテナ間通信 (Service Discovery) を前提とした開発。
  - Docker-in-Docker 搭載により、コンテナ内から `docker restart` 等の操作が可能。
  - 拡張機能 (Python, Docker) の自動セットアップ。

## 🛠 技術スタック

- **Language**: Python 3.11
- **Framework**: FastAPI
- **Database**: PostgreSQL 15
- **Infrastructure**: Docker Compose, Docker Networks
- **Dev Tools**: VS Code Dev Containers

## 📂 ディレクトリ構成

```text
.
├── docker-compose.yml       # 全体のインフラ定義 (App x2, DB x2)
├── order_service/           # 注文サービス
│   ├── .devcontainer/       # Dev Container設定 (God Mode有効化済)
│   ├── src/                 # FastAPI アプリケーション
│   └── Dockerfile
└── payment_service/         # 決済サービス
    ├── .devcontainer/       # Dev Container設定
    ├── src/                 # FastAPI アプリケーション
    └── Dockerfile
```

## 🏁 セットアップ & 起動手順

前提: Docker Desktop と VS Code (Dev Containers 拡張機能) がインストールされていること。

1. リポジトリのクローン

```bash
git clone https://github.com/shayate811/DevContainersLearning.git
cd DevContainersLearning
```

2. Dev Container で開く (推奨)

   本プロジェクトは、サービスごとに個別のウィンドウで開発することを推奨しています。

VS Code で order_service フォルダを開く。

左下の >< アイコンをクリックし、Reopen in Container を選択。

(初回はビルドに数分かかります)

新しいウィンドウを開き、payment_service フォルダについても同様に行う。

これで、裏側で docker-compose が連携し、全てのサービスと DB が立ち上がります。

## 🧪 動作確認

Dev Container のターミナル（Order サービス側）から、サービス名を使って通信テストが可能です。

1. 疎通確認 (Internal Network)

   Order コンテナから Payment コンテナへ、DNS 名 (payment-service) でアクセスします。

```bash
# Orderコンテナ内のターミナルで実行
curl http://payment-service:8001/
# -> {"Hello": "From Payment Service"}
```

2. 注文作成テスト

```bash
curl -X POST "http://order-service:8000/orders/" \
     -H "Content-Type: application/json" \
     -d '{"item_name": "Ghost", "quantity": 1, "price": 9999}'
```

## 📝 開発 Tips

Order サービスのコンテナ内には Docker CLI がインストールされています。ホスト側のコンテナを直接操作できます。

```bash
# コンテナ内から隣のサービスを再起動
docker restart payment-service
```

Rebuild: devcontainer.json や Dockerfile を変更した場合は、コマンドパレットから Rebuild Container を実行してください。
