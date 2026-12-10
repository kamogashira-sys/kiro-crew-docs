# 匿名利用テレメトリ

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://github.com/kirodotdev/KiroCrew>（README「Anonymous usage telemetry」節 256-338行）
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。本節の本文は v0.11.1 タグ（`fe6f5be`）の 256-338行と同一で、v0.9.0 タグ（`99e6253`）の 243-325行とも同一）
**出典**（v0.14.0 での再検証・`telemetry.enabled` の既定・Privacy 章・無効化の経路・トレース）: <https://kiro.dev/docs/crew/configuration/>（Page updated 2026-11-19）、<https://github.com/kirodotdev/KiroCrew/blob/main/README.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/metrics.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/telemetry-otlp-export.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）
**出典**（v0.14.3 での再検証・公開ビルドが同梱する送出先・送出の条件の訂正）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/telemetry-otlp-export.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/metrics.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/README.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3。いずれも v0.14.0 タグと同一ファイル（`metrics.md` は1939行の1行だけが異なる））
**出典**（同上）: <https://kiro.dev/docs/crew/configuration/>（Page updated 2026-12-07）

---

## 📑 このページの内容

- [2つの信号（既定オン）](#2つの信号既定オン)
- [送信される5フィールド](#送信される5フィールド)
- [App インストールレシート](#appインストールレシート)
- [旧仕様との差分](#旧仕様との差分)
- [無効化の3経路（ローカル設定）](#無効化の3経路ローカル設定)
- [ローカル設定を上書きする2つの経路](#ローカル設定を上書きする2つの経路)
- [メトリクス／OTLPエクスポート（別系統・既定オフ）](#メトリクスotlpエクスポート別系統既定オフ)
- [アプリ内 session-pulse アンケート](#アプリ内-session-pulse-アンケート)
- [v0.14.0での変更](#v0140での変更)
- [v0.12.2での変更](#v0122での変更)
- [v0.11.1での変更](#v0111での変更)
- [送られないもの](#送られないもの)
- [未確認事項](#未確認事項)

---

## 2つの信号（既定オン）

Kiro Crewは**匿名の1日1回のハートビート**を送信します。これにより開発者はどれだけのコピーが稼働中か、どのリリース・Python マイナー版・インストール経路のサポートが必要かを把握できます。

公式カタログからのインストール・更新成功後には、**匿名のApp単位のレシート**も送信されます。**両方の信号が既定でオンで、同じ制御方法を使います。** ただし**（v0.12.2 までの記述。v0.14.0 の出典間の記述は「v0.14.0での変更」を参照）最初の送信は、初回起動時のプライバシー開示（Privacy 章）が表示されるまで保留されます**。

仕様書（`metrics.md` 2209-2222行。v0.11.1 では 1881-1894行、v0.9.0 タグでは 1732-1745行）は、最初のハートビートが Privacy 章の確認（`dashboard.privacy_acked`）まで保留されると記述しています。`kirocrew telemetry enable|disable` も、ヘッドレスホスト向けにこのフラグを立てます。ゲートは**初回送信だけ**に掛かり（`beacon.is_first_send()`）、送信済みのインストールは再度ゲートされません。`dashboard.privacy_acked` は `dashboard.onboarded` にフォールバックするため、Privacy 章が存在する前に初回起動を終えた利用者が再びゲートされることはありません。インストールレシートも同じ判定でゲートされます。

（v0.7.2 以前の本ページは「両方の信号が既定でオン」とだけ記載していました。初回送信の保留に関する README の文は、v0.7.2 の README にはなく、v0.8.0 の README から存在します。）

## 送信される5フィールド

**正確に以下の5フィールドのみが、1日最大1回送信されます。**

| フィールド | 例 | 理由 |
|-----------|-----|------|
| ランダムなインスタンスID | `9c75560d…`（UUID4） | 稼働中のコピー数を数えるため。初回起動時に一度生成され、ホスト名・ユーザー名・MAC・IP・アカウントとは無関係。インストールされたコピーを識別するが人を識別しない |
| アプリ版番号 | `0.1.2` | 使われているリリースの把握。**リリース番号のみ**（`-nightly.20260731t065756`のようなビルドスタンプは送信前に除去される。ビルドごとのタイムスタンプはほぼユニークで特定のマシンを識別する助けになるため） |
| Pythonマイナー版 | `3.12` | 最小要件をいつ上げられるか判断するため |
| インストール経路（Install path） | `dmg` | 実際に使われている配布形式の把握 |
| 初回送信フラグ（First-send flag） | `1` / `0` | 初めて送信に成功したインストールか、既存のインストールか |

> **項目名の修正**: 本サイトは v0.7.2 以前、これらを「インストールチャネル」「初回起動フラグ」と記載していました。README の項目名は **Install path** と **First-send flag** で、理由欄も上記の内容です（README 286-287行。v0.9.0 タグでは 273-274行）。送信されるのが5フィールドであること、各フィールドの例は変わっていません。

## Appインストールレシート

公式カタログからのインストール・更新成功後に、同じテレメトリホストへ `/b/1/install/<app-slug>?t=<token>&k=<fresh|update>&v=<release>` へのGETが1回送信されます。`t` は、ローカルに保存される**レシート専用の秘密値**（receipt secret。ハートビートのインスタンスIDとは独立）をキーとした、`app-install:<slug>` に対する HMAC-SHA256 の先頭32桁の16進文字列です。この秘密値はマシンの外へ送信されず、異なる App のトークン同士も、ハートビートのインスタンスIDともリンクできません。そのため、インストール済みAppのプロファイルを組み立てることはできません。秘密値を永続化できない場合、レシートは送信されません。

仕様書（`metrics.md` 2263-2269行。v0.11.1 では 1935-1941行、v0.9.0 タグでは 1786-1792行）は、秘密値を 64桁の16進のランダム値で、初回使用時に生成し、データホームに `app_receipt_secret` として owner-only で保存すると記述しています。ハートビートのインスタンスIDから独立させる理由として、収集側がハートビートからインスタンスIDを既に保持しているため、同じ鍵だと公開スラッグに対するトークンを再計算し、1つのインストールのレシートを App 間でリンクできてしまうことを挙げています。

（v0.7.2 以前の本ページは「`t` はローカルのbeaconインストールIDをキーとしたHMAC-SHA256」「生のインストールIDは決して送信されません」と記載していました。v0.8.0 で改訂された README の記述に合わせて修正しました。）

レシートはバンドル済みまたはエディション提供の公式カタログエントリに限られます。ユーザー設定のレジストリ・ローカルディレクトリインストール・自己登録されたAppからは何も送信されないため、プライベートなApp名がマシンから出ることはありません。

## 旧仕様との差分

**以前は9フィールドでした。** リリースチャネル・OS・CPUアーキテクチャ・ガバナンス姿勢は**削除されました**。それぞれ単体では粗い情報でしたが、インスタンスIDが安定しているため、これらの属性がすべて同じコピーを描写し、組み合わせることでどの単一フィールドが示すよりも狭いグループに絞り込めてしまうためです。

Kiro Crewは独自のアカウントシステムを持たず、`kiro-cli`がモデルアクセスに使うKiroサインインは決して読み取られたり送信されたりしません。1人が3台のマシンでKiro Crewを動かせば3つのCrewとして数えられます（「ユーザー」ではなく「**Daily Active Crews**」として報告）。

## 無効化の3経路（ローカル設定）

1. ダッシュボードの **Settings → Privacy → Send anonymous usage heartbeat**（初回起動オンボーディングの最終ステップにも同じスイッチがある）
2. `kirocrew telemetry disable`（`config.json`に永続化）
3. `KIROCREW_TELEMETRY_DISABLED=1`（環境変数。前2者を上書きする）

```bash
kirocrew telemetry disable        # config.jsonに永続化
export KIROCREW_TELEMETRY_DISABLED=1   # シェル・コンテナ単位
kirocrew telemetry status         # 送信内容を正確に表示
```

ダッシュボードのトグルと`kirocrew telemetry disable`は同じ設定を書くため、いずれか一方が再起動・アップグレードを跨いで有効です。`KIROCREW_TELEMETRY_DISABLED`は両方を上書きします（設定時はダッシュボードのトグルが無効化されその旨が表示されます）。

## ローカル設定を上書きする2つの経路

上記の3経路はいずれもローカルのユーザー設定です。以下の2条件はローカル設定にかかわらずテレメトリを無効化します。

1. **CI環境、または`KIROCREW_HOME`が`~/.kiro/crew`以外を指す場合**: 自動的にオフになります（開発用インスタンスやpodは決してカウントされません）
2. **Enterprise administratorによる強制無効化**: セキュリティポリシーの`capabilities.telemetry`エントリで、ローカル設定にかかわらず両方の送信信号をブロックできます。設定されている場合、ダッシュボードのトグルは変更不可であることを表示します

```json
{"version": 1, "boot": {"fail_closed": true},
 "capabilities": {"telemetry": {"enabled": false}}}
```

> **policy層のみで有効**: `docs/system-specs/modules/governance.md` は、この強制無効化を「**POLICY LAYER ONLY**」と明記しています。判定は `layer == "policy"` を要求するため、**Level-2 profile** に `capabilities.telemetry.enabled: false` を書いてもビーコンは抑止されません（読み取り専用ビューアがその行を `profile` 由来の governed として表示する場合でも同じです）。同じ記述は v0.6.0 タグの同ファイルにもあり、v0.7.x 以降での変更ではありません（本サイトが v0.7.2 以前は記載していなかった事項です）。
>
> `capabilities.telemetry` が統制するのは、ハートビート・インストールレシートに加え、アプリ内 session-pulse アンケート（下記）の3つです。3つは同じ `beacon.telemetry_permitted` の判定を通り、仕様書はこれらを「the repo's only default-on egress family」と記述しています（`governance.md` 3320-3334行。v0.11.1 では 2896-2910行、v0.9.0 タグでは 2707-2718行）。
>
> v0.12.2 の `governance.md`（3414-3416行）は、この scope が統制するのは外向きのハートビートと OTLP エクスポートで、ローカル専用の `telemetry.enabled` の収集は統制しないと記述しています。Settings の Security パネルは、この行を「Anonymous telemetry」と表示します。さらに、この行は内側の `otlp_hosts` ルールセット（`host` マッチャー）を持ち、ポリシーが OTLP メトリクスの送出先ホストを許可リストで指定できます（`governance.md` 3418-3421行。`metrics/otlp_governance.py`。下記「[メトリクス／OTLPエクスポート](#メトリクスotlpエクスポート別系統既定オフ)」を参照）。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/governance.md>（3320-3334行・3386-3389行・3414-3421行。v0.11.1 では 2896-2910行・2962-2965行、v0.9.0 タグでは 2707-2718行・2773-2776行）
> （参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

## メトリクス／OTLPエクスポート（別系統・既定オフ）

> **⚠️ 本ページのここまでの内容とは別の仕組みです。混同しないでください。**
>
> - **①匿名利用テレメトリ**（本ページの上記すべて）: **既定オン**。`kirocrew telemetry enable/disable/status` で操作します
> - **②メトリクス／OTLPエクスポート**（この節）: v0.12.2 までは**既定オフ**、v0.13.0 以降は `telemetry.enabled` が既定オン（ローカル記録。「v0.14.0での変更」参照）。`telemetry.enabled` で操作します
>
> 名前が似ていますが、設定キー・既定値・送信先・目的がいずれも異なります。

**v0.6.0 でメトリクスの計測範囲が広がりました。** CHANGELOG は「Every turn reports its tokens, spend and latency across cron, heartbeat, …」と記述しています。

`docs/system-specs/modules/metrics.md` は、これを OpenTelemetry SDK（Apache-2.0 / CNCF）上に構築された **local-first** のメトリクステレメトリと説明しています。v0.12.2 の `metrics.md` は **Default OFF**（`telemetry.enabled: false`）と明記していました（v0.14.3 の `metrics.md` 7-8行は「Local recording is on by default」（`telemetry.enabled: true`）。「[v0.14.0での変更](#v0140での変更)」）。無効時は「all metric call sites are cheap no-ops and nothing is written or exported, **byte-identical to no telemetry**」であり、`mcp_gateway.enabled`／`skills.lazy_load` と同じ opt-in 規約に従います。

### 収集と送出は別のスイッチ

`docs/guides/telemetry-otlp-export.md` は「Collection and egress are deliberately separate switches」と明記しています。v0.12.2 のガイド（22-24行）は「収集を有効にしてもデータはどこにも送られない」と記述していました。

> **v0.14.3 の記述（v0.14.0 対応時点の本ページの書き換え漏れを訂正）**: v0.14.3 のガイド（v0.14.0 タグと同一ファイル）は、ローカル記録は既定でオン、自分のコレクターへの送出は既定でオフと書きます（10-13行）。自分のコレクターへの送出には、エンドポイントの設定と、既定によらない明示的な収集の有効化（設定ファイルに `"enabled": true` を書く、または `KIROCREW_TELEMETRY=1`）の両方が要ります（19・24-27行。`metrics.md` 2952-2958行も同じ）。例外は公開ビルドが同梱する送出先 `kiro-telemetry` で、記録がオンなら（既定でも選んだ場合でも）`PRODUCT_METRICS` の一覧を Kiro telemetry のエンドポイントへ送ります（ガイド 186-195行）。下の表の「v0.12.2 まで」の行と、この後の段落の送出の条件は v0.12.2 時点の記述です。本ページは v0.14.0 対応時点で、これらを書き換えていませんでした。

| 設定 | 既定 | 意味 |
|---|---|---|
| `telemetry.enabled` | **`false`**（v0.12.2 まで。v0.13.0 以降は `true`） | 何も記録されません（v0.12.2 まで）。メトリクスの呼び出し箇所は安価な no-op になります |
| `telemetry.otlp_endpoint` | **`""`（空）** | **マシンから何も出ません。** ローカルの JSONL シンクのみ |
| `telemetry.otlp_endpoints` | **`[]`（空）** | 追加のコレクターはありません（下記「[複数のコレクター](#複数のコレクターtelemetryotlp_endpoints)」） |
| OTLP エクスポータ用パッケージ（`opentelemetry-exporter-otlp-proto-http`） | **未インストール**（v0.12.2 まで。v0.13.0 以降は基本依存） | 別途インストールするまで、OTLP エクスポータはインポートできません |

v0.12.2 までは、送出（egress）にはエンドポイント（`telemetry.otlp_endpoint` または `telemetry.otlp_endpoints` のエントリ）の設定**と** OTLP エクスポータ用パッケージのインストールの**両方**が必要でした（v0.14.3 の条件は上の注記）。ローカルシンクは OTLP に置き換わるのではなく**追加**されるため、エンドポイントを設定してもダッシュボードは動き続けます。エンドポイントを設定していてもパッケージが無い場合、Kiro Crew は警告を記録してローカルのみのまま動きます（起動に失敗しません）。

**エクスポータのインストール方法**（`telemetry-otlp-export.md` 34-50行）:

- ソースチェックアウトからは、editable な Kiro Crew のインストールを置き換えずに、宣言されている extra を入れます: `pip install -e ".[otlp]"`
- 既存のインストールには、extra が固定している配布物を直接入れます: `pip install "opentelemetry-exporter-otlp-proto-http==1.44.0"`
- このプロジェクトは既定のパッケージインデックスで公開されていないため、`pip install "kirocrew[otlp]"` は**サポート対象のコマンドではありません**（ガイドの記述）。エクスポータは OTLP over HTTP のみで、gRPC はありません

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。** `docs/system-specs/modules/metrics.md`（800行・1809行。v0.11.1 では 552行・1481行、v0.9.0 タグでは 470行・1332行）は、この仕組みを `kirocrew[otlp]` extra として表現しています。`docs/guides/telemetry-otlp-export.md`（46-49行）は `pip install "kirocrew[otlp]"` がサポート対象のコマンドではないと記述し、ソースチェックアウトでは `pip install -e ".[otlp]"` を示しています。

環境変数 `KIROCREW_TELEMETRY` は、`1`・`true`・`yes`・`on` で収集を有効にし、`0`・`false`・`no`・`off` で強制的に無効にします。設定フラグより優先されますが、制御するのは**ローカル収集だけ**で、ネットワーク送出を有効にすることはありません（`metrics.md` 234-238行）。`telemetry.enabled` が `false` で `KIROCREW_TELEMETRY` も未設定のときは何も記録されません。

> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。**（`KIROCREW_TELEMETRY` と送出。v0.14.3）
> - **`metrics.md` 234-238行**: `KIROCREW_TELEMETRY` は「local collection only」を制御し、ネットワーク送出を有効にすることはない
> - **`metrics.md` 2952-2958行・`telemetry-otlp-export.md` 19行**: 自分のコレクターへの送出に要る明示的な有効化の1つが、`KIROCREW_TELEMETRY` を真にすることです。

### `telemetry.enabled` の切り替え方

`telemetry.enabled` は、`config.json` の `"telemetry": {"enabled": true}`、`kirocrew config set telemetry.enabled true`、ダッシュボードの Settings → Privacy にある recording switch、環境変数のいずれでも切り替えられます。いずれも Gateway の再起動は不要です（仕様書によると 30 秒ごとに同意状態を再判定します）。

- recording switch は、`telemetry.otlp_endpoint` が設定されているとき、`true` への切り替えが HTTP 409 で拒否されます。ローカル専用の切り替えとして提示されたスイッチが送出を始めてしまうのを防ぐためです。`false` への切り替えは常に許可されます
- 環境変数・`config.local.json` のオーバーレイ・OTLP エンドポイントがある場合、スイッチは無効表示になります
- この recording switch は、上記①の匿名ハートビートのトグルとは独立した別のスイッチです

### 複数のコレクター（`telemetry.otlp_endpoints`）

`telemetry.otlp_endpoints` はリストです（既定 `[]`）。各エントリが独自の exporter を持つ別々の送出先で、2 つのコレクターに異なる内容を送れます。`telemetry.otlp_endpoint` も設定されている場合、それが先頭の送出先で、リストが追加されます。リストも `otlp_endpoint` と同じく `config.json` でだけ設定でき、ダッシュボードからは設定できません（`telemetry-otlp-export.md` 93-171行）。

| キー | 必須 | 内容 |
|---|---|---|
| `endpoint` | 必須 | `/v1/metrics` を含む完全な `http://` または `https://` の URL |
| `name` | 任意 | ログと Settings → Privacy で URL の代わりに表示する名前（英数字・`.`・`_`・`-`。64 文字以内） |
| `enabled` | 任意 | `false` でそのエントリを無効にする |
| `headers_env` | 任意 | ヘッダー名 → 環境変数名。値はゲートウェイの環境から読むため、シークレットが `config.json` に入りません。環境変数が未設定または空のエントリは、何も送りません |
| `temporality` | 任意 | `""`・`"cumulative"`・`"delta"`。このエントリだけに適用されます |
| `allow` | 任意 | 完全なメトリクス名のリスト、またはプリセット名 `"PRODUCT_METRICS"`。未指定のエントリはすべてのメトリクスを受け取ります |
| `point_attributes` | 任意 | そのエントリのすべてのデータポイントに付く固定ラベル。キーは審査済みの集合（現状は `ClientType`）から選びます |
| `resource_allow` | 任意 | そのエントリのバッチに残すリソースキー |

- 最大 16 エントリを読みます。形式の誤ったエントリは、エントリとフィールドを名指しする警告（値は書かない）を 1 回出して読み飛ばし、他のエントリは動き続けます
- すべてのエントリが、収集の無効化（`telemetry.enabled`・`KIROCREW_TELEMETRY`）と、ポリシーの `capabilities.telemetry` の `otlp_hosts` のゲートを通ります。Settings → Privacy は各エントリを名前で、メトリクスの送出先として一覧表示します（`metrics.md` 657行付近、`telemetry-otlp-export.md` 93-171行）
- エントリは `headers_env` に書いたヘッダーだけを送ります。`OTEL_EXPORTER_OTLP_METRICS_HEADERS`・`OTEL_EXPORTER_OTLP_HEADERS` などのプロセス全体の変数は `otlp_endpoint` にだけ適用されます
- ビルドは独自のコレクターをコードで同梱できます（`TelemetryProvider.otlp_destinations`）。v0.12.2 のガイド（158行）は「公開ビルドは何も同梱しない」と記述していました。v0.14.3 のガイド 169-171行は、公開ビルドが `kiro-telemetry` を1つ同梱すると記述しています（Settings → Privacy と `kirocrew telemetry status` に `kiro-telemetry` として表示。186-191行）。本ページは v0.14.0 対応時点でも v0.12.2 の記述のままでした。同梱されたコレクターは設定から消せず、収集の無効化とポリシーのホスト制限には従います。エンタープライズビルドはローカル設定の `otlp_endpoint`・`otlp_endpoints` を無視します（`telemetry-otlp-export.md` 155-171行）
- ローカルの JSONL シンクは絞り込まれず、収集したすべてを記録します（同 397-444行）。送出先ごとの絞り込みは、メトリクスを減らす方向にだけ働きます

CHANGELOG の v0.12.0〜v0.12.2 の節に、`otlp_endpoints`・`otlp_hosts` の説明はありません。

### OTLP のリソース属性とゲージ

- `service.instance.id` は、永続化された匿名のインストール ID（仕様書は `beacon.install_id` と記述）で、再起動をまたいで同一です。Crew が明示的に設定し、ホスト名やユーザー名から導出しません。`process.pid` は別の属性です。ほかに `os.type`・`host.arch`・`process.runtime.name`・`process.runtime.version`・`host.cpu.logical_count`・`service.version`（リリース番号のみ）があります（`metrics.md` 375-398行。v0.9.0 タグでは 322-345行）。v0.12.2 の `metrics.md`（385-409行）の表には、これらに加えて `kirocrew.harness`（設定された既定のハーネス。`agent.acp_backend` の設定上の表記、または `agent.provider` が `claude_code` のとき `claude_code`。閉じた値の集合で、プロセスごとに 1 値）が載っています。v0.11.1 の同表にこの行は見当たりません。CHANGELOG に説明はありません。データホームに書き込めずインストール ID を作れない場合、Kiro Crew は明示的な ID を省き、SDK が per-process の識別子に戻ることがあります（ガイドの記述）
- v0.7.2 のガイド `telemetry-otlp-export.md` は、309-312行で `service.instance.id` を SDK の検出器が生成するプロセスごとの新しい値と記述し（gateway の再起動のたびに系列が新しくなる）、157行では同じ属性がインストールを識別するものでプロセスを識別するものではないとも記述しており、ガイド内で記述が分かれていました。v0.9.0 のガイドは、永続化されたインストール識別子に統一されています（320行）。CHANGELOG に対応する記述は見当たりません
- 累積系の5つの instrument は、単調増加の sum ではなく、プロセス開始からの合計値を保持するゲージとしてエクスポートされます。`rate()`・`increase()` のようなカウンタ用の関数は適用せず、連続するサンプルの差を取ります（ガイドの記述）

> ⚠️ **`telemetry.enabled` の説明は、出典によって異なります。本サイトは裁定しません。**（v0.12.2 時点の記述。v0.14.0 以降の公式 configuration ページと README は公開ビルドの送出を書いており、この食い違いは解消しています。「[公式とリポジトリの記述](#公式とリポジトリの記述)」）公式 configuration ページ（Page updated 2026-11-11）は、`telemetry.enabled` を「Enables local latency and fault-rate metrics; it does not export them」と記載し、README（336-338行。v0.9.0 タグでは 323-325行）は `telemetry.enabled` を「local-only performance metrics that never leave your machine」と記述しています。一方、`metrics.md`（144行・153-157行）と `telemetry-otlp-export.md`（20-24行・93-171行）は、`telemetry.otlp_endpoint` または `telemetry.otlp_endpoints` を設定し、OTLP エクスポータ用パッケージをインストールした場合に、メトリクスが OTLP で送出されると記述しています。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/metrics.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/telemetry-otlp-export.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）（`metrics.md` 375-398行のみ版 v0.11.1・commit `fe6f5be` の行）
**出典**: <https://kiro.dev/docs/crew/configuration/>（Page updated 2026-11-11）

## アプリ内 session-pulse アンケート

`capabilities.telemetry` の統制対象には、ハートビート・インストールレシートに加えて、アプリ内の session-pulse アンケート（`dashboard/handlers/feedback.py`）があります。ハートビートとレシートは固定の匿名ペイロードを送りますが、アンケートは**利用者自身が送信した回答と、匿名の per-install ID**（`beacon.install_id`）を送ります。送信は、同じ判定（初回プライバシー開示を含む）が許可した後に限られます（`governance.md` 3320-3334行。v0.11.1 では 2896-2910行、v0.9.0 タグでは 2707-2718行）。

- ダッシュボードのバックエンドが、同期プロキシとして AWS Aperture の session-pulse アンケート（form `KiroCrew`/`SessionFeedback`/`1.0.1`）に転送します
- 再表示の判定は、フロントエンドの30日の `localStorage` クールダウンと、サーバー側の per-user dedup の二重です
- 本内容は v0.7.2 の仕様書にも同じ記述があり、本サイトが未掲載だったものです
- アンケートが利用者に表示される条件と画面上の位置は、一次情報で**未確認**です

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/learn-cron-dashboard.md>（4734行。v0.11.1 では 4093行、v0.9.0 タグでは 3466行）
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

## v0.14.0での変更

v0.13.0 以降の変更です（CHANGELOG 0.13.0節 403-406行「Usage data and privacy」。v0.14.0 の仕様書・公式ページ・README で確認しました）。本ページの下の節のうち、②（メトリクス／OTLPエクスポート）の「既定オフ」「何も記録されません」と、①の「初回送信の保留」は v0.12.2 までの記述です。

### ②メトリクス／OTLPエクスポート: `telemetry.enabled` の既定がオンになりました

- `telemetry.enabled` は既定 `true` です。使用状況はこのマシンに、ディスクの上限内で記録されます。`telemetry.retention_days` の既定は30、`telemetry.max_total_mb` の既定は100です（v0.12.2 まではいずれも `false`・0・0）。`telemetry.enabled: false` を保存済みの既存環境は、その値が保持されます（`metrics.md` 5-8行、公式 `configuration/` 120行・191-199行、README 298-306行）
- 公開ビルドは、確認済みの製品メトリクスの一覧を Kiro telemetry へ送ります（公式 `configuration/` 191行）。無効にするには **Settings → Privacy**、`kirocrew telemetry disable`、`telemetry.enabled: false`、`KIROCREW_TELEMETRY=0`、`DO_NOT_TRACK=1` のいずれかを使います
- OTLP エクスポータ用パッケージは、基本依存になりました（`docs/guides/telemetry-otlp-export.md` 22行。v0.12.2 では「uninstalled」）。インストールしても送出は始まりません。この変更は CHANGELOG に説明がなく、タグ間の差分にだけあります
- `telemetry.traces_enabled`（既定 `false`）: エージェントのターンの OpenTelemetry トレース（モデル・トークン・ツール呼び出し。テキストは含まない）を、`~/.kiro/crew/traces` のローカルファイルに記録します。`telemetry.traces_otlp_endpoint` を設定すると Langfuse・CloudWatch・OTLP コレクターにも送ります（公式 `configuration/` 199行ほか。新しいガイド `docs/guides/telemetry-otlp-traces.md` があります）

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（`metrics.md` 内の記述）
> - **`docs/guides/telemetry-otlp-export.md` 22行**: OTLP エクスポータ用パッケージは「A base dependency」
> - **`metrics.md` 2525行**: 「in `kirocrew[otlp]`, not the default dependency set」

### Privacy 章（初回送信の保留）の記述が出典間で割れています

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
> - **CHANGELOG 0.13.0節 405-406行**: 公開ビルドが製品メトリクスを送るのは、初回起動の Privacy 章、またはターミナルの通知がそれを示した後だけ。Privacy 章は1回だけ尋ね、「Keep on」と「Turn off」を選べる。以前のビルドが `telemetry.enabled: false` を書いたためにオフの環境は、一度だけ尋ねる
> - **`metrics.md` 2755-2765行・2906-2910行**: 「Nothing waits for an acknowledgement」。最初のハートビートは、条件を通過した最初の起動で送られ、以前のビルドが書いていた `dashboard.privacy_acked` はもう読まれない。初回の画面はない
> - **README 278-290行**: 「Both signals are enabled by default」。v0.12.2 の README にあった、初回開示まで最初の送信を待つという趣旨の文は、v0.14.0 の README にありません

### ①匿名利用テレメトリ: 無効化の経路

README 288-306行は次の4つを書きます: `kirocrew telemetry disable`（ローカルメトリクスとハートビート）、`export KIROCREW_TELEMETRY_DISABLED=1`（ハートビートだけ）、`export DO_NOT_TRACK=1`（すべて）、`kirocrew telemetry status`（2つのスイッチを表示）。`KIROCREW_TELEMETRY_DISABLED` と `DO_NOT_TRACK` はダッシュボードのトグルを上書きします。`kirocrew telemetry enable` が加わりました。送るフィールドは5つのままで、既定オンも変わりません。`metrics.md` 2755-2762行は、ハートビートとレシートを抑止する条件を6つ（`DO_NOT_TRACK`・`KIROCREW_TELEMETRY_DISABLED`・ガバナンスの pin または LTS ビルドのロック・設定トグルが false・CI・`KIROCREW_HOME` が既定外）と記述しています。

### 公式とリポジトリの記述

公式 `configuration/` 191行と README 362-374行は、`telemetry.enabled` が性能メトリクスを制御し、公開ビルドは製品メトリクスを Kiro telemetry に送ると記述します。v0.12.2 までの本ページにあった、公式・README は「ローカルのみ」で仕様書・ガイドは送出できるという食い違いは、この点では解消しました。公式 `configuration/` 120行の表は「Records usage metrics on this machine within disk caps」とだけ書きます。

## v0.12.2での変更

CHANGELOG の v0.12.0節・v0.12.1節・v0.12.2節に、テレメトリ（匿名ハートビート・インストールレシート・OTLP エクスポート）の記述は見当たりません。v0.11.1 から v0.12.2 までの仕様書・ガイドの差分で確認できた変更は次のとおりです。

- **`capabilities.telemetry` の `otlp_hosts`**: ポリシーが OTLP メトリクスの送出先ホストを許可リストで指定できます。この scope が統制するのは外向きのハートビートと OTLP エクスポートで、ローカル専用の `telemetry.enabled` の収集は統制しません（`governance.md` 3414-3416行・3418-3421行。上記「[ローカル設定を上書きする2つの経路](#ローカル設定を上書きする2つの経路)」）
- **`telemetry.otlp_endpoints`**: 複数のコレクターを設定できます（既定 `[]`）。詳細は「[複数のコレクター](#複数のコレクターtelemetryotlp_endpoints)」を参照してください
- **メトリクスのリソース属性 `kirocrew.harness`**: 設定された既定のハーネスが、メトリクスのリソース属性に加わっています（`metrics.md` 385-409行）。ハートビートの 5 フィールドには変更がありません
- **`PRODUCT_METRICS`**: 送出先ごとの絞り込みのプリセットで、アプリ内の推奨（tips・Explore・機能動画・マイルストーン）のメトリクス名が列挙されています。tip ID・動画 ID・タイムスタンプ・tip の本文は含まれないと、ガイドは記述しています（`telemetry-otlp-export.md` 397-444行）
- **Settings > Developer の Telemetry タブ**: Developer Mode が廃止され、Settings > Developer が常に Telemetry を含むタブを表示します（CHANGELOG v0.12.0節 232行）。タブの内容は一次情報で確認していません

匿名ハートビート（5 フィールド）、インストールレシート、無効化の 3 経路、CI／`KIROCREW_HOME` による自動無効化、初回送信の保留、session-pulse アンケートの記述は、README の該当節（256-338行）と仕様書で、v0.11.1 から変わっていません。公式 configuration ページの `telemetry.enabled`（118行）の記述も同じです。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/governance.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/metrics.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/telemetry-otlp-export.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）／CHANGELOG.md v0.12.0節 232行（`b659923`）

## v0.11.1での変更

v0.9.0 から v0.11.1 までで、本ページの範囲の変更は次の 1 点です。CHANGELOG v0.10.0節・v0.11.0節・v0.11.1節に、テレメトリ（匿名ハートビート・インストールレシート・OTLP エクスポート）に関する記述は見当たりません。

- **MCP ゲートウェイ daemon（`gatewayd`）が同意状態を再確認します**（v0.11.0 タグで確認でき、v0.10.0 タグにはありません。CHANGELOG・Release 本文に説明なし）: `daemon/sweepers.py` の `_telemetry_consent_sweeper` が、`gatewayd` の `_CONSENT_SWEEP_SECS`（同意の再確認間隔の半分。15 秒）ごとに同意を読み直します。メトリクスの同意が取り下げられると、アイドル状態の daemon も 1 ティックと設定の読み取りの後に export を止めます（30 秒の窓の内側）。同意のない daemon は何も組み立てず、何も export しません（`metrics.md` 274-283行。v0.12.2 では 284-293行）
- **daemon のリソース属性**: `kirocrew.process.role=gatewayd` が付きます。ほかのプロセスには付きません。これにより、daemon の系列（たとえば `kirocrew.process.memory.rss_bytes`）をメインプロセスの系列から `process.pid` の結合なしで分けて照会できます（`metrics.md` 288-291行・384行。v0.12.2 では 298-301行・394行）
- これらは②のメトリクス／OTLPエクスポート（`telemetry.enabled`）の仕組みで、①の匿名ハートビートの同意とは別です

匿名ハートビート、インストールレシート、`capabilities.telemetry` の POLICY LAYER ONLY、初回送信の保留、session-pulse アンケートの記述は、v0.11.1 の一次情報でも内容が変わっていません。`telemetry.enabled`／`telemetry.otlp_endpoint`／OTLP パッケージの 3 つの独立したスイッチ、`service.instance.id` の記述も v0.11.1 では同じでしたが、v0.12.2 では送出先の設定とポリシーの制限が広がっています（[v0.12.2での変更](#v0122での変更)）。本節の行番号は v0.11.1 の行です。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/metrics.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

## 送られないもの

プロンプト・モデルの応答・ファイル内容・ファイルパス・リポジトリ／ブランチ名・認証情報・環境変数・ホスト名・ユーザー名・IPアドレスは**決して送信されません**。受信側のCDNは**クライアントIPアドレスをログに記録しない**設定になっており、ログ配信にそのフィールドが含まれないため、IPは一切保存されません。

## 未確認事項

- アンケートが利用者に表示される条件と画面上の位置（「アプリ内 session-pulse アンケート」）
- v0.12.2 までの公式 configuration ページ・README（`telemetry.enabled` はローカルのみ）と、仕様書・ガイド（OTLP で送出できる）の記述の食い違いは、解消しました。v0.14.3 の公式 `configuration/`（Page updated 2026-12-07）121・192行と README 362-372行は、`telemetry.enabled` が性能メトリクスを制御し、公開ビルドが製品メトリクスを Kiro telemetry に送ると記述しています（「[公式とリポジトリの記述](#公式とリポジトリの記述)」）。「ローカルのみ」の記述は、v0.14.3 の公式 `configuration/` と README のどちらにもありません
- Settings の Developer > Telemetry タブの内容。CHANGELOG 0.14.2節 41行は、**Settings → Developer → Telemetry → Spend** が Bot 自身の作業を **Bots** の下に出すと記述しています（Spend タブがあること）。`metrics.md` 1343-1351行の Telemetry パネル（Latency・Startup・Spend・Context のタブ）と同じ画面かは未確認です
- 本ページの匿名ハートビートの記述は、v0.12.2 タグ（`b659923`）と v0.11.1 タグ（`fe6f5be`）の README「Anonymous usage telemetry」節（本文は v0.9.0 タグ `99e6253` と同一）で確認済みです。この節は v0.8.0 で改訂されており（Install path・First-send flag の項目名、receipt secret、初回送信の保留）、v0.7.2 以前の本ページはその改訂前の記述でした

## 関連リンク

- リポジトリ: <https://github.com/kirodotdev/KiroCrew>（README「Anonymous usage telemetry」節）
- 設定キー: [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)
