# 磁力シミュレーション

磁気双極子間の力を計算・可視化するシミュレーションプロジェクト。

## セットアップ

```bash
cd sim
pip install -r requirements.txt
```

## 使用方法

```bash
python src/magnetic_force.py
```

## 物理モデル

- 中心磁石: 原点に配置、z軸方向の磁気モーメント
- テスト磁石: 任意の位置・向きに配置可能
- 計算: 磁気双極子間の力（∇(m·B)）

## 出力

- `results/figures/`: グラフ画像
- `results/data/`: 数値データ
