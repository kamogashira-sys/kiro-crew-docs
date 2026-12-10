# 公式サイトの構造

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://kiro.dev/sitemap.xml>（実測）／<https://kiro.dev/docs/crew/>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.14.0 対応時点の確認）: <https://kiro.dev/sitemap.xml>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0。固定時点の `PIN.json` の `reference_date`）
**出典**（v0.14.3 対応時点の確認）: <https://kiro.dev/sitemap.xml>・<https://kiro.dev/changelog/crew/>・<https://kiro.dev/llms.txt>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3。固定時点の `PIN.json` の `reference_date`。`changelog/crew/` と `llms.txt` は 2026-12-10 の取得）

---

## 📑 このページの内容

- [55ページの構造](#55ページの構造)
- [`changelog/crew/` の実在](#changelogcrew-の実在)
- [`llms.txt` の Crew 節](#llmstxt-の-crew-節)
- [`.md` companionの実在](#md-companionの実在)
- [未確認事項](#未確認事項)

---

## 55ページの構造

`kiro.dev/docs/crew/` 配下は**55ページ**（sitemap.xml実測。v0.14.3 の固定時点）。内訳は**トップ1＋カテゴリ索引6＋カテゴリ配下40＋単独8＝55**です。

```
/docs/crew/                                     ← トップ1
├── apps/            (+ aws-control, build-first-app, manifest, publishing, sdk)
├── bots/             (+ how-bots-work, manage-bots, quickstart)
├── capabilities/     (+ agent-templates, agents, hooks, mcp-tools, prompts, skills, steering)
├── chat/             (+ artifacts, message-controls, prompt-optimizer, sessions, voice)
├── features/         (+ agent-backends, artifact-deploy, browser, computer-use, cron,
│                        knowledge, memory, multi-instance, snapshot, subagents,
│                        task-runner, workflows)
├── interfaces/        (+ cli-reference, discord, slack, teams, telegram, webex, wechat, wecom)
├── configuration/                              ┐
├── installation/                               │
├── lts/                                        ├ 単独8ページ
├── running-24-7/                               │
├── security/                                   │
├── shared-crews/                               │
├── system/                                     │
└── troubleshooting/                            ┘
```

> **v0.6.0での増加（43→49・新規6件／消滅0件）**
>
> | 新規ページ | 本サイトの担当 |
> |---|---|
> | `features/agent-backends/` | [01_features/15_agent-backends.md](../01_features/15_agent-backends.md) |
> | `features/computer-use/` | [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md) |
> | `features/browser/` | 同上 |
> | `features/workflows/` | [01_features/17_workflows.md](../01_features/17_workflows.md) |
> | `apps/aws-control/` | [01_features/16_aws-control.md](../01_features/16_aws-control.md) |
> | `system/` | [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)（System & storage 節） |
>
> `features/computer-use/`・`features/browser/` は **v0.4.1 まで公式ページが存在せず**、モジュール仕様書のみが出典でした。単独ページは5→6（`system/` の追加）です。1対1の割当は [`scripts/kiro-crew-docs/ledgers/official-pages.md`](../../scripts/kiro-crew-docs/ledgers/official-pages.md) で管理しています。

> **v0.14.3 対応時点の確認**: sitemap（固定時点）の `docs/crew/` 配下は**55件**です（v0.14.0 対応時点の54件に**新規1件・消滅0件**）。新規は単独ページ `shared-crews/`（H1「Shared Kiro Crew」、Page updated 2026-12-02）で、本サイトの担当は [01_features/19_shared-crew.md](../01_features/19_shared-crew.md) です。既存54ページのうち、Page updated と `.md` sha256 が v0.14.0 対応時点の台帳から変わったページは**6件**です（Page updated だけ、または sha256 だけが変わったページは0件）。
>
> | 公式 URL（`kiro.dev/docs/crew/` 配下） | Page updated（v0.14.0 対応時点） | Page updated（v0.14.3 対応時点） |
> |---|---|---|
> | `installation/` | 2026-11-25 | 2026-12-07 |
> | `lts/` | 2026-11-21 | 2026-11-30 |
> | `capabilities/mcp-tools/` | 2026-11-18 | 2026-12-07 |
> | `features/memory/` | 2026-11-18 | 2026-12-07 |
> | `configuration/` | 2026-11-19 | 2026-12-07 |
> | `troubleshooting/` | 2026-11-18 | 2026-12-07 |
>
> Page updated が 2026-11-18 のページは20件から17件になりました。公式 CLI リファレンス（`interfaces/cli-reference/`、Page updated 2026-11-18 のまま）は、`usage`・`resume`・`gateway --headless` をまだ載せていません。
>
> **出典**: <https://kiro.dev/sitemap.xml>（参照: 2026-12-10）。台帳 [`official-pages.md`](../../scripts/kiro-crew-docs/ledgers/official-pages.md) と `PIN.json` の突合

> **v0.14.0 対応時点の確認**: sitemap（固定時点）の `docs/crew/` 配下は**54件**で、v0.12.2 対応時点と URL 集合が一致します（**新規0件・消滅0件**）。Page updated と `.md` sha256 が v0.12.2 対応時点の台帳から変わったページは**28件**です（台帳 [`official-pages.md`](../../scripts/kiro-crew-docs/ledgers/official-pages.md) と `PIN.json` の突合。Page updated だけ、または sha256 だけが変わったページは0件）。主な変化は `installation/`（2026-10-20 → 2026-11-25）、`lts/`（2026-11-11 → 2026-11-21）、`chat/sessions/`（2026-11-11 → 2026-11-24）、`configuration/`・`security/`（いずれも 2026-11-19）です。20ページが 2026-11-18 の Page updated を持ちます。公式 CLI リファレンス（`interfaces/cli-reference/`、Page updated 2026-11-18）は、v0.14.0 の `usage`・`resume`・`gateway --headless` などをまだ載せていません。
>
> **出典**: <https://kiro.dev/sitemap.xml>（参照: 2026-12-01）

> **v0.12.2 対応時点の確認**: sitemap 上の `docs/crew/` 配下は**54件**です（v0.11.1 対応時点の49件から、**新規5件・消滅0件**）。構成はトップ1＋カテゴリ索引6＋カテゴリ配下40＋単独7です。
>
> | 新規ページ | Page updated | 備考 |
> |---|---|---|
> | `bots/` | 2026-11-11 | カテゴリ索引の追加（配下は下の3ページ） |
> | `bots/quickstart/` | 2026-11-11 | |
> | `bots/how-bots-work/` | 2026-11-11 | |
> | `bots/manage-bots/` | 2026-11-06 | |
> | `lts/` | 2026-11-11 | 単独ページの追加（Kiro Crew LTS。Enterprise Management で管理する組織向けの版。概要は [02_release-policy.md](../02_update/02_release-policy.md)） |
>
> 既存49ページのうち、Page updated 表記と `.md` companion の内容（sha256）が v0.11.1 対応時点の台帳から変わったページは**21件**です（Page updated と sha256 は同時に変わっており、sha256 だけが変わったページは0件）。残る28ページは両方とも前回の台帳と一致します。
>
> | 公式 URL（`kiro.dev/docs/crew/` 配下） | 前回の Page updated | v0.12.2 対応時点 |
> |---|---|---|
> | `running-24-7/` | 2026-08-04 | 2026-10-28 |
> | `chat/` | 2026-10-20 | 2026-11-06 |
> | `chat/sessions/` | 2026-10-20 | 2026-11-11 |
> | `chat/message-controls/` | 2026-10-20 | 2026-11-12 |
> | `capabilities/agents/` | 2026-10-20 | 2026-11-11 |
> | `capabilities/mcp-tools/` | 2026-08-31 | 2026-11-11 |
> | `capabilities/hooks/` | 2026-10-12 | 2026-11-11 |
> | `features/` | 2026-09-25 | 2026-11-11 |
> | `features/cron/` | 2026-10-20 | 2026-11-11 |
> | `features/multi-instance/` | 2026-10-20 | 2026-11-11 |
> | `features/knowledge/` | 2026-09-25 | 2026-11-09 |
> | `features/agent-backends/` | 2026-10-12 | 2026-11-11 |
> | `features/browser/` | 2026-09-25 | 2026-11-07 |
> | `interfaces/slack/` | 2026-10-20 | 2026-10-22 |
> | `interfaces/teams/` | 2026-10-20 | 2026-10-22 |
> | `interfaces/webex/` | 2026-09-25 | 2026-10-22 |
> | `interfaces/wechat/` | 2026-09-25 | 2026-10-22 |
> | `interfaces/cli-reference/` | 2026-10-20 | 2026-11-06 |
> | `configuration/` | 2026-10-20 | 2026-11-11 |
> | `system/` | 2026-10-20 | 2026-11-12 |
> | `troubleshooting/` | 2026-09-12 | 2026-10-28 |
>
> 54ページ全体の Page updated 表記の分布は、2026-11-11 が13件、2026-10-12 が6件、2026-09-25 が6件、2026-10-20 が5件、2026-09-12 が5件、2026-10-22 が4件、2026-11-06 が3件、2026-10-28・2026-11-12・2026-08-04・2026-09-30 が各2件、2026-11-09・2026-09-11・2026-11-07・2026-08-31 が各1件です。
>
> **出典**: <https://kiro.dev/sitemap.xml>（参照: 2026-11-17）

> **v0.11.1 対応時点の確認**: sitemap 上の `docs/crew/` 配下は**49件で、URL 集合は v0.9.0 対応時点と完全に一致**します（新規0件・消滅0件）。構成（トップ1＋カテゴリ索引5＋カテゴリ配下37＋単独6）も変わっていません。49ページすべてで Page updated 表記と `.md` companion の内容（sha256）が v0.9.0 対応時点の台帳と一致し、**変更されたページは0件**です。Page updated 表記の分布は 2026-10-20 が16件、2026-10-12 が8件、2026-09-25 が11件、2026-09-12 が6件、2026-08-04 が3件、2026-08-31 が2件、2026-09-30 が2件、2026-09-11 が1件です。
>
> **出典**: <https://kiro.dev/sitemap.xml>（参照: 2026-11-01）
>
> **ページ冒頭の参照スタンプの訂正**: このページと [03_information-sources.md](03_information-sources.md) の冒頭の参照スタンプは、本文が v0.9.0 対応の確認を含むようになった後も「2026-08-22 / commit `21584ea` / 版 v0.3.0」のまま残っていました（前の版から残っていた不整合です）。v0.11.1 対応時点で更新し、v0.12.2 対応時点でも再確認に合わせて更新しました。

> **v0.9.0 対応時点の確認**: sitemap 上の `docs/crew/` 配下は**49件で、URL 集合は v0.7.2 対応時点と完全に一致**します（新規0件・消滅0件）。構成（トップ1＋カテゴリ索引5＋カテゴリ配下37＋単独6）も変わっていません。v0.7.2 対応時点の記録と比べて、49ページ中**24ページ**で Page updated 表記と `.md` companion の内容が変わっています（Page updated が 2026-10-20 のページが16件、2026-10-12 のページが8件）。残る25ページは v0.7.2 対応時点の記録と一致します。
>
> **出典**: <https://kiro.dev/sitemap.xml>（参照: 2026-10-25）

> **v0.7.2 対応時点の確認**: sitemap 上の `docs/crew/` 配下は**49件で、URL 集合は v0.6.0 対応時点と完全に一致**します（新規0件・消滅0件）。内容は49ページ中32ページが更新されています（Page updated 表記が 2026-09-25 のページが29件、2026-09-30 のページが3件: `features/subagents/`・`interfaces/`・`security/`）。
>
> **出典**: <https://kiro.dev/sitemap.xml>（参照: 2026-10-04）

## `changelog/crew/` の実在

kiro.dev には Crew 用の changelog パスがあります（2026-11-17 に `curl -A "Mozilla/5.0"` で確認。末尾スラッシュ付き）。本ページは以前、このパスは存在せず、changelog のカテゴリは cli/ide/models/web/general のみと記載していました。実測と食い違っていたため訂正します。

| URL | HTTP ステータス |
|---|---|
| `https://kiro.dev/changelog/crew/` | 200 |
| `https://kiro.dev/changelog/crew/0-14/` | 200（v0.14.3 対応時点の確認。2026-12-10。0.14.0 のエントリと、0.14.1〜0.14.3 の Latest Patches） |
| `https://kiro.dev/changelog/crew/0-14-1/`・`0-14-2/` | 200（v0.14.3 対応時点の確認。パッチ版ごとのページ。タイトルは「Fewer Chat Start Timeouts and Browser Sign-In Redirects」「Browser Sign-In Fallback and Agent File Repair」） |
| `https://kiro.dev/changelog/crew/0-14-3/`・`0-15/` | 404（v0.14.3 対応時点の確認。2026-12-10） |
| `https://kiro.dev/changelog/crew/0-13/` | 200（v0.14.0 対応時点の確認。本文に `0.13.0` と `0.13.1` の文字列あり） |
| `https://kiro.dev/changelog/crew/0-12/` | 200 |
| `https://kiro.dev/changelog/crew/0-11/` | 200 |

- sitemap に、`changelog/crew/` 配下の英語の URL が、v0.12.2 対応時点では14件（`/changelog/crew/`・`/changelog/crew/page/2/`・版系列別の `0-1/`〜`0-12/` の12ページ）、v0.14.0 対応時点（2026-12-01）では15件（`0-1/`〜`0-13/`）あります。`0-14/` は v0.14.0 対応時点の取得では HTTP 404（未公開）でした。その後の再取得では 200 で、本文に `0.14.0` の文字列があります。v0.14.3 対応時点（2026-12-10）では18件（`/changelog/crew/`・`page/2/`・`0-1/`〜`0-14/`・`0-14-1/`・`0-14-2/`）で、パッチ版ごとのページ（`0-14-1/`・`0-14-2/`）が現れました。0.14.3 には個別のページが無く、`0-14/` と `changelog/crew/` の「Latest Patches」に載ります
- `changelog/crew/` ページの絞り込み項目は、All・IDE・CLI・Web・Crew・Mobile・Models・GovCloud・General の順に表示されます（v0.12.2 対応時点）。2026-12-10 の取得では All・IDE・Extensions・CLI・Web・Crew・Mobile・Models・GovCloud・General の順です
- 版系列ページには版ごとのエントリと日付が載ります（ページ上の日付は英語形式の表記で、以下は ISO 形式に直して書きます）。`changelog/crew/` では 0.12.0 のエントリ（見出し「Bots for Everyone and a Browser You Can Take Over」）が 2026-11-05、0.12.1 が 2026-11-10（Latest Patches）、`changelog/crew/0-11/` では 0.11.0 が 2026-10-30、0.11.2 が 2026-11-04、0.11.1 が 2026-10-31 です
- 2026-11-17 取得時点では、`changelog/crew/0-12/` の本文に `0.12.2` の文字列はありませんでした（`0.12.0` と `0.12.1` のみ）。v0.14.0 対応時の再確認では、同ページの本文に `0.12.2` の文字列があります

本サイトは、`changelog/crew/` を参考として扱います（依頼者の決定、2026-12-10。手順書 §3.2）。版と日付の正本、変更内容の根拠は、GitHub の `CHANGELOG.md` と Releases です。kiro.dev 側の日付との対応は次のとおりで、**3系統の日付を併記するだけで、裁定しません**。

| 版 | kiro.dev `changelog/crew/` | `CHANGELOG.md` の版節 | GitHub Release 公開日 |
|---|---|---|---|
| 0.14.3 | 2026-12-07（`0-14/` と `changelog/crew/` の Latest Patches） | 2026-12-06 | 2026-12-07 |
| 0.14.2 | 2026-12-04 | 2026-12-04 | 2026-12-05 |
| 0.14.1 | 2026-12-02 | 2026-12-02 | 2026-12-02 |
| 0.14.0 | 2026-11-30（v0.14.0 対応時点の取得では未公開。2026-12-10 の `0-14/` の表示） | 2026-11-24 | 2026-11-30 |
| 0.13.1 | 2026-11-21（`0-13/` の表示） | 2026-11-21 | 2026-11-22 |
| 0.13.0 | 2026-11-19（2026-12-10 の `0-13/` の表示。v0.14.0 対応時点は日付を確かめていませんでした） | 2026-11-16 | 2026-11-19 |
| 0.12.0 | 2026-11-05 | 2026-11-05 | 2026-11-05 |
| 0.11.2 | 2026-11-04 | 2026-11-03（v0.11.2 タグのみ。v0.12.x タグには版節なし） | 2026-11-04 |
| 0.11.1 | 2026-10-31 | 2026-10-31 | 2026-10-31 |
| 0.11.0 | 2026-10-30 | 2026-10-24 | 2026-10-30 |

> **出典**: <https://kiro.dev/changelog/crew/>（参照: 2026-11-17。0.13.0・0.14.x の行は 2026-12-10）、<https://kiro.dev/sitemap.xml>（参照: 2026-11-17）
> `CHANGELOG.md` の日付は v0.12.2 タグ（v0.11.2 のみ v0.11.2 タグ、0.13.0〜0.14.3 の行は v0.14.3 タグ）の見出し、Release 公開日は GitHub Releases の `published_at` の日付部分（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。0.13.0〜0.14.3 の行は 2026-12-10 / commit `1001019` / 版 v0.14.3）

## `llms.txt` の Crew 節

<https://kiro.dev/llms.txt>（2026-11-17 取得）の166行（v0.14.0 対応時点の 2026-12-01 取得では181行）に `## Crew` 節があり、`kiro.dev/docs/crew` 配下の54URLが載っています。v0.14.0 対応時点では、この54URLの集合は sitemap の英語 `docs/crew/` 54URLと一致していました。v0.14.3 対応時点（2026-12-10 取得、406行）では、`## Crew` 節（181-239行）の URL は `shared-crews` を含む54件で、`docs/crew/troubleshooting` は `## Optional` 節（382行）にあります。ファイル全体の `kiro.dev/docs/crew` の URL は55件で、sitemap の55件と一致します。`changelog/crew` の URL は `llms.txt` に載っていません。本ページは以前「`llms.txt` に crew の言及が0件」と記載していました（詳細は [03_information-sources.md](03_information-sources.md)）。本サイトは `llms.txt` を出典にしません（依頼者の決定、2026-12-10。手順書 §3.2）。公式ページの URL と件数の正本は sitemap です。上の観測は記録として残します。

> **出典**: <https://kiro.dev/llms.txt>（参照: 2026-11-17）

## `.md` companionの実在

**55ページ全件に `.md` companion が存在します**（末尾スラッシュを除去して `.md` を付与するURL形式。`content-type: text/markdown` は v0.12.2 対応時点までに確認。v0.14.3 対応時点では55ファイルすべてを取得できました。v0.12.2 対応時点でも54ファイルすべてを取得できました。v0.11.1 対応時点は49ファイル）。値の取得はHTMLを正としますが、テキスト抽出にはcompanionも利用可能です。

## 未確認事項

- kiro.dev `changelog/crew/` の日付と、GitHub の `CHANGELOG.md`・Release の日付が版によって異なる理由（0.11.0 は kiro.dev が Oct 30、`CHANGELOG.md` が 2026-10-24、Release が 2026-10-30。理由は一次情報に説明が見つかっていません）
- `changelog/crew/0-12/` に 0.12.2 が載っていない理由（2026-11-17 取得時点）

上記以外の記述は、sitemap.xml実測と55ページの`.md` companion取得結果で確認済みです。

## 関連リンク

- sitemap: <https://kiro.dev/sitemap.xml>
- 公式ドキュメント: <https://kiro.dev/docs/crew/>
- 情報源の使い分け: [03_information-sources.md](03_information-sources.md)
