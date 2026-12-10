# Workflows（conductor・ワークフローライブラリ）

> **本ページは Kiro Crew（OSS）の仕様です。**
> Kiro CLI / Kiro IDE / Kiro Web の同名機能とは仕様が異なる場合があります。
> Crew は main ブランチが日次で動く OSS のため、仕様が変わることがあります。

**出典**: <https://kiro.dev/docs/crew/features/workflows/>
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/workflows.md>
（参照: 2026-09-13 / commit `8575209` / 版 v0.6.0）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/pipeline-conductor.md>
（参照: 2026-09-13 / commit `8575209` / 版 v0.6.0）
**出典**: <https://kiro.dev/docs/crew/features/workflows/>（Page updated 2026-09-25）
**出典**（v0.7.0での変更・永続化されたワークフロー呼び出し）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{workflows,taskq}.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**: <https://kiro.dev/docs/crew/features/workflows/>（Page updated 2026-10-12）・<https://kiro.dev/docs/crew/configuration/>（Page updated 2026-10-20）
**出典**（v0.8.0・v0.9.0での変更・ライブラリの保存先・`ctx` の概要）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{workflows,decisions,babysit-pr-watch,agent-interrupt-controller,monitor-architecture,session-work-ledger,pipeline-conductor}.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.8.0・v0.9.0での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.10.0〜v0.11.1での変更・conductor の既定パトロール・ワークフローの再実行・監視ループ）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{workflows,monitor-architecture,babysit-pr-watch,config}.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.10.0〜v0.11.1での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.12.0 以降の変更・`ctx` のポート・`effort`・conductor の既定パトロール・Ultra Mode）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/{workflows,monitor-architecture,babysit-pr-watch,crew-mode,taskrunner,subagent}.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.12.0〜v0.12.2での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**: <https://kiro.dev/docs/crew/configuration/>（Page updated 2026-11-11）。<https://kiro.dev/docs/crew/features/workflows/>は v0.12.2 の固定時点では Page updated 2026-10-12 のまま変更なし（v0.14.0 の固定時点は Page updated 2026-11-18。[v0.14.0 での変更](#v0140-での変更)参照）
**出典**（v0.14.0 での再検証・Conductor mode の GA・パトロールの既定値・`ctx.agent` の引数）: <https://kiro.dev/docs/crew/features/workflows/>（Page updated 2026-11-18）、<https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-11-24）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/workflows.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/monitor-architecture.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [概要](#概要)
- [Subagent・Task Runner との使い分け](#subagenttask-runner-との使い分け)
- [使う場面のパターン](#使う場面のパターン)
- [`session_send`（セッション横断のメッセージ配送）](#session_sendセッション横断のメッセージ配送)
- [組み込みの conductor](#組み込みの-conductor)
- [グローバルワークフローライブラリ](#グローバルワークフローライブラリ)
- [エージェントが制御する監視ループ](#エージェントが制御する監視ループ)
- [Workflows アプリ](#workflows-アプリ)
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

**v0.5.0 で conductor とワークフローライブラリが追加され、v0.6.0 で監視ループのエージェント制御などが加わりました。v0.7.0 では PR の structured watch とワークフロー呼び出しの永続化が加わり**（[v0.7.0での変更](#v070での変更)）、**v0.8.0 で監視ループの起床判定（wake judge）と crew log の既定オンが、v0.9.0 で conductor の既定パトロールが加わりました**（[v0.8.0での変更](#v080での変更)・[v0.9.0での変更](#v090での変更)）。

公式ページはワークフローを「**明示的なステージを通じて多数のエージェントをオーケストレーションする、人が書いた Python スクリプト**」と定義し、並列実行・出力の連結・次へ進む前の結果検査を行うと説明します。

公式ページは「You rarely write one by hand: describe the goal in plain English and the agent usually authors the script for you」とも記述しています（多くの場合エージェントがスクリプトを書く）。

## Subagent・Task Runner との使い分け

公式ページが示す使い分けです。

| 用途 | 使うもの | 参照 |
|---|---|---|
| **仕様書からの単一の自律実行** | Task Runner | [06_autonomy.md](06_autonomy.md) |
| **会話内のアドホックな並列実行** | Subagent | [06_autonomy.md](06_autonomy.md) |
| **多数のエージェントにまたがる再現可能な構造** | **Workflows**（本ページ） | — |

公式ページは「Workflows are for when you need repeatable structure across many agents」と記述します。また「Under the hood, a workflow coordinates the same background agents you can spawn yourself」とあり、各ステージは Subagent にファンアウトして結果を待ち、合成した出力を次のステージへ渡します。**ワークフロースクリプトが構造（どのステージがどの順で走るか、「完了」の定義）を持ち、各エージェントが実作業を行います。**

## 使う場面のパターン

公式ページが挙げる3パターンです。

| パターン | 内容 | 公式の例 |
|---|---|---|
| **Fan-out** | 同じステップを多数の入力に対して並列実行する | PR で変更されたすべてのファイルを一度にレビューする |
| **Pipeline** | あるステージの出力を次のステージへ渡す | Draft → critique → rewrite → format |
| **Judge-and-verify** | 結果を出したうえで別のエージェントに検査させる | 修正を生成し、それを仕様に対して検証する |

## `session_send`（セッション横断のメッセージ配送）

**v0.5.0 で追加されました。** `session_send` は他のセッションへ**その次のターンとして**メッセージを配送します。

公式ページは「A coordinator agent can direct peer sessions instead of only opening, reading, or stopping them. **This is the primitive underlying the conductor** and any cross-session orchestration pattern you build yourself」と記述します。従来はセッションを開く・読む・停止することしかできませんでした。

MCP ツールとしての詳細は [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md) を参照してください。

## 組み込みの conductor

conductor エージェントは**単一セッションでは大きすぎる目標**を扱います。公式ページの手順は次の4段です。

1. 目標を個別の作業項目に分解する
2. 各項目についてセッションを開始する
3. 完了した各セッションについて受け入れ基準を検査する
4. 結果に基づいて次のラウンドを決める（フォローアップの送信・再試行・終了）

**conductor は、タブを閉じてもターン上限に達しても生き残る監視ループの上で動きます**（"a monitoring loop that survives tab closes and turn caps"）。長時間の複数セッション計画が、離席中も進み続けます。

呼び出し方は「並列の作業ストリームに自然に分かれる目標を記述する」ことです（専用コマンドではありません）。

**Ultra Mode（v0.12.0・Preview）**: CHANGELOG v0.12.0節 314-322行は、Settings > Developer > Feature Previews で有効にする Preview として、新しいチャットまたは進行中の通常チャットの「Ultra Mode」チップが、各タスクを専用の worker チャットに渡す conductor でそのチャットを動かすと記述します。サイドパネルの Board タブは、対応が必要なもの・停滞・実行中でクルーを表示します。**Remote dispatch**（Preview）は、Ultra Mode のチャットで Settings → Remote Crew に接続したマシン上でタスクを実行します（公式 Configuration ページ（Page updated 2026-11-11）168行は `work_ledger.remote_dispatch`、既定 `false`、接続したマシンがなければ何も送られないと記述）。`modules/crew-mode.md` 6-30行は、Crew Mode を composer のスイッチで、`agent.crew_mode_agent`（既定 `kirocrew-conductor`）の conductor でダッシュボードのチャットを動かす UI と記述します。Ultra Mode と Crew Mode が同じものかは、`crew-mode.md` 37行・5391行が Ultra Mode を Crew Mode の Preview の表記として扱う範囲でしか確認できていません。公式 Sessions ページ（Page updated 2026-11-11）に Ultra Mode の説明は見つかっておらず、公式 Configuration ページ 170行の「described under Sessions」との関係は未確認です。

## グローバルワークフローライブラリ

セッションのワークフロー定義を**グローバルライブラリへ昇格**させ、セッションをまたいで再利用できます。

| 操作 | 場所 |
|---|---|
| バージョンと系譜（lineage）の管理 | **Agent Capabilities → Workflows**（公式 Workflows ページの表記。v0.9.0 以降の画面は Customize。画面名の食い違いは下記参照） |
| 保存済み定義の呼び出し | 任意のセッションで `/workflow <name>` |
| Task Runner の plan との共有 | 同じライブラリを共有するため、以前使った plan が名前付きワークフローとして利用できる |

**ライブラリ内のワークフローはバージョン管理されます。** リビジョン履歴を確認し、以前のバージョンへロールバックできます。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | ライブラリの管理場所の名称 |
> |---|---|
> | 公式 Workflows ページ（Page updated 2026-11-18）54行 | **Agent Capabilities → Workflows**（同ページ58行は「0.13.0 以降は **Customize → Workflows**」。Page updated 2026-10-12 の版は Agent Capabilities のみ） |
> | CHANGELOG v0.9.0節 150-151行（`99e6253`） | Agent Capabilities の名称が **Customize** になった |
> | `modules/workflows.md` 912行・932行（v0.9.0、`99e6253`）。v0.12.2 では 1174行・1194行・1771行（`b659923`） | **Customize > Workflows**（**Workflow library** と **Runs** の2つのビューを持つ） |
> | 公式 Configuration ページ（Page updated 2026-11-19）34行（Page updated 2026-11-11 の版は33行） | エージェントと crewmate の設定は Settings の外のサイドバー **Customize** にある（0.9 より前は **Agent Capabilities**） |

公式ページ同士でも呼称が異なります。Page updated 2026-11-18 の Workflows ページは、同じページの54行で Agent Capabilities、58行で Customize を使います（Configuration ページは Customize）。

リポジトリの仕様書（`modules/workflows.md` 857-882行・1243行、v0.9.0）は、ライブラリを次のように記述しています。

- 保存したワークフローは1件につき1つの JSON ファイルとして `<KIROCREW_HOME>/workflow_library/<workflow_id>.json` に保存され、Kiro Crew のデータホーム全体で共有されます（Kiro や KAS などのハーネスからも同じライブラリです）。ラン スナップショットとは異なり、`workflows.dir` には従いません
- 定義は安定した `wfd_*` の ID、一意のスラッシュコマンド `slug`、現在のソース、SHA-256 のハッシュ、整数の `revision`、変更できない `revisions` を持ちます。更新には `expected_revision` が必要で、古い書き手は上書きではなく競合（409）を受け取ります
- 定義の作成・更新・実行への昇格は、アプリのトークンやエージェントの内部呼び出しではなく、認証されたダッシュボードのユーザー（ダッシュボード所有者）に限られます（同 869行・1214行）
- リビジョン数の上限は、読んだ範囲の仕様書に記述が見つかっていません（未確認）。v0.14.0 の `workflows.md` 1254行・1266-1272行は、`revisions` に過去のリビジョンをすべて保持し、更新は `expected_revision` を要すると記述しますが、件数の上限の記述は `revision`・`prune`・`MAX_REVISIONS` の検索で見つかっていません

> `/workflow` は**チャット内のコマンド**であり、`kirocrew` の CLI サブコマンドではありません。CLI コマンドの一覧は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md) を参照してください。

## エージェントが制御する監視ループ

**v0.6.0 で追加されました。** 公式ページ（Page updated 2026-10-12）は、エージェントが**自分のセッションに結びついた**監視ループを開始・変更・**検査（inspect）**・停止できると記述します。単純なタイマーループ（`monitor_start`）は、ダッシュボードのチャット・Slack・Discord・**Webex** から使えます。

- goal chip は、待機中のループが実行中のターンと見分けられるよう、現在の**間隔（cadence）と予算（budget）**を表示します
- レビュー可能な PR に到達することが目的のときは、PR の structured watch（`monitor_watch`）を使います（v0.7.0。[v0.7.0での変更](#v070での変更)参照）

> v0.6.0 時点の公式ページ（Page updated 2026-09-12）は、操作を「開始・変更・停止」、利用場所を「ダッシュボード・Slack スレッド・Discord DM」とし、さらに次のように記述していました。**v0.7.2 時点の公式ページにはこれらの記述はありません。**
>
> - ループが1つの PR を名指しした場合、Crew はその PR が変化したときだけエージェントを起こす
> - goal chip にサイクル数と上限を表示する（例: `23/24`）
> - 承認が未応答のままループが停止した場合は、必要なアクセスを承認または再有効化してから再度 arm する
> - 監視ループは KAS バックエンドでも動く

**interrupt controller** は、対象となるポーリング型の cron を wake-on-change の割り込みに変え、静かな間隔にエージェントのターンを消費しないようにします。v0.9.0 時点の公式ページ（Page updated 2026-10-12）は対象を「an eligible polling cron」と記述しています（v0.7.2 時点も同じ記述。v0.6.0 時点は「any script cron」）。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> | 出典 | interrupt controller の対象 |
> |---|---|
> | 公式 Workflows ページ（Page updated 2026-10-12） | 対象となるポーリング型の cron（an eligible polling cron）を wake-on-change の割り込みに変える |
> | `modules/agent-interrupt-controller.md` 34-47行・`modules/babysit-pr-watch.md` 73-88行（v0.9.0、`99e6253`） | in-tree の driver は、AutoNudge の probe gate が呼ぶ `irq.poll` だけ。`gh-pr` の script/cron driver は廃止（retired）で、PR の監視には `monitor_watch` か有限の `monitor_start` ループを使う。廃止された driver のコピーを持つ cron ジョブが残っている場合は、probe がその文脈を拒否し、ジョブは連続失敗の閾値で自動停止（auto-paused）されて一覧に残る |
>
> 公式ページの「eligible polling cron」と、仕様書の `irq.poll` の関係は確認できていません。

### 監視ループの実行時間の上限

公式ページ（Page updated 2026-10-12）は、運用者の上限 `monitoring.max_runtime_secs` の既定が7日で、30日まで引き上げられると記述します。引き上げても、すでに動いているループに設定された期限は延びません。公式 Configuration ページ（Page updated 2026-10-20）の設定表も同じ値を示します。値の一覧は [04_reference/05_limits.md](../04_reference/05_limits.md) を参照してください。

## 長時間の作業

公式ページは「A chat turn can run for up to four hours」と記述します（v0.6.0 で `agent.chat_turn_timeout_secs` の既定が引き上げられました）。それより長い作業には監視ループまたは Task Runner を使い、ターン間も Crew が継続できるようにします。

タイムアウトの値は [04_reference/05_limits.md](../04_reference/05_limits.md) と [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md) を参照してください。本ページでは重複させません。

## Workflows アプリ

同梱の **Workflows** アプリは、ワークフローの作成・検証・実行監視を行うダッシュボード面を提供します。

**このアプリは無効かつメインのアプリカタログから隠された状態で出荷されます**（公式ページ「It ships disabled and hidden from the main app catalog by default」）。v0.11.1 の builtin App 実測では、`workflows` は既定で無効（`defaultEnabled` が偽）であることを確認しました（`src/kiro_crew/apps/builtins/*/app.json`、`fe6f5be`）。v0.12.2 では `src/` を解析していないため、既定の有効無効は未測定です。「メインのアプリカタログから隠されている」点は、実測した項目に含まれず確認できていません。CLI から有効化します。

```bash
kirocrew app enable workflows
```

有効化すると、サイドバーの `/workflows` にアプリが現れ、次のことができます。

- 実行前に、サンドボックス化された API に対してワークフロースクリプトを検証する
- 実行の進行に伴って各フェーズとエージェント単位のイベントを監視する
- 同梱の実行可能なサンプルから始める

### ワークフロースクリプトの `ctx`（仕様書の概要）

`modules/workflows.md` 91-190行付近（v0.12.2、`b659923`。v0.9.0 では 91-175行）が定義するスクリプトの入口 `ctx` について、本サイトが確認できた範囲です。

- **入力**: `args`（run の引数）・`now`（呼び出し側が渡す、run 全体で固定された開始時刻の文字列）・`owner_dm`・`budget`（トークンの計上）。スクリプトからは `time`・`random`・`uuid`・`datetime` に到達できず、`ctx.now` が唯一の時計です
- **`ctx.agent(prompt, *, label, phase, schema, model, agent, effort, cwd, session, nudge)`**: 既定では呼び出しごとに新しい独立したセッション（Subagent）を使います。`session=<key>` を渡すと名前付きの共有セッションで動きます。`schema=` を渡すと検証済みの値か、再試行のあとの `None` になります。`agent()` が送出する例外は `BudgetExceeded` だけで、ほかの失敗は呼び出しごとに `None` になり、理由が記録されます（`modules/workflows.md` 154-163行）
- **`effort`（v0.12.2 の仕様書）**: 同梱の2つのアダプタ（`agent_exec.build_agent_fn`・`agent_pool.build_pooled_agent_fn`）は `effort` を `reasoning_effort_override` として `get_or_create` に渡します。`spawn_run` と同じ上書きで、crew の pin と設定の既定より優先されます。`kiro_crew.effort.EFFORT_LEVELS` 以外の値は、セッションを確保する前にステップを `WorkflowEffortInvalid` で失敗させます。空（`None`・`""`）は何も渡しません。run 全体の `effort` の既定はありません。effort をセッションの設定オプションとして取るハーネス（KAS・Codex）には、warm 再利用のあとに `provider.change_effort` で再送します（`modules/workflows.md` 169-186行）
- **`nudge`（v0.12.2 の仕様書）**: 仕様書は「Open question」として、呼び出しごとの `nudge` は凍結されたシグネチャに含まれるが、同梱の実行関数のどちらも読まないため現状では効果がないと記述しています（同 187-189行。v0.11.1 の仕様書は `effort` と `nudge` の両方を同じ状態と記述していました）
- **注入されるポート関数（v0.12.2 の仕様書）**: `nudge`・`approve`・`send_slack`・`send_message`・`open_session`・`send_to_session`・`set_session_mode` の7つで、v0.11.1 の仕様書は4つを記述していました。出荷されているゲートウェイで配線されているのは `nudge` と、`session_port` が注入されたときの `open_session`・`send_to_session`・`set_session_mode` です。`ctx.cron`・`ctx.memory`・`ctx.learn`・`ctx.knowledge`・`ctx.approve`・`ctx.send_slack`・`ctx.send_message` を参照するスクリプトは、実行前の surface check で拒否されます（`modules/workflows.md` 340-362行）。**CHANGELOG v0.12.0〜v0.12.2 にこの変更の説明は見つかっていません（仕様書の差分のみ）**
- **セッション動詞（同 365-400行）**: 起動元のセッションとして動きます。起動元のセッションが必要で、空・`cron:` キー・無人スロット（`cron-`・`workflow-`）は `no_launching_session` で拒否されます。`open_session`・`send_to_session` は、run のメモリモードが `persistent` のときだけ使え、それ以外は `restricted_memory_mode` です。`send_to_session` は起動元が作ったセッションにだけ届き（`not_creator`）、`set_session_mode` は `normal`・`trust_reads`・`trust` の順位を上げず、下げるだけです
- ほかに、同仕様書は `ctx` の節として Scheduling combinators・Concurrency・Progress・Budget を持ちます。これらの中身は本サイトでは確認できていません

## v0.14.1〜v0.14.3 での変更

v0.14.1〜v0.14.3 の CHANGELOG（3版とも `### Notable fixes` だけで、`Before you upgrade` 節はありません）に Workflows の項目はありません。公式 `features/workflows/`（Page updated 2026-11-18）も v0.14.0 の固定時点から変わっていません。仕様書の差分にだけ次の記述があります（CHANGELOG・Release 本文に説明はありません）。

- 起動元のチャットが無いワークフローの結果の代わりの届け先（`workflow-<run_id>` のスロット）として、App が所有する、または script cron が開いた同じ名前のスロットは採用されません。その場合、届けは `False` を返し、結果は run の記録に残ります（`workflows.md` 1957-1960行。script cron のセッションの扱いは [06_autonomy.md](06_autonomy.md) の「v0.14.1〜v0.14.3 での変更」）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/workflows.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

## v0.14.0 での変更

v0.13.0・v0.14.0 の CHANGELOG（`Before you upgrade` 節はありません）と、v0.14.0 の仕様書・公式ページで確認できた変更です。

- **Conductor mode（GA）**: 本ページの「Ultra Mode（Preview）」は、0.13.0 で Conductor mode として GA になりました。Feature Previews のスイッチはなく、`kirocrew-conductor` エージェントで動きます（`agent.crew_mode_agent` で変更可）。LTS エディションは提供しません（公式 `chat/sessions/` 58-69行、CHANGELOG 0.13.0節 259-263行）。詳細は [02_sessions.md](02_sessions.md)。Ultra Mode と Crew Mode の関係の未確認は解消しました（`crew-mode.md` 1-16行は旧 Crew Mode を retired とし、Conductor mode を別の仕組みと記述）
- **conductor の既定パトロールの値が変わりました**: `monitor-architecture.md` 141行は「gated, every 300 seconds (`PATROL_INTERVAL_SECS`), with no cycle cap」で、実行時間の上限は `monitoring.max_runtime_secs`（出荷値は7日）です。v0.12.2 は「gated, every 600 seconds, 300 cycles and 86400 seconds」でした。監視ループの静かな間隔の床は `_IDLE_LEDGER_QUIET_FLOOR`（10。212行）で、v0.12.2 の `work-ledger` の40ではなくなりました。下の「変わっていません」は v0.12.2 までの記述です
- **`ctx.agent` の引数**: `workflows.md` 134-140行のシグネチャは、`…, session=None, nudge=None, backend=None, memory=False` まで持ちます。`backend` はステップが動くハーネス（`"kiro"` は Kiro CLI。226-239行）、`memory=True` は `agent.subagent_memory` の設定にかかわらず memory グループを読み込みます（241-250行）
- **ライブラリの管理場所の呼称**: 公式 `features/workflows/` は 54行が「Agent Capabilities → Workflows」、58行が「In Kiro Crew 0.13.0 or later, **Customize → Workflows** adds **Remove from library**」と、同じページ内で両方を使います。公式ページ同士でも呼称が異なります。裁定しません
- **`ci-red-triage`**（CHANGELOG 0.14.0節 92-96行）: Skills and workflows の節に記述があります。個別の確認はしていません（未確認）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/workflows.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/monitor-architecture.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.0 以降の変更

本節は v0.11.2・v0.12.0・v0.12.1・v0.12.2 の範囲の変更を扱います。CHANGELOG の日付は v0.12.0=2026-11-05、v0.12.1=2026-11-09、v0.12.2=2026-11-11 です（v0.11.2 に CHANGELOG の版節はありません）。公式 Workflows ページ（Page updated 2026-10-12）に変更はありません。**仕様書の差分にだけあり、CHANGELOG・Release 本文に説明がない項目には、その旨を注記します。**

### 呼称（Mate から Bot へ）

v0.12.0 で、画面・プロンプト・言語の Mate の呼称が **Bot** に変わりました（CHANGELOG v0.12.0節 194行）。コード識別子・設定キー・API パスは crewmate のままです。公式 Workflows ページ・Configuration ページは「crewmate」を使います。

### conductor の既定パトロールと member（Bot）のスロット

`modules/monitor-architecture.md` 147-153行（v0.12.2）は、既定パトロールの bind について次のように記述します。**CHANGELOG v0.12.0〜v0.12.2 に説明は見つかっていません（仕様書の差分のみ）。**

- crew の conductor は、引き続き拒否されます
- member（crewmate）のスロットは、証明された呼び出し元自身のスレッドで、固定パトロールとしてだけ受け付けます（`autonudge_authz.admits_member_default_patrol`）。トラストの記録は「default-patrol grant」で自己 arm ではなく、発火時の guard は、保存済みの行が固定パトロール（`conductor_patrol.is_fixed_patrol_payload`）のままのときだけ wake を許します
- 同 174-180行: member の呼び出し元が作業台帳を持つときは固定パトロールだけが得られます。cron・app・sub-agent のターンも、そのスレッドで同じ固定パトロールを arm できますが、それ以外は arm できません。仕様書は、リポジトリの所有者がこの残余を承認したと記述します。crew の呼び出し元は引き続き拒否されます
- （v0.12.2 までの記述。v0.14.0 は gated・300 秒・サイクル上限なし。上の「v0.14.0 での変更」）既定パトロールの値（gated・600 秒・300 サイクル・86400 秒）と、監視ループの静かな間隔の床（10 と、`work-ledger` の 40）は変わっていません

### `/workflow` と Task Runner の無効化

- **`/workflow ` のメニュー（v0.12.0）**: `/workflow ` と入力すると、保存済みのワークフローの一覧メニューが開きます（CHANGELOG v0.12.0節 245行）
- **キャンセルされたステップと保存済み task plan（v0.12.2）**: キャンセルされたステップは、ワークフローと Task Runner の並列グループで失敗として扱われます。Task Runner を無効にしている間は、保存済みの task plan 形式のワークフローが拒否されます（CHANGELOG v0.12.2節 37行）。仕様書（`modules/taskrunner.md` 827-838行）は、`POST /api/workflows/definitions/{ref}/run` が 409 `app_disabled`、`/workflow <name>` が同じ文面で拒否し、`workflow_run` MCP ツールが拒否を中継し、保存済みの Python ワークフローはこのスイッチを読まないと記述します

### PR watch（v0.12.1・v0.12.2）

- **判定にかかわらず起こす条件（仕様書）**: 判定（judge）が QUIET と答えた tick でも、最後に配送したターンの基礎に無い失敗チェックや新しい競合があれば、判定にかかわらず起こします（`modules/babysit-pr-watch.md` 158-172行「Delivered-blocker basis」）。仕様書の差分のみで、CHANGELOG に説明は見つかっていません
- **レビュー待ちだけの状態（仕様書）**: `gh-pr` の watch は、draft でなく・`MERGEABLE`・全チェックが完了して失敗がなく・`REVIEW_REQUIRED` の状態で、40 tick の静かな床を使います（`modules/monitor-architecture.md` 209-212行）
- **CHANGELOG v0.12.2節 37行**: 100 件を超えるチェックがすべて通った PR を review ready とします。rate limit は再試行可能のままです。GitLab の merge request は、他のブロッカーの後ろで conflicting と報告されます。Azure DevOps は最新のステータスだけを数えます

出典: CHANGELOG.md v0.12.0節 194行・245行、v0.12.2節 37行、`modules/monitor-architecture.md` 147-153行・174-180行・209-212行、`modules/babysit-pr-watch.md` 158-172行、`modules/taskrunner.md` 827-838行（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。

## v0.11.1での変更

本節は v0.10.0・v0.11.0・v0.11.1 の範囲の変更を扱います。CHANGELOG の日付は v0.10.0=2026-10-15、v0.11.0=2026-10-24、v0.11.1=2026-10-31 です。公式 Workflows ページ（Page updated 2026-10-12）に変更はありません。**仕様書の差分にだけあり、CHANGELOG・Release 本文に説明がない項目には、その旨を注記します。**

### conductor の既定パトロールの条件

作業台帳に bind したときに既定のパトロールを張る条件は、v0.11.1 の仕様書では次のとおりです。**CHANGELOG v0.10.0〜v0.11.1 にこの変更の説明は見つかっていません（仕様書の差分のみ）。**

- 条件は「conductor のスロットに**有効な（ACTIVE）**ループがない」です。有効な記録は残し、bind が2本目のループを積むことはありません
- システムが止めた無効な記録（subject が終端になった、予算やサイクル上限が尽きた、など。`_stopped_row_is_replaceable` の許可リストに該当するもの）は、**誰が張ったループでも**「ループなし」として扱い、新しい既定のパトロールで置き換えます。新しい bind は新しい作業だからです
- **人が止めた**無効な記録は残し、理由 `user-stopped` で arm を拒否します。拒否は WARNING としてログに残り、bind 自体は成功します
- bind の応答は `patrol: armed | existing | refused | unsupported` に加えて、`patrol_reason` を返します。値は `no-loop`・`replaced-system-stopped`・`active-work-ledger`・`active-other-watch`・`user-stopped`・`outside-arm-refused`・`session-cannot-host-loop`・`arm-failed`・`autonudge-disabled`・`no-ledger` です。`patrol_note` は、bind の後に `work-ledger` の watch が有効でない場合、conductor 自身が同じターンで `monitor_start` を張るよう伝えます
- `session_create`（`POST /api/session-control/create`。dry run でないもの）も dispatch として同じ `ensure_patrol` を呼び出し元に実行し、応答に同じ項目が付きます。作業台帳を持たない呼び出し元には何も張らず（`no-ledger`）、そのことが応答に書かれます
- crew の conductor は拒否されます。member（crewmate。v0.12.0 以降の画面の呼称は Bot）のスロットについては、v0.12.2 の仕様書が別の記述を持ちます（[v0.12.0 以降の変更](#v0120-以降の変更)）
- 値は v0.12.2 まで変わっていません（gated・600秒・300サイクル・86400秒。v0.14.0 は gated・300秒・サイクル上限なし）。既定パトロールの印 `default_patrol: true` も同じで、conductor 自身の `monitor_start`・`monitor_watch`、人のダッシュボードからの作成、チャネルからの arm が有効な既定パトロールを置き換える点も同じです

出典: `modules/monitor-architecture.md` 136-165行（v0.9.0 では 129-146行）。

**出典**（conductor の既定パトロール）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/monitor-architecture.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

### 監視ループの周辺（仕様書のみ）

次は v0.11.1 の仕様書にある記述です。CHANGELOG v0.10.0〜v0.11.1 に説明は見つかっていません。静かな間隔の床の値（10 と、`work-ledger` の 40）は変わっていません。

- **PR watch の「変化なし」ターン**: 読み取りが完全で、前回と完全に同一のとき、判定（judge）が読む対象が監視中の PR だけで、judge の wake も終端のターンも残っていなければ、judge を呼ばずに静かな tick になります（`babysit-pr-watch.md` 126-138行、`gate.py` の `_unchanged_reading_skips_judge`）。静かな床は引き続き配送します。`decisions.nudge_wake.quiet_streak_floor` を静かな床より低く設定すると、すべての tick が判定されます
- **不完全な読み取りの繰り返し**: 同じ内容の不完全な読み取りが続く間は、判定も基準線の確定もせず、所有セッションに「読み取りが不完全な理由と次のターンの時期」を示す通知を1行出します。静かな床の回数に達すると配送します（`babysit-pr-watch.md` 139-150行）
- **`work-ledger` の wake はポインタ**: 配送される wake はボード全体のコピーではありません。何が動いたかの要約（最大 4000 文字）と、`work_ledger_read(item_id=<id>)`（または `compact=true`）を呼ぶよう指示する1行です。各報告イベントの ID と stall トークン（`stall:<last_report_at>`）は seen set に保持され、同じ報告で繰り返し起こしません（`monitor-architecture.md` 198-222行）

出典: `modules/babysit-pr-watch.md`・`modules/monitor-architecture.md`（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。

### ワークフローの実行と再実行（仕様書のみ）

次は v0.11.1 の仕様書にある記述です。CHANGELOG に説明が見つかっているのは、末尾の「無限・NaN の値」の1件だけです。

- **再実行（replay）の照合方式**: 以前の run の `call_index` ではなく、呼び出しのフィンガープリントが一致するものだけが前回の結果を再利用します。フィンガープリントは、位置（`ctx.parallel` の枝と `ctx.pipeline` の項目の経路と、枝の中の順番）・プロンプト・モデルに届くすべてのオプションの SHA-256 で、表示専用の `label`・`phase` は含みません。フィンガープリントを持たない記録の再実行は、すべてライブで動きます。スクリプトを編集した場合に replay しない点は変わっていません（`workflows.md` 958-986行）
- **ceiling は run 全体で1つの期限**: run の開始時に単調時計の期限を1つ取り、run 内の author 段階（`intent`＋`author_fn`）もその期限を使います。author がハングすると `run_failed(where="ceiling")` で終わります（`workflows.md` 584-588行）。既定の `agent.workflow_run_timeout_secs`（3600 秒、60〜21600 にクランプ）は変わっていません（同 1489行）
- **再起動で止まった run の通知**: 読み込み時に failed に落とした run を保持し、ダッシュボードの起動時に `notify_runs_ended_by_restart` を1回呼んで、起動元のチャットへ通常の完了通知として失敗を届けます。failed の状態は書き戻されるため、次の起動で同じ run を再通知しません（`workflows.md` 657-665行）
- **無限・NaN の値**: `inf`・`-inf`・`nan` は JSON で `null` として書かれます。run ファイルに裸の `Infinity` が残っていても読み込めます（`workflows.md` 784-788行）。CHANGELOG v0.11.1節 32-33行は「A workflow run that stored an infinite or not-a-number value opens again」と記述します
- **構造化された 500**: author・source run・intent run・rerun の失敗は、JSON の 500 `{error, code}` で返ります。コードは `workflow_author_failed`・`workflow_run_failed`・`workflow_run_intent_failed`・`workflow_rerun_failed` です（`workflows.md` 1290-1296行）

出典: `modules/workflows.md`（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）、CHANGELOG.md v0.11.1節 32-33行（`fe6f5be`）。

### チャットのターン時間の上限（v0.10.0）

Settings → Chat → Advanced → **Turn Time Limit**（秒）でターンの上限を設定でき、タイムアウトのカードから1つのセッションだけ別の上限で続けられます（CHANGELOG v0.10.0節 286-289行）。「[長時間の作業](#長時間の作業)」の既定の4時間（`agent.chat_turn_timeout_secs`、14400 秒、300〜86400 にクランプ。`config.md` 2979行）は変わっていません。

出典: CHANGELOG.md v0.10.0節 286-289行、`modules/config.md` 2979行（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。

## v0.9.0での変更

本節の内容は v0.9.0 タグの仕様書で確認したもので、CHANGELOG の v0.9.0 節は説明していません（画面名の変更を除く）。

- **画面名の変更**: CHANGELOG v0.9.0節 150-151行は、Agent Capabilities が **Customize** になったと記述します。ワークフローライブラリの管理場所の名称は、公式ページと仕様書で食い違っています（[グローバルワークフローライブラリ](#グローバルワークフローライブラリ)の表を参照）
- **conductor の既定パトロール**: 作業台帳（work ledger）に bind（`work_ledger_record` の `action=bind`）したとき、ゲートウェイが既定のパトロールを自動で開始します。内容は `watch: "work-ledger"`、gated、600秒ごと、300サイクル、86400秒です。conductor 自身の `monitor_start`・`monitor_watch`、人のダッシュボードからの作成、チャネルからの開始は、有効な既定パトロールを置き換えます（409 にはなりません）。crew／member の conductor では拒否されます。bind の応答は `patrol: armed | existing | refused | unsupported` を返します（`modules/monitor-architecture.md` 126-160行、`99e6253`）。v0.8.0 タグの仕様書にこの記述は見つかっていません。**開始の条件の書き方に誤りがありました。** 本ページは v0.9.0 の時点から、条件を「スロットにループが1つもなければ」とだけ書き、既存の記録に触れない範囲も不完全でした。v0.9.0 の仕様書は、ゲートウェイ自身の既定パトロールがシステムによって停止された場合の再 arm も記述していました。現行の条件は[v0.11.1での変更](#v0111での変更)の「conductor の既定パトロールの条件」を参照してください
- **`work-ledger` 監視の静かな間隔の下限**: ワーカーからの報告がまだない間、ゲートされた `work-ledger` の監視は、静かな確認が続いても配送されるまでの回数が 10 ではなく 40 になります（`_IDLE_LEDGER_QUIET_FLOOR`）。新しいワーカーの報告があると 10 に戻ります（同 160-170行）
- **ワークフロー起動のルートはダッシュボード所有者に限られる**: ダッシュボードのユーザーからの要求で、ソース・intent・保存済み定義・再実行の起動（`POST /api/workflows/run`・`/run_intent`・`/definitions/{ref}/run`・`/runs/{run_id}/rerun`）を行うには、ダッシュボード所有者である必要があります（403 `owner_only`）。チャットの `workflow_*` MCP ツール（内部の呼び出し）とマニフェストで範囲が決まったアプリのトークンには、従来の制御が適用されます（`modules/workflows.md` 1205-1214行）。v0.7.2・v0.8.0 タグの仕様書に `owner_only` の記述は見つかっていません
- **公式ページの更新**: 公式 Workflows ページ（Page updated 2026-10-12）が、静かな確認の選別と、PR の watch の起床条件と終了条件（マージまたはクローズ）を追記しました。[v0.8.0での変更](#v080での変更)を参照してください

出典: `modules/monitor-architecture.md`・`modules/workflows.md`（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）、CHANGELOG.md v0.9.0節（`99e6253`）、<https://kiro.dev/docs/crew/features/workflows/>（Page updated 2026-10-12）。

## v0.8.0での変更

### 静かな確認を起床の前に選別する（wake judge）

CHANGELOG v0.8.0節 200-212行（`99e6253`）は、監視ループが見つけたものを選別し、判断が必要な tick のときだけ起床させると記述します。

- 公式ページ（Page updated 2026-10-12）は、ループが「何を起床の理由にするか」と「何を静かなままにするか」の短いルールを2つ持てると記述します。静かと判定された確認は、チャットに小さな通知を書き、モデルのターンを使いません。`gate=false` で開始したループは、静かな間も動くことが目的のため、選別されません
- ルールを持たないループで選別を使うには、公式ページは **Settings → Developer → Feature Previews → Decisions (Jev)** の **Quiet check-ins: wake or skip** を開き、**Also send what a watching loop has found so Jev can skip a turn** を有効にするよう案内します。同意がない場合、ループは単純なタイマーとして動きます。**Decisions (Jev) は Feature Preview 配下の設定です**
- CHANGELOG は、判定の結果ごとにチャットへ wake judge の通知が書かれると記述します（同 209-212行）。Jev の鍵がなくても、この端末がすでに使っているモデルプロバイダで判定を動かせると記述します（CHANGELOG v0.8.0節 355-358行）
- 仕様書 `modules/decisions.md` 457-470行は、判定の担い手を `decisions.nudge_wake.provider`（`auto`／`jev`／`llm`）で選び、`llm` の経路で使うモデルを `decisions.nudge_wake.llm_model` で指定すると記述します。`auto` は Jev が有効ならそれ、そうでなければ小さいモデルを使います。`llm` の経路は、ループの `judge` 指定とあわせて、同意の行を必要としません（送信先は、運用者のセッションが毎ターン送っているモデルプロバイダと同じため、と同ファイルは記述します）。Jev の経路は、設定された送信先への同意とこの判定点の `nudge_evidence` スコープを必要とします
- 仕様書 `modules/babysit-pr-watch.md` 100-103行は、ゲートされたループが、静かな観測が `_MAX_QUIET_STREAK`（10）回続くと強制的に配送され、`floor_ticks` として起床とは別に数えると記述します

### crew log の既定オンと conductor

- **crew log は既定で記録されます**: 公式 Configuration ページ（Page updated 2026-10-20）は、`KIROCREW_CREW_LOG` は未設定のとき有効で、Gateway の起動前に `0` を設定すると、既定の編集済み crew log とセッション台帳が無効になると記述します（CHANGELOG v0.8.0節 330-334行）。v0.7.2 の `modules/session-work-ledger.md` 11行・19行は、セッション台帳の記録に `KIROCREW_CREW_LOG=1` が必要と記述していました。v0.9.0 の同ファイル 11行・19行は、`KIROCREW_CREW_LOG=0` ではセッション台帳が `crew_log_unavailable`（HTTP 409）で拒否されると記述します
- **個人の Discord／Telegram の DM でも conductor が動く**: ワーカーを dispatch し、作業台帳を使えます（以前は拒否されていました）。conductor は crew log から作業台帳を再構築できます（CHANGELOG v0.8.0節 313-316行）
- **conductor の表示**: サイドバーの conductor ビューは、conductor とそのワーカーを1つのツリーとして表示します（同 257-260行）

### 監視ループの修正

CHANGELOG v0.8.0節 526-536行（`99e6253`）は、次を記述します。

- 監視ループへの修正が拒否された場合は、ループが古い指示のまま黙って残るのではなく、チャットに報告されます
- ゲートウェイが適用できなかった要求は、「Monitor was not set up」「Monitor was not changed」「Monitor was not stopped」としてチャットに書かれます
- 止めたループは、すでに処理中の wake によって置き換えのループが開始されることがなくなりました
- PR の watch は、キャンセルされた再実行を実際の失敗として報告しなくなりました
- `monitoring.max_runtime_secs` が、新規または更新された watch の実行時間の上限を30日まで引き上げます。停止のたびに、理由・サイクル数・実行時間がゲートウェイのログに1行残ります

出典: CHANGELOG.md v0.8.0節（`99e6253`）、<https://kiro.dev/docs/crew/features/workflows/>（Page updated 2026-10-12）、<https://kiro.dev/docs/crew/configuration/>（Page updated 2026-10-20）、`modules/decisions.md`・`modules/babysit-pr-watch.md`・`modules/session-work-ledger.md`（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。

## v0.7.0での変更

### PR の structured watch（`monitor_watch`）

レビュー可能な pull request に到達することが目的のときに使います。プロバイダへのプローブは、対応が必要な変化がない間は**エージェントのターンなしで**動き、変化があると所有するセッションを要約付きで起こします（公式ページ「Structured pull request watches」）。

| PR のホスト | 必要なもの |
|---|---|
| GitHub | 認証済みの `gh` |
| GitLab.com または許可リストに登録した self-managed GitLab | 認証済みの `glab` |
| Azure DevOps Services | azure-devops 拡張付きの `az` と、`az login` または `AZURE_DEVOPS_EXT_PAT` |
| Bitbucket Cloud | 公開 PR はそのまま。private PR は `BITBUCKET_EMAIL` と `BITBUCKET_API_TOKEN` |

- 正規の PR URL を **Watch a pull request** に貼り付けます。**Azure DevOps Server と Bitbucket Data Center には対応していません**。Azure DevOps と private Bitbucket の watch は、所有者スコープの資格情報に依存するため**ダッシュボードの会話から開始する**必要があります（公式ページ／CHANGELOG 197-205行）
- `monitor_watch` はダッシュボード・Slack・Discord のセッションから使えます。**Webex のセッションは `monitor_start` のタイマーループのみ**で、structured watch は使えません（structured な起床の配送に Webex の経路がないため。公式ページ）
- `monitor_stop` で structured watch を終了し、`monitor_inspect` で現在の状態を読みます。どちらも PR watch・workflow watch・`monitor_start` のタイマーループのすべてに使えます。CHANGELOG は、従来は停止が拒否される・何も起きないことがあった Webex のセッションからも応答するようになったと記述します（公式ページ／CHANGELOG 206-209行）
- 公式ページ（Page updated 2026-10-12）は、レビューやコメントが変更を求める、または質問をする場合も、失敗したチェックと同様に起床の対象（actionable）として扱い、**マージまたはクローズされた PR は watch を終了させる**と記述します（CHANGELOG v0.8.0節 206-208行、`99e6253`）
- 終了条件について、公式ページは「対象が終端状態に達するか予算を使い切ると retire する」、CHANGELOG は「判定（verdict）が変化しなくなると retire する」と記述します。CHANGELOG はあわせて、編集されたレビューコメントや指定した緊急条件でも起床すること、複数の PR を watch していても確認ごとにまとめて1回の問い合わせになる（1件あたり3回の呼び出しではなく）ことを挙げています（公式ページ／CHANGELOG 429-432行）

### 永続化されたワークフロー呼び出し（durable workflow calls）

- 受け付けたワークフローのエージェント呼び出しは、Subagent・Task Runner のステップと**同じ永続タスクキュー**を使います。キューにある呼び出しは Gateway の再起動を生き残り、起動後にスケジューリングを再開します。ワークフローの run の状態と完了したエージェントの結果は Workflows の画面から引き続き参照できます（公式ページ「Durable workflow calls」／CHANGELOG 309-313行）
- 仕様書は、各 `ctx.agent()` 呼び出しが共有の runner lane を通じて `workflow_agent` 行として受け付けられ、その lane の上限が**適応的並行（adaptive concurrency）**の実効上限に従う（`agent.adaptive_concurrency_mode=fixed` で固定）と記述します（`workflows.md` 217-224行、`c67c506`。v0.9.0 では 227-234行）。また、ワークフローのエージェント並行数は設定できず、4 に固定されていると記述されています（`modules/workflows.md` 1444行、`modules/subagent.md` 175行、`99e6253`。v0.12.2 では `modules/workflows.md` 1815行、`modules/subagent.md` 275行で、値は変わっていません）
- キュー・適応的並行の設定キーと挙動は [06_autonomy.md](06_autonomy.md#v070での変更subagent永続タスクキュー適応的並行) を参照してください

出典: <https://kiro.dev/docs/crew/features/workflows/>（Page updated 2026-09-25）、CHANGELOG.md v0.7.0節（`c67c506`）。

## 未確認事項

- ワークフロースクリプトが使える API のうち、`ctx.agent()`・入力・ポート関数以外の詳細（`modules/workflows.md` の Scheduling combinators・Concurrency・Progress・Budget の各節。上記「ワークフロースクリプトの `ctx`」参照。`effort` は v0.12.2 の仕様書で記述が確認でき、効果がないと仕様書が記述するのは `nudge` だけです）
- conductor エージェントの名称と、Agent Capabilities（v0.9.0 では Customize）上での扱い（builtin agent か組み込み機能か）。公式ページは名称を挙げていない。`modules/crew-mode.md` 6-30行（v0.12.2）は `agent.crew_mode_agent` の既定を `kirocrew-conductor` と記述するが、公式ページの conductor との同一性は確認できていない。`modules/pipeline-conductor.md` は `kirocrew-pipeline-conductor`（1つのリポジトリの issue／PR パイプラインを、ワーカーのセッション群として監督するエージェント）を記述するが、公式ページの conductor との関係は確認できていない
- ライブラリのリビジョン数の上限（保存先は確認済み: [グローバルワークフローライブラリ](#グローバルワークフローライブラリ)参照）
- `docs/system-specs/modules/workflows.md`（v0.9.0 で 1751行、v0.11.1 で 1815行。v0.12.2 では前回版との差分のうち[v0.12.0 以降の変更](#v0120-以降の変更)と `ctx` の節に書いた箇所だけを確認）の全体と `pipeline-conductor.md` の本文（本サイトでは `ctx` の入口・ライブラリ・ceilings・起動のアクセス制御・Configuration のみ確認。公式ページを主な出典としている）
- goal chip に表示される予算（budget）の既定値と設定可否（v0.6.0 時点の公式ページの例 `23/24` の `24` を含め、既定値は確認できていない。v0.9.0 の仕様書 `modules/monitor-architecture.md` 126-160行は、conductor の既定パトロールの予算を 300 サイクル・86400 秒と記述するが、goal chip の表示値との対応は記述が見つかっていない）
- 監視ループが KAS バックエンドで動くかどうかの現行の記述（v0.6.0 時点の公式ページにあった「Monitor loops also work on KAS」は v0.7.2 時点の公式ページから削除されている。公式 Agent Backends ページ（Page updated 2026-11-11）は Monitor controls がすべてのバックエンドで動くと記述する。[15_agent-backends.md](15_agent-backends.md#バックエンドをまたいで同じもの)参照）
- interrupt controller の対象（公式ページ（Page updated 2026-10-12、変更なし）の「eligible polling cron」と、仕様書の `irq.poll` のみとの関係。[エージェントが制御する監視ループ](#エージェントが制御する監視ループ)の表を参照）

> **解消済み**: 「ワークフロー呼び出しのキュー行の扱い」は、`modules/taskq.md` 31-40行・1355-1363行（`99e6253`）が、`workflow_agent` の行は共有の `RunnerAdmission` が書き、再起動後は reconciler が付ける `awaiting_adapter` を `WorkflowService.attach_task_admission` の採用処理が settle すると記述している（ワークフローの run は個々の呼び出しの行から再開せず、自身のレジストリから再開する）ため、未確認事項から除きました。`awaiting_adapter` は復旧の引き継ぎ用の印で、本来のディスパッチ経路ではないと記述されています（詳細は [06_autonomy.md](06_autonomy.md#未確認事項)）。ライブラリの保存先パスも、`modules/workflows.md` 862行で確認できたため除きました。

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/features/workflows/>
- 公式（Subagents）: <https://kiro.dev/docs/crew/features/subagents/>
- 公式（Task Runner）: <https://kiro.dev/docs/crew/features/task-runner/>
- 自律実行（Subagent・Task Runner・Cron）: [06_autonomy.md](06_autonomy.md)
- Apps: [10_apps.md](10_apps.md)
- MCPツール: [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md)
- 上限値・既定値: [04_reference/05_limits.md](../04_reference/05_limits.md)
- 更新履歴: [02_update/01_changelog.md](../02_update/01_changelog.md)
