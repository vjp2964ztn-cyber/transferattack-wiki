#!/usr/bin/env python3
"""Register papers, create entities from templates, and refresh indexes."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import sys
import tempfile
import unicodedata
from collections import Counter
from contextlib import contextmanager, nullcontext
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

try:
    import fcntl
except ImportError:  # Windows 没有 flock
    fcntl = None
    import msvcrt

import yaml

import spec as spec_tool

from wiki_check import direction_validator, entity_errors, link_errors, paper_errors, paper_key, resolve_link, validator
from wiki_format import BUNDLE, SCHEMA, SLUG, direction_types, document_text, documents, expected_indexes
from wiki_format import load_config, markdown_label, read_document, template_path
from wiki_format import HUMAN_TRANSLATIONS, PAPER_ASSETS, PAPER_PDF, PAPER_SECTIONS
from wiki_format import paper_origin, paper_scope, require_pdf, translation_dir
from paper_pdf import BEGIN, END, MANIFEST, extract_paper, extraction_requests


TRANSLATION_PROMPT = Path("template/paper-zh-CN.txt")


@contextmanager
def write_lock(bundle: Path):
    """跨进程互斥写入。

    POSIX 用 flock 锁目录 fd；Windows 打不开目录、也没有 flock，
    改为在系统临时目录对同名锁文件加 msvcrt 锁，避免在 bundle 里留下文件。
    """
    digest = hashlib.sha256(str(bundle.resolve()).encode()).hexdigest()[:16]
    lock = Path(tempfile.gettempdir()) / f"wiki-{digest}.lock"
    with lock.open("a+b") as handle:
        handle.seek(0)
        if fcntl is None:
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            handle.seek(0)
            if fcntl is None:
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def save(path: Path, content: str | bytes | Path, *, replace=False):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".wiki-", delete=False) as temp:
        staging = Path(temp.name)
        try:
            if isinstance(content, str):
                temp.write(content.encode("utf-8"))
            elif isinstance(content, bytes):
                temp.write(content)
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


def replace_files(updates: dict[Path, str | bytes], after=None):
    previous = {
        path: path.read_bytes() if path.exists() else None for path in updates
    }
    changed = []
    try:
        for path, content in updates.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            save(path, content, replace=True)
            changed.append(path)
        if after is not None:
            after()
    except (OSError, ValueError, yaml.YAMLError):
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


def add_log_entry(bundle: Path, path: Path, title: str, paper: bool, action: str | None = None, by: str = "workbuddy/agent"):
    log = bundle / "log.md"
    text = log.read_text(encoding="utf-8") if log.exists() else "# 变更日志\n"
    today = date.today().isoformat()
    href = quote(path.relative_to(bundle).as_posix())
    action = action or ("投喂论文" if paper else "新建思考")
    entry = f"* @{by} {action} [{markdown_label(title)}]({href})\n"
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


def download_pdf(url: str, target: Path):
    parsed = urlsplit(url)
    if (parsed.hostname or "").lower() in {"arxiv.org", "www.arxiv.org", "export.arxiv.org"}:
        if parsed.path.startswith(("/abs/", "/html/")):
            parsed = parsed._replace(path="/pdf/" + parsed.path.split("/", 2)[2])
    request = Request(parsed.geturl(), headers={"User-Agent": "transferattack-wiki/1.0"})
    with urlopen(request, timeout=30) as source, target.open("wb") as stream:
        shutil.copyfileobj(source, stream)
    require_pdf(target)


def workflow_command(script: str, bundle: Path, *args: str) -> str:
    options = [] if bundle == BUNDLE else ["--bundle", str(bundle)]
    return shlex.join(["python", f"wiki/scripts/{script}.py", *options, *args])


def print_translation_next_step(bundle: Path, paper: Path):
    command = workflow_command("wiki", bundle, "translation-prompt", str(paper))
    print(f"中文译本由当前会话的 LLM 生成或更新。获取当篇提示词：{command}")


IDEA_MIN_PAPERS = 3


def print_idea_next_step(bundle: Path, paper: Path):
    """投喂与创意分开：单篇给不出模式，够篇数才提示去跑跨篇那一步。"""
    direction = paper.parent.parent
    count = len(list((direction / "papers").glob("*/digest.md")))
    if count < IDEA_MIN_PAPERS:
        print(f"本方向已有 {count} 篇速览，未到 {IDEA_MIN_PAPERS} 篇，本次不提示生成创意。")
        print("  单篇只能给出它自己写进局限里的东西，那是全文最浅的一层；")
        print("  投喂留下的是原料：结构化的「设定」表、带位置的「待核」、结果数字。")
        return
    print(f"本方向已有 {count} 篇速览，可以跑创意层了（投喂本身不产感悟）：")
    print(f"  {workflow_command('idea_forge', bundle, 'matrix')}   # 跨篇设定矩阵")
    print(f"  {workflow_command('idea_forge', bundle, 'scan')}     # 候选材料汇总")
    print("  矩阵里所有篇取同一个值的维度是没被探索的；三种以上写法的是没统一、比不了的。")


ABBREVIATION = re.compile(r"\b[A-Z][A-Z0-9]{1,7}(?:-[A-Z0-9]{1,7}){0,2}\b")
HINT_LIMIT = 10
HINT_MINIMUM = 3
PUBLISHERS = {
    "iclr", "nips", "neurips", "icml", "cvpr", "iccv", "eccv", "aaai", "ijcai",
    "ieee", "acm", "arxiv", "springer", "pmlr", "jmlr", "tmlr", "openreview", "acl", "cvf",
}


def glossary_layers(bundle: Path, scope: Path) -> list[Path]:
    """方向表 → 领域表 → 根表。术语的已知词池是三层之和，不是只看本层。"""
    layers = []
    folder = bundle / scope
    while True:
        candidate = folder / "glossary.md"
        if candidate.is_file():
            layers.append(candidate)
        if folder == bundle:
            break
        folder = folder.parent
    return layers


def glossary_wordpool(path: Path) -> set[str]:
    """术语表里出现过的一切英文词，用于过滤已知缩写。"""
    if not path.is_file():
        return set()
    text = path.read_text(encoding="utf-8")
    return {word.casefold() for word in re.findall(r"[A-Za-z][A-Za-z0-9-]{1,}", text)}


def scaffold_specs(folder: Path, bundle: Path, by: str) -> list[Path]:
    """投喂生成的 index.md 顶部写着「本层规则：[spec.md]」，缺文件就是断链。

    骨架只能保证不断链，实质规则仍要人写——所以输出要说清 TODO 未填。
    """
    made = []
    for candidate in (folder, folder / PAPER_ASSETS):
        created = spec_tool.scaffold(candidate, bundle, by)
        if created is not None:
            made.append(created)
    return made


def scaffold_digest(folder: Path, bundle: Path, by: str) -> Path | None:
    """速览是 agent 的入口页；先生成骨架，索引才能把它列在论文首页最前。"""
    import digest as digest_tool  # 延迟导入：digest 依赖本模块的 write_lock

    return digest_tool.scaffold(folder, bundle, by)


def print_glossary_next_step(bundle: Path, paper: Path, text: str):
    """将从论文中收录写作用语交给当前会话。"""
    scope = paper.parent.parent.relative_to(bundle)
    own = bundle / scope / "glossary.md"
    print(f"请在本次会话核对并更新写作用语：{own.relative_to(bundle)}")
    print("  读本篇原文，收录反复用于描述同一概念、方法、设定或结果的术语和搭配，包括非缩写。")
    print("  沿用已有统一说法并补出处；新条目写明统一说法及原文页码。详见 AGENTS.md「从论文沉淀写作用语」。")
    known: set[str] = set()
    for layer in glossary_layers(bundle, scope):
        known |= glossary_wordpool(layer)
    counts = Counter(
        word for word in ABBREVIATION.findall(text)
        if word.casefold() not in known and word.casefold() not in PUBLISHERS
    )
    hints = [(word, count) for word, count in counts.most_common() if count >= HINT_MINIMUM][:HINT_LIMIT]
    if hints:
        print("  表外缩写线索（按频次）：" + "、".join(f"{word}×{count}" for word, count in hints))
    command = workflow_command(
        "glossary", bundle, "add", scope.as_posix(),
        "--term", "术语", "--canonical", "统一叫法",
        "--note", f"[原文第 N 页](papers/{paper.name}/{PAPER_PDF}#page=N)",
    )
    print(f"  新增条目示例：{command}")
    print("  校验：" + workflow_command("glossary", bundle, "check", scope.as_posix()))


def print_translation_prompt(bundle: Path, paper: Path) -> int:
    output = translation_dir(bundle, paper)
    manifest_path = paper / MANIFEST
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    print((bundle / TRANSLATION_PROMPT).read_text(encoding="utf-8").strip())
    print(f"\n原始 PDF：{paper / PAPER_PDF}")
    print(f"提取清单：{manifest_path}")
    print(f"原文图表：{paper / PAPER_ASSETS}")
    print(f"公共论文模板：{bundle / 'template' / 'paper.md'}")
    print(f"译本目录页：{output / 'index.md'}")
    print(f"中文总目录：{bundle.parent / HUMAN_TRANSLATIONS / 'index.md'}")
    print("\n源章节（PDF 起始页） → 译文文件")
    for name, span in manifest["sections"].items():
        filename = f"{name}.md"
        print(f"- {paper / filename}（第 {span['start'][0]} 页） → {output / filename}")
    print("\n原文校验命令：" + workflow_command("wiki_check", bundle, "--json"))
    print("译本校验命令：" + workflow_command("translation_check", bundle, str(paper)))
    return 0


def ingest_paper(args, bundle, catalog, folder, meta, checks, pages):
    if not (args.file or args.url):
        raise ValueError("投喂论文需要 --file 或 --url")
    for asset in args.asset or []:
        if not asset.is_file() or asset.name.startswith(".") or asset.suffix.lower() == ".md":
            raise ValueError(f"附件须为可读取的非 Markdown 文件: {asset}")
    if args.url:
        failure = resolve_link(args.url, folder / "index.md", bundle, {}, resource=True)
        if failure or urlsplit(args.url).scheme not in {"http", "https"}:
            raise ValueError(f"--url 需要 HTTP(S) 原文地址: {failure or args.url}")
        key = paper_key(args.url)
        for path, indexed in pages.items():
            origin = paper_origin(indexed.meta or {})
            if paper_scope(path.relative_to(bundle)) and origin and paper_key(origin) == key:
                raise ValueError(f"论文已登记: {path.parent.relative_to(bundle)}")

    log, log_text = add_log_entry(bundle, folder / "index.md", meta["title"], True, by=args.by or "workbuddy/agent")
    # 本地 --file 不需要中转目录：提取直接读原路径，归档时用 save 复制到论文目录。
    # 这同时避开部分 Windows 沙箱下 TemporaryDirectory 无法清理的问题。
    workspace = nullcontext(None) if args.file else tempfile.TemporaryDirectory(prefix="wiki-pdf-")
    with workspace as temporary:
        original = args.file or Path(temporary) / PAPER_PDF
        if args.file:
            require_pdf(original)
        else:
            try:
                download_pdf(args.url, original)
            except ValueError as exc:
                raise ValueError("URL 返回的内容不是 PDF。请提供 PDF 直链或使用 --file。") from exc
        extraction = extract_paper(original, args.section or [], args.figure or [], getattr(args, "min_image_area", 0) or 0)
        chapters = extraction.manifest["sections"]
        folder.mkdir()
        try:
            save(folder / PAPER_PDF, original)
            assets = folder / PAPER_ASSETS
            assets.mkdir()
            save(folder / MANIFEST, extraction.manifest_bytes())
            for name, image in extraction.images.items():
                save(assets / name, image)
            for asset in args.asset or []:
                save(assets / asset.name, asset)
            names = list(chapters)
            generated = []
            for i, (name, span) in enumerate(chapters.items()):
                resource = f"{PAPER_PDF}#page={span['start'][0]}"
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
                    "coverage": "partial",
                    "sources": [{"id": "pdf", "resource": resource, "title": "原始 PDF"}],
                }
                if args.url:
                    section_meta["sources"].append({"id": "original", "resource": args.url, "title": meta["title"]})
                if related:
                    section_meta["related"] = list(dict.fromkeys(related))
                path = folder / f"{name}.md"
                body = f"# {PAPER_SECTIONS[name]}\n\n[查看原始 PDF]({resource})\n\n{extraction.block(name)}"
                save(path, document_text(section_meta, body))
                generated.append(read_document(path))
            errors = []
            for page in generated:
                messages = list(entity_errors(page, *checks)) + list(link_errors(page, bundle, {}))
                errors.extend(f"{page.path.name}: {message}" for message in messages)
            errors.extend(message for _, message in paper_errors(bundle, folder, generated, {}))
            if errors:
                raise ValueError("\n".join(errors))
            by = args.by or "workbuddy/agent"
            created = scaffold_specs(folder, bundle, by)
            digest_page = scaffold_digest(folder, bundle, by)
            updates = index_updates(bundle, catalog)
            replace_files({**updates, log: log_text})
        except (OSError, ValueError, yaml.YAMLError):
            shutil.rmtree(folder)
            raise
    print(f"已投喂 {folder.relative_to(bundle)}，提取 {len(chapters)} 个章节和 {len(extraction.images)} 个图表文件。")
    if created:
        names = "、".join(path.relative_to(bundle).as_posix() for path in created)
        print(f"已补 {len(created)} 份 spec 骨架（避免索引顶部断链）：{names}")
        print("  骨架只是占位，TODO 未填等于这一层没有规则。按本层最容易犯的错补实质条款。")
    if digest_page:
        print(f"已生成速览骨架（coverage: stub）：{digest_page.relative_to(bundle).as_posix()}")
        print("  主张、设定、关键数字、局限、待核填完之前，它不能被当结论引用。填写指令：")
        print(f"  {workflow_command('digest', bundle, 'prompt', str(folder))}")
    print_translation_next_step(bundle, folder)
    print_glossary_next_step(bundle, folder, "\n".join(extraction.chapters.values()))
    print_idea_next_step(bundle, folder)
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
        return ingest_paper(args, bundle, catalog, path, meta, (shared_schema, local_schema), pages)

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


def refresh_extraction(args, bundle: Path, catalog: dict) -> int:
    folder = args.paper.resolve()
    if not folder.is_relative_to(bundle) or paper_scope((folder / "abstract.md").relative_to(bundle)) is None:
        raise ValueError("请指定 Wiki 内的论文目录")
    assets = folder / PAPER_ASSETS
    manifest = folder / MANIFEST
    if any(not path.resolve().is_relative_to(bundle) for path in (assets, manifest, folder / PAPER_PDF)):
        raise ValueError("论文数据路径越出 bundle")
    pages = {path.stem: read_document(path) for path in folder.glob("*.md") if path.stem in PAPER_SECTIONS}
    if not pages:
        raise ValueError("论文目录缺少章节页")
    previous_sections, previous_figures, previous_area = (
        extraction_requests(manifest) if manifest.exists() else (list(pages), [], 0)
    )
    extraction = extract_paper(
        folder / PAPER_PDF,
        args.section or previous_sections,
        args.figure or previous_figures,
        getattr(args, "min_image_area", 0) or previous_area,
    )
    if set(pages) != set(extraction.chapters):
        raise ValueError("重新提取须保留现有章节集合，请用 --section 对应现有文件")
    updates = {manifest: extraction.manifest_bytes()}
    updates.update({assets / name: image for name, image in extraction.images.items()})
    for name, page in pages.items():
        metadata = page.meta
        resource = f"{PAPER_PDF}#page={extraction.manifest['sections'][name]['start'][0]}"
        previous = metadata["resource"]
        metadata["resource"] = resource
        for source in metadata["sources"]:
            if source.get("resource") == previous:
                source["resource"] = resource
        block = extraction.block(name)
        if BEGIN in page.body and END in page.body:
            start, _, rest = page.body.partition(BEGIN)
            _, _, end = rest.partition(END)
            body = start + block + end
            body = body.replace(f"[查看原始 PDF]({previous})", f"[查看原始 PDF]({resource})", 1)
        else:
            heading, _, note = page.body.strip().partition("\n\n")
            note = note.removeprefix(f"[查看原始 PDF]({previous})").strip()
            body = f"{heading}\n\n[查看原始 PDF]({resource})\n\n{block}"
            if note:
                body += f"\n\n## 阅读笔记\n\n{note}"
        updates[page.path] = document_text(metadata, body)

    def validate_and_refresh():
        updated = [read_document(page.path) for page in pages.values()]
        errors = [message for _, message in paper_errors(bundle, folder, updated, {})]
        errors.extend(error for page in updated for error in link_errors(page, bundle, {}))
        if errors:
            raise ValueError("\n".join(errors))
        replace_files(index_updates(bundle, catalog))

    replace_files(updates, after=validate_and_refresh)
    print(f"已重新提取 {len(pages)} 个章节和 {len(extraction.images)} 个图表文件。")
    print_translation_next_step(bundle, folder)
    print_glossary_next_step(bundle, folder, "\n".join(extraction.chapters.values()))
    print_idea_next_step(bundle, folder)
    return 0


def extraction_arguments(parser):
    parser.add_argument("--section", action="append", metavar="NAME[=PAGE[:LINE]]",
                        help="选择章节与起始位置，可重复。投喂时省略会识别 PDF 中的标题。")
    parser.add_argument("--figure", action="append", metavar="NAME=SECTION,PAGE,L,T,R,B",
                        help="裁切完整图表，可重复。坐标为 PDF 点数，从页左上角计算。")
    parser.add_argument("--min-image-area", type=int, default=0, metavar="N",
                        help="跳过像素面积小于 N 的嵌入图像。用于被切成上千条窄条的大位图"
                             "（碎片读不出内容，逐张归档只会污染 assets）。省略时为 0，行为与既有归档一致。")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=BUNDLE)
    commands = parser.add_subparsers(dest="command", required=True)
    indexing = commands.add_parser("index", help="生成全库索引")
    indexing.add_argument("--check", action="store_true")
    extracting = commands.add_parser("extract", help="从已有论文的 PDF 重新提取原文与图片")
    extracting.add_argument("paper", type=Path)
    extraction_arguments(extracting)
    translating = commands.add_parser("translation-prompt", help="输出供当前会话模型使用的当篇中文译本提示词")
    translating.add_argument("paper", type=Path, help="Wiki 内的论文目录")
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
            extraction_arguments(editor)
        else:
            editor.add_argument("--source", help="个人思考的主要来源路径或 URL")
    args = parser.parse_args()
    bundle = args.bundle.resolve()
    catalog = load_config(SCHEMA / "catalog.yaml")
    try:
        if args.command == "index" and args.check:
            return refresh(bundle, catalog, check=True)
        if args.command == "translation-prompt":
            return print_translation_prompt(bundle, args.paper.resolve())
        with write_lock(bundle):
            if args.command == "index":
                return refresh(bundle, catalog)
            if args.command == "extract":
                return refresh_extraction(args, bundle, catalog)
            return create(args, bundle, catalog)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
