# Bots

> **本ページは Kiro Crew（OSS）の仕様です。**
> Kiro CLI / Kiro IDE / Kiro Web の同名機能とは仕様が異なる場合があります。
> Crew は main ブランチが日次で動く OSS のため、仕様が変わることがあります。

**出典**: <https://kiro.dev/docs/crew/bots/>（Page updated 2026-11-11）
**出典**: <https://kiro.dev/docs/crew/bots/quickstart/>（Page updated 2026-11-11）
**出典**: <https://kiro.dev/docs/crew/bots/how-bots-work/>（Page updated 2026-11-18）
**出典**: <https://kiro.dev/docs/crew/bots/manage-bots/>（Page updated 2026-11-18）
**出典**（0.13.0・0.14.0 の Bots の節）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）
**出典**（v0.14.1〜v0.14.3 の修正）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-mode.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/learn-cron-dashboard.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（Show in my Sessions のスイッチ）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-mode.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [概要](#概要)
- [使い方](#使い方)
- [仕組み](#仕組み)
- [設定](#設定)
- [v0.14.1〜v0.14.3 での変更](#v0141v0143-での変更)
- [出典間で記述が食い違っている点](#出典間で記述が食い違っている点)
- [制限事項](#制限事項)
- [Kiro CLI との違い](#kiro-cli-との違い)
- [未確認事項](#未確認事項)
- [関連リンク](#関連リンク)

---

## 概要

公式は、Bot を「Kiro Crew の persistent agent」と説明しています。Bot はそれぞれ専用のスレッド・メモリ・ワークスペースを持ち、進行中の目標を追い、作業を worker に委ねて、進み具合を追跡します（公式 `bots/`）。

呼称について: v0.12.0 で UI の呼称が Mate から Bot に変わりました。識別子・設定キー・ファイルパスは mate／crewmate のままです。公式 `bots/` の 46行は、v0.14.0 の時点でも「Settings → Developer → Feature Previews → Crewmates」と「Crewmates」ページの語で書かれています。詳しくは [02_sessions.md](02_sessions.md) の「呼称: Mate から Bot へ」を参照してください。

公式 `bots/` は、次の使い分けを表で示します。

| 選択肢 | 公式が示す使いどころ |
|---|---|
| Bot | 進行中の目標があり、主導・文脈の記憶・進捗の追跡を任せたい |
| カスタムエージェント | 専門的な作業用に、再利用できる指示・ツール・スキルを持たせたい |
| 通常のチャットセッション | 質問や作業を対話的に進めたい |
| スケジュールされたジョブ | 決まった時刻に定義済みのタスクを実行したい |
| Subagent または Workflow | セッション内の特定のタスクを委任・自動化したい |

## 使い方

公式 `bots/quickstart/` の手順です（順序は公式のとおり）。

1. 左のナビゲーションの **Bots**（**Sessions** の下）から、組み込みの Bot を開きます。スレッドが開きます。
2. Bot が呼び名を尋ねるので、名前を入力するか、既定の名前のまま進めます。
3. 目標を伝えます。公式は、1回きりのタスクではなく継続的な目標を書く例を示します。Bot が目標のカードを提案するので、確認して必要なら編集し、承認します。承認後に Bot が調べて測定可能なマイルストーンを提案するので、確認して承認します。目標のカードには **Heartbeat** のチェックボックスが含まれることがあり、既定で選択されています。有効にすると、Bot は1時間ごとに起きて目標に向けた作業を進め、そのたびにクレジットを消費します。
4. チェックインを設定します（**Daily Goal Reminder**・**Weekly Report**・**Monthly Review**）。公式は、すべてのチェックインが既定で無効と書いています。
5. **Dashboard** タブで、Bot に見せたい指標を伝えるか、提案されたプロンプトを選んで画面を作ります。

Bot の作成は、チャットで既存の Bot に頼む方法と、**Bots** ページの **New bot** から手動で作る方法の2つがあります（公式 `bots/manage-bots/`）。

## 仕組み

公式 `bots/how-bots-work/` の記述です。

- **スレッド**: Bot の会話は1本のスレッドで、**Bots** から開き直せます。Bot のスレッドは通常の **Sessions** 一覧とは別です（0.13.0 以降の一覧表示の扱いは「[出典間で記述が食い違っている点](#出典間で記述が食い違っている点)」）
- **メモリとワークスペース**: Bot は自分だけのメモリストアを持ち、以前のチャットの履歴や保存済みメモリを引き継ぎません。Bot と worker は同じメモリとワークスペースを共有します。メモリの分離も作業ツリーの分離も、ファイルシステム上の権限境界ではありません
- **Git の作業ツリー（0.12.0 以降）**: Git リポジトリで作業する Bot は、専用の作業ツリーとブランチを持ちます。ブランチ名の接頭辞は `agent.member_branch_prefix`（既定 `crew/`）です。Bot を削除すると、クリーンな作業ツリーは削除され、ブランチは残ります
- **conductor と worker**: スレッドで話す相手は **conductor** で、短い作業は自分で処理し、長い作業は別セッションの **worker** に任せます。worker は終わると conductor に報告します。conductor と worker の用語は、Conductor mode（[02_sessions.md](02_sessions.md)）のチャットとは別の入口です
- **能動的な動作**: **Heartbeat**（既定オフ・目標が必要。30分／1時間（既定）／2時間／4時間）、カスタムスケジュール、Daily／Weekly／Monthly のチェックイン（既定オフ・目標が必要）。有効にすると、Bot のチャットが閉じていても Gateway が動いている間に実行され、モデル呼び出しごとにクレジットを消費します
- **権限モード**: **Normal**・**Reads**・**Trust**。新しい Bot は **Trust** で始まります（App が取り込んだ Bot は **Normal**。公式 `bots/manage-bots/` 71行）。セキュリティポリシーとブロックされたコマンドは、どのモードでも適用されます。モデル・権限・目標・マイルストーン・チェックインのスケジュール・worker の能力を変えるとき、Bot は承認カードで確認を求めます
- **独立性**: 公式は、ある Bot が別の Bot のメモリを読むこと、別の Bot のスレッドへメッセージを送ること、その worker を操作することはできないと書いています
- **Profile card**: スレッドの見出しの Bot 名から開きます。**Sessions**・**Schedules**・**Goals**・**Profile** のタブがあります。0.12.0 以降の **Export as file** は `.kirobot` ファイルを書き出します（記憶・トランスクリプト・付与済み権限・承認モード・MCP サーバは書き出されません）

## 設定

設定の既定値は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md) と [04_reference/05_limits.md](../04_reference/05_limits.md) を参照してください。公式 `bots/manage-bots/` が扱う操作は次のとおりです。

| 操作 | 場所・内容 |
|---|---|
| モデルと reasoning effort | **Profile card → Profile → Settings**。worker 用に **worker model**・**worker reasoning effort** を別に設定できます（新しい worker に適用） |
| harness（0.13.0 以降） | Bot の profile の **Agent harness** の行。プレビューではなくなりました。**Inherited** は **Settings → Agent Harness** に従います（公式 `manage-bots/` 59行・CHANGELOG 0.13.0 節 319-324行） |
| 権限 | **Profile → Settings → Permissions**。変更は実行中の worker に適用されます |
| 一覧への表示とworker数（0.13.0 以降） | **Show in my Sessions list**、**Workers at once**（1〜32。`0` は制限なしで既定。公式 `manage-bots/` 110-111行） |
| ダッシュボード | **Dashboard** タブ。**Download as HTML**（0.13.0 以降）で1ファイルに保存できます（スナップショットで、更新されません） |
| 能力の追加 | **Edit bot → Abilities**。別のエージェントのツール・MCP サーバ・スキルをコピーします。セキュリティポリシーを上書きできません |
| 削除 | **Customize → Bots → Edit → Danger Zone → Delete bot**。ワークスペース・メモリ・過去のトランスクリプトは残ります。組み込みの Bot を削除しても自動では再作成されません |

**v0.14.0 の CHANGELOG が記述する追加**（0.14.0 節 97-101行。公式 4ページは記述していません）: Profile card の **Make a copy**（残すルール・目標・スケジュール・スキルを選べる）、削除した Bot のメモリを New bot ダイアログの Advanced settings で引き継ぐこと、取り込んだ Bot の組み込みダッシュボード、Schedules タブの **Only between**（Heartbeat を活動時間帯に限る）、Profile card の **Summarize old messages at**、**Workers can conduct**（既定オフ）、Bots ページの **Bots on your other crews**（開いている Remote Crew の Bot の一覧）。0.14.0 節 103-107行は、conductor が worker に許すスキルを指定できること、Bot の worker 上限が worker が開く全セッションを深さを問わず数えること、`/chat?new=1&prefill=...` に `&bot=<name>` を付けて Bot を指定できることを記述しています。

## v0.14.1〜v0.14.3 での変更

v0.14.1〜v0.14.3 の CHANGELOG（3版とも `### Notable fixes` だけで、`Before you upgrade` 節はありません）の Bots の項目です。公式 `bots/` 配下の4ページは v0.14.0 の固定時点から変わっていません。

- **Approvals 節でエージェントファイルを確かめて修復できます（v0.14.2）**: Bot の **Approvals** 節で、エディタの外で変更されたエージェントファイルを確認して修復できます（CHANGELOG 0.14.2節 35行）。`crew-mode.md` 1355-1372行は、最後の確認から変わったファイルは `materialization_changed` になり、チャットのエラー行の修正の案内がその Bot のエディタの **Approvals** 節を開くこと、確認できない変更のキーがあると `409 unreviewable_drift` で拒否することを記述しています
- **Add abilities と kiro-cli の AWS ツール（v0.14.1）**: Kiro のエージェントエンジン（KAS）で、kiro-cli の AWS ツールの allow ルールと AWS ツールの grant の設定があっても、**Edit bot → Abilities → Add abilities** でエージェントの能力をコピーできるようになりました（CHANGELOG 0.14.1節 55行。権限ルールの扱いは [09_security.md](09_security.md) の「v0.14.1〜v0.14.3での変更」）
- **Spend の Bots（v0.14.2）**: **Settings → Developer → Telemetry → Spend** が、Bot 自身の作業を **Bots** の下に出します（CHANGELOG 0.14.2節 41行）。`learn-cron-dashboard.md` 206-209行は、Bot 自身のチャット、その返信スレッド、Bot のサービスエージェントで動くすべてのターン（Bot が開く worker のチャットを含む）を1つの `bot` の層にまとめて **Bots** と表示し、サブエージェントの断片は `subagent` のままと記述しています
- **小さな修正（v0.14.2）**: Kiro Crew 自身のエンジンで、Bot の worker がエージェントのプロンプトを2回ではなく1回受け取ります。Board パネルは worker のチャットが開いても現在の表示を保ちます（いずれも CHANGELOG 0.14.2節 35行。対応する仕様書の行は特定していません）

## 出典間で記述が食い違っている点

### Bot のセッションを自分の Sessions 一覧に出すか

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**

| 出典 | 記述 |
|---|---|
| 公式 `bots/how-bots-work/`（32行。Page updated 2026-11-18） | 0.13.0 以降、Bot が開くチャットは **Sessions** 一覧に出ない。Bot の Profile card の **Sessions** タブに残る。両方に出すには、Bot の設定の **Show in my Sessions list** をオンにする |
| 公式 `bots/manage-bots/`（110行。Page updated 2026-11-18） | **Show in my Sessions list** は既定でオフ |
| CHANGELOG 0.14.0 節 100行 | Bot のセッションは、Bot の Sessions タブ上部の **Show <name> in my Sessions** をオフにするまで、Bot のフォルダの中で Sessions 一覧に出る。**Settings > Chat > Sessions** に **Show all bots in my Sessions** が加わった |
| `crew-mode.md` 2960-2975行 | **Show {name} in my Sessions**（Bot の `show_sessions_in_list`）は既定でオン。**Show all bots in my Sessions**（`dashboard.show_bot_sessions_in_list`）がオンの間は Bot 個別のスイッチは効かない |

CHANGELOG 0.13.0 節 317行は、公式と同じく「一覧に出ない」側の記述です。

## 制限事項

- Heartbeat とチェックインは、目標が設定されていることが前提です（公式 `bots/how-bots-work/` 91行）
- 公式は、Bot の権限は設定した権限とセキュリティポリシーで決まり、メモリの分離は権限境界ではないと書いています

## Kiro CLI との違い

- Bot は Crew Gateway 自身の機能です。Kiro CLI 単体の機能ではありません
- Bot の worker はハーネス（Kiro CLI など）のセッションとして動きます。ハーネスの選択は [15_agent-backends.md](15_agent-backends.md) を参照してください。Kiro CLI 単体の機能は [q-cli-docs](https://github.com/kamogashira-sys/q-cli-docs) を参照してください

## 未確認事項

- 公式 4ページと CHANGELOG・仕様書のあいだで、呼称（Bot と crewmate／Mate）が揃っていません。公式 `bots/` 46行は Feature Previews の「Crewmates」を挙げています。Bots の機能が既定で有効かどうかは、v0.14.0 の公式 4ページからは確認できません
- 公式 `bots/` は 0.14.0 の追加（Make a copy・Bots on your other crews ほか）を記述していません。公式の対応は未確認です
- 上の「Show in my Sessions」の食い違いは裁定しません

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/bots/>・<https://kiro.dev/docs/crew/bots/quickstart/>・<https://kiro.dev/docs/crew/bots/how-bots-work/>・<https://kiro.dev/docs/crew/bots/manage-bots/>
- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-mode.md>
- セッション: [02_sessions.md](02_sessions.md)
- チャット（Bot の Dashboard）: [03_chat.md](03_chat.md)
- エージェント・スキル: [07_agents-skills-steering.md](07_agents-skills-steering.md)
- 値の一覧: [04_reference/05_limits.md](../04_reference/05_limits.md)
- 更新履歴: [02_update/01_changelog.md](../02_update/01_changelog.md)
