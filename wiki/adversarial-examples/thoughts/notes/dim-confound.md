---
type: Reflection
title: MI-FGSM 在 ViT 上的增益可能主要来自 DIM 的隐式增强，而非动量本身
description: 追踪一条待验证的阅读判断：同用 DIM 时，在 ViT 上观察到的增益能否单独归因于动量？
tags: [note, example, vit, dim]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:45:00+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
sources:
  - id: dong2018
    resource: ../../gradient-based/papers/boosting-adversarial-attacks-with-momentum/experiment.md
    title: MI-FGSM 论文笔记
  - id: dong2018tim
    resource: https://arxiv.org/abs/1904.02884
    title: Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks
related:
  - /adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/experiment.md
  - /adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/method.md
  - /adversarial-examples/thoughts/hypotheses/H-0001-dim-confound.md
---

# MI-FGSM 在 ViT 上的增益可能主要来自 DIM

> 示例页，`generated.by` 是 agent。这条判断你可以留、可以改、也可以直接推翻——它本来就是给你练格式用的。

## 论断

在迁移到 ViT 的设置里，MI-FGSM 相对 I-FGSM 的增益，有相当一部分来自实验中隐含开启的 DIM（随机 resize + pad），而不是动量项本身。换句话说：**把动量关掉、只留 DIM，能复现出大部分增益。**

写成可反驳的形式：在同一组代理/受害对下，若 `MI-FGSM + DIM` 与 `I-FGSM + DIM` 的迁移率差小于 `MI-FGSM` 与 `I-FGSM` 的差，则本论断成立。

## 依据

- 观察到的现象：方法页和论文里讨论"迁移到 Transformer"时，几乎都在 MI-FGSM 基线上叠加输入变换，很少给纯 MI-FGSM 的数字[^dong2018]。
- 机制上的理由：ViT 的 patch embedding 对位置极敏感，DIM 的随机 resize+pad 恰好扰动位置对齐，这个机制与"动量稳定方向"是两回事，但都会被记成"提升了迁移率"。
- 旁证：TIM 单独在 ViT 上增益不稳定[^dong2018tim]，说明影响 ViT 迁移的主要因素不是梯度平滑，而是位置多样性——这与 DIM 起主导作用的猜测一致。

## 我有多确定

**中**。机制推测合理，但没有直接证据——我没找到任何一篇论文给出"纯 MI-FGSM vs 纯 DIM"在 ViT 上的四格对照。所有依据都是间接的。

## 什么会推翻它

- 跑四格对照（动量的有/无 × DIM 的有/无），若动量主效应仍显著，本论断不成立。
- 找到某篇论文报告了纯 MI-FGSM 迁移 ViT 且与 MI-FGSM+DIM 接近，同样是反证。

## 影响

若成立，在 ViT 代理上推荐方法的顺序要反过来：先确认 DIM 是否已开，再谈动量。库内受影响的是 [MI-FGSM 速览](../../gradient-based/papers/boosting-adversarial-attacks-with-momentum/digest.md)里「动量提升 ViT 迁移」这句——它只在 CNN 上验过，ViT 部分是推断，应当标明。这条与 [H-0001](../hypotheses/H-0001-dim-confound.md) 是同一件事的笔记版与实验版，实验设计写在那边。

## 下一步

已升级为假设：[H-0001](../hypotheses/H-0001-dim-confound.md)。本页保留作为思考来路。

[^dong2018]: 见 [论文的实验章节](../../gradient-based/papers/boosting-adversarial-attacks-with-momentum/experiment.md) 中的评测设置和旧笔记的待核事项。
[^dong2018tim]: 见 [TIM 原论文](https://arxiv.org/abs/1904.02884) 的方法与实验。TIM 在 ViT 上的效果待独立核对。
