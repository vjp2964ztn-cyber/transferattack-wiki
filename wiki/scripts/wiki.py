#!/usr/bin/env python3
"""Register papers, create entities from templates, and refresh indexes."""
from __future__ import annotations

import argparse
import fcntl
import os
import re
import shutil
import sys
import tempfile
import unicodedata
from contextlib import contextmanager
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

import yaml

from wiki_check import direction_validator, entity_errors, link_errors, paper_errors, paper_key, resolve_link, validator
from wiki_format import BUNDLE, SCHEMA, SLUG, direction_types, document_text, documents, expected_indexes
from wiki_format import load_config, markdown_label, read_document, template_path
from wiki_format import OPTIONAL_SECTIONS, PAPER_ASSETS, PAPER_PDF, PAPER_SECTIONS, paper_origin, paper_scope
from wiki_format import paper_template_sections, require_pdf


@contextmanager
def write_lock(bundle: Path):
    descriptor = os.open(bundle, os.O_RDONLY)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        yield
    finally:
        os.close(descriptor)


def save(path: Path, content: str | Path, *, replace=False):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".wiki-", delete=False) as temp:
        staging = Path(temp.name)
        try:
            if isinstance(content, str):
                temp.write(content.encode("utf-8"))
            else:
                with content.open("rb") as source:
                    shutil.copyfileobj(source, temp)
            temp.close()
            staging.chmod(0o644)
            if replace:
                staging.replace(path)
            else:
                os.link(staging, path)
        finally:
            staging.unlink(missing_ok=True)


def index_updates(bundle: Path, catalog: dict) -> dict[Path, str]:
    updates = {}
    for path, content in expected_indexes(bundle, catalog, documents(bundle)).items():
        if not path.parent.resolve().is_relative_to(bundle):
            raise ValueError(f"索引目录越出 bundle: {path}")
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            updates[path] = content
    return updates


def replace_files(updates: dict[Path, str]):
    previous = {
        path: path.read_text(encoding="utf-8") if path.exists() else None for path in updates
    }
    changed = []
    try:
        for path, content in updates.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            save(path, content, replace=True)
            changed.append(path)
    except OSError:
        for path in reversed(changed):
            if previous[path] is None:
                path.unlink()
            else:
                save(path, previous[path], replace=True)
        raise


def refresh(bundle: Path, catalog: dict, *, check=False) -> int:
    updates = index_updates(bundle, catalog)
    if check:
        for path in updates:
            print(f"需要刷新 {path.relative_to(bundle)}")
    else:
        replace_files(updates)
    print(f"{len(updates)} 个索引{'需要刷新' if check else '已刷新'}。")
    return int(check and bool(updates))


def add_log_entry(bundle: Path, path: Path, title: str, paper: bool):
    log = bundle / "log.md"
    text = log.read_text(encoding="utf-8") if log.exists() else "# 变更日志\n"
    today = date.today().isoformat()
    href = quote(path.relative_to(bundle).as_posix())
    action = "投喂论文" if paper else "新建思考"
    entry = f"* {action} [{markdown_label(title)}]({href})\n"
    match = re.search(r"^## (\d{4}-\d{2}-\d{2})\s*$", text, re.M)
    if match is None or match[1] < today:
        offset = match.start() if match else len(text)
        text = text[:offset].rstrip() + f"\n\n## {today}\n\n" + entry + "\n" + text[offset:].lstrip()
    elif match[1] == today:
        offset = match.end()
        text = text[:offset].rstrip() + "\n\n" + entry + text[offset:].lstrip("\n")
    else:
        raise ValueError(f"log.md 的最新日期 {match[1]} 晚于当前日期")
    return log, text.rstrip() + "\n"


def slug_from(title: str) -> str:
    ascii_title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_title.lower()).strip("-")


def source_links(meta: dict, path: Path, bundle: Path) -> str:
    targets = {
        source["resource"]: source.get("title", "来源")
        for source in meta.get("sources", [])
    }
    if not targets:
        return ""
    lines = ["", "## 关联资料", ""]
    for href, label in targets.items():
        if href.startswith("/") and not href.startswith("//"):
            href = "../" * len(path.parent.relative_to(bundle).parts) + href.lstrip("/")
        lines.append(f"* [{markdown_label(label)}](<{href}>)")
    return "\n" + "\n".join(lines)


def requested_sections(values: list[str] | None) -> dict[str, int | None]:
    if not values:
        return {name: None for name in PAPER_SECTIONS if name not in OPTIONAL_SECTIONS}
    selected = {}
    for item in values:
        name, separator, page = item.partition("=")
        if name not in PAPER_SECTIONS or name in selected:
            raise ValueError(f"章节未知或重复: {name!r}")
        if separator and (not page.isdecimal() or int(page) < 1):
            raise ValueError(f"{name} 的 PDF 页码须为正整数")
        selected[name] = int(page) if separator else None
    return {name: selected[name] for name in PAPER_SECTIONS if name in selected}


def download_pdf(url: str, target: Path):
    parsed = urlsplit(url)
    if (parsed.hostname or "").lower() in {"arxiv.org", "www.arxiv.org", "export.arxiv.org"}:
        if parsed.path.startswith(("/abs/", "/html/")):
            parsed = parsed._replace(path="/pdf/" + parsed.path.split("/", 2)[2])
    request = Request(parsed.geturl(), headers={"User-Agent": "transferattack-wiki/1.0"})
    with urlopen(request, timeout=30) as source, target.open("wb") as stream:
        shutil.copyfileobj(source, stream)
    require_pdf(target)


def ingest_paper(args, bundle, catalog, folder, template, meta, checks, pages):
    if not (args.file or args.url):
        raise ValueError("投喂论文需要 --file 或 --url")
    for asset in args.asset or []:
        if not asset.is_file() or asset.name.startswith(".") or asset.suffix.lower() == ".md":
            raise ValueError(f"附件须为可读取的非 Markdown 文件: {asset}")
    chapters = requested_sections(args.section)
    prompts = paper_template_sections(template)
    if args.url:
        failure = resolve_link(args.url, folder / "index.md", bundle, {}, resource=True)
        if failure or urlsplit(args.url).scheme not in {"http", "https"}:
            raise ValueError(f"--url 需要 HTTP(S) 原文地址: {failure or args.url}")
        key = paper_key(args.url)
        for path, indexed in pages.items():
            origin = paper_origin(indexed.meta or {})
            if paper_scope(path.relative_to(bundle)) and origin and paper_key(origin) == key:
                raise ValueError(f"论文已登记: {path.parent.relative_to(bundle)}")

    log, log_text = add_log_entry(bundle, folder / "index.md", meta["title"], True)
    with tempfile.TemporaryDirectory(prefix="wiki-pdf-") as temporary:
        original = args.file or Path(temporary) / PAPER_PDF
        if args.file:
            require_pdf(original)
        else:
            try:
                download_pdf(args.url, original)
            except ValueError as exc:
                raise ValueError("URL 返回的内容不是 PDF。请提供 PDF 直链或使用 --file。") from exc

        folder.mkdir()
        try:
            save(folder / PAPER_PDF, original)
            assets = folder / PAPER_ASSETS
            assets.mkdir()
            for asset in args.asset or []:
                save(assets / asset.name, asset)
            names = list(chapters)
            generated = []
            for i, (name, page_number) in enumerate(chapters.items()):
                resource = PAPER_PDF + (f"#page={page_number}" if page_number else "")
                related = [f"{neighbor}.md" for neighbor in names[max(0, i - 1):i + 2] if neighbor != name]
                if i == 0:
                    related.extend(args.related or [])
                section_meta = {
                    **meta,
                    "paper_title": meta["title"],
                    "title": PAPER_SECTIONS[name],
                    "description": args.description if name == "abstract" and args.description
                    else f"{PAPER_SECTIONS[name]} 的 PDF 定位与阅读记录。",
                    "section": name,
                    "resource": resource,
                    "sources": [{"id": "pdf", "resource": resource, "title": "原始 PDF"}],
                }
                if args.url:
                    section_meta["sources"].append({"id": "original", "resource": args.url, "title": meta["title"]})
                if related:
                    section_meta["related"] = list(dict.fromkeys(related))
                path = folder / f"{name}.md"
                body = f"# {PAPER_SECTIONS[name]}\n\n[查看原始 PDF]({resource})\n\n{prompts[name]}"
                save(path, document_text(section_meta, body))
                generated.append(read_document(path))
            errors = []
            for page in generated:
                messages = list(entity_errors(page, *checks)) + list(link_errors(page, bundle, {}))
                errors.extend(f"{page.path.name}: {message}" for message in messages)
            errors.extend(message for _, message in paper_errors(bundle, folder, generated, {}))
            if errors:
                raise ValueError("\n".join(errors))
            updates = index_updates(bundle, catalog)
            replace_files({**updates, log: log_text})
        except (OSError, ValueError, yaml.YAMLError):
            shutil.rmtree(folder)
            raise
    print(f"已投喂 {folder.relative_to(bundle)}，归档 PDF 并生成 {len(chapters)} 个章节页。")
    return 0


def create(args, bundle: Path, catalog: dict) -> int:
    scope = Path(args.scope)
    scope_types = direction_types(catalog)
    ingest = args.command == "ingest"
    domain_note = not ingest and scope.as_posix() in catalog["domains"]
    if scope not in scope_types and not domain_note:
        raise ValueError(f"未注册领域或方向: {args.scope!r}，见 wiki/schema/catalog.yaml")
    entity_type = scope_types[scope] if ingest else "Reflection"
    title = args.title.strip()
    if not title or len(title.splitlines()) != 1:
        raise ValueError("标题须为非空单行文本")
    slug = args.slug if args.slug is not None else slug_from(title)
    if not SLUG.fullmatch(slug):
        raise ValueError("请用 --slug 指定小写字母、数字和连字符组成的文件名")

    folder = bundle / scope / ("papers" if ingest else "thoughts")
    if domain_note:
        folder /= "notes"
    if not folder.is_dir():
        raise ValueError(f"缺少目录 {folder}，先运行 python wiki/scripts/wiki.py index")
    if not folder.resolve().is_relative_to(bundle):
        raise ValueError(f"目标目录越出 bundle: {folder}")
    path = folder / (slug if ingest else f"{slug}.md")
    if path.exists():
        raise FileExistsError(f"已存在: {path.relative_to(bundle)}")

    pages = documents(bundle)
    template_scope = scope / "thoughts" if domain_note else scope
    template = pages[template_path(bundle, template_scope, entity_type, pages)]
    shared_schema = validator(SCHEMA / "entities.yaml")
    errors = list(entity_errors(template, shared_schema))
    if errors:
        raise ValueError(f"{template.path.relative_to(bundle)}: " + "\n".join(errors))
    meta = {
        "type": template.meta["for_type"],
        "title": title,
        "description": args.description or "待补充的个人阅读思考。",
        **template.meta["defaults"],
    }
    if args.by:
        meta["generated"] = {"by": args.by, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    if ingest:
        local_schema = direction_validator(bundle / scope / "schema.yaml", entity_type)
        return ingest_paper(args, bundle, catalog, path, template, meta, (shared_schema, local_schema), pages)

    if args.source:
        meta["sources"] = [{"id": "source", "resource": args.source}]
    if args.related:
        meta["related"] = args.related
    first_section = re.search(r"^## ", template.body, re.M)
    if first_section is None:
        raise ValueError(f"模板缺少二级标题: {template.path.relative_to(bundle)}")
    content = (
        f"# {markdown_label(title)}\n\n{template.body[first_section.start():].rstrip()}\n"
        + source_links(meta, path, bundle)
    )
    log, log_text = add_log_entry(bundle, path, title, False)
    save(path, document_text(meta, content))
    try:
        page = read_document(path)
        errors = list(entity_errors(page, shared_schema)) + list(link_errors(page, bundle, {}))
        if errors:
            raise ValueError("\n".join(errors))
        updates = index_updates(bundle, catalog)
        replace_files({**updates, log: log_text})
    except (OSError, ValueError, yaml.YAMLError):
        path.unlink()
        raise
    print(f"已创建 {path.relative_to(bundle)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=BUNDLE)
    commands = parser.add_subparsers(dest="command", required=True)
    indexing = commands.add_parser("index", help="生成全库索引")
    indexing.add_argument("--check", action="store_true")
    for command in ("ingest", "new"):
        editor = commands.add_parser(command, help="投喂论文" if command == "ingest" else "按模板创建个人思考")
        editor.add_argument("scope", metavar="领域/子方向")
        editor.add_argument("--title", required=True)
        editor.add_argument("--description", "--desc")
        editor.add_argument("--slug")
        editor.add_argument("--by", help="生成者，例如 human:your-id 或 process:import")
        editor.add_argument("--related", action="append", help="写入 frontmatter 的库内概念路径，可重复")
        if command == "ingest":
            editor.add_argument("--url")
            editor.add_argument("--file", type=Path)
            editor.add_argument("--asset", type=Path, action="append", help="归档一个图表或附件，可重复")
            editor.add_argument("--section", action="append", metavar="NAME[=PAGE]",
                                help="按实际章节重复指定，可附 PDF 起始页。省略时生成常见章节。")
        else:
            editor.add_argument("--source", help="个人思考的主要来源路径或 URL")
    args = parser.parse_args()
    bundle = args.bundle.resolve()
    catalog = load_config(SCHEMA / "catalog.yaml")
    try:
        if args.command == "index" and args.check:
            return refresh(bundle, catalog, check=True)
        with write_lock(bundle):
            if args.command == "index":
                return refresh(bundle, catalog)
            return create(args, bundle, catalog)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
