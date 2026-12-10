# builtin App 16件 台帳

- **取得日**: 2026-12-10
- **commit SHA**: `1001019f64cf47fe08b8f0e26d20223196ecabe6`（短縮 `1001019`・版 v0.14.3）
- **出典**: `src/kiro_crew/apps/builtins/*/app.json`（v0.14.3 タグの `src/` を依頼者の承認（`SRC_ANALYSIS: APPROVED`）のうえで別に clone し、`displayName` と `defaultEnabled` を機械抽出。解析範囲はこの2項目に限定）
- **検証コマンド**: `python3` で `json.load` し `displayName` / `defaultEnabled` を抽出（本ファイル下部に再現コマンドを記載）

> **v0.14.3での再測定（2026-12-10・`1001019`）**: 依頼者の承認（`SRC_ANALYSIS: APPROVED`。範囲は S12）のうえで v0.14.3 タグを別に clone し（clone の HEAD は `PIN.json` の `commit_sha` と一致）、`ls -d src/kiro_crew/apps/builtins/*/ | wc -l` を実測して**16件**でした。全16ディレクトリに `app.json` があり、`defaultEnabled` は16件すべてにキーがあって**`true` は0件・`false` は16件**です。ディレクトリ名・`displayName`・`defaultEnabled` は下の v0.14.0 の一覧と全件一致しました（**追加0件・消滅0件・改名0件**。一覧の機械比較で差分なし）。測定は `builtins/` 直下のディレクトリ一覧と各 `app.json` の2項目に限り、`src/` の他のファイルは開いていません。
>
> **v0.14.0での再測定（2026-12-01・`648afb5`）**: `ls -d src/kiro_crew/apps/builtins/*/ | wc -l` の実測は**16件**で、全ディレクトリに `app.json` があります（S12）。v0.11.1（`fe6f5be`）の24件に対し、**追加0件・消滅8件・改名0件**です。残る16件の `displayName` は旧記録と全件一致しました。`defaultEnabled` は16件すべての `app.json` にキーがあり、**`true` は0件・`false` は16件**です。v0.11.1 で `true` だった `command_bar` と `projects`（Task Runner）は、どちらも v0.14.0 の `builtins/` に無く、`true` の builtin App はありません。
>
> **v0.14.0 の `builtins/` に無い8件**（v0.11.1 の24件のうち）:
>
> | ディレクトリ名 | 表示名 | v0.11.1 の `defaultEnabled` |
> |---|---|---|
> | `agent_worlds` | Agent Worlds | `false` |
> | `channels` | Channels | `false` |
> | `command_bar` | Command Bar | `true` |
> | `meetings` | Meetings | `false` |
> | `personal_shopper` | Personal Shopper | `false` |
> | `pptx_maker` | PPTX Maker | `false` |
> | `project_scaffolder` | Create Folders From Project | `false` |
> | `projects` | Task Runner | `true` |
>
> **仕様書側の記述**（`docs/system-specs/modules/app-kit-platform.md`。裁定しません）: `personal_shopper`・`project_scaffolder`・`meetings`・`pptx_maker`・`agent_worlds` の5件は、wheel にコピーを持たず pin 行だけを持つ app として記述されています（9093-9094行）。`command_bar`・`projects`（Task Runner）・`channels` の3件は、core の機能に統合された「Former app」として記述されています（9639-9690行の表。スイッチは `dashboard.command_bar_enabled`・`taskrunner.enabled`・`dashboard.channels_enabled`（既定オフ））。CHANGELOG 0.14.0 節 147行は、Notes・Code Review Sage・Agent Worlds・Ops Mission Control・Meetings・PPTX Maker が own repositories から更新されると記述しています。このうち Notes（`md_notebook`）・Code Review Sage・Ops Mission Control は v0.14.0 の `builtins/` にまだあり、両者の関係は一次情報から確定できません（未確認）。
>
> **未確認**: 8件が `builtins/` から無くなった版と経緯は、`src/` の他の部分を解析していないため確認していません。`src/kiro_crew/apps/` 直下に `builtin_adoption*.py`・`app-registry.json`・`adoption-pins.json` というファイル名があることは確認しましたが、内容は読んでいません（承認範囲は S12 の測定）。

以下の v0.12.2・v0.11.1 の記録は過去の時点のものです。現在の値は上の「v0.14.3での再測定」と下の16件の一覧が正です。

> **v0.12.2 時点は未実測（2026-11-17）**: v0.12.2 対応では `src/` を解析していません（依頼者は `SRC_ANALYSIS:` の行を返しておらず、承認として扱っていません）。このため、v0.12.2 の builtin App 数と `defaultEnabled` は確認できていません。下の24件の一覧と数値は v0.11.1（`fe6f5be`）の実測値のままです。v0.12.2 の件数として引用しないでください（`ssot-status.md` の S12 は `[要検証]`）。
>
> **v0.11.1での再測定（2026-11-01・`fe6f5be`）**: v0.3.0 以後で初めて `src/` を再測定しました。`ls -d src/kiro_crew/apps/builtins/*/` の実測は**24件**で、台帳記録24行と一致します（S12）。v0.3.0 時点の20件に対し、**追加4件・消滅0件・改名0件**です。追加は `aws_control`（AWS Control）・`command_bar`（Command Bar）・`design_tweak`（Design Tweak）・`project_scaffolder`（Create Folders From Project）です。旧20件の `displayName` と `description` 先頭50文字は、台帳の旧記録と全件一致しました。**`defaultEnabled` は24件すべての `app.json` にキーがあり**、`true` は **`command_bar` と `projects` の2件**、`false` は22件です（仕様書 `app-kit-platform.md` 1762-1765行とも一致）。
>
> **導入版は判定していません**: 追加4件がどの版で builtin になったかは、v0.9.0・v0.10.0・v0.11.0 の `src/` を取得していない（clone は履歴1件の shallow）ため確認できません。CHANGELOG の言及（Design Tweak=v0.4.0節、AWS Control=v0.5.0節・v0.6.0節、Create Folders From Project=v0.6.0節、Command Bar=v0.7.0節）は機能への言及であり、builtin 化の時期の根拠にしません。v0.9.0・v0.10.0・v0.11.0 時点の個別の件数は未実測です。`app.json` の `version`（参考）は `aws_control` 0.1.0・`command_bar` 0.1.0・`design_tweak` 0.10.0・`project_scaffolder` 0.1.0 です。

## 過去の再確認の記録（履歴）

以下は各時点の記録です。現在の値は上の「v0.14.3での再測定」と下の16件の一覧が正です。

> **v0.3.0再確認（2026-08-22・v0.3.0タグ`21584ea`）**: `ls -d src/kiro_crew/apps/builtins/*/`実測20件＝台帳記録21行（ヘッダ含む）で一致確認済み（変化なし・S12）。`defaultEnabled:true`は`projects`のみ（変化なし）。`personal_shopper`・`issue_radar`は実在しともに`defaultEnabled: false`。**v0.3.0 時点では**、main HEAD `32872ff`に存在する`command_bar`・`design_tweak`（v0.4.0系）は`21584ea`に不在であったため本台帳に含めませんでした（**v0.11.1 では両方が存在し、一覧に含めています**）。（v0.3.0 対応。コミット `aaaefa9`）
>
> **⚠ 重要な訂正（v0.3.0 時点の記録）**: CHANGELOG v0.3.0節は`personal_shopper`・`issue_radar`を「Two new apps」（2つの新しいApp）として発表しているが、**両Appの実装は既存**であることを`64060f3`（v0.2.0時点）のフルクローンで確認した。`personal_shopper`の`app.json`は`64060f3`と`21584ea`で**完全に同一（差分0）**。`issue_radar`は`displayName: "Issue Radar"`のまま変更なしで、**v0.1.2のCHANGELOG（628行）に既に「Shipping in the box」として記載**されている。CHANGELOGの「新規」という表現と実装年代は矛盾するため、裁定せず両面を記載する。この食い違いは v0.11.1 でも継続している（CHANGELOG 2731-2736行・3170-3173行）。
>
> **v0.6.0・v0.7.2・v0.9.0では再測定していません（記録）**: 当時の `fetch-snapshot.sh` は `src/` を取得せず、`src/` 直接解析も未承認だったため、これらの版の builtin App 数は `[要検証]` でした。**v0.6.0・v0.7.2・v0.9.0 の件数として「20件」を引用しないこと。** v0.5.0・v0.6.0 の CHANGELOG から、`aws_control`（AWS Control）と `workflows`（Workflows）が builtin App として存在し既定で無効であることは確認できていました。`aws_control` は v0.11.1 で `app.json` を実測し、`defaultEnabled: false` でした。

## 16件の一覧（ディレクトリ名順。v0.14.0・v0.14.3 で同一）

| # | ディレクトリ名 | 表示名（displayName） | defaultEnabled | 概要（description 冒頭） |
|---|--------------|---------------------|---------------|------------------------|
| 1 | `auto_improvement` | Auto-Improvement | `false` | Measures a GitHub or GitLab repository before it changes it. D... |
| 2 | `auto_research` | Research Lab | `false` | Runs multi-cycle research campaigns that keep working after yo... |
| 3 | `aws_control` | AWS Control | `false` | Your cloud accounts, in plain language. See every AWS account ... |
| 4 | `code_review_sage` | Code Review Sage | `false` | Deep-reviews GitHub pull requests and tells you which changes ... |
| 5 | `crew_companion` | Crew Companion | `false` | A desktop companion for Kiro Crew that helps you pace your day... |
| 6 | `design_critique` | Design Critique | `false` | A design critique you can run before you ask a colleague. Give... |
| 7 | `design_tweak` | Design Tweak | `false` | Visually select elements in your live app preview and turn the... |
| 8 | `dev_fleet` | Dev Fleet | `false` | A control panel for working on Kiro Crew itself. Lists every f... |
| 9 | `file_explorer` | Files | `false` | Browse and read files on the machine running Kiro Crew without... |
| 10 | `issue_radar` | Issue Radar | `false` | An issue triage assistant that remembers. Browse, filter, and ... |
| 11 | `md_notebook` | Notes | `false` | Keep a markdown notebook that lives in a git repository, so yo... |
| 12 | `mochi` | Mochi | `false` | A desktop companion that lives on your screen. Mochi chats thr... |
| 13 | `ops_mission_control` | Ops Mission Control | `false` | An autonomous ops first responder. Watches your alarms, pages,... |
| 14 | `papyrus` | Papyrus | `false` | A LaTeX paper editor with live PDF preview and an AI co-author... |
| 15 | `spec_builder` | Spec Builder | `false` | Spec-driven development inside Kiro Crew: turn a feature idea ... |
| 16 | `workflows` | Workflows | `false` | Author, run, and watch dynamic workflows: Python scripts, usua... |

## 確定事項

- **合計16件**（v0.14.0 の `src/` 実測）。全ディレクトリに `app.json` が存在（S12 と一致）
- **`defaultEnabled: true` は0件**。16件すべてに `defaultEnabled: false` が明記されている（v0.11.1 は `command_bar`・`projects` の2件が `true`。いずれも v0.14.0 の `builtins/` に無い）
- 追加0件・消滅8件・改名0件（v0.11.1 比）。消滅した版と経緯は未確認（上の注記）
- ディレクトリ名と表示名が異なるもの: `file_explorer`→Files／`md_notebook`→Notes／`auto_research`→Research Lab

## 再現コマンド

```bash
git clone --depth 1 --branch v0.14.0 https://github.com/kirodotdev/KiroCrew.git
cd KiroCrew
python3 -c "
import json,glob
files = sorted(glob.glob('src/kiro_crew/apps/builtins/*/app.json'))
print(len(files))
for f in files:
    d=json.load(open(f))
    print(f.split('/')[-2], d.get('displayName'), d.get('defaultEnabled'))
"
```
