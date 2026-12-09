# 上限値・既定値の一覧

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: 各ページに記載の一次情報を集約（詳細出典は各節を参照。主要な一次情報は <https://kiro.dev/docs/crew/> と <https://github.com/kirodotdev/KiroCrew>）
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3。v0.14.1〜v0.14.3 で値が変わった項目は件数系（S1〜S6）・`crew_concurrency` の意味・`browser` ツールの `navigate` の応答待ち・版の日付だけで、それ以外の値は v0.14.0 と同じです）

> **行番号について**: v0.13.0〜v0.14.0 で値が変わった項目、または v0.13.0 以降に追加された項目は、v0.14.0 タグ（`648afb5`）の行番号を書いています。それ以外の項目の行番号は、項目ごとに書いた版のタグ（v0.12.2 の `b659923`、v0.11.1 の `fe6f5be`、または v0.9.0 の `99e6253`）のもので、v0.14.0 では行がずれています。それらの項目の値は、v0.14.0 の仕様書の同じ記述（キー名・定数名で検索）で確認できたものを、各行に版を書いています。

---

## 📑 このページの内容

- [リポジトリ・公式サイト](#リポジトリ公式サイト)
- [セキュリティ](#セキュリティ)
- [メモリ](#メモリ)
- [自律実行](#自律実行)
- [App・インターフェース](#appインターフェース)
- [テレメトリ](#テレメトリ)
- [未確定（両併記）](#未確定両併記)
- [未確認事項](#未確認事項)

---

## リポジトリ・公式サイト

| 項目 | 値 |
|------|-----|
| 公式docsのcrewページ数 | **55**（v0.14.3 の固定時点。v0.14.0 の54から `shared-crews/` の1ページが増加。v0.12.2 で v0.11.1 の49から `bots/`・`bots/how-bots-work/`・`bots/manage-bots/`・`bots/quickstart/`・`lts/` の5ページが増加） |
| リポジトリ`docs/`配下ファイル数 | **909**（v0.14.3タグ。v0.14.0タグは901、v0.12.2タグは508、v0.11.1タグは429、v0.9.0タグは349、v0.8.0タグは298、v0.7.2タグは281） |
| リポジトリ`docs/system-specs/`配下ファイル数 | **108**（`.md` は105。v0.11.1タグは107（`.md` は104）で、v0.12.2 で `modules/shared-crew.md` が1ファイル増加。v0.9.0タグも107でファイルの集合は同一。v0.7.2タグは104で、v0.9.0 までに `modules/autopilot.md` が消滅し4ファイルが新規） |
| 最新安定版 | **v0.14.3** |
| 安定版リリース数 | **28**（v0.1.0〜v0.14.3） |
| 総リリース数（プレリリース含む） | **148**（プレリリース119件。版番号でない Release `ffmpeg-decoder-7.1.1-r1` が1件。2026-12-10 取得時点の GitHub Releases 実測。v0.14.0 の取得時点は 136件、v0.12.2 の取得時点は 123件、v0.11.1 の取得時点は 106件） |
| CHANGELOG.mdの版節数 | **25**（v0.14.3 タグの `CHANGELOG.md`。v0.11.2 の版節は v0.12.0 以降のタグにない。[日付の食い違い](../02_update/02_release-policy.md#日付の食い違い)参照） |
| ライセンス | **Apache-2.0**（本サイトはMIT） |

> **`[Unreleased]` 節について**: 固定参照時点（版 v0.14.3）の `CHANGELOG.md` に `## [Unreleased]` 節は**存在しません**（実測0件。v0.14.2・v0.14.1・v0.14.0・v0.12.2・v0.11.1・v0.9.0・v0.8.0・v0.7.2・v0.6.0 も0件）。`docs/build/changelog.md` 23行は「There is no `## [Unreleased]` section, and the gate refuses one.」と明記し、gateの実体は `scripts/check_changelog_history.py` です。したがって上の版節数に `[Unreleased]` は含まれません（本ページは v0.14.0 対応時点でもここを v0.11.1 当時の「19」と書いていました）。**節が復活した場合は出典から除外する方針を維持します**（[02_update/02_release-policy.md](../02_update/02_release-policy.md)参照）。
>
> **プレリリースの連番について**: 最大番号は件数と一致しません（例: `v0.5.0-insider.4`・`v0.6.0-insider.5` が欠番。v0.7.x 系・v0.8.0 系・v0.9.0 系にも欠番があり、`v0.10.0-insider.1` も欠番）。詳細は [02_update/02_release-policy.md](../02_update/02_release-policy.md) を参照してください。

## セキュリティ

| 項目 | 値 |
|------|-----|
| 拒否コマンドルール件数 | **未確認**（公式 security・hooks ページと仕様書の v0.12.2 時点の記述に、件数の記載がありません。仕様書は件数を文書に書かない方針で、実行時の `GET /api/security/posture` で導出すると記述。旧版の記載値は 137。経緯は [09_security.md](../01_features/09_security.md#8つの保護機構公式の順序)） |
| サンドボックスの値域（`agent.sandbox`） | **`auto`（既定）／`strict`／`off`**。`strict` を運用者の設定値にしたのは v0.8.0。公式 security・configuration ページ、`config.md` 2648行、`security-deep-dive.md` 96-100行が一致し、**v0.7.2 以前の3系統の食い違いは解消**。内部ティア `standard`（`auto` の解決先）と `cc` は運用者が書く値ではない。ガバナンスの `sandbox.min_level` 順序尺度は `("off", "standard", "cc", "strict")`（[09_security.md](../01_features/09_security.md)参照） |
| `strict` が隠す対象 | 出典ごとに記述が異なる（公式 security ページ、`security.md` 727行、`config.md` 2648行、`install.md` 949-959行、CHANGELOG v0.8.0節。**裁定しない**。[09_security.md](../01_features/09_security.md)の表を参照） |
| 既知のギャップ | **11点**（＋プラットフォーム依存のリソース上限）。v0.12.2 までは9点でした。v0.14.0 の `security-deep-dive.md` 743-890行で、「A connected computer runs whatever turn its chat runs」（766行）と「A sandboxed command's detached descendants are not bound to its lifetime」（881行）が加わり、旧「40文字の秘密鍵らしき文字列の判定は推測にすぎない」は「A credential no table row reads stays as written」（789行）に置き換わりました（[09_security.md](../01_features/09_security.md)参照） |
| `mcp.honour_auto_approve` | 既定 **`true`**。変更後は Gateway の再起動が必要（`config.md` 2547行、公式 configuration ページ）。オーナーが書いた `autoApprove` 一覧のツールは承認カードと Crew のツールゲートを迂回（v0.8.0。v0.12.2 の `architecture/mcp.md` 223行・462行も「on by default」と記述） |
| データホームのファイル権限 | ファイル `0600`・ディレクトリ `0700`（v0.9.0。既存ストアは起動時にスイープ。時間30秒・エントリ数1,000,000の上限。`security.md` 2198-2260行。v0.12.2 の `security.md` 3299-3300行も、データホーム配下のファイルは `0600`・ディレクトリは `0700` と記述） |
| `hooks.batch_write_guard` | v0.13.0 以降の既定 **オン**（bool。v0.12.x は既定オフ）。`hooks.batch_write_guard_commands`（list）の既定は空（`config.md` 4099行。CHANGELOG 0.13.0節 328行。読み取りと一緒に送られた書き込みのうち、エージェントがまだ見ていない ID や値を引用するものを拒否する。公式ページに記述なし） |

## メモリ

| 項目 | 値 |
|------|-----|
| メモリ層数 | リポジトリ資料: **6層**（Preferences/Projects/Recent history/Semantic/Episodic/Lessons）＋横断帯（request auth / Slack owner lock / governance ceiling / SEL audit）。公式docs: **8機構**。単一の層数には裁定しない |
| コンテキストバジェット | **33,000文字**（リポジトリ `_CONTEXT_BUDGET_BASE` の固定値。v0.7.0〜。v0.12.2 の `memory-skills-hooks.md` 7153行も同じ値。v0.6.0以前は165,000文字）。⚠️ 公式 memory ページ（Page updated 2026-10-20。v0.12.2 の固定時点でも sha256 同一）の図は「Context Window (~55K tokens)」のままで、**出典間で食い違います**（下記「[未確定（両併記）](#未確定両併記)」） |
| Preferencesキャップ | 4,250文字（公式ページ値。v0.6.0のリポジトリでは fraction 由来の4,290文字=`int(165,000×2.6%)`） |
| Projectsキャップ | 6,400文字（公式ページ値。v0.6.0のリポジトリでは6,435文字=`int(165,000×3.9%)`） |
| Recent historyキャップ | 26,600文字（公式ページ値。v0.6.0のリポジトリでは26,400文字=`int(165,000×16%)`） |
| Semantic memoryキャップ | 12,000文字（公式ページ値。v0.6.0のリポジトリでは12,705文字=`int(165,000×7.7%)`） |
| Episodic memoryキャップ | 3,000文字・上位8件（`_EPISODIC_INJECT_CAP`。基礎キャップの`_EPISODIC_MEMORY_CAP`はSemantic memoryと同じ7.7%=12,705文字だが、実際の注入時はこの3,000文字にさらにクランプされる） |
| Lessonsキャップ | 37,250文字・最大50件（公式ページ値。最大50件は公式ページのみの記載で、仕様書での裏付けは未確認）。リポジトリでは起動時ルールブロックの上限 `_LESSONS_STARTUP_CAP` = **37,000文字**（33,000文字の割合ではない独立値）。`applies: on_topic` の lesson は別ブロック `[Learned experience]`（基準の5%）に入る |
| 1ターンの lesson 追加（`memory.inject_lessons_per_turn`） | v0.14.0 の既定 **`"off"`**（文字列。`off`／`shadow`／`enforce`。保存済みの `true`／`false` は `enforce`／`off` として読む。v0.13.1 まで bool で既定 `false`）。`enforce` は最大3件（`config.md` 3955行。公式 docs と CHANGELOG に記載なし） |
| lesson 一覧 API の窓（v0.11.0） | 既定 **50件**・上限 500（`LESSON_LIST_LIMIT`。`learn-cron-dashboard.md` 196行）。注入する lesson 数の上限ではない |
| 統合1回の抽出上限 | セマンティック20件・エピソディック10件・暗黙の lesson 10件（`memory-skills-hooks.md` 386-390行） |
| メモリの書き込み・注入スイッチ（v0.8.0） | `memory.persistence_enabled`・`memory.inject_memory`・`memory.inject_lessons`・`memory.inject_activity` はいずれも既定 **`true`** |
| メモリを止める設定（v0.10.0） | `memory.writes_enabled`・`memory.lesson_extraction_enabled` はいずれも既定 **`true`**（`config.md` 3035-3036行）。前者は自動書き込みだけを止め（注入と `memory_recall` は続く）、後者は lesson の自動抽出の保存を止める。公式 memory ページ・公式 configuration ページには載っていない |
| 埋め込みモデルのアイドル解放（v0.10.0） | `memory.embedding_idle_evict_secs` 既定 **3600秒**（`0` で解放しない）。解放後の最初の埋め込みは、冷えた状態からの再ロードを最大 **30秒**（`_COLD_LOAD_WAIT_SECS`）待つ（`memory-skills-hooks.md` 2643-2644行） |
| 新しいチャットの記憶参照の待ち（v0.11.0） | `memory.startup_recall_timeout_secs` 既定 **1.0秒**（0〜10に丸められ、`0` で先行の埋め込みと先行の memory 読み取りを止める。`config.md` 3041行）。CHANGELOG に説明なし |
| V1 の承認済みスナップショット | 1レコードあたり直近20件（V2 は自動の保持上限なし）。メモリ編集 API の一覧は1ページ50件（`limit` は1〜100）、`refresh` は最大500件、一括は明示指定500件／条件一致10,000件・32 MiB（`memory-skills-hooks.md` 5996-6060行） |
| ピン留めスキル本文 | 合計 **99,000 UTF-8バイト**（`PINNED_SKILL_BODIES_CAP`）。確認済みプロジェクトスキル本文は別枠の24,750文字。`skill_search` の `read` は1回99,000 UTF-8バイト |
| フォルダの Additional steering | 1フォルダ最大16件、1エントリ4,096文字（`config.md` 352-408行） |
| Knowledge の抽出プール | `knowledge.pool_idle_ttl_secs` 既定 300秒（`0` で無効）、`knowledge.extraction_effort` 既定 `high`（仕様書のみの記載。v0.12.2 の `knowledge.md` 23行で確認） |
| Knowledge の Web Page ソース（v0.12.0） | `knowledge.doc_ingest_hosts` 既定 **`[]`**（何も取得しない。完全一致のホスト名だけを許可。`knowledge.md` 441・572行、公式 knowledge ページ 45行。Page updated 2026-11-09） |
| メモリの既定値の変更（v0.14.0） | `memory.kind_routing` 既定 **`enforce`**（値は `off`／`enforce`。保存済みの `shadow` は `enforce`。v0.12.2 まで既定 `off`）。`memory.lesson_fold`・`memory.rule_authority_order`・`memory.relevance_rule` 既定 `enforce`。`memory.embedding_idle_evict_secs` 既定 **`"auto"`**（16 GiB 以下のホストで600秒、以外は3600秒。v0.12.2 まで3600。`config.md` 967行）。新規キー `memory.fact_origin_gate`（`off`）・`memory.dream`（`off`）（`config.md` 3942-3955行。CHANGELOG 0.14.0節 24行）。v0.12.x の `memory.embedding_weight_repack` 既定 `true`、`memory.embedding_child_process` 既定 `false`、`memory.consolidation_write_child_process` 既定 `false`、`memory.recall_pool_processes` 既定 `0`（`1`〜`8` で読み取りを子プロセスに移す）は `memory-skills-hooks.md` 2945-2951行（v0.12.2）の値です |
| observe モードの履歴（Slack） | 200件・1週間（`slack.observe_max_messages`・`slack.observe_ttl_hours` で設定可）。observe 以外は50件・5分 |
| hooks のイベント数 | 自動で発火する5＋Kiro Agent 由来のテスト専用6＝登録可能11（`memory-skills-hooks.md` 5643-5645行） |

> **v0.7.0 以降のリポジトリのキャップについて**: `memory-skills-hooks.md` 6135行（`99e6253`。v0.7.2 では 4582行）は、`_CONTEXT_BUDGET_BASE` を「a fixed 33,000-character Crew background admission allowance」と説明し、モデルのウィンドウサイズや `skills.lazy_load` で拡大しないと記述しています。lessons の予算は「22.6% of the 33,000 base」（同3377行。v0.7.2 では 2782行）です。v0.6.0 で記載していた 165,000 文字基準の fraction 由来値（4,290／6,435／26,400／12,705／37,290）は v0.7.2 以降の仕様書にはありません。公式 memory ページ（Page updated 2026-10-20。図の見出しと各キャップ値は v0.6.0 から変わっていません）のキャップ値は変わっていません。**本サイトはどちらが正かを裁定しません。**
>
> スレッド履歴の許容量は、仕様書が 200K／1M ウィンドウで 6,930／34,650文字（`memory-skills-hooks.md` 6190-6193行）、公式 memory ページが「45,000 chars」と記述しており、別の数値です。本サイトは裁定しません。

| 項目 | 値 |
|------|-----|
| 履歴減衰の段数 | **5段**（0-13日／14-60日／61-180日／181-364日／365日以降） |
| Consolidationトリガー（好み/プロジェクト） | **30メッセージ** |
| Consolidationトリガー（履歴/レッスン） | **3時間アイドル** |
| 埋め込み（Memory・Knowledge Library共有） | vendored llama-cpp-python（常時オン・in-process。`llama_cpp`固定。`get_shared_embedder()`でMemoryとKnowledge Libraryが共有）。**v0.6.0で `knowledge.md` も `InProcessEmbedder` に更新され、Ollama依存の旧記述は解消**。詳細: [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md) |

## 自律実行

| 項目 | 値 |
|------|-----|
| Cron: `--timeout-secs` 既定 | 1800秒（`1〜86400`） |
| Cron `--every` の一般下限 | **未確認**（60秒は import 取込下限と Heartbeat 間隔に加え、Cron Service の `every`（`learn-cron-dashboard.md` 565行。v0.12.2）として確認済み。`kirocrew cron add --every` に適用されるかは、`cli.md` 358行が `--every 0` の拒否だけを記述しており、確認できない） |
| Cronインポート時の最小間隔 | 60秒以上（整数秒。他エージェントからのインポート時の検証ルール） |
| **job（スケジュールジョブ）の時間予算** | **最大24時間**（v0.3.0で追加。従来の固定30分上限を置き換え。**下記「Subagent 1件あたりのハードタイムアウト」とは別項目**） |
| **job のinstructions文字数** | **50,000文字**（v0.3.0で追加） |
| TaskRunnerの構造 | オーケストレータ＋4ヘルパーモジュール |
| `taskrunner.max_parallel_steps` | 既定 **`0`（自動。ホストのメモリから算出した上限）**。正の値はその上限を下げるだけ（`config.md` 2700行。v0.7.2 以前は `2`） |
| **無人 auto-run plan の時間予算** | **7200秒（2時間）**（v0.6.0で追加。`orchestrator.max_plan_duration_seconds`）。⚠️ 根拠は CHANGELOG v0.6.0節 1409-1411行と公式 configuration ページ（Page updated 2026-10-20）101行のみで、仕様書側の根拠 `autopilot.md` は v0.9.0 以降に存在しません（v0.8.0 まで存在）。**v0.9.0・v0.11.1・v0.12.2 で有効かどうかは未確認**（v0.12.2 にも `autopilot.md` は存在せず、`config.md` に両キーの記述がありません。公式 configuration ページ（Page updated 2026-11-11）101行は `7200` を載せています）。「stage-gatedな planは打ち切られない」の根拠も v0.9.0 以降では確認できません |
| **チャット1ターンの上限** | **14400秒（4時間）**（`agent.chat_turn_timeout_secs`。v0.5.0以前は7200秒。クランプ300〜86400秒・無効化不可） |
| Subagent 1件あたりのハードタイムアウト | **10800秒（3時間）**（`agent.subagent_timeout_secs`。**v0.5.0以前は1800秒＝30分の固定値**。クランプ60〜86400秒。**ダッシュボードからは設定不可**） |
| Cron ジョブの自動停止（v0.11.0） | 連続 **5回**の失敗で停止（`auto_pause_limit`。`0` で自動停止しない）。`kirocrew cron add／update --auto-pause-after N` と Schedule フォームで設定（`cli.md` 343行、`learn-cron-dashboard.md` 1227行） |
| Cron の失敗バックオフ（v0.11.0） | 自動停止がオフ、または上限が既定より大きいジョブは、連続5回目の失敗から次回実行が遅れる。待ち時間は **300秒**から始まり、失敗ごとに倍になって最大 **3600秒**（`learn-cron-dashboard.md` 463行） |
| Subagentの外側キャップ | 1200秒（20分。`_ON_DONE_TIMEOUT`） |
| Subagentの内側キャップ | 900秒（15分。`INJECTION_TIMEOUT`） |
| Subagent 1件あたりのツール呼び出し予算 | 既定 **1000**（`agent.subagent_max_turns`。**v0.7.0で100→1000**）。ロード時クランプの上限は1000（v0.5.0以前は200）。キー未設定なら自動で1000に追従し、保存済みの値は100でも保持される（[02_configuration-keys.md](02_configuration-keys.md)参照） |
| Subagent並行数（`agent.max_subagents`／`agent.subagent_auto_max`） | 既定 **`0`（自動）／`32`**。固定ピンのロード範囲・自動上限のクランプはいずれも `[3, 64]`（`config.md` 2653-2654行・3092行、`subagent.md` 112行。**v0.7.2 以前の `config.md` の値 `3`／`16` との食い違いは解消**） |
| Subagent並行数の下限 | 3 |
| `agent.spawn_min_memory_gb` | 既定 **`2.0`**（GiB。旧既定 `4.0`、CHANGELOG v0.8.0節は旧要求を 4.5 GB と記述。4.0 と 4.5 の差の説明はなし）。`0` で床・予約・ホスト読み取りを無効化（`subagent.md` 114行、`config.md` 623行） |
| 起動に必要な空きメモリ（既定・暖機なし） | 共有ランタイム **2.65** GiB／最初の専用 **3.0** GiB／暖機中に重なる専用 **4.0** GiB／入れ子で共有 **2.0** GiB（`subagent.md` 353-356行） |
| 起動待ちの上限 | `agent.subagent_queue_max_wait_secs` 既定 **1800秒**（`[0, 86400]`、`0` は上限なし）、`agent.admit_wait_secs` 既定 **30秒**（`config.md` 2664-2665行） |
| `spawn_run` の件数 | `tasks`／`agents` 各最大 **128件**（`subagent.md` 3112・3259行） |
| `agent.subagent_spawn_stagger_secs` | 既定 **`0.25`**（旧 `2.0`。`config.md` 633行） |
| `agent.lane_weights`（v0.11.1 の仕様書で確認） | 既定 `{}`。未記載のレーンの重みは **1**、各値は `[1, 64]` にクランプ。重みは選ばれる割合と、メモリ待ちの間の専用 Subagent の実行数の割合を決め、ハードな上限ではない（`config.md` 2993行）。CHANGELOG に説明なし |
| 学習済みの Subagent 起動コスト（v0.11.1 の仕様書で確認） | 最新の読み取りが **7日**（`SETTLED_SAMPLE_MAX_AGE_SECS`）より古いと数えない。reaper は読み取りを1時間ごとに再読込（`subagent.md` 438行・535-541行）。CHANGELOG に説明なし |
| `agent.adaptive_initial` | **効果なし**。実効上限は天井値から始まり、失敗する作業が続いたときだけ半減（`adaptive-concurrency.md` 17-31・157-160行） |
| `monitoring.max_runtime_secs` | 既定 **604800秒（7日）**、新規または更新する監視の上限は最大30日（公式 configuration ページ、`monitor-architecture.md` 222-246行） |
| `session.compact_wait_secs` | `0` は既定の **300秒**、設定時は **60〜3600秒**（公式 configuration ページ 44行） |
| `session.watchdog_rss_max_mb` | 既定 **`4096`**（MiB。v0.12.2 の `config.md` 3391行。**v0.12.0 以降の既定値の変更**で、v0.9.0〜v0.11.1 は `0`（無効）、v0.7.0〜v0.8.0 は `1536`。保存済みの `1536` は `config.md` 741行の Superseded Defaults の表で「reports」（採用せず保持）。CHANGELOG と Release 本文に説明なし）。`0` で無効。`0` でも内部バックグラウンドランタイムは 1536 MiB（`BACKGROUND_RSS_FALLBACK_MB`）で再生成する（`session.md` 938行） |
| ウォッチドッグの時間 | `watchdog.stale_window_secs`／`model_silent_probe_secs`／`tool_stall_suspect_secs`／`tool_stall_hard_cap_secs` は v0.7.2 で 300／900／3600／3600秒、v0.9.0 で **600／1800／5400／7200秒**（`config.md` 637-640行、`acp-client.md` 1627-1630行） |
| `agent.kas_persist_mcp_sign_in`（v0.11.2） | 既定 **`true`**（v0.11.1 以前は `false`。v0.11.2 で変更。v0.12.0節 223行は同機能の説明）。KAS で、リモート MCP のサインインがセッションをまたいで保持される。保存済みの `false` は一度だけ `true` に採用される（v0.12.2 の `config.md` 729行。v0.11.2 タグ `config.md` 710行（`31ee6e4`）） |
| `resource_limits.max_memory_mb`・`max_address_space_mb`（v0.12.x） | `max_memory_mb` は常駐メモリの上限（Linux では `MemoryMax`）で、`RLIMIT_AS` を設定しない。`max_address_space_mb` は `RLIMIT_AS`（仮想メモリ）で opt-in、`0` は継承のまま（`config.md` 4001-4002行・4021-4025行） |
| ワークフロー（v0.7.2 以前から同値） | run の実時間 3600秒（`agent.workflow_run_timeout_secs`、`[60, 21600]`）、run あたり `ctx.agent()` 1000、ステップあたりツール呼び出し 200、スクリプト 262144 バイト、追跡 run 200、エージェント並行 4 固定（`workflows.md` 558-575・1438-1445行） |
| **メモリ上限の適用範囲** | **全同時エージェントの合計**（v0.3.0で変更。小さなspawnを多数行ってホストを食い潰すことができなくなった）。合計値は `resource_limits.max_total_memory_mb`／`resource_limits.max_total_processes` で上書き |
| Heartbeatの既定間隔 | 60秒 |
| Heartbeatタスクのタイムアウト | 1800秒（30分。v0.9.0でも変更なし） |
| セッション開始の待ち | 90秒。失敗し続ける開始は3回で背景の再試行を止める（CHANGELOG v0.8.0節 651-653行） |
| `kirocrew restart` の readiness 待ち | 既定60秒（`KIROCREW_RESTART_READY_TIMEOUT`。15〜180秒に丸め。`cli.md` 1606-1626行）。`kirocrew token` の応答待ちは20秒 |
| 遠隔 crew の連鎖 | 2ホップまで、親1つにつき連鎖先は最大8（公式 multi-instance ページ 142-146行）。Fargate の同時タスクは最大10（固定。CHANGELOG v0.7.0節の `fargate.max_running_tasks` との食い違いは継続） |

> **⚠️ 「24時間」と各タイムアウトを混同しないこと**: v0.3.0で追加された**最大24時間はjob（スケジュールジョブ）の時間予算**です。CHANGELOGの「replacing one fixed thirty-minute cap」はjob側の従来上限を指します。
>
> **「1800秒（30分）」は複数の別系統に登場します。v0.6.0で変わったものと変わらないものを区別してください。**
>
> | 系統 | v0.6.0での値 | 出典 |
> |---|---|---|
> | Subagent 1件あたりのハードタイムアウト | **10800秒（3時間）に変更** | `subagent.md` 14行（`_TIMEOUT_SECS`）・`resource-protection.md` 14行 |
> | Cron `--timeout-secs` 既定（`_JOB_TIMEOUT_SECS`） | 1800秒（変更なし） | `resource-protection.md` 20行 |
> | Heartbeatタスク（`HEARTBEAT_TASK_TIMEOUT_SECS`） | 1800秒（変更なし） | `heartbeat.md` 61・142行 |
> | Warm Pool の TTL（`session.pool_ttl_secs`） | 1800秒（変更なし） | `overview.md` 281行 |
>
> 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) を参照してください。

## App・インターフェース

| 項目 | 値 |
|------|-----|
| builtin App数 | **16**（v0.14.3 の `src/kiro_crew/apps/builtins/*/app.json` 実測。commit `1001019`。v0.14.0（`648afb5`）と同じ一覧。台帳は `scripts/kiro-crew-docs/ledgers/builtin-apps.md`）。`defaultEnabled: true` は **0件**（16件すべて `false`）。v0.11.1 は24件で、`command_bar` と `projects`（Task Runner）の2件が `true` でした。v0.14.0 の `builtins/` に無い8件（`agent_worlds`・`channels`・`command_bar`・`meetings`・`personal_shopper`・`pptx_maker`・`project_scaffolder`・`projects`）の経緯は未確認です。仕様書 `app-kit-platform.md` は、5件を pin 行だけを持つ app（9093-9094行）、3件を core の機能に統合された「Former app」（9639-9690行）と記述します |
| メッセージングチャネル数 | v0.14.0 時点（v0.12.2 から変化なし）: 公式docsの設定ガイドページ **7**、公式 Interfaces の一覧 **10**、README **10**、`messaging.md` は **10** で一貫（`messaging.md` 1121行「all ten channels」）。出典間の総数は裁定しない（[01_features/11_interfaces.md](../01_features/11_interfaces.md)参照） |
| インポート対応ソース数 | **6**（組み込み: Claude Code／Codex／Gemini／OpenClaw／Hermes／Amazon Quick（`amazon_quick`、v0.9.0 の `onboarding-import.md` には記載なし。`onboarding-import.md` 28-31行）。ほかにエディションが登録したソース。**本サイトは以前 MeshClaw と記載していましたが、v0.4.1 以降の仕様書は `gemini`**。[01_features/14_migration-import.md](../01_features/14_migration-import.md)参照） |
| インポートカテゴリ数 | **7**（v0.14.0。`denied_commands` が `CATEGORY_IDS` から外れた。`onboarding-import.md` 181-190行・204行。v0.12.2 は8。CHANGELOG に記述なし） |
| Gatewayの既定ポート | **5476**（`KIROCREW_PORT`で変更可） |
| 管理対象 MCP サーバ数 | **11**（v0.14.0・v0.14.3）。`architecture/mcp.md` 324行（`agent._MANAGED_MCP_SERVERS` の「eleven servers」）・`architecture/agent-mcp-and-skill-reach.md` 62-66行・`guides/enterprise-mcp-governance.md` 106行が11で一致します。v0.12.2 までは `mcp.md` 本文が10、目録表などが11と食い違っていましたが、v0.14.0 で解消しました。ツール数は [04_mcp-tools.md](04_mcp-tools.md) を参照してください |
| Artifact の上限 | slug 80文字／name 200文字／description 2,000文字／tags 16個（各64コードポイント）／本文 25 MiB／保持バージョン 50／自動登録ウィジェット 200（`artifacts.md` 1109-1124行） |
| MCP App → チャットのメッセージ | 公式 apps ページ: 16,384文字・3秒に1通・1つのレンダリング済み App から20通まで。`mcp-apps.md` 119行: 総テキスト 16 KiB（単位が違うため両併記） |
| App マニフェストの件数上限 | パネルタブ 8／ファイルメニュー行 10／セッションコントロール 2／`notifications.channels` 8（`manifest-reference.md` 394-396・473・583・898行） |
| WeCom の添付 | 受信: 画像 10 MB・ファイル 20 MB・1メッセージ 10件。送信: ピクチャと音声ノート 2 MB・ファイルと動画 20 MB（公式 WeCom ページ） |
| `browser` ツール（Browser Harness。v0.12.0〜） | v0.12.0 でコマンドキュー（1セッション32件）・操作ごとのタイムアウト・パネル liveness の旧経路が削除され、`browser.md` は Browser Harness 1ドライバの構成を記述（v0.11.1 までの上限は `browser.md` 29-36行の旧記述）。v0.12.2 で確認できる上限: `dashboard.browser_local_origins` 既定 `[]`・最大 **32件**（`config.md` 3490行）、`browser.live.max_fps` 既定 **60**（`15`／`30`／`60`。`config.md` 3488行）、`browser.credentials.domains` 既定 `[]`・最大 **64件**（`config.md` 3489行）。[13_computer-and-browser.md](../01_features/13_computer-and-browser.md)参照 |
| `browser` ツールの `navigate` の応答待ち（v0.14.3） | **10秒**（v0.14.2 までは5秒。他の helper は5秒のまま。`browser.md` 284行、CHANGELOG 0.14.3節 13行。v0.14.3 / `1001019`） |
| Shared Crew の Fair admission（`dashboard.shared_crew`） | `principal_concurrency` 既定 **4**（1〜256）、`crew_concurrency` 既定 **0**（0〜1024。v0.14.2 以降、`0` は Crew 全体の上限なし（`NO_CREW_LIMIT`、1024）。v0.14.0 は「session start gate の自動の幅」。`config.md` 1830-1831行は v0.14.3 でも `0`（auto）を自動の Crew の幅に対して解決すると記述しており、両併記。[02_configuration-keys.md](02_configuration-keys.md#shared-crew-に関わる設定)）、`ssm_port` 既定 **5477**、`typing_idle_seconds` 既定 **10**（3〜60）。Feature Previews で Shared Crew をオンにするまで既定として読まれる（`shared-crew.md` 1657-1667行。v0.14.3 / `1001019`。[01_features/19_shared-crew.md](../01_features/19_shared-crew.md)） |
| Channels App | `agent.max_channels` 既定 1（1〜5）、`agent.max_channel_agents` 既定 3（1〜10）。チャネルは直近200メッセージを保持（`persistent-agent-channels.md` 45-47行） |
| App リバースプロキシ | SSE 以外の応答は合計30秒、SSE は60秒以内にイベントか `:` コメント（`api-reference.md` 842・1065行） |

## テレメトリ

**2つの別系統があります。混同しないでください**（[03_deployment/06_telemetry-and-privacy.md](../03_deployment/06_telemetry-and-privacy.md)参照）。

### ①匿名利用テレメトリ

| 項目 | 値 |
|------|-----|
| 既定状態 | オン（最初の送信は初回プライバシー開示の表示まで保留） |
| 送信フィールド数 | **5**（旧仕様は9） |
| 無効化の経路数 | 3（Settings/CLI/環境変数） |

### ②メトリクス／OTLPエクスポート

| 項目 | 値 |
|------|-----|
| 既定状態 | v0.12.2 まで **オフ**（`telemetry.enabled: false`）。**v0.13.0 以降は既定オン**（`telemetry.enabled: true`。ローカル記録。保持30日・上限100 MB。エクスポートは明示的な opt-in。`metrics.md` 5-8行、公式 `configuration/` 120行・191-199行）。`telemetry.traces_enabled` は既定 `false` |
| 送出先の既定 | **なし**（`telemetry.otlp_endpoint` は空。v0.12.x の仕様書にある `telemetry.otlp_endpoints` も既定 `[]`。ローカルJSONLシンクのみ） |
| `telemetry.otlp_endpoints`（v0.12.x の仕様書） | リスト。読み込むのは最大 **16** エントリ（`MAX_ENTRIES`。`metrics.md` 611行）。CHANGELOG v0.12.0〜v0.12.2 に説明なし。公式 configuration ページと README は `telemetry.enabled` を「ローカルのみ」と記述しており、出典間の記述は異なる（[06_telemetry-and-privacy.md](../03_deployment/06_telemetry-and-privacy.md)参照） |
| 送出に必要なもの | エンドポイント設定（`otlp_endpoint` または `otlp_endpoints` のエントリ）**と** OTLP エクスポータ用パッケージ（`opentelemetry-exporter-otlp-proto-http==1.44.0`）のインストールの**両方**（`pip install "kirocrew[otlp]"` はサポート対象のコマンドではない） |

## 未確定（両併記）

出典間で値が食い違うため、**本サイトは裁定しません**。

| 項目 | 出典A | 出典B |
|------|-------|-------|
| v0.14.3の日付 | CHANGELOG.md: 2026-12-06 | Release公開日: 2026-12-07 |
| v0.14.2の日付 | CHANGELOG.md: 2026-12-04 | Release公開日: 2026-12-05 |
| v0.14.1の日付 | CHANGELOG.md: 2026-12-02 | Release公開日: 2026-12-02（**一致**） |
| v0.14.0の日付 | CHANGELOG.md: 2026-11-24 | Release公開日: 2026-11-30 |
| v0.13.1の日付 | CHANGELOG.md: 2026-11-21 | Release公開日: 2026-11-22 |
| v0.13.0の日付 | CHANGELOG.md: 2026-11-16 | Release公開日: 2026-11-19 |
| v0.12.2の日付 | CHANGELOG.md: 2026-11-11 | Release公開日: 2026-11-12 |
| v0.12.1の日付 | CHANGELOG.md: 2026-11-09 | Release公開日: 2026-11-10 |
| v0.12.0の日付 | CHANGELOG.md: 2026-11-05 | Release公開日: 2026-11-05（**一致**） |
| v0.11.1の日付 | CHANGELOG.md: 2026-10-31 | Release公開日: 2026-10-31（**一致**。v0.14.3 の固定時点では、CHANGELOG に版節がある25版中、日付が一致するのは v0.14.1・v0.12.0・この版の3版。以前の本ページは「19版中、v0.12.0 とこの版の2版だけ」と記載していました（版節が19版の時点の記述）） |
| v0.11.0の日付 | CHANGELOG.md: 2026-10-24 | Release公開日: 2026-10-30 |
| v0.10.0の日付 | CHANGELOG.md: 2026-10-15 | Release公開日: 2026-10-25 |
| v0.9.0の日付 | CHANGELOG.md: 2026-10-09 | Release公開日: 2026-10-16 |
| v0.8.0の日付 | CHANGELOG.md: 2026-10-08（v0.9.0タグ以降。v0.8.0タグ時点は 2026-09-27） | Release公開日: 2026-10-09 |
| v0.7.2の日付 | CHANGELOG.md: 2026-09-28 | Release公開日: 2026-09-29 |
| v0.7.1の日付 | CHANGELOG.md: 2026-09-24 | Release公開日: 2026-09-25 |
| v0.7.0の日付 | CHANGELOG.md: 2026-09-15 | Release公開日: 2026-09-24 |
| v0.6.0の日付 | CHANGELOG.md: 2026-09-05 | Release公開日: 2026-09-11 |
| v0.5.0の日付 | CHANGELOG.md: 2026-08-29 | Release公開日: 2026-09-05 |
| v0.4.1の日付 | CHANGELOG.md: 2026-08-28 | Release公開日: 2026-08-29 |
| v0.4.0の日付 | CHANGELOG.md: 2026-08-25 | Release公開日: 2026-08-27 |
| v0.3.0の日付 | CHANGELOG.md: 2026-08-17 | Release公開日: 2026-08-21 |
| v0.2.0の日付 | CHANGELOG.md: 2026-08-09 | Release公開日: 2026-08-10 |
| v0.1.3の日付 | CHANGELOG.md: 2026-08-07 | Release公開日: 2026-08-05 |
| v0.1.2の日付 | CHANGELOG.md: 2026-07-30 | Release公開日: 2026-08-04 |
| v0.11.2の日付 | v0.11.2 タグの CHANGELOG.md: 2026-11-03（v0.12.x タグの CHANGELOG.md に v0.11.2 の版節はない） | Release公開日: 2026-11-04 |
| サンドボックスの呼称 | 公式docs: `auto` | README・内部ティア: `standard` |
| v0.5.0の破壊的変更の件数 | CHANGELOG.md `[0.5.0]` 節: **12件** | GitHub Release 本文: **5件**（"Five changes" と明記） |
| コンテキストバジェット | 公式 memory ページ: 図「Context Window (~55K tokens)」（v0.6.0 と同一） | `memory-skills-hooks.md` 6135行: `_CONTEXT_BUDGET_BASE` = 33,000文字の固定値（v0.7.0〜） |
| Windowsで委譲先のない経路の既定（`agent.sandbox_allow_unsandboxed_exec` 未宣言時） | 公式 `security/`・`configuration/` ページ、CHANGELOG v0.6.0節: fail-closed（既定 `false`） | `windows-install.md` 306-345行付近・`modules/security.md` 1340行（v0.12.2。v0.11.1 では 316-322行・961行）: **Windowsでは許可（非サンドボックス実行）**。v0.12.2 の `config.md` 730行は、Windows の pod 外で保存済みの `false` を一度だけ `true` に採用すると記述（公式 configuration ページ 103行（Page updated 2026-11-11）と公式 security ページ 38行は上記の記述のまま）（[03_deployment/02_windows.md](../03_deployment/02_windows.md)参照。v0.9.0 の `README.md` に該当文はない） |
| Autopilot（plan／approve／stage loop） | v0.7.2・v0.8.0 の `modules/autopilot.md` と公式 configuration ページ（`orchestrator.max_plan_duration_seconds`）が存在 | v0.9.0 以降の `taskq.md`・`subagent.md` は「retired chat Autopilot」と記述し、`autopilot.md` は存在しない（v0.12.2 の `taskq.md` 539行・`subagent.md` 4458-4459行。v0.11.1 では 530行・3924行）。CHANGELOG v0.12.0〜v0.12.2 に告知なし（[06_autonomy.md](../01_features/06_autonomy.md)参照） |
| 単一タスク委任の拒否（Delegation gate） | 公式 Subagents ページ（Page updated 2026-09-30）: 理由のない単一タスク委任を拒否 | `subagent.md` 3134-3146行・CHANGELOG v0.8.0節: 実行時のゲートは存在しない（v0.12.2 の `subagent.md` 3925-3927行も、`spawn.solo` は許可のみの記録で `solo_reason` は実行時に判定されないと記述。公式 Subagents ページは Page updated 2026-09-30 のまま） |
| 画面名 | CHANGELOG v0.9.0節・公式 agents ページ・公式 knowledge ページ: **Customize** | 公式 hooks ページほか capabilities ページ: **Agent Capabilities**（v0.12.2 の固定時点でも、公式ページ間で呼称が分かれている。CHANGELOG v0.12.0節 228行は「Capabilities」） |
| 既定のエージェントハーネス（`agent.acp_backend` 未設定時） | 公式 agent-backends ページ（Page updated 2026-11-11）: **Kiro CLI** が既定 | `harness-parity.md` 90行・`config.md` 111行（v0.12.2。v0.11.1 では 89行・110行）・CHANGELOG v0.11.0節: 保存された選択がない新規インストールは **KAS**（Kiro CLI は保存値 `"kiro"` で明示的に選ぶ）。既存インストールの移行は確認できない（[15_agent-backends.md](../01_features/15_agent-backends.md)参照） |
| SSH agent の転送（`SSH_AUTH_SOCK`） | 公式 security ページ（Page updated 2026-10-12）: 明示的な同意の後だけ（既定オフ） | `security.md` 1299行（v0.12.2。v0.11.1 では 930行）: `~/.ssh` が読めるティア（`off`・`standard`・`cc`）では同意なしで保持。`strict` と `~/.ssh` を隠すハーネスでは同意が必要（[09_security.md](../01_features/09_security.md)参照） |
| エージェントハーネス数（v0.12.0〜） | 公式 agent-backends ページ（Page updated 2026-11-18）の表: **9行**（Kiro CLI・Claude Code・Kiro Agent・Codex・OpenCode・Pi・goose・MiMo Code・DeepSeek Harness。23-31行） | `harness-parity.md` 35行: **12**（Claude Code・KAS・Codex・OpenCode・MiMo Code・Pi・goose・DeepSeek Harness・GitHub Copilot CLI・Strands・Google Antigravity ほか。5-10行）。CHANGELOG 0.13.0節は MiMo Code を加えた（[15_agent-backends.md](../01_features/15_agent-backends.md)参照） |
| Cron のタイムゾーンの既定（ジョブにも設定にもタイムゾーンがないとき） | 公式 cron ページ（Page updated 2026-11-11）: グローバル設定のタイムゾーン、それもなければ **UTC** | `learn-cron-dashboard.md` 817行・CHANGELOG v0.12.0節 287行: ホストのゾーン（`local`。検出できないときだけ UTC として読む）（[06_autonomy.md](../01_features/06_autonomy.md#タイムゾーンの既定)参照） |
| `kirocrew file-delivery approve` | 公式 security ページ（Page updated 2026-10-12）198-203行: 手順を記述 | v0.12.2 の `security.md`・`cli.md`・`messaging.md`・`docs/feature-map/README.md`: 記述なし（v0.11.1 の4ファイルにはあり、v0.12.0 で `security.md`・`cli.md` から消えた）。CLI から削除されたかは未確認（`src/` の解析が必要）（[09_security.md](../01_features/09_security.md)参照） |
| メッセージングチャネル数 | 公式設定ガイド: **7**・公式 Interfaces の一覧: **10** | README・`messaging.md`: **10**（出典間の総数は裁定しない。[11_interfaces.md](../01_features/11_interfaces.md)参照） |
| `decisions.history_budget_chars` の既定 | 公式 configuration ページ（Page updated 2026-11-11）136行: **`0`**（過去の会話を送らない） | `config.md` 743行（v0.12.2。v0.11.1 では 722行）の既定値変更表: **0 → 2000**（採用は同意済みの履歴上限で抑えられる。データクラスの定義行は `docs/` 内に無い） |
| 音声合成の既定プロバイダ | 公式 voice ページ 105行・129行: **`piper`** | `voice-streaming.md` 10・122行（v0.12.2）: 組み込みエンジンが既定で、ローカル `piper` は削除済み。`windows-install.md` 394行は Windows の既定を `system` と記述（CHANGELOG v0.12.0〜v0.12.2 に記載なし。公式 voice ページは Page updated 2026-10-20 のまま） |
| Node.js の下限 | 公式 installation ページ: **22+** | `install.md` 40行・`cli.md` 1761行（v0.12.2。`MIN_NODE_VERSION`。v0.11.1 では 1425行）: **22.12.0** |

> **v0.14.0 で解消した食い違い**: 「管理対象 MCP サーバ数」は、`mcp.md` 324行・`agent-mcp-and-skill-reach.md`・`enterprise-mcp-governance.md` が11で一致しました。
>
> **解消した両併記**: 「埋め込み実装」（`knowledge.md` のOllama依存の旧記述）は **v0.6.0 で解消**、`session.pool_size` の既定値（0 vs 2）も v0.6.0 で `0` に一致しています。**v0.9.0 で次の3項目も解消しました**: ①「Subagent自動サイジング上限（`agent.subagent_auto_max`）」と「Subagent並行数の既定（`agent.max_subagents`）」は `config.md` が `subagent.md` と一致（0 と 32。v0.8.0 で変更）、②「Agent Backends の選択肢」は公式・CHANGELOG・仕様書が8種で一致（v0.12.0 以降は再び食い違っています。上の表）、③「サンドボックスの値域」は `auto`／`strict`／`off` で一致。

## 未確認事項

- builtin App数（S12）: v0.14.0・v0.14.3 の `src/` 実測で16件。`builtins/` に無い8件が無くなった版と経緯は、`src/` の他の部分を解析していないため確認していません。v0.9.0・v0.10.0・v0.11.0 時点の件数も未実測
- 拒否コマンドルール件数: 公式ページ・仕様書の記述（v0.12.2 時点）に件数の記載がない
- Autopilot の v0.12.2 での扱い、`orchestrator.max_plan_duration_seconds`・`orchestrator.stage_timeout_seconds`（出典の `autopilot.md` が v0.9.0 以降に存在しない。公式 configuration ページには `max_plan_duration_seconds` の行がある）
- `session.watchdog_rss_max_mb` の既定が `0` から `4096` に変わった理由（CHANGELOG と Release 本文に説明がない。`config.md` 3391行のコメントは `4096` の根拠を記述しているが、版をまたぐ変更の理由は記述していない）
- Cron `--every` の一般下限（60秒は import 取込下限・Heartbeat 間隔・Cron Service の `every` として確認済み。`cron add --every` への適用は未確認）
- `agent.mcp_quarantine_after_failures` の既定値（`mcp-probe-quarantine.md` に記載なし。v0.12.2 の `docs/` 全体でも既定値を書く箇所が確認できない。`src/` は解析していない）
- `hooks.batch_write_guard` の公式ページでの説明（公式 docs_md に当該キーの記述がない。挙動は CHANGELOG v0.12.0節 282行に記述あり）
- `kirocrew file-delivery approve` が v0.12.x で CLI から削除されたか、仕様書の記述だけが消えたか（`src/` の解析が必要）
- `-insider.N` の欠番の理由（[02_update/02_release-policy.md](../02_update/02_release-policy.md)参照）

## 関連リンク

- セキュリティ: [01_features/09_security.md](../01_features/09_security.md)
- メモリ: [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md)
- 自律実行: [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- 設定キー: [02_configuration-keys.md](02_configuration-keys.md)
