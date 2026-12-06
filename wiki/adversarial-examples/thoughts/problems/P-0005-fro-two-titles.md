---
type: Problem
title: FRO 论文存在两套标题，v1 的文件名与元数据标题仍留在归档件里
description: 归档 PDF 的文件名与 /Title 元数据写 v1 标题，正文第 1 页写 v2 标题，图 2 内还残留 7 处 v1 方法名标签。影响标题引用与检索召回。
problem_type: P-CONFLICT
problem_state: open
severity: low
status: draft
tags: [verification, metadata]
generated:
  by: workbuddy/agent
  at: 2026-12-06T14:30:00+08:00
sources:
- id: body-title
  resource: /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=1
  title: 正文第 1 页印刷标题
- id: pdf-meta
  resource: /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf
  title: PDF /Title 元数据与归档文件名
- id: fig2
  resource: /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=8
  title: 图 2 内残留的 v1 标签
related:
- /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/method.md
- /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/experiment.md
- /adversarial-examples/thoughts/problems/P-0003-ni-fgsm-paper-parameters.md
---

# P-0005 FRO 论文存在两套标题

## 现象

同一份归档 PDF 里有两个不同的论文标题：

- **正文第 1 页印刷的标题**：`Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks`。[^body-title]
- **PDF `/Title` 元数据与归档文件名**：`Enhancing Adversarial Transferability through Block Stretch and Shrink`。[^pdf-meta]

两者不是笔误，是版本差异。正文第 1 页日期为 July 14, 2026，页脚 arXiv 戳为 `arXiv:2511.17688v2 [cs.LG] 13 Jul 2026`；元数据 `/arXivID` 为 `https://arxiv.org/abs/2511.17688v2`、`/DOI` 为 `https://doi.org/10.48550/arXiv.2511.17688`。即：归档件是 v2 的正文，元数据标题沿用了 v1。

第三处痕迹：图 2 的流程示意里仍有 7 处 `Block Stretch and Shrink` 标签，而 v2 的方法已加入 Projection Operator。[^fig2] 这说明 v1 只做分块拉伸-收缩，v2 才扩展为「Local Scaling Operator + Projection Operator」两算子并加以前端响应框架重新命名。

## 影响

1. **检索会漏召回**。按 v1 标题搜索的读者找不到本库条目，按 v2 标题搜索的读者找到目录却对不上文件名。
2. **引用会指错版本**。v1 与 v2 的方法内容不同（v1 无 Projection Operator），引用 v1 标题去描述 v2 的机制是错的。
3. **元数据工具会读错**。任何按 PDF `/Title` 自动抽取书目的脚本都会得到 v1 标题，与本库的 `paper_title` 不一致。

## 证据

- PDF 第 1 页正文标题。[^body-title]
- PDF `/Title` 元数据：`Enhancing Adversarial Transferability through Block Stretch and Shrink`；`/Author`：Quan Liu; Feng Ye; Chenhao Lu; Shuming Zhen; Guanliang Huang; Lunzhe Chen; Xudong Ke。[^pdf-meta]
- PDF 第 8 页图 2 的 7 处 `Block Stretch and Shrink` 标签。[^fig2]

## 本库的处置

按本库「按论文原题建目录」的规矩，以**正文标题**为准：目录 slug 为 `frontend-response-oriented-input-transformation`，`paper_title` 为 v2 标题，`--url` 记 `https://arxiv.org/abs/2511.17688v2`。速览的「局限」里写明两套标题并存及采信正文标题的理由。

这与 [P-0003](P-0003-ni-fgsm-paper-parameters.md) 属于同一类：论文内部存在两套写法，本库不改正文、只登记并说明取舍。

## 关闭条件

取得带版本记录的 v2 元数据（例如 arXiv 重新导出的 v2 文件，其 `/Title` 已更新），或作者勘误说明 v1 标题已废弃。届时把元数据差异记入速览并关闭本条。**不要求把归档 PDF 的元数据改成 v2**——那会破坏归档件与原文的一致性。

[^body-title]: [原始 PDF 第 1 页](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=1)
[^pdf-meta]: [归档 PDF](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf) 的文档信息字典，用 `pypdf` 读取 `/Title`。
[^fig2]: [原始 PDF 第 8 页](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=8)
