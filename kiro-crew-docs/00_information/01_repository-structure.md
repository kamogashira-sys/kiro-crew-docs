# KiroCrewリポジトリの地図

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://github.com/kirodotdev/KiroCrew>（タグ固定スナップショットの実測）
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

---

## 📑 このページの内容

- [v0.14.3 での変更](#v0143-での変更)
- [v0.14.0 での変更](#v0140-での変更)
- [v0.12.2 での変更](#v0122-での変更)
- [v0.11.1 での変更](#v0111-での変更)
- [docs/配下の内訳](#docs配下の内訳)
- [ガバナンス文書](#ガバナンス文書)
- [注意すべき点](#注意すべき点)
- [未確認事項](#未確認事項)

---

## v0.14.3 での変更

`docs/` 配下の合計は、v0.14.0 タグの901ファイルから **909ファイル**（+8。追加8・削除0）に増えました（`find <タグの docs> -type f`。v0.14.1 タグは903、v0.14.2 タグは907）。増えた8件はすべて `docs/decisions/` の新しい決定記録で、ほかのカテゴリの件数は v0.14.0 タグと同じです。

| カテゴリ | v0.14.0 | v0.14.3 | 差 | 補足 |
|---|---|---|---|---|
| `docs/` 合計（S2） | 901 | **909** | +8 | 追加8・削除0 |
| `docs/decisions/` | 309 | **317** | +8 | `README.md` 1件＋決定記録316件。v0.14.1 タグは311、v0.14.2 タグは315。新しい8件の日付は 2026-12-01（2件）・2026-12-02（2件）・2026-12-03（2件）・2026-12-04・2026-12-05。既存の決定記録の内容は変わっておらず、内容が変わったのは `docs/decisions/README.md`（索引）だけです |
| `docs/system-specs/` | 108 | 108 | 0 | ファイルの集合も v0.14.0 タグと同じです（[`modules.md`](../../scripts/kiro-crew-docs/ledgers/modules.md)） |
| `docs/request-for-change/` | 317 | 317 | 0 | 内容が変わったのは2件（RFC は出典にしません） |

> 検算（v0.14.3 タグ）: 108＋317＋56＋26＋42＋19＋7＋7＋6＋2＋1＋317＋1＝**909**。
>
> 決定記録の扱い: v0.14.3 対応では、依頼者が承認した Shared Crew の新ページの構成案に従い、[01_features/19_shared-crew.md](../01_features/19_shared-crew.md) が決定記録2件（`2026-11-22-a-crew-several-people-use-is-a-shared-crew.md`・`2026-11-01-shared-crews-give-each-person-one-role.md`）を、呼称と、現行の挙動としては扱わない将来のロールの記述として引いています。その後、依頼者の決定（2026-12-10）で、`docs/decisions/` は条件付きで出典にすることになりました（用途は呼称・理由・意図に限り、挙動の根拠にしない。引用前に `Supersedes:` で置き換えられていないかを確かめる。手順書 §3.5・[03_information-sources.md](03_information-sources.md)）。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/tree/v0.14.3/docs>
> （参照: 2026-12-10 / commit `1001019` / 版 v0.14.3。v0.14.1 タグの件数は commit `1a3278d`、v0.14.2 タグの件数は commit `1fc2f30`）

## v0.14.0 での変更

`docs/` 配下の合計は、v0.12.2 タグの508ファイルから **901ファイル**（+393。追加398・削除5）に増えました（`find <タグの docs> -type f`。v0.13.0 タグは632、v0.13.1 タグは633）。

| カテゴリ | v0.12.2 | v0.14.0 | 差 | 補足 |
|---|---|---|---|---|
| `docs/` 合計（S2） | 508 | **901** | +393 | 追加398・削除5 |
| `docs/system-specs/` | 108 | 108 | 0 | 追加3・削除3。下の「`system-specs/` の入れ替え」 |
| `docs/request-for-change/` | 197 | **317** | +120 | 追加121・削除1（`rfc-crew-enterprise-edition.md`）。Markdown 262（`rfc-*.md` 254）、Markdown 以外 55（PNG 50・HTML 1・YAML 4） |
| `docs/reference/` | 33 | **56** | +23 | 新規ディレクトリ `crew-api/`（23ファイル）。`kiro-cli/` 22・`crew-log/` 8・`debug/` 1 は変化なし |
| `docs/architecture/` | 24 | **26** | +2 | 追加: `harness-gap-analysis.md`・`harness-requirements.md`。`design-notes/` は14件のまま |
| `docs/guides/` | 40 | **42** | +2 | 追加3（`local-and-hosted-models.md`・`telemetry-otlp-traces.md`・`oauth-app-registration/google.md`）・削除1（`lm-studio-and-openrouter.md`）。`oauth-app-registration/` は14件 |
| `docs/app-kit/` | 15 | **19** | +4 | 追加: `issues-guide.md`・`examples/browser-reader/` の3ファイル |
| `docs/decisions/` | 67 | **309** | +242 | `README.md` 1件＋決定記録308件。v0.13.0 タグは113件、v0.13.1 タグは114件。v0.12.2 の66件の決定記録はすべて v0.14.0 にあり、内容が変わったのは `README.md` だけです |
| `ci/` 7・`build/` 6・`task-specs/` 7・`blog/` 2・`feature-map/` 1・`docs/` 直下 1 | 同じ | 同じ | 0 | 内容が変わったファイルはあります |

検算（v0.14.0）: 108＋317＋56＋26＋42＋19＋7＋7＋6＋2＋1＋309＋1＝901。

### `system-specs/` の入れ替え

新規3件は `common/testing-sweep-findings.md`・`modules/agent-plugins.md`・`modules/route-access.md`、消滅3件は `modules/connector-conformance.md`・`modules/meetings.md`・`modules/pptx-maker.md` です。合計が同じ108のため、件数だけでは入れ替えを検出できません。扱いは [`ledgers/modules.md`](../../scripts/kiro-crew-docs/ledgers/modules.md) を参照してください。`docs/system-specs/modules/autopilot.md` は v0.14.0 にもありません。

### `docs/reference/crew-api/`

新規の `crew-api/`（23ファイル）は、`docs/reference/README.md` 19行が「Named exception — local pages, no upstream」と記述する Kiro Crew 自身の文書です。Kiro CLI のミラーではありません。各エンドポイントに Available now・Planned の表記があります。本サイトは Available now の項目だけを [01_features/11_interfaces.md](../01_features/11_interfaces.md) に書いています。

**出典**: <https://github.com/kirodotdev/KiroCrew>（タグ固定スナップショットの実測）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/reference/README.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.2 での変更

`docs/` 配下の合計は、v0.11.1 タグの429ファイルから **508ファイル**（+79）に増えました。v0.11.1 タグからの削除は0件です（v0.11.1 タグのファイルはすべて v0.12.2 タグにも存在します）。

| カテゴリ | v0.11.1 タグ | v0.12.2 タグ | 差 | 補足 |
|---|---|---|---|---|
| `docs/request-for-change/` | 161 | **197** | +36 | Markdown 142→**178**、画像（PNG）18、HTML 1（ともに変化なし） |
| `docs/decisions/` | 30 | **67** | +37 | `README.md` 1件＋決定記録 **66**件。追加37件の日付は 2026-10-23〜2026-11-10 |
| `docs/guides/` | 37 | **40** | +3 | 追加は `oauth-app-registration/google-docs.md`・`google-sheets.md`・`google-slides.md` |
| `docs/architecture/` | 23 | **24** | +1 | 追加は `agent-mcp-and-skill-reach.md`。`design-notes/` は14件のまま |
| `docs/ci/` | 6 | **7** | +1 | 追加は `kiro-light-card-gate.md` |
| `docs/system-specs/` | 107 | **108** | +1 | 追加は `modules/shared-crew.md`。同名ファイルのうち内容が変わったものが83件あります |
| 上記以外のカテゴリ | — | — | 0 | `reference/` 33・`app-kit/` 15・`task-specs/` 7・`build/` 6・`blog/` 2・`feature-map/` 1・`docs/` 直下 1 は件数が同じです |

> **出典**: <https://github.com/kirodotdev/KiroCrew/tree/v0.12.2/docs>
> （参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
>
> 上表の `docs/request-for-change/`・`docs/decisions/` の増加は件数の記録です。RFC は設計提案と決定の記録であり、本サイトは出典にしません（[03_information-sources.md](03_information-sources.md)）。当時は `docs/decisions/` を出典にするかどうかが未決定だったため、この版更新ではいずれの決定記録も出典にしていません（2026-12-10 に条件付きで出典にすると決定。[03_information-sources.md](03_information-sources.md)）。
>
> `docs/system-specs/modules/shared-crew.md`（冒頭の見出しは「Shared Crew」）は v0.11.1 タグに存在しない新規ファイルです。`docs/architecture/agent-mcp-and-skill-reach.md` は、Crew が書く4つのエージェントがそれぞれどの MCP サーバーとスキルを持つかを扱う文書です（冒頭の記述）。

## v0.11.1 での変更

`docs/` 配下の合計は、v0.9.0 タグの349ファイルから **429ファイル**（+80）に増えました。v0.9.0 タグからの削除は0件です（v0.9.0 タグのファイルはすべて v0.11.1 タグにも存在します）。

| カテゴリ | v0.9.0 タグ | v0.11.1 タグ | 差 | 補足 |
|---|---|---|---|---|
| `docs/request-for-change/` | 108 | **161** | +53 | Markdown 94→**142**、画像（PNG）13→**18**、HTML 1（変化なし） |
| `docs/decisions/` | 7 | **30** | +23 | `README.md` 1件＋決定記録 **29**件（v0.9.0 タグは6件）。追加23件の日付は 2026-09-05〜2026-10-28 |
| `docs/guides/` | 34 | **37** | +3 | 追加は `lm-studio-and-openrouter.md`・`remote-crew-on-microvm.md`・`transcript-reverse-migration.md` |
| `docs/architecture/` | 22 | **23** | +1 | `design-notes/` が13→**14**件（追加は `wakatime-oauth-read-auth.md`） |
| `docs/system-specs/` | 107 | 107 | 0 | ファイル集合は同一（追加0・削除0）。内容が変わったファイルが93件あります |
| 上記以外のカテゴリ | — | — | 0 | `reference/` 33・`app-kit/` 15・`task-specs/` 7・`ci/` 6・`build/` 6・`blog/` 2・`feature-map/` 1・`docs/` 直下 1 は件数が同じです |

> **出典**: <https://github.com/kirodotdev/KiroCrew/tree/v0.11.1/docs>
> （参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
>
> 途中の版の `docs/` 配下の件数は、v0.10.0 タグが388ファイル、v0.11.0 タグが429ファイルです。v0.11.1 タグの件数は v0.11.0 タグと同じです。
>
> 上表の `docs/request-for-change/`・`docs/decisions/` の増加は件数の記録です。RFC は設計提案と決定の記録であり、本サイトは出典にしません（[03_information-sources.md](03_information-sources.md)）。当時は `docs/decisions/` を出典にするかどうかが未決定だったため、この版更新ではいずれの決定記録も出典にしていません（2026-12-10 に条件付きで出典にすると決定。[03_information-sources.md](03_information-sources.md)）。

## docs/配下の内訳

`docs/` 配下は**909ファイル**（v0.14.3タグ固定スナップショット実測。v0.14.0タグは901、v0.12.2タグは508、v0.11.1タグは429、v0.9.0タグは349、v0.8.0タグは298、v0.7.2タグは281、v0.6.0タグは230）。

| カテゴリ | ファイル数 | 本サイトでの扱い |
|---------|-----------|----------------|
| `docs/system-specs/` | 108 | **機能解説の最重要出典**。108ファイル全件の扱い判定は [`scripts/kiro-crew-docs/ledgers/modules.md`](../../scripts/kiro-crew-docs/ledgers/modules.md)。**`.md` のみなら105件**（差の3件は `modules/examples/workflows/*.py`）。v0.6.0 から `modules/` に16件追加（taskq・adaptive-concurrency・decisions・crew-log 系など）。v0.7.2 からは新規4件（`common/take-away-changes.md`・`modules/dashboard-instances.md`・`modules/dashboard-templates.md`・`modules/runtime-ownership.md`）・消滅1件（`modules/autopilot.md`。v0.8.0 タグには存在し、v0.9.0 タグには存在しない） |
| `docs/request-for-change/` | 317 | RFC。**設計提案と決定の記録で、現行コードの記述ではないため出典にしない**（v0.14.0 の Markdown は262件・画像（PNG）50件・HTML 1件。v0.12.2 は178件・18件・1件。[03_information-sources.md](03_information-sources.md)参照） |
| `docs/reference/` | 56 | `kiro-cli/` 22件は**Kiro CLIのリファレンス**（Crew本体ではない。[03_information-sources.md](03_information-sources.md)参照）。ほかに `crew-log/` 8件（v0.7.x で追加。`fold-paths.md` は v0.9.0 で追加）・`debug/` 1件（`README.md`。v0.8.0 で追加）・`ledger-conductor-sequence.md`・`README.md` |
| `docs/architecture/` | 26 | `overview.md`・`mcp.md`・`security-deep-dive.md`・`resource-protection.md`・`context-management.md`（v0.7.x で追加）等。`design-notes/` は14件（v0.12.2 時点。v0.11.1 タグも同数。`kas-nondestructive-session-teardown.md` は v0.8.0 タグで追加済み） |
| `docs/guides/` | 42 | `install.md`・`docker.md`・`windows-install.md`・`telemetry-otlp-export.md`・`oauth-app-registration/`（14件。v0.7.x で追加され、v0.12.2 で Google Docs・Sheets・Slides の3件が、v0.14.0 で `google.md` が加わりました）等。v0.7.2 からは新規4件（`acp-compaction-capture.md`・`custom-llm-backend.md`・`endpoint-security-blocking-spawned-tools.md`・`remote-crew-on-fargate.md`）。v0.9.0 からは新規3件（`lm-studio-and-openrouter.md`・`remote-crew-on-microvm.md`・`transcript-reverse-migration.md`。`lm-studio-and-openrouter.md` は v0.14.0 で削除され、v0.14.0 に存在するのは後ろの2件）。v0.14.0 の追加は `local-and-hosted-models.md`・`telemetry-otlp-traces.md`・`oauth-app-registration/google.md` |
| `docs/app-kit/` | 19 | App SDK |
| `docs/task-specs/` | 7 | 開発作業の資料。**出典にしない** |
| `docs/ci/` | 7 | 開発者向けCI。**解説対象外** |
| `docs/build/` | 6 | ビルド・リリース手順。**原則解説対象外だが、`release.md`・`changelog.md` はリリース運用の一次情報として参照する** |
| `docs/blog/` | 2 | 補助 |
| `docs/feature-map/` | 1 | 機能とUI面の対応表 |
| `docs/decisions/` | 317 | **v0.7.2 タグには無く、v0.8.0 タグ以降にあるディレクトリ**（v0.8.0 タグで3件、v0.9.0 タグで7件、v0.10.0 タグで20件、v0.11.0 タグ・v0.11.1 タグで30件、v0.12.2 タグで67件、v0.14.0 タグで309件、v0.14.1 タグで311件、v0.14.2 タグで315件、v0.14.3 タグで317件）。チームの人が下したプロダクト・設計上の決定の記録で、`README.md` 1件＋決定記録316件（v0.14.0 タグは決定記録308件、v0.12.2 タグは66件）。1決定1ファイル（`YYYY-MM-DD-<slug>.md`）で、記録済みのエントリは編集・改名・削除されない（`docs/decisions/README.md` 22・25行）。v0.9.0 タグの7件は v0.12.2 タグでも内容が変わっていません。一方、v0.11.1 タグにあった決定記録29件のうち1件（`README.md` の索引も更新されている）（`2026-10-27-a-crewmate-the-person-created-is-listed-with-an-empty-chat.md`）は v0.12.2 タグで内容が変わっています（下の「未確認事項」）。**`docs/decisions/` は条件付きで出典にします**（依頼者の決定、2026-12-10。用途は呼称・理由・意図に限り、挙動の根拠にしない。[03_information-sources.md](03_information-sources.md)）。引いている決定記録は [01_features/19_shared-crew.md](../01_features/19_shared-crew.md) の2件です（上の「[v0.14.3 での変更](#v0143-での変更)」の「決定記録の扱い」） |
| `docs/`直下 | 1 | `README.md`（索引） |

> 検算（v0.12.2 タグ）: 108＋197＋33＋24＋40＋15＋7＋7＋6＋2＋1＋67＋1＝**508**。v0.11.1 タグとの差は新規79件・削除0件（429＋79＝508）で、内訳は RFC 36・`docs/decisions/` 37・`docs/guides/` 3・`docs/architecture/` 1・`docs/ci/` 1・`docs/system-specs/` 1 です。
>
> 参考（v0.11.1 タグの検算）: 107＋161＋33＋23＋37＋15＋7＋6＋6＋2＋1＋30＋1＝**429**。v0.9.0 タグとの差は新規80件・削除0件（349＋80＝429）。新規80件の内訳は RFC 53（`rfc-*.md` 47・`plans/` 配下の Markdown 1・PNG 5）・`docs/decisions/` 23・`docs/guides/` 3・`docs/architecture/` 1 です。
>
> 参考（v0.9.0 タグの検算）: 107＋108＋33＋22＋34＋15＋7＋6＋6＋2＋1＋7＋1＝349。v0.7.2 タグとの差は新規69件・削除1件（281＋69−1＝349）で、新規69件の内訳は RFC 51・`docs/decisions/` 7・`docs/guides/` 4・`docs/system-specs/` 4・`docs/reference/` 2・`docs/architecture/` 1、削除1件は `docs/system-specs/modules/autopilot.md` でした。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/tree/v0.12.2/docs>
> （参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。v0.11.1 タグの件数は commit `fe6f5be`、v0.9.0 タグの件数は commit `99e6253`）
>
> **`docs/reference/kiro-cli/`（Kiro CLI単体のリファレンス）の件数の訂正**: 本サイトは以前「23ファイル」と記載していましたが、`kiro-cli/` ディレクトリ自体は v0.3.0・v0.6.0・v0.7.2・v0.8.0・v0.9.0・v0.11.1・v0.12.2 のいずれも22件です（23件は `docs/reference/README.md` を含めた v0.6.0 までの `docs/reference/` 全体の件数でした）。同じページの「注意すべき点」にも「23ファイル」の記述が残っていたため、あわせて22件に訂正しました（v0.7.2 以前から残っていた誤りです）。

## ガバナンス文書

リポジトリ直下に以下が実在します（すべて実測確認済み）: `README.md`／`CHANGELOG.md`／`CONTRIBUTING.md`／`SECURITY.md`／`LICENSE`／`NOTICE`／`CODE_OF_CONDUCT.md`／`GOVERNANCE.md`／`MAINTAINERS.md`／`TENETS.md`／`AGENTS.md`

## 注意すべき点

- **`docs/request-for-change/`は設計提案と決定の記録で、現行コードの記述ではありません。** `docs/request-for-change/README.md` は、RFC を「提案であり決定の記録。コードが今何をしているかの記述ではない」と位置づけています。同README の一覧表には status が `implemented` の行もありますが、本サイトはいずれも出典にしません。RFC の記述を現行機能として誤読しないでください
- **`docs/reference/kiro-cli/`（22ファイル）はKiro CLI単体のリファレンス**であり、本サイトの解説対象外です。q-cli-docsの領域です。`docs/reference/README.md`（v0.11.1 と v0.12.2 で同一。16・24行）は、`kiro-cli/` を kiro-cli の公式ドキュメントのミラー（3.0 の情報構成から取得。v0.7.2 の同ファイルは 2.x 系と記述）とし、kiro-cli を Kiro Crew の既定のエージェントバックエンドと説明したうえで、「ミラーに載っている機能が、そのまま Kiro Crew の機能になるわけではない」と明記しています。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。** `docs/reference/README.md` 16行は kiro-cli を既定のエージェントバックエンドと記述します。一方、`docs/guides/install.md` 51-55行（v0.12.2）は「A fresh configuration uses the KAS harness」と記述します（既定のハーネスについては [01_features/01_architecture.md](../01_features/01_architecture.md) も参照）。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/reference/README.md>・<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/install.md>
> （参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

- **削除済み・移行専用の仕様書に注意**: `docs/system-specs/post-launch-removals.md` は、現行機能として誤読する経路があります。v0.11.1 と v0.12.2 の同ファイル（どちらも同一。14行）は、`~/.kirocrew` を `~/.kiro/crew` に移す処理は無く、残る項目は `.kirocrew` のセキュリティパス表記の1件だけと記述しています
- **⚠️ `claude-code-provider.md` は v0.6.0 で性格が変わりました**: v0.4.1 までは `docs/system-specs/features/claude-code-provider.md`（タイトル「Standalone provider — removed」）＝削除済み機能の記録でしたが、**v0.6.0 では `docs/system-specs/modules/claude-code-provider.md`（タイトル「Claude Code provider — a selectable ACP harness」）＝現行機能の仕様書**です。削除済み扱いにしないでください（[01_features/15_agent-backends.md](../01_features/15_agent-backends.md)参照）
- **`docs/system-specs/modules/autopilot.md` は v0.9.0 タグ・v0.11.1 タグ・v0.12.2 タグに存在しません**: v0.7.2・v0.8.0 タグには存在した仕様書です。現行機能として誤読しないでください（扱いの詳細は [01_features/03_chat.md](../01_features/03_chat.md) などの機能ページと台帳 [`modules.md`](../../scripts/kiro-crew-docs/ledgers/modules.md) を参照）

## 未確認事項

- 件数は v0.14.3 タグ固定スナップショットの実測で確認済みです（v0.14.0 は901、v0.12.2 は508、v0.11.1 は429）
- `docs/decisions/` の1件（`2026-10-27-a-crewmate-the-person-created-is-listed-with-an-empty-chat.md`。v0.12.2 タグの19-20行付近）は、v0.11.1 タグから内容が変わっています。`docs/decisions/README.md` 25行は「Entries are immutable. An entry is never edited, renamed or deleted.」と記述しており、この規則との関係と変更の理由は、公式に説明が見つかっていません（未確認）

## 関連リンク

- リポジトリ: <https://github.com/kirodotdev/KiroCrew>
- 情報源の使い分け: [03_information-sources.md](03_information-sources.md)
- アーキテクチャ: [01_features/01_architecture.md](../01_features/01_architecture.md)
