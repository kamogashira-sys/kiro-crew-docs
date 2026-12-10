# SSoT の版ごとの状態

- **位置づけ**: 版ごとに変わる SSoT の状態（基準点、`[要検証]` の項目、未確定（両併記）の項目、解消済みの記録、監視項目の現在値）の正本。状態区分の定義と各項目の測定方法は `.github/UPDATE_GUIDE.md` の §7.1・§14、監視の観点は同 §12
- **更新**: 版更新 PR の `implement` ⑤（`.github/UPDATE_GUIDE.md` §7.3）で、対象版の一次情報の実測に合わせて更新する
- **測定値の正本**: S1〜S29 の値は検証器の定数（`.github/UPDATE_GUIDE.md` §7.3 の許可定数）と、直近の版更新 PR 本文の③「SSoT 変更点」。本ファイルは状態だけを持ち、値の一覧を重複して持たない（監視項目の現在値を除く）

## 基準点

| 区分 | 版 | タグ commit |
|---|---|---|
| 現在の固定参照時点 | v0.14.3 | `1001019` |
| 前回の固定参照時点 | v0.14.0 | `648afb5` |

固定参照時点の正本はルート `README.md` の「更新範囲と参照時点」。経由版は v0.14.1（`1a3278d`）・v0.14.2（`1fc2f30`）（`PIN.json` の `via`）。v0.14.0 対応時点の経由版は v0.13.0（`b8a44bd`）・v0.13.1（`e9178c0`）。

## `[要検証]`

v0.14.3 対応時点。**`[要検証]` の項目はありません。** S12（builtin App 数と `defaultEnabled`）は、依頼者の承認（`SRC_ANALYSIS: APPROVED`。範囲は S12 だけ）のうえで v0.14.3 タグの `src/` を別に clone して実測し、確定しました（16件・`defaultEnabled: true` は0件で、v0.14.0 の一覧と全件一致。台帳 `builtin-apps.md`）。

`src/` を出典とする値は、`fetch-snapshot.sh` が `src/` を取得しないため、承認（G1）を得て別に測るまで `[要検証]` に戻る（`.github/UPDATE_GUIDE.md` §7.1）。今回の解析範囲は S12 の `app.json`（`displayName`・`defaultEnabled`）だけで、`src/` を出典とする他の値（Memory V2 の実装、`kind_routing` の実際の挙動、`kirocrew-core` のツール完全一覧、`builtins/` から8件が無くなった経緯など）は、各ページの未確認事項に置いている。

## 未確定（両併記）

v0.14.3 対応時点。出典間で食い違い、裁定しない。値は本ファイルに書かない（各ページと `04_reference/05_limits.md` を参照）。

### 継続（前回までの項目）

| ID・項目 | 食い違いの内容 |
|---|---|
| S3a 版の日付 | CHANGELOG 日付と Release 公開日（2系統）。CHANGELOG に版節がある25版中22版で食い違い、v0.11.1・v0.12.0・v0.14.1 のみ一致（v0.14.0 対応時点は22版中20版）。v0.11.2 は v0.12.0 以降のタグの `CHANGELOG.md` に版節がなく、v0.11.2 タグ自身の `CHANGELOG.md` にだけ版節がある。理由は一次情報に記述がなく未確認 |
| S11 拒否コマンドルール件数 | v0.14.3 の `security.md` 7535-7546行（v0.14.0 の 7498-7509行と同じ内容）は件数を文書に書かず `GET /api/security/posture` で導出すると記述。CHANGELOG 0.14.0節は組み込みルール3件の追加を記述（総数ではない）。公式 security・hooks ページにも件数の記載がなく、確認できない。件数を現行値として書かない |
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
| Side Chat の読み取り専用ツールの対象バックエンド | 公式 Chat ページは Kiro CLI バックエンド、`side.md`・CHANGELOG は複数バックエンド（v0.12.2 の `side.md` は6バックエンドを列挙） |
| 音声の既定プロバイダ（piper） | 公式 voice・configuration ページは Piper を既定と記述。`voice-streaming.md` は組み込みエンジンが既定で `piper` は削除済みと記述（CHANGELOG に説明なし） |
| 呼称 Mate／Bot | v0.12.0 で UI・プロンプトの呼称が Mate から Bot に変わった（CHANGELOG v0.12.0節）。公式ページは bots・crewmate・Mates が混在。識別子・設定キー・API パス・ファイルパス（`~/.kiro/mates/` など）は mate／crewmate のまま |
| `decisions.history_budget_chars` の既定 | 公式 configuration ページは `0`、`config.md` の既定値変更表は 0 から 2000（データクラスの定義行は `docs/` 内に無い） |
| Usage タブの Estimated Tokens カード | 公式 `system/` ページは記述、CHANGELOG v0.11.0節は表示しなくなったと記述 |
| Node.js の下限 | 公式 `installation/` は 22+、`install.md`・`cli.md` は 22.12.0（KAS 同梱経路では Node 不要に変わった記述が `cli.md` にある） |
| lesson のスコープ・トピック重複・Lessons の注入ブロック | 公式 memory ページと `memory-skills-hooks.md` で記述が異なる（スコープ、トピック重複の基準、Lessons を1ブロックとするか2ブロックとするか）。公式 CLI リファレンスの `--scope workspace` の側は解消済み（下の表） |
| `skills.lazy_load` の既定・`skill://` マッピングの扱い | `config.md`・`memory-skills-hooks.md` の複数箇所で記述が異なる |
| 公式 hooks ページ | 公式 hooks ページ（Page updated 2026-11-18）は、自動発火の5イベントとテスト専用の6イベント（Crew 0.8 でどのイベントも自動では発火しない）を記述し、`SessionLaneChanged` を記述しない。`memory-skills-hooks.md` 8071-8082行は `SessionLaneChanged` を発火するイベントとして記述し、`ALLOWED_HOOK_EVENTS` を12件とする |
| Knowledge の設定キー | `knowledge.pool_idle_ttl_secs` は公式ページ・CHANGELOG に記載がなく仕様書だけ（`knowledge.md` 666行）。`knowledge.embed_rate_limit` は公式だけ（`max_ingest_file_mb` は v0.14.0 で仕様書にも記述があり解消） |

### 新規（v0.12.2 対応で追加）

| ID・項目 | 食い違いの内容 |
|---|---|
| ハーネス数 | 公式 `features/agent-backends/` の表は9行（MiMo Code を含む）。`harness-parity.md` 35行は12（GitHub Copilot CLI・Strands・Google Antigravity を含む）。`agent-host-contract.md` の記述も出典内で異なる |
| Cron のタイムゾーン既定 | 公式 `features/cron/` は、設定のタイムゾーンがなければ UTC。`learn-cron-dashboard.md`・CHANGELOG v0.12.0節は、ジョブ・設定にゾーンがなければコンピュータ（ホスト）のゾーン（検出できなければ UTC） |
| `file-delivery` | v0.11.1 の `docs/`（`cli.md`・`security.md`・`messaging.md`・`feature-map/README.md`）にあった `kirocrew file-delivery approve` の記述が、v0.12.2 の `docs/` に無い。公式 `security/` ページと CHANGELOG の過去の版の節には残る。コマンドの存否は一次情報から判断できない |
| `docs/decisions/` の変更 | `docs/decisions/README.md` は記録済みのエントリを編集しないと規定するが、v0.11.1 の決定記録29件のうち1件が v0.12.2 で内容が変わっている（`README.md` の索引も変わっている）。理由は未確認 |
| Remote Crew の既定（`instances.enabled`） | 公式 `features/multi-instance/` は既定オフ（Opt-in）。CHANGELOG 0.14.0節 56-58行・`config.md` 970行は既定オン |
| Bot のセッションを自分の Sessions 一覧に出すか | 公式 `bots/how-bots-work/`・`bots/manage-bots/` は既定オフ。CHANGELOG 0.14.0節 100行・`crew-mode.md` 2960-2975行は既定オン |
| Linux の Computer Use | 公式 `features/computer-use/` は Linux 非対応。CHANGELOG 0.14.0節 84行・`computer-use.md` の表は Linux X11 に対応。同ファイル 8-10行は typed refusal |
| Slack code channel の承認モードのコマンド | 公式 `interfaces/slack/`・`slack-gateway.md` は `/kirocrew approval`。CHANGELOG 0.13.0節 360行は `/kirocrew trust` |
| 秘匿化トグルの既定と範囲 | 公式 `security/` は既定オン・Files ビューと Library・Artifacts のプレビュー。`security.md` 3906行は既定オフ・owner だけが見る範囲 |
| 時限の承認と再起動 | `security.md` 7109-7115行は再起動をまたいで保持。`security-deep-dive.md` 672-675行・公式 `security/` 66行は再起動で消える |

| Privacy の開示と初回送信（S23） | CHANGELOG 0.13.0節 405-406行は Privacy 章の後だけ送信。`metrics.md` 2755-2765行は確認待ちなし |
| 埋め込みの `memory.embedding_provider` の値 | `architecture/overview.md` 414-415行は `llama_cpp` のみ。`install.md` 94-98行・`memory-skills-hooks.md` 1099行は `llama_cpp` と `ollama_http` |
| LTS ビルドの呼称（enterprise ビルドとの対応） | v0.12.2 の `computer-use.md` は enterprise ビルド、v0.14.0 は LTS ビルド。同じものを指すかは一次情報に記述がなく未確認 |
| Slack の再起動が必要なチャネル設定 | 公式 `configuration/` は Slack のスラッシュコマンドに「Changes need a restart」。`messaging.md` 1286-1295行は例外が2つで `slack.command` は live |
| 公式 CLI リファレンスと `cli.md` | `memory forget --file`・`memory import-text`・`usage`・`resume` などを公式 cli-reference（Page updated 2026-11-18）が載せない |

### 新規（v0.14.3 対応で追加）

| ID・項目 | 食い違いの内容 |
|---|---|
| Shared Crew の呼称（§2.1 ③） | 公式 `shared-crews/` の「Shared Kiro Crew」、リポジトリの「Shared Crew」（決定記録 2026-11-22）、内部の型 `TEAM`・`relay_team` |
| Shared Crew の帰属表示の表示条件 | 公式 `shared-crews/` 120-128行は Preview の条件を書かない。`shared-crew.md` 443-463行は Shared Crew preview がオンのときだけ |
| Shared Crew の承認・質問カード | 公式 `configuration/` 206行は所有者に残る。`shared-crew.md` 664-666行は参加者のソケットが所有者向けの通知をすべて受け取る |
| Shared Crew に入れる人を決める仕組み | 公式 `shared-crews/` は AWS Console の Users タブ。`shared-crew.md` 12-23行は Tailscale が唯一の権限者（同 433・795-797行は relay の経路も記述） |
| `KIROCREW_TELEMETRY` と送出 | `metrics.md` 234-238行はローカル収集だけ。同 2952-2958行と `telemetry-otlp-export.md` 19行は自分のコレクターへの送出の明示的な有効化の1つ |
| `browser.credentials.domains` の範囲 | 公式 `features/browser/` 101行はサインインを使えるドメイン。`browser.md` 465-466・637-638行は一括の cookie だけを絞り、1つのオリジンへのサインインは絞らない |
| `dashboard.shared_crew.crew_concurrency` の `0` の意味（§2.1 ②） | `shared-crew.md` 1661行（v0.14.2 で変更）と CHANGELOG 0.14.2節 39行は Crew 全体の上限なし（`NO_CREW_LIMIT`、1024）。`config.md` 1830-1831行（v0.14.0 から同一）は `0`（auto）を自動の Crew の幅に対して解決する |
| Gateway の BLAS 1 スレッド化の範囲 | CHANGELOG 0.14.1節 57行は Linux のコア数の多いマシン。`cli.md` 2007-2031行はプラットフォームを限定しない |

## 解消済み

| ID・項目 | 解消を確認した版更新 | 内容 |
|---|---|---|
| S25 クランプ範囲 | v0.6.0 対応 | 食い違いが解消済みと判明したため、両併記をやめた |
| S15 Subagent 自動サイジング上限・並行数の既定 | v0.9.0 対応（v0.12.2 でも維持） | `config.md` が `max_subagents` 0・`subagent_auto_max` 32 で `subagent.md` と一致 |
| S22 サンドボックスの値域 | v0.9.0 対応（v0.12.2 でも維持） | `auto`／`strict`／`off` で公式・`config.md`・`deep-dive` が一致 |
| `memory.inject_activity` の食い違い | v0.9.0 対応（v0.12.2 でも維持） | 仕様書が公式 memory ページと一致 |
| ブラウザの経路（公式とリポジトリ） | v0.9.0 対応（v0.12.2 でも維持） | `browser.md` と公式 `features/browser/` が一致。v0.12.0 で駆動方式が変わった（Browser Harness） |
| S12 builtin App 数の未実測 | v0.11.1 対応 | v0.11.1 の `src/` 実測で確定。v0.12.2 は未実測、v0.14.0 の実測で16件に確定（上の行） |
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
| 管理対象 MCP サーバ数 | v0.14.0 対応 | `mcp.md` 324行（eleven servers）・`agent-mcp-and-skill-reach.md`・`enterprise-mcp-governance.md` が11で一致（v0.12.2 までは10と11で食い違い） |
| Crew Mode（Ultra Mode）の扱い | v0.14.0 対応 | 公式 `chat/sessions/` 58-69行が Conductor mode（Ultra Mode の改称・0.13.0 で GA）を記述し、Crew Mode の旧説明は無くなった。`crew-mode.md` も旧 Crew Mode を retired と記述 |
| S12 builtin App 数 | v0.14.0 対応 | `src/` 実測で16件・`defaultEnabled: true` は0件に確定（`SRC_ANALYSIS: APPROVED`） |
| `knowledge.max_ingest_file_mb` の仕様書の記述 | v0.14.0 対応 | `knowledge.md` 354行・`learn-cron-dashboard.md` 6926-6927行に記述がある |
| 「自分自身に応答する会話は1時間に90ターン」の設定 | v0.14.0 対応 | `messaging.md` 822-836行に記述がある（v0.12.2 の `messaging.md` にも同じ節があり、前回までの「見つからない」は誤り） |
| enterprise ビルドが公開されているか | v0.14.0 対応 | 公式 `lts/` が LTS エディションを説明している |
| Settings > Memory の画面の場所 | v0.14.3 対応 | 公式 `features/memory/`（Page updated 2026-12-07）282・314行が、0.14.0 以降を Settings → Memory、それより前を Settings → Overview の Memory カードと書き分けた（CHANGELOG・仕様書と一致） |
| `telemetry.enabled` は「ローカルのみ」か（公式・README と仕様書・ガイド） | v0.14.0 対応（v0.14.3 で本サイトの残りの記述を訂正） | 公式 `configuration/` 192行・README 362-372行が公開ビルドの Kiro telemetry への送出を記述。「ローカルのみ」の記述は無い |
| MCP の画面の導線（公式側） | v0.14.0 対応（v0.14.3 で確認・本文を訂正） | 公式 `capabilities/mcp-tools/` 15行が 0.13.0 以降の Customize → MCP Servers を記述。仕様書 `mcp.md` 1284行の呼び名との差は継続 |
| LTS のリポジトリ側の記述 | v0.14.0 対応（v0.14.3 で本文を訂正） | `install.md` 179・717行、README 372行、`harness-parity.md` 81・83行、`docs/build/release.md` 1728行に LTS の記述がある |
| kiro.dev の 0.13.0 の日付 | v0.14.3 対応 | `changelog/crew/0-13/` の本文で 2026-11-19 と確認（2026-12-10 取得） |
| 公式 `changelog/crew/` と `llms.txt` の位置づけ（人の判断事項） | 2026-12-10（依頼者の決定。版更新とは別の PR） | `changelog/crew/` は参考として、版ごとの日付を CHANGELOG・Release と並べた第3の系統で併記するだけにする。`llms.txt` は出典にしない（公式ページの URL と件数の正本は sitemap）。手順書 §3.2 |
| `docs/decisions/` を出典にするか（人の判断事項） | 2026-12-10（依頼者の決定。版更新とは別の PR） | 条件付きで出典にする。用途は呼称・理由・意図に限り、挙動・既定値の根拠にしない。引用前に `Supersedes:` で置き換えられていないかを確かめる。手順書 §3.5 |

解消済みの食い違いを併記し続けない（`.github/UPDATE_GUIDE.md` §18）。

## 別項目と判明したもの

| ID | 内容 |
|---|---|
| S23 テレメトリ | 「①匿名利用テレメトリ（既定オン・5フィールド）」と「②`telemetry.enabled` のメトリクス／OTLP エクスポート（v0.12.2 まで既定 OFF。v0.13.0 以降は `telemetry.enabled` が既定 ON でローカル記録）」は別系統であり、同一項目として値を比較しない |

## 監視項目の現在値

v0.14.3 対応時点。監視の頻度とリスクは `.github/UPDATE_GUIDE.md` §12。

| 項目 | 現在値 |
|---|---|
| S11 拒否ルール件数 | 確認できない（上の表。v0.14.0 は組み込みルール3件の追加が CHANGELOG にあるが総数ではない。v0.14.2 の git/tar floor の変更はルールの追加・削除ではない） |
| S12 builtin App 数と `defaultEnabled` | 16件・既定有効0件（v0.14.3 の `src/` 実測。v0.14.0 と同じ一覧。台帳 `builtin-apps.md`） |
| S22 サンドボックス既定モード | `auto`（`config.md` 3860行） |
| S23① 匿名利用テレメトリ | 送信フィールド5、既定オン（README 278-307行） |
| S23② メトリクス／OTLP エクスポート | `telemetry.enabled` 既定オン（0.13.0 以降。ローカル記録。エクスポートは明示的な opt-in。`metrics.md` 7-8行。v0.12.2 までは既定 OFF） |
| 既知ギャップ | 11点（＋別枠のリソース上限。`security-deep-dive.md` 743-890行。v0.14.0・v0.14.3 で同一ファイル。v0.12.2 は9点） |
| Crew log | v0.8.0 から既定オン（`KIROCREW_CREW_LOG=0` で無効。`crew-log-core.md` 179行） |
| `mcp.honour_auto_approve` | 既定オン（要再起動。v0.12.2 の `architecture/mcp.md` 223・462行。v0.14.0 では未再確認） |
| 既定ハーネス | 新規インストールは KAS（`harness-parity.md`。公式ページは Kiro CLI。上の表） |
| Windows の非サンドボックス実行 | 公式 `configuration/`・`security/` と仕様書の記述が異なる（上の表。`config.md` 947行） |
| 出典間で食い違っている値 | 上の「未確定（両併記）」 |
