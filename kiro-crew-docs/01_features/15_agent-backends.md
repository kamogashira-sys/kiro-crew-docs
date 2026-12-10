# Agent Backends（ハーネス選択・Preview／Experimental）

> **本ページは Kiro Crew（OSS）の仕様です。**
> Kiro CLI / Kiro IDE / Kiro Web の同名機能とは仕様が異なる場合があります。
> Crew は main ブランチが日次で動く OSS のため、仕様が変わることがあります。

**出典**: <https://kiro.dev/docs/crew/features/agent-backends/>
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/claude-code-provider.md>
（参照: 2026-09-13 / commit `8575209` / 版 v0.6.0）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/harness-onboarding.md>
（参照: 2026-09-13 / commit `8575209` / 版 v0.6.0）
**出典**: <https://kiro.dev/docs/crew/features/agent-backends/>（Page updated 2026-09-25）
**出典**（v0.7.0での変更・選択肢の食い違いの再確認・`agent.acp_backend` の既定値）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{claude-code-provider,agent-host-contract,harness-parity,harness-onboarding}.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**: <https://kiro.dev/docs/crew/features/agent-backends/>（Page updated 2026-10-12）・<https://kiro.dev/docs/crew/configuration/>（Page updated 2026-10-20）
**出典**（v0.8.0・v0.9.0での変更・選択肢の食い違いの解消・Claude のセキュリティ表の再確認・`agent.acp_backend` の既定値の再確認）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{claude-code-provider,agent-host-contract,harness-parity,harness-onboarding}.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.8.0・v0.9.0での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.10.0〜v0.11.1での変更・既定ハーネス・Pi の MCP・KAS の bundle 経路）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{harness-parity,harness-onboarding,acp-client,kas-auth,cli,config,claude-code-provider,subagent}.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.10.0〜v0.11.1での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**: <https://kiro.dev/docs/crew/features/agent-backends/>（Page updated 2026-11-11）
**出典**（v0.12.0 以降の変更・選択肢の食い違いの再発・`agent.kas_persist_mcp_sign_in` の既定・KAS の経路）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{harness-parity,harness-onboarding,agent-host-contract,claude-code-provider,acp-client,config}.md>・<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/install.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.11.2〜v0.12.2 での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>（v0.11.2 は Release 本文: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.11.2>）
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。v0.11.2 の確認は commit `31ee6e4`）
**出典**（v0.14.0 での再検証・ハーネスの数・内蔵エンジンの規則 1b・LTS の呼称）: <https://kiro.dev/docs/crew/features/agent-backends/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/acp-client.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/harness-parity.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [概要](#概要)
- [セキュリティ上の重要な境界](#セキュリティ上の重要な境界)
- [有効化の手順](#有効化の手順)
- [選択できるハーネス](#選択できるハーネス)
- [ハーネスごとの機能差](#ハーネスごとの機能差)
- [バックエンドをまたいで同じもの](#バックエンドをまたいで同じもの)
- [設定キー](#設定キー)
- [v0.14.1〜v0.14.3 での変更](#v0141v0143-での変更)
- [v0.14.0 での変更](#v0140-での変更)
- [v0.12.0 以降の変更](#v0120-以降の変更)
- [v0.11.1での変更](#v0111での変更)
- [v0.9.0での変更](#v090での変更)
- [v0.8.0での変更](#v080での変更)
- [v0.7.0での変更](#v070での変更)
- [未確認事項](#未確認事項)

---

## 概要

**v0.6.0 で Preview 機能として追加されました。** v0.9.0 以前は既定で無効で、Developer Mode をオンにしないとセレクタが現れませんでした（当時の公式ページ「The selector is a Preview feature and remains behind Developer Mode」）。公式ページ（Page updated 2026-11-11）は、Kiro Crew 0.10.0 以降のセレクタは **Settings → Agent Harness** にあり Developer Mode は不要で、Kiro CLI 以外のバックエンドは **Experimental** と表記されると記述します。CHANGELOG v0.12.0節 232行は「Developer Mode is gone」と記述します。Developer Mode の廃止が v0.10.0 と v0.12.0 のどちらで起きたかは、一次情報に直接の記述がなく、本サイトは裁定しません。

公式ページは「新しい Crew セッションを動かすハーネスを選ぶ」機能と説明しています。従来 Kiro Crew は Kiro CLI をランタイムとして固定的に使っていましたが、v0.6.0 で Claude Code・Codex・KAS が選択肢になり、**v0.7.0 で OpenCode・Pi・goose が加わり**（[v0.7.0での変更](#v070での変更)）、**v0.8.0 で DeepSeek Harness が加わりました**（[v0.8.0での変更](#v080での変更)）。公式ページ（Page updated 2026-11-11）は Kiro CLI を含む**8種**を挙げています。**v0.12.0 で Strands と GitHub Copilot CLI が加わり**（[v0.12.0 以降の変更](#v0120-以降の変更)）、リポジトリ側の仕様書は10種を記述するため、選択肢の数は再び食い違っています（[選択できるハーネス](#選択できるハーネス)）。**v0.11.0 以降、保存した選択のない新規インストールの既定は KAS です**（Kiro CLI が既定だった v0.9.0 以前から既定値が変わりました。公式ページとは記述が食い違っています。[v0.11.1での変更](#v0111での変更)）。

リポジトリ側の仕様書では、`AgentConfig.provider` が受け付けるのは ACP プロバイダのみで、**ハーネスの選択は `provider` とは別のフィールド `agent.acp_backend`** であると記述されています（`claude-code-provider.md` 7行）。

> **⚠️ 本サイトの位置づけ**: 本ページは Kiro Crew Gateway 側の「どのハーネスを使うか」という選択機構を扱います。Claude Code・Codex・KAS・OpenCode・Pi・goose・DeepSeek Harness・Strands・GitHub Copilot CLI それぞれの単体機能は本サイトの対象外です。Kiro CLI 単体の機能は [猫でもわかるKiro CLI](https://github.com/kamogashira-sys/q-cli-docs) を参照してください。

## セキュリティ上の重要な境界

**Claude の設定で事前承認されたツール呼び出しは、Kiro Crew の承認パスに到達しません。**

CHANGELOG v0.6.0 節は「A tool pre-approved in Claude's own settings never reaches Crew's approval path, so its deny rules and audit log do not see that call」と記述します。公式ページも「A tool pre-approved in Claude Code's own settings can bypass Crew's approval flow, so Crew's deny and audit layers do not observe that call」と明記しています（Page updated 2026-11-11 でも同じ記述。v0.6.0 時点の同ページは「Claude tools pre-approved in Claude's own settings bypass Crew approvals」）。

リポジトリ側の仕様書はこの仕組みをより詳しく説明しています。

| 出典（`claude-code-provider.md`） | 記述 |
|---|---|
| 96行 | ふつうの呼び出しは `hooks.on_tool_call`・拒否ルール・機密パス検査・書き込み保護設定の検査・SEL の判定記録を通る。「A Claude session is governed like any other on that path」 |
| 99-106行 | 「**What escapes is a call that was already pre-approved, because it never asks.**」SDK は固定順で権限を評価し、`allow` ルールは step 5、コールバックは step 6 にある。Anthropic の文書は「Auto-approved tools never reach `canUseTool`」と太字で明記しており、コールバックが呼ばれない＝ACP リクエストが発生しないため、**その呼び出しについて Crew が検査・記録できるものが存在しない** |
| 569-587行 | ユーザーのグローバル設定（`~/.claude`）がツールファミリを事前承認している場合、それらは Claude 自身のエンジンで自動承認され `canUseTool` を呼ばず Crew のゲートに到達しない（既知のギャップ。`CLAUDE_CONFIG_DIR` による分離は未実装）。`permissions.allow` のエントリはマージされる。プロジェクト自身の `settings.local.json` についての記述は v0.9.0 で変わり、Crew のツールを持つセッションは Crew が作ったシード（作成したものまたは共有したもの）を管理するか、プロジェクト層を設定ソースから除くため、このギャップの対象外と記述される（576-579行）。チェックイン済みの `.claude/settings.json` は、そのファイルを Crew が作成したセッションに限ってギャップの対象（v0.8.0 の同ファイル 336-348行は「Crew does not close this from the project file either」と記述していた） |

つまり **Claude Code バックエンドを選ぶと、Crew の拒否ルールと監査ログ（SEL）が見ない経路が生まれます**。セキュリティモデル全体は [09_security.md](09_security.md) を参照してください。

**Codex はサンドボックスが off の状態では起動しません**（CHANGELOG v0.6.0 節「Codex refuses to start while the sandbox is off」。公式ページ（Page updated 2026-11-18）は「Codex refuses to start while `agent.sandbox` is `off`」）。サンドボックスの設定は [09_security.md](09_security.md) と [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md) を参照してください。

**OpenCode・Pi・goose は、最初のプロンプトの前に権限モードまたはゲートが検証されます**（公式ページ「Crew verifies the required permission mode or gate for OpenCode, Pi, and goose before allowing the first prompt」）。Pi について CHANGELOG は、ツール権限のゲートを検証できないセッションを Kiro Crew が拒否すると記述します（CHANGELOG v0.7.0 節 284-287行）。DeepSeek Harness については、`harness-parity.md`（27-34行）が、Crew がゲートプラグインをハーネスに組み込み、そのロードマーカーを最初のプロンプトの前に読み戻す（`Routing.VERIFIED_GATE_EXTENSION`）と記述しています。DeepSeek Harness は自前のサンドボックスがツール呼び出しを決めるため、この経路を経ないと Crew の PreToolUse ゲートが動かない、と同ファイルは記述します。

## 有効化の手順

公式ページ（Page updated 2026-11-11）の手順です。

1. **Settings → Agent Harness** を開く
2. 使いたいバックエンドの **capability card** と導入状態を確認する
3. 選択し、新しいセッションを開始する

セレクタは不足しているコンポーネントを示し、対応するインストールコマンドを表示します。**実行中のセッションは開始時のバックエンドを維持します。**

> v0.9.0 以前（公式ページ Page updated 2026-10-12）の手順は、Settings → Developer で **Developer Mode** をオンにし（既定はオフ）、**Developer → Agent Backend** を開くものでした。公式ページ（Page updated 2026-11-11）は、0.10.0 以降は Developer Mode が不要と記述します（[概要](#概要)）。

> v0.6.0 時点の公式ページ（Page updated 2026-09-12）は、手順3を「Kiro CLI / Claude Code / Codex / KAS から選ぶ」とし、各バックエンドに「インストール済み／未インストール／インストール済みだが Gateway 再起動待ち」を表示すると記述していました。

## 選択できるハーネス

公式ページ（Page updated 2026-11-11）が挙げる**8種**です。OpenCode・Pi・goose は v0.7.0 で、DeepSeek Harness は v0.8.0 で追加されました。公式ページは Kiro CLI 以外を **Experimental** と表記します。Strands と GitHub Copilot CLI（v0.12.0 で追加）は公式ページの表にありません（[v0.12.0 以降の変更](#v0120-以降の変更)）。

| バックエンド | 公式ページの説明 |
|---|---|
| **Kiro CLI** | **既定のバックエンド**（公式ページの記述。Page updated 2026-11-18 でも同じ。v0.11.0 以降、リポジトリ側は保存した選択がない場合の既定を KAS としており、食い違っています。[v0.11.1での変更](#v0111での変更)）。Crew との統合が最も完全で、MCP 設定の変更が実行中に反映される |
| **Claude Code** | Claude の agent adapter 経由で動き、Crew の MCP サーバをセッションごとに受け取る |
| **KAS**（公式ページの表記は **Kiro Agent**） | 公式ページ（Page updated 2026-11-11）は、Settings → Agent Harness の「Use the built-in KAS engine」（既定オフ）で、テスト済みの Kiro Agent ビルドを別の Kiro CLI インストールなしで動かすと記述します（切り替えは Kiro Crew の再起動で有効）。v0.10.0 以降は、kiro-cli を使わず Crew 自身のエンジンで動かす bundle 経路もあります（[v0.11.1での変更](#v0111での変更)）。v0.12.0 以降の経路の選び方は [v0.12.0 以降の変更](#v0120-以降の変更)を参照 |
| **Codex** | Codex ACP adapter を使う。Crew のサンドボックスが必須。compaction に対応 |
| **OpenCode** | `opencode` バイナリを使う。Crew の MCP サーバを受け取り、compaction に対応 |
| **Pi** | `pi` と `pi-acp` の**両方**が必要。**Kiro Crew の MCP ツールを受け取らない**（公式ページの記述。Page updated 2026-11-18 でも同じ。CHANGELOG v0.10.0 は Pi のセッションが Crew の MCP サーバを受け取ると記述しており、食い違っています。[v0.11.1での変更](#v0111での変更)） |
| **goose** | `goose` バイナリを使う。権限モードの検証後に Crew の MCP サーバを受け取る |
| **DeepSeek Harness** | `dsh --profile acp` を動かす。Gateway ホストに `dsh` をインストールし、プロバイダのキーを Settings → Secrets から `agent.deepseek_env` で対応づける |

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。** 選択肢の数は、v0.9.0〜v0.11.1 では出典間で一致していました。v0.12.0 で Strands と GitHub Copilot CLI が加わり、対象版（v0.12.2）では再び食い違っています。

| 出典（対象版 v0.12.2） | 記述 |
|---|---|
| 公式ページ `features/agent-backends/`（Page updated 2026-11-11） | **8種**（Kiro CLI・Claude Code・Kiro Agent・Codex・OpenCode・Pi・goose・DeepSeek Harness）。Strands と GitHub Copilot CLI は表にない |
| CHANGELOG v0.12.0節 216-217行 | Strands と GitHub Copilot CLI が Settings > Agent Harness に加わった |
| `harness-parity.md` 5-9行・15行・41-42行（`b659923`） | Kiro・Claude Code・KAS・Strands・Codex・OpenCode・Pi・goose・DeepSeek・Copilot が公開ビルドで選択可能で、10 のハーネスが実際のセッションを提供できる。`NOT_SHIPPED_SELECTABLE` は空（28行） |
| `agent-host-contract.md` 9-10行（`b659923`） | 「Eight backends are described, and all eight are selectable」。同ファイルの列の表（83-95行）は kiro-cli・KAS・Strands・Claude Code・Codex・OpenCode・Pi・goose・DeepSeek・Copilot の10列 |
| `claude-code-provider.md` 7-9行（`b659923`） | 公開ベースラインは kiro-cli・Claude・KAS・Codex・OpenCode・Pi・goose・DeepSeek の8つの列挙で、Strands と Copilot を挙げていない |

同じリポジトリの仕様書の中でも、`harness-parity.md` は10種、`agent-host-contract.md` 9行と `claude-code-provider.md` 7-9行は8種の記述で、記述が分かれています。更新の経緯を示す記述は見つかっていません。

v0.9.0 時点では、公式ページ・CHANGELOG・`claude-code-provider.md`・`agent-host-contract.md`・`harness-parity.md` のすべてが、Kiro CLI・Claude Code・KAS・Codex・OpenCode・Pi・goose・DeepSeek Harness の**8種**を公開ビルドで選択可能と記述していました（v0.9.0 の `99e6253`。公式ページは Page updated 2026-10-12）。v0.7.2 時点（Page updated 2026-09-25）の公式ページは7種、v0.6.0 時点（Page updated 2026-09-12）は4種でした。

履歴: v0.7.2 時点では、公式ページが7種、`claude-code-provider.md` が `BASELINE_SELECTABLE_BACKENDS` を kiro-cli・Claude・KAS の3件と記述し、`agent-host-contract.md` は DeepSeek を「KNOWN but not selectable」と記述していました（同ファイル9-10行は「Five backends…all five」と記述し、表の行数と一致していませんでした）。v0.9.0 の `claude-code-provider.md` と `agent-host-contract.md` は上表のとおり8つに更新されています。

`harness-onboarding.md` は、ハーネスの状態を **Dormant**（`ACP_BACKENDS_KNOWN` に id はあるが選択不可）と **Selectable**（`BASELINE_SELECTABLE_BACKENDS` にある、またはエディションが追加する）に区別しています（21-29行）。同ファイルの「Worked example: the DeepSeek Harness」（570行以降）は、DeepSeek を Selectable としています（572-575行・585行）。

## ハーネスごとの機能差

公式ページ（Page updated 2026-11-18）は、Crew が最初のプロンプトの前にバックエンドが公開する権限パスを検査し、**Settings → Agent Harness の capability card** がモデル・推論・compaction・steering・MCP・セッション再開の対応状況の現行の情報源であると記述します。特に重要な制約として次の2点を挙げています。

- **Pi には Crew の MCP サーフェスがありません（公式ページの記述。Page updated 2026-11-18 でも同じです。v0.10.0 以降の CHANGELOG・仕様書とは食い違っています。[v0.11.1での変更](#v0111での変更)）。** Pi は自身のツールを動かせますが、`pi-acp` が MCP サーバの配列を転送しません。Crew のメモリ・スケジューリング・Subagent などの MCP ツールが必要なセッションでは別のバックエンドを選びます。この状態は `kirocrew doctor` が報告します
- **OpenCode はサーバ単位でフィルタします。** ある Crew MCP サーバのツールを1つでも無効にすると、Crew はツールの一部だけを見せるのではなく、そのサーバ全体を OpenCode のセッションから外します

compaction は Codex と OpenCode のセッションで対応しています。

## バックエンドをまたいで同じもの

公式ページ（Page updated 2026-11-18）は、次の機能がすべてのバックエンドで動くと記述します。ただし「subject to what the capability card reports for the selected harness」（選択したハーネスについて capability card が報告する内容の範囲で）という条件が付いています。v0.6.0 時点の公式ページは「Crew keeps the same session controls across the selectable backends」と、条件なしで記述していました。

- 監視の操作（Monitor controls。v0.6.0 時点の公式ページでは Monitor loops）
- プロジェクトの変更（project changes）
- フォローアップカード（follow-up cards）
- 会話のリセット（conversation reset）

CHANGELOG v0.6.0 節は、これらが**従来は Kiro CLI 以外では fail closed になっていた**（"where they previously failed closed outside Kiro CLI"）と記述します。

## 設定キー

値と既定値の一覧は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md) を参照してください。本ページでは重複させません。

| キー | 用途 |
|---|---|
| `agent.acp_backend` | ハーネスの選択。**v0.11.0 以降、未設定または `""` は「選択なし」として扱われ、既定は KAS（`ACP_BACKEND_KAS`）です**。Kiro CLI は保存値 `"kiro"` で明示的に選びます。**v0.9.0 以前の既定は `ACP_BACKEND_KIRO`（Kiro CLI）でした**（v0.9.0 の `harness-parity.md` 89行「H1」）。設定値が使えない場合は、ビルドの床に落ちます（`oss` ビルド＝本サイトが対象とする OSS では Kiro CLI。エンタープライズビルドの床は KAS。`harness-parity.md` 90行・92行 H1・H3、v0.12.2）。公式ページは Kiro CLI を「Default backend」と記述しており（Page updated 2026-11-11 でも同じ）、食い違っています（[v0.11.1での変更](#v0111での変更)）。`acp_backends.resolve_selected_backend()` が値を正規化する（`claude-code-provider.md` 26行、`99e6253`）。ゲートは1箇所に集約されている（同589-590行、`99e6253`）<br>**出典**（v0.11.1 の既定値）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/harness-parity.md> 89行・91行（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1。v0.12.2 では 90行・92行） |
| `agent.kas_bundle` | KAS を kiro-cli の relay ではなく Crew 自身のエンジンで動かす経路のスイッチ（v0.10.0）。CHANGELOG v0.10.0 節 299-301行は既定オフと記述（v0.11.1 のファイルの行番号）。v0.11.0 のスイッチの場所は Settings → Developer → Feature Previews（CHANGELOG v0.11.0節 154-157行）。公式ページ（Page updated 2026-11-11）は Settings → Agent Harness の「Use the built-in KAS engine」（既定オフ）と記述します。v0.12.0 以降は、このスイッチがオフでも kiro-cli が使えないときは Crew 自身のエンジンで動きます（[v0.12.0 以降の変更](#v0120-以降の変更)）。[v0.11.1での変更](#v0111での変更)も参照 |
| `agent.kas_persist_mcp_sign_in` | KAS のリモート MCP のサインインをセッションをまたいで保持する。**v0.11.2 以降は既定オン**（v0.11.2 の Release 本文・CHANGELOG v0.12.0節 223行）。v0.11.0・v0.11.1 では既定オフでした（CHANGELOG v0.11.0節 158-161行）。`false` を保存するとオフになります。詳細は [v0.12.0 以降の変更](#v0120-以降の変更) |
| `agent.deepseek_env` | DeepSeek Harness の環境変数名を `secret://` の vault 参照に対応づける（既定は空。公式 Configuration ページ Page updated 2026-10-20 の設定表）。[v0.8.0での変更](#v080での変更)を参照 |

## v0.14.1〜v0.14.3 での変更

v0.14.1〜v0.14.3 の CHANGELOG（3版とも `### Notable fixes` だけで、`Before you upgrade` 節はありません）に載る、Kiro のエージェントエンジン（KAS）と各ハーネスの修正です。公式 `features/agent-backends/`（Page updated 2026-11-18）は v0.14.0 の固定時点から変わっていません。

- **kiro-cli の AWS ツールの allow ルール（v0.14.1）**: KAS で、エージェントの `permissions` に kiro-cli の AWS ツールの `allow` ルールがあっても、そのルールだけが外れ、残りのルールは適用されます。セッション開始の通知がそのルールを名指しします（CHANGELOG 0.14.1節 55行、`crew-mode.md` 5004-5007行）。builtin App の AWS Control（[16_aws-control.md](16_aws-control.md)）とは別のものです。権限の扱いは [09_security.md](09_security.md) の「v0.14.1〜v0.14.3での変更」
- **すべてのシェルコマンドを拒否する agent ファイル（v0.14.2）**: KAS のチャットで、agent ファイルのルールがすべてのシェルコマンドを止めるとき、そのルールを持つファイルを名指しします。agent ファイルに無いエージェントへの hand-off の通知でチャットが始まることもなくなりました（CHANGELOG 0.14.2節 33行、`acp-client.md` 3500-3516行）
- **新しいチャットの起動（v0.14.1）**: KAS の新しいチャットは、スリープしていた時間を数えず、MCP の起動キューが進んでいる間は長く待ち、`waitForReady` の付いたサーバーを他より先に起動します（CHANGELOG 0.14.1節 53行）。`acp-client.md` 3957-3960行は、待ちの期限を `platform_compat.awake_now()` で測るため、ホストがスリープしていた時間をサーバーの持ち時間に数えないと記述しています。MCP 側の修正は [08_mcp-integration.md](08_mcp-integration.md)
- **Bot の worker のプロンプトが1回に（v0.14.2）**: Kiro Crew 自身のエンジンで、Bot の worker がエージェントのプロンプトを2回ではなく1回受け取ります（CHANGELOG 0.14.2節 35行）。`providers.md` 1883-1888行は、同梱のエンジンが `KAS_AGENT_PROMPT_MIN_ENGINE` 以上の版のとき、KAS がエージェントのプロンプトを適用するとみなし、セッション開始の `[AGENT SYSTEM PROMPT]` のブロックが同じ文面なら省くと記述しています
- **Claude Code のライブビュー（v0.14.1）**: Claude Code のチャットでも、エージェントがブラウザを使い **Show the live view in chat** がオンならライブビューのカードが出ます（CHANGELOG 0.14.1節 61行）
- **Amazon Ergo（v0.14.3）**: reasoning effort・画像・コンテキストメーターの修正は [03_chat.md](03_chat.md) の「v0.14.1〜v0.14.3 での変更」を参照してください（CHANGELOG 0.14.3節 15行）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/acp-client.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-mode.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/providers.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

## v0.14.0 での変更

v0.13.0・v0.14.0 の CHANGELOG（`Before you upgrade` 節はありません）と、v0.14.0 の仕様書・公式ページで確認できた変更です。**Preview・既定オフ** の表記は、公式ページと本ページの上の節のとおりです。

- **ハーネスの数**: 公式 `features/agent-backends/` の表（Page updated 2026-11-18。23-31行）は9行（Kiro CLI・Claude Code・Kiro Agent・Codex・OpenCode・Pi・goose・MiMo Code・DeepSeek Harness）です。仕様書は `harness-parity.md` 35行が12（「twelve harnesses」）、`claude-code-provider.md` 8-10行も同じ12です（Strands・GitHub Copilot CLI・Google Antigravity を含みます）。公式の表に Strands・Copilot・Antigravity はありません。裁定しません。上の記述の「10」「8」は v0.12.2 までの値です
- **MiMo Code**（0.13.0 以降）: `mimo` バイナリを使います（公式 30行。CHANGELOG 0.13.0節 319-324行）。ハーネス間の steer も加わりました
- **Google Antigravity**（0.14.0）: Settings → Agent Harness に加わります。Antigravity ACP release 1.4.4 のみが対象です。DeepSeek Harness には **Provider key** の欄が加わり、キーは Settings → Secrets に保存されます。Bot は Pi でチャットと worker を動かせます（CHANGELOG 0.14.0節 90行）
- **KAS を動かす経路の規則（1b）**: `acp-client.md` 6403-6416行の規則は、(1) `agent.kas_bundle` がオンなら bundle、(1b) パッケージ版で `agent.kas_bundle` が未設定のとき、Kiro Crew 自身のサインインが使えるか、エンジンがすでにホストで動いていれば bundle、と記述します。`agent.kas_bundle` を保存した場合は、どちらの値でも規則 1b は無効になります。v0.12.2 の `acp-client.md` に規則 1b の記述はありません
- **「エンタープライズビルド」の呼称**: v0.14.0 の仕様書（`harness-parity.md` 81・83行）は LTS ビルドの語を使います。公式 `lts/`（Page updated 2026-11-21）が LTS エディションを説明します。「enterprise ビルド」と「LTS ビルド」が同じものを指すかは、一次情報に記述がなく、未確認です

**出典**: <https://kiro.dev/docs/crew/features/agent-backends/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/acp-client.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/harness-parity.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.0 以降の変更

本節は v0.11.2・v0.12.0・v0.12.1・v0.12.2 の変更をまとめています。CHANGELOG の日付と Release 公開日は、v0.11.2=2026-11-03／2026-11-04（CHANGELOG に版節なし。Release 本文が出典）、v0.12.0=2026-11-05／2026-11-05、v0.12.1=2026-11-09／2026-11-10、v0.12.2=2026-11-11／2026-11-12 です。

### 呼称の変更（Mate から Bot へ）

v0.12.0 で、画面・プロンプト・言語の呼称が **Mate から Bot** に変わりました（CHANGELOG v0.12.0節 194行。本ページの以前の版の記述は「Mate」）。コード識別子・設定キー・API パスは crewmate のままです（`agents.<name>.acp_backend` など）。

### Developer Mode の廃止と Settings → Agent Harness

公式ページ（Page updated 2026-11-18）は、0.10.0 以降のセレクタは Settings → Agent Harness にあり Developer Mode は不要、Kiro CLI 以外は Experimental と記述します。CHANGELOG v0.12.0節 232行は「Developer Mode is gone」と記述します。`harness-onboarding.md` 483行は、capability card の詳細を Settings › Agent Harness（`/settings/agent`）としています。

### 選べるハーネスが 10 種に（Strands・GitHub Copilot CLI）

- **Strands**（CHANGELOG v0.12.0節 216行）: Strands CLI をインストールすると Settings > Agent Harness に現れます。セットアップカードがモデルプロバイダのキーを Settings > Secrets に保存し、ピッカーでモデルや effort を変えると同じセッションで再起動します。仕様書（`harness-onboarding.md` 974-990行）は、検証済みの組を Strands CLI 0.2.3 と `strands-harness` 0.3.3、起動を `strands --acp-server --agent <crew home>/pi-gate/strands/agent.py`、経路を `Routing.VERIFIED_GATE_EXTENSION`、認証を `host_vault`（プロバイダ設定は `agent.strands_env`）と記述します。ネイティブ Windows は拒否されます
- **GitHub Copilot CLI**（CHANGELOG v0.12.0節 217行）: Settings > Agent Harness で選びます。Copilot CLI 1.0.100 以外のリリースのセッションは、インストールコマンドを示して拒否されます。仕様書（`harness-onboarding.md` 922-945行）は、起動を `copilot --acp --stdio --no-auto-update --disable-builtin-mcps --disallow-temp-dir`、認証を `~/.copilot/config.json`（GitHub CLI のログインにもフォールバック）、経路を `Routing.SESSION_CONFIG`（`allow_all` オフ）と記述します
- 全ハーネスのモデルピッカーが、そのバックエンド自身のモデル名を表示します（CHANGELOG v0.12.0節 217行）

選択肢の数をめぐる出典間の食い違いは [選択できるハーネス](#選択できるハーネス)に書いています。

### KAS の経路と既定値

- **経路の自動選択**（CHANGELOG v0.12.0節 218行、`acp-client.md` 4504-4534行）: KAS を選ぶと Kiro Crew のサインインを使い、`kiro-cli login` のアカウントにフォールバックし、kiro-cli が無いときは Kiro Crew 自身のエンジンで動きます。仕様書の経路は、(1) `agent.kas_bundle` がオンなら bundle、(2) 保存済みの Kiro CLI の選択は relay、(3) kiro-cli が見つからなければ bundle、(4) kiro-cli のサインインが無いと確認でき、Crew のサインインで代えられなければ bundle、(5) それ以外は relay です。経路は spawn ごとに決まり、`kirocrew doctor` の `route:` 行と `GET /api/kas-bundle` の `route` が示します。`docs/guides/install.md` 47-56行も、新規設定は KAS で、kiro-cli がインストールされサインインできるときは relay、そうでなければ同梱エンジンと記述します
- **`/agent`・`/context`・`/help`・`/mcp`・`/model`・`/tools`・`/usage`** は、既定の KAS バックエンドでローカルに応答します（CHANGELOG v0.12.0節 218行）
- **`agent.kas_persist_mcp_sign_in` は既定オン**です。v0.11.2 の Release 本文は「A remote MCP sign-in is kept across sessions by default」、CHANGELOG v0.12.0節 223行は Atlassian・Notion・Figma などのサインインが保持され、このキーでオフにできると記述します。`config.md` 729行（v0.11.1 以前の既定を置き換える項目の表）は `false -> true` を「adopts」とし、保存済みの `false` が一度だけ `true` に書き換わり、その後に設定し直した `false` はオプトアウトとして保たれると記述します（v0.11.0・v0.11.1 は既定オフ）。`acp-client.md` 2703行は既定オンを owner decision として記述します

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | KAS を動かす経路 |
> |---|---|
> | 公式 Agent Backends ページ（Page updated 2026-11-11） | Settings → Agent Harness → Use the built-in KAS engine（既定オフ）で、別の Kiro CLI インストールなしで Kiro Agent を動かす。切り替えは再起動で有効 |
> | CHANGELOG v0.12.0節 218行・`acp-client.md` 4504-4534行・`docs/guides/install.md` 47-56行（`b659923`） | KAS を選ぶと、kiro-cli が使えないときは Crew 自身のエンジンが自動で選ばれる（スイッチ `agent.kas_bundle` がオンのときは常に bundle） |

### 明示的に選んだ Kiro CLI の扱い

`harness-parity.md` 90行 H1（v0.11.1 では 89行）は、明示的に選んだ Kiro CLI は、そのホストの kiro-cli が v3 エンジンを提供すると確認できたときに `KIRO_SELECTION_BACKEND`（KAS）で動くと記述します。確認が取れない場合は従来の Kiro CLI の起動です。`docs/guides/install.md` 55-56行も、`agent.acp_backend` を `kiro` にしたときは kiro-cli が v3 を提供すれば relay、提供しなければ `kiro-cli acp --agent <name>` を使うと記述します。CHANGELOG v0.11.0節 151-153行（`fe6f5be` 時点）の「an explicit Kiro CLI choice is kept」（維持される）と、この `harness-parity.md` 90行の記述の関係は、両文書が説明していません。

### Bot ごとのハーネス指定（Preview）

CHANGELOG v0.12.0節 316行は、Settings > Developer > Feature Previews で有効にする Preview として、Bot のプロファイルに「Agent harness」の行が加わり、1つの Bot だけ Claude Code で動かし、ほかは KAS のままにできると記述します。`harness-parity.md` 94行 H17 は、Bot 自身のハーネス指定（`agents.<name>.acp_backend`）がそのゲートウェイで起動できないとき（未知・ポリシーで拒否・選択対象から外れた）、Kiro や KAS に落ちず `CrewmateHarnessUnavailable` でその Bot のセッションを拒否すると記述します。`agent.acp_backend`・`agent.member_acp_backend`・`spawn_run(backend=...)` の上書きは、従来どおり H3 の「床に落ちる」扱いです。

### v0.12.1・v0.12.2 の修正

- **Claude（v0.12.1）**: セッションがワークスペースのステアリングとプロジェクトの `AGENTS.md` を読み込み、`toolsSettings` の許可リストを適用し、`/clear` にローカルで応答し、`kirocrew doctor` が古い `claude-agent-acp` を警告します。pi のセッションは agent spec が宣言する MCP サーバを持ちます（CHANGELOG v0.12.1節 74-82行）
- **起動と認証（v0.12.2）**: 起動直後に終了したハーネスは実際の終了ステータスを報告し、kiro のサインイン失敗は「未完了」と再試行ボタンで示され、`--auth-method` を拒否する Kiro CLI には更新を促します。自動承認を求める Claude セッションは外部の settings ファイルの横で Crew のツールを保ち、Codex の Crew サーバはゲートウェイのインスタンス環境を持ちます（CHANGELOG v0.12.2節 19行）
- **`kirocrew doctor`（v0.12.1）**: 選択中のバックエンドに kiro-cli または Claude のコンポーネントが無いと失敗し、KAS エンジンについては警告にとどめます（CHANGELOG v0.12.1節 137-140行）
- **steer の取り消し（v0.12.0）**: Kiro CLI ハーネスで、実行中のターンがまだ読んでいない steer を取り消し・編集・キューに入れられます（CHANGELOG v0.12.0節 238行）

出典: CHANGELOG.md v0.12.0節 194・216-218・223・232・238・316行、v0.12.1節 74-82・137-140行、v0.12.2節 19行（`b659923`）、v0.11.2 の Release 本文（`31ee6e4`）。仕様書: `harness-parity.md`・`harness-onboarding.md`・`acp-client.md`・`config.md`・`docs/guides/install.md`（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。

## v0.11.1での変更

本節は v0.10.0・v0.11.0・v0.11.1 の変更をまとめています。内容ごとに由来の版を明記します。CHANGELOG の日付は v0.10.0=2026-10-15、v0.11.0=2026-10-24、v0.11.1=2026-10-31 です。v0.11.0 以降の UI と CHANGELOG は、v0.10.0 以前の「crewmate」を「Mate」と呼びます（CHANGELOG v0.11.0節 74-75行）。公式ページ（Page updated 2026-10-20）は「crewmate」のままで、コード識別子・設定キー・API パスも crewmate のままです。v0.12.0 で UI の呼称は Mate から Bot に変わりました（[v0.12.0 以降の変更](#v0120-以降の変更)）。

### 既定のハーネスが Kiro CLI から KAS に変わった（v0.11.0）

**既定値が変わりました。** 保存した選択のない新規インストールは KAS で始まり、一覧では KAS が Kiro CLI より前に並び、「Kiro Agent」と表示されます。明示的に選んだ Kiro CLI は維持されます（CHANGELOG v0.11.0節 151-153行）。v0.12.2 の仕様書は、明示的に選んだ Kiro CLI の実際の起動先をさらに記述します（[v0.12.0 以降の変更](#v0120-以降の変更)）。

- 仕様書の記述: `agent.acp_backend` が未設定または `""` のときは選択なしで、既定は KAS です。Kiro CLI は選べる床として残り（v0.11.1 の記述は `GOVERNANCE_FLOOR_BACKEND`。v0.12.2 では `governance_floor_backend()` で、`oss` ビルドは Kiro CLI、エンタープライズビルドは KAS）、保存値は `"kiro"` です（`harness-parity.md` 89行 H1、`config.md` 110行）。未知または選べない明示的な選択は、ログを残して床に落ちます。選択なしで KAS が使えないときも、静かに床を選びます（`harness-parity.md` 91行 H3）。以上の行番号は v0.11.1 のものです（v0.12.2 では H1・H3 は 90行・92行）
- v0.9.0 以前は、未設定のときの既定が Kiro CLI でした（`ACP_BACKEND_KIRO`。v0.9.0 の `harness-parity.md` 89行）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | 既定のバックエンド |
> |---|---|
> | 公式 Agent Backends ページ（Page updated 2026-10-12・2026-11-11） | Kiro CLI を「Default backend」と記述（2026-11-11 でも同じ） |
> | CHANGELOG v0.11.0節 151-153行（2026-10-24）・`harness-parity.md` 89行（v0.11.1、`fe6f5be`） | 保存した選択のない新規インストールは KAS で始まる。未設定または `""` の既定は KAS |
>
> 公式ページの更新日（2026-10-12）は CHANGELOG v0.11.0（2026-10-24）より前でした。公式ページは 2026-11-11 に更新されましたが、「Default backend」の記述は Kiro CLI のままです。

既存インストールで `agent.acp_backend` が未保存のものが、更新後に KAS で起動するかどうかは**未確認**です。CHANGELOG は新規インストールだけを挙げ、仕様書 H1 は「未設定なら KAS」と記述します。移行処理の記述は読んだ範囲に見つかっていません。

出典: CHANGELOG.md v0.11.0節 151-153行（`fe6f5be`）、`harness-parity.md` 89行・91行、`config.md` 110行。

**出典**（既定ハーネス）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/harness-parity.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

### Pi が Crew の MCP サーバを受け取れるようになった（v0.10.0）

CHANGELOG v0.10.0節 302行は「pi sessions get Crew's MCP servers」と記述します。これは **v0.7.0 から続いていた「Pi は Crew の MCP ツールを受け取らない」という制約の解消**です。

- 仕組み（仕様書）: `pi-acp` は `session/new` の MCP 配列を受け取っても pi に渡しません。そこで Crew は、配列の構成を所有者限定の handoff ファイルに書き出します。ファイルはセッションの nonce に結び付き、AES-256-GCM で封印され、鍵はその spawn の環境だけが持ちます。Crew の封印されたゲート拡張がファイルを開き、pi の組み込み MCP（`pi.registerMcpServer`、`PI_MIN_VERSION` 以上）に各サーバを登録します（`harness-parity.md` 222-232行、`harness-onboarding.md` 784-806行。いずれも v0.11.1 の行番号で、v0.12.2 の `harness-parity.md` は 343-346行付近）
- pi 自身の `mcp.json`（ユーザー階層または信頼されたプロジェクト）に同名のサーバがあると、そちらが優先されます。拡張はその名前のツールを拒否します（同上）
- `sse` 形式のサーバは、pi がその transport を拒否するため登録されません（`harness-onboarding.md` 784-806行）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | Pi と Crew の MCP |
> |---|---|
> | 公式 Agent Backends ページ（Page updated 2026-10-12・2026-11-11） | 「does not receive Kiro Crew MCP tools」。`kirocrew doctor` がこの状態を報告する（2026-11-11 でも同じ） |
> | CHANGELOG v0.10.0節 302行（2026-10-15）・`harness-parity.md` 222-232行（v0.11.1、`fe6f5be`。v0.12.2 では 343-346行付近） | Pi のセッションは Crew の MCP サーバを受け取る。handoff ファイルとゲート拡張を経由する |

v0.11.1 で `kirocrew doctor` が Pi について何を報告するかは**未確認**です（doctor の仕様書に Pi の MCP の項目は見つかっていません。v0.14.0 の `cli.md` 2086-2125行の doctor 項目にも Pi の MCP の項目はなく、公式 `features/agent-backends/` 28行・39行は Pi の状態を `kirocrew doctor` が報告すると記述しています。未確認のままです）。

出典: CHANGELOG.md v0.10.0節 302行（`fe6f5be`）。

**出典**（Pi の MCP）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/harness-onboarding.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

### KAS を kiro-cli なしで動かす bundle 経路（v0.10.0、v0.11.0・v0.11.1 で拡張）

KAS は、従来の「Kiro CLI の ACP relay を通す」経路に加えて、Crew 自身が持つエンジンを kiro-cli なしで起動する **bundle 経路**を持ちます。公式 Agent Backends ページ（Page updated 2026-10-12）の「KAS は Kiro CLI の ACP relay を通じて動く」という記述は、relay 経路のものです。公式ページ（Page updated 2026-11-11）は KAS の行を「Kiro Agent」と表記し、「Use the built-in KAS engine」（既定オフ）を記述します。

- スイッチ: `agent.kas_bundle`（v0.11.1 時点の記述。v0.12.0 以降は、スイッチがオフでも kiro-cli が使えないときは Crew 自身のエンジンが選ばれます。[v0.12.0 以降の変更](#v0120-以降の変更)）。CHANGELOG v0.10.0節 299-301行は「off by default」と記述します。v0.11.0 以降のスイッチの場所は Settings → Developer → Feature Previews です（CHANGELOG v0.11.0節 154-157行）。`docs/guides/install.md` 594-596行は、このスイッチがすべてのプラットフォームで既定オフで、何も自動でオンにしないと記述します
- エンジンの導入: CLI の `kas` サブコマンド（`install`・`status`・`remove`）。sha256 で固定した `@kiro/agent` のビルドと Node を `<データホーム>/engines/kas/<版>/` に置きます（`cli.md` 384行、`acp-client.md` 3621-3700行）。インストーラ（`cli.sh`・`install.sh`）は、Kiro Crew のインストール後に既定で `kas install` を実行します。`--no-kas` で省略でき、失敗は警告にとどまります。`agent.kas_bundle` というスイッチは自動ではオンになりません（`cli.md` 384行。v0.11.1 の CHANGELOG 45-50行も「installers download Crew's built-in KAS engine by default (`--no-kas` skips it)」と記述）
- 認証: bundle 経路では Crew が認証の所有者で、`--auth-method cli` へのフォールバックはありません（`kas-auth.md` 23-27行）
- v0.11.0 は、デスクトップアプリが pin した KAS エンジンを同梱し、kiro-cli の同梱をやめ、利用者がインストールした kiro-cli を検出すると記述します（CHANGELOG v0.11.0節 154-157行）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | 内容 |
> |---|---|
> | 公式 Installation ページ（Page updated 2026-10-20） | デスクトップパッケージは tested Kiro CLI copy を含む |
> | CHANGELOG v0.11.0節 154-157行（2026-10-24） | アプリは kiro-cli の同梱をやめた |

`docs/guides/install.md` 578-580行は、デスクトップを含むどのインストールの後でも、default agent のために Kiro CLI のインストールとサインインを案内しています。v0.11.0 で既定が KAS になったこととの関係は、読んだ範囲に記述が見つかっていません（**未確認**）。

出典: CHANGELOG.md v0.10.0節 299-301行、v0.11.0節 154-157行、v0.11.1節 45-50行（`fe6f5be`）。

**出典**（KAS の bundle 経路）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/acp-client.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

### KAS の追加の挙動（v0.11.0・v0.11.1）

以下は CHANGELOG の記述です。対応する仕様書の記述は見つかっていません（`agent-host-contract.md` 627行に終了コード 2 の言及がありますが、hook の `executeHook` 出力が文脈ノートとしてだけ届くという別の話で、v0.11.1 の修正と同一かは判定できません）。

- **MCP（v0.11.0）**: MCP サーバからの elicitation に応答します。MCP の変更は実行中のセッションにその場で適用されます。`agent.kas_persist_mcp_sign_in`（v0.11.0・v0.11.1 では既定オフ。v0.11.2 以降は既定オン）で、リモート MCP のサインインをセッションをまたいで保持します（CHANGELOG v0.11.0節 158-161行。キーの動作は `acp-client.md` 2205行）
- **agent spec の尊重（v0.11.1）**: spec が許可した組み込みツールを、Crew 自身の検査を通過した後に自動承認します。spec が既定で拒否する場合、ゲートで許可されたシェルコマンドだけを通し、他を拒否します。spec が既定で拒否する場合、許可パス外へのファイル書き込みを拒否します。web 検索を、エンジンが期待する名前で登録します（CHANGELOG v0.11.1節 20-26行）
- **hook と環境（v0.11.1）**: agent spec の hook は、終了コード 2 のときだけツールをブロックします（kiro-cli と同じ）。MCP サーバには真偽値の環境フラグだけを渡し、秘密は渡しません。相対 prompt ファイルの `..` を許可します。再開した KAS セッションは、ターンが返らないとき履歴を再生します（同 20-26行）

出典: CHANGELOG.md v0.11.0節 158-161行、v0.11.1節 20-26行（`fe6f5be`）。

### Side Chat とほかのバックエンドの変更

- **Side Chat（v0.10.0）**: 読み取りツールを使える Side Chat が Claude Code・goose・KAS で動きます（CHANGELOG v0.10.0節 302-303行）。v0.11.0 は DeepSeek Harness でも動き、Kiro の side chat が認証情報のパスを拒否すると記述します（同 v0.11.0節 162-165行）
- **Claude Code の Side Chat の閉じ込め（仕様書）**: 読み取り専用の Side Chat は、組み込みの読み取りツール 5 種（Read・Grep・Glob・WebFetch・WebSearch）だけで起動し、MCP サーバは空、各ツールに `ask` ルールを付け、機密パスの読み取りを deny し、`disableAllHooks` を設定します（`claude-code-provider.md` 608-624行）。「[セキュリティ上の重要な境界](#セキュリティ上の重要な境界)」の事前承認のギャップとは別の、Side Chat 専用の閉じ込めです。同ファイル 626-636行の、ユーザーのグローバル `~/.claude` を継承する既知のギャップの節も引き続きあります
- **ステアリング・推論 effort・compaction（v0.10.0）**: 実行中の Claude Code・goose のターンにメッセージを送るとそのターンに差し込まれます。推論 effort の操作が goose と opencode に届きます。手動の `/compact` が KAS と pi で動きます（CHANGELOG v0.10.0節 296-298行）
- **実行中のターン（v0.11.0）**: 実行中の pi のターンをステアリングできます。opencode は実行中のターンへのメッセージ追加を受け付けます（CHANGELOG v0.11.0節 162-165行）
- **タスクごとのバックエンド指定（v0.10.0）**: `spawn_run` はタスクごとにバックエンドを取れます（CHANGELOG v0.10.0節 266-267行）。詳細は [06_autonomy.md](06_autonomy.md#v0111での変更subagent) を参照してください

出典: CHANGELOG.md v0.10.0節・v0.11.0節（`fe6f5be`）、`claude-code-provider.md`（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。

### capability card の区分（仕様書）

仕様書は、capability card の項目を user-facing（核となる7項目）・detail・security・operator・off-card の5つに分けます。全体の比較は `USER_FACING_LINES`・`DETAIL_LINES`・`SECURITY_LINES`・`OPERATOR_LINES`・`OFF_CARD_SETS` を読む、と記述します（`harness-onboarding.md` 186-203行）。ハーネスごとの値の一覧は、この仕様書には載っていません。

出典: `harness-onboarding.md`（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。

## v0.9.0での変更

本節の内容は v0.9.0 タグの CHANGELOG と仕様書で確認したものです。

- **KAS で予約名のテンプレートを持つ crewmate が動く**: KAS エンジンが予約している名前（`default` など）をテンプレートが使う crewmate は、拒否されずに KAS で動くようになりました。待機するツールが同じセッションの他のツールを止めることもなくなりました（CHANGELOG v0.9.0節 182-185行）
- **選択肢の食い違いの解消**: 上記「[選択できるハーネス](#選択できるハーネス)」のとおり、v0.9.0 の仕様書は8種を公開ビルドで選択可能と記述し、公式ページ・CHANGELOG と一致しました
- **Claude の既知のギャップの記述が変わった**: 上記「[セキュリティ上の重要な境界](#セキュリティ上の重要な境界)」の表の第3行を参照してください（`claude-code-provider.md` 569-587行）

出典: CHANGELOG.md v0.9.0節、`claude-code-provider.md`（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。

## v0.8.0での変更

すべて **Preview** で、**Developer Mode**（Settings → Developer）をオンにした場合にだけ選べます。（当時の記述です。現行のセレクタの場所は [概要](#概要) を参照してください）

- **DeepSeek Harness が選択肢に加わった**: Developer Mode をオンにし、Gateway ホストに `dsh` をインストールして、Developer ページの Agent Backend タブで選びます（CHANGELOG v0.8.0節 405-410行）。プロバイダのキーは、環境変数名を Settings → Secrets のエントリに対応づける `agent.deepseek_env` で渡します（公式 Configuration ページ Page updated 2026-10-20、公式 Agent Backends ページ Page updated 2026-10-12）。公式ページは起動を `dsh --profile acp` と記述します
- **キーの渡し方（仕様書）**: `harness-onboarding.md` 625-645行は、Crew が自身の secret vault からキーを渡し（`entitlement_source = host_vault`）、ハーネス側の subprocess 層が `/KEY|PASSWORD|SECRET|TOKEN/i` に一致する継承環境変数を子プロセスに渡さないという性質に依存すると記述しています。この性質は spawn 時に canary で検証され、守られていなければ Crew はセッションを拒否します。同ファイルは、キーはハーネスのプロセス自身の環境には残ると記述します。この内容は仕様書だけにあり、CHANGELOG と公式ページは説明していません
- **ツール呼び出しの経路**: DeepSeek Harness は自前のサンドボックスがツール呼び出しを決めるため、Crew はゲートプラグインを組み込み、そのロードマーカーを最初のプロンプトの前に読み戻して、ツール呼び出しが Crew の許可ゲートに届くことを確認します（`harness-parity.md` 27-34行、`harness-onboarding.md` 570-590行）
- **KAS**: ダッシュボードのトランスクリプトに出るウェルカムメッセージと Powers が、KAS のセッションにも届くようになりました（CHANGELOG v0.8.0節 415-416行）。エージェント仕様のフックと権限が KAS バックエンドで効くようになり、KAS 上の sub-agent の起動が拒否されずに承認カードに届くようになったこと（同 558-560行）、KAS バックエンドで Kiro Crew のツール呼び出しがすべて「unattested」として拒否されていた不具合が直ったこと（同 648-649行）も、CHANGELOG は記述しています

出典: CHANGELOG.md v0.8.0節、<https://kiro.dev/docs/crew/features/agent-backends/>（Page updated 2026-10-12）、<https://kiro.dev/docs/crew/configuration/>（Page updated 2026-10-20）、`harness-parity.md`・`harness-onboarding.md`（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。

## v0.7.0での変更

すべて **Preview** で、**Developer Mode**（Settings → Developer）をオンにした場合にだけ選べます。（当時の記述です。現行のセレクタの場所は [概要](#概要) を参照してください）

- **OpenCode が選択肢に加わった**: Gateway ホストに `opencode` バイナリをインストールし、Developer ページの Agent Backend タブで選びます（CHANGELOG 271-274行）
- **Crew 自身のツールが OpenCode と Codex のセッションにも届く**: Claude と同じ方法で届きます。ただし OpenCode のセッションは、Crew のサーバのツールが1つでも無効化されていると、そのサーバ全体を外します（CHANGELOG 275-277行）
- **Codex でポリシーにブロックされたツール呼び出しが、チャットを黙って終了させなくなった**。インストール済みの App が登録するエージェントは KAS で起動し、ファイル名ではなく宣言した名前で解決されます（CHANGELOG 278-280行）
- **Pi が選択肢に加わった**: Gateway に `pi` と `pi-acp` の両方をインストールします。セレクタは不足しているコンポーネントを示し、ツール権限のゲートを検証できないセッションは拒否されます。**Pi のセッションは Kiro Crew の MCP ツールを持たない**ため（`kirocrew doctor` が報告）、Subagent・スケジューリング・メモリのツールが必要な場合は別のバックエンドを選びます（CHANGELOG 284-290行）。**これは v0.7.0 時点の記述です。v0.10.0 以降の Pi は Crew の MCP サーバを受け取ります**（[v0.11.1での変更](#v0111での変更)）
- **バックエンドの一覧化と goose の追加**: Developer → Agent Backend が、行ごとに capability card（できること・MCP 設定の扱い）を持つハーネスの一覧になりました。goose が選択可能なバックエンドに加わり、Codex と OpenCode のセッションが compaction に対応しました（CHANGELOG 415-418行）
- **修正**: 管理された KAS バックエンドのセッションがタイムアウトせずに開始する、バックエンドのツール承認プロンプトがキャンセルとして読まれずに届く、codex・opencode・goose・pi のセッションが最初のプロンプトの前に拒否されなくなった（CHANGELOG 612-615行）

出典: CHANGELOG.md v0.7.0節（`c67c506`）、<https://kiro.dev/docs/crew/features/agent-backends/>（Page updated 2026-09-25。v0.9.0 時点の同ページは DeepSeek Harness の追加を除いて差分なし）。

## 未確認事項

- KAS の正式名称（公式ページ（Page updated 2026-11-11）は表の行を「Kiro Agent」と表記し、`agent-host-contract.md` 85行は「Kiro's agent service」と記述するが、略称の展開は確認できていない。v0.11.1 で `kas-auth.md` を精読したが、展開は記述されていない）
- capability card に表示される項目の値（公式ページ（Page updated 2026-11-11）は card を現行の情報源とするが、ハーネスごとの値は一覧化していない。v0.11.1 の `harness-onboarding.md` は項目の区分を記述するが、値の一覧は載せていない。[v0.11.1での変更](#v0111での変更)参照）
- 既存インストールで `agent.acp_backend` が未保存のものが、v0.11.0 以降に KAS で起動するか（CHANGELOG は新規インストールだけを挙げ、仕様書は「未設定は KAS」と記述する。v0.12.2 でも、`config.md` の既定値を置き換える項目の表（708-745行）に `agent.acp_backend` の行は見つかっていない）
- `kirocrew doctor` が Pi について報告する内容（公式ページは Page updated 2026-11-18 でも Crew の MCP を受け取らない状態を報告すると記述するが、v0.10.0 以降は Pi が Crew の MCP サーバを受け取る。`harness-onboarding.md` 782-790行の Pi の節に doctor の Pi の MCP の項目は見つかっていない）
- v0.11.0 で既定が KAS になったことと、`docs/guides/install.md` の「default agent のために Kiro CLI をインストールしてサインインする」案内（v0.11.1 では 578-580行）との関係。v0.12.2 の同ファイル 47-56行は「kiro-cli がインストールされサインインできるときは relay、そうでなければ同梱の KAS エンジン」と記述するが、案内との関係を直接説明する記述は見つかっていない
- v0.11.1 の KAS 関連の修正（agent spec の尊重・hook・環境フラグ）に対応する仕様書の記述（CHANGELOG のみで確認できる）

> **解消済み**:
>
> - 「`agent.acp_backend` の既定値」（本サイトの記述は、v0.11.0 以降の既定は KAS。公式ページの「Default backend」との食い違いは継続）: `harness-parity.md` 89行（`99e6253`。v0.7.2（`c67c506`）では84行、v0.6.0（`8575209`）では74行）で `ACP_BACKEND_KIRO` と確認できていました。**v0.11.0 で既定は KAS に変わっています**（上記「設定キー」節と[v0.11.1での変更](#v0111での変更)参照）
> - 「Codex・OpenCode・Pi・goose が `BASELINE_SELECTABLE_BACKENDS` に含まれるか」: v0.9.0 で含まれると確認できました（上記「選択できるハーネス」節参照）。選択肢の数の食い違いは v0.9.0〜v0.11.1 では一致していましたが、v0.12.0 で再び食い違っています（同節）

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/features/agent-backends/>
- 公式（セキュリティ）: <https://kiro.dev/docs/crew/security/>
- セキュリティモデル: [09_security.md](09_security.md)
- アーキテクチャ: [01_architecture.md](01_architecture.md)
- 設定キー: [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)
- 更新履歴: [02_update/01_changelog.md](../02_update/01_changelog.md)
