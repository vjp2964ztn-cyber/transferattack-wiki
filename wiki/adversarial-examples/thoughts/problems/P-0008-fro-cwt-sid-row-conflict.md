---
type: Problem
title: FRO 的表 1 与表 3 对 CWT、SID 两行互斥，且表 3 的 SID 行就是表 1 的 CWT 行
description: 同为 ResNet-18 代理、N=21，两表在 SIA/DeCoWA/OPS/FRO 四行上逐格相同，但 CWT 行有 8/10 列不同、SID 行有 9/10 列不同，且表 3 的 SID 行逐格等于表 1 的 CWT 行。影响「FRO 比 CWT 高多少」这个卖点的分母。
problem_type: P-CONFLICT
problem_state: open
severity: high
status: draft
tags: [verification, table, numbers]
generated:
  by: workbuddy/agent
  at: 2026-12-13T19:29:03+08:00
sources:
- id: t1
  resource: /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=15
  title: 表 1，五个源块 × 11 个受害模型，N=21
- id: t3
  resource: /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=22
  title: 表 3，ResNet-18 代理 × 12 个受害模型 × 6 档 N
related:
- /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/experiment.md
- /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/appendix.md
- /adversarial-examples/thoughts/problems/P-0006-fro-table-text-mismatch.md
- /adversarial-examples/thoughts/problems/P-0004-cwt-table-conflicts.md
---

# P-0008 FRO 的表 1 与表 3 对 CWT、SID 两行互斥

## 现象

表 1 与表 3 都是 ResNet-18 作代理、N=21，按理应给出同一组数。按 10 个共有列（RN-18、RN-50、RNX-50/RegX-50、Inc-v3、Inc-v4、ViT、PiT、Visformer、Swin、CaiT）逐行比对：

| 方法 | 10 个共有列中不一致的列数 | 说明 |
|---|---|---|
| SIA | 0 | 逐格相同 |
| DeCoWA | 0 | 逐格相同 |
| OPS | 0 | 逐格相同 |
| FRO | 0 | 逐格相同 |
| CWT | 8 | RN-50 93.2→94.2、RNX-50 93.0→92.9、Inc-v3 96.2→95.2、Inc-v4 96.9→95.6、ViT 62.2→58.7、Visformer 83.7→84.9、Swin 83.8→83.0、CaiT 72.0→71.0 |
| SID | 9 | 见下条 |

四行完全一致，说明两表同源、同一次运行；那么 CWT 与 SID 两行的差异就不是「不同实验」能解释的。

**关键现象：表 3 的 SID 行，在 10 个共有列上逐格等于表 1 的 CWT 行**（93.2 / 93.0 / 96.2 / 96.9 / 62.2 / 68.2 / 83.7 / 83.8 / 72.0，一位小数全部吻合）。表 3 只在这两列上不同：RN-101 90.3 与 VGG-16 99.0，而这两个模型在表 1 里不存在（表 1 用的是 DN-121 99.2）。[^t1][^t3]

**旁证方向一致：表 3 的加粗有 3/72 与列最大不符，3 处全部落在 CWT 上。**

- N=10、VGG-16：CWT 99.2 > FRO 99.0，却标了 FRO。
- N=10、Inc-v3：CWT 94.4 > FRO 94.1，却标了 FRO。
- N=26、VGG-16：CWT 与 FRO 同为 99.5，只标了 FRO。

三处都是「印出来的 CWT 值 ≥ FRO，但加粗判 FRO 胜」，即**加粗所依据的 CWT 数据低于印出来的 CWT 行**。这与「CWT 行被换成了另一组数」是同一个方向。

## 影响

1. **「FRO 比 CWT 高 3.83 点」的分母不确定**。3.83 是用表 1 的 CWT 行算的（10 个黑箱列，FRO 88.67% 对 CWT 84.84%）。若改用表 3 的 CWT 行，在 9 个共有黑箱列上 FRO 是 87.46%、CWT 是 82.63%，差 **4.82** 点；用表 1 的 CWT 行则是 4.22 点。方向不变（FRO 仍领先），但幅度在 4.22–4.82 之间浮动，3.83 只对应「表 1 的 10 列口径」。
2. **SID 的迁移率差出 8.5 点**。同一个 N=21、同一批共有列，表 1 的 SID 黑箱均值 74.76%、表 3 的 SID 行 83.24%，差 8.49 点。这已经不是抽样噪声能解释的量级。
3. **「FRO 的最优格数」会变**。表 1 里 ResNet-18 块唯一不归 FRO 的黑箱列是 Inc-v4（CWT 96.9 对 FRO 96.3）。若表 3 的 CWT 行（95.6）才是真的，该列也归 FRO，最优格数由 38 变 39。
4. **任何「CWT 在 FRO 的设定下得多少」的跨篇引用都要先定版本**。本篇是 CWT 的引用方之一，而 CWT 自己的表也存在冲突（见 [P-0004](P-0004-cwt-table-conflicts.md)），两处叠加后，CWT 在本篇设定下的数值目前没有可信来源。

## 证据

- PDF 第 15 页表 1 的 ResNet-18 块（6 行 × 11 列），CWT 与 SID 两行。[^t1]
- PDF 第 22 页表 3 的 N=21 组（6 行 × 12 列）。[^t3]
- 判定方法：用 pypdf 的 `visitor_text` 逐段取字体与坐标，`CMBX10`/`CMBX7` 判为加粗；表 1 的加粗与「块内逐列最大」在 55/55 列上吻合，表 3 在 69/72 上吻合（3 处不符见上）。
- 表 3 的 432 格（36 行 × 12 列）已全表解析，无歧义行。

## 两种读法都无法排除

- **读法 A：表 1 的 CWT 行错**。即表 1 的 CWT 行填进了 SID 的数值，表 3 的 CWT 行（94.2 / 90.8 / 99.3 / …）才是真的。此时表 3 的 SID 行是对的，但它又恰好等于表 1 的 CWT 行——除非两表用的是同一份 SID 数据，否则这是巧合。
- **读法 B：表 3 的 CWT 行错**。即表 3 的 SID 行是从表 1 的 CWT 行复制来的，表 1 的 CWT 行才是真的。此时表 3 的 SID 行与它相邻的 N=17（92.2）、N=26（93.9）仍然平滑，复制痕迹被 N 的单调趋势掩盖了。
- 两种读法各自都能自洽，PDF 内没有第三方数据可判（表 5 只有耗时与显存，表 4 只有 Gap/Corr）。表 1 的 SID 行（74.76%）在表 3 里找不到对应行，无论取哪种读法它都是孤儿。

## 关闭条件

- 作者提供两表的原始结果文件，或说明表 3 的 CWT/SID 行与表 1 的对应关系。
- 或取得公开代码后，按 N=21、ResNet-18 代理复现 CWT 与 SID 各一组，与两表对照。
- 关闭前，引用规则见[论文层 spec](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/spec.md) 的 R2.7：CWT/SID 的任何数值必须写明取自哪张表。

[^t1]: [原始 PDF 第 15 页](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=15)
[^t3]: [原始 PDF 第 22 页](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=22)
