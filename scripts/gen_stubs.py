#!/usr/bin/env python3
"""为 OKF bundle 批量生成占位概念页（coverage: stub）。

用法:
    python3 scripts/gen_stubs.py --dry-run   # 看会生成/覆盖哪些
    python3 scripts/gen_stubs.py             # 只补缺失的
    python3 scripts/gen_stubs.py --force     # 覆盖已存在的占位页（不动已有正文的页）

已有正文的页面在 SKIP 里，任何模式都不会被覆盖。
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

BUNDLE = Path(__file__).resolve().parent.parent / "docs" / "wiki"
NOW = "2026-12-02T12:00:00+08:00"
STALE = "2027-06-02T00:00:00+08:00"

SKIP = {
    "methods/fgsm", "methods/i-fgsm", "methods/mi-fgsm", "methods/tim",
    "models/resnet50",
}

METHOD_BODY = """# {title}

> 占位页。按 [模板](/meta/templates/method.md) 补齐六段，把 `coverage` 改成 `partial`。
> 补之前先确认 `resource` 指向的真实实现路径，见 [代码地图](/meta/codebase-map.md)。

## 一句话

待补。

## 做法

待补。

## 关键参数

| 参数 | 论文值 | 代码默认值 | 影响 |
|---|---|---|---|
| | | 待核对 | |

## 迁移性证据

| 代理 → 受害 | 本方法 | 基线 | Δ | 出处 |
|---|---|---|---|---|
| | | | | |

## 已知失效场景

待补。

## 与相邻方法的差异

待补。
"""

MODEL_BODY = """# {title}

> 占位页。按 [模板](/meta/templates/model.md) 补齐，尤其是输入预处理四项。

## 一句话

待补。

## 架构与关键性质

待补。

## 输入预处理

| 项 | 值 | 源码位置 |
|---|---|---|
| resize | 待核对 | |
| crop | 待核对 | |
| mean / std | 待核对 | |
| 输入范围 | 待核对 | |

## 在评测中的用法

待补。

## 已知问题

待补。
"""

METHODS = [
    ("ni-fgsm", "NI-FGSM", ["gradient-based", "nesterov"]),
    ("pi-fgsm", "PI-FGSM", ["gradient-based", "patch-wise"]),
    ("vmi-fgsm", "VMI-FGSM", ["gradient-based", "variance-tuning"]),
    ("vni-fgsm", "VNI-FGSM", ["gradient-based", "variance-tuning"]),
    ("emi-fgsm", "EMI-FGSM", ["gradient-based", "sampling"]),
    ("ai-fgtm", "AI-FGTM", ["gradient-based", "adam"]),
    ("gra", "GRA", ["gradient-based", "neighborhood"]),
    ("gnp", "GNP", ["gradient-based", "regularization"]),
    ("mig", "MIG", ["gradient-based", "integrated-gradient"]),
    ("fgsra", "FGSRA", ["gradient-based", "frequency"]),
    ("anda", "ANDA", ["gradient-based", "distribution"]),
    ("mef", "MEF", ["gradient-based", "flat-region"]),
    ("dim", "DIM", ["input-transformation", "diversity"]),
    ("sim", "SIM", ["input-transformation", "scale"]),
    ("admix", "Admix", ["input-transformation", "mixup"]),
    ("odi", "ODI / SU / IDAA", ["input-transformation"]),
    ("aa", "AA", ["objective", "robustbench"]),
    ("potrip", "PoTrip", ["objective", "triplet"]),
    ("logit", "Logit / Logit-Margin", ["objective", "logit"]),
    ("cfm", "CFM", ["objective", "feature-mixup"]),
    ("fft", "FFT", ["objective", "frequency"]),
    ("ttp", "TTP", ["generative", "targeted"]),
    ("m3d", "M3D", ["generative", "meta-learning"]),
    ("aim", "AIM", ["generative", "attention"]),
    ("sasd-ws", "SASD-WS", ["ensemble", "spectrum"]),
    ("rfcoa", "RFCoA", ["ensemble", "random-feature"]),
]

MODELS = [
    ("vit-b16", "ViT-B/16", ["transformer", "victim"]),
    ("swin-b", "Swin-B", ["transformer", "victim"]),
    ("pit", "PiT / Visformer", ["transformer", "victim"]),
]


def render(kind: str, cid: str, title: str, tags: list[str], body: str) -> str:
    fm = (
        "---\n"
        f"type: {kind}\n"
        f"title: {title}\n"
        "description: 占位页，尚未整理内容。\n"
        f"tags: [{', '.join(tags)}]\n"
        "coverage: stub\n"
        "generated:\n"
        "  by: workbuddy/agent\n"
        f"  at: {NOW}\n"
        "status: draft\n"
        f"stale_after: {STALE}\n"
        "---\n\n"
    )
    return fm + body.format(title=title)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="覆盖已存在的占位页")
    args = ap.parse_args()

    if not BUNDLE.is_dir():
        print(f"找不到 bundle: {BUNDLE}", file=sys.stderr)
        return 2

    plan = []
    for slug, title, tags in METHODS:
        cid = f"methods/{slug}"
        plan.append((BUNDLE / f"{cid}.md", cid, render("AttackMethod", cid, title, tags, METHOD_BODY)))
    for slug, title, tags in MODELS:
        cid = f"models/{slug}"
        plan.append((BUNDLE / f"{cid}.md", cid, render("Model", cid, title, tags, MODEL_BODY)))

    written = skipped = 0
    for path, cid, text in plan:
        if cid in SKIP:
            skipped += 1
            continue
        if path.exists() and not args.force:
            skipped += 1
            continue
        if args.dry_run:
            action = "覆盖" if path.exists() else "创建"
            print(f"[dry-run] {action} {path.relative_to(BUNDLE.parent.parent).as_posix()}")
        else:
            path.write_text(text, encoding="utf-8")
        written += 1

    verb = "将写" if args.dry_run else "已写"
    print(f"{verb} {written} 个占位页，跳过 {skipped} 个。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
