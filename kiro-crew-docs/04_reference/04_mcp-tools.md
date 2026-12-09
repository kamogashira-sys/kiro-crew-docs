# MCPツール一覧

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.14.0 での再検証・管理対象 MCP サーバ数の一致・ツール数）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/agent-mcp-and-skill-reach.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/enterprise-mcp-governance.md>、<https://kiro.dev/docs/crew/capabilities/mcp-tools/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）
**出典**（v0.14.3 での再確認。目録表 3139-3149行は v0.14.0 の 3124-3134行と同じ内容）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

---

## 📑 このページの内容

- [管理対象サーバ](#管理対象サーバ)
- [ツール一覧](#ツール一覧)
- [ブラウザのMCPツール](#ブラウザのmcpツール)
- [v0.14.0でのMCP関連の変更](#v0140でのmcp関連の変更)
- [v0.12.2でのMCP関連の変更](#v0122でのmcp関連の変更)
- [v0.11.1でのMCP関連の変更](#v0111でのmcp関連の変更)
- [v0.9.0でのMCP関連の変更](#v090でのmcp関連の変更)
- [v0.8.0でのMCP関連の変更](#v080でのmcp関連の変更)
- [v0.7.0でのMCP関連の変更](#v070でのmcp関連の変更)
- [v0.3.0でのMCP関連の変更](#v030でのmcp関連の変更)
- [未確認事項](#未確認事項)

---

## 管理対象サーバ

| サーバ | 区分 | 主なツール |
|-------|------|-----------|
| `kirocrew-core` | 常時有効 | `spawn_run`（サブエージェント起動）、`learn_add`（レッスン追加）、`task_run`（タスク実行）、`local_knowledge_search`（Knowledge Library検索）、`skill_search`（スキル検索）、`browser`（ブラウザ操作）ほか。一覧は下記 |
| `kirocrew-cron` | 常時有効 | `cron_add`・`cron_list`・`cron_update`・`cron_remove`・`cron_remove_all`・`cron_pause`・`cron_resume`・`cron_trigger`・`cron_secret_request`（9ツール） |
| `kirocrew-guide` | 常時有効 | `guide_list_actions`・`guide_start`・`guide_status`・`guide_cancel`・`list_change_kinds`・`find_setting`・`get_member_capabilities`・`diagnose_settings`・`propose_change`・`get_change_status`・`search_docs`・`find_ui`（12ツール） |
| `kirocrew-mate` | 常時有効 | `update_self`・`set_model`・`set_approval_mode`・`find_capabilities`・`request_capabilities`・`goal_read`・`set_goal`・`set_key_results`・`key_result_progress`・`save_goal_report`・`save_notes`（11ツール。呼び出した Bot 自身にだけ作用。v0.12.0 で Mate から改称。サーバ名・ツール名は変わらない） |
| `kirocrew-computer` | 条件付き（gated） | Computer Use（デスクトップGUI自動化）のシム。11ツール。`enterprise-mcp-governance.md` は常時送出の表に置きます（下記の ⚠） |
| `kirocrew-dashboard` | オプトイン | フォルダ・ボードタグ・他セッションの操作。**38ツール**（下記。v0.11.1 は 37、v0.9.0 は 31） |
| `kirocrew-work` | オプトイン | `work_brief`・`work_report`・`work_ledger_read`・`work_ledger_record`・`work_ledger_rebuild`（5ツール） |
| `kirocrew-crew-log` | オプトイン | `crew_log_list`・`crew_log_read`・`crew_log_projection`（3ツール） |
| `kirocrew-debug` | オプトイン | `debug_gateway`・`debug_refusals`・`debug_threads`・`debug_processes`・`debug_snapshots`（読み取り専用の5ツール） |
| `kirocrew-panel` | オプトイン | `panel_publish`・`panel_templates`・`dashboard_fields`・`dashboard_types`・`dashboard_write`・`dashboard_templates`・`dashboard_preview`・`dashboard_apply`・`dashboard_rollback`・`dashboard_snapshot`（10ツール。v0.9.0 は前の2つだけ）。Bot（v0.11.1 以前は Mate）が自分のダッシュボードページを書くためのツール |
| `kirocrew-secrets` | オプトイン（目録表の記述）／割り当て制（`enterprise-mcp-governance.md` の記述） | `call_api_with_secret`（1ツール）。エージェントが値を見ない Custom secret を使う API 書き込み。`mcp.md` は目録表（2319行）にだけ載せ、本文の説明を持ちません |

上表は v0.12.2 の `architecture/mcp.md` の「Server and tool inventory」表（2304-2319行。v0.11.1 では 1799-1815行、v0.9.0 では 1532-1546行）に従っています。ツール数は、この表が名前を挙げる数です。`mcp.md` は `kirocrew-core` のツールについて、**権威ある一覧は `kiro_crew.mcp_tools.build_tool_list()`**（`src/` 側）と記述しており（2971-2974行。v0.11.1 では 2403-2406行、v0.9.0 では 1620-1622行）、`src/` は解析していないため、本サイトは `kirocrew-core` のツール数を書きません。オプトインのサーバの付与方法は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md) を参照してください。

`kirocrew-dashboard` の 38 ツール（v0.12.2 の記述。v0.14.0 は42。v0.12.2 タグの目録表 2312行。v0.11.1 の目録は 37 ツール、v0.9.0 の目録は 31 ツール）:

- フォルダ（6）: `chat_folder_tree`・`chat_folder_create`・`chat_folder_move`・`chat_folder_update`・`chat_folder_move_session`・`chat_folder_delete`
- ボードタグ（4）: `chat_tag_list`・`chat_tag_create`・`chat_tag_update`・`chat_tag_assign`
- タグ列（4）: `chat_tag_column_list`・`chat_tag_column_create`・`chat_tag_column_move`・`session_move_to_column`（ボードの列へセッションを移す）
- ピン留め（2）: `chat_session_pin`・`chat_session_pin_move`
- 他セッションの操作（22）: `session_create`・`session_fork`・`session_stop`・`session_end_wait`・`session_retry`・`session_continue`・`session_set_model`・`session_reload`・`session_rename`・`session_generate_title`・`session_set_color`・`session_close`・`session_revive`・`session_history_list`・`session_send`・`session_broadcast`・`session_status`・`session_adopt`・`session_handoff`・`session_release`・`session_read_message`・`session_summary`

分類の件数は 6＋4＋4＋2＋22＝38 です。v0.11.1 の目録（37 ツール）との差は次のとおりです。

- **追加（2）**: `session_set_color`（サイドバーの色の設定。作成者の囲いがあります。`modules/session-control.md` 28行）と `session_handoff`（呼び出し元が管理する対象の管理者を別のセッションに付け替える。`created_by` は動かない。同 39行）
- **目録から消えたもの（1）**: v0.11.1 の目録にあった `chat_folder_file_self` は、v0.12.2 の目録にありません。理由は CHANGELOG と仕様書で確認できません

v0.11.1 で追加された `session_continue`・`session_rename`・`session_generate_title`・`session_history_list` の説明は `modules/session-control.md` 26・30・31・34行の表にあります（v0.11.1 では 26・29・30・33行）。`session_move_to_column`・`chat_session_pin_move` は名前が `mcp.md` の目録表（2312行）にあり、個別の説明は v0.12.2 の `session-control.md` の表にも見つかりません（`session_move_to_column` について `mcp.md` 4880行は、カードの移動はタグの書き込みでボードの書き込みではないと記述します。v0.11.1 では 4125行）。

`session_*` の各ツールの説明は `modules/session-control.md` 14-38行の表（v0.12.2。v0.11.1 では 14-37行）に従います（例: `session_set_model` は待機中のセッションに保留中のモデル／推論 effort の選択を記録し、次のターン開始時に反映します。実行中の対象は `target_busy` で拒否されます）。

> **v0.14.0 で解消しました**: v0.14.0 は `architecture/mcp.md` 324行（本文「holds the eleven servers」。常時4・gated 1・オプトイン6）、`architecture/agent-mcp-and-skill-reach.md` 62-66行、`guides/enterprise-mcp-governance.md` 106行（「eleven servers」）、`modules/mcp-shareability.md` 339行（「All eleven managed servers」。v0.12.2 は44行で「All nine」）の4つがすべて **11** で一致します。以下は v0.12.2 までの食い違いの記録です。
>
> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。** 管理対象サーバの数について、v0.12.2 の出典は次のとおり分かれます。
>
> - **10サーバ**: `architecture/mcp.md` 211-216行（本文。`kirocrew-secrets` を含めない）
> - **11サーバ**: `architecture/mcp.md` 2304-2319行（目録表）、`architecture/agent-mcp-and-skill-reach.md` 58-66行、`guides/enterprise-mcp-governance.md` 106-110行
> - **9サーバ**: `modules/mcp-shareability.md` 44行（「All nine managed servers」。`kirocrew-mate`・`kirocrew-secrets` を挙げない）
>
> `kirocrew-computer` の区分も出典で異なります。`mcp.md` 212-213行は「gated」と書き、`enterprise-mcp-governance.md` 113-119行は常時送出の表に置きます。詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#管理対象のmcpサーバ) を参照してください。
>
> 以前の本ページは、v0.7.2 時点の食い違い（`mcp.md` の「Managed servers」節が3サーバ、inventory 表が7サーバ、`mcp-shareability.md` が「All seven managed servers」）が v0.9.0 で 8 サーバに一致して解消したと記載していました。その解消は v0.11.1 以降では成り立ちません。v0.6.0 タグの inventory 表は、`kirocrew-dashboard`（当時は `chat_folder_*` の4ツールのみ）を加えた4サーバでした。

公式 `capabilities/mcp-tools`（Page updated 2026-11-11。v0.14.3 の固定時点の 2026-12-07 の版の25-34行も同じ）は、管理対象サーバのうち常時有効の 2 つ（`kirocrew-core`・`kirocrew-cron`）だけを記述しています。仕様書が常時有効に加える `kirocrew-guide`・`kirocrew-mate` は公式にありません。

**出典**（管理対象サーバ）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。211-216・2304-2319行）
**出典**（11サーバの記述）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/enterprise-mcp-governance.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。106-132行）
**出典**（9サーバの記述）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/mcp-shareability.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。44行）
**出典**（`session_*`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session-control.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。14-38行）

## ツール一覧

| ツール | サーバ | 用途 |
|-------|-------|------|
| `spawn_run` | `kirocrew-core` | サブエージェントを起動 |
| `learn_add` | `kirocrew-core` | レッスンを即時保存 |
| `task_run` | `kirocrew-core` | TaskRunnerでタスクを実行 |
| `local_knowledge_search` | `kirocrew-core` | Knowledge Libraryのハイブリッド検索。既定 `limit=3`、`min_score=0.012` |
| `skill_search` | `kirocrew-core` | インストール済みスキルの `search`・`list`・`read`。メタデータと本文の検索は SQLite の語索引（`skill_search_index.sqlite3`）から答え、ファイルを読みません |
| `update_message` | `kirocrew-core` | エージェントが既に送ったSlackメッセージをその場で更新（追跡中のチャンネル、またはオーナー自身のDM） |
| `pod_up` / `pod_down` / `pod_status` / `pod_ls` | `kirocrew-core` | worktree の isolated pod の操作。**Dev Fleet アプリを Apps → Library で有効にしたとき**に、エージェントが pod を起動してアドレス・ポート・短命トークンを受け取れます |
| `cron_add` / `cron_list` / `cron_update` / `cron_remove` / `cron_remove_all` / `cron_pause` / `cron_resume` / `cron_trigger` | `kirocrew-cron` | Cronジョブの作成・一覧・更新・削除・一時停止・再開・手動実行（`cron_remove_all` は全削除）。`cron_remove_all` と `cron_secret_request` には CLI の対応コマンドがないと `mcp.md` 2949-2951行（v0.11.1 では 2381-2383行、v0.9.0 では 1598-1599行）は記述します（`cron_remove_all` については公式との食い違いがあります。下記） |
| `cron_secret_request` | `kirocrew-cron` | エージェントが、cron ジョブに渡すシークレットの付与要求を保留として記録します。付与の承認・拒否は運営者側（`PUT /api/crons/{id}/secrets`。オーナーのみ）で行い、エージェントは付与できません（`learn-cron-dashboard.md` 1189-1209行。v0.11.1 では 912-932行） |
| `browser` | `kirocrew-core` | ブラウザ操作（`op` で操作を選ぶ単一ツール）。下記「[ブラウザのMCPツール](#ブラウザのmcpツール)」 |
| `knowledge_list_sources` | `kirocrew-core` | Knowledge Library のソース一覧と件数の合計。`kirocrew knowledge stats` の MCP 対応ツール（`mcp.md` 2947行。v0.11.1 では 2379行、v0.9.0 では 1596行） |
| `computer_list_apps`・`computer_launch_app`・`computer_get_state`・`computer_click`・`computer_drag`・`computer_type_text`・`computer_press_key`・`computer_set_value`・`computer_scroll`・`computer_perform_action`・`computer_end_turn` | `kirocrew-computer` | Computer Useの操作（11ツール） |
| `chat_tag_list` / `chat_tag_create` / `chat_tag_update` / `chat_tag_assign` | `kirocrew-dashboard` | ボードタグの操作。エージェントはタグマネージャの **Agent permissions**（Human only／Agent: add only／Agent: add and remove）の範囲内で、セッションをタグ間で移動できます。予約されたタグは `tag_policy_denied`、ワークフロー状態タグは `status_identity_unprotected`、権限ストアが読めない場合は `tag_grants_unavailable` で失敗します（`mcp.md` 4846-4850行。v0.11.1 では 4091-4095行、v0.9.0 では 2125-2140行） |

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。** `cron_remove_all` に対応する CLI について、`mcp.md` 2949-2951行（v0.12.2。v0.11.1 では 2381-2383行、v0.9.0 では 1598-1599行）は「`cron_remove_all` … have no CLI twin: `kirocrew cron remove` takes one job id」と記述し、`modules/cli.md` 358行（v0.12.2。v0.11.1 では 343行、v0.9.0 では 226行）も `kirocrew cron add/list/remove` と記述します。一方、公式 `features/cron`（Page updated 2026-11-11）72行は `kirocrew cron remove-all` を記述しています。公式 `interfaces/cli-reference`（Page updated 2026-11-06）は `cron remove <job_id>` と `--managed-by` を記述し、`remove-all` は記載していません（v0.11.1 までの同ページ（Page updated 2026-10-20）は 176・182行で `remove-all` を記述していました）。v0.7.2 の `mcp.md` は `kirocrew cron remove-all` と `cron_remove_all` を対応づける行を持っていました（v0.9.0 で削除）。

> **以前の記述の訂正（`skill_search`）**: 本ページは以前、`skill_search` のサーバを「（スキル関連）」、挙動を「名前/説明→本文の順でgrep」と記載していました。サーバは v0.3.0 時点の仕様書でも `kirocrew-core` と明記されていました（誤り）。挙動は v0.6.0 タグの仕様書（memory-skills-hooks.md 995行）では grep でしたが、**v0.7.0 タグ以降の仕様書（v0.7.2 では 3216・3233-3235行、v0.9.0 では 4036・4093-4094行）は `search`・`list`・`read` をサポートし、SQLite の語索引から答えると記述しています**。この語索引は仕様書で確認したもので、CHANGELOG は説明していません。

> **以前の記述の訂正（Computer Use）**: 本ページは以前、`kirocrew-computer` のツールを「`computer_apps` / `computer_call`」と記載していました。これは誤りです。`architecture/mcp.md` の inventory 表は上記11ツール（v0.3.0 時点は `computer_launch_app` を除く10ツール）を挙げ、v0.7.2 の同ファイル1764-1771行（v0.9.0 では 2200-2208行）は `kirocrew computer call <tool>` を「**MCP twin を意図的に持たない**」人間向けのデバッグ用ハーネスとし、「do NOT add `computer_call`」と記述しています。`computer_apps` という名前のツールは仕様書に存在しません（CLI `kirocrew computer apps` の MCP twin は `computer_list_apps`）。

> **`pod_*` のトークン**: `modules/dev-fleet.md`（v0.9.0 では 361-366行。v0.7.2 では 303-307行）は、ツールの置き場所を `kirocrew-core`（`mcp_tools/apps.py`）とし、エージェントに返す pod トークンを「その pod 自身の Gateway にスコープされた2時間の資格情報」と記述しています。

**出典**（`skill_search`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。4036・4093-4094行）
**出典**（`update_message`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。1626-1633行）
**出典**（`pod_*`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/dev-fleet.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。361-366行）
出典: CHANGELOG.md v0.7.0節 127-130・170-172・410-414行（v0.7.2 タグのファイルの行番号、`c67c506`）

## ブラウザのMCPツール

`kirocrew-core` の**単一の MCP ツール `browser`** が、ブラウザ操作の入口です。Playwright のツール名前空間ではありません。v0.12.0 でブラウザの実装が差し替わり、エージェントは Browser Harness（Chromium 系ブラウザを CDP で動かすドライバ）で閲覧し、ゲートウェイがページをチャットのライブカードにストリームします。ツールの名前・ガバナンス確認・URL ゲートは変わりません（v0.12.2 の `modules/browser.md` 3-18行）。

- **`op` は 15 種**です（同 919-926行）。v0.11.1 までの 11 種（`navigate`・`snapshot`・`click`・`type`・`press_key`・`hover`・`select_option`・`screenshot`・`wait_for`・`back`・`console`）に、`drag`・`scroll`・`tabs`・`reflex` が加わりました（同 995-1004行）。`reflex` は、オフのときは `not_available` を返します
- **廃止**: `dashboard.use_builtin_browser` と `dashboard.browser_view_port` は v0.12.0 で設定のフィールドではなくなりました。`config.json` に残っていると警告を 1 回出し、次の保存で消えます（同 1343-1352行）。`playwright-cli`（シェル）へ切り替える経路は、この記述の対象ではなくなっています。CHANGELOG.md v0.12.0節 212行は「the old browser tool is gone」と記載しています
- **v0.11.1 以前**: デスクトップアプリの Browser パネルのネイティブな埋め込み Chromium を操作し、パネルが無い場合と `dashboard.use_builtin_browser`（既定 `true`）をオフにした場合は `playwright-cli`（シェル）への切り替えを案内していました（v0.11.1 の `modules/browser.md` 3-14行）

`navigate` が自動で扱うのは公開 HTTP(S) だけです。localhost・ループバック・プライベート／リンクローカルの IP は拒否されます。**例外**として、運営者が `dashboard.browser_local_origins` に書いたループバックの `host:port` に一致する `navigate` は扱われます（Gateway 自身のポートは対象外。v0.12.2 の `modules/browser.md` 919-926行）。公式 `features/browser`（Page updated 2026-11-07）は、この一覧を **Settings → Browser → More** で編集すると書きます。詳細は [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md) を参照してください。

> **以前の記述の訂正**: 本ページは以前、「ブラウザ自動化は MCP ツールとして提供されません」「`browser.md` が『MCPサーバではなくシェル機能』と明記」と記載していました。これは v0.3.0〜v0.7.2 の `browser.md` の記述（「The browser is a shell capability, not a tool namespace」）に基づくものです。**v0.8.0 タグ以降の `browser.md` と `mcp.md` は、`kirocrew-core` の `browser` ツールを記述しています**。CHANGELOG の v0.8.0節・v0.9.0節に、このツールの記述はありません。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。3-18・919-926・995-1004・1343-1352行。v0.11.1 の記述は commit `fe6f5be` の 3-14行）
**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）
出典: CHANGELOG.md v0.12.0節 212行（`b659923`）

## v0.14.0でのMCP関連の変更

`mcp.md` 3124-3134行の目録（v0.14.0）で、v0.12.2 から変わったツール数は次のとおりです。

| サーバ | v0.12.2 | v0.14.0 | 追加されたツール |
|---|---|---|---|
| `kirocrew-dashboard` | 38 | **42** | `session_queue`・`session_run_queued`・`session_set_note`・`work_dispatch` |
| `kirocrew-work` | 5 | **7** | `work_ask_record`・`accept_eval` |
| `kirocrew-panel` | 10 | **11** | `dashboard_save` |
| `kirocrew-mate` | 11 | **15** | `set_check_ins`・`offer_dashboard_page`・`memory_list`・`propose_memory_changes` |

`kirocrew-guide` 12・`kirocrew-cron` 9・`kirocrew-computer` 11・`kirocrew-crew-log` 3・`kirocrew-debug` 5・`kirocrew-secrets` 1 は変わりません。管理対象サーバ数は 11 で、4つの出典が一致しました（[08_mcp-integration.md](../01_features/08_mcp-integration.md)）。上の表と「38ツールの内訳」は v0.12.2 の記述です。新しい4ツールの分類は、`mcp.md` の目録の行と `session-control.md` の表で確認していません（未確認）。`chat_folder_file_self` は v0.14.0 の目録にも無く、理由の記述は見つかっていません（未確認）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.2でのMCP関連の変更

v0.11.2〜v0.12.2 の変更のうち、本ページの範囲のものです。詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0122での変更) を参照してください。

- **管理対象サーバの目録が 11 になった**: `kirocrew-secrets`（`call_api_with_secret`）が目録表に載りました。本文は 10 サーバ、`mcp-shareability.md` は 9 サーバと記述し、出典間で食い違っています（上記「[管理対象サーバ](#管理対象サーバ)」）。CHANGELOG に説明はありません
- **`kirocrew-dashboard` が 37 → 38 ツール**: `session_set_color`・`session_handoff` が加わり、`chat_folder_file_self` が目録から消えました（上記）
- **`browser` ツールが 15 op に**: ブラウザの実装が差し替わりました（上記「[ブラウザのMCPツール](#ブラウザのmcpツール)」。CHANGELOG.md v0.12.0節 212行）
- **`request_server`**（`kirocrew-core`）: どのテンプレートのセッションも、持っていない MCP サーバを依頼できます。ユーザーが 1 枚の変更カードを承認すると、サーバはテンプレートの追加記録に書かれます。エージェントが渡すのはサーバ名とソースだけで、起動コマンドは渡せません（`mcp.md` 3153-3190行。CHANGELOG に説明なし）
- **`agent.kas_persist_mcp_sign_in` の既定が true に**: リモート MCP のサインインは既定でセッション間で保たれます（既定の変更は v0.11.2。v0.11.2 タグの `modules/config.md` 710行の台帳行と v0.11.2 の Release 本文、v0.12.2 の `modules/config.md` 729行。CHANGELOG.md v0.12.0節 223行はこのキーで止められると記述。v0.11.1 では既定オフ）
- **`autoApprove`**: kiro-cli は `autoApprove` を無視し、スキルビューの `allowedTools` が許可を与えます（`mcp.md` 225-236行）
- **Google Workspace**: Connections ページに Gmail・Drive・Calendar・Sheets・Docs・Slides の 6 カードが加わりました（CHANGELOG.md v0.12.0節 222行）

出典: CHANGELOG.md v0.12.0節 212・222-223行（`b659923`）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

## v0.11.1でのMCP関連の変更

v0.10.0〜v0.11.1 の変更のうち、本ページの範囲のものです。詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0111での変更) を参照してください。

- **管理対象サーバが10になった**: `kirocrew-guide`（12ツール）と `kirocrew-mate`（11ツール）が常時有効に加わりました。ただし `mcp-shareability.md` は9サーバ（`kirocrew-mate` なし）と記述し、出典間で食い違っています（上記「[管理対象サーバ](#管理対象サーバ)」）。v0.9.0 の仕様書にはなく、v0.10.0 タグの `mcp.md` で確認できます。CHANGELOG に説明はありません
- **`kirocrew-dashboard` が 31 → 37 ツール**、**`kirocrew-panel` が 2 → 10 ツール**になりました（`mcp.md` 1809・1813行）。`kirocrew-panel` の追加ツールは、Mate が自分のダッシュボードページを書く・適用する・ロールバックするためのものです（CHANGELOG.md v0.10.0節 253-255行、v0.11.0節 79-82行）。ルートセッションが自分のサイドパネルの Dashboard を書く経路も加わりました（`modules/artifacts.md`。[12_artifacts.md](../01_features/12_artifacts.md#v0111での変更)）
- **`hooks.confirm_tools`**: 運営者が指定したサーバの静的な許可を書かず、各呼び出しを PreToolUse ゲートに回します（`mcp.md` 418-475行。CHANGELOG に説明なし）
- **リモート MCP サーバのプローブが SSRF 検査を受ける**（CHANGELOG.md v0.11.0節 219-225行、`mcp.md` 516-540行）
- **KAS での MCP**: elicitation への応答、ライブセッションへのその場適用、`agent.kas_persist_mcp_sign_in`（v0.11.1 では既定オフ。v0.12.2 では既定で保つ。上記）（CHANGELOG.md v0.11.0節 496-499行（v0.11.1 のタグでは 158-161行））
- **ツールポリシーの対象**: Kiro Crew 自身のサーバだけに適用され、利用者がインストールした App が出すツールは対象外です（`mcp.md` 1626-1636行）

出典: CHANGELOG.md v0.10.0節 253-255行・v0.11.0節 79-82・158-161・219-225行（`fe6f5be`）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

## v0.9.0でのMCP関連の変更

- **画面名: Agent Capabilities → Customize**（CHANGELOG.md v0.9.0節 150-153行）。公式 `capabilities/mcp-tools` は Page updated 2026-11-11 の版で「Agent Capabilities → Integrations (MCP)」と記述していました。Page updated 2026-11-18 以降（v0.14.3 の固定時点は 2026-12-07）の公式15行は「0.13.0 以降は Customize → MCP Servers、それ以前は Agent Capabilities → Integrations (MCP)」と書き分けており、公式側は解消しています。`architecture/mcp.md` 641行（v0.14.3 では 1284行、v0.12.2 では 978行、v0.11.1 では 824行）は「The Connections page's MCP panel」と記述します。仕様書と公式・CHANGELOG の呼び名の差は残るため、本サイトは裁定せず、両方を示します（[01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md) と同じ扱い）

## v0.8.0でのMCP関連の変更

- **管理対象サーバが8つに**: `kirocrew-debug` が加わりました（CHANGELOG は説明していません。`docs/reference/debug/README.md` 3-14行）
- **`kirocrew-dashboard` のツールが増えた**（v0.7.2 の目録は 14 ツール、**v0.8.0 タグの目録は 18 ツール、v0.9.0 タグの目録は 31 ツール**）: v0.9.0 タグの目録で加わったフォルダの `chat_folder_update`・`chat_folder_delete`、タグ列の `chat_tag_column_*`、`chat_session_pin`、`session_fork`・`session_end_wait`・`session_retry`・`session_set_model`・`session_reload`・`session_revive`・`session_broadcast`・`session_status`・`session_adopt`・`session_release`・`session_summary` を含みます（v0.8.0 タグの目録が新たに挙げるのは `chat_session_pin`・`session_fork`・`session_adopt`・`session_release` の4つで、`architecture/mcp.md` 1358行。v0.9.0 タグの目録は 1542行）。CHANGELOG（v0.8.0節）と v0.8.0 タグの `session-control.md` 22-26行は、これらのツールの大半（`session_set_model` を含む）を v0.8.0 で述べています。CHANGELOG は、別セッションが使うモデルの変更・ピン留め・トランスクリプトのフォーク・採用／解放を記載しています（v0.8.0節 310-329行）。ピン留めとモデルの変更は、テンプレートが dashboard ツール群をマウントしたエージェントが必要で、メッセージングチャネルから話しているエージェントには拒否されます
- **`kirocrew-work` の `work_ledger_rebuild`**: conductor が Crew log の記録から損傷した台帳を再構築できます（CHANGELOG.md v0.8.0節 315-317行に記載）。`architecture/mcp.md` の目録（1543行）と `ledger-conductor-sequence.md`（7行）に載るのは v0.9.0 タグからで、v0.8.0 タグの `docs/` には `work_ledger_rebuild` の記述が見つかりません
- **`kirocrew-cron` の `cron_secret_request`**（v0.7.2 の目録は `kirocrew-cron` を 8 ツール、`kirocrew-work` を 4 ツールとしていました）
- **自動承認の保持**: 自分で書いた `autoApprove` のリストが既定で保持されるようになりました（`mcp.honour_auto_approve`）。保持されたツールは Kiro Crew のツールゲートを通りません。詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#自動承認autoapproveの扱い-mcphonour_auto_approve) を参照してください（CHANGELOG.md v0.8.0節 616-621行）
- **Kiro Crew 自身のツールが Tool Search で遅延提示される**（kiro-cli 2.27.0 以上）: 同ページを参照してください（CHANGELOG.md v0.8.0節 666-669行）
- **Crew log が既定オン**: `kirocrew-crew-log` が読む Crew log は、設定なしで記録されます（`KIROCREW_CREW_LOG=0` で無効。CHANGELOG.md v0.8.0節 330-336行）
- **`browser` ツール**: 上記「[ブラウザのMCPツール](#ブラウザのmcpツール)」を参照してください
- **`pod_*` ツール**は、v0.8.0 以降の `mcp.md` の目録（`kirocrew-core` の「App bridges」）に載っています（`mcp.md` 1691-1693行）。CHANGELOG の記載は v0.7.0節（下記）です

出典: CHANGELOG.md v0.8.0節 310-336・616-621・666-669行（`99e6253`）。

## v0.7.0でのMCP関連の変更

- **管理対象サーバの一覧が7サーバに**（v0.6.0 タグの inventory 表は4サーバ。v0.8.0 で8サーバ）。`kirocrew-work`・`kirocrew-crew-log`・`kirocrew-panel` が加わりました。`kirocrew-crew-log` は読み取り専用で、v0.7.0〜v0.7.2 では Crew log は `KIROCREW_CREW_LOG` 有効時に記録されました（**既定オフ**。v0.8.0 から既定オン）（314-318行）。`kirocrew-work`・`kirocrew-panel` は仕様書（inventory 表）で確認したもので、CHANGELOG は説明していません
- **`update_message`**（Slackの既投稿メッセージを更新）（170-172行）
- **`pod_*` ツール**（**Dev Fleet アプリ有効時**、エージェントが worktree の pod を起動）（127-130行）
- **`chat_tag` ツール**（ボードタグ間のセッション移動。タグマネージャで設定した権限の範囲内）（410-414行）
- **`local_knowledge_search` を1つの名前空間に絞り込める**、および **`kirocrew knowledge stats`** でライブラリのソース数・ドキュメント数・アイテム数を表示（263-267行）。`kirocrew knowledge stats` の MCP twin は `knowledge_list_sources`（`architecture/mcp.md`。v0.7.2 では 1227行、v0.9.0 では 1596行）。既定 `limit=3`・`min_score=0.012` は変わりません（`modules/knowledge.md`。v0.7.2 では 483行、v0.9.0 では 102・504行）
- **スキルの発見方法**: CHANGELOG は `skills.max_triggered` の既定が0になり、エージェントが短い索引と `skill_search` でスキルを発見するようになったと記載しています（419-422行）。設定の詳細は [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md) を参照してください

出典: CHANGELOG.md v0.7.0節 127-130・170-172・263-267・314-318・410-414・419-422行（v0.7.2 タグのファイルの行番号、`c67c506`）。

**出典**（`local_knowledge_search` の既定値）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
（`limit + 1` 行が返ることがあり、ツールは再度切り詰めません。同ファイル504行）

## v0.3.0でのMCP関連の変更

サーバ管理・ツール提示に関する変更が入っています（概念面の詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md) を参照）。

- **プロセス共有の可否をプローブ**（サーバ単位の選択がグローバルスイッチを置き換え）
- **per-agent tool sets**（サーバを特定エージェントに割り当て）
- **Tool Searchの遅延提示の度合いを設定可能**
- **認証付きカスタムサーバ**（リモートMCPサーバ追加時にリクエストヘッダを指定可）

出典: CHANGELOG.md v0.3.0節 166・169・172・174行（`21584ea`）。

## 未確認事項

- ツールの完全な一覧: `mcp.md` は `kirocrew-core` の権威ある一覧を `kiro_crew.mcp_tools.build_tool_list()`（`src/` 側）と記述しており、本ページは `src/` を解析していないため、`mcp.md` が名前を挙げるツールだけを記載します。公式 `capabilities/mcp-tools` は管理対象サーバを 2 つ（`kirocrew-core`・`kirocrew-cron`）しか記述しません
- `local_knowledge_search` を名前空間で絞り込む引数名: CHANGELOG v0.7.0節（v0.9.0 のファイルでは 977行、v0.11.1 のファイルでは 1378行）は「scoped to one namespace」と記載しています。v0.9.0 の `modules/knowledge.md` 506行が記述する絞り込みは `source_id` のみで、名前空間を指定する引数は仕様書で確認できません。公式 `features/knowledge` は「Scope a search to one source or namespace」と書きますが、引数名はありません
- v0.7.2 の `mcp.md` の目録にあった `browse_outline`・`browse_search` は、v0.8.0 以降の `mcp.md` と全 docs・CHANGELOG に記述がなく、廃止か改名か、単に列挙から外れたのかを一次情報から確認できません（本ページでは扱いません）
- `pod_*` ツールの導入版: CHANGELOG は v0.7.0節で記載していますが、`mcp.md` の目録に載るのは v0.8.0 以降です
- 解消済み（v0.14.0 で4つの出典が11に一致）。旧記述: 管理対象サーバの数: v0.7.2 時点の食い違いは v0.9.0 で一致しましたが、v0.11.1 で再発し、v0.12.2 では `mcp.md` 本文（10サーバ）・同目録表と他の仕様書（11サーバ）・`mcp-shareability.md`（9サーバ）に分かれています（上記「[管理対象サーバ](#管理対象サーバ)」参照）
- `session_move_to_column`・`chat_session_pin_move` の個別の説明: v0.12.2 の `session-control.md` の表にも行がなく、`mcp.md` の目録に名前があるだけです
- `chat_folder_file_self` が v0.12.2 の目録から消えた理由、`work_dispatch`（`modules/session-control.md` 43行）が属するサーバ、`kirocrew-secrets` の本文の説明（`mcp.md` は目録表のみ）、CLI の `mcp-secrets` サブコマンドの記述（`modules/cli.md` に見つかりません）: 一次情報で確認できません

## 関連リンク

- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
- MCP統合の概念: [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md)
- Computer Use・ブラウザ: [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md)
