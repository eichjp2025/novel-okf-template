---
type: <Type name>
title: <Display name>
description: <One-line summary>
tags: []
status: draft
generated: { by: human:<author-id>, at: <YYYY-MM-DDTHH:MM:SSZ> }
sources:
  - id: <source-id>
    resource: <URL または /summaries/ep001.md 等のパス>
    title: <出典ラベル>
---

# <Section>

<本文。箇条書き・表・見出し等の構造化 Markdown を優先する。個別の根拠は脚注で紐づける。[^source-id]>

[^source-id]: <出典ラベル>

<!--
OKF v0.2 notes:
- `type` は必須。他のキーは任意。
- バンドル内リンクはルート相対（/characters/example.md）を推奨。
- Actor 規約: human:<id> | process:<id> | <producer>/<version>。
- `verified` は実際にソース確認・<author> 承認を行った場合のみ付与する。
- `status`: draft | stable | deprecated（省略時は stable）。
- 出典は本文に # Sources を作らず、frontmatter の `sources` と Markdown 脚注を使う。
-->
