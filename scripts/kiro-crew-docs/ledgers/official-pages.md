# 公式55ページ 1対1割当台帳

- **取得日**: 2026-12-10（v0.14.3対応で再確認。URL集合は v0.14.0 対応時点の54件に新規1件（`shared-crews/`）・消滅0件で55件）
- **出典**: `https://kiro.dev/sitemap.xml`（`docs/crew/` 配下の抽出。55件）
- **検証**: `check-coverage.py` の入力データ。55行すべてに担当ページまたは不扱い理由があること（未割当0件）を機械検証する
- **公式 Page updated・`.md` sha256 列（固定時点）**: v0.14.3 タグのスナップショットの `PIN.json`（ref `v0.14.3`・commit `1001019`・reference_date 2026-12-10）の `official_page_updated`・`official_md_sha256` の値。`measure-ssot.py --page-updated-diff`・`--expect-ledger-current`（`make check-kiro-crew-ledger-current`）が、新しく取得した `PIN.json` と URL ごとに比べる。版更新では対象版の `PIN.json` の値で更新する。sha256 は `.md` companion の内容から計算した値だけを置き、内容そのものは置かない

> **v0.3.0再確認（2026-08-22・v0.3.0タグ`21584ea`）**: sitemap実測43件＝台帳記録44行（ヘッダ含む）で一致確認済み（変化なし・S1）。（v0.3.0 対応。コミット `aaaefa9`）
>
> **v0.6.0再構築（2026-09-13・v0.6.0タグ`8575209`）**: sitemap実測**49件**（43→49、**新規6件・消滅0件**）。新規は `features/agent-backends/`・`features/computer-use/`・`features/browser/`・`features/workflows/`・`apps/aws-control/`・`system/`。番号は振り直したため、v0.4.1以前の台帳の #N とは対応しない。（v0.6.0 対応。コミット `1333ec1`）

> **v0.14.3再確認（2026-12-10・v0.14.3タグ`1001019`）**: sitemap実測**55件**（v0.14.0 対応時点の54件に**新規1件・消滅0件**）。新規は単独ページ `shared-crews/`（H1「Shared Kiro Crew」、Page updated 2026-12-02）で、依頼者の判断（専用ページを1本新設）に従い `01_features/19_shared-crew.md` に割り当てました。既存54ページのうち6ページ（`installation/`・`lts/`・`capabilities/mcp-tools/`・`features/memory/`・`configuration/`・`troubleshooting/`）で「公式 Page updated」と `.md` sha256 が変化しました（`measure-ssot.py --page-updated-diff`）。担当ページの変更はありません。（v0.14.3 対応）
>
> **v0.14.0再確認（2026-12-01・v0.14.0タグ`648afb5`）**: sitemap実測**54件**（URL集合は v0.12.2 対応時点と一致。**新規0件・消滅0件**）。54ページ中28ページで「公式 Page updated」と `.md` sha256 が変化しました（`measure-ssot.py --page-updated-diff`）。`bots/` 配下の4ページの担当を、依頼者の判断（Bots 専用ページを1本新設）に従い `01_features/18_bots.md` に変更しました。`lts/` の担当は `03_deployment/01_installation.md` のままです。（v0.14.0 対応）
>
> **v0.12.2再確認（2026-11-17・v0.12.2タグ`b659923`）**: sitemap実測**54件**（v0.11.1 の49件に**新規5件・消滅0件**）。新規は `bots/`・`bots/how-bots-work/`・`bots/manage-bots/`・`bots/quickstart/`・`lts/`。既存49ページのうち21ページで「公式 Page updated」と `.md` sha256 が変化しました。`lts/` の担当は `03_deployment/01_installation.md`。`bots/` 配下の4ページは Bots 専用ページの新設までの暫定として `01_features/07_agents-skills-steering.md` に割り当てています（`check-coverage.py` が「未割当」の語を持つ行を未割当として扱うため。`bots/` は同ページが出典として引用し、他の3ページは本文に未反映）。（v0.12.2 対応）
>
> **v0.11.1再確認（2026-11-01・v0.11.1タグ`fe6f5be`）**: sitemap実測**49件**（URL集合は v0.9.0 時点の台帳と完全一致・**新規0件・消滅0件**）。49ページ全件で「公式 Page updated」と `.md` sha256 が前回台帳（v0.9.0）と一致し、**変更は0件**です（`measure-ssot.py --page-updated-diff`・`--expect-ledger-current` の差分0件）。下表の固定時点の値は、v0.9.0 の `PIN.json` と v0.11.1 の `PIN.json` で同一です。（v0.11.1 対応）
>
> **v0.9.0再確認（2026-10-25・v0.9.0タグ`99e6253`）**: URL集合は 2026-10-04 取得分と完全一致（新規0・消滅0）。49ページ中24ページで Page updated と `.md` sha256 が変化しました。（v0.9.0 対応）

| # | 公式URL | 担当ページ（`01_features/` 配下） | 備考 | 公式 Page updated（固定時点） | `.md` sha256（固定時点） |
|---|--------|--------------------------------|------|---|---|
| 1 | `/docs/crew/` | `01_architecture.md` | トップページ。製品概要 | 2026-10-20 | `ef0deb99637d4edf8bc2c23fa783d9e74c2326a5c7cae1899910609f54f5d6b6` |
| 2 | `/docs/crew/installation/` | `03_deployment/01_installation.md` | 01_features 外（導入セクション） | 2026-12-07 | `ab73785f25abf889fdf98282ecd19a5aaced49944e5da875c381cc9ea375dda9` |
| 3 | `/docs/crew/lts/` | `03_deployment/01_installation.md` | **v0.12.2 対応時点の sitemap で新規**（2026-11-01 の台帳に無い）。LTS（長期サポート） | 2026-11-30 | `e7d7bad51df3ef131fd9371ea06504c7929b0b5614edf1ba699424254cad1f14` |
| 4 | `/docs/crew/running-24-7/` | `03_deployment/03_running-24-7.md` | 同上 | 2026-10-28 | `a1403e774f6e3c4ad6a40f63a53f4b63442275eeaab790f534699cb1b0457ebe` |
| 5 | `/docs/crew/bots/` | `18_bots.md` | **v0.12.2 対応時点の sitemap で新規**。v0.14.0 対応で Bots 専用ページ `18_bots.md` に割り当て（依頼者の判断。v0.12.2〜v0.13.x は `07_agents-skills-steering.md` に暫定割当） | 2026-11-11 | `c128274dc1be3dd13b2f3da2932e5578f4382a390db72193d114ce6239cd1cb4` |
| 6 | `/docs/crew/bots/quickstart/` | `18_bots.md` | **v0.12.2 対応時点の sitemap で新規**。v0.14.0 対応で Bots 専用ページ `18_bots.md` に割り当て（依頼者の判断。v0.12.2〜v0.13.x は `07_agents-skills-steering.md` に暫定割当） | 2026-11-11 | `ab258fe82ce4308955851d677e21934dfe33f2a7c3a2c5accaa734dc49b4827d` |
| 7 | `/docs/crew/bots/how-bots-work/` | `18_bots.md` | **v0.12.2 対応時点の sitemap で新規**。v0.14.0 対応で Bots 専用ページ `18_bots.md` に割り当て（依頼者の判断。v0.12.2〜v0.13.x は `07_agents-skills-steering.md` に暫定割当） | 2026-11-18 | `49f28bbb1295fe8fdd8cf90345fd677753a6d5cae6ecbf1054b7e399f67e1221` |
| 8 | `/docs/crew/bots/manage-bots/` | `18_bots.md` | **v0.12.2 対応時点の sitemap で新規**。v0.14.0 対応で Bots 専用ページ `18_bots.md` に割り当て（依頼者の判断。v0.12.2〜v0.13.x は `07_agents-skills-steering.md` に暫定割当） | 2026-11-18 | `c09cb4c071e97d7d5c53d41b532ba5b3b4288ad59771677b258ad8a1dcd0c4cd` |
| 9 | `/docs/crew/chat/` | `03_chat.md` | チャット体験の索引 | 2026-11-18 | `d2ab756dbfa1fd2491ed58d39c60cc46ac7f10ee39e241aeb7730937c16b85da` |
| 10 | `/docs/crew/chat/sessions/` | `02_sessions.md` |  | 2026-11-24 | `6eb8e5e3d1124a01c96f7a21f954cbb1941e2149b7c9928b6e7b7a6ce47a5f42` |
| 11 | `/docs/crew/chat/message-controls/` | `03_chat.md` |  | 2026-11-18 | `4e7444364c885423ce120df44a18e296cad0eaf0a16fe9dda4e4018b757e3105` |
| 12 | `/docs/crew/chat/prompt-optimizer/` | `03_chat.md` |  | 2026-11-18 | `45adef63161bbdfc8c04224cfd77b12d12f4fa286e076b769b200c83a933bc28` |
| 13 | `/docs/crew/chat/voice/` | `03_chat.md` |  | 2026-11-25 | `765f64cb4f79a4ca85c145a91ff2b165230b15d8aced7302edd78d2c2c40eaaa` |
| 14 | `/docs/crew/chat/artifacts/` | `12_artifacts.md` | チャット内Artifacts（①） | 2026-09-12 | `42340dd168a224d4be3a6fd256907002946ff8d6fc87ca0dedbcd5d46b2d75ad` |
| 15 | `/docs/crew/capabilities/` | `07_agents-skills-steering.md` | Agent Capabilities の索引 | 2026-11-18 | `3fa950f8941ebde49f1d97e36fa713dc6bd3a0fd69ef85dee8d6ee7d24cf54cf` |
| 16 | `/docs/crew/capabilities/agents/` | `07_agents-skills-steering.md` |  | 2026-11-11 | `d500fada2a77c55ad7151c90690fb4ff74ec59acbfa95ff9dd12f30d9ebe2881` |
| 17 | `/docs/crew/capabilities/agent-templates/` | `07_agents-skills-steering.md` |  | 2026-10-12 | `eb4149bf1a1e5960b38a8a88c89abf7ddb1812eeb88f1ee2193dbb3175b00713` |
| 18 | `/docs/crew/capabilities/mcp-tools/` | `08_mcp-integration.md` |  | 2026-12-07 | `64f02151a18bbec7daac036cdf7ebd1bf83cf4f433a18984f34b934c60262c99` |
| 19 | `/docs/crew/capabilities/skills/` | `07_agents-skills-steering.md` |  | 2026-09-25 | `b1cccd1377db35a40e3ea837278576df1ca820855bb567a0f631f692babfcb46` |
| 20 | `/docs/crew/capabilities/steering/` | `07_agents-skills-steering.md` |  | 2026-10-12 | `34e75f1c8329c6b16a513090e850450c75383f83d3578ea98916b5c065d6ce52` |
| 21 | `/docs/crew/capabilities/hooks/` | `07_agents-skills-steering.md` |  | 2026-11-18 | `4a04a4be03f1f2ebfab94cb3de995876338a0f8af8ea4dbda58cd376c82f1912` |
| 22 | `/docs/crew/capabilities/prompts/` | `07_agents-skills-steering.md` |  | 2026-09-12 | `10ec63b5e8fdb48ef088aca59400c1bba9e7042b9f6f55a3c8902d18fbf25cf0` |
| 23 | `/docs/crew/features/` | `06_autonomy.md` | Features の索引（cron/task-runner/subagents 中心） | 2026-11-11 | `afb73be4529906218e9b2f14acf8b3a02b7b9959e8894ec9548d921b33dd33b7` |
| 24 | `/docs/crew/features/subagents/` | `06_autonomy.md` |  | 2026-09-30 | `9e4ebbad99e7da2b6f872c0dcf7c193ed66f86bb14ec212070682d396d8aaeb6` |
| 25 | `/docs/crew/features/cron/` | `06_autonomy.md` | 表示名「Scheduling」 | 2026-11-18 | `950d3a2acd7d2ef02d0d1e77ec7073881f2201e3328edbc009d78051399f63cf` |
| 26 | `/docs/crew/features/artifact-deploy/` | `12_artifacts.md` | Artifact Deploy（②）。表示名「Artifacts」 | 2026-09-12 | `62a02e3e142ea08d55e7b325219f9a057e1e6a9a51bbfd1e3f3d8125c4d4e2c7` |
| 27 | `/docs/crew/features/agent-backends/` | `15_agent-backends.md` | **v0.6.0で公式に新設**。Preview・ハーネス選択 | 2026-11-18 | `97b1f5c85118433b3d788f3624954bcb573a180401d65f033a203cc2fa940596` |
| 28 | `/docs/crew/features/multi-instance/` | `03_deployment/03_running-24-7.md` |  | 2026-11-18 | `21a71333cb8914664565ff8c497e73b948ee4168606f8f055e06524b47614239` |
| 29 | `/docs/crew/features/task-runner/` | `06_autonomy.md` |  | 2026-09-25 | `c6f2c0b022167b6c0608bfb30a88d80ad2ede75110bc4e063793c7c43bb8d192` |
| 30 | `/docs/crew/features/workflows/` | `17_workflows.md` | **v0.6.0で公式に新設**。conductor・ワークフローライブラリ | 2026-11-18 | `89e09de51825e1002eae58861369919be381f30da704a3e9600fada492fb0b6a` |
| 31 | `/docs/crew/features/memory/` | `04_memory-and-learning.md` |  | 2026-12-07 | `73af65241b2bd5ecca1e98d71c24a4085f99b4e2f34c465772a49a83fc3fd21e` |
| 32 | `/docs/crew/features/knowledge/` | `05_knowledge-library.md` |  | 2026-11-18 | `cf42f3b67268262057c9c2e7bcac31392a0e9b101aa8cdf89ddc604963f99d2c` |
| 33 | `/docs/crew/features/snapshot/` | `03_deployment/03_running-24-7.md` | 表示名「Snapshot & restore」 | 2026-09-11 | `a9953aad7df19756bddc90bacde46e9f2ee2db0ea3faedac3bbf0c461582dd24` |
| 34 | `/docs/crew/features/browser/` | `13_computer-and-browser.md` | **v0.6.0で公式に新設**（従来はモジュール仕様書のみが出典） | 2026-11-07 | `157c4d9394edeb38114e441c42f2ee17e70377fc1757f0c0e7f0da945ed2435d` |
| 35 | `/docs/crew/features/computer-use/` | `13_computer-and-browser.md` | **v0.6.0で公式に新設**（従来はモジュール仕様書のみが出典） | 2026-08-31 | `a098f7569f76543fe9bdbad59a892fef5ec567fdc809122bb31409ed310d1902` |
| 36 | `/docs/crew/interfaces/` | `11_interfaces.md` | Interfaces の索引 | 2026-09-30 | `d7fde0a6da67a696d3b8c7dc08493a7e1b1db521dbc02ea849ff4f7c5a87323a` |
| 37 | `/docs/crew/interfaces/slack/` | `11_interfaces.md` |  | 2026-11-18 | `5007778ff66ea4c24236872d4822e0f98282c9b3a379e0402d72e59ac18bbb40` |
| 38 | `/docs/crew/interfaces/discord/` | `11_interfaces.md` |  | 2026-09-25 | `743a7ddffdb1bd18a1433ec0268bf22ea731602728e57d89ac3f27c1d31c8da7` |
| 39 | `/docs/crew/interfaces/telegram/` | `11_interfaces.md` |  | 2026-10-20 | `60ad0bd3d8baa9b91151a839c68c8805f3a323bca4a2d2d0233b9242584c50e1` |
| 40 | `/docs/crew/interfaces/teams/` | `11_interfaces.md` |  | 2026-11-25 | `8e9480a067222976e8d21cf0803dd78d4cf2c2c012eef523bafabfe16d677fb1` |
| 41 | `/docs/crew/interfaces/webex/` | `11_interfaces.md` |  | 2026-10-22 | `366580494039a6f33c59427f76c440a5d93879b31cb8b8221118c16bae20cf84` |
| 42 | `/docs/crew/interfaces/wecom/` | `11_interfaces.md` |  | 2026-10-12 | `9519c9229f4f5a960b63e780669c9a17d8e08e7bb1b1172e0ebe1f971491d0eb` |
| 43 | `/docs/crew/interfaces/wechat/` | `11_interfaces.md` |  | 2026-10-22 | `be5bfa4916391d0e6668cf8e382701392dacd950735d77b62b8bdefb2f93beec` |
| 44 | `/docs/crew/interfaces/cli-reference/` | `04_reference/01_cli-commands.md` | 01_features 外 | 2026-11-18 | `772789d5a3497b2a9c593d80bd882edcbecc398d15471f8d1f828027a61e9afe` |
| 45 | `/docs/crew/apps/` | `10_apps.md` | Apps の索引 | 2026-10-12 | `7dbcde0c38d9e00aaa2926700b8d0f534fa795cf2e6cb340628213c7a94f96bc` |
| 46 | `/docs/crew/apps/build-first-app/` | `10_apps.md` |  | 2026-08-04 | `9c96251d9b62f1a5de11bbc4fb958eeb1bcfd7200d3191a78fe5186f8b69dd20` |
| 47 | `/docs/crew/apps/manifest/` | `10_apps.md` |  | 2026-11-18 | `aa7edccb4fe0718f55d19868a84b3ad785f50a487dbb6d6577f1f59db03cecb1` |
| 48 | `/docs/crew/apps/sdk/` | `10_apps.md` |  | 2026-11-25 | `8f93dd52311f94be475c9a7e7b168bb9c419744c8d7dcbb335b0ee232aeaf77f` |
| 49 | `/docs/crew/apps/publishing/` | `10_apps.md` |  | 2026-11-18 | `b0f362eb9e08f360bedaadabca10fbf20e755be556cfa7e37b4381a5edd4a274` |
| 50 | `/docs/crew/apps/aws-control/` | `16_aws-control.md` | **v0.6.0で公式に新設**。builtin App・既定オフ | 2026-09-12 | `9fb7c06ddeae772c6721459759f68cedc05e623e6d25341500404e7af91f57f7` |
| 51 | `/docs/crew/system/` | `03_deployment/03_running-24-7.md` | **v0.6.0で公式に新設**。System & storage 節 | 2026-11-18 | `716d6d31bac8fb47fe3862f141643147b73a395f2f4dbd7479d917e2ce321938` |
| 52 | `/docs/crew/configuration/` | `04_reference/02_configuration-keys.md` | 01_features 外 | 2026-12-07 | `755c6e3527e4f47f126ac345b803abb2e322ba731bb28471502c235ff846aedd` |
| 53 | `/docs/crew/security/` | `09_security.md` ＋ `03_deployment/04_security-hardening.md` | 二層構成 | 2026-11-19 | `99322e3cac486849952180c21a34ce4f1f39e2c3cde0a21419b38d4d397066fc` |
| 54 | `/docs/crew/troubleshooting/` | `03_deployment/05_troubleshooting.md` | 01_features 外 | 2026-12-07 | `b47e7cc4a56a1b81d62561818ba497c46cec912f591a3c3b436cdeff99becd5b` |
| 55 | `/docs/crew/shared-crews/` | `19_shared-crew.md` | **v0.14.3 対応時点の sitemap で新規**（2026-12-01 の台帳に無い）。単独ページ（H1「Shared Kiro Crew」）。依頼者の判断で専用ページを1本新設 | 2026-12-02 | `359c51b832e6ba23c587f9b8ada31e5c587382afb18b531ff76df1670dd88fc1` |

## 検証結果

- **55行すべてに担当ページが割り当てられている（未割当0件）**
- **v0.6.0 で前提が変わった点**: Computer Use・ブラウザ自動化（`13_computer-and-browser.md`）は v0.4.1 まで「公式ページに専用ページが無く、モジュール仕様書 `modules/{computer-use,browser}.md` のみが出典」でしたが、**v0.6.0 で公式に `features/computer-use/`・`features/browser/` が新設**され、割当対象になりました
- テレメトリ（`06_telemetry-and-privacy.md`）は引き続き**公式55ページに専用ページが無く**、README の独立セクションと `modules/metrics.md`・`guides/telemetry-otlp-export.md` が出典です（割当対象外）
- `system/`（v0.6.0新設）は `03_deployment/03_running-24-7.md` の「System & storage」節が担当します
