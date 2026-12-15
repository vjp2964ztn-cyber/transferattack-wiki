---
type: Spec
title: sadca-semantic-augmented-dynamic-contrastive-attack · 本层规则
description: SADCA 的对比损失、权重 λ=0.2、动态交互与语义增强在本论文页内如何记录；白盒源列不计入黑盒平均，Table 8/9 异常格不引用。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-15T20:25:00+08:00
review_after: 2027-06-01
---

# sadca-semantic-augmented-dynamic-contrastive-attack · 本层规则

全库通用规则见 [spec](../spec.md)，方向与论文层规则见 [papers/spec](../spec.md)。本层只约束 SADCA 这一篇的页面。

## R4 归属

**进本层**：式 (2)–(6) 的对比损失构造（正样本 `v_p`/`T_p`、K 个负样本、λ=0.2、动态外循环 I=5 交替更新图像与文本）、式 (7)–(8) 语义增强模块（图像 Crop/Resize 加随机 `A_s`、文本 Concat，S=10）如何进入内层更新、εv=8/255 与 εt=1/W=10 的约束集合，以及它们在 Fig. 3、Fig. 4、Table 4、Table 6 上的消融。改动落在被优化的量与每次前向的损失上，按主要贡献归 advanced-objective。

**不进本层**：VLP 模型（ALBEF/TCL/CLIPViT/CLIPCNN）架构、预训练数据与下游任务定义（属 model-related）；BERT-Attack 文本攻击的实现与 Co-Attack/SGA/DRA/SA-AET 的机制；跨任务（VG/IC）与 LVLM（GPT-5 等）的评测结果只写在 `experiment.md` 与 `digest.md`，不是本层目标函数的证据。

判据：把动量 sign 更新换成朴素梯度上升、`FI/FT` 与数据不动，式 (2)–(8) 的损失与增强仍在，则写进本层；一段话只在描述模型结构、文本攻击或跨任务评测，移到实验或上级方向。**交叉归属**：SA 模块同时命中 input-transformation 方向 R4（每次迭代前向发生变换、论文称其改变梯度），引用时必须标明这条交叉；不得把 SADCA 写成「输入变换方法」，也不得把 Table 6 的 DCI+DIM/SIA/BSR 比较当成 DIM/SIA/BSR 三种方法之间的结论。

## R2 不算证据

1. **把源模型白盒列算进黑盒平均或当迁移结果**。Table 1/5 每行含源模型自己的列（100/100 等）；Average 列只对三个黑盒目标平均。按域 R2.3，黑盒结论只能取 Average 或目标列；复算：Table 1 四源均值 SADCA 81.96/84.68 vs SA-AET(LI)+SIA 76.25/80.60，Table 5 为 88.96/90.52 vs 86.19/88.39。
2. **引用 Table 8/9 中破坏 R@1 ≥ R@5 ≥ R@10 的格子**。至少两处：Table 8 ALBEF→CLIPViT 的 SGA(LI) TR 为 4.36/15.47/10.06；Table 9 CLIPCNN→CLIPViT 的 SGA+SIA IR 为 54.41/36.72/38.96；Table 9 同源 DRA IR 为 48.47/99.47/17.89（与 Table 8 同源 DRA TR 三格逐字相同）。只能标注异常，不得拿来算均值或差距。
3. **把 Table 4 与 Table 1 当同一配置复现**。Table 4（CLIPCNN 源）四种策略每格低于 Table 1 同源 SADCA（如 ALBEF 45.15/57.48 vs 49.43/60.55），且作者「random 最好」只在 4/6 列成立（ALBEF IR 57.48 < 策略 3 的 58.40；CLIPViT IR 79.06 < 79.22）。引用 Table 4 只能当「策略间相对趋势」。
4. **把 Fig. 4 柱高当精确消融值**。Fig. 4 只有九根柱、无 y 轴数值标签，CI/DI/SA 的单去项只给趋势；按方向 R2.1，分项归因只有柱图与 Fig. 3 曲线，缺数字表。
5. **用「只报 ASR」证明目标函数行为**。方向 R2.3 要求损失轨迹、梯度范数、收敛迭代数；本篇只有 ASR 与下游指标，没有目标函数的可观测量。
6. **把单次运行与「significantly/consistently」当统计结论**。全文无种子、方差、置信区间或检验；只能写成 `[作者]` 的说法。
7. **把迭代数对齐当算力对齐**。SADCA 50 步 × S=10 增强视图约 500 次图像前向；SGA(LI)+SIA 的 SIA N 本篇未给、其余基线 J=10。只有 Table 7 在 ALBEF 源给 6 个方法的墙钟与显存，且未覆盖 PGD/BERT-Attack/Co-Attack。

## R5 禁止

1. **把源列白盒 ASR 与 Average 黑盒 ASR 混说**：Table 1/5 的「100/100」「99.58」是源模型这一列，不是迁移到黑盒的 88.35/88.92。
2. **替作者改公式**：式 (2) 的 argmax 内 `v`、Algorithm 1 第 6 行的 `I_n`、式 (5) 的 `T'_i` 与 `T_p` 切换均照录；解释性修正只能写进 `digest.md` 的待核，不写进章节页。
3. **把未给的超参补成具体值**：`M`（配对文本数）、SIA 的 N、负样本是否每步重抽、文本候选表 W 的 10 个词如何选，原文没写就不填。
4. **抹平 Table 4、Table 8、Table 9 的内部矛盾**：按原文照录并在 `digest.md` 待核标注，不就地改数字、不做平均替代。
5. **把 SA 模块与 SIA/DIM/BSR 混同**：SA 是「图像 Crop 0.4–0.8 面积后 Resize + 随机 A_s」与「文本 Concat」两部分，Table 6 只比了「固定 DCI 替换 SA」，不能说成 SA 在所有格子都优于 SIA/BSR（ALBEF→TCL 的两行反例在 `digest.md`）。
