#!/usr/bin/env python3
"""Check the chapter coverage and links of a human-readable Chinese edition."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

from wiki_check import link_errors
from wiki_format import BUNDLE, HUMAN_TRANSLATIONS, PAPER_ASSETS, PAPER_PDF, PDF_EXTRACTION, read_document, translation_dir


def local_targets(page, token_type: str, attribute: str) -> set[tuple[Path, str]]:
    targets = set()
    for token in page.tokens:
        for child in token.children or []:
            if child.type != token_type:
                continue
            url = urlsplit(child.attrGet(attribute) or "")
            if url.path and not (url.scheme or url.netloc):
                targets.add(((page.path.parent / unquote(url.path)).resolve(), unquote(url.fragment)))
    return targets


def check(paper: Path, translation: Path, root: Path) -> list[str]:
    manifest = json.loads((paper / PDF_EXTRACTION).read_text(encoding="utf-8"))
    chapters = {f"{name}.md": span["start"][0] for name, span in manifest["sections"].items()}
    expected = {"index.md", *chapters}
    # spec.md 与 digest.md 是保留文件名（译文树的宪法与速览），不是译文章节
    actual = {path.name for path in translation.glob("*.md")} - {"spec.md", "digest.md"}
    errors = [f"缺少译文页面 {name}" for name in sorted(expected - actual)]
    errors.extend(f"译文页面无对应章节 {name}" for name in sorted(actual - expected))

    index = translation / "index.md"
    pdf = paper / PAPER_PDF
    anchors = {}
    directory = root / HUMAN_TRANSLATIONS / "index.md"
    if not directory.is_file() or not directory.resolve().is_relative_to(directory.parent):
        errors.append("缺少有效的中文总目录 human/zh-CN/index.md")
    else:
        page = read_document(directory)
        failures = list(link_errors(page, root, anchors))
        if not failures and (index, "") not in local_targets(page, "link_open", "href"):
            failures.append(f"缺少论文入口 {index.relative_to(root)}")
        errors.extend(f"中文总目录: {failure}" for failure in failures)
    for name in sorted(expected & actual):
        path = translation / name
        if not path.resolve().is_relative_to(translation):
            errors.append(f"{name}: 路径越出译本目录")
            continue
        page = read_document(path)
        failures = list(link_errors(page, root, anchors))
        if not failures:
            links = local_targets(page, "link_open", "href")
            if name == "index.md":
                required = {(pdf, ""), *((translation / chapter, "") for chapter in chapters)}
            else:
                required = {(index, ""), (pdf, f"page={chapters[name]}")}
            for target, fragment in sorted(required - links):
                suffix = f"#{fragment}" if fragment else ""
                failures.append(f"缺少链接 {target.relative_to(root)}{suffix}")
            images = local_targets(page, "image", "src")
            for filename, asset in manifest["assets"].items():
                if f"{asset['section']}.md" == name and (paper / PAPER_ASSETS / filename, "") not in images:
                    failures.append(f"缺少原文图片 {filename}")
        errors.extend(f"{name}: {failure}" for failure in failures)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=BUNDLE)
    parser.add_argument("paper", type=Path, help="Wiki 内的论文目录")
    args = parser.parse_args()
    bundle = args.bundle.resolve()
    paper = args.paper.resolve()
    root = bundle.parent
    try:
        translation = translation_dir(bundle, paper)
        errors = check(paper, translation, root)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"已校验中文译本的章节覆盖与链接 {translation.relative_to(root)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
