#!/usr/bin/env python3
"""check-changelog.py - kiro-crew-docs changelog 構造チェック

使用方法:
    ./scripts/kiro-crew-docs/check-changelog.py
    ./scripts/kiro-crew-docs/check-changelog.py --repo-dir <snapshot>/repo
        # CHANGELOG.md / Releases と突き合わせる（任意）
    ./scripts/kiro-crew-docs/check-changelog.py --doc-file <path>
        # 対象changelogを明示して検証する（ネガティブテスト用）

検証内容:
    1. 版見出しの書式（`### vX.Y.Z`）
    2. 版番号が実在する安定版のみであること（プレリリース・Unreleasedを含まない）
    3. 各版にCHANGELOG日付とRelease公開日の2列が両方あること
    4. 本文の版見出しと「## 📋 バージョン一覧」の表の版が、ともに降順（新しい版が先）であること
    5. バージョン一覧の表の版リンクが本文版見出しと同じ順序・集合であり、アンカーが対応すること
       （`### v0.1.0・v0.1.1` のように1つの節にまとめた版は、その節のアンカーを指すこと）
    6. 「## 📑 このページの内容」目次があり、目次には版リンクを置かないこと（版の一覧は表だけに置く）

fail-safe: スナップショットが無い場合は実体との突き合わせをスキップしexit 0。

--strict（クラウド入口 check-kiro-crew-cloud から呼ぶ。既定はオフ）:
    --repo-dir 不在・CHANGELOG.md 不在・releases.json 不在をエラーにする。
    タグ版 CHANGELOG の安定版のうち本文に無いものをエラーにする（既定は注記）。安定版の判定には
    VALID_STABLE_VERSIONS ではなくスナップショットの releases/releases.json（prerelease == false）を使い、
    PIN.json がある場合は published_at <= PIN.release_published_at に絞る（定数の更新漏れと本文の反映漏れが
    同時に起きても検出するため）。
"""
import argparse
import json
import os
import re
import sys

DOC_FILE = "kiro-crew-docs/02_update/01_changelog.md"
VALID_STABLE_VERSIONS = ["0.1.0", "0.1.1", "0.1.2", "0.1.3", "0.2.0", "0.3.0", "0.4.0", "0.4.1",
                         "0.5.0", "0.6.0", "0.7.0", "0.7.1", "0.7.2", "0.8.0", "0.9.0",
                         "0.10.0", "0.11.0", "0.11.1", "0.11.2", "0.12.0", "0.12.1", "0.12.2",
                         "0.13.0", "0.13.1", "0.14.0", "0.14.1", "0.14.2", "0.14.3"]

VERSION_HEAD_RE = re.compile(r"(?m)^### v(\d+\.\d+\.\d+)\s*$")
DATE_ROW_RE = re.compile(
    r"\|\s*(CHANGELOG\.md|GitHub Release\s*公開日)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|"
)
TOC_SECTION_RE = re.compile(r"(?ms)^## 📑 このページの内容\s*$\n(?P<items>.*?)(?=^---\s*$)")
TOC_VERSION_RE = re.compile(r"(?m)^\s*-\s+\[v(\d+\.\d+\.\d+)\]\(#([^)]+)\)\s*$")
TABLE_SECTION_RE = re.compile(r"(?ms)^## 📋 バージョン一覧\s*$\n(?P<body>.*?)(?=^## |\Z)")
TABLE_VERSION_RE = re.compile(r"(?m)^\|\s*\[v(\d+\.\d+\.\d+)\]\(#([^)]+)\)\s*\|")
GROUP_HEAD_RE = re.compile(r"(?m)^### (v\d+\.\d+\.\d+(?:・v\d+\.\d+\.\d+)+)\s*$")


def repo_root():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def is_descending(versions):
    return all(
        VALID_STABLE_VERSIONS.index(versions[i]) > VALID_STABLE_VERSIONS.index(versions[i + 1])
        for i in range(len(versions) - 1)
        if versions[i] in VALID_STABLE_VERSIONS and versions[i + 1] in VALID_STABLE_VERSIONS
    )


def expected_anchor(version):
    return f"v{version.replace('.', '')}"


def strict_stable_versions(repo_dir, errors, notes):
    """--strict: スナップショットの releases.json から安定版の集合（先頭の v を除く）を返す。"""
    releases = os.path.join(repo_dir, "..", "releases", "releases.json")
    if not os.path.isfile(releases):
        errors.append(f"{releases} がありません（--strict ではエラー）")
        return None
    data = json.load(open(releases, encoding="utf-8"))
    pin_path = os.path.join(repo_dir, "..", "PIN.json")
    cutoff = None
    if os.path.isfile(pin_path):
        cutoff = json.load(open(pin_path, encoding="utf-8")).get("release_published_at")
    stable = {
        r["tag_name"].lstrip("v") for r in data
        if not r.get("prerelease") and (cutoff is None or r["published_at"] <= cutoff)
    }
    basis = f"published_at <= {cutoff}" if cutoff else "全件"
    notes.append(f"releases.json の安定版（{basis}）: {len(stable)} 件を判定に使用")
    return stable


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo-dir", help="スナップショット内の repo ディレクトリ（任意）")
    ap.add_argument("--doc-file", default=DOC_FILE, help=f"検証するchangelog（既定: {DOC_FILE}）")
    ap.add_argument("--strict", action="store_true",
                    help="スキップを合格にしない（--repo-dir 不在をエラーにし、本文未反映の安定版をエラーにする）")
    args = ap.parse_args()
    os.chdir(repo_root())

    print("=== kiro-crew-docs changelog 構造チェック ===")
    print("")

    errors, notes = [], []
    doc_file = args.doc_file

    if not os.path.isfile(doc_file):
        print(f"⚠️  {doc_file} が未執筆です（Phase 4 で執筆予定）")
        print("✅ 検証対象が無いため exit 0")
        return 0

    txt = open(doc_file, encoding="utf-8").read()

    print("🔍 版見出しの書式と実在性を検証中...")
    versions = VERSION_HEAD_RE.findall(txt)
    for version in versions:
        if version not in VALID_STABLE_VERSIONS:
            errors.append(f"{doc_file}: 存在しない版番号です: v{version}")
    notes.append(f"検出した版見出し: {['v' + version for version in versions]}")

    print("🔍 目次・本文の降順、対応、アンカーを検証中...")
    if versions and not is_descending(versions):
        errors.append(f"{doc_file}: 本文版見出しが降順（新しい版が先）になっていません: {versions}")
    elif versions:
        notes.append("本文版見出しは降順（新しい版が先）")

    toc_match = TOC_SECTION_RE.search(txt)
    if not toc_match:
        errors.append(f"{doc_file}: 「## 📑 このページの内容」目次が見つかりません")
    else:
        toc_versions = [version for version, _anchor in TOC_VERSION_RE.findall(toc_match.group("items"))]
        if toc_versions:
            errors.append(
                f"{doc_file}: 目次に版リンクがあります（版の一覧は「## 📋 バージョン一覧」の表だけに置く）: "
                f"{['v' + version for version in toc_versions]}"
            )
        else:
            notes.append("目次に版リンクなし（版の一覧はバージョン一覧の表）")

    # 本文の版ごとのアンカー（1つの節にまとめた版はその節のアンカー）
    heading_anchor = {version: expected_anchor(version) for version in versions}
    grouped = []
    for group in GROUP_HEAD_RE.findall(txt):
        members = [member[1:] for member in group.split("・")]
        anchor = group.replace(".", "").replace("・", "")
        for member in members:
            heading_anchor[member] = anchor
            grouped.append(member)

    table_match = TABLE_SECTION_RE.search(txt)
    if not table_match:
        errors.append(f"{doc_file}: 「## 📋 バージョン一覧」の表が見つかりません")
    else:
        table_entries = TABLE_VERSION_RE.findall(table_match.group("body"))
        table_versions = [version for version, _anchor in table_entries]
        for version, anchor in table_entries:
            if version not in VALID_STABLE_VERSIONS:
                errors.append(f"{doc_file}: バージョン一覧に存在しない版番号があります: v{version}")
            if version not in heading_anchor:
                errors.append(f"{doc_file}: バージョン一覧の v{version} に対応する本文の版節がありません")
            elif anchor != heading_anchor[version]:
                errors.append(
                    f"{doc_file}: バージョン一覧の v{version} のアンカーが本文見出しに対応しません: #{anchor} "
                    f"（期待: #{heading_anchor[version]}）"
                )
        if table_versions and not is_descending(table_versions):
            errors.append(f"{doc_file}: バージョン一覧の版が降順（新しい版が先）になっていません: {table_versions}")
        elif table_versions:
            notes.append("バージョン一覧の版は降順（新しい版が先）")
        duplicated = sorted({version for version in table_versions if table_versions.count(version) > 1})
        if duplicated:
            errors.append(f"{doc_file}: バージョン一覧に同じ版が2回以上あります: {duplicated}")
        missing = [version for version in versions + grouped if version not in table_versions]
        if missing:
            errors.append(f"{doc_file}: 本文の版節にあってバージョン一覧に無い版があります: {missing}")
        if [version for version in table_versions if version in versions] != versions:
            errors.append(
                f"{doc_file}: バージョン一覧の版と本文版見出しの順序が一致しません: "
                f"表={table_versions}, 本文={versions}"
            )
        if not missing and not duplicated and [v for v in table_versions if v in versions] == versions:
            notes.append(f"バージョン一覧の版リンク・アンカーは本文版見出しと対応（{len(table_versions)}版）")

    print("🔍 各版のCHANGELOG日付・Release公開日の2列を検証中...")
    sections = re.split(r"(?m)^### v\d+\.\d+\.\d+\s*$", txt)[1:]
    for version, section in zip(versions, sections):
        has_changelog = bool(re.search(r"CHANGELOG\.md\s*\|\s*\d{4}-\d{2}-\d{2}", section[:500]))
        has_release = bool(re.search(r"公開日\s*\|\s*\d{4}-\d{2}-\d{2}", section[:500]))
        if has_changelog and has_release:
            notes.append(f"v{version}: CHANGELOG日付・Release公開日の両方を確認")
        elif has_changelog or has_release:
            errors.append(
                f"v{version}: CHANGELOG日付とRelease公開日が**片方だけ**しか記載されていません"
                "（両方を2列で併記する決まり）"
            )
        else:
            errors.append(f"v{version}: CHANGELOG日付・Release公開日のいずれも見つかりません")

    if args.repo_dir and os.path.isdir(args.repo_dir):
        print(f"🔍 CHANGELOG.md実体との突き合わせ中（{args.repo_dir}）...")
        changelog_path = os.path.join(args.repo_dir, "CHANGELOG.md")
        if os.path.isfile(changelog_path):
            real_txt = open(changelog_path, encoding="utf-8").read()
            real_versions = re.findall(r"(?m)^## \[(\d+\.\d+\.\d+)\]", real_txt)
            if args.strict:
                stable = strict_stable_versions(args.repo_dir, errors, notes)
                if stable is not None:
                    missing = [version for version in real_versions if version not in versions and version in stable]
                    if missing:
                        errors.append(f"CHANGELOG.md実体にある安定版で本文未反映: {missing}（--strict ではエラー）")
                    else:
                        notes.append("CHANGELOG.md実体の安定版（releases.json 基準）はすべて本文に反映済み")
            else:
                missing = [version for version in real_versions if version not in versions and version in VALID_STABLE_VERSIONS]
                if missing:
                    notes.append(f"CHANGELOG.md実体にある安定版で本文未反映: {missing}（Phase 4で執筆予定なら問題なし）")
                else:
                    notes.append("CHANGELOG.md実体の安定版はすべて本文に反映済み")
        elif args.strict:
            errors.append(f"{changelog_path} がありません（--strict ではエラー）")
    elif args.strict:
        errors.append(f"--repo-dir {args.repo_dir!r} がありません（--strict では一次情報との照合のスキップを合格にしません）")
    else:
        print("⚠️  一次情報スナップショットとの照合をスキップしました（未検証です）")

    print("")
    print("=== チェック結果 ===")
    if notes:
        print("確認事項:")
        for note in notes:
            print(f"   - {note}")
        print("")

    if errors:
        print(f"❌ エラー {len(errors)} 件:")
        for error in errors:
            print(f"   - {error}")
        print("")
        print("❌ changelog構造チェックに失敗しました")
        return 1

    print("✅ changelog構造は健全です")
    return 0


if __name__ == "__main__":
    sys.exit(main())
