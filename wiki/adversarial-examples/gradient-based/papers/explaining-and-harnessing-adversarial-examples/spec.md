---
type: Spec
title: Explaining and Harnessing Adversarial Examples · 阅读约定
description: 本篇的章节错位、ε 口径与不可混用的数字；通用规则继承上层。
status: draft
extends: ../spec.md
generated:
  by: deepseek-v4.1-flash/agent
  at: 2026-12-07T21:45:00+08:00
review_after: 2027-06-01
---

# Explaining and Harnessing Adversarial Examples

全库通用规则见 [知识库宪法](../../../../spec.md)；收录与必录项见 [论文收录规则](../spec.md)。

本层只记本篇特有的陷阱。通用规则不下沉到这里。

## R3 引用定位陷阱

1. **章节切分与节号错位**。`conclusion=7:51` 的起点是 §9 ALTERNATIVE HYPOTHESES，因此 `conclusion.md` 装的是 §9 与 §10，`experiment.md` 装的是 §5–§8，`method.md` 装的是 §3 与 §4。引用 §7 的模型容量结论时走 `experiment.md`，不要按页名去 `conclusion.md` 找。
2. **三处 ε 各自为本数据集调过**。MNIST 用 $\epsilon=.25$、预处理 CIFAR-10 用 $\epsilon=.1$、ImageNet 用 $\epsilon=.007$（8 位图像最小位）。三者不可横向读成「同一预算下」。
3. **99.9% 与 89.4% 分属两个模型**。前者是 shallow softmax、平均置信度 79.3%，后者是 maxout、置信度 97.6%。并列引用必须带模型名。
4. **Fig. 1 只有一张 ImageNet 图**。panda 57.7%→gibbon 99.3% 是单图演示，不是统计结果。

## R2 本篇不算证据

1. **把「随机噪声无效」推广成「所有加噪正则无效」**。86.2%（±ε 随机符号）与 90.4%（$U(-\epsilon,\epsilon)$）是同文的对照实验，不是文献里的方法。
2. **用对抗训练后的 0.782% 说明方法本身优于 dropout**。该数字依赖两处改动：模型从 240 单元加到 1600 单元、早停改用对抗验证集误差。作者自己写明与 0.79% 的 DBM 结果统计上不可区分。
3. **把 §8 的线性分类器假设当作已证结论**。原文用 hypothesize，支持证据是三个模型间的类一致性比例，作者明说不能解释全部错误。

## R5 禁止

1. **把本篇的 ε 当作领域默认值**。$\epsilon=.25$ 是 MNIST 的像素尺度取值，不是通用扰动预算。
2. **把作者的推测句译成结论句**。原文用 we hypothesize / may 的地方必须保留不确定性。
3. **丢掉「仅线性模型」这一限定**。§5 的精确解与 $L^1$ 权重衰减对比只在逻辑回归上成立。
