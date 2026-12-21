---
type: Hypothesis
title: H-0001 MI-FGSM 在 ViT 上的增益主要来自 DIM，而非动量
description: 用动量与 DIM 的四组对照检验在 ViT 上观察到的迁移增益，记录混淆因素和判定标准。
tags: [hypothesis, vit, dim, ablation]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:48:00+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
sources:
  - id: note
    resource: ../notes/dim-confound.md
    title: 来源感悟
  - id: impl-i
    resource: ../codebase-map.md
    implementation_hint: transferattack/attack/gradient_method/i_fgsm.py
    title: I-FGSM 实现
  - id: impl-mi
    resource: ../codebase-map.md
    implementation_hint: transferattack/attack/gradient_method/mi_fgsm.py
    title: MI-FGSM 实现
related:
  - /adversarial-examples/thoughts/notes/dim-confound.md
  - /adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/method.md
---

# H-0001 动量的独立贡献

## 猜想

在代理 ResNet-50、T=10、ε=16/255、untargeted、1000 张 ImageNet 子集的条件下，对受害 ViT-B/16：

| 条件 | 预期 |
|---|---|
| 动量主效应（关掉 DIM 后的 MI−I 差值） | ≤ 2 个百分点 |
| DIM 主效应（关掉动量后的 DIM 开关差值） | ≥ 动量主效应 |

若成立，说明纯动量对 ViT 迁移几乎无用，此前的增益主要被 DIM 解释。

## 为什么可能是真的

ViT 的 patch embedding 对空间位置敏感，DIM 的随机 resize+pad 直接作用于位置多样性；动量只作用于梯度的时间稳定性。两者机制不重叠，但实验里总被绑在一起测[^note]。

原笔记也提出 TIM 单独在 ViT 上的表现值得核对[^note]。

## 怎么验证

四格对照，只改开关，其余全固定：

```bash
# 1) I-FGSM，无 DIM
python main.py --input_dir ./data --output_dir adv/i_nodim --attack ifgsm --model resnet50
# 2) MI-FGSM，无 DIM
python main.py --input_dir ./data --output_dir adv/mi_nodim --attack mifgsm --model resnet50
# 3) I-FGSM + DIM
python main.py --input_dir ./data --output_dir adv/i_dim --attack ifgsm_dim --model resnet50
# 4) MI-FGSM + DIM
python main.py --input_dir ./data --output_dir adv/mi_dim --attack mifgsm_dim --model resnet50

# 统一评估（每个目录跑一次）
python main.py --input_dir adv/mi_dim --output_dir adv_eval/mi_dim --eval
```

> 命令中的 attack 名以 `transferattack/attack/__init__.py` 注册表为准，需先核对。四组必须共用同一批样本与同一随机种子。

## 成本全景

| 阶段 | BP | 图数 | 折合标准实验 | 墙钟（T4 实测，2026-12-04） |
|---|---|---|---|---|
| 攻击 | 4×10⁴ | 4 × 1000 | 4 | 约 5 分钟 |
| 评估 | 0（纯前向） | 4 × 1000 × 7 模型 | — | 约 3 分钟 |

BP = `T × N × 图数 × 格数` = 10 × 1 × 1000 × 4。四格 N=1，所以每图 10 BP，与标准实验同价，四格合起来正好 4 个标准实验。评估阶段只做前向，不计 BP；2.8×10⁴ 次前向按同一吞吐折算约 3 分钟（前向约为反传的 1/3 成本，这里取保守值）。

墙钟来自 [T4 标定记录](../notes/calibration-t4-2026-12-04.md)：`10x1` 是 15.8 图/秒，1000 张 1.1 分钟。这是**最乐观下界**——标定脚本没有数据加载与落盘，真实 `main.py` 会慢一些。

**量级建议：轻。** 4 个标准实验，是 [H-0002](H-0002-budget-split.md) 探路阶段（24 个）的六分之一、确认阶段（120 个）的三十分之一。这是库里最便宜的一条猜想，却卡在最基础的代码映射上——[P-0002](../problems/P-0002-code-mapping-missing.md) 一关，它立刻可跑。

## 影响

若成立，**在 ViT 代理上报告 MIM 增益的结论都要重做归因**，不是补充说明就能了事。具体三处：

- 库内 [MI-FGSM 速览](../../gradient-based/papers/boosting-adversarial-attacks-with-momentum/digest.md)把增益记在动量名下，而它的实验只在 CNN 上做过。ViT 上的那句推断应当撤回，或标明未经检验。
- FPR（arXiv:2503.15404）把 MIM 与输入增广并列作为可叠加组件。若动量增益主要来自 DIM，它这条组合建议在 ViT 代理上不再成立。
- 本库[评测口径](../evaluation-protocol.md)的「单变量归因」需要补一句：叠加实验必须做四格，否则主效应无法分离。现有各篇都只报叠加后的总增益。

若不成立（动量主效应 ≥ 5pp），结论反过来：ViT 上动量仍可独立推荐，FPR 的组合建议维持原样，本库速览无需改动。

## 判定标准

| 结果 | 结论 |
|---|---|
| 动量主效应 ≤ 2pp 且 DIM 主效应 ≥ 3× 动量主效应 | 成立 |
| 动量主效应 ≥ 5pp | 不成立 |
| 2–5pp 之间，或 DIM 主效应不足动量 2 倍 | 无法判断，需补代理模型或提高 T |

## 状态

查新：PROCEED · 检索词「vision transformer transferability momentum adversarial」· 库内 0 命中；库外最接近 arXiv:2503.15404（FPR，CVPR 2025），它把 MIM 与输入增广的搭配只作为兼容性实验，未做 DIM × 动量的四格归因 · 2026-12-04

**2026-12-21 核验（已读表）**：已核对 [FPR 表 4](../../model-related/papers/fpr-forward-propagation-refinement/experiment.md)（PDF 第 7 页）。该表是四组「基础方法 vs 基础方法+FPR」的兼容性对照：SIA、BSR、VTM、GRA 各自带输入增广或梯度修正，再叠加 FPR；每格只比较「加不加 FPR」，没有「MIM+输入增广」单独档，也没有 I-FGSM / MI-FGSM × DIM 开关的四格归因。原先 CAUTION 的前提（四格中已有一格被覆盖）不成立，判定标准不改，四格仍需自跑；查新状态由 PROCEED WITH CAUTION 改为 PROCEED。依赖 P-0002 解决 attack 注册名的问题不变。

**待验证**。依赖 [P-0002](../problems/P-0002-code-mapping-missing.md) 先解决——`--attack` 的注册名不对，四条命令一条都跑不通。

[^note]: 见 [来源感悟](../notes/dim-confound.md) 的「依据」一节。
