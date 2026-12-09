# エージェント・スキル・Steering

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://kiro.dev/docs/crew/capabilities/>（agents/agent-templates/skills/steering/hooks/prompts配下）
- agents: Page updated 2026-11-11
- agent-templates: Page updated 2026-10-12
- steering: Page updated 2026-10-12
- hooks: Page updated 2026-11-18
- skills: Page updated 2026-09-25
- prompts: Page updated 2026-09-12

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/steering-viewer.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/context-management.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.12.0〜v0.12.2での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/steering-viewer.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（同上）: <https://kiro.dev/docs/crew/capabilities/hooks/>（Page updated 2026-11-18）、<https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-11-11）、<https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-11-18）、<https://kiro.dev/docs/crew/bots/>（Page updated 2026-11-11）
**出典**（v0.11.1での変更。v0.10.0・v0.11.0 由来の内容を含む）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/steering-viewer.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/agent-host-contract.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/context-management.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.7.0での変更）: <https://kiro.dev/docs/crew/capabilities/skills/>（Page updated 2026-09-25）、<https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-10-20）、<https://kiro.dev/docs/crew/capabilities/agent-templates/>（Page updated 2026-10-12）
**出典**（v0.14.0 での再検証・`hooks.batch_write_guard`・`SessionLaneChanged`・Kiro Powers・Bots の割当）: <https://kiro.dev/docs/crew/capabilities/hooks/>（Page updated 2026-11-18）、<https://kiro.dev/docs/crew/capabilities/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/agent-plugins.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [画面名: Customize（旧 Agent Capabilities）](#画面名-customize旧-agent-capabilities)
- [エージェント設定](#エージェント設定)
- [エージェントの切り替え](#エージェントの切り替え)
- [スキル](#スキル)
- [`skill://` によるIDE/CLIとの往復](#skill-によるidecliとの往復)
- [Hooks](#hooks)
- [Steering](#steering)
- [v0.13.0〜v0.14.0での変更](#v0130v0140での変更)
- [v0.12.0〜v0.12.2での変更](#v0120v0122での変更)
- [v0.11.1での変更](#v0111での変更)
- [v0.9.0での変更](#v090での変更)
- [v0.8.0での変更](#v080での変更)
- [v0.7.0での変更](#v070での変更)
- [未確認事項](#未確認事項)

---

## 画面名: Customize（旧 Agent Capabilities）

v0.9.0 の CHANGELOG は「Agent Capabilities is now Customize」と記載しています（CHANGELOG v0.9.0節 150-152行）。公式 agents ページ（Page updated 2026-11-11）は導線を「Customize → Agents」と記載しています。公式 Knowledge ページ（Page updated 2026-11-18）も「Customize -> Knowledge」です。一方、公式 agent-templates・skills・steering・prompts の各ページ（Page updated 2026-09-12〜2026-10-12）と公式 hooks ページ（Page updated 2026-11-18）は「Agent Capabilities →」のままです。v0.12.0 の CHANGELOG は Bedrock Knowledge Base の導線を「Capabilities > Knowledge > Sources」と書いています（CHANGELOG v0.12.0節 228行）。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> - CHANGELOG v0.9.0節、公式 agents ページ（Page updated 2026-11-11）、公式 Knowledge ページ（Page updated 2026-11-18）: 画面名は **Customize**
> - 公式 agent-templates（2026-10-12）・steering（2026-10-12）・hooks（2026-11-18。v0.12.2 対応時点は 2026-11-11。v0.14.3 の固定時点でも15・110行は「Agent Capabilities → Hooks」）・skills（2026-09-25）・prompts（2026-09-12）ページ: 画面名は **Agent Capabilities**
> - CHANGELOG v0.12.0節 228行: **Capabilities**（「Capabilities > Knowledge > Sources」）
>
> v0.9.0 の仕様書 `steering-viewer.md` 3行は「The Steering tab under Customize」と記載しています。

本ページでは、導線を「Customize（旧 Agent Capabilities）→ …」の形で示します。

**出典**: CHANGELOG.md v0.9.0節 150-152行（`99e6253`）
**出典**: <https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-11-11）、<https://kiro.dev/docs/crew/capabilities/hooks/>（Page updated 2026-11-18）、<https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-11-18）
（仕様書: `steering-viewer.md` 3行。v0.12.2 の 3行も「The Steering tab under Customize」。参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## エージェント設定

エージェント設定は `~/.kiro/agents/` に置かれるファイル（`*.json`。v0.7.0 からは YAML frontmatter 付きの Markdown ファイル単体も可。「[v0.7.0での変更](#v070での変更)」参照）で、kiro-cliに「どう振る舞うか」（システムプロンプト・有効なツール・MCPサーバ）を指示します。詳細は [01_architecture.md](01_architecture.md) を参照してください。v0.11.0 以降の Mate（v0.12.0 で Bot に改称。v0.10.0 以前・公式 agents ページでは crewmate）は、`~/.kiro/mates/agents/` に自分のエージェントファイルを持ちます（「[v0.11.1での変更](#v0111での変更)」「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」参照）。

## エージェントの切り替え

Slackでは `!agent <name>` または `!agent off` というowner専用コマンドでアクティブなエージェントを切り替えられます（全新規セッションに適用）。エージェント解決の優先順位は「スレッド上書き（`!agent`）→チャネル単位の上書き→設定された既定値→標準の `kirocrew` フォールバック」の順です。

## スキル

Markdownファイル（`~/.kiro/crew/skills/{name}/SKILL.md`）で、任意のYAML frontmatter（`name`・`description`・`always`）を持ちます。ネストしたディレクトリもサポートされます（例: `skills/utils/tiny-url/SKILL.md`）。

**ソース優先順位**（プロジェクトレベルが勝つ）: `$KIROCREW_PROJECT_DIR/skills/` → `builtin_skills/`（バンドル済み）。初回起動時に `~/.kiro/crew/skills/` へ自動コピーされます。

**プロジェクトスキル（`<project>/.kiro/skills`）**: 上記の `$KIROCREW_PROJECT_DIR/skills/`（`~/.kiro/crew/skills/` にコピーされる同期元）とは別のソースです。そのプロジェクトに結び付いたセッションで、コピーせずにその場で discovery され、ソースは `kiro-workspace` と表示されます。読み込むにはディレクトリ単位の明示的な許可（consent）が必要で、`skills.project_skills_enabled`（既定 true）を false にすると、許可の有無にかかわらず何も読み込みません（`memory-skills-hooks.md` v0.9.0 3571-3575行・3620-3622行。v0.7.2 では 2902-2952行）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### 読み込み方式

公式 skills ページ（Page updated 2026-09-25）は次の3モードを示しています。

| モード | 動作 |
|-------|------|
| **Always-on** | `always: true` のスキルは、対象となるセッションごとに全文が注入されます |
| **On-demand**（既定） | エージェントは使用頻度でランク付けしたインデックス（各スキルの名前・説明・パス）を受け取り、直接読むか `skill_search` で他のスキルを探します |
| **Triggered** | `skills.max_triggered` が0より大きいとき、メッセージに一致したスキルが注入されます |

`skills.max_triggered` の既定は `0` で、メッセージごとのトリガー注入は無効ですが、on-demand の読み込みと `skill_search` は無効になりません。正の整数を設定すると、メッセージごとに最大その数のトリガー一致スキルを注入します。frontmatter の `triggers` は `max_triggered` が正のときだけ意味を持ちます（公式 skills ページ）。v0.6.0 時点の公式ページは On-demand スキルを「loaded only when your message matches the skill's trigger keywords」と説明していましたが、v0.7.2 時点以降の記述は上表に改められています（公式 skills ページは Page updated 2026-09-25 のまま、v0.9.0 の取得時点でも同じ記述です）。

> v0.7.0 の CHANGELOG 419-422行は「`skills.max_triggered` defaults to 0 … (set a positive integer to restore the old behaviour)」を v0.7.0 の変更として記載しています。一方、v0.6.0 の仕様書（`memory-skills-hooks.md` 1373行、`config.md` 1019行）も既定を0と記載しています。

**Discovery（`skills.lazy_load`、既定 true）**: **既定値が変わりました（v0.6.0以前は false）**。v0.9.0 の仕様書は、on-demand セットの提示方法を次のように記載します（`config.md` 3813-3821行、`memory-skills-hooks.md` 3912-3916行）。

- **true（既定）**: 使用頻度でランク付けした上限付きのインデックス（各スキルのパスと、省いたファミリーを示す1行）
- **false**: より短いエントリ（最大8件の名前と短い用途、短いキーワードで `skill_search` を使う案内）。8件のうち最大6件はユーザー自身のスキル、残りは使用頻度順で上位の残りのスキルです（`config.md` 3817-3820行）
- どちらの値でも、Crew が背景情報に充てる基準値（固定 33,000文字）は拡大しません（`memory-skills-hooks.md` 6135行）
- `always: true` の必須の本文は、合計で `PINNED_SKILL_BODIES_CAP`（99,000 UTF-8バイト）を共有します。超過したときは黙って切り捨てず、`SkillContextCapacityError` になります（`memory-skills-hooks.md` 3937-3940行）

v0.6.0 の仕様書では、`skills.lazy_load` は「OFFなら全件をランク付けなしで当時の基準値165,000文字の中にダンプ、ONなら常時オンのスキルを全文注入＋使用頻度で上位K件」という切り替えでした（`memory-skills-hooks.md` v0.6.0 989-990行）。

`skills.lazy_load` の既定値の変更と上記の挙動: 本内容は v0.7.2 タグの仕様書で確認したもので、CHANGELOG/Release 本文（「A small fix.」）は説明していません。v0.9.0 タグの仕様書でも同じ内容を確認しています。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> - `config.md` 4728-4734行（v0.11.1 では 4267-4275行、v0.9.0 では 3813-3821行）: 既定（`lazy_load=true`）のエントリは使用頻度順のインデックスで、最大8件の名前を並べる短いエントリは `lazy_load=false` のとき。`memory-skills-hooks.md` 4685-4689行（v0.11.1 では 4261-4265行、v0.9.0 では 3912-3916行）も、既定を「the usage-ranked index with a family hint」、false を「a shorter search pointer」と記載
> - `memory-skills-hooks.md` 7226-7229行（v0.11.1 では 6611-6614行、v0.9.0 では 6197-6200行）: 「The default discovery entry lists up to eight names and short purposes」と記載し、既定のエントリが最大8件の名前を並べるとしている
>
> この食い違いは v0.7.2 の仕様書にも同じ形でありました（v0.7.2 では `memory-skills-hooks.md` 4637-4638行）。v0.9.0・v0.11.1・v0.12.2 でも継続しています（文言は v0.11.1 と同じです）。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
> （参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

### 用途の区別

「LLMツールの仕組み」として、MCPツール（`kirocrew-cron`・`kirocrew-core`のようなネイティブツール）が**LLM向けの操作すべてに優先されます**。スキルは**オンデマンドの知識のためだけ**にあり、CLIコマンドのラッパーとしては使いません（MCPツールを使う）。

## `skill://` によるIDE/CLIとの往復

エージェント設定は `skill://` というグロブパターンでスキルを参照でき、これによりCrew・Kiro IDE・Kiro CLI 間でスキルの往復ができます。この仕組みは `annotate_skills_with_agents` がエージェントJSONを解析し、`skill://` グロブを事前展開して各スキルと照合する形で実装されています。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> エージェントが独自の `skill://` マッピングを持つときのスキル本文の扱いについて、v0.12.2 の仕様書2ファイルの記述が異なります。
>
> - `memory-skills-hooks.md` 4700-4701行（v0.11.1 では 4276-4277行、v0.9.0 では 3927-3928行）: 「A `skill://` mapping restricts availability, not eager body delivery」（マッピングは利用できる範囲を絞るもので、本文を先に配るものではない）
> - `config.md` 4735-4736行（v0.11.1 では 4274-4275行、v0.9.0 では 3820-3821行）: 「An agent with its own `skill://` mapping gets neither -- those skills arrive as complete instructions」（どちらのエントリも受け取らず、スキルは完全な指示として届く）
>
> この食い違いは v0.7.2 の仕様書にも同じ形でありました（v0.7.2 では `memory-skills-hooks.md` 3189-3190行、`config.md` 2730-2731行）。v0.9.0・v0.11.1・v0.12.2 でも継続しています（文言は v0.11.1 と同じです）。KAS の `skill://` の範囲に関する v0.12.0 以降の記述（「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」参照）は、この食い違いを解消も追加もしません。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
> （参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

## Hooks

Kiro Crew には、本ページの出典上、2種類のフック設定が登場します。両者の関係（どちらが他方を置き換えるか等）は一次情報で確認できません。

- **`config.json` の `hooks` 節**: `hooks.py` がconfig駆動のフック機構を提供します（`auto_approve_tools`・`auto_deny_tools`・`confirm_tools`・`auto_replies`・`transforms`・`context_rules`。PreToolUseゲート等）。deny が approve に優先します（`memory-skills-hooks.md` 6304-6311行。v0.11.1 では 5790-5797行、v0.9.0 では 5400-5406行）。v0.12.0 以降は `hooks.batch_write_guard` も加わりました（「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」参照）。`confirm_tools` は v0.11.1 の仕様書にあり、v0.9.0 の仕様書にはありません（「[v0.11.1での変更](#v0111での変更)」参照）。詳細はセキュリティ節（[09_security.md](09_security.md)）で扱います
- **Hooks ページで管理するフック**（下記）: 公式 hooks ページ（Page updated 2026-11-11）が記載する、トリガー・マッチャー・アクションを持つフックです

公式 hooks ページは Page updated 2026-10-12 の版で全面的に書き換えられ、Page updated 2026-11-11 の版は Kiro Crew 0.12.0 以降の2つの節（KAS のターンでの `~/.kiro/hooks` のスクリプト、メッセージングチャネルのターン）を記載しています。Page updated 2026-10-12 の版の本文は取得済みの一次情報になく、差分は確認していません（「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」参照。v0.7.2 時点の公式ページは `~/.kiro/crew/hooks/`（または `.kiro/hooks/`）の JSON ファイルと `SessionStart`・`PostFileSave` などのイベント名を記載していました。v0.9.0 の取得時点のページと v0.9.0 の仕様書は、保存先を `~/.kiro/crew/hooks.json` と記載しており、一致しています）。

### 管理と構造

- **ダッシュボード**: Customize（旧 Agent Capabilities）→ Hooks で、フックの表示・作成・編集・削除ができます。各フックはトリガー・アクション・任意のマッチャーを示します
- **保存先**: `~/.kiro/crew/hooks.json`。プロバイダ所有のフックはダッシュボードで読み取り専用で、プロバイダの設定に残ります（公式 hooks ページ。仕様書 `memory-skills-hooks.md` 6467行も `hooks.json` と記載。v0.11.1 では 5551行）
- **構造**: **トリガー**（いつ実行するか）、**マッチャー**（任意。どのイベントで実行するかを絞る）、**アクション**（シェルコマンド1つ、または選んだ Skills をコンテキストに読み込む）の3つです

### 自動で発火する5つのイベント

| トリガー | 発火するとき |
|---------|-------------|
| `AgentSpawn` | 新しいエージェントセッションが始まるとき |
| `UserPromptSubmit` | エージェントにメッセージが送られるとき |
| `PreToolUse` | ツールが始まる前 |
| `PostToolUse` | ツールが終わった後 |
| `Stop` | エージェントのターンが終わるとき |

**マッチャー**: `PreToolUse`・`PostToolUse` はツール名に対するグロブ（完全一致・`prefix*`・`*suffix`・`*text*`・`*`）です。`AgentSpawn`・`UserPromptSubmit`・`Stop` はメッセージまたは最終返信のテキストに対して、グロブ、大文字小文字を区別しない正規表現、パイプ区切りの contains のいずれかを使います。

### テスト専用の Kiro Agent の6イベント

Hooks の編集画面は、Kiro Agent（KAS バックエンド）由来の6つのイベント名も保存できます。公式 hooks ページは、このうちどれも Crew 0.8 では自動で発火せず、**Test** がこれらのフックを実行する唯一の方法で、各フックは無効の状態で保存されると記載しています。マッチャーは取りません。

| トリガー | 想定される場面 | 行の状態 |
|---------|---------------|---------|
| `PreTaskExecution` | spec タスクが始まる前 | `not fired yet` |
| `PostTaskExecution` | spec タスクが完了した後 | `not fired yet` |
| `FileCreated` | Kiro Agent がファイルを作った後 | `never fires` |
| `FileEdited` | Kiro Agent がファイルを保存した後 | `never fires` |
| `FileDeleted` | Kiro Agent がファイルを削除した後 | `never fires` |
| `UserTriggered` | フックを手動で実行したとき | `never fires` |

（v0.12.2 時点の記述。v0.14.0 では `ALLOWED_HOOK_EVENTS` は12件で、`SessionLaneChanged` は発火するイベントに変わりました。上の「v0.13.0〜v0.14.0での変更」）仕様書も、`ALLOWED_HOOK_EVENTS` は11件（自動で発火する5件と、`hooks.HOOK_EVENTS_KAS_ONLY` の6件）で、後者の6件は「registrable but fired by nothing」（登録できるがどこからも発火されない）と記載しています（`memory-skills-hooks.md` 6643-6644行。v0.11.1 では 5643-5645行。この記述は別イベント `SessionLaneChanged` の節の中にあり、その節自体は未実装の仕様を扱うと断っていますが、3つのイベント集合の現状は同じ箇所に書かれています）。CHANGELOG v0.8.0節 411-413行は、イベントピッカーが11個の Kiro Agent トリガーのフックを書けるようにし、Test でいつでも実行できると記載しています（公式 hooks ページの「自動5件＋テスト専用6件」と合わせると11件です）。公式ページの「None fires automatically in Crew 0.8」は版が「0.8」のまま、Page updated 2026-11-11 のページにも残っています（`capabilities__hooks.md` 58行）。v0.9.0・v0.12.2 の仕様書にも矛盾する記述は見つかりません。

### アクション

**コマンドアクション**: シェルコマンドを1つ実行します。環境変数 `KIROCREW_HOOK_EVENT` と `KIROCREW_HOOK_CONTEXT` が渡され、標準入力にイベントの JSON が入ります。シェルは POSIX では `/bin/sh`、Windows では `%ComSpec%` で、フックはプラットフォーム間で移植できないため、必要ならプラットフォームごとにコマンドを書きます（`memory-skills-hooks.md` 6467-6475行。v0.9.0 では 5548-5560行）。

フックには Gateway の環境がそのまま渡りません。渡るのは `PATH`・ホームと一時ディレクトリ・ロケール・TLS の信頼設定・`KIROCREW_HOME` だけです。`AWS_PROFILE` や `VIRTUAL_ENV` のような値は、コマンドの中で設定するか、絶対パスを使います（公式 hooks ページ。仕様書 `memory-skills-hooks.md` 6552-6560行は、許可リスト `_HOOK_BASE_ENV_KEYS` に含まれない環境変数を持ち込めない旨を記載しています。v0.11.1 では 5585-5593行）。

終了コードの意味は次のとおりです。

- `0`: `PreToolUse` を許可します。`AgentSpawn` と `UserPromptSubmit` では、標準出力がモデルのコンテキストに入ります
- `2`: `PreToolUse` の呼び出しを拒否し、標準エラー出力をモデルに返します
- それ以外の終了、タイムアウト、クラッシュ: `PreToolUse` をブロックします（fail closed）
- ほかのイベントでは、0 以外の終了は警告を記録し、ターンは続きます

`Stop` のフックは、もう1ターンを要求できます。終了コード `0` で、標準出力が `{"decision": "block", "reason": "<text>"}` の形のとき、理由を注入してエージェントを続行させます。それ以外の標準出力は無視されます。この JSON の形は、公式 hooks ページの HTML で確認したものです（`.md` companion では該当箇所が空文字になっています）。

`PreToolUse` のフックが止められるのは、Gateway が承認を握っているときだけです。Kiro CLI が既に承認した呼び出しは、フックがイベントを報告するだけで止められません。

**Skills アクション**: コマンドを空にして Skills を選ぶと、サブプロセスを起動せずに選んだ Skills をコンテキストに読み込みます。`AgentSpawn` または `UserPromptSubmit` でだけ使えます。ほかのトリガーとアクションの組み合わせは、効果のない状態で保存されず、拒否されます。

### ダッシュボードからの作成

1. Customize（旧 Agent Capabilities）→ Hooks を開く
2. **New Hook** を選び、名前を付けてイベントを選ぶ
3. ツールイベントにはグロブのマッチャー、メッセージイベントにはグロブ・正規表現・contains を選ぶ
4. コマンドを1つ追加する。`AgentSpawn` と `UserPromptSubmit` では、空にして Skills を選ぶこともできる
5. 保存する。自動イベントのフックは保存時に有効になり、Kiro Agent の6イベントのフックは無効で保存される
6. **Test** で保存したフックを実行し、終了コード・標準出力・標準エラー出力を確認する

新しい自動イベントのフックは、テストする前に発火することがあります。コマンドがまだライブの呼び出しをゲートする準備ができていないときは、先に `PreToolUse` のフックを無効にします。Gateway の再起動は不要です（公式 hooks ページ）。

### Preview・Developer Mode の扱い

CHANGELOG v0.8.0節 405行の見出しは「More backends, and hooks you can author (Preview)」です。同節で「with Developer Mode on」という条件が付くのは DeepSeek Harness の項目（406-409行）だけで、フックの項目（410-413行）に条件の記載はありません。公式 hooks ページ（Page updated 2026-11-11）にも Preview・Developer Mode の語はありません。v0.12.0〜v0.12.2 の CHANGELOG の Hooks の項目（v0.12.0節 280-282行）にも Preview の記述はありません。**フックの編集画面が Preview 扱いかどうかは、一次情報で確認できません。**

**出典**: <https://kiro.dev/docs/crew/capabilities/hooks/>（Page updated 2026-11-11）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
出典: CHANGELOG.md v0.8.0節 405-413行（`99e6253`）。

## Steering

公式 steering ページ（Page updated 2026-10-12）は、Steering ファイルを、ワークスペースから起動したすべてのセッションに適用される Markdown のルールと説明しています。

- **置き場所**: プロジェクトの `.kiro/steering/*.md`。Gateway がそのワークスペースから起動したとき（またはアクティブなプロジェクトをそのディレクトリにしたとき）、すべてのセッションがこれらのファイルの内容を継承し、エージェントは永続的な指示として受け取ります。変更は次のセッションから有効で、再起動は不要です
- **ダッシュボード**: Customize（旧 Agent Capabilities）→ Steering で、Steering ファイルの表示・編集・追加ができます。一覧は各ファイルの inclusion モードも表示し、管理するファイルではそのモードを設定できます
- **inclusion モード**: 仕様書 `steering-viewer.md` 16-24行は、`always`・`fileMatch`・`manual`・`auto` の4種を記載し、宣言が無いか認識できない値のときは `always` として報告すると記載しています

### フォルダの Additional steering（v0.8.0 で追加）

フォルダの設定で **Additional steering** のディレクトリを追加できます（公式 steering ページ。CHANGELOG v0.8.0節 249-253行）。

- 各エントリは、存在する絶対パスか、`~` で始まるパスです。1フォルダに最大16件まで追加できます。ネットワークパス、機微なパス、存在しないフォルダ、実体が重複するパスは拒否されます
- チャットは、自分のフォルダと祖先フォルダの一覧を引き継ぎます。これらは、既存のプロジェクト・エージェント・crewmate の Steering に、どのエージェントバックエンドでも加わります
- チャットを移動すると次のターンからフォルダの Steering が変わり、実行中のターンは開始時のコンテキストを保ちます
- 追加できるのはダッシュボードの owner だけです

仕様書 `config.md` 352-408行は、公式ページにない次の詳細を記載しています。

- 読み込まれるのは各ディレクトリの `**/*.md` のうち inclusion が `always` または未指定のものです。`manual`・`auto`・`fileMatch` のファイルは読み込まれません
- 1エントリは4096文字までです。検証に失敗すると 400 `steering_dirs_invalid` になります
- アプリまたは crew-member の権限による追加は 403 `steering_dirs_forbidden` で拒否されます。空のリストへの更新（クリア）はすべての呼び出し元に許可されます
- 解決は祖先から累積します（根の祖先が先、子孫が後）。実体が同じパスは、最初の1件だけを残します

仕様書 `steering-viewer.md` 91行は、Steering タブの作成・更新・削除について、incognito・temporary・ゲストのセッションからは読み取りのみで、さらにダッシュボードの owner を要求し、owner でない呼び出しは 403 `owner_only` になると記載しています。読み取りは owner に限られません。

**出典**: <https://kiro.dev/docs/crew/capabilities/steering/>（Page updated 2026-10-12）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/steering-viewer.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
出典: CHANGELOG.md v0.8.0節 249-253行（`99e6253`）。

## v0.13.0〜v0.14.0での変更

- **Bots は専用ページに移りました**: 公式 `bots/` 配下の4ページの担当は [18_bots.md](18_bots.md) です（v0.12.2 までは本ページに暫定割当）
- **`hooks.batch_write_guard` は既定オンです（v0.13.0 以降）**: v0.12.2 までは既定オフでした。拒否の条件は「読み取りと一緒に送られた書き込みのうち、エージェントがまだ見ていない ID や値を引用するもの」に絞られました（CHANGELOG 0.13.0節 328行、`config.md` 4099行。`hooks.batch_write_guard_commands` は既定で空リスト）
- **フックのイベント**: `memory-skills-hooks.md` 8071-8082行は、`SessionLaneChanged`（ボードのレーン遷移）を発火するイベントとして記述し、`HOOK_EVENTS` は6件、`ALLOWED_HOOK_EVENTS` は12件（6件と `HOOK_EVENTS_KAS_ONLY` の6件）と書いています。公式 `capabilities/hooks/`（Page updated 2026-11-18）は、自動発火の5イベント（43-52行）とテスト専用の6イベント（64行。「None fires automatically in Crew 0.8」）を記述し、`SessionLaneChanged` は記述していません。公式と仕様書の記述が異なります。裁定しません（v0.12.2 の「矛盾する記述は見つかりません」は成り立たなくなりました）
- **Rescan hooks folder（0.13.0 以降）**: 公式 `capabilities/hooks/` 23行。プロジェクトのフォルダの agent が宣言する `hooks` は、フォルダごとに Turn on するまで KAS で走りません（27行）
- **Kiro Powers（Agent Plugins）**: **Customize → Kiro Powers** は、インストール済みの Kiro Powers を一覧表示するだけで、有効化しません（CHANGELOG 0.13.0節 337-339行、`agent-plugins.md` 冒頭 1-18行。発見と検証だけを行う client）
- **フォルダの Additional steering の更新**: v0.14.0 の `config.md` は、アプリ／メンバーの principal には空への更新を許可し、owner でないダッシュボードのセッションには、`steering_dirs` を送る更新を 403 `owner_only` で拒否すると記述します（旧記述の「すべての呼び出し元に許可」は v0.9.0 時点）。CHANGELOG に対応する説明は見つかっていません
- **`skills.lazy_load` の既定のエントリの形（継続）**: `config.md` 5476-5480行は、`lazy_load=false` を「最大8名の短いエントリ」とし、独自の `skill://` マッピングを持つエージェントはそのどちらも得ず、完全な指示を受けると記述します。`memory-skills-hooks.md` 5768-5770行は、既定を「ファミリのヒント付きの利用順の索引」、`false` を「短い検索の案内」と記述し、同 5790-5791行は `skill://` マッピングが利用可否を制限し本文の即時配信は制限しないと記述します。8806-8810行は、既定の discovery entry が最大8名の名前と短い用途を並べ、うち最大6名を利用者自身のスキル、残りを順位の高い残りのスキルとすると記述します（`config.md` 5477行は同じ「最大8名」を `lazy_load=false` のエントリとして記述）。仕様書内の記述は一致せず、本サイトは裁定しません
- **画面名**: 公式 `capabilities/`（Page updated 2026-11-18）は見出しが「Agent Capabilities」（5・9行）で、21行は「Customize → Kiro Powers」と書き、同一ページ内でも混在します。公式 `features/knowledge/` は「Customize -> Knowledge」です

**出典**: <https://kiro.dev/docs/crew/capabilities/hooks/>・<https://kiro.dev/docs/crew/capabilities/>（いずれも Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.0〜v0.12.2での変更

v0.12.0（CHANGELOG 日付 2026-11-05 / Release 公開日 2026-11-05）・v0.12.1（2026-11-09 / 2026-11-10）・v0.12.2（2026-11-11 / 2026-11-12）の CHANGELOG と、v0.12.2 タグの仕様書、公式ページで確認できる、本ページの範囲に関わる変更です。経由版の v0.11.2（2026-11-03 / 2026-11-04）の CHANGELOG 版節は v0.12.x のタグにありません。3つの版（v0.12.0〜v0.12.2）の CHANGELOG に「Before you upgrade」節はありません。項目ごとに由来する版を示します。

### 呼称: Bot（v0.12.0）

v0.12.0 の CHANGELOG は、Mates が画面・プロンプト・言語のすべてで Bots と呼ばれるようになり、Bots の行・`/members` ページ・コマンドバーの Bot の行が常に表示される（Preview のスイッチなし）と記載しています（CHANGELOG v0.12.0節 196-198行）。本ページは、説明用語を **Bot（v0.12.0 で Mate から改称。v0.11.2 までは Mate、v0.10.0 以前は crewmate）** と表記します。

- 公式 agents ページ（Page updated 2026-11-11）は「Mates (Preview)」の見出しと「crewmate」を使い、「In Kiro Crew 0.11, enable Settings → Developer → Feature Previews → Mates」と記載しています（`capabilities__agents.md` 84-86行）
- 公式 bots ページ（Page updated 2026-11-11）は「Kiro bots」と呼び、「with Settings → Developer → Feature Previews → Crewmates on」という Preview の導線も記載しています（`bots.md` 46行）
- 仕様書の識別子・パスは変わっていません。Mate（Bot）のエージェントファイルは v0.12.2 の仕様書でも `~/.kiro/mates/agents/` です（`crew-mode.md` 4125行・4300行）
- Bot の `.kirobot` エクスポートは、古い `.crewjam` と `.crewmate` のファイルも取り込みます（CHANGELOG v0.12.0節 200行）

Preview かどうかについて、CHANGELOG v0.12.0節 198行（Preview スイッチなし）と、公式 agents・bots ページ（Preview の導線を記載）の記述は一致していません。本サイトは裁定しません。下の節（v0.11.1 以前）は、当時の記述のとおり Mate・crewmate と書いています。

### Hooks（v0.12.0）

- **KAS のターンで、自分の `~/.kiro/hooks` のフックスクリプトが走ります**: 公式 hooks ページは、Kiro Crew 0.12.0 以降、自分の `~/.kiro/hooks` フォルダの実行可能なフックスクリプトが Kiro Agent（KAS）のターンでも、Kiro CLI のハーネスと同様に走ると記載しています。Hooks ページでオフにしたスクリプトはオフのままです（公式 hooks ページ `.md` 21行）。CHANGELOG は、pre-tool のフックが終了コード 2 で終わるとツールをブロックすると記載しています（CHANGELOG v0.12.0節 280行）
- **メッセージングチャネルのターンでも、Hooks ページのフックが走ります**: 0.12.0 以降、Hooks ページに保存した `UserPromptSubmit` と `Stop` のフックが、メッセージングチャネルのターンでも走ります。`AgentSpawn`・`PreToolUse`・`PostToolUse` のフックはそこでは走りません。終了コード 0 のフックの標準出力と、終了コード 2 のフックの `BLOCKED:` の行は、フックのコンテキストとしてプロンプトに入ります。チャネルの `Stop` のフックは、次のターンを要求できません。エージェント自身の `hooks` は、それを実行するハーネスに残ります（公式 hooks ページ 25-27行）。CHANGELOG は、1:1 の Slack DM でも走ると記載しています（CHANGELOG v0.12.0節 280行）。仕様書は、フックの `prompt` が、ダッシュボードのターンとチャネルのターンのどちらでも、モデル向けに組み立てたプロンプトではなく、ターンのメッセージであると記載しています（`memory-skills-hooks.md` 6478-6490行）
- **`hooks.batch_write_guard`**（v0.12.2 までは既定オフ。v0.13.0 以降は既定オン）: 有効にすると、同じ並列バッチの中で読み取りと一緒に送られた書き込みを、引数が推測になるため拒否します（CHANGELOG v0.12.0節 282行）。関連する設定 `hooks.batch_write_guard_commands`（リスト、既定は空）とともに、`config.md` 3546行が `config.json` の `hooks` 節の設定として記載しています（`config.md` に記載があるのは v0.12.1 の版からです）。上の「[Hooks](#hooks)」の `hooks.confirm_tools` と並ぶ、`config.json` 側の設定です

### スキル

- **KAS のスキルの範囲**（v0.12.0 の仕様書で確認。CHANGELOG v0.12.1節 63-70行の「KAS reads a kiro-cli agent spec the way kiro-cli does」が一般的な記述として対応）: KAS は `cli.json` を読まないため、継承の切り替えが効きません。Crew は、kiro-cli の経路と同じ範囲になるよう、エージェント仕様の `skill://` のマッピングから、範囲外のスキルを拒否する `permissions` の規則を1つ追加します。範囲が空のエージェント（継承できないエージェント、または継承を切ったワークスペース）は、すべてのスキルを拒否します。規則を追加した射影は、セキュリティイベント `kas_skill_scope_denied` を1件記録します。失敗したときは規則を足さず、警告を出して、KAS の既定のツリーでセッションを始めます。名前なしの `kirocrew`・`kirocrew-worker` と、範囲が KAS の既定のツリーとちょうど同じ場合は、規則を足しません（`memory-skills-hooks.md` 4784-4830行）。KAS が黙って読み込まない SKILL.md（front matter なし、`name` または `description` なし、YAML が解析できない、既定のツリーでは名前が `[a-z0-9-]` の範囲外または説明が 1024 UTF-16 単位を超える）の扱いも同じ箇所にあります
- **`inclusion: always` はスキルを常時オンにしません**（v0.12.1 の仕様書で確認。仕様書だけで確認）: 上の「[読み込み方式](#読み込み方式)」の Always-on にするのは `always: true` だけです。`inclusion: always` を書いて `always: true` がないスキルは、保存したファイルごとに警告が出て、オンデマンドのままです（`memory-skills-hooks.md` 4680行）
- **Add Skill ダイアログ**: v0.12.0 の CHANGELOG は、Add Skill と Add Server のダイアログが、検索語を打つ前に Popular（人気）のリストで開くと記載しています（CHANGELOG v0.12.0節 224行）。仕様書は、スキルを探す・取り込む画面を「the dashboard's Add Skill dialog」と呼びます（`memory-skills-hooks.md` 5194行。v0.11.1 では「Skills → Discover panel」）。公式 skills ページ（Page updated 2026-09-25）は「Settings → Skills → Discover」のままです。本サイトは裁定しません

### Steering

- **Bot（member）のセッションの Steering の読み込み**（仕様書だけで確認。CHANGELOG に対応する説明なし）: 64件の上限（`_MAX_DOCUMENTS`）を超えた Steering は、ターンを拒否せずに読み飛ばします。Steering は `inclusion` が分かってから並べ順に採用し、読み込まれない条件付きのファイルはスロットを取りません。UTF-8 でないバイト列（Windows PowerShell 5.1 の既定の UTF-16 など）の Steering は読み飛ばし、注記にファイル名を出します。`inclusion` が `always`・`fileMatch`・`manual`・`auto` 以外の値は `always` として読み、警告を出します。絶対パスで宣言したリソースのうち、root の外へ出るシンボリックリンク（クラウドデスクトップの `~/workplace` など）は、読まずに注記します（`memory-skills-hooks.md` 2092-2154行。`_MAX_DOCUMENTS` の記述は v0.12.1 の仕様書で確認）
- **Claude バックエンドと KAS**: Claude バックエンドのセッションは、ワークスペースの Steering とプロジェクトの `AGENTS.md` を読み込み、compaction の後にも戻します（CHANGELOG v0.12.1節 74-78行）。v0.12.2 の CHANGELOG は、KAS に、自動で含まれうる Steering ファイルを、ツリー全体ではなくパスで送ると記載しています（CHANGELOG v0.12.2節 17行）

**出典**: <https://kiro.dev/docs/crew/capabilities/hooks/>（Page updated 2026-11-11）、<https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-11-11）、<https://kiro.dev/docs/crew/bots/>（Page updated 2026-11-11）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-mode.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。導入版の確認は v0.12.0 = `f315771`、v0.12.1 = `8591f3d` のタグ）
出典: CHANGELOG.md v0.12.0節 196-200行・224行・280-282行、v0.12.1節 63-78行、v0.12.2節 17行（`b659923`）。

## v0.11.1での変更

v0.10.0（CHANGELOG 日付 2026-10-15）・v0.11.0（2026-10-24）・v0.11.1（2026-10-31）の CHANGELOG と、v0.11.1 タグの仕様書で確認できる、本ページの範囲に関わる変更です。項目ごとに由来する版を示します。3つの版の CHANGELOG に「Before you upgrade」節はありません。

### 呼称: Mate と、Mate のエージェントファイル（v0.11.0）

- **呼称**: v0.11.0 の CHANGELOG は、Mates ページ・ロスター・ダイアログ・設定の行・チャットのヘッダが、crewmate と表示していた箇所で Mate と表示すると記載しています（CHANGELOG v0.11.0節 74-75行）。本ページは、説明用語を **Mate（v0.10.0 以前・公式ページでは crewmate）** と表記します。公式 agents ページ（Page updated 2026-10-20）は「crewmate」のままです。コード識別子・設定キー・API パスは crewmate のままです。この違いについて、本サイトは裁定しません。v0.12.0 で呼称が Bot に変わりました（「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」参照）。下の v0.9.0 以前の節は、当時の記述のとおり crewmate と書いています
- **エージェントファイル**: v0.11.0 の CHANGELOG は、すべての Mate が `~/.kiro/mates/agents/` の下に自分のエージェントファイルを持ち、既存の Mate は起動時に1回だけ移行されると記載しています（CHANGELOG v0.11.0節 67-70行）。仕様書も、Mate が所有するエージェントファイルを `~/.kiro/mates/agents/` に置き、`~/.kiro/agents/` には置かないと記載しています（`crew-mode.md` 3569-3572行）。「[エージェント設定](#エージェント設定)」の `~/.kiro/agents/` は、Mate 以外のエージェントの置き場所です。Mates ページと Crew mode の詳細は本ページでは扱いません
- **Mate のスキル**: CHANGELOG は、Mate が自分の worker セッションにスキルを渡すと記載しています（CHANGELOG v0.11.0節 67-70行）

### スキル

- **組み込みスキル**: v0.11.0 は組み込みの `living-ui` スキルを加えました。ウィジェットとダッシュボードページでの動き・フォーカス・表示の作法を、エージェントに教えるスキルです（CHANGELOG v0.11.0節 181-183行）。v0.10.0 では、Mate（当時の呼称は crewmate）が `dashboard` スキルで自分のページを書けるようになりました（CHANGELOG v0.10.0節 253-255行）
- **使えないスキルは注入されない**（v0.11.0）: そのターンで使えないスキルは注入されません。例として `computer-use` は、そのセッションの Computer Use が off のとき、トリガーが一致しても選ばれません（CHANGELOG v0.11.0節 190-193行、`context-management.md` 265-268行）
- **仕様書だけで確認した項目**（CHANGELOG の v0.10.0・v0.11.0・v0.11.1 節に説明なし。`skills.max_triggered` の既定は 0 なので、トリガーに関する次の2点は既定では働きません）
  - **トリガー語の大文字小文字**: 既定では大文字小文字を区別せずに照合します。`=` を前置した語句は、書いたとおりの大文字小文字で現れた場合だけ発火します（`=Word` は「Word」に一致し「word」に一致しません。`context-management.md` 261-265行）
  - **一致の判定に使う文**: 人が書いたリクエストです（`skill_trigger_text`）。ダッシュボードが前置するサブエージェント通知などは含みません。回復や Continue の継続ターンなど、人が書いていないターンでは何も一致せず、何も選ばれません（`context-management.md` 270-276行）
  - **`skills.extra_paths`**: Settings → Skills は、1行1パスの複数行入力で編集します。64項目・各4096文字までで、読み込み側が拒否したパスは保存時ではなく読み込み時に読み飛ばされます（`memory-skills-hooks.md` 5047-5052行、`config.md` 4254-4261行）
  - **Kiro Crew が生成するエージェント**: プロンプトがスキルを名指すものには `skill://` のエントリが付きます。以前はスキル検索の範囲が空で、エージェントが自分の手順書を見つけられませんでした（`memory-skills-hooks.md` 4388-4395行）
  - **プロジェクトの `.kiro/skills` の直下のシンボリックリンク**: その項目は読み込まれず、プロジェクトルートごとに1回、WARNING が出ます。リンクは全て列挙されます（`memory-skills-hooks.md` 4033-4042行）
  - **レジストリの検索・インストールの失敗**: ユーザーに理由が届くようになりました。コードは `rate_limited`・`not_found`・`refused`・`unavailable` で、文面は300文字までです（`memory-skills-hooks.md` 4684-4690行）

### Hooks

- **`hooks.confirm_tools`**（仕様書だけで確認。CHANGELOG の3節と v0.9.0 の仕様書に記載なし）: `config.json` の `hooks` 節に加わりました。`auto_approve_tools` と同じ書式のツール名パターンで、一致した呼び出しは常に承認を求めます。一致する MCP サーバの静的な許可（`allowedTools`・`autoApprove`）は外れ、呼び出しは承認の門を通ります。`auto_approve_tools` の許可より優先され、呼び出しを拒否はしません（`memory-skills-hooks.md` 5792行、`docs/architecture/mcp.md` 418-430行）
- **agent spec のフックの終了コード**（v0.11.1）: KAS では、agent spec のフックは終了コード 2 のときだけツールをブロックします（kiro-cli と同じ。CHANGELOG v0.11.1節 24-25行）。Kiro Crew は、KAS・goose・opencode のターンループで agent spec のフックを自分で発火します（`agent-host-contract.md` 635行）。上の「Hooks」節の「それ以外の終了、タイムアウト、クラッシュ: `PreToolUse` をブロックします（fail closed）」は、公式 hooks ページのフック（`hooks.json`）の記述です。agent spec のフックは `hooks.json` のフックとは別の設定です。終了コードの規則が両者で同じかどうかは、一次情報で確認できていません

### Steering: フォルダの Additional steering をエージェントが提案できる（仕様書だけで確認）

エージェントが `propose_change(kind="folder.steering", ...)` で変更を提案し、人が自分のブラウザでカードを適用する経路が加わりました。追加は `widen`、削除だけは `tighten` です。Undo は、フォルダが適用後の値のままのときに前の一覧へ戻します。他の保存が先に入っていると 409 `steering_dirs_changed` です。MCP ツール呼び出しが持つ内部資格での書き込みは、2か所の書き込み口で拒否されます（`config.md` 439-465行）。CHANGELOG に説明はありません。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-mode.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/agent-host-contract.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/context-management.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.10.0節 253-255行・v0.11.0節 67-75行・181-183行・190-193行・v0.11.1節 24-25行（`fe6f5be`）。

## v0.9.0での変更

v0.9.0 の CHANGELOG（v0.9.0節）で、本ページの範囲に関わる変更です。v0.8.0・v0.9.0 の CHANGELOG に「Before you upgrade」節はありません。

- **画面名の改称**: Agent Capabilities は Customize になりました（CHANGELOG v0.9.0節 150-152行）。公式ページの表記の違いは「[画面名: Customize（旧 Agent Capabilities）](#画面名-customize旧-agent-capabilities)」を参照してください
- **信頼できないチェックアウトの agent spec のフック**: 信頼できないチェックアウトの agent spec にあるフックは、ターンループに届かなくなりました（CHANGELOG v0.9.0節 176-178行の「Security and access」の段落）
- **crewmate の呼称**（v0.11.0 以降の CHANGELOG と UI は Mate と表記します。「[v0.11.1での変更](#v0111での変更)」参照）: v0.8.0 の CHANGELOG は Preview を「the Crew Members preview」と呼び（CHANGELOG v0.8.0節 338行）、v0.9.0 時点の公式 agents ページ（Page updated 2026-10-20）は同じ Preview を Settings → Developer → Feature Previews → **Crewmates** と呼んでいます。本サイトは裁定せず、両方の呼称を示します

公式 agents ページ（Page updated 2026-10-20）は、Preview の Crewmates 機能で、各 crewmate が表示名・プライベートメモリ・ワークスペース・agent template・既定モデル・任意のトリガーを持つと記載しています。**Preview の機能です**（Settings → Developer → Feature Previews → Crewmates を有効にします）。crewmate のメモリは [04_memory-and-learning.md](04_memory-and-learning.md) の「Crewmate のプライベートメモリ（Preview）」を参照してください。

### スキル（仕様書だけで確認した項目）

次の3件は v0.9.0 タグの仕様書で確認したもので、v0.8.0 タグ・v0.7.2 タグの仕様書には記載がありません。CHANGELOG（v0.8.0節・v0.9.0節）と公式ドキュメントは説明していません。

- **`skills.lazy_load` の書き換え（アップグレード時に1回）**: 0.6.x 以前の Kiro Crew は `skills.lazy_load: false` を `config.json` に書き出しており、当時の `false` は全件の一覧を意味していました。v0.7.0 以降は `false` が短いエントリを選びます。仕様書 `config.md` 797-862行は、`meta.lastTouchedVersion` が 0.6.x 以前などの条件を満たす設定からこの値を、アップグレード時に1回だけ削除し（既定の `true` が適用されます）、WARNING を1行出すと記載しています。条件を満たさない設定と、その後に `kirocrew config set skills.lazy_load false` で選んだ値はそのまま残ります。**この項目は仕様書だけに記載があり、公式ドキュメントと CHANGELOG には記載がありません**
- **トリガーしたスキルの本文は、セッション内で最初に一致したときだけ**: `skills.max_triggered` を正の整数にしてトリガー注入を有効にしたとき、仕様書は、一致したスキルの本文がプロバイダセッションで最初に一致したときだけ全文で入り、同じセッションでの2回目以降の一致は 1 行のポインタ（`[Relevant skills for this message]`）に切り替わると記載しています。新しいセッション、compaction 後の最初のターン、エージェントの変更で記録がリセットされます。確認済みのプロジェクトスキルは一致のたびに本文が入ります。記録はセッション512件、1セッションあたり64スキルの LRU で上限が決まっています（`context-management.md` 243-256行・270-295行）。`skills.max_triggered` の既定は 0 なので、既定ではこの挙動は働きません。**この項目は仕様書だけに記載があり、公式ドキュメントと CHANGELOG には記載がありません**。v0.7.2 と v0.8.0 の同ファイルは、一致したスキルの本文を既定で全文注入すると記載していました（v0.8.0 の `context-management.md` 217-218行）
- **`skill_search` の読み取りの上限**: `action="read"` の1回の読み取りは最大 `SKILL_READ_CAPACITY`（99,000 UTF-8バイト）です。本文がこれに収まらないとき、`offset`・`limit` を渡さない読み取りは拒否され、本文のサイズ・上限・ページングのパラメータが示されます。`offset`・`limit` を渡すと行単位でページングされ、次の `offset` がヘッダに入ります（`memory-skills-hooks.md` 4047-4066行）。**この項目は仕様書だけに記載があります**

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/context-management.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

出典: CHANGELOG.md v0.9.0節 150-152行・176-178行（`99e6253`）。
**出典**: <https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-10-20）

## v0.8.0での変更

v0.8.0 の CHANGELOG（v0.8.0節）、公式 agents／agent-templates ページ、v0.9.0 タグの仕様書で確認できる変更です。（スキルのうち、v0.8.0 タグの仕様書に記載がなく v0.9.0 タグで初めて確認できた3件は「[v0.9.0での変更](#v090での変更)」の「スキル（仕様書だけで確認した項目）」に置いています）

### エージェントテンプレートと crewmate

- **Agent templates タブ**: Customize（旧 Agent Capabilities）→ Agent templates で、インストール済みのテンプレートが origin 別に並びます。自分のテンプレートは作成・複製・編集・削除でき、package と built-in のテンプレートは読み取り専用です（編集可能なコピーは **Duplicate** で作ります）（公式 agent-templates ページ。CHANGELOG v0.8.0節 294-300行）
- **テンプレートからの開始**: **Chat with this template** は共有の既定メモリを使う1回限りのセッションです。**Enroll as crewmate** は専用メモリを持つ名前付きの crewmate を作ります。登録済みのテンプレートには **Already enrolled as a crewmate** と表示されます
- **Schedule ページ**: Agent の一覧は **Crewmates** と **Agent templates** に分かれます。crewmate のジョブはその crewmate のワークスペースとメモリで動きます。Agent template のジョブは既定 crewmate のワークスペースとメモリで動き、crewmate を新たに作りません
- **crewmate の表示名**: Customize（旧 Agent Capabilities）→ Agents の crew フォームの **Display name** は、ダッシュボード全体での表示名です。id は引き続きスケジュールと CLI を決めます（CHANGELOG v0.8.0節 301-303行。公式 agents ページ）
- **同名スキルの区別**: 2つのパッケージが同じ名前のスキルを持つとき、エージェントエディタのスキルピッカーとチップが、それぞれの場所を表示します。スキルカタログの読み込みに失敗したときは、理由を表示します（CHANGELOG v0.8.0節 304-306行）
- **継承の既定**: Kiro CLI の設定で継承する既定値をオフにした crewmate は、グローバルの Steering を受け取らなくなりました（CHANGELOG v0.8.0節 570-571行）

crewmate は Preview の機能です（Settings → Developer → Feature Previews → Crewmates。CHANGELOG v0.8.0節は同じ Preview を「Crew Members preview」と呼んでいます）。テンプレートの継承（Follow the parent template）は Kiro バックエンドのみです（「[v0.7.0での変更](#v070での変更)」参照）。

### スキル

- **always-on スキルが収まらない場合**: 信頼されたプロジェクトの `always: true` スキルは、`PINNED_SKILL_BODIES_CAP` の共有枠に数えず、別の枠で扱います。収まらないスキル、または読めないスキルは、セッション全体を失敗させずにスキップします。確認済みのプロジェクトスキル本文の別枠は 24,750文字です（`memory-skills-hooks.md` 3941-3946行・6195-6196行）。CHANGELOG v0.8.0節は、プロジェクトの always-on スキルが収まらないとき、または SKILL.md が UTF-8 でないときは、警告を出してスキップすると記載しています（669-670行）
- **ファイルの文字コード**: BOM 付き（UTF-8）の `config.json`・`mcp.json`・SKILL.md は、ほかのファイルと同じように読まれます（CHANGELOG v0.8.0節 686-688行）。仕様書は、UTF-16 の SKILL.md と、本文が `<!doctype` または `<html` で始まる SKILL.md はスキルとして扱わず、警告を出してその行だけを外すと記載しています（`memory-skills-hooks.md` 3722-3745行）
- **スキルの承認と再インストール**: Skills の承認待ちは、承認が拒否された理由を表示し、クリックの前に失敗する候補に印を付けます（CHANGELOG v0.8.0節 561-563行）。スキルの再インストールで新しいコピーを書けなかったときは、手元のコピーを保ちます（CHANGELOG v0.8.0節 568行）

### フック

- **KAS バックエンドでの agent spec のフック**: agent spec のフックと権限が、KAS バックエンドで有効になりました（CHANGELOG v0.8.0節 558-559行）
- **Hooks ページ**: Kiro Agent の11個のトリガーでフックを書けるようになりました（CHANGELOG v0.8.0節 411-413行）。詳細は上記「[Hooks](#hooks)」を参照してください

出典: CHANGELOG.md v0.8.0節 294-306行・558-563行・568行・570-571行・669-670行・686-688行（`99e6253`）。
**出典**: <https://kiro.dev/docs/crew/capabilities/agent-templates/>（Page updated 2026-10-12）、<https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-10-20）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/context-management.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.7.0での変更

v0.7.0 の CHANGELOG と、公式 skills／agents／agent-templates ページ（v0.9.0 の取得時点の Page updated は skills 2026-09-25・agents 2026-10-20・agent-templates 2026-10-12）で確認できる変更です。スキルの読み込みモードの説明と `skills.lazy_load` の既定値は「[読み込み方式](#読み込み方式)」を参照してください。

- **エージェントを Markdown 1ファイルで書ける**: `~/.kiro/agents` に YAML frontmatter 付きの Markdown で書いたエージェントは、対になる JSON なしで一覧に表示され、使えます。エージェントピッカーはテンプレートを crew member と並べて表示します（member としては登録しません）。エージェントは、tag manager で設定した権限のもとで `chat_tag` ツールを使い、セッションをボードのタグ間で移動できます（CHANGELOG 410-414行）
- **親テンプレートの継承（Kiro バックエンド）**: Customize（旧 Agent Capabilities）→ Agents → エージェントの **Capabilities** ペインで **Follow the parent template** をオンにし、能力ごとに次を選びます。親テンプレートが変わると、取り込む差分を確認してから適用します（公式 agent-templates ページ「Follow a parent template」／CHANGELOG 239-243行）
  - **Inherited**: 親の現在値を使い、親の変更に自動で追従します
  - **Override**: 親の変更にかかわらず、エージェント自身の値を保ちます
  - **Removed**: その能力をこのエージェントでは抑止します（後の親の変更も含みます）。選択を変えるまで続きます
- **テンプレートの編集とフォーク**: エージェントの **Agent Template** ペインで、親テンプレートに従っていないエージェントのモデルとスキルをその場で編集できます。最初の編集で共有テンプレートを変えずに私的コピーをフォークし、**Customized** マーカー、テンプレートと異なるフィールド数のライブ表示、保存内容のプレビュー、**Save as new template** を表示します（公式 agent-templates ページ／CHANGELOG 244-248行）。フォークしたコピーには親テンプレートの変更が流れ込みません（公式 agent-templates ページ「Fork a private copy」）
- **リポジトリからスキルをインポート**: **Settings → Skills → Discover** で、公開 GitHub リポジトリの1スキルまたは全スキルを取り込めます。アドレスは `owner/repo`・`owner/repo@ref`・`owner/repo:path`・`owner/repo@ref:path` の形式で、インストール時に解決したコミットに固定されます。インポートはスナップショットで、購読ではありません。新しいリビジョンは同じアドレスを再インポートして確認・適用します。エージェントは `skill_fetch` でレジストリのスキルを確認できますが、インストールはダッシュボードでの操作です（公式 skills ページ「Import from a repository」／CHANGELOG 422-423行）

出典: CHANGELOG.md v0.7.0節 239-248行・410-414行・419-425行（`c67c506`）。
**出典**: <https://kiro.dev/docs/crew/capabilities/skills/>（Page updated 2026-09-25）、<https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-10-20）、<https://kiro.dev/docs/crew/capabilities/agent-templates/>（Page updated 2026-10-12）

## 未確認事項

- 本ページの記述は公式 `capabilities/` 配下と `memory-skills-hooks.md`・`config.md` で確認済み。ただし v0.11.1 の仕様書2ファイルの間で、次の2点の記述が食い違っており、本サイトは裁定していません（どちらも v0.7.2 から継続）
  - `skills.lazy_load` の既定（true）のときに提示されるエントリの形（「[読み込み方式](#読み込み方式)」参照）
  - 独自の `skill://` マッピングを持つエージェントでのスキル本文の扱い（「[`skill://` によるIDE/CLIとの往復](#skill-によるidecliとの往復)」参照）
- 画面名は、CHANGELOG v0.9.0節・公式 agents ページ・公式 Knowledge ページ（Customize）と、公式の他の capabilities ページ（Agent Capabilities）、CHANGELOG v0.12.0節 228行（Capabilities）で表記が異なります（「[画面名: Customize（旧 Agent Capabilities）](#画面名-customize旧-agent-capabilities)」参照）。CHANGELOG の v0.10.0〜v0.12.2 節に画面名の再改称の記述は見つからず、v0.12.2 の仕様書 `steering-viewer.md` 3行は Customize のままです。本サイトは裁定していません
- Hooks の編集画面が Preview 扱いかどうかは、一次情報で確認できません（「[Preview・Developer Mode の扱い](#previewdeveloper-mode-の扱い)」参照）。v0.9.0〜v0.12.2 の CHANGELOG に追加の記述は見つかりません
- 公式 hooks ページの「None fires automatically in Crew 0.8」は版が「0.8」のままの記述です。v0.12.2 の仕様書（`memory-skills-hooks.md` 6643-6644行。v0.11.1 では 6044-6045行）にも矛盾する記述は見つかりません。公式 hooks ページは Page updated 2026-11-11 に更新されましたが、この記述（`.md` 58行）は更新後も版が「0.8」のままです
- `config.json` の `hooks` 節と `hooks.json` のフックの関係は、一次情報で確認できません。v0.11.1 で `hooks.confirm_tools` が `config.json` 側に加わりましたが、両者の関係の説明はありません。agent spec のフックと `hooks.json` のフックの終了コードの規則が同じかどうかも、確認できません。v0.12.0 で `hooks.batch_write_guard` も `config.json` 側に加わりましたが、関係の説明はありません。公式 hooks ページ（Page updated 2026-11-11）は、エージェント自身の `hooks` はそれを実行するハーネスに残ると記載しています（`.md` 25行）が、`config.json` の `hooks` 節との関係は述べていません
- 仕様書だけに記載があり、公式ドキュメントと CHANGELOG に記載がない項目: `skills.lazy_load` の書き換え、トリガーしたスキルの本文の重複排除、`skill_search` の1回の読み取りの上限、フォルダの Additional steering の詳細（4096文字・403/400 のコード）、`hooks.confirm_tools`、トリガー語の `=` 前置、`skills.extra_paths` の入力、フォルダの Additional steering のエージェント提案カード
- Mate（v0.12.0 で Bot に改称）のエージェントファイルが `~/.kiro/mates/agents/` にあること（v0.12.2 の仕様書 `crew-mode.md` 4125行・4300行でも同じパスです。Bot への改称後のパスの記述は、仕様書・公式ページに見つかりません）を「[エージェント設定](#エージェント設定)」の `~/.kiro/agents/` の説明とどう並べるかは、人の判断を待っています。本ページは両方の事実を示すに留めています
- Bot（v0.12.0 で Mate から改称。公式 agents ページは「Mates (Preview)」「crewmate」）が Feature Preview かどうかは、出典間で記述が一致しません。CHANGELOG v0.12.0節 198行は Preview のスイッチなしで常に表示されると記載し、公式 agents ページ（Page updated 2026-11-11）は「In Kiro Crew 0.11, enable Settings → Developer → Feature Previews → Mates」、公式 bots ページ（Page updated 2026-11-11）46行は「Feature Previews → Crewmates」の導線を記載しています。本ページの v0.9.0・v0.8.0 の節にある「Preview の機能です」は、当時の公式 agents ページの記述に基づきます。本サイトは裁定していません
- v0.11.1 の CHANGELOG にある KAS エンジンの変更（許可されたシェルコマンドの扱い、許可パス外の書き込みの拒否、MCP サーバへ渡す env とシークレット、再開した KAS セッションの履歴の再生。CHANGELOG v0.11.1節 20-27行）と、v0.12.1・v0.12.2 の CHANGELOG の KAS エンジンの項目（v0.12.1節 63-70行、v0.12.2節 17行）のうち、スキルの範囲と Steering の送り方以外は、本ページの範囲との関係を確認しておらず、仕様書での裏付けも確認していません。本ページでは扱いません
- Memory V2・`src/` 由来の値（builtin App 数など）は `src/` の解析が必要なため、本ページでは扱いません

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/capabilities/>
- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
- アーキテクチャ: [01_architecture.md](01_architecture.md)
- セキュリティ: [09_security.md](09_security.md)
- メモリと学習: [04_memory-and-learning.md](04_memory-and-learning.md)
