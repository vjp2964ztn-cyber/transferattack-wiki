---
type: Problem
title: 方法页覆盖不足，stub 占绝大多数，检索会大面积落空
description: 30 个方法页里只有 4 个有正文，其余为占位，检索命中后无法给出内容。
tags: [coverage]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:52:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
sources:
  - id: check
    resource: repo://scripts/wiki_check.py
    title: 覆盖率统计输出
problem_type: P-GAP
problem_state: open
severity: medium
---

# P-0001 方法页覆盖不足

## 现象

`/methods/` 登记 30 个方法，仅 4 个（FGSM / I-FGSM / MI-FGSM / TIM）有正文，其余 `coverage: stub`。模型页 4 个中仅 ResNet-50 有正文。实验记录、已验证结论均为 0。

## 影响

- 检索命中 stub 时只能回答"此处待补"。
- 更隐蔽的后果：stub 页面存在会让 agent 误以为"这个方法已被记录"，从而不去读代码，输出质量反而低于直接读代码。

## 证据

`python3 scripts/wiki_check.py` 的覆盖率统计，以及 `/methods/index.md` 的 coverage 列[^check]。

## 建议处理

按**被引用频次**排序填充，不按目录顺序：

1. 先补作为基线被反复比较的：NI-FGSM、VMI-FGSM、DIM——它们出现在最多其他页面的「与相邻方法的差异」里。
2. 再补结论有争议的：VMI / VNI 系列。
3. 最后补生成式（TTP / M3D / AIM）——与主线独立性高。

每补一页必须同时填 `resource` 与至少一条带 `id` 的 `sources`，否则不解除 stub。

## 关闭条件

stub 比例 < 30%，且被 `/findings/` 引用的方法页全部为 `coverage: full`。

## 进展

2026-12-02 建立本条，未开始。

[^check]: `scripts/wiki_check.py` 输出中的「方法页」一行。
