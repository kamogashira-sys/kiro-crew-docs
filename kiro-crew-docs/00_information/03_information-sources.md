# 情報源の使い分けと落とし穴

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://github.com/kirodotdev/KiroCrew>（一次情報ヒエラルキーの設計根拠）
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

---

## 📑 このページの内容

- [一次情報の優先順位（8順位）](#一次情報の優先順位8順位)
- [出典にしないもの](#出典にしないもの)
- [Zenn記事の位置づけ](#zenn記事の位置づけ)
- [mainブランチの更新頻度（参照時点の観測）](#mainブランチの更新頻度参照時点の観測)
- [スコープ境界（Kiro CLIとの重複）](#スコープ境界kiro-cliとの重複)
- [未確認事項](#未確認事項)

---

## 一次情報の優先順位（8順位）

| 順位 | 情報源 | 何に使うか |
|-----|-------|-----------|
| 1 | リポジトリのソース／モジュール仕様（`docs/system-specs/`・`docs/architecture/`） | 仕様の最終根拠 |
| 2 | リポジトリのREADME／ガイド | 導入手順・運用手順 |
| 3 | 公式ドキュメント（`kiro.dev/docs/crew/`配下55ページ） | 機能の公式な言い方 |
| 4 | CHANGELOG.md + GitHub Releases | 版ごとの変更点 |
| 5 | 公式ブログ | 設計意図・背景 |
| 6 | AWS公式ブログ（日本語） | 日本語の公式用語 |
| 7 | AWS Japan社員のZenn記事（3本） | 日本語の解釈・検証済み手順 |
| 8 | 実機確認 | 1〜7で確定しない挙動 |

> **ページ冒頭の参照スタンプの訂正**: 本ページの冒頭の参照スタンプは「2026-08-22 / commit `21584ea` / 版 v0.3.0」のまま、本文が v0.9.0 の実測値を含むようになっていました（前の版から残っていた不整合です）。本文の各記述は、それぞれの行に書いた参照スタンプが正です。冒頭のスタンプは v0.11.1・v0.12.2 対応時点の再確認（下表の RFC・`docs/decisions/`・`[Unreleased]`・プレリリースの各行）に合わせて更新しました。

## 出典にしないもの

| 対象 | 理由 |
|------|------|
| `docs/request-for-change/`（**Markdown 262件**［トップ256＋サブ6。`rfc-*.md` 254件］。v0.14.0。v0.12.2 は178件） | 設計提案と決定の記録で、現行コードの記述ではない。`docs/request-for-change/README.md` は RFC を「提案であり決定の記録。コードが今何をしているかの記述ではない」と位置づけている。一覧表には status が `implemented`・`accepted` の行もあるが、本サイトはいずれも出典にしない。**本サイトは以前「20件」と記載していました**（v0.4.1時点の実測でも28件で、既にドリフトしていました）。<br>**数え方を明記します**（版によって構造が変わるため）: v0.12.2 は再帰で `.md` **178件**（トップレベル172件＋サブディレクトリ6件［`plans/` 4件・`assets/` 2件］）、うち `rfc-*.md` は**170件**（トップレベルの172件には `rfc-*.md` 以外の `README.md` と `version-compliance-framework.md` を含む）、ほかに画像・HTML 19件（PNG 18件・HTML 1件、v0.11.1 と同数）。v0.11.1 は再帰で `.md` **142件**（トップレベル136件＋サブディレクトリ6件［`plans/` 4件・`assets/` 2件］）、うち `rfc-*.md` は**134件**（トップレベルの136件には `rfc-*.md` 以外の `README.md` と `version-compliance-framework.md` を含む）。ほかに画像・HTML 19件（PNG 18件・HTML 1件、すべて `assets/`）。v0.9.0 は再帰で `.md` 94件（トップレベル89件＋サブディレクトリ5件［`plans/` 3件・`assets/` 2件］）、うち `rfc-*.md` は87件、ほかに画像・HTML 14件（PNG 13件・HTML 1件）。v0.8.0 は再帰で `.md` 65件、うち `rfc-*.md` は60件。v0.7.2 は再帰で `.md` **56件**（トップレベル53件＋サブディレクトリ3件。ほかに画像1件）、うち `rfc-*.md` は**51件**。v0.6.0 は再帰で `.md` **46件**（トップレベル43件＋`plans/` サブディレクトリ3件）、うち `rfc-*.md` は**41件**。v0.4.1 は再帰・トップレベルとも**28件**（サブディレクトリなし）、うち `rfc-*.md` は26件<br>（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。v0.11.1 は commit `fe6f5be`、v0.9.0 は commit `99e6253`、v0.8.0 は commit `4d205da`） |
| `docs/decisions/`（317ファイル。v0.14.3。v0.14.0 タグは309、v0.13.0 タグは113、v0.13.1 タグは114、v0.12.2 は67） | v0.12.2 の仕様で存在を確認したディレクトリ。チームの人が下したプロダクト・設計上の決定の不変の記録で、v0.14.3 は `README.md` 1件＋決定記録316件（v0.14.0 は決定記録308件、v0.12.2 は66件。`docs/decisions/README.md`。v0.11.1 は30ファイル［決定記録29件］、v0.9.0 は7ファイル［`README.md` 1件＋決定記録6件］）。**出典にするかどうかは人の判断事項**であり、手順書の「出典にしないもの」にも載っていません。v0.14.3 対応では、依頼者が承認した構成案に従い [01_features/19_shared-crew.md](../01_features/19_shared-crew.md) が決定記録2件（`2026-11-22-a-crew-several-people-use-is-a-shared-crew.md`・`2026-11-01-shared-crews-give-each-person-one-role.md`）を引いています。それ以外の決定記録は出典にしていません。内容は [00_information/01_repository-structure.md](01_repository-structure.md) の表を参照（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2） |
| `docs/ci/`・`docs/build/` | Crew開発者向け。**ただしリリース手順・changelog運用の一次情報としては参照します**（`docs/build/release.md`・`docs/build/changelog.md`。[02_update/02_release-policy.md](../02_update/02_release-policy.md)参照） |
| 削除済み・移行専用の仕様書 | 既に存在しない機能の記録（例: `docs/system-specs/post-launch-removals.md`）。**⚠️ `claude-code-provider.md` は対象外です**: v0.6.0 では `modules/claude-code-provider.md`（「Claude Code provider — a selectable ACP harness」）＝**現行機能の仕様書**に変わりました（[01_features/15_agent-backends.md](../01_features/15_agent-backends.md)参照） |
| `## [Unreleased]`（CHANGELOG冒頭） | 未リリース。**⚠️ 固定参照時点（版 v0.14.3）では、この節は存在しません**（実測0件。v0.14.2・v0.14.1・v0.14.0・v0.13.1・v0.13.0・v0.12.2 も0件。v0.11.1・v0.11.0・v0.10.0・v0.9.0・v0.8.0・v0.7.2・v0.6.0 も0件）。`docs/build/changelog.md` 23行（v0.12.2。v0.11.1 と同一ファイル）は「There is no `## [Unreleased]` section, and the gate refuses one.」と明記し、gateの実体は `scripts/check_changelog_history.py` です。**節が復活した場合に備えて除外方針は維持します**（[02_update/02_release-policy.md](../02_update/02_release-policy.md)参照）（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2） |
| プレリリース（`-insider.N`・`-rc.N`） | 安定版のみを版番号として扱う。GitHub Releases は、2026-11-17 取得（v0.12.2 対応）が全123件・プレリリース100件（`-insider.N` 70件・`-rc.N` 30件）、v0.14.0 対応時点（2026-12-01 取得）が全136件・プレリリース110件（`-insider.N` 70件・`-rc.N` 40件）、v0.14.3 対応時点（2026-12-10 取得）が全148件・プレリリース119件（`-insider.N` 70件・`-rc.N` 49件）です。v0.14.3 対応時点の119件のうち6件（`0.15.0-rc.1`〜`rc.6`）は、固定参照時点の版（v0.14.3）より新しい版の系統で、本サイトの対象外です（機能内容は書きません）。以下は v0.12.2 対応時点の内訳です。**`-rc.N` は v0.2.0系の8件のみではありません**: v0.10.0系（1件）・v0.11.0系（5件）・v0.11.1系（3件）・v0.11.2系（2件）・v0.12.0系（6件）・v0.12.1系（1件）・v0.12.2系（1件）・0.13.0系（3件）にもあります（本サイトは以前「`-rc.N` は v0.2.0系のみ」と記載していました。v0.9.0 までの版の系統に限れば `-insider.N` 66件・`-rc.N` 8件［計74件］は変わりません）。100件のうち97件は、安定版が公開済みの版の系統です。残る3件（`0.13.0-rc.1`〜`rc.3`）は、固定参照時点の版（v0.12.2）より新しい版の系統で、本サイトの対象外です（機能内容は書きません）。内訳と欠番は [02_update/02_release-policy.md](../02_update/02_release-policy.md)参照（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2） |
| 版番号ではない Release（`ffmpeg-decoder-7.1.1-r1`） | `vX.Y.Z` 形式ではないため、版としては数えない。全148件（v0.14.0 対応時は136件、v0.12.2 対応時は123件）には含まれ、安定版28件（同25件・22件）には含めない（`prerelease` は false。2026-10-23 公開）（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3） |
| `kiro.dev/llms.txt` | **`## Crew` 節があります**（2026-11-17 取得。v0.14.0 対応時点の 2026-12-01 取得でも181行に `## Crew` 節があり、54URLで `changelog/crew` の URL は載っていません。`kiro.dev/docs/crew` 配下の54URLが載り、sitemap の英語 `docs/crew/` 54URLと集合が一致。v0.14.3 対応時点の 2026-12-10 取得では、`## Crew` 節の URL は `shared-crews` を含む54件で、`docs/crew/troubleshooting` は `## Optional` 節にあり、ファイル全体の55件が sitemap の55件と一致）。`changelog/crew` の URL は載っていません。本サイトは以前「crewの言及が0件」と記載していました。一次情報ヒエラルキーのどこに置くかは人の判断事項（手順書 §3.2）のため、版の正本にはしません（参照: 2026-11-17） |
| `kiro.dev/changelog/crew/` | **存在します**（HTTP 200。2026-11-17 確認）。版系列別のページ（v0.12.2 対応時点は `0-1/`〜`0-12/`、v0.14.0 対応時点は `0-1/`〜`0-13/`、v0.14.3 対応時点は `0-1/`〜`0-14/` に加えてパッチ版ごとの `0-14-1/`・`0-14-2/`）と日付が載ります。本サイトは以前「存在しない」と記載していました。`llms.txt` と同じく、一次情報ヒエラルキーのどこに置くかは人の判断事項のため、版・日付の正本にはしません。詳細は [02_official-docs-structure.md](02_official-docs-structure.md)（参照: 2026-11-17） |

## Zenn記事の位置づけ

AWS Japan社員による記事3本を参考にしていますが、各記事に「個人の見解であり所属組織の公式見解ではない」旨のPublication注記があります。したがって**Zennは一次情報の補助として参照し、Crewの仕様の根拠としては常にGitHub／公式docsを優先**します。Zennは「日本語の解釈・検証済み手順の出典」として併記しますが、一次情報と同格には扱いません。

参考にした3本（いずれも**0.1.2時点**）:

- Kai Mitsuzawa（Crew Contributor）「機能網羅」2026-08-05
- konippi「アーキテクチャ設計視点」2026-08-06
- Hiro「Windows導入手順」2026-08-06

> **版差の注意**: 0.1.2時点の記事とv0.2.0の実装で差異が見つかった実例があります（ブラウザ自動化が「Playwright MCP」→シェル機能に変わった等）。本サイトはv0.2.0の一次情報を優先し、版差がある場合は各ページに注記します。

## mainブランチの更新頻度（参照時点の観測）

Zenn記事（Kai Mitsuzawa）は「週100コミットを超えるペース」、公式ブログは「週平均143コミット」と述べています。実測では最終pushが本サイト作成日と同日でした。これらは高頻度で更新されていることの根拠にはなりますが、**将来も同じ頻度で更新され続けることを保証するものではありません**。**リポジトリを出典にする記述には必ず参照時点（取得日・commit SHA・版）を記録します。**

## スコープ境界（Kiro CLIとの重複）

KiroCrewリポジトリには `docs/reference/kiro-cli/`（22ファイル）が同梱されていますが、これは**Kiro CLI単体のリファレンス**です。

| 区分 | 本サイトの扱い |
|------|--------------|
| Crew Gateway自身の機能 | 解説する |
| Crewが Kiro CLI に依存する接点（ACP・`agent.provider=acp`） | 解説する |
| Kiro CLI単体の機能 | 解説しない。[q-cli-docs](https://github.com/kamogashira-sys/q-cli-docs)へリンク |
| `docs/reference/kiro-cli/`の内容 | 出典として使わない |

## 未確認事項

- `kiro.dev/llms.txt` の Crew 節と `kiro.dev/changelog/crew/` を一次情報ヒエラルキーのどこに置くか（人の判断事項。手順書 §3.2）
- `docs/decisions/` を出典にするか（人の判断事項。[01_repository-structure.md](01_repository-structure.md)）

## 関連リンク

- Kiro CLI版ドキュメント（姉妹サイト）: <https://github.com/kamogashira-sys/q-cli-docs>
- リポジトリの地図: [01_repository-structure.md](01_repository-structure.md)
- 公式サイトの構造: [02_official-docs-structure.md](02_official-docs-structure.md)
