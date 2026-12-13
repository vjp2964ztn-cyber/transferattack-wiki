---
type: Problem
title: CWT 的符号 N 兼指块数与变换副本数，表 4 图注与表 A2 的 US-MM 行也互相矛盾
description: 对照 CWT 论文 PDF 第 4、7、13 页，记录三处影响读数与复现的问题：符号 N 的两种含义、表 4 把代理写成 classifier、表 A2 一行疑似复制；并记 Mean 列口径未说明。
problem_type: P-CONFLICT
problem_state: open
severity: medium
status: draft
tags: [verification, table, notation]
generated:
  by: workbuddy/agent
  at: 2026-12-06T14:30:00+08:00
sources:
- id: eq9
  resource: /adversarial-examples/input-transformation-based/papers/component-wise-transformation/paper.pdf#page=4
  title: 第 3.3 节第 4 步与式 (9)(11)
- id: table4
  resource: /adversarial-examples/input-transformation-based/papers/component-wise-transformation/paper.pdf#page=7
  title: 表 4（Diffure）与图注
- id: tableA2
  resource: /adversarial-examples/input-transformation-based/papers/component-wise-transformation/paper.pdf#page=13
  title: 表 A2（NRP，CNN 代理）
- id: table1
  resource: /adversarial-examples/input-transformation-based/papers/component-wise-transformation/paper.pdf#page=6
  title: 表 1（CNN 代理主表）与 Mean / Std. Dev. 列
related:
- /adversarial-examples/input-transformation-based/papers/component-wise-transformation/experiment.md
- /adversarial-examples/input-transformation-based/papers/component-wise-transformation/method.md
- /adversarial-examples/input-transformation-based/papers/component-wise-transformation/appendix.md
- /adversarial-examples/thoughts/problems/P-0003-ni-fgsm-paper-parameters.md
- /adversarial-examples/thoughts/problems/P-0008-fro-cwt-sid-row-conflict.md
---

# P-0004 CWT 的符号 N 兼指块数与变换副本数，表 4 图注与表 A2 的 US-MM 行也互相矛盾

## 现象

四处，都可单独核对：

1. **符号 N 在同一节里指两件不同的事**。§3.3 第 4 步写 "Let N be the total number of blocks, and let R ⊆ {1, 2, . . . , N} denote the indices of k randomly selected blocks"——这里 N 是**块的总数**。[^eq9] 但紧接着的式 (11) 写 "we compute the average gradient over N transformed images"、`g¯ = 1/N Σ_{i=1}^{N} ...`，同页算法 1 的 Require 也把 N 列为 "number of transformed images"——这里 N 是**变换副本数**。[^eq9] 按实验设置 n=2，块总数是 $n^2=4$；而副本数 N=20。两个量不相等，同一个符号承担了两个含义。

2. **表 4 的图注把代理写成 classifier**。图注为 "Table 4. Attack success rates (%) ... under Diffure. The classifier is RN-101."[^table4] 但表 4 的 8 列分别是 RN-18、RN-101、RX-50、DN-121、ViT-B、PiT-B、ViF-S、Swin-T 八个受害模型，且 RN-101 列的 CWT 值是 56.7、BSR 是 45.5，远不是白盒该有的接近 100%。所以 RN-101 在这里是**代理**，不是被攻击的 classifier。同一节的表 5、表 6 没有类似图注，只有表 4 这么写。

3. **表 A2 中 RN-101 代理组的 US-MM 行与 RN-18 代理组的 US-MM 行逐格相同**。两行都是 `99.4* 46.6 51.3 76.2 21.5 29.3 39.5 42.6 50.8 25.5`，连 `*`（白盒标记）都标在 RN-18 列。[^tableA2] 表 A2 是 NRP 防御下、四个 CNN 代理各一组，US-MM 在 RN-101 组不可能与 RN-18 组完全一致——尤其 RN-18 组的 99.4 是白盒值，RN-101 代理时 RN-18 列应该是黑盒迁移率。疑为复制粘贴。

4. **Mean 列是否含代理自身的白盒格，全文未说明**。表 1 的 8 列是 4 个 CNN + 4 个 Transformer，代理自身那一格标 `*` 且值接近 100（如 RN-18 代理的 RN-18 列 = 100\*）。Mean 是这 8 格的算术平均，因此**含白盒格**。这一点对读数有实质影响：白盒格对所有方法都接近 100，既抬高均值也压低标准差，而论文用"highest mean ASR and lowest standard deviation"作为主结论。[^table1]

## 影响

- 第 1 条：按式 (9) 的写法，$k$ 是"从 N 个块里抽"，$k=2$ 意味着从 4 个块里抽 2 个；但若把 N 读成 20，就会读成"从 20 个块里抽 2 个"，而 n=2 时根本没有 20 个块。复现时按哪种读法实现，旋转块的比例差 5 倍。这是四处里最影响复现的一条。
- 第 2 条：读者若按图注理解，会把表 4 读成白盒攻击结果，从而低估这组防御实验的意义；也可能误以为 RN-101 列是白盒、把 56.7 当成"防御下白盒成功率"。
- 第 3 条：US-MM 是表 A2 的基线之一。若该行确为复制错误，则 RN-101 组 US-MM 的真实值未知，CWT 相对 US-MM 的领先幅度在该组无法核对。它还会让"US-MM 在 RN-101 代理下比在 RN-18 代理下更强"这种不存在的结论被读出来。
- 第 4 条：按领域 R2.3「白盒与黑盒分开报」，把两者放进同一均值并按该均值排序，读者会把"白盒能打穿"误读成"迁移得好"。本篇的 +3.4 点平均领先正是这个口径下的数字。

## 证据

- PDF 第 4 页，§3.3 第 4 步的 N 定义、式 (9) 与式 (11)；PDF 第 5 页算法 1 的 Require 行。[^eq9]
- PDF 第 7 页表 4 及其图注（"The classifier is RN-101"）。[^table4]
- PDF 第 13 页表 A2，RN-18 组与 RN-101 组的 US-MM 行。两行 10 个数字逐格相同。[^tableA2]
- PDF 第 6 页表 1 的 8 列结构与 `*` 标记；`*` 所在列即代理自身。[^table1]

## 建议处理

1. 符号 N：按本库用词分别写成「块总数 $n^2$」与「变换副本数 N」，引用式 (9) 时注明原文用 $N$ 指块数。不改原文。
2. 表 4 图注：按本库用词写成"代理为 RN-101"，并在速览里注明原文用词是 classifier。不改原文。
3. 表 A2 的 US-MM 行：取得作者勘误或代码输出前，引用表 A2 的 US-MM 一律标注"该行疑与 RN-18 组重复，数值待核"。
4. Mean 列：引用本篇任何 Mean 值时必须同时说明"8 格含代理自身白盒格"；需要纯黑盒迁移率时另算 7 格并写明口径。库内已有一处自算（RN-18 代理 7 格平均 82.2 vs BSR 78.4），可作为口径示范。

## 关闭条件

取得作者勘误、带版本记录的官方代码输出，或与论文表格对应的原始结果文件，确认符号 N 在式 (9) 与式 (11) 中的所指、表 4 图注中 classifier 的指代、表 A2 的 US-MM 行取值、以及 Mean 列的确切口径。四者缺一，本条保持 `open`。

## 进展

2026-12-06 建立本条，四处均已按 PDF 页码核对，未改原文。

[^eq9]: [原始 PDF 第 4 页](../../input-transformation-based/papers/component-wise-transformation/paper.pdf#page=4)
[^table4]: [原始 PDF 第 7 页](../../input-transformation-based/papers/component-wise-transformation/paper.pdf#page=7)
[^tableA2]: [原始 PDF 第 13 页](../../input-transformation-based/papers/component-wise-transformation/paper.pdf#page=13)
[^table1]: [原始 PDF 第 6 页](../../input-transformation-based/papers/component-wise-transformation/paper.pdf#page=6)

