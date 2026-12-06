---
type: Digest
title: 速览：Feature Importance-aware Attack
description: FIA 用随机像素丢弃的聚合梯度当特征权重，在 ImageNet 1000 张、ε=16、T=10 下平均领先 9.5 点；目标函数两处形式不一致、消融只有图读数、无种子数待核。
status: draft
coverage: partial
paper_title: Feature Importance-aware Attack
generated:
  by: workbuddy/agent
  at: 2026-12-06T15:40:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Feature Importance-aware Attack

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 兼容集 1000 张、ε=16、T=10、单代理下，FIA 用随机像素丢弃的聚合梯度给中间层特征加权，对 7 个常规训练模型平均比同类特征级攻击高 9.5 点（作者口径，Inc-v3 代理对 Inc-v4 从 FDA 71.9 升到 83.5，+11.6 点）；对防御模型平均 +12.8 点，但防御侧领先主要靠 FIA+PITIDIM 组合。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Inc-v3、IncRes-v2、Res-152、Vgg-16 单代理；防御侧另用 Res-50/Res-152/Vgg-16/Vgg-19 四代理集成 | §5.1、Table 1–3 |
| 评测模型 | 7 个常规训练（Inc-v3/v4/IncRes-v2/Res-50/Res-152/Vgg-16/Vgg-19）+ 5 个对抗训练（Adv-Inc-v3、Adv-IncRes-v2、Ens3/Ens4-Inc-v3、Ens-IncRes-v2） | §5.1、Table 1–2 |
| 数据集 | ImageNet 兼容集 1000 张（NIPS 2017 对抗竞赛） | §5.1 |
| ε / 步数 / 步长 | ε=16、T=10、α=ε/T=1.6、动量 μ=1 | §5.1、Algorithm 1 |
| 基线 | MIM、DIM、TIM、PIM、PIDIM、TIDIM、PITIDIM；特征级攻击 NRDM、FDA | §5.1、Table 1–2 |
| 计算预算是否对齐 | 单一攻击内部 T=10 对齐；但 FIA 聚合梯度要额外 N=30 次带 dropout 的反传，与 MIM 等不是同算力档 | §5.1、§4.1、Algorithm 1 |

`[我的]` 方向必录项：目标函数是 `L=Σ(Δ̄⊙f_k(x_adv))`（Eq. 4），权重 Δ̄ 是 N=30 个随机 mask 图像在中间层 k 的梯度均值再除 L2 范数（Eq. 3），不是网格搜索的标量；层 k 按模型定——Inc-v3 用 Mixed 5b、Vgg-16 用 Conv3_3、IncRes-v2 用 Conv 4a、Res-152 用第二块最后一层；pd=0.3（打常规）/0.1（打防御）；约束是 L∞、ε=16，无 mask、无语义约束。

## 方法

- 聚合梯度：对原图做随机像素丢弃（`M_pd ~ Bernoulli(1−pd)`），在第 k 层求梯度，N 个副本求均值并 L2 归一化得 Δ̄，用来抑制模型特有、保留跨模型稳健的对象特征 —— [Method](method.md)
- 目标函数：`L(x_adv)=Σ(Δ̄⊙f_k(x_adv))`，最小化它即降低正权重特征、提高负权重特征 —— [Method](method.md)
- 更新：把 L 代入标准约束优化，用动量迭代 `g_{t+1}=μ·g_t+∇L/‖∇L‖₁`，`x_{t+1}=Clip_{x,ε}(x_t−α·sign(g_{t+1}))` —— [Method](method.md)
- 与输入变换类方法可组合：FIA+PIDIM、FIA+PITIDIM —— [Experiment](experiment.md)

`[我的]` 真正改变更新方向的只有「权重从哪来」这一处：优化器和裁剪与 MIM 相同。按方向归属判据，把动量换回朴素梯度上升、保留 Δ̄ 加权，主张仍成立，所以归 advanced-objective 正确。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 常规训练模型平均领先 | +9.5%（作者口径） | Table 1、§5.2 | 单次，未报种子 | 同 T=10、ε=16；与 NRDM/FDA 同层 |
| `[作者]` Inc-v3 代理打常规模型 | FIA 83.5/80.6/70.4/64.9/71.4/73.3 vs FDA 71.9/66.3/48.4/37.1/51.9/53.0 | Table 1 | 单次 | 同代理同层；白箱列 98.3* 不参与横比 |
| `[作者]` Vgg-16 代理对每个常规模型 >90% | FIA 95.7/95.6/92.3/97.3/95.3/99.8*/99.6 | Table 1 | 单次 | 白箱 Vgg-16 99.8*；其余黑箱同代理 |
| `[作者]` 防御模型平均领先 | +12.8%（作者口径） | Table 2、§5.2 | 单次 | FIA 与 FIA+PITIDIM 均列出 |
| `[作者]` 防御侧单 FIA 并非全面最优 | Inc-v3 代理打 Ens-IncRes-v2：FIA 23.5 vs PITIDIM 31.4；打 Adv-Inc-v3：FIA 54.5 vs PITIDIM 41.6 | Table 2 | 单次 | 同代理，不同受害模型 |
| `[作者]` 四代理集成打防御 | FIA 90.9/90.0/88.0/88.4/75.8 vs PITIDIM 72.1/66.4/76.3/79.3/68.2 | Table 3 | 单次 | 同集成代理 |
| `[作者]` 消融 L3>L2>L1 | L1 无梯度引导、L2 用原始梯度、L3 用聚合梯度 | Fig. 7、§5.4 | 单次，**数值只在图里** | 三目标同一代理，方向 R2 成立 |
| `[作者]` pd 与 N 的影响 | pd 0.2–0.3（常规）/0.1（防御），N 增大收益饱和 | Fig. 5、§5.3 | 图读数 | 四个受害模型趋势一致 |

## 局限

- `[作者]` 正文无独立局限节，结论只讲有效性与可作 benchmark。
- `[作者]` 承认聚合梯度的三项参数（pd、N、层 k）靠经验定：pd 从 0.1–0.5 扫、N 从 5–40 扫，层是「先选几个中间层再按经验结果定最终层」，没有自动选择规则。
- `[我的]` 防御侧「+12.8%」是 FIA 与 FIA+PITIDIM 混着算的；单 FIA 在 Table 2 的部分目标上输给 PITIDIM（见上表），把组合收益记到 FIA 头上会高估。
- `[我的]` 消融 Fig. 7 只给柱状图，L1/L2/L3 的具体迁移率没有入文本层，无法核对领先幅度与波动。按方向 R2 第 3 条，本该报损失轨迹或收敛迭代数，论文只报迁移率。
- `[我的]` 层选择换代理就得重定（Mixed 5b / Conv3_3 / Conv 4a / block2 末层），Fig. 6 只有「同一代理换层」曲线，没有「同层换方法」的交叉对照；特征目标与代理耦合的公平性靠所有基线用同一层撑着，不是靠对照证明。
- `[我的]` 单数据集、单 ε、单 T，pd/N 最优值只在 Inc-v3 上调过，换模型或换数据集是否仍最优未测。

## 待核

- **目标函数两处不一致**：4.2 节 Eq. 4 写作 `Σ(Δ⊙f_k(x_adv))`，5.4 节 L3（Eq. 10）写作 `Σ(Δ⊙(f_k(x)−f_k(x_adv)))`，差一个 `f_k(x)` 项；论文说「L3 等价于 Eq. 4」，但字面上不等价，疑为笔误，不能替作者选定一种。
- 种子数与重复次数全文未报，所有表按单次运行处理。
- Fig. 5 / 6 / 7 的曲线与柱值只在图里，未入文本层，只作「图读数」引用，不作为精确数字证据。
- 作者口径平均 +9.5% 与 +12.8% 的分母模型集未逐项列出，需按 Table 1/2 自行相减核对。
- FIA 的 N=30 次 dropout 反传与基线的算力差未折算成墙钟或 FLOPs，「同 T=10」不等于同预算。
- §4.3 讲相关方法缺陷（FDA 用通道均值、N-RDM 无约束）是作者论证，未见独立对照实验。

## 覆盖

本文 8 节、52 张图表，覆盖第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（52 个文件）。
