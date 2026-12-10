# Shared Crew（公式表示名: Shared Kiro Crew）

> **本ページは Kiro Crew（OSS）の仕様です。**
> Kiro CLI / Kiro IDE / Kiro Web の同名機能とは仕様が異なる場合があります。
> Crew は main ブランチが日次で動く OSS のため、仕様が変わることがあります。

**出典**: <https://kiro.dev/docs/crew/shared-crews/>（Page updated 2026-12-02）
**出典**（Feature Previews の Shared Crew）: <https://kiro.dev/docs/crew/configuration/>（Page updated 2026-12-07）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/shared-crew.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（relay の接続と lease）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/platform-context.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（`agent.kas_api_key_sign_in`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/kas-auth.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（Tailscale・AWS SSM での共有）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（0.13.0・0.14.0・0.14.2 の版節）: <https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（`dashboard.shared_crew` の設定・再起動が必要なキー）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（CLI のサブコマンドの表）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（セキュリティ）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/security.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（Docker）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/docker.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（MCP のガバナンス）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/enterprise-mcp-governance.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（決定記録2件。呼称と意図だけに使う。手順書 §3.5 の条件で引用し、v0.14.3 の `docs/decisions/` にこれらを置き換えた記録が無いことを確認）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/decisions/2026-11-22-a-crew-several-people-use-is-a-shared-crew.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/decisions/2026-11-01-shared-crews-give-each-person-one-role.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

本ページの「公式 N行」は `shared-crews/` の `.md` companion（固定時点の取得分）の行番号、「`shared-crew.md` N行」などは v0.14.3 タグのファイルの行番号です。

---

## 📑 このページの内容

- [概要](#概要)
- [前提条件](#前提条件)
- [使い方（Crew を用意する人）](#使い方crew-を用意する人)
- [使い方（Shared Crew を開く人）](#使い方shared-crew-を開く人)
- [運用（キーの入れ替え・停止・更新）](#運用キーの入れ替え停止更新)
- [Amazon EC2 で動かす場合](#amazon-ec2-で動かす場合)
- [ファイアウォール・プロキシ](#ファイアウォールプロキシ)
- [参加者ができること・所有者に残るもの](#参加者ができること所有者に残るもの)
- [Tailscale・AWS SSM での共有（Preview・既定オフ）](#tailscaleaws-ssm-での共有preview既定オフ)
- [設定](#設定)
- [セキュリティ上の注意](#セキュリティ上の注意)
- [トラブルシューティング](#トラブルシューティング)
- [制限事項](#制限事項)
- [出典間の食い違い](#出典間の食い違い)
- [v0.14.2 での変更](#v0142-での変更)
- [Kiro CLI との違い](#kiro-cli-との違い)
- [未確認事項](#未確認事項)
- [関連リンク](#関連リンク)

---

## 概要

公式は、Shared Kiro Crew を「チームで一緒に作業する Kiro Crew」と説明しています。Kiro Crew そのものは自分で選んだマシンで自分で運用し、その上に次の4つが加わります（公式 9-14行）。

1. **Crew の ID**: Crew に Crew API key を割り当てます。Crew の作業は Crew として実行・課金され、個人とは分かれます
2. **AWS Console での接続状態**: Crew ごとの health、最後の heartbeat、接続している人数が見えます
3. **Kiro が管理するリモートアクセス**: 追加したチームメンバーは、SSH を設定せずに Kiro Crew のデスクトップアプリから Crew を開きます
4. **Kiro Crew 内の利用者の帰属表示**: 誰がセッションを始めたか、メッセージを送ったか、判断を承認したかが見えます

準備は2つに分かれます。管理者が Kiro console で Crew と API key を作り、Crew を動かすマシンに Kiro Crew を入れて接続し、チームメンバーを追加します。チームメンバーはデスクトップアプリを入れ、各自の Kiro login でサインインして Crew を開きます（公式 16行）。公式は、API key を作った後に、このページのリンクをリモートのマシンに届くローカルの Kiro Crew か Kiro CLI に渡すとセットアップを任せられる、とも書いています（公式 18行）。

### 共有の経路は2つあります

一次情報は、1つの Crew を複数の人で使う経路を2つ記述しています。経路によって Preview かどうかの記述が異なります。

| 経路 | 人を追加する場所 | Preview・既定 | 出典 |
|---|---|---|---|
| ① Kiro relay の Shared Kiro Crew（AWS Console で作る Crew） | AWS Console の Crew のページの **Users** タブ（IAM Identity Center の人） | 公式 `shared-crews/` に Preview・Feature Previews の記述はありません。CHANGELOG 0.14.0節は、Shared Crew がオンのときに参加者が Bots・apps・設定を所有者と同じように使えるという項目（221行）を、Feature Previews（Preview）の見出し（217行）の下に置いています。仕様書は、relay のチームメンバーは control plane が付与する経路で、Shared Crew の preview を待たないと書いています（`shared-crew.md` 795-797行） | 公式 `shared-crews/`、`shared-crew.md` 650-669・795-797行 |
| ② Tailscale・AWS SSM での共有 | Crew の **Settings → People** | **Preview・既定オフ**（Feature Previews の Shared Crew。所有者だけが切り替えられ、Gateway の再起動後に有効） | 公式 `configuration/` 204-206・217行、`shared-crew.md` 36-56・795-797行、`remote-and-mobile.md` 1002-1004行 |

②は「[Tailscale・AWS SSM での共有（Preview・既定オフ）](#tailscaleaws-ssm-での共有preview既定オフ)」で扱います。手順7の帰属表示の表示条件は、公式と仕様書で記述が異なります（「[出典間の食い違い](#出典間の食い違い)」）。

### 呼称

> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。**

同じ機能を別の名前で呼ぶ出典があります。

| 出典 | 呼称 |
|---|---|
| 公式 `shared-crews/` | H1 は「Shared Kiro Crew」、本文は「shared Crew」 |
| 公式 `configuration/` 206行 | Feature Previews のスイッチ名「Shared Crew」 |
| リポジトリ（決定記録 `docs/decisions/2026-11-22-a-crew-several-people-use-is-a-shared-crew.md` 8行） | 人が読む箇所では「Shared Crew」（複数形 Shared Crews）と呼び、「Team Crew」とは呼ばない |
| 仕様書（`shared-crew.md` 420-421・2201行） | 内部の値は `relay_team`・`TEAM`。Crew switcher では `TEAM` の Crew を「Shared」、`PERSONAL` の Crew を「Private」と表示 |

本サイトは見出しに両方を書き、本文ではリポジトリの呼称「Shared Crew」を使います。

## 前提条件

公式 `shared-crews/`「What you need」（20-35行）の記述です。

- **IAM Identity Center が必須**です。**credit pool でのみ動きます**（公式 22行）
- Crew を動かすマシン（Amazon EC2 インスタンス、サーバー、クラウドデスクトップなど）が要ります。公式は、Crew だけが使うマシン、少なくとも Crew だけが使う OS アカウントを使うよう書いています。理由は、Crew のセッションがそのアカウントで動くためと説明しています（公式 24行）
- Crew ごとに seat を1つ持ち、チームメンバーが Crew で行うことはすべて Crew に課金されます。Crew を作ると credit pool から seat が割り当たり、credit pool の無いアカウントでは Crew を作れません（公式 33行）
- **AWS Console → Kiro → Controls** の **MCP** 節で **MCP tools** が **On** であることを確かめます。Kiro Crew 自身のツール（スケジュール実行・サブエージェント・メモリなど）は MCP サーバーとしてセッションに届くため、MCP がオフの間はセッションが動いてもそれらのツールが欠け、エラーは出ません（公式 35行）。リポジトリのガイド `docs/guides/enterprise-mcp-governance.md` 14-20行も、MCP ガバナンスの下では `spawn_run`・`cron_add`・`learn_add` などが黙って欠け、`kirocrew doctor` は MCP サーバーを healthy と報告すると記述しています

> ⚠ **警告（公式 26行）**: 追加した全員が、マシンに対して同じアクセスを持ちます。Crew のセッションは1つの OS アカウントで動くため、誰がセッションを始めても同じファイル・リポジトリ・ツール・認証情報・設定を使います。このリリースには人ごとの権限がありません。マシンの所有者だけが、terminal・保存済みシークレット・Crew に到達できる人の管理などを持ちます。

公式の IAM Identity Center・credit pool・seat の記述に対応する記述は、リポジトリ（`docs/`・`README.md`・`CHANGELOG.md`）に見つかりませんでした。

## 使い方（Crew を用意する人）

公式 `shared-crews/` の手順1〜7（37-130行）の要約です。順序は公式のとおりです。コマンドの全文は公式ページを参照してください。

| 手順 | 内容 | 公式の行 |
|---|---|---|
| 1. Crew を作る | **AWS Console → Kiro → Shared Crew** で **Create crew**。名前は3〜43文字の英小文字・数字・ハイフン（先頭と末尾は英数字）で、後から変えられません。チームメンバーは Kiro Crew のアプリでこの名前を見ます。説明は任意です | 39-41 |
| 2. Crew API key を作る | Crew の **Crew configuration → Setup values → Other hosts** タブの **Crew API keys** で **Create new API key**。キーはこのときだけ表示されます。キーは Crew の ID で、マシンが推論と Kiro への接続に使います。チームメンバーはキーを扱わず、各自の Kiro login でサインインします | 45-47 |
| 3. マシンに Kiro Crew を入れる | ワンライナーでインストールし、`kirocrew doctor` で確かめます。他のインストーラは公式 `installation/`（本サイトの [03_deployment/01_installation.md](../03_deployment/01_installation.md)） | 51-57 |
| 4. マシンを接続する | 下の表の設定をし、最後に `kirocrew restart`（サービスで動かしている場合は `sudo systemctl restart kirocrew`） | 61-100 |
| 5. 接続を確かめる | console の Crew のページで **Health** が Not connected から Healthy に、**Connection** が Connected になり、**Last heartbeat** が毎分更新されます。heartbeat が遅れる・再接続中は Degraded。再起動から1〜2分かかることがあります。Crew configuration に登録時刻・マシン・Kiro Crew の版・Crew API key で接続していることが出ます | 104 |
| 6. チームメンバーを追加する | **Users** タブの **Add users** で、IAM Identity Center の人を検索して追加します。外すときは **Remove**。外した人は以後 Crew を開けず、接続中なら5分以内にアクセスが終わります | 110・116 |
| 7. 誰が何をしたかを見る | 他の人が参加すると、セッション一覧が開始した人を示して自分の分で絞り込めるようになり、メッセージと承認に人の名前が付き、開いているセッションに今いる人が表示されます。自分以外が参加するまで表示は変わりません | 120-128 |

手順4で設定するもの（公式 63-93行）:

| 設定 | 用途 | 公式の記述 |
|---|---|---|
| `~/.kiro/crew/.env` の `KIRO_API_KEY` | 推論用のキー | ファイルは `chmod 600`。サービスで動かす場合、シェルの `export` では足りません（サービスはシェルの環境を継がない、と公式が理由を書いています） |
| `agent.kas_api_key_sign_in` を `true` | Kiro Crew 自身のエンジンが `KIRO_API_KEY` を使うようにする（既定オフ） | 反映は手順4の最後の再起動 |
| `tunnel.relay_lease_url` | 接続先（lease）のアドレス | Kiro console の Region（`us-east-1`、欧州は `eu-central-1`）に従い、マシンが動く Region には従いません。console の **Other hosts** タブがアドレス入りのコマンドを表示します |
| `tunnel.relay_lease_credential` | キーを置いたファイルのパス | ファイルは `umask 077` で作り、Crew を動かすアカウントだけが読めるようにします |
| `tunnel.relay_lease_token_type` を `API_KEY` | キーの種類 | ― |
| `kirocrew remote-control on` | リモートアクセスをオンにする | ― |

- 接続は `tunnel.relay_lease_credential` のファイルからだけキーを読み、`.env` からは読みません。`.env` の `KIRO_API_KEY` は推論用です。**キーは両方の場所に要ります**（公式 91行）
- このマシンでは Kiro にサインインしません（Crew は自分のキーで動き、人のサインインは関わらない、と公式が書いています。公式 93行）
- 公式は、`.env` の変更は Gateway を完全に止めて起動し直さなくても稼働中に反映されると書いています（原文は "normally" の限定付き）。ただし Gateway のログに `Key KIRO_API_KEY in .env is not applied to the process environment` が出たら、起動元（シェル・サービス・コンテナ）の値が優先されています。起動元から外し、Gateway を完全に止めてから起動します。サービスが値を継ぐのは unit か `/etc/kirocrew/kirocrew.env` だけです。ダッシュボードからの再起動は Gateway の環境を保つので、値は消えません（公式 70行）
- 再起動後の確認: `kirocrew doctor` の `auth owner` 行が `KIRO_API_KEY` を示し、Crew のダッシュボードの **Settings → Kiro account** が「Running on KIRO_API_KEY」と表示します。`kirocrew kas whoami` は「Not signed in to Kiro Crew.」のままで、次の行がキーを示します（公式 95-100行）
- console は presence（最後の heartbeat・今の接続人数）だけを表示し、セッションやその内容は表示しません（公式 106行）

リポジトリ側の記述:

- `agent.kas_api_key_sign_in`（既定オフ、再起動が必要）がオンで、保存済みのサインインが無く、`KIRO_API_KEY` が Gateway の環境かデータホームの `.env` にあるとき、エンジンがキーでサインインします。**保存済みのサインインがあれば、期限切れでもそちらが優先されます**。キーは保存済みのサインインではないため Sign out では止まらず、止めるには設定を `false` にして再起動します（`kas-auth.md` 36-47・66-68行）。CHANGELOG 0.14.0節 95行は、この設定にダッシュボードのスイッチが無いと記述しています
- `tunnel.relay_enabled` が未設定のとき、`tunnel.relay_lease_credential` が `kiro-sign-in` 以外の資格を指し、`tunnel.relay_lease_token_type` が `API_KEY`（チームのキー）であれば Crew は relay で host します。`kirocrew remote-control on` は `true`、`off` は `false` を保存します（`platform-context.md` 1183-1196行）
- lease client は `tunnel.relay_lease_credential` が指す資格（`secret://NAME` かファイル。値そのものではない）で lease を更新します。`tunnel.relay_lease_url` が空なら Region の組み込みの URL を使い、Region を指定しなければ us-east-1 です。lease の更新が送る接続人数は relay 経由で WebSocket を開いている人の数で、1人が2つのタブを開いても1と数えます（`platform-context.md` 1227-1247行）

## 使い方（Shared Crew を開く人）

公式「Opening a shared Crew」（132-146行）の記述です。

- Kiro Crew のデスクトップアプリ（macOS の Apple Silicon と Intel、Windows x64、Linux の .deb・.rpm・AppImage）を入れ、Crew に追加された Kiro login でサインインします。Crew API key もマシンへの SSH も要りません（公式 134-142行）
- サインインすると、上部のヘッダの Crew switcher と **Settings → Remote Crew** に共有された Crew が出ます。新しい Crew に追加されるとベルで知らされます。Crew はオンラインの間だけ開けます。マシンが接続してからアプリがオンラインと表示するまで1〜2分かかることがあります（公式 144行）
- 公式の注意（146行）: 全員が同じ環境・同じアクセスで作業します。自分のメッセージ・Crew の応答・名前とプロフィールは、他の参加者と管理者に見えます。利用は Crew を作った AWS アカウントに課金されます。Crew の中で個人のアカウントをツールに接続すると、全員の作業がその人として動きます

仕様書の記述: Crew switcher の relay の群は「Remote Crews」という見出しで、`TEAM` の Crew の行は「Shared」、`PERSONAL` の Crew の行は「Private」と表示されます。Remote Crew の「Shared with me」節も同じ2つの語を使います（`shared-crew.md` 2191-2204行）。

### ブラウザで開けるか（未確認）

仕様書は、relay 経由で開く Crew（Crew switcher の「Remote Crews」の行）について、ブラウザでも開けると記述しています。開く人が自分のダッシュボードをブラウザで開いている場合、行の Connect を選ぶとダッシュボードが新しいタブを開き、開く人の PC のゲートウェイがトークンを発行して、開くたびに別のオリジン `http://kcr-<sid>.localhost:<port>` で Crew を中継します。この要求はダッシュボードの所有者だけが出せ、ローカルからの直接の要求に限られます（`shared-crew.md` 2209-2217行）。

ただし、この記述が AWS Console で作る Shared Kiro Crew にも当てはまるかは未確認です。仕様書は `TEAM` 型の行を「Shared」と表示すると書いていますが（同 2201行）、`TEAM` 型が AWS Console の Crew かどうかを書いていません。公式 `shared-crews/` が書いている開き方は、デスクトップアプリだけです（公式 13・134・144行）。

## 運用（キーの入れ替え・停止・更新）

公式「Managing your Crew」（148-156行）の記述です。

- **キーの無停止の入れ替え**: 新しいキーを **Create new API key** で作り、マシンを新しいキーに移してから古いキーを消します。**Rotate は使いません**（既存のキーをすぐ消すため、マシンが新しいキーを持つまで接続できなくなる、と公式が書いています）。キーを消すと、そのキーを使うマシンは接続できなくなります（公式 150行）
- **マシンを新しいキーに移す**: `kirocrew config get tunnel.relay_lease_credential` でキーのファイルのパスを確かめて上書きし、`.env` の `KIRO_API_KEY` も新しいキーにしてから再起動します。手順4の他の設定は繰り返しません（公式 152行）
- **リモートアクセスを止める**: マシンで `kirocrew remote-control off` を実行すると数秒以内に止まります。console で Crew を削除すると、キーと新しい接続はすぐ止まり、元に戻せません。マシン上の Kiro Crew とデータは止まらず残り、片付けは利用者が行います（公式 154行）。仕様書も、`off` は `tunnel.relay_enabled: false` を書き、稼働中の Gateway は再起動なしで数秒以内に relay を止めると記述しています（`modules/cli.md` 449行）
- **更新のたびに再起動**: 稼働中の Gateway がインストール済みの版より古い間、`kirocrew status` は `version_skew` を報告します。再起動は heartbeat とスケジュール実行を一時止めるので、先に `kirocrew status` でアクティブなセッションを確かめます。更新や設定のリセットの後は `kirocrew doctor` を再び実行し、`auth owner` 行が `KIRO_API_KEY` を示すことを確かめます（公式 156行）

## Amazon EC2 で動かす場合

公式「Running your Crew on Amazon EC2」（158-204行）の記述です。サービス化の一般的な手順は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)、インストールは [03_deployment/01_installation.md](../03_deployment/01_installation.md) を参照してください。

| 項目 | 公式の記述 |
|---|---|
| OS | Amazon Linux 2023（公式 162行） |
| サイズ | 4 vCPU・16 GB メモリから（個人の Crew には十分）。同時にセッションを動かす人が増えるなら大きくします。理由は、Kiro Crew がコア数とメモリからセッションの上限を決めるためと公式が説明しています（公式 163行） |
| ディスク | ダウンロードするモデル用に約2 GB の空き（memory-search モデルが約610 MB）（公式 164行） |
| 接続 | AWS Systems Manager Session Manager で接続し、inbound ポートを開けません（ダッシュボードは loopback だけで待ち受けるため、と公式が書いています）。インスタンスロールに `AmazonSSMManagedInstanceCore` ポリシーが要ります（公式 165行） |

- Session Manager は `~/.bashrc` を読まない `sh` を開くため、インストール後に `kirocrew` が「command not found」になります。`bash -l` を先に実行するか、Session Manager の **Preferences → Linux shell profile** を `exec bash -l` にします。`/usr/local/bin` へのリンクは Crew を動かすアカウント用で、他の人も使うマシンでは作りません（公式 167-173行）
- インストール後に `kirocrew setup` を1回実行してから `kirocrew doctor`。試すだけなら `kirocrew gateway`（端末を閉じると止まる）、動かし続けるなら `kirocrew service install` でサービスにします。サービスは `/etc/environment`・`/etc/profile.d` を読みません。キーを `~/.kiro/crew/.env` に置くのはこのためと公式が書いています（公式 175-179行）
- 手で起動した Gateway がポートとロックを持っていると、サービスは exit code 78 で失敗します。サービスを入れる前に `kirocrew stop` で止めます。サービスの状態は `kirocrew service status` が active (running) と表示します（公式 181行）
- Pods と cgroup の資源制限には user systemd session が要ります。`sudo loginctl enable-linger $(id -u)` で有効にします（公式 183-187行）
- 所有者が自分で Crew のダッシュボードを開くときは、Session Manager のポート転送で `localhost` の 5476 番ポートを手元に転送し（ポートを変えていなければ 5476）、マシンで `kirocrew token --ttl 2h` を実行して表示されたリンクを開きます。チームメンバーはデスクトップアプリから開くので、これらは要りません（公式 189-197行）
- 不調のときの確認の順序: `kirocrew service status` → ログ（`kirocrew logs -f` または `~/.kiro/crew/gateway.log`）→ `kirocrew doctor` → console の Health（公式 199-204行）

## ファイアウォール・プロキシ

公式「Running behind a firewall or proxy」（206-217行）の記述です。443 番ポートの outbound の HTTPS と WebSocket を、IP アドレスではなく名前で許可します。

| 場所 | 許可する名前（443 番） |
|---|---|
| Crew を開く側 | `*.kiro-relay.us-east-1.on.aws`（Crew を開く）と `management.us-east-1.kiro.dev`（Crew の一覧）。Frankfurt は `eu-central-1` の同じ名前 |
| Crew を動かすマシン | `host.us-east-1.relay.kiro.dev` と `management.us-east-1.kiro.dev`。Frankfurt は `eu-central-1` の同じ名前 |

- Remote Crews は `on.aws` 配下の新しいアドレス形式へ移行中です。表の `kiro-relay` の名前を許可し、`*.on.aws` 全体は許可しません（公式 208行）
- Crew を動かすマシン側の名前はこの移行で変わりません。開く側では、既存の設定が旧アドレス `*.us-east-1.relay.kiro.dev` を使い続けるので、旧アドレスが廃止されるまで許可を残します（公式 217行）

## 参加者ができること・所有者に残るもの

公式は、このリリースには人ごとの権限が無く、追加した全員が同じ OS アカウント・同じファイル・リポジトリ・ツール・認証情報・設定で動き、Crew のすべてのセッションを見られると書いています（公式 26・112行）。追加した人は AWS アカウント配下の利用者で、Crew に渡したものを見る・使う・変える・共有できます。Crew の中で1人がサインインしたツールは全員のセッションで使われるため、公式は共有アカウントやサービスアカウントを勧めています。Crew の動作、追加した人の行為、アクセスの更新、利用料金の責任は AWS アカウント側にあります（公式 114行）。

仕様書 `shared-crew.md` はさらに詳しく次のように記述しています。

- **参加者（teammate）の範囲**: AWS SSM の招待のゲスト、Kiro relay が検証したチームの Crew のメンバー、Tailscale で入った共同作業者です。ロールがオフの間、**参加者は所有者の権利を持ち、Terminal のルート以外のすべて**（Bots と Bot Dashboards、Trust と YOLO を含む承認モード、apps、更新、設定）を使えます。参加者のダッシュボードのソケットは所有者のソケットで、エージェントの質問カードを含む所有者向けの通知をすべて受け取ります（650-669行）
- **マシンの所有者に残るもの**（675-715行）
  - Terminal。仕様書は、Terminal は UI の境界でありサンドボックスではないと書いています（YOLO・cron のスクリプト・App のインストールは参加者に開かれていて、ホストにも届くため）
  - relay が経路だけでリモートの呼び出しを拒否するルート（リモートインスタンス、Crew のローカルトークンとサインインリンク、vault、App のシークレット、shutdown など）
  - チャネルの接続の書き込み、cron ジョブへのシークレットの付与
  - Crew に到達できる人の管理（招待の一覧・作成・取り消し、アクセスのカード、preview の切り替え、モバイルの設定、Remote Control のオフ、`dashboard.shared_crew`・`dashboard.tailscale`・`instances`・`tunnel` 配下の設定）
- **秘匿化**: 参加者は秘匿化では所有者として扱われません。所有者が秘匿化をオフにしても、それは所有者だけが見るものに効き、参加者には全面的に秘匿化して送られます（729-741行）
- **帰属**: 参加者は自分の ID を保ち、監査の行と帰属は所有者ではなくその人を名指します（784-786行）
- CHANGELOG 0.14.0節 221行（Feature Previews の見出しの下）も、Shared Crew がオンなら参加者は Bots・Bot Dashboards・apps・設定を所有者と同じように使え、Terminal と Crew に到達できる人の管理は所有者に残ると記述しています。同 231行は、参加者の割り込みメッセージに名前が付くこと、承認カードの Raised by と保存された lesson が実行中のターンの人を示すこと、参加者の **Settings → Kiro account** と Credits のカードが「Crew は全員分この Kiro アカウントで動く」と表示することなどを記述しています

決定記録 `docs/decisions/2026-11-01-shared-crews-give-each-person-one-role.md`（6-7行）は、運用者が `people_policy.json` を作ると1人に1つのロールが割り当たり、ファイルが無ければ全員が今と同じ権利を持つ、と記述しています。`people_policy` の語は `docs/system-specs/`・`docs/architecture/`・`docs/guides/` に無く、本サイトはこの決定記録を現行の挙動として扱いません（`shared-crew.md` 25-26行は「このリリースでは権限のスコープ分けが無い」と記述）。

## Tailscale・AWS SSM での共有（Preview・既定オフ）

**Preview・既定オフ**の経路です。

- **有効にする方法**: 所有者が **Settings → Developer → Feature Previews** で **Shared Crew** をオンにして Gateway を再起動するか、Gateway の環境に `KIROCREW_SHARED_CREW_PREVIEW=1`（ちょうど `1` のときだけ）を設定します。config のフィールドではなく、エージェントはオンにできません（公式 `configuration/` 206行、`shared-crew.md` 36-56行、`remote-and-mobile.md` 1002-1004行）
- オンにすると **People** タブが現れ、Tailscale でこのマシンを共有できます。入れる人を決めるのは Tailscale で、招待した人だけでなく Tailscale のアクセスルールがこのマシンに到達させる人も入れます。所有者だけが招待と取り消しをできます（公式 `configuration/` 206行。仕様書 `shared-crew.md` 12-23行も「Tailscale が唯一のアクセスの権限者で、AWS SSM のリンクがもう1つの経路」と記述）
- Shared Crew がオンのとき **Let teammates join over AWS SSM**（再起動後に適用）で、**Invite** に **AWS SSM** タブが加わり、1回限りのリンク（one-time link）で同じ AWS アカウントのチームメンバーが Crew を開けます（公式 `configuration/` 217行）
- 最初の招待の前に、相手がすべてのセッションと Crew のメモリ（件数付き）を見られることの確認が1回出ます（`shared-crew.md` 626-631行）。共同作業者が接続中・作業中の間は、Gateway がホストをスリープさせません（Keep awake。同 633-643行）
- 公式 `shared-crews/` 130行は、Settings に **People** タブがあれば所有者が Tailscale か AWS Systems Manager でマシンを共有でき、所有者がオンにするまでオフで、デスクトップアプリから開くチームメンバーには不要と書いています。この経路で追加した人は、**People** か Tailscale の tailnet から外します
- `shared-crew.md` 795-797行は、SSM と Tailscale の経路は Shared Crew の preview がオンの間だけ存在し、relay の参加者（経路①）は preview を待たないと記述しています

Tailscale の直接リンク（既定オフ）など、v0.12.2 時点の詳しい記述は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md) の「v0.12.2での変更（通知・Shared Crew）」を参照してください。

## 設定

値（既定値）は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md) の「[v0.14.1〜v0.14.3での変更](../04_reference/02_configuration-keys.md#v0141v0143での変更)」の「[Shared Crew に関わる設定](../04_reference/02_configuration-keys.md#shared-crew-に関わる設定)」にまとめています。本ページに関係する設定は次のとおりです。

- `agent.kas_api_key_sign_in`（既定オフ）
- `tunnel.relay_lease_url`・`tunnel.relay_lease_credential`・`tunnel.relay_lease_token_type`
- `dashboard.shared_crew.*`（Fair admission の上限、Tailscale の直接リスナー、AWS SSM のリスナーなど）
- 環境変数 `KIROCREW_SHARED_CREW_PREVIEW`

`tunnel.relay_lease_*` の3キーは、設定の仕様書 `modules/config.md` に記載がありません。記述は `platform-context.md`・`kas-auth.md` と公式 `shared-crews/` にあります。

## セキュリティ上の注意

出典に明記されているものだけを挙げます。セキュリティ全体は [09_security.md](09_security.md) を参照してください。

| 注意 | 出典 |
|---|---|
| 追加した全員がマシンへの同じアクセス（ファイル・リポジトリ・ツール・認証情報・設定）を持ち、人ごとの権限はありません | 公式 26・112行、`shared-crew.md` 25-26行 |
| Crew だけが使うマシンか OS アカウントを使います | 公式 24行 |
| Crew の中で1人がサインインしたツール、接続した個人のアカウントは全員のセッションで使われます | 公式 114・146行 |
| メッセージ・応答・名前とプロフィールは、他の参加者と管理者に見えます | 公式 146行 |
| API key は1回だけ表示されます。キーのファイルは `umask 077`、`.env` は `chmod 600` で作ります | 公式 45・66・81行 |
| Rotate は既存のキーをすぐ消します | 公式 150行 |
| console で Crew を削除しても、マシン上の Kiro Crew とデータは残ります | 公式 154行 |
| EC2 では inbound ポートを開けず Session Manager で接続します | 公式 165行 |
| 参加者は Terminal 以外の所有者の権利（Trust・YOLO を含む承認モード、apps、設定）を持ちます。Terminal は UI の境界でサンドボックスではありません | `shared-crew.md` 659-669・675-678行 |
| 参加者には秘匿化が全面的に適用されます（所有者のオフは所有者だけに効く） | `shared-crew.md` 729-741行 |
| `agent.kas_api_key_sign_in` の経路では、エージェント自身のコマンドもキーを読めます | `kas-auth.md` 69行 |
| Shared Crew がオンの間、Connected computers はオフです。理由は、チームメンバーのチャットが他の人のコンピュータに届くことを所有権の検査がまだ防げないため、と仕様書が書いています | `shared-crew.md` 75-76行、`config.md` 1840-1846行 |
| Fair admission の人ごとの cgroup slice の保証は `best_effort` です（作業が Gateway と同じ uid で動くため、と仕様書が書いています） | `security.md` 3132-3140行 |
| ワークロード（`KIROCREW_WORKLOAD_IDENTITY=spiffe`）として pod で動かす Shared Crew は内側のサンドボックスを持たず、コンテナが唯一の境界です | `docs/guides/docker.md` 300-315行 |

## トラブルシューティング

公式「If something isn't working」（219-234行）の表の要約です。

| 症状 | 確認すること |
|---|---|
| CLI の `start` サブコマンドが「invalid choice」になる | 公式は、`kirocrew restart` を使い、前面で動かすなら `kirocrew gateway` を使うと書いています（公式 223行）。`modules/cli.md` のサブコマンドの表（369-449・775行）にも `start` はありません（v0.14.3 タグの表で確認） |
| Session Manager で `kirocrew` が「command not found」 | `bash -l` を実行するか、shell profile を `exec bash -l` にします（公式 224行） |
| Session Manager が `TargetNotConnected`、またはインスタンスが一覧に無い | インスタンスが止まっているか、ロールに `AmazonSSMManagedInstanceCore` がありません（公式 225行） |
| サービスが exit code 78 で `failed`、ログに `gateway.lock is held by pid` | 手で起動した Gateway が動いています。`kirocrew stop` の後に `sudo systemctl restart kirocrew`（公式 226行） |
| ログに `cgroup v2 scope enforcement unavailable` | user systemd session がありません。`sudo loginctl enable-linger $(id -u)`（公式 227行） |
| Health が Not connected か Degraded のまま | `tunnel.relay_lease` の3つの設定、キーのファイルがキー全体を持つこと、console でキーが消されていないことを確かめ、再起動して2分待ちます。lease のアドレスの Region が違うと、ログに `lease renewal failed` と `ClientConnectorDNSError` が出ます。キーが拒否されると `~/.kiro/crew/gateway.log` に `HTTP 401` を含む行が出ます。正常な接続は既定のログレベルで何も出さないため、ログが静かなことだけでは接続を確かめられません（公式 228行） |
| lease のアドレスをブラウザで開くと `<UnknownOperationException/>` が表示される | 想定どおりの表示です。アドレスは API のエンドポイントで、Web ページではありません。ログを確かめます（公式 229行。`.md` companion ではコード表記の中身が空で、表示の文字列は同じ取得分の HTML で確かめました） |
| Crew は接続するが、セッションがサインインを求める、または「Not signed in to Kiro.」と返す | Crew のキーが使われていません。**Settings → Kiro account** を開き、「KIRO_API_KEY is set, but Kiro Agent is not using it」なら `agent.kas_api_key_sign_in` を `true` にして再起動します。それ以外なら `.env` に `KIRO_API_KEY` があるかを確かめます（公式 230行） |
| セッションは動くが、スケジュール実行・サブエージェント・メモリなどのツールが無く、`kirocrew doctor` は MCP サーバーを healthy と報告する | アカウントの MCP がオフです。**AWS Console → Kiro → Controls** の **MCP** 節で **MCP tools** をオンにして再起動します（公式 231行） |
| ログに `Key KIRO_API_KEY in .env is not applied to the process environment` | 起動元が `KIRO_API_KEY` を設定しています。起動元から外し、Gateway を完全に止めてから起動します（公式 232行） |
| チームメンバーに Crew が見えない | **Users** タブにいること、その IAM Identity Center の login でアプリにサインインしたこと、アプリが最新の版であることを確かめます。ファイアウォールの内側なら、Crew の一覧用の `management` の名前を許可します（公式 233行） |
| Crew は一覧に出るが開けない | Crew がオフラインか、チームメンバーのネットワークが `kiro-relay` の名前を塞いでいます。console の Health を確かめ、マシンで Kiro Crew を再起動します（公式 234行） |

## 制限事項

- このリリースには人ごとの権限がありません（公式 26・112行、`shared-crew.md` 25-26行）
- 仕様書は Shared Crew を「Status: proof of concept」と記述しています。すべてのスイッチが既定のままなら、Gateway は1人で運用する Crew として動き、直接の tailnet リスナーは何も bind しません（`shared-crew.md` 32-34行）
- Shared Crew がオンの間、Connected computers はオフです（`shared-crew.md` 75-76行）
- `dashboard.shared_crew` の設定キーではない、モジュール定数（`config.sections_shared_crew`）の上限（人ごとのサブエージェント数・キューの深さ・期限・ストレージ・slice の CPU とメモリなど）は、1台のホストで測った proof of concept の試験目標で、製品の約束ではないと仕様書が書いています（`shared-crew.md` 1669-1676行）
- 仕様書は、この build に無いものとして、Enterprise sign-in・人ごとの grant・revocation feed・workload identity・Crew registration・inference budget を挙げ、タスクごとの認可の層は無いと書いています（`shared-crew.md` 2421-2426行）

## 出典間の食い違い

### 帰属表示（誰が何をしたか）の表示条件

> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。**

| 出典 | 記述 |
|---|---|
| 公式 `shared-crews/` 120-128行 | チームメンバーが参加すると、セッション一覧の開始した人と絞り込み、メッセージと承認の名前、セッションに今いる人が表示されます。Preview の条件は書かれていません |
| `shared-crew.md` 443-463行 | セッション一覧の byline と絞り込み、メッセージの byline、presence は Shared Crew preview の一部で、preview がオン・モードが `personal` でない・所有者以外が参加した、のすべてを満たすときだけ表示されます。preview がオフの Crew の relay の参加者には identity row も byline も出ません |
| CHANGELOG 0.14.0節 231行（「Notable fixes」の Shared Crew。Feature Previews の見出しの下ではない） | Shared Crew で、参加者の割り込みメッセージに名前が付き、承認カードの Raised by と保存された lesson が実行中のターンの人を示します。Preview の条件は書かれていません |

### 承認カード・質問カードの扱い

> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。**

| 出典 | 記述 |
|---|---|
| 公式 `configuration/` 206行（Feature Previews の Shared Crew） | 承認と質問のカードは所有者に残ります（Approval and question cards stay with the owner） |
| `shared-crew.md` 664-666行 | 参加者のダッシュボードのソケットは所有者のソケットで、エージェントの質問カードを含む所有者向けの通知をすべて受け取ります |

### 誰が入れるかを決める仕組み

> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。**

| 出典 | 記述 |
|---|---|
| 公式 `shared-crews/` 110・130行 | AWS Console の **Users** タブで IAM Identity Center の人を追加します。Tailscale・AWS Systems Manager での共有は、**People** タブでの別の経路です |
| `shared-crew.md` 12-23行 | 誰が接続できるかはネットワーク（Tailscale）と既存のダッシュボード認証が決めます。Tailscale が唯一のアクセスの権限者で、AWS SSM のリンクがもう1つの経路です |
| `shared-crew.md` 421・433・652-658・795-797行 | Kiro relay のチームの Crew（`relay_team`）と、relay が検証した参加者も経路として記述しています |

### Crew の登録

公式は、console で Crew を作成し、接続後の Crew configuration に Crew が登録された時刻が出ると書いています（公式 39-41・104行）。`shared-crew.md` 2421-2426行は、Crew registration がこの build に無いと記述しています（同 432行は、接続元 `organization` が「この build では `not_offered`」と記述）。両者が同じものを指すかは一次情報から判断できず、本サイトは同一項目として比較しません（「[未確認事項](#未確認事項)」）。

### 課金（billing）と charge

公式は、Crew の作業は Crew API key で Crew として実行・課金され、チームメンバーの利用は Crew を作った AWS アカウントに課金されると書いています（公式 11・33・146行）。`shared-crew.md` 9行は、Shared Crew が実行をそれを依頼した人に charge すると記述しています（同じ節は公平性の文脈）。両者が同じものを指すかは一次情報から判断できず、本サイトは同一項目として比較しません（「[未確認事項](#未確認事項)」）。

## v0.14.2 での変更

- **Fair admission の「Concurrent tasks, whole Crew」を 0 にすると、Crew 全体の上限が外れます**: Fair admission がオンのとき、**Settings → People → Advanced** の「Concurrent tasks, whole Crew」を 0 にすると Crew 全体の上限が外れます。小さいマシンで、2つのターンが動いているだけで3通目のメッセージがキューで期限切れになることがなくなりました（CHANGELOG 0.14.2節 39行）。仕様書の `dashboard.shared_crew.crew_concurrency` の 0 の意味は、v0.14.3 では「Crew 全体の上限なし（`NO_CREW_LIMIT`、1024）。各人の上限が先に効く」です（`shared-crew.md` 1661行）。v0.14.0 の同じ行は 0 を「session start gate の自動の幅」と記述していました。既定値（0）は変わっていません。`config.md` 1830-1831行（v0.14.0 から同一）は v0.14.3 でも、`effective_limits` が `0`（auto）の値を呼び出し側が渡す自動の Crew の幅に対して解決すると記述しています。本サイトは裁定せず、[04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md#shared-crew-に関わる設定) に両併記しています

## Kiro CLI との違い

- Shared Crew の共有・参加者の権利・帰属表示・relay の接続は、Crew Gateway 自身の機能です。AWS Console の Crew のページ、Users タブ、Health、課金は、Kiro のサービス側（AWS Console・Kiro console）の記述で、公式 `shared-crews/` だけが出典です
- 公式は、Crew API key を作った後にこのページのリンクを Kiro CLI に渡すとセットアップを任せられると書いています（公式 18行）。これは Crew のマシンを設定する使い方で、Shared Crew を開く操作ではありません。Kiro CLI 単体の機能は [q-cli-docs](https://github.com/kamogashira-sys/q-cli-docs) を参照してください
- 公式 `shared-crews/` と `shared-crew.md` には、Kiro CLI や Kiro IDE から Shared Crew を開く方法の記述がありません。開く側として書かれているのは Kiro Crew のデスクトップアプリです（ブラウザについては[ブラウザで開けるか（未確認）](#ブラウザで開けるか未確認)）。記述がないことは、できないことの明記ではありません。本サイトは、できる・できないを断定しません
- 名前が似た機能に、画面（ダッシュボード）なしで動かす `kirocrew gateway --headless` と `kirocrew chat --headless` があります（CHANGELOG.md v0.14.0節「Kiro Crew without a dashboard」85-89行）。CHANGELOG はどちらも、その PC で Gateway を起動する機能、またはローカルの Gateway でチャットを実行する機能として書いており、Shared Crew に接続する用途の記述はありません。詳細は [11_interfaces.md の「Crew API とヘッドレスの Gateway」](11_interfaces.md#crew-api-とヘッドレスの-gateway)を参照してください。Kiro CLI のヘッドレス実行は Kiro CLI 単体の別の機能です（[q-cli-docs](https://github.com/kamogashira-sys/q-cli-docs)）

## 未確認事項

- **帰属表示と preview**: AWS Console 経由の Shared Kiro Crew で、手順7の帰属表示が Shared Crew preview のオン・オフに左右されるかは未確認です（上の食い違い。確定には `src/` の解析が要り、今回の承認範囲（S12）の外です）
- **アクセスが終わるまでの時間と heartbeat の間隔**: Users タブから外した人のアクセスが「5分以内」に終わる仕組み（公式 116行）と、heartbeat が毎分という間隔（公式 104行）は、リポジトリの `docs/` に対応する記述が見つからず未確認です
- **ブラウザで開く経路の対象**: 仕様書が書く relay の Crew をブラウザのタブで開く経路（`shared-crew.md` 2209-2217行）が、AWS Console で作る Shared Kiro Crew にも当てはまるかは未確認です（[ブラウザで開けるか（未確認）](#ブラウザで開けるか未確認)）
- **Kiro CLI・Kiro IDE から開けるか**: 公式・仕様書に記述がなく、未確認です
- **`tunnel.relay_lease_*` の既定値と検証**: `modules/config.md` に記載が無く、`platform-context.md` の記述を超える既定値と検証の詳細は未確認です
- **公式だけが出典の事項**: IAM Identity Center が必須であること、credit pool・seat、AWS Console の画面（Create crew・Other hosts・Users・Health）、Crew の名前の規則、ファイアウォールの名前と `on.aws` への移行、EC2 の推奨サイズは、リポジトリに対応する記述が見つからず、リポジトリ側の裏付けは未確認です
- **課金と charge**: 公式の課金（Crew・AWS アカウント）と `shared-crew.md` 9行の charge が同じものかは未確認です
- **Crew の登録**: 公式の console での登録（Crew configuration の登録時刻）と、`shared-crew.md` 2421-2426行がこの build に無いと書く Crew registration が同じものかは未確認です
- **公式 `configuration/` との関係**: 公式 `configuration/` 204行（Page updated 2026-12-07）は「0.12.0 で追加された2つの Preview（Shared Crew・Remote dispatch）には専用のページが無い」と書いたままです。`shared-crews/` との関係を公式は書いておらず、未確認です
- **契約と料金**: Shared Kiro Crew を使える Kiro の契約と料金は、公式ページが credit pool と seat を書く範囲を超えては未確認です

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/shared-crews/>・<https://kiro.dev/docs/crew/configuration/>・<https://kiro.dev/docs/crew/installation/>・<https://kiro.dev/docs/crew/interfaces/cli-reference/>
- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/shared-crew.md>・<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>
- セキュリティ: [09_security.md](09_security.md)
- セッション: [02_sessions.md](02_sessions.md)
- 常駐化・24時間運用: [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md)
- 設定キー: [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)
- 更新履歴: [02_update/01_changelog.md](../02_update/01_changelog.md)
