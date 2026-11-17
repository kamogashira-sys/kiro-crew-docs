# SSoT の版ごとの状態

- **位置づけ**: 版ごとに変わる SSoT の状態（基準点、`[要検証]` の項目、未確定（両併記）の項目、解消済みの記録、監視項目の現在値）の正本。状態区分の定義と各項目の測定方法は `.github/UPDATE_GUIDE.md` の §7.1・§14、監視の観点は同 §12
- **更新**: 版更新 PR の `implement` ⑤（`.github/UPDATE_GUIDE.md` §7.3）で、対象版の一次情報の実測に合わせて更新する
- **測定値の正本**: S1〜S29 の値は検証器の定数（`.github/UPDATE_GUIDE.md` §7.3 の許可定数）と、直近の版更新 PR 本文の③「SSoT 変更点」。本ファイルは状態だけを持ち、値の一覧を重複して持たない（監視項目の現在値を除く）

## 基準点

| 区分 | 版 | タグ commit |
|---|---|---|
| 現在の固定参照時点 | v0.12.2 | `b659923` |
| 前回の固定参照時点 | v0.11.1 | `fe6f5be` |

固定参照時点の正本はルート `README.md` の「更新範囲と参照時点」。経由版は v0.11.2（`31ee6e4`）・v0.12.0（`f315771`）・v0.12.1（`8591f3d`）（`PIN.json` の `via`）。

## `[要検証]`

v0.12.2 対応時点。次の1項目があります。

| ID | 項目 | 状態 |
|---|---|---|
| S12 | builtin App 数と `defaultEnabled` | **`[要検証]`**（v0.12.2 対応で `src/` を解析していない）。依頼者は `SRC_ANALYSIS:` の行を返しておらず、承認（`SRC_ANALYSIS: APPROVED`）として扱っていない。v0.11.1 の実測値（24件・既定有効2件）は builtin App 台帳（`builtin-apps.md`）に残るが、v0.12.2 の値として引用しない。本文に数を書かない |

`src/` を出典とする値は、`fetch-snapshot.sh` が `src/` を取得しないため、承認（G1）を得て別に測るまで `[要検証]` に戻る（`.github/UPDATE_GUIDE.md` §7.1）。`src/` を出典とする他の値（Memory V2 の実装、`kind_routing` の実際の挙動、`kirocrew-core` のツール完全一覧など）も、各ページの未確認事項に置いている。

## 未確定（両併記）

v0.12.2 対応時点。出典間で食い違い、裁定しない。値は本ファイルに書かない（各ページと `04_reference/05_limits.md` を参照）。

### 継続（前回までの項目）

| ID・項目 | 食い違いの内容 |
|---|---|
| S3a 版の日付 | CHANGELOG 日付と Release 公開日（2系統）。CHANGELOG に版節がある19版中17版で食い違い、v0.11.1 と v0.12.0 のみ一致。v0.11.2 は v0.12.x タグの `CHANGELOG.md` に版節がない（v0.11.2 タグの日付は 2026-11-03、Release は 2026-11-04）。v0.8.0 の CHANGELOG 日付は v0.8.0 タグと v0.9.0 タグ以降で異なる |
| S11 拒否コマンドルール件数 | v0.12.2 の公式 security・hooks ページと仕様書に件数の記載がなく、確認できない。件数を現行値として書かない |
| S13 メッセージングチャネル数 | 公式ページ（設定ガイド7・一覧10）・README（10）・仕様書（10）で数が異なる |
| S24 コンテキストバジェット | 公式 memory ページ（約55Kトークン）とリポジトリの固定値（33,000文字）。`check-consistency.py` の `DUAL_NOTATION` で両併記を検査する |
| S22 サンドボックスの呼称 | 公式 docs の `auto` と、内部ティアの `standard`。`check-consistency.py` の `DUAL_NOTATION` で検査する |
| S22 `strict` の隠蔽対象 | 公式 security ページ・`security.md`・`config.md`・`install.md`・CHANGELOG v0.8.0節で記述が異なる |
| Windows の非サンドボックス実行の既定 | `windows-install.md`・`security.md` と、公式 `configuration/`・`security/`。v0.12.2 の `config.md` は、Windows で保存済みの `false` を一度だけ `true` に採用する変更を記載（決定日 2026-11-03）。CHANGELOG・Release 本文に説明は見つかっていない |
| S29 Autopilot（plan／approve／stage loop） | `modules/autopilot.md` は v0.12.2 にも無い。仕様書は「retired chat Autopilot」と記述、CHANGELOG に告知なし、公式 docs は記述を残す。`orchestrator.stage_timeout_seconds`・`orchestrator.max_plan_duration_seconds` は仕様書・アーキテクチャ資料に記述なし（公式 configuration ページには後者の記載あり） |
| Delegation gate | 公式 Subagents ページは拒否すると記述、`subagent.md`・CHANGELOG v0.8.0節は実行時のゲートなしと記述 |
| 画面名 | Customize（CHANGELOG・公式 agents ページ・`workflows.md`）と Agent Capabilities（公式の他ページ）。公式ページ同士でも呼称が分かれる |
| `cron_remove_all` と公式 CLI | 公式 cron ページは `kirocrew cron remove-all` を記述。`mcp.md`・`cli.md` は CLI twin なし。公式 cli-reference ページ（Page updated 2026-11-06）は v0.12.2 時点で `remove-all` の記載がない |
| 「Two new apps」と builtin App の実装年代 | CHANGELOG v0.3.0節は `personal_shopper`・`issue_radar` を新規と記述、実装は v0.1.2 以前から存在（台帳 `builtin-apps.md`） |
| 既定ハーネス | 公式 `features/agent-backends/` は Kiro CLI が既定（同ページの別の行は KAS を既定オフと記述）。リポジトリ（`harness-parity.md`・`install.md`・CHANGELOG v0.11.0節）は新規インストールの既定を KAS と記述。`overview.md`・`docs/reference/README.md` は Kiro CLI が既定と読める記述を残す。既存インストールの移行の仕様は確認できない |
| SSH agent の転送 | 公式 security ページは明示的な同意の後だけ（既定オフ）。`security.md` は、`~/.ssh` が読めるティアでは同意なしで `SSH_AUTH_SOCK` を保持すると記述。変更した版は CHANGELOG に説明がなく未確認 |
| Pi の MCP | 公式 agent-backends ページは Pi が Crew の MCP ツールを受け取らないと記述。`harness-parity.md`・CHANGELOG v0.10.0節は Pi セッションが Crew の MCP サーバを受け取ると記述 |
| デスクトップが kiro-cli を同梱するか | 公式 `installation/`（Page updated 2026-10-20）は同梱と記述。CHANGELOG v0.11.0節・`install.md` は同梱しないと記述 |
| Dynamic Dashboard の Preview | 公式 agents ページ（Dynamic Dashboard (Preview)）と、CHANGELOG v0.10.0節（Out of preview）。crewmate が自分のページを書けるかの食い違いは解消済み（下の表） |
| 管理対象 MCP サーバ数 | `mcp.md` 本文は10サーバ、`mcp.md` の目録表・`agent-mcp-and-skill-reach.md`・`enterprise-mcp-governance.md` は11サーバ（`kirocrew-secrets` を含む）、`mcp-shareability.md` は9サーバ。同一ファイル内でも数が分かれる |
| Side Chat の読み取り専用ツールの対象バックエンド | 公式 Chat ページは Kiro CLI バックエンド、`side.md`・CHANGELOG は複数バックエンド（v0.12.2 の `side.md` は6バックエンドを列挙） |
| 音声の既定プロバイダ（piper） | 公式 voice・configuration ページは Piper を既定と記述。`voice-streaming.md` は組み込みエンジンが既定で `piper` は削除済みと記述（CHANGELOG に説明なし） |
| 呼称 Mate／Bot | v0.12.0 で UI・プロンプトの呼称が Mate から Bot に変わった（CHANGELOG v0.12.0節）。公式ページは bots・crewmate・Mates が混在。識別子・設定キー・API パス・ファイルパス（`~/.kiro/mates/` など）は mate／crewmate のまま |
| `decisions.history_budget_chars` の既定 | 公式 configuration ページは `0`、`config.md` の既定値変更表は 0 から 2000（データクラスの定義行は `docs/` 内に無い） |
| Usage タブの Estimated Tokens カード | 公式 `system/` ページは記述、CHANGELOG v0.11.0節は表示しなくなったと記述 |
| Node.js の下限 | 公式 `installation/` は 22+、`install.md`・`cli.md` は 22.12.0（KAS 同梱経路では Node 不要に変わった記述が `cli.md` にある） |
| Crew Mode（Ultra Mode）の扱い | `crew-mode.md`・CHANGELOG v0.12.0節は Ultra Mode（Feature Previews のカード）と記述。公式 `chat/sessions/` は Crew Mode の旧説明を残す |
| lesson のスコープ・トピック重複・Lessons の注入ブロック | 公式 memory ページと `memory-skills-hooks.md` で記述が異なる（スコープ、トピック重複の基準、Lessons を1ブロックとするか2ブロックとするか）。公式 CLI リファレンスの `--scope workspace` の側は解消済み（下の表） |
| `skills.lazy_load` の既定・`skill://` マッピングの扱い | `config.md`・`memory-skills-hooks.md` の複数箇所で記述が異なる |
| 公式 hooks ページ | 公式 hooks ページ（Page updated 2026-11-11）の記述（Crew 0.8 でどのイベントも自動では発火しない）と、仕様書・CHANGELOG の hooks の記述の関係は未確認。`hooks.confirm_tools` は `config.md` にだけ記載がある |
| Knowledge の設定キー | `knowledge.pool_idle_ttl_secs` は公式ページ・CHANGELOG に記載がなく仕様書だけ。`knowledge.max_ingest_file_mb`・`knowledge.embed_rate_limit` は公式ページだけ（仕様書の `KnowledgeConfig` に見つからない） |

### 新規（v0.12.2 対応で追加）

| ID・項目 | 食い違いの内容 |
|---|---|
| ハーネス数 | 公式 `features/agent-backends/` は8種。`harness-parity.md` は10種（Strands・GitHub Copilot CLI を含む）。`agent-host-contract.md` 9行は8だが同ファイルの表は10列。`claude-code-provider.md` は8つを列挙。v0.9.0 で解消した食い違いが再発 |
| Cron のタイムゾーン既定 | 公式 `features/cron/` は、設定のタイムゾーンがなければ UTC。`learn-cron-dashboard.md`・CHANGELOG v0.12.0節は、ジョブ・設定にゾーンがなければコンピュータ（ホスト）のゾーン（検出できなければ UTC） |
| `file-delivery` | v0.11.1 の `docs/`（`cli.md`・`security.md`・`messaging.md`・`feature-map/README.md`）にあった `kirocrew file-delivery approve` の記述が、v0.12.2 の `docs/` に無い。公式 `security/` ページと CHANGELOG の過去の版の節には残る。コマンドの存否は一次情報から判断できない |
| 公式 `changelog/crew/` と `llms.txt` の位置づけ | `kiro.dev/changelog/crew/` は HTTP 200 で版系列ページ（0-1〜0-12）がある。`llms.txt` に Crew 節（54 URL）がある。一次情報ヒエラルキーのどこに置くかは人の判断事項（手順書 §3.2）。kiro.dev・CHANGELOG・Release の日付は版により異なる |
| `docs/decisions/` の変更 | `docs/decisions/README.md` は記録済みのエントリを編集しないと規定するが、v0.11.1 の決定記録29件のうち1件が v0.12.2 で内容が変わっている（`README.md` の索引も変わっている）。理由は未確認 |

## 解消済み

| ID・項目 | 解消を確認した版更新 | 内容 |
|---|---|---|
| S25 クランプ範囲 | v0.6.0 対応 | 食い違いが解消済みと判明したため、両併記をやめた |
| S15 Subagent 自動サイジング上限・並行数の既定 | v0.9.0 対応（v0.12.2 でも維持） | `config.md` が `max_subagents` 0・`subagent_auto_max` 32 で `subagent.md` と一致 |
| S22 サンドボックスの値域 | v0.9.0 対応（v0.12.2 でも維持） | `auto`／`strict`／`off` で公式・`config.md`・`deep-dive` が一致 |
| `memory.inject_activity` の食い違い | v0.9.0 対応（v0.12.2 でも維持） | 仕様書が公式 memory ページと一致 |
| ブラウザの経路（公式とリポジトリ） | v0.9.0 対応（v0.12.2 でも維持） | `browser.md` と公式 `features/browser/` が一致。v0.12.0 で駆動方式が変わった（Browser Harness） |
| S12 builtin App 数の未実測 | v0.11.1 対応 | v0.11.1 の `src/` 実測で確定。v0.12.2 は未実測のため `[要検証]` に戻した（上の表） |
| SSH agent: `security-deep-dive.md` と `security.md` | v0.11.1 対応（v0.12.2 でも維持） | `security-deep-dive.md` と `security.md` が同じ条件を記述 |
| Developer Mode の要否 | v0.12.2 対応 | CHANGELOG v0.12.0節（232行）に Developer Mode が廃止された旨の記述があり、公式 agent-backends ページも Developer Mode を要しないと記述。Feature Previews のカード名（Crew Members／Crewmates）の変更時期の問いは、Bots にプレビュースイッチがなくなったため当てはまらない |
| Turn Time Limit とキーの対応 | v0.12.2 対応 | 公式 `chat/message-controls/` が `agent.chat_turn_timeout_secs` が同じ値を保持すると記述 |
| Remote crew sessions のスイッチ名 | v0.12.2 対応 | 公式 `features/multi-instance/` が「Chat on a crew」の1スイッチと記述し、旧 Remote crew sessions のスイッチはなくなったと記述 |
| `kirocrew learn add --scope workspace` | v0.12.2 対応 | 公式 CLI リファレンスの `learn add` に scope フラグがなく、repository 限定の lesson は `learn_add` ツールの `repo_scope` で作ると記載（`--repo-scope` は `learn remove` のフラグ） |
| Dynamic Dashboard: crewmate が自分のページを書けるか | v0.12.2 対応 | 公式 agents ページが 0.11 以降は書けると記述し、CHANGELOG と一致（Preview かどうかは上の表の継続項目） |
| 公式 Agent Backends の Preview・Developer Mode と `providers.md` | v0.12.2 対応 | 公式ページが Developer Mode を要しないと記述（「Experimental」の表示は公式にあり、仕様書に同じ語は見つからない） |
| Heartbeat（Mate の check-in と `HEARTBEAT.md`） | v0.12.2 対応 | `crew-mode.md` が Goals の記録の第4の cadence として別の仕組みと記述 |
| `agent.kas_bundle` オフ時の KAS の動作 | v0.12.2 対応 | `install.md` が、kiro-cli がインストール済みでサインインできるときは relay、そうでなければ同梱の KAS エンジンと記述 |
| `knowledge.extraction_pool_size`・`extraction_effort` の既定 | v0.12.2 対応 | 公式 Knowledge ページの Settings 表と `knowledge.md` に既定の記載がある（`knowledge.pool_idle_ttl_secs` は上の表の継続項目） |
| ギャップ 6（40文字の秘密鍵の推測）の置き換えの実装状況 | v0.12.2 対応 | `security.md` が `redaction_rules/` を記述し、呼び出す箇所がまだないと明記。実装状況は確認済み、ギャップ自体は継続 |
| `kirocrew cron --hide-in-chat` の説明・`dashboard.dynamic_dashboard_cards`・`slack.trusted_bot_ids`・`contributes.sessionControls` | v0.11.1 対応（v0.12.2 でも維持） | v0.11.1 対応で解消を確認した見落としの訂正 |

解消済みの食い違いを併記し続けない（`.github/UPDATE_GUIDE.md` §18）。

## 別項目と判明したもの

| ID | 内容 |
|---|---|
| S23 テレメトリ | 「①匿名利用テレメトリ（既定オン・5フィールド）」と「②`telemetry.enabled` のメトリクス／OTLP エクスポート（既定 OFF）」は別系統であり、食い違いではない。同一項目として既定値を比較しない |

## 監視項目の現在値

v0.12.2 対応時点。監視の頻度とリスクは `.github/UPDATE_GUIDE.md` §12。

| 項目 | 現在値 |
|---|---|
| S11 拒否ルール件数 | 確認できない（上の表） |
| S12 builtin App 数と `defaultEnabled` | `[要検証]`（v0.12.2 は `src/` 未解析。v0.11.1 の実測は24件・既定有効2件で、台帳に残る） |
| S22 サンドボックス既定モード | `auto`（`config.md` 3340行） |
| S23① 匿名利用テレメトリ | 送信フィールド5、既定オン（README の該当節は v0.11.1 と同じ記述） |
| S23② メトリクス／OTLP エクスポート | 既定 OFF（`telemetry.otlp_endpoints` が加わった。`04_reference/05_limits.md` を参照） |
| 既知ギャップ | v0.12.2 で9点（v0.11.1 と同じ点数。`security-deep-dive.md` の「Known gaps」節。v0.9.0 は8点） |
| Crew log | v0.8.0 から既定オン（`KIROCREW_CREW_LOG=0` で無効。`crew-log-core.md` 179行） |
| `mcp.honour_auto_approve` | 既定オン（`architecture/mcp.md` 223・462行。要再起動） |
| 既定ハーネス | 新規インストールは KAS（`harness-parity.md` 90行。公式ページは Kiro CLI。上の表） |
| Windows の非サンドボックス実行 | 保存済みの `false` を一度だけ `true` に採用（`config.md` 730行。上の表） |
| 出典間で食い違っている値 | 上の「未確定（両併記）」 |
