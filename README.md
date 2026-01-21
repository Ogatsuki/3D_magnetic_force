# 🧲 3D 磁力シミュレーター

磁気双極子間の力をリアルタイムで可視化するインタラクティブ3Dシミュレーションです。

![demo](https://img.shields.io/badge/demo-live-brightgreen)
![license](https://img.shields.io/badge/license-GPL--3.0-blue)

## ✨ 特徴

- **3Dインタラクティブ可視化**: リアルタイム磁力シミュレーション
- **棒磁石モデル**: N極（赤）/ S極（白）で視覚的に表現
- **力ベクトル表示**: テスト磁石に働く力を緑矢印で表示
- **力場グリッド**: 引力（青）/ 斥力（赤）のパターンを可視化
- **調整可能なパラメータ**:
  - テスト磁石の位置 (X, Y, Z)
  - テスト磁石の向き (θ, φ)
  - カメラ画角 (FOV)
- **カメラ操作**: 回転、ズーム、パン対応

## 🚀 クイックスタート

### ローカル実行

`app/index.html` をブラウザで開くだけ：

```bash
open app/index.html
```

### Docker（Cloud Run用）

```bash
docker build -t magnetic-sim .
docker run -p 8080:8080 magnetic-sim
```

http://localhost:8080 にアクセス

## 🎮 操作方法

| 操作 | マウス/キー |
|------|-------------|
| 視点回転 | 左クリック + ドラッグ |
| ズーム | スクロールホイール |
| パン | 右クリック + ドラッグ |

## 📐 物理モデル

**磁気双極子間相互作用**モデルを使用：

- **磁場**: B(r) = (μ₀/4π) × [3(m·r̂)r̂ - m] / r³
- **力**: F = ∇(m_test · B)

記号の意味：
- `m`: 磁気モーメントベクトル
- `r`: ソース双極子からの位置ベクトル
- `μ₀`: 真空の透磁率

## 🛠️ 技術スタック

- **Three.js**: 3Dレンダリング
- **ES Modules**: モダンJavaScript
- **純粋HTML/CSS/JS**: ビルド不要

## 📁 プロジェクト構成

```
sim/
├── app/
│   └── index.html    # メインアプリ（単一ファイル）
├── src/              # Python計算スクリプト
├── config/           # 設定ファイル
├── Dockerfile        # Cloud Runデプロイ用
├── nginx.conf        # Nginx設定
├── DEPLOY.md         # デプロイ手順
└── README.md
```

## 🌐 デプロイ

Cloud Runへのデプロイ対応済み：

```bash
gcloud run deploy magnetic-sim \
  --source . \
  --platform managed \
  --region asia-northeast1 \
  --allow-unauthenticated
```

詳細は [DEPLOY.md](./DEPLOY.md) を参照。

## 📝 ライセンス

GPL-3.0 License

## 🤝 コントリビュート

プルリクエスト歓迎！大きな変更の場合は、まずIssueを作成してください。
