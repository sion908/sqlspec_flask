# Flask SQLSpec CRUD Demo

Flask + SQLSpecで実装したシンプルなCRUDアプリケーション。

ORMを使わずに生SQLを書きながら、型安全なデータベース操作を実現するサンプルです。

## 特徴

- 生SQLをそのまま書ける - 学習コストが低い
- 型安全な結果マッピング
- Flaskプラグインで簡単に統合
- SQLiteで手軽に試せる
- Docker対応

## セットアップ

### ローカル環境

```bash
# 1. リポジトリをクローン
git clone https://github.com/sion908/flask-sqlspec-demo.git
cd flask-sqlspec-demo

# 2. 依存関係をインストール
pip install -e .

# 3. データディレクトリを作成
mkdir -p data

# 4. アプリケーションを起動
python -m flask --app app run --debug
```

### Docker環境

```bash
# Dockerで起動
docker-compose up --build

# バックグラウンドで実行
docker-compose up -d --build
```

## APIエンドポイント

### アイテム操作

| メソッド | エンドポイント | 説明 |
|---------|---------------|------|
| GET | `/items/` | 全アイテム取得 |
| POST | `/items/` | 新規アイテム作成 |
| GET | `/items/{id}` | 特定アイテム取得 |
| PUT | `/items/{id}` | アイテム更新 |
| DELETE | `/items/{id}` | アイテム削除 |

### API使用例

```bash
# アイテム作成
curl -X POST http://localhost:5001/items \
  -H "Content-Type: application/json" \
  -d '{"name": "テストアイテム", "description": "これはテストです"}'

# 全アイテム取得
curl http://localhost:5001/items/

# 特定アイテム取得
curl http://localhost:5001/items/1

# アイテム更新
curl -X PUT http://localhost:5001/items/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "更新されたアイテム", "description": "更新されました"}'

# アイテム削除
curl -X DELETE http://localhost:5001/items/1
```

## プロジェクト構成

```
flask-sqlspec-demo/
├── app/
│   ├── __init__.py         # Flaskアプリファクトリ
│   ├── database.py         # DB初期化
│   └── routes.py           # CRUDエンドポイント
├── data/                   # SQLite DBファイル用ディレクトリ
├── pyproject.toml          # 依存関係定義
├── docker-compose.yml      # Docker設定
├── Dockerfile              # Dockerイメージ定義
└── README.md               # このファイル
```

## デプロイ方法

### 1. Vercel (推奨)

```bash
# 1. Vercel CLIをインストール
npm i -g vercel

# 2. プロジェクトをデプロイ
vercel

# 3. 環境変数を設定（必要な場合）
vercel env add
```

`vercel.json` を作成：

```json
{
  "version": 2,
  "builds": [
    {
      "src": "app/__init__.py",
      "dest": "api/index.py"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/api/index.py"
    }
  ]
}
```

### 2. Railway

```bash
# 1. Railway CLIをインストール
npm install -g @railway/cli

# 2. ログイン
railway login

# 3. プロジェクトをデプロイ
railway up
```

### 3. Render

```bash
# 1. Render CLIをインストール
npm install -g render

# 2. プロジェクトをデプロイ
render deploy
```

### 4. 自前サーバー (Ubuntu)

```bash
# 1. サーバーに接続
ssh user@your-server

# 2. Dockerをインストール
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# 3. Docker Composeをインストール
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# 4. プロジェクトをクローン
git clone https://github.com/sion908/flask-sqlspec-demo.git
cd flask-sqlspec-demo

# 5. サービスを起動
docker-compose up -d

# 6. Nginxを設定（任意）
sudo nano /etc/nginx/sites-available/flask-sqlspec
```

Nginx設定例：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# サイトを有効化
sudo ln -s /etc/nginx/sites-available/flask-sqlspec /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 5. Heroku (レガシー)

```bash
# 1. Heroku CLIをインストール
# 2. ログイン
heroku login

# 3. アプリを作成
heroku create your-app-name

# 4. デプロイ
git push heroku main
```

`Procfile` を作成：

```
web: python -m flask --app app run --host=0.0.0.0 --port=$PORT
```

## 環境変数

| 変数名 | 説明 | デフォルト値 |
|--------|------|-------------|
| `FLASK_ENV` | 実行環境 | `development` |
| `DB_PATH` | データベースファイルパス | `/data/app.db` |
| `PORT` | サーバーポート | `5000` |

## 開発

### ローカル開発

```bash
# 開発モードで起動
export FLASK_ENV=development
python -m flask --app app run --debug
```

### テスト

```bash
# テストを実装する場合
python -m pytest tests/
```

### コード整形

```bash
# blackでコード整形
black app/

# isortでインポート整理
isort app/
```

## トラブルシューティング

### よくある問題

1. **データベース接続エラー**
   ```bash
   # データディレクトリの権限を確認
   ls -la data/
   sudo chown -R $USER:$USER data/
   ```

2. **ポート競合**
   ```bash
   # 使用中のポートを確認
   lsof -i :5001
   
   # 別のポートで起動
   python -m flask --app app run --port=5002
   ```

3. **Dockerビルドエラー**
   ```bash
   # キャッシュをクリアして再ビルド
   docker-compose build --no-cache
   ```

### ログ確認

```bash
# Dockerログ
docker-compose logs -f app

# アプリケーションログ
docker-compose exec app tail -f /dev/stdout
```

## 制限事項

- SQLSpecは実験的なライブラリです
- マイグレーションは手動での管理が必要
- 複雑なトランザクションには工夫が必要

## ライセンス

MIT License

## 貢献

1. Forkする
2. 機能ブランチを作成 (`git checkout -b feature/amazing-feature`)
3. コミットする (`git commit -m 'Add amazing feature'`)
4. Pushする (`git push origin feature/amazing-feature`)
5. Pull Requestを作成する

## 関連リンク

- [SQLSpec GitHub](https://github.com/litestar-org/sqlspec)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLite Documentation](https://sqlite.org/docs.html)
