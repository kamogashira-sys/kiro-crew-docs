# メモリと学習

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-12-07。v0.14.3 の固定時点。2026-11-18 は v0.14.0 の節、2026-10-20 は v0.12.2 までの節が引く値。2026-12-07 の版は 1-281行が 2026-11-18 の版と同じ内容です）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/auto-improvement.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（埋め込み共有機構の裏付け）: <https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-09-25）
**出典**（同上）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/guides/install.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/overview.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.12.0〜v0.12.2での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/context-management.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（同上）: <https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-11-06）、<https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-11-11）、<https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-11-11）、<https://kiro.dev/docs/crew/bots/>（Page updated 2026-11-11）
**出典**（v0.11.1での変更。v0.10.0・v0.11.0 由来の内容を含む）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/learn-cron-dashboard.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/context-management.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.9.0・v0.8.0での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.7.0での変更。仕様書の行番号は v0.7.2 のもの）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2）
**出典**（v0.14.0 での再検証・Settings > Memory・埋め込みの Ollama・`kind_routing` ほかの既定値の変更）: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-11-18）、<https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [6層メモリ](#6層メモリ)
- [記憶がどう作られるか](#記憶がどう作られるか)
- [減衰の3機構](#減衰の3機構)
- [競合解決の優先順位](#競合解決の優先順位)
- [メモリモード](#メモリモード)
- [v0.14.1〜v0.14.3での変更](#v0141v0143での変更)
- [v0.13.0〜v0.14.0での変更](#v0130v0140での変更)
- [v0.12.0〜v0.12.2での変更](#v0120v0122での変更)
- [v0.11.1での変更](#v0111での変更)
- [v0.9.0での変更](#v090での変更)
- [v0.8.0での変更](#v080での変更)
- [v0.7.0での変更](#v070での変更)
- [メモリ編集の保護（v0.3.0で追加）](#メモリ編集の保護v030で追加)
- [チャネルごとの記録](#チャネルごとの記録)
- [埋め込みの実行方式](#埋め込みの実行方式)
- [Self-evolving（Auto-Improvement）](#self-evolvingauto-improvement)
- [未確認事項](#未確認事項)

---

## 6層メモリ

Kiro Crew は新しいセッションでも、以前のセッションから好み・プロジェクト状況・学んだ修正内容を引き継ぎます。会話をトークン単位で再生するのではなく、**6つの独立したメモリ層**で実現しています。

> **入れ子の意味に関する重要な注意**: 一次情報は「以下のネストは**source-of-truth ordering**（後の層が前の層を上書きできる順序）であり、ストレージ階層ではない」と明記しています。層1〜3はワークスペースの Markdown ファイル、層4〜6は `memory.db`（共有 `VectorMemoryStore`）の行です。

| 層 | 名前 | 保存先 | 上限（キャップ） |
|----|------|-------|----------------|
| 1 | **Preferences**（好み） | `preferences.md` | 4,250文字 |
| 2 | **Projects**（プロジェクト） | `projects.md` | 6,400文字 |
| 3 | **Recent history**（直近履歴） | `history/{date}.md` | 26,600文字 |
| 4 | **Semantic memory**（構造化キーバリュー） | SQLite `semantic_memory` テーブル＋任意のFAISSインデックス | 12,000文字 |
| 5 | **Episodic memory**（過去の出来事） | SQLite `episodic_memories` テーブル＋任意のFAISSインデックス | 3,000文字・クエリごと上位8件 |
| 6 | **Lessons**（学習した修正） | `lesson.<md5hash>` セマンティックエントリ（confidence 1.0） | 37,250文字・最大50件 |

> **注記**: 上記の上限値は公式ページ（Page updated 2026-10-20）の記述です。公式ページは 2026-10-20 時点で3つの節（Control memory writes and context・Editing saved memories・Named memory stores）が加わっていますが、図と上限値の行は v0.7.2 時点の公式ページ（Page updated 2026-08-04）と同一です。v0.6.0 のリポジトリ `memory-skills-hooks.md` は、全キャップを `int(165,000 × fraction)` という fraction 由来の値として定義しており（fractionが真実源）、公式値とは全項目でわずかに異なっていました（例: Preferences 4,290文字、Projects 6,435文字、Recent history 26,400文字、Semantic memory 12,705文字、Lessons 37,290文字）。v0.7.0 以降の同ファイルでは基準値が固定 33,000文字に変わり、これら165,000由来の値は記載されていません（下記の食い違いを参照）。詳細な対応表は [04_reference/05_limits.md](../04_reference/05_limits.md) を参照してください。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> - **公式 memory ページ**（Page updated 2026-10-20）: 図の見出しを「Context Window (~55K tokens)」とし、上表の各キャップ（Lessons 37,250文字など）を掲載しています。図の見出しと各キャップの値は、v0.6.0 時点・v0.7.2 時点の公式ページから変わっていません（Page updated 2026-11-18 の版でも、上限値・図の見出し・競合解決の6段階は本表と一致しました。公式 `features/memory.md` 17行ほか）
> - **リポジトリ `memory-skills-hooks.md`（v0.12.2）7153行**: 「`_CONTEXT_BUDGET_BASE` is a fixed 33,000-character Crew background admission allowance, reused from the former smallest-window tier. Model window size and `skills.lazy_load` cannot enlarge it」と記載します。基準値は固定 33,000文字で、モデルのウィンドウサイズで拡大しません（v0.6.0 の同ファイル15行は「reference budget 165,000 chars, ~55k tokens」と記載していました）。同じ行は v0.12.2 の版で、この枠の外で制限される2つの authored ブロック（preferences ブロックと learned-rule tier（`_LESSONS_STARTUP_CAP`））を `ContextParts.append_authored` に登録し、この枠には数えないと記載しています。33,000文字の枠と `_LESSONS_STARTUP_CAP` が別枠であることは、この記述と整合します（この文の導入版は特定していません）
> - **同ファイル 4034行（Lessons）**: `lessons` バジェットは「22.6% of the 33,000 base」です。一方、起動時に注入するルール層は `caps.lessons_startup`（`_LESSONS_STARTUP_CAP` = 37,000文字）という別枠で制限され、「deliberately NOT a share of the 33,000 base」（基準値の取り分ではない）と明記されています。37,000文字はモデルのウィンドウに比例しません
>
> 行番号は v0.12.2 のもので、v0.11.1 では 6549行・3670行、v0.9.0 では 6135行・3377行、v0.7.2 では 4582行・2782行でした。基準値の固定 33,000文字と、起動時のルール層の 37,000文字は、どちらも v0.7.2 から変わっていません（v0.11.1・v0.12.2 でも継続）。`config.md` 4742-4743行も、オプションの内容に充てる枠を固定 33,000文字と記載しています（v0.11.1 では 4281-4282行、v0.9.0 では 3825-3829行）。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
> （参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
> **出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-10-20）

### Preferences（好み）

ユーザーの習慣・ツールの好み・コミュニケーションスタイル。**30メッセージごとに Consolidator によって全面的に置き換えられます**（追記ではありません）。新しいセッションのたびに注入されます。

### Projects（プロジェクト）

進行中の作業状況（CR・パッケージ・ブランチ・状態）。Preferences と同じライフサイクルです。

### Recent history（直近履歴）

日次要約を段階的に減衰させて保持します（詳細は[減衰の3機構](#減衰の3機構)）。3時間アイドル時に更新され、heartbeat サービスにより日次で刈り込まれます。

### Semantic memory（構造化キーバリュー）

SQLite に保存される構造化された事実。キーの接頭辞は `pref.*` / `project.*` / `user.*`（ユーザー定義の追加キーも可）。**常時オン**で、埋め込みモデルがダウンロードされ次第自動的に有効化されます。検索はハイブリッド（`0.6 × ベクトルスコア + 0.4 × キーワードスコア`。埋め込みモデル未ダウンロード時はキーワードのみにフォールバック）。

**confidence gating**（確信度ゲート）によりハルシネーションによる書き込みを防ぎます。LLM による書き込みは確信度0.8以上が必要。ユーザーが明示した書き込みは確信度に関わらず常に勝ちます。競合時は確信度が高い方が勝ち、同確信度なら新しい方が勝ちます。

### Episodic memory（過去の出来事）

「zoomのバグをCSSカスタムプロパティの追加で修正した」のような、特定の過去の出来事を捉えた短いテキストの断片です。過去の会話への検索可能なブックマークと考えられます。1エントリ10〜2,000文字。FAISS コサイン類似度0.88超は重複として拒否されます。最大10,000件（超過時は重要度最低・最古のものから刈り込み）。

検索には**時間減衰スコアリング**と**MMR多様性リランキング**（Jaccardベース、λ=0.6）を使い、冗長な結果を避けます。

### Lessons（学習した修正）

デフォルトの振る舞いを上書きする、ユーザーが教えたルールです。「常にXをして」と言ったとき、または会話中に修正パターンが検出されたときに作成されます。重複排除は部分文字列一致＋トピック重複（50%超のキーワード重複→新しい方に置換）です。v0.12.1 以降の仕様書は、保存済みの行が書き込みより優先される場合（`user_explicit` が他の source より、または保存済みの confidence が厳密に高い）には、この2つの字句の規則では保存済みの行を削除せず、書き込みを並べて保存すると記載しています（`memory-skills-hooks.md` 3854-3860行・4068行。CHANGELOG に説明なし。公式 memory ページ 111行は「topic overlap (>50% keyword → replace)」のまま）。**global（グローバル）とworkspace（ワークスペース）のスコープ**があります。v0.4.0 CHANGELOGは、scope optionが以前は機能していなかったが、この版で動作するようになったと記載します（一次情報: `memory-skills-hooks.md`「`[Learned corrections]`（global + workspace）」）。`[Learned corrections]` という独立したブロックとして注入されます（公式ページの記述）。v0.9.0 のリポジトリ仕様書では、lesson が宣言する `applies` によって注入先が2つのブロックに分かれると記載されています（「[v0.7.0での変更](#v070での変更)」参照）。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> - **lesson のスコープ**: 公式 CLI リファレンス（Page updated 2026-11-06）は、`kirocrew learn add` に scope のフラグがなく、リポジトリ限定の lesson はエージェントの `learn_add` ツールの `repo_scope` で作ると記載しています（`.md` 266-276行。`learn remove` には `--repo-scope` があります。283-285行）。仕様書 `memory-skills-hooks.md` 7294行は `lessons` グループの内容を「`[Learned corrections]`（global + workspace）」と記載します（v0.11.1 では 6679行）。一方、`memory-skills-hooks.md` 3833行は lesson を1つのリポジトリに限る `repo_scope` を記載し（v0.11.1 では 3494行）、`docs/architecture/context-management.md` 128-131行は（v0.11.1 では 127-130行）「The legacy `scope="workspace"` tier never reaches a prompt」と記載しています。公式 CLI リファレンスが `--scope workspace` を載せていた点は、Page updated 2026-10-20 の版までの記述で、2026-11-06 の版には見つかりません
> - **トピック重複の基準**: 公式 memory ページは「topic overlap (>50% keyword → replace)」と記載します。仕様書 `memory-skills-hooks.md` 3853行は（v0.11.1 では 3514行）「shared keywords ≥ 50% of the LARGER keyword set → newer wins」と記載します
>
> トピック重複の食い違いは v0.7.2 の一次情報に同じ記述があり、v0.9.0・v0.11.1・v0.12.2 でも継続しています。lesson のスコープの食い違いは、公式 CLI リファレンスの記述が変わったため、仕様書の内部（`lessons` グループの「global + workspace」と、`repo_scope`・legacy workspace tier が prompt に届かないという記述）の間に残っています。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/context-management.md>
> （参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
> **出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-10-20）、<https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-11-06）

## 記憶がどう作られるか

```
ユーザーメッセージ
    ├──► learn_add MCPツール ──► write_lesson() ──► 即時レッスン保存
    │    （ユーザーが「Xを覚えて」と言う、またはエージェントが修正される）
    │
    ├──► 30メッセージ ──► HistoryConsolidator（好み経路）
    │                    ├── preferences.md を更新（全面置換）
    │                    ├── projects.md を更新（全面置換）
    │                    └── セマンティックエントリを抽出（最大20件）
    │
    ├──► 3時間アイドル ──► HistoryConsolidator（履歴経路）
    │                     ├── history/{date}.md に追記
    │                     ├── エピソディックエントリを抽出（最大10件）
    │                     └── 暗黙のレッスンを抽出（「覚えて」と言わない修正）
```

**2つの独立した統合（Consolidation）経路**があります。

| 経路 | トリガー | 更新対象 | オフセット管理 |
|------|---------|---------|--------------|
| 好み／プロジェクト | **30メッセージ**（セッション単位、`_CONSOLIDATION_THRESHOLD`） | `preferences.md`・`projects.md`・セマンティックエントリ | メモリ内の `_prefs_offset` 辞書 |
| 履歴＋レッスン | **3時間アイドル**（セッション単位、`history_idle_hours` = 3.0） | `history/{date}.md`・エピソディックエントリ・`lessons.jsonl`（またはベクトルストアの `lesson.*`） | JSONLメタデータ内の永続化された `last_consolidated` |

好み経路は永続化された `last_consolidated` マーカーを進めません（履歴経路のみが進めます）。これにより、好み統合が先に走っても履歴統合が全メッセージを必ずカバーします。

統合1回あたりの抽出上限は、セマンティック20件、エピソディック10件、暗黙の lesson 10件です（`memory-skills-hooks.md` 438-442行、v0.11.1。v0.9.0 では 386-390行）。`memory-skills-hooks.md` 2597行は（v0.9.0 では 2381行）、減衰の3機構（下記）を含むこれらの仕組みが V1 にだけ適用され、V2 は全履歴とエピソディックの内容を、年齢による順位下げや容量による自動削除なしで保持すると記載しています。本ページは V1 を前提とした記述です。

### 明示的レッスン vs 暗黙的レッスン

- **明示的**: ユーザーが「pytest-asyncio strict modeを常に使うことを覚えて」と言う → `learn_add` で即時保存
- **暗黙的**: ユーザーが「覚えて」と言わずにエージェントを訂正する（例:「いや、それをキャッシュしないで — 値はリクエストごとに変わる」） → 履歴統合の際に抽出される

## 減衰の3機構

古いメモリがコンテキストを消費し続けないよう、3つの独立した減衰機構があります。

### 1. 履歴の時間段階的減衰

| 経過期間 | 保持内容 |
|---------|---------|
| 0〜13日 | タイムスタンプ付きの全エントリ |
| 14〜60日 | 日ごとの最初のエントリ＋件数 |
| 61〜180日 | 日付＋件数のみ |
| 181〜364日 | コンテキストには読み込まれない（ディスクには保持） |
| 365日以降 | ディスクから削除 |

古い履歴は段階的に詳細さを失い、「何かが起きた」というマーカーになり、やがてコンテキストから外れるがディスクには残り、最終的に365日で完全に削除されます。

### 2. エピソディックの指数時間減衰スコアリング

```
score = cosine_sim × (0.7 + 0.3 × importance) × exp(-0.03 × days_old)
```

約23日で50%、約77日で10%まで減衰します。

### 3. エピソディック上限の強制

10,000件に達すると、重要度最低かつ最古のものから刈り込まれます。

## 競合解決の優先順位

複数の記憶が競合したとき、以下の順で優先されます（公式ページの明示的な優先順位）。

```
1. Lessons（ユーザー明示、confidence 1.0）
2. Semantic memory（ユーザー明示の書き込み）
3. Semantic memory（LLMの書き込み、confidence 0.8以上）
4. Preferences / Projects（統合により生成）
5. Episodic memory（関連度スコアリングされた断片）
6. History（時間減衰した要約）
```

Lessons が最優先されるのは、「常にこれに従う。デフォルトの振る舞いを上書きする」と明記された独立ブロック `[Learned corrections]` で注入されるためです（公式ページの記述。v0.9.0 のリポジトリ仕様書でのブロック分割は「[v0.7.0での変更](#v070での変更)」参照）。

## メモリモード

Crew のセッションには `memory_mode` があり、値は **`persistent`（永続・既定）・`incognito`（匿名）・`temporary`（一時）** の3種です（`history.py` の `INCOGNITO_MEMORY_MODES` として実装。`session-summary.md` にも同様の記述あり）。

| モード | 記憶を読む | 記憶に書く |
|-------|-----------|-----------|
| **Persistent**（既定） | はい | はい |
| **Incognito** | はい | いいえ |
| **Temporary** | いいえ | いいえ |

上表は公式 sessions ページ（Page updated 2026-11-11）の記述です（Memory mode の表と Default Memory Mode の文は公式ページの `.md` 36-45行です。Page updated 2026-10-20 の版の本文は取得済みの一次情報になく、差分は確認していません）。Incognito は好み・lesson・履歴を使えますが、会話は何も書き戻しません。Temporary は記憶を読みも書きもしません。仕様書も、Incognito は読み取りを許可して学習の書き込みをすべて拒否し、Temporary は lesson を含めて記憶を読みも書きもしないと記載しています（`memory-skills-hooks.md` 54-55行）。`incognito`・`temporary` のセッションは「restricted（制限）」として扱われ、統合（consolidation）とレッスン抽出がブロックされます。メモリコンテキストの読み取りのブロックは Temporary にあたります。どちらのモードでも、セッションのJSONL自体（タブ復旧・Gateway再起動時の復元のため）は書き込まれます（`learn-cron-dashboard.md` 345行）。

新規のダッシュボードチャットの既定モードは、Settings → Chat → Default Memory Mode（`dashboard.default_memory_mode`。既定 `persistent`）で選びます。新規チャットのフローで明示的に選んだモードが常に優先されます（公式 sessions ページ、`config.md` 2783行）。

> v0.7.2 以前の本ページは、`incognito` と `temporary` の両方でメモリコンテキストの注入がブロックされると記載していました。これは誤りでした。Incognito は記憶を読みます。

**出典**: <https://kiro.dev/docs/crew/chat/sessions/>（Page updated 2026-11-11）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/learn-cron-dashboard.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.14.1〜v0.14.3での変更

v0.14.1〜v0.14.3 の CHANGELOG（`Before you upgrade` 節はありません）に、メモリの層・減衰・統合・コンテキストバジェット・埋め込みの変更はありません。仕様書 `memory-skills-hooks.md` のタグ間の差分は 8695行（`[MCP SERVERS]` ブロックの説明）の1行だけです。公式 `features/memory/` は Page updated 2026-12-07 の版で次の記述が加わりました（同ページの 2026-11-18 の版との差分は 282-314行の範囲です）。

### Settings → Memory のタブ（公式 Page updated 2026-12-07）

公式は、0.14.0 以降はメモリが **Settings → Memory** の専用ページにあり、それより前の版では **Settings → Overview** の **Memory** カード（グラフは **Developer**）にあったと書き分けています（公式 `features/memory/` 282行）。ページは Global memory で開き、上部のストアスイッチャーで Bot のメモリを選びます。タブは次のとおりです（同 284-290行）。

| タブ | 公式の記述 |
|---|---|
| **Memories** | 保存済みのすべてのレコード。検索・kind のフィルタ・並べ替え・facet のフィルタ。レコードを選ぶと詳細パネルで編集・forget・復元ができます。**New memory** で手で追加、**More actions** に **Test recall**。Lessons もここに出ます |
| **Graph** | セマンティックメモリの関係を可視化（トピック検索つき） |
| **Profile** | `preferences.md`・`projects.md` をその場で編集。ベクトルメモリがオフのときに表示 |
| **Recovery** | ストアのバックアップと置き換えられた経験 |
| **Failures** | 失敗を繰り返すツール呼び出しの **Repeated failures** の一覧（0.13.0 以降）。各行に **Draft lesson** |
| **Audit** | 行われた・拒否されたすべてのメモリ書き込み（フィルタ・期間・前後の値・拒否したルール） |
| **Settings** | ストア自身の設定 |

Knowledge Library（**Customize** の下）は別の機能です（同 292行）。タブ名の一覧に当たる記述は、仕様書 `memory-skills-hooks.md`・`learn-cron-dashboard.md` には見つかりませんでした（公式だけが出典の事項です）。

### Kiro Memory（Preview・既定オフ）

公式 `features/memory/`（Page updated 2026-12-07）294-310行の記述です。

- Kiro Memory は、自分のダッシュボードの新しいチャットが、このマシンで Kiro IDE と Kiro CLI が保存したメモリを読む機能です。Crew 自身のメモリと並べて使い、Crew 自身のメモリは変えません。公式は「Kiro Crew 0.13.0 以降と Kiro Crew LTS 0.2.0 以降の **Preview** で、**既定オフ**」と書いています（296行）
- 有効にするには **Settings → Agent Harness** の **Kiro Agent** カードで **Kiro Memory** をオンにし、新しいチャットを始めます。既に開いているチャットには適用されません（298-300行）
- Crew では読み取り専用で、チャットが Kiro のメモリを追加・変更・削除することはありません（302行）。Crew 自身はクラウドと同期せず、このマシンにあるメモリを読みます（304行）
- 使えるのは **Kiro Agent** ハーネスを使う自分の個人用ダッシュボードのチャットだけで、worker・サブエージェント・スケジュール実行・Temporary チャット・Bot の DM スレッド・App が所有するセッションでは使えません。他の人がこの Crew にアクセスできるようにすると、すべてのセッションで Kiro Memory がオフになります（308行。共有については [19_shared-crew.md](19_shared-crew.md)）

仕様書 `memory-skills-hooks.md` 222-290行の「The engine's own memory store (`agent.orchestrator_memory`)」節は、`agent.orchestrator_memory`（既定オフ、KAS のみ。233行）と、読み取り専用の想起を許すセッションの条件を記述しています（この節は v0.14.0 タグにもあります）。CHANGELOG（v0.14.3 タグのファイル全体）に Kiro Memory・`orchestrator_memory` の語はありません。公式は 0.13.0 以降の機能と書いていますが、導入版は一次情報で未確認です。Kiro IDE・Kiro CLI のメモリ機能そのもの（同期・インポート）は本サイトの範囲外です。

**出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-12-07）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）

## v0.13.0〜v0.14.0での変更

v0.13.0・v0.13.1・v0.14.0 の CHANGELOG（`Before you upgrade` 節はありません。既定値の変更は「既定値が変わりました」と書きます）と、v0.14.0 の仕様書・公式ページで確認できた変更です。

### 既定値が変わった設定

| キー | v0.12.2 まで | v0.14.0 | 出典 |
|---|---|---|---|
| `memory.kind_routing` | `off`（値は `off`・`shadow`・`enforce`） | `enforce`（2026-11-20 から既定。値は `off`・`enforce` の2値で、保存済みの `shadow` は `enforce` として読む。`off` で元の動作に戻る） | `config.md` 3942行、CHANGELOG 0.14.0節 24行 |
| `memory.lesson_fold`・`memory.rule_authority_order`・`memory.relevance_rule` | キーなし | いずれも `enforce`（`off` で旧挙動に戻る） | `config.md` 3947・3949・3951行、CHANGELOG 0.14.0節 24行 |
| `memory.inject_lessons_per_turn` | `false`（bool） | `"off"`（文字列。`off`・`shadow`・`enforce`。保存済みの `true`・`false` は `enforce`・`off` として読む） | `config.md` 3955行 |
| `memory.embedding_idle_evict_secs` | 3600 | `"auto"`（16 GiB 以下のホストで600秒、それ以外は3600秒。保存済みの数値は保持） | `config.md` 967行 |

`inject_lessons_per_turn` の型の変更は v0.14.0 です（v0.13.0・v0.13.1 の `config.md` は bool）。CHANGELOG に説明がなく、仕様書にだけある項目です。`enforce` はフォローアップのメッセージごとに、まだ見せていない一致 lesson を最大3件追加し、`shadow` は追加せずに注入レシートへ記録します。`embedding_idle_evict_secs` の変更も仕様書の変更表（#36969）にだけ記述があります。一覧は [05_limits.md](../04_reference/05_limits.md) を参照してください。

### Settings > Memory（v0.14.0）

メモリは Settings > Overview と Developer のメモリグラフから、専用のページに移りました（CHANGELOG 0.14.0節 17行。仕様書は `/settings/memory`。`memory-skills-hooks.md` 1904-1907行）。Graph 表示・トピック検索・ストアの切り替え、**Audit** タブ（行われた・拒否されたすべてのメモリ書き込みを、フィルタ・期間・前後の値・拒否したルールつきで一覧。各 Bot のメモリページにもあります）があります。**More actions → Test recall** は、新しいセッションが始まるときのメモリ・lesson・プロバイダの facts と、入力したタスクで想起される内容を表示します。主ストアの各経験に strength チップと減衰の曲線が付き、Strength フィルタ（Strong・Fading soon・Faded）で並べ替えられます。

> **画面の場所の両併記は解消しました（v0.14.3 対応時点）。** v0.14.0 対応時点の本サイトは、CHANGELOG 0.14.0節 17行（v0.14.0 タグの行番号）・`memory-skills-hooks.md` 1904-1907行の「Settings > Memory」と、公式 `features/memory/`（Page updated 2026-11-18）の「Editing saved memories」「Managing memory from the dashboard」の「Settings → Overview の Memory カード」を両併記していました。公式 `features/memory/` は Page updated 2026-12-07 の版で、0.14.0 以降を **Settings → Memory**、0.14.0 より前を **Settings → Overview** の **Memory** カードと書き分けました（282・314行）。公式 `features/knowledge/`（158行）の表も「Settings -> Memory」です。
>
> **出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-12-07）

### 追加された操作

- `kirocrew memory forget --file <path>`（キーの一覧を1回の確認で削除）、`kirocrew memory restore --store <bot store> --merge-from <memory.db>`（ストアに欠けている行だけを戻す。`--apply` まで dry run）、`kirocrew memory import-text <file> [--store <name>] [--yes | --dry-run]`（テキストファイルの facts のうちメモリに無いものを一覧し、確認したものを保存）、`kirocrew memory dream`（`cli.md` 748・752行。CHANGELOG 0.14.0節 19・23行）
- 公式 CLI リファレンス（Page updated 2026-11-18）の `memory forget` は1キーだけの記述（308-317行）で、`--file`・`import-text` の記載はありません。公式は新しく `kirocrew memory dream`（319-330行）を載せています。CHANGELOG・`cli.md` と公式で語の有無が異なります。裁定しません
- `memory.fact_origin_gate`（既定 `off`）: 人が送っていないターンから、利用者についての facts を学習しないようにします
- consolidation は進行中の作業の状態を保存する facts から外し、近い重複のルールを畳み、保存したルールを先頭に置きます（CHANGELOG 0.14.0節 24行）
- 他のチャットの記憶を持ち込ませない設定: カスタムエージェントの spec の `includeCrossSessionContext: false`、`agent.subagent_memory`（`withhold`。既定 `full`。ダッシュボードのスイッチなし。CHANGELOG 0.14.0節 25行）
- `memory.dream`（既定 `off`。0.13.0 以降）

### 埋め込みの提供元（S18）

`memory.embedding_provider` は `llama_cpp`（既定・in-process）と `ollama_http`（v0.13.0 以降）の2値を受理し、他の値（旧 `ollama`・`none` を含む）は `llama_cpp` に変換されます（`memory-skills-hooks.md` 1099行・3575行）。`ollama_http` は Memory と Knowledge のテキストを Ollama サーバへ送ります（`memory.ollama_url`・`memory.ollama_model`・既定はこのマシン。リモートの https は `memory.ollama_allow_remote`。CHANGELOG 0.13.0節 363-365行）。公式 `features/memory/` に「Embeddings through Ollama」の節があります（259-271行）。

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**（`embedding_provider` の値）
> - **`docs/architecture/overview.md`** 414-415行: 「`memory.embedding_provider` accepts only `llama_cpp`」
> - **`install.md` 94-98行・`memory-skills-hooks.md` 1099行**: `llama_cpp` と `ollama_http` の2値

本ページの下の記述にある「`llama_cpp` のみを受理」は v0.12.2 までの記述です。

### 継続している食い違いの v0.14.0 での行番号

下の節が v0.12.2 や v0.11.1 の行番号で引いている食い違いは、v0.14.0 でも継続しています。v0.14.0（commit `648afb5`）の行番号は次のとおりです（旧版の行番号は各節に版つきで残しています）。

- **コンテキストバジェットの基準値（S24）**: `memory-skills-hooks.md` 8728行が `_CONTEXT_BUDGET_BASE` を固定 33,000 文字と記述します。公式 `features/memory.md` 17行（Page updated 2026-11-18）は「~55K tokens」のままです。両併記を維持します
- **lesson のトピック重複**: `memory-skills-hooks.md` 4543行・4848行は共有キーワードが大きいほうのキーワード集合の 50% 以上で新しいほうが勝つと記述します。公式 `features/memory.md` 111行は「>50% keyword → replace」です
- **lesson のスコープ**: `memory-skills-hooks.md` 8876行は `lessons` グループを「`[Learned corrections]` (global + workspace)」と記述し、同 4523行・3970行は1つのリポジトリに限る `repo_scope` を記述します。`docs/architecture/context-management.md` 229-230行は、旧 `scope="workspace"` の tier はプロンプトに届かないと記述します
- **lesson の注入ブロック**: `memory-skills-hooks.md` 4738行は2つのブロックに分けて注入すると記述します。公式 `features/memory.md` 113行は `[Learned corrections]` の1ブロックです
- **V1 legacy 限定の記述**: `memory-skills-hooks.md` 361-362行・644行は、`preferences.md`・`projects.md` の置き換えを V1 legacy の統合に限る記述です。公式 `features/memory.md` 39行・130-131行は、30メッセージごとの全面置換を記述しています

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-11-18）
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

**出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.0〜v0.12.2での変更

v0.12.0（CHANGELOG 日付 2026-11-05 / Release 公開日 2026-11-05）・v0.12.1（2026-11-09 / 2026-11-10）・v0.12.2（2026-11-11 / 2026-11-12）の CHANGELOG と、v0.12.2 タグの仕様書で確認できる、メモリと学習に関わる変更です。経由版の v0.11.2（2026-11-03 / 2026-11-04）の CHANGELOG 版節は v0.12.x のタグにありません。3つの版（v0.12.0〜v0.12.2）の CHANGELOG に「Before you upgrade」節はありません。項目ごとに由来する版を示します。下の項目のうち「仕様書だけで確認」と書いたものは、CHANGELOG に説明がありません。公式 memory ページ（Page updated 2026-10-20）は前回の固定時点から変わっておらず（v0.14.0 の固定時点では Page updated 2026-11-18）、下の項目を記載していません。

### 呼称: Bot（v0.12.0）

v0.12.0 の CHANGELOG「Bots for everyone」は、Mates が画面・プロンプト・言語のすべてで Bots と呼ばれるようになり、Preview のスイッチなしで常に表示されると記載しています（CHANGELOG v0.12.0節 196-198行）。本ページは、説明用語を **Bot（v0.12.0 で Mate から改称。v0.11.2 までは Mate、v0.10.0 以前は crewmate）** と表記します。出典ごとの呼称は次のとおりで、本サイトは裁定しません。

- 公式 agents ページ（Page updated 2026-11-11）は「Mates (Preview)」の見出しと「crewmate」を使い、「In Kiro Crew 0.11, enable Settings → Developer → Feature Previews → Mates」と記載しています（`capabilities__agents.md` 84-86行）
- 公式 bots ページ（Page updated 2026-11-11）は「Kiro bots」と呼びつつ、「with Settings → Developer → Feature Previews → Crewmates on」という Preview の導線も記載しています（`bots.md` 46行）
- コード識別子・設定キー・ファイルパス・`kirocrew` の出力は mate／crewmate のままです（例: 仕様書 `memory-skills-hooks.md` 1584行の「The first mate (`mate`)」、公式 CLI リファレンスの「a mate's store」）

Preview かどうかについて、CHANGELOG v0.12.0節 198行（Preview スイッチなし）と、公式 agents・bots ページ（Preview の導線を記載）の記述は一致していません。本サイトは裁定しません。下の節（v0.11.1 以前）は、当時の記述のとおり Mate・crewmate と書いています。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**: <https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-11-11）、<https://kiro.dev/docs/crew/bots/>（Page updated 2026-11-11）
出典: CHANGELOG.md v0.12.0節 196-198行（`b659923`）。

### 統合（consolidation）の変更

- **統合パスは Gateway プロセスにつき1つずつ走ります**（v0.12.0 の仕様書で確認。仕様書だけで確認）: 統合のパスは、すべてのセッションと `HistoryConsolidator` のインスタンスをまたいで1つずつ走ります（`consolidation_gate.consolidation_pass_gate()`、1スロット。`memory-skills-hooks.md` 374-382行）。一方、同じ仕様書は、バックグラウンドの統合を `mc-membg` プール（同時に2パスを受け付ける）で走らせると記載しています（758-759行）。同一ファイル内の2つの記述の関係を、本サイトは裁定しません。
- **semantic の値の長さ制限**（v0.12.0 の仕様書で確認。仕様書だけで確認）: 統合が書く semantic の値は1つにつき最大 2,000文字（`_MAX_CONSOLIDATION_SEMANTIC_VALUE_CHARS`）です。超えた値は分割も切り詰めもせず、値ごと拒否し、`consolidation_value_size` として記録します（464-470行、1420行）。所有者の編集・インポート・ダッシュボード・lesson には、従来の 4,096 バイトの上限だけが適用されます（1420行）。
- **`memory.kind_routing`**（既定 `off`。v0.12.0 の仕様書で確認。仕様書だけで確認）: 統合が `project.*` の書き込みに `kind`（`fact`・`event`・`state`）を付けるか、`state` をどう扱うかを選びます。`off` ではプロンプトも書き込みも従来どおりです。`shadow` は従来どおり書き込み、有界のログを残します。`enforce` は `state` と付いた項目を書かず、`work_state` として拒否します。未知の値は `off` として読みます（`config.md` 3412行、`memory-skills-hooks.md` 3379-3381行・475-483行）。
- **履歴の空エントリ**（v0.12.0 の仕様書で確認。仕様書だけで確認）: 判断・結果・事実のないスパンでは、統合の履歴プロンプトが `"history_entry": ""` と答えることを許します。空の回答は日付行を書かず、マーカーは進みます（449-455行）。
- **重複する lesson の扱い**（v0.12.1 の仕様書で確認。仕様書だけで確認）: 保存済みの行が書き込みより優先される場合は、置換せず並べて保存します（「[Lessons（学習した修正）](#lessons学習した修正)」参照。3853-3860行・4068行）。
- **JSONL ストアの preference**（仕様書だけで確認。導入版は特定していません）: JSONL ストアでは、`preference` の lesson を明示的に保存すると、同じスコープでキーワードが半分以上重なる既存の `preference` の lesson を置き換えます（新しい方が勝ちます）。`on_topic` の finding は standing・unstated の行を置き換えません（3889-3897行）。

### 埋め込み・統合・recall の実行方式の設定（v0.12.0）

v0.12.0 の仕様書で確認できる4つの設定です（仕様書だけで確認。CHANGELOG v0.12.0節 310行は「Linux arm64 embeddings run about five times faster」と記載しますが、設定の説明はありません）。

| 設定 | 既定 | 内容 | 反映 |
|------|------|------|------|
| `memory.embedding_weight_repack` | `true` | `false` を明示したときだけ、llama.cpp の CPU バックエンドの再パッキングを止めます | 次のロード |
| `memory.embedding_child_process` | `false` | `true` で、埋め込みモデルを子プロセスで動かします | 次のロード |
| `memory.consolidation_write_child_process` | `false` | `true` で、統合のベクトル書き込みを子プロセスで動かします | 次のパス |
| `memory.recall_pool_processes` | `0` | `1`〜`8` で、ターンの文脈の semantic・episodic・lessons の読み取りを、その数の子プロセスで動かします | 1秒以内 |

出典は `memory-skills-hooks.md` 2945・2949-2951行です。12 CPU 以上を使えるプロセスでは、埋め込みスレッドの既定が 4 ではなく 6 になります（2967-2971行。導入版は特定していません）。

### メモリの保守（v0.12.0〜v0.12.2）

- **空にされた member の `memory.db`**（CHANGELOG v0.12.2節 23行「a Bot whose memory database was deleted reopens」に対応。v0.12.2 の仕様書で確認）: member の `memory.db` を削除してメモリを消去した場合、そのメンバーのチャットを開くと、側ファイルを `<name>.orphaned-<ns>` に改名して（削除はしません）新しい空の DB を作り直します（832-850行）。
- **メモリバックアップ**（CHANGELOG v0.12.0節 330行「a memory backup folder with an extra file no longer deletes real backups」に対応）: 名前に解析できる日時が無いファイル（例: `memory.pre-upgrade.db`）は、保持の対象外で、削除も復元もされません。未来の日時のバックアップは `keep` に数えません。破損したバックアップの復元は 409 `restore_refused` です（2705-2709行・2746-2758行）。
- **サンドボックス内のバックアップ**（導入版は特定していません。仕様書だけで確認）: サンドボックス内では `memory_stores` が読み取り専用のため、member の `kirocrew memory backup` は最初の書き込みで拒否されます。ダッシュボードか自分の端末から取ります（2799-2808行）。
- **埋め込みランタイムが読み込めないとき**（導入版は特定していません。仕様書だけで確認）: 診断 `model_error_runtime_load` が `kirocrew doctor` を案内し、メモリはそのプロセスの間キーワードのみになります（3120-3129行）。

### CLI の終了コード（v0.12.0）

`kirocrew learn remove <query>` が一致なしのときは、stderr に `No lessons match: <query>` を出して終了コード 1 です。`kirocrew learn add` が `memory.persistence_enabled` または `memory.writes_enabled` の設定で拒否されたときも、`Lesson NOT saved: ...` を出して終了コード 1 です（`cli.md` 367行）。CHANGELOG v0.12.0節 305行は、`kirocrew knowledge stats` と `dedup` などがエラー時に非ゼロで終わると記載しています。

### 公式 CLI リファレンスの更新（Page updated 2026-11-06）

公式 CLI リファレンスは `kirocrew memory forget`（`.md` 301-310行）と `kirocrew memory create-store`（291-299行）を載せています。`learn add` には scope のフラグがありません（266-276行。「[Lessons（学習した修正）](#lessons学習した修正)」の食い違いの項を参照）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。導入版の確認は v0.12.0 = `f315771`、v0.12.1 = `8591f3d` のタグ）
**出典**: <https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-11-06）
出典: CHANGELOG.md v0.12.0節 305行・310行・330行、v0.12.2節 23行（`b659923`）。

## v0.11.1での変更

v0.10.0（CHANGELOG 日付 2026-10-15）・v0.11.0（2026-10-24）・v0.11.1（2026-10-31）の CHANGELOG と、v0.11.1 タグの仕様書で確認できる、メモリと学習に関わる変更です。項目ごとに由来する版を示します。3つの版の CHANGELOG に「Before you upgrade」節はありません。公式 memory ページ（Page updated 2026-10-20）と公式 crew ページ全体（49ページ）は、次の「メモリを止める設定と意図的な削除」「埋め込みモデルのアイドル時アンロード」「新しいチャットの記憶参照」の項目を記載していません。

### 呼称: Mate（v0.11.0）

v0.11.0 の CHANGELOG は、Mates ページ・ロスター・ダイアログ・設定の行・チャットのヘッダが、crewmate と表示していた箇所で Mate と表示すると記載しています（CHANGELOG v0.11.0節 74-75行）。本ページは、説明用語を **Mate（v0.10.0 以前・公式ページでは crewmate）** と表記します。公式 agents ページ（Page updated 2026-10-20）は「crewmate」のままです。コード識別子・設定キー・API パスは crewmate のままです。この呼称の違いについて、本サイトは裁定しません。本ページの下の節（v0.9.0 以前）は、当時の記述のとおり crewmate と書いています。v0.12.0 で呼称が Bot に変わりました（「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」の「呼称: Bot」を参照）。

### メモリを止める設定と意図的な削除（v0.10.0）

v0.10.0 の CHANGELOG「Memory you control」（v0.10.0節 330-339行）と v0.11.1 の仕様書で確認できる変更です。

`config.json` の次の2キーが加わりました。2つとも既定は `true` です（`config.md` 3035-3036行。v0.9.0 の `config.md` には両キーとも記載がありません）。

| 設定 | `false` にしたときの効果 |
|------|----------------------|
| `memory.writes_enabled` | `memory.persistence_enabled` が止めるのと同じ自動書き込みを止めます。保存済みメモリの注入と `memory_recall` は続くため、読み取り専用のメモリになります |
| `memory.lesson_extraction_enabled` | consolidation（既定ストアとメンバーのストア）とタスクランナーが、抽出した lesson を保存しなくなります。それ以外の書き込みと `learn_add` は続きます |

「[v0.8.0での変更](#v080での変更)」の4キーの表と合わせると、`memory.persistence_enabled` は書き込みと注入の両方を止め、`memory.writes_enabled` は書き込みだけを止めます。

**`kirocrew memory forget <key>`**: 既定ストアの semantic キーを1つ削除します（`cli.md` 595行）。

- キーの値を表示し、キーの再入力を求めたうえで、実行中の Gateway に `DELETE /api/memory/semantic/{key}` を owner 専用の dashboard socket 経由で送ります。ダッシュボードの削除と同じ owner の確認を通り、Gateway に接続できないときは何も削除しません
- 表示した値を `expect_value_json` として送るため、表示後に値が変わっていれば削除されません（409 `value_changed`）。`--superseded-by <key>` で置き換え先を記録でき、置き換え先が live でない場合とキー自身を指す場合は拒否されます（`memory-skills-hooks.md` 3089行）
- エージェントのセッションのシェルからと、対話端末がない状態からは実行できません。Windows では使えず、Dashboard の Memory ページを使います
- 公式 CLI リファレンスは、Page updated 2026-10-20 の版では `memory forget` の記載が見つかりませんでした。Page updated 2026-11-06 の版は `memory forget` を載せています（`.md` 301-307行。キーの再入力、`--superseded-by`、owner 専用、対話端末が必要、エージェントのシェルからは拒否）

CHANGELOG は、Memory ページが各 lesson の由来を表示するようになったとも記載しています（333行）。

**メモリだけの書き出し・取り込み**: Settings → Import / Export に **Export memory only** と **Import memory only** が加わりました。crew config の書き出しは、シークレットを置き換えたエージェントテンプレートを含められます（CHANGELOG v0.10.0節 337-339行）。画面の詳細は本ページでは扱いません。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.10.0節 330-339行（`fe6f5be`）。

### 埋め込みモデルのアイドル時アンロード（v0.10.0）

読み込んだ埋め込みモデルは、`memory.embedding_idle_evict_secs`（既定 3600秒、`0` でアンロードしない）の間、埋め込み要求がなく、待機中・実行中の要求もないと、アンロードされます。約1GB（GGUF のマッピング約600MB＋コンテキスト約400MB）を解放し、次の埋め込みで再ロードします（`memory-skills-hooks.md` 2644行、CHANGELOG v0.10.0節 371-373行）。

「[埋め込みの実行方式](#埋め込みの実行方式)」の「常時オン」は機能の有効化を指し、モデルがメモリに常駐し続けることを指しません。アンロード後の最初の埋め込みは、イベントループ上と `PRIORITY_BULK` の処理では待たずに `None` を返し、検索はキーワードに縮退します。それ以外の呼び出しは最大 30秒（`_COLD_LOAD_WAIT_SECS`）、再ロードを待ちます（`memory-skills-hooks.md` 2643行）。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.10.0節 371-373行（`fe6f5be`）。

### 新しいチャットの記憶参照が速くなった（v0.11.0・v0.11.1）

- **v0.11.0**: 新しいチャットの記憶参照は、セッション起動と並行して走ります（CHANGELOG v0.11.0節 190行）。仕様書は、ダッシュボードのターンが最初のメッセージの埋め込みをビルドの前に開始し（`embed_startup_query`）、ビルドが結果を読むか、実行中の推論に最大 `memory.startup_recall_timeout_secs`（既定 1.0秒、0〜10秒の範囲）合流すると記載しています。時間内に終わらないときは、task facts・episodes・lessons をキーワード順位にします。`0` を設定すると先行の埋め込みと先行の memory 読み取りを止めます（`memory-skills-hooks.md` 1563-1570行、`config.md` 3041行）
- **先行の memory 読み取り**: セッションを自分で起動するターンは、V1 の memory 読み取り（preferences・activity index・`[Memory activity]`）も先行して実行します（`prefetch_session_memory`）。ビルドは、入力が何も動いていない場合だけ結果を採用します（`memory-skills-hooks.md` 1570-1575行）
- **v0.11.1**: 記憶の読み取りが書き込みを待たなくなりました。CHANGELOG は、混んだメモリプールがターンを待たせず再試行できるエラーで終えること、他のプロセスがメモリ DB を閉じても書き込みログが残り最近のメモリが失われないこと、起動時の先行読み取りでメモリのインデックスが壊れないことも記載しています（CHANGELOG v0.11.1節 13-19行）。仕様書は、単純な読み取りが書き込み用の共有接続とロックを使わず、読み取り専用の接続プール（`ReaderPool`）から WAL モードの SQLite で同時に読むと記載しています。プールが無効な場合（init 前、close 後、WAL でないファイル）は共有接続を使います（`memory-skills-hooks.md` 812-830行）。「busy なプールで再試行できるエラーで終える」挙動に直接対応する仕様書の行は見つかりません

「[v0.8.0での変更](#v080での変更)」の「新しいセッションの初期注入」の記述（`inject_activity` で最初のターンに `[Memory activity]` が入る）は、そのまま成り立ちます。先行実行は注入の中身ではなく、注入までの速さを変えます。

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.11.0節 190行・v0.11.1節 13-19行（`fe6f5be`）。

### lesson 保存の通知と、重複時の勝者の表示（v0.11.0）

- **保存の通知**: エージェントが lesson を保存すると、チャットに「Lesson saved」または「Lesson updated」のカードが出て、Review lessons へのリンク（`/settings/overview?view=memory&focus=lessons`）が付きます（CHANGELOG v0.11.0節 99-101行、`learn-cron-dashboard.md` 200-217行）。カードが出るのは、保存結果がストアを変えた場合（`inserted`・`enriched`）で、MCP 経由の呼び出しが、ライブのチャット画面に結び付いたセッションから来たときだけです。重複（`deduped`）・変化なし・拒否では出ません
- **重複時の勝者**（仕様書だけで確認。CHANGELOG に説明なし）: `learn_add` が重複と判定した場合、結果に重複を勝ち取った lesson（`winner`、`winner_repo_scope`）が入ります（`memory-skills-hooks.md` 3567-3572行）
- **一覧 API の窓**（仕様書だけで確認）: `GET /api/lessons` は既定で直近50件を返します（`LESSON_LIST_LIMIT` = 50、上限 500。`learn-cron-dashboard.md` 196行）。これは一覧 API の窓で、注入する lesson 数の上限ではありません

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/learn-cron-dashboard.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.11.0節 99-101行（`fe6f5be`）。

### 仕様書だけで確認した consolidation の細部

次の項目は v0.11.1 タグの仕様書だけが記載しています。CHANGELOG の v0.10.0・v0.11.0・v0.11.1 節と公式ドキュメントに説明はありません（`docs/feature-map/`・`docs/decisions/` は根拠にしていません）。

- **抽出メタデータが不正な場合**: モデルが付けた抽出メタデータの未知のフィールド名は捨てて、既知のフィールドで fact を保存します。既知のフィールドの値が不正な fact は、その fact だけを飛ばします。パス全体を rollback するのは、ストレージ障害のときだけです（`memory-skills-hooks.md` 373-392行）
- **アイドル検出**: 統合する内容が残っていないキーは、トランスクリプトが変わるまで再走査しません（同 518行）
- **バックグラウンドの統合**: `mc-membg` プール（同時に2パス）で走ります（同 582-583行。v0.12.2 では 758-759行）。v0.12.0 以降の仕様書は、パスの本体を Gateway プロセスにつき1つずつ走らせると記載しています（「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」の「統合（consolidation）の変更」を参照）
- **`lesson.*` のキー**: semantic の項目として来た `lesson.*` のキーは、lessons の経路に移されます（同 3060行）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）

## v0.9.0での変更

v0.9.0 の CHANGELOG（v0.9.0節 125-127行）、公式 memory ページ（Page updated 2026-10-20）、v0.9.0 タグの仕様書で確認できる、メモリに関わる変更です。v0.8.0・v0.9.0 の CHANGELOG に「Before you upgrade」節はありません。

### 保存済みメモリの編集と復元

Settings → Overview の **Memory** カードで **Edit saved memories** を開くと、既定ストアのレコードエディタが開きます（v0.9.0 当時の記述。0.14.0 以降は **Settings → Memory** の **Memories** タブでレコードを選びます。公式 `features/memory/`（Page updated 2026-12-07）314行）。レコードを開くと、値・由来（provenance）・**Revision history** を読めます。

- **Restore an earlier version**: Revision history の中で、値が現在と異なる以前の承認済みバージョンに **Restore "…"** ボタンが出ます。押すと **Restore an earlier version** ダイアログが開き、**Now**（いまの値）と **After restoring**（復元後の値）の2列でプレビューします
- 確定すると、その値が **Restored version** と印の付いた新しいバージョンとして保存されます。以前のバージョンは履歴に残るため、復元そのものも元に戻せます

仕様書 `memory-skills-hooks.md` は、公式ページにない次の内容を記載しています（Memory V2 は同ファイル5行で「development-stage」と記載されており、本サイトは V2 を機能として扱いません）。

- 履歴として自動で保持される承認済みスナップショットは、V1 では1レコードあたり直近20件です。V2 の承認済みスナップショットと、どちらの版でも提案（proposal）には自動の保持上限がありません（6013-6015行）。保持から外れたスナップショットを指定した復元は 404 `memory_revision_missing` で拒否されます（6030-6037行）
- レコード一覧 API は `limit` を 1〜100 で受け付け（5987-5988行）、エディタは1ページ50件を描画します（1458行）。`refresh` は最大500件の識別子を解決します（5996行）。一括操作は、識別子の明示指定が最大500件、条件に一致するすべてを選ぶ場合は最大10,000件・32 MiB です（6054-6060行）

### 名前付きメモリストアの作成

`config.json` の `memory_stores` に宣言した名前付きストアのディレクトリは、初回利用時に作られません。ディレクトリが削除されたストアは、作り直すまで欠けたままです。作り直すには `kirocrew memory create-store <name>` を使います（CHANGELOG v0.9.0節 125-127行）。

- 成功すると `Created memory store '<name>' at <path>.` を出力します。ディレクトリが既に存在するときは、何も変更せずその旨を報告します
- 既定ストア（作成手順が不要）、`memory_stores` に宣言のない名前、crewmate のストア（crewmate の作成と同時に作られる）を指定すると、stderr に1行を出して終了コード 1 で拒否します

仕様書 `cli.md` 423行は、このコマンドの対象を「`memory_stores` に宣言した名前付きの V1 ストア」と記載し、V2 のメンバーストアは「メンバーと同時に用意される」ため拒否すると記載しています。`kirocrew memory` のほかの動詞（`list`・`search`・`show`・`stats`・`audit`・`export`・`migrate`・`backup`・`backups`・`restore`・`carve`・`retired`・`import`）は、公式 CLI リファレンス（Page updated 2026-10-20 の版。Page updated 2026-11-06 の版も同じ13個の動詞と `forget` を載せています。`.md` 312行）に載っています。コマンドの一覧は [04_reference/01_cli-commands.md](../04_reference/01_cli-commands.md) を参照してください。

### Crewmate のプライベートメモリ（Preview）

公式 agents ページ（Page updated 2026-10-20）は、Settings → Developer → Feature Previews → Crewmates を有効にした Preview 機能として、各 crewmate が表示名・プライベートメモリ・ワークスペース・agent template・既定モデル・任意のトリガーを持つと記載しています。仕様書は、新規の Crew Member の作成で V2 のメモリストアが1つ割り当てられ、V2 は development-stage であると記載しています（`memory-skills-hooks.md` 5行、`config.md` 410-417行）。V2 の内部仕様は本サイトでは扱いません。

> 呼称について: v0.8.0 の CHANGELOG は Preview を「the Crew Members preview」と呼び、v0.9.0 時点の公式 agents ページは同じ Preview を「Crewmates」と呼んでいます。本サイトは裁定せず、両方の呼称を示します。v0.11.0〜v0.11.2 の CHANGELOG と UI は「Mate」と表記し、v0.12.0 以降は「Bot」と表記します。公式 agents ページ（Page updated 2026-11-11）は「crewmate」「Mates (Preview)」のままです。詳細は「[v0.11.1での変更](#v0111での変更)」の「呼称: Mate」を参照してください。

### Auto-Improvement の書き込みルートは owner 限定

v0.9.0 の CHANGELOG は、すべての built-in App の書き込みルートがダッシュボードの owner だけを受け付けるようになったと記載しています（v0.9.0節 174-175行）。Auto-Improvement について、仕様書 `auto-improvement.md` は次のように記載しています。

- `/api/apps/auto-improvement/` のルートのうち17本は owner 限定で、owner でないダッシュボードのユーザーとアプリ token は 403 `owner_only` になります。許可された呼び出しは SEL に記録されます
- アプリを無効にすると、実行中の watcher とランも止まります（28-40行）

Auto-Improvement は既定で無効の built-in App です（[10_apps.md](10_apps.md)）。

### 仕様書だけに記載がある項目

次の項目は、公式ドキュメントと CHANGELOG（v0.8.0・v0.9.0）に記載がなく、v0.9.0 タグのリポジトリ仕様書だけが記載しています。v0.8.0 の仕様書には記載がありません。

- **`memory.inject_lessons_per_turn`（既定 `false`、既定オフ）**: 有効にすると、フォローアップのメッセージごとに、そのセッションにまだ見せていない一致 lesson を最大3件・lesson の行の合計が最大2,000文字（ヘッダとフッタは数えない）まで、`[Learned corrections — relevant to this message …]` として追加します。`memory.inject_lessons` が有効なことが前提で、Temporary のターンと最小コンテキストのターンには入りません（`memory-skills-hooks.md` 6130行、`config.md` 2713行）

**出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-10-20）
**出典**: <https://kiro.dev/docs/crew/capabilities/agents/>（Page updated 2026-10-20）、<https://kiro.dev/docs/crew/interfaces/cli-reference/>（Page updated 2026-10-20）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/cli.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/auto-improvement.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
出典: CHANGELOG.md v0.9.0節 125-127行・174-175行（`99e6253`）。

## v0.8.0での変更

v0.8.0 の CHANGELOG（v0.8.0節）、公式 memory ページ（Page updated 2026-10-20）、v0.9.0 タグの仕様書で確認できる変更です。

### メモリの書き込みと注入を切り替える設定

`config.json` の次の4キーで、Gateway が何を記録し、新しいターンに何を渡すかを切り替えられます（CHANGELOG v0.8.0節 364-370行、公式 memory ページ「Control memory writes and context」）。4つとも既定は `true` です。

| 設定 | `false` にしたときの効果 |
|------|----------------------|
| `memory.persistence_enabled` | 自動のメモリ書き込みと統合が止まります。保存済みのメモリや lesson も新しいセッションに加えません |
| `memory.inject_memory` | 保存済みメモリを新しいセッションのコンテキストから省きます |
| `memory.inject_lessons` | 学習した修正（`[Learned corrections]`）とユーザープロファイル（`[USER PROFILE]`）のブロックを省きます |
| `memory.inject_activity` | 最近のプロジェクト・履歴・タスク事実・過去のエピソードを省きます。`memory.inject_memory` が `false` のときは効果がありません |

- これらは Gateway 全体（プロセス全体）の設定で、1つの会話にだけ効く Persistent／Incognito／Temporary のセッションモードの代わりにはなりません。1つの会話にはセッションモードを使い、Gateway が全セッションの記憶の扱いを変えるべきときにこれらの設定を使います（公式 memory ページ）
- 仕様書は、これらの設定を `build_session_context()` の中で評価し、`memory` グループとの交差で決めると記載しています（`memory-skills-hooks.md` 288-310行）
- Developer Mode を有効にすると、コンテキストの内訳に **Facts recalled for this task** の行が加わります（CHANGELOG v0.8.0節 371-373行。公式 memory ページには記載がありません）

### 新しいセッションの初期注入（v0.7.0 の変更の更新）

`memory.inject_activity`（既定 `true`）が有効なとき、仕様書は、新しいセッションの最初のターンに、予算付きの `[Memory activity]` ブロックが加わると記載しています。ブロックの中身は、プロジェクト、日次履歴（14日分は全文、それ以降は要約と件数で180日目まで）、タスク事実、リクエストに関連するエピソードです（`memory-skills-hooks.md` 34-37行・132-137行・294-300行・1430-1440行・6128行）。`false` にすると、これらは `memory_recall` で取得する構成に戻り、起動時にクエリの埋め込みも行いません（同ファイル 1430-1440行）。公式 memory ページ（Page updated 2026-10-20）も `memory.inject_activity` を同じ意味で記載しています。v0.7.0〜v0.7.2 の仕様書にこのスイッチの記載はなく、v0.8.0 の仕様書に記載があります。v0.8.0 と v0.9.0 の CHANGELOG は、v0.7.0 の「初期注入が減った」記述を変更する旨を説明していません。

これにより、v0.7.x で公式 memory ページと仕様書の間にあった「新しいセッションの初期注入」の食い違いは、v0.9.0 の一次情報では解消しています（下記「[v0.7.0での変更](#v070での変更)」参照）。v0.11.1 の仕様書（`memory-skills-hooks.md` 37-40行・138-143行・1552-1562行）でも同じ内容を確認しており、解消の状態は変わっていません。

### 統合で抽出される lesson も `applies` を宣言する

v0.7.2 の仕様書は、統合（consolidation）で抽出された lesson は `applies` を持たないと記載していました。v0.8.0 以降の仕様書は、履歴統合の抽出プロンプトが抽出した項目ごとに同じ指示を持ち、正規化した区分を書き込み経路に渡すと記載します。値が空・綴りの誤りの場合は「unstated」として書かれ、破棄されません。タスクランナー自身の lesson 抽出（`source="task_runner"`）と、CLI の直接の `write_lesson` は、現在も区分を宣言せず、unstated のままです（`memory-skills-hooks.md` 3377行）。本内容は仕様書で確認したもので、CHANGELOG の v0.8.0節・v0.9.0節は説明していません。

### observe モードのバッファ設定

observe モードのバッファの既定（200件・1週間）は、`slack.observe_max_messages` と `slack.observe_ttl_hours` で設定します。仕様書 `channel-history.md` 48行は、observe チャネルの履歴を `<data-home>/history` の JSONL に追記し、起動時に読み込むと記載しています。observe 以外のモードは、下記「[チャネルごとの記録](#チャネルごとの記録)」の表のとおりです。本内容は仕様書で確認したもので、CHANGELOG は説明していません。

**出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-10-20）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/channel-history.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
出典: CHANGELOG.md v0.8.0節 364-373行（`99e6253`）。

## v0.7.0での変更

v0.7.0 の CHANGELOG と v0.7.2 タグのリポジトリ仕様書 `memory-skills-hooks.md` で確認できる、メモリと学習に関わる変更です。v0.7.x の CHANGELOG に「Before you upgrade」節はありません。

- **lesson が `applies` を宣言する**: 保存する lesson が「standing rule（常に従うルール）」か「past finding（過去の知見）」かを `applies`: `always` / `on_topic` で宣言します（CHANGELOG 422-425行）。仕様書（v0.9.0 の 3377行。v0.7.2 では 2782行）の記載は次のとおりです
  - 起動時の注入は2ブロックに分かれます。`always` は `[Learned corrections]`（`lessons` バジェット）、`on_topic` は `[Learned experience]`（別枠の `lesson_experience` バジェット、5%）に入ります。2つのバジェットは合算されず、モデルのウィンドウが広くても拡大しません
  - `applies` を持たない lesson（この項目ができる前に書かれたものすべてを含む）は「unstated」として扱われ、ルールのブロック（`[Learned corrections]`）に入ります。同じブロック内では `always` と明示された行が unstated の行より前に並びます
  - `applies` を指定できる書き込み経路は `learn_add` MCPツール・`POST /api/lessons`・そのルートを使う CLI です。v0.7.2 の仕様書では、統合（consolidation）で抽出された lesson は `applies` を持たず、ルールのブロックに入ると記載していました。v0.8.0 以降の仕様書は、統合の抽出も `applies` を宣言すると記載しています（「[v0.8.0での変更](#v080での変更)」参照）
  - `applies` は write-once です。区分を変えるには削除して追加し直します
  - リクエストがどの `on_topic` の lesson にも一致しないときは、`[Learned experience]` の中身を注入せず、保留した件数と `memory_recall`／`learn_list` を示す通知だけを表示します。バジェット超過で省いた lesson も件数付きで通知され、黙って省かれることはありません
- **新しいセッションの初期注入が減った（v0.7.0〜v0.7.2）**: 新しいセッションは日次履歴と古いプロジェクトノートを注入しなくなりました（CHANGELOG 476-477行）。v0.7.2 の仕様書（33-36行）は、最初のターンに安定した好みと該当するルールを保持し、それ以前の活動（日次履歴・プロジェクトノート・古いタスクの事実・エピソード）は `memory_recall` で明示的に取得すると記載し、これは Global V1 と named V1 にも適用されるとしています。起動時には最大1,800文字の activity index（プロジェクトの見出し／先頭エントリと、直近3日分の見出し／先頭行）が入ります（4584-4592行）。**v0.8.0 以降は既定が変わっています。** `memory.inject_activity`（既定 `true`）が有効なとき、最初のターンに日次履歴・プロジェクト・タスク事実・関連エピソードが予算付きの `[Memory activity]` ブロックとして入ります。activity index（最大1,800文字）は v0.9.0 の仕様書にも残っています（6139行）。詳細は「[v0.8.0での変更](#v080での変更)」を参照してください
- **参照バジェットの基準値**: リポジトリの基準値 `_CONTEXT_BUDGET_BASE` が固定 33,000文字になりました（v0.6.0以前は165,000文字）。公式 memory ページの記述（~55K tokens）との食い違いは「[6層メモリ](#6層メモリ)」の注記を参照してください

> ⚠️ **出典間で記述が食い違っています。本サイトは裁定しません。**
>
> - **公式 memory ページ**（Page updated 2026-10-20）: 「Injected as a distinct `[Learned corrections]` block」と、Lessons を1つのブロックとして説明しています
> - **v0.7.0 の CHANGELOG と v0.11.1 の `memory-skills-hooks.md`**: 上記のとおり、Lessons は `applies` によって2ブロックに分かれます（`memory-skills-hooks.md` 3670行。v0.9.0 では 3377行）
>
> v0.7.x にあった、新しいセッションの初期注入（Recent history を含むかどうか）の食い違いは、v0.8.0 の `memory.inject_activity` により、v0.9.0 の一次情報では解消しています（「[v0.8.0での変更](#v080での変更)」参照）。

> **注記**: `memory-skills-hooks.md` 5行（v0.7.2・v0.9.0・v0.11.1 のいずれも）は「Memory V2 is a development-stage replacement」（開発段階の置き換え）と記載していますが、公式 memory ページは Memory V2 を記載していません。本サイトは Memory V2 を機能として扱いません。

出典: CHANGELOG.md v0.7.0節 422-425行・476-477行（`c67c506`）。
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-10-04 / commit `c67c506` / 版 v0.7.2。`applies` の記載は 2026-10-25 / commit `99e6253` / 版 v0.9.0 の 3377行と、2026-11-01 / commit `fe6f5be` / 版 v0.11.1 の 3670行で再確認）
**出典**: <https://kiro.dev/docs/crew/features/memory/>（Page updated 2026-10-20）

## メモリ編集の保護（v0.3.0で追加）

**メモリの編集には「認識済みのセッション」が必要になりました。** 偽造されたキーで保存済みメモリを削除できる経路が閉じられています。

出典: CHANGELOG.md v0.3.0節 226行（`21584ea`）「**Memory edits require a recognised session**, closing a path where a forged key could delete stored memory」。セキュリティ全体の文脈は [09_security.md](09_security.md) を参照してください。

## チャネルごとの記録

同一のメモリストアはすべてのチャネルで共有されますが、記録の振る舞いはチャネルによって異なります（公式ページの表）。

| チャネル | 起動条件 | 履歴バッファ | メモリ統合 |
|---------|---------|-------------|-----------|
| DM | `always`（常時） | セッションベース（ACPネイティブ） | ✅ あり |
| グループチャネル | `mention`（メンション時） | 50メッセージ・5分TTL・メモリ内 | ✅ メンション時のみ |
| グループチャネル | `observe`（観察） | 200メッセージ・1週間TTL・ディスク永続 | ✅ メンション時のみ |
| グループチャネル | `off`（無効） | なし | ❌ なし |
| ダッシュボードタブ | 該当なし | セッションベース（ACPネイティブ） | ✅ あり |

**observe モードでのセキュリティ**: 認可されたユーザー（owner＋許可リスト）からのメッセージのみが記録されます。認可されていないメッセージはプロンプトインジェクションを防ぐため黙って破棄されます。

## 埋め込みの実行方式

**Memory と Knowledge Library は同じ埋め込み機構を共有します。**

Memory（本ページの6層メモリ）と [Knowledge Library](05_knowledge-library.md) は、vendored された `llama-cpp-python` による**常時オン・in-processの共有シングルトン埋め込み器**（`get_shared_embedder()`）を使います。（v0.12.2 までの記述。v0.13.0 以降は `ollama_http` も受理します）`memory.embedding_provider` は `llama_cpp` のみを受理し、legacy値 `"ollama"`／`"none"` も**強制的に `llama_cpp` にコアース**されます。外部デーモンは不要・設定で無効化できません。

公式ドキュメント `features/knowledge/` も「Knowledge items are embedded for semantic search using **the same in-process embedding runtime as Memory**」と明記しており、両者が同一機構を共有することを確認できます。Ollamaは、埋め込みモデルのCDNダウンロードが失敗した場合の**任意のフォールバック手段**（`ollama pull qwen3-embedding:0.6b` を手動実行）として`troubleshooting.md`に案内されているのみで、既定の実装ではありません。

> **リポジトリ内の記述の不整合は v0.6.0 で解消しました**。v0.4.1 時点では `docs/system-specs/modules/knowledge.md` に「Knowledge Library が `OllamaEmbedder`（`knowledge/embedder.py`）経由で Ollama に依存する」という上記と異なる記述が残っていましたが、**v0.6.0 では同ファイルが `InProcessEmbedder` —「in-process via the vendored llama-cpp runtime, no server and no HTTP hop」に更新され、`Ollama` の語が0件になりました**（`knowledge.md` 106行）。v0.9.0 の同ファイルでも `Ollama` の語は0件で、`InProcessEmbedder` は122行に記載されています。これで公式ドキュメントおよび `memory-skills-hooks.md`／`install.md`／`overview.md`／`config.md` と一致します。詳細は [05_knowledge-library.md](05_knowledge-library.md) を参照してください。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
> （参照: 2026-09-13 / commit `8575209` / 版 v0.6.0。v0.9.0 での再確認は 2026-10-25 / commit `99e6253` / 版 v0.9.0）

埋め込みモデルがまだダウンロード中／未取得の間は、メモリはキーワード・FTS検索に緩やかに縮退し、モデルが用意できた時点で自動的に埋め込みが有効になります（再起動不要）。

## Self-evolving（Auto-Improvement）

`auto-improvement.md` が定義する自己改善の仕組みです。**measurement-first**（まず測定してから改善する）の自己改善ループで、メトリクスを校正し既知の改善を検出できることを証明してから keep-or-revert を回し、決定論的なゲートとA/B測定を通った候補のみをドラフトPRにします。

設計原則: **「あらゆる判断は決定論的なPython、あらゆる提案はエージェント。エージェントは自分の成果を採点しない」**。opt-in の builtin App（`auto_improvement`。表示名「Auto-Improvement」）として提供されます。既定では無効です。詳細は [10_apps.md](10_apps.md) を参照してください。owner 限定のルートについては「[v0.9.0での変更](#v090での変更)」の「Auto-Improvement の書き込みルートは owner 限定」を参照してください。

## 未確認事項

- 公式 memory ページ（Page updated 2026-10-20）とリポジトリ `memory-skills-hooks.md`（v0.12.2）の間で、参照バジェットの基準値（~55K tokens と固定 33,000文字）と、Lessons の注入ブロック（1つと2つ）の記述が食い違っています。本サイトは裁定していません（「[6層メモリ](#6層メモリ)」「[v0.7.0での変更](#v070での変更)」参照）。このほかに、lesson のスコープとトピック重複の基準にも食い違いがあります（「[Lessons（学習した修正）](#lessons学習した修正)」参照）。いずれも v0.12.2 の一次情報で継続しています。lesson のスコープの食い違いは、公式 CLI リファレンスの記述が変わったため（Page updated 2026-11-06）、仕様書の内部の記述の間に残っています
- 「Lessons 最大50件」は、公式 memory ページだけの記載です。仕様書で50件が確認できたのは、インポートが寄与する lesson の最大50件（`memory-skills-hooks.md` 3783行）と、`GET /api/lessons` の一覧の窓（`learn-cron-dashboard.md` 267行）。行番号は v0.12.2 のものだけで、起動時に注入する lesson 数の上限としての根拠は一次情報で確認できません
- 公式 memory ページのキャップ値（Preferences 4,250文字など）と、リポジトリの各ブロックの割合（Preferences 2.6% など）の対応は、どちらの資料も文字数で対応表を載せておらず、確認できません。`context-management.md` は割合と定数名だけを記載しています
- 公式 memory ページの「Thread conversation history 45,000 chars (LLM-compressed)」と、仕様書のスレッド履歴の許容量（`memory-skills-hooks.md` 7217-7222行。v0.11.1 では 6602-6607行）は、別の数値です。両者の関係は一次情報で確認できないため、本サイトは裁定していません
- Memory V2 の挙動は、仕様書が development-stage と記載し（5行）、公式 memory ページが触れていません。一方、仕様書 `memory-skills-hooks.md` 1584行（v0.11.1 では 1371行）は、v0.10.0 の Meet Mate で作られる最初の Mate が専用の V2 ストアを持ち、Global メモリは使わないと記載しています。本サイトは V2 を機能として扱わず、この2つの記述の関係を一次情報から判定できません。扱いは人の判断を待っています
- V1 の `preferences.md`・`projects.md` を30メッセージごとに全面置換するという本ページの記述は、公式 memory ページの記述に合わせています。仕様書は「V1 legacy consolidation may replace the file」（`memory-skills-hooks.md` 184-185行）、「V1 legacy mode also updates `preferences.md` and `projects.md`」（435行）と、V1 の legacy モードに限定しています（v0.12.2 では 184-185行・446行）。どちらが既定かは、手元の一次情報では判定できません。この差は v0.9.0 の仕様書にもありました
- 「busy なメモリプールで、ターンを待たせず再試行できるエラーで終える」（CHANGELOG v0.11.1節 13-19行）に直接対応する仕様書の行は、v0.11.1 では見つかりませんでした。v0.12.2 の仕様書では再確認していません
- Bot（v0.12.0 で Mate から改称。公式 agents ページは「Mates (Preview)」「crewmate」）が Feature Preview かどうかは、出典間で記述が一致しません。CHANGELOG v0.12.0節 198行は Preview のスイッチなしで常に表示されると記載し、公式 agents ページ（Page updated 2026-11-11）は「In Kiro Crew 0.11, enable Settings → Developer → Feature Previews → Mates」、公式 bots ページ（Page updated 2026-11-11）46行は「Feature Previews → Crewmates」の導線を記載しています。本サイトは裁定していません。公式ページの呼称（bots・Mates・crewmate）の混在も同様です
- Kiro Memory（Preview・既定オフ）の導入版。公式 `features/memory/` 296行は 0.13.0 以降と書きますが、CHANGELOG に記述が無く、v0.13.x の仕様書は今回の置き場所に無いため未確認です。公式の「Kiro Agent card」と `docs/feature-map/README.md` 544行の「inside the KAS row's detail」が同じ画面を指すかも未確認です
- 仕様書 `memory-skills-hooks.md` 4040行（v0.11.1 では 3676行）は、lesson のランキングを評価するベンチ `lesson-recall` を記載しています。このベンチは公式 CLI リファレンスに載っていません。利用者向けのコマンドかどうかは確認できないため、本サイトは扱いません

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/features/memory/>
- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
- Knowledge Library: [05_knowledge-library.md](05_knowledge-library.md)
- 値の一覧: [04_reference/05_limits.md](../04_reference/05_limits.md)
