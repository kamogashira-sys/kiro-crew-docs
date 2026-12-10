# セッション基盤

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 表記あり）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）
**出典**（`session.pool_size`既定値の不整合・`chat_turn_timeout_secs`クランプ上限の指摘）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/overview.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）
**出典**（タイムアウト・自動圧縮・Warm Pool の既定値の再測定）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/resource-protection.md>
（参照: 2026-09-13 / commit `8575209` / 版 v0.6.0）
**出典**（v0.7.0での変更・`wf-author:`・アイドル回収の無効化）: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-09-25）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**（v0.8.0・v0.9.0での変更・`remove()`/`destroy()`・`thread:`・Crew log の既定）: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-10-20）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.10.0・v0.11.0・v0.11.1での変更・サイドバーの並び順・ターン時間の上限・`_STATELESS_PREFIXES` の訂正）: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-10-20）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.12.2 での再検証・Bot への改称・ターン時間の上限・RSS リサイクルの既定値・Chat on a crew・Ultra Mode）: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-11-11）、<https://kiro.dev/docs/crew/chat/message-controls/>（Page updated 2026-11-12）、<https://kiro.dev/docs/crew/features/multi-instance/>（Page updated 2026-11-11）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-mode.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.14.0 での再検証・Conductor mode の GA・Bot のセッション一覧・Remote Crew の既定・セッションの回収と作成の設定）: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-11-24）、<https://kiro.dev/docs/crew/bots/how-bots-work/>（Page updated 2026-11-18）、<https://kiro.dev/docs/crew/features/multi-instance/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-mode.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [セッションとは](#セッションとは)
- [session_keyの形式](#session_keyの形式)
- [Warm Pool](#warm-pool)
- [Session Resume](#session-resume)
- [Circuit Breaker](#circuit-breaker)
- [v0.14.1〜v0.14.3 での変更](#v0141v0143-での変更)
- [v0.14.0 での変更](#v0140-での変更)
- [v0.12.0 以降の変更](#v0120-以降の変更)
- [v0.11.1での変更](#v0111での変更)
- [v0.9.0での変更](#v090での変更)
- [v0.8.0での変更](#v080での変更)
- [v0.7.0での変更](#v070での変更)
- [Session summaries（v0.3.0で追加）](#session-summariesv030で追加)
- [未確認事項](#未確認事項)

---

## セッションとは

各セッションは独立したACP接続で、それぞれ自分のコンテキストと文字起こしを持ちます。**`session_key`** という識別子でキーイングされ、この識別子がセッションの起源をエンコードします。

## session_keyの形式

`session_key` は名前空間付きの文字列で、起源によってプレフィックスが変わります。確認できているプレフィックス（`_STATELESS_PREFIXES` に列挙。Heartbeat／background は接頭辞ではない点を下で訂正しています）:

| プレフィックス | 起源 |
|--------------|------|
| `slack:<ts>` | Slackスレッド（`<ts>` はSlackのthread_ts） |
| `cron:` | Cronジョブ |
| `subagent:` | サブエージェント |
| `side:` | `/side` の一時的な会話（[03_chat.md](03_chat.md)参照） |
| `secretary:` | （内部用途） |
| `wf-author:` | ワークフローのオーサリング（オーサリング試行ごとに明示的に破棄される） |
| `wf-pool:` | ワークフローのプールされたワーカー（実行ごとにクリーンなセッションを渡す） |
| `thread:` | Bot（v0.12.0 で Mate から改称。v0.10.0 以前・公式ページの一部では crewmate）のチャットのメッセージへの返信スレッド（`session.md` で `_STATELESS_PREFIXES` に含まれると確認。機能は設定キー `dashboard.crewmate_threads` の背後で**既定 `false`**。設定キーは v0.12.2 でも `crewmate` の綴りのままです（`history.md` 3252行）。詳細は「[v0.9.0での変更](#v090での変更)」） |

**ステートレスなセッション**（cron・subagent・taskrunner・channel・secretary・side・heartbeat/background・`wf-author:`・`wf-pool:`・`thread:`）は `SessionMap`（`session_key → kiro_session_id` の永続マッピング）の対象外です。**長寿命の対話的セッションのみ**がマッピングされます。

v0.9.0 の `session.md` 2018-2034行（`99e6253`）で、上記の内容（`thread:` の追加を除く）が引き続き成り立つことを確認しました。

> **記述の訂正（Heartbeat／background）**: 本サイトは以前、表に `heartbeat:`／background の行を載せ、これを `_STATELESS_PREFIXES` の接頭辞として扱っていました。v0.11.1 の `session.md` 2502-2508行（`fe6f5be`）は、接頭辞付きのキーが `_STATELESS_PREFIXES` に一致する一方で、`_bg` と `_hb` は「同じステートレス分類の中の、永続キーかどうかを見る別の判定」で除外され、接頭辞ではないと記述しています。v0.9.0 の `session.md` 2017-2022行（`99e6253`）は heartbeat/background も含めて `_STATELESS_PREFIXES` による除外と書いていましたが、`heartbeat:` という接頭辞は v0.9.0 と v0.11.1 のどちらの仕様書にも列挙されていません。表の行は誤りだったため削除しました（v0.9.0 以前の本サイトの記述から続いていた誤りです）。Heartbeat／background のセッションが `SessionMap` の対象外であることは、v0.11.1 の `session.md` 2502-2506行でも成り立ちます
>
> 出典（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>
> （参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

> **記載漏れの修正**: `wf-author:` は v0.6.0 の `session.md`（586-587行、`8575209`）の時点で `_STATELESS_PREFIXES` の対象として記載されていましたが、本サイトの表から漏れていました。v0.7.x での新規追加ではありません。v0.7.2 では `session.md` 1258-1264行（`c67c506`）が同じ内容を記載しています。

> Slackのスレッドセッションには歴史的に2つのキー形式（レガシーな裸の `thread_ts` と正規の名前空間付き `slack:<ts>`）が存在し、両者を折り込む仕組みがあります。

## Warm Pool

`session.pool_size`（`overview.md`は既定 `0` = オフと明記）は、新しいセッションがkiro-cliのコールドスタートを払わずに開始できるよう、プロセスを事前起動します。プールされたプロセスは `session.pool_ttl_secs`（既定1800秒）を超えると、claim時に破棄されます。

> **一次情報内の不整合は解消しました**（v0.6.0 実測）。以前は `docs/architecture/overview.md` が「Warm pool (`session.pool_size`, default `0` = off)」、`docs/system-specs/modules/config.md` の Python dataclass が `pool_size: int = 2` と食い違っていました。**v0.6.0 では両方が `0`（既定は無効）で一致**します（`overview.md` 279行／`config.md` 957行「`0` (the default) disables. Single source of truth: `DEFAULT_POOL_SIZE`」）。ロード時のクランプ上限は `POOL_SIZE_MAX = 10`（`config.md` 1226行）。

- **画面上の名称と場所（v0.9.0）**: 公式 Configuration ページ（Page updated 2026-10-20）は、**Pre-started Sessions** カード（以前の名称は **Warm Pool**）が **Settings → Agent Harness** に移動したと記載しています。`pool_size` 等の既定値は v0.9.0 の `config.md` 2695行・3095行（`99e6253`）で変わっていません
- **アイドルタイムアウト**: `session.timeout_secs`（既定3600秒＝60分）経過後にセッションを回収。`0` を設定するとアイドル回収（idle sweep）が無効になります（公式 Sessions ページ／`session.md` 673行「`session.timeout_secs=0` leaves `idle_sweep_enabled` false」、`c67c506`）
- **ターン上限**: `agent.chat_turn_timeout_secs`（**既定14400秒＝4時間**。ロード時クランプは300〜86400秒。無効化不可）
  - **v0.5.0以前は7200秒＝2時間**でした。`resource-protection.md` 49行は「14400 is the default, not the ceiling」と明記しています
- **ツール承認の待機時間**: `agent.tool_approval_timeout_secs`（既定600秒＝10分。ロード時クランプは30〜7200秒、かつ `chat_turn_timeout_secs` より60秒以上小さい値へ丸められる）
- **サーキットブレーカー**: 1セッションで5回連続失敗するとリセットを強制
- **自動圧縮**: コンテキストウィンドウの `session.autocompact_pct`（**既定70%**）で発動。ロード時クランプは5.0〜90.0
  - ⚠️ **本サイトは以前「既定90%」と記載していました**。`config.md` 221行は既定値の変更履歴として `session.autocompact_pct` (90.0 -> 70.0, #4388) を挙げており、v0.6.0 実測値は **70.0** です（`config.md` 956行・`modules/cli.md` 742行「default 70%」）

## Session Resume

`session_key → kiro_session_id` の永続マッピングは `~/.kiro/crew/session_map.json` に保存されます。これにより `session/load` が、セッションが再利用される際にkiro-cliの会話履歴全体を復元できます。

- `get_or_create()`: マッピングを検索し、見つかって`.json`ファイルが存在すれば、ACPクライアントに `resume_session_id` を設定してWarm Poolをスキップ
- `reset()`: マッピングを**削除しません**（kiro-cliのセッションファイルはディスクに残る。次回の `get_or_create` が `session/load` を試みる）
- `remove()`: マッピングを**保持**します（復元可能な終了。タブを閉じる・エージェントを切り替える・アイドルで終了するなど）。次の `get_or_create` が再開します
- `destroy()` / `destroy_if()`: マッピングを削除します（恒久的な削除。再開は期待されません）

> **記述の訂正**: v0.7.2 の `session.md` 1279行（`c67c506`）と v0.8.0 の `session.md` 1777行は、`remove()` を「マッピングを削除」と記述していました。v0.9.0 の `session.md` 2042-2046行（`99e6253`）は上記のとおり `remove()` が保持、`destroy()` / `destroy_if()` が削除と記述しています。本内容は仕様書で確認したもので、CHANGELOG/Release 本文は説明していません。

## セッションのライフサイクル（呼び出し元別）

呼び出し元によってパターンが異なり、この違いには意味があります。人が見ているサーフェスはセッションを保持し、バックグラウンドジョブは保持してはいけません。

| 呼び出し元 | パターン |
|-----------|---------|
| チャネルハンドラ（Slack等） | スレッドごとに長寿命。`finally`で`release()`。アイドル失効で回収 |
| ダッシュボードスロット | スロットごとに長寿命。`finally`で`release()`。ユーザーが明示的にクローズ |
| Cronジョブ | ジョブごとのキー `cron:{id}`。`persistent_session: false` なら実行ごとに新しい `cron:{id}:{uuid}` キー |
| Heartbeat | サイクル中の並行タスクで1つの共有 `HEARTBEAT_KEY` |
| Subagent | エージェントごとのキー `subagent:{id}` |

## Circuit Breaker

1セッションで5回連続失敗すると、リセットが強制されます。

## v0.14.1〜v0.14.3 での変更

v0.14.1〜v0.14.3 の CHANGELOG（3版とも `### Notable fixes` だけで、`Before you upgrade` 節はありません）で確認できた、セッションの一覧と起動の変更です。チャットの削除は [03_chat.md](03_chat.md)、Board と Bot の修正は [18_bots.md](18_bots.md)、MCP の起動は [08_mcp-integration.md](08_mcp-integration.md) を参照してください。

- **再起動で信頼済みのチャットが先頭に来なくなりました（v0.14.2）**: Gateway を再起動しても、信頼済み（Trust）のチャットがすべてサイドバーの先頭に移って未読になることがなくなりました（CHANGELOG 0.14.2節 31行）。`session.md` 780-789行は、再起動時に書かれる通知の行を、一覧の並び（`last_turn_ts`）・`last_activity_ts`・`unread_ts` の活動として数えないと記述しています
- **小さな修正**: サイドバーのフォルダ／conductor／フラット表示を切り替えるボタンが、ホバーやキーボードのフォーカスですぐに名前を出します（CHANGELOG 0.14.2節 31行）。バックグラウンドのセッション起動がオン（CHANGELOG は既定と記述）のとき、履歴のあるチャットでエージェントを切り替えると、次の返信までの待ちが短くなることがあります（CHANGELOG 0.14.1節 57行。対応する設定キーと既定値は仕様書で特定していません）
- **Shared Crew**: 公式の新ページ `shared-crews/` に対応する [19_shared-crew.md](19_shared-crew.md) を設けました。下の「v0.14.0 での変更」の「Shared Crew は Preview のまま」は CHANGELOG 0.14.0 節の記述です。公式 `shared-crews/` は Preview に触れておらず、経路ごとの扱いは同ページの「共有の経路は2つあります」を参照してください

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

## v0.14.0 での変更

v0.13.0・v0.13.1・v0.14.0 の CHANGELOG（3版とも v0.14.0 タグの `CHANGELOG.md` に版節があります。`Before you upgrade` 節はありません）と、v0.14.0 の仕様書・公式ページで確認できた変更です。

### Conductor mode（v0.13.0 で GA。v0.12.0 の Ultra Mode から改称）

公式 `chat/sessions/`（58-69行。Page updated 2026-11-24）は、Conductor mode を「1つのチャットが、目標に向けて worker の crew を動かす」機能と説明しています。Ultra Mode は Kiro Crew 0.12.0 の Feature Preview でした。0.13.0 以降は標準ビルドで常に有効で、オンにする対象のスイッチはなく、プレビュー時代に保存したスイッチは無視されます。**LTS エディションは提供しません**。

- **開始**: 新規チャットのコンポーザにスイッチがあります。進行中のチャットでは許可ボタンの右にあり、オンにしたチャットはそのまま Conductor mode になります。0.13.1 以降は、既存のメッセージがあるチャットでオンにすると、そのチャットではオフにできないため確認ダイアログが出ます（**Don't show this notice again** のチェックあり。CHANGELOG 0.13.1 節 229行）
- **すべての新規チャットで使う**: **Settings → Chat → Sessions → Start New Chats in conductor mode**（既定オフ）
- **conductor の選択**: `agent.crew_mode_agent` が別のエージェントを指さない限り、`kirocrew-conductor` エージェントで動きます（`crew-mode.md` 30行）
- **操作**: サイドパネルの **Board** タブに worker が並び、**Pause all** で、サブチームを含む実行中の worker をすべて、**Resume all** まで止められます（Gateway を再起動しても維持されます）
- 公式は、Conductor mode を通常の **Queue**（1つのセッションでメッセージを順に実行する）とは別の機能と説明しています。Bot の conductor（[18_bots.md](18_bots.md)）と、Conductor mode のチャットは別の入口です

**Remote dispatch・Session Environments・Shared Crew は Preview のままです**（**Settings → Developer → Feature Previews**。CHANGELOG 0.14.0 節 159-163行・0.13.0 節 412-421行）。Remote dispatch では、conductor が接続中の各 crew の版・負荷・タグ・ログイン状態を一覧し、必要なログインとタグを持つ crew にだけ項目を置き、できない crew から項目を移せます。Session Environments は `KIROCREW_DEV_MODE` も必要です。

### Bot のセッションの扱い

Bot のセッションを自分の **Sessions** 一覧に出すかは、出典間で記述が食い違っています。詳細は [18_bots.md](18_bots.md) の「出典間で記述が食い違っている点」にまとめました（公式は既定オフ、CHANGELOG 0.14.0 節 100行と `crew-mode.md` 2960-2975行は既定オン）。本サイトは裁定しません。

### Remote Crew（`instances.enabled`）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
> - **公式 `features/multi-instance/`**（11・15行。Page updated 2026-11-18）: 「Opt-in. Off by default.」。`instances.enabled` を `true` にして Gateway を再起動する手順
> - **CHANGELOG 0.14.0 節**（56-58行）・**`config.md` 970行**: Remote Crew は既定でオンになった（`instances.enabled` の既定が false から true へ。保存済みの `false` は保持）

**Chat on a crew** のスイッチは、公式 15行では Preview のままです（`history.md` 748行も「Chat on a crew preview」）。

### セッションの回収と作成

- **`session.automated_idle_timeout_secs`**（既定 `0`＝オフ）: 自動化が起こしたターンの後のセッションに、別のアイドル回収時間を与えます（`config.md` 3910行・`session.md` 2343-2358行）。v0.12.2 の仕様書にこのキーはありません。CHANGELOG・Release 本文に説明がなく、仕様書にだけある項目です
- **`session.max_per_creator`**（既定 50）: Bot 自身のチャットや conductor が同時に開ける生きたセッションの数（`config.md` 3922行・4520行）。公式 `configuration/` 123行は **Sessions per creator** を 10〜450（既定 50）と記述しています（Settings → Chat → Sessions。次のセッションから再起動なしで反映）
- **中断後の再開**: 更新のために止めたとき、止める前に切られたチャットは、新しい版が起動してから停止後30分以内に自動で再開します。`kirocrew resume` は切られた Bot のスレッドも再開し、遅い Gateway を最大15秒待ちます（CHANGELOG 0.14.0 節 36行）

### サイドバーとセッション操作（C-L2）

CHANGELOG 0.13.0 節 277-310行・0.14.0 節 109-132行に、最後に閉じたセッションを開き直す Cmd+Shift+T（公式 `chat/sessions/` 158-160行）、サイドバーから返信する **Quick Reply Card**（**Settings → Chat → Sessions → Quick Reply Card on Hover**。同 156行）、検索の best match 順と引用句・`-` による除外（同 83行）などが載っています。Slack で始まった会話は、既定ではセッション一覧に出ません。**Show Slack conversations in the session list** をオンにすると Slack フォルダに入ります（CHANGELOG 0.14.0 節 54行。History と search には出ます）。

### 呼称の食い違い（仕様書側の更新）

v0.14.0 の `session.md` 3710行は「a reply thread on a **Bot** chat message」に変わりました（v0.12.2 は mate）。`history.md` は設定キー `dashboard.crewmate_threads`（既定 `False`）を 3754行に残しています（識別子は crewmate のまま）。公式 `bots/`（46行）・`capabilities/agents/`（84-86行）は crewmate／Mates の語を残しており、CHANGELOG・仕様書の Bot との呼称の食い違いは継続しています。

### v0.14.0 でも値が変わらなかったもの

`session.autocompact_pct` 既定 70.0（`config.md` 3914行）、`session.pool_size` 既定 0・上限 10（3917行・4512行）、`session.timeout_secs` 3600（3909行）、`agent.chat_turn_timeout_secs` 14400（クランプ 300〜86400。3871行・4513行）、`tool_approval_timeout_secs` 600（3872行）、`session.watchdog_rss_max_mb` 4096（3919行）、サーキットブレーカー5回連続失敗（`session.md` 2225行）、`dashboard.folder_sort` 既定 `custom`（`config.md` 4060行）、`dashboard.crewmate_threads` のフラグ（`history.md` 3754行）、`KIROCREW_CREW_LOG` 既定オン（`crew-log-core.md` 179行）、ステートレスなセッションの接頭辞の扱い（`session.md` 3694-3711行）を v0.14.0 で再確認しました。`session.autocompact_pct` の変更の記録は `config.md` 949行（「90.0 -> 70.0」）、`session.watchdog_rss_max_mb` は同 959行（「1536 -> 4096」）です。

**出典**: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-11-24）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.0 以降の変更

v0.12.0〜v0.12.2 の CHANGELOG（v0.11.2 は CHANGELOG に版節がありません）と v0.12.2 の仕様書・公式ページで確認できた、セッション運用に関わる変更です。

### 呼称: Mate から Bot へ（v0.12.0）

CHANGELOG.md v0.12.0節 198行（`b659923`）は、**Mates が Bots に改称され、画面・プロンプト・言語のすべてで Bots と呼ばれる**と記載しています。Bots の行・`/members` ページ・コマンドバーの Bot の行は常に表示され、プレビューのスイッチは不要になりました（194行も「Bots (the new name for Mates)」と記載）。本ページでは、v0.12.0 以降の説明を **Bot**（v0.12.0 で Mate から改称）と書きます。設定キー・識別子・API パス（`dashboard.crewmate_threads`、`mate` を含む名前など）は一次情報どおりの綴りのままです。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（呼称）
> - **CHANGELOG v0.12.0**（194行・198行）: Bots が新しい名前です
> - **公式 `bots/`**（Page updated 2026-11-11）は「Kiro bots」と記述する一方、導入の手順（46行）は **Settings → Developer → Feature Previews → Crewmates** と **Crewmates** ページ、「Mate」という最初の Bot に言及しています
> - **公式 `capabilities/agents/`**（Page updated 2026-11-11）の導入の手順（86行）は「In Kiro Crew 0.11, enable **Settings → Developer → Feature Previews → Mates**」と記述し、本文は crewmate の語を使います
> - **公式 `chat/sessions/`**: v0.12.2 時点（Page updated 2026-11-11）は Crew Mode の節（62行）が **Crewmates** を有効にする手順でした。v0.14.0（Page updated 2026-11-24）にこの節はなく、crewmate の語は 56行（「in a crewmate chat it offers Send now, Edit, and Cancel」）だけです
> - **仕様書**: v0.12.2 の `session.md` 3150行は「a reply thread on a mate chat message」でしたが、v0.14.0 の `session.md` 3710行は「a reply thread on a **Bot** chat message」です。`history.md` 3754行は設定キー `dashboard.crewmate_threads`（既定 `False`）を残しており、識別子は crewmate のままです。`crew-mode.md` には mate／crewmate の語が v0.14.0 でも多数あります

Bot が開いたチャットとフォルダは、Bot の名前のサイドバーフォルダにまとまり、Bot はリポジトリごとに自分の git worktree で作業します。Bot 自身のスレッドは **Bots** から開きます（CHANGELOG.md v0.12.0節 199-203行。公式 `bots/how-bots-work/` 30行）。

### ターン時間の上限（公式ページが対応を明記）

公式 `chat/message-controls/`（Page updated 2026-11-12）の「Turn time limit」は、**Settings → Chat → Advanced → Turn Time Limit (seconds)** が全セッションの上限を決め、既定は `14400`（4時間）、範囲は `300`〜`86400`（24時間）で、無効にはできないと記述しています。`config.json` の `agent.chat_turn_timeout_secs` キーが同じ値を持つとも記述しています。1つのセッションだけの上限は、タイムアウトのカードの **Change turn time limit**、またはセッションメニューの **Turn time limit** で、`30m`・`1h`・`2h`・`4h`・`8h`・`12h`・`24h` のいずれか、または **Same as all sessions** を選びます。セッションごとの上限は次のターンから有効です。（v0.11.1 までは、画面の名称とキーの対応を明記した一次情報がありませんでした。）

**出典**: <https://kiro.dev/docs/crew/chat/message-controls/>（Page updated 2026-11-12）

### RSS リサイクルの既定値の変更（仕様書にだけ記述がある）

`session.watchdog_rss_max_mb` の既定は、v0.12.2 では **4096**（MiB。`0` で無効）です（`config.md` 3391行の `DEFAULT_WATCHDOG_RSS_MAX_MB`、`session.md` 2411行、`config.md` 741行の既定値変更表「1536 -> 4096」）。v0.11.1 の仕様書は既定を `0`（無効）と記述していました（`session.md` 1856行、`config.md` 720行）。実行中のターンがあるセッションと、サブエージェントが実行中・待機中の親は、リサイクルされません（`config.md` 3391行）。4096 は v0.12.0 タグの `config.md` 3345行が初出で、v0.11.2 タグは `0` です。CHANGELOG の v0.12.0〜v0.12.2 の版節に、この既定値の変更を告知する項目は見つかりません。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

### Chat on a crew（Preview。旧 Remote crew sessions）

公式 `features/multi-instance/`（Page updated 2026-11-11）は、`instances.enabled` を `true` にして Gateway を再起動し、**Settings → Remote Crew** で crew を接続したうえで、**Settings → Developer → Feature Previews → Chat on a crew** を有効にすると記述しています。Kiro Crew 0.10.0 以降は、この1つのスイッチが作成メニューに **New chat on crew** を加え、接続した各 crew のセッションを **Sessions** の一覧に表示します。v0.9 の別のスイッチ **Remote crew sessions** はなくなり、以前のスイッチをオンにしていたマシンは、**Chat on a crew** をオフにするまで機能が続きます。`history.md` 643行も「Chat on a crew preview」と記述しています。この名称の変更を告知する CHANGELOG の項目（v0.10.0 以降）は見つかりません。

**出典**: <https://kiro.dev/docs/crew/features/multi-instance/>（Page updated 2026-11-11）

### 再起動後の再開・キュー・送信

- **計画再起動後の再開**: 計画された再起動で中断されたチャットが再開します。キューのメッセージは、そのカードのエディタが開いている間は待ち、実行の直前に再確認されます。セッション自身のメッセージは、サブエージェントの後ろで待たされません（CHANGELOG.md v0.12.1節 53-56行）
- **中断されたセッションの一括再開**: 再起動やスリープで中断されたセッションがあるとき、サイドバーの検索ドックに「N interrupted sessions」と **Resume N sessions** が出ます（CHANGELOG.md v0.12.0節 256行）。`feature-map/README.md` 131行（feature-map のみ）は、5件を超えると確認が出ること、サーバーは同時に最大4ターンを再開することを記述しています
- **何も実行中でないときの送信**: メッセージはキューに入り、「thinking」のまま固まりません（CHANGELOG.md v0.12.0節 326行）
- **steer の取り消し**: 実行中のターンがまだ読んでいない steer は、取り消し・コンポーザでの編集・キューへの変更ができます（Kiro CLI ハーネスのみ。同 238行）
- **ゲートウェイの更新**: Kiro Crew は、実行中のゲートウェイを更新のために再起動しません。新しい版はバックグラウンドでダウンロードされ、**Update** は次の起動への印を付けるだけで、デスクトップアプリは終了時にインストールします（CHANGELOG.md v0.12.2節 11行）

### 通知（v0.12.0）

**Settings → Notifications** に、**Push notifications** の「Notify me even when Kiro Crew is closed」（インストール済みの PWA。iOS はホーム画面に追加した後）、**Custom sounds**（MP3・WAV・OGG）が加わりました。期限が切れて未回答のままの承認は bell に通知が残り、対応が必要なエラーで止まったチャットは「Chat errors」の bell の項目になります（CHANGELOG.md v0.12.0節 266-270行）。

### Preview 機能（v0.12.0）

> v0.13.0 で **Ultra Mode は Conductor mode として GA** になりました（上の「[v0.14.0 での変更](#v0140-での変更)」）。以下は v0.12.0 時点の記述です。

いずれも **Settings → Developer → Feature Previews** のスイッチで有効にする Preview です（CHANGELOG.md v0.12.0節 314-324行）。

- **Ultra Mode（v0.12.0 時点。v0.13.0 で Conductor mode に改称・GA）**: 新しいチャット、または進行中の通常のチャットで、conductor が各タスクを専用のワーカーチャットへ渡します。サイドパネルの **Board** タブが、必要な対応・停滞・実行中で crew を表示します。上の「[未確認事項](#未確認事項)」の Crew Mode の食い違いと関係します
- **Remote dispatch**（v0.14.0 でも Preview）: Ultra Mode のチャットが、Remote Crew に接続したマシンでタスクを実行できます。マシンに30分間到達できないタスクは解放され、再送の対象として表示されます
- **Session Environments**: **Settings → Session Environments** で Coder・Fly.io Sprites・boxd のワークスペースへ接続します。ゲートウェイに `KIROCREW_DEV_MODE` の設定も必要です
- **Shared Crew**: オーナー専用で、ゲートウェイの再起動後に有効になります。Tailscale 経由でこのマシンを共有します

### サイドバー・セッションメニュー（v0.12.0）

行メニューに **Copy session ID**・**Reference in chat**・**Move to folder → New folder**、Filter メニューに **Group by kind**・**Not in progress**、**Clean up sessions** に 14日・30日の期間が加わりました。セッションの色がチャットのヘッダーに反映され、Settings → Display → Sidebar に Categorical パレット（12色）が加わり、セッションタブはドラッグで並べ替えられます。フォルダのヘッダーメニューに **Pin folder**、セッションのヘッダーメニューに **Initial prompt**（最初のメッセージの表示・コピー・同じエージェント／プロジェクト／フォルダでの新規セッション下書き）が加わりました。Cmd+O（Windows・Linux は Ctrl+O）で現在のセッションを別ウィンドウに出せます。別のセッションから送られたメッセージは、送信者名つきのカードで表示され、送信側のチャットには **Sent to @name** のカードが出ます（CHANGELOG.md v0.12.0節 245-258行）。

公式 `chat/sessions/`（Page updated 2026-11-11）は、**Settings → Chat → Collapse dormant sessions**（既定 7日、**Never** も選べる）による休眠セッションの折りたたみも記述しています。前回の固定時点の公式ページ本文が保存されていないため、この項目が v0.12.x で加わったかどうかは判定できません。

出典: CHANGELOG.md v0.12.0節 194-203行・238行・245-258行・266-270行・314-326行、v0.12.1節 53-56行、v0.12.2節 11行（`b659923`）。

## v0.11.1での変更

v0.10.0・v0.11.0・v0.11.1 の CHANGELOG と v0.11.1 の仕様書で確認できた、セッション運用に関わる変更です。v0.11.1 の CHANGELOG（5-54行）で本ページに関わるのは、バックグラウンド処理の項目（下記）とツール承認の項目（「アクセス制御」節）です。

### サイドバー（v0.11.0）

- **手動の並び順**: セッションをピン留めしていない2行の間にドロップすると、並び順が **Manual** に切り替わり、**Sorted by hand** と Undo が表示されます。フォーカスした行は Alt+↑／Alt+↓ で動かせます。並び順と並び替えの選択はゲートウェイに保存されるため、どのブラウザでも同じ一覧になります（CHANGELOG.md v0.11.0節 113-116行）。並び替えのキーは `dashboard.session_sort`（**既定 `date-desc`**）で、最終アクティビティ・作成日時・名前のそれぞれの昇順・降順に加えて `manual` を取ります。ピン留めした行は自分の順序を保ちます（`config.md` 3125行・3745-3750行）。v0.9.0 の `config.md` に `session_sort` はありません
- **複数セッションへの一括送信**: サイドバーの **Broadcast message** が、1通のメッセージを複数のセッションへ一度に送ります（CHANGELOG.md v0.11.0節 117-118行）
- **新規チャットの既定フォルダ**: **Settings → Chat** で **Default Sidebar Folder for New Chats** を選べます（同 118行）。ピン留め行の帯は、タグのフィルタで一覧を絞り込んでいる間、ラベル付きで表示されます（同 119行）
- **セッションタブ**: **Settings → Chat → Sessions** で、サイドバーのセッションを専用のセッションタブで開けるようにできます（同 103-104行）
- **検索**: `title:` を前に付けると、セッション検索がタイトルだけを対象にします。中国語の検索語は1文字ずつではなく単語に分割されます（同 120-121行）
- **通知**: 通知は送信者ごとにまとまり、グループ単位で消せます。**Fix with Crew** は、通知の内容と次の手順の依頼を入力済みにした新しいチャットを開きます。エージェントが公開した通知は、その元のセッションへリンクします（同 122-124行）
- **Git タブ**: チャットが作業しているすべてのリポジトリをサイドパネルの Git タブが一覧します（同 106-107行）

### サイドバー（v0.10.0）

- フィルタメニューに **Filter by model** が加わり、モデルごとのセッション数と **Hide sessions on these models** の行が出ます
- 作業中のセッションの名前の前に脈動する点が出ます。crew グループのヘッダーは、承認待ち・回答待ち・作業中のチャットの件数を表示します
- crew 自身のフォルダは、その crew のグループの中に表示されます。**Settings → Chat → Sessions → Show Full Titles While Scrolling** は、スクロール中も長いタイトルを読める状態に保ちます

出典: CHANGELOG.md v0.10.0節 307-314行（`fe6f5be`）。

### 仕様書・feature-map にだけ記述がある項目（CHANGELOG・Release 本文に説明なし）

> 本節の項目は `docs/feature-map/README.md` の記述です。`docs/feature-map/` は一次情報の順位表（UPDATE_GUIDE §3）に載っていない資料のため、各項目は「feature-map のみ」と明記します。CHANGELOG・Release 本文は説明していません。

- **Mute（feature-map のみ）**: セッション行の ⋯ メニューの **Mute this session**／**Unmute this session** で、そのセッションの完了音・バックグラウンド完了のトースト・未読バッジを止めます。承認プロンプト、利用者の入力待ちで止まる完了、終了時のエラーは、ミュート中でも通知されます。**既定はオフ**で、設定できるのは利用者だけです（エージェント／MCP の経路はありません）。**Mute sessions this one opens** は、ゴールの conductor のようにほかのセッションを開くセッションの行で、そのセッションが開いたセッション（その先に開かれたものも含む）を同様に静かにします（`feature-map/README.md` 107-108行）
- **Broadcast の仕様（feature-map のみ）**: 実行中のターンを持つセッションには、メッセージが steer として届きます。そのほかのセッションには通常の送信になります。メッセージを受け取れないセッション（peer crew のセッション・読み取り専用の relay archive）は対象になりません。Mate のチャットは、対象に含める／除くを選べ、既定では除かれます（同 128行）
- **新規チャットの既定フォルダの仕様（feature-map のみ）**: 既定のフォルダはオプトインで、フォルダの project と agent の pin を新規チャットが引き継ぎます。明示したフォルダが優先されます（同 93行）
- **セッションタブで開く設定の既定（feature-map のみ）**: **Open Sidebar Sessions in a Session Tab** の既定はオフです（同 94行）
- **短縮名のリンク（feature-map のみ）**: `/chat?sid=chat-7` のように短縮名でセッションを指す URL が、そのセッションを開きます。同じ名前のセッションが複数あるときは最も古いものを開き、ほかのセッションを通知で一覧します（同 104行）
- **復元できなかったタブの通知（feature-map のみ）**: ゲートウェイの再起動でタブを復元しきれなかったとき、「N tabs were not restored」と表示します（同 105行）

**出典**（feature-map）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/feature-map/README.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

### ターンの時間の上限と回復（v0.10.0）

- **ターン時間の上限**: **Settings → Chat → Advanced → Turn Time Limit (seconds)** が、1ターンが走れる最長の時間を決めます。タイムアウトのカードから、1つのセッションだけを別の上限で走らせられます（CHANGELOG.md v0.10.0節 286-288行）。仕様書の設定キー `agent.chat_turn_timeout_secs`（既定14400秒、ロード時クランプ 300〜86400）は v0.11.1 でも同じです（`config.md` 2979行・3543行）。設定画面の名称 **Turn Time Limit (seconds)** とこのキーの対応は、v0.11.1 の一次情報には明記がありませんでした。v0.12.2 時点の公式 `chat/message-controls/` が対応を明記しています（「[v0.12.0 以降の変更](#v0120-以降の変更)」参照）
- **セッションごとの上限（feature-map のみ。v0.12.2 の選択肢は「[v0.12.0 以降の変更](#v0120-以降の変更)」参照）**: セッション行の ⋯ メニュー（または右クリック）の **Turn time limit** でプリセットを選ぶか **Same as all sessions** に戻します。範囲は全体設定と同じ 300〜86,400 秒で、次のターンから有効です（`feature-map/README.md` 109行。CHANGELOG・Release 本文に説明なし）
- **ネットワーク断**: モデル提供元への短いネットワーク断は、ターンを失敗させず待ちます（CHANGELOG.md v0.10.0節 289-290行）
- **満杯の会話**: 続けられないほど満杯の会話は、再試行を繰り返さず、新しいセッションを提案します（同 291-293行）

### セッションに関する修正（Notable fixes）

- **v0.11.0**: 新規チャット・フォーク・インポートは、遅れて届く古いセッション一覧で閉じません。新規チャット中の Back は元のセッションに戻ります。メモリモードを切り替えてもコンポーザの下書きが残ります。制限（throttle）されたターンは、プロンプトを1通だけ再送します。Claude の seat usage limit は、再試行せず上限として報告します（CHANGELOG.md v0.11.0節 197-203行）
- **v0.11.1**: ライブの crew log・knowledge ingest・サブエージェントのイベントなどのバックグラウンド処理が、何も言わずに止まらず最後まで走ります（CHANGELOG.md v0.11.1節 35-37行）

### アクセス制御に関わる変更

- **v0.11.0**: owner gate が、セッションの履歴・knowledge の読み取り・タスクの操作を覆います。各ハーネス自身の権限ファイルは書き込み保護されます（CHANGELOG.md v0.11.0節 222-224行）
- **v0.11.1**: バックグラウンドのツール承認ごとに個別の id が付き、1つの回答が別の承認を決着させません（CHANGELOG.md v0.11.1節 29-31行）

### 呼称の変更: crewmate から Mate へ（v0.11.0。v0.12.0 で Bot に改称）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（v0.11.1 時点の記述）
> - **CHANGELOG v0.11.0**（59行・74-75行）: 「crewmate」は見える場所すべてで「Mate」と表示されます。Mates ページ・roster・ダイアログ・設定の行・チャットのヘッダーが Mate と表示します（`fe6f5be`）
> - **公式ページ**（Sessions・Agents は Page updated 2026-10-20）: 「Crewmates」のままです
> - **仕様書**（`fe6f5be`）: 読み手に見える箇所は「Mate」「the Mates page」ですが（`session.md` 2518-2519行・`crew-mode.md` 48行）、設定キー `dashboard.crewmate_threads` のように識別子は `crewmate` の綴りのままです（`history.md` 2679行）

v0.12.0 で呼称がさらに変わりました。v0.12.2 の記述は「[v0.12.0 以降の変更](#v0120-以降の変更)」の「呼称: Mate から Bot へ」を参照してください。本節以下の v0.11.1 の節では、当時の呼称に合わせて Mate と書いています。

### Remote crew sessions（v0.10.0）

- Remote Crew の行と crew のウィンドウのヘッダーは、crew が古いビルドで動いているときにそれを示し、更新を提案します。オーナーは1つのリモート crew を個別に無効にできます（CHANGELOG.md v0.10.0節 346-348行）。Remote crew sessions を Feature Preview として使う点（「[v0.9.0での変更](#v090での変更)」）が v0.11.1 でも同じかどうかは、v0.11.1 の一次情報では確認できませんでした（v0.12.2 時点のスイッチ名は「[v0.12.0 以降の変更](#v0120-以降の変更)」参照）

### v0.9.0 の記述が v0.11.1 でも成り立つことの再確認

- `session.pool_size`（既定 0）と `POOL_SIZE_MAX = 10`: `config.md` 3017行・3542行。`session.timeout_secs`（既定3600秒）: 3012行。`session.idle_exempt_keys`（既定 `[]`）: 3013行。自動圧縮 `session.autocompact_pct`（既定 70.0、クランプ 5.0〜90.0）: 3016行・710行
- `agent.chat_turn_timeout_secs`（既定14400、クランプ 300〜86400）: `config.md` 2979行・3543行。`agent.tool_approval_timeout_secs`（既定600、クランプ 30〜7200、かつ `chat_turn_timeout_secs` より60秒以上小さい値へ）: 2980行・3544行
- サーキットブレーカー（5回連続失敗でリセット）: `session.md` 1448行
- Session Resume の `reset()`・`remove()`・`destroy()`・`destroy_if()` の扱い、`wf-author:`・`wf-pool:`・`side:`・`thread:` がステートレスである点: `session.md` 2498-2521行
- Crew log が既定で記録される（`KIROCREW_CREW_LOG` 既定 on）: `crew-log-core.md` 179行。`dashboard.folder_sort`（既定 `custom`）: `config.md` 3124行。`dashboard.title_refresh_every_turns`（既定 0）: `learn-cron-dashboard.md` 5033行
- `dashboard.crewmate_threads`（既定 false、オフのとき `404 slot_not_found`）: `history.md` 2679-2686行
- セッション起動は低速なホストで90秒待ちます: `acp-client.md` 3154行。Feature Previews は Developer Mode の背後にない: `learn-cron-dashboard.md` 5025行（v0.12.0 で Developer Mode 自体が廃止されました）
- 公式 Sessions ページ（v0.11.1 の固定時点では Page updated 2026-10-20）の Crew Mode・Memory modes・Steer／Queue の説明は、v0.9.0 時点から変化なしでした（v0.12.2 時点の同ページは Page updated 2026-11-11 で、現行本文は Memory modes・Typing ahead・Crew Mode の記述と一致しています）

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/history.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-log-core.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/learn-cron-dashboard.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/acp-client.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-10-20）

## v0.9.0での変更

公式 Sessions ページ（Page updated 2026-10-20）と v0.9.0 の CHANGELOG で確認できた、セッション運用に関わる追加・変更です。

### サイドバーのフィルタ・フォルダ・タイトル

- **状態でフィルタを隠す／一時停止**: フィルタメニューの **Unread**・**In progress**・**Pinned** のチップは、一致するセッションだけを表示するか、eye-slash ボタンで**非表示**にするかを選べます。**Pause all filters** がすべての状態チップを一度に外し、**Resume all filters** が戻します。ピン留めしたセッションは、タグや状態のフィルタで絞り込んでいる間も表示されます（検索と隠しフォルダは適用されます）
- **空のフォルダの整理**: サイドバーのヘッダーメニューの **Clean up empty folders** が、開いているセッションも設定も持たないフォルダを削除前にプレビューします。**Include top-level folders** で最上位のフォルダも対象にでき、プレビュー後にセッションが加わったフォルダは残ります。削除したフォルダ内の古いセッションは Older Sessions に残ります
- **フォルダの折りたたみとチップ**: 開いているフォルダの行の横にある連結線をクリックすると、そのフォルダが折りたたまれます（キーボードではフォルダのヘッダーのトグル）。チャットにインラインコードで書いたフォルダのパス（例: `projects/billing`）は、フルパスが1つのフォルダと一致するときだけ、そのフォルダを表示するチップになります
- **Regenerate title**: セッションの行メニューの **Regenerate title** が、現在のタイトルを新しく生成したものに置き換えます
- **Mark sessions unread only when they need you**（**Settings → Notifications → Alerts**）: バックグラウンドのセッションを、エージェントが終了したか回答待ちになったときだけ未読にします（新しいメッセージごとではありません）
- **プロジェクトピッカー**: プロジェクトを選ぶピッカーに **Favorites**・**Recent**・**Browse** のタブがあります。Recent または Browse から星を付けると Favorites に入り、Favorites があればピッカーはそこで開きます
- **Dim Inactive Panes**（**Settings → Chat → Sessions**）: フォーカスのない分割ペインを薄くする設定で、off にできます（`configuration` ページ）

出典: CHANGELOG.md v0.9.0節 71-82行・154-157行（`99e6253`）。
**出典**: <https://kiro.dev/docs/crew/chat/sessions/>・<https://kiro.dev/docs/crew/configuration/>（いずれも Page updated 2026-10-20）

### 起動・再開・終了時の挙動（Notable fixes）

- 忙しいセッションをサイドバーから閉じるときは、先に確認が出ます。セッションを閉じたあとも、戻る／進むが動きます
- チャネル・cron・サブエージェントのターンでバックエンドがセッションを失ったときは、失敗せずにセッションを再読み込みします。キュー済みのメッセージはリサイクルのリセットで残り、停滞（stalled）したサブエージェントがユーザーのメッセージをせき止めません

出典: CHANGELOG.md v0.9.0節 161-167行（`99e6253`）。

### Remote crew sessions（Preview）

> v0.10.0 以降は **Chat on a crew** の1つのスイッチに統合され、v0.9 の **Remote crew sessions** のスイッチはなくなりました（「[v0.12.0 以降の変更](#v0120-以降の変更)」）。以下は v0.9.0 時点の記述です。

**Preview** です。**Settings → Developer → Feature Previews → Remote crew sessions** を有効にすると、接続した peer crew のセッションが、その crew 自身のトランスクリプト・実行状態・承認への窓として開きます。**New chat on crew** は peer 側にセッションを作り、このマシンには保存されません（公式は、メモリ上のキャッシュ以外はこのマシンに保存されないと記載しています）。

- 前提は、`instances.enabled` を `true` にして Gateway を再起動し、**Settings → Remote Crew** で crew を接続しておくことです（`instances.enabled` は既定オフ）
- Sessions の一覧は **Local** が先頭で、続いて crew ごとの折りたたみグループです。グループのヘッダーには **Online**・**Reconnecting**・**Error**・**Offline** のバッジが付きます
- 以前のビルドが turn relay（廃止済み）で peer 上で動かしたチャットは、読み取り専用で開きます
- 両方のマシンが同じ Kiro Crew の版を動かしている必要があります。版が異なるときは、窓に両側の版が表示されます（公式 Multi-instance ページ）

出典: CHANGELOG.md v0.9.0節 84-96行（`99e6253`）。
**出典**: <https://kiro.dev/docs/crew/features/multi-instance/>（Page updated 2026-10-20）

### `session.idle_exempt_keys` と返信スレッド

- **`session.idle_exempt_keys`**（既定 `[]`）: アイドル時計で失効させないセッションキーの一覧です。最大 10 件（`POOL_SIZE_MAX` と同じ）、各キー 512 文字以下で、超過したキーは切り詰めずに破棄され、1回警告が記録されます。ダッシュボードやcronに結び付いたセッションは、そのタブが閉じたときの回収と RSS リサイクル（`session.watchdog_rss_max_mb`。v0.12.2 の既定は 4096 MiB で、`0` で無効。v0.11.1 までの既定は `0`＝無効。「[v0.12.0 以降の変更](#v0120-以降の変更)」参照）の対象のままです（`config.md` 2691行、`99e6253`）
- **`thread:`（Mate〈v0.10.0 以前・公式ページでは crewmate〉のチャットの返信スレッド）**: `session.md` 2031-2034行が `_STATELESS_PREFIXES` に含まれると記述しています（`side:` と同じ理由として、コールドセッションでは `build_thread_message` が封筒全体を再構築する、と記載されています）。機能は `dashboard.crewmate_threads`（**既定 `false`**）の背後にあり、オフのときは3つのルートが 404 `slot_not_found` を返します（`history.md` 1863-1876行、`99e6253`）

> 本節の2項目は v0.9.0 タグの仕様書で確認したもので、CHANGELOG/Release 本文は説明していません。

**出典**（`session.idle_exempt_keys`・`thread:`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/history.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.8.0での変更

### Crew log が既定で記録される

v0.8.0 から、チャットごとの redact 済みの記録（Crew log）が**設定なしで保持されます**。セッション ledger・conductor の作業ボード・Issue Radar の crew ledger が新規インストールで動きます。会話を削除またはゴミ箱に移すと、その Crew log も一緒に削除され、ストレージ画面は Crew log をセッションと合わせて数えます。`KIROCREW_CREW_LOG=0` で全体を無効にできます。v0.7.2 までは既定オフで、`KIROCREW_CREW_LOG=1` の設定が必要でした（下の「v0.7.0での変更」の Session work ledger を参照）。

出典: CHANGELOG.md v0.8.0節 330-334行（`99e6253`）。
**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/crew-log-core.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。160行「defaults on」。v0.7.2 の同ファイル145行は「defaults off」）

### サイドバー・フォルダ・タグ・タイトル

- **フォルダ単位のステアリング**: フォルダの設定に追加のステアリングディレクトリを指定でき、そのフォルダとサブフォルダに入れたすべてのチャットが、任意のエージェントバックエンドでそのステアリングつきで始まります
- **Folder order**: サイドバーのソートメニューに **Folder order**（`custom`・`name`・`created`）が加わりました。`dashboard.folder_sort` の既定は `custom` で、フォルダの保存済みの並びは書き換えません（`config.md` 2788行・3200-3216行）
- **conductor view**: サイドバーの lane ボタンの **conductor view** が、各セッションを開いた側のセッションの下にネストします。折りたたんだ行に子と needs-you の件数が出ます。タグボードが有効なときは出ません。Crew log を読みます（Crew log は無効にしない限り記録されます）
- **Manage Tags の Agent permissions**: タグごとに **Human only**・**Agent: add only**・**Agent: add & remove** を選べます。v0.8.0 より前に作ったタグは、dashboard の owner が **Set up agent permissions** を選ぶまで agent-locked のままです（既定は安全側）
- **フォルダ行のメニュー**: フォルダ行の右クリックまたは長押しで、三点ボタンと同じメニューが出ます
- **`dashboard.title_refresh_every_turns`**（`config.json`、**既定 `0`**）: 自動生成タイトルを N ターンごとに再検討します。`0` は 8・24 ターン目のマイルストーンだけです。loader は `0` か 4〜1000 に制限します。更新ごとにバックグラウンド呼び出しが1回かかり、ユーザーが付けたタイトルは変更しません（`learn-cron-dashboard.md` 4271行）

出典: CHANGELOG.md v0.8.0節 251-282行（`99e6253`）。
**出典**（`title_refresh_every_turns`・`folder_sort`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/learn-cron-dashboard.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-10-20）

### エージェントがセッションに対してできること

- エージェントはトランスクリプトを fork でき、別のセッションを adopt／release して自分の下にネスト／解除できます。conductor は作業 ledger を Crew log から再構築できます
- エージェントは、自分が開くセッションのモデルを指定でき、アイドルなセッションのモデルを次のターンから変更できます。変更はそのセッションのモデルチップに、利用者が選んだものと同じように表示されます。途中で利用者が選んだモデルが優先され、ターンまたはサブエージェント実行中のセッションは停止までモデルを維持します
- エージェントはセッションを pin／unpin できます（filing・tagging と同じ所有ルール）
- **モデル指定と pin は、ダッシュボードのツールセットをマウントするテンプレートのエージェントが必要で、メッセージングチャネルから話しかけているエージェントは拒否されます**
- 自分の Discord／Telegram の DM では conductor を動かせます（ワーカーを dispatch して作業 ledger を使えます。以前はチャネルのセッションでは拒否されていました）

出典: CHANGELOG.md v0.8.0節 310-329行（`99e6253`）。

### 起動・再開・回収

- セッションの起動は、低速なホストで **90 秒**待ちます。失敗し続ける起動は 3 回で背景の再試行を止め、起動済みの MCP サーバを後始末します。仕様書 `acp-client.md` 2354行（`99e6253`）の `agent.session_start_timeout_secs`「90s floor」と整合します
- 再起動やクラッシュでターンが中断されたセッションは **interrupted** と表示され、Resume を提示します。Resume はその中断されたターンを続行します
- バックエンドがセッションを失ったチャットは、再接続して1回だけ再試行します
- アクティブなサブエージェントを持つセッションは、アイドルとして回収されません

出典: CHANGELOG.md v0.8.0節 524-526行・550-551行・651-662行（`99e6253`）。

## v0.7.0での変更

公式 Sessions ページと v0.7.0 の CHANGELOG で確認できる、セッション運用に関わる追加・変更です。

- **新規チャットの既定メモリモード**: 新しいダッシュボードチャットは **Settings → Chat → Default Memory Mode** で選んだモードで始まります。新規チャット作成時の明示的な選択が常に優先されます（CHANGELOG 69-70行）
  - モードは **Persistent（既定）**＝メモリを読み書きする、**Incognito**＝読むが書き戻さない、**Temporary**＝読みも書きもしない、の3つです。Incognito と Temporary はタブに印が付き、どちらもフォークできます（公式 Sessions ページ「Memory modes」）
  - Incognito／Temporary 自体は v0.6.0 の公式ページにも「Ephemeral sessions」として存在していました。v0.7.0 で加わったのは既定モードの設定です
- **All sessions ページ（`/sessions`）**: ブックマーク可能なセッション選択画面で、セッションを自動作成・自動選択しません。検索、**All**／**Unread** フィルタ、ステータスのチップ、**Today**／**Yesterday**／**Earlier** のグループ分けを備えます（CHANGELOG 88-90行）
- **エージェント作業中の送信（Steer／Queue）**: **Settings → Chat** で Steer と Queue のどちらを既定にするかを選べます。分割された送信ボタンが表示され、送信ショートカットが Enter のとき、Cmd／Ctrl＋Enter は1回だけ反対の動作をします（CHANGELOG 65-68行）
  - **Queue のキューは再起動後も残ります**: Kiro Crew がキュー入りしたメッセージを受け付けるとキューをディスクに書き込むため、Gateway の再起動後もキューのカードが戻ります。キューのカードは編集・並べ替え・取り消しができ、取り消すとテキストと添付がコンポーザに戻ります（公式 Sessions ページ「Typing ahead, Steer, and Queue」）
- **Session work ledger**（v0.7.2 までは任意機能の位置づけ）: 長期の作業向けに、エージェントが `session_ledger_record` でゴール・フェーズ・次のステップ・却下した手法・成果物の場所を記録し、圧縮後や後の監視サイクルで `session_ledger_read` により復元できます。ledger は Crew log の投影です。v0.7.2 までは Crew log が任意機能で、`~/.kiro/crew/.env` に `KIROCREW_CREW_LOG=1` を設定して Gateway を再起動してから使いました。**v0.8.0 以降は Crew log が既定で記録される**ため設定は不要です。`KIROCREW_CREW_LOG=0` を指定して Gateway を起動すると Crew log が無効になり、ledger の書き込みは他の保存先に切り替わらず拒否されます（v0.9.0 時点の公式 Sessions ページ「Conductor view and session work ledger」、Page updated 2026-10-20。v0.8.0 の変更は上の「v0.8.0での変更」を参照）。セッションごとの追記専用ログと、チャット右パネルの Crew log ビューは CHANGELOG 314-318行が記載しています
- **セッションのエクスポート／インポート**: セッションメニューの **Export to a file** で永続セッションをファイルに書き出し、サイドバーの **Import a session from a file** で取り込みます。別マシンから送られたセッションは **Imported** の下に送信元ごとにまとめられます。エクスポートに正確なモデルコンテキスト（直接レジュームに必要な層）を含めるのは `dashboard.export_include_layer_b` を有効にしたときだけで、**既定は off** です（CHANGELOG 374-378行／公式 Sessions ページ）
- **バックグラウンドのチャット完了通知（既定 off）**: **Settings → Notifications → Desktop alerts** に「Notify when a background chat finishes」が加わりました。オンにすると OS の通知許可を求め、完了したチャットが別のアプリやウィンドウの背後にあるときだけ通知します（CHANGELOG 104-106行／公式 Sessions ページ）
- **終了したセッションが資源を解放する**: セッションを終えると、そのプロセスツリー全体・サブエージェント・セッション単位の MCP サーバが停止します（CHANGELOG 319-321行）
- **Crew Mode は Feature Preview**（v0.7.0 時点の記述。v0.13.0 で Conductor mode に置き換わりました）: 1つのチャットで独立した複数の話題をサブセッションで並行して進める Crew Mode は、**Settings → Developer → Feature Previews** の **Crew Members** を有効にして使います（v0.7.2 時点の公式 Sessions ページ「Crew Mode」。v0.9.0 時点の同ページは同じカードを **Crewmates** と記載しています。下の「未確認事項」を参照）

> **公式ページの既定値の記述が実装と一致しました**: v0.6.0 時点の公式 Sessions ページは、アイドルタイムアウトを「default 30 minutes」、自動圧縮を「~90% usage」と記載していました。v0.7.2 時点の同ページ（Page updated 2026-09-25）は「60 minutes of inactivity by default」「**70% by default**」と記載し、上記「Warm Pool」節の `config.md` の既定値（3600秒・70.0）と一致します。

出典: CHANGELOG.md v0.7.0節 65-106行・314-321行・374-378行（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）。
**出典**: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-09-25）

## Session summaries（v0.3.0で追加）

サイドパネルのタブが、セッション内の各スレッドが**何をしようとしていたか**と**どこに着地したか**を示します。未解決のまま残っている項目は先頭に引き上げられます。過去のセッションもオンデマンドで要約できます。

**opt-in**（既定では無効）で、**トークンコストが明示されます**。

出典: CHANGELOG.md v0.3.0節 32行（`21584ea`）。

## 未確認事項

- Remote Crew の既定（公式は既定オフ、CHANGELOG 0.14.0 節・`config.md` は既定オン。上の「[v0.14.0 での変更](#v0140-での変更)」に両併記）
- Bot のセッションを自分の Sessions 一覧に出すかの既定（食い違い。[18_bots.md](18_bots.md) に両併記）

> **解消済み（Crew Mode の扱い）**: v0.12.2 までは、公式 Sessions ページの Crew Mode（Feature Previews → Crewmates）、`modules/crew-mode.md` の旧 Crew Mode の廃止、CHANGELOG の Ultra Mode が食い違っていました。v0.14.0 の公式 `chat/sessions/`（Page updated 2026-11-24）には Crew Mode の節がなく、58-69行が Conductor mode（0.12.0 の Ultra Mode から改称・0.13.0 で GA）を記述します。`crew-mode.md` 1-16行は旧 Crew Mode を retired とし、Conductor mode を別の仕組みとして記述しています（「It shares nothing with the retired slot mode」）。出典間の食い違いは解消しました。

> **解消済み（Developer Mode の要否）**: 以前は、v0.6.0 の CHANGELOG 784-786行（`c67c506`）が「Developer Mode を有効にしてから Feature Previews」と記載する一方、仕様書は Developer Mode の背後にないと記述していました。v0.12.0 で Developer Mode 自体が廃止され、Settings → Developer は Feature Previews・Logs・System・Telemetry・Storage・Memory・Config・Debug tools・Archive を常に表示します。Feature Previews のスイッチはゲートウェイに保存され、どのブラウザでもデスクトップアプリでも同じになります（CHANGELOG.md v0.12.0節 232行、`b659923`）。v0.6.0 の CHANGELOG の文面自体は過去版の記述として残っています。

> **解消済み（Feature Previews のカード名・Turn Time Limit の対応・Remote crew sessions のスイッチ名）**: 以前の未確認事項のうち、次の3点は v0.12.2 の一次情報で解消しました。詳細は「[v0.12.0 以降の変更](#v0120-以降の変更)」を参照してください。
> - Bot（旧 Mate）にはプレビューのスイッチがなくなりました。v0.12.2 では Crew Mode の相当物が **Ultra Mode** カードでしたが、v0.13.0 でこのカードもなくなり、現在はスイッチなしの Conductor mode です（CHANGELOG.md v0.12.0節 198行・314行）
> - **Turn Time Limit (seconds)** と `agent.chat_turn_timeout_secs` は同じ値です（公式 `chat/message-controls/`）
> - 公式 `features/multi-instance/` が、**Remote crew sessions** のスイッチは **Chat on a crew** に統合されたと記述しています

> **解消済み**: `session_key` の形式は当初Zenn記事のみを出典としていました（要検証扱い）が、`modules/session.md` で `_STATELESS_PREFIXES` の実装として確認済みです。

> **解消済み**: `session.pool_size` の既定値の食い違い（`overview.md` は0、`config.md` は2）は **v0.6.0 実測で解消**しました（両出典が `0`）。v0.9.0 の `config.md` 2695行・`overview.md` 285行（`99e6253`）でも既定は `0` で、v0.11.1 でも `config.md` 3017行・`overview.md` 285行（`fe6f5be`）で `0` です。v0.12.2 でも `config.md` 3389行・`overview.md` 285行（`b659923`）で `0` です。上記「Warm Pool」節を参照してください。

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/chat/sessions/>
- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/session.md>
- チャット: [03_chat.md](03_chat.md)
- 自律実行（Cron/Subagent）: [06_autonomy.md](06_autonomy.md)
