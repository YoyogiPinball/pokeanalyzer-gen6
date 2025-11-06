# PokeAnalyzer-gen6 - ポケモン対戦データビューア

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![Generation](https://img.shields.io/badge/Generation-6_(XY%2FORAS)-red)

ポケモンの名前を入力すると、タイプ相性・種族値・素早さ実数値を即座に表示するGUIアプリケーションです。

**対応世代**: 第6世代（ポケモンX・Y / オメガルビー・アルファサファイア）  
**最終図鑑No**: 719 ディアンシー

元々JavaFX版として2015年頃に作成されたものを、2025年にPythonに移植しました。

[English README](README_EN.md)

![スクリーンショット](screenshot.png)

## 特徴

✨ **シンプルで直感的なUI** - ポケモン名を入力するだけで情報表示  
📊 **詳細な情報表示** - タイプ、特性、種族値、素早さ実数値  
🎯 **タイプ相性の可視化** - 4倍弱点、2倍弱点、耐性、無効を一覧表示  
⚡ **リアルタイム更新** - 入力中に自動で情報が更新  
🖥️ **クロスプラットフォーム** - Windows, Linux, macOS, Chromebook (Crostini) で動作

## 動作環境

- Python 3.7以上
- Tkinter（通常Pythonに標準搭載）

### 必要なライブラリ

```bash
# Tkinterのインストール（必要に応じて）
# Ubuntu/Debian
sudo apt install python3-tk

# Fedora
sudo dnf install python3-tkinter

# macOS（Homebrewの場合）
brew install python-tk
```

## インストール

```bash
# リポジトリのクローン
git clone https://github.com/yourusername/pokeanalyzer-gen6.git
cd pokeanalyzer-gen6

# 実行
python3 pokeanalyzer_gen6.py
```

## 使い方

1. アプリケーションを起動
2. テキストボックスにポケモン名を入力（例: `ピカチュウ`）
3. 完全一致で情報が表示されます

### 表示される情報

#### 基本情報
- **タイプ1 / タイプ2**: ポケモンのタイプ
- **特性1 / 特性2 / 夢特性**: 通常特性と隠れ特性

#### 種族値
- **H** (HP), **A** (攻撃), **B** (防御), **C** (特攻), **D** (特防), **S** (素早さ)

#### 素早さ実数値（レベル50時）
- **最速**: 個体値31、努力値252、性格補正あり（ようき・おくびょう等）
- **準速**: 個体値31、努力値252、性格補正なし
- **無補正無振り**: 個体値31、努力値0、性格補正なし

#### タイプ相性
- **4倍弱点**: ダメージ4倍
- **2倍弱点**: ダメージ2倍
- **1/2耐性**: ダメージ半減
- **1/4耐性**: ダメージ1/4
- **無効**: ダメージなし

## ファイル構成

```
pokeanalyzer-gen6/
├── pokeanalyzer_gen6.py  # メインプログラム
├── pData.xml             # ポケモン基本データ（第6世代まで）
├── Types.xml             # タイプ相性データ
├── README.md             # このファイル（日本語）
├── README_EN.md          # 英語版README
├── screenshot.png        # スクリーンショット
├── javafx_version.gif    # 元のJavaFX版のスクリーンショット
└── LICENSE               # MITライセンス
```

### データファイルについて

#### `pData.xml`
第6世代までの全ポケモンの基本データを格納:
- 図鑑番号（001～719 + メガシンカ）
- ポケモン名
- タイプ（第1、第2）
- 種族値（H, A, B, C, D, S）
- 特性（通常特性1, 2、夢特性）

#### `Types.xml`
全18タイプ間の相性データを格納:
- ノーマル、ほのお、みず、でんき、くさ、こおり、かくとう、どく、じめん
- ひこう、エスパー、むし、いわ、ゴースト、ドラゴン、あく、はがね、フェアリー

## 動作の仕組み

### タイプ相性の計算

タイプ1とタイプ2（存在する場合）の相性を掛け合わせて計算します。

**例: フシギバナ（くさ/どくタイプ）の場合**

| 攻撃タイプ | くさへの倍率 | どくへの倍率 | 合計 | 判定 |
|----------|------------|------------|------|------|
| ほのお | 2.0 | 1.0 | 2.0 | 2倍弱点 |
| エスパー | 1.0 | 0.5 | 0.5 | 半減 |
| じめん | 0.5 | 2.0 | 1.0 | 等倍 |
| こおり | 2.0 | 1.0 | 2.0 | 2倍弱点 |
| ひこう | 2.0 | 1.0 | 2.0 | 2倍弱点 |

### 素早さ実数値の計算式

レベル50時の素早さ実数値:

```
((種族値 × 2 + 個体値 + 努力値 ÷ 4) × 50 ÷ 100 + 5) × 性格補正
```

**設定値:**
- 最速: 個体値31, 努力値252, 性格補正1.1
- 準速: 個体値31, 努力値252, 性格補正1.0
- 無補正無振り: 個体値31, 努力値0, 性格補正1.0

## Chromebook (Crostini) での使用

Chromebookでも動作します！

### セットアップ

```bash
# Linuxのセットアップ（初回のみ）
# 設定 → 詳細設定 → デベロッパー → Linux開発環境 → オンにする

# 必要なパッケージをインストール
sudo apt update
sudo apt install python3 python3-tk

# 日本語入力（オプション）
sudo apt install fcitx-mozc
echo 'export GTK_IM_MODULE=fcitx' >> ~/.bashrc
echo 'fcitx-autostart &>/dev/null' >> ~/.bashrc
source ~/.bashrc
```

### 日本語入力の有効化

```bash
# fcitxの起動
fcitx &

# Ctrl + Space で日本語入力ON/OFF
```

## トラブルシューティング

### Q: 日本語が入力できない（Linux）

**A:** fcitx-mozcをインストールして、上記の手順を実行してください。

### Q: ポケモンデータが読み込まれない

**A:** 以下を確認してください:

1. `pData.xml`と`Types.xml`が正しく配置されているか
2. XMLファイルが破損していないか
3. コンソールにエラーメッセージが表示されていないか

配置可能な場所:
- 実行ファイルと同じディレクトリ
- `data/`サブディレクトリ

### Q: ウィンドウが表示されない

**A:** Tkinterが正しくインストールされているか確認:

```bash
python3 -c "import tkinter"
```

エラーが出る場合は、Tkinterをインストールしてください。

## 元のJavaFX版について

このPython版の元となったJavaFX版のスクリーンショット：

![JavaFX版](javafx_version.gif)

元のJava版は2015年頃に作成されました。

## ライセンス

MIT License

Copyright (c) 2025 YoyogiPinball

このソフトウェアは自由に使用・改変・配布できます。  
詳細は [LICENSE](LICENSE) ファイルを参照してください。

## クレジット

- **元のJavaFX版**: YoyogiPinball (2015)
- **Python移植版**: YoyogiPinball (2025)
- **ポケモンデータ**: [@arik_a_様のブログ](http://arikalog.hateblo.jp/entry/2013/11/17/213111)を元に編集
- ポケモンは任天堂・クリーチャーズ・ゲームフリークの登録商標です

## 貢献について

このプロジェクトは第6世代までのデータに基づいています。  
最新世代への対応予定はありませんが、以下を歓迎します：

- 💡 このコードを素材として使った新しいプロジェクト
- 🔧 アイデアやロジックの流用・改善
- 🐛 バグ修正や改善提案のPull Request

**一番嬉しいのは、このツールを使わなくても楽しく対戦できるようになること！** 🎮

## 開発の背景

元々は対戦前の相性確認や素早さ調整のために作成したツールです。  
JavaFXで作ったものが10年近く経ち、改めてPythonで作り直してみました。

似たようなアイデアを思いついた方が、このコードを素材として使ってくれたら嬉しいです。

---

⭐ 便利だと思ったらスターをお願いします！
