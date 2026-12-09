# 自律実行

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: リポジトリ README「Autonomy modes」節
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）
**出典**: <https://kiro.dev/docs/crew/features/cron/>・<https://kiro.dev/docs/crew/features/task-runner/>・<https://kiro.dev/docs/crew/features/subagents/>（Page updated 表記あり）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{heartbeat,taskrunner,subagent}.md>
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）
**出典**（`agent.max_subagents`既定値の不整合の指摘）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）
**出典**（Subagent・Cron・Heartbeat のタイムアウト値の再測定）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/resource-protection.md>
（参照: 2026-09-13 / commit `8575209` / 版 v0.6.0）
**出典**（`orchestrator.max_plan_duration_seconds`）: <https://github.com/kirodotdev/KiroCrew/blob/v0.7.2/docs/system-specs/modules/autopilot.md>（`main` ブランチでは v0.7.2 以降にこのファイルが削除されているため、タグ固定のURLを示します）
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**（v0.7.0での変更・v0.7.2での再確認）: <https://github.com/kirodotdev/KiroCrew/blob/v0.7.2/docs/system-specs/modules/{subagent,taskq,adaptive-concurrency,config,autopilot,learn-cron-dashboard,taskrunner}.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**（v0.7.2での再確認）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/resource-protection.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**: <https://kiro.dev/docs/crew/features/cron/>（Page updated 2026-10-20）・<https://kiro.dev/docs/crew/features/task-runner/>（Page updated 2026-09-25）・<https://kiro.dev/docs/crew/features/subagents/>（Page updated 2026-09-30）
**出典**（v0.8.0・v0.9.0での変更・S15 の解消・Cron の既定の再確認）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{subagent,taskq,adaptive-concurrency,config,taskrunner,heartbeat,learn-cron-dashboard,cli}.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.8.0・v0.9.0での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（`agent.subagent_timeout_secs` がダッシュボードから設定できない点の再確認）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/resource-protection.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.10.0〜v0.11.1での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{subagent,config,learn-cron-dashboard,cli,taskrunner,heartbeat,adaptive-concurrency}.md>・<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/resource-protection.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.10.0〜v0.11.1での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**: <https://kiro.dev/docs/crew/features/cron/>・<https://kiro.dev/docs/crew/chat/sessions/>・<https://kiro.dev/docs/crew/configuration/>（cron 2026-11-18・chat/sessions 2026-11-24・configuration 2026-11-19 の Page updated）
**出典**（v0.12.0 以降の変更・Cron のタイムゾーンの再確認・Heartbeat の再確認・Task Runner・Mate の Heartbeat の解消判定）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{learn-cron-dashboard,cli,heartbeat,taskrunner,crew-mode,config,subagent,taskq}.md>・<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/resource-protection.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.12.0〜v0.12.2での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.14.0 での再検証・`cron add --every` の下限・Task Runner の run のエージェント・サブエージェントの深さ）: <https://kiro.dev/docs/crew/features/cron/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/taskrunner.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/subagent.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [起動モード5分類](#起動モード5分類)
- [Scheduled: Cron](#scheduled-cron)
- [Heartbeat（分類外・実在する第6の仕組み）](#heartbeat分類外実在する第6の仕組み)
- [Task Runner](#task-runner)
- [Subagents](#subagents)
- [v0.14.1〜v0.14.3 での変更](#v0141v0143-での変更)
- [v0.14.0 での変更](#v0140-での変更)
- [未確認事項](#未確認事項)

---

## 起動モード5分類

README が整理する、Crew がユーザーの入力なしで動く5つの起動モードです。

| モード | 用途 | 起点 |
|-------|------|------|
| **Scheduled**（スケジュール） | 定期報告・監査・バックアップ・定常保守 | `kirocrew cron` または自然言語での依頼 |
| **Proactive**（自発） | 新しいユーザーメッセージを待たずに追加のパスが必要なゴール | AutoNudge・goal-loop スキル |
| **Reactive**（反応） | CIアラート・外部オートメーション・メッセージングチャネルの活動 | 認証済みエージェントwebhook・メッセージングイベント |
| **Task runner**（タスク実行） | 明示的なステップ・テスト・レビュー・チェックポイント再開を伴う有界のプロジェクト | `kirocrew run TASK.md` |
| **Subagents**（サブエージェント） | 並行して動く独立した作業ストリーム | `kirocrew spawn run "task"` |

> **Autopilot はこの分類には含まれません**。詳細は [03_chat.md](03_chat.md) を参照してください。
>
> - 公式ドキュメント（Sessions ページ Page updated 2026-11-24。2026-10-20 の版の本文は取得済みの一次情報になく、差分は確認していません）は、Autopilot をセキュリティゲートを通過したツール呼び出しを個別の確認なしに進める、セッション単位のトグルと説明しています
> - v0.7.2 以前のリポジトリ仕様書 `modules/autopilot.md` は、Autopilot を、モデルが段階プランを提示し、承認後に Python 制御のステージループが実行する Chat の per-slot モード（`mode == "orchestrator"`）と記述していました
> - v0.9.0 のリポジトリにはこのファイルがありません。`modules/taskq.md` 464行と `modules/subagent.md` 3401-3402行は、これを「retired chat Autopilot」と呼んでいます（`99e6253`。v0.12.2 の `modules/taskq.md` では 539行）。CHANGELOG の v0.8.0・v0.9.0 節にこの件の告知は見つかっていません。v0.12.2 の `docs/system-specs/modules/` にも `autopilot.md` はなく、CHANGELOG v0.12.0〜v0.12.2 にも告知は見つかっていません
>
> v0.9.0 のリポジトリで plan／approve／stage loop としての Autopilot がどう扱われるかは確認できていません（[未確認事項](#未確認事項)）。
>
> 出典: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-11-24）、`modules/taskq.md`・`modules/subagent.md`（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）、`modules/taskq.md` 539行（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。

## Scheduled: Cron

`kirocrew cron add` でスケジュールジョブを作成します。v0.8.0 以降、この CLI はエージェント・script・command・定期・ワンショットのすべてのジョブを登録できます（[v0.8.0での変更](#v080での変更cron)）。スケジュールは `--every`・`--cron`・`--at` のうちちょうど1つを指定し、`--script`・`--command`・`--agent` は同時に指定できません。

| オプション | 内容 |
|-----------|------|
| `--cron "<expr>"` | 標準cron式（`--every`・`--at` と排他） |
| `--every <secs>` | 秒単位の間隔（`--cron`・`--at` と排他） |
| `--at "<time>"` | ワンショットの実行時刻（公式 cron ページの例は `"tomorrow 9am"`）。`--cron`・`--every` と排他。v0.12.0 以降は「in 2 days」「in 1 week」のような日・週の相対表現も受け付けます（CHANGELOG v0.12.0節 287行。[v0.12.0 以降の変更](#v0120-以降の変更cronスケジュールジョブ)） |
| `--timezone "<tz>"` | ジョブ単位のタイムゾーン（IANA名）。`--cron` と `--at` に適用され、`--every` と併用すると拒否される（`modules/cli.md` 226行。v0.12.2 では 358行）。既定の記述は[下記](#タイムゾーンの既定)を参照 |
| `--skip-dates "YYYY-MM-DD,..."` | 特定日を除外 |
| `--timeout-secs <n>`（`--timeout`） | ジョブごとのタイムアウト（既定1800秒、最大24時間）。`modules/cli.md` 226行は `--timeout` と `--timeout-secs` の両方を挙げる |
| `--agent <name>` | 実行するエージェント |
| `--script FILE.py:FUNC` | script ジョブ。ファイルは事前に `~/.kiro/crew/crons/` 配下に置く必要があり、CLI はコピーしない |
| `--command "<shell>"` | command ジョブ（[制限](#command-cron-の制限)あり） |
| `--model <name>` | 実行に使うモデル（`modules/cli.md` 226行。公式 cron ページの表にはない） |
| `--[no-]persistent-session` | 実行をまたいで1つのセッションを再利用するか。既定は Persistent（[下記](#persistentfresh-セッションの既定)） |
| `--[no-]minimal-context` | 注入コンテキストを省く（[v0.7.0での変更](#v070での変更cronスケジュールジョブ)の Minimal context） |
| `--hide-in-chat` | `modules/cli.md` 226行に記載。公式 cron ページの表にはありません。仕様書 `learn-cron-dashboard.md` に説明があり、agent cron が実行開始時に作る、リンク済みのダッシュボードのチャット枠（`cron-{job_id}`）の作成を抑止します。結果は Slack／ダッシュボード通知に届き、実行履歴は History タブで見られます。`silent` とは別の項目です（[v0.11.1での変更](#v0111での変更cronスケジュールジョブ)） |
| `--auto-pause-after <N>` | 連続して失敗したら自動停止するまでの回数。`0` は停止しない（v0.11.0。`cron update` にもある。[v0.11.1での変更](#v0111での変更cronスケジュールジョブ)） |
| `--silent` | ジョブが明示的に通知を送らない限り何も配信しない（公式 cron ページ） |
| `--strict-schedule` | 実行時刻のジッタを無効にする（公式 cron ページ） |
| `--managed-by <key>` | ツールがジョブを所有するためのキー（[v0.9.0での変更](#v090での変更cronスケジュールジョブ)） |
| `--alert-after <N>` | 連続して N 回失敗するまで失敗メッセージを送らない（既定 1。ベルは毎回記録する）。`cron update` にもある（v0.12.0。`modules/cli.md` 358行） |
| `--project-path <dir>` | ジョブのエージェントセッションを動かすプロジェクトのディレクトリ。`cron update --project-path ''` で解除。`cron list` が表示する（v0.12.0。`modules/cli.md` 358行） |

推論を伴わないCronのScript／Commandは**ACPを経由しません**。

出典: <https://kiro.dev/docs/crew/features/cron/>（Page updated 2026-10-20）、`modules/cli.md` 226行（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）、`modules/cli.md` 358行（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。226行・343行から移動）。

### v0.12.0 以降の変更（Cron・スケジュールジョブ）

本節は v0.11.2・v0.12.0・v0.12.1・v0.12.2 の変更です。CHANGELOG の日付は v0.12.0=2026-11-05、v0.12.1=2026-11-09、v0.12.2=2026-11-11 です（v0.11.2 に CHANGELOG の版節はありません）。この版の UI・CHANGELOG は、Mate を **Bot** と呼びます（CHANGELOG v0.12.0節 194行）。コード識別子・設定キー・API パスは crewmate のままです。

- **失敗メッセージを控える `--alert-after N`（v0.12.0）**: 連続して N 回失敗するまで失敗メッセージを送りません（既定 1）。それまでの失敗はベルにだけ記録されます。ジョブのダイアログでは「Send the failure message after N failures in a row」で、`cron update` にもあります（`modules/cli.md` 358行、`modules/learn-cron-dashboard.md` 784-806行、CHANGELOG v0.12.0節 286行）。セキュリティゲートが一部を拒否した実行は「Partial」と表示されます（同 286行）
- **`--project-path <dir>`（v0.12.0）**: ジョブのエージェントセッションをそのディレクトリで動かし、リポジトリのステアリングファイルを読み込みます（CHANGELOG v0.12.0節 287行、`modules/learn-cron-dashboard.md` 1123-1137行）。仕様書（同 1135行）は、MCP の `cron_add`・`cron_update` とダッシュボードの Schedule フォームがこの値をまだ取らないと記述します
- **`--at` の相対表現（v0.12.0）**: 「in 2 days」「in 1 week」のように日・週を指定できます。日・週は暦日として扱われ、夏時間をまたいでも時刻を保ちます（CHANGELOG v0.12.0節 287行、`modules/learn-cron-dashboard.md` 813行）。`add --every 0` と空の `--cron` は、理由つきで拒否されます（`modules/cli.md` 358行）
- **ゾーン未設定のジョブ（v0.12.0）**: 既定のタイムゾーン設定に従い、画面では「Local」（コンピュータの現在のゾーン。検出できないときは「Local (zone not detected, runs in UTC)」）と表示されます（CHANGELOG v0.12.0節 287行）。詳細と公式ページとの差は[タイムゾーンの既定](#タイムゾーンの既定)に書いています
- **資格情報の失敗（v0.12.2）**: 認証の期限切れによる失敗は、失敗として数えられますが自動停止を起こしません。既定の閾値を超えた後は、自動停止しないジョブの失敗バックオフ（5 回目の失敗から 300 秒、倍々、最大 3600 秒。この数値は、自動停止を無効にしたジョブ、または上限を既定より大きくしたジョブについての記述です）が適用されます。失敗メッセージの出し方は `alert_after_failures` だけで決まります（`modules/learn-cron-dashboard.md` 1508行・580行、CHANGELOG v0.12.2節 25行）
- **ほかの修正（v0.12.1）**: 各ジョブは実行トランスクリプトを新しい 20 件だけ保持します。スケジュール実行のコマンドはエージェントセッションと同じ `PATH` を持ちます。エージェントの名前変更・アンインストールで実行できなくなったジョブは failed と表示されます。夏時間をまたいでも壁時計の時刻を保ち、プレビューは skip date を除きます。スケジュールから実行した `kirocrew snapshot --keep` は古いスナップショットを削除します（CHANGELOG v0.12.1節 102-108行）
- **ほかの修正（v0.12.2）**: 再起動で中断された実行はそのように報告されます。`crons.json` の深い入れ子の値で全保存が止まらなくなりました。アプリのトークン由来のスケジュールの承認モード `auto` は拒否されます（CHANGELOG v0.12.2節 25行）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。** 公式 cron ページ（Page updated 2026-11-18）の「Runs as」は、v0.11.0 から引き続き「Custom agent or a Mate」の呼称です。CHANGELOG v0.12.0節 194行は、全画面で Mates が Bots に改称されたと記述します。公式 cron ページの記述が改称後の画面を指すかどうかは、一次情報に記述がありません。

> 公式 cron ページ（Page updated 2026-11-18）は、HEARTBEAT.md による Heartbeats（60 秒ごと）、Webhooks（**Feature Preview**。Settings → Developer → Feature Previews で有効化し、Settings に Webhooks タブが現れる）、Autonudge の各節を記載しています。Page updated 2026-10-20 の版の本文は取得済みの一次情報になく、差分は確認していません。Webhooks と Autonudge の詳細は本ページの対象外で、Heartbeat は[下記](#heartbeat分類外実在する第6の仕組み)に書いています。

出典: CHANGELOG.md v0.12.0節 286-287行・194行、v0.12.1節 102-108行、v0.12.2節 25行、`modules/cli.md` 358行、`modules/learn-cron-dashboard.md` 784-806行・813行・1123-1137行・1508行、<https://kiro.dev/docs/crew/features/cron/>（Page updated 2026-11-11）（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。

### v0.11.1での変更（Cron・スケジュールジョブ）

本節は v0.10.0・v0.11.0・v0.11.1 の変更です。CHANGELOG の日付は v0.10.0=2026-10-15、v0.11.0=2026-10-24、v0.11.1=2026-10-31 です。Mate は v0.10.0 以前と公式ページでは crewmate と呼ばれていました（CHANGELOG v0.11.0節 74-75行）。v0.12.0 で UI の呼称は Mate から Bot に変わっています。

**`--hide-in-chat` の挙動（v0.9.0 の本文の誤りの訂正）**

v0.9.0 までの本文は「挙動の説明が出典に見つからない」と書いていましたが、**誤りでした**。仕様書に説明があります。その節は v0.9.0 のリポジトリにもありました（v0.9.0 の `learn-cron-dashboard.md` 635-637行）。

- `hide_in_chat: true` は、persistent セッションの agent cron が最初の実行の開始時に作る、リンク済みのダッシュボードのチャット枠（`cron-{job_id}`）の作成を抑止します。結果は引き続き Slack／ダッシュボード通知に届き、実行履歴は History タブ（`CronHistoryStore`）で見られます。既定は `false` です
- `silent`（プッシュ通知の抑止）とは別の項目で、`script`／`command` の cron は枠を作らないため効果がありません
- 仕様書は CLI の `--hide-in-chat` が `cron_add` の `hide_in_chat` と同じ引数に対応すると明記してはいません。`cli.md` 343行は `--hide-in-chat` を列挙し、すべてのフィールドを1回の `CronService.add_job` に渡すと記述し、`learn-cron-dashboard.md` 656行は `add_job` の引数に `hide_in_chat` があると記述します。CLI のフラグの説明文そのものは仕様書にありません
- 公式 cron ページ（Page updated 2026-10-20）に `--hide-in-chat` の記述はありません

出典: `learn-cron-dashboard.md` 826-828行・5247行、`cli.md` 343行（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。

**時間と失敗の制限（v0.11.0）**

- Schedule のジョブフォームで、ジョブごとの**実行時間の上限**（`timeout_secs`）と、**自動停止までの失敗回数**（auto-pause limit。`0` は停止しない）を設定できます。ボードには失敗バックオフ中のジョブが表示されます（CHANGELOG v0.11.0節 128-132行）
- 実行時間の上限は、フォームでは1〜1440分の整数で、値を変更したときだけ `timeout_secs` が送られます。API は範囲外や型違いの値を `400 invalid_timeout_secs` で拒否します。`timeout_secs` の範囲は 1〜86400 秒で、未設定または範囲外の保存値は 1800 秒で動きます（`learn-cron-dashboard.md` 818-824行）
- 自動停止の既定は連続 5 回の失敗で、`0` は停止しません（同 1227行）
- **失敗バックオフ**: 自動停止がオフ、または上限が既定より大きいジョブは、連続して 5 回目の失敗から次回実行が遅れます。待ち時間は 300 秒から始まり、失敗ごとに倍になって最大 3600 秒です。`GET /api/crons` は `consecutive_failures` と `failure_backoff_until` を返し、Next run の欄に「Delayed until HH:MM · N failures in a row」と表示されます（同 463行）
- CLI は `cron add` と `cron update` に `--auto-pause-after N` を持ちます。`0` は自動停止しません。失敗が続く間は実行のたびに 5 分待ち、失敗ごとに倍になり、最大 1 時間です（`cli.md` 343行、CHANGELOG v0.11.0節 133-137行）

出典: `learn-cron-dashboard.md` 463行・818-824行・1227行、`cli.md` 343行（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。CHANGELOG.md v0.11.0節 128-137行（`fe6f5be`）。

**ほかの変更（CHANGELOG の記述）**

- **`strict_schedule`（v0.11.0）**: `app.json` の cron は `strict_schedule` を指定して、分の頭に開始できます（CHANGELOG v0.11.0節 128-132行、`learn-cron-dashboard.md` 691行）
- **Runs as（v0.11.0）**: ジョブフォームの Runs as スイッチで Custom agent か Mate（v0.12.0 で Bot に改称）を選べます。Mate のジョブは「Mate」として一覧され、Mate での絞り込みがあります（CHANGELOG v0.11.0節 128-132行）。仕様書に Runs as スイッチと絞り込みの記述は見つかっていません（Mate のスケジュールの `member_id` の記述はあります。`learn-cron-dashboard.md` 353-363行）
- **スケジュールの修正（v0.10.0・v0.11.0・v0.11.1）**: 保存に失敗した cron の変更はロールバックされ、期限に達した実行はアラートを上げます（CHANGELOG v0.11.0節 208-210行）。失敗・タイムアウト・キャンセルした one-shot は消えずに保持（park）され、夏時間で飛ぶ時刻の one-shot は1回だけ実行され、各 agent cron の実行は先に Kiro のサインインを確認します（同 v0.10.0節 391-393行）。スケジュールの時刻ラベルは夏時間の切り替えでも壁時計の時を保ちます（同 v0.11.1節 32-34行）
- **`kirocrew spawn run`（v0.11.0）**: `--model`・`--agent`・`--crew` を取り、タスクに短いラベルを付けられます。agent の作成・更新コマンドも `--model` を取ります（CHANGELOG v0.11.0節 133-137行）。`cli.md` 344行の説明にはこれらがなく、CHANGELOG の記述だけです

出典: CHANGELOG.md v0.10.0節・v0.11.0節・v0.11.1節（`fe6f5be`）。

### v0.9.0での変更（Cron・スケジュールジョブ）

- **`--managed-by`**: インストーラなどのツールが、所有者キー付きでジョブを登録できます。キーはストア全体で一意で、同じキーでの2回目の `cron add --managed-by` は拒否され、既存のジョブ ID が示されます。置き換え（replace in place）はなく、再インストールはキーを指定した `kirocrew cron remove --managed-by <key>` の後の再登録（新しい ID）です。`--managed-by ""`（空のキー）は拒否されます。キーの書式は ASCII の `[A-Za-z0-9][A-Za-z0-9._:/@+-]{0,199}` です。`cron remove` はジョブ ID か `--managed-by` のどちらか一方を取ります（公式 cron ページ「Let a tool own a job」、`modules/cli.md` 226行、CHANGELOG v0.9.0節 128-129行）
- **失敗した実行の確認（Ask the agent）**: Schedule ページでジョブの **Logs** タブを開くと、各実行が **OK**／**Error**／**Timeout**／**Cancelled** のバッジ付きで並びます。Error または Timeout の実行には **Ask the agent** ボタンが表示され、新しいチャットを開いて、ジョブ ID・run ID・トリガー・開始時刻・実行の要約・実行出力の末尾4,000文字を含むレポートをコンポーザに入れます。ジョブの再実行や再開はしません（再実行は **Run Now** か `kirocrew cron trigger`）。成功とキャンセルの実行にはボタンが表示されません（公式 cron ページ「Inspect a failed run」、CHANGELOG v0.9.0節 122-125行）
- **使用量のフッター**: ダッシュボードでは、cron の実行結果の行にチャットターンと同じ使用量のフッター（経過時間・クレジット・モデル）が付きます。subagent の実行も経過時間の横にクレジットを報告します（公式 cron ページ「Where results go」、CHANGELOG v0.9.0節 116-118行）
- **Persistent の既定の確認**: `kirocrew cron add` が使う `CronService.add_job` の既定は `persistent_session=True`（`minimal_context=False`）です（`modules/cli.md` 226行）。下記「[Persistent／Fresh セッションの既定](#persistentfresh-セッションの既定)」を参照

出典: <https://kiro.dev/docs/crew/features/cron/>（Page updated 2026-10-20）、CHANGELOG.md v0.9.0節（`99e6253`）。

### v0.8.0での変更（Cron）

- **`kirocrew cron add` がすべての種類のジョブを登録する**: script・command・ワンショットのジョブが、ダッシュボードと同じオプションで登録できます（CHANGELOG v0.8.0節 491-492行）。拒否は stderr に出力されて非0で終了し、何も書き込まれません（引数の組み合わせの誤りは 2、検証・セキュリティ・ストアの拒否は 1）。`capabilities.cron` のガバナンスゲートは作成時にも適用され、無効にされた機能のもとで作ったジョブは保存されずに拒否されます（`modules/cli.md` 226行）
- **コマンド cron の実行環境（Linux・macOS）**: `/bin/sh` が Bash の Linux・macOS ホストでも command cron が動きます。CHANGELOG はその理由を、保存済みコマンドのブレース展開が代わりに拒否されるためと記述し、拒否の際は原因がプラットフォームごとに示されます（CHANGELOG v0.8.0節 702-704行）
- **ダッシュボードの cron 操作はダッシュボード所有者に限られる**: スケジュールジョブの編集・実行・確認・キャンセルのルートはダッシュボード所有者を要求し、アプリのトークンは自身のスケジュールジョブだけを管理できます（CHANGELOG v0.8.0節 696-699行）

出典: CHANGELOG.md v0.8.0節（`99e6253`）。

#### Command cron の制限

公式 cron ページ（Page updated 2026-10-20）の記述です。

- command cron は POSIX ホストで `sh -c` を通して実行され、**保存するときと各実行の前に検証**されます
- **拒否されるもの**: コマンド置換・ループ・特殊シェルパラメータ・ANSI-C クォート・ブレース展開。`grep -E '[0-9]'` のようにクォートした正規表現の間隔指定も含まれます
- これらが必要な検査には script cron を使います。基本正規表現では、ダブルクォート内のエスケープしたブレースは使えると記述されています
- 新たに拒否される形の保存済みジョブは、編集するまで実行のたびに失敗します。インポートはそのジョブをスキップして理由を報告します
- command cron は `/bin/sh` が Bash のホスト（Amazon Linux・RHEL・Fedora を含む）でも動きます

### v0.7.0での変更（Cron・スケジュールジョブ）

- **Minimal context**: エージェントジョブの作成・編集ダイアログ（Schedule ページ）の **Minimal context** トグル、または MCP ツールでの `minimal_context: true` で、保存履歴を必要としないジョブの注入コンテキストを省けます。ジョブの指示と必須のメンバー／プロジェクトのガイダンスは残り、エージェントは変わらず、Script ジョブにもなりません（CHANGELOG 256-259行／公式 cron ページ「Minimal context」）
- **`cron-cost-optimize` スキル**: 記録された実行履歴から script／minimal-context／full-context のどれで実行するかを推奨します。**ジョブを自分で変更することはありません**（CHANGELOG 260-262行／公式 cron ページ）
- **スケジュールどおりの発火**: 低頻度のジョブが予定の分に起動する（スキップされない）、各ジョブのスケジュールがそのジョブのタイムゾーンで表示される、persistent なジョブのタブを Schedule ページからチャットフォルダに入れられる、セキュリティゲートがツール呼び出しを拒否したジョブは成功ではなく拒否を報告する、の4点です（CHANGELOG 433-437行）

出典: CHANGELOG.md v0.7.0節（`c67c506`）、<https://kiro.dev/docs/crew/features/cron/>（Page updated 2026-09-25）。

#### タイムゾーンの既定

公式 cron ページ（Page updated 2026-11-18）は `--timezone` の既定を「defaults to global config timezone, then UTC」（グローバル設定のタイムゾーン、未設定ならUTC）と記述し、壁時計の時刻を指定するジョブには常に明示的に `--timezone` を指定するよう案内しています。同ページは「Without one, the cron expression uses the global configuration timezone and falls back to UTC only when no global timezone is configured」とも記述します。2026-08-31 更新時点の同ページは「defaults to UTC」と記述していました。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | ジョブ自身のタイムゾーンがない場合 |
> |---|---|
> | 公式 cron ページ（Page updated 2026-11-18） | グローバル設定のタイムゾーン、未設定ならUTC |
> | `learn-cron-dashboard.md` 817行（v0.12.2、`b659923`） | ジョブの `timezone`、次に設定の `timezone`（published config timezone）の順に読み、結果が空または `local` ならホストのゾーン（published host zone）になる。ホストのゾーンが検出できないときは空文字になり、呼び出し側は UTC として読む |
> | `learn-cron-dashboard.md` 813行（v0.12.2、`b659923`） | ワンショットの壁時計は、呼び出し側がジョブのタイムゾーンを渡した場合はそのタイムゾーン（`local` はホストの現在のゾーン）、渡さない場合は既定のゾーン（`get_local_tz`: 設定のタイムゾーン、なければホストのゾーン）で解決される。夏時間でスキップされる時刻は移動されずに拒否される |
> | CHANGELOG v0.12.0節 287行 | ゾーン未設定の cron ジョブは既定のタイムゾーン設定に従う。画面では「Local」（コンピュータの現在のゾーン）、検出できないときは「Local (zone not detected, runs in UTC)」 |
>
> 設定のタイムゾーンもないとき、公式ページは UTC、仕様書と CHANGELOG はコンピュータのゾーン（`local`）と記述しています。
>
> v0.11.1 以前の `learn-cron-dashboard.md` が使っていた「published server-timezone fallback」の語は、v0.12.2 の記述にはありません。同ファイル 817行は、設定の `timezone`（published config timezone）とホストのゾーン（published host zone）を別項目として定義します。

仕様書（同 823行）は、旧ストアの「ゾーン未設定のジョブ」を、設定のタイムゾーンが未設定または `local` のときだけ UTC として固定する移行（Store version 3、`zone_default_migration`）を記述します。CHANGELOG にこの移行の説明は見つかっていません（仕様書のみ）。

出典: <https://kiro.dev/docs/crew/features/cron/>（Page updated 2026-11-18）、`learn-cron-dashboard.md`（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。v0.9.0 の記述（519行・521行）は `99e6253`、v0.7.2 の記述（282行）は `c67c506`。

#### Persistent／Fresh セッションの既定

**出典間の食い違いは v0.9.0 で解消しました。** `kirocrew cron add` が使う `CronService.add_job` の既定は `persistent_session=True` です（`modules/cli.md` 226行、`99e6253`）。公式 cron ページ（Page updated 2026-10-20。2026-11-11 でも同じ記述）も、`--persistent-session` の説明で「persistent is the stored default」、セッションの節で「**Persistent** (default)」と記述しており、リポジトリと公式の現行の記述が一致しています。

- Fresh（実行ごとに別のセッション）にするには、ダッシュボードか MCP ツールで `persistent_session: false` を設定するか、CLI で `--no-persistent-session` を指定します
- 履歴: 2026-08-31 更新時点の公式 cron ページは Fresh を既定と記述していました。v0.7.2 時点のリポジトリ仕様書（`learn-cron-dashboard.md`）には既定の明記が見つかっていませんでした

出典: <https://kiro.dev/docs/crew/features/cron/>（Page updated 2026-10-20）、`modules/cli.md` 226行（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。

### v0.3.0での変更（Cron・スケジュールジョブ）

- **各jobが自身の時間予算を設定できる（最大24時間）**。従来の固定30分上限を置き換えます。jobのinstructionsは50,000文字まで記述できます（CHANGELOG 184行）。**⚠️ これは job（スケジュールジョブ）の時間予算であり、[Subagent](#subagents) の1件あたりハードタイムアウトとは別項目です**（Subagent 側は v0.3.0（`21584ea`）時点では1800秒＝30分でしたが、**v0.6.0 で10800秒＝3時間に変更**されました。[04_reference/05_limits.md](../04_reference/05_limits.md)参照）
- **スケジュールジョブが毎実行ごとに再審査される**。作成時のみでなく発火ごとに現行ポリシーへ照合されるようになり、復元したバックアップが承認システムを迂回してshellコマンドを持ち込むことができなくなりました（CHANGELOG 215行）
- **ジョブのPythonソースをターミナルなしで読める**。ジョブ詳細ビューにハイライト付き・読み取り専用で表示されます（CHANGELOG 186行）

出典: CHANGELOG.md v0.3.0節（`21584ea`）。

> **Cron自体の最小間隔（v0.3.0で確認、v0.9.0・v0.11.1で再確認）**: `docs/system-specs/modules/learn-cron-dashboard.md` の「## Cron Service (`cron.py`)」節（236行、v0.9.0、`99e6253`）が、3種のスケジュール方式を「`every` (interval, **min 60s**), `at` (one-shot timestamp), `cron` (5-field expression)」と定義しています（379行。v0.7.2 では 173行（`c67c506`）、v0.3.0（`21584ea`）時点では59行）。あわせて、他エージェントからインポートしたスケジュールにも「整数秒かつ60秒以上」の検証ルールがあります（同ファイル1204行。v0.7.2 では 910-911行、`21584ea` 時点では299行）。
>
> **v0.14.0 で仕様書の記述が見つかりました**（上の「[v0.14.0 での変更](#v0140-での変更)」）。以下は v0.12.2 までの記述です。
>
> `kirocrew cron add --every` の下限そのものを明記した記述は、`modules/cli.md` 226行と公式 cron ページ（Page updated 2026-10-20）には見つかっていません。Cron Service の最小60秒は仕様書にあり（v0.11.1 でも 455行・1437行、`fe6f5be`。v0.12.2 では 565行、`b659923`）、`cron add --every` 自体にこの下限が適用されるかは一次情報に記述がありません（未確認）。

## Heartbeat（分類外・実在する第6の仕組み）

README の起動モード5分類には無いが、`modules/heartbeat.md` に実在する仕組みです。**分類の差として両方扱います。**

- `kiro_crew/heartbeat.py` が既定60秒間隔で周期的なバックグラウンドタスクを実行
- `~/.kiro/crew/workspace/HEARTBEAT.md` を読み、空でないタスクをエージェントに送信
- タスク1行につき1つ（複数行非対応）。`#` で始まる行・空行は無視
- HTML コメント: 閉じたコメント（`-->` または `--!>` で終わる）は中身だけを隠し、複数行にまたがってもよい。同じ行の `<!--` の前や `-->` の後の文字はタスクとして残る。閉じられない `<!--` はその行の残りだけを隠し、行番号つきの警告をログに出す（後続の行は隠さない）（`modules/heartbeat.md` 29-31行、v0.12.2）
- 行頭のリスト記号（`-`・`*`・`+`・`1.`・`1)`）とチェックボックス（`[ ]`・`[x]`・`[X]`）は、エージェントに渡すタスクの文から取り除かれる（同 32行）
- 完了したタスクの行だけを書き換え、ほかの行（見出し・コメント・保持するタスク・改行）はバイト単位で保つ（同 33行）
- エージェントの応答に `HEARTBEAT_KEEP` が含まれていれば未完了として次のtickまで保持、無ければ完了として削除
- 例外が発生したタスクは自動的に保持（再試行）
- 15tickごとにFTSインデックスを再構築（既定間隔で約15分ごと）
- 無人ターンのため、1タスクあたり1800秒（30分）のタイムアウトがCronの `_JOB_TIMEOUT_SECS` と同じ形で適用される

### v0.12.0 以降の変更（Heartbeat）

- **解析規則（v0.12.2 の仕様書）**: 上記の HTML コメント・リスト記号・チェックボックス・書き戻しの規則は `modules/heartbeat.md` 27-34行の記述です。**CHANGELOG に説明が見つかっているのは、BOM つきで保存した `HEARTBEAT.md` も読める点だけです**（CHANGELOG v0.12.2節 25行）
- **タスク処理の切り離し**: タスク処理は tick から切り離した独立のタスク（`_process_task`）として動き、1パスが `HEARTBEAT_TASK_TIMEOUT_SECS` まで続いても、FTS 再構築・日次の掃除・アイドルの consolidation は tick の周期を保ちます。前のパスが続いている tick はファイルを読まずに飛ばします（`modules/heartbeat.md` 61-62行。仕様書の差分のみ）
- 既定間隔 60 秒・15 tick の FTS 再構築・`HEARTBEAT_KEEP`・1800 秒のタイムアウトは変わっていません
- 公式 cron ページ（Page updated 2026-11-18）は、HEARTBEAT.md を 60 秒ごとに読む Heartbeat を「Heartbeats — reactive monitoring」の節で説明します（成功時はタスクを消し、失敗時は書き戻して次の tick で再試行し、配送先は設定済みの面）。本ページの記述と照合して食い違いは見つかっていません

出典: `modules/heartbeat.md` 27-34行・61-64行、CHANGELOG.md v0.12.2節 25行（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。

### v0.11.1での変更（Heartbeat）

本節の内容は v0.11.1 の仕様書で確認したもので、**CHANGELOG に説明は見つかっていません**。既定間隔 60 秒・15 tick・`HEARTBEAT_KEEP`・1800 秒のタイムアウトは変わっていません（`modules/heartbeat.md` 5・64行ほか）。

- **ツール承認は名前一致から同一性（identity）一致になった**: Heartbeat は無人のため、人が押す承認ボタンがありません。許可リストは、v0.9.0 ではツール名の完全一致（`HEARTBEAT_SAFE_TOOLS`）でした。v0.11.1 では、アダプタの `_meta` から来た信頼できる識別（`tool_name` と `mcp_server_name` の組）が必須（`event.mcp_identity_trusted`）で、`tool_name` が空でないことも求められます。許可の対象は、ホストの読み取り専用の組み込みツール（`fs_read`・`glob`・`grep`・`web_fetch`・`web_search`）、`kirocrew-core` の副作用のない読み取りツール、読み取り専用と分類されて `git` を含まないシェルコマンド、エディションが固定した `@server/tool` の識別です。書き込みツール（`send_message`・`file_send`・`cron_add`・`fs_write`）は拒否されます（`modules/heartbeat.md` 126-140行）
- **信頼できる識別を持たないバックエンドは、Heartbeat でツール承認を受けません**: 仕様書は claude-agent-acp と opencode を例に挙げ、これらはテキストだけのポーラーとして動くと記述します。拒否は SEL に `reason=no_trusted_identity` で記録されます（同上）
- ユーザーの `auto_approve_tools` は Heartbeat では無視され、許可リストが唯一の承認の根拠です。`auto_deny_tools` は維持されます。この点は v0.9.0 の仕様書にもありました（v0.9.0 の `modules/heartbeat.md` 126-130行）

出典: `modules/heartbeat.md`（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。

> **Bot（v0.11.0 時点の呼称は Mate）の Heartbeat check-in（v0.11.0）**: CHANGELOG v0.11.0節 76-77行は、Goals タブの opt-in の Heartbeat check-in が Mate を 30・60・120・240 分ごとに起こすと記述します。**本節の `HEARTBEAT.md` の Heartbeat とは別の仕組みとして、仕様書に記述があります。** `modules/crew-mode.md` 3067-3085行（v0.12.2。v0.11.1 では 2578行付近）は、Goals の記録の第4の cadence（`member_goals.CADENCE_HEARTBEAT`、既定オフ）で、間隔は 30・60・120・240 分、スケジュールは `goal-heartbeat:<slug>` のゲートウェイスケジュール（cron 式 `*/30 * * * *`・`0 * * * *`・`0 */2 * * *`・`0 */4 * * *`）、各 wake はその Bot の文脈全体への1回のモデルターンと記述します。同ファイルに `HEARTBEAT.md` を読む記述は見つかっておらず、`modules/heartbeat.md` は Bot（Mate）を記述しません。以前の本文の「判定できていません」は、`crew-mode.md` を調べていなかったことによるものでした。

### v0.9.0での変更（Heartbeat）

本内容は v0.9.0 タグの仕様書で確認したもので、CHANGELOG の v0.8.0・v0.9.0 節は説明していません。既定間隔 60 秒・FTS 再構築の 15 tick・タスクのタイムアウト 1800 秒・`HEARTBEAT_KEEP` は v0.7.2 から変わっていません（`modules/heartbeat.md` 5・10・64・147行ほか）。

- **責務の追加**: 仕様書の Responsibilities は、タスク処理・FTS 再構築のほかに、①毎日の保持期間の掃除（`_PRUNE_TICKS` ごと。`memory.history_max_days` に従う履歴の掃除と SEL の掃除）、②アイドルセッションの consolidation（毎 tick）、③回転するメモリのバックアップ（最初の beat と、以降 `_MEMORY_BACKUP_TICKS`＝1440 tick ごと。`memory.backup_enabled` が有効なときだけ実行し、`memory.backup_keep` 個を保持）を挙げています（`modules/heartbeat.md` 9-13行）
- **メモリが所有者の復旧待ちのとき**: Global memory が復旧待ち（`MemoryStartupUnavailable`）の間、beat はアイドルの consolidation とバックアップのスケジュールだけを行い、タスク処理・FTS 再構築・掃除は行いません（同 15行）
- **Heartbeat 用セッションは cycle ごとに破棄される**: cycle の終わりに、セッションがあれば毎回破棄し、次の cycle の最初のタスクが新しいセッションを開始します。コンテキスト使用率はログに残るだけです（同 90-102行）。v0.7.2 の仕様書は、コンテキスト・プロンプト回数が閾値を超えたときだけ破棄すると記述していました
- **cycle 中の追記は保持される**: HEARTBEAT.md に cycle 中に追記したタスクは、ファイルロックのもとで再読込・マージされ、アトミックに置き換えられます。cycle の snapshot にあったタスクの編集・削除だけが上書きされます（同 157行）
- **`chat-N` スロットに配送できないとき**: 解決できないスロットへの配送は破棄され、SEL に `heartbeat_prompt_deliver`（`outcome=not_found`）と警告が記録されます。Slack DM へのフォールバックはありません（同 199行）。v0.8.0 以前の仕様書は「Falls back to Slack DM if slot not found」と記述していました。使用中のスロットへの配送はキューに入ります

出典: `modules/heartbeat.md`（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。v0.7.2 の記述は `c67c506`、v0.8.0 の記述は v0.8.0 タグ（`4d205da`）の同ファイルです。

## Task Runner

仕様ファイルを読み、LLMでステップに分解し、各ステップをACPセッションで実行します。テストによる検証・リトライ・進捗のチェックポイント保存を伴います。

主な機能: 複数タスクの同時実行・対話的なツール承認・ステップごとのセッション分離（全メモリ注入込み）・git連携のステップコミット／リバート・実差分による独立レビュー・循環検出・再起動をまたぐディスク永続化・活動監視ベースの停滞検出・リソース枯渇を防ぐバッチ並列実行。

内部は `taskrunner.py`（オーケストレータ）＋4つのヘルパーモジュール（`task_models.py`／`task_planner.py`／`task_executor.py`／`task_reporter.py`）に分割されています。

### v0.12.0 以降の変更（Task Runner）

本節の内容は v0.12.2 の仕様書で確認したものです。**CHANGELOG に説明があるのは、再起動をまたぐ再開（v0.12.1節 98行）と、キャンセルされたステップ・Task Runner を無効にしたときの保存済み task plan（v0.12.2節 37行）だけです。** それ以外は仕様書の差分にだけあり、CHANGELOG・Release 本文に説明は見つかっていません。`taskrunner.test_command`・`taskrunner.require_verification`・`taskrunner.max_parallel_steps` の値は変わっていません（`modules/taskrunner.md` 884-895行、`modules/config.md` 3397-3400行。v0.11.1 の節の行番号はこの版でずれています）。

- **run がエージェントを持つ**: `Project.agent` に保存され、`runs.json` に永続化されます。ステップ・レビュー・分解・replan・lesson の各セッションは、その run のエージェントで開きます。`execute_plan` の `agent` は未開始（`planned`）の run にだけ効き、一時停止・キャンセル・失敗した run は元のエージェントで再開します（`modules/taskrunner.md` 453行・635行）
- **gateway の停止・再起動**: グレースフルな停止・再起動は、クラッシュと同じ扱いで active な run を終わらせます（`_shutdown` が先に `TaskRunner.begin_shutdown()` を呼びます）。gateway の停止で run が打ち切られたとき、run が所有する worktree は再開のために保持されます（同 652行・1011行）。CHANGELOG v0.12.1節 98行は「the task runner keeps an active run resumable across a graceful restart」と記述します
- **キャンセルされたステップ・無効化（v0.12.2）**: キャンセルされたステップは、ワークフローと Task Runner の並列グループで失敗として扱われます。Task Runner を無効にしている間は、保存済みの task plan 形式のワークフローが拒否されます（CHANGELOG v0.12.2節 37行）。仕様書（同 827-838行）は、`POST /api/workflows/definitions/{ref}/run` が 409 `app_disabled`、`/workflow <name>` が同じ文面で拒否し、`workflow_run` MCP ツールが拒否を中継し、保存済みの Python ワークフローはこのスイッチを読まないと記述します
- **データホームを分けた構成**: `KIROCREW_HOME` を上書きしたデータホームは、レジストリを `runs-<data_home_id>.json` にします（既定のホームと、既定のワークスペースルートの外の work dir は `runs.json`）。初回起動時に `_adopt_home_rows` が、共有の `runs.json` から自分のホームのセッション履歴に属する行だけをコピーします（`modules/taskrunner.md` 748-777行）。ユーザーへの影響は、データホームを分けた構成に限られます

出典: `modules/taskrunner.md`・`modules/config.md`、CHANGELOG.md v0.12.1節 98行・v0.12.2節 37行（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。

### v0.11.1での変更（Task Runner のテスト検証）

本節の内容は v0.11.1 の仕様書で確認したもので、v0.9.0 の仕様書にはありません。**CHANGELOG に説明は見つかっていません（仕様書の差分のみ）。**

- 各ステップは、実行の結果とは別に検証の結果 `Task.verification` を持ちます。値は `passed`（設定したコマンドが終了コード 0 で終わった。検証済みとされる唯一の値）・`failed`（非 0 で終わった。テスト 0 件の収集やタイムアウトを含む）・`skipped`（`--no-test` でテストが切られている、またはコマンドが起動できない）・`not_configured`（`taskrunner.test_command` が空）・空文字（まだ結果なし）です（`modules/taskrunner.md` 835-893行）
- コマンドは `config.json` の **`taskrunner.test_command`** からだけ取ります。argv のリストで、シェルを通さずに実行します。プロジェクトからの推測はしません。サンドボックス内のエージェントは `config.json` を書けません。不正なリスト（空文字列の要素を含むものを含む）は空として読み込まれます。`taskrunner.require_verification` とともに `restart=True` です（`modules/taskrunner.md` 835-893行、`modules/config.md` 3024-3025行）
- 判定は終了コードだけです。テストを1件も実行せずに終了コード 0 で終わるランナー（すべてスキップした pytest など）は `passed` になります。仕様書は、テスト 0 件で失敗するコマンドを選ぶよう記述します。`failed` は既存の再試行（`MAX_RETRIES`）の経路に入ります
- **`taskrunner.require_verification`**（既定 `false`）: オンにすると、`passed` だけがステップを通します。検証が動かなかったステップはその試行で失敗し、再試行されません。コマンドが空、または `--no-test` のときは、最初のステップの前に run 自体を失敗させます。オンにする前に通ったステップは、再開しても再検証されません。オフ（既定）では、`skipped` と `not_configured` のステップも従来どおり通り、結果が報告されます
- 公式 Task Runner ページ（Page updated 2026-09-25）は `--no-test` に触れますが、この2つのキーには触れていません

出典: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/taskrunner.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

### v0.8.0での変更（並列ステップ数）

本内容は v0.9.0 タグの仕様書で確認したもので、CHANGELOG の v0.8.0・v0.9.0 節は説明していません。

- **`taskrunner.max_parallel_steps` の既定が `2` から `0`（自動）になりました**。有効な並列ステップ数は `min(taskrunner.max_parallel_steps, ホストの安全上限)` で、安全上限は `compute_memory_sized_parallel_cap` が空きメモリと1エージェントあたりの（学習済みまたは設定済みの）メモリ費用から算出します。結果は `agent.subagent_auto_max` を超えず、3 を下回りません（メモリを読み取れないときは 3）。正の値は並列数を下げる方向にだけ働き、ホストの安全上限を超えることはできません（`modules/taskrunner.md` 624-640行、`modules/config.md` 2700行、`99e6253`）
- v0.7.2 の仕様書は、上限を `compute_max_subagents(cfg)` として `min(taskrunner.max_parallel_steps, compute_max_subagents(cfg))` と記述し、既定を `2` としていました（v0.7.2 `modules/taskrunner.md` 609-616行、`modules/config.md` 1888行、`c67c506`）。v0.8.0 タグ（`4d205da`）の `modules/config.md` 2035行は既に `0`（自動）です
- 理由が仕様書に書かれています: `compute_max_subagents` は v0.9.0 では `agent.subagent_auto_max` そのものを返す天井値になり、メモリは Subagent の起動ごとの床（`agent.spawn_min_memory_gb`）が受け持つ一方、TaskRunner のステップにはそのような起動ごとの床がないため、メモリ算出を残している、と記述しています（`modules/taskrunner.md` 628-634行）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | TaskRunner の並列数 |
> |---|---|
> | 公式 Task Runner ページ（Page updated 2026-09-25。v0.7.2 時点から差分なし） | 依存関係のないタスクは「parallel batches of 3 (`_MAX_PARALLEL_TASKS`)」で並列に走り、現在のバッチが終わってから次が始まる。定数表は `_MAX_PARALLEL_TASKS`＝3（並列バッチ）、`_MAX_CONCURRENT_TASKS`＝3（同時実行 run） |
> | `modules/taskrunner.md` 624-640行・`modules/config.md` 2700行（v0.9.0、`99e6253`） | 上記の `min(taskrunner.max_parallel_steps, ホストの安全上限)`、既定 0（自動）。`_MAX_PARALLEL_TASKS` は v0.9.0 の `docs/system-specs/`・`docs/architecture/` に記述が見つからない。`_MAX_CONCURRENT_TASKS` は `modules/taskrunner.md` 400行に残り、タスク受付ゲートが run の状態を変える前に適用すると記述される（タスク受付を取り付けたときはゲートを省略し、レーンがステップを計量する） |
>
> 公式ページのバッチ実行と、`taskrunner.max_parallel_steps` の関係は確認できていません。

出典: <https://kiro.dev/docs/crew/features/task-runner/>（Page updated 2026-09-25）、`modules/taskrunner.md`・`modules/config.md`（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。

### v0.7.0での変更（クラッシュ復旧・永続タスクキュー）

Task Runner のステップは、Subagent・Workflow の呼び出しと同じ**永続タスクキュー**に記録されるようになりました（CHANGELOG 309-313行。キューの仕組みは [Subagents の v0.7.0での変更](#v070での変更subagent永続タスクキュー適応的並行) を参照）。公式 Task Runner ページは、run と受け付けた各ステップを**実行前に記録**し、Gateway の再起動後は再試行が安全かどうかで中断した作業を照合すると記述します。

| 中断した作業 | 再起動後の扱い |
|---|---|
| git で協調している run | チェックポイントから**自動で再開**。passed／skipped のステップは完了のまま、未完了のステップには新しい試行記録が作られる |
| git worktree などの冪等性の保証がない run | 副作用が不明である旨の通知付きで **Paused** として再オープン。外部の状態を確認してから Tasks ページで再開する |
| キューにあったが開始していなかったステップ | 旧 Gateway のものとして cancelled にされる。run を再開すると、所有者のいないキュー行を実行するのではなく新しいステップ記録が受け付けられる |

run の投影は `~/.kiro/crew/tasks/` 配下に、共有のスケジューリングキューは `tasks/tasks.db` に保存されます。

出典: <https://kiro.dev/docs/crew/features/task-runner/>（Page updated 2026-09-25）「Crash recovery」、CHANGELOG.md v0.7.0節 309-313行（`c67c506`）、`taskrunner.md` 405-413行（`c67c506`）。

### v0.6.0での変更（無人 auto-run plan の時間上限）

> **v0.9.0 時点の確認状況**: 本節の出典 `modules/autopilot.md` は v0.8.0 のリポジトリには存在しますが、v0.9.0 のリポジトリには存在しません。`orchestrator.max_plan_duration_seconds`・`orchestrator.stage_timeout_seconds` は、v0.9.0 の `modules/config.md` など `docs/system-specs/` の仕様書に記述が見つかっていません。一方、公式 Configuration ページ（Page updated 2026-10-20）は `orchestrator.max_plan_duration_seconds`（`7200`、「Whole-plan limit for unattended auto-run plans; `0` removes it」）を設定表に記載しており（Page updated 2026-11-11 の設定表にも同じ記載があります）、CHANGELOG v0.6.0節 1409-1411行（`99e6253`）は無人の auto-run plan が2時間で停止すると記述しています。**v0.9.0 でこの上限が有効かどうかは確認できていません（未確認）。** 以下の表は v0.6.0・v0.7.2 時点の記述です。`orchestrator.stage_timeout_seconds` を記述する出典は削除された `autopilot.md` のみで、公式 Configuration ページにも記載がなく、v0.9.0 では未確認です。
>
> 出典: <https://kiro.dev/docs/crew/configuration/>（Page updated 2026-10-20）、CHANGELOG.md v0.6.0節 1409-1411行（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。

**無人の auto-run plan は2時間で停止します（v0.6.0 の記述）。** これは v0.6.0 の破壊的変更です。

| 項目 | 内容 |
|---|---|
| 設定キー | `orchestrator.max_plan_duration_seconds`（既定 `7200` 秒＝2時間） |
| 無効化 | `0` を設定すると上限がなくなります |
| 判定タイミング | **plan 全体の実時間予算**で、**各ステージ境界でチェック**されます（ステージの途中で打ち切られません） |
| 警告 | 予算の75%に達した時点で1回だけ警告します |
| 適用外 | **stage-gated な plan は打ち切られません** |
| 関連キー | `orchestrator.stage_timeout_seconds`（ステージ単位のタイムアウト） |

出典: `docs/system-specs/modules/autopilot.md` 283行（既定2時間）・288-290行（75%の警告・`auto_run` のみに適用）・499-500行（設定キーの表）（v0.7.2で再確認、`c67c506`）。

## Subagents

`kirocrew spawn run "task"` で並行作業を委任します。

**並行数の上限（S15）— 出典間の食い違いは v0.9.0 で解消しました**:

- `agent.max_subagents` の既定は **`0`（自動）**、自動サイジングの上限 `agent.subagent_auto_max` の既定は **`32`** です。`modules/subagent.md` 112行と `modules/config.md` 2653-2654行は、いずれも v0.9.0 でこの値を記述しています（`99e6253`）
- 固定の上限（`agent.max_subagents` の正の値）は `3`〜`64` の範囲で読み込まれ、`agent.subagent_auto_max` も `3`〜`64` にクランプされます（`SUBAGENT_AUTO_MAX_CEILING` = 64。`modules/config.md` 2653-2654行・3092行）。正の値を指定すると固定キャップになります
- `max_subagents` が `0` のとき、並行数の上限は `agent.subagent_auto_max` の値そのもの（3 未満にはならない）です。`modules/subagent.md` 144-163行は、この上限をホストメモリから算出しないと記述します。メモリは起動ごとの空き容量の床（`agent.spawn_min_memory_gb`）が受け持ち、床を満たせない起動はキューで待ちます。ホストメモリを読み取れないときの自動上限は `3` です。`agent.spawn_min_memory_gb` を `0` 以下にして床を無効にした場合に限り、自動上限はホストメモリから算出されます（`compute_memory_sized_parallel_cap`）
- 履歴: v0.7.2 以前は `modules/config.md` が `agent.max_subagents` を `= 3`、`agent.subagent_auto_max` を `= 16` と記述し、`modules/subagent.md`（`0` と `32`）と一致していませんでした（v0.7.2 `config.md` 1847-1848行・`subagent.md` 99行、`c67c506`）。v0.8.0 タグ（`4d205da`）の `modules/config.md` 1993-1994行で既に一致しています。CHANGELOG の v0.8.0・v0.9.0 節にこの変更の説明は見つかっていません

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | 並行数の上限の決まり方 |
> |---|---|
> | 公式 Subagents ページ（Page updated 2026-09-30） | 「Crew auto-sizes the concurrent cap from available host memory and CPU. A configured ceiling can narrow it further」（利用可能なホストのメモリと CPU から並行数の上限を自動で決め、設定した天井がさらに狭められる） |
> | `modules/subagent.md` 144-163行（v0.9.0、`99e6253`） | 自動上限は `agent.subagent_auto_max` の値で、ホストメモリから算出しない（床を無効にしたときだけ算出）。メモリは起動ごとの床が受け持つ |

その他の確定事項:

- **1サブエージェントあたりのハードタイムアウト: 10800秒（3時間）**。設定キーは `agent.subagent_timeout_secs`（`subagent.py` の `_TIMEOUT_SECS` がフォールバック）。ロード時に `60`〜`86400` へクランプされ、`0` は既定を使います（`modules/config.md` 2656行・3094行、`modules/subagent.md` 123行、`99e6253`）。**v0.5.0以前は1800秒（30分）の固定値**でした
  - ⚠️ **このキーはダッシュボードから設定できません**。`resource-protection.md` 490-493行（v0.9.0、`99e6253`。v0.7.2 では 424-427行）は「config PUT の allowlist はターン予算と並行数の上限しか含まないため、subagent の期限を上げるには CLI か `config.json` の編集が必要」と述べています。v0.9.0 の CHANGELOG は Subagent Settings が Settings → Agent Harness に移ったと記述しますが（CHANGELOG v0.9.0節 150-153行）、移動後の画面にこのキーの項目があるかは確認できていません（未確認）
  - タイムアウト時のエラー文は `Timed out after {N} minutes` で、N は**その run が実行開始時に捕捉した期限**（分）です。既定の 10800 秒なら 180 になります。**v0.9.0 の本文は固定文言の `Timed out after 180 minutes` と書いていました**（v0.9.0 の `subagent.md` 1922行は固定の 180 分）。v0.11.1 では、各 run が期限を `SubagentInfo.timeout_secs` に捕捉し、`asyncio.wait_for` と reaper の両方がその値を強制します。設定の再読込は次の run から適用されます（`subagent.md` 198行・2306行、`config.md` 2977行、`fe6f5be`）。`start_reaper()` が60秒間隔で期限超過のサブエージェントを強制終了します（v0.9.0 の `subagent.md` 2133行、`99e6253`）
- 外側のキャップ: セマフォ待機＋注入の最大合計秒数 1200秒（20分。`_ON_DONE_TIMEOUT`）
- 内側のキャップ: `stream_and_collect` 1回あたり900秒（15分。`INJECTION_TIMEOUT`）
- 1サブエージェントあたりのツール呼び出し予算: **既定1000**（`_TURN_LIMIT`。`agent.subagent_max_turns` で変更可能、ロード時に `[1, 1000]` へクランプされるため既定値が上限と同じです）。**v0.6.0以前は既定100**でした（`config.md` 407行「`agent.subagent_max_turns` (100 -> 1000, #12203)」）。公式 Subagents ページも「up to 1000 tool calls」と記述します
  - 出典: `config.md` 2655行・`subagent.md` 124行・`resource-protection.md` 18行（`99e6253`）
- 下限3（自動上限の下限、固定上限の下限）。**サブエージェントからさらにサブエージェントを起動できるかは確認できていません**（未確認）。`modules/subagent.md` 126行は `_SYSTEM_PREFIX` を「Injected before task text to prevent spawn recursion」と記述する一方、同 573-581行・2864行と `modules/config.md` 2672行（`agent.child_reserve`）は、ネストした起動（nested task）を前提にした記述を持ちます。両者の関係は精査できていません
- 空きメモリの admission gate（`agent.spawn_min_memory_gb`）は、Linux では cgroup の余裕量、macOS と Windows ではネイティブのメモリ読み取りを使います。**ホストのメモリも有限の cgroup 上限も読み取れないときに限って fails open**（チェックをスキップして起動を許可）します（`subagent.md` 238-242行、`99e6253`）。**v0.6.0 では `/proc/meminfo` を読むため Linux のみ有効で、非Linuxでは fails open** でした（v0.6.0 `subagent.md` 52-55行、`8575209`）。本内容は v0.7.0 以降のタグの仕様書で確認したもので、CHANGELOG には記載が見つかっていません。**`agent.spawn_min_memory_gb` の既定は `2.0`（GiB）** です（[v0.8.0での変更](#v080での変更subagentメモリ委任)）

### v0.12.2 での再確認（Subagent）

v0.12.2 の仕様書で、本節の値は変わっていないことを確認しました。公式 Subagents ページ（Page updated 2026-09-30）にも変更はありません。仕様書の行番号は v0.12.2 で次のようにずれています。

| 項目 | 値 | v0.12.2 の出典（`b659923`） |
|---|---|---|
| `agent.max_subagents`・`agent.subagent_auto_max`・`SUBAGENT_AUTO_MAX_CEILING` | 0（自動）・32・64 | `config.md` 3345-3346行・3942行 |
| `agent.subagent_max_turns`・`agent.subagent_timeout_secs` | 1000（`[1, 1000]`）・10800（ロード時 60〜86400） | `config.md` 3347-3348行・3943-3944行、`subagent.md` 224行 |
| `agent.child_reserve` | 1 | `config.md` 3366行 |
| `agent.spawn_min_memory_gb`（旧既定 4.0 から 2.0） | 2.0 | `config.md` 728行、`subagent.md` 214行 |
| `agent.subagent_queue_max_wait_secs`・`agent.subagent_spawn_stagger_secs` | 1800・0.25 | `config.md` 3358行・740行 |
| `_ON_DONE_TIMEOUT`・`INJECTION_TIMEOUT`・`_STALL_IDLE_SECS` | 1200・900・120 | `subagent.md` 221-222行・225行 |
| `SPAWN_BATCH_MEMBERS_MAX` | 128 | `subagent.md` 3897行・4248行 |
| `agent.subagent_timeout_secs` がダッシュボードから設定できない点 | 継続 | `resource-protection.md` 637-641行 |
| 1タスクの委任（`operation="spawn.solo"`） | 許可のみの SEL 記録 | `subagent.md` 3925-3927行 |

CHANGELOG v0.12.1節 95-97行は「Nested sub-agent runs show in the root chat's sub-agents panel and inherit its trust」と記述します。ネストした sub-agent の run の存在を示す記述ですが、`subagent.md` 226行の `_SYSTEM_PREFIX`（「prevent spawn recursion」）との関係の説明は見つかっていません（[未確認事項](#未確認事項)）。

出典: `modules/config.md`・`modules/subagent.md`、`docs/architecture/resource-protection.md`、CHANGELOG.md v0.12.1節 95-97行（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。

### v0.11.1での変更（Subagent）

本節は v0.10.0 以降の変更です。**CHANGELOG に説明があるのは、タスクごとのバックエンド指定だけです。それ以外の項目は仕様書の差分にだけあり、CHANGELOG・Release 本文に説明は見つかっていません。** 公式 Subagents ページ（Page updated 2026-09-30）に変更はありません。

- **タスクごとのバックエンド指定（v0.10.0）**: `spawn_run` はタスクごとにバックエンドを取れます（CHANGELOG v0.10.0節 266-267行）。仕様書の `backend` 引数は、ガバナンス規則と同じ綴り（`kiro`・`claude`・`codex` など）で指定し、一括起動全体に効きます。`tasks[]` の項目ごとに上書きもできます。未知のバックエンド、選べないもの、未インストールのもの、Gateway の再起動待ちのものは、起動前に 400（`unknown_backend`・`backend_not_installed`（`install_command` つき）・`backend_restart_required`）で拒否されます。指定すると親のランタイムを共有せず、ウォームプールも使いません。`spawn_continue` は、会話がそのハーネスにあるため、ライブの記録か `state.json` から指定を引き継ぎます（`modules/subagent.md` 3660行）。バックエンドの種類は [15_agent-backends.md](15_agent-backends.md#v0111での変更) を参照してください
- **macOS の空きメモリの床の読み取りが厳しくなった**: macOS では、起動前の床が、緩い合計値ではなく `free + purgeable + min(inactive, external)` のページ数から読んだ値と比べられます。負荷の高い Mac では、同じ `agent.spawn_min_memory_gb` でも起動の保留が増えます。床だけが変わり、自動上限の床無効時の算出・TaskRunner の値・メモリの姿勢（`resource_status`）は従来の合計値を読みます（`modules/subagent.md` 330-342行）。macOS のカーネルのメモリ圧迫ホールドは、v0.8.0 の項に書いたとおりです
- **リモートセッションの子**: 親がリモートのセッション環境にいるとき、子もその環境を継承し、必ず専用プロセスで動きます（共有ランタイムは使えません）。リモートの子の起動は、メモリの床 `spawn_min_memory_gb` を課さず、起動時の予約だけを負い、コストは `<bucket>@remote` に記録されます（`modules/subagent.md` 107-114行・470-478行）
- **学習済みの起動コストの期限**: 最新の読み取りが 7 日（`SETTLED_SAMPLE_MAX_AGE_SECS`）より古いと数えません。reaper は読み取りを 1 時間ごとに再読込します（`modules/subagent.md` 438行・535-541行）
- **メモリ保留の待機時計**: 待機は、保留が始まった時刻と、同じレーン（親セッション）が最後に root を起動した時刻の遅いほうから数えます。`agent.subagent_queue_max_wait_secs`（既定 1800 秒）は、同じレーンが進んでいない時間に対する上限として働きます。上限を超えると従来どおり終了します（`modules/subagent.md` 742-769行）
- **`agent.lane_weights`**: レーンごとの重みの上書きで、キーは root セッションキーまたは `system` です。未記載のレーンの重みは 1、各値は `[1, 64]` にクランプされます。重みは選ばれる割合と、メモリを待つ間の専用 Subagent の実行数の割合を決め、ハードな上限ではありません（`modules/config.md` 2993行）
- **適応的並行の「制限がかかっている」表示**: 実行上限が起動時の値を下回っている間、チャットのヘッダーに1つのチップが出て、上限とキューの件数を示します。`GET /api/spawn/adaptive` は `throttle` を返します。制限が解除されると、gateway のログに `adaptive concurrency restored: …` が1行出ます。`fixed` モードと適応的並行を無効にした場合は `{"cut": false}` です（`modules/adaptive-concurrency.md` 429行・462-480行）
- **再確認**: `agent.subagent_timeout_secs` がダッシュボードの config PUT の許可リストにない点（CLI か `config.json` の編集が必要）は、v0.11.1 の `resource-protection.md` 521-526行でも、v0.12.2 の同 637-641行でも同じです。CHANGELOG v0.9.0節 150-153行が記述する Subagent Settings の移動先 Settings → Agent Harness に、このキーの項目があるかは確認できていません（未確認）

出典: `modules/subagent.md`・`modules/config.md`・`modules/adaptive-concurrency.md`、`docs/architecture/resource-protection.md`（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）、CHANGELOG.md v0.10.0節 266-267行（`fe6f5be`）。

### v0.9.0での変更（Subagent）

本節の仕様書の記述は v0.9.0 タグで確認したもので、CHANGELOG の v0.9.0 節が説明しているのは停滞した子の項目だけです（それ以外は CHANGELOG 本文は説明していません）。

- **停滞した子が親へのユーザーメッセージを保留しなくなった**: 実行中の subagent が `agent.subagent_stall_idle_secs`（既定 `120` 秒）のあいだストリームの動きがないと、実行中カードに **stalled** と表示されます。バッジが何かを終了させることはありません。v0.9.0 では、stalled の子が親のユーザーメッセージを保留しなくなり、新しい送信はそのまま処理されます（`modules/subagent.md` 125行、CHANGELOG v0.9.0節 162-164行）。1件あたり3時間の既定のハードタイムアウトは引き続き適用されます
- **一括起動の件数の上限**: `spawn_run` の `tasks` と `agents` は、それぞれ最大 **128 件**（`SPAWN_BATCH_MEMBERS_MAX`）です。上限を超える呼び出しは、状態を作る前にスキーマで拒否されます（`modules/subagent.md` 3112行・3259行）。v0.7.2・v0.8.0 タグの `subagent.md` にこの記述は見つかっていません
- **`agent.subagent_spawn_stagger_secs` の既定**: v0.9.0 の `modules/config.md` 633行は、既定が `2.0` から `0.25` に変わったと記述し、`modules/subagent.md` 810行は `0.25` を既定と記述しています。v0.8.0 タグの `modules/config.md` にこの行は見つかっていません。空いた容量は、起動を一斉に行わず、この間隔ごとに埋まります
- **Subagent Settings の移動**: CHANGELOG v0.9.0節 150-153行は、Subagent Settings と Warm Pool が Settings → Agent Harness に移ったと記述しています（画面名の変更は [Subagents](#subagents) の `agent.subagent_timeout_secs` の項を参照）

出典: `modules/subagent.md`・`modules/config.md`、CHANGELOG.md v0.9.0節（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。

### v0.8.0での変更（Subagent・メモリ・委任）

CHANGELOG v0.8.0節 673-679行は、メモリが逼迫したときの subagent の扱いを次の趣旨で記述しています: 起動は「起動後に 2 GB が残る場合」に許可される（以前は 4.5 GB の空きを要求していた）、親のランタイムを共有するかどうかで価格が決まる、Mac ではカーネルがメモリ圧迫を報告している間も待つ（キューのチップが理由を示す）、負荷で切り下げられた並行上限はホストがアイドルになると戻る。以下の個別の数値と挙動は、v0.9.0 タグの仕様書で確認したもので、CHANGELOG 本文は説明していません。

**起動前の空きメモリの床（`agent.spawn_min_memory_gb`）**

- 既定は **`2.0`（GiB）** で、起動を許可した**後にも**空いていなければならないメモリ量です。`0` にすると床・予約・ホストメモリの読み取りがまとめて無効になります（`modules/subagent.md` 114行・246-248行）。`modules/config.md` 623行は旧既定を `4.0` と記述し、保存済みの `4.0` を一度だけ新しい既定へ書き換える扱い（`adopts`）の表に載せています。CHANGELOG は旧要求を 4.5 GB と記述しており、4.0 と 4.5 の違いを両ファイルは説明していません（未確認）
- 床を満たせない起動はキューで待ちます（`low_memory`）。待機は `agent.admit_wait_secs`（既定 `30` 秒、`[1, 3600]`）ごとに再確認され、`agent.subagent_queue_max_wait_secs`（既定 `1800` 秒、`[0, 86400]`、`0` は上限なし）を超えると「never started: waiting for memory」で終了します（`modules/config.md` 2664-2665行）
- 既定の設定で何も暖機・学習していないとき、起動に必要な空きメモリは、親のランタイムを共有する起動が **2.65 GiB**、最初の専用起動が **3.0 GiB**、最初の起動の暖機中に重なる専用起動が **4.0 GiB**、親のランタイムを共有する入れ子の起動が **2.0 GiB** です（`modules/subagent.md` 353-356行）
- **macOS のカーネルのメモリ圧迫ホールド**: 床が有効で、カーネルの `kern.memorystatus_vm_pressure_level` が WARN または CRITICAL を示し、このゲートウェイの専用ランタイムが実行中または暖機中のとき、ルートの起動は待ちます。キューのチップが理由を示します（`modules/subagent.md` 583-600行）。macOS のみの挙動です

**適応的並行の挙動（v0.7.2 からの変更）**

- 実効的な並行上限は、天井（`agent.max_subagents`。自動のときは `agent.subagent_auto_max`）から**始まり**、天井は書き換えません。上限を切り下げるのは**失敗が続く作業**だけで、半減し、問題のない期間ごとに1段ずつ戻ります。切り下げの信号は、プロバイダの 429、帰属できるタイムアウト、遅いまたは失敗する MCP サーバ、fd・プロセスの枯渇です（`modules/adaptive-concurrency.md` 3-13行・17-31行）
- v0.7.2 の仕様書にあった、ゲートウェイのループ遅延やメモリによる実行上限の切り下げと、メモリが臨界のときのディスパッチの一時停止は、v0.9.0 の仕様書では実行上限に使われません。メモリは起動ごとの床が受け持ちます。メモリが臨界のときの一時停止と再開（pause／probe）が残っているのは、MCP gateway の spawn gate の系列だけで、実行上限と実行中の作業には影響しません（同 17-31行・136-138行）
- 切り下げられた上限は、需要も作業の信号もない状態が 60 秒続くと1段ずつ戻ります（`DEFAULT_IDLE_RECOVERY_SECS`。同 134行）
- `agent.adaptive_initial` は保存・読み込みされますが、実行上限は天井から始まるため効果がありません（同 156-160行、`modules/config.md` 2678行）。`agent.adaptive_concurrency`（既定 `true`）・`agent.adaptive_concurrency_mode`（既定 `"aimd"`。`"fixed"` で天井に固定）・`agent.adaptive_floor`（既定 `1`）・`agent.adaptive_slow_start`（既定 `true`）は変わっていません（`modules/config.md` 2675-2679行）
- 公式 Subagents ページ（Page updated 2026-09-30）は、v0.7.2 時点から差分がなく、自動サイジングの上限を「available host memory and CPU」から決めると記述しています。`modules/subagent.md` 144-163行はホストメモリから算出しないと記述しており、[Subagents](#subagents) の表に両方を示しています

**委任の方針（Delegation policy／Delegation gate）**

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | 1タスクの委任 |
> |---|---|
> | 公式 Subagents ページ（Page updated 2026-09-30。v0.7.2 時点から差分なし） | `spawn_run` は、別のエージェント・モデル・Crew の指定か、`parent_parallel`／`bulk_data`／`fresh_context`／`specialist`／`user_requested` のいずれかの理由がない1タスクの委任を拒否する |
> | `modules/subagent.md` 3134-3146行（v0.9.0、`99e6253`） | 委任方針は prompt の指針だけで、1タスクの呼び出しを拒否する実行時のゲートはない。1タスクの呼び出しごとに、許可のみの SEL 記録 `operation="spawn.solo"` を書く。`solo_reason`／`solo_details` は検証を通過するが無視される。新しい spawn は run 記録の `delegation` を設定しない（既存の記録にあるものは保持） |
> | CHANGELOG v0.8.0節 588-590行 | 1タスクの委任に理由を要求する拒否はなくなった |

出典: CHANGELOG.md v0.8.0節、`modules/subagent.md`・`modules/adaptive-concurrency.md`・`modules/config.md`（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）、<https://kiro.dev/docs/crew/features/subagents/>（Page updated 2026-09-30）。

### v0.7.0での変更（Subagent・永続タスクキュー・適応的並行）

**永続タスクキュー（durable task queue）**

- 受け付けた Subagent の作業は、ID を返す**前に** `$KIROCREW_HOME/tasks/tasks.db` へ書き込まれます。キューにある作業は Gateway の再起動を生き残り、起動後に容量が空いた時点でスケジューリングに戻ります。復旧したエントリは保守的に照合され、副作用が不確かな作業が黙って繰り返されることはありません（公式 Subagents ページ「Durable queue」／`taskq.md` 5-12行）
- CHANGELOG は、Subagent・Task Runner のステップ・Workflow の呼び出しのすべてが永続キューの行になり、状況は **Tasks**、容量は **System** ページの **Services** タブで確認できると記述します（CHANGELOG 309-313行）
- 設定キー: `agent.task_queue_enabled`（**既定 `true`**。`false` で1リリースの間だけ従来のメモリ上のキューを使い、`tasks.db` は残したまま読まれない）、`agent.task_dispatch_window`（**既定 `64`**、`[1, 4096]`。メモリ上に保持するキュー済みエントリの上限、変更は再起動後に反映）（`config.md` 1854-1855行・`taskq.md` 1535-1536行）
- キューが有効なまま `tasks.db` を開けない場合、spawn はメモリ上のキューにフォールバックせず、`task_store_unavailable` として**すべて拒否**されます（`taskq.md` 593-599行）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | メモリが逼迫したときの spawn |
> |---|---|
> | 公式 Subagents ページ（Page updated 2026-09-30。v0.7.2 時点から差分なし） | 「Under memory pressure, a spawn is refused as back-pressure」（back-pressure として**拒否**される。再試行すべき一時的なエラーではなく、軽い手段を選ぶ合図） |
> | `modules/taskq.md` 9-12行・`modules/subagent.md` 252-259行（v0.9.0、`99e6253`） | 床（`agent.spawn_min_memory_gb`）を満たせない起動は、永続行の有無によらずキューで待ち（`low_memory`）、容量の判定では失敗しない。永続行がない起動（Incognito・Temporary、`agent.task_queue_enabled=false`）はメモリ上のウィンドウで待つ。待機の上限は `agent.subagent_queue_max_wait_secs`（既定 `1800` 秒）。拒否のまま残るのは、ガバナンス・cwd・メモリ識別の検査と、永続行を書けない場合（`task_store_unavailable`） |

v0.7.2 の仕様書（`taskq.md` 9-10行・`subagent.md` 308-311行、`c67c506`）は、永続行がある場合は延期し、永続行がない場合は従来どおり拒否すると記述していました。v0.9.0 の記述との関係は、[v0.8.0での変更（Subagent・メモリ・委任）](#v080での変更subagentメモリ委任)を参照してください。

**適応的並行（adaptive concurrency）**

- `agent.max_subagents`（または自動サイジングされた値）を**上限（天井）として書き換えずに**、その下で実効的な並行上限（effective cap）を動かします。**小さくなった上限に合わせて実行中の作業を止めることはありません**（`adaptive-concurrency.md` 3-11行）。v0.7.2 の仕様書は、実効上限が `min(上限, 4)` から始まり、ホストの逼迫が裏付けられると半減し、深刻な逼迫ではディスパッチを一時停止して1件の試行で再開すると記述していました。**v0.9.0 の挙動は[v0.8.0での変更](#v080での変更subagentメモリ委任)の記述に置き換わっています**
- 設定キー（すべて再起動なしで反映）: `agent.adaptive_concurrency`（**既定 `true`**。`false` でユーザー設定の上限のみ）、`agent.adaptive_concurrency_mode`（**既定 `"aimd"`**。`"fixed"` で上限を固定）、`agent.adaptive_floor`（既定 `1`）、`agent.adaptive_initial`（v0.7.2 の仕様書では既定 `4`、起動時の実効上限。**v0.9.0 の `modules/config.md` 2678行は、このキーを効果のない（inert）キーと記述しています**）（v0.7.2 の `adaptive-concurrency.md` 211-218行・`config.md` 1864-1865行、`c67c506`）
- **`resource_status`**: 実際に適用中の並行上限（設定上の最大値との対比）、利用可能メモリ、CPU 負荷、現在の posture を報告します。**助言（advisory）であり、何も予約しません**。posture が `tight` または `critical` のときは並列数を減らすか重い処理を後回しにするよう公式は案内しています（公式 Subagents ページ「Limits and host capacity」／CHANGELOG 438-441行）

**委任のゲート（Delegation gate）**

- 公式 Subagents ページ（Page updated 2026-09-30）は、`spawn_run` が理由を示さない**単一タスクの委任を拒否**すると記述しています。別のエージェント・モデル・Crew を指定するか、次のいずれかの理由が必要です: `parent_parallel`（親が別の作業を並行して進める）／`bulk_data`（大きな入力の分離した要約）／`fresh_context`（現在の推論を引き継がない独立レビュー・再現）／`specialist`（親にない能力）／`user_requested`（ユーザーが明示的に依頼）
- モデル値 `auto` は「別モデル」の根拠になりません。理由は run の記録に**モデルの主張として**残り、認可の証明としては扱われません（公式 Subagents ページ「Delegation gate」／CHANGELOG v0.7.0節 438-441行）
- v0.8.0 以降のリポジトリ側の記述は、[v0.8.0での変更（Subagent・メモリ・委任）](#v080での変更subagentメモリ委任)の「委任の方針」を参照してください

**run 操作のスコープ**

- エージェントが使う run 操作（list・inspect・steer・continue・retry・release・delete）は、**その Subagent を開始したセッション自身の run に限られます**。すべての run を操作できる所有者の画面はダッシュボードの **Activity** パネルです。セッション ID を持たない内部の呼び出し元は、親のない CLI run だけを扱えます。セッションが ID の欠落を報告した場合は `kirocrew doctor` を実行します（公式 Subagents ページ「Stopping and retrying」（Page updated 2026-09-30）、`modules/subagent.md` 1860行・1875-1876行、`99e6253`。v0.7.2 では 672行）

出典: <https://kiro.dev/docs/crew/features/subagents/>（Page updated 2026-09-30）、CHANGELOG.md v0.7.0節（`c67c506`）、`docs/system-specs/modules/{taskq,adaptive-concurrency,config,subagent}.md`（`c67c506`）。

### v0.3.0での変更（Subagent・メモリガバナー）

- **Subagentが主エージェントと同様に承認を求める**。subagentの承認要求が trust／auto-approve／プロンプトのいずれかを通るようになり、従来のように要求がドロップされて子プロセスが固まることがなくなりました（CHANGELOG 193行）
- **メモリが致命的に少ないときの挙動が定義された**（メモリガバナー）。スケジュールジョブは延期され、新規subagentは拒否されます。ヘッダに現在の姿勢（posture）が表示されるため、重い作業が失敗する前に把握できます（CHANGELOG 181行）
- **メモリ上限が全同時エージェントの合計に適用される**。上限が同時実行中の全エージェントにまとめて適用されるようになり、小さなspawnを多数行ってホストのメモリを食い潰すことができなくなりました（CHANGELOG 218行）

出典: CHANGELOG.md v0.3.0節（`21584ea`）。

## v0.14.1〜v0.14.3 での変更

v0.14.1〜v0.14.3 の CHANGELOG（3版とも `### Notable fixes` だけで、`Before you upgrade` 節はありません）と、v0.14.3 の仕様書で確認できた変更です。S15（Subagent の自動サイジングの上限）・S17（Cron の最小間隔）・S26・S27 の値は変わっていません（`config.md` はタグ間で同一）。

- **Task Runner: 承認が得られない無人の run はステップを失敗にします（v0.14.1）**: 無人の `kirocrew run` は、ツール呼び出しが得られない承認を必要としたステップを通さず、exit 1 で終わります（CHANGELOG 0.14.1節 57行）。`taskrunner.md` 1419行は、承認を得られずに拒否された呼び出しのあるステップを、宣言されたステータスファイルの失敗と同じく失敗にし、再試行も再計画もしないと記述しています。エラーは拒否された呼び出しの数と `hooks.auto_approve_tools` での対処を示します。CLI の一覧は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)
- **Cron: スクリプトのジョブが開いたセッションを閉じられます（v0.14.2）**: スクリプトを動かす cron ジョブは、自分が開いたセッションを管理して閉じられます（CHANGELOG 0.14.2節 45行）。`learn-cron-dashboard.md` 1598行は `ScriptContext` に `ctx.close_session()` を挙げ、1612行は、タブの ✕ と同じく実行中のターンを取り消し、トランスクリプトを `closed` で保存してセッションを終わらせると記述しています。同 1611行は、スクリプトが `cron-`・`workflow-` で始まるセッション名を付けると拒否されると記述しています（この名前の扱いは CHANGELOG に説明が無く、仕様書の差分にだけあります）
- **Subagents: 作業フォルダが残っている run を続けられます（v0.14.2）**: フォルダがまだディスクにあるサブエージェントの run を続けられます（CHANGELOG 0.14.2節 33行）。`subagent.md` 126-136行は、run の途中で Gateway が止まった、または run がファイルを残したために、cwd を指定しない run の作業ディレクトリが残っている場合、続き（continuation）の起動がそのディレクトリを許可すると記述しています。ディレクトリは渡されたパスではなく会話のキーから導き、リンク・`..` で外へ出るパス・内側のディレクトリ・別の会話のディレクトリ・続きでない起動は従来どおり拒否されます

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/taskrunner.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/learn-cron-dashboard.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/subagent.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

## v0.14.0 での変更

v0.13.0・v0.13.1・v0.14.0 の CHANGELOG（`Before you upgrade` 節はありません）と、v0.14.0 の仕様書・公式ページで確認できた変更です。

- **`cron add --every` の下限**: `cli.md` 384行は、`add --every N` が60秒未満のとき、ストアの最小の60秒で保存され、stderr に `Warning:` を出すと記述します（`update` は拒否）。`POST /api/crons` は同じ警告を `warnings` に返します。これは v0.13.0 で加わった記述で、v0.12.2 の `cli.md` にはありません（CHANGELOG に説明はなく、仕様書の差分にだけあります）。公式 cron ページ（90行）は `--every 300` の例だけで、下限の記述はありません。下の未確認事項の「適用されるかは記述がありません」は、仕様書については解消しました
- **Task Runner の run のエージェント**: `agent` を指定しない run は、起動したチャットのエージェントでステップ・レビュー・分解を動かします（`taskrunner.md` 33-53行。`workflow_memory.inherited_step_agent`）。`Project.agent` には明示指定だけが保存されます。CHANGELOG に対応する説明は見つかっていません
- **サブエージェントの深さ**: `subagent.md` 1419-1427行は、`SubagentInfo.depth` が root セッションの子で1、sub-agent の子で親の深さ＋1であり、`_MAX_SPAWN_DEPTH`（4）を超える子は SEL の `rejected_depth_cap` で拒否されると記述します。一方 `subagent.md` 282行の `_SYSTEM_PREFIX`（再帰を防ぐ注入文）との関係は、どちらの文書も説明していません。サブエージェントからさらに起動できるかは、未確認のままです
- **Cron の追加（CHANGELOG 0.14.0節 74-78行・0.13.0節 341-350行）**: `kirocrew cron history`・`cron add --at` のタイムゾーン・`--on-tab-close`、Schedule ページの **Waiting** と **Cancel this run**、Watches（0.13.0 節 347行）など。個々の項目は公式 cron ページで確認していません（未確認）
- **Preview（Feature Previews）**: v0.14.0 節 159-163行に載る Preview は、Preview のままです

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/taskrunner.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/subagent.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## 未確認事項

- v0.9.0 のリポジトリで Autopilot（plan／approve／stage loop）がどう扱われるか（v0.9.0 の仕様書は「retired chat Autopilot」と呼ぶだけで、CHANGELOG の v0.8.0・v0.9.0 節に告知が見つかっていない。v0.12.2 までの仕様書にも `modules/autopilot.md` はなく、CHANGELOG v0.10.0〜v0.12.2 節にも告知は見つかっていない。公式 docs はセッション単位のツール自動承認トグルとして記述している。[起動モード5分類](#起動モード5分類)の注記を参照）
- `orchestrator.max_plan_duration_seconds` が v0.9.0 で有効かどうか（公式 Configuration ページ（Page updated 2026-10-20）は設定表に記載しているが、v0.9.0 の仕様書に記述が見つかっていない。[v0.6.0での変更](#v060での変更無人-auto-run-plan-の時間上限)の注記を参照）と、`orchestrator.stage_timeout_seconds`（記述する出典は削除された `autopilot.md` のみ）
- `spawn_min_memory_gb` の旧既定の食い違い（`modules/config.md` 623行は `4.0`、CHANGELOG v0.8.0節 673-675行は 4.5 GB の空きを要求していたと記述。両ファイルは違いを説明していない。v0.12.2 でも `modules/config.md` 728行が `4.0` から `2.0` への変更を、CHANGELOG v0.8.0節 1416行（v0.12.2 のファイルの行番号）が 4.5 GB を記述し、違いの説明は見つかっていない）
- サブエージェントからさらにサブエージェントを起動できるか（上記 [Subagents](#subagents) の「下限3」の項を参照。`modules/subagent.md` の `_SYSTEM_PREFIX` の記述とネストした起動を前提にした記述の関係を精査できていない。v0.12.2 でも `modules/subagent.md` 226行の `_SYSTEM_PREFIX` と、`modules/config.md` 3366行（`agent.child_reserve`）の記述が併存し、CHANGELOG v0.12.1節 95-97行がネストした sub-agent の run に触れるが、関係の説明は見つかっていない）
- 公式 Task Runner ページの並列バッチ（`_MAX_PARALLEL_TASKS`）と `taskrunner.max_parallel_steps` の関係、および `_MAX_CONCURRENT_TASKS` と同時実行 run 数の関係（[v0.8.0での変更（並列ステップ数）](#v080での変更並列ステップ数)参照）
- Cron のタイムゾーン既定（設定のタイムゾーンもないときの公式 cron ページ（UTC）と、リポジトリの `learn-cron-dashboard.md`・CHANGELOG（コンピュータのゾーン）の食い違いは継続。[タイムゾーンの既定](#タイムゾーンの既定)参照）
- メモリ逼迫時の spawn が拒否か延期か（公式 Subagents ページとリポジトリの仕様書の食い違いは継続。[v0.7.0での変更（Subagent）](#v070での変更subagent永続タスクキュー適応的並行)の表を参照）
- 1タスクの委任の拒否（Delegation gate）が実行時にあるか（公式 Subagents ページとリポジトリ・CHANGELOG の食い違い。[v0.8.0での変更（Subagent・メモリ・委任）](#v080での変更subagentメモリ委任)の表を参照）
- 自動サイジングの根拠（公式 Subagents ページは「ホストのメモリと CPU から決める」、`modules/subagent.md` 144-163行は「ホストメモリから算出しない」）
- `--every` の下限 60 秒が `kirocrew cron add` にも適用されるか（上記「Cron自体の最小間隔」の注記を参照。v0.12.2 の `modules/cli.md` 358行は `--every 0` の拒否だけを記述し、`learn-cron-dashboard.md` 565行は Cron Service の `every` を min 60s と記述する）

> **解消済み**:
>
> - 「Mate（v0.12.0 以降は Bot）の Heartbeat check-in と `HEARTBEAT.md` の Heartbeat が同じ仕組みか」: `modules/crew-mode.md` 3067-3085行が、Goals の記録の第4の cadence（`goal-heartbeat:<slug>` のゲートウェイスケジュール）として記述しており、`HEARTBEAT.md` を読む記述は見つかっていません。`modules/heartbeat.md` は Bot（Mate）を記述しません（上記「Heartbeat」節の注記参照）
> - `--hide-in-chat` の挙動: 仕様書 `learn-cron-dashboard.md` 826-828行（`fe6f5be`。v0.9.0 の 635-637行にも同じ節があった）に説明があり、v0.9.0 までの本文の「見つからない」は誤りでした（上記「[v0.11.1での変更（Cron・スケジュールジョブ）](#v0111での変更cronスケジュールジョブ)」参照）
> - 「Cron自体（`--every`）の最小間隔」: `21584ea`の`learn-cron-dashboard.md` 59行で**60秒**と確認できたため未確認事項から除きました（上記「Scheduled: Cron」節参照）。v0.7.2（`c67c506`）・v0.9.0（`99e6253`、379行）でも同じ記述です
> - `agent.max_subagents`（`0`）・`agent.subagent_auto_max`（`32`）の既定値の食い違い（S15）: v0.9.0 の `modules/config.md` と `modules/subagent.md` が一致しました（v0.8.0 タグで既に一致）
> - `agent.spawn_min_memory_gb` の既定値: `2.0`（GiB）です（`modules/subagent.md` 114行、`modules/config.md` 623行、`99e6253`）
> - Cron の `persistent_session` の既定値: リポジトリ（`modules/cli.md` 226行）と公式 cron ページ（Page updated 2026-10-20）がいずれも Persistent を既定と記述しています（[Persistent／Fresh セッションの既定](#persistentfresh-セッションの既定)参照）
> - Task Runner・Workflow のキュー行の扱い: `modules/taskq.md` 31-40行は、TaskRunner のステップと workflow agent 呼び出しの行は共有の `RunnerAdmission` が書き、再起動後は reconciler が付ける `awaiting_adapter` を、TaskRunner／WorkflowService の採用処理（`adopt_orphaned_rows`。同 1355-1363行）が再開すると記述しています。`awaiting_adapter` は復旧の引き継ぎ用の印で、本来のディスパッチ経路ではないと記述されています（v0.7.2 の「not yet dispatched」の文言は v0.9.0 の `taskq.md` に見つかっていません）

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/features/cron/>、<https://kiro.dev/docs/crew/features/task-runner/>、<https://kiro.dev/docs/crew/features/subagents/>
- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/subagent.md>
- リポジトリ（永続タスクキュー・適応的並行）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/taskq.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/adaptive-concurrency.md>
- Workflows（永続化されたワークフロー呼び出し）: [17_workflows.md](17_workflows.md)
- Chat（Autopilot）: [03_chat.md](03_chat.md)
- 値の一覧: [04_reference/05_limits.md](../04_reference/05_limits.md)
