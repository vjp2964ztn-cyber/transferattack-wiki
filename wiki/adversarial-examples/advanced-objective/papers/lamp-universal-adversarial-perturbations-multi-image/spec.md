---
type: Spec
title: lamp-universal-adversarial-perturbations-multi-image · 本层规则
description: LAMP 的五个损失项、权重、约束与消融证据在本论文页内如何记录；白盒行不参与黑盒结论。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-15T19:41:38+08:00
review_after: 2027-06-01
---

# lamp-universal-adversarial-perturbations-multi-image · 本层规则

全库通用规则见 [spec](../spec.md)，方向与论文层规则见 [papers/spec](../spec.md)。本层只约束 LAMP 这一篇的页面。

## R4 归属

**进本层**：五个损失项（`L_lm`、`L_dec`、`L_h`、`L_ctg`、`L_ias`）的构造、权重 λ1–λ5、`|δ|=2` 与 ε=12/255 的约束、Mantis-CLIP 代理上的优化设置（20 epoch、批 128、AdamW），以及它们在 Table 3、Table 7、Table 12、Fig. 3 上的消融。这些改动落在被优化的量上，归 advanced-objective。

**不进本层**：Mantis-CLIP 的模型架构与 Mantis 系列模型能力（属 model-related）；query-based 防御对比（Table 2/8）只作实验记录，写在 `experiment.md` 与 `digest.md`，不写成 LAMP 的机制贡献；单图 VQA / captioning 泛化（Table 4、Table 9）同样只作实验记录。

判据：把 AdamW 换成朴素梯度上升、冻结的代理不动，只保留 `L_adv` 的形式，LAMP 的主张仍成立，则写进本层；一段话只在描述训练调度、防御或任务泛化，移到实验或上级方向。

## R2 不算证据

1. **把白盒行算进黑盒平均**。Table 1 的 Overall 含 Mantis-CLIP 行（代理本身，阴影行，非 zero-shot）。引用 75.8% / +19.5 点时必须同时说明含白盒行，并给出黑盒 6 行复算值 76.45% / 57.05% / +19.40 点（按 Table 6）。按域 R2.3，白盒行不能当迁移证据。
2. **把 Table 3 的成对去项当单因子消融**。只有去掉 `L_ias` 是单独一项（73.43→70.32）；`L_dec` 与 `L_ctg`、`L_h` 与 `L_ias` 等成对去掉，且没有不带 `L_lm` 的组合。按方向 R2.1，除 `L_ias` 外各项贡献不能单独归因。
3. **用同表或互引的数字相互替换**。Table 3 与 Table 7 对 lm+dec+h+ctg 给出两组不同数值；Table 4 的 Mantis Eval 70.32 与主表 73.43 不同；Table 2 与 Table 8 逐格相同。引用时按原文照录并标注冲突，不替作者择一。
4. **把「significantly」和单次结果当统计结论**。全文未报种子、方差或检验；任何「显著优于」只能写成 `[作者]` 的说法。
5. **只报 ASR 当作目标函数行为的证据**。方向 R2.3 要求损失轨迹、梯度范数或收敛迭代数；Appendix L 的 CI（0.14→0.31）与梯度相似度只覆盖 `L_ctg` 与 `L_ias`。
6. **把 「first」 去掉限定词**。原文是「first adversarial attack targeting multi-image MLLMs to our knowledge」，Related Work 已列 AnyDoor、MLAI 等多图攻击；只能照抄限定范围，不写成「首个多图 MLLM 攻击」。

## R5 禁止

1. **把 Table 1 的 Overall 写成黑盒迁移率**：75.8% 是 7 个目标模型（含代理）的均值，不是 6 个黑盒模型的迁移率。
2. **把 λ4=λ5=1.2 写成调参结论**：Appendix J 只在 Mantis-CLIP / Mantis-Eval 上比较全 1（72.9%）与 1.2（73.43%）两点；写成「最优权重」或「网格搜索结果」都超出原文。
3. **抹平 Table 3 与 Table 7、Table 4 与 Table 6、Table 2 与 Table 8 的不一致**：各按原文照录，冲突写进 `digest.md` 的待核，不就地改数字。
4. **把 336×336 扰动说成已验证跨分辨率通用**：原文只说学习到的扰动形状为 336×336，如何适配其他目标 MLLM 的预处理未说明。
