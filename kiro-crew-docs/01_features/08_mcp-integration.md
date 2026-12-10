# MCP統合

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://kiro.dev/docs/crew/capabilities/mcp-tools/>（Page updated 2026-11-11）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.14.0 での再検証・管理対象 MCP サーバ数の一致・ツール数）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/agent-mcp-and-skill-reach.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/enterprise-mcp-governance.md>、<https://kiro.dev/docs/crew/capabilities/mcp-tools/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）
**出典**（v0.14.1〜v0.14.3での変更）: <https://kiro.dev/docs/crew/capabilities/mcp-tools/>（Page updated 2026-12-07）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/adaptive-concurrency.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/acp-client.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

---

## 📑 このページの内容

- [MCP-firstの設計原則](#mcp-firstの設計原則)
- [管理対象のMCPサーバ](#管理対象のmcpサーバ)
- [設定ファイルの分離](#設定ファイルの分離)
- [マージの優先順位](#マージの優先順位)
- [v0.14.1〜v0.14.3での変更](#v0141v0143での変更)
- [v0.14.0での変更](#v0140での変更)
- [v0.12.2での変更](#v0122での変更)
- [v0.11.1での変更](#v0111での変更)
- [v0.9.0での変更](#v090での変更)
- [v0.8.0での変更](#v080での変更)
- [v0.7.0での変更](#v070での変更)
- [v0.3.0での変更](#v030での変更)
- [未確認事項](#未確認事項)

---

## MCP-firstの設計原則

**設計上の不変条件**: Kiro Crew はプロバイダのグローバル設定に書き込みません。`~/.kiro/settings/mcp.json` はユーザー所有で、Kiro Crew はこれを読むだけで決して変更しません。Kiro Crew 自身の追加は、完全に所有する per-agent ファイル `~/.kiro/agents/kirocrew.json` に入ります。これにより、Kiro Crew に紐づくツールがKiro Crew外の対話的なkiro-cliやKiro IDEセッションに漏れ出すことを防いでいます。

LLMが使う新機能は、Skillsのラッパーではなく**MCP Toolとして提供する**のが原則です（[07_agents-skills-steering.md](07_agents-skills-steering.md)参照）。「LLMツールの仕組み」としてMCPツールが**LLM向けの操作すべてに優先**されます。

## 管理対象のMCPサーバ

Gatewayが所有する管理対象サーバです（`agent._MANAGED_MCP_SERVERS`）。v0.12.2 の `architecture/mcp.md` は、「Managed servers」節の本文では**10サーバ**を挙げ（211-216行）、「Server and tool inventory」の目録表（2304-2319行）では `kirocrew-secrets` を加えた**11行**を挙げます。11 サーバの列挙は `architecture/agent-mcp-and-skill-reach.md` 58-66行（v0.12.2 で新設）と `guides/enterprise-mcp-governance.md` 106-110行にもあります。v0.11.1 の同ファイルは 10 サーバ（186-191行。常時有効 4・条件付き（gated）1・オプトイン 5）、v0.9.0 の同ファイルは 8 サーバ（常時有効 2）でした。`kirocrew-guide` と `kirocrew-mate` は v0.9.0 の仕様書にはなく、v0.10.0 タグの `mcp.md` で確認できます（CHANGELOG はこの 2 サーバを説明していません）。

| サーバ | 区分 | 役割 |
|-------|------|------|
| `kirocrew-core` | 常時有効 | `spawn_run`（サブエージェント起動）・`learn_add`（レッスン追加）・`task_run`（タスク実行）等。ブラウザの `browser` ツールもここにあります（下記） |
| `kirocrew-cron` | 常時有効 | cronスケジューリング関連ツール（9ツール） |
| `kirocrew-guide` | 常時有効 | ダッシュボードの設定や操作を案内・提案する 12 ツール（下記「[追加された 2 サーバ](#追加された-2-サーバkirocrew-guidekirocrew-mate)」） |
| `kirocrew-mate` | 常時有効 | 呼び出した Bot（v0.12.0 で Mate から改称）自身の記録を扱う 15 ツール（v0.14.0。v0.12.2 は 11）（同上） |
| `kirocrew-computer` | 条件付き（gated） | Computer Use（デスクトップGUI自動化）のシム。出典間で区分の書き方が異なります（下記の ⚠） |
| `kirocrew-dashboard` | オプトイン | チャットフォルダ（`chat_folder_*`）・ボードタグ（`chat_tag_*`）・他セッションの操作（`session_*`）。**42 ツール**（v0.14.0。v0.12.2 は 38、v0.11.1 は 37、v0.9.0 は 31。[04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md#管理対象サーバ)） |
| `kirocrew-work` | オプトイン | conductor と worker の作業台帳。v0.14.0 以降の目録は7ツール（`work_brief`・`work_report`・`work_ledger_read`・`work_ledger_rebuild`・`work_ask_record`・`work_ledger_record`・`accept_eval`。v0.14.3 の `mcp.md` 3143行）。本表は v0.14.0 対応時点でも、それ以前の5ツールを版の断りなく挙げていました |
| `kirocrew-crew-log` | オプトイン | セッションの Crew log の読み取り専用（`crew_log_*`） |
| `kirocrew-debug` | オプトイン | 動作中の Gateway に関する読み取り専用の 5 ツール（`debug_*`）。下記「[`kirocrew-debug`](#kirocrew-debug)」 |
| `kirocrew-panel` | オプトイン | `panel_publish`・`panel_templates` に加え、Bot が自分のダッシュボードページを書く `dashboard_*` の 9 ツール、計 11 ツール（v0.14.0。v0.12.2 は計 10、v0.9.0 は 2）。crew member の DM セッション用 |
| `kirocrew-secrets` | オプトイン（目録表・`agent-mcp-and-skill-reach.md` の記述）／割り当て制（`enterprise-mcp-governance.md` の記述） | `call_api_with_secret` の 1 ツール。エージェントが値を見ない Custom secret を使う API 書き込み。起動プロセスは `kirocrew mcp-secrets`（`mcp.md` 2319行）。本文の説明は `mcp.md` にはなく、目録表だけにある項目です |

「Bot」は v0.12.0 以降の UI と CHANGELOG の呼称です（v0.12.0 で Mate から改称。CHANGELOG.md v0.12.0節 194-198行）。v0.11.0〜v0.11.1 の UI は Mate、v0.10.0 以前は crewmate でした。公式ページは `capabilities/agents` が crewmate を使い、`bots/` ページ群が追加されています。仕様書（`mcp.md`）は本文で Mate／crewmate を使います。**MCP サーバ名 `kirocrew-mate`、ツール名、`kirocrew-mate-worker`（エージェント名）、コード識別子・設定キー・API パスは、改称後も crewmate／mate のままです**（`mcp.md` 2318行。CHANGELOG は識別子の扱いを書いていません）。本ページは以下、版ごとの呼称に合わせて書きます。

オプトインのサーバは、既定のエージェントには追加されません。`opt_in` の印が付いていて、エージェントの設定が `mcpServers` のエントリと `tools` の `@<server>` 参照を持つときだけ読み込まれます（v0.11.1 の `mcp.md` 3791-3796行。オプトインの数は、v0.11.1 の記述では 5、v0.12.2 の `agent-mcp-and-skill-reach.md` 58-66行の記述では `kirocrew-secrets` を加えた 6 です）。`kirocrew-panel` はセッション単位の `mcpServers` エントリとして付与され、Capabilities エディタや spec からは付与できません。運用者側の上限は `agent.crew_panel` です（v0.11.1 の同 2331-2338行）。一方 `kirocrew-guide` と `kirocrew-mate` は、常時送出され `opt_in` ではありません（v0.12.2 の `mcp.md` 2321-2354行付近）。

> **v0.14.0 で解消しました**: v0.14.0 は `architecture/mcp.md` 324行（本文「holds the eleven servers」。常時4・gated 1・オプトイン6）、`architecture/agent-mcp-and-skill-reach.md` 62-66行、`guides/enterprise-mcp-governance.md` 106行（「eleven servers」）、`modules/mcp-shareability.md` 339行（「All eleven managed servers」。v0.12.2 は44行で「All nine」）の4つがすべて **11** で一致します。以下は v0.12.2 までの食い違いの記録です。
>
> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。** 管理対象サーバの数について、v0.12.2 の出典は次のとおり分かれます。
>
> - **10 サーバ**: `architecture/mcp.md` 211-216行（本文。`kirocrew-secrets` を含めない）
> - **11 サーバ**: `architecture/mcp.md` 2304-2319行（目録表）、`architecture/agent-mcp-and-skill-reach.md` 58-66行（`kirocrew-secrets` を `opt_in` に含める）、`guides/enterprise-mcp-governance.md` 106-110行（「eleven servers」。常時送出 5・割り当て制 6）
> - **9 サーバ**: `modules/mcp-shareability.md` 44行（「All nine managed servers」。`kirocrew-mate`・`kirocrew-secrets` を挙げない。前回版と同文）
>
> `design-notes/mcp-stub-decoupling.md` の `MANAGED_STUB_FOLLOWERS` の記述は `kirocrew-mate` を含みます。
>
> `kirocrew-computer` の区分も出典で異なります。`mcp.md` 212-213行は「the gated `kirocrew-computer`」と書き、`enterprise-mcp-governance.md` 113-119行は「Always emitted, on every install」の表に置いて「inert unless separately enabled, but still filtered」と添えます。
>
> 以前の本ページは、v0.7.2 時点の食い違い（3／7サーバ）が v0.9.0 で 8 サーバに一致して解消したと記載していました。その解消は v0.11.1 以降では成り立ちません。

**出典**（管理対象サーバ）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。211-216・2304-2319行。v0.11.1 の記述は commit `fe6f5be` の 186-191・1799-1815・2331-2338・3791-3796行）
**出典**（11サーバの記述）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/agent-mcp-and-skill-reach.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。58-66行）
**出典**（11サーバの記述）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/enterprise-mcp-governance.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。106-132行）
**出典**（9サーバの記述）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/mcp-shareability.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。44行）
**出典**（`kirocrew-work` の conductor/worker の分担）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/reference/ledger-conductor-sequence.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。7行）

公式 `capabilities/mcp-tools`（Page updated 2026-11-11。v0.14.3 の固定時点の 2026-12-07 の版の25-34行も同じ）は、管理対象サーバのうち常時有効の 2 つ（`kirocrew-core`・`kirocrew-cron`）だけを記述しています（「Built-in servers」節）。公式は、仕様書が常時有効に加える `kirocrew-guide`・`kirocrew-mate` と、条件付き・オプトインのサーバに触れていません。

### 追加された 2 サーバ（`kirocrew-guide`・`kirocrew-mate`）

- **`kirocrew-guide`**: 12 ツール（`guide_list_actions`・`guide_start`・`guide_status`・`guide_cancel`・`list_change_kinds`・`find_setting`・`get_member_capabilities`・`diagnose_settings`・`propose_change`・`get_change_status`・`search_docs`・`find_ui`）。既定の `kirocrew` テンプレート、そこから作る Bot（v0.11.1 以前は Mate）、worker、ダッシュボードの全セッションに載ります。conductor とバックグラウンド系テンプレート（knowledge・research・heartbeat）には載りません。エントリは `autoApprove` を持たず、`agent._GUIDE_AUTO_GRANTS` の 12 ツールだけが `allowedTools` の完全一致の許可になります。ガバナンスの上限が拒否した許可は外れ、その場合は利用者に確認します。後からサーバに足したツールは許可に入らず、確認を求めます（v0.12.2 の `mcp.md` 2321-2354行。v0.11.1 では 1817-1850行）
- **`kirocrew-mate`**: 11 ツール（`update_self`・`set_model`・`set_approval_mode`・`find_capabilities`・`request_capabilities`・`goal_read`・`set_goal`・`set_key_results`・`key_result_progress`・`save_goal_report`・`save_notes`）。同じ spec に同じ条件（常時送出、`autoApprove` なし）で載り、呼び出した Bot（v0.11.1 以前の呼称は Mate）自身にだけ作用します。名前を渡して別の Bot を指定することはできません（v0.12.2 の `mcp.md` 2350行付近。v0.11.1 では 1851-1900行付近）。ツール名は v0.11.1 と同じです

どちらも CHANGELOG に説明がなく、`mcp.md` の目録と本文にだけある項目です。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。2302-2354行。v0.11.1 の記述は commit `fe6f5be` の 1799-1815・1817-1900行）

### Crew log

`kirocrew-crew-log` が読む Crew log（セッションごとの追記専用ログ）は、**v0.8.0 以降、設定なしで記録されます（既定オン）**。Gateway を起動する前に `KIROCREW_CREW_LOG=0` を設定すると無効になります。`0`・`false`・`no`・`off` が無効で、認識できない値も無効として扱われ、その旨が 1 回ログに記録されます（`modules/crew-log-core.md` 160-165行・`modules/crew-log-emitter.md` 32-35行・CHANGELOG.md v0.8.0節 330-336行。公式 `configuration/`・`chat/sessions/` も同じ）。会話を削除またはゴミ箱へ移すと、その会話の Crew log も一緒に削除されます（CHANGELOG.md v0.8.0節 333-334行）。

v0.7.0〜v0.7.2 では既定オフで、`crew-log-core.md`（v0.7.2 の 145行）は形式を **PRE-RELEASE**（変更される可能性あり）と明記していました。v0.9.0 の同ファイルに PRE-RELEASE の注記はなく、追加フィールドは加算的で、既存型の形を変える変更には移行を付ける、という互換規則を記述しています。

ツールの一覧は [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md) を参照してください。

### ブラウザ

ブラウザ操作は、専用の MCP サーバではなく、`kirocrew-core` の**単一のツール `browser`** です。v0.12.0 でブラウザの実装が差し替わりました。エージェントは Browser Harness（Chromium 系ブラウザを CDP で動かすドライバ）で閲覧し、ゲートウェイが常駐デーモンを持って、ページをチャットのライブカードにストリームします。`browser` ツールの名前・ガバナンス確認・URL ゲートは変わらず、背後だけが変わりました（`modules/browser.md` 3-18行）。`op` は **15 種**です（同 919-926行）。

- v0.11.1 までの 11 種: `navigate`・`snapshot`・`click`・`type`・`press_key`・`hover`・`select_option`・`screenshot`・`wait_for`・`back`・`console`
- v0.12.2 で加わった 4 種: `drag`・`scroll`・`tabs`・`reflex`。`reflex` は、オフのときは `not_available` を返します（同 995-1004行）

`navigate` が自動で扱うのは公開 HTTP(S) だけです。localhost・ループバック・プライベート／リンクローカルの IP は拒否されます。**例外**として、運営者が `dashboard.browser_local_origins` に書いたループバックの `host:port` に一致する `navigate` は扱われます（Gateway 自身のポートは対象外。同 919-926行）。公式 `features/browser`（Page updated 2026-11-07）は、この一覧を **Settings → Browser → More** で編集すると書きます。公式は、エージェントが 1 つの実ブラウザを使い、チャットにライブ表示すると説明しています。

**v0.12.0 で廃止されたもの**: `dashboard.use_builtin_browser` と `dashboard.browser_view_port` は設定のフィールドではなくなりました。`config.json` に残っていると警告を 1 回ログに出し、次の保存で消えます。`PUT /api/dashboard/config` は `use_builtin_browser` を受け付けません（`modules/browser.md` 1343-1352行）。CHANGELOG v0.12.0節 212行は「Settings > Browser controls which browser is used, the live view and its quality, and recording, and the old browser tool is gone」と記載しています。

**v0.11.1 以前**は、デスクトップアプリで Browser パネルがセッションに接続されている間、パネルのネイティブな Chromium を操作し、パネルが無い場合と `dashboard.use_builtin_browser`（既定 `true`）をオフにした場合は `playwright-cli`（シェル）への切り替えを案内していました（v0.11.1 の `modules/browser.md` 3-14・96-102・118-146行）。

ブラウザの利用者向けの詳細は [13_computer-and-browser.md](13_computer-and-browser.md) を参照してください。

v0.7.2 以前の `browser.md` は「ブラウザは MCP サーバではなくシェル機能」と記述しており、本サイトも以前そのように記載していました（v0.8.0 タグの `browser.md` は既に単一の MCP ツールと記述）。詳細は [13_computer-and-browser.md](13_computer-and-browser.md) を参照してください。

**出典**（Crew log）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-log-core.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（ブラウザ）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。3-18・919-926・995-1004・1343-1352行）
**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）
出典: CHANGELOG.md v0.12.0節 212行（`b659923`）

`architecture/mcp.md` の「Managed servers」節（v0.12.2 では 209 行から。v0.11.1 では 184 行から。v0.9.0 では 144-165行）は、管理対象サーバの各エントリが再構築のたびに `_refresh_dynamic_fields()` によって `command`/`args` を書き換えられると記述しています。

## 設定ファイルの分離

| ファイル | 所有者 | 用途 | 読み込み元 |
|---------|-------|------|-----------|
| `~/.kiro/agents/kirocrew.json` | Kiro Crew Gateway（`agent.rebuild_agent_config`） | レンダリングされたKiroエージェント（モデル＋ツール＋マージ済み`mcpServers`） | kiro-cli（`kirocrew`エージェントとして起動時） |
| `~/.kiro/settings/mcp.json` | ユーザー | KiroのグローバルMCPサーバ | 全エージェントのkiro-cli。レンダリング時にKiro Crewのエージェントファイルにマージ |
| `~/.kiro/crew/mcp.json` | ユーザー（ダッシュボードのMCPパネル経由） | Kiro Crew固有の追加・サーバ単位のツール無効化 | Kiro Crew Gatewayのみ |

どの MCP 設定ファイルも JSONC（コメントと末尾カンマを許容）として読まれます。ダッシュボードの MCP パネルは素の JSON で書くため、コメントを含むファイルへの保存は拒否されます（[v0.11.1での変更](#v0111での変更)）。

`rebuild_agent_config()` は**厳密に1つのファイル** `~/.kiro/agents/kirocrew.json` のみを書きます。第2のエージェントファイルはありません。provider は ACP のみで、kiro-cli 以外の ACP ハーネスは別のエージェントファイルではなく、投影された設定を受け取ります（`mcp.md` 46-50行。v0.9.0 では 34-39行。v0.7.2 の同ファイルは「no agent-file renderer for any other provider: Kiro Crew is KiroACP-only」と記述）。

## マージの優先順位

`rebuild_agent_config()` が `~/.kiro/agents/kirocrew.json` を組み立てるときの順序です（v0.12.2 の `mcp.md` 72-125行。v0.11.1 では 72-118行、v0.9.0 では 63-106行）。`clean=False` のとき、既存の `kirocrew.json` がマージの**ベース**になり、ユーザーが調整したサーバ（`autoApprove` の編集・手編集・`kiro-cli mcp add --agent kirocrew` で追加したサーバ）が残ります。そのベースに次を順に適用します。

1. **App 由来のサーバ**（`{app}:{server}` のキー）を**代入**します（`setdefault` ではありません）。マニフェストが正であり、再構築のたびに導出し直すため、前回の再構築のエントリを残すと、今回取り除いた `autoApprove` の付与が残ってしまうからです
2. `~/.kiro/settings/mcp.json`（Kiroグローバル）: 無い名前は追加します。**前回の再構築が残した名前**は reconcile され、ソースが持つ `timeout`・`disabled` が上書きされ、ソースが取り除いたキーは削除されます。stdio エントリの `command`・`args`・`env` は 1 組として扱われます。ソースがエントリの既に動かしているのと同じプログラムを指すとき（解決済みの `/…/bin/npx` はソースの素の `npx` と同一視されます）は、解決済みの command を保ち、ソースの `args`・`env` を渡します。**プログラムが変わったソースは、その command も書き込まれ**、置き換えられた組は**最後の解決候補**になります。新しい command がこのホストで解決できないときは、古い command と古い `args`・`env` を保ち、警告をログに書きます（サーバは落としません）。例外として、provenance record を持つエントリと、`~/.kiro/crew/mcp.json` が command を宣言しているエントリは command を切り替えません。`extra_mcp_servers()` が名前を供給するエントリは command の組を保ち、`timeout` と `disabled` だけを reconcile します（v0.12.2 の `mcp.md` 92-108行）。
   v0.11.1 以前の記述は、プログラムが変わったソースの `env` を古い command には貸さず、旧 command／args／env の組をそのまま保つというものでした（v0.11.1 の `mcp.md` 86-100行）。`autoApprove` を含む他のキーはユーザーのものとして残ります
3. seam経由のプロバイダグローバル（このビルドでは空）。手順 1・2 が既に確保した名前には触れません
4. `~/.kiro/crew/mcp.json` を既存エントリへの `update()` でマージします（Kiro Crewの `command`/`args`/`env` が勝ち、ユーザー設定の `autoApprove` 等は保持されます）

管理対象サーバは各マージループの対象外です。`command`/`args` は `_refresh_dynamic_fields()` が設定し、古いグローバルエントリで上書きされないようにします。Kiroグローバルはseam経由のプロバイダグローバルより優先されます（Kiro CrewがKiro CLI専用のため）。

> **以前の記述の訂正**: 本ページは以前、手順 2・3 を `setdefault` でマージすると記載していました。これは v0.3.0（`21584ea`）・v0.4.1・v0.6.0 の各タグの `architecture/mcp.md` の記述に基づくものです。**v0.7.0 タグ以降の同ファイルは上記の記述**（App 由来サーバの代入、reconcile）に変わっています。変更の理由は CHANGELOG に説明がありません。

コマンドが解決できないときは、同じサーバを他のソースから優先順に再試行します（kirocrew → kiro-global → provider-global → 手順 2 で置き換えられた組。v0.11.1 以前は最後の候補がありませんでした）。別のソースへ切り替えた場合は、そのソースの `command`・`args`・`env` を**ひとまとまり**で採用します（v0.12.2 の `mcp.md` 121-126行付近。v0.11.1 では 114-118行付近、v0.9.0 では 97-106行）。

### `includeMcpJson` は固定

Kiro Crew は、自身が管理する全エージェント（主エージェント・生成されたすべてのエージェント spec・記録されたすべての fork・App エージェント）で `includeMcpJson` を `false` に**固定**します（v0.12.2 の `mcp.md` 164-208行。v0.11.1 では 139-183行。v0.9.0 の本ページは「主エージェントと App エージェント」と書いており、fork と生成 spec への固定は v0.11.1 の記述です。詳細は [v0.11.1での変更](#v0111での変更)）。Gatewayが既にKiroグローバルをエージェントファイルにマージしているため、`true` にするとkiro-cliがセッション開始時にグローバルを二重にマージし、重複エントリや古いパスによる新しいパスの上書きが発生します。Kiro Crew の管理外の kiro-cli エージェントは、kiro-cli 自身の既定のままです。v0.7.2 以前の本ページは「`includeMcpJson: false` が既定」と記載していました。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。72-125・164-208行。36-50行は v0.11.1 の記述: commit `fe6f5be`）

## v0.14.1〜v0.14.3での変更

v0.14.1〜v0.14.3 の CHANGELOG（3版とも `### Notable fixes` だけで、`Before you upgrade` 節はありません）と、v0.14.3 の仕様書・公式ページで確認できた変更です。管理対象サーバ数（11）とツールの目録（`mcp.md` 3139-3149行。v0.14.0 と同じ内容）は変わっていません。

- **1つのサーバーの失敗で、全体の同時起動数を下げなくなりました（v0.14.3）**: 起動に失敗し続ける1つの MCP サーバー、または起動にエラーで答えるサーバー（期限切れのサインインなど）が、すべてのエージェントの MCP サーバーの同時起動数を下げなくなりました。アイドルのマシンに「Under load: new agents start 1 at a time」が出なくなりました（CHANGELOG 0.14.3節 17行）。`adaptive-concurrency.md` 88-107行は、ゲートを下げるのは失敗・遅い起動の出どころが異なるサーバーの数が `slow_keys`（2）に達したときだけで、`initialize` にエラーで答えたバックエンドは `refused` に数えられ、ゲートの根拠にならないと記述しています
- **KAS のチャットとサーバー（v0.14.2）**: Kiro のエージェントエンジン（KAS）で、同じエージェントの前のチャットが起動に失敗したサーバーを、後のチャットが次のターンで再試行します。メッセージを送る前に接続していたサーバーを「起動中」と言わなくなりました。kiro-cli が作る、Kiro Crew 自身のエージェントファイルの番号付きバックアップを Kiro Crew が消すため、数万件のバックアップですべての MCP サーバーが起動しなくなることがなくなりました（CHANGELOG 0.14.2節 29行）。この3点に対応する仕様書の行は特定していません
- **KAS の新しいチャットの起動と MCP gateway daemon（v0.14.1）**: KAS の新しいチャットは、スリープしていた時間を数えず、MCP の起動キューが進んでいる間は長く待ち、`waitForReady` の付いたサーバーを他より先に起動します。MCP gateway daemon が再起動を繰り返さなくなり、daemon が再起動してもチャットは Kiro Crew 自身のツールを保ちます。platform profile が enterprise のホストで、対象の外部 stdio MCP サーバーが再びチャット間で共有されます（CHANGELOG 0.14.1節 53行）。`acp-client.md` 3401-3413行は `waitForReady` のサーバーの扱いを、同 3931-3960行は daemon の spawn gate の動きで待ちを延ばすことと、スリープした時間を数えないことを記述しています
- **仕様書の差分にだけある項目**（CHANGELOG・Release 本文に説明はありません）: `mcp.json` の digest が起動ごとの環境変数の nonce の値を含めなくなりました（`mcp.md` 1501-1507行）。サーバーを宣言するファイルだけが変わり起動内容が同じときは、broker を再起動せずオーバーレイを書き換えます（`mcp-shareability.md` 527-537行）

### 公式 `capabilities/mcp-tools/` の更新（Page updated 2026-12-07）

v0.14.0 の固定時点（Page updated 2026-11-18）の版と比べると、「Sharing MCP servers across chats」節（103-133行）が加わりました。1-102行は同じ内容で、それより後の行は32行ずれました（「Stop asking for one tool」節は 2026-11-18 の版の103行以降から 135行以降へ）。

- **共有の既定**: 0.14.0 以降は共有が**既定でオン**で、対象のローカルの stdio サーバーは Gateway の起動時に共有されます。以前の版ではオフで、共有をオフにしていたインストールは更新後もオフのままです（107行）
- **Sharing のビュー**: サーバーごとの **Share** のスイッチ・**Details**・**State**（shared・direct・Can't share・Paused の3種）。スイッチの変更は次の Gateway の再起動で効きます（111-122行）
- **Pre-install npm servers**: Share がオンの `npx`（または `npm exec`）のサーバーを事前にインストールします。版を固定していないサーバーは `mcp_gateway.resolve_once_refresh_hours`（既定 24）ごとに新しい版を確かめます（124行）
- **共有を全体でオフにする**: `mcp_gateway.enabled` を `false` にして `kirocrew restart`。サーバーごとの選択は残ります（126-133行）
- **Always allow を拒否する場合**: 毎回確認する設定のサーバー、このコンピュータのローカル設定ファイルが管理する設定、Kiro Crew 自身のツールでは、トグルが拒否されます（139行）

## v0.14.0での変更

v0.13.0・v0.14.0 の CHANGELOG（`Before you upgrade` 節はありません）と、v0.14.0 の仕様書・公式ページで確認できた変更です。

- **管理対象サーバ数は 11 で一致しました**: 上の「管理対象のMCPサーバ」の ⚠ は、v0.14.0 で解消しました（4つの出典が11）。区分の書き方の差は継続しています（`mcp.md` 326行は `kirocrew-computer` を gated、`enterprise-mcp-governance.md` 108-123行は「Emitted for every agent」の表に置き、Computer Use をオンにするまで spec には入らないと添える）
- **ツール数の更新**（`mcp.md` 3124-3134行の目録）: `kirocrew-dashboard` 42（追加 `session_queue`・`session_run_queued`・`session_set_note`・`work_dispatch`）、`kirocrew-work` 7（追加 `work_ask_record`・`accept_eval`）、`kirocrew-panel` 11（追加 `dashboard_save`）、`kirocrew-mate` 15（追加 `set_check_ins`・`offer_dashboard_page`・`memory_list`・`propose_memory_changes`）。`kirocrew-guide` 12・`kirocrew-cron` 9・`kirocrew-computer` 11・`kirocrew-crew-log` 3・`kirocrew-debug` 5・`kirocrew-secrets` 1 は変わりません。`kirocrew-core` の権威ある一覧は `build_tool_list()`（`src/` 側）で、本サイトは解析していません。`chat_folder_file_self` は v0.14.0 の目録にも無く、理由の記述も見つかっていません（未確認）。`work_dispatch` は v0.14.0 の目録で `kirocrew-dashboard` の行に載ります
- **画面の導線**: 公式 `capabilities/mcp-tools/`（15行。Page updated 2026-11-18）は「0.13.0 以降は **Customize → MCP Servers**、それ以前は Agent Capabilities → Integrations (MCP)」と記述します（CHANGELOG 0.13.0節 388行）。0.13.0 以降は各ツールに **Always allow** のトグルがあります（公式 105行（Page updated 2026-11-18 の版。2026-12-07 の版では137行）・CHANGELOG 0.13.0節 391行）。仕様書 `mcp.md` 1284行は「The Connections page's MCP panel」のままで、仕様書内の呼び名の差は残ります
- **共有 MCP サーバー**: `mcp_gateway.enabled`（Share MCP Backends）の既定が、CHANGELOG 0.14.0節 139-141行（v0.14.0 タグの行番号。v0.14.3 タグでは199行）では v0.14.0 の変更として「既定オン」と記述されています。すでに共有をオフにしていた環境はオフのままです。v0.14.3 の固定時点の公式 `capabilities/mcp-tools/`（Page updated 2026-12-07）107行と公式 `configuration/` 117行も、0.14.0 以降の既定オンを記述しています。

  > ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。** `config.md` 948行は同じ設定の `false -> true` の変更を「0.15.0」と記述しています。CHANGELOG と公式（v0.14.3 の固定時点）は v0.14.0、仕様書は 0.15.0 と、変更の版が異なります（`config.md` は v0.14.3 でも同じ記述です）。
- **プローブ失敗の隔離**: `mcp-probe-quarantine.md` 30行は、除外は時間ではなく変更で解除されると記述します。起動内容が変わったとき、`POST /api/mcp/quarantine/clear` が記録を消したときなどです。しきい値の既定値は、v0.14.0 でも `mcp-probe-quarantine.md`・`config.md` に値が見つかっていません（未確認）
- `mcp.honour_auto_approve` の食い違いは継続しています（公式 `configuration/` 116行は既定 `true`・再起動が必要、`config.md` 2255行・`mcp.md` 582行の記述は異なります）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.2での変更

v0.11.2・v0.12.0・v0.12.1・v0.12.2 の変更のうち、本ページの範囲のものです。CHANGELOG（v0.12.0節）に説明があるものは行を示します。v0.11.2 の CHANGELOG 版節は v0.12.x タグにないため、v0.11.2 の記述は Release 本文が出典です。**それ以外は v0.12.2 タグの仕様書で確認したもので、CHANGELOG・Release 本文は説明していません**。

### Google Workspace の接続（v0.12.0）

- Connections ページに Gmail・Google Drive・Calendar・Sheets・Docs・Slides の 6 カードが加わりました。各カードは、自分の Google Cloud プロジェクトの OAuth クライアントで Google のリモート Workspace MCP サーバに接続します（CHANGELOG.md v0.12.0節 222行）
- 公式 `capabilities/mcp-tools`（Page updated 2026-11-11）は、「Kiro Crew 0.12.0 or later」でこの 6 カードが使えると書きます。クライアントを Settings → OAuth Apps に保存するまで、カードは「Needs configuration」です。リダイレクト URI は 127.0.0.1 の固定ポートで、カードごとに異なります（Gmail 48104、Drive 48103、Calendar 48105、Sheets 48109、Docs 48110、Slides 48111）。要求するスコープは読み取り専用です。Google の Workspace MCP サーバは Developer Preview と公式は書きます

### リモート MCP のサインインと `agent.kas_persist_mcp_sign_in`

- 既定の KAS バックエンドで、Atlassian・Notion・Figma などのリモート MCP のサインインはセッション間で保たれます。`agent.kas_persist_mcp_sign_in` をオフにすると保たれません（CHANGELOG.md v0.12.0節 223行。既定の変更は v0.11.2 で、v0.11.2 タグの `modules/config.md` 710行に台帳行があります）。v0.11.2 の Release 本文も「A remote MCP sign-in is kept across sessions by default」と書きます
- **既定値が変わりました**。v0.11.0〜v0.11.1 の既定はオフでした。`modules/config.md` 729行は、このキーを false → true の採用（`adopts`）として記録し、採用後に false へ戻した値はオプトアウトとして保たれると書きます

### Developer Mode の廃止と MCP Management の場所（v0.12.0）

- Developer Mode は廃止され、Settings > Developer は常に Feature Previews・Logs などを表示します。MCP Management は Connections ページの MCP Servers の一覧の下にあります（CHANGELOG.md v0.12.0節 232行）。`mcp.md` 1295行は「Customize → Connections → MCP Servers（MCP Management, reachable without developer mode）」と書きます（v0.11.1 の同箇所は「Developer → MCP Management (shown with developer mode on)」）

### `autoApprove` の許可の与え方

- kiro-cli には `autoApprove` のフィールドがなく、キーは無視されます。保持された verb のツールに許可を与えるのは、エージェントの**スキルビュー**（kiro-cli が実行する spec のコピーで、spawn のたびに作り直される）です。スキルビューは保持された各 verb を `@server/tool` として `allowedTools` に載せます。ユーザー自身のカスタムエージェントも対象で、spec ファイルは書かないため、verb を外せば許可も消えます（`mcp.md` 225-236行）
- `agent.native_skill_projection` がオフのとき、ビューを作れなかったとき、Kiro Crew の外で動かす `kiro-cli` では、許可は付かず確認を求めます（同）
- KAS ではキーの投影が落とされ、同じ 2 つのフィルタを通る `@server/tool` が `allowedTools` の入力に入ります。スキルビューも同じフィルタを使うため、2 つのランタイムは同じツールを許可します（`mcp.md` 250-258行）

### `request_server`: チャット中に MCP サーバを依頼する

- どのエージェントテンプレートのセッションも、`kirocrew-core` の `request_server` で、持っていない MCP サーバを依頼できます。ユーザーが `template.mcp_server` の変更カードを 1 枚承認すると、サーバはテンプレートの追加記録（`template_mcp_additions`）に書かれ、spec ファイルには書かれません（`mcp.md` 3153-3190行。同 3002-3003行）
- エージェントが渡すのはサーバ名とソース（`gateway` または `registry`）などだけで、起動コマンドや URL は渡せません。env・ヘッダ・認証情報の引数を持つゲートウェイのサーバは `carries_settings` で拒否され、MCP ページから追加します（同）
- サブエージェント・スケジュール／ワークフローのスロット・メッセージングチャネルのターン・ユーザーが送っていないターンからの依頼は拒否されます（同）。Bot（v0.11.1 以前は Mate）は従来どおり `request_capabilities` を使います
- CHANGELOG はこの機能を説明していません

### エージェントごとの MCP サーバの到達範囲

- Ultra Mode の conductor には、MCP ページで追加したサーバは届きません。worker は既定の `kirocrew` エージェントと同じ構成で、追加したサーバが届きます。Bot の conductor にも届かず、Bot の worker には、その Bot に追加したときだけ届きます（`architecture/agent-mcp-and-skill-reach.md` 表。v0.12.2 で新設）
- CHANGELOG はこの整理を説明していません

### エンタープライズの管理者レジストリ

- 管理者レジストリのフィルタは、11 サーバのすべてに適用されます。レジストリに載らないサーバは、付与されたエージェントでも使えなくなります（`guides/enterprise-mcp-governance.md` 106-132行）
- 管理者レジストリを適用できないサインイン（Builder ID・個人アカウントなど）で、他の確認も曖昧でないときに限り、`kirocrew-core` と `kirocrew-cron` はマーカーなしで書かれます（`mcp.md` 340-348行付近、`enterprise-mcp-governance.md` 84-92行）

### その他

- ユーザーの MCP サーバのうち名前にコロンを含むものは、アプリ由来と判定されない限り、デフォルトエージェントの spec に残ります（CHANGELOG.md v0.12.2節 21行・`mcp.md` 386-390行付近）
- v0.11.2: 解析できないグローバル `mcp.json` は置き換えずに拒否され、UTF-8 でないファイルは、他のサーバを隠さずにスキップされます（v0.11.2 の Release 本文）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/enterprise-mcp-governance.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**: <https://kiro.dev/docs/crew/capabilities/mcp-tools/>（Page updated 2026-11-11）
出典: CHANGELOG.md v0.12.0節 222-223・232行、v0.12.2節 21行（`b659923`）。v0.11.2 の記述は GitHub Release v0.11.2 の本文（commit `31ee6e4`）

## v0.11.1での変更

v0.10.0・v0.11.0・v0.11.1 の 3 版の変更のうち、本ページの範囲のものです。CHANGELOG に説明があるものは行を示します。**それ以外は v0.11.1 タグの仕様書で確認したもので、CHANGELOG・Release 本文は説明していません**（v0.9.0 の仕様書に記述がなく v0.10.0 タグ以降で確認できるものは、その旨を示します）。

### 運営者が確認を求めるサーバ: `hooks.confirm_tools`

- `config.json` の `hooks.confirm_tools` に、ツールのパターン（`@server`・`@server/tool*`・`Running: @server/*`、またはエージェントの spec が許可するすべての MCP サーバを指す `*`）を書くと、一致したサーバの静的な許可（`allowedTools`・`autoApprove`）は書かれなくなります。そのサーバの呼び出しは毎回 PreToolUse ゲートに届きます（`mcp.md` 418-475行）
- ゲートでは `confirm_tools` の一致が `auto_approve_tools` の許可に勝ちます。読み取り専用の分類は、確認対象の MCP 呼び出しを確定しません。Trust モード・YOLO モードは、利用者が指示したとおりに従来どおり承認します（同）
- 組み込み App のエージェントが自分の App 用サーバを呼ぶ場合は、ゲートの `app-own-server` 層が先に承認するため、`*` は届きません（同）
- スキーマ上 `restart=True` のキーで、変更後は Gateway の再起動（またはサーバの次の有効化）で許可が取り下げられます。キーが未設定なら従来どおりです（同）
- 設定ファイルが読めないなど一覧が不明のとき、静的な書き込み側はすべての MCP の許可を保留し、ゲート側も `auto_approve_tools` の許可を保留します（フェイルクローズ）。どのファイルにもキー名がなければ、キー未設定と同じ動作です（同）
- v0.9.0 の仕様書に記述がなく、v0.10.0 タグの `mcp.md` で確認できます

### KAS での MCP

- **MCP サーバからの elicitation**（確認・短いフォーム・リンクなど、人の応答を求める要求）に応答します。要求はカードとして利用者に提示され、人が応答できないセッションは辞退します（CHANGELOG.md v0.11.0節 496-499行（v0.11.1 のタグでは 158-161行）、`architecture/mcp.md` 950-960行（v0.11.1 では 796-806行））
- **MCP の変更を生きているセッションにその場で適用**します。チャット全体のリセットはありません。KAS は `session/close` → 同じセッションの `session/load` → `session/set_mode` で新しい MCP の一覧を渡し直します（同、`mcp.md` 913-936行）
- **`agent.kas_persist_mcp_sign_in`**（v0.11.1 では既定オフ。v0.11.2 以降は既定でサインインを保つ。[v0.12.2での変更](#v0122での変更)）で、リモート MCP のサインインをセッション間で保ちます（CHANGELOG.md v0.11.0節 496-499行（v0.11.1 のタグでは 158-161行））
- **`autoApprove`**: KAS ではキーに席がなく、投影が落とします。`mcp.honour_auto_approve` で保持された verb のうちリテラルな単一ツール名のものは `@server/tool` の形で `allowedTools` の入力に入り、他の許可と同じ上限と PreToolUse フックの保留を受けます。リテラルな単一ツール名でない verb は確認を求めます（`mcp.md` 218-224行。CHANGELOG に説明なし）。v0.12.2 の記述は両ランタイムで同じツールが許可されるというものです（`mcp.md` 250-258行。[v0.12.2での変更](#v0122での変更)）
- **Tool Search**: KAS はトグルとしきい値を無視し、`toolSearch.neverDefer` に載らない MCP ツールをすべて遅延提示します。`tools` に `tool_search` の許可がないエージェントには、各 MCP ツールを `<server>::<tool>` として `neverDefer` に送ります（`mcp.md` 3768-3786行。CHANGELOG に説明なし。kiro-cli 2.27.0 以上の記述は変わりません）

### プローブと共有 MCP バックエンド

- **リモート（HTTP）サーバのプローブは SSRF 検査を受けます**。URL は `link_unfurl.vet_unfurl_url` で検査され、リンクローカルやクラウドメタデータ（`fd00:ec2::254` を含む）に解決される URL は POST の前に拒否されます。接続は検査済みアドレスに固定され、リダイレクトは追わずステータスと行き先（スキーム・ホスト・ポート・パス）として報告します。`allow_any_port`・`allow_private` で、設定したエンドポイントに合わせてオプトインできます（`mcp.md` 516-540行、CHANGELOG.md v0.11.0節 557-563行（v0.11.1 のタグでは 219-225行）の「a remote MCP probe URL is vetted for SSRF」）
- **同じプロセスを起動する名前は 1 つずつプローブ**されます。`_spawn_fingerprint`（command と args。env は含めない）ごとに直列化し、別のキーの行は並列のままです。遅いサーバに多数の名前があると、1 回のプローブが最大 *n* 回分かかります。起動時のゲートは `mcp_probe_timeout_secs + 15` 秒待ってからセッションを始めます（`mcp.md` 545-563行）
- **共有バックエンドの `PoolKey` の次元は 6 つ**です（`server_name`・`command_args_hash`・`effective_env_hash`・`work_dir`・`binary_version`・`os_uid`）。v0.9.0 の仕様書は 8 次元で、`agent_name` が含まれていました。現在は `agent_name` が次元ではなく、同じ宣言のサーバを持つ 2 つのエージェントは同じプロセスを共有します（`mcp.md` 1136-1150行。v0.9.0 は 888行以降）
- **管理対象サーバの stub 追従**: `kirocrew-core` が stub の名簿にあるとき、`kirocrew-guide`・`-mate`・`-panel`・`-dashboard`・`-work`・`-crew-log`・`-debug` も追従して共有バックエンド 1 つになります（`MANAGED_STUB_FOLLOWERS`）。`kirocrew-computer` と `kirocrew-cron` は追従しません。MCP Management で個別にオフにでき、その選択は上書きとして保たれます（`mcp.md` 990-1002行）
- **stub の起動承認**: MCP Management の `stub: true` は、画面が `GET /api/mcp-gateway/servers/launch` で読んだ起動内容（`expected_launch`）に対する compare-and-set です。トークンがないと 409 `expected_launch_required`、表示後に内容が変わると 409 `launch_changed_since_display` で拒否され、承認はその起動内容に限られます（`mcp.md` 1048-1064行）
- **bare registry pointer**: `"type": "registry"` で `command` も `url` も持たないユーザーのエントリ（Kiro IDE・kiro-cli がカタログからインストールしたときに書く形）は、生成される spec にそのまま写されます。ダッシュボードでは「Not verified」のバッジで表示され、`kiro-cli mcp list` を案内します（`mcp.md` 305-322行）

### 設定とツールポリシー

- **`dashboard.browser_local_origins`**: 運営者が書くループバックの正確なオリジン（`localhost`・`127.0.0.1`・`[::1]` にポート必須。`localhost` にポート番号を付けた形式）の一覧です。一致する `navigate` は自動で扱われます。Gateway 自身の API ポートは列挙しても拒否されます。エージェントは一覧を拡張できません（`config.json` はサンドボックス内で読み取り専用で、`PUT /api/dashboard/config` はこのキーを受けません）。運営者が `kirocrew config set` かファイルの編集で設定します。残るリスクとして、一覧のページを開いた後の `click`・`back` はそのページのリンクに従います（`modules/browser.md` 118-146行）
- **ツールポリシーは Kiro Crew 自身のサーバだけに適用**されます。`mcp_shared.serves_managed_tools` が `tools/call` ハンドラの定義場所を調べ、`kiro_crew` パッケージ内のサーバにだけポリシーを適用します。利用者がインストールした App が `run_mcp_stdio_loop` で出すツールは「除外なし」と答え、読み取りをしません（`mcp.md` 1626-1636行）
- **サーバを無効にしたとき**: ダッシュボードで MCP サーバを無効にすると、エージェントファイルのエントリに `disabled: true` を書き、`tools` の参照と `allowedTools` の `@server`／`@server/tool` の許可を取り除きます（`@serverx` のように前方が同じ別名は残します）。`tools` の参照を外すだけでは、動いているサーバのツールは載ったままになるためです（`mcp.md` 972-981行）

### 設定ファイルの扱いが変わった点

- **`includeMcpJson: false` の固定範囲**が、主エージェントと App エージェントから、**生成されたすべてのエージェント spec・記録されたすべての fork・App エージェント**に広がりました。fork では、グローバルの `mcp.json` 経由でしか届かなかったサーバは読み込まれなくなり、fork 自身の `mcpServers` に書く必要があります。`true` に戻しても次の更新で `false` に戻ります。更新で `true` または未設定から `false` に切り替わったとき、Gateway は fork 名を示す警告をログに書き、SEL に `fork_mcp_json_merge_disabled` を記録します（`mcp.md` 139-183行。CHANGELOG に説明なし）
- **MCP 設定ファイルは JSONC として読まれます**（コメントと末尾カンマを許容）。ダッシュボードの MCP パネルの書き込みは素の JSON を出すため、コメントや末尾カンマを含むファイルへの保存は `409 mcp_config_has_comments` で拒否されます。手で編集するか、コメントを消してください（`mcp.md` 36-44行。CHANGELOG に説明なし）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（ブラウザ）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1。118-146行）
出典: CHANGELOG.md v0.11.0節 158-161・219-225行（`fe6f5be`）

## v0.9.0での変更

| 変更 | 内容 | 出典 |
|------|------|:---:|
| **画面名の変更: Agent Capabilities → Customize** | CHANGELOG は「Agent Capabilities is now Customize」と記載しています。公式 `capabilities/mcp-tools`（Page updated 2026-11-11）は導線を「Agent Capabilities → Integrations (MCP)」と記述しており、公式ページの記述はこの改称を反映していませんでした（v0.12.2 時点。Page updated 2026-11-18 以降の公式15行は「0.13.0 以降は Customize → MCP Servers、それ以前は Agent Capabilities → Integrations (MCP)」と書き分けており、公式側は v0.14.0 の固定時点で解消しています）。`mcp.md`（v0.14.3 では 1284行、v0.12.2 では 978行、v0.11.1 では 824行、v0.9.0 では 641行）は「The Connections page's MCP panel」と記述します。呼び名が出典ごとに異なるため、本サイトは裁定せず、両方を示します | CHANGELOG 150-153行 |

出典: CHANGELOG.md v0.9.0節 150-153行（`99e6253`）。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（v0.12.2 時点の記述。公式側は Page updated 2026-11-18 以降「0.13.0 以降は Customize → MCP Servers」と書き分けており、解消しました。仕様書 `mcp.md`（v0.14.3 では 1284行）の「The Connections page's MCP panel」と公式・CHANGELOG の呼び名の差は残っています）MCP の画面の導線について、公式 `capabilities/mcp-tools`（Page updated 2026-11-11）は「Open Agent Capabilities → Integrations (MCP)」と記述します。CHANGELOG v0.9.0節 150行は「Agent Capabilities is now Customize」と記載し、`architecture/mcp.md` 978行（v0.11.1 では 824行、v0.9.0 では 641行）は「The Connections page's MCP panel」、同 1295行は「Customize → Connections → MCP Servers」と記述します。常時有効の 2 つ（`kirocrew-core`・`kirocrew-cron`）の記述は公式とリポジトリで一致していますが、リポジトリは v0.11.1 以降さらに 2 サーバ（`kirocrew-guide`・`kirocrew-mate`）を常時有効とします。

**出典**（導線）: <https://kiro.dev/docs/crew/capabilities/mcp-tools/>（Page updated 2026-11-11）

## v0.8.0での変更

以下のうち、CHANGELOG に記載のある項目は出典の行を示します。それ以外は v0.9.0 タグの仕様書で確認したもので、**CHANGELOG/Release 本文は説明していません**（v0.8.0 タグの仕様書にも同じ記述があるものは、その旨を示します）。

### 自動承認（`autoApprove`）の扱い: `mcp.honour_auto_approve`

- **既定オン**: `mcp.json` やエージェントファイルに自分で書いた `autoApprove` のリストは保持されます。保持されたツールはプロンプトなしで実行されるため、Kiro Crew は許可リクエストを受け取らず、**Kiro Crew 自身のツールゲートも実行されません**。kiro-cli は `autoApprove` を無視し、許可を与えるのはスキルビューの `allowedTools` です（v0.12.2 の `mcp.md` 215-236行。v0.11.1 以前の記述は「kiro-cli がローカルで承認する」で、v0.11.1 の `mcp.md` 150-181行）
- **`false` にすると**、どのサーバの spec も宣言していない verb をすべて落とし、そのツールを承認カードを通る状態に戻します。管理対象サーバや edition の spec が宣言した verb は、どちらの設定でも影響を受けません。**ガバナンスの上限（ceiling）は設定にかかわらずキーを取り除きます**
- **App の `<app>:<server>` エントリのリストは、どちらの設定でも保持されません**（マニフェストが付与するもので、オーナーが選んだものではないため）
- 保持した場合は SEL に `mcp_auto_approve_honoured`、取り上げた場合は `mcp_auto_approve_withheld` が記録されます（`mcp.md` 332-349行）
- 変更には再起動が必要なキーです（`config.md` 2547行）
- CHANGELOG は「auto-approve list you wrote yourself in `mcp.json` or an agent file is now kept」と記載しています。v0.7.2 の仕様書は、ガバナンス上限に基づく取り上げ（`mcp_auto_approve_withheld`）を記述し、オーナーが書いた verb の扱いは明記していませんでした

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。** `mcp.honour_auto_approve` の値が不正（真偽値でない）なときの扱い: `mcp.md` 343行（v0.12.2 では 462-463行、v0.11.1 では 411-412行）は「only a real `false` there drops every verb」と記述し、`config.md` 1540行（v0.12.2 では 1851行、v0.11.1 では 1751行）は「honour only a real `true`」と記述します。さらに `config.md` 1550行（v0.12.2 では 1861-1863行、v0.11.1 では 1759-1762行）は、型の違う値は検証で取り除かれ、`load()` を通ると field default を読むと記述します。この食い違いは v0.12.2 でも続いており、不正な値のとき保持されるかどうかは、仕様書から確認できません。

出典: CHANGELOG.md v0.8.0節 616-621行（`99e6253`）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### `kirocrew-debug`

動作中の Gateway について 5 つの問い（どのコードが動いているか、なぜ拒否されたか、インタプリタは競合しているか、ホストで何が動いているか、過ぎた時点に何が起きたか）に答える**読み取り専用**のツール群です。

| 問い | ツール |
|------|-------|
| どのコードが動いているか | `debug_gateway` |
| なぜ拒否されたか | `debug_refusals` |
| インタプリタは競合しているか、何が原因か | `debug_threads` |
| ホストで何が動いているか、何がリークしたか | `debug_processes` |
| 過ぎた時点に何が起きたか | `debug_snapshots` |

- **オプトイン**です。エージェントの `mcpServers` にエントリを追加し、`tools` に `@kirocrew-debug` を加えて付与します。コアに置くと全セッションのコンテキストを消費するため、既定のエージェントには追加されません
- ツールは 5 つに固定されています（`test/test_mcp_debug.py` が名前を固定しており、書き込みツールは追加できません）
- `debug_processes` の資源の詳細（rss・スレッド状態・fd・cwd など）は Linux のみで、macOS では pid と ppid だけです

CHANGELOG v0.8.0・v0.9.0 に `kirocrew-debug` の記述はなく、公式 `capabilities/mcp-tools` にも記載はありません。リポジトリの `docs/reference/debug/README.md`（3-30行）の説明に基づきます。v0.8.0 タグの仕様書にも同じサーバの記述があります。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/reference/debug/README.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### Tool Search と Kiro Crew 自身のサーバ（kiro-cli 2.27.0 以上）

- **Tool Search**: `agent.tool_search` は既定オンです。MCP の spec が `agent.tool_search_min_pct` または `agent.tool_search_min_tokens` の閾値を超えると、kiro は遅延提示します
- **Kiro Crew 自身のサーバ**も、起動するのが Kiro Crew が固定した kiro-cli（またはその `kiro-cli-chat`）で、かつ**バージョンが 2.27.0 以上**のときは、他のサーバと同様に必要になるまで読み込まれません。それ以外の実行ファイル（pod のバンドル、`PATH` 上の `kiro-cli`）・2.27.0 未満・バージョン不明の場合は、thinking-signature の「tools list differs」拒否を避けるため、サーバの spec を常駐させます
- 環境変数 `ASBX_KIRO_MANDATORY_MCPS`（Gateway の環境。サーバ名のカンマ区切り）が設定されていれば、それが常に優先されます（空文字も有効）
- CHANGELOG は「With kiro-cli 2.27 or later those tools load on demand under Tool Search」と記載し、デスクトップアプリは kiro-cli 2.27.1 を同梱するとしています
- v0.7.2 までの仕様書は「Crew's own servers are exempt from Tool Search deferral」（Kiro Crew 自身のサーバは遅延の対象外）と記述していました

公式 `capabilities/mcp-tools` の「Tune how aggressively Tool Search defers tools」の記述とは整合しています。

出典: CHANGELOG.md v0.8.0節 666-669行（`99e6253`）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。1811-1830行）

### 共有 MCP バックエンドの Stub レビュー（Developer Mode）

> **v0.12.0 で Developer Mode は廃止されました**。MCP Management は Connections ページの MCP Servers の下にあります（[v0.12.2での変更](#v0122での変更)）。以下は v0.11.1 以前の記述です。

- **Developer Mode をオンにしたとき**、Developer → MCP Management でサーバの Stub スイッチをオンにすると、共有バックエンド 1 つが起動するコマンドと環境の内容を確認する画面が開き、**承認するまで何も変わりません**。承認後にコマンドが変わったサーバは「needs approval」と表示され、新しい内容を承認するまで各セッション内でそのまま動き続けます（CHANGELOG.md v0.8.0節 389-394行）
- 仕様書: 承認は `~/.kiro/crew/mcp-launch-approvals/approvals.json`（コマンドと実効環境ハッシュの対）に保存されます。承認が無い stub は、セッションごとのサンドボックス内の起動にとどまります。承認なしの `stub: true` は 409（`expected_launch_required`・`launch_display_incomplete`・`launch_changed_since_display`）で拒否され、一括の `stub: true` は 400（`batch_stub_requires_individual`）です（`mcp.md` 758-838行）
- stub の名簿（`mcp_gateway.stub_servers`）は**既定で空**で、サーバ単位のオプトインです。`mcp_gateway.stub_overrides` が MCP Management の書き込み先です。`mcp_gateway.enabled` はバックエンドの共有を決め、stub の有無とは別です（`design-notes/mcp-stub-decoupling.md` 1-40行）
- MCP Apps の描画は、stub 経由の stdio サーバが前提です（`mcp-apps.md` 3-5行）。`mcp_gateway.apps_enabled` は UI から外れ書き込まれませんが、保存済みの `false` はオプトアウトとして有効で、環境変数 `KIROCREW_MCP_APPS` も kill switch です（明示的なオフが優先）。MCP App からチャットへのメッセージ送信は [10_apps.md](10_apps.md#mcp-app-がチャットへ送るメッセージ) を参照してください

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。** MCP Apps の有効化の条件について、`docs/feature-map/README.md` 81行は「gateway-stubbed servers only, behind `mcp_gateway.apps_enabled`」と記述します。`design-notes/mcp-stub-decoupling.md` 29-33行と `mcp.md` 850-855行は、`apps_enabled` は UI から外れ書き込まれず、Capability は stub の有無に従うと記述します。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### サーバのプローブと隔離

- **リモート（HTTP）プローブ**は `MCP_CLIENT_PROTOCOL_VERSION`（`2025-06-18`）を提示し、`-32602` で拒否され `data.supported` に古い版があれば 1 回だけその中の最新版で再試行します。stdio プローブは `2024-11-05` を提示します（`mcp.md` 381-392行）
- **ミュートされたサーバ**（`~/.kiro/crew/mcp.json` のエントリで `disabled` が存在し、真偽値の `false` 以外）はプローブで起動されず、`status: "disabled"` で返ります（同 388-390行）
- **プローブ失敗の隔離**: 連続して失敗したサーバは `agent.mcp_quarantine_after_failures` の閾値で `probeFailing` になり、以後のプローブ対象から外れます。チャットのセッションは引き続きそのサーバを使えます。回復は操作（`POST /api/mcp/quarantine/clear`、またはダッシュボードの Reset count）か、閾値を上げる／`0` にする（隔離と表示の両方を無効）ことです。タイマーによる自動再試行はありません（`mcp-probe-quarantine.md` 1-30行）。閾値の既定値は仕様書で確認できません（「three transient failures」という例示のみ）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/mcp-probe-quarantine.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### ツールポリシーを読めない場合

Kiro Crew 自身の MCP サーバの `tools/call` は、運用者の除外設定（ツールポリシー）を読めないとき、呼び出しを**拒否**します（fail closed）。理由は `policy_unreadable`・`identity_unattested`・`identity_unattestable`・`resolution_failed` の 4 つです。拒否は最大 60 秒の否定キャッシュの窓で限定されます。v0.7.2 の仕様書は `resolution_failed` を許可（監査のみ）と記述していました（`mcp.md` 1372-1470行）。`tools/list` は、ポリシーが解決できなくても絞り込みません。

CHANGELOG は関連する修正として、更新で以前のインストールが取り除かれた後・アプリ内再起動の後・共有 MCP バックエンドがセッション単位の実行に戻ったときも、Kiro Crew 自身のツールが使えるままになった（以前は Gateway を再起動するまですべての呼び出しが未証明として拒否された）と記載しています（CHANGELOG.md v0.8.0節 663-668行）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### `mcp.extra_path_dirs`（macOS）

MCP サーバのランチャーが見つからないときに使う、絶対パスのリストの設定です。MCP の解決と MCP gateway daemon の `PATH` を拡張し、GUI アプリ全体の `PATH` は変えません。daemon が起動時に `PATH` を引き継ぐため、設定後は Gateway の再起動が必要です。エージェントのシェルコマンドには影響しないため、それらも見つからないときは launchd 側の修正を使います（`guides/macos-troubleshooting.md` 41-46行）。このキーは v0.7.2 の仕様書にありません。対象 OS は、`macos-troubleshooting.md` の文脈（macOS）以外での効果を仕様書から確認できません。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/macos-troubleshooting.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### その他

- **エージェントがユーザーのセッションに対してできること**: 別セッションが使うモデルの変更（`session_set_model`。待機中のセッションの次のターンから反映され、実行中のターンまたはサブエージェントがある間は止めるまで元のモデルのまま）、ピン留め（`chat_session_pin`）、トランスクリプトのフォーク（`session_fork`）、他セッションの採用／解放（`session_adopt`／`session_release`）。ピン留めとモデルの変更は、テンプレートが `kirocrew-dashboard` のツール群をマウントしたエージェントが必要で、メッセージングチャネルから話しているエージェントには拒否されます。ボードタグの Agent permissions（Human only／Agent: add only／Agent: add and remove）が、エージェントのタグ操作を制限します（CHANGELOG.md v0.8.0節 265-271・310-329行、`session-control.md` 16-37行）。ツールの一覧は [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md) を参照してください
- **Discord・Telegram の DM で conductor を動かせる**: チャネルのセッションは以前、完全に拒否されていました（CHANGELOG.md v0.8.0節 313-314行）
- **conductor が作業台帳を再構築できる**: Crew log の書き込み記録から台帳を再構築できます。CHANGELOG は「A conductor can rebuild its work ledger」と記載しています（CHANGELOG.md v0.8.0節 315-317行）。`kirocrew-work` の `work_ledger_rebuild` が `architecture/mcp.md` の目録（1543行）と `ledger-conductor-sequence.md`（7行）に載るのは v0.9.0 タグからです（v0.8.0 タグの `docs/` には `work_ledger_rebuild` の記述が見つかりません）

## v0.7.0での変更

| 変更 | 内容 | 出典 |
|------|------|:---:|
| **管理対象サーバの一覧が増えた** | v0.6.0 タグの inventory 表（4サーバ）に対し、v0.7.0 タグ以降の表は `kirocrew-work`・`kirocrew-crew-log`・`kirocrew-panel` を加えた7サーバになりました。`kirocrew-dashboard` のツールにも `chat_folder_file_self`・`chat_tag_*`・`session_*` が並びます（`session_*` は v0.6.0 タグの `modules/session-control.md` にも `kirocrew-dashboard` のツールとして記載あり）。v0.7.2 タグでは「Managed servers」節の3サーバとの食い違いがありましたが、v0.9.0 で8サーバ（`kirocrew-debug` を追加）に一致していましたが、v0.11.1 では 10 サーバと 9 サーバの食い違いに変わっています（「[管理対象のMCPサーバ](#管理対象のmcpサーバ)」参照） | v0.7.2 の mcp.md 1175-1186行 |
| **読み取り専用の `kirocrew-crew-log`** | セッションごとの追記専用ログ（Crew log）を、エージェントが検証用に読める読み取り専用MCPサーバです。v0.7.0〜v0.7.2 では Crew log は `KIROCREW_CREW_LOG` を有効にしたときに記録されました（**既定オフ**）。**v0.8.0 から既定オン**です（「[Crew log](#crew-log)」参照） | CHANGELOG 314-318行 |
| **エージェントがボードタグ間でセッションを移せる** | `chat_tag` ツールで、タグマネージャで設定した権限の範囲内でセッションをボードタグ間で移動できます | CHANGELOG 410-414行 |
| **MCPサーバの埋め込みUIがダッシュボードのテーマを継承** | 色・フォントファミリー・角丸・影を継承し、テーマ変更時にも再継承します。対象は **Developer Mode を有効にし**（v0.12.0 で Developer Mode は廃止。[v0.12.2での変更](#v0122での変更)）、Developer → MCP Management で Gateway スタブ経由にルーティングしたサーバです。v0.12.2 の `mcp-apps.md` 3-5行に Developer Mode の記述はなく、v0.12.0 以降の対象条件は本サイトでは確認できていません | CHANGELOG 232-235行 |

`kirocrew-work`・`kirocrew-panel` の追加は v0.7.0 タグ以降の仕様書（`architecture/mcp.md` の inventory 表）で確認したもので、CHANGELOG はこの2サーバを説明していません。

出典: CHANGELOG.md v0.7.0節 232-235・314-318・410-414行（v0.7.2 タグのファイルの行番号、`c67c506`）。

**出典**（サーバ一覧）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）

## v0.3.0での変更

| 変更 | 内容 | CHANGELOG行 |
|------|------|:---:|
| **プロセス共有の可否をプローブする** | Kiro Crewが「どのMCPサーバがプロセスを安全に共有できるか」を**プローブして判定**するようになりました。**サーバ単位の選択が、従来のグローバルスイッチとその推測（guesswork）を置き換えます** | 166行 |
| **per-agent tool sets** | サーバを特定のエージェントに割り当てられるようになり、グローバル設定を編集せずに各エージェントが自分用のツール群を持てます。エージェントピッカーは、アクティブなセッションで見つかったプロジェクトローカルのエージェントも提示します | 169行 |
| **ツールの遅延提示の調整** | Tool Searchが「必要になるまでツールを隠す」度合いを設定できるようになりました（コンテキストと即応性のトレードオフ） | 172行 |
| **認証付きカスタムサーバ** | リモートMCPサーバを追加する際に**リクエストヘッダを指定**できるようになり、ファイルを手編集する必要がなくなりました | 174行 |

出典: CHANGELOG.md v0.3.0節（`21584ea`）。

## 未確認事項

- `mcp.honour_auto_approve` の値が不正なときに保持されるかどうか（`mcp.md` 462-463行と `config.md` 1851・1861-1863行（いずれも v0.12.2。v0.11.1 でも同様）の記述が異なる。「[自動承認の扱い](#自動承認autoapproveの扱い-mcphonour_auto_approve)」参照）
- `agent.mcp_quarantine_after_failures` の既定値（仕様書は「three transient failures」と例示するだけで、既定値を明記する箇所を確認できない）
- `mcp.extra_path_dirs` が macOS 以外で効果を持つかどうか
- v0.7.2 の `mcp.md` の目録にあった `browse_outline`・`browse_search` は、v0.8.0 以降の `mcp.md` と全 docs・CHANGELOG に記述がなく、廃止か改名か、単に列挙から外れたのかを一次情報から確認できない（本ページでは扱わない）
- 解消済み（v0.14.0 で4つの出典が11に一致）。旧記述: 管理対象サーバの数: v0.7.2 時点の食い違い（3／7サーバ）は v0.9.0 で一致しましたが、v0.11.1 では 9／10 サーバ、v0.12.2 では 9／10／11 サーバと出典間で分かれています（v0.12.2 は `mcp.md` 本文 10、同目録表・`agent-mcp-and-skill-reach.md`・`enterprise-mcp-governance.md` 11、`mcp-shareability.md` 9。「[管理対象のMCPサーバ](#管理対象のmcpサーバ)」参照）
- 公式 `capabilities/mcp-tools`（Page updated 2026-11-11）が記述しない `kirocrew-guide`・`kirocrew-mate` の常時有効の扱い（仕様書にだけ記述があります）
- `kirocrew-secrets` の説明: `mcp.md` は目録表（2319行）にだけ記載し、本文の説明を持ちません。CLI の `mcp-secrets` サブコマンドは `modules/cli.md` に記述が見つかりません
- `kirocrew-dashboard` から v0.11.1 の目録にあった `chat_folder_file_self` が消えた理由: v0.12.2 の目録表（2312行）に名前がなく、CHANGELOG と仕様書に説明がありません
- `work_dispatch`（`modules/session-control.md` 43行）が属する MCP サーバ: `mcp.md` の目録表（`kirocrew-work` 5 ツール、`kirocrew-dashboard` 38 ツール）のどちらにも載っていません
- 上記以外の本ページの記述は `docs/architecture/mcp.md`（v0.12.2 または v0.11.1）で確認済みです。ただし v0.9.0 節・v0.8.0 節の行番号は、各節の版のファイルの行番号です。v0.7.0・v0.3.0 の表は、CHANGELOG の該当節が v0.7.2 の時点から変わっていないことを確認しています

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/capabilities/mcp-tools/>
- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
- Computer Use・ブラウザ: [13_computer-and-browser.md](13_computer-and-browser.md)
- MCPツール一覧: [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md)
