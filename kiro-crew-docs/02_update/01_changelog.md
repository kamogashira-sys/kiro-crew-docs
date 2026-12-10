# 更新履歴

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**: <https://github.com/kirodotdev/KiroCrew/releases>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

---

## 📑 このページの内容

- [📌 最新版](#-最新版)
- [📋 バージョン一覧](#-バージョン一覧)
- [v0.14.3](#v0143)
- [v0.14.2](#v0142)
- [v0.14.1](#v0141)
- [v0.14.0](#v0140)
- [v0.13.1](#v0131)
- [v0.13.0](#v0130)
- [v0.12.2](#v0122)
- [v0.12.1](#v0121)
- [v0.12.0](#v0120)
- [v0.11.2](#v0112)
- [v0.11.1](#v0111)
- [v0.11.0](#v0110)
- [v0.10.0](#v0100)
- [v0.9.0](#v090)
- [v0.8.0](#v080)
- [v0.7.2](#v072)
- [v0.7.1](#v071)
- [v0.7.0](#v070)
- [v0.6.0](#v060)
- [v0.5.0](#v050)
- [v0.4.1](#v041)
- [v0.4.0](#v040)
- [v0.3.0](#v030)
- [v0.2.0](#v020)
- [v0.1.3](#v013)
- [v0.1.2](#v012)
- [v0.1.0・v0.1.1](#v010v011)
- [未確認事項](#未確認事項)

---

## 📌 最新版

| 項目 | 内容 |
|------|------|
| **固定参照時点の最新安定版** | **v0.14.3** |
| CHANGELOG.md の日付 | 2026-12-06 |
| GitHub Release の公開日 | 2026-12-07 |
| 内容 | v0.14.2 へのホットパッチ。ブラウザのサインインの進み方と `navigate` の応答待ち・Amazon Ergo の reasoning effort とコンテキストメーター・MCP サーバーの同時起動数 |
| Release | <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.14.3> |

## 📋 バージョン一覧

> **凡例**: 日付は2系統（CHANGELOG.md の版節の日付と、GitHub Release の公開日）で、食い違っていても裁定せず両方を書きます（[02_release-policy.md](02_release-policy.md)）。
> 「種別」の「ホットパッチ」は、CHANGELOG.md または下の版節がホットパッチと書いている版です。「Before you upgrade（N件）」は、CHANGELOG.md にその節がある版です。どちらでもない版は「—」です。
> 「概要」は下の各版の節の「利用者に影響する変更」の要約です。根拠の行番号と詳細は各版の節を参照してください。

| バージョン | CHANGELOG.md | Release 公開日 | 種別 | 概要 |
|-----------|-------------|---------------|------|------|
| [v0.14.3](#v0143) | 2026-12-06 | 2026-12-07 | ホットパッチ | ブラウザのサインインの進み方と `navigate` の応答待ち（5秒から10秒）・Amazon Ergo の reasoning effort とコンテキストメーター・MCP サーバーの同時起動数 |
| [v0.14.2](#v0142) | 2026-12-04 | 2026-12-05 | ホットパッチ | ブラウザのサインインの改善・KAS の MCP サーバーの再試行・チャットの一覧と履歴・Bot のエージェントファイルの修復・Fair admission の `0` の意味（Shared Crew） |
| [v0.14.1](#v0141) | 2026-12-02 | 2026-12-02 | ホットパッチ | KAS の新しいチャットの起動・ベクトルの比較の CPU・承認が得られない無人の run の終了・Windows のブラウザで Edge を試す |
| [v0.14.0](#v0140) | 2026-11-24 | 2026-11-30 | — | Crew API とヘッドレスの Gateway・全チャットの検索・Settings > Memory・Slack の code channels・Remote Crew の既定オン・Denied Commands の組み込みルール・共有 MCP サーバー |
| [v0.13.1](#v0131) | 2026-11-21 | 2026-11-22 | ホットパッチ | Conductor mode をオンにするときの確認・Bot の無人実行の回復・シェルの安全確認の誤った拒否の修正 |
| [v0.13.0](#v0130) | 2026-11-16 | 2026-11-19 | — | Conductor mode が GA（Ultra Mode から改称）・`telemetry.enabled` の既定オン・`hooks.batch_write_guard` の既定オン・Bot の harness 選択・Kiro Powers |
| [v0.12.2](#v0122) | 2026-11-11 | 2026-11-12 | ホットパッチ | 実行中の Gateway を更新で再起動しない・承認とストリームの修正・KAS の spec の読み取り・チャネルの返信位置の修正 |
| [v0.12.1](#v0121) | 2026-11-09 | 2026-11-10 | ホットパッチ | 計画された再起動の後のチャットの再開・KAS と Claude ハーネスの spec・hooks・MCP の扱い・スケジュール実行のタブをエージェントのワークスペースで開く・セキュリティと Windows の修正 |
| [v0.12.0](#v0120) | 2026-11-05 | 2026-11-05 | — | Mates を Bots に改称・ブラウザのライブ操作・ハーネスの追加・Connections・Bedrock Knowledge Base・Developer Mode の廃止 |
| [v0.11.2](#v0112) | 2026-11-03（v0.11.2 タグのみ） | 2026-11-04 | ホットパッチ | KAS が MCP サーバーの環境値とリモートヘッダを扱う・リモート MCP のサインインを既定で保持・壊れた `mcp.json` を置き換えない |
| [v0.11.1](#v0111) | 2026-10-31 | 2026-10-31 | ホットパッチ | メモリの読み取りの待ちの解消・KAS のエージェント仕様の扱い・ワンライナーのインストーラが KAS エンジンを既定で取得 |
| [v0.11.0](#v0110) | 2026-10-24 | 2026-10-30 | — | 既定のハーネスが KAS に・Mate 2.0・チャットの停止とフォーク・サイドバーと検索・音声とテーマ |
| [v0.10.0](#v0100) | 2026-10-15 | 2026-10-25 | — | crewmate との計画（Preview）・Dashboard が Preview を外れた・リードと引き継ぎ・Turn Time Limit・メモリの制御 |
| [v0.9.0](#v090) | 2026-10-09 | 2026-10-16 | — | 新規インストールの Response Verbosity が Answer only・Agent Capabilities を Customize に改称・crewmate ごとのダッシュボード（Preview）・リモート crew を窓として開く（Preview） |
| [v0.8.0](#v080) | 2026-10-08 | 2026-10-09 | — | crew log の既定の記録・自動承認リストの保持・デスクトップアプリが Kiro CLI を同梱・`strict` のサンドボックス層・Decisions (Jev)（Preview） |
| [v0.7.2](#v072) | 2026-09-28 | 2026-09-29 | — | 「A small fix.」の1文だけ（CHANGELOG.md・Release 本文に内容の説明なし） |
| [v0.7.1](#v071) | 2026-09-24 | 2026-09-25 | ホットパッチ | チャットの開始とチャット間の移動の遅さの解消 |
| [v0.7.0](#v070) | 2026-09-15 | 2026-09-24 | — | `agent.subagent_max_turns` の既定が1000に・`skills.lazy_load` の既定が true に・設定が再起動なしで反映・キューに入った作業が再起動を越えて残る |
| [v0.6.0](#v060) | 2026-09-05 | 2026-09-11 | Before you upgrade（4件） | Python 3.12 が下限・インストーラが自前の Python を持ち込む・ハーネスの選択（Preview）・Remote crews（Preview）・Artifact の公開 |
| [v0.5.0](#v050) | 2026-08-29 | 2026-09-05 | Before you upgrade（12件） | Dictation provider の統合・Snapshot-to-S3 の廃止・App の実行信頼が同意したコードに束縛・一部のコマンドが確認を求める |
| [v0.4.1](#v041) | 2026-08-28 | 2026-08-29 | — | 安定チャネルで正式リリース番号を表示する修正 |
| [v0.4.0](#v040) | 2026-08-25 | 2026-08-27 | — | Windows と Linux の導入・Windows Computer Use・WhatsApp・iMessage・Feishu・Secrets の暗号化 vault |
| [v0.3.0](#v030) | 2026-08-17 | 2026-08-21 | Before you upgrade（5件） | Node.js 22 が最小要件・Knowledge auto-ingest が opt-in に・Crew Mode・Browser panel・Git panel |
| [v0.2.0](#v020) | 2026-08-09 | 2026-08-10 | — | Persistent Browser Mode・Spec Builder・Ops Mission Control・Crew Companion・Auto-Improvement |
| [v0.1.3](#v013) | 2026-08-07 | 2026-08-05 | ホットパッチ | モデルピッカーをアカウントが使えるモデルに限る（model entitlement） |
| [v0.1.2](#v012) | 2026-07-30 | 2026-08-04 | — | 複数のサーフェスからのアクセス・長時間セッション向けのダッシュボード・音声入出力・10言語対応・無人のマルチステップタスク |
| [v0.1.1](#v010v011) | —（版節なし） | 2026-07-28 | — | CHANGELOG.md に版節がなく、本ページは版とリンクだけを記載 |
| [v0.1.0](#v010v011) | —（版節なし） | 2026-07-22 | — | CHANGELOG.md に版節がなく、本ページは版とリンクだけを記載 |

---

> このページは **v0.1.2〜v0.14.3** をCHANGELOG.mdに版節があるもの（v0.11.2 は v0.11.2 タグの CHANGELOG.md と Release 本文）から要約しています。CHANGELOG.mdは開発者向けの詳細記述（PR番号付き・1項目10行超）のため、そのまま転記せず、利用者に影響する変更に絞っています。

### v0.14.3

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-12-06 |
| GitHub Release 公開日 | 2026-12-07 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.14.3>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0143---2026-12-06>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

v0.14.3 の版節は v0.14.3 タグの `CHANGELOG.md` 5-18行にあり、`### Notable fixes` だけで「**Before you upgrade**」節はありません。2系統の日付は1日ずれています。本サイトは裁定せず、両方を記載します。

#### 利用者に影響する変更（C-L1/C-L2）

- **ブラウザ**: エディションのサインインがバックグラウンドで完了できないとき、タブがブロックされたページで止まらずサインインページへ進む（11行）。`navigate` の応答待ちが5秒から10秒に（13行）
  → 詳細は [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md#v0141v0143-での変更)
- **Amazon Ergo**: reasoning effort が使え、画像は送られず、コンテキストメーターが 1M トークンの窓を示す（15行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0141v0143-での変更)
- **MCP サーバー**: 1つのサーバーの失敗が全エージェントの MCP サーバーの同時起動数を下げなくなった（17行）
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0141v0143での変更)

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG の版節に開発者向けだけの項目: 0件

### v0.14.2

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-12-04 |
| GitHub Release 公開日 | 2026-12-05 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.14.2>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0142---2026-12-04>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

v0.14.2 の版節は v0.14.3 タグの `CHANGELOG.md` 19-46行にあり、`### Notable fixes` だけで「**Before you upgrade**」節はありません。2系統の日付は1日ずれています。本サイトは裁定せず、両方を記載します。

#### 利用者に影響する変更（C-L1/C-L2）

- **ブラウザ**: エディションのサインインが、ページが組み立てるサインインのリンクや別ホストへのリダイレクトでも動き、失敗時はタブがサイト名とすべきことを示す。送信中の切断からの再接続、Windows の録画の停止（25・27行）
  → 詳細は [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md#v0141v0143-での変更) / [03_deployment/02_windows.md](../03_deployment/02_windows.md#v0141v0143での変更)
- **チャットと MCP サーバー**: KAS で前のチャットが起動に失敗したサーバーを次のターンで再試行、kiro-cli の番号付きバックアップの削除（29行）
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0141v0143での変更)
- **チャットの一覧と履歴**: 再起動で信頼済みのチャットが先頭に来なくなった。チャットの削除でアーカイブした履歴も消える（31行）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0141v0143-での変更) / [01_features/03_chat.md](../01_features/03_chat.md#v0141v0143-での変更)
- **エージェントのチャット**: すべてのシェルコマンドを拒否する agent ファイルを名指しする。ディスクに残るフォルダのサブエージェントの run を続けられる（33行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0141v0143での変更) / [01_features/06_autonomy.md](../01_features/06_autonomy.md#v0141v0143-での変更)
- **Bots と Board**: Approvals 節でのエージェントファイルの修復ほか（35行）
  → 詳細は [01_features/18_bots.md](../01_features/18_bots.md#v0141v0143-での変更)
- **デスクトップアプリとダッシュボード**: `KIROCREW_BIND=0.0.0.0` での再起動後のサインイン、セキュリティの override カードの表示（37行）
  → 詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md#v0141v0143での変更) / [01_features/09_security.md](../01_features/09_security.md#v0141v0143での変更)
- **Company SSO と Shared Crew**: Company SSO のフォームは成功したサインインの URL と Region だけを覚える。Fair admission の「Concurrent tasks, whole Crew」を 0 にすると Crew 全体の上限が外れる（39行）
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md#v0141v0143での変更) / [01_features/19_shared-crew.md](../01_features/19_shared-crew.md#v0142-での変更)
- **Discover と Spend**: 長いレジストリでもすべての App のアイコンと詳細、Spend の Bots（41行）
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md#v0141v0143での変更) / [01_features/18_bots.md](../01_features/18_bots.md#v0141v0143-での変更)
- **シェルコマンドと AWS アクセス**: 長い値を含む単純なローカルのファイル操作の行を拒否しない。AWS 認証情報を提供しないホストでの案内（43行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0141v0143での変更)
- **スケジュールされたスクリプトと Knowledge**: スクリプトの cron が開いたセッションを閉じられる。抽出できなかったファイルを Knowledge が1回読み直す（45行）
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md#v0141v0143-での変更) / [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md#v0141v0143での変更)

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG の版節に開発者向けだけの項目: 0件

### v0.14.1

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-12-02 |
| GitHub Release 公開日 | 2026-12-02 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.14.1>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0141---2026-12-02>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

v0.14.1 の版節は v0.14.3 タグの `CHANGELOG.md` 47-62行にあり、`### Notable fixes` だけで「**Before you upgrade**」節はありません。2系統の日付は同じ日です。

#### 利用者に影響する変更（C-L1/C-L2）

- **チャットと MCP サーバー**: KAS の新しいチャットがスリープ時間を数えず、`waitForReady` のサーバーを先に起動する。MCP gateway daemon の再起動の繰り返しの解消、enterprise のホストでの stdio サーバーの共有（53行）
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0141v0143での変更) / [01_features/15_agent-backends.md](../01_features/15_agent-backends.md#v0141v0143-での変更)
- **エージェントと Bots**: KAS で kiro-cli の AWS ツールの allow ルールが他の権限ルールを無効にしない。Add abilities でのコピー（55行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0141v0143での変更) / [01_features/18_bots.md](../01_features/18_bots.md#v0141v0143-での変更)
- **Gateway と run**: ベクトルの比較の CPU、承認が得られない無人の `kirocrew run` が exit 1（57行）
  → 詳細は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md#v0141v0143での変更) / [01_features/06_autonomy.md](../01_features/06_autonomy.md#v0141v0143-での変更)
- **ブラウザ**: Windows の Automatic で Edge を試す。エディションのサインインのリダイレクト（59行）
  → 詳細は [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md#v0141v0143-での変更)
- **Claude Code ハーネスとリモート crew**: ブラウザのライブビューのカード、停止したマシンの案内（61行）
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md#v0141v0143-での変更) / [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md#v0141v0143での変更)

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG の版節に開発者向けだけの項目: 0件

#### Shared Kiro Crew（公式の新ページ）について

公式の新ページ `shared-crews/`（Page updated 2026-12-02）は、v0.14.1〜v0.14.3 の CHANGELOG の版節ではなく、公式サイトに加わったページです。本サイトは [01_features/19_shared-crew.md](../01_features/19_shared-crew.md) を設けました。

### v0.14.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-11-24 |
| GitHub Release 公開日 | 2026-11-30 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.14.0>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0140---2026-11-24>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

v0.14.0 の版節は v0.14.0 タグの `CHANGELOG.md` 5-218行にあります。「**Before you upgrade**」節はありません。2系統の日付は6日ずれています。本サイトは裁定せず、両方を記載します。

#### 利用者に影響する変更（C-L1/C-L2）

- **Crew API とヘッドレス**: `kirocrew gateway --headless`・`kirocrew token --bearer`・`POST /v1/responses` などの Crew API、`kirocrew chat --headless`（CHANGELOG.md 27-31行）
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md#v0140-での変更) / [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)
- **検索・コンポーザ・表示**: 全チャットの検索（Cmd+Shift+F）、Stash draft、Optimize prompt の移動、表示・音声・通知の追加（9-13行・109-125行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0140-での変更)
- **メモリ**: Settings > Memory、Test recall、`memory.kind_routing` ほかの既定が `enforce` に（15-25行）。`kirocrew memory forget --file`・`restore`・`import-text`
  → 詳細は [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md#v0130v0140での変更) / [04_reference/05_limits.md](../04_reference/05_limits.md)
- **Slack**: 返信中のメッセージは既定で steer、Bot とチャンネル、code channels、Setup wizard、Share Slack access（39-55行）
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md#v0140-での変更)
- **Remote Crew**: 既定でオン（`instances.enabled` の既定が false から true へ。56-61行）。公式の記述とは食い違っています
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0140-での変更) / [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)
- **セキュリティ**: SSH agent の同意の Settings、Denied Commands の組み込みルール3件、Notable fixes の Security（68-73行・215-217行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0140での変更) / [03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md#v0140での変更)
- **ブラウザとデスクトップ**: ブラウザの分離と実行上限、cua-driver（80-84行）
  → 詳細は [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md#v0140-での変更)
- **Bots**: Make a copy、一覧への表示、Workers can conduct ほか（97-107行）
  → 詳細は [01_features/18_bots.md](../01_features/18_bots.md)
- **Apps・MCP**: Apps の更新、共有 MCP サーバー（`mcp_gateway.enabled` が既定オン。133-149行。仕様書 `config.md` 948行は同じ変更の版を「0.15.0」と記述しており、出典間で版が異なる。[08_mcp-integration.md](../01_features/08_mcp-integration.md) 参照）
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md) / [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md)
- **更新・ハーネス**: 自動で入る更新、KAS 既定エンジン・Antigravity（62-67行・86-91行）
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md) / [01_features/15_agent-backends.md](../01_features/15_agent-backends.md)
- **Preview（Feature Previews で有効にするもの）**: Remote dispatch・Session Environments・Shared Crew などは Preview のままです（159-163行）。Shared Crew は [01_features/19_shared-crew.md](../01_features/19_shared-crew.md) を参照（公式 `shared-crews/` は Preview に触れていません）

#### 開発者向け変更（C-L3・件数のみ）

- 「Lighter and faster」「Lighter on the host」の節: 2件
- Notable fixes: 26段落（Security 2段落は上のセキュリティの行に含みます）

### v0.13.1

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-11-21 |
| GitHub Release 公開日 | 2026-11-22 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.13.1>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0131---2026-11-21>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

v0.13.1 は v0.13.0 へのホットパッチです（CHANGELOG.md 219-254行）。節は導入の1段落と「Notable fixes」だけで、「**Before you upgrade**」節はありません。

#### 利用者に影響する変更（C-L1/C-L2）

- **Conductor mode**: 既存のメッセージがあるチャットでオンにすると、オフにできないため確認ダイアログが出ます（229行）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0140-での変更)
- **Bot**: 0.13.0 で呼び出しごとに保留されていた Bot が無人で動くようになりました（219-221行）
  → 詳細は [01_features/18_bots.md](../01_features/18_bots.md)
- **セキュリティ**: シェルの安全確認が、`+` で ID をつなぐ URL クエリや `grep` を `head` にパイプした読み取り専用の検索を、誤って拒否しなくなりました（253行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0140での変更)

#### 開発者向け変更（C-L3・件数のみ）

- Notable fixes: 15段落（上の行に含むものを除く。Updates・Telemetry を含む）

### v0.13.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-11-16 |
| GitHub Release 公開日 | 2026-11-19 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.13.0>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0130---2026-11-16>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

v0.13.0 の版節は 255-454行にあります。「**Before you upgrade**」節はありません。2系統の日付は3日ずれています。

#### 利用者に影響する変更（C-L1/C-L2）

- **Conductor mode が GA**: Ultra Mode から改称し、標準ビルドで常に有効に（259-263行）。LTS エディションは提供しません（出典は公式 `chat/sessions/` の記述。CHANGELOG の該当行には LTS の語がありません）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0140-での変更)
- **使用状況データ**: `telemetry.enabled` が既定オンに。製品メトリクスの送信と Privacy の開示（403-406行）
  → 詳細は [03_deployment/06_telemetry-and-privacy.md](../03_deployment/06_telemetry-and-privacy.md#v0140での変更)
- **安全**: `hooks.batch_write_guard` が既定オン、`agent.sandbox_readonly_paths`、`agent.deny_override`（325-336行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0140での変更) / [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md#v0130v0140での変更)
- **メモリと Knowledge**: `memory.embedding_provider` の `ollama_http`、`.msg`・`.pptx`・`.xlsx` の取り込み（363-366行）
  → 詳細は [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md#v0130v0140での変更) / [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md#v0130v0140での変更)
- **Bots・ハーネス・Kiro Powers**: Bot の harness 選択、MiMo Code、Kiro Powers の一覧表示（313-324行・337-339行）
  → 詳細は [01_features/18_bots.md](../01_features/18_bots.md) / [01_features/15_agent-backends.md](../01_features/15_agent-backends.md) / [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md#v0130v0140での変更)
- **チャット・サイドバー・更新**: セッションの回答をサイドバーや DM から行う操作、更新の事前表示（265-310行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0140-での変更) / [03_deployment/01_installation.md](../03_deployment/01_installation.md)
- **Preview**: 承認のチャットアプリへの橋渡し、Kiro Cloud Sessions、Shared Crew over AWS SSM など（412-421行）
  → Shared Crew は [01_features/19_shared-crew.md](../01_features/19_shared-crew.md) を参照

#### 開発者向け変更（C-L3・件数のみ）

- 「Lighter and faster」の節: 1件
- Notable fixes: 15段落（「Also in 0.12.1 and 0.12.2」を含む）

### v0.12.2

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-11-11 |
| GitHub Release 公開日 | 2026-11-12 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.12.2>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0122---2026-11-11>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

v0.12.2 は v0.12.0 への2回目のホットパッチです（CHANGELOG.md v0.12.2節 5-7行）。節は「Updates」と「Notable fixes」で、「**Before you upgrade**」節はありません。2系統の日付は1日ずれています。

#### 利用者に影響する変更（C-L1/C-L2）

- **更新の入れ方**: 実行中の Gateway を更新のために再起動しなくなりました。新しい版はバックグラウンドで取得され、Update のクリックは次回起動への印付けだけを行い、デスクトップアプリは終了時にインストールします。中断されたインストールは次のアプリ起動時、Gateway の起動前に完了します。エージェントは更新を有効にする記録を書けません（CHANGELOG.md 9-11行）
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md#v0122での変更restartstopservice-install更新) / [03_deployment/01_installation.md](../03_deployment/01_installation.md#v0122での変更)
- **チャットとセッション**: 古い承認の回答が後のツールを承認しなくなりました。停止に失敗しても承認カードは回答できます。送信が遅れて失敗してもストリーミング中のターンは続きます。再投入されたメッセージは重複せず自分の行で実行され、compaction の前にストリームされた返信は保持されます（CHANGELOG.md 15行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0120-以降の変更) / [01_features/02_sessions.md](../01_features/02_sessions.md#v0120-以降の変更)
- **KAS エンジンと他のハーネス**: kiro-cli のエージェント spec の `allowedCommands` パターンと読み取りの `allowedPaths` が Crew のゲートで尊重されます。`mcp.json` の `tools` allowlist と `useLegacyMcpJson` を読みます。Claude・Codex などのハーネスの起動失敗・サインイン失敗の報告も改善しました（CHANGELOG.md 17-19行）
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md#v0120-以降の変更) / [01_features/09_security.md](../01_features/09_security.md#v0122での変更)
- **MCP サーバー**: コロンを含む名前の MCP サーバーが既定のエージェント spec に残ります。KAS の MCP サインインは KAS のチャットが読む場所に保存されます。リモートサーバーのサインイン設定は常にエンジンに届きます（CHANGELOG.md 21行）
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0122での変更) / [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md#v0122でのmcp関連の変更)
- **Bot とスケジュール**: Bot のエディタ・エージェントピッカー・名簿の4件の修正、`.kirobot` ファイルの BOM 付きインポート、資格情報の失敗がジョブの自動停止にカウントされない変更、承認モード auto のスケジュールをアプリトークン由来のときに拒否する変更など（CHANGELOG.md 23-25行）
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [01_features/02_sessions.md](../01_features/02_sessions.md#v0120-以降の変更)
- **セキュリティ**: Windows とダッシュボードのファイル・リンク・権限の検査を厳しくしました（junction・途中のリンクフォルダ・ファイル検索の範囲など）。データホームが設定されていても `localhost` の 3000 番ポートを信頼しなくなり、`boot.allow_terminal` がダッシュボードのターミナルを拒否します。長い capability メッセージの資格情報はマスクされます（CHANGELOG.md 27行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0122での変更) / [03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md#v0122での変更)
- **チャネル**: Slack・Teams・Telegram・Discord が各ターンの返信を正しい位置に保ちます。Slack は投稿・承認が失敗したレビュー下書きを保持します（CHANGELOG.md 29行）
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md#v0120-以降の変更)
- **クラウド・Pod・リモート crew**: ホストポリシーの無いアカウントへのクラウド起動を拒否し、拒否時に操作と IAM ポリシーを示します。リモート crew はすべての pane ポートを転送します（CHANGELOG.md 31行）
  → 詳細は [01_features/16_aws-control.md](../01_features/16_aws-control.md#v0122での確認) / [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md#v0122での変更restartstopservice-install更新)
- **メモリ・Knowledge・スキル**: Knowledge フォルダが、スキャンで見えなかったファイルを保持します。Bedrock Knowledge Base は ID を1回だけ上限に数えます（CHANGELOG.md 35行）
  → 詳細は [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md#v0120v0122での変更) / [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md#v0120v0122での変更)
- **監視とワークフロー**: 100 件を超える成功チェックのある GitHub PR を review ready と数えます。キャンセルされたステップはワークフローと Task Runner の並列グループで失敗扱いになります。Task Runner が無効のとき、保存済みタスク計画は拒否されます（CHANGELOG.md 37行）
  → 詳細は [01_features/17_workflows.md](../01_features/17_workflows.md#pr-watchv0121v0122)
- **Decisions のモデルカード**: SageMaker endpoint の選択肢（endpoint 名とリージョン）が加わりました（CHANGELOG.md 41行）。この項目だけを扱う専用の解説ページは本サイトにありません
- **ダッシュボード・キーボード・言語、Gateway・更新確認・デスクトップアプリ**: CHANGELOG.md 33行・39行の修正群（フォーカス保持、更新確認の取消処理、デスクトップアプリの起動ログの上限など）です。個別の項目は転記しません

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG.md に開発者向け変更として区分された節はありません: 0件

### v0.12.1

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-11-09 |
| GitHub Release 公開日 | 2026-11-10 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.12.1>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0121---2026-11-09>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

v0.12.1 は v0.12.0 へのホットパッチです（CHANGELOG.md v0.12.1節 43-49行）。節は「Notable fixes」だけで、「**Before you upgrade**」節はありません。2系統の日付は1日ずれています。経由版 v0.12.1 のタグは commit `8591f3d` です。

#### 利用者に影響する変更（C-L1/C-L2）

- **チャットとセッション**: 計画された再起動で切れたチャットが再開します。カードのエディタを開いている間、キューのメッセージは待ち、実行の直前に再確認されます。バックエンドがモデル容量で拒否したターンは Resume を出さず通知で終わります。分割ビューや Bot チャットの未送信テキストは再読込後も残ります（CHANGELOG.md 53-61行）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0120-以降の変更) / [01_features/03_chat.md](../01_features/03_chat.md#v0120-以降の変更)
- **KAS エンジンと Claude ハーネス**: KAS が kiro-cli のエージェント spec（ツールの別名・`allowedTools` の glob・許可するシェルコマンドとパス）、spec の hooks、kiro-cli の `mcp.json` を kiro-cli に近い形で扱います。Claude バックエンドはワークスペースの steering と `AGENTS.md` を読み込み、compaction 後にも戻します。`/context`・`/knowledge`・`/code`・`/hooks` に KAS が答えます（CHANGELOG.md 63-81行）
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md#v0120-以降の変更) / [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md#v0120v0122での変更)
- **MCP サーバーと Connections**: 拒否されたサインインを10分後ではなくすぐ報告します。Connections のバッジが KAS が保持するサインインを認識します。読み取れないグローバル `mcp.json` は「壊れている」ではなく「読めない」と報告されます（CHANGELOG.md 83-91行）
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0122での変更)
- **Bot とサブエージェント**: Bot のワーカーセッションの実行中は Bot が作業中と表示されます。会議役（conductor）を閉じると管理するワーカーも閉じます。ネストしたサブエージェントの実行はルートチャットのサブエージェントパネルに表示され、そのトラストを引き継ぎます（CHANGELOG.md 92-101行）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0120-以降の変更) / [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- **スケジュール**: スケジュール実行のタブがエージェントのワークスペースで開きます。各ジョブは新しい20件の実行トランスクリプトだけを保持します。スケジュールからの `kirocrew snapshot --keep` が古いスナップショットを削除します（CHANGELOG.md 102-109行）
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md#v0122での変更)
- **セキュリティ**: 端末から起動されないゲートウェイ（サービスマネージャ経由など）はダッシュボードのサインインリンクをログに書きません（`kirocrew token` で取得）。デスクトップアプリのライブログはダッシュボードのトークンを記録しません。KAS は PowerShell のプロセス制御を自動承認から外します。読み取れないサインアウト・トークン更新の記録は上書きされず、安全側に失敗します（CHANGELOG.md 110-121行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0122での変更) / [03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md#v0122での変更)
- **承認とサンドボックス**: 各承認モードが、確認なしで実行するものを説明します。`max_memory_mb` が Node・GraalVM のツールの起動を止めなくなり、新しい opt-in の `max_address_space_mb` がその上限を設定します（CHANGELOG.md 122-129行）
  → 詳細は [03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md#max_memory_mb-と-max_address_space_mbv0121) / [01_features/09_security.md](../01_features/09_security.md#v0122での変更)
- **Gateway・インストール・doctor**: `kirocrew restart` は停止中のインストール済みサービスに対して実行を拒否します。使用中のポートの保持者が示されます。`kirocrew doctor` は選択中のバックエンドに kiro-cli または Claude のコンポーネントが無いと失敗し、任意の音声エクストラや ffmpeg が無くても失敗しなくなりました（CHANGELOG.md 130-142行）
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md#v0122での変更) / [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md#v0122での変更)
- **メモリ・Knowledge・artifact**: lessons ファイルの1行が読めなくても全 lesson が壊れません。メモリエントリの削除前に確認を求めます。SVG artifact は自分のスタイルを保ち、ダッシュボードを装飾し直しません（CHANGELOG.md 143-151行）
  → 詳細は [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md#v0120v0122での変更) / [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md#v0120v0122での変更) / [01_features/12_artifacts.md](../01_features/12_artifacts.md#v0122での変更)
- **チャネル**: Slack が1つの回答行を保ち、Teams が承認カードの下に回答を投稿します。Telegram が送信者ごとのメッセージを自分のターンに保ちます。WhatsApp が音声メモ・ステッカー・ビデオノートへの引用を数えます（CHANGELOG.md 152-161行）
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md#v0120-以降の変更)
- **リモート crew・Pod・Windows・デスクトップ・組み込み App**: リモート crew が全 pane ポートを転送する ssh 1行を示し、切れたトンネルを最長1時間再試行します。Windows で Gateway と spec の hooks がコンソールウィンドウなしで起動します。App ページはダッシュボード経由で読み込まれ、App の更新があなたの編集を保ちます（CHANGELOG.md 162-175行・186-190行）
  → 詳細は [03_deployment/02_windows.md](../03_deployment/02_windows.md#v0122での変更) / [01_features/10_apps.md](../01_features/10_apps.md#v0122での変更) / [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md#v0122での変更restartstopservice-install更新)
- **ダッシュボード・キーボード・言語**: ボタンのキーボードフォーカス保持、スクリーンリーダー向けの状態表明、翻訳の拡充など（CHANGELOG.md 176-185行）。個別の項目は転記しません

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG.md に開発者向け変更として区分された節はありません: 0件

### v0.12.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-11-05 |
| GitHub Release 公開日 | 2026-11-05 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.12.0>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0120---2026-11-05>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

v0.12.0 は機能追加を含む版です（CHANGELOG.md v0.12.0節 192-194行）。CHANGELOG.md の節には「**Before you upgrade**」節がありません。2系統の日付は一致しています。経由版 v0.12.0 のタグは commit `f315771` です。節の見出しに **Preview** と付く項目（Ultra Mode・Explore・Agent harness per Bot・Session Environments・Shared Crew・Remote dispatch）は、Settings > Developer > Feature Previews で有効にするプレビューです（CHANGELOG.md 312-322行）。

#### 利用者に影響する変更（C-L1/C-L2）

- **Mates が Bots に改称（Preview スイッチなし）**: すべての画面・プロンプト・言語で Mate が Bot という名前になり、Bots の行・`/members` ページ・コマンドバーの Bot の行が常に表示されます。Bot は専用のサイドバーフォルダとリポジトリごとの git worktree を持ちます。Bot のプロフィールカードの「Export as file」が `.kirobot` ファイルを書き出し、Bots > Import from file で読み込みます（従来の `.crewjam`・`.crewmate` も読み込めます）。Bot の作業台帳・承認の集約・復帰時のカッチアップカードも加わりました（CHANGELOG.md 194-206行）。識別子・設定キー・パスは mate／crewmate のままです
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#呼称-mate-から-bot-へv0120) / [01_features/09_security.md](../01_features/09_security.md#v0122での変更)
- **ブラウザのライブ操作**: エージェントがブラウザを使うと、チャットにライブ表示され、いつでも引き継げます。サインインシートは秘密情報をエージェントに見せずに入力します。Settings > Browser が使うブラウザ・ライブ表示・録画を制御し、従来のブラウザツールは廃止されました（CHANGELOG.md 208-212行）
  → 詳細は [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md#v0120-以降の変更)
- **ハーネスの追加**: Settings > Agent Harness に Strands と GitHub Copilot CLI が加わりました。KAS はあなたの Kiro Crew のサインインを使い、kiro-cli が無いときは Crew 組み込みのエンジンで動きます（CHANGELOG.md 214-218行）
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md#v0120-以降の変更)
- **Connections とサインイン**: Connections ページに Gmail・Google Drive・Calendar・Sheets・Docs・Slides の項目が加わります（自分の Google OAuth アプリを使います）。KAS では、Atlassian・Notion・Figma などのリモート MCP サインインがセッションをまたいで保持されます（`agent.kas_persist_mcp_sign_in` で無効化）。Add Skill・Add Server のダイアログは Popular リストから開きます（CHANGELOG.md 220-224行）
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#google-workspace-の接続v0120) / [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md#v0122での変更)
- **Bedrock Knowledge Base**: Capabilities > Knowledge > Sources の「Add Knowledge Base」で既存の Amazon Bedrock Knowledge Base を登録し、ライブで検索して Knowledge 検索に統合します（検索ごとに AWS が課金。ゲートウェイの所有者だけが追加でき、任意の `bedrock` エクストラが必要）（CHANGELOG.md 226-228行）
  → 詳細は [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md#bedrock-knowledge-base-ソースv0120)
- **Developer Mode の廃止と設定**: Developer Mode がなくなり、Settings > Developer は常に Feature Previews・Logs・System・Telemetry・Storage・Memory・Config・Debug tools・Archive を表示します。Feature Previews のスイッチは Gateway に保存されます。テーマ（Color-blind safe・Amethyst OLED）と Auto-compact threshold の Custom（5〜90%）も加わりました（CHANGELOG.md 230-234行）
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#developer-mode-の廃止と-mcp-management-の場所v0120) / [01_features/02_sessions.md](../01_features/02_sessions.md#preview-機能v0120)
- **チャット・サイドバー・ファイル・通知**: 送信済みの steer の取り消し、コードブロックの Wrap lines・Copy quote、HEIC 写真の添付、`/workflow ` メニュー、Cmd+O によるポップアウト、セッションメッセージのカード表示、サイドバーの Group by kind・Pin folder・interrupted sessions の一括 Resume、Files パネルへのアップロード、閉じているときのプッシュ通知、カスタムサウンドなど（CHANGELOG.md 236-270行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0120-以降の変更) / [01_features/02_sessions.md](../01_features/02_sessions.md#サイドバーセッションメニューv0120) / [01_features/02_sessions.md](../01_features/02_sessions.md#通知v0120)
- **Slack ほかのチャネル**: `slack.code_channels`（**既定オフ**。Slack のコードチャネル機能・更新したアプリマニフェスト・再インストールが必要）、Feishu の `/stop`（別名 `/cancel`）・`/help`、Discord の長い選択肢の全文回答（CHANGELOG.md 272-276行）
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md#v0120-以降の変更)
- **Hooks とエージェントの権限**: Kiro の hooks フォルダのファイルが KAS のターンで動き、終了コード 2 の pre-tool hook がツールをブロックします。除去された資格情報を所有者が Show・Copy・Hide でき、すべての表示が監査されます。`hooks.batch_write_guard`（**既定オフ**）が、同じ並列バッチ内の読み取りと組になった書き込みを拒否します（CHANGELOG.md 278-282行）
  → 詳細は [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md#hooksv0120) / [01_features/09_security.md](../01_features/09_security.md#除去された認証情報の表示v0120)
- **スケジュールと App**: 「N 回連続の失敗後に失敗メッセージを送る」（`kirocrew cron add --alert-after N`）、`--at` の「in 2 days」形式、`--project-path <dir>`、タイムゾーンの指定がないジョブが既定のタイムゾーン設定に従う変更、App を別ウィンドウで開く操作、チャットに手を伸ばす App（`+` メニュー・メッセージ操作・選択テキスト）（CHANGELOG.md 284-294行）
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [01_features/10_apps.md](../01_features/10_apps.md#v0122での変更)
- **デスクトップと CLI**: デスクトップアプリの「閉じた後もバックグラウンドで実行」を切れます。`kirocrew://chat?sid=<key>` と `kirocrew open` がセッションをデスクトップアプリで開きます。`kirocrew app update <name> --source <dir>`、`kirocrew knowledge stats`・`dedup` などの終了コード、ダッシュボードのビルドが失敗したときに再起動前に止まる更新が加わりました（CHANGELOG.md 296-306行）
  → 詳細は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md#v0122での変更) / [03_deployment/01_installation.md](../03_deployment/01_installation.md#v0122での変更)
- **プレビュー（Settings > Developer > Feature Previews。Preview）**: Ultra Mode（会議役が各タスクを専用のワーカーチャットに渡す）、Explore、Bot ごとのエージェントハーネス、Session Environments（`KIROCREW_DEV_MODE` も必要）、Shared Crew（所有者のみ。Gateway の再起動後に適用）、Remote dispatch（CHANGELOG.md 312-322行）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#preview-機能v0120) / [01_features/17_workflows.md](../01_features/17_workflows.md#v0120-以降の変更) / [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md#v0122での変更通知shared-crew) / [01_features/19_shared-crew.md](../01_features/19_shared-crew.md)
- **性能**: ダッシュボードが多数のセッションのストリーム中も応答し、最初のメッセージの開始が早まりました。エンティティグラフと上限付きのトランスクリプトキャッシュでメモリ使用が減りました（CHANGELOG.md 308-310行）

#### 既定値が変わったもの

`docs/system-specs/modules/config.md` の「Auto-adoption, and the line it does not cross」節の表（古い既定値を持つキーの一覧。`adopts` は保存済みの旧既定値を一度だけ書き換える行、`reports` は報告だけの行）で確認できた変更です。CHANGELOG.md の v0.12.0節の説明があるのは `agent.kas_persist_mcp_sign_in` だけで、他の2件は CHANGELOG.md と Release 本文に説明がありません。

- **`session.watchdog_rss_max_mb`**: 既定が 0（無効）から 4096 になりました（v0.11.1 までは 0。v0.11.2 タグの `config.md` 3023行は 0、v0.12.0 タグの `config.md` 3345行は 4096）。**CHANGELOG.md と Release 本文に説明はありません**（`config.md` 741行・3391行。v0.12.2）。同表の行は「1536 -> 4096」で、`reports`（報告だけで、保存済みの値は自動では書き換えない）の扱いです
- **`agent.kas_persist_mcp_sign_in`**: 既定が false から true になりました。変更はリモート MCP のサインイン保持で、CHANGELOG.md v0.12.0節 223行と v0.11.2 の Release 本文に説明があります（`config.md` 729行。同表で `adopts` の行です。一度限りの採用の後に `false` へ戻した値は無効化として保たれると、同行に書かれています）
- **Windows の `agent.sandbox_allow_unsandboxed_exec`**: Windows（Pod の外）で保存済みの `false` が一度だけ `true` に採用されます（`config.md` 730行の `adopts` の行。v0.12.0 タグの `config.md` 728行に記載。v0.11.2 タグの表には無い）。**CHANGELOG.md と Release 本文に説明はありません**

詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md#v0122での変更) / [04_reference/05_limits.md](../04_reference/05_limits.md) / [03_deployment/02_windows.md](../03_deployment/02_windows.md#v0122での変更) を参照してください。

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG.md に開発者向け変更として区分された節はありません: 0件

### v0.11.2

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-11-03 |
| GitHub Release 公開日 | 2026-11-04 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.11.2>
（参照: 2026-11-17 / commit `31ee6e4` / 版 v0.11.2）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/v0.11.2/CHANGELOG.md>（v0.11.2 タグ 5行 `## [0.11.2] - 2026-11-03`）
（参照: 2026-11-17 / commit `31ee6e4` / 版 v0.11.2）

v0.11.2 は v0.11.1 へのホットパッチです。**v0.12.0・v0.12.1・v0.12.2 の各タグの CHANGELOG.md に v0.11.2 の版節はありません**（版節があるのは v0.11.2 タグ自身の CHANGELOG.md だけです。本サイトが CHANGELOG の版節数として数える 19 版には含めません）。Release 本文と v0.11.2 タグの CHANGELOG.md の記述は「Notable fixes」だけで、「**Before you upgrade**」節はありません。2系統の日付は1日ずれています。

#### 利用者に影響する変更（C-L1/C-L2）

- **KAS と MCP サーバー**: 環境値やリモートヘッダを必要とする MCP サーバーが KAS で起動・接続します。Crew 自身のサーバーが先に起動するため、遅いサーバーの後ろでセッションが待たなくなりました。リモート MCP のサインインは既定でセッションをまたいで保持され、サーバー名を指定したときだけ提示されます（`agent.kas_persist_mcp_sign_in` の既定が false から true に変わったもの。下の「既定値が変わったもの」参照）。閉じたセッションの起動ファイルはシャットダウン時に削除されます
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0122での変更) / [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md#v0122でのmcp関連の変更)
- **KAS のエージェント spec**: 文字クラス・グループ・引用符付きの括弧で書かれた許可シェルコマンドが kiro-cli と同じように照合されます。長いルールは拒否されず分割されます。`use_subagent` がエンジンのサブエージェントツールをマウントします。spec の hooks が `KIRO_SESSION_ID` を受け取ります
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0122での変更) / [01_features/15_agent-backends.md](../01_features/15_agent-backends.md#v0120-以降の変更)
- **MCP 設定と起動**: 解析できないグローバル `mcp.json` は置き換えられず拒否されます。UTF-8 でないものは、他のサーバーを隠さずにスキップされます。`.EXE` で終わる Windows の絶対パスのコマンドが再び起動します。空の版を指定した `kirocrew kas remove` は全エンジンを削除せず拒否します
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0122での変更) / [03_deployment/02_windows.md](../03_deployment/02_windows.md#v0122での変更)

#### 既定値が変わったもの

- **`agent.kas_persist_mcp_sign_in`**: 既定が false から true になりました。v0.11.2 の Release 本文は「リモート MCP のサインインは既定で保持される」と書いています。Release 本文にキー名の記載はなく、既定値の変更は `config.md` の同表（v0.11.2 タグの 710行）に載っています

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG.md の版節としては区分がありません: 0件。Release 本文の「What's Changed」には PR が7件列挙されています（`chore(release)` 3件・`ci` 1件・`build(docker)` 1件・`fix(security)` 1件・`fix(mcp-gateway)` 1件）。`fix(security)` と `fix(mcp-gateway)` の2件は PR タイトルだけを確認しており、PR の内容は未確認です

### v0.11.1

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-10-31 |
| GitHub Release 公開日 | 2026-10-31 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.11.1>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0111---2026-10-31>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

v0.11.1 は v0.11.0 へのホットパッチです（CHANGELOG.md v0.11.1節 5-9行）。節は「Notable fixes」だけで、「**Before you upgrade**」節はありません。2系統の日付は一致しています。

#### 利用者に影響する変更（C-L1/C-L2）

- **メモリ**: メモリの読み取りが書き込みの後ろで待たなくなりました。メモリプールが混んでいるときは、ターンを待たせ続けずに再試行できるエラーで終わります。再起動後の最初の応答が早く始まります。別のプロセスがメモリデータベースを閉じても書き込みログが保持されるため、直近の記憶が失われなくなりました。起動時の prefetch でメモリインデックスが壊れることもなくなりました（CHANGELOG.md 13-19行）
  → 詳細は [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md#v0111での変更)
- **KAS エンジン**: エージェント仕様に従う動作が kiro-cli に近づきました（CHANGELOG.md 20-28行）。
  - 仕様が許可する組み込みツールは、Crew 自身の検査を通った後に自動承認されます
  - 仕様が許可するシェルコマンドをゲートで尊重し、既定で拒否する仕様ではそれ以外のコマンドを拒否します
  - 既定で拒否する仕様の許可パスの外へのファイル書き込みを拒否します
  - 仕様の hooks は終了コード 2 のときだけツールをブロックします（kiro-cli と同じ）
  - MCP サーバーには真偽値の env フラグが渡され、シークレットは渡されません
  - 相対パスのプロンプトファイルで `..` が使えます（kiro-cli と同じ）
  - 履歴が返らなかった再開済みセッションは、履歴を再生します
  - ウェブ検索はエンジンが期待する名前でマウントされます

  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md#v0111での変更) / [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0111での変更)
- **チャットと設定**: kiro-cli v3 の書き込みツールによるファイル変更がトランスクリプトに再び表示されます。バックグラウンドのツール承認ごとに ID が付くため、1つの回答で別の承認が決着しません。kiro-cli の読み取り専用のファイル検索は、安全性の検査の後に承認されます。無限大・非数の値を保存したワークフローの run が再び開きます。`config.local.json` が上書きする保存を Settings が拒否します。スケジュールの時刻ラベルが夏時間の切り替えをまたいでも壁時計の時を保ちます。ライブ crew log・Knowledge の取り込み・サブエージェントのイベントなどのバックグラウンド処理は、通知なしに止まらず最後まで実行されます（CHANGELOG.md 29-38行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更) / [01_features/17_workflows.md](../01_features/17_workflows.md#v0111での変更) / [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- **セキュリティ**: シェルリーダーが、オプションやリダイレクトの後ろに置かれた `-c` スクリプトを検出します。クラウドガードの人間専用アクションでは、すべてのエージェントプロセスがエージェントとして数えられます。`find -type f` や `od -tx1` などを curl のアップロードと誤認して拒否していた拒否ルールを削除しました。ローカルの判定モデルは、公表済みの勧告が修正された `filelock` をインストールします（CHANGELOG.md 39-44行）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0111での変更)
- **デスクトップと CLI**: ワンライナーと `install.sh` のインストーラは、既定で Crew 組み込みの KAS エンジンをダウンロードします（`--no-kas` で省略）。`kirocrew restart` は別の gateway が同じポートを使っているときにそれを知らせます。`kirocrew stop` と `kirocrew restart` は、デスクトップアプリが監督する gateway を拒否します。起動中にデスクトップアプリを終了しても gateway が残りません。Windows の復旧は、ネットワーク検査に失敗したとき諦める前に再試行します。iPhone のキーボードの上に新しいターミナルが留まります。Crew スタックの動作中アイコンの点滅と位置が改善しました。ホスト全体のメモリ不足 kill を1つのサンドボックス上限のせいにしなくなりました（CHANGELOG.md 45-54行）
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md#v0111での変更) / [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md#v0111での変更)

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG.md に開発者向け変更として区分された節はありません: 0件

### v0.11.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-10-24 |
| GitHub Release 公開日 | 2026-10-30 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.11.0>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0110---2026-10-24>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

> v0.11.0 の CHANGELOG.md には「**Before you upgrade**」節が**ありません**（v0.11.1 のファイルの行番号で 55-226行）。本サイトは破壊的変更として分類せず、既定値が変わった項目を明記します。
>
> **呼称の変更**: v0.11.0 で、画面上の「crewmate」が「**Mate**」の表記に変わりました（Mates ページ・名簿・ダイアログ・設定行・チャットヘッダー。CHANGELOG.md 88-89行）。公式ページには「crewmate」の表記が残るものがあります。v0.10.0 以前の節では「crewmate」と書きます。

#### 利用者に影響する変更（C-L1/C-L2）

- **既定のハーネスが KAS に変わりました**: 保存した選択のない新規インストールは KAS で始まり、一覧では Kiro CLI より前に並び、各ハーネスのロゴとともに「Kiro Agent」と表示されます。明示的に選んだ Kiro CLI は維持されます（CHANGELOG.md 149-153行）。デスクトップアプリは固定した KAS エンジンを同梱し、`install.sh` で取得でき、kiro-cli の同梱をやめて利用者自身のインストールを検出します。クレジット使用量は Crew のサインインから読み、エンジンの切り替えは Settings → Developer → Feature Previews に移りました（同 154-158行）。MCP サーバーの elicitation 要求に応答し、MCP の変更が稼働中のセッションにその場で反映されます。`agent.kas_persist_mcp_sign_in`（既定オフ）で、リモート MCP のサインインがセッションをまたいで保持されます（同 158-161行の「MCP on KAS」項。行範囲は 149-168行）。他のバックエンドでは、稼働中の pi のターンを steer でき、pi のメンバースレッドは Mate パネルを得て、opencode は稼働中のターンへのメッセージ追加を受け付けます。DeepSeek ハーネスの Side Chat は読み取り専用ツールを実行し、Kiro の Side Chat は認証情報のパスを拒否します。Opus 5.5・Sonnet 5.5・Fable 5.1・MiniMax のウィンドウが登録され、Usage タブは kiro-cli のトークン推定を表示しなくなりました
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md#v0111での変更) / [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0111での変更) / [03_deployment/01_installation.md](../03_deployment/01_installation.md#v0111での変更)

  > ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
  >
  > | 出典 | 記述 |
  > |------|------|
  > | CHANGELOG.md v0.11.0節（v0.11.1 のファイルの 149-153行） | 保存した選択のない新規インストールは KAS で始まる |
  > | 公式 Agent Backends ページ（Page updated 2026-10-12） | Kiro CLI を既定のバックエンドと記述 |
  >
  > 公式ページの更新日（2026-10-12）は、CHANGELOG.md の v0.11.0 の日付（2026-10-24）より前です。
- **Mate の新しい仕組み（Mate 2.0）**: 各 Mate が `~/.kiro/mates/agents/` の下に自分のエージェントファイルを持ちます。メモを残す conductor のチャットで利用者と話し、実作業は Profile に従いスキルを持つ worker セッションに任せます。既存の Mate は起動時に1度だけ移行され、変更点を知らせる通知が出ます。conductor はアーカイブ済みの worker にメッセージを送って復帰させられます。worker の報告は再起動後も Mate を起こします。Goals タブの Heartbeat check-in（オプトイン）は 30・60・120・240 分ごとに Mate を起こします。Profile は monitor の状態を示します。`.crewmate` ファイルから Mate を1つインポートできます。Mate は自分の Dashboard ページを作って着せ替えでき、適用で公開され、1回の呼び出しで戻せます。ページを PNG として見たり、進捗をチャットでなくページに置いたり、worker セッションを表示したり、週次レポートを印刷できるページとして送ったりもできます。**Mate 自身のプレビュー（既定オフ）**をオンにすると、worker に無いツールを探してカードで要求できます。チャットを開き直すと最後に読んだメッセージに着地し、古い履歴はスクロールして読み込まれます。メッセージは実行中のターンに steer され、Mate の DM は通知を出します（CHANGELOG.md 65-89行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更) / [01_features/02_sessions.md](../01_features/02_sessions.md#v0111での変更) / [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- **チャットの停止・フォーク・読みやすさ**: コンポーザの Escape で実行中のターンを止められます。返信のストリーミング中に選んだモデルはターンの境界で有効になり、失敗しなくなりました。Optimize prompt はターン実行中にも使え、キャンセルできます。Tail-only Fork をオンにすると、メッセージのメニューに「Fork with later messages only」と「Fork with earlier messages」が加わります。右クリックメニューに「Open link in new tab」が加わり、コンポーザでは Tab・Shift+Tab でリスト行をインデント・解除できます。エージェントが lesson を保存した行が出て Review lessons にリンクし、画像の読み取りはサムネイルを示し、同じファイルへの連続した編集は1行にまとまり、会話途中のセッションリセットはすべて印が付き、compaction で切れた返信は続きます。Settings → Chat → Sessions でサイドバーのセッションを専用のタブに開け、Settings → Chat → Side panel に Keep Side Panel Open と Pin Summary in Side Panel が加わります。Git タブはチャットが触るすべてのリポジトリを列挙し、ファイルツリーが切り詰めたフォルダは専用タブで開き、artifacts のコードブロックは行を指すコメントを受け、Mate のサイドパネル文書はインラインコメントを受けます（CHANGELOG.md 90-110行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更) / [01_features/12_artifacts.md](../01_features/12_artifacts.md#v0111での変更)
- **サイドバー・検索・通知**: 固定されていない行の間にセッションをドロップすると並び順が Manual に切り替わり、Undo 付きの「Sorted by hand」が出ます。Alt+Up・Alt+Down でフォーカス行を動かせます。並び順と選択は gateway に保存されるため、どのブラウザも同じ一覧を示します。サイドバーの Broadcast message は複数のセッションへ1通を送ります。Settings → Chat で New Chat の Default Sidebar Folder を指定できます。検索は `title:` 接頭辞でタイトルに限定でき、中国語のクエリは1文字ずつでなく単語に分割されます。固定した行の帯は、タグのフィルタで一覧を絞っている間ラベルが付きます。通知は送信者ごとに積み重なりグループ単位で消え、エージェントが公開した通知は元のセッションへリンクし、Fix with Crew は通知を事前入力した新しいチャットを開きます（CHANGELOG.md 111-125行）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0111での変更)
- **スケジュールとコマンドライン**: Schedule のジョブフォームで、実行時間の上限と自動停止の上限（0 は無制限）をジョブごとに設定できます。失敗のバックオフ中であることがボードに出ます。「Runs as」で Custom agent か Mate を選べます。`app.json` の cron は `strict_schedule` で分の頭に起動できます。`kirocrew spawn run` は `--model`・`--agent`・`--crew` を、エージェントの作成・更新コマンドは `--model` を、`kirocrew cron add` と `update` は `--auto-pause-after` を受け取ります。チャットの権限プロンプトは入力した返答を受け付け、`spawn_run` のタスクは短いラベルを持てます（CHANGELOG.md 126-138行）
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md#v0111での変更)
- **音声とテーマ**: Text-to-Speech の言語を設定で選べます。Settings → Voice → Fine-tuning で、利用者が意図して止めたときに音声入力を送れます。音声設定は選んだプロバイダについて「Is my audio kept?」に答えます。gateway ホストで読み上げられない場合、Read aloud は利用者の端末で読み上げます。組み込みテーマに Nu Disco が加わり、Create Theme ダイアログに Paste CSS タブが加わります（CHANGELOG.md 139-148行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更)
- **リモートセッション・App・スキル**: チャットのワークスペースを Coder のワークスペース上で動かせます（エージェントエンジンは gateway に残ります）。Bitbucket Server のプルリクエストを `dashboard.bitbucket_server_hosts` で読み、Azure DevOps の監視は編集されたレビューコメントで起きます。初回起動と Settings のインポートで Amazon Quick の設定を読めます。インストール済み App は新版の公開を知り、外部レジストリの App はストアが更新を案内し、ChatEmbed のホストはチャットの一部を隠して停止ボタンを出せ、インストール同意ゲートはコミュニティレジストリのレビュー階層を示します。組み込みの `living-ui` スキルは、ウィジェットと Dashboard ページでの動き・フォーカス・読み出しのあり方を教えます（CHANGELOG.md 169-184行）
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md) / [01_features/10_apps.md](../01_features/10_apps.md#v0111での変更) / [01_features/14_migration-import.md](../01_features/14_migration-import.md) / [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md#v0111での変更) / [01_features/17_workflows.md](../01_features/17_workflows.md#v0111での変更)
- **軽さと速さ**: ストリーミング中の返信は最後の段落だけを再解析します。バックグラウンドのセッションはフレームごとに1回ページへ通知します。新しいチャットのメモリ検索はセッション起動と並行します。ブラウジングが未設定のときはプロンプトから Browser 節を外し、ターンが使えないスキルは注入しません。Crew 自身の MCP サーバーは起動時の読み込みが軽くなり、コールド検索は採点を1回で共有します（CHANGELOG.md 185-194行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更) / [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md#v0111での変更)
- **Notable fixes**: チャット・セッション、チャネル（Slack・Telegram・Weixin）、スケジュール、デスクトップと更新、セキュリティとアクセスの5分野の修正が列挙されています（CHANGELOG.md 195-226行）。主なもの: システム全体の呼び出しホットキーは新規インストールでオプトインになりました（既定値が変わりました）。シェル展開がクラウドメタデータの拒否をすり抜けなくなり、ルートやホームの `rm -rf` はよく使われる書き方でも拒否されます。リモート MCP のプローブ URL は SSRF の検査を受け、CLI は gateway のピアを確認してからローカルのシークレットを送り、owner ゲートはセッション履歴・Knowledge の読み取り・タスク操作に及び、Mate の記録は gateway 専用のディレクトリに置かれ、各ハーネス自身の権限ファイルは書き込み保護されます。分割された AWS キーペアやストリーム途中で切れたリンクは1つのまとまりとして秘匿され、certifi は勧告に合わせて更新されました
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0111での変更) / [01_features/11_interfaces.md](../01_features/11_interfaces.md#v0111での変更) / [03_deployment/01_installation.md](../03_deployment/01_installation.md#v0111での変更)

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG.md に開発者向け変更として区分された節はありません: 0件

### v0.10.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-10-15 |
| GitHub Release 公開日 | 2026-10-25 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.10.0>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md#0100---2026-10-15>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

> v0.10.0 の CHANGELOG.md には「**Before you upgrade**」節が**ありません**（v0.11.1 のファイルの行番号で 227-405行）。本サイトは破壊的変更として分類せず、既定値が変わった項目を明記します。本節の「crewmate」は v0.10.0 当時の呼称で、v0.11.0 から画面上は「Mate」に変わりました。

#### 利用者に影響する変更（C-L1/C-L2）

- **crewmate が利用者と計画を立てる（Preview）**: Settings → Developer → Feature Previews → Crewmates をオンにすると、Crewmates ページの初回表示で最初の crewmate「Mate」が開き、crewmate の役割を説明して名前を付けさせます。New crewmate は、チャットの上の窓に1枚のカードとして開きます。crewmate はマイルストーンを紐づけた目標を持ち、check-in とレポートをカードで提案します。変更はカードで提案され、利用者が承認します。自分の名前と説明をチャットから更新でき、作成時に専用のワークスペースを得ます（CHANGELOG.md 234-246行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更) / [01_features/02_sessions.md](../01_features/02_sessions.md#v0111での変更)
- **Dashboard が Preview を外れました**: Dashboard タブに Feature Preview が不要になり、メインセッションのサイドパネルが専用の dashboard を示します。「Automatic cards for all sessions」は Settings → Developer の独立したカードに移り、**既定はオフのまま**です。crewmate は `dashboard` スキルで自分のページを作り、利用者が Dashboard タブで保持か破棄を選びます。`~/.kiro/crew/panel-templates/` に置いたページが同梱ページと並んで提示され、conductor は board で開き、組み込みページは UI 言語に従います（CHANGELOG.md 247-260行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更) / [01_features/12_artifacts.md](../01_features/12_artifacts.md#v0111での変更)
- **リードと引き継ぎ**: 既定のエージェントとして `kirocrew-team-lead` が同梱され、目標を作業項目に分け、項目ごとにセッションを開き、小さなものは自分で行います。`spawn_run` はタスクごとにバックエンドを取り、Subagents カードはサブエージェントのツール呼び出しをすべて列挙します。エージェントの質問カードは利用者の回答を待ち、回答をエージェントへ返します（利用者の名前のメッセージとしては送られません）（CHANGELOG.md 261-270行）
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [01_features/15_agent-backends.md](../01_features/15_agent-backends.md)
- **チャットの移動**: 返信の右クリックメニューに Copy as rich text（Outlook や Word に見出し・リスト・表を保って貼れる）が加わりました。Alt+Up・Alt+Down で開いているチャットのプロンプトを移動でき、エージェントが名指したファイルは返信の下に Open file チップで出ます。実行中のターンは直近5行の活動だけを示し、Settings → Chat → Transcript → Tool calls start expanded でツール行を開いたままにでき、セッションメニューの Export as readable Markdown は人が読めるトランスクリプトを保存します（CHANGELOG.md 271-283行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更)
- **ターンを終える**: Settings → Chat → Advanced → Turn Time Limit (seconds) でターンの実行時間を設定でき、タイムアウトのカードで1つのセッションだけ別の上限で動かせます。モデルプロバイダへの短いネットワーク断は待って越えます。満杯で続けられない会話は、再試行を繰り返さず新しいセッションを提案します（CHANGELOG.md 284-293行）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0111での変更)
- **各バックエンドの強化**: Claude Code と goose のターン中に送ったメッセージはそのターンへ steer されます。reasoning effort の操作が goose と opencode に届き、手動の `/compact` が KAS と pi で動きます。Settings → Agent Harness → Use the built-in KAS engine（**既定オフ**）は、このリリースに固定したエンジンビルドから KAS をインストールして動かすため、KAS に kiro-cli のインストールが不要になります。Side Chat は Claude Code・goose・KAS で読み取り専用ツールを実行し、pi のセッションは Crew の MCP サーバーを得ます（CHANGELOG.md 294-304行）
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md)
- **サイドバー**: フィルタメニューに Filter by model が加わり（モデルごとのセッション数と Hide sessions on these models 行）、動作中のセッション名の前に脈動する点が付き、crew のグループヘッダーは承認待ち・回答待ち・動作中のチャット数を数えます。crew 自身のフォルダは crew グループ内に出て、Settings → Chat → Sessions → Show Full Titles While Scrolling は長いタイトルを読める状態に保ちます（CHANGELOG.md 305-315行）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md#v0111での変更)
- **設定（プロキシ・プロファイル・信頼）**: `agent.env` はすべてのエージェントプロセスに `HTTPS_PROXY` や `NODE_EXTRA_CA_CERTS` などの変数を設定します。`aws.project_profiles` はプロジェクトフォルダに対応づけた AWS プロファイルでセッションを始めます。チャットの承認プロンプトに、このコマンド、または同種のすべてのコマンドを1時間または当日の残りだけ信頼する選択肢が加わります。`dashboard.github_hosts` で GitHub Enterprise ホストを追加でき、チャネルトークンは `secret://` 参照を受けて新しいものを vault に保存し、`agent.model_context_tokens` はモデルが提供されるコンテキストウィンドウを宣言します（CHANGELOG.md 316-329行）
  → 詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md#v0111での変更) / [01_features/09_security.md](../01_features/09_security.md#v0111での変更)
- **メモリの制御**: `kirocrew memory forget` でメモリを削除でき、Memory ページは各 lesson の由来を示します。`memory.writes_enabled` と `memory.lesson_extraction_enabled` でメモリの書き込みと lesson 抽出を止められます。Settings → Import / Export の Export memory only・Import memory only でメモリだけを移せ、crew config のエクスポートはシークレットを置き換えたエージェントテンプレートを含められます（CHANGELOG.md 330-340行）
  → 詳細は [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md#v0111での変更) / [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md#v0111での変更)
- **リモート crew**: `cloud.json` の `microvm` ブロックで、AWS Lambda MicroVM（秒課金）上で crew を動かすレーンを追加できます。既定の寿命は1時間で、その後はホームが消えます。Remote Crew 行と crew ウィンドウのヘッダーは、古いビルドで動く crew を示して更新を案内し、owner は1つのリモート crew を無効にできます（CHANGELOG.md 341-349行）
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)
- **Usage・音声・サウンド**: Usage タブの Overview に、チャネル・エージェント・モデル・週で積み上げる Spend over time (credits) チャートが加わり、Developer → Telemetry は全カードで1つの時間窓を使います。`stt.transcribe_languages` は Amazon Transcribe に1ストリーム内で2〜5言語を検出させます。音声入力が自動で止まると音が鳴り、返信の読み上げ中はコンポーザの上に Stop reading のバーが出ます。Settings → Notifications → Custom sounds は名前付きの音を保存前に試せ、crewmate の通知にはアバターが付きます（CHANGELOG.md 350-361行）
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md) / [01_features/03_chat.md](../01_features/03_chat.md#v0111での変更)
- **Issue Radar**: 自分のプルリクエストの CI 失敗を通知でき（CI runs タブとリポジトリごとのスイッチ）、GitLab のグループを追うとサブグループを含むすべてのレビュー依頼が届きます（CHANGELOG.md 362-368行）
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md#v0111での変更)
- **軽さと速さ**: 埋め込みモデルは1時間アイドルでアンロードされ（`memory.embedding_idle_evict_secs`）、コアの多いホストで gateway が保持するメモリが減ります。Knowledge 検索は約5分の1の時間で返り、長いセッションは全メッセージを再検査せずに描画されます。Crew 自身の MCP サーバーは起動が速く、終わったツールにすぐ応答します（CHANGELOG.md 369-378行）
  → 詳細は [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md#v0111での変更) / [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md#v0111での変更)
- **Notable fixes**: チャット・セッション、チャネル、スケジュール、Windows、セキュリティとアクセスの5分野の修正が列挙されています（CHANGELOG.md 379-405行）。主なもの: git は読み取り専用のシェルコマンドとして自動承認されなくなりました。プログラムへの信頼付与は書き込みリダイレクトを含まなくなりました。デスクトップアプリはダッシュボードのトークンをログに出さず、gateway は切れた署名鍵で起動を拒否し、webapp のプレビューは `unsafe-eval` なしで動きます。Slack・Telegram・Discord は切断後に返信を二重投稿せず、1回限りの cron は失敗・タイムアウト・キャンセルでも保持されて保留されます
  → 詳細は [01_features/09_security.md](../01_features/09_security.md#v0111での変更) / [01_features/11_interfaces.md](../01_features/11_interfaces.md#v0111での変更) / [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [03_deployment/02_windows.md](../03_deployment/02_windows.md#v0111での変更)

#### 開発者向け変更（C-L3・件数のみ）

- CHANGELOG.md に開発者向け変更として区分された節はありません: 0件

### v0.9.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-10-09 |
| GitHub Release 公開日 | 2026-10-16 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.9.0>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

> v0.9.0 の CHANGELOG.md・Release 本文には「**Before you upgrade**」節が**ありません**。本サイトは破壊的変更として分類せず、既定値が変わった項目を下に分けて示します。Release 本文は CHANGELOG.md の版節全文に PR 一覧（What's Changed）を付けたものです。

#### 既定値・名称が変わったもの（一次情報で確認したもの）

- **新規インストールの Response Verbosity が Answer only**（既存の設定は保存済みのレベルを維持）。**Ultra レベルは廃止**されました（CHANGELOG.md v0.9.0節 154-156行）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md)
- **半透明パネルは opt-in**（Settings → Display → View → Translucent panels。既定は不透明のカード）
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md)
- **Agent Capabilities が Customize に改称**（CHANGELOG.md v0.9.0節 150-152行）。公式の一部ページは「Agent Capabilities」のままで、出典間で表記が異なります
  → 詳細は [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md)
- **`session.watchdog_rss_max_mb` の既定が 0（無効）に戻りました**（v0.7.0〜v0.8.0 は 1536）。CHANGELOG.md と Release 本文に説明はありません（`config.md` 634行・仕様書で確認）。**v0.12.0 以降の既定は 4096 です**（[v0.12.0 の「既定値が変わったもの」](#v0120)参照）
  → 詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)

#### 新機能・変更（利用者に影響するもの・抜粋）

- **crewmate が一目で分かる** — Crewmates ページで開くと目標・完了・実行中・待機中・次の一手を示すカード、プロフィールカード（Permission・Model・Reasoning effort・Schedules・Sessions）、ヘッダーの切り替え
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md) / [01_features/03_chat.md](../01_features/03_chat.md)
- **crewmate ごとのダッシュボード（Preview）** — Settings → Developer → Feature Previews → Dynamic Dashboard をオンにすると、Dashboard タブに12種の出荷済みページから選べます。数値は crew log から読み、未計測の値は 0 ではなくダッシュで表示されます
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md) / [01_features/12_artifacts.md](../01_features/12_artifacts.md)
- **リモート crew を生きた窓として開く（Preview）** — Settings → Developer → Feature Previews → Remote crew sessions。相手の transcript・実行状態・承認待ちを窓として開き、このマシンには保存しません。旧 turn relay は廃止され、relay で動いたチャットは読み取り専用です
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md) / [01_features/02_sessions.md](../01_features/02_sessions.md)
- **コンポーザ** — コンテキストウィンドウの警告、Style Markdown While Typing（既定オフ・beta）、Files タブからのドラッグ、Cmd/Ctrl+Up で直前のメッセージを編集、`! <command>` でシェルコマンドをレビューして実行
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md)
- **メッセージ操作** — Quote、表の Widen、Side Chat の Add to main chat
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md)
- **サイドバー** — 状態別の非表示と Pause all filters、Clean up empty folders、Regenerate title、Mark sessions unread only when they need you
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md)
- **チャネル** — Slack でダッシュボードの新規セッションを bot との DM のスレッドに自動で結び付け（`slack.auto_link_sessions`・既定オフ）、Telegram の forum topic と `TELEGRAM_API_BASE_URL`、Telegram・Teams のターン中メッセージは steer またはキュー
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md)
- **Usage** — Kiro の推定トークン、クレジットがいつ尽きるかの見積り、サブエージェントと cron のクレジット表示
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)
- **スケジュール・メモリ・CLI** — 失敗した実行を Ask the agent でチャットへ渡す、保存済みメモリの Restore、`kirocrew memory create-store`、`kirocrew cron add --managed-by`、`kirocrew cloud launch --ami/--extra-packages`、Import / Export に永続チャット履歴
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md) / [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)
- **デスクトップ・ターミナル・音声** — ターミナルのカーソル形状と Ctrl+`、画像のコピー、PowerPoint のスライド表示、音声入力の語彙
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md)
- **セキュリティ** — データホームのファイルは `0600`・ディレクトリは `0700`、組み込み App の書き込みルートは dashboard owner のみ、信頼できないチェックアウトの agent spec の hooks はターンループに届かない、ホスト側 git の git hooks は無効。あわせて、既知のギャップの8点目（Design Critique の capture browser の DNS rebinding）が `security-deep-dive.md` に追加されています（CHANGELOG.md に記述なし）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md) / [03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md)

### v0.8.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-10-08 |
| GitHub Release 公開日 | 2026-10-09 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.8.0>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

> **日付の注記**: 上の CHANGELOG.md の日付は v0.9.0 タグのファイル（187行目）の値です。同じ `[0.8.0]` 節の日付は v0.8.0 タグのファイル（5行目）では 2026-09-27 で、節の本文は変わっていません。日付が変わった理由は一次情報に書かれていません。本サイトは裁定せず、両方を示します。
>
> v0.8.0 の CHANGELOG.md・Release 本文には「**Before you upgrade**」節が**ありません**。本サイトは破壊的変更として分類せず、既定値が変わった項目を下に分けて示します。

#### 既定値が変わったもの（一次情報で確認したもの）

- **crew log が既定で記録される**（`KIROCREW_CREW_LOG=0` で無効。v0.7.x は既定オフ）。会話を削除すると crew log も削除され、セッション ledger・conductor の作業ボード・Issue Radar の crew ledger が新規インストールで動きます
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md) / [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)
- **所有者が書いた自動承認リストが保持される**（`mcp.honour_auto_approve`・既定 `true`・変更に再起動が必要）。リストのツールは承認カードと Crew のツールゲートを飛ばします
  → 詳細は [01_features/09_security.md](../01_features/09_security.md) / [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md)
- **サブエージェントの起動に要求する空きメモリが 4.5 GB から、起動後に 2 GB 残る場合へ**（`agent.spawn_min_memory_gb` の既定 2.0。`config.md` は旧既定を 4.0 と記述）
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- **単一タスクの委任に理由を要求する拒否がなくなりました**（CHANGELOG.md v0.8.0節）。公式 Subagents ページは拒否すると記述したままで、出典間で食い違います
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- **`agent.max_subagents` 0（自動）・`agent.subagent_auto_max` 32 に `config.md` が一致**（v0.7.2 の `config.md` は 3 と 16 で、`subagent.md` と食い違っていた）
  → 詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)

#### 新機能・変更（利用者に影響するもの・抜粋）

- **監視ループが必要なときだけ起こす** — wake judge（Quiet check-ins）、レビューやコメントでも起床、マージ・クローズで終了、`monitoring.max_runtime_secs`
  → 詳細は [01_features/17_workflows.md](../01_features/17_workflows.md)
- **デスクトップアプリが Kiro CLI を同梱**（macOS・Linux・Windows）。サインイン後すぐ動きます
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md)
- **認証情報の秘匿化が読める** — 除去された認証情報のカード、ブロックされたリンクの Open once／Allow for this host／Inspect、ファイル表示の秘匿化トグル（既定オン）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)
- **厳格なサンドボックス層** — `agent.sandbox` に `strict`。承認の再検査（approval floor）、設定ファイルの書き換え禁止
  → 詳細は [01_features/09_security.md](../01_features/09_security.md) / [03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md)
- **チャットの設定と操作** — Message Font Size、ターンのミニマップ（スクラブ・位置選択）、Chat 設定を名前付きグループに整理
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md)
- **フォルダとタグ** — フォルダごとの追加 steering ディレクトリ、フォルダの並び順、conductor ビュー、タグごとの Agent permissions、`dashboard.title_refresh_every_turns`
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md) / [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md)
- **Agent templates タブと crewmate の表示名** — テンプレートの作成・複製・編集、Chat with this template／Enroll as crewmate
  → 詳細は [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md)
- **チームと Decisions (Jev)（Preview）** — Crew Members preview の teams、Quiet check-ins、Auto (Jev)
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md) / [01_features/17_workflows.md](../01_features/17_workflows.md)
- **メモリを切り替えられる** — `memory.persistence_enabled`・`memory.inject_memory`・`memory.inject_lessons`・`memory.inject_activity`
  → 詳細は [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md)
- **App・MCP** — MCP App からチャットへメッセージを送る、共有 MCP バックエンドの Stub レビュー（Developer Mode）、WeCom のファイル送信、Code Review Sage の Requests タブ、Tool Search（kiro-cli 2.27.0 以上）
  （管理対象サーバに `kirocrew-debug` が加わっていますが、CHANGELOG.md に記述はありません。`architecture/mcp.md` と `docs/reference/debug/README.md` で確認した内容は、下記リンク先に記載しています）
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md) / [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md) / [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md)
- **DeepSeek Harness（Preview・Developer Mode）と hooks の作成** — Agent Backends の選択肢が8種に。Hooks ページで Kiro Agent の11トリガーのフックを書けます
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md) / [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md)
- **リモート crew** — EC2 のサブネット指定、crew の連鎖（2ホップまで）、Fargate レーンの `internal_only`（既定 `false`・サンドボックスなしで動く宣言）
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)
- **コマンドライン** — `kirocrew cron add` が script・command・ワンショットを含むすべてのジョブを登録、`kirocrew doctor` がスキルのずれを報告、Browser パネルが追加ポート転送なしでトンネル越しに動作
  → 詳細は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md) / [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md)

### v0.7.2

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-09-28 |
| GitHub Release 公開日 | 2026-09-29 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.7.2>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）

CHANGELOG.md と Release 本文はともに「**A small fix.**」の1文だけで、内容を説明していません（Release 本文の PR 一覧は「drop the rc suffix for the 0.7.2 stable cut」の1件）。

> **仕様書側の差分（本サイトの実測）**: v0.7.1 タグと v0.7.2 タグの `docs/` の差分は `modules/messaging.md`・`modules/security.md`・`modules/subagent.md` の3ファイルです。内容は、オペレーターとして信頼されないチャネル送信者のターンをツールを持たないエージェント `kirocrew-guest` で動かすこと、および Subagent の run 操作（steer・status・retry など）を起点セッションに限定すること（範囲外は 404 `task_scope_denied`）です。これらが v0.7.2 の変更であると CHANGELOG/Release は述べていません。
>  → 詳細は [01_features/09_security.md](../01_features/09_security.md) / [01_features/06_autonomy.md](../01_features/06_autonomy.md)

### v0.7.1

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-09-24 |
| GitHub Release 公開日 | 2026-09-25 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.7.1>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）

ダッシュボードの遅さ2点（チャット開始が遅い・チャット間の移動が遅い）に対するホットパッチです（CHANGELOG.md 9-26行）。

- **セッションとサブエージェント**: エージェントバックエンド用に公開するエージェント単位のビューファイルを、実行中のセッションが保持しなくなった時点で回収するようになりました。数千件まで増えたホストでは新しいチャットとバックグラウンドのサブエージェントが最初の応答まで数秒待ち、さらに増えるとエージェントを読み込めずチャットが開始できなくなっていました。掃除は次にセッションを開いたときに自動で行われます
- **チャットペイン**: タブ切り替えでダッシュボードが止まらなくなりました。再接続するペインは表示する行だけを要求し、読み直したメッセージは計算済みの秘匿化（redaction）結果を再利用します

### v0.7.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-09-15 |
| GitHub Release 公開日 | 2026-09-24 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.7.0>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）

> v0.7.0 の CHANGELOG.md・Release 本文には「**Before you upgrade**」節が**ありません**。本サイトは破壊的変更として分類せず、既定値が変わった項目を下に分けて示します。Release 本文は CHANGELOG.md の版節全文に PR 一覧（What's Changed）を付けたものです。

#### 既定値が変わったもの（一次情報で確認したもの）

- **`agent.subagent_max_turns` の既定が 100 → 1000**（`config.md` 407・1849行）。キー未設定なら更新後も自動で1000に従い、保存済みの値は保持されます
  → 詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)
- **`skills.lazy_load` の既定が true**（v0.6.0 の仕様書は false）。スキル本文を一括注入せず、短い索引と `skill_search` で見つける方式です
  → 詳細は [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md)
- **リポジトリのコンテキストバジェット（`_CONTEXT_BUDGET_BASE`）が固定 33,000 文字**（v0.6.0 は 165,000 文字）。公式 memory ページは変わっておらず、出典間で食い違います
  → 詳細は [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md) / [04_reference/05_limits.md](../04_reference/05_limits.md)
- **Windows で委譲できるサンドボックスがない経路が既定で非サンドボックス実行**（`windows-install.md`。v0.6.0 は fail closed）。公式ページ・README は fail-closed と記述しており、出典間で食い違います。CHANGELOG はこの変更に触れていません
  → 詳細は [03_deployment/02_windows.md](../03_deployment/02_windows.md)
- **Windows・Linux の「設定を開く」ショートカットが `Alt+,`**（macOS は `Cmd+,` のまま）
- **`session.watchdog_rss_max_mb` の既定が 1536 MiB**（v0.6.0 は 0＝無効）
  → 詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)

#### 新機能・変更（利用者に影響するもの・抜粋）

- **設定が再起動なしで反映** — `config.json` の保存や Settings の変更がほぼすべて実行中の Gateway に即時反映されます
- **更新チェックが12時間ごと** — 自動適用は新しいターンを止め、進行中の作業が終わるまで待ちます。必要な Python を満たさないソース更新はチェックアウトを動かす前に拒否します
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md)
- **キューに入った作業が再起動を越えて残る** — サブエージェント・TaskRunner のステップ・workflow 呼び出しが永続キューに入り、並行数はホストの実際の空きに合わせて変わります。`spawn_run` は理由のない単独タスクを拒否します
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [01_features/17_workflows.md](../01_features/17_workflows.md)
- **チャット** — ターンのミニマップ、Steer/Queue の既定の選択、Default Memory Mode、Text Link Patterns、Side Chat の `/btw` と読み取り専用ツール、`/sessions` ページ、セッションのファイル書き出し・取り込み
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md) / [01_features/02_sessions.md](../01_features/02_sessions.md)
- **Jev がターンごとにモデルを選ぶ（Preview）** — Settings → Developer → Feature Previews の Decisions (Jev) をオンにし、`decisions.model_route` で対応付けます。`capabilities.decisions` でプレビュー全体を無効化できます
  → 詳細は [01_features/03_chat.md](../01_features/03_chat.md)
- **エージェントバックエンドの追加（Preview・Developer Mode 前提）** — OpenCode・Pi・goose が選択肢に加わりました。Pi のセッションは Kiro Crew 自身の MCP ツールを持ちません
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md)
- **チャネル** — 任意のファイル種別の添付（最大50MB）、再起動中に届いたメッセージへの通知、Slack の `update_message` ツール。Settings → Channels は Messaging Channels に改称
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md)
- **PR の監視が GitHub 以外にも対応** — GitLab・Bitbucket Cloud・Azure DevOps Services。監視ループは種類を問わず停止・確認できます
  → 詳細は [01_features/17_workflows.md](../01_features/17_workflows.md)
- **Windows** — 隔離 pod が Task Scheduler 経由で動作（`pod api` を除く）、デスクトップ版 Gateway のコールドスタートが約4倍速く、TLS 検査プロキシの背後でもターンが動作
  → 詳細は [03_deployment/02_windows.md](../03_deployment/02_windows.md)
- **セキュリティ** — 資格情報スキャナが止めたファイル配信の承認（`kirocrew file-delivery approve`）、同意による SSH agent forwarding（既定オフ）、ポリシーが読めない場合の fail closed、既知のギャップに7点目（同一ユーザーによるランチャの自己汚染は受容・非防御）
  → 詳細は [01_features/09_security.md](../01_features/09_security.md) / [03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md)
- **エージェントとスキル** — 親テンプレートからの継承、Markdown 1ファイルのエージェント、リポジトリからのスキル取り込み、lesson の `applies`（`always`／`on_topic`）
  → 詳細は [01_features/07_agents-skills-steering.md](../01_features/07_agents-skills-steering.md) / [01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md)
- **Knowledge** — C#・Kotlin・Swift・Scala の取り込み、検索のスコープ指定、`kirocrew knowledge stats`
  → 詳細は [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md)
- **Apps** — `kirocrew app import` による他ハーネスのプラグイン取り込み（パッケージ内のコードは実行しない）、App によるセッション操作（App ごとに既定オフ）、ソース別のストア表示
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md)
- **Cron** — Minimal context トグル、`cron-cost-optimize` スキル
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- **Remote crews** — 接続方式に Fargate が加わりました（AWS CLI と Session Manager plugin が必要）
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)
- **インストーラ** — 事前ビルドの wheel のみを使い、ない場合は理由を表示して止まります（`KIROCREW_ALLOW_SOURCE_BUILDS=1` で従来動作）
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md)

#### Notable fixes

チャット・モバイル・セキュリティ・承認・MCP・メッセージング・Windows/macOS など22分野の修正が列挙されています（CHANGELOG.md 485-675行）。本サイトの既存記述と矛盾するものは各ページに反映しました。

### v0.6.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-09-05 |
| GitHub Release 公開日 | 2026-09-11 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.6.0>
（参照: 2026-09-13 / commit `8575209` / 版 v0.6.0）

#### Before you upgrade（破壊的変更・4件）

- **Python 3.12 が下限**になりました。3.10・3.11 のホストはインストール・更新の前に上げる必要があります。システムのパッケージマネージャに 3.12 がない場合は、各インストーラが自分で 3.12 を用意します
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md)
- **インストーラが自前の Python を持ち込む**ようになりました。`curl -fsSL https://download.crew.kiro.dev/cli.sh | sh` はシステムの Python ではなく**ピン留めされた CPython** を用意します。意図してシステム側に対してビルドする場合は `--system-python` を渡します
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md)
- **コマンドゲートがコマンド文字列を読んで credential パスを塞ぐ方式をやめました**。今後は**サンドボックスの bind mask が境界**です。この文字列ゲートに依存していた場合は、`config.json` の `agent.sandbox` が `off` になっていないか確認が必要です
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)
- **無人の auto-run plan が2時間で停止**します。`config.json` の `orchestrator.max_plan_duration_seconds` で引き上げるか、`0` で上限を外します。**stage-gated な plan は打ち切られません**
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md) / [04_reference/05_limits.md](../04_reference/05_limits.md)

#### 新機能（利用者に影響するもの・抜粋）

- **ハーネスの選択（Preview）** — Claude Code・Codex・KAS を選べます。Settings → Developer で Developer Mode をオン（既定オフ）にしてから Developer → Agent Backend で選択します。**Claude 自身の設定で事前承認されたツール呼び出しは Crew の承認パスに到達せず、拒否ルールと監査ログがその呼び出しを見ません**
  → 詳細は [01_features/15_agent-backends.md](../01_features/15_agent-backends.md)
- **Remote crews（Preview）** — `instances.enabled` で、接続済みの別 crew 上でチャットを実行できます。別所で動くセッションには server badge と crew 名が付きます
  → 詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)
- **長時間の作業** — チャットの1ターンが最大4時間（`agent.chat_turn_timeout_secs`）、サブエージェントは3時間・最大1000ツール呼び出しになりました
  → 詳細は [04_reference/05_limits.md](../04_reference/05_limits.md) / [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)
- **エージェントが自分の監視ループを制御** — 開始・変更・停止をエージェント自身が行えます。goal chip にサイクル上限が表示されます。`agent.session_control` は既定 true で、`false` で無効化します
  → 詳細は [01_features/17_workflows.md](../01_features/17_workflows.md)
- **AWS Control が Overview で開く** — アカウント・キーの健全性・ドライブ使用量・共有リンク・バックアップスケジュールを1画面に表示します。Files ペインはその場でプレビュー・リネームします
  → 詳細は [01_features/16_aws-control.md](../01_features/16_aws-control.md)
- **Apps に Launchpad** — Apps → Library がグリッド表示になり、アプリはバックグラウンド処理・Command Bar の行・埋め込みチャットを持てます
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md)
- **Crew members に顔（Preview）** — ghost avatar を組み立てられます。**Developer Mode 前提の Preview opt-in** です
- **ゲートが理由を説明する** — ブロックされたツール呼び出しが次の手を示します。拒否ルールは綴り替えに耐えるようになり、通常の作業が誤って拒否されることが減りました。**サンドボックスできないホスト（armv7l・riscv64 など）はエージェントの実行を拒否します**
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)
- **承認の形を変えられる** — サンドボックス内のコマンドが自分の上限を書き換えられなくなりました。再起動時に auto-approve grant を落としたことを通知します
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)
- **計測** — cron・heartbeat を含むすべてのターンがトークン・支出・レイテンシを報告します
  → 詳細は [03_deployment/06_telemetry-and-privacy.md](../03_deployment/06_telemetry-and-privacy.md)
- **Artifact の公開** — 自分の AWS アカウント上の公開 HTTPS URL へ artifact を公開できます（`publish.allowed_destinations`）
  → 詳細は [01_features/12_artifacts.md](../01_features/12_artifacts.md)
- **自動 Knowledge フォルダの廃止** — フォルダは明示的に追加したときだけ Library に入ります
  → 詳細は [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md)

### v0.5.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-08-29 |
| GitHub Release 公開日 | 2026-09-05 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.5.0>
（参照: 2026-09-13 / commit `e683282` / 版 v0.5.0）

#### Before you upgrade（破壊的変更・12件）

> **⚠️ 出典間で件数が食い違っています。本サイトは裁定せず両方を示します。**
> CHANGELOG.md の `[0.5.0]` 節の "Before you upgrade" は **12項目**ですが、GitHub Release 本文は **5項目**のみを挙げ、本文中で "Five changes" と明記しています。本サイトは**CHANGELOG.md の12件を根拠**とし、Release 本文には5件しか記載がないことを注記します。どちらが正しいかは判断しません。

- **Dictation provider が単一の `local` provider に統合**されました
- **Snapshot-to-S3 が廃止**されました。`kirocrew snapshot --to s3://…`・`--aws-profile`・`s3://` からの fetch が削除され、クラウドバックアップは AWS Control app に移りました。引き換えにスナップショットは live state への restore を獲得しています
  → 詳細は [01_features/16_aws-control.md](../01_features/16_aws-control.md)
- **App の実行信頼が、同意したコードに束縛**されました。grant は同意した時点のコードに紐づきます
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md)
- **黙って実行されていた一部のコマンドが確認を求める**ようになりました
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)
- **Kiro CLI へは published relay 経由で到達**するようになりました（bundle-path 系の環境変数2件が削除）
- **security-policy の `sandbox` キーの綴り誤りが検証エラーになりました**（従来は黙って無視）。`publish` が malformed な場合は publish を拒否します
- **リリースが最小サポート版を宣言できる**ようになりました。下回るインストールには snooze・skip・dismiss ができない更新プロンプトが出ます
  → 詳細は [02_release-policy.md](02_release-policy.md)
- **Knowledge が Agent Capabilities 配下へ移動**しました（単独の Knowledge ページは廃止）
  → 詳細は [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md)
- **単独の Auto-Triage Pipeline app が廃止**され、そのボードは他所へ移りました
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md)
- **Disconnect が本当に切断する**ようになりました。接続の削除は OAuth grant の revoke も行います
- **Malformed な agent spec が明示的に失敗**するようになりました（従来は黙って読み飛ばし）
- **`kirocrew gateway --no-tunnel`** — 新フラグで起動した gateway はトンネルを張りません
  → 詳細は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)

> **注**: 上記のうち、Release 本文に記載があるのは「Dictation provider の統合」「Snapshot-to-S3 の廃止」「App 実行信頼の束縛」「確認を求めるコマンド」と、Knowledge 移動と Auto-Triage 廃止を1項目に統合したものです。残りは CHANGELOG.md にのみ記載されています。

#### 新機能（利用者に影響するもの・抜粋）

- **AWS Control（builtin App・既定オフ）** — 接続済み AWS アカウントの健全性・プライベート S3 ドライブ・クラウドバックアップ・費用を1画面で扱います。**Apps > Library で有効化**します
  → 詳細は [01_features/16_aws-control.md](../01_features/16_aws-control.md)
- **セキュリティポリシーの中央配布** — `security_policy.json` を URL で配布し、各ホストが fetch します
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)
- **セッションがタブになる** — ダッシュボードのセッション表示がタブ形式になりました
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md)
- **エージェントが他のエージェントを動かす** — `session_send` が他セッションへ次のターンとしてメッセージを配送します。conductor エージェントがこの上に構築されています
  → 詳細は [01_features/17_workflows.md](../01_features/17_workflows.md)
- **承認を誘導できる** — 承認の挙動を設定で方向づけられます
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)
- **Secrets の適用範囲拡大**・**MCP サーバの無言劣化の解消**・**スマートフォンとタッチ対応**・**Meetings の自動翻訳**（対象言語を選ぶと逐行で翻訳）
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md) / [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md)
- **どこからでも自己更新**・**Issue Radar と Dev Fleet の強化**・**高速化と軽量化**
- **多言語化の拡充** — CHANGELOG は「Counted labels, confirmation dialogs and sign-in guidance are fully translated in all 12 languages」と記述しています（**v0.1.2 節の「10言語対応」から増加**）。破壊的プロンプトはその言語の引用符で資源名を囲み、5つのメニューがキーボード操作・フォーカス復帰・スクリーンリーダー通知に対応しました
- **`tunnel.enabled`・`dashboard.browser_view_port`・`slack.trusted_bot_ids`** の設定キーが追加されました
  → 詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)

### v0.4.1

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-08-28 |
| GitHub Release 公開日 | 2026-08-29 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.4.1>
（参照: 2026-08-29 / commit `bba3f195212992eaa07d83c082e1ec55e395c32b` / 版 v0.4.1）

安定チャネルの表示修正です。About、Settings footer、更新ポップアップは、内部のrelease-candidate stampではなく、インストール済み・利用可能な**正式リリース番号**を表示します。更新の仕組み、skip、snoozeの動作は変わりません。

### v0.4.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-08-25 |
| GitHub Release 公開日 | 2026-08-27 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.4.0>
（参照: 2026-08-29 / commit `bba3f195212992eaa07d83c082e1ec55e395c32b` / 版 v0.4.1）

主な変更（利用者に影響するもの・抜粋）:

- **WindowsとLinuxの導入** — Windowsは署名済みinstallerとin-app auto-updateをstable配布。Linux desktopは`.deb`/`.rpm`（glibc 2.34以上）を提供し、旧ディストリビューション向けに`--managed-python`がある
- **Windows Computer Use** — UI AutomationでWindowsネイティブアプリを読み取り・操作でき、Windows agent treeにはJob objectのprocess/memory ceilingが追加
- **チャネル** — WhatsApp、iMessage、Feishuが追加。Teams/Telegram/WebexがSlackとの機能パリティへ近づき、Discordにはコマンドメニュー等が追加
- **Secrets** — config fileではなく暗号化vaultに保存し、MCP環境で`secret://NAME`参照を使える。値はSettings → Secretsでマスクされ、ブラウザへ送られない
- **ダッシュボード/セッション** — inline編集・diff・file tree、複数Gateway横断のセッション検索、Session hand-off、Reloadなどを追加
- **Memory / Skills** — repository scopeのLessonが有効化、tag別episodic decay、project-local skills、hooksのmatcher/injectionを追加

暗号方式、設定キー、保存先、およびbuiltin App数は、このCHANGELOG記述だけでは確定しないため補完しません。詳細は各機能ページを参照してください。

### v0.3.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-08-17 |
| GitHub Release 公開日 | 2026-08-21 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.3.0>
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）

#### Before you upgrade（破壊的変更・5件）

- **Node.js 22が最小要件**（24 LTS推奨）。Node 20のインストールは拒否される
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md)
- **Multi-account Telegramが撤回**。単一bot tokenのみ受理し`telegram.bot_token`へ移行
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md)
- **`kirocrew logout`がrefresh tokenも失効**させる（access tokenに加えて）
  → 詳細は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)
- **terminal出力のcredentialスキャンに関する記述**。**⚠️ 同一v0.3.0節内に「スキャンしない」（Before you upgrade）と「ライブストリームでscrubする」（Security and governance）という矛盾する記述があり、本サイトは裁定せず両方を記載しています**
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)
- **Knowledge auto-ingestがopt-in化**（既定オフ）。設定キー`knowledge.auto_ingest_artifacts`
  → 詳細は [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md)

#### 新機能（利用者に影響するもの・抜粋）

- **Crew Mode** — 前のメッセージを待たずに次を送信でき、並列サブセッションで処理される
- **Session summaries** — サイドパネルタブが各スレッドの意図と着地点を示す（opt-in）
  → 詳細は [01_features/02_sessions.md](../01_features/02_sessions.md)
- **Browser panel** — エージェントがダッシュボードのサイドパネルを直接操作。Playwright CLIはリモートセッション用に残る
  → 詳細は [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md)
- **Git panel** — サイドパネルにリポジトリ状態とコミットログ
- **Linux ARM64・Windowsのfirst-class build**
  → 詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md)
- **`kirocrew tailnet up`によるtailnet公開**・ダッシュボードからのcloud crew起動
  → 詳細は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)
- **Personal Shopper・Issue Radar Crews**（CHANGELOGは「2つの新App」と表現）・App Store刷新。**⚠️ 両Appの実装自体は既存**（`personal_shopper`はv0.2.0以前から、`issue_radar`はv0.1.2から存在）で、CHANGELOGの表現と実装年代が一致しません。本サイトは両方を記載しています
  → 詳細は [01_features/10_apps.md](../01_features/10_apps.md)
- **Computer Useの提示方法が変更**（動作する環境にのみ提示）。**プラットフォームは引き続きmacOSのみ**
  → 詳細は [01_features/13_computer-and-browser.md](../01_features/13_computer-and-browser.md)
- **各jobが自身の時間予算を設定可能**（最大24時間）
  → 詳細は [04_reference/05_limits.md](../04_reference/05_limits.md)
- **メモリガバナー**（メモリ枯渇時にスケジュールジョブを延期・新規subagentを拒否）
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- **`kirocrew policy show`が拒否コマンドカタログをカテゴリ別に要約**
  → 詳細は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)
- **MCPサーバの共有可否をプローブ**・per-agent tool sets・認証付きカスタムサーバ
  → 詳細は [01_features/08_mcp-integration.md](../01_features/08_mcp-integration.md)
- **Subagentが主エージェントと同様に承認を要求**
  → 詳細は [01_features/06_autonomy.md](../01_features/06_autonomy.md)
- **Knowledge支出に上限**・lessonsが関連度で浮上
  → 詳細は [01_features/05_knowledge-library.md](../01_features/05_knowledge-library.md)
- **画像がartifactとして保持**・push to talk
  → 詳細は [01_features/12_artifacts.md](../01_features/12_artifacts.md)
- **Telegramに実際のコマンドメニュー**
  → 詳細は [01_features/11_interfaces.md](../01_features/11_interfaces.md)
- **パフォーマンス改善**（初回メッセージのレイテンシ短縮・コールド読込の転送量削減・ディクテーション高速化・ストリーミング改善）

#### Security and governance（セキュリティ・ガバナンス・7件）

- Appは自身のイベントのみ参照可能に
- スケジュールジョブが毎実行ごとに再審査される
- メモリ上限が全同時エージェント合計に適用
- ライブストリームでcredentialがscrubされる（**Before you upgradeの記述と矛盾。上記参照**）
- ピン留めされたポリシー下限をローカルで引き下げ不可
- メモリ編集に認識済みセッションが必要
- 独自のIDプロバイダを持ち込み可能
  → 詳細は [01_features/09_security.md](../01_features/09_security.md)・[03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md)

#### 開発者向け変更（C-L3・件数のみ）

- Notable fixes（Chat and composer／Sessions and stopping／Apps and settings／Channels and notifications／Desktop, install, and CLI／Security and resources／Everywhere else）: **7カテゴリ**（v0.2.0以前のCHANGELOG節に前例がないため件数のみ記載。個別項目は展開しません）

### v0.2.0

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-08-09 |
| GitHub Release 公開日 | 2026-08-10 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.2.0>

主な変更（利用者に影響するもの・抜粋）:

- **Persistent Browser Mode** — Settingsのスイッチ1つでエージェントが永続ブラウザセッションを使えるようになった
- **Spec Builder** — 仕様駆動開発のサーフェス（[01_features/10_apps.md](../01_features/10_apps.md)のbuiltin App参照）
- **Ops Mission Control** — インシデントタイムライン付きの自律的な運用初動対応者
- **Crew Companion** — エージェントの動きを反映するデスクコンパニオン
- **Auto-Improvement** — measurement-firstの自己改善（[01_features/04_memory-and-learning.md](../01_features/04_memory-and-learning.md)参照）

### v0.1.3

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-08-07 |
| GitHub Release 公開日 | 2026-08-05 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.1.3>

model entitlementのhot patch: モデルピッカーがアカウントが利用可能なモデルにスコープを限定し、アカウントが利用できないモデルは送信されなくなりました。利用不可のモデルは、容量エラーや生のJSON-RPCダンプではなく、アクセス問題として報告されます（箇条書き項目はなく、CHANGELOG.md本文の概要記述が出典）。

### v0.1.2

| 日付系統 | 値 |
|---------|-----|
| CHANGELOG.md | 2026-07-30 |
| GitHub Release 公開日 | 2026-08-04 |

**出典**: <https://github.com/kirodotdev/KiroCrew/releases/tag/v0.1.2>

主な変更（利用者に影響するもの・抜粋）:

- **One agent, ten ways in** — Webダッシュボード・ネイティブデスクトップアプリ・ターミナル等、複数のサーフェスからアクセス可能に
- **長時間セッション向けのダッシュボード** — 複数の並行チャットに対応
- **音声入出力** — WebSocket経由のライブストリーミングSTT
- **10言語対応** — インターフェースの多言語化
- **無人のマルチステップタスク** — 仕様を渡すと分解・実行する（TaskRunner。[01_features/06_autonomy.md](../01_features/06_autonomy.md)参照）

### v0.1.0・v0.1.1

CHANGELOG.mdに版節が存在しません（**最古の節はv0.1.2**）。Release本文のみが出典です。

- v0.1.0（<https://github.com/kirodotdev/KiroCrew/releases/tag/v0.1.0>） — 2026-07-22公開
- v0.1.1（<https://github.com/kirodotdev/KiroCrew/releases/tag/v0.1.1>） — 2026-07-28公開

## 未確認事項

- v0.1.0・v0.1.1のRelease本文の詳細な要約（本ページでは版とリンクのみを記載）
- v0.10.0 の CHANGELOG.md の日付（2026-10-15）と GitHub Release 公開日（2026-10-25）、v0.11.0 の CHANGELOG.md の日付（2026-10-24）と Release 公開日（2026-10-30）が異なる理由（一次情報に記述なし。v0.11.1 は2系統とも 2026-10-31、v0.12.0 は2系統とも 2026-11-05 で一致。v0.11.2・v0.12.1・v0.12.2 は1日ずれ）
- CHANGELOG.md に版節を持つ19版のうち、2系統の日付が一致するのは v0.12.0 と v0.11.1 の2版で、17版は一致しません（[02_release-policy.md](02_release-policy.md)の表と同じ）。v0.1.0・v0.1.1 は版節がなく、v0.11.2 は v0.12.x タグの CHANGELOG.md に版節がありません
- v0.10.0 の Release 一覧には `-insider.1` の Release が存在しない（`-insider.2`〜`-insider.5` と `-rc.1` が存在）。欠番の理由は一次情報に記述なし。プレリリースの扱いは [02_release-policy.md](02_release-policy.md) を参照
- v0.11.2 の変更点は、v0.11.2 タグの CHANGELOG.md と Release 本文を一次情報としています。v0.12.0 以降のタグには版節がありません（版節がない理由は未確認）
- v0.12.0〜v0.12.2 の CHANGELOG.md に「Before you upgrade」節はありません。`session.watchdog_rss_max_mb`（0→4096）と Windows の `agent.sandbox_allow_unsandboxed_exec` の一度限りの採用は、CHANGELOG.md と Release 本文に説明がありません（`config.md` で確認）
- v0.11.0 の既定ハーネスの変更（KAS）と公式 Agent Backends ページ（Page updated 2026-10-12）の記述（Kiro CLI が既定）の食い違い。本ページは裁定せず、v0.11.0 の節に両方を示した

## 関連リンク

- CHANGELOG: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
- Releases: <https://github.com/kirodotdev/KiroCrew/releases>
- リリース方針: [02_release-policy.md](02_release-policy.md)
