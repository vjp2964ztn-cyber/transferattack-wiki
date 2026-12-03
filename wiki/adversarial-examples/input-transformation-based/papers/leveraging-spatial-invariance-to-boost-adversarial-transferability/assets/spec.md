---
type: Spec
title: 图表附件 · 本层规则
description: 图表必须能由归档 PDF 重抽得到；本目录不含判断规则。
status: stable
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-03T19:58:00+08:00
review_after: 2027-06-01
confirmed:
  by: human:Lianxu
  at: 2026-12-03T20:23:29+08:00
---

# 图表附件

本目录放从归档 `paper.pdf` 抽取的图表，**不含判断规则**。本篇共归档 14 个图表文件，文件名与 `extraction.json` 的记录一一对应。

每张图都必须能由 `paper.pdf` 重新抽取得到。

## R5 禁止

1. **手工修图、裁剪、加标注**。校验按像素比对归档 PDF 的重抽结果，改过的图会直接报错；需要标注就写在章节页正文里。
2. **用外部截图替换归档结果**。截图的来源不可审计，也无法确认它对应哪一页、哪一版。
3. **改文件名**。`extraction.json` 按名字引用图片，改名等于断链，而断链在图表页面上不会显示为错误。
