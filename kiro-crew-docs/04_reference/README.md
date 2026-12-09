# 04_reference — リファレンス

値・キー名・一覧をまとめたセクションです。`01_features` の概念解説と相互リンクします。

## 早見表

| 項目 | 値 |
|------|-----|
| Gatewayの既定ポート | 5476 |
| サンドボックスの既定モード | `auto` |
| builtin App数 | v0.14.3 の `src/` 実測で16（既定で有効なものは0件。v0.14.0 と同じ一覧）。v0.11.1 は24（`command_bar` と `projects` が既定で有効）。無くなった8件の経緯は未確認 |
| 拒否コマンドルール件数 | 未確認（公式ページ・仕様書の記述に件数なし） |
| メッセージングチャネル数 | 出典ごとに異なる（7／10。裁定しない） |
| 管理対象 MCP サーバ数 | 11（v0.14.0・v0.14.3 の4つの出典が一致） |
| エージェントハーネス数 | 出典ごとに異なる（公式 8／仕様書 10。裁定しない） |
| 公式 crew ページ数・最新安定版 | 55・v0.14.3 |

詳細は [05_limits.md](05_limits.md) を参照してください。

## このセクションのページ

| ページ | 内容 |
|-------|------|
| [01_cli-commands.md](01_cli-commands.md) | `kirocrew` サブコマンド一覧 |
| [02_configuration-keys.md](02_configuration-keys.md) | 設定キー・環境変数 |
| [03_directory-layout.md](03_directory-layout.md) | `~/.kiro/crew/` の構造 |
| [04_mcp-tools.md](04_mcp-tools.md) | MCP ツール一覧 |
| [05_limits.md](05_limits.md) | 上限値・既定値の一覧 |
