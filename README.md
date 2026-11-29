# 長期小説執筆テンプレート（Antigravity / Gemini + OKF v0.2）

Gemini / Antigravity と **Open Knowledge Format (OKF) v0.2** を組み合わせて、長編小説を破綻なく執筆するためのプロジェクトテンプレートです。

設定資料を構造化 Markdown（`okf/`）で管理し、必要な設定だけを段階的に読み込む（Progressive Disclosure）ことで、話数が増えてもコンテキスト肥大・設定矛盾・キャラ崩壊・AI臭を防ぎます。

---

## Quick Start（Antigravity での始め方）

Antigravity をインストール済みであれば、以下のどちらかの方法で対話形式の初回セットアップを開始できます。

### 方法 A: Antigravity にプロンプトを貼って始める（手軽）

Antigravity を開き、以下の命令文をそのまま入力してください。
※ 初回のリポジトリ取得時にネットワークアクセスの許可を求められた場合は承認してください。

```text
https://github.com/eichjp2025/novel-okf-template をダウンロードして新しい小説執筆プロジェクトを作成し、リポジトリ内の SETUP.md に従って初回セットアップを進めてください。
```

### 方法 B: 手元にダウンロードしてから始める（安心・GitHub ユーザー向け）

1. GitHub の **「Use this template」**、または `git clone` / ZIP ダウンロードでローカルに配置する。
2. 配置したフォルダを Antigravity で開く。
3. チャット欄で以下を入力する。

```text
SETUP.md に従って、この小説執筆プロジェクトの初回セットアップを進めてください。
```

※ セットアップでは外部パッケージのインストールや OS 設定の変更は行いません（フォルダ内の初期設定と標準 Python による動作確認のみ）。

---

## ディレクトリ構成

| パス | 役割 |
| --- | --- |
| `AGENTS.md` | AI に常時ロードされる執筆・監査・OKF 運用規約（精度・トークン効率のため英語記述） |
| `SETUP.md` | 初回セットアップ用の AI 指示書（完了後は削除可） |
| `novel/` | 作品本体（`plot/outline.md`・`plot/beats/`・`episodes/`） |
| `okf/` | 設定資料バンドル（Story Bible）。OKF v0.2 準拠 |
| `sample/` | 参考にしたい小説・好きな作家の作品（**読み取り専用・執筆時非参照・`.gitignore` 対象**） |
| `.ai/` | AI 専用領域（索引 `projects.md`、検討ログ・ボツ案 `notes/`、下書き `work/`、一時データ `cache/`） |
| `references/okf/` | OKF v0.2 仕様書のピン留めコピー（無改変） |
| `references/templates/` | キャラ・世界観・時系列・伏線・各話サマリー・文体ガイド・話ビートのテンプレート |
| `scripts/check_okf.py` | OKF 準拠・リンク切れ・文字数・NG表現をチェックする軽量スクリプト（標準 Python のみ） |

### `okf/` のカテゴリ構成

| サブフォルダ | 用途 |
| --- | --- |
| `okf/characters/` | 登場人物の静的設定（一人称・口調・動機・関係性・秘密） |
| `okf/world/` | 世界観・用語・地理・組織・絶対ルール（ハード制約） |
| `okf/timeline/` | 年表・出来事の時系列 |
| `okf/foreshadowing/` | 伏線・未回収要素トラッカー |
| `okf/summaries/` | 各話サマリー（長期連載での文脈復元用） |
| `okf/state/` | 動的な現在盤面（`current.md`：日時・居場所・負傷・所持品・知識境界） |
| `okf/style/` | 文体ガイド（`style-guide.md`：視点・時制・AI臭NG集・`sample/` 分析結果） |

## 推奨の執筆サイクル（4パス）

1. **準備・ビート作成**: `okf/style/style-guide.md` と `okf/state/current.md`、直近話、関連設定だけを読み、`novel/plot/beats/` に話ビートを作る。
2. **本文執筆**: ビートに沿って `novel/episodes/` に本文を書く（執筆中、`okf/` は読み取り専用、`sample/` は開かない）。
3. **整合性監査・推敲**: 執筆とは別パスで「設定矛盾・時系列・知識境界・口調ブレ」と「AI臭・視点ブレ」を監査・修正する。
4. **確定後の同期**: 本文が確定したら、`okf/summaries/` にサマリーを追加し、`okf/state/current.md`・伏線・年表・`okf/log.md` を更新する。確定した設定には `status: stable` と `verified: { by: human:<author-id>, at: ... }` を付ける。

## Antigravity での推奨コマンド

| コマンド | 使いどころ |
| --- | --- |
| `/grill-me` | **構想・プロット・設定の壁打ち**。新作品の前提・キャラの動機・世界観の制約・プロットの穴を対話インタビュー形式で詰める。`novel/plot/outline.md` や主要 `okf/` を `status: stable` に確定させる前に使うと効果的 |
| `/learn` | **文体や好みの定着**。執筆中に表現・口調・描写の癖を修正したとき、その方針を次回以降も引き継ぐよう記憶・ルール（`okf/style/style-guide.md` 等）へ定着させたいときに使う |

## 検証コマンド

```bash
python3 scripts/check_okf.py
```

- OKF v0.2 準拠チェック（YAML frontmatter・`type`・`index.md` / `log.md` 規約・未登録ファイル検出）
- `okf/` 内のリンク切れ検出
- `novel/episodes/` の各話文字数・合計文字数集計
- `okf/style/style-guide.md` の NG表現リストに一致する箇所の検出
- Windows 由来ゴミファイル（`*:Zone.Identifier`）の混入チェック

## ライセンス・参照

- 本テンプレート本体: [MIT License](LICENSE)
- OKF v0.2 仕様（[references/okf/SPEC.md](references/okf/SPEC.md)）: Apache-2.0（出典: [GoogleCloudPlatform/open-knowledge-format](https://github.com/GoogleCloudPlatform/open-knowledge-format)、詳細は [references/okf/README.md](references/okf/README.md) を参照）
