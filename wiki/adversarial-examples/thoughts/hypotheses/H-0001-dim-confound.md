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
| 条件 | 代理 ResNet-50，T=10，ε=16/255，untargeted |
| 预期 | 动量主效应（关掉 DIM 后的 MI−I 差值）≤ 2 个百分点 |
| 对比 | DIM 主效应（关掉动量后的 DIM 开关差值）≥ 动量主效应 |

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

## 判定标准

| 结果 | 结论 |
|---|---|
| 动量主效应 ≤ 2pp 且 DIM 主效应 ≥ 3× 动量主效应 | 成立 |
| 动量主效应 ≥ 5pp | 不成立 |
| 2–5pp 之间，或 DIM 主效应不足动量 2 倍 | 无法判断，需补代理模型或提高 T |

## 状态

**待验证**。依赖 [P-0002](../problems/P-0002-code-mapping-missing.md) 先解决——`--attack` 的注册名不对，四条命令一条都跑不通。

[^note]: 见 [来源感悟](../notes/dim-confound.md) 的「依据」一节。
