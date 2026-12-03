#!/usr/bin/env python3
"""Check the chapter coverage and links of a human-readable Chinese edition."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

from wiki_check import translation_errors
from wiki_format import BUNDLE, PAPER_PDF, translation_dir


def paper_folders(bundle: Path) -> list[Path]:
    return sorted({pdf.parent for pdf in bundle.rglob(PAPER_PDF)})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=BUNDLE)
    parser.add_argument("paper", nargs="?", type=Path, help="Wiki 内的论文目录；省略则检查全部论文")
    args = parser.parse_args()
    bundle = args.bundle.resolve()
    root = bundle.parent
    targets = [args.paper.resolve()] if args.paper else paper_folders(bundle)
    if not targets:
        print("没有找到任何论文（缺 paper.pdf）", file=sys.stderr)
        return 1
    failures = 0
    for paper in targets:
        label = paper.relative_to(bundle).as_posix() if paper.is_relative_to(bundle) else paper.as_posix()
        try:
            translation = translation_dir(bundle, paper)
            errors = translation_errors(paper, translation, root)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            print(f"{label}: {exc}", file=sys.stderr)
            failures += 1
            continue
        if errors:
            failures += len(errors)
            print("\n".join(f"{label}: {error}" for error in errors), file=sys.stderr)
        else:
            print(f"已校验中文译本的章节覆盖与链接 {label}")
    if len(targets) > 1:
        print(f"共 {len(targets)} 篇论文，{len(targets) - (1 if failures else 0) if failures else len(targets)} 篇通过。")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
