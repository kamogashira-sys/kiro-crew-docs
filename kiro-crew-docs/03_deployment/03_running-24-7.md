# 常駐化・24時間運用

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://kiro.dev/docs/crew/running-24-7/>（Page updated 表記あり）
**出典**: <https://kiro.dev/docs/crew/features/multi-instance/>・<https://kiro.dev/docs/crew/features/snapshot/>・<https://kiro.dev/docs/crew/system/>
**出典**（Remote Instances の呼称と有効化の2スイッチ）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/instances.md>
（参照: 2026-09-13 / commit `8575209` / 版 v0.6.0）
**出典**（v0.7.0での変更: Remote crews・Fargate・System & storage の改訂）: CHANGELOG.md v0.7.0節、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cloud.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**（v0.9.0での再検証: Remote crew sessions・Fargate・Crew log・Usage・スナップショット・Linuxのサービス管理）: CHANGELOG.md v0.8.0節・v0.9.0節、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cloud.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/instances.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-crew-on-fargate.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/install.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.9.0）: <https://kiro.dev/docs/crew/features/multi-instance/>（Page updated 2026-10-20）・<https://kiro.dev/docs/crew/system/>（Page updated 2026-10-20）・<https://kiro.dev/docs/crew/features/snapshot/>（Page updated 2026-09-11）・<https://kiro.dev/docs/crew/running-24-7/>（Page updated 2026-08-04）
**出典**（v0.11.1での再検証: macOS のサービス・`stop`/`restart`・MicroVM レーン・Usage タブ・リバースプロキシ・Tailscale・Docker）: CHANGELOG.md v0.10.0節・v0.11.0節・v0.11.1節、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/install.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/macos-troubleshooting.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-crew-on-microvm.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/docker.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cloud.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.11.1）: <https://kiro.dev/docs/crew/system/>（Page updated 2026-10-20）・<https://kiro.dev/docs/crew/features/multi-instance/>（Page updated 2026-10-20）・<https://kiro.dev/docs/crew/running-24-7/>（Page updated 2026-08-04）
**出典**（v0.12.2での再検証: `restart --when-idle`・`stop`/`restart`/`service install` の拒否・macOS の再起動・Docker の `BUNDLE_KAS`・Web Push・Shared Crew・ガバナンスによる bind の絞り込み・`resource_limits`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/docker.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/install.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/macos-troubleshooting.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.12.2）: <https://kiro.dev/docs/crew/running-24-7/>（Page updated 2026-10-28。前回の固定時点（2026-08-04 の記録）から本文のどの節が変わったかは、前回の本文が手元に無く特定していません）・<https://kiro.dev/docs/crew/system/>（Page updated 2026-11-12）・<https://kiro.dev/docs/crew/features/multi-instance/>（Page updated 2026-11-11）
**出典**（v0.14.0 での再検証・Remote Crew の既定・Docker の KAS エンジン・LTS の呼称）: <https://kiro.dev/docs/crew/features/multi-instance/>、<https://kiro.dev/docs/crew/system/>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/instances.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/docker.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>（multi-instance・system は Page updated 2026-11-18）
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [ローカルサービス化](#ローカルサービス化)
- [Docker常駐](#docker常駐)
- [リモートホスト](#リモートホスト)
- [モバイルアクセス](#モバイルアクセス)
- [マルチインスタンス](#マルチインスタンス)
- [System & storage（リソース監視とディスク回収）](#system--storageリソース監視とディスク回収)
- [スナップショットと復元](#スナップショットと復元)
- [v0.14.1〜v0.14.3での変更](#v0141v0143での変更)
- [v0.14.0での変更](#v0140での変更)
- [未確認事項](#未確認事項)

---

Crewは、SlackボットやCronジョブ、Task Runnerがデスクから離れても動き続けるよう、継続運用を想定して設計されています。**公式ページが挙げる4つの一般的な運用パターンは、ローカルサービス化・Docker常駐・リモートホスト・モバイルアクセスです**（マルチインスタンス・スナップショットは公式ページの別項目として本ページ末尾に補足します）。

## ローカルサービス化

最も簡単な方法は組み込みのインストーラです。Linuxはsystemdのシステムレベルのサービス、macOSはlaunchdの**ユーザー単位のLaunchAgent**として登録され、SSH切断後も生き続け、クラッシュ時は自動再起動します。**Linuxは起動時（ブート時）に自動起動しますが、macOSはログインしたときに起動し、ブート時には起動しません**（下記「[macOS: ログインするまで Gateway が上がりません](#macos-ログインするまで-gateway-が上がりません)」）。

```bash
kirocrew service install    # ユニットを登録して起動
kirocrew service status     # 稼働状態を確認
kirocrew logs -f            # ライブログを追跡
kirocrew restart            # atomicな再起動（systemd）。macOS（launchd）は `modules/cli.md` が launchctl kickstart -k、公式ページが unload+load と記述（下記の食い違い注記）
kirocrew service uninstall  # 削除
```

Linuxではインストール時にsudoを1回要求してユニットファイルを書きます。**Gateway自身はユーザー権限で動作**し、rootでは動きません。

**sudoのスコープ**: `kirocrew service install` は `sudo tee`（ユニットファイルの書き込み）と `sudo systemctl ...`（daemon-reload・enable・restart）のみを実行します。`kirocrew`本体・MCP・LLMのコードパスはsudo下では動きません。

サービス化を避けたい場合、`tmux` はSSH切断には耐えますが**クラッシュ時の自動再起動・再起動時の自動起動はしません**。

### macOS: ログインするまで Gateway が上がりません

- macOS の `kirocrew service install` は、`~/Library/LaunchAgents/dev.kirocrew.gateway.plist` に**ユーザー単位の LaunchAgent**を書きます（sudo は要りません）。launchd はこれをログインセッションの `gui/<uid>` ドメインに読み込みますが、このドメインは Mac 自体でログインして初めて生じ、SSH ログインでは作られません
- **自動ログインをオフにした Mac（SSH や Tailscale だけで使う Mac mini など）では、再起動後にログインするまで Gateway が上がりません。** ログインすれば自動で上がります。毎回の再起動後に Gateway を上げたい場合は、そのユーザーの自動ログインをオンにするか、再起動のたびに 1 回ログインします
- SSH から確かめるには、`launchctl print "gui/$(id -u)/dev.kirocrew.gateway"` と `lsof -nP -iTCP:5476 -sTCP:LISTEN` を使います（別のポートなら `dashboard.url` や `KIROCREW_PORT` の値に替えます）。ログイン前は前者が `gui` ドメインが見つからないと答え、後者は何も出しません。SSH で `service install` を実行したときに誰もログインしていなければ、ジョブは `user/<uid>` に入ります
- 前回のブートから残った `~/.kiro/crew/gateway.lock` は安全です。ロックは実行中のプロセスが保持し、再起動で解放されるので、削除しません。起動がロックの保持で拒否されたときは、実際に何かのプロセスが保持しています（`lsof ~/.kiro/crew/gateway.lock` で分かります）
- `kirocrew restart` は macOS では `launchctl kickstart -k`（`gui/<uid>`、次に `user/<uid>`）を使い、`unload`+`load` は使わないと、`modules/cli.md` 2462-2466行（v0.12.2）は記述します。Gateway 自身から実行すると `unload` が呼び出し元に SIGTERM を送り、`load` が走らないためと、同行が説明しています。**公式ページは異なる記述です**（下記の食い違い注記）

> **以前の本サイトの記述について**: 本節の冒頭は以前、macOS も「システムレベルのサービス」で「起動時は自動起動する」と書いていました。macOS の LaunchAgent はログイン時に起動します（v0.9.0 の `cli.md` 241行も `service install` が LaunchAgent を書くと記述していました）。ログイン時のみ起動する旨を明記した `install.md` の記述は、v0.11.0 タグから確認できます（v0.10.0 タグの `install.md` にはありません）。`restart` の方式については、本サイトは以前 `unload+load` と書き、v0.11.1 で `kickstart -k` に直しました。**v0.12.2 の公式ページは `unload+load` と記述しているため、「本サイトの誤り」とは断定せず、下の食い違いとして両方を示します。**

> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。**（macOS の `kirocrew restart` の方式）
> - リポジトリ `docs/system-specs/modules/cli.md` 2462-2466行（`b659923`。v0.11.1 では 1942-1950行）: `launchctl kickstart -k <domain>/<label>`（`gui/<uid>`、次に `user/<uid>`）を使い、`launchctl unload` + `load` は使わない
> - 公式 `running-24-7/` ページ（`docs_md/running-24-7.md` 20行。Page updated 2026-10-28）: 「atomic restart (systemd) or unload+load (launchd)」
> - 公式 `interfaces/cli-reference/` ページ（`docs_md/interfaces__cli-reference.md` 82行。Page updated 2026-11-06）: 「Atomic on systemd; unload + load on launchd」

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（macOS で起動時に自動起動するか）
> - `docs/system-specs/modules/cli.md` 377行（`b659923`。v0.11.1 では 358行）: `kirocrew service install` を「system-level systemd service (Linux) or launchd LaunchAgent (macOS)」とし、「Auto-restarts on crash, auto-starts on boot」と記述（プラットフォームの区別なし）
> - `docs/guides/install.md` 845-849行・`docs/guides/macos-troubleshooting.md` 179-222行（v0.11.1 では 805-808行・127-159行）: macOS ではログイン時に起動し、ブート時には起動しない
>
> v0.12.2 でも食い違いは継続しています。

出典: `docs/guides/install.md` 845-849行、`docs/guides/macos-troubleshooting.md` 179-222行、`docs/system-specs/modules/cli.md` 377・2462-2466行
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。v0.11.1 の行番号は 805-808行・127-170行・358・1942-1950行）
**これらは仕様書・ガイドの差分で確認したもので、CHANGELOG・Release 本文は説明していません。**

### `kirocrew stop` / `restart` はデスクトップアプリが管理する Gateway を拒否します（v0.11.1）

- デスクトップアプリが管理する Gateway には、`kirocrew stop` と `kirocrew restart` は**何も送信せず、シグナルも送らず、exit 1** で止まります（監査の理由は `desktop_app_supervised`）。アプリ内の Settings → About → Restart gateway を使うか、アプリを終了します。アプリが Gateway を停止後に再起動するためです
- `--port N` を付けた場合は、この `KIROCREW_HOME` の Gateway が N で待ち受けているときだけ適用されます。`stop --port PORT --expect-pid PID`（アプリ自身の停止）は拒否されません。Dev Fleet の前景再起動も同じ判定を使います
- `restart` が、置き換えた Gateway がすぐ終了した場合の表示を詳しく出します。ポートがなお HTTP に応答するときは `Nothing is serving port` ではなく「exited at once … Port P still answers HTTP」を表示し、`gateway.lock` の保持者が分かれば名前を挙げ、`backend-dist` から動いていればデスクトップアプリと呼びます。終了コードと監査記録は変わりません
- `kirocrew stop` が port ツールなしで使う `POST /api/shutdown` は、所有者検証付きの送信（owner-only の unix ソケットを優先、無ければ loopback TCP）になりました

出典: `docs/system-specs/modules/cli.md` 356-357・1786-1792・1811-1820・1951-1956・1995-2004行
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.11.1節 45-48行（`fe6f5be`）。`restart` の表示の詳細と `/api/shutdown` の送信方法は仕様書の差分で確認したもので、CHANGELOG は「another gateway still serves the port」としか説明していません

### v0.12.2での変更（`restart`・`stop`・`service install`・更新）

v0.11.2・v0.12.0・v0.12.1・v0.12.2 に「Before you upgrade」節はありません。以下のうち、CHANGELOG が説明する項目には出典の行を付けました。それ以外は **`modules/cli.md` の差分で確認したもので、CHANGELOG・Release 本文は説明していません**。

- **更新は実行中の Gateway を再起動しません**（CHANGELOG.md v0.12.2節 11行）: 新しい版はバックグラウンドで取得され、ダッシュボードの Update ボタンは更新を次の起動に「armed」にするだけです。適用は次の起動時（`update_boot_apply`）で、無人の経路は実行中の Gateway を再起動しません。ダッシュボード・デスクトップアプリの Restart ボタン、`kirocrew restart`、Slack の `/kirocrew restart` は人が押す明示操作で、例外として残り、armed な更新は再起動後の起動で適用されます（`modules/cli.md` 2356-2359・3143-3160行。3143行以降は 2026-11-10 の保守者判断の記述）
- **`kirocrew restart --when-idle [--max-wait SECONDS]`**（`modules/cli.md` 2339-2410行。CHANGELOG に説明なし）: 何も実行中でないときだけ再起動します。実行中なら件数を表示し、10 秒ごとに `--max-wait`（既定 600 秒、`0` は1回だけ確認）まで確認し続けます。期限まで busy のままなら exit 75、ゲートを持たない旧 Gateway には exit 69、アイドルを確認できなければ exit 78 です。`--max-wait` を `--when-idle` なしで使うと exit 2 です。Remote Crew の Update と Restart の操作は、リモート側で `restart --when-idle --max-wait 0` を実行します。**公式 `interfaces/cli-reference/` ページ（80-84行）には `--when-idle` の記載がありません**
- **`kirocrew restart` の拒否**（CHANGELOG.md v0.12.1節 130-132行、`modules/cli.md` 376行）: インストール済みのサービス（自分のユニットまたは launchd エージェント）が止まっていて、Gateway も動いていないとき（`kirocrew stop` のあとなど）は、何も起動せず exit 1 です。ユニットファイルのパスとスコープ（`system`・`user`・`launchd`）を示す 1 行の案内が出ます。ポートが別のプロセスに使われているときは、保持者を名指しして `--port` を勧めます
- **`kirocrew stop` の拒否**（CHANGELOG.md v0.12.2節 33行「a refused systemd stop is reported instead of success」、`modules/cli.md` 375行）: systemd がどのスコープでも停止を拒否した（sudo または polkit が拒否）ときは、成功とせず exit 1 で、ポート経由の停止へは落とさず、手で実行するコマンドを示します。`kirocrew.service` が、別のユニットの実行中の alias のときも拒否します。デスクトップアプリが管理する Gateway かの判定では、Windows は `gateway.lock` が保持者の pid を隠すため `run/gateway-<port>.pid` の記録を使います
- **`kirocrew service install`**（`modules/cli.md` 377行。CHANGELOG に説明なし）: systemd が起動していない Linux ホスト（`/run/systemd/system` が無い。PID 1 が別のものであるコンテナや、systemd を有効にしていない WSL）では、`sudo` の実行も書き込みも行わず exit 1 で拒否し、`kirocrew gateway` を自前の supervisor で動かすよう案内します。ユニットの `User=` は `$SUDO_USER`（root 以外）→ `$USER` → `$LOGNAME` → uid の passwd エントリの順に決まり、root になるときは拒否されます
- **`kirocrew update`**: ダッシュボードのビルドが失敗すると exit 1 で止まり、再起動の案内を出しません（ログは `<データホーム>/logs/frontend-build.log`）。各更新経路は、そのリリースがピン留めする KAS エンジンも入れます（CHANGELOG.md v0.12.0節 304行）。成功したときは、どのインストール形態でも再起動の案内で終わります（`modules/cli.md` 373・1796行以降・1900-1978行。詳細は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)）

出典: `docs/system-specs/modules/cli.md`（375-377・2339-2552・3143-3160行）
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
出典: CHANGELOG.md v0.12.0節 304行・v0.12.1節 130-132行・v0.12.2節 11・33行（`b659923`）

### Linuxのサービス管理（systemd の system／user の2スコープ）

以下は v0.9.0 タグの `docs/system-specs/modules/cli.md` 239-244行・`docs/guides/install.md` 785-870行で確認した内容です。CHANGELOG/Release 本文は説明していません。

- `kirocrew service status` は `system scope: …` に続けて `user scope: …` を表示し、**いずれかのスコープのユニットが UP**（`ActiveState` が `active` または `reloading`）のときだけ exit 0 です。`activating (auto-restart)` と `failed` は exit 1 です
- `kirocrew stop`・`restart`・`logs`・`service uninstall` は、利用者自身の `systemctl --user` ユニットも扱い、実行したスコープを表示します。`restart` はユニットが短い確認窓のあいだ UP のままであることを確かめ、`activating (auto-restart)` などに落ちたら失敗として報告します
- `service uninstall` は**自分が入れたユニット**（または `Environment="KIROCREW_SERVICE_MANAGED=1"` の行を持つユニット）だけを消し、利用者や配布元の同名ユニットには触れません。**`sudo` で実行してはいけません**（ユーザーのマネージャに届かず `not reachable from this shell` と報告されます）。`service install` は引き続き system unit を書きます
- Linux ではエージェントの runtime がサービスアカウント自身のユーザーマネージャ下で動くため、**`sudo loginctl enable-linger <user>`** が必要です。無いと最後のログアウトで runtime が止まり、以降の spawn はメモリと fork 数の上限なしで起動します。`service install` は linger がオフのとき非致命の警告を出します
- 別の Gateway が同じデータホームを使っているとき、ユニットは exit 78 で一度だけ `failed` になり再起動しません（`RestartPreventExitStatus=`）。この指定が無い古いユニットは `kirocrew service install` を再実行します
- SELinux のホストでは、条件を満たす場合に system unit へ `SELinuxContext=` の行が入ります（条件は `install.md` 849-870行）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/install.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## Docker常駐

常時稼働のサーバー（Slack/Discordボット、リモートダッシュボード）にはGHCRのマルチアーキイメージを使います。

```bash
docker run -d --name kirocrew \
  -p 127.0.0.1:5476:5476 \
  -v kirocrew-home:/home/kirocrew \
  ghcr.io/kirodotdev/kirocrew:stable
```

初回セットアップは2ステップ:

```bash
# 1. エージェントランタイムにログイン（認証情報はボリュームに残るためアップグレードでも維持）
docker exec -it kirocrew kiro-cli login

# 2. ダッシュボードログインリンクを発行（すべてのリクエストがトークンを要求）
docker exec kirocrew kirocrew token --ttl 2h
```

### v0.12.2での変更（Docker）

- **KAS エンジンの焼き込み（`BUNDLE_KAS`）**（`docs/guides/docker.md` 442-479行。**CHANGELOG に説明なし**）: 既定のイメージは KAS エンジンを持ちません。`agent.kas_bundle`（既定オフ）を使うには、先に `docker exec <container> kirocrew kas install` が要り、約 55 MB がホームのボリュームにダウンロードされます。エンジンを入れたイメージは、`docker/Dockerfile` に `--build-arg BUNDLE_KAS=1` を渡してビルドすると作れます（約 370 MB 増）。エンジンは `/usr/local/share/kirocrew/kas`（root 所有。ホームのボリュームの外）に入り、イメージが `KIROCREW_BUNDLED_KAS_DIR` を ENV に設定し、`kirocrew kas status` は `(built into the app)` と表示します。ボリュームの `kirocrew kas install` で入れたエンジンが優先されます。`BUNDLE_KAS` の既定は `0` で、`docker.md` は理由を、経路がシャドウテスト中（`agent.kas_bundle` が既定 `false`）で、展開したエンジンが約 370 MB を足すためと記述しています。経路を使うには `docker exec <container> kirocrew config set agent.kas_bundle true` のあと、コンテナを再起動します
- **起動時のログインリンク**（`docker.md` 66-69行）: Gateway は、標準出力が端末のときだけ起動時のリンクを出します。デタッチ実行（`docker run -d`）と compose では出ないため、`docker logs` には素のダッシュボード URL と `kirocrew token` を示す1行が出ます

> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。**（Docker で Gateway が起動時にリンクを出すか）
> - リポジトリ `docs/guides/docker.md` 66-69行（`b659923`）: 起動時のリンクは標準出力が端末のときだけ。デタッチ実行と compose では出ない
> - 公式 `running-24-7/` ページ（`docs_md/running-24-7.md` 65行。Page updated 2026-10-28）: 「The gateway also prints one link at boot, but by the time you read `docker logs` it has usually expired」（`docker exec` での発行を確実な方法とする）
>
> どちらの記述でも、上の `docker exec kirocrew kirocrew token --ttl 2h` による発行が確実な手順である点は同じです。

出典: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/docker.md>、<https://kiro.dev/docs/crew/running-24-7/>（Page updated 2026-10-28）
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

### v0.11.1での変更（Docker）

以下は `docs/guides/docker.md` の差分で確認したもので、**CHANGELOG・Release 本文は説明していません**。

- 同梱の seccomp プロファイル `docker/seccomp/kirocrew-seccomp.json` の追加ルールに `umount2` が加わりました（`unshare`・`clone`・`mount` に続く。258-259行）
- ローカル bootstrap（同一マシンのピアとファイルシステム上のシークレットを要求する経路）に `/api/logout` と `/api/update/revalidate` が加わりました（165-168行）
- Teams の `teams` extra は `PyJWT[crypto]==2.15.0` になりました（99行。v0.9.0 の記載は `2.13.0`）

出典: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/docker.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

## リモートホスト

VPS・クラウドVM・自宅の空きマシンなど、常時起動のLinuxリモートホストでCrewを動かせば、ラップトップがスリープしていてもSlack・Cron・Task Runnerが動き続けます。

**ホスト要件**: モダンなLinuxディストリビューション（Ubuntu 22.04+・Debian 12+・Fedora・Amazon Linux 2023等）。`slack-mcp`にはNode 20+が必要。RAMは公式ページが「~10 GB minimum」と記述（MCPのコールドスタートやツール呼び出しでスパイクするため16GBが快適。下記の注記のとおりリポジトリ側は別の記述）。x86_64またはarm64。

**⚠️ ダッシュボードのSSHトンネル**: ダッシュボードはリモートホストの`localhost:5476`にバインドされます。**このポートを公開してはいけません**。ローカルマシンへSSH経由でフォワードしてください。

```bash
ssh -L 5476:localhost:5476 user@your-host.example.com
```

`~/.ssh/config`に`LocalForward`を設定すれば、`ssh your-host.example.com`実行時に自動でトンネルが張られます（macOS・Linux・Windows対応。Windows 10+はOpenSSHが標準搭載）。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（RAMの下限）
> - 公式 `running-24-7/` ページ（`docs_md/running-24-7.md` 134行。Page updated 2026-10-28。v0.9.0 の取得時は 115行）: 「~10 GB minimum」
> - リポジトリ `docs/guides/remote-and-mobile.md` 29行付近（`b659923`。v0.9.0 の `99e6253` では 29-35行）: 「there is no single published floor」（メモリ消費は同時セッション・サブエージェント・MCPサーバの数で変わると説明）
>
> Node.js については、公式 `running-24-7/` ページ133行（v0.9.0 の取得時は 114行）が `slack-mcp` 向けに「Node 20+」と記述し、リポジトリの `remote-and-mobile.md` 27-28行はダッシュボードのバンドルのビルド向けに `>=22.12.0` と記述して、`kirocrew doctor` が 22.12.0 未満で失敗するとしています。

既存の状態（メモリ・設定・スキル・cron）を新しいリモートホストへ同期する場合は、リポジトリの`scripts/sync-to-remote.sh`が使えます。公式ページは、WALファイル（`memory.db-wal`・`memory.db-shm`）も同期が必要で、`.env`・`.local_secret`・`sel_hmac.key`はホスト固有のためコピーしてはいけない（初回起動時に再生成される）と記述しています（174・176行。v0.9.0 の取得時は 155・157行）。

スクリプト自体の仕様は、リポジトリの `remote-and-mobile.md` 149-200行（`99e6253`。v0.12.2 でも「Move your state to the new host」節は 149行から始まります）が次のように記述しています。

- 一方向（ローカルがリモートを上書き）です。ポートを省くとスクリプトの `DEFAULT_PORT`（現在 `7779`）を使うため、標準のGatewayポート `5476` を明示します
- `sqlite3` があれば `memory.db` を原子的な `.backup` で取ります。無い場合は警告して DB と WAL／SHM をそのままコピーするため、ローカルのGatewayが書き込み中は安全性が下がります。公式ページ178行（v0.9.0 の取得時は159行）も「atomic SQLite backup」を扱うと記述しており、WAL ファイルの同期を求める174行（同 155行）の警告とは、スクリプトを使うか手で同期するかの違いがあります（両ページの関係は本サイトでは裁定しません）
- `~/.kiro/agents/` はコピーされないので、カスタム agent 仕様は別に作り直します。旧形式の `lessons.jsonl` もコピーされないため、別に転送します
- 設定は上書きしたあとに `dashboard.url` を修正するため、コピー前に旧形式のインライン資格情報が無いか確認します

**v0.12.2 の追記（リモートホスト）**:

- **Remote Crew のペインが、転送したダッシュボード越しに開かない場合**（`remote-and-mobile.md` 302-314行。CHANGELOG.md v0.12.2節 31行にも「remote crews forward every pane port」の記述があります）: Gateway は各 Remote Crew に、Gateway ホストのローカルポートで接続し、ペインはブラウザで `http://localhost:<そのポート>/` を読みます。ブラウザが別のマシンにあり、ダッシュボードのポートだけを転送していると、crew は `connected` なのにペインがタイムアウトします。ペインのエラーはポートを名指しし、各 crew のペインのポートを同じ番号で転送する `ssh -L` の1行を示します（ダッシュボードの転送と併用するか、ダッシュボードを Gateway ホストで開きます）。デスクトップアプリは、SSH トンネルを保持しているときにペインのポートを自動で転送します
- **ガバナンスによる絞り込み**（同 249-255行。CHANGELOG に説明なし）: ポリシーの `bind_address` のリストは、載っていない `KIROCREW_BIND` の値を拒否し（Gateway は `127.0.0.1` に bind します）、`dashboard_origins` のリストは載っていない追加 origin を落とします。エンタープライズビルドは、ポリシーが名指しするまでどちらも許可しません。Tailnet は `capabilities.tailnet_origin` だけに従い、ポリシーがオンにするまで `kirocrew tailnet up` とダッシュボードのカードは「Tailnet is off by policy」と答えます
- **Service worker の再試行**（同 780-790行。低優先度）: 初回訪問・新しいブラウザプロファイル・「Clear cache and reload」の後の読み込みで起動モジュールの読み込みに失敗すると、最大 3 回自動でリロードし、それでも失敗なら「Kiro Crew did not load」と **Clear cache and reload** ボタンを出します
- **`kirocrew doctor` のポート**（`remote-crew-on-ec2.md` 153-159行。低優先度）: `doctor` が表示するポートは、`doctor` を実行するシェルの `KIROCREW_PORT` → `dashboard.url` のポート → 5476 の順で決まります。サービスが `KIROCREW_PORT` を設定していてシェルには無い場合、表示と Gateway の実ポートがずれることがあります。既定のポート 5476 は変わりません

出典: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-crew-on-ec2.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

## モバイルアクセス

ローカルポートを named HTTPS tunnel で公開し、Slackボットの presigned link をそのtunnel URLに向けることで、スマートフォンからダッシュボードにアクセスできます。

ダッシュボードはCrewを動かすホストの`localhost:5476`にバインドされます。Cloudflare Tunnel・ngrok・Tailscale Funnelなどのトンネリングサービスが、そのローカルポートにプロキシする安定したパブリックHTTPS URLを提供します。取得したURLを`dashboard.url`に設定すると、Slackボットがそのリンクを生成します。

**⚠️ 重要な警告**: **トンネルはダッシュボードをパブリックインターネットに公開します**。Crewはセッションごとのトークンでダッシュボードを保護しますが、Cloudflare AccessやTailscaleのプライベートネットワークなど、自前の認証を追加できるトンネルプロバイダを使い、トークンの有効期間も短く保つことが推奨されます。

ダッシュボードトークンは既定1時間（最大20時間まで設定可）、presigned linkのクリック有効期限は5分です。

### v0.12.2での変更（通知・Shared Crew）

- **閉じたアプリへの通知は Web Push だけです**（`remote-and-mobile.md` 794-804行。CHANGELOG.md v0.12.0節 268行に「Push when closed」の記述があり、公式 `configuration/` ページ159行（Page updated 2026-11-11）にも記載があります）: 各端末で Settings → Notifications → Desktop alerts → **Notify me even when Kiro Crew is closed** をオンにします。ダッシュボードが Web Push の購読を登録し、ミュート・passive でない通知は、インストール済みのアプリが閉じている・バックグラウンドにあるときも届きます。Web Push にはダッシュボードを HTTPS で提供することが要り、iOS では iOS 18.4 以降と、ホーム画面に追加したアプリが要ります。オフのときは、通知にアプリを開いておく必要があります。**v0.11.1 の同ガイドは「Web Push の購読は無く、通知にはアプリを開いておく必要がある」と記述していました**
- **Shared Crew（Preview・既定オフ）**（`remote-and-mobile.md` 928-1093行。CHANGELOG.md v0.12.0節 321行）: Feature Previews で Shared Crew をオンにして Gateway を再起動するか、Gateway の環境に `KIROCREW_SHARED_CREW_PREVIEW=1` を設定すると、Settings > People と直接リンクが現れます。直接リンクをオンにする（既定オフ）と、Gateway は Crew のマシンの Tailscale アドレスでも待ち受け、Settings > People にトークンの付かないリンクが出ます。**既定（`dashboard.shared_crew.local_authorization` が `false`）では、Tailscale のアクセスルールでこのマシンに到達でき、検証済みでタグの無い人なら、Crew の招待が無くても開けます。** 入れる人を決めるのは Tailscale で、Crew 側に待機リストや承認の手順はありません。そのマシン自身の Tailscale アカウントは、設定・API キー・招待を含む所有者の権限を持ちます。最初の招待の前に、チームメンバーがすべてのセッションと Crew のメモリを見られることを確認する警告が 1 回出ますが、この警告は直接リンクでのアクセスを止めません。運用の詳細はガイドの該当節と `docs/system-specs/modules/shared-crew.md` を参照してください。本サイトのセキュリティ解説は [01_features/09_security.md](../01_features/09_security.md) を参照してください。**v0.14.3 対応で、Shared Crew の専用ページ [01_features/19_shared-crew.md](../01_features/19_shared-crew.md) を設けました**（AWS Console の Shared Kiro Crew と、Tailscale・AWS SSM での共有の両方を扱います）。この箇条の `dashboard.shared_crew.local_authorization` は v0.12.2 の `remote-and-mobile.md` 944行の記述です。v0.14.0・v0.14.3 の `remote-and-mobile.md`・`shared-crew.md` にこのキーの語はありません（v0.14.3 の `shared-crew.md` 1657-1667行の既定の表にもありません）

出典: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
出典: CHANGELOG.md v0.12.0節 268・321行（`b659923`）

### v0.11.1での変更（リバースプロキシ・Tailscale）

以下は `docs/guides/remote-and-mobile.md` の差分で確認したもので、**CHANGELOG・Release 本文は説明していません**（v0.9.0 のガイドには、これらの節がありません）。

- **リバースプロキシの背後に置く**（556行〜の新節「Behind a reverse proxy」。v0.12.2 では 579行）: ダッシュボード全体（ページ・API・WebSocket）を 1 つのホスト名のルートパスで出し、`dashboard.url` をその公開 URL にして再起動します。ダッシュボードの CSP が許すのは `'self'` の `connect-src` だけなので、ソケットを別のホストに置く構成はブラウザに拒否されます。プロキシが渡すヘッダは次のとおりです
  - `Host`（公開名か `localhost:<port>`。他の値は `Host` の防壁に拒否されます）
  - `X-Forwarded-Proto: https`（無いと認証 Cookie が `Secure` なしで設定され、モバイルブラウザが `wss://` のアップグレードで落とします）
  - `Upgrade` と `Connection`（WebSocket のアップグレード用）

  nginx と Caddy の設定例がガイドにあります
- **サブパスの背後に置く**（868行〜の新節「Behind a reverse proxy at a sub-path」。v0.12.2 では 904行）: `https://gateway.example.com/proxy/kirocrew/` のようなプレフィックスで出す場合は、そのプレフィックス向けの専用フロントエンドビルドが要ります（`KIROCREW_BASE_PATH=/proxy/kirocrew npm run build`）。この変数はビルド時にだけ読まれ、Gateway は読みません。プロキシはプレフィックスを取り除いて転送し、Cookie を中継し、リダイレクトの `Location` を書き換えます
- **Tailscale**（401行〜。v0.12.2 では 425行付近）: Tailscale の CLI は、標準のインストール先から、かつバイナリとその親ディレクトリの変更に管理者権限が要る場合にだけ実行されます。macOS の Homebrew 版は多くが利用者所有のため拒否され、カードが「Tailscale is installed but will not be run」と表示し、`kirocrew tailnet up` と `kirocrew tailnet status` が拒否したバイナリ名を示します。その場合は `tailscale serve` を自分で実行し、`dashboard.url` をブラウザで開くアドレスそのものに設定して再起動します

出典: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

## マルチインスタンス

複数のCrewインスタンスを運用するための機能です（詳細は公式 `features/multi-instance/` を参照）。**注記**: 公式ページの「4つの一般的な運用パターン」（ローカルサービス化・Docker常駐・リモートホスト・モバイルアクセス）には含まれず、公式ページの別項目です。

### Remote crews（呼称はv0.9.0で「Remote Crew」に統一）

**v0.6.0 から、1つの Kiro Crew Gateway（hub）が、SSH または AWS SSM Session Manager のトンネル経由で複数のリモート Kiro Crew（開発ホスト・EC2・自宅サーバ）を管理・切り替えできます。** 各リモートのダッシュボードは、切り替えストリップの下に iframe ペインとして埋め込まれます。トランスポートはインスタンス単位（`connection_method`）です。v0.7.0 で AWS Fargate が3つ目の接続方式に加わりました（下記）。v0.10.0 では、AWS Lambda MicroVM のレーンが加わっています（下記「[v0.11.1での変更（MicroVM レーン）](#v0111での変更microvm-レーン)」）。

**呼称（v0.9.0 で一次情報間の食い違いは解消）**: v0.9.0 の公式ドキュメントとモジュール仕様 `instances.md` は、UI 名をどちらも **「Remote Crew」** と記述しています。公式 `configuration/` ページの Settings 表（28行）は「**Remote Crew**｜SSH, AWS SSM, and Fargate connections」、公式 `features/multi-instance/` ページは「Settings → Remote Crew」「Add remote crew」（15・23・96行）、`instances.md` 9-11行は Settings セクション・ヘッダの切り替えグループ（「Remote Crews」／「Switch crew」）・キーボードショートカットを「Remote Crew」と記述します。**v0.7.2 では、公式が「Remote crews」、`instances.md` が「Remote Instances」と表記が分かれていました**（v0.6.0 の公式ページは「Remote Instances」）。コードと設定は引き続き「instance」を使います（`/api/instances`・`instances.json`・`instances.enabled`・EC2の`instance_id`／`ssm_target`）。製品名の **Kiro Crew** や、エージェントの **crew**（独自のワークスペース／メモリを持つアシスタント。Crew Members ページ）とは**意図的に別物**です（`instances.md` 9-18行）。

**出典**: <https://kiro.dev/docs/crew/features/multi-instance/>・<https://kiro.dev/docs/crew/configuration/>（いずれも Page updated 2026-10-20）
**出典**（呼称）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/instances.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### v0.11.1での変更（MicroVM レーン）

v0.10.0 から、`cloud.json` の **`microvm` ブロック**で、crew を AWS Lambda MicroVM（秒課金）上で動かすレーンを使えます。以下は v0.10.0 の変更です（CHANGELOG.md v0.10.0節 343-345行）。

- **crew のホームは VM のディスク上にあり、VM と一緒に消えます。** 既定の寿命は **1 時間**で、`wall_seconds` で変えられます（上限はプラットフォームの最大値で、延長はできません）。ホームを残す機能（アーカイブ・再開時の復元・アイドル時の停止）はありません
- ブロックが完全でなければ、レーンはプロビジョナの一覧に出ません。ブロックの項目（`base_image_arn`・`build_role_arn`・`recipe_bucket`・`kms_key_id`・`activation_role_arn`・`identity_secret_ref` など）と必要な AWS リソースは、運用者が自分で作成します。製品はバケット・鍵・ロールを作らず、`cloud.json` も書きません
- **VM の HTTPS エンドポイントはインターネットから常に到達可能で、`NO_INGRESS` コネクタを付けても閉じません。** そのためこのレーンの crew は全ルートで呼び出し元を認証し、`SMC_REQUIRE_AUTH_ALL_ROUTES=1` がイメージに焼き込まれます。VM 全体が Firecracker の境界で包まれるため、ゲストは `KIROCREW_ALLOW_UNSANDBOXED=1` で動きます
- 起動は API（`POST /api/cloud/launch` に `provider_id` を `microvm` として渡し、プロビジョナ一覧が示す `confirm_recipient` を添える）で行います。ウィザードの手順・ダッシュボードのフォーム・`cloud` の CLI 動詞・Set-up の選択肢・チャットのペインはありません（`remote-crew-on-microvm.md` の「Known gaps」）
- 公式 `features/multi-instance/` ページ（Page updated 2026-10-20）には MicroVM の記載がありません
- **Keep crews in step**（v0.10.0）: Remote Crew の行と crew ウィンドウのヘッダが、crew が古いビルドで動いていることを示して更新を提案します。所有者は 1 つのリモート crew を無効化できます（CHANGELOG.md v0.10.0節 346-348行）
- Fargate の `internal_only`・`task_ttl_seconds`・同時 10 タスクの記述は変わっていません

**出典**（MicroVM レーン）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-crew-on-microvm.md>（冒頭・「The `microvm` block」「The wall」「Security」「Known gaps」節）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cloud.md>（79・319-329行）
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.10.0節 343-348行（`fe6f5be`）

### v0.9.0での変更（Remote crew sessions）

**Remote crew sessions（Preview・既定オフ）**

> **⚠️ Preview 機能です。有効化の手順は次のとおりです。**
>
> 1. `instances.enabled` を `true` にして Gateway を再起動する（Gateway は起動時にこの値を読みます）
> 2. **Settings → Remote Crew** で crew を接続する
> 3. **Settings → Developer → Feature Previews → Remote crew sessions** をオンにする

- Sessions 一覧は **Local** を先頭に、接続済みの crew ごとの折りたたみグループになります。各グループの見出しに **Online**・**Reconnecting**・**Error**・**Offline** のバッジが付きます。折りたたんでも選択は変わりません。接続済みの crew が無いダッシュボードにはグループ見出しが出ません
- crew のグループからセッションを開くと、**相手の transcript・実行状態・承認待ちを hub のプロキシ経由で読む窓**として開きます。送信・停止・承認・継続・再生成・巻き戻しは、相手の route を呼びます。**このマシンには、メモリ上のキャッシュ以外は保存されません**（CHANGELOG.md v0.9.0節 84-95行によれば、New chat on crew も相手側にセッションを作ります）
- **両マシンで Kiro Crew の版が同じである必要があります**。一致しない場合、窓が双方の版を表示します
- 自動接続の動作は **Settings → Remote Crew → Auto-connect crews** にあります

**旧 relay の廃止**: v0.8.0 までの **Chat on a crew** プレビューは、ローカルのチャットの各ターンを選んだ remote crew で実行し、transcript はこのマシンに残していました。**この turn relay は v0.9.0 で廃止されました**（公式ページは「Before 0.9」の機能として記述）。relay で動いたチャットは**読み取り専用**で開き、送信・再生成など新しいターンを起こす操作は「remote crew で動いたチャット」という通知とともに拒否されます。続きは Remote crew sessions で相手の crew のセッションを開いて行います。

**`instances.enabled` は起動時に読まれる**ため、変更後に Gateway を再起動します。v0.7.2 の公式ページは「This setting applies live in 0.7」と記述しながら Troubleshooting 表では「set it and restart」と書いており、同一ページ内で食い違っていましたが、v0.9.0 の公式ページは起動時に読まれる旨の記述と Troubleshooting 表が一致しています（`config.md` 2547行も `instances.enabled` を再起動が必要なキーに挙げます）。

出典: 公式 `features/multi-instance/` ページ（Page updated 2026-10-20）13-27・35行、CHANGELOG.md v0.9.0節 84-95行（`99e6253`）、`docs/system-specs/modules/config.md` 2547行
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### v0.8.0での変更（EC2のサブネット指定・crewの連鎖）

- **EC2 のサブネット指定**: `instances.enabled` が有効なとき、Settings → Remote Crew の EC2 起動フォームに任意の **Subnet ID** 欄があります。指定すると crew はそのサブネットと VPC に置かれ、Kiro Crew は起動前に NAT またはインターネットゲートウェイへの経路を確認し、無ければ欠けた経路を示して止まります。空のままにすると自動検出のままです。インターネットへの出口が必要です（公式 `features/multi-instance/` ページ55-57行、CHANGELOG.md v0.8.0節 431-434行）
- **crew の連鎖**: リモートダッシュボードのペイン内で別の remote crew に接続すると、自分のダッシュボードの最上位タブとして採用されます（親 crew の下にインデント表示。親が落ちると使えなくなる）。**連鎖は2ホップまで**（自分 → SSH 接続の crew → 別の crew）で、親は SSH で到達している必要があり、**親1つにつき連鎖先は最大8**、親を削除すると連鎖先も削除されます（公式 同ページ142-146行、CHANGELOG.md v0.8.0節 435-439行）
- **Fargate の `internal_only`**: 下記「Fargate」の節を参照してください（CHANGELOG.md v0.8.0節 440-445行）

出典: 公式 `features/multi-instance/` ページ（Page updated 2026-10-20）、CHANGELOG.md v0.8.0節 429-445行（`99e6253`）
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### v0.7.0での変更（Remote crews・Fargate）

- **接続方式に AWS Fargate が加わりました**（SSH・AWS SSM に続く3つ目）。Crew を ECS タスクとして動かし、AWS SSM のフォワード経由でタスクの turn API に接続します。**インバウンドのネットワークルールは不要**で、公開リスナーも埋め込みのリモートダッシュボードもありません。接続するラップトップには AWS CLI と Session Manager plugin が必要です。設定は `cloud.json` の任意の **`fargate` ブロック**（クラスタ・サブネット・セキュリティグループ・**digestでピン留めしたイメージのみ**・secretのARN等）に書きます
  - タスクの寿命は**既定6時間**で、`fargate.task_ttl_seconds`（正の整数）で変更できます。上限は設けられていません（`cloud.md` 212-259行）
  - 同時に走るFargateタスクは**最大10**です
  > ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（最大タスク数を設定できるか）
  > - CHANGELOG.md v0.7.0節 1101-1102行（`99e6253`。v0.7.2 のタグでは 388-390行）: 「ten running at most, set by `fargate.task_ttl_seconds` and `fargate.max_running_tasks` in `cloud.json`」
  > - 公式 `features/multi-instance/` ページ51行: 「this safety ceiling is fixed rather than a `cloud.json` setting」、`docs/system-specs/modules/cloud.md` 252-257行: 「`DEFAULT_MAX_RUNNING_TASKS` stays fixed … Raising the cap is a code change」
  >
  > v0.8.0・v0.9.0 の CHANGELOG 本文に、この記述への訂正はありません。
  >
  > ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（ダッシュボードからの設定）
  > - 公式 `features/multi-instance/` ページ96-102行は、Settings → Remote Crew の Add で選べる方式として Fargate（「The registered ECS task target created by the Cloud launch flow」）を挙げ、49行は「Configure the Fargate placement … in the optional `fargate` block of `cloud.json`; the Cloud surface shows the connection and task state」と記述しています
  > - `docs/system-specs/modules/cloud.md` 198-200行は「there is no wizard step and no dashboard renderer, so an operator writes it by hand」、`docs/guides/remote-crew-on-fargate.md` は「The lane is **not** in the Set-up picker」と記述しています（launch した task は Instances に自動追加され、自動追加が失敗したときだけ Settings → Remote Crew で手動追加します）

#### Fargate の `internal_only`（v0.8.0・セキュリティ上の注意）

> **⚠️ セキュリティに直結する設定です。既定は `false`（安全側）で、製品は書き込まず、運用者が `cloud.json` を手で編集します。**

- `cloud.json` の `fargate` ブロックは任意の **`internal_only`**（JSON 真偽値、既定 `false`）を持ちます。Fargate のタスクは user namespace サンドボックスを提供できないため、`internal_only` が無いと crew コンテナは起動を拒否します
- `true` にすると「このレーンは自分自身の crew だけを動かし、その crew が読むものの危険を自分が負う」と宣言したことになり、コンテナはモデルの subprocess を**サンドボックス無し**で起動し、起動時に警告します
- 受け入れる露出は、外部の人が入力したプロンプトに限りません。ツール出力・取得した Web ページ・コネクタのペイロード・リポジトリやチケットの本文など、注入を含みうるすべての内容がサンドボックス無しのワーカーに届き、ワーカーは crew の vault にあるモデル資格情報を読めます（`cloud.md` 345-380行、`remote-crew-on-fargate.md` の「Security note」節）
- **マルチテナントや外部から到達できる crew には設定しません**（`remote-crew-on-fargate.md` が明記）
- `cloud.json` は、エージェントのファイル編集ツールからの書き込みを拒否される保護対象です（`cloud.md` 410-414行）
- ブロック内の真偽値フィールドが真偽値でない（例 `"false"` の文字列）と、**ブロック全体が無効**（Fargate の設定が無いのと同じ）になります。ブロックは呼び出しごとに読まれるため、編集は次の要求から有効で、ブロックを消すとレーンも消えます（`remote-crew-on-fargate.md`）

#### Fargate のタスク寿命とデータホーム

- `task_ttl_seconds` の期限は**2か所で強制**されます。`provision` が起動前にクラスタを掃き出すことに加え、起動したタスク自身が `SMC_TASK_TTL_SECONDS` を受け取り、期限を過ぎるとスーパーバイザが essential コンテナを停止します（正常終了のため、クラッシュループとしてコンソールに現れません）。タスク内の期限は、それを含むイメージでのみ有効です（イメージは digest で固定されているため、古い digest で起動したタスクは掃き出しのみで制限されます）（`cloud.md` 212-243行）
- Fargate タスクのデータホームはタスク自身のディスク上にあり、**タスクが止まるとセッションと transcript は失われます**。永続ストアは設定できません（`remote-crew-on-fargate.md`）
- Fargate レーンの `POST /api/cloud/launch` は、descriptor の `confirm_before_launch` と同じ値の `confirm_recipient` を要求し、欠落または不一致は `400 recipient_not_confirmed` です。launch したタスクは接続方式 `fargate` で Instances に自動追加されます

**出典**: <https://kiro.dev/docs/crew/features/multi-instance/>・<https://kiro.dev/docs/crew/configuration/>（Page updated 2026-10-20）、CHANGELOG.md v0.7.0節 1101-1102行・v0.8.0節 440-445行（`99e6253`）
**出典**（Fargate の設定・セキュリティモデル）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cloud.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-crew-on-fargate.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## System & storage（リソース監視とディスク回収）

**v0.6.0 で公式ドキュメントに新設されたページの内容です（v0.7.2 で改訂、v0.8.0・v0.9.0 でも Crew log と Usage の節が変わっています。Page updated は v0.9.0 の取得時 2026-10-20、v0.12.2 の取得時 2026-11-12）。** ダッシュボードの **System** 領域は、Crew がマシンに何をしているか・ホストがどれだけの作業を受け入れられるか・セッションがディスクをどれだけ消費しているかを示します。

### Tasks: 実行中の作業

**Tasks** ビューは、実行中のセッション・サブエージェント・スケジュール作業・Task Runnerステップ・ワークフロー呼び出しを、現在の状態とリソース使用量とともに一覧表示します。メモリを保持しているセッションを見つける、**キュー待ちの作業と実行中の作業を区別する**、重い作業を始める前にホストがアイドルであることを確認する、といった用途に使います。

**受け付けられたバックグラウンド作業は耐久タスクキューに記録されます（v0.7.0）。** キュー待ちのサブエージェント・Task Runnerステップ・ワークフロー呼び出しは**Gatewayの再起動後も残り**、ホストが受け入れ可能になるとスケジューリングに戻ります。

> v0.6.0 の公式ページでは、この部分は「System: a live task manager」（セッション単位のリソース使用状況をリアルタイムで見るタスクマネージャ）という見出しでした。

### Services: キャパシティと健全性（v0.7.0）

**Services** タブは、Gatewayのコンポーネントと現在有効なキャパシティを報告します。ここに表示されるサブエージェント上限は**ホストの空きメモリとCPUを反映**するため、余裕が少ないときは**設定した上限より低くなることがあります**。`resource_status` ツールが同じ情報をエージェントに提供し、大きなfan-outやビルドを始める前に狭い経路を選べるようにします。

出典: CHANGELOG.md v0.7.0節 309-313行（`c67c506`）「Queued work outlives a restart … capacity on the System page's Services tab」。

### マシンが埋まったとき

Crew は同時実行中のエージェント全体に**1つの集約上限**を適用します。**メモリが致命的に少なくなると、スケジュール作業は延期され、新しい作業は呼び出し元の契約に応じてキューに留まるか拒否されます。** ヘッダに現在の姿勢（posture）が表示されます。

> v0.6.0 の公式ページは「scheduled jobs defer and new subagents are refused」（新規サブエージェントは拒否）と記述していました。v0.7.2 では「new work remains queued or is refused according to the caller's contract」に変わっています。

集約上限は `config.json` の `resource_limits.max_total_memory_mb` と `resource_limits.max_total_processes` で設定します。

**Windows では、Job object が強制する `resource_limits` のキーは `max_processes` と `max_memory_mb` の2つだけです。** 集約上限の `max_total_memory_mb`・`max_total_processes` を含む残りのキー（`cpu_weight`・`max_cpu_percent`・`max_cpu_seconds`・`max_open_files`。v0.12.2 ではこれに `max_address_space_mb`・`scope_memory_high_pct`・`slice_reclaim_trigger_pct` が加わります）は受理されますが Windows では働かず、設定しているものごとに Gateway が警告を1回ログします（`docs/guides/windows-install.md` 552-556行、`99e6253`。v0.12.2 では 666-668行。[02_windows.md](02_windows.md)参照）。

**v0.12.2 の `config.md`（3989-4072行）の追記**: `max_total_processes` は未設定のとき、ホストの資源から算出した既定（`host_task_sizing.size_slice_tasks`）が slice の `TasksMax` になります。`scope_memory_high_pct` は未設定で 90（`0` は何も出力しない）、`slice_reclaim_trigger_pct` は未設定で 95（`0` はこの Gateway だけ無効、`50..99` が有効、pod 内では使わない）です。`max_memory_mb` は常駐メモリの上限で、Linux では `RLIMIT_AS` を設定しません。仮想メモリの上限は、新設のオプトイン `max_address_space_mb` が担います（CHANGELOG.md v0.12.1節 125-128行。前回版の `max_memory_mb` は `RLIMIT_AS` を設定していました。キーの詳細は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)）。

### Crew log（既定オン）（v0.8.0〜）

**v0.8.0 から既定でオンです。** Crew はチャットごとに秘匿化したイベント記録を既定で残します。Crew log パネルはそれを **Status**・**Usage**・**Timeline**・**Tools**・**Approvals** にまとめて表示し、許可されたエージェントは Crew log のツールで、自分の作業単位や自分が起動したセッションを読めます。

- セッションのwork ledgerも同じログを使い、コンテキスト圧縮をまたいで目標・フェーズ・次の手順・却下したアプローチ・artifactへのポインタを保持します。Conductor work board と Issue Radar の crew ledger も同じ記録を使います
- **無効にするには、Gateway の起動前に環境変数 `KIROCREW_CREW_LOG=0` を設定します**（プロセス全体で記録が止まります）。未設定、空、または `1`・`true`・`yes`・`on` では有効のままです。`0`・`false`・`no`・`off` で無効になり、認識できない値も無効として扱われ、1回ログに出ます（`crew-log-emitter.md` 32-36行）
- フラグがオフのあいだ、ledger の書き込みは**拒否**され、監査されない別の保存先には逃がされません
- 会話を削除またはtrashへ移すと、その Crew log も一緒に消えます。Storage 画面は両方を合算します
- **v0.7.2 までは既定オフで、`KIROCREW_CREW_LOG=1` の設定と再起動が必要でした**（v0.7.0・v0.7.2 の記述）

v0.7.2 の公式 `system/` ページは「保存形式はまだ pre-release」と記述していました。この文は v0.9.0 の公式 `system/` ページと `crew-log-core.md` には見つからないため、本サイトは現状を書きません（未確認）。読み取り専用の **`kirocrew-crew-log` MCP サーバ**は、v0.9.0 のリポジトリの `docs/architecture/mcp.md` 1544行・`crew-log-projection.md` 518行に記載があります（v0.9.0 の公式 `system/` ページはこの名称を挙げず、「Crew log tools」と記述）。

出典: 公式 `system/` ページ（Page updated 2026-10-20 の版の27-33行。固定時点の Page updated 2026-11-12 の版では Crew log は44-50行にあり、27-33行は `resource_limits` の表）、CHANGELOG.md v0.8.0節 330-336行（`99e6253`）、`docs/system-specs/modules/crew-log-emitter.md` 32-36行、`docs/system-specs/modules/crew-log-core.md` 160行、公式 `configuration/` ページ159行（v0.12.2 の取得では 182行。`KIROCREW_CREW_LOG`「enabled when unset」）
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
終了済みのledgerを掃除するCLI（`kirocrew ledger-sweep`）は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md) を参照してください。

### Usage: クレジットと推定トークン（v0.9.0）

> **v0.11.0 で、Usage タブは kiro-cli の推定トークンを表示しなくなりました**（CHANGELOG.md v0.11.0節 166-167行。`fe6f5be`）。下の1つ目の箇条（Estimated Tokens カードと Est. tokens 列）は、v0.9.0 で導入され（CHANGELOG.md v0.9.0節 511-512行）、v0.10.0 までの説明です。
>
> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（Usage タブの推定トークン）
> - CHANGELOG.md v0.11.0節 166-167行: Usage タブは「no longer shows estimated kiro-cli tokens」
> - 公式 `system/` ページ（`docs_md/system.md` 37-41行。Page updated 2026-10-20）: Usage タブの **Estimated Tokens** カードと Daily History の **Est. tokens** 列を引き続き記述

- （v0.9.0〜v0.10.0）Settings → Overview の **Usage** カードから開く Usage タブに、**Estimated Tokens** カード（今月・先月の入力／出力／合計トークンとモデル要求数）と、Daily History の **Est. tokens** 列があります。Kiro CLI はクレジットを報告しますがトークン数を保存しないため、読めるセッションから推定します。入力は各要求で送った全コンテキスト（キャッシュの有無を問わない）、出力は返信の長さを4で割った値が目安で、tool 呼び出しと推論は含みません。このコンピュータに保存されたセッションだけが対象で、読めなかったセッションがあるとカードがそう表示して数値から除きます
- 上部バーのクレジット表示から開く **Kiro Account** モーダルは、条件が揃うと、クレジットがリセットまで持つか、今サイクルのペースだと尽きる日を1行で示します。ペースは同じアカウントの他クライアントを含む今サイクルの総消費から出し、この Gateway の Daily History が14日以上あると曜日の傾向も使います。使用状況が読み込み中・リセット日が不明・プランを使い切った・ボーナスクレジットを消費中・サイクルの1日目が終わる前、のいずれかでは表示されません
- サブエージェントの実行は経過時間の隣にクレジットを表示します（例 `2.40 credits · 1m 5s`）。プロバイダがクレジットを報告しないときは経過時間のみです。cron 実行の結果行は、チャットのターンと同じ usage footer（経過時間・クレジット・モデル）を持ちます

出典: 公式 `system/` ページ（Page updated 2026-10-20）35-52行、CHANGELOG.md v0.9.0節 108-119行（`99e6253`）
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### Storage: コストを見て容量を回収する

**Storage** 画面は、セッションがディスク上で消費している量（トランスクリプト・添付ファイル・セッション単位の状態）を報告します。

- セッション別のディスク使用量の内訳を見る
- セッションを**削除するのではなくtrashへ移して**アクティブな保存領域から回収する
- 必要なら復元し、完全に容量を空けるにはtrashを空にする

**アイドルなセッションは、実行中の作業として数えられずアイドルとして表示されます。**

**出典**: <https://kiro.dev/docs/crew/system/>（Page updated 表記あり）

## スナップショットと復元

スナップショットには以下の**7項目**が含まれます（公式 `features/snapshot/` 23-33行。Page updated 2026-09-11）。

| コンポーネント | 内容 |
|---|---|
| **Memory** | `memory.db`・`memory_index.db`・preferences・projects・history・knowledge library（`workspace/memory/` と `workspace/knowledge/`） |
| **Workspace** | `workspace/` と `plan_memory/` の全体（選択時はメモリのサブツリーを含む） |
| **Crons** | すべてのスケジュールジョブ |
| **Config** | 設定・session map・hooks・project/workspaceパス |
| **Skills** | カスタムスキル定義 |
| **Notifications** | ダッシュボードの通知履歴 |
| **Security** | **`telemetry_salt` のみ**。監査署名鍵 `sel_hmac.key` は**含まれず**、復元時に再生成されるため、監査ログの HMAC は書いたホストに結び付いたまま保たれます |

```bash
kirocrew snapshot                     # 既定は ~/.kiro/crew/snapshots
kirocrew snapshot --list              # 既存のスナップショットを一覧
kirocrew snapshot --keep 7            # 直近7件を保持
kirocrew restore snapshot.tar.gz      # replace/mergeを自動判定
```

- **ローカルのスナップショットは自動では作られません。** 定期的に取りたい場合は `kirocrew snapshot --keep 7` を自分でスケジュールし、`kirocrew snapshot --list` で作成を確かめます。AWS Control は、設定後に独自の夜間オフホストバックアップを実行します（公式 同ページ62-64行）
- `kirocrew snapshot --strict`: 書き出した bundle が要求したエントリを省いたとき exit 3 になります（既定は、不完全でも bundle を書いたなら 0）。bundle は残り、prune は保留されます。exit 1 は「使える bundle が作れなかった」の意味のままです（`modules/cli.md` 251・312-318行）
- 復元は Gateway の停止中に行います（`kirocrew restore` は Gateway が待ち受け中だと実行を拒否し、`--force` はそのポートの待ち受けが別のインスタンスだと分かっているときにだけ使う）。descriptor に固定したトラバーサルができないプラットフォームでは、snapshot と restore は既定で拒否され、`--allow-unpinned-staging` で弱いパスベースのトラバーサルにオプトインできます（公式 同ページ37・49行）

**⚠️ 重要な警告**: **スナップショットには `telemetry_salt` など機密を含む設定が入ります**。認証情報と同様に扱い、アクセス権限を制限したストレージに保存し、安全でないチャネルで共有しないでください（公式 同ページ66行）。

> **以前の本サイトの記述の訂正（v0.7.2 以前からの誤り）**: 本節は以前、(1) 構成要素を**6項目**、(2) 「既定で08:00 UTCに実行される`kirocrew-daily-snapshot`という組み込みcronジョブが、直近7件のスナップショットを保持」、(3) 「スナップショットには機密データ（監査ログ整合性に使うセキュリティキー）が含まれる」と書いていました。いずれも**誤りでした**。(1) 構成要素は7項目で、追加は Security（`telemetry_salt` のみ）です。(2) `kirocrew-daily-snapshot` は v0.4.1 以前の公式ページには記載がありましたが、**v0.6.0 以降の公式ページ、v0.9.0 の仕様書、CHANGELOG のいずれにも記載がありません**。(3) 監査署名鍵 `sel_hmac.key` は含まれません。公式 `snapshot/` ページは v0.6.0 の時点で既にこの内容で（v0.7.2・v0.9.0 の `.md` は同一）、本サイトが追随していませんでした。

**出典**: <https://kiro.dev/docs/crew/features/snapshot/>（Page updated 2026-09-11）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.14.1〜v0.14.3での変更

公式 `running-24-7/`（Page updated 2026-10-28）・`features/multi-instance/`（2026-11-18）・`system/`（2026-11-18）は v0.14.0 の固定時点から変わっていません。CHANGELOG（3版とも `### Notable fixes` だけで、`Before you upgrade` 節はありません）の常駐化に関わる項目は次のとおりです。

- **Shared Kiro Crew と Amazon EC2**: 公式の新ページ `shared-crews/`（Page updated 2026-12-02）は、チームで使う Crew を EC2 で常駐させる手順（Amazon Linux 2023、Session Manager、`kirocrew service install`、`loginctl enable-linger`、ダッシュボードのポート転送）とファイアウォールの許可名を記述しています。本サイトの [01_features/19_shared-crew.md](../01_features/19_shared-crew.md) を参照してください
- **リモート crew の停止の案内（v0.14.1）**: リモート crew への接続が、マシンが止まっていると報告したとき、Kiro Crew は `ssh_host` を指すのではなく、マシンを起動して接続し直すよう伝えます（CHANGELOG 0.14.1節 61行）。`instances.md` 1832行は、Connect が「the remote machine is stopped (start it, then Connect)」で失敗すると記述しています
- **Gateway の CPU（v0.14.1）**: Gateway が numpy を BLAS 1 スレッドで動かす変更は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md) の「v0.14.1〜v0.14.3での変更」を参照してください

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/instances.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**: <https://kiro.dev/docs/crew/shared-crews/>（Page updated 2026-12-02）

## v0.14.0での変更

v0.13.0・v0.13.1・v0.14.0 の CHANGELOG（`Before you upgrade` 節はありません）と、v0.14.0 の仕様書・公式ページで確認できた変更です。

- **Remote Crew の既定（出典間の食い違い）**: 本ページの「マルチインスタンス」の節は、v0.9.0 の記述（Remote crew sessions・既定オフ・`instances.enabled` を `true` にして再起動）です。現在の名称は **Chat on a crew**（0.10.0 以降。公式 `features/multi-instance/` 13-15行は Preview と記述）です。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
> - **公式 `features/multi-instance/`**（11・15行。Page updated 2026-11-18）: 「Opt-in. Off by default.」。`instances.enabled` を `true` にして Gateway を再起動する。公式 `configuration/` 127行も既定 `false`
> - **`instances.md` 6行・86-88行・577行、`config.md` 970行（false → true）、CHANGELOG 0.14.0節 56-61行**: Remote Crew は既定でオン。保存済みの `false` は保持される。ヘッダーの Crew switcher は Local とオープン中の crew をタブで表示し、Settings → Remote Crew で crew をすぐ追加・接続できる。Kiro のリレー経由の Remote Crew は Kiro にサインインすると現れる。`kirocrew remote-control on` は事前にリレーの設定を要さない

- **Docker の KAS エンジン**: `docker.md` 506-549行は、既定のイメージにエンジンはないが、Gateway が起動時にエンジンを見つけられないと約55 MB をホームのボリュームに取得すると記述します（`agent.kas_bundle` の値によりません）。取得に失敗すると、そのルートを取る次のチャットが再試行します。`docker exec <container> kirocrew kas install` でも取得できます。本ページの「既定のイメージは KAS エンジンを持たず、`agent.kas_bundle`（既定オフ）を使うには先に `kirocrew kas install` が要る」は v0.12.2 までの記述です
- **LTS の呼称**: `remote-and-mobile.md` 257-258行は「An LTS build allows neither until a policy names it」と記述します（本ページの「エンタープライズビルド」は v0.12.2 までの語です）。Tailnet のアクセスは、ポリシーの `capabilities.tailnet_origin` だけに従います
- **公式 `system/`**（Page updated 2026-11-18）: Usage の Estimated Tokens カードと Est. tokens 列は 60-61行、Crew log は 48-54行、`resource_limits` の表は 29-39行で、「Memory by part」の節が 17行から加わりました。Settings → Advanced の項目は CHANGELOG 0.13.0節 397-402行にあります
- **`kirocrew://` deep link と `kirocrew remote-control`**: CHANGELOG 0.13.0節 375-379行に Remote Crews と deep links の記述があります。個別の確認はしていません（未確認）

- **`cli.md`・`remote-and-mobile.md` の行番号（v0.14.0）**: macOS の `restart` の `launchctl kickstart -k` と「`unload` half」の記述は `cli.md` 2897-2901行（v0.12.2 は 2462-2466行。macOS の `restart` の方式の食い違いは継続）、`restart --when-idle` は 2757行以降、表の `stop` 409行・`restart` 410行・`service install` 412行です。`remote-and-mobile.md` は、Node.js `>=22.12.0` が 28行、RAM（「no single published floor」）が 29行、`sync-to-remote.sh` の節が 152行から、Remote Crew のペインが開かない場合が 310行から、リバースプロキシが 609行、サブパスが 967行、Shared Crew が 1000行から、Web Push が 858行付近です

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/instances.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/docker.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/remote-and-mobile.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## 未確認事項

- マルチインスタンスの詳細な運用手順（公式ページの参照のみで、本サイトでは概要にとどめる）
- Fargateの最大同時タスク数（10）を `cloud.json` で変更できるか（**v0.12.2 でも継続**。CHANGELOG v0.7.0節（v0.12.2 のタグでは 1844行）と、公式 `features/multi-instance/` ページ51行・`cloud.md` 280行（v0.11.1 では 259行）で記述が異なる）
- Fargate接続方式をダッシュボードから追加できるか（**v0.12.2 でも継続**。公式 `features/multi-instance/` ページ49・96-102行と、`cloud.md` 227行（v0.11.1 では 206行）・`remote-crew-on-fargate.md` 95行で記述が異なる）
- 常時稼働ホストのRAMの下限（公式 `running-24-7/` ページ134行（Page updated 2026-10-28）は「~10 GB minimum」、リポジトリの `remote-and-mobile.md` 29行は「no single published floor」。**v0.12.2 でも継続**。v0.9.0 の再検証で見つかった食い違い）
- `scripts/sync-to-remote.sh` の仕様と、公式ページが求めるWALファイルの同期との関係（上記「リモートホスト」節の注記。公式ページ174・176・178行。**v0.12.2 でも継続**。裁定しない）
- Crew log の保存形式が pre-release のままかどうか（v0.7.2 の公式ページの記述。v0.12.2 の公式 `system/` ページ（Page updated 2026-11-12）・`crew-log-core.md`・`crew-log-emitter.md` にも「pre-release」の語は見つからず、判定できない。前回の公式ページ本文が手元に無く、記述が消えた時期は特定できない）
- Usage タブの推定トークンの表示（CHANGELOG v0.11.0節 166-167行（v0.12.2 のタグでは 505行）は表示しなくなったと記述、公式 `system/` ページ（Page updated 2026-11-12）は Estimated Tokens カードを記述。**v0.12.2 でも継続**。**v0.11.0 で生じた新規の食い違い**。上記「Usage」節参照。裁定しない）
- macOS の `kirocrew service install` が起動時に自動起動するか（`cli.md` 377行は「auto-starts on boot」と書き、`install.md` 845-849行・`macos-troubleshooting.md` 179-222行はログイン時のみと記述。**v0.12.2 でも継続**。上記「macOS」節参照。裁定しない）
- macOS の `kirocrew restart` の方式（`cli.md` 2462-2466行は `launchctl kickstart -k`、公式 `running-24-7/` ページ20行と公式 `cli-reference/` ページ82行は unload+load。**v0.12.2 の公式ページで確認した新規の食い違い**。上記「macOS」節参照。裁定しない）

> 以前ここに記載していた「Remote crews の現行UI表示名」は、v0.9.0 で公式ドキュメントと `instances.md` がともに「Remote Crew」に統一されたため**解消**として外しました（上記「Remote crews」節参照）。「`instances.enabled` が live か要再起動か」の同一ページ内の記述差も、v0.9.0 の公式ページが起動時に読まれる旨に揃ったため解消しています。

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/running-24-7/>、<https://kiro.dev/docs/crew/features/multi-instance/>、<https://kiro.dev/docs/crew/features/snapshot/>
- CLIコマンド: [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md)
