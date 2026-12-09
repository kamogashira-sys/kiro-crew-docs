# Knowledge Library

> **本ページは Kiro Crew（OSS）の仕様です。**

**出典**: <https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-11-18）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.14.1〜v0.14.3での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-10 / commit `1001019` / 版 v0.14.3）
**出典**（v0.12.0〜v0.12.2での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2）
**出典**（同上）: <https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-11-18）
**出典**（v0.11.1での変更。v0.10.0・v0.11.0 由来の内容を含む）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
**出典**（v0.9.0・v0.8.0での変更）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/config.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）
**出典**（v0.7.0での変更・エージェントの書き込み経路・SELイベント・タイムアウトの扱い）: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0。v0.7.0 当時の行番号は v0.7.2 / commit `c67c506`）
**出典**（v0.7.0での変更）: <https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-09-25）
**出典**（v0.14.0 での再検証・Ollama の埋め込み・`.msg`/`.pptx`/`.xlsx`・`knowledge.max_ingest_file_mb`）: <https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/CHANGELOG.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

---

## 📑 このページの内容

- [概要](#概要)
- [取り込みパイプライン](#取り込みパイプライン)
- [ハイブリッド検索](#ハイブリッド検索)
- [埋め込みは共有in-process機構](#埋め込みは共有in-process機構)
- [重複排除](#重複排除)
- [v0.14.1〜v0.14.3での変更](#v0141v0143での変更)
- [v0.13.0〜v0.14.0での変更](#v0130v0140での変更)
- [v0.12.0〜v0.12.2での変更](#v0120v0122での変更)
- [v0.11.1での変更](#v0111での変更)
- [v0.9.0での変更](#v090での変更)
- [v0.8.0での変更](#v080での変更)
- [v0.7.0での変更](#v070での変更)
- [v0.3.0での変更](#v030での変更)
- [未確認事項](#未確認事項)

---

## 概要

Knowledge Library は Kiro Crew 独自のパーソナルナレッジグラフです。ローカルの SQLite バックエンドのコーパスで、ドキュメント（フォルダ・アップロード・artifact・Web Page。公式ページは Web Page と記載し、`knowledge.md` 5行は v0.12.2 でも「fetched URLs」と記載しています）を取り込み、有界のLLMワーカープールでチャンク分割・エンティティ抽出を行い、`local_knowledge_search` MCP tool 経由でハイブリッド検索（FTS5キーワード＋グラフ探索＋任意のベクトル）をLLMに提供します。

**ローカルのソース（フォルダ・アップロード・artifact・Web Page）の取り込みと検索は、ホスト内で完結します。** 外部呼び出しは、抽出ワーカーのACP LLMターンと、許可リストにあるホストの Web Page を Gateway 自身が取得する通信（`url_fetch.py`）です（`knowledge.md` 5行。v0.11.1 までは「抽出／URL取得ワーカーのACP LLMターン」と記載していました）。埋め込みはMemoryと共有するin-process機構で行われ、外部エンドポイントを呼び出しません（詳細は下記「埋め込みは共有in-process機構」参照）。

v0.12.0 で加わった **Bedrock Knowledge Base ソース**は例外です。ローカルにアイテムを持たず、検索のたびに自分の AWS アカウントの Amazon Bedrock Knowledge Base を問い合わせます（従量課金、owner のみ追加可、`bedrock` extra が必要）。詳細は「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」を参照してください。

[04_memory-and-learning.md](04_memory-and-learning.md) の6層メモリとは**別の仕組み**です。公式ページも「automatic memory layers とは区別される、外部コンテンツのための厳選ドキュメントストア」と明記しています。ダッシュボードのサイドバーにある**組み込みサーフェス**であり、App Store の app ではありません。

## 取り込みパイプライン

```
files / uploads / artifacts / Web Page（Gateway が取得）
   → FileReader（読み込み＋テキスト抽出）
   → HeadingAwareChunker（チャンク分割）
   → エンティティ抽出（LLMワーカープール）
   → KnowledgeStore（SQLite: items / entities / graph, FTS5同期）
```

主なコンポーネント:

| コンポーネント | 役割 |
|--------------|------|
| `knowledge/chunker.py` | `HeadingAwareChunker` — テキスト/Markdown/コード/スライドのチャンク分割 |
| `knowledge/embedder.py` | `InProcessEmbedder` — vendored された llama-cpp ランタイムによるin-process埋め込み。**サーバもHTTPホップも介しません**（`knowledge.md` 123行。v0.11.1 では124行、v0.9.0 では122行、v0.6.0 では106行） |
| `knowledge/store.py` | `KnowledgeStore` — SQLiteスキーマ、items/entities/graph、FTS5同期 |
| `knowledge/retrieval.py` | `HybridRetriever` — FTS5＋グラフ＋ベクトル検索をRRFで融合 |
| `knowledge/ingestion.py` | `IngestionPipeline` — 読み込み→チャンク分割→抽出→保存のオーケストレーション |
| `knowledge/dedup.py` | ソース横断の重複排除 |

**エージェントによる書き込み経路（既定オフ）**: エージェントは `knowledge_add_document` MCPツールでドキュメントを追加できます。この経路は**既定で無効**で、`knowledge.auto_add_documents` で有効化します。追加されたドキュメントは「Auto-added」という名前の `agent://` ソースに集約されます。`knowledge.md` は「Nothing registers a file or folder on its own」と記載し、フォルダはユーザーが追加して確認したときだけライブラリに入るとしています（`knowledge.md` 314-318行「§2b」。v0.7.2 では214-234行）。artifact の自動取り込みは別の opt-in 設定です（「[v0.3.0での変更](#v030での変更)」参照）。

## ハイブリッド検索

FTS5（キーワード）＋グラフ探索＋任意のベクトル検索を **RRF**（Reciprocal Rank Fusion）で融合します。埋め込みが未取得の場合はベクトル検索の脚が縮退し、キーワード＋グラフのみで動作します。

`local_knowledge_search` MCP tool 経由でLLMに提供され、既定の `limit` は3件、`min_score = 0.012` 未満の結果は除外されます。出力は `redact_exfiltration_urls()` と `redact_credentials()` を通してから返され、呼び出しごとにSELの監査イベント（`success`／`no_results`／`not_configured`／`unknown_source`）が発生します。`unknown_source` は、存在しない `source_id` を指定したときに例外ではなく `knowledge_list_sources` を案内するメッセージを返す場合のイベントです（`knowledge.md` 504行。v0.7.2 では483-484行）。本サイトの従来の記述は3種のみを挙げていましたが、v0.6.0 の同ファイルにも4種が記載されています。

## 埋め込みは共有in-process機構

> **一次情報内の不整合は v0.6.0 で解消しました。**
>
> v0.6.0 の `docs/system-specs/modules/knowledge.md` は 106行で `InProcessEmbedder` を「embedding **in-process** via the vendored llama-cpp runtime, **no server and no HTTP hop**」と記述し、**同ファイル内に `Ollama` の語は1件も存在しません**（実測0件）。以下4箇所の記述と一致しました。
>
> - `docs/system-specs/modules/memory-skills-hooks.md`: `get_shared_embedder()` は「process-wide singleton, **shared by vector memory AND the knowledge library**」と明記。
> - `docs/guides/install.md`: `memory.embedding_provider` は `llama_cpp` のみを受理し、旧設定値は起動時に強制変換される。
> - `docs/architecture/overview.md`: 「Embeddings are always-on and in-process, computed by vendored llama-cpp-python … there is no external embedding daemon to install or configure」。
> - `config.md` の `KnowledgeConfig`: 「Embedding/retrieval settings live under MemoryConfig (shared via `create_embedder_from_config`)」。
>
> したがって **[04_memory-and-learning.md](04_memory-and-learning.md) の6層メモリと同じ、vendored `llama-cpp-python` による常時オン・in-processの共有シングルトン埋め込み器**（`get_shared_embedder()`）を使います。既定モデルは `qwen3-embedding:0.6b`（`knowledge.md` 149行。v0.6.0 では132行）で、**モデル名は `名前:タグ` 形式ですが、Ollamaサーバを介するわけではありません**。
>
> **経緯**: v0.4.1 時点では `knowledge.md` 104行が `OllamaEmbedder` —「local embedding via Ollama」と記述し（同ファイル内に `Ollama` が4件）、他の一次情報と食い違っていたため、本サイトは両方を記載していました。v0.6.0 で `knowledge.md` 側が更新され解消しています。
>
> **v0.9.0 での再確認**: v0.9.0 の `knowledge.md` でも `Ollama` の語は0件です。`InProcessEmbedder` は122行に記載されています。`config.md` の `KnowledgeConfig` は、埋め込みと検索の設定が `MemoryConfig` の下にあり、`create_embedder_from_config` で共有されると記載しています（2717-2719行）。
>
> **v0.11.1 での再確認**: v0.11.1 の `knowledge.md` でも `Ollama` の語は0件です。`InProcessEmbedder` は124行に、既定モデル `qwen3-embedding:0.6b` は216行に記載されています（再確認は 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）。
>
> **v0.12.2 での再確認**: v0.12.2 の `knowledge.md` でも `Ollama` の語は0件です。`InProcessEmbedder` は123行に、既定モデル `qwen3-embedding:0.6b` は220行に記載されています（再確認は 2026-11-17 / commit `b659923` / 版 v0.12.2）。
>
> **出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
> （参照: 2026-09-13 / commit `8575209` / 版 v0.6.0。v0.9.0 の再確認は 2026-10-25 / commit `99e6253` / 版 v0.9.0）

外部Ollamaデーモンへの依存が実際にない場合、埋め込みが未取得（モデルのバックグラウンドダウンロード中など）の間はベクトル検索の脚が縮退し、キーワード＋グラフのみで動作する点は変わりません。

| 項目 | 値 |
|------|-----|
| 埋め込みモデル（共有GGUF） | `qwen3-embedding-0.6b.gguf`（Q8_0 量子化、610MB。Memoryと共有。`memory-skills-hooks.md`の`ModelDownloadManager`が管理。保存先は `~/.kiro/crew/models/qwen3-embedding-0.6b.gguf`）。v0.9.0 以前の仕様書は、ダウンロードするファイル名を `qwen3-embedding-0.6b-q8_0.gguf` と記載しており、保存先のファイル名は当時から `qwen3-embedding-0.6b.gguf` でした。v0.11.1 の仕様書は `qwen3-embedding-0.6b.gguf`（Q8_0 quantized）と記載します（`memory-skills-hooks.md` 2981行・2983行） |
| リクエストごとのタイムアウト | 10秒（`knowledge.embed_timeout_secs` で上書き可）。v0.9.0 の `knowledge.md` 150行は、この値を「Retained for config compatibility」（設定の互換性のために残す）とし、in-process ランタイムにはこの値が制限するリクエスト単位の呼び出しがないと記載しています（v0.7.2 では135行、v0.6.0 の同ファイル133行は「Per-request embed timeout (s)」と記載） |
| チャンクオーバーラップ | 200 |
| ベクトルRRFの重み | 2.0 |

Knowledge Library の初回検索時には、共有embedderのバックグラウンドGGUFロードがまだ完了していない場合があります。ロードが完了する前は、プローブが即座に `None` を返すため、検索はキーワード＋グラフのみで数ミリ秒で応答します。

## 重複排除

「1つのドキュメント・複数の場所」の原則で管理されます。2つのソースが同じドキュメントを持つ場合、1つの保存済みコピーと `source_locations` 行で管理され、片方が消えても別のソースが保持していれば削除されません。完全一致（ハッシュ）の重複は取り込み時にゲートされ、あいまい一致（埋め込みベース）は事後の掃き掃除で処理されます。

## v0.14.1〜v0.14.3での変更

- **抽出できなかったファイルを1回だけ読み直します（v0.14.2）**: 障害で Knowledge がフォルダソースのファイルから何も抽出できなかった場合、Knowledge はそのファイルをもう1回読みます（CHANGELOG 0.14.2節 45行）。仕様書 `knowledge.md` 315行（v0.14.3 で追加）は、抽出の障害でエンティティも要約も無いまま `done` として保存されたファイルを、抽出プールのあるフォルダソースの走査で1回だけ読み直すと記述しています。対象は、すべての項目が `active`・要約もエンティティも無い・編集されていない（`created_at = updated_at`）・カットオフ時刻より前に作られたファイルだけで、編集・アーカイブ済みの項目を含むファイルは選ばれません。担当のコンポーネントは `knowledge/folder_extraction_backfill.py` です（`knowledge.md` 123行）。設定キーの追加はありません。公式 `features/knowledge/` にこの記述はありません（固定時点の `.md` は v0.14.0 対応時点と同じ内容です）

## v0.13.0〜v0.14.0での変更

- **埋め込み（S18）**: 既定は変わらず in-process（`llama_cpp`）です。`memory.embedding_provider` を `ollama_http`（v0.13.0 以降）にすると、Memory と Knowledge のテキストを Ollama サーバへ送ります（公式 `features/knowledge/` 164行、CHANGELOG 0.13.0節 363-365行）。本ページ冒頭の「埋め込みは外部エンドポイントを呼び出しません」は、既定の `llama_cpp` の場合の記述です。`knowledge.md` に Ollama の語は0件で、`InProcessEmbedder` は128行、`DEFAULT_MODEL` `qwen3-embedding:0.6b` は225行です。`docs/architecture/overview.md` 414-415行は「accepts only `llama_cpp`」と記述し、`install.md` 94-98行は2値を記述しています（出典間の食い違い。裁定しません）
- **取り込める形式（v0.13.0 以降）**: **Customize → Knowledge** は、保存済みの Outlook `.msg`・PowerPoint（`.pptx`）・Excel（`.xlsx`）を読みます（CHANGELOG 0.13.0節 366行、公式 `features/knowledge/` 103行）。下の「`.pptx` は取り込まれません」は v0.12.2 までの記述です。日付による並べ替え・期間の絞り込み、フォルダソースの ignore パターンの追加後の編集、Memory タブの Lessons カードの検索ボックスと各 lesson の Edit も加わりました
- **`knowledge.max_ingest_file_mb`**: `knowledge.md` 354行に「A document over `knowledge.max_ingest_file_mb` is refused as `status: error`」の記述があり、`learn-cron-dashboard.md` 6926-6927行にも記述があります。既定値（100.0。`0` で無制限）は公式 `features/knowledge/` 105・141行にあります。`knowledge.pool_idle_ttl_secs` は `knowledge.md` 666行（仕様書だけ）、`knowledge.embed_rate_limit`（既定 120）は公式 144行（公式だけ）で、片方にしか記述がない状態は継続しています

**出典**: <https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-11-18）、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
（参照: 2026-12-01 / commit `648afb5` / 版 v0.14.0）

## v0.12.0〜v0.12.2での変更

v0.12.0（CHANGELOG 日付 2026-11-05 / Release 公開日 2026-11-05）・v0.12.1（2026-11-09 / 2026-11-10）・v0.12.2（2026-11-11 / 2026-11-12）の CHANGELOG と、v0.12.2 タグの仕様書、公式 Knowledge ページ（Page updated 2026-11-09）で確認できる変更です。3つの版の CHANGELOG に「Before you upgrade」節はありません。公式ページの前回の取得時点（Page updated 2026-09-25）の本文は台帳に保存されていないため、下の公式ページの項目が 2026-09-25 の版にもあったかどうかは判断できません（「[未確認事項](#未確認事項)」参照）。

### Bedrock Knowledge Base ソース（v0.12.0）

既存の Amazon Bedrock Knowledge Base を、自分の AWS アカウントのまま検索時に問い合わせるソースです（CHANGELOG v0.12.0節 228行）。CHANGELOG は、各検索が AWS に課金されること、Gateway の owner だけが追加できること、省略可能な `bedrock` extra が必要なことを記載しています。

- **しくみ**: ソースはローカルにアイテムを持ちません。Knowledge Base が自分のインデックスと埋め込みを保持し、Crew は検索時に問い合わせて、ローカルの結果と順位で統合します。結果は、Knowledge Base が元の文書のリンクを記録していればそのリンクを示します（公式 Knowledge ページ 57-59行、`knowledge.md` 680-690行）
- **必要なもの**: boto3（`pip install 'boto3>=1.34,<2'`）を Kiro Crew の環境に入れること、標準の資格情報チェーンで解決できる AWS の認証情報、ダッシュボードの owner であること。Crew は秘密情報を保存せず、ソースが持つのは Knowledge Base の ID・リージョン・プロファイル名だけです（公式ページ 61-65行）
- **追加手順**: Sources → Add Source → Bedrock Knowledge Base で、Knowledge Base ID（10文字の ID または ARN。1ソースにつき最大10件）・AWS リージョン・AWS プロファイル（省略可）を入力します。最初のリクエストの前に、サービス・プロファイルが解決する AWS アカウント・リージョン・「検索1回につき Knowledge Base ごとに Bedrock Retrieve を1回呼び、課金される」という注意を示す「Confirm AWS usage before the first request」のカードが出て、**Confirm and enable** を押すまでリクエストは送られません。確認はプロファイルとリージョンに記録され、プロファイルが別のアカウントに解決されると取り消されます。追加時には Knowledge Base ごとに1回アクセスを確認し（課金対象）、存在しない Knowledge Base・誤ったリージョン・権限不足を追加時に拒否します（公式ページ 67-78行）
- **制限**: 1つの Gateway の Bedrock ソースはすべて1組のプロファイルとリージョンを共有します（別の組を追加すると拒否されます）。Bedrock ソースは最大64件、1ソースにつき Knowledge Base は最大10件です。検索で遠隔の脚に与えられる時間は約5秒で、Bedrock が遅い・到達できないときは、ローカルの結果だけを返します。namespace に絞った検索はローカルのままで、ソースに絞った検索はそのソースだけを問い合わせます（公式ページ 80-85行）
- **削除**: 登録を外すだけで、ローカルには何も保存されておらず、Knowledge Base 自体には触れません。Sources の一覧には **Live** のバッジが付きます（公式ページ 87行）
- **v0.12.2 の修正**: Bedrock の Knowledge Base は、上限に対して ID ごとに1回だけ数えられます（CHANGELOG v0.12.2節 35行）

### Web Page ソース（v0.12.0）と `knowledge.doc_ingest_hosts`

- Web Page ソースは Gateway 自身が1回取得します。エージェントは介さず、ワーカーが取得することもありません。テキストを、リンクと取得時刻とともにソースの行に保存し、Sync を押すともう一度取得します（公式ページ 41-45行、`knowledge.md` 19-22行・564-606行）
- 取得されるのは `knowledge.doc_ingest_hosts`（既定 `[]` = 何も取得しない）に完全一致のホスト名を入れたホストだけです（`example.com` は `docs.example.com` を含みません）。公式ページの設定例は `kirocrew config set knowledge.doc_ingest_hosts '["example.com"]'` です
- `https://` の既定ポートのみ、ホストが公開アドレスに解決されること、別ホストへのリダイレクトは拒否されることが条件です。許可リストにないホストのソースは、追加時と同期時に拒否されます（公式ページ 45-51行、`knowledge.md` 564-606行）
- `knowledge.auto_add_documents` でエージェントが追加する内容は、エージェント自身のツールが承認の下で取得するため、`doc_ingest_hosts` の対象ではありません（公式ページ 53-55行）
- Web Page ソースは v0.12.0 の仕様書で確認しました。キー `knowledge.doc_ingest_hosts`（既定 `[]` = 何も取得しない）は v0.11.1 の仕様書（`knowledge.md` 435行、`platform-context.md` 1477行）にも記載があり、公式 Knowledge ページ（Page updated 2026-11-09）の設定表が載せています。v0.12.0〜v0.12.2 の CHANGELOG に Web Page ソースの説明は見つかりません

### フォルダソースは常に明示的に追加する

公式ページは、フォルダを追加し、見つかった対応ファイルの数を確認して **Start Scanning** で確定するまで、Crew は何もスキャンしないと記載しています。古い版が自動登録したフォルダは **Awaiting confirmation** のまま保留され、確認するまで再スキャンされません。確認したフォルダは再帰的にスキャンされ、約5分ごとの走査で新しいファイルが取り込まれます（公式ページ 33-39行）。この記述は、仕様書 `knowledge.md` 318行の「Nothing registers a file or folder on its own」と整合します。

### 公式ページの設定表（Page updated 2026-11-09）

| キー | 既定 | 内容 |
|------|------|------|
| `knowledge.doc_ingest_hosts` | `[]` | Web Page ソースが取得できる完全一致のホスト名。空なら何も取得しない |
| `knowledge.max_ingest_file_mb` | `100.0` | 1ファイルのサイズ上限。`0` で無制限 |
| `knowledge.folder_ingest_chunk_budget` | `300` | 手動で追加したフォルダが1回の走査で取り込めるチャンク数。ソースごとの `chunk_budget` が優先 |
| `knowledge.sweep_chunk_budget` | `500` | 全ソースで1回の走査に取り込むチャンク数 |
| `knowledge.embed_rate_limit` | `120` | 全ソース合計の、1分あたりの埋め込み生成数 |
| `knowledge.dedup_every_n_sweeps` | `12` | N回の走査ごとに完全な重複排除を実行。`0` で無効 |
| `knowledge.extraction_pool_size` | `3` | 抽出の LLM ワーカー数（1〜10）。即時に反映 |
| `knowledge.extraction_effort` | `""` | 抽出プールの推論 effort（`low`〜`max`）。空は `high`。再起動が必要 |
| `power.on_battery` | `"normal"` | `reduced` はバッテリー駆動中の1回の走査の予算を4分の1にし、`paused` は AC 電源に戻るまで待つ。Linux と Windows で読み取り |

`knowledge.auto_ingest_artifacts`・`knowledge.auto_ingest_artifact_kinds`・`knowledge.auto_add_documents` も同じ表に載っています（既定は `false`・`["markdown", "text", "html", "json"]`・`false`）。`power.on_battery` は v0.12.0 の仕様書でも確認しました（`knowledge.md` 481行付近）。設定値の一覧は [04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md) を参照してください。

### Knowledge ページと検索の説明（公式ページ）

- **Knowledge ページ**: Customize → Knowledge（Knowledge & instructions のグループ）にあり、Sources と Settings の2つのタブがあります。ソースの状態は Active・Paused・Up to date・Error・Awaiting confirmation です。Add Source はローカルのファイルまたはフォルダ・Web Page・Bedrock Knowledge Base の3種を提示します。インデックス作成は、各ソースの大きさに比例して Kiro のリクエストを使い、Sources タブには完了までに必要な見積もりリクエスト数が出ます（公式ページ 22-31行）
- **検索の縮退順序**: Full（埋め込みあり）→ Keyword and graph（埋め込みなし）→ Keyword only（グラフの脚が一致するエンティティを見つけない）の順に、定義された順序で縮退します。埋め込みモデルが使えないときは、結果のヘッダに、キーワードの結果だけを使ったと表示されます。Bedrock Knowledge Base を登録すると、順位で統合される第4の遠隔の脚が加わります（公式ページ 89-99行）
- **取り込みの扱い**: 拡張子のないファイルはプレーンテキストとして取り込まれますが、ファイルピッカーには出ないため、ドラッグ＆ドロップで追加します。`.pptx` は取り込まれません（v0.12.2 までの記述。v0.13.0 以降は読めます）。無視されたファイル・予算を超えたファイル・読み込みに失敗したファイルは成功として数えず、Sources タブの **Show which files failed** で確認できます（公式ページ 29行・103-105行）
- **終了コード**: `kirocrew knowledge stats` と `kirocrew knowledge dedup` は、失敗時に非ゼロで終了します（公式ページ 118-127行、CHANGELOG v0.12.0節 305行）

### 仕様書で確認した変更

- **URL 取得ワーカーはなくなりました**（v0.12.0 の仕様書で確認）: `knowledge.md` 19-22行は、取り込みが1つの長寿命のワーカープール（抽出用）を使い、ワーカーが URL を取得することはないと記載しています。48行は `knowledge.extraction_pool_size` が auto_research のプールの大きさを変えないと記載し、v0.11.1 の 49行にあった「fetch or」の語がなくなっています。121行は `knowledge/url_fetch.py` の `fetch_page()` を載せています
- **ベクトル検索のキャッシュの無効化**: 「[v0.11.1での変更](#v0111での変更)」の「検索の速度とバックグラウンド処理」を参照してください（`knowledge.md` 654行。仕様書だけで確認）
- **フォルダのスキャンで読めなかったファイル**（v0.12.2）: スキャンが一覧にも `stat` にもできなかったファイルは、削除済みとは扱われません。CHANGELOG v0.12.2節 35行「A knowledge folder keeps a file its scan could not see」が対応します（`knowledge.md` 296行）
- **変更検知の include record**: AsciiDoc の include の変更検知の記述は、v0.12.2 の 295-297行に移っています。296行のアーカイブ判定の注記は上の項目のとおりです
- **埋め込みの速度制限**: CHANGELOG v0.12.2節 35行は、埋め込みの速度制限がトークンごとに1つの待機者を通すと記載しています。仕様書での裏付けは確認していません

**出典**: <https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-11-09）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
（参照: 2026-11-17 / commit `b659923` / 版 v0.12.2。導入版の確認は v0.12.0 = `f315771` のタグ）
出典: CHANGELOG.md v0.12.0節 228行・305行、v0.12.2節 35行（`b659923`）。

## v0.11.1での変更

v0.10.0・v0.11.0・v0.11.1 の CHANGELOG と、v0.11.1 タグの仕様書で確認できる変更です。項目ごとに由来する版を示します。公式 Knowledge ページは、v0.11.1 の取得時点（Page updated 2026-09-25）では v0.9.0 時点から変わっていませんでした。Page updated 2026-11-09 の版は v0.12 の項目を載せています（「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」参照）。3つの版の CHANGELOG に「Before you upgrade」節はありません。

### すべての `/api/knowledge` ルートで owner を確認する（v0.11.0）

v0.9.0 時点の本ページは、owner の確認を変更系ルート17本としていました（下記「[v0.9.0での変更](#v090での変更)」）。v0.11.1 の仕様書は、変更系17本に加えて**読み取り19本**も `_require_knowledge_owner` を通ると記載しています（`knowledge.md` 645-655行）。読み取りの内訳は、アイテム、アイテム本文とエクスポート、エンティティ、グラフ、ソース、ソースのファイル、件数、統計、設定、ジョブ、埋め込み状態、`search-for-context`、ライブラリ全体の `export` です。

- ダッシュボードのユーザーからの呼び出しは、ダッシュボードの owner でなければなりません。Telegram・Teams・Webex の許可リスト経由のリンクなど、owner でないダッシュボードのセッションは 403 `owner_only` になります
- アプリ token（マニフェストが宣言したパスに制限）と、`X-Internal-Secret` を持つ loopback の呼び出しは、この確認を通り、それぞれ既存の制御の下に置かれます。この点は v0.9.0 から変わっていません
- v0.11.0 の CHANGELOG の「Security and access」は、owner の確認がセッション履歴・Knowledge の読み取り・タスク操作に広がったと記載しています（CHANGELOG v0.11.0節 222行）

### 取り込み対象の拡張（仕様書だけで確認）

次の項目は、v0.11.1 の仕様書にあり、CHANGELOG の v0.10.0・v0.11.0・v0.11.1 節に説明がありません（`docs/feature-map/`・`docs/decisions/` は根拠にしていません）。

- **拡張子**: フォルダのスキャン対象に `.php` と `.phtml` が加わりました（`knowledge.md` 233行）
- **AsciiDoc の include**: `.adoc`／`.asciidoc` の `include::target[attrs]` を展開し、含まれた内容を、含む側のドキュメントとして索引します。展開できるのは、同じソースのスキャンが選んだファイルだけで、`.kiroignore`・`ignore_patterns`・機微パスの除外などの規則が、含まれる側にも効きます（`knowledge.md` 258行）。「[v0.8.0での変更](#v080での変更)」の AsciiDoc の記述（`.adoc` と `.asciidoc` を読む）は、include の展開を述べていません
- **変更検知**: 更新時刻が同じで、保存済みのバイトハッシュが空でないときだけ `last_seen` を更新します。include の対象が変わった includer も再取り込みします（`knowledge.md` 290-292行）

### Auto-added ソースは Sync できない（仕様書だけで確認）

「Auto-added」（`agent://`）ソースには、同期する対象がありません。`POST /api/knowledge/sources/{id}/sync` は 409 `source_not_syncable` を返し、行の状態は変わりません。`GET /api/knowledge/sources` の各行に `syncable` フラグ（この行だけ false）が付き、一覧の行は「manual」の代わりに「added by agent」と表示します（`knowledge.md` 336-346行）。CHANGELOG に説明はありません。

### 壊れたライブラリファイルでも Gateway が起動する（仕様書だけで確認）

Gateway は `KnowledgeStore.open_recovering` でストアを開きます。SQLite がファイル自体の破損を報告したとき（`file is not a database`、`database disk image is malformed`）は、ファイルと `-journal`／`-wal`／`-shm` を `knowledge.db.corrupt-<utc>...` に改名して保全し、空のライブラリで起動します。ダッシュボードの通知フィードに、Knowledge Library へのリンク付きで知らせます。ソースは再登録が必要です。エージェントが `knowledge_add_document` で追加した文書は、保全したコピーにだけ残ります。ロック中・busy・読み取り専用・容量不足は破損として扱いません（`knowledge.md` 607行）。CHANGELOG に説明はありません。

### 検索の速度とバックグラウンド処理（v0.10.0・v0.11.0・v0.11.1）

- **v0.10.0**: Knowledge 検索の応答が約5分の1の時間になりました（CHANGELOG v0.10.0節 374行）
- **v0.11.0**: 初回（cold）の検索が1回のスコアリングを共有します（CHANGELOG v0.11.0節 190-193行）
- **仕様書の記述**: ベクトルの脚は、float32 の行列とノルムのキャッシュ（`_cached_matrix`）でスコアします。キャッシュは、DB と `-wal` の更新時刻・サイズ・WAL ヘッダの salt が一致する間だけ有効で、最大2エントリ・合計 512 MiB です（`knowledge.md` 572行）。CHANGELOG はこのキャッシュを説明していません。v0.12.2 の仕様書は無効化の判定を、ストアの `vector_generation()` の値が一致する間だけ有効、に書き換えています（654行。`items` と `source_locations` のトリガーが値を更新し、他のテーブルへの書き込みはキャッシュを保ちます。最大2エントリ・512 MiB は同じ）。仕様書だけで確認したもので、CHANGELOG に説明はありません
- **v0.11.1**: Knowledge の取り込み、live crew log、サブエージェントのイベントといったバックグラウンド処理が、黙って止まらず最後まで走るようになりました（CHANGELOG v0.11.1節 35-37行）

**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>、<https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/memory-skills-hooks.md>
（参照: 2026-11-01 / commit `fe6f5be` / 版 v0.11.1）
出典: CHANGELOG.md v0.10.0節 374行・v0.11.0節 190-193行・222行・v0.11.1節 35-37行（`fe6f5be`）。

## v0.9.0での変更

v0.9.0 の CHANGELOG（v0.9.0節）は Knowledge Library の変更を説明していません。公式 Knowledge ページは、v0.9.0 の取得時点（Page updated 2026-09-25）では v0.7.2 時点から変わっていませんでした。次の項目は、本内容が v0.9.0 タグの仕様書で確認したもので、CHANGELOG/Release 本文は説明していません。次のうち、`knowledge.extraction_effort`・ダッシュボードの設定コントロール・`knowledge.pool_idle_ttl_secs`・ベクトル検索不可時の注記・変更系ルートの owner 確認は、v0.8.0 タグの仕様書に記載がなく、v0.9.0 タグで確認したものです。`knowledge.extraction_pool_size` と、抽出の effort が `agent.role_efforts.background` から独立しているという方針（v0.8.0 では `high` 固定）は、v0.8.0 タグの仕様書（`knowledge.md` 19-27行）にも記載があります。いずれも公式ドキュメントには記載がありません。

### 抽出の effort とワーカープール

- **`knowledge.extraction_effort`**: エンティティ抽出ワーカーの推論 effort を選びます。未設定・空文字・無効な値は、従来どおり `high`（`DEFAULT_EXTRACTION_EFFORT`）です。この値は `agent.role_efforts.background` とは独立しています（独立の方針は v0.8.0 タグの仕様書にもあり、そこでは `high` 固定でした。v0.9.0 でキーによる選択になりました）。URL 取得プール（ワーカー1つ）は effort を明示せず、プロバイダの既定のままです（`knowledge.md` 17-49行）。v0.12.0 で URL 取得プールはなくなりました。v0.12.2 の仕様書は、ワーカーが URL を取得することはなく、Web Page ソースは Gateway 自身が取得すると記載しています（19-22行・48行）
- **ダッシュボードからの変更**: Knowledge タブの設定で、モデル・extraction effort・プールサイズを変更できます。effort の変更はワーカーの再起動で反映され、プールサイズは次のアイドル境界で反映されます（`knowledge.md` 17-49行）。`config.md` 2534-2545行は、`knowledge.extraction_effort` を、再起動が必要なキーの一覧（`requires_restart()` から生成）に載せています
- **`knowledge.extraction_pool_size`**（v0.8.0 タグの仕様書にも記載あり）: 抽出プールだけの大きさを決めます。URL 取得プールと auto_research のプールは変わりません。仕様書の定数表は、プールのワーカー数の既定値（`DEFAULT_POOL_SIZE`）を3としています（`knowledge.md` 138行）。v0.9.0 の取得時点では、`knowledge.extraction_pool_size` 自体の既定値を明記した行を確認できませんでしたが、v0.11.1 の仕様書 531行（v0.12.2 では 609行）に「default `DEFAULT_POOL_SIZE` = 3」の記載があり、公式 Knowledge ページ（Page updated 2026-11-09）の設定表も `3` と記載しています
- **`knowledge.pool_idle_ttl_secs`**（既定 300秒、`0` で無効）: ワーカーが1つも使われない状態がこの秒数続くと、プールをゼロまで縮小し、次の取得で再び起動します。設定の書き込みは `reconfigure()` を通じて稼働中のプールに届き、新しい TTL はすぐに、新しいプールサイズは次のアイドル境界で反映されます（`knowledge.md` 426行）

### 検索の出力と権限

- **ベクトル検索が使えないとき**: `local_knowledge_search` の出力は、結果なしのメッセージも含めて末尾に ` (vector path unavailable; keyword results only)` が付きます。埋め込み器が使えないという判定はキャッシュされ、`NEGATIVE_CACHE_TTL`（300秒）の後に再確認されます（`knowledge.md` 505行）
- **変更系ルートの owner 確認**（v0.11.0 以降は読み取りを含む全ルートに広がりました。「[v0.11.1での変更](#v0111での変更)」参照）: `/api/knowledge` の変更系ルート17本は、呼び出しがダッシュボードのユーザーからのときに、ダッシュボードの owner であることを確認します。それ以外の呼び出し元（アプリ token、`X-Internal-Secret` を持つ loopback の呼び出し）はこの確認を通り、それぞれ既存の制御（アプリ token はマニフェストで宣言したパスへの制限）の下に置かれます（`knowledge.md` 519-524行）

出典: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.8.0での変更

v0.8.0 の CHANGELOG（v0.8.0節）と v0.9.0 タグの仕様書で確認できる、取り込みの変更です。公式 Knowledge ページ（Page updated 2026-09-25 の版）には記載がありません。

- **AsciiDoc が取り込み対象に加わった**: `.adoc` と `.asciidoc` を読みます。`.asc` は PGP armor の拡張子でもあるため除外されています（CHANGELOG v0.8.0節 577-578行、`knowledge.md` 164-170行）
- **Word 文書の表**: Word 文書（`.docx`）は本文に加えて、表のセル、入れ子の表、content-control の包みの中身を文書順に取り込みます。表のセルにだけ書かれた事実も検索で見つかります（CHANGELOG v0.8.0節 578行、`knowledge.md` 188行）
- **PDF の読み取り**: PDF は、メモリ（`RLIMIT_AS` 1 GiB）と CPU 時間（`RLIMIT_CPU` 60秒）を制限した子プロセス（`kiro_crew.pdf_extract`）で読みます。文字数・ページ数・実時間に上限があり、上限で切り詰めたときは `truncated: True` になります（`knowledge.md` 179-183行）
- **PDF が検索できない不具合の修正**: CHANGELOG v0.8.0節は、ファイルブラウザと Knowledge の取り込みの両方で PDF が再び検索できるようになったと記載しています（636-637行）。また Linux では、Gateway 自身のメモリが1 GB を超えたことがあると、抽出ワーカーの watchdog が Gateway のピーク値を測っていたため、すべての PDF が読めなくなっていました。これも修正されています（640-642行）

出典: CHANGELOG.md v0.8.0節 577-578行・636-642行（`99e6253`）。
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.7.0での変更

v0.7.0 の CHANGELOG と公式 Knowledge ページ（Page updated 2026-09-25）で確認できる変更です。

- **コードの対応拡張子が4言語増えた**: フォルダのスキャンが、これまでスキップしていた **C#（`.cs`）・Kotlin（`.kt`・`.kts`）・Swift（`.swift`）・Scala（`.scala`）** を取り込むようになりました（CHANGELOG 263-264行／公式ページ「Code and document coverage」「Crew 0.7 adds …」）。公式ページは、無視されたファイル・設定したバジェットを超えたファイル・読み込みに失敗したファイルを、成功として数えずに報告すると記載しています
- **検索をソース／namespace に絞れる**: `local_knowledge_search` を1つのソースまたは namespace にスコープできます。公式ページは、識別子を推測せず先にソース一覧で安定した識別子を確認するよう案内し、スコープはキーワードとベクトルの起点の結果を絞るもので、グラフ探索はソースをまたぐ関係を引き続き使えると記載しています（公式ページ／CHANGELOG 265行は「scoped to one namespace」と記載）。仕様書では `source_id` 引数がこれにあたり、ソースの一覧と `source_id` は `knowledge_list_sources` ツールで得られます（`knowledge.md` 506-507行。v0.7.2 では484-485行）
- **ライブラリ統計 `kirocrew knowledge stats`**: マイグレーションや修復を実行せずに、ライブラリのソース数・ドキュメント数・アイテム数とソースごとの件数を表示します。`--json` でJSON出力になります（公式ページ「Library statistics」／CHANGELOG 265-267行）。仕様書は読み取り専用であることを境界として明記し、flush・rebuild・repair・reindex のコマンドは並べていません（`knowledge.md` 508行・561-620行。v0.7.2 では532-580行）
- **検索結果が `limit` より1件多くなることがある**: キーワード検索で1位の結果は切り捨てから保護されるため、`local_knowledge_search` は `limit + 1` 件を返すことがあり、ツール側で切り詰め直しません（`knowledge.md` 504行。v0.7.2 では483行）
- **埋め込みのタイムアウト設定の扱い**: 上記「[埋め込みは共有in-process機構](#埋め込みは共有in-process機構)」の表のとおり、`knowledge.embed_timeout_secs` は設定の互換性のために残す値と記載されるようになりました（`knowledge.md` 150行。v0.7.2 では135行）

> 「検索結果が `limit` より1件多くなることがある」「埋め込みのタイムアウト設定の扱い」の2項目: 本内容は v0.7.2 タグの仕様書で確認したもので、CHANGELOG/Release 本文（「A small fix.」）は説明していません。

出典: CHANGELOG.md v0.7.0節 263-267行（`c67c506`）。
**出典**: <https://kiro.dev/docs/crew/features/knowledge/>（Page updated 2026-09-25）
**出典**: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
（参照: 2026-10-25 / commit `99e6253` / 版 v0.9.0）

## v0.3.0での変更

### 自動取り込みがopt-in（既定オフ）になった

**Knowledge の自動取り込み（auto-ingest）は既定で無効になりました。** 新規インストールは、ユーザーが明示的に有効化するまで**何も取り込まず、抽出にコストを一切かけません**。設定キーは `knowledge.auto_ingest_artifacts` です（[04_reference/02_configuration-keys.md](../04_reference/02_configuration-keys.md)参照）。

出典: CHANGELOG.md v0.3.0節 24行（`21584ea`）「**Knowledge auto-ingest is opt-in.** A fresh install ingests nothing, and spends nothing on extraction, until you switch it on」。`src/kiro_crew/knowledge/artifact_ingest.py` のdocstringにも「Off by default, opt in with ...」と記載されています。

### 支出に上限が設けられた

Knowledge Libraryの支出（LLM抽出のコスト）が境界づけられました。CHANGELOG（202行）が挙げるのは以下です。

- **sweep budget**（掃き掃除の予算）
- **per-source rate limits and caps**（ソース単位のレート制限と上限）
- **設定可能な抽出モデル**
- **ソース単位のコストの可視化**
- **抽出に失敗したファイルの表示**
- 受け付ける形式に **JSON Lines・NDJSON・Org Mode** が追加

あわせて **lessons が関連度で浮上する**ようになりました（199行）。ライブラリが大きくなっても、該当する古い修正がコンテキストから減衰して消えることがなくなり、lesson は「not this」句を独立したフィールドとして保持します（lessonsの仕組みは [04_memory-and-learning.md](04_memory-and-learning.md) を参照）。

## 未確認事項

- `knowledge.pool_idle_ttl_secs`（既定 300、`0` で無効）は、公式 Knowledge ページ（v0.12.2 の固定時点は Page updated 2026-11-09。v0.14.0・v0.14.3 の固定時点の 2026-11-18 の版にも `pool_idle_ttl` の語はありません）と CHANGELOG（v0.8.0〜v0.12.2）に記載がなく、仕様書だけが記載しています（v0.12.2 の `knowledge.md` 627行）。`knowledge.extraction_pool_size`（既定 3、1..10）と `knowledge.extraction_effort`（既定は空で、空は `high` として扱われる。再起動が必要）は、公式ページの設定表と仕様書（`knowledge.md` 609行・17-30行）が一致しています。以前この項目に書いていた「`knowledge.extraction_pool_size` の既定値は仕様書で確認できません」は、v0.11.1 の仕様書 531行にも記載があり、成り立っていませんでした
- `knowledge.max_ingest_file_mb`・`knowledge.embed_rate_limit` は、公式 Knowledge ページ（Page updated 2026-11-09 の版。2026-11-18 の版でも同じ項目を確認）の設定表に載っています。v0.14.0 の `knowledge.md` 354行には記載があります（旧記述: `knowledge.md` には記載が見つかりません）（`learn-cron-dashboard.md` 5820行ほかに `knowledge.max_ingest_file_mb` の語があります）。本サイトは公式ページの記述だけを根拠に書いています
- 公式 Knowledge ページの Page updated 2026-09-25 の版の本文は台帳に保存されていないため、2026-11-09 の版との差分は取れません。「[v0.12.0〜v0.12.2での変更](#v0120v0122での変更)」の公式ページの項目が、2026-09-25 の版にもあったかどうかは判断できません

## 関連リンク

- 公式: <https://kiro.dev/docs/crew/features/knowledge/>
- リポジトリ: <https://github.com/kirodotdev/KiroCrew/blob/main/docs/system-specs/modules/knowledge.md>
- メモリシステム: [04_memory-and-learning.md](04_memory-and-learning.md)
- MCPツール一覧: [04_reference/04_mcp-tools.md](../04_reference/04_mcp-tools.md)
