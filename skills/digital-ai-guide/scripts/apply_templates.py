#!/usr/bin/env python3
"""デジタル庁 AI駆動開発実践ガイドブック（DS-930）準拠のテンプレートを、対象リポジトリに配置する。

既にあるファイルは上書きしない（スキップして一覧に出す）。足りない項目は、AIが差分を見て追記を提案する。

使い方:
    python apply_templates.py <対象リポジトリのパス> [--windows] [--dry-run]

    --windows  ネイティブWindows用の設定（サンドボックスなし・PowerShellフック）を配置する
    --dry-run  何を配置するかだけ表示し、書き込まない
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"


def plan(windows: bool) -> list[tuple[str, str]]:
    """(テンプレートの相対パス, 配置先の相対パス) の一覧。"""
    items = [
        ("AGENTS.md", "AGENTS.md"),
        ("CLAUDE.md", "CLAUDE.md"),
        ("GEMINI.md", "GEMINI.md"),
        ("github/workflows/ai-quality-gate.yml", ".github/workflows/ai-quality-gate.yml"),
        ("github/pull_request_template.md", ".github/pull_request_template.md"),
        ("docs/adr-template.md", "docs/adr/0000-template.md"),
        ("docs/ai-usage-log.md", "docs/ai-usage-log.md"),
        ("docs/ai-usage-inventory.md", "docs/ai-usage-inventory.md"),
        ("docs/handoff-memo.md", "docs/handoff-memo-template.md"),
    ]
    if windows:
        items += [
            ("claude/settings.windows.json", ".claude/settings.json"),
            ("claude/hooks/block-production.ps1", ".claude/hooks/block-production.ps1"),
        ]
    else:
        items += [
            ("claude/settings.json", ".claude/settings.json"),
            ("claude/hooks/block-production.sh", ".claude/hooks/block-production.sh"),
        ]
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", type=Path, help="テンプレートを配置するリポジトリのパス")
    parser.add_argument("--windows", action="store_true", help="ネイティブWindows用の設定を使う")
    parser.add_argument("--dry-run", action="store_true", help="書き込まずに表示だけする")
    args = parser.parse_args()

    target: Path = args.target.resolve()
    if not target.is_dir():
        print(f"対象のフォルダがありません: {target}", file=sys.stderr)
        return 1

    created, skipped = [], []
    for src_rel, dst_rel in plan(args.windows):
        src = TEMPLATES / src_rel
        dst = target / dst_rel
        if dst.exists():
            skipped.append(dst_rel)
            continue
        created.append(dst_rel)
        if not args.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            if dst.suffix == ".sh":
                dst.chmod(0o755)

    label = "配置予定" if args.dry_run else "配置しました"
    print(f"[{label}]")
    for p in created:
        print(f"  + {p}")
    if skipped:
        print("[既にあるためスキップ（差分を見て追記を検討）]")
        for p in skipped:
            print(f"  = {p}")
    print("\n次に人間がやること：AGENTS.md の [ ] を埋める／ワークフローのアクションをSHAで固定する／"
          "ブランチ保護を設定する／組織の managed-settings.json を管理者に確認する")
    return 0


if __name__ == "__main__":
    sys.exit(main())
