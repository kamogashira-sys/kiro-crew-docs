# CLIコマンド一覧

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）
**出典**: <https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 表記あり）
**出典**: リポジトリ README
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）
**出典**（`cloud`サブコマンド完全一覧・`eval`/`telemetry`掲載漏れの指摘）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cloud.md>
（参照: 2026-08-22 / commit `21584ea` / 版 v0.3.0）
**出典**（v0.7.0の新規コマンド・pod の対応プラットフォーム・`token`の403・`eval`/`telemetry`/`tailnet`の再測定）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cloud.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**（v0.9.0での再検証: コマンド一覧の突合・`cloud`の13サブコマンド・`cron add`・`memory create-store`・`snapshot --strict`・`desktop`・`token`の応答待ち）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.9.0）: <https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-10-20）
**出典**（v0.11.1での再検証: コマンド一覧の突合・`kas`・`stop`/`restart`・`memory forget`・`chat --agent`・`cron`・`snapshot`・`config set`・`app`・`cloud iam-boundary`・`--version`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.11.1）: <https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-10-20）
**出典**（v0.12.2での再検証: コマンド一覧の突合・`open`・`perf`・`kas login`・`app update`・`restart --when-idle`・`doctor` の27項目・`cron add`・`policy source/fetch`・`config defaults`）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（v0.12.2）: <https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-11-06）
**出典**（v0.14.0 での再検証・サブコマンド語44→56・新規12語）: <https://kiro.dev/docs/crew/interfaces/cli-reference/>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>（cli-reference は Page updated 2026-11-18）
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [コマンド一覧](#コマンド一覧)
- [v0.14.1〜v0.14.3での変更](#v0141v0143での変更)
- [v0.14.0での変更](#v0140での変更)
- [v0.12.2での変更](#v0122での変更)
- [v0.11.1での変更](#v0111での変更)
- [v0.9.0での変更](#v090での変更)
- [v0.8.0での変更](#v080での変更)
- [v0.7.0での変更](#v070での変更)
- [v0.3.0での変更](#v030での変更)
- [クラウド・Pod（見落としやすいコマンド群）](#クラウドpod見落としやすいコマンド群)
- [`token`の出力ストリーム契約](#tokenの出力ストリーム契約)
- [未確認事項](#未確認事項)

---

> **方針の訂正**: 当初このページは公式 `cli-reference` とREADMEの2系統のみを突合して作成していましたが、**リポジトリのモジュール仕様（`docs/system-specs/modules/cli.md`）に、公式ページより遥かに完全なコマンド一覧が存在する**ことが判明したため全面改訂しました。一次情報ヒエラルキーの順位1（リポジトリのモジュール仕様）を最優先する本サイトの原則に従い、本ページは`modules/cli.md`を主たる出典とします。

## コマンド一覧

`docs/system-specs/modules/cli.md`「## Commands」節の実測（一部説明を要約）。**v0.12.2（`b659923`）で確認し直した行は v0.12.2 の行番号（旧版の行番号を併記）、それ以外の行の行番号は v0.11.1（`fe6f5be`）または v0.9.0（`99e6253`）のものです。** v0.12.2 の `modules/cli.md` は全体に行がずれています（例: `chat --agent` は 331→346行、`cron` は 343→358行、`app` は 345→360行）。v0.11.1 からの差分は下の「[v0.12.2での変更](#v0122での変更)」に、それ以前の差分は「[v0.11.1での変更](#v0111での変更)」と「[v0.9.0での変更](#v090での変更)」にまとめています。

| コマンド | 説明 |
|---------|------|
| `kirocrew chat [-m "msg"] [--model X] [--agent NAME]` | チャット。対話モード／単発メッセージ／モデル上書き。**`--agent <name>`**（v0.10.0〜）: `config.agents` のキーは crew member として解決され、それ以外の名前は kiro agent としてそのまま kiro-cli に渡される。対話の権限プロンプトは `[a]` 1回許可・`[d]` 拒否（既定）・`[o]` エージェントへ返信しながら拒否（v0.11.0〜）。バックエンドがターンを終わらせなかった場合（stop reason が `timeout` または `stale_recover`）は、通知を出して exit 1（`modules/cli.md` 346行（v0.12.2。v0.11.1 では 331行）。1039・1167-1169行（`fe6f5be`）の対応箇所は v0.12.2 では再測定していません） |
| `kirocrew gateway [--slack-only] [--no-crons]` | Gateway起動（ダッシュボード＋メッセージングチャネル） |
| `kirocrew setup [--agent-only] [--slack]` | エージェント設定インストール・プロジェクトディレクトリ保存・認証情報設定 |
| `kirocrew doctor` | kiro-cliの導入・設定の妥当性検証。**v0.12.2 の `modules/cli.md` 1755-1795行「Doctor Checks」は27項目**（v0.11.1 の 1419-1449行は24項目）。新規は項番 22（Cron script sources）・26（Service launch、助言）・27（Agent spec `allowedCommands`）で、23（Hook auto-approve）・24（ACP runtimes、Linux のみ、助言）・25（Ledgers、助言）は番号が移った。**KAS bundle route（組み込みエンジン）では、項番 1（`kiro-cli` binary）と項番 2（Node.js）は、無くても `⏭ … not needed` で失敗にならない**。`doctor --bundle` は健全性の報告ではなく診断 zip を作るモード。項目の一覧は [03_deployment/05_troubleshooting.md](../03_deployment/05_troubleshooting.md) を参照 |
| **`kirocrew ledger-sweep`**（v0.7.0） | 終了済みに見えるsessionとconductor-workのledgerを一覧表示（種別・保存先ディレクトリ・ledgerキー・フェーズ／項目数・経過時間・該当理由）。**dry-runで、何も削除しない** |
| **`kirocrew ledger-sweep --purge [--older-than-days N] [--purge-unreadable]`**（v0.7.0） | dry-runが列挙したledgerを削除する。**取り消し不可・明示実行のみで、自動では動かない**（Gatewayのフック・履歴削除経路・MCPツールのいずれからも到達しない）。各削除は保存先のロック下で再判定され、ledgerが再び使われ始めていれば拒否される。**既定のアイドル期間は30日**（有限の非負数のみ。`nan`・`inf`は拒否）。読めない記録は`--purge-unreadable`を付けない限り残す |
| `kirocrew cron add/list/remove` | Cronジョブ管理。`add` は、エージェントのprompt／`--script FILE.py:FUNC`（`<config_dir>/crons/` に既にあるPython関数。CLIは登録するだけでコピーしない）／`--command SHELL` のいずれかを、`--every`／`--cron`／1回限りの `--at` のちょうど1つで登録する（v0.8.0）。`--timezone` は `--cron`・`--at` に効き、`--every` とは併用不可（既定は設定のグローバルタイムゾーン、無ければ UTC）。ほかに `--timeout-secs`（1〜86400、既定1800）、**`--auto-pause-after N`**（連続失敗で自動停止する回数。`0` は自動停止しない。`0` のまま失敗を続けるジョブは、次の実行の前に 5 分待ち、失敗ごとに待ち時間を倍にして最大 1 時間待つ。`cron update` にもある。v0.11.0〜。`modules/cli.md` 343行、`fe6f5be`）、**`--alert-after N`**（失敗メッセージを送るまでの連続失敗回数。既定 1。ベルは毎回の失敗を記録する。`cron update` にもある。v0.12.0〜。CHANGELOG.md v0.12.0節 286行）、**`--project-path DIR`**（エージェントセッションのプロジェクトディレクトリ。`cron update` で `--project-path ''` を渡すと解除。`cron list` が表示する。v0.12.0〜。同 287行）、`--model`、`--[no-]persistent-session`、`--[no-]minimal-context`、`--hide-in-chat`。1回限りの `--at` は「in 2 days」「in 1 week」のような日・週の指定を受け付け、タイムゾーン指定の無いジョブは既定のタイムゾーン設定に従う（コンピュータの現在のゾーンが「Local」。ゾーンを検出できないと UTC。CHANGELOG.md v0.12.0節 287行）。`--every 0` と空の `--cron` は理由を示して拒否され、`cron update` で書き込む変更が無いときは警告して非0で終わり、`cron remove` は未知の id で exit 1（`modules/cli.md` 358行）。拒否は stderr に出て非0で終わる（argparse のフラグ組み合わせは2、検証・セキュリティ・ストアの拒否は1）。**`--managed-by KEY`**（v0.9.0）: 外部インストーラの provenance キー（ASCII `[A-Za-z0-9][A-Za-z0-9._:/@+-]{0,199}`）をジョブに記録する。キーはストア全体で一意で、同じキーでの2回目の `add` は拒否される。再インストールは `cron remove --managed-by KEY` のあと `add`（新しい id が付く）。`remove` は id か `--managed-by` のどちらか一方（`modules/cli.md` 226行（v0.9.0）・358行（v0.12.2）、公式 `cli-reference` ページ） |
| **`kirocrew cron pause/resume/trigger <id>`** | 一時停止／再開／即時実行。`pause`・`resume` は未知の id で exit 1（`Job not found`）、`trigger` は実行中のGatewayへの要求が失敗または拒否されたとき exit 1（`modules/cli.md` 436行） |
| `kirocrew spawn run/list` | サブエージェント管理。`list` は、未開始の accepted spawn（🕒と待ち理由）と再開待ちも表示する（`modules/cli.md` 227行）。`spawn run` は **`--model`・`--agent`・`--crew`** を取る（v0.11.0〜。CHANGELOG.md v0.11.0節 471-472行（v0.11.1 のタグでは 133-134行）。`modules/cli.md` の表の `spawn` 行（v0.12.2 では 359行。v0.11.1 では 344行）には、v0.12.2 でも載っていない。公式 `cli-reference` ページ246-258行にはある） |
| `kirocrew app install/list/enable/disable/update/uninstall[--purge-data]/dev` | App Kit管理。**v0.12.2 の表には `update NAME [--source DIR]`・`info <name>`・`init <name> [--dir DIR] [--backend] [--ui] [--cron]` の行もある**（`modules/cli.md` 360-366行。公式 `cli-reference` ページ363-376行にも `update` と `--source` がある。CHANGELOG.md v0.12.0節 300行）。**`app update` は実行中の Gateway が必須**で、Gateway が止まっている・届かないときは何も変えずに exit 1（file-only の経路は無い）。`--source DIR` を付けるとアプリのファイルをそのディレクトリから置き換え、そのディレクトリが記録されるソースになる。付けないときは記録済みのソース（インストールまたは前回の更新の元）から更新する。`data/`・アプリの secret・有効状態は保たれる。`app init` は新しいアプリのひな形を作る。 **`install`・`enable`・`disable`・`uninstall` は、起動中の Gateway へ owner-only のダッシュボードソケット経由で送られ、変更が即座に反映される。Gateway に届かない場合はファイルだけを編集し、次の Gateway 起動で反映される**（`modules/cli.md` 360行（v0.12.2。v0.11.1 では 345行）。`app import --install` は引き続きファイルだけを扱い、変換した App をオフ・未登録のまま残す） |
| **`kirocrew app import <package-dir> [--out DIR] [--name NAME] [--install]`**（v0.7.0） | 他のエージェントハーネス向けのプラグインパッケージをAppディレクトリに変換し、対応先の無い要素をすべて報告する。**読み取りとコピーのみで、パッケージ内のものは何も実行しない** |
| `kirocrew learn add/list/remove` | 学習した修正の管理 |
| `kirocrew run TASK.md` | 仕様ファイルから自律タスクを実行 |
| `kirocrew token` | 認証トークン付きダッシュボードURLを出力 |
| `kirocrew logout` | 全アクティブダッシュボードセッションを無効化（リフレッシュチェーン含む）。**⚠️ v0.3.0のCHANGELOGはこれを新規変更として記載しているが、この記述は`64060f3`時点で既に存在した。下記「[`kirocrew logout` の変更に関する食い違い](#kirocrew-logout-の変更に関する食い違い裁定しない)」参照** |
| `kirocrew manifest` | ユーザーエイリアス自動入力済みのSlackマニフェスト生成 |
| `kirocrew update` | 最新版へ更新（git fetch→上流コミットをピン留め→**この venv が `requires-python` を満たさないリビジョンは拒否**（v0.7.0）→ピン留めしたコミットへhard reset＋再ビルド。分岐したチェックアウトは拒否され、`--force`でローカルコミットを破棄）。**wheel インストール（gitチェックアウト無し）は導入形態で分岐**する（v0.9.0 の仕様書）: 管理対象 venv は自前のエンジンで更新し、pipx はインストーラを再実行する（Windows 非対応）。利用者が管理する素の `pip install` 環境は exit 1 で拒否し、その場の upgrade コマンドと Gateway 再起動コマンドを示す（署名付きの upgrade コマンドを示せないときはその旨を示す）。更新後、実行中のGatewayが自分のポートを所有し local secret を持つ場合に限り `POST /api/update/revalidate` で更新バッジの再確認を依頼する（失敗しても exit code は変わらない）（`modules/cli.md` 1222-1294行は v0.11.1 の行番号で、v0.12.2 では 1796-1978行）。**v0.12.2: ダッシュボードのビルドが失敗すると exit 1 で止まり、再起動の案内を出さない**（ログは `<データホーム>/logs/frontend-build.log`）。**各更新経路は、そのリリースがピン留めする KAS エンジンも入れる**（`kas install --if-in-use`。エンジンが必須なのに失敗すれば更新の失敗、任意なら警告つきで exit 4）。成功したときは、どのインストール形態でも再起動の案内で終わる（同 373行）。KAS bundle route では `kiro-cli update` を飛ばす。**Update ボタンと自動更新は Gateway を再起動せず、更新は次の起動時に適用される**（CHANGELOG.md v0.12.2節 11行、`modules/cli.md` 3143-3160行）。詳細は下記「[v0.12.2での変更](#v0122での変更)」 |
| `kirocrew status` | 実行中Gatewayの統計を表示 |
| `kirocrew stop [--port N]` | Gateway停止（サービス認識。稼働中ならsystemd/launchdサービスを停止）。`--port` を渡すとサービスの短絡を迂回する。**`--port PORT --expect-pid PID`**（v0.9.0 の仕様書）は、呼び出し側（デスクトップアプリの固まったGateway再起動）がGatewayを特定済みのときの絞った停止で、`os.pidfd_open` と `signal.pidfd_send_signal` が無いホスト（macOS・Windows）では signal を送らず exit 1（`modules/cli.md` 1404-1420行）。**v0.11.1 から、デスクトップアプリが管理する Gateway は何も送信せず exit 1 で拒否する**（`reason=desktop_app_supervised`。`--port N` は、この `KIROCREW_HOME` の Gateway が N で待ち受けているときだけ適用。`--expect-pid` を付けたアプリ自身の停止は拒否しない。`modules/cli.md` 356・1786-1792行（`fe6f5be`）。**v0.12.2 の `modules/cli.md` 375行・2217-2338行**: systemd がどのスコープでも停止を拒否したとき（sudo または polkit の拒否）は、成功とせず exit 1 で、ポート経由の停止へ落とさず、手で実行するコマンドを示す（`reason=service_stop_refused`。CHANGELOG.md v0.12.2節 33行）。`kirocrew.service` が別ユニットの実行中の alias のときも拒否する（`service_name_is_alias`） |
| `kirocrew restart [--port N]` | Gateway再起動。detached fork の経路は、`/api/ready` が応答し run marker の pid が前のGatewayと異なるまで待ってから成功を表示する（v0.9.0 の仕様書）。置き換えが即死したら終了ステータスを示して exit 1、期限（既定60秒）内に ready にならなければ exit 1。期限は環境変数 `KIROCREW_RESTART_READY_TIMEOUT` で指定でき、15〜180秒に丸められる（`modules/cli.md` 1606-1626行）。**v0.11.1 から、デスクトップアプリが管理する Gateway は拒否する**（`stop` と同じ。アプリ内の Settings → About → Restart gateway かアプリの終了を案内する。`modules/cli.md` 357・1951-1956行（`fe6f5be`）。v0.12.2 では 376・2339-2552行）。置き換えた Gateway がすぐ終了した場合、ポートがなお HTTP に応答していれば `Nothing is serving port` ではなく「exited at once … Port P still answers HTTP」を出し、`gateway.lock` の保持者を名指しする（`backend-dist` から動いていればデスクトップアプリと呼ぶ。終了コードと監査は同じ。同 1995-2004行）。macOS では `launchctl kickstart -k` を使い、`unload`+`load` は使わない（`modules/cli.md` 2462-2466行（v0.12.2。v0.11.1 では 1942-1950行）。**公式 `running-24-7/` ページ20行と公式 `cli-reference/` ページ82行は「unload + load on launchd」と記述しており、食い違っています。詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md) の「macOS」節。裁定しない**）。**`kirocrew restart --when-idle [--max-wait SECONDS]`**（v0.12.1〜。`modules/cli.md` 2339-2410行。v0.12.1 タグの `modules/cli.md` が初出で、v0.12.0・v0.11.2・v0.11.1 のタグの同ファイルには `when-idle` の記述がありません。CHANGELOG.md の v0.12.0節・v0.12.1節にも説明はありません）は、何も実行中でないときだけ再起動する（既定の `--max-wait` は 600 秒、`0` は1回だけ確認。busy のまま期限が来ると exit 75、ゲートを持たない旧 Gateway には exit 69、アイドルを確認できなければ exit 78、`--when-idle` なしの `--max-wait` は exit 2。Remote Crew の Update と Restart は `restart --when-idle --max-wait 0` を使う。**公式 `cli-reference/` ページ（80-84行）に `--when-idle` の記載は無い**）。インストール済みのサービスが止まっていて Gateway も動いていないときは拒否して exit 1（`reason=service_installed_not_running`。CHANGELOG.md v0.12.1節 130-132行）。ポートが使用中のときは保持者を名指しして `--port` を勧める |
| `kirocrew service install/uninstall/status` | システムレベルのサービス化（systemd/launchd）。Linux の `status` は system／user の両スコープを表示し、いずれかが UP のときだけ exit 0。`uninstall` は自分が入れたユニットだけを消す（`sudo` で実行しない）（`modules/cli.md` 239-244行）。**macOS は system-level ではなくユーザー単位の LaunchAgent で、ログインしたときに起動し、ブート時には起動しない**（`install.md` 845-849行（v0.12.2。v0.11.1 では 805-808行））。`modules/cli.md` 377行（v0.11.1 では 358行）は「auto-starts on boot」とだけ書いており、記述が分かれる。**v0.12.2 では、systemd が起動していない Linux ホスト（`/run/systemd/system` が無い。PID 1 が別のものであるコンテナ、systemd を有効にしていない WSL）で `service install` は `sudo` も書き込みも行わず exit 1 で拒否し、`kirocrew gateway` を自前の supervisor で動かすよう案内する。ユニットの `User=` は `$SUDO_USER`（root 以外）→ `$USER` → `$LOGNAME` → uid の passwd エントリの順に決まり、root になるときは拒否される**（同 377行）。詳細は [03_deployment/03_running-24-7.md](../03_deployment/03_running-24-7.md) |
| `kirocrew logs [-f]` | ログ表示（追従可） |
| `kirocrew cloud launch/list/status/connect/tunnel/login/logout/stop/start/destroy/iam-policy/iam-boundary/doctor` | 自分のAWSアカウント内のEC2インスタンスのプロビジョニング・接続・管理（サブコマンドは13件。**v0.9.0 では `modules/cli.md` 246行・公式 `cli-reference` ページ「Cloud」節（Page updated 2026-10-20）・`modules/cloud.md` 13行のいずれも13件すべてを列挙しています**。v0.7.2 の `modules/cli.md` は`tunnel`・`login`・`logout`・`iam-boundary`を含まない9コマンドのみを列挙していました。13件の列挙は v0.8.0 タグの `modules/cli.md` 243行で既に揃っており、その差は v0.8.0 で解消しています）。**本サイトは以前 `logout` を載せていませんでしたが、v0.6.0 の `cloud.md` の一覧にも既に含まれていました**。`launch` のフラグは下記「[クラウド・Pod](#クラウドpod見落としやすいコマンド群)」参照。**`iam-boundary`**（v0.10.0〜）は、immutable な EC2 と Fargate の crew 権限バウンダリを事前作成する一回限りの管理者操作（`modules/cli.md` 363行（`fe6f5be`）。v0.12.2 では 382行） |
| `kirocrew security events [-n N]` | 最近のSEL監査イベント表示 |
| `kirocrew security verify` | SEL HMACチェーンの整合性検証 |
| `kirocrew secrets import [--apply]` | データホームの `.env` にある平文の認証情報を暗号化secrets vaultへ移す。**既定はdry-run**、`--apply`で保存し `.env` の該当行を `secret://KEY` 参照に書き換える。移すのは vault 対応の Jira 認証キー（`JIRA_API_TOKEN`・ホスト別 `JIRA_TOKEN_<HEX>`）のみ。`--file`オプションは無く、データホームの`.env`だけを読む。**`modules/cli.md` の「## Commands」表には無く、同ファイルの別節「## Secrets Command」（v0.9.0 では 761-775行、v0.12.2 では 1111行から）・`docs/guides/secrets-env.md` 94-98行・`docs/system-specs/modules/security.md` 656行に記載**（v0.9.0 の行番号。v0.6.0 の `secrets-env.md` にも既に記載あり。**v0.12.2 の表にも無いままです**。`secrets-env.md`・`security.md` の v0.12.2 での行番号は再確認していません）。vault の保存・一覧・削除はダッシュボードの **Settings → Secrets**（CLIは移行のみ。保存値を読み戻すコマンドは意図的に無い） |
| **`kirocrew file-delivery approve`**（v0.7.0） | 認証情報らしい内容を検出して`file_send`が配送を拒否したファイルについて、ダッシュボード所有者が **Settings → Security** で承認を準備したあと、**Gatewayホスト上で直接実行**して1回限りの承認を完了する。エージェント自身はこの手順を完了できず、Computer Use有効時は拒否される。**`modules/cli.md` には記載がなく、公式 `security/` ページ「Approve a flagged file delivery」節（`docs_md/security.md` 198-205行。Page updated 2026-10-12）・`docs/feature-map/README.md` 327-345行・CHANGELOG.md v0.7.0節 1157-1160行（`99e6253`。v0.7.2 のタグでは 445-448行）に記載**（v0.9.0 の `modules/cli.md` の表にも無いままです）。ネイティブWindowsでは承認は拒否される（[03_deployment/02_windows.md](../03_deployment/02_windows.md)参照）。**v0.12.2 の `docs/` 配下（`modules/cli.md`・`security.md`・`messaging.md`・`feature-map/README.md`）には `file-delivery` の語が残っていません**（v0.11.1 では5ファイルに出現。`cli.md` の「Owner-verified secret sends」の表の行も消えた。`security.md` 4580-4588行は、`file_send` の内容スキャンが所有者以外へ渡す経路だけに適用され、所有者自身の配送面は内容をスキャンせずに `file_send` が outbox へコピーすると記述）。CHANGELOG.md は v0.12.0〜v0.12.2 の節にこの変更を記述せず（`file-delivery` は 1901行、旧版の節にだけ出現）、公式 `security/` ページ（Page updated 2026-10-12）198-205行は `kirocrew file-delivery approve` を引き続き記述している。**コマンドが v0.12.2 に存在するかは、本サイトの一次情報では判断できない（未確認。`src/` の解析が必要）。裁定しない** |
| `kirocrew snapshot [output_dir] [--keep N] [--list] [--strict]` | 全状態のスナップショット作成（既定7件保持）。**v0.12.2: 出力先ディレクトリ `output_dir` を指定できる**（既定はデータホームの snapshots ディレクトリ。`output_dir` に `list`・`ls` だけを書くと、同名のディレクトリが無い限り exit 1 で拒否し、`--list` を案内する。`--keep` の新旧順は bundle 名の UTC スタンプ（mtime ではない）で、`--list` も同じ順の新しい順。`modules/cli.md` 386-389行）。**`--strict`**（v0.9.0 の仕様書）: 書き出した bundle が要求したエントリを省いたとき exit 3（既定は、不完全でも bundle を書いたなら exit 0）。bundle は残り prune は保留される。exit 1 は「使える bundle が作れなかった」の意味のまま（`modules/cli.md` 251・312-318行）。`--allow-unpinned-staging` は、ディレクトリを descriptor で固定できないプラットフォームでパス名ベースのステージングを許可する（同 258-259行。`restore` にもある）。**`--max-archive-gib N`**（v0.11.0〜）: bundle の展開後サイズの上限を N GiB（1〜1024、既定4）にする。指定しなくても、ステージ後の内容が上限を超える選択は、tarball を書く前に最大エントリと `--components`・このフラグを示して拒否される（`modules/cli.md` 377行（`fe6f5be`）。v0.12.2 では 397行） |
| `kirocrew restore <file> [--mode replace\|merge] [--components X,Y] [--dry-run] [--max-archive-gib N]` | スナップショット復元。`--max-archive-gib N`（v0.11.0〜）は、`--max-archive-gib M` で書いた bundle を N >= M で復元する。bundle が N GiB を超える、または展開先の空き容量を超えると宣言する場合は、展開の前に拒否される（`modules/cli.md` 378行（`fe6f5be`）。v0.12.2 では 398行） |
| `kirocrew config get [key]` / `set <key> <val>` / `edit` | 設定操作。**`set` は、読み込んだ設定にもスキーマにも無いキーを `Unknown key` で拒否して exit 1（`--local` でも）**（v0.11.0〜。`modules/cli.md` 587行（`fe6f5be`）。v0.12.2 では 671行）。**v0.12.2 では、次の場合に stderr へ警告が出る**: `--local` の書き込みが兄弟キーを消す場合（残すためのドット区切りの書き方を示す）、`config.local.json` が上書きするキーを base に書いた場合（上書きされる値は出さない）、`mcp_gateway.stub_servers` の承認が未了の場合。`knowledge.extraction_model` は長さとパターンを検査し、enum のキーは範囲外の値を exit 1 で拒否して正規の綴りで保存する（`modules/cli.md` 671行） |
| `kirocrew config defaults [keys…] [--adopt \| --keep]` | 保存済みの値のうち、置き換えられた旧既定値のままのものを一覧表示する（キーを指定するとそれだけ）。`--adopt`で保存値を外して現在の既定値を採用、`--keep`で保存値を意図的なものとして記録して通知を止める（公式`cli-reference`「`kirocrew config defaults`」節。v0.6.0の公式ページにも記載あり）。**v0.12.2 の `modules/cli.md` の表（674行）に載った**（v0.11.1 までは表に無かった）。v0.12.x で旧既定値の扱いに加わったキーは [02_configuration-keys.md](02_configuration-keys.md) を参照 |
| `kirocrew memory list/search/stats/audit` / `export/import/migrate` | ベクトルメモリの検査・移行。`export`・`import` は `--store <name>`（既定は既定ストア）を取る。`--include-markdown` は既定ストア専用（`modules/cli.md` 418-420行）。公式 `cli-reference` ページが挙げる `memory` の動詞は `list`・`search`・`show`・`stats`・`audit`・`export`・`migrate`・`backup`・`backups`・`restore`・`carve`・`retired`・`import` |
| **`kirocrew memory forget <key>`**（v0.10.0〜） | 既定ストアのセマンティックキーを1件削除する。値を表示してキーの再入力を求め、実行中の Gateway へ owner-only ソケット経由で `DELETE /api/memory/semantic/{key}` を送る。Gateway に届かなければ何も削除しない。表示した値が変わっていれば残す。`--superseded-by <key>` で勝者を記録できる（そのキーが有効でない、または自分自身のときは拒否）。キーが無ければ exit 1。エージェントのセッションのシェルからと、対話端末が無い場合は拒否される。Windows ではダッシュボードソケットが無いため使えず、ダッシュボードの Memory ページを使う（`modules/cli.md` 595行（`fe6f5be`）。v0.12.2 では 680行。CHANGELOG.md v0.10.0節 671行（v0.11.1 のタグでは 332行）） |
| **`kirocrew kas install/status/remove`**（v0.10.0〜） | Kiro Crew 自身の KAS エンジン（`<データホーム>/engines/kas/<version>/`: sha256 でピン留めした `@kiro/agent` と Node ランタイム）を入れる・確認する・消す。`install` はこの版がピン留めする版を入れ、ピンと一致しないマニフェストを拒否する。`--version`・`--unpinned`（別の版。テスト用）・`--url`（https のベース。既定は `agent.kas_bundle_url`）・`--from DIR`（オフライン用のローカルのマニフェスト）・`--force` を取る。データホームに同じ版があれば取得せず成功する。`status` はピンと、動いている版と、ディスク上の全ての版を表示し、`remove --version V` は1つの版を消す。サンドボックスの外で動かす運用者向けのコマンド（`engines` は書き込めるのがそこだけ）。**`cli.sh` と `install.sh` は、Kiro Crew を入れたあとに `kirocrew kas install` を既定で実行し（v0.11.1〜）、失敗しても警告とこのコマンドを出すだけで、`--no-kas` で省ける。どちらも `agent.kas_bundle` はオンにしない**（`modules/cli.md` 384行（`fe6f5be`）。v0.12.2 では 405行。CHANGELOG.md v0.11.1節 382-384行（v0.11.1 のタグでは 45-47行））。**v0.12.2: このホストが組み込みエンジンを動かせない（OS・アーキテクチャ用のビルドが無い、または glibc が下限未満）ときは exit 3（`HOST_UNSUPPORTED_EXIT`）で、1 ではない。両インストーラは、その場合、再試行の案内を出さずにその旨を表示する。`--if-in-use` の更新は同じ状況で exit 4**（CHANGELOG.md v0.12.0節 306行）。詳細は [03_deployment/01_installation.md](../03_deployment/01_installation.md) |
| **`kirocrew kas login/whoami/logout/route`**（v0.12.0〜） | Crew 自身の Kiro サインインを、ブラウザもダッシュボードのセッションも無いホスト（`kirocrew cloud login` で SSM 越しにサインインするリモート crew、ssh で入るヘッドレスホスト）の端末から行う（`modules/cli.md` 406行）。`login [--provider builder_id\|idc\|google\|github] [--start-url U] [--region R]` は device-code フローで、`Open <URL>` と `code: XXXX-XXXX` を表示して承認を待ち、vault に資格情報が入ると exit 0（保存済みの有効な識別情報があれば `already signed in` で exit 0）。`whoami [--format json]` は識別情報（`kiro-cli whoami --format json` の文書。トークンは出ない）を出して exit 0、サインアウト中は exit 1。`logout` は保存済みの識別情報をすべて消す。`route` は `agent.acp_backend` が `kas` かつ `agent.kas_bundle` がオンのとき `kas-bundle`、それ以外は `kiro-cli` を出す。MCP ツールではない（サインインは資格情報を動かすため、エージェントが誰のものかを選んではならない）。CHANGELOG.md v0.12.0節 218-223行にコマンド名の記載は無く、`kirocrew doctor` 側の記述だけがある |
| **`kirocrew memory create-store <name>`**（v0.9.0） | `config.json` の `memory_stores` に宣言した名前付きV1ストアのディレクトリを作る。宣言したストアは使用時には作られないため、ディレクトリを消したストアは、このコマンドを実行するまで欠けたままになる。既定ストア・宣言されていない名前・crewmateのストア（crewmate と一緒に作られる）は拒否される（stderr に1行、exit 1）。既にディレクトリがあれば何も変えない（`modules/cli.md` 423行、公式 `cli-reference` ページ） |
| **`kirocrew memory backup/backups/restore`**（v0.7.0） | Global・宣言済みの名前付きV1・所有中のV2ストアのホットコピーを取る（`--keep <n>`）／ストアのコピーを新しい順に一覧（`--store`）／復元をステージする（`--store`・`--from <file>`。既定はそのストアの最新）。**V1・V2とも復元はGateway再起動時に有効化**される |
| **`kirocrew memory retired`**（v0.7.0） | セマンティックな書き込みで置き換えられたエピソードを一覧し、1件を復元する（`--restore <id>`・`--limit`）。既定ストアのみ |
| **`kirocrew memory carve --store <name>`**（v0.7.0） | crewストアの行をcarveファセットで絞り込み・集計する。ファセットはcrewのメモリストアにのみ存在する |
| `kirocrew policy show/validate/explain/profile` | 実効セキュリティポリシーの検査 |
| **`kirocrew policy source`／`kirocrew policy fetch [--force]`**（v0.12.2 の表に掲載） | `source` は、このホストが中央のソースからポリシーを取得する構成かを表示する。`fetch` は中央ポリシーを今すぐ取得し、利用できれば適用する。`--force` は検証子を無視して文書全体を再取得する（`modules/cli.md` 684-685行。`docs/guides/enterprise-mcp-governance.md`・`governance.md` を参照。**CHANGELOG に説明なし**。これらの行が v0.11.1 の表に無かったかは、再確認していません） |
| **`kirocrew security deny-list`**（v0.12.2 の表に掲載） | 有効な拒否パターンを表示する（`modules/cli.md` 385行。CHANGELOG・公式ページに記載なし）。拒否パターンの面は [01_features/09_security.md](../01_features/09_security.md) |
| **`kirocrew open [SESSION] [--print]`**（v0.12.0〜） | デスクトップアプリを `kirocrew://chat?sid=<key>` の URL スキームでセッションに開く。`SESSION` を省くとアプリを前面に出す。`--print` は URL を出力するだけで何も開かない。セッションキーはデスクトップアプリのリゾルバと同じ文法で検査され、拒否されたキーは exit 2。macOS と Linux は `/usr/bin/open`／`/usr/bin/xdg-open` に URL を渡し、スキームを扱うアプリが無いと exit 1。Windows は `os.startfile` を使う。スキームはデスクトップアプリのインストーラが登録する（`modules/cli.md` 370行、公式 `cli-reference` ページ86-94行、CHANGELOG.md v0.12.0節 298行。**3系統で確認**）。公式ページは `stop`／`restart` がデスクトップアプリ管理の Gateway を拒否する点も記述（84行） |
| **`kirocrew perf sample [--seconds N] [--interval S] [--pid PID] [--call MODULE:CALLABLE] [--output PATH]`**（v0.12.0〜。デバッグ専用） | スタックをサンプリングして folded-stack 形式のプロファイルを書く。**`KIROCREW_DEBUG=1` が必要**。`--call` なしは実行中の Gateway（または `--pid`）に py-spy で接続し、`--call` は同じプロセス内で callable をプロファイルする。既定の出力は `./kirocrew-profile.folded`（`modules/cli.md` 403行。`perf` extra は `install.md` 506行付近の表）。**公式 `cli-reference` ページ・README・CHANGELOG に記載は無く、`modules/cli.md` の1系統だけで確認** |
| `kirocrew pod up/down/ls/prune/status/token/url/scenarios/api/logs/exec/install/provision` | 孤立ワークツリーのテストGateway。**v0.7.0で3プラットフォーム対応**: ユーザー単位・非昇格のバックエンドとして Linux `systemd --user`・macOS `launchd`・Windows Task Scheduler（`schtasks.exe`）を使う。いずれも無いホストではサービスマネージャに触れる動詞が1行メッセージで拒否される。**`pod api` は Linux＋macOS のみ**（AF_UNIXソケットが必要なため）。**v0.6.0までは Linux `systemd --user` 限定**（macOS/Windowsでは拒否）だった |
| **`kirocrew pod prune [--older-than D] [--all] [--dry-run] [--json]`**（v0.7.0） | 孤立したpodホームを一括で回収する。`--older-than` の既定は `3d`。`--dry-run` はプレビュー。**`modules/cli.md` の表には v0.9.0 の 426行で載りました**（v0.7.2 の表には無く、公式`cli-reference`「Isolated pods」節とCHANGELOG.md v0.7.0節で確認していました） |
| **`kirocrew pod up --no-token`**（v0.9.0 の仕様書） | メンバートークンを作らずにpodを起動する。`pod.token` の監査行は `skipped`（`reason=no-token`）、`--json` は空のトークンを返す（`modules/cli.md` 430行） |
| **`kirocrew pod up --no-embeddings`**／**`--wait-secs <SECS>`**（v0.7.0） | 埋め込みモデルなしでpodを起動する（podの環境のみに `KIROCREW_SKIP_MODEL_DOWNLOAD=1`。メモリ・ナレッジ検索はキーワード検索にフォールバック）／`pod up` のヘルス待ち時間（既定90秒。5〜3600秒にクランプ。`KIROCREW_POD_HEALTH_SECS` でも指定可） |
| `kirocrew knowledge dedup [--apply]` | ソース横断の重複ナレッジ文書を統合（dry-run既定）。**v0.12.0〜、サブアクションが無い・未知のときは非0で終わる**（`knowledge stats`・`app`・`agent`・`workspace`・`cron update` の変更が無いときも同様。スクリプトが終了コードに頼れる。CHANGELOG.md v0.12.0節 305行。`modules/cli.md` 399・694・698行） |
| **`kirocrew knowledge stats [--json]`**（v0.7.0） | ナレッジライブラリのソース・文書・項目を合計とソース別に数える。**読み取り専用**（SQLite `mode=ro` で開き、スキーマ移行や孤立データの掃除は走らない） |
| `kirocrew cron preview <script>` | Scriptのcronをローカルで実MCPツール付きで実行（通知はキャプチャして表示） |
| `kirocrew workspace create/update --dir <name>` | ワークスペース管理（`--dir`はデータホームの厳密な子孫のみ許可） |
| `kirocrew computer doctor [--json]` | Computer Useの利用可否レポート |
| `kirocrew computer apps` | 操作可能な画面上アプリの一覧 |
| `kirocrew computer call <tool> [k=v ...]` | Computer Useツールを1件実行（デバッグ・再現用） |
| **`kirocrew desktop metrics/tunnel`**（v0.9.0 の仕様書） | デスクトップアプリ向けの補助コマンド。`metrics` はアプリが記録したプロセスごとの CPU・メモリを表示する（`--json`、`--top`）。`tunnel` は（`--host`・`--local-port`・`--remote-port` を指定して）アプリが remote crew へ張る SSH フォワードをクライアント専用モードで維持する。アプリが起動し、拒否されたホストやポートで exit 2、SIGTERM・SIGINT・stdin の EOF で exit 0。Windows では提供されない（`modules/cli.md` 435行、`instances.md` の tunnel_keeper の節） |
| `kirocrew mcp-cron` / `mcp-core` / `mcp-computer` | kiro-cliが起動する内部MCPサーバ（`mcp-computer`は`argparse.SUPPRESS`で隠される） |
| `kirocrew --version` | 版表示。ソースチェックアウト（`<repo>/src/kiro_crew` 内で解決され、`BUILD_VERSION` の刻印が無い場合）では `(source checkout, not a release build)` が付く（v0.11.0〜。`modules/cli.md` 620行（`fe6f5be`）。v0.12.2 では 707行） |
| `kirocrew eval [--all] [--scenario <name>]` | マルチセッション評価ハーネス実行（`kirocrew gateway --test-mode`を別シェルで起動している必要あり）。公式`cli-reference`ページの記載。`modules/cli.md` 263行は `kirocrew eval [scenarios…] [--all] [--judge]`（引数なしは約30秒のsmoke test）と記載 |
| `kirocrew telemetry status/disable/enable` | 匿名テレメトリの送信内容の確認・無効化・有効化（`modules/cli.md` 266行。リポジトリREADMEにも記載） |
| **`kirocrew tailnet status/up/down`** | ダッシュボードをTailscaleネットワークに公開してそのoriginを信頼する／公開をやめる（`modules/cli.md` 265行）。`up`の詳細は`docs/guides/remote-and-mobile.md` 286・290・294行（`tailscale serve`を実行、443でHTTPS、印字されるURLはセッションを含まない）と`docs/system-specs/modules/governance.md` 1310行（`capabilities.tailnet_origin`）（いずれも`21584ea`時点の行番号） |

> **注記（v0.7.2 で訂正）**: 本ページは以前、`eval`・`telemetry`・`tailnet` は主出典 `modules/cli.md`「## Commands」節に記載が無いと注記していました。これは `21584ea`（v0.3.0）時点の `modules/cli.md` に基づく記述で、**v0.6.0 の `modules/cli.md`（191・193・194行）には既に3つとも記載されていました**（v0.7.2 では 259・261・262行、v0.9.0 では 263・265・266行）。本サイトの注記が追随していませんでした。`modules/cli.md` を主出典としても、他の一次情報だけに存在するコマンドを見落とさないよう、複数系統を横断確認する方針は変わりません（v0.9.0 時点では `config defaults`・`pod prune`・`file-delivery`・`secrets import` が `modules/cli.md` の表に無く、公式ページや別節・ガイドで確認していました。**v0.12.2 では `config defaults`（674行）と `pod prune` が表に載り、`file-delivery` は仕様書・ガイドから記述が消え、`secrets import` は引き続き表に無く「Secrets Command」節（1111行）にあります**）。
>
> `modules/cli.md` の表には、本サイトの表記規約上のCLIサブコマンド許可リストに未登録のコマンド群も記載されています（エージェント定義・履歴統合・AppArmorプロファイル管理など）。本ページはこれらを掲載していません。

## v0.14.1〜v0.14.3での変更

v0.14.1〜v0.14.3 で、`modules/cli.md` の表のサブコマンド（56語）は変わっていません（CLI 台帳 [`cli-commands.md`](../../scripts/kiro-crew-docs/ledgers/cli-commands.md)）。公式 `interfaces/cli-reference/`（Page updated 2026-11-18）も v0.14.0 の固定時点から変わっていません。挙動の変更は次の2点です（CHANGELOG 0.14.1節 57行。3版とも `Before you upgrade` 節はありません）。

- **`kirocrew run TASK.md`**: 無人の run で、ツール呼び出しが得られない承認を必要としたステップを通さず、`kirocrew run` は exit 1 で終わります。`taskrunner.md` 1419行は、エラーが拒否された呼び出しの数と `hooks.auto_approve_tools` での対処を示すと記述しています（[01_features/06_autonomy.md](../01_features/06_autonomy.md) の「v0.14.1〜v0.14.3 での変更」）
- **`kirocrew gateway`**: CHANGELOG は「コア数の多い Linux マシンで、ベクトルの比較に使う CPU が既定で減り、自分で設定した `OPENBLAS_NUM_THREADS` はそのままプールの大きさを決める」と記述しています。`modules/cli.md` 2007-2031行は、`gateway` コマンドが numpy を読み込む間だけ `OPENBLAS_NUM_THREADS=1` を設定してすぐ外すため、エージェント・MCP サーバー・シェルなどの子プロセスは引き継がないこと、運用者が `OPENBLAS_NUM_THREADS`・`GOTO_NUM_THREADS`・`OMP_NUM_THREADS` を設定していればその値を保つこと、`OMP_NUM_THREADS` は設定しないことを記述しています。CHANGELOG は Linux に限って書き、`cli.md` はプラットフォームを限定していません。本サイトは裁定しません

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/taskrunner.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

## v0.14.0での変更

`modules/cli.md` の「## Commands」節の表で、セルが `kirocrew <語>` で始まる語は v0.12.2 の44語から **56語**（新規12語。消滅0・改名0）になりました。公式 `interfaces/cli-reference/`（Page updated 2026-11-18）は39語を載せ、下の新規12語のうち `tmp`・`models`・`trace`・`remote-control` だけを載せています。READMEには新規12語のどれもありません。

| 語 | `cli.md` の行 | 内容 |
|---|---|---|
| `kirocrew tmp reclaim PATH... [--dry-run]` | 382 | `/tmp`・`/var/tmp` の直下にある、自分が所有して30分間変更されていないファイル・ディレクトリを削除（公式 cli-reference に記載あり） |
| `kirocrew mcp reload <server>` | 383 | 実行中の MCP ゲートウェイの daemon で、1つの MCP サーバのバックエンドを作り直す |
| `kirocrew models [NAME] [--json] [--port N]` | 386 | `--model` が受け付けるモデル名を一覧（公式 cli-reference に記載あり） |
| `kirocrew usage [--days N \| --since YYYY-MM-DD] [--by model\|agent\|channel\|session] [--json]` | 405 | 最近の消費（クレジット・ターン・コスト／トークン）を日別またはバケット別に表示 |
| `kirocrew gateway-pid [--port N]` | 406 | このホームの Gateway の pid を表示（v0.9.0 以降は表に無い語として記録していました） |
| `kirocrew secrets import/authorize` | 407 | vault の `.env` インポートと、Custom secret の origin ごとの許可（`ALLOWED_CLI_COMMANDS` には登録済み。表に載ったのは v0.14.0 が初） |
| `kirocrew bench list/fetch/retrieval/compare/kb-retrieval/lesson-recall/session-recall` | 408 | ベンチマークコーパスと golden set に対してメモリ層を測る |
| `kirocrew resume [SESSION...] [--all] [--port N]` | 411 | 実行中の Gateway でチャットを再開（引数なしは、最後の正常停止が切ったチャット） |
| `kirocrew acceptance-check --json <check> <ref>` | 437 | ゴールの受け入れチェックに、インストール済みエディションの `acceptance_checks` アダプタ経由で答える |
| `kirocrew trace show <key>` | 438 | キー（ターン ID・セッションキーなど）を持つ最新のトレースをウォーターフォールで表示（公式 cli-reference に記載あり） |
| `kirocrew remote-control [status [--json] \| on \| off]` | 449 | 個人の Remote Control 設定の端末側（公式 cli-reference に記載あり） |
| `kirocrew resource-subs list/remove <id>` | 775 | MCP リソース購読の operator 向けビュー |

**語は同じで行が変わったもの**（CHANGELOG 0.14.0節 33-38行ほか）: `kirocrew gateway --headless`（ダッシュボードなしで Gateway と Crew API を起動。`cli.md` 371行）、`kirocrew token --bearer`（Crew API の `Authorization: Bearer` 用の credential を stdout に出す。399行。`--ttl` の既定は `20h`）、`kirocrew chat --headless`・`--continue`・`--list`・`--resume`・`--or-new`、`kirocrew update --release VERSION`（403行）、`kirocrew cron history`、`kirocrew memory forget --file`・`restore`・`import-text`・`dream list`、`kirocrew service install --headless`（413行）、`kirocrew doctor`（31項目。[05_troubleshooting.md](../03_deployment/05_troubleshooting.md)）。`kirocrew gateway` の `--no-tunnel`（373行）・`--seed`（369行。開発用）もあります。`kirocrew logout --link <link>` は CHANGELOG 0.14.0節 35行と `remote-and-mobile.md` 746-749行にあり、`cli.md` の表にはありません。

`ALLOWED_CLI_COMMANDS` に未登録のまま残る語は `agent`・`consolidate`・`sandbox` です。`file-delivery` は v0.14.0 の `docs/`・`README.md` に記述がなく（公式 `security/` と CHANGELOG 0.7.0節にはあります）、未確認のままです。


**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.2での変更

v0.11.2・v0.12.0・v0.12.1・v0.12.2 に「Before you upgrade」節はありません（v0.11.2 は CHANGELOG に版節が無く、Release 本文にもありません）。`modules/cli.md` の「## Commands」節の表で、セルが `kirocrew <語>` で始まるサブコマンド語は、v0.11.1 の 42 語から v0.12.2 で **44 語**になりました（新規は **`open`** と **`perf`**。消えた語・改名された語はありません）。語は同じで行の内容が変わったものが多くあります。各コマンドの内容は、上の「[コマンド一覧](#コマンド一覧)」の表の該当行にあります。

**CHANGELOG が説明する項目**

- **`kirocrew open`**（v0.12.0）: デスクトップアプリをセッションに開く（CHANGELOG.md v0.12.0節 298行）
- **`kirocrew app update <name> --source <dir>`**（v0.12.0）: インストール済みのアプリを別のディレクトリから更新し、そのディレクトリをアプリのソースとして記録する。更新したエージェントとスキルの数を表示する（同 300行）
- **`kirocrew cron add` の `--alert-after N`・`--project-path DIR`・`--at` の日・週指定**（v0.12.0。同 286-287行）
- **スクリプトが終了コードに頼れる**: `knowledge stats`・`knowledge dedup`、サブアクションが無い・未知の `app`・`agent`・`workspace`、書き込む変更が無い `cron update` が非0で終わる（同 305行）
- **`kirocrew update`**: ダッシュボードのビルドが失敗したら再起動の前に止まり、各更新経路がピン留めされた KAS エンジンを入れる。`kirocrew doctor` がインストール済みと必要なエンジンの版を示す（同 304行）
- **`kirocrew restart`**: 止まったインストール済みサービスに対して拒否する。使用中のポートは保持者を示して `--port` を勧める（v0.12.1。同 v0.12.1節 130-132行）
- **`kirocrew stop`**: systemd が拒否した停止を成功と報告しない（v0.12.2。同 v0.12.2節 33行）
- **更新は実行中の Gateway を再起動しない**（v0.12.2。同 11行）
- **`kirocrew doctor`**: 選んだバックエンドで kiro-cli や Claude の部品が無いと失敗し、最初のチャットがダウンロードする KAS エンジンについては失敗でなく警告にし、任意の voice extra や ffmpeg が無くても失敗にしない（v0.12.1。同 137-139行）。KAS bundle route では Node を要求しない（v0.12.0 の同 336行、v0.12.2 の同 33行）
- **`kirocrew gateway`**: 状態を保存できないデータホームは「`Cannot persist state`」の1行で exit 1（v0.12.1。同 v0.12.1節 133-134行。`modules/cli.md` 22行）

**CHANGELOG が説明せず、`modules/cli.md` の差分で確認した項目**

- `kirocrew restart --when-idle [--max-wait SECONDS]`（v0.12.1 で追加。v0.12.1 タグの `modules/cli.md` が初出で、CHANGELOG に説明なし）と、その exit code（75・69・78・2）。`modules/cli.md` 2339-2410行
- `kirocrew service install` が、systemd が起動していない Linux ホストを拒否する。ユニットの `User=` の決め方（同 377行）
- `kirocrew kas install` の exit 3（このホストが組み込みエンジンを動かせない）と、`kirocrew kas login/whoami/logout/route`（同 405-406行）
- `kirocrew policy source`・`policy fetch [--force]`（同 684-685行）、`kirocrew security deny-list`（同 385行）
- `kirocrew snapshot [output_dir]`、`--keep` と `--list` の新旧順（同 386-389行）
- `kirocrew config set` の stderr の警告と、`kirocrew config defaults [keys…]` の表への掲載（同 671・674行）
- `kirocrew perf sample`（同 403行。デバッグ専用）
- 失敗時の終了コードと stderr の扱いの明確化: `learn remove <query>`（一致なしで exit 1）・`logout`・`eval`・`consolidate`・`memory export/import`・`memory backup/retired`（同 367・371・401・402・677-679行）
- `kirocrew doctor` の27項目（上の表の `doctor` 行）

行番号は v0.12.2（`b659923`）の `modules/cli.md` のものです。

### 公式 `cli-reference/` ページとの関係

公式 `cli-reference/` ページ（Page updated 2026-11-06。前回の固定時点の台帳の sha256 から変わっています）は、`memory forget`（301-312行）・`chat --agent`（131-143行の範囲）・`spawn run --agent/--crew/--model`（246-258行）・`open`（86-94行）・`app update`（363-376行）・`stop`／`restart` のデスクトップアプリ管理の拒否（84行）を記述します。**`kas`・`snapshot --max-archive-gib`・`perf`・`file-delivery`・`secrets import`・`ledger-sweep`・`tailnet`・`telemetry` の記述はありません**。前回の公式ページ本文が手元に無く、どの節が新しいかは確定できません（現行の本文に存在することだけを確認しています）。

公式ページの「Exit codes」表（527-536行）は、`0`（成功）・`1`（一般的なエラー）・`2`（引数が不正）・`3`（Gateway が動いていない。Gateway を要する CLI コマンド）・`10`（`kirocrew doctor` のヘルスチェック失敗）を挙げます。これは公式ページの1系統だけの記述です。`modules/cli.md` の `restart --when-idle` の 75・69・78 や、`snapshot --strict` の 3、`kas install` の 3・4 は、コマンド別の終了コードで、この表とは別の体系として書かれています。本サイトは両者の関係を裁定しません。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-11-06）
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
出典: CHANGELOG.md v0.12.0節 286-287・298・300・304-305・336行、v0.12.1節 130-139行、v0.12.2節 11・33行（`b659923`）

## v0.11.1での変更

v0.10.0・v0.11.0・v0.11.1 に「Before you upgrade」節はありません。`modules/cli.md` の「## Commands」節の表で、セルが `kirocrew <語>` で始まるサブコマンド語は、v0.9.0 の 41 語から v0.11.1 で 42 語になりました（新規は **`kas`** のみ。消えた語・改名された語はありません）。語は同じで行の内容が変わったものが多くあります。版は、v0.10.0 と v0.11.0 のタグの `modules/cli.md` との比較で絞りました。

**CHANGELOG が説明する項目**

- **`kirocrew kas install`**: ワンライナーと `install.sh` が既定で実行し、`--no-kas` で省ける（v0.11.1。CHANGELOG.md v0.11.1節 45-47行）。コマンド自体は v0.10.0 のタグの `modules/cli.md` 268行から確認できます
- **`kirocrew stop`・`restart` がデスクトップアプリ管理の Gateway を拒否する**、`restart` が他の Gateway がポートを使っていることを伝える（v0.11.1。同 46-48行）
- **`kirocrew memory forget`**（v0.10.0。CHANGELOG.md v0.10.0節 332行）
- **`kirocrew spawn run` の `--model`・`--agent`・`--crew`**、**`kirocrew cron add`／`update` の `--auto-pause-after`**、チャットの権限プロンプトが入力した返信を受け付ける（v0.11.0。CHANGELOG.md v0.11.0節 133-137行）。エージェント定義の作成・更新コマンドの `--model` も同じ節に記載がありますが、本ページはエージェント定義のコマンドを掲載していません（上の注記）

**CHANGELOG が説明せず、`modules/cli.md` の差分で確認した項目**

- `kirocrew chat --agent <name>`（v0.10.0。331行）、`kirocrew chat` が stop reason `timeout`／`stale_recover` で exit 1（1167-1169行）
- `kirocrew snapshot`／`restore` の `--max-archive-gib`（v0.11.0。377-378行）
- `kirocrew config set` の `Unknown key`（v0.11.0。587行）
- `kirocrew app install／enable／disable／uninstall` の即時反映（345行）
- `kirocrew cloud iam-boundary` の説明が EC2 と Fargate の crew 権限バウンダリへ（v0.10.0。363行）
- `kirocrew --version` のソースチェックアウト注記（v0.11.0。620行）
- `kirocrew doctor` の項番 23（v0.10.0）・24（v0.11.0）（1448-1449行）

上の行番号は v0.11.1（`fe6f5be`）の `modules/cli.md` のものです。各コマンドの内容は、上の「[コマンド一覧](#コマンド一覧)」の表の該当行にあります。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.10.0節 332行・v0.11.0節 133-137行・v0.11.1節 45-48行（`fe6f5be`）

## v0.9.0での変更

v0.9.0 に「Before you upgrade」節はありません。CHANGELOG.md v0.9.0節が CLI の変更として説明するのは `kirocrew memory create-store`・`kirocrew cron add --managed-by`・`kirocrew cloud launch` の `--ami`／`--extra-packages` の3点です（同 125-130行）。それ以外は **v0.9.0 タグの `modules/cli.md` で確認した内容で、CHANGELOG/Release 本文は説明していません**（`cloud` を除く各項目は、v0.8.0 タグの `modules/cli.md` に無いことを確認済み。`cloud` の13サブコマンドは v0.8.0 タグの `modules/cli.md` 243行に既にあり、下記のとおり v0.9.0 での新規ではありません）。

- **新しいサブコマンド語 `kirocrew desktop`**（`metrics`・`tunnel`）。`modules/cli.md` の表のセルが `kirocrew <語>` で始まるサブコマンド語は、v0.7.2・v0.8.0 の 40 語から v0.9.0 で 41 語になりました（新規は `desktop` のみ。消えた語はありません）
- **公式 `cli-reference` ページに「Cloud」節が新設されました**（v0.7.2 の取得内容には独立した見出しがなく、v0.9.0 の取得内容にある。Page updated 2026-10-20）。同じ13件を列挙しています。13サブコマンドが `modules/cli.md` に揃ったのは v0.8.0 で、v0.8.0 タグの `modules/cli.md` 243行が13件を列挙しています（v0.7.2 の同行は9件。v0.9.0 では246行）。`launch` のフラグは下記「[クラウド・Pod](#クラウドpod見落としやすいコマンド群)」を参照してください
- `kirocrew memory create-store`、`kirocrew cron add --managed-by`（`cron remove --managed-by`）、`kirocrew snapshot --strict`、`kirocrew pod up --no-token`、`kirocrew pod prune` の表への掲載（上の表の各行）
- `kirocrew update` の wheel インストールでの導入形態別の挙動、`kirocrew stop --port PORT --expect-pid PID`、`kirocrew restart` の readiness 待ち（上の表の各行）
- `kirocrew token` の「Gatewayが20秒以内に応答しない場合」の扱い（下記「[`token`の出力ストリーム契約](#tokenの出力ストリーム契約)」）
- `kirocrew spawn list` が未開始の accepted spawn を表示する、履歴統合を強制するコマンドは有界のパスで進むため、大きなバックログは `partially consolidated, N message(s) remain` で終わることがあり、その場合は再実行する。`spawn list` の表示については `modules/cli.md` 227行、統合のコマンドは同 262行

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-10-20）
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
出典: CHANGELOG.md v0.9.0節 125-130行（`99e6253`）

## v0.8.0での変更

- **`kirocrew cron add` が、すべての種類のジョブを登録できるようになりました**: script・command・1回限りのジョブが、ダッシュボードと同じオプションを取ります（CHANGELOG.md v0.8.0節 491-492行）
- **`kirocrew doctor` が、ビルドとずれたスキルを報告します**: skill-view の別名の滞留数も数えます（同 493-494行）。`doctor` の現在のチェック項目は [03_deployment/05_troubleshooting.md](../03_deployment/05_troubleshooting.md) を参照してください

出典: CHANGELOG.md v0.8.0節 489-495行（`99e6253`）
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.7.0での変更

- **新規コマンド**: `kirocrew ledger-sweep`（`--purge`）・`kirocrew app import`・`kirocrew knowledge stats`・`kirocrew memory backup/backups/restore/retired/carve`・`kirocrew file-delivery approve`・`kirocrew pod prune`・`kirocrew pod up --no-embeddings/--wait-secs`（上表の「（v0.7.0）」の行）
- **`kirocrew pod` が macOS（launchd）・Windows（Task Scheduler）でも動作**（CHANGELOG.md v0.7.0節 122-126行。下記「[クラウド・Pod](#クラウドpod見落としやすいコマンド群)」参照）
- **`kirocrew update` が `requires-python` を満たさないリビジョンを拒否**（CHANGELOG.md v0.7.0節 151-153行）
- **`kirocrew token` の失敗理由に「Gatewayが拒否した（HTTP 403）」が加わりました**（下記「[`token`の出力ストリーム契約](#tokenの出力ストリーム契約)」参照）

`kirocrew ledger-sweep`・`kirocrew memory backup/backups/restore/retired/carve`・`kirocrew pod up --no-embeddings/--wait-secs`・`token` の403の扱い: 本内容は v0.7.2 タグの仕様書で確認したもので、CHANGELOG/Release 本文（「A small fix.」）は説明していません（`modules/cli.md` の v0.7.2 のタグでの行番号は 221-222・334-336・342-343・362-370行。v0.9.0 のタグでは 224-225・418-424・431-432・449-461行）。いずれも v0.6.0 の `modules/cli.md` には無い記述です。`app import`（CHANGELOG.md v0.7.0節。v0.7.2 のタグでは 400-402行）・`knowledge stats`（同 263-267行）・`file-delivery approve`（同 445-448行）は CHANGELOG に記載があります。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**: <https://kiro.dev/docs/crew/interfaces/cli-reference/>・<https://kiro.dev/docs/crew/security/>（Page updated 表記あり）

## v0.3.0での変更

### `kirocrew policy show` の詳細

`show`は拒否コマンドカタログを**カテゴリ別のグループ件数として要約**し、**`--ids`** を付けると各カテゴリのrule idを列挙します。**エンタープライズポリシーが有効かどうかに関わらず、全インストールで利用可能**です。

出典: `docs/system-specs/modules/cli.md` 135行（`21584ea`）／CHANGELOG.md v0.3.0節 176行「**`kirocrew policy show` lists the denied-command catalog**, so you can read what is blocked without going to the source」。拒否ルールの件数（137）は [01_features/09_security.md](../01_features/09_security.md)、ポリシーの配置は [03_deployment/04_security-hardening.md](../03_deployment/04_security-hardening.md) を参照してください。

### `kirocrew logout` の変更に関する食い違い（裁定しない）

CHANGELOGはv0.3.0の破壊的変更として「**`kirocrew logout` now revokes refresh tokens**, not just access tokens（access tokenだけでなくrefresh tokenも失効させる）」を挙げています（19行）。**しかし本ページの主出典`modules/cli.md` 107行は、本サイトがv0.2.0として固定している`64060f3`の時点で既に「Revoke all active dashboard sessions, refresh chains included」と記述していました**（`21584ea`でも同一文）。

つまり**CHANGELOGはこれをv0.3.0の新規変更として記載しているが、モジュール仕様は`64060f3`時点で既に同じ内容を記述していた**という状態です。**どちらが実際の変更時期を示すか・なぜ食い違うのかは公式に説明がないため、本サイトは推測せず両方を記載します。**

出典: CHANGELOG.md v0.3.0節 19行（`21584ea`）／`docs/system-specs/modules/cli.md` 107行（`64060f3`・`21584ea`の両方で同一文であることを実測）。

**v0.9.0 でも継続しています**: CHANGELOG.md v0.3.0節（v0.9.0 のタグでは 2255-2256行）は同じ記述で、`modules/cli.md` 235行（`99e6253`）は「Revoke all active dashboard sessions, refresh chains included」と記述しています（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）。

**v0.11.1 でも継続しています**: `modules/cli.md` 352行（`fe6f5be`）は「refresh chains included」を含む同じ記述で、CHANGELOG.md の v0.3.0節（v0.11.1 のタグでは 2657行）も同じ記述です（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。

**v0.12.2 でも継続しています**: `modules/cli.md` 371行（`b659923`）は「refresh chains included」を含む同じ記述で（失敗時の stderr と exit 1 の説明が加わっています）、CHANGELOG.md の v0.3.0節（v0.12.2 のタグでは 2998行）も同じ記述です（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）。

## クラウド・Pod（見落としやすいコマンド群）

`kirocrew cloud` は、**v0.7.2 の公式 `cli-reference` ページには独立した見出しがありませんでした**が、リポジトリのモジュール仕様には完全なサブコマンド一覧が明記されており、**実在するコマンドです**。**v0.9.0 の公式 `cli-reference` ページには「Cloud」節が新設され**、13サブコマンドを列挙し、`launch` のフラグを説明しています（Page updated 2026-10-20）。`kirocrew pod` は **v0.7.2 の公式 `cli-reference` ページに「Isolated pods」節が新設**されています（v0.6.0 の同ページには無し）。

- **`kirocrew cloud`**: 自分のAWSアカウントにKiroCrewのEC2インスタンスをプロビジョニングして管理する、人間向けのインストーラ／コントロールプレーン。`launch`は6段階のウィザード。`tunnel`はSSMポートフォワードでダッシュボードを開く、`login`はSSM経由で`kiro-cli`のデバイスコード／ソーシャルサインインを実行、`iam-boundary`はimmutableなEC2とFargateのcrew権限バウンダリを事前作成するワンタイムの管理者操作（`modules/cli.md` 363行、`fe6f5be`。**v0.9.0 までの記述は「immutableなインスタンス権限バウンダリ」で、Fargate を含んでいませんでした**。`modules/cloud.md:13-16`（`99e6253`））
- **`kirocrew cloud launch` のフラグ**（公式 `cli-reference` ページ「Cloud」節、`modules/cloud.md` 171-181行）:
  - `--size <tier>`: インスタンスのサイズ階層（既定は balanced、または対話ピッカー）
  - `--subnet <SUBNET_ID>`: ネットワーク自動検出の代わりに、その正確なサブネットへ起動する。インターネットへの出口が必要
  - `--ami <AMI_ID>`（v0.9.0）: 最新の Amazon Linux 2023 の代わりに、自分の AMI から起動する。サイズ階層のアーキテクチャに一致し、AL2023 互換であること
  - `--extra-packages <PKGS>`（v0.9.0）: インスタンスに追加で入れる dnf パッケージ（カンマ区切り。例 `gh,jq`）。dnf が見つけられない名前は警告付きで飛ばされる（`/var/log/kirocrew-setup.log`）。名前は英数字と `. _ + -` で先頭は英数字、全体で256文字以内、重複は除かれる
  - `--new`: 保存済みのインスタンスを再開せず、別の新しいインスタンスを作る
  - `-y`, `--yes`: 既定を受け入れ、プロンプトなし
  - `--ami`・`--extra-packages` は**新しい箱にだけ**効く。既存スタックを再開する場合、対話では警告、`--yes` では失敗する（`--new` を使う）。ランチャはイメージを事前検査しない: アーキテクチャ違いはスタック作成時に失敗し、`dnf` や `cfn-signal` が無いイメージはブートストラップで失敗またはタイムアウトする（`modules/cloud.md` 171-181行、`docs/guides/cloud-instance-ssm-vs-ssh.md` 103-112行）
- **`kirocrew pod`**: 孤立したワークツリーのテスト用Gateway（ソースworktreeを、専用のGateway・データホーム・ポート・プロセス境界で動かす）。**v0.7.0 で Linux `systemd --user`・macOS `launchd`・Windows Task Scheduler の3つのユーザー単位サービスマネージャに対応**しました。Windowsでは現在のユーザーがスケジュールタスクを作成できる必要があり、**`pod api` はWindowsで使えません**（Unixドメインソケットが必要。代わりに `pod token` と印字されるURLを自前のHTTPクライアントで使う）。メモリ／CPUの上限とクラッシュ時の再起動の2つは systemd だけが強制します（`modules/cli.md` 338行）。**v0.6.0 までは Linux の `systemd --user` のみで動作**し、macOS/Windowsではsystemdに触れるすべての動詞が1行メッセージで拒否されていました

出典（pod）: `docs/system-specs/modules/cli.md` 426-432行（`99e6253`。v0.7.2 のタグでは 338行）、公式 `cli-reference` ページ「Isolated pods」節、CHANGELOG.md v0.7.0節（v0.7.2 のタグでは 122-126行）。

## `token`の出力ストリーム契約

`kirocrew token` は**機械可読なstdout契約**を持ちます。stdoutにはダッシュボードURLのみが流れ、すべての失敗理由（無効なTTL・Gateway未起動・Gateway到達不可・**Gatewayによる拒否**・空トークン）はstderrに出力されます。この契約は、リモートでの`kirocrew token`実行結果をSSH経由でパースする`mint_remote_token`が、stdoutからJWTを正規表現抽出するために必要とされています。

**Gatewayによる拒否（v0.7.0）**: GatewayがHTTPエラーで応答した場合は、`Could not reach gateway` ではなく、Gateway自身の理由を伴う拒否（`Gateway refused the token request (HTTP 403): <error body>`）として報告されます。`/api/token/local` は、呼び出し元のホスト由来を証明できない場合（サンドボックス内の呼び出し元・解決できないピアpid・Linuxで別のnamespaceなど）に403を返し、本文に対処方法を示します。これをネットワーク障害として報告すると、運用者を誤った対処に導いていたためです（`modules/cli.md` 362-370行）。

**応答待ち（v0.9.0 の仕様書）**: Gateway が要求を受け付けても 20秒の予算（`_TOKEN_REQUEST_TIMEOUT`）内に応答しない場合は、「Gateway on port N is up but did not answer within 20 s (busy)」と報告され、「Could not reach gateway」にはなりません。読み取りタイムアウトと、タイムアウトを包んだ `URLError` は busy として数え、接続拒否は「Could not reach gateway」のままです。負荷のかかった healthy な Gateway が 12〜14秒で応答することがあり、それを到達不能と呼ぶと、動いている Gateway を再起動する誤った対処に導くため、と仕様書は説明しています（`modules/cli.md` 463-470行）。本内容は CHANGELOG/Release 本文では確認していません。

出典: `docs/system-specs/modules/cli.md` 358-377行（`c67c506`。v0.9.0 のタグでは 449-470行）、463-470行（`99e6253`）。

## 未確認事項

- `kirocrew --help` による実機での突合（未実施。**継続**）
- `kirocrew logout` の変更時期（上記「[`kirocrew logout` の変更に関する食い違い](#kirocrew-logout-の変更に関する食い違い裁定しない)」。**v0.12.2 でも継続**。裁定しない）
- `kirocrew file-delivery approve` が v0.12.2 に存在するか（仕様書・ガイドから記述が消え、公式 `security/` ページは記述を残している。CHANGELOG に説明なし。`src/` の解析が必要。**新規**。上記の表の `file-delivery` の行を参照。裁定しない）
- `kirocrew perf` が公式ページ・README・CHANGELOG に無い点の経緯（`modules/cli.md` の1系統だけで確認。**新規**）
- 公式 `cli-reference/` ページ（Page updated 2026-11-06）の変更箇所（前回の本文が手元に無く、現行の本文に存在することだけを確認している）
- `docs/guides/secrets-env.md` 94-98行・`docs/system-specs/modules/security.md` 656行の `secrets import` の記述の v0.12.2 での行番号（再確認していません）

> 以前ここに記載していた「`eval`・`telemetry`が`modules/cli.md`から脱落している理由」は、v0.6.0 以降の `modules/cli.md` に両方とも記載されていることを確認したため外しました（上記「コマンド一覧」の注記参照）。

## 関連リンク

- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
- 設定キー: [02_configuration-keys.md](02_configuration-keys.md)
- 上限値: [05_limits.md](05_limits.md)
