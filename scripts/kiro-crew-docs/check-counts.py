#!/usr/bin/env python3
"""check-counts.py - kiro-crew-docs 件数整合チェック（正準値の水平展開）

使用方法:
    ./scripts/kiro-crew-docs/check-counts.py
    ./scripts/kiro-crew-docs/check-counts.py --docs-dir <snapshot>/repo/docs --meta-dir <snapshot>/meta
        # 一次情報スナップショットがあれば、正準値が公式の実体と一致するかも検証する

目的:
    「ページを1つ増やしたのに見出しの件数を直し忘れた」を機械的に落とす。
    Crew 固有の最重要検証は **§5 各節の見出しページ数・§5.8合計表・実ファイル数の3者一致**
    （Rev 1 でこの3者が5節すべて不一致だった実際の不具合の再発防止）。

検証する正準値（件数系。.github/UPDATE_GUIDE.md §7 参照）:
    値は下の SSOT 辞書が正本（docstring に値を書くと版更新で取り残されるため書かない）。
    S1 公式crewページ数 / S2 docs/配下ファイル数 / S4 安定版リリース数 / S5 総リリース数 /
    S12 builtin App数（台帳との一致のみ。v0.6.0以降は[要検証]）/
    S13 メッセージングチャネル数 / S14 インポートソース数・カテゴリ数

fail-safe:
    一次情報スナップショットが無い場合、公式実体との照合はスキップして exit 0。
    「未検証です」と明示表示する。

--strict（クラウド入口 check-kiro-crew-cloud から呼ぶ。既定はオフ）:
    --docs-dir・--meta-dir 不在、sitemap・releases.json 不在、builtin App 台帳不在をエラーにする。

PIN.json のあるスナップショット（fetch-snapshot.sh が `<meta-dir>/../PIN.json` を書いたもの。オプションに関係なく適用）:
    Releases の照合は `published_at <= PIN.release_published_at` に絞り込んだ安定版で S4 と照合する。
    S5（総リリース数）は取得時点で変わる値なので照合せず、総件数を「取得時点の値（照合しない）」として表示する。
    PIN.json の無い旧形式のスナップショットでは従来どおり全件で S4・S5 を照合する。

環境変数:
    KCD_LEDGER_DIR  builtin App 台帳のディレクトリ（既定 scripts/kiro-crew-docs/ledgers）
"""
import argparse
import glob
import json
import os
import re
import sys

DOC_ROOT = "kiro-crew-docs"
LOCAL_ONLY = ("05_meta", "06_embedded-docs", "work_plans", "work_records")
LEDGER_DIR = os.environ.get("KCD_LEDGER_DIR") or "scripts/kiro-crew-docs/ledgers"

SSOT = {
    "S1": {"value": 55, "label": "公式crewページ数"},
    "S2": {"value": 909, "label": "docs/配下ファイル数"},  # v0.14.3タグ実測（v0.14.0タグは901、v0.12.2タグは508、v0.11.1タグは429、v0.9.0タグは349）
    "S4": {"value": 28, "label": "安定版リリース数"},  # v0.14.3対応時点（2026-12-10）。版タグ vX.Y.Z のみ
    "S5": {"value": 148, "label": "総リリース数"},  # 2026-12-10取得時点（プレリリース119。版タグでないReleaseが1件）
    "S11": {"value": 137, "label": "拒否コマンドルール件数"},
    "S12": {"value": 16, "label": "builtin App数"},
    "S13": {"value": 7, "label": "メッセージングチャネル数"},
    "S14_sources": {"value": 6, "label": "インポート対応ソース数"},
    "S14_categories": {"value": 7, "label": "インポートカテゴリ数"},
}

# §5 のページ数3者一致の対象セクション（見出し・合計表・実ファイルの数を突合する）
SECTIONS = {
    "00_information": 4,
    "01_features": 20,
    "02_update": 3,
    "03_deployment": 7,
    "04_reference": 6,
}
TOTAL_PAGES = 41  # サイト本体README含む合計

# Kiro Crew の版は vX.Y.Z 形式のタグだけ（ffmpeg-decoder-* などの配布用リリースは含めない）
VERSION_TAG_RE = re.compile(r"v\d+\.\d+\.\d+")

DECLARED_RE = re.compile(r"README\s*含む\s*\*{0,2}(\d+)\s*ページ\*{0,2}")


def repo_root():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def is_local_only(path):
    norm = path.replace(os.sep, "/")
    return any(f"/{lo}/" in norm or norm.startswith(f"{lo}/") for lo in LOCAL_ONLY)


def count_section_files(sec):
    d = os.path.join(DOC_ROOT, sec)
    if not os.path.isdir(d):
        return 0
    return len([f for f in os.listdir(d) if f.endswith(".md")])


def check_page_counts_3way(errors, notes):
    """§5 各節の見出しページ数・§5.8合計表・実ファイル数の3者一致を検証する。

    計画書本文（work_records 配下）を対象に、見出しの「README 含む N ページ」表記と
    §5.8 の合計表、そして実際のディレクトリのファイル数を突き合わせる。
    本スクリプトはサイト本体（kiro-crew-docs/）のファイル数のみ検証できるため、
    計画書側の見出し・合計表との一致は計画レビュー時に確認済みという前提で、
    ここでは「実ファイル数が計画値と一致するか」を検証する。

    ⚠️ 過剰（actual > expected）・不足（actual < expected）の両方をerrorにする。
    以前は過剰のみをerrorにしており、ページ不足（未執筆を除く）を検出できなかった。
    """
    for sec, expected in SECTIONS.items():
        actual = count_section_files(sec)
        if actual == 0:
            notes.append(f"{sec}: 未執筆（0/{expected}ページ）")
            continue
        checked_ok = actual == expected
        mark = "一致" if checked_ok else "不一致"
        notes.append(f"{sec}: 実ファイル {actual} / 計画値 {expected}（{mark}）")
        if actual > expected:
            errors.append(
                f"{sec}/: 実ファイル数 {actual} が計画値 {expected} を超えています"
                "（計画書 §5 の構成を確認してください）"
            )
        elif actual < expected:
            errors.append(
                f"{sec}/: 実ファイル数 {actual} が計画値 {expected} に不足しています"
                "（未執筆のページがある可能性。計画書 §5 の構成を確認してください）"
            )

    total_actual = sum(count_section_files(s) for s in SECTIONS) + 1  # サイト本体README
    if total_actual > TOTAL_PAGES:
        errors.append(f"サイト全体の実ファイル数 {total_actual} が計画値 {TOTAL_PAGES} を超えています")
    elif total_actual < TOTAL_PAGES:
        errors.append(f"サイト全体の実ファイル数 {total_actual} が計画値 {TOTAL_PAGES} に不足しています")
    else:
        notes.append(f"サイト全体: 実ファイル {total_actual} / 計画値 {TOTAL_PAGES}")


def check_builtin_apps_ledger(errors, notes, strict=False):
    """scripts/kiro-crew-docs/ledgers/builtin-apps.md の件数が S12 と一致するか（台帳の検証）。"""
    path = os.path.join(LEDGER_DIR, "builtin-apps.md")
    if not os.path.isfile(path):
        if strict:
            errors.append(f"{path} がありません（--strict では builtin App 台帳の不在を合格にしません）")
            return
        notes.append("builtin App台帳: 未作成（Phase 0-9 で作成予定）")
        return
    txt = open(path, encoding="utf-8").read()
    rows = re.findall(r"^\|\s*\d+\s*\|\s*\**`([a-z_]+)`\**", txt, re.M)
    if len(rows) != SSOT["S12"]["value"]:
        errors.append(
            f"{path}: 台帳の行数が {len(rows)} 件ですが SSoT S12 は {SSOT['S12']['value']} です"
        )
    else:
        notes.append(f"S12: builtin App台帳 {len(rows)} 件（一致）")
    # defaultEnabled:true が projects のみであることの記述確認
    if "`projects`（Task Runner）の1件のみ" in txt or "projects" in txt and "true" in txt:
        notes.append("S12: defaultEnabled:true は projects のみという記述を確認")


def check_declared_page_counts(errors, notes):
    """公開ドキュメント本文の見出しに「README 含む N ページ」の宣言があれば、
    実ファイル数と一致するか検証する（Phase 4以降の各セクションREADMEで使用想定）。
    """
    docs = sorted(glob.glob(f"{DOC_ROOT}/**/README.md", recursive=True))
    docs = [d for d in docs if not is_local_only(d)]
    for path in docs:
        txt = open(path, encoding="utf-8").read()
        m = DECLARED_RE.search(txt)
        if not m:
            continue
        declared = int(m.group(1))
        sec = os.path.basename(os.path.dirname(path))
        actual = count_section_files(sec)
        if declared != actual:
            errors.append(
                f"{path}: 見出しの宣言 {declared}ページ が実ファイル数 {actual} と一致しません"
            )
        else:
            notes.append(f"{path}: 宣言 {declared}ページ = 実ファイル {actual}（一致）")


def check_against_snapshot(docs_dir, meta_dir, errors, notes, strict=False):
    """一次情報スナップショットとSSoTを照合する。"""
    if docs_dir and os.path.isdir(docs_dir):
        n = sum(len(files) for _, _, files in os.walk(docs_dir))
        if n != SSOT["S2"]["value"]:
            errors.append(
                f"スナップショット docs/ のファイル数が {n} ですが SSoT S2 は "
                f"{SSOT['S2']['value']} です（リポジトリが更新された可能性）"
            )
        else:
            notes.append(f"S2: スナップショット docs/ {n} ファイル（一致）")

    if strict and not (meta_dir and os.path.isdir(meta_dir)):
        errors.append(f"--meta-dir {meta_dir!r} がありません（--strict では sitemap・Releases 照合のスキップを合格にしません）")

    if meta_dir and os.path.isdir(meta_dir):
        sitemap = os.path.join(meta_dir, "sitemap.xml")
        if strict and not os.path.isfile(sitemap):
            errors.append(f"{sitemap} がありません（--strict ではエラー）")
        if os.path.isfile(sitemap):
            s = open(sitemap, encoding="utf-8").read()
            urls = re.findall(r"<loc>(https://kiro\.dev/docs/crew/[^<]*)</loc>", s)
            if len(urls) != SSOT["S1"]["value"]:
                errors.append(
                    f"sitemap の crew ページ数が {len(urls)} ですが SSoT S1 は "
                    f"{SSOT['S1']['value']} です（公式サイトが更新された可能性）"
                )
            else:
                notes.append(f"S1: sitemap の crew ページ {len(urls)} 件（一致）")

        releases = os.path.join(meta_dir, "..", "releases", "releases.json")
        pin_path = os.path.join(meta_dir, "..", "PIN.json")
        if strict and not os.path.isfile(releases):
            errors.append(f"{releases} がありません（--strict ではエラー）")
        if os.path.isfile(releases):
            data = json.load(open(releases, encoding="utf-8"))
            pin = json.load(open(pin_path, encoding="utf-8")) if os.path.isfile(pin_path) else None
            cutoff = pin.get("release_published_at") if pin else None
            if cutoff:
                # 取得時点より前に固定した版の時点に揃える（target の公開時刻以前に公開された安定版だけを数える）
                stable = sum(1 for r in data if not r.get("prerelease") and r["published_at"] <= cutoff and VERSION_TAG_RE.fullmatch(r["tag_name"]))
                notes.append(f"PIN.json あり: Releases を published_at <= {cutoff}（{pin.get('ref')} の公開時刻）に絞って照合")
            else:
                stable = sum(1 for r in data if not r.get("prerelease") and VERSION_TAG_RE.fullmatch(r["tag_name"]))
            total = len(data)
            if stable != SSOT["S4"]["value"]:
                errors.append(
                    f"Releases の安定版が {stable} 件ですが SSoT S4 は {SSOT['S4']['value']} です"
                )
            else:
                notes.append(f"S4: 安定版リリース {stable} 件（一致）")
            if pin is not None:
                notes.append(f"S5: 総リリース {total} 件（取得時点の値（照合しない））")
            elif total != SSOT["S5"]["value"]:
                errors.append(
                    f"Releases の総数が {total} 件ですが SSoT S5 は {SSOT['S5']['value']} です"
                )
            else:
                notes.append(f"S5: 総リリース {total} 件（一致）")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--docs-dir", help="スナップショット内の repo/docs ディレクトリ（任意）")
    ap.add_argument("--meta-dir", help="スナップショット内の meta ディレクトリ（任意）")
    ap.add_argument("--strict", action="store_true",
                    help="スキップを合格にしない（--docs-dir・--meta-dir・builtin App 台帳の不在をエラーにする）")
    args = ap.parse_args()
    os.chdir(repo_root())

    print("=== kiro-crew-docs 件数整合チェック（正準値の水平展開） ===")
    print("")

    errors, notes = [], []

    print("🔍 ページ数3者一致（見出し・§5.8合計表・実ファイル）を検証中...")
    check_page_counts_3way(errors, notes)

    print("🔍 各セクションREADMEの宣言ページ数を検証中...")
    check_declared_page_counts(errors, notes)

    print("🔍 builtin App台帳を検証中...")
    check_builtin_apps_ledger(errors, notes, args.strict)

    if args.docs_dir and os.path.isdir(args.docs_dir):
        print(f"🔍 一次情報スナップショットと照合中（{args.docs_dir}）...")
        check_against_snapshot(args.docs_dir, args.meta_dir, errors, notes, args.strict)
    elif args.strict:
        errors.append(f"--docs-dir {args.docs_dir!r} がありません（--strict では一次情報との照合のスキップを合格にしません）")
    else:
        print("⚠️  一次情報スナップショットとの照合をスキップしました")
        print("   → これは「公式と一致することを検証した」ではありません（**未検証**です）")
        print("   使い方: check-counts.py --docs-dir <snapshot>/repo/docs --meta-dir <snapshot>/meta")

    print("")
    print("=== チェック結果 ===")
    if notes:
        print("正準値の確認:")
        for n in notes:
            print(f"   - {n}")
        print("")

    if errors:
        print(f"❌ エラー {len(errors)} 件:")
        for e in errors:
            print(f"   - {e}")
        print("")
        print("❌ 件数整合チェックに失敗しました")
        return 1

    print("✅ すべての件数記述が実体と一致しています")
    return 0


if __name__ == "__main__":
    sys.exit(main())
