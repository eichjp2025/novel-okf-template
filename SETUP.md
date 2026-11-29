# 初回セットアップ手順（AI 向け指示書）

このファイルは、新規の小説執筆プロジェクトを立ち上げるときに **AI（Antigravity / Gemini 等）が1回だけ実行する** セットアップ手順書です。

> **安全性の宣言**
> このセットアップ手順では、外部パッケージのインストール、システム設定の変更、`git` や `python` 等の外部ツールの有無確認・導入・実行、ネットワークへの秘密情報送信は一切行いません。対象はこのプロジェクトフォルダ内のテキストファイル編集のみです。

---

## 実行ルール

- **`git`・`python`（`python3`）等の外部コマンドの有無確認・実行・インストール案内は一切行わないこと**（非エンジニア・ツール未導入環境でも完結させるため）。
- まだテンプレートを手元に取得していない場合は、`git clone` は使わず、`https://github.com/eichjp2025/novel-okf-template/archive/refs/heads/main.zip` を OS 標準機能（Windows は PowerShell の `Invoke-WebRequest` / `Expand-Archive`、macOS・Linux は `curl` と `unzip` 等）でダウンロード・展開すること。
- いきなりファイルを書き換えず、**Step 1 のヒアリング結果と変更計画をユーザーに提示し、確認を得てから Step 2 を実行する**こと。
- `references/okf/SPEC.md` および `references/okf/README.md` は無改変のまま維持すること。

---

## Step 1: プロジェクト情報の確認（ユーザーへ質問）

以下の4点をユーザーに確認する（未定の項目は仮の値のままで進めてよい）。

1. **作者の呼称**（例: 名前・ペンネーム）→ `<author>` の置換値
2. **OKF 用アクターID**（英数字・ハイフン推奨。例: `alice` → `human:alice`）→ `<author-id>` の置換値
3. **作品の仮題・ジャンル・雰囲気**（未定でも可）
4. **作業フォルダの扱い**:
   - まだテンプレートを手元に展開していない場合: どのフォルダへ新規作成するか確認する。
   - 既にこのフォルダで開始している場合: そのまま編集してよいか確認する。

---

## Step 2: 初期ファイルの設定（ユーザー承認後に実行）

1. **プレースホルダーの一括置換**
   - `AGENTS.md` 内の `<author>`・`<author-id>` を Step 1 の値に置換する。
   - `README.md` 内の `human:<author-id>` を置換する（必要に応じてタイトル等も作品向けに変更）。
   - `references/templates/*.md` 内の `human:<author-id>` と `<author>` を置換する。
2. **プロジェクト初期メタ情報の更新**
   - `.ai/projects.md` の「作品メタ情報」（仮題・ジャンル/トーン）を記入する。
   - `okf/log.md` の日付見出しを本日の日付（`YYYY-MM-DD`）に更新する。
   - 仮題やジャンルが決まっていれば、`novel/plot/outline.md` の作品概要にも反映する。
3. **不要になった初回セットアップ案内（任意）**
   - セットアップ完了後、この `SETUP.md` を削除するか残すかユーザーに確認する（削除は確認なしに行わない）。

---

## Step 3: 動作検証（AI による直接確認・コマンド不要）

`python` / `python3` などのコマンドは実行せず、AI が変更後のファイルを直接読み取って以下を確認する。

1. `AGENTS.md`・`README.md`・`references/templates/*.md` に未置換の `<author>` / `<author-id>` が残っていないこと。
2. `okf/index.md` に `okf_version: "0.2"` があり、配下の `index.md`・`okf/log.md` に YAML frontmatter が付いていないこと。
3. `okf/log.md` の日付見出しが `## YYYY-MM-DD` 形式であること、`okf/state/current.md`・`okf/style/style-guide.md` の frontmatter に `type` があること。

※ `scripts/check_okf.py` は任意ツールであり、ユーザーから明示的に依頼されない限り実行や Python の有無確認は行わない。

---

## Step 4: 執筆開始の案内

セットアップ完了を報告し、次のアクションをユーザーへ案内する。

1. **参考作品がある場合**: 好きな作家や参考にしたい文章を `sample/` フォルダに配置する（参考資料専用フォルダとして扱われ、通常の執筆時には直接参照されない）。配置後、文体分析を依頼すれば `okf/style/style-guide.md` に抽象化した文体指針をまとめる。
2. **構想・プロットを固める**: Antigravity の `/grill-me` コマンドで対話しながら、世界観・キャラクター・全体プロット（`novel/plot/outline.md`）を詰める。
3. **設定を正史として確定する**: 固まったキャラ・世界観を `okf/` に作成し、承認後に `status: stable` を付けて第1話のビート作成へ進む。
