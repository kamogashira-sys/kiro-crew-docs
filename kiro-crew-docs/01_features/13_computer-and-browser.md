# Computer Use・ブラウザ自動化

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>
（参照: 2026-08-29 / commit `bba3f195212992eaa07d83c082e1ec55e395c32b` / 版 v0.4.1）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-08-29 / commit `bba3f195212992eaa07d83c082e1ec55e395c32b` / 版 v0.4.1）
**出典**（v0.6.0 で公式ドキュメントに新設された2ページ）: <https://kiro.dev/docs/crew/features/computer-use/>・<https://kiro.dev/docs/crew/features/browser/>
**出典**（v0.7.0での変更・Windows のポインタの扱いの修正・ブラウザの記述の食い違い）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**: <https://kiro.dev/docs/crew/features/computer-use/>（Page updated 2026-08-31）・<https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-09-25）
**出典**（v0.9.0 での再検証・ブラウザの2経路・食い違いの解消・Computer Use の owner 専用 API）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。公式 `features/computer-use/` は Page updated 2026-08-31、`features/browser/` は 2026-09-25 で、いずれも v0.7.2 時点から変化なし）
**出典**（v0.11.1 での再検証・`dashboard.browser_local_origins`・利用者の Chrome へのアタッチ・Browser セクションの省略・Computer Use のエディション固定）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1。公式 `features/computer-use/` は Page updated 2026-08-31、`features/browser/` は 2026-09-25 で、いずれも v0.9.0 時点から変化なし）
**出典**（v0.12.2 での再検証・ブラウザの駆動方式の置き換え・Computer Use のガバナンスキー）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。`features/browser/` の公式ページは Page updated 2026-11-07 で、v0.11.1 の固定時点（2026-09-25）から更新されています。`features/computer-use/` は 2026-08-31 のまま変化なし）
**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）
**出典**（v0.14.0 での再検証・Linux の Computer Use・ブラウザの分離と実行上限・LTS の呼称）: <https://kiro.dev/docs/crew/features/computer-use/>（Page updated 2026-08-31）、<https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）、<https://kiro.dev/docs/crew/lts/>（Page updated 2026-11-21）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [Computer Use（デスクトップGUI自動化）](#computer-useデスクトップgui自動化)
- [ブラウザ自動化](#ブラウザ自動化)
- [v0.14.1〜v0.14.3 での変更](#v0141v0143-での変更)
- [v0.14.0 での変更](#v0140-での変更)
- [v0.12.0 以降の変更](#v0120-以降の変更)
- [v0.11.1での変更](#v0111での変更)
- [v0.9.0での変更](#v090での変更)
- [v0.8.0での変更](#v080での変更)
- [v0.7.0での変更](#v070での変更)
- [v0.6.0での変更（公式ドキュメントへのページ新設）](#v060での変更公式ドキュメントへのページ新設)
- [v0.4.0での変更](#v040での変更)
- [v0.3.0での変更](#v030での変更)
- [未確認事項](#未確認事項)

---

## Computer Use（デスクトップGUI自動化）

エージェントに、操作者自身のデスクトップアプリケーションを**プラットフォームのアクセシビリティ層経由**で読み取り・操作させる機能です。画面上のアプリを列挙し、1つのアプリウィンドウをインデックス化されたアクセシビリティツリーに展開し、要素をインデックスで指定して操作します（押す・入力・値の設定・スクロール・名前付きアクションの実行）。アドレス指定可能な要素を持たないUIについては、画面上の点（クリック・ドラッグ）を使います。

**この機能でないもの**（実装のギャップではなく、製品として意図的な決定であることが明記されています）:

- **要素指定・非ポインタ入力が既定であり、そのままで使える唯一の方法です。** `element_index` を指定した `computer_click` は `AXPress` を実行し、ポインタを一切介さずにコントロールを起動します。これがインデックスがある場合に `auto` が常に選ぶ方法です。座標クリックと `computer_drag` はキャンバス・地図・独自描画UI向けに用意されています。**macOS では**、これらも `click_method: "app_post"`（`CGEventPostToPid` で対象プロセスに位置付きのマウスイベントを送る）により物理カーソルには触れません。**Windows では、座標指定のクリックとドラッグは実際のポインタをその位置へ移動させます**（下記「実際のカーソルを動かす経路」参照）
- **操作者がオフバンドで有効化するまで無効**です。有効化ファイルはエージェントが読み書きできません（キーストーン方式）

**v0.4.0時点でmacOSとWindowsに対応します**。WindowsではUI Automationによりネイティブアプリを読み取り・操作します。Linux対応はv0.4.0 CHANGELOGでは確認できないため、対応プラットフォームに含めません。

### 実際のカーソルを動かす経路

**macOS では**、物理カーソルを実際に動かす唯一の経路は `click_method: "global"` です。これは**モデルが明示的に指定**する必要があり、`auto` は決してこの経路を選びません。使用ごとに専用の `tool_kind` でSELレコードが記録されます（`computer-use.md` 15-28行、`99e6253`。v0.7.2 では 15-26行）。

**Windows では**、座標指定のクリックとドラッグが実際のポインタをその位置へ移動させます（公式 `features/computer-use/`「On Windows, a coordinate-based click or drag warps the real pointer to that point」）。モジュール仕様は、Windows にはプロセス単位の入力配送がなく（`SendInput` は hwnd も pid も持たない）、操作者のカーソルを動かさずに1つのアプリにマウスイベントを渡す方法がないと説明しています。要素指定の操作は UI Automation のパターン経由でポインタもフォーカスも動かさず、`auto` が選ぶのはこの形だけで、ポインタとキーボードの経路は名前で指定したときだけ使われます（`computer-use.md` 1831行・2103-2118行、`99e6253`。v0.7.2 では 1819行・2087-2096行）。

> **記述の修正**: 本サイトは以前、OSを区別せずに「座標クリックと `computer_drag` も物理カーソルには触れない」「実カーソルを動かす唯一の経路は `click_method: "global"`」と記載していました。これは macOS の挙動で、Windows には当てはまりません。公式 `features/computer-use/` は v0.6.0 時点から Windows のポインタ移動を記載しており（v0.7.2 時点の同ページは v0.6.0 と同一）、v0.7 での変更ではありません。

### 2つの補助的な人間向けビュー

- **ライブビュー（PiP）**: モデルが既に読んだスクリーンショットを映すだけ
- **Cursor Motion**: 実際のデスクトップ上に偽のカーソルを描画する化粧的機能のみ（`screencapture` からは意図的に見えない）

## ブラウザ自動化

v0.12.0 から、エージェントは**1つのドライバ**でブラウザを操作します。Browser Harness（MIT）が CDP で Chromium 系ブラウザを駆動し、ゲートウェイがバージョンを固定してデーモンを動かし、ページをチャットの中のライブカードとして流します（`browser.md` 1-8行）。`browser` MCP ツールは名前・ガバナンス確認・URL ゲートを保ち、その背後だけが入れ替わりました。詳細は「[v0.12.0 以降の変更](#v0120-以降の変更)」を参照してください。

- **ツール**: `browser` は `kirocrew-core` の MCP ツールで、v0.12.2 時点では15個の op（v0.14.0 では増えています。上の「[v0.14.0 での変更](#v0140-での変更)」）（`navigate`・`back`・`snapshot`・`click`・`drag`・`hover`・`scroll`・`type`・`press_key`・`select_option`・`wait_for`・`console`・`screenshot`・`tabs`・`reflex`）を持ちます（`browser.md` 917-921行・994-1006行）
- **前段のゲート**: shim が、`capabilities.browse` のガバナンス確認（拒否されると、代わりのブラウザはなく拒否のまま）と、`navigate` の URL ゲート（公開 HTTP(S) と、`dashboard.browser_local_origins` の loopback エントリだけ）を通してから、ゲートウェイの `POST /api/browser/op` へ要求を送ります（`browser.md` 919-926行）

```
agent turn ──MCP browser(op, args)──▶ POST /api/browser/op ──▶ ops ──▶ Harness daemon（IPC）──▶ 実ブラウザ
                                                                        │
                                          ライブカード ◀── ゲートウェイの relay（CDP の接続はここだけが保持）
```

公式 `features/browser/` は、公開ページの本文だけが要る依頼は、ブラウザを使わずに答えられる場合があると説明しています。`web_fetch` への案内が v0.12.2 で成り立つかは、後述のとおり判断できません。

> **v0.11.1 までの記述**: 以前の2経路（デスクトップアプリのネイティブ Chromium ビューと `playwright-cli` のシェル経路）の説明は、「[v0.11.1での変更](#v0111での変更)」の「v0.11.1 までのブラウザ経路」に移しました。v0.12.0 で置き換えられ、移行手順やフラグはありません（`browser.md` 1427-1440行）。

## v0.14.1〜v0.14.3 での変更

v0.14.1〜v0.14.3 の CHANGELOG（3版とも `### Notable fixes` だけで、`Before you upgrade` 節はありません）と、v0.14.3 の `browser.md` で確認できたブラウザの変更です。公式 `features/browser/`（Page updated 2026-11-07）と `features/computer-use/`（2026-08-31）は v0.14.0 の固定時点から変わっていません。Computer Use の記述に変更はありません。

### navigate の応答待ちが10秒になりました（v0.14.3）

`browser` ツールの `navigate` は、ページの応答を5秒ではなく10秒待ちます。数秒遅れて読み込まれるページを、失敗した navigate として報告しなくなりました（CHANGELOG 0.14.3節 13行）。`browser.md` 284行は、`goto` が `NAVIGATE_RESPONSE_TIMEOUT_S`（10 s）だけ待ち、他の helper は Harness の既定の5秒のままと記述しています。

### Windows の Automatic で Edge を試します（v0.14.1）

Windows で **Settings → Browser → Which browser** が **Automatic** のとき、Chrome のポリシーがデバッグを許していても Chrome が接続を拒んだ場合は、Kiro の Chromium の前に Edge を試します。Edge 自身のポリシーがデバッグを禁じていれば Edge を飛ばします（CHANGELOG 0.14.1節 59行）。`browser.md` 424-431行は、拒まれた Chrome の次に Edge を同じ方法で確かめ、Edge が拒んだ・Edge が無い・他のプラットフォームでは Kiro の Chromium（ウィンドウあり）に進むと記述しています。手で `user_chrome` を選んだ場合はフォールバックしません。`browser.md` 377行の表には、Chrome が無く Edge の `RemoteDebuggingAllowed` ポリシーがオフの Windows では Kiro の Chromium、という行があります。「[ブラウザ: 使うブラウザの選択](#ブラウザ-使うブラウザの選択)」の公式の表（「Chrome の無い Windows → Edge」）にはこれらの行がなく、CHANGELOG と仕様書だけが記述しています。

### エディションのサインインの補助（v0.14.1〜v0.14.3）

いずれも、エディションがサインインプロバイダを提供し、**Settings → Browser** でエディションのサインインがオンのときだけの機能です。公開ビルドは **Use `<provider>` sign-in** の行を表示しません（`browser.md` 2089-2091行）。

- **v0.14.3**: バックグラウンドのサインインがサイトを完了できないとき、タブはブロックされたページで止まらず、エディションのセッションを持ってサインインページへ進みます。サインインボタンがサインインホストへフォームを送るサイトも進みます。その前と、ページが 401 を返したときに、エディションの更新された cookie を取り込み直します。同じサイトを開き直すか別のタブで開くと、バックグラウンドのサインインを再び試します（CHANGELOG 0.14.3節 11行）
- **v0.14.2**: ページが自分でサインインのリンクを組み立てる場合や別のホストへリダイレクトする場合も、Kiro の Chromium がサインインしてページを開き直せます。バックグラウンドのサインインが失敗すると Kiro の Chromium が自分のセッションで試し、どちらも失敗するとタブがサイト名とすべきことを示します（CHANGELOG 0.14.2節 25行）
- **v0.14.1**: Kiro の Chromium が、コンソールのリダイレクトに従って承認済みの別の HTTPS サイトへ進めます。ブロックされたサインインの要求がページの一部の読み込みを妨げうることをエージェントに警告することもあります（CHANGELOG 0.14.1節 59行）
- **v0.14.3 の仕様書の記述**: サインインのガードは「assist であってブロックではない」とされ、サインインを理由に拒否される要求はありません（`browser.md` 572-577行）。ガードは要求を `BlockedByClient` で失敗させず、ページを置き換えません（同 613-614行）。v0.14.1 の CHANGELOG の「ブロックされたサインインの要求」の警告は、v0.14.1 時点の記述です

### 受け入れ済みの残余リスクの追加（v0.14.3 の仕様書）

`browser.md` の脅威の表に、次の受け入れ済みの残余リスクが記述されています。いずれも CHANGELOG・Release 本文（v0.14.1〜v0.14.3）に説明が無く、仕様書にだけある項目です。

- **ローカルアドレスへのリダイレクト**: 公開ページが loopback・private・link-local へリダイレクトした場合、着地は従来どおり `redirect_refused` で拒否されますが、どの中継点も送信前には判定しないため、その要求は拒否の時点で既に送られています。仕様書は、0.13 で動くサイトを途中のリダイレクトで拒否しないために request-stage のナビゲーションガードを外したと書いています（`browser.md` 2276行）。「[ブラウザ: ローカルアドレスと Preview タブ](#ブラウザ-ローカルアドレスと-preview-タブ)」の「2回の判定」（着地の拒否）は v0.14.3 でも成り立ちます
- **ページがエージェントのブラウザのサインイン先を選べる**: エージェントのブラウザはサインインホストに届き、エディションのサインインのセッションを持つため、エージェントが開いたページはそのセッションを使えます。1つのオリジンへのサインインはドメインのリストで絞られません。書き込む cookie はオリジンの host-only で、cookie の値と着地の URL は監査ログに書かれません（`browser.md` 2273行）

> ⚠ **出典間で記述が食い違っています。本サイトは裁定しません。**（`browser.credentials.domains` の範囲）
> - **公式 `features/browser/` 101行**（Page updated 2026-11-07）: 「lowercase domains the sign-in may be used for」。「[ブラウザ: 設定キー](#ブラウザ-設定キー)」の表の記述はこれに従っています
> - **`browser.md` 465-466行・637-638行**（v0.14.3）: 2つのドメインリストが範囲を決めるのは一括の cookie（サインインホスト自身のものを含む）だけで、1つのオリジンへのサインインはそれで絞られない
>
> 公式の「sign-in」が一括の cookie だけを指すのかは、公式ページに書かれていません。

### 小さな修正（1つの箇条にまとめます）

- **Settings → Browser** は、プロバイダがサイトを開くたびにサインインさせる場合に、サインインの選択肢の下に「0 cookies applied」を出しません（CHANGELOG 0.14.2節 25行、`browser.md` 2094-2097行）。送信中にブラウザが切断されてもタブが再接続でき、切断がクラッシュログに残りません。Windows では、ドライバーがタイムアウトしたときにブラウザの録画と、録画が起動したプロセスがすべて止まります（CHANGELOG 0.14.2節 27行）。Claude Code のチャットでも、エージェントがブラウザを使い **Show the live view in chat** がオンならライブビューのカードが出ます（CHANGELOG 0.14.1節 61行）
- 仕様書にだけある項目（CHANGELOG・Release 本文に説明なし）: Replay の古いターンを消すとき、他のプログラムが開いているファイル（Windows）を待たずにそのターンを飛ばし、ファイルが閉じられた後で消します。チャットの削除は保持しているプロセスを約3秒待ち、残りはインデックスに残します（`browser.md` 1549-1554行）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

## v0.14.0 での変更

CHANGELOG.md v0.14.0節 80-84行（「The agent's browser and desktop」）と、v0.14.0 の仕様書・公式ページで確認できた変更です。

### Computer Use: cua-driver と Linux の記述（出典間で食い違い）

CHANGELOG 0.14.0節 84行は、**Settings → Computer Use** の **Set up Computer Use** ダイアログがオープンソースの cua-driver をチェック済みのリリースとしてダウンロードできると記述します。これは Linux X11 の既定で、Windows ではオーナーがアップストリームのドライバーを選んだときだけ動き、macOS は組み込みドライバーのままです。`computer-use.md` 2055-2063行は、keystone の `driver` キー（`auto`・`native`・`upstream`）を記述します。Linux の `auto` は upstream、Windows の `auto`・`native` は native、Windows で upstream を選べるのはオーナーだけが書ける `computer_use.json` です。macOS の `upstream` は拒否されます。v0.13.0 のタグの `computer-use.md` に `cua-driver` の語はなく、v0.14.0 の変更です。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（Linux の Computer Use）
> - **公式 `features/computer-use/`**（7・11・26行。Page updated 2026-08-31）: 既定オフ。macOS と Windows。Linux はサポートしない
> - **CHANGELOG 0.14.0節 84行・`computer-use.md` 1970-1976行の「Platform support」表**: Linux は X11（または Wayland デスクトップ上の XWayland のアプリ）で upstream driver。要素の操作は AT-SPI、背景キーと座標ジェスチャーは書き込み可能な `/dev/uinput` が必要。X サーバのない Wayland セッションは拒否
> - **`computer-use.md` 8-10行**: 「Linux reports a typed refusal」（同じファイルの冒頭と表で記述が異なります）

本ページの「v0.4.0時点でmacOSとWindowsに対応します」の記述は v0.4.0 時点のものです。`computer_use.json` は read-only のサンドボックス leaf です（`computer-use.md` 117行）。

### Computer Use: 「enterprise ビルド」から「LTS ビルド」へ

v0.12.2 の `computer-use.md` は enterprise ビルドと書いていました。v0.14.0 の 538-548行は「An LTS build is off until a policy turns the key on」と書き、`locked_by_edition: true`（ポリシーのどの項目でもキーをオンにできない場合）を加えています。`harness-parity.md` 81・83行も LTS の語です。公式 `lts/`（5-24行。Page updated 2026-11-21）が LTS エディションを説明しており、LTS エディションが公開されているかは公式ページで確認できます。公式 `lts/` に Computer Use の記述はなく（`computer` の語は0件）、LTS ビルドで Computer Use がオフという記述は仕様書にだけあります。v0.12.2 の「enterprise ビルド」と v0.14.0 の「LTS ビルド」が同じものを指すかは、一次情報に記述がなく、未確認です。

### ブラウザ

- **Browser isolation**（**Settings → Browser**）: **Isolated browser per chat**（`browser.isolation: per_session`・既定 `shared`。`browser.md` 739-741行・1962-1964行）が、チャットごとに cookie とサインインを分けます。同じサイトの別アカウントに、別々のチャットでサインインできます
- **実行上限**: `browser.run.max_ops`・`browser.run.max_repeats`・`browser.run.max_minutes`（いずれも既定 `0`＝制限なし。`browser.md` 2036-2040行）。上限を超えると、チャットの次の op が `run_budget` で拒否され、別の方法を試すか、どこまで進んだかを伝えるよう促されます
- **op の増加**: v0.14.0 の `browser.md` 1465-1467行は op の件数を書いていません（「fifteen」の語は v0.14.0 にありません）。op の表（1576-1599行）には、v0.12.2 の15個に加えて `read`・`paste`・`fill`・`dispatch_key`・`wait_for_element`・`wait_for_network_idle`・`upload`・`dialog`・`ask`・`js`・`cdp`・`http_get`・`iframe_target`・`set_appearance`・`resize` が載っています。件数は確認していません（未確認）
- **承認カードの Trust**: 承認カードの Trust メニューが、1つのサイトでセッションの間、読み取り、または読み取り・クリック・入力・アップロードを信頼できるようになりました（CHANGELOG 0.14.0節 83行）
- **App のブラウザアクセス（Preview）**: 承認した App が、そのチャットのブラウザを表示・読み取り・操作します（CHANGELOG 0.14.0節 163行）。詳細は [10_apps.md](10_apps.md) を参照してください
- **設定キーの範囲**: 本ページのブラウザ設定表は公式 `features/browser/` の「Configuration keys」表と一致します。仕様書 `browser.md` 2036-2040行は、表にない `isolation`・`report_changes`・`run.*` も config セクション `browser` のキーとして挙げています

## v0.12.0 以降の変更

CHANGELOG.md の v0.12.0 節（「A browser you can watch and take over」。208-211行）が、ブラウザの経路の置き換えを告知しています。以下の仕様の細部は、`browser.md`・公式 `features/browser/`（Page updated 2026-11-07）で確認したものです。v0.12.2 の版節に、Computer Use とブラウザを扱う項目は見つかりません。v0.12.1 節（`CHANGELOG.md` 134-136行）に、ゲートウェイに pip が無いときブラウザ Harness が自前の pip でインストールされるとの項目が1件あります。

### ブラウザ: 1つのドライバへの置き換え（v0.12.0・CHANGELOG に記載あり）

- **ドライバ**: ゲートウェイが `browser-harness==0.1.13` を自分の仮想環境（データホームの `browser-harness/venv`）へハッシュ固定でインストールします。ゲートウェイの起動時に、Harness が無い、または古いときは自動でインストールを始めます（`browser.md` 46-70行・121-135行）。**Settings → Browser → More → Engine** で Install／Redownload できます。システムの Python には触れません（公式 `features/browser/`）
- **削除されたもの**: Playwright CLI のシェル経路、`/browser-view` relay、アドレスバーのランチャー（`POST /api/browser/open`）、ネイティブパネルのコマンドバス（`/api/browser/command`・`/command-drain`・`/command-result`）、`dashboard.use_builtin_browser`・`dashboard.browser_view_port` は「gone」と記述されています。これらのキーが残る `config.json` は読み込めますが、警告を1回出し、次の保存で捨てます（`browser.md` 1343-1351行・1427-1440行）。公式 `features/browser/` も「`playwright-cli` のブラウザツールは 0.12 で無くなった」と書いています
- **`kirocrew doctor`**: 旧ブラウザ CLI のインストール先が残っているときだけ、情報行を1本出します。削除はしません（`browser.md` 1392-1397行）

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。1-8行・46-70行・121-135行・1343-1351行・1392-1397行・1427-1440行）
出典: CHANGELOG.md v0.12.0節 208-211行（`b659923`）。

### ブラウザ: 使うブラウザの選択

公式 `features/browser/` の「Which browser」は、**Automatic** の順序を次のとおり説明しています。

| Crew の動く場所 | エージェントが操作するブラウザ | 初回 |
|---|---|---|
| Chrome のあるデスクトップ | 利用者自身の Chrome（ログイン状態を持つ） | `chrome://inspect/#remote-debugging` で **Allow remote debugging** を1回有効にし、Chrome の確認で **Allow** |
| Chrome の無い Windows | Edge | 同上 |
| サーバー、表示なし、リモートのゲートウェイ | Kiro 自前の Chromium（ヘッドレス） | なし |
| Chrome の remote-debugging ポリシーが無効 | Kiro 自前の Chromium | なし |

- エージェントは自分が開いたタブだけを操作し、利用者が開いているタブには触れません。Kiro の Chromium は専用のプロファイルを持ち、テイクオーバー中のログインは次回も残ります。エージェントはそのプロファイルのファイルを読めません（公式 `features/browser/`）
- Chrome 144 以降は、接続のたびに「Allow remote debugging?」を出します（`browser.md` 287-297行）
- 設定は **Settings → Browser** の **Which browser**（**Automatic**・**Your Chrome**・**Kiro's Chromium**）。キーは `browser.choice`（`auto|user_chrome|kiro_chromium|headless`、既定 `"auto"`）です
- エディションがサインインプロバイダを提供する場合に限り、Kiro の Chromium を組織のサイトへサインイン済みで起動できます（**Use `<provider>` sign-in**・**Sign-in sites**）。利用者自身の Chrome にはこの方法で入力せず、エージェントは cookie の値を見ません（公式 `features/browser/`）

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。240-246行・287-297行）
**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）

### ブラウザ: ライブビュー・テイクオーバー・Replay

- **ライブビュー**: エージェントがブラウザを使うと、ターンの中にページのライブビューが出ます。完了すると、サムネイル・ステップ数・**Replay** を持つ1行の記録に畳まれます
- **テイクオーバー**: ライブビューを押すと利用者が操作を引き継ぎます（**You are in control**。エージェントは待ちます）。Esc または **Hand back to Kiro Crew** で返します。返すときに、エージェントが用意した答え（「I signed in」など）か **Done**・**Didn't work**・**Wrong site**・**Stop** から選び、1行を足せます。このバーに入力した内容はページへ送られません
- **Expand**: ライブカードのメニューから、サイドパネルの **Preview** タブへ大きく表示します（**Full screen** ボタンあり）。スマートフォンでは全画面です。チャット側のカードは **Bring back to chat** で戻ります
- **Replay**: 各ブラウジングのターンを録画します。終わったカードの **Replay** で、クリック・入力・スクロール・タブ操作のタイムラインを開き、ステップ移動と 1x・2x・4x の再生ができます。ターンの実行中は **Live** へ戻れます
- **録画の保存**: データホームの `browser-recordings/` にこのマシンだけで保存し、自分のダッシュボードからだけ読めます。パスワード欄は全フレームで塗りつぶし、パスワード欄の位置を特定できなかったフレームは保存しません。テイクオーバー中の入力は文字数だけを記録します。チャットを削除すると録画も削除されます（公式 `features/browser/`、`browser.md` 872-884行）
- **表示の設定**: **Show the live view in chat** をオフにするとカードを隠します（エージェントはブラウズを続けます）。**Quality**（**Auto (by link speed)**・High・Medium・Low）と **Max frame rate**（15・30・60 fps）は **More** にあります

**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）
**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。715-733行・872-884行）

### ブラウザ: 秘密情報の扱い

- **サインイン用のシート**: ページが利用者だけが持つ情報を要求すると、エージェントはスクリーンショットを撮らず、チャット内のシートで尋ねます。種類は **Sign in to `<host>`**・**Enter your `<name, email, phone...>`**・**Enter your N-digit code**・**Confirm you're human**・**Approve this step** です。シートは、ページの文面が主張するアドレスではなく、ブラウザが実際にいるアドレスを示します。送信前にページが別のアドレスへ移ると、何も入力されません。パスキーの確認や対話式のパズルは、**Take over the page** によるテイクオーバーで扱います
- **エージェントはパスワードを入力しません**: `type` と printable な `press_key` はパスワード欄を拒否し、ライブビューはパスワード欄を隠します（`browser.live.mask_passwords`、既定 `true`。Settings に操作はなく CLI のみ）
- **経路の限定**: 秘密がページに届く経路はサインイン用のシートとテイクオーバーだけで、どちらもエージェント・ツールの結果・ログ・監査記録を通りません
- **ページ内容の扱い**: ページの内容は信頼しないデータとして扱い、ページ内の指示は利用者の依頼や Crew の安全ポリシーを上書きできません
- **`screenshot` の拒否**: 他サイトからのフレーム（動画・地図・広告・サインインウィジェットなど）を含む、読み取れないフレームがあるページでは、`screenshot` は `unreadable_frame_on_page` で拒否されます。`browser.md` は、すべてのフレームを検査できるようになるまでの制限と記述しています（`snapshot` は使えます）

**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）
**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。936-985行・1405-1425行）

### ブラウザ: ローカルアドレスと Preview タブ

- **ローカルアドレス**: `navigate` が開けるのは公開 HTTP(S) と、`dashboard.browser_local_origins` に載せた loopback の `host:port`（`localhost`・`127.0.0.1`・`[::1]`。既定 `[]`、最大 32 件）です。**Settings → Browser → More → Local addresses the Preview tab can open** で編集できます。ゲートウェイ自身のポートは載せても拒否されます。公式 `features/browser/` もこの項目を記述しています（v0.11.1 では公式ページに記述がありませんでした）
- **2回の判定**: 同じ述語を、shim（要求された URL）とゲートウェイ（遷移が確定した URL）で適用します。公開ページが loopback・private・link-local へリダイレクトすると `redirect_refused` で拒否し、タブを `about:blank` に移します。`back` の着地先も確認します（`browser.md` 1221-1232行・1421行。v0.11.1 の本ページが「`click`／`back` は残余リスク」と書いていた点は、v0.12.2 では上記のとおり検査されると記述されています）
- **受け入れ済みの残余リスク**: DNS 名は解決しないため、公開名から private アドレスへの rebinding はどちらの判定でも見えません（`browser.md` 1421行）
- **Preview タブ**: サイドパネルの Browser タブは **Preview** タブで、利用者自身のローカル開発サーバー用です。`dashboard.browser_local_origins` のオリジンだけを開き、エージェントは操作しません。パッケージ版デスクトップアプリでは **Annotate** で要素を選んでメモを付け、**Add to chat** でコンポーザに入れます（送信は利用者が行います。`browser.md` 1353-1366行）。v0.7.0 で記述したアドレスバーのランチャーは v0.12.0 で削除されました

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。1221-1232行・1290行・1353-1366行・1421行）
**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）

### ブラウザ: Fast mode（Preview）

**Settings → Developer → Feature Previews** の Decisions カードにある **Browser steps: pick and check** をオンにすると、エージェントが多数の小さな操作を素早く連続して実行できます（`reflex` op。`browser.md` 719-723行・1093行）。ライブビューに「Fast mode: N moves」と予算のバーが出て、止まったときは理由が表示されます。利用者がテイクオーバーすると、次の操作で止まります。

**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-11-07）

### ブラウザ: 設定キー

次のキーはすべて再起動なしで反映されます（公式 `features/browser/`「Configuration keys」）。

| キー | 既定値 | 内容 |
|---|---|---|
| `browser.choice` | `"auto"` | `auto`・`user_chrome`・`kiro_chromium`・`headless`。他の値は警告1回で `auto` に戻る |
| `browser.live.enabled` | `true` | チャットのライブカード |
| `browser.live.quality` | `"auto"` | `auto`・`high`・`medium`・`low` |
| `browser.live.max_fps` | `60` | `15`・`30`・`60` |
| `browser.live.mask_passwords` | `true` | ライブ画像のパスワード欄を隠す（Settings に操作なし、CLI のみ） |
| `browser.recording.enabled` | `true` | ブラウジングのターンごとの Replay を保存 |
| `browser.recording.max_session_mb` | `200` | チャット単位の Replay の容量（1〜100000。古いターンから消える） |
| `browser.recording.max_total_mb` | `1024` | 全チャット合計の Replay の容量 |
| `browser.credentials.enabled` | 未設定 | Kiro の Chromium へのエディションのサインイン。未設定ならエディションの既定に従い、プロバイダが無ければ何もしない |
| `browser.credentials.domains` | `[]` | サインインを使えるドメイン（小文字。最大 64 件） |
| `dashboard.browser_local_origins` | `[]` | Preview タブとエージェントの loopback の許可リスト（最大 32 件） |

初回の導線（インストール・接続・試用）では **Skip** を選ぶと Kiro の Chromium を使います。利用データとクラウドブラウザはオフで、アップロードしません（公式 `features/browser/`）。

### ブラウザ: Windows の受け入れ済みの残余リスク（仕様書にだけ記述がある）

`browser.md` 1410行は、Windows の Kiro の Chromium が `--remote-debugging-port=0` を使うため、ローカルの任意のプロセスが操作できると記述しています（macOS・Linux はパイプ接続で該当しません）。利用者自身の Chrome／Edge のデバッグポートは利用者のもので、Chrome 144 以降は接続のたびに確認シートを出します。公式 `features/browser/` にはこの記述がありません。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。1410行）

### Computer Use: ガバナンスキーによる固定

`computer-use.md` 504-511行は、オプトインが唯一のオン／オフのガバナンスキー `capabilities.computer_use` と AND で結ばれると記述しています（`enable_state.locked_by_policy`。policy 層のみ・fail-closed）。ポリシーがキーをオフにしているとき、`is_enabled()` は `False` を返し、`GET /api/computer-use/config` は `locked_by_policy: true` を返し、`enabled: true` の PUT は 409 `locked_by_policy` で拒否されます。enterprise ビルドは、ポリシーがキーをオンにするまでオフです。ポリシーがこのキーに触れない `oss` ビルドは変わりません。アプリ・操作・承認といった細かい粒度は管理されません。`config.md` 3734行は、`capabilities.computer_use_pointer` や `computer_use.*` のガバナンススコープが存在しないと記述しています。

v0.11.1 の本ページは、この固定を「ガバナンスのスコープではなくエディションによる固定」と書いていました。v0.12.2 の `computer-use.md` は、固定の仕組みをガバナンスキー `capabilities.computer_use` と記述しています。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。`computer-use.md` 504-511行、`config.md` 3734行）

### Computer Use: エージェントのプロンプト

`computer_*` ツールの使い方は、MCP サーバー `kirocrew-computer` 自身の `instructions`（`kiro_crew.mcp_instructions.COMPUTER`）になり、サーバーがマウントされるセッションのハーネスのシステムプロンプトに入ります。デフォルトのエージェントのプロンプトの `{{COMPUTER_USE_BLOCK}}` は、ゲートが閉じているときの Settings → Computer Use への短い案内だけを埋めます（`computer-use.md` 120-137行）。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）

## v0.11.1での変更

CHANGELOG.md の v0.11.1 節（5-54行）に、Computer Use とブラウザ自動化を扱う項目はありません。v0.10.0 節にもありません。v0.11.0 節に1件（Browser セクションの省略）があります。

### v0.11.1 までのブラウザ経路（v0.12.0 で置き換え）

> **v0.12.0 で置き換えられました。** 本項と、以下のブラウザに関する節（`dashboard.browser_local_origins`・利用者自身の Chrome へのアタッチ・Playwright CLI のインストールと診断・v0.9.0 の再確認）は、v0.11.1 までの記述です。現行の説明は「[ブラウザ自動化](#ブラウザ自動化)」と「[v0.12.0 以降の変更](#v0120-以降の変更)」を参照してください。

v0.9.0 の `modules/browser.md` 3-7行（`99e6253`）は、ブラウザ自動化に**2つの経路**があると記述していました。

1. **デスクトップアプリ**: **`browser` MCP ツール**が、Browser パネルのネイティブな組み込み Chromium ビューを操作します。単一のツールで、Playwright のツール名前空間ではありません。`op` 列挙で `navigate`・`snapshot`・`click`・`type`・`press_key`・`hover`・`select_option`・`screenshot`・`wait_for`・`back`・`console` を指定します。MCP の shim がゲートウェイのコマンドバスに1つの制限付きコマンドを投げ、Electron が自分のパネルで操作を実行して結果を返します。Node.js や Playwright の別途インストールは不要です（公式 `features/browser/` ページ）
2. **`playwright-cli` のシェル経路**（フォールバック）: ネイティブのパネルがセッションにないとき、または `dashboard.use_builtin_browser`（既定 `true`）が off のときは、ツールが `playwright-cli`（Playwright のエージェント用 CLI）のシェル経路へ誘導します。リモートや普通のブラウザでのダッシュボードセッション、ローカルの開発プレビュー、高度なブラウザ操作でも、この経路を使います（公式 `features/browser/` ページ）

```
agent turn ──MCP browser(op, args)──▶ gateway command bus ──▶ Electron native view
     │                                      │
     │                                      └─ no panel / built-in disabled
     └─shell fallback──▶ playwright-cli <verb> …
                              │
                              ├─▶ stdout: ページURL, ページタイトル, スナップショットYAMLへのパス
                              └─▶ disk:   .../page-<timestamp>.yml （アクセシビリティツリー）
```

エージェントはタスクごとに、ブラウザが必要か `web_fetch` で足りるかを判断します。`browser` ツールが core MCP のブラウジングの入口であることは `architecture/mcp.md` 1694行・1803-1809行（`99e6253`）も記述しています。

**`playwright-cli` 経路の stdout の1行が契約です**: すべてのコマンドが結果のページURL・ページタイトル・スナップショットYAMLへのファイルシステムパスを出力します。約250文字のstdoutで1つの完全な操作結果を伝え、アクセシビリティツリーはエージェントが必要とするまでディスクに留まります。

> **版差の注記**: AWS Japan社員のZenn記事（0.1.2時点）はブラウザ自動化を「Playwright MCP」と記述しています。v0.2.0 から v0.7.2 の `modules/browser.md` は「ブラウザはシェル機能であり、ツールの名前空間ではない」と記述していました。v0.8.0 と v0.9.0 の同ファイル（いずれも冒頭 3-7行）は上記の2経路の記述になっています。変更は v0.7.2 と v0.8.0 の間に入っており、v0.8.0・v0.9.0 の CHANGELOG の版節に、この記述の変更を告知する項目は見つかりません。

> **解消済み（以前の食い違い）**: 以前は、公式 `features/browser/` ページ（デスクトップアプリでは埋め込み Browser ビューを直接操作し、ネイティブの Browser ツールは Node.js や Playwright の別途インストールが不要）と、`modules/browser.md`（ブラウザはシェル機能）が食い違っていました。v0.9.0 の `browser.md` 3-7行は公式ページと同じ内容で、デスクトップアプリでは `browser` ツールがネイティブ Browser ビューを操作し、`playwright-cli` がフォールバックだと記述しています。なお `architecture/mcp.md` は、v0.7.2 では 1391行で「Browsing is deliberately not an MCP server」と記述していました（`c67c506`）。v0.8.0 の 1508行・1581-1587行（`4d205da`）から、`browser` ツールを core MCP の入口として記述しています。

### ブラウザ: プロンプトの Browser セクションの省略（v0.11.0・CHANGELOG に記載あり）

> v0.12.2 の `browser.md` 1023-1026行は、`{{BROWSER_BEGIN}}..{{BROWSER_END}}` の節が `browser` ツールだけについて書かれているとだけ記述し、`web_fetch`・Settings → Browser への案内への置き換えの記述は見つかりません。以下の説明が v0.12.2 でも成り立つかは判断できません（v0.11.1 の記述として残します）。

v0.11.0 の CHANGELOG は、ブラウズが設定されていないとき、プロンプトから Browser セクションを省くと記載しています（「Quicker starts」の項目）。仕様書 `browser.md` は、エージェントのプロンプトの `## Browser` セクションが `{{BROWSER_BEGIN}}`・`{{BROWSER_END}}` で囲まれており、検証済みのランチャーが解決しない状態でセッションが始まる（`browser` ツールが全操作を拒否する）と、このセクションの代わりに短い案内（`web_fetch`・Settings → Browser）が入ると記述しています。ランチャーが解決する場合、または状態を読めない場合は、元のセクションが残ります。

出典: CHANGELOG.md v0.11.0節 190-193行（`fe6f5be`）。
**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1。96-101行）

### ブラウザ: `dashboard.browser_local_origins`（仕様書にだけ記述がある例外）

> v0.12.2 の記述は「[ブラウザ: ローカルアドレスと Preview タブ](#ブラウザ-ローカルアドレスと-preview-タブ)」を参照してください。以下は v0.11.1 の記述です。

v0.9.0 の `browser.md` は、`navigate` が自動で操作するのを公開 HTTP(S) の宛先だけと記述していました（上の「[v0.9.0での変更](#v090での変更)」）。v0.11.1 の `browser.md` は、運用者が書く設定 `dashboard.browser_local_origins` を例外として記述しています。

- **形式**: loopback のオリジンの一覧です。`localhost`・`127.0.0.1`・`[::1]` のいずれかに、必須のポート番号を付けます（`localhost:<ポート>` の形。仕様書が具体例を載せています）。設定の読み込みはそれ以外の形をすべて捨てるため、ホスト名だけの指定・private や LAN のアドレス・別表記のアドレスは一覧に入れられません
- **動作**: `navigate` の `host:port`（ポートの省略時はスキームの既定ポートで補う）が一覧のエントリとバイト単位で一致すると、ツールがその宛先へ移動します。userinfo を含む宛先は常に拒否します。ゲートウェイ自身の API ポートは一覧に載せていても拒否します。一覧は呼び出しのたびに読み、読めなければ空として扱います
- **設定できる人**: エージェントは一覧を変更できません。`PUT /api/dashboard/config` はこのキーを受け付けず、運用者が自分の端末で `kirocrew config set` を実行するか、設定ファイルを直接編集します。`config.json` はサンドボックス内で読み取り専用です。`sandbox: off` のときはこの防壁がなくなると仕様書は記載しており、これは他の設定すべてと同じです
- **受け入れ済みの残余リスク**: 一覧のページを開いたあとの `click`／`back` は、そのページのリンク先に従います（`navigate` だけが URL で制限されるため。公開ページにも同じ残余リスクがあると仕様書は記述しています）
- 同じ仕様書のツール表（1079行）も、`browser` ツールが公開 HTTP(S) の宛先に加えて運用者が列挙した `dashboard.browser_local_origins` を対象にすると記載しています

> 本内容は、v0.10.0 のタグの仕様書から出現し、v0.9.0 の `browser.md` にはありません。CHANGELOG（v0.10.0・v0.11.0・v0.11.1）・Release 本文は説明していません。公式 `features/browser/` ページには、v0.11.1 の時点では記述がありませんでした（v0.12.2 時点の公式ページは記述しています）。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1。122-145行・1079行）

### ブラウザ: 利用者自身の Chrome へのアタッチ（仕様書にだけ記述がある）

> v0.12.0 で `playwright-cli attach` の手順は無くなりました。現行の選択方法は「[ブラウザ: 使うブラウザの選択](#ブラウザ-使うブラウザの選択)」を参照してください。以下は v0.11.1 の記述です。

仕様書 `browser.md` は、エージェントが操作するブラウザの優先順位を「利用者の Chrome が先、ヘッドレスが最後」と記述しています。Browser パネルも `open` も利用者の Chrome ではなく、どちらも利用者のログイン状態を持ちません（`open` はヘッドレスです）。ログインが必要な作業と「自分の Chrome」を求める依頼では、アタッチ（`attach --extension`）を使います。`browser` ツールは、ホストの状態に応じた指示を2つの `playwright-cli` フォールバック文に付け足します。

| ホストの状態 | 指示 |
|---|---|
| Google Chrome がインストールされていない | ヘッドレスの `open`（利用者のログインは持たない） |
| Chrome はあるが、どのプロファイルにも拡張がない | 拡張を追加するよう利用者に頼んでからアタッチ。それまではヘッドレス |
| 拡張はあるが、環境にトークンがない | アタッチする。利用者が Chrome で承認するか、Settings → Browser にトークンを貼る |
| 拡張もトークンもある | アタッチする |

- 利用者がヘッドレスを求めた場合と、別のマシンから到達したゲートウェイの場合は、この表より優先されます
- エージェント向けのアタッチのコマンドは、すべて `PLAYWRIGHT_MCP_ISOLATED=false playwright-cli attach --extension=chrome` の形です。Windows のホストでは PowerShell の形（変数をアタッチの間だけ設定し、あとで消す）で指示されます。運用者の設定ファイル（`PLAYWRIGHT_MCP_CONFIG`）が `browser.isolated: true` を指定していると、アタッチが成功と表示されても使い捨てのブラウザが `about:blank` で起動することがあるため、この変数で実際のアタッチに戻します
- アタッチのあとは `tab-list` を確認します。`about:blank` が1つだけなら利用者の Chrome に届いていないため、その旨を伝えます
- 公式 `features/browser/` ページが、利用者が明示的に選んだときだけ利用者自身の Chrome に接続できると説明している点（上の「v0.7.0での変更」）と整合します

> 本内容は、v0.10.0 のタグの仕様書から出現し、v0.9.0 の `browser.md` にはありません。CHANGELOG・Release 本文は説明していません。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1。503-545行）

### ブラウザ: Playwright CLI のインストールと診断（仕様書にだけ記述がある）

> v0.12.0 で Playwright CLI の経路ごと削除されました（v0.12.2 の `kirocrew doctor` は旧 CLI の残りを名指しするだけで、削除しません）。以下は v0.11.1 の記述です。

- `kirocrew doctor` は、インストール先の書き込み可否を `browser npm:`・`browser node:` の行で表示します（`browser.md` 180-186行）。この行は v0.10.0 のタグの仕様書から出現します
- `playwright-cli` の起動元の検証は `browser_cli/install_launcher.py` が担います（`browser.md` 235行）。この記述は v0.11.0 のタグの仕様書から出現します
- Linux で必要なライブラリの案内はディストリビューションで異なります。rpm 系の Chromium は、ホストにある `dnf`・`yum`・`microdnf` のいずれかの install 行を案内します。rpm 系の Firefox／WebKit は、エンジン名と Playwright が出力したライブラリを指す行だけを案内し、パッケージ一覧は出しません。Amazon Linux（`ID=amzn`）では WebKit をサポート対象外とし、Chromium がサポート対象のエンジンだと案内します（`browser.md` 1116-1120行）

> 本項目は CHANGELOG・Release 本文が説明していません。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

### Computer Use: エディション固定（仕様書にだけ記述がある）

> v0.12.2 の `computer-use.md` は、固定をガバナンスキー `capabilities.computer_use` による固定と記述しています（「[Computer Use: ガバナンスキーによる固定](#computer-use-ガバナンスキーによる固定)」）。以下は v0.11.1 の記述です。

v0.11.1 の `computer-use.md` は、enterprise ビルドではオプトインが無視されると記述していました。`is_enabled()` は `False` を返し、`GET /api/computer-use/config` は `locked_by_policy: true` を返し、`enabled: true` を送る PUT は 409 `locked_by_policy` で拒否されます。仕様書は、これをガバナンスのスコープではなくエディションによる固定と位置づけ、`oss` ビルドは変わらないと記述しています（501-506行）。この段落は v0.11.0 のタグの仕様書から出現します。

enterprise ビルドは v0.14.0 の仕様書では LTS ビルドの語になっています。LTS エディションは公式 `lts/` が説明しています（上の「[v0.14.0 での変更](#v0140-での変更)」）。CHANGELOG・Release 本文は説明していません。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

### v0.9.0 の記述が v0.11.1 でも成り立つことの再確認

> ブラウザに関する次の項目のうち、2経路・`dashboard.use_builtin_browser`・内部ルート3つとコマンドキュー・インストールジョブ（Playwright CLI のセットアップ）・`NODE_USE_SYSTEM_CA=1`・同一オリジン relay・`dashboard.browser_view_port` は v0.12.0 で削除された経路の記述で、v0.11.1 時点のものです。ガバナンス確認（呼び出しごと、拒否時は代わりの経路なし）は v0.12.2 でも成り立ちます（`browser.md` 919-926行・1422行）。Computer Use の項目は v0.12.2 でも成り立ちます（`computer-use.md` 9行・23行・602行付近）。

- ブラウザの2経路（`browser` MCP ツールと `playwright-cli`）と `dashboard.use_builtin_browser`（既定 `true`）: `browser.md` 3-7行・104-110行。`architecture/mcp.md` 2749行も、ブラウズの入口が `browser` ツール1つだと記述しています
- ガバナンスの確認は呼び出しのたびに行い、拒否時は CLI へフォールバックしない点、サブエージェントが親のネイティブパネルを操作しうる受け入れ済みの残余リスク: `browser.md` 104-110行・1079行
- コマンドキュー（1セッション 32 件）・操作のタイムアウト・パネル liveness・内部ルート3つ: `browser.md` 29-36行
- インストールジョブの 409 `install_already_running`: `browser.md` 256-290行（276行に記述）。`NODE_USE_SYSTEM_CA=1`: 212行
- 同一オリジン relay（`/browser-view/<token>/`）・`dashboard.browser_view_port`: `browser.md` 647-649行・1051-1057行。Browser パネルの2つの transport: 818-832行
- Computer Use: macOS で実カーソルを動かすのは `click_method: "global"` だけ（`computer-use.md` 17行・23行）、Windows の座標クリックとドラッグは実ポインタを動かす（1837行）、`PUT /api/computer-use/config` は owner 専用（528行・580行）、`GET` の応答の `cursor_motion`・`cursor_motion_supported`・`policy_error`（547行・566-567行）、ctypes の障害でゲートウェイが終了しうる既知の制限（157行・2559行）

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

## v0.9.0での変更

> ブラウザに関する本節の記述は v0.9.0 時点のもので、ネイティブ経路・内部ルート・インストールジョブは v0.12.0 で置き換えられました（「[v0.12.0 以降の変更](#v0120-以降の変更)」）。`navigate` のガバナンス確認と公開宛先の制限は v0.12.2 でも成り立ちます。

CHANGELOG.md の v0.9.0節（5-186行）に、Computer Use とブラウザ自動化を扱う項目は見つかりません。本節の内容は v0.9.0 タグの仕様書で確認したもので、CHANGELOG/Release 本文は説明していません。

### ブラウザ: ネイティブ `browser` ツールの制約

- **ガバナンスの確認**: `browser` ツールは常に提示されますが、呼び出しのたびに `capabilities.browse` のガバナンスと CLI の利用可否を確認します。ガバナンスが拒否した場合は CLI へフォールバックしません。`dashboard.use_builtin_browser`（既定 `true`）を off にしても、ガバナンスの拒否は上書きされません（`browser.md` 97-100行・957行、`99e6253`）
- **`navigate` の対象**（v0.9.0 時点の記述。v0.10.0 の仕様書以降は、運用者が列挙した loopback オリジンの例外が加わっています。「[v0.11.1での変更](#v0111での変更)」参照）: 自動で操作するのは**公開 HTTP(S) の宛先だけ**でした。loopback・private・link-local・予約済みのアドレス、数値表記の別形式やパーセントエンコードされた形式、非 ASCII のホスト名、パーサ間で解釈が分かれる形式、HTTP(S) 以外の形式は拒否され、承認ゲート付きの CLI 経路へ誘導されます。DNS 名は解決しないため、公開名から private アドレスへの rebinding は、仕様書が「accepted residual（受け入れ済みの残余リスク）」と記載しています（`browser.md` 115-123行）
- **結果の扱い**: 引数はスカラーまたはスカラーのリストに限られ、結果のテキストは認証情報と持ち出し用 URL を redact したうえで長さが制限されます。スクリーンショットのデータはモデルへの応答にインラインで入りません（`browser.md` 957行）
- **サブエージェントからの操作**: 仕様書は、サブエージェントのプロセスが親のスロットに解決されうるため、サブエージェントのツール呼び出しが親のネイティブパネルを操作することがあると記載しています（同一ユーザー・同一マシン内で、公開宛先への移動に限られる、受け入れ済みの残余リスクとして）
- **内部ルートと上限**: ネイティブ経路は `/api/browser/command`・`/api/browser/command-drain`・`/api/browser/command-result` を使い、3つとも internal-secret 認証でダッシュボードの cookie の呼び出しは受け付けません。コマンドキューは**1セッションあたり 32 件**、操作のタイムアウトは **15 秒**（`navigate` と `wait_for` は **60 秒**）、パネルの liveness は drain も結果もないまま **30 秒**で失効します（`browser.md` 29-36行）

出典（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/mcp.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。`browser.md` 29-36行はキュー・タイムアウトの上限、97-123行・957行はガバナンスと `navigate` の対象）

> 内部ルート・キュー・タイムアウトの記述（`browser.md` 29-36行）は v0.8.0 のタグにも同じ内容があります。`navigate` の公開宛先限定の記述は、v0.8.0 の `browser.md` 849行（Native `browser` MCP tool の行）にも同じ趣旨があります。v0.9.0 時点の「公開 HTTP(S) の宛先だけ」という記述は、v0.11.1 では例外つきの記述に変わっています（v0.10.0 の仕様書で加わりました）。

### ブラウザ: インストールジョブと証明書

- **インストールジョブ**: ブラウザ関連のインストールは、ゲートウェイが持つ1つのスロットでジョブとして動きます。種類は `cli_setup`（CLI のセットアップ）と `engine_download`（ブラウザエンジンのダウンロード）、状態は `running`・`succeeded`・`failed`・`interrupted` です。別のジョブの実行中に別のインストールを要求すると HTTP 409（`install_already_running`）が返ります（`POST /api/browser/install` は実行中の `cli_setup` ジョブには合流します）。ジョブの状態はメモリ上にあり、ゲートウェイを再起動すると `install_job: null` を報告します。ジョブはシャットダウン時にプロセスツリーごと停止され `interrupted` になります（`browser.md` 178-215行）
- **OS の証明書ストア**: インストール手順が起動する Node の子プロセス（npm・CLI・CLI が起動するブラウザのダウンロード）には、利用者が `NODE_USE_SYSTEM_CA` を設定していない限り `NODE_USE_SYSTEM_CA=1` が渡され、Node が同梱のルート証明書に加えて OS の証明書ストアを信頼します。TLS を中継する企業のプロキシの CA を OS が信頼していれば、PEM のエクスポートなしで動作します。仕様書は、シェルのプロファイルを持たない GUI 起動のゲートウェイで特に重要だと説明しています（`browser.md` 165-172行）

> 本節の内容は v0.9.0 の `browser.md` に記載があり、v0.7.2 と v0.8.0 の同ファイルには「Install jobs」節と `NODE_USE_SYSTEM_CA` の記述が見つかりません。CHANGELOG/Release 本文は説明していません。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

### Computer Use: owner 専用の設定 API と既知の制限

- **`PUT /api/computer-use/config` は owner 専用です**: ダッシュボードのブラウザ（cookie）からの呼び出しに限られ、owner 以外のダッシュボードユーザーは 403 `owner_only` で拒否されます。App-Kit のトークンでは呼べません（`request["app"]` が空でなければ本文を読む前に 403）。仕様書は、この拒否が設定の書き込みの境界であり、Computer Use が操作者のオフバンドの有効化まで無効である設計（キーストーン）の前提になっていると記述しています（`computer-use.md` 522行・580-586行）
- **設定の応答**: `GET /api/computer-use/config` の応答には `cursor_motion`（既定 off）・`cursor_motion_supported`・`policy_error` が含まれます。権限状態のプローブは macOS と Windows の両方で動き、プローブがないプラットフォームでは `unsupported` を報告します（`computer-use.md` 558-570行。`cursor_motion_supported` は v0.8.0 の同ファイル538行にもあり、v0.7.2 にはありません）
- **既知の制限**: ネイティブ処理はゲートウェイに集約されます。ドライバーの例外は `_guarded` で変換され、`subprocess_executor` のスレッドプールがアプリのハングをイベントループから隔離しますが、ネイティブプロセスのクラッシュは防げず、ctypes の障害がゲートウェイを終了させることがあります（`computer-use.md` 156-160行・2551行以降）
- **エージェントのプロンプト**（v0.9.0 時点の記述。v0.12.2 では `computer_*` の使い方がサーバーの `instructions` として届き、プロンプトのスロットは閉じているときの案内だけを埋めます。「[Computer Use: エージェントのプロンプト](#computer-use-エージェントのプロンプト)」参照）: デフォルトのエージェントのプロンプトの Computer Use の節は、ゲートが開いているセッションにだけ全文が入り、閉じているときは Settings → Computer Use への短い案内になりました（`computer-use.md` 120-137行）

> 本節の内容は v0.9.0 タグの仕様書で確認したもので、CHANGELOG/Release 本文は説明していません。

**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.8.0での変更

> 本節の relay と `dashboard.browser_view_port` は v0.12.0 で削除されました（`browser.md` 1427-1440行）。以下は v0.9.0 時点の記述です。

### ブラウザ: リモート／トンネル経由のダッシュボード

v0.8.0 の CHANGELOG（Notable fixes）は、Browser パネルがダッシュボード自身のアドレスから提供されるため、SSH で到達するリモートのダッシュボードでも、別のポートを転送する必要がないと記載しています。仕様書は、同一オリジンの relay（`/browser-view/<token>/`）を経由する仕組みで、`dashboard.browser_view_port` が意味を持つのは、relay が提供されないときにパネルが使う直接 URL のフォールバックの場合だけだと記述しています（`browser.md` 535-541行・924-940行、`99e6253`）。

出典: CHANGELOG.md v0.8.0節 495-497行（`99e6253`）。
**出典**（仕様書）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.7.0での変更

### Browser パネルの追加機能

- **Annotate モード**（v0.12.2 でもサイドパネルの **Preview** タブに残っています）: パッケージ版デスクトップアプリの組み込み Browser パネルで、アプリ自身の埋め込みブラウザビューに開いたページの要素を選んでメモを付けると、番号付きの一覧とスクリーンショットをチャットのコンポーザに送り、エージェントに作業させられます（CHANGELOG 186-189行）
- **アドレスバーから公開 Web サイトを開ける**（v0.12.0 で削除されました。`browser.md` 1429-1432行）: クエリ文字列やフラグメントを含まない公開サイトのアドレスを入力すると、デスクトップアプリではない普通の Web ブラウザで開いたダッシュボードでは、ページが **Gateway ホストの managed browser** で開かれ、パネルに埋め込まれて表示されます。Gateway ホストにそのブラウザがインストールされている必要があり、操作できるのは所有者だけです（CHANGELOG 190-193行）。`browser.md` は、デスクトップアプリではネイティブの Chromium ビューがパネルを担い、それ以外の環境では `POST /api/browser/open` のランチャーを使う「2つの transport」として記述しています（v0.9.0 は 706-722行、`99e6253`。v0.7.2 では 587-599行、`c67c506`）

### 公式 `features/browser/` ページの改訂

> 以下は v0.7.2 時点の公式ページの説明です。公式 `features/browser/` は v0.12.0 以降の内容（Page updated 2026-11-07）に改訂されており、現行の説明は「[v0.12.0 以降の変更](#v0120-以降の変更)」を参照してください。

v0.7.2 時点の公式ページ（Page updated 2026-09-25。v0.9.0 時点でも同じ内容）は、Browser パネルを主な体験として次のように説明しています。

- パッケージ版デスクトップアプリでは、**エージェントが埋め込みの Browser ビューを直接操作**します。CAPTCHA・2FA・判断が必要な場面では人が引き継ぎ、操作をエージェントに戻せます
- デスクトップアプリの**ネイティブの Browser ツールは Node.js や Playwright の別途インストールを必要としません**。`playwright-cli` は、リモートや普通のブラウザでのダッシュボードセッション、ローカルの開発プレビュー、高度なブラウザ操作のためのフォールバックとして残ります
- 利用者が明示的に選んだ場合は、利用者自身が起動している Chrome に接続できます。既存のタブとサインイン状態を持つため、借りた状態として扱うよう公式は案内しています

> **解消済み**: v0.7.2 の時点では、`modules/browser.md` 10-14行・24-30行（`c67c506`）が「The browser is a **shell capability, not a tool namespace.**」と記述し、上記の公式ページの説明と食い違っていました。v0.9.0 の `browser.md` 3-7行（`99e6253`）は公式ページと同じ内容（デスクトップアプリでは `browser` ツールがネイティブ Browser ビューを操作し、`playwright-cli` がフォールバック）になり、食い違いは解消しています。上記「v0.11.1 までのブラウザ経路」を参照してください。

出典: CHANGELOG.md v0.7.0節 184-193行（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）。
**出典**: <https://kiro.dev/docs/crew/features/browser/>（Page updated 2026-09-25）

## v0.6.0での変更（公式ドキュメントへのページ新設）

**v0.6.0 で、公式ドキュメントに `features/computer-use/` と `features/browser/` の2ページが新設されました**（v0.4.1 時点の公式ドキュメントには両ページが存在しませんでした）。

公式 `features/computer-use/` は対応プラットフォームを明記しています。

- **Computer Use は既定でオフ**。**Settings → Computer Use** から有効化する
- **macOS**（アクセシビリティレイヤ = AX 経由）と **Windows**（ネイティブバックエンド経由）で動作する
- **Linux はサポート対象外**（"Linux is not supported."）

これは上記「v0.4.0での変更」の内容と整合します（本サイトの記述を変更する必要はありません）。

**出典**: <https://kiro.dev/docs/crew/features/computer-use/>

## v0.4.0での変更

**Windows Computer Use** — v0.4.0 CHANGELOGは、Windows UI AutomationでネイティブWindowsアプリを読み取り・操作できるようになったと記載します。これにより、旧版資料の「macOS限定」「Windowsは型付き拒否」は現在の説明としては用いません。

出典: CHANGELOG.md v0.4.0節（`bba3f195212992eaa07d83c082e1ec55e395c32b`）。

## v0.3.0での変更

### Browser panelについて（v0.3.0 時点の食い違いは v0.9.0 で解消）

v0.3.0のCHANGELOGは「**The Browser panel is the browser**（Browser panelがブラウザそのもの）」として、**エージェントがダッシュボード自身のサイドパネルを直接操作する**（navigate・click・type・screenshot）と述べています。しかし`21584ea`の`modules/browser.md`には、この「エージェントがサイドパネルを直接操作する」という記述が**見つかりませんでした**（同ファイルは`playwright-cli`ベースのシェル機能として全体を記述していました）。このため v0.3.0 から v0.7.2 まで、本サイトは両方の記述を併記していました。

| 出典 | 記述 |
|------|------|
| **CHANGELOG.md 49〜53行**（`21584ea`） | 「**The Browser panel is the browser** — The agent drives the dashboard's own side panel directly: navigate, click, type, screenshot. Browsing happens where you are already looking, **with no second window and no security prompt**（第2のウィンドウもセキュリティプロンプトもなく、今見ている場所でブラウズが行われる）. **The Playwright CLI remains for remote sessions and for a browser you are already logged into**（Playwright CLIはリモートセッションと、既にログイン済みのブラウザ用に残る）」 |
| **CHANGELOG.md 54〜56行**（`21584ea`） | 「**Nothing to install first** — Browsing no longer needs **Node or npm** on the machine. **A private, verified copy is fetched for you**（検証済みの専用コピーが取得される）, so a locked-down laptop is one click from a working browser rather than a dead end」 |
| **`modules/browser.md` 10〜13行**（`21584ea`、v0.7.2 まで同趣旨） | 「The browser is a **shell capability, not a tool namespace.** Each browser action is one `playwright-cli` invocation on the agent's ordinary command path（各ブラウザ操作はエージェントの普段どおりのコマンドパス上での`playwright-cli`の1回の呼び出し）」。**MCPサーバ登録は不要**という記述も維持されていました |
| **`modules/browser.md` 3〜7行**（v0.9.0、`99e6253`） | デスクトップアプリでは `browser` MCP ツールがネイティブの組み込み Chromium ビュー（Browser パネル）を操作し、ネイティブのパネルがないとき、または `dashboard.use_builtin_browser` が off のときは `playwright-cli` のシェル経路へ誘導する。図は 19〜27行 |

**解消済み**: v0.9.0 の `browser.md` 3-7行・19-27行（`99e6253`）は、「エージェント → `browser` MCP ツール → ゲートウェイのコマンドバス → Electron のネイティブビュー」という経路を記述しており、CHANGELOG v0.3.0 の「The Playwright CLI remains for remote sessions」とも整合します（CLI はフォールバックとして残る）。確実に言えるのは以下です。

- **ブラウズにNode/npmが不要になった**（CHANGELOG 54行。デスクトップアプリのネイティブ経路は Node.js や Playwright の別途インストールが不要と、公式 `features/browser/` も記載しています）
- **Playwright CLIは廃止されていない**（CHANGELOG 52〜53行が明示。v0.9.0 の仕様書ではフォールバック経路。**v0.12.0 で Playwright CLI は削除されました**。CHANGELOG.md 211行）
- **`browser` は1つの MCP ツールで、Playwright のツール名前空間ではない**（v0.9.0 の `browser.md` 11-14行。v0.7.2 までの「MCPサーバとしては提供されない」という本サイトの記述は、`browser` ツール（`op` 列挙）の存在により現行の説明としては用いません。[04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md)参照）

### Computer Useの提示方法の変更

**Computer Useは「動作する環境にのみ提示される」ようになりました。** ネイティブなデスクトップ自動化は**当時はmacOSに出現しました**。従来の「どこでも提示して失敗する」方式が改められたものです。

**⚠️ この記述はv0.3.0時点のものです。** v0.4.0でWindows対応が追加されました。変わったのは「動作しない環境にも機能を提示していた」という**UIの提示方法**です。

出典: CHANGELOG.md v0.3.0節 57行（`21584ea`）「**Computer Use is offered only where it works** — Native desktop automation appears on macOS」。

## 未確認事項

- LTS ビルドと Computer Use の関係: 公式 `lts/` は LTS エディションを説明しますが、Computer Use の記述はありません。LTS ビルドでオフという挙動は `computer-use.md` 538-548行にだけ記述があります。v0.12.2 の「enterprise ビルド」と v0.14.0 の「LTS ビルド」が同じものを指すかは、一次情報に記述がなく未確認です（enterprise ビルドが公開されているかという前回の未確認事項は、公式 `lts/` で解消しました）

以前の未確認事項（エージェントがデスクトップアプリの埋め込み Browser ビューを `playwright-cli` を介さずに直接操作するのかどうか）は、v0.9.0 の `modules/browser.md` 3-7行（`99e6253`）が `browser` MCP ツールによる操作を記述し、公式 `features/browser/` ページと一致したため、解消しました。v0.12.0 でブラウザの駆動方式自体が Browser Harness に置き換わりました（上記「[v0.12.0 以降の変更](#v0120-以降の変更)」）。

## 関連リンク

- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/computer-use.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/browser.md>
- セキュリティ: [09_security.md](09_security.md)
- MCP統合: [08_mcp-integration.md](08_mcp-integration.md)
