---
type: Glossary
title: 术语表
description: 核对代理模型、受害模型、迁移率与常见方法缩写，统一平均值和百分比的报告口径。
tags: [meta, glossary]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:06:00+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:06:00+08:00
status: stable
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /glossary.md
  - /adversarial-examples/gradient-based/glossary.md
  - /adversarial-examples/input-transformation-based/glossary.md
  - /adversarial-examples/advanced-objective/glossary.md
  - /adversarial-examples/model-related/glossary.md
  - /adversarial-examples/ensemble-based/glossary.md
  - /adversarial-examples/generation-based/glossary.md
---

# 术语表

同义词混用有两个后果：检索时漏召回，以及"两处说法不同"被误判成矛盾。所以用词是硬约定。

这张表收录跨方向的统一用词。各方向的 `glossary.md` 记录本方向论文里可复用于写作的术语和搭配。[收录判据与登记命令](#收录判据)

| 术语 | 统一叫法 | 不要写成 | 为什么 |
|---|---|---|---|
| 迁移攻击 | transfer-based attack / 迁移攻击 | "黑盒攻击" | 黑盒还包括 query-based，混用会把两族方法搅在一起 |
| 代理模型 | surrogate model / 代理模型 | "源模型"、"白盒模型" | — |
| 受害模型 | target model / 受害模型 | "目标模型" | 会和 targeted 的"目标类"撞车 |
| 迁移率 | transfer success rate / 迁移率 | "成功率" | 未限定评估对象时含义不明 |
| 白盒成功率 | white-box success rate | 简称"成功率" | 同上 |
| 扰动预算 | perturbation budget, ε | "噪声大小" | — |
| 步长 | step size, α | "学习率" | 不是优化器的 lr |
| 迭代数 | number of iterations, T / steps | "epoch" | — |
| 无目标攻击 | untargeted attack | "非定向攻击" | 可用，但全库统一用前者 |
| 有目标攻击 | targeted attack | "定向攻击" | 同上 |
| 梯度方向失效 | gradient vanishing | "不 work"、"没效果" | 后者无法定位原因 |

## 缩写

| 缩写 | 全称 |
|---|---|
| FGSM | Fast Gradient Sign Method |
| I-FGSM / BIM | Iterative FGSM / Basic Iterative Method |
| MI-FGSM | Momentum Iterative FGSM |
| TIM | Translation-Invariant Method |
| DIM | Diverse Input Method |
| SIM | Scale-Invariant Method |
| VMI | Variance-tuned Momentum Iterative |
| SGM | Skip Gradient Method |
| CFM | Clean Feature Mixup |
| AA | Administrative Attack（RobustBench 引入） |

## 数字口径

任何百分比必须同时给四项，缺一项即视为口径不明：

```
迁移率 92.3%（代理 ResNet-50 → 受害 ViT-B/16，ε=16/255，T=10，ImageNet-1k 1000 张，untargeted）
```

"提升 10%"、"达到 92%"这类句子，一律不合格——前者没说相对谁，后者没说测的谁。

## 平均迁移率

必须单独标注**对哪些模型求平均**。不同论文平均的模型集合不同，直接比较平均值是无意义的。这是本库最容易出现矛盾的地方。

## 收录判据

一个词进这张表，须同时满足两条：

1. **至少两个方向在用**。只在一个方向里出现的词，进该方向的 `glossary.md`，不进这里；
2. **混用会造成实质错误**——检索漏召回、实验设置对不上、或结论被误读。"听起来不够专业"不构成理由。

方向表也收录同一篇论文反复用来描述概念、操作、实验设定或结果的术语与固定搭配。登记时核对已有叫法，新条目写明统一说法和原文章节或 PDF 页码，已有条目补充出处或搭配。

新增条目用以下命令。更新已有条目后运行 `glossary.py check`。

```bash
python3 wiki/scripts/glossary.py add adversarial-examples --term 迁移率 --canonical "transfer success rate / 迁移率" --avoid 成功率 --note "未限定评估对象时含义不明"
python3 wiki/scripts/glossary.py add adversarial-examples/gradient-based --term 累积梯度 --canonical "accumulate gradients" --note "[MI-FGSM，PDF 第 2 页](papers/boosting-adversarial-attacks-with-momentum/paper.pdf#page=2)"
```

命令会查重、追加到表尾、更新 `generated.at` 并写入 `log.md`。

方向表的第四列是**出处**，这张表的第四列是**为什么**——同一列位置装两种信息，是因为这两类表回答的问题不同：方向表要追到论文，这张表要解释用词分歧。
