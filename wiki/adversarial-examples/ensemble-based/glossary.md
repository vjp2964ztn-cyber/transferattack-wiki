---
type: Glossary
title: 方向术语 · Ensemble-based
description: 解释代理集成、集成位置和集成权重，帮助阅读多模型组合。
generated:
  by: workbuddy/agent
  at: 2026-12-29T21:28:18+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Ensemble-based

本表收录本方向论文中可复用于写作的术语和搭配。跨方向的统一用词见[对抗样本术语表](../glossary.md)。

`出处` 指向用到该说法的论文，新增或更新条目时定位到章节或 PDF 页。`—` 表示原文出处待补。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 代理集成 | ensemble of surrogates | "模型集成"（未限定这些模型是代理） | — |
| 集成位置 | ensemble point | — | — |
| 集成权重 | ensemble weight | "加权系数" | — |
| 网络侵蚀 | network erosion | 模型剪枝 | [§3 Ghost Networks，PDF 第 2–3 页](papers/ghost-networks/paper.pdf#page=2) · 攻击时对中间结构施加随机扰动生成虚拟模型，不改权重、不重训 |
| 幽灵网络 | ghost network | 影子模型 | [§3，PDF 第 2 页](papers/ghost-networks/paper.pdf#page=2) · 不存储、不训练的虚拟模型，由基模型按需侵蚀生成 |
| 基模型 | base model | 教师模型 | [§4，PDF 第 4 页](papers/ghost-networks/paper.pdf#page=4) · 与 ghost network 相对，指从零训练的原始模型 |
| 侵蚀幅度 | magnitude of erosion | 丢弃率 | [§3，PDF 第 3 页](papers/ghost-networks/paper.pdf#page=3) · Λ 越大侵蚀越重；dropout 侵蚀下保留概率为 1−Λ |
| 内在模型数 | number of intrinsic models | 集成规模 | [表 1 题注，PDF 第 5 页](papers/ghost-networks/paper.pdf#page=5) · #I = 标准集成模型数 × 每分支 longitudinal 模型数 |
| 标准集成 | standard ensemble | — | [§3，PDF 第 4 页](papers/ghost-networks/paper.pdf#page=4) · 每次迭代平均池内所有模型的梯度/输出，与 longitudinal ensemble 相对 |
| 留出模型 | hold-out model | — | [§4，PDF 第 6–7 页](papers/ghost-networks/paper.pdf#page=6) · 攻击 5/6 个正常训练模型，留出 1 个作黑盒目标 |
| 相对算力 | computational cost (CC) | — | [表 1 题注，PDF 第 5 页](papers/ghost-networks/paper.pdf#page=5) · 以 S1 为 1 的相对值；S3=1、S4/S5=10 |
| 随机小批量扰动 | stochastic mini-batch perturbing | 小批量模型集成 | [§3.2，PDF 第 4 页](papers/ensemble-diversity-smer/paper.pdf#page=4) · 每个内层步只选 1 个代理算梯度，K=4M 步遍历全部代理；不是一次取多个代理的子集 |
| 集成重加权 | ensemble reweighing | 集成加权 | [§3.3，PDF 第 4–5 页](papers/ensemble-diversity-smer/paper.pdf#page=4) · 原文拼写 reweighing；用奖励经 J_R=−ln(R) 后 SGD 更新集成权重，作者称 RL，实为奖励驱动权重学习 |
| 同构集成 | homogeneous ensemble | 单一集成 | [§1，PDF 第 2 页](papers/ensemble-diversity-smer/paper.pdf#page=2) · 代理全为 CNN 或全为 ViT；与 Mix ensemble 相对 |
| 异构集成 | heterogeneous ensemble (Mix ensemble) | 混合模型 | [§1，PDF 第 2 页](papers/ensemble-diversity-smer/paper.pdf#page=2) · 代理同时含 CNN 与 ViT；注意与「异构攻击」（同构集成打 ViT 目标）区分 |
| 异构攻击 | heterogeneous attack | 跨架构集成 | [§1，PDF 第 2 页](papers/ensemble-diversity-smer/paper.pdf#page=2) · 原文定义：同构集成（仅 CNN）打 ViT 目标；不是指代理异构 |
| 扰动差异 | discrepancy | 梯度方差 | [§4.5 Discrepancy，PDF 第 8 页](papers/ensemble-diversity-smer/paper.pdf#page=8) · 各方法每步梯度与全集成平均梯度余弦相似度的倒数；越大越偏离集成平均 |
| 内层循环 | internal loop | — | [§4.1 Parameters，PDF 第 6 页](papers/ensemble-diversity-smer/paper.pdf#page=6) · 每个外层迭代内跑 K 步，K=4×模型数；内层步长 β=α |
| 顺序/随机选择模式 | sequential / random selection pattern | — | [Fig 5(a)，PDF 第 8 页](papers/ensemble-diversity-smer/paper.pdf#page=8) · 内层循环里代理的选择顺序；随机比顺序约高 5%（仅 I-FGSM/MI-FGSM/TIM 的柱状图） |
| 梯度方差 | gradient variance | 梯度差异 | [§3.2–3.3，PDF 第 3–4 页](papers/svre/paper.pdf#page=3) · 不同代理模型梯度方向的差异；SVRE 用 SVRG 式控制变量压低，原文未直接测量方差大小 |
| 方差缩减 | variance reduction | 降噪 | [§3.3，PDF 第 4 页](papers/svre/paper.pdf#page=4) · 借自 SVRG 的预测方差缩减；SVRE 中是内层 g̃_m 的校正项 ∇J_k(x_t)−g^ens_t |
| 集成梯度 | ensemble gradient | 平均梯度 | [算法 1 第 6 行，PDF 第 4 页](papers/svre/paper.pdf#page=4) · 算法写 g^ens_t=(1/K)∇J(x_t^adv,y)；1/K 与式 (3) 的 w_k=1/K 重复，引用时注意 |
| 内层更新频率 | internal update frequency | 内层迭代次数 | [§4.1，PDF 第 5 页](papers/svre/paper.pdf#page=5) · M=4×集成模型数；4 模型 M=16、3 模型按规则 M=12；M=0 退化为 Ens |
| 内层步长 | internal step size | 内部步长 | [§4.1，PDF 第 5 页](papers/svre/paper.pdf#page=5) · β；SVRE 固定 β=α=1.6，β 扫描见图 4（最优值随基攻击不同） |
| 预测集成 | ensemble on predictions | 概率平均 | [§3.1 式 (1)，PDF 第 3 页](papers/svre/paper.pdf#page=3) · 平均各模型预测概率后取交叉熵 |
| logits 集成 | ensemble on logits | 逻辑值集成 | [§3.1 式 (2)，PDF 第 3 页](papers/svre/paper.pdf#page=3) · 平均 logits 后取 softmax；本文基线 Ens 用这种 |
| 损失集成 | ensemble on losses | 损失平均 | [§3.1 式 (3)，PDF 第 3 页](papers/svre/paper.pdf#page=3) · 平均各模型损失 J_k，权重 w_k=1/K |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| Ghost Networks | Ghost Networks | 本篇方法名；由单个基模型侵蚀出大量虚拟模型，配合 longitudinal ensemble 使用，不是独立训练的模型集合 | [§3，PDF 第 2 页](papers/ghost-networks/paper.pdf#page=2) |
| Longitudinal Ensemble | Longitudinal Ensemble | 第 j 次迭代只攻击 ghost 网络 M_j，每次迭代换一个模型；区别于每次迭代平均所有模型梯度的 standard ensemble | [§3，PDF 第 4 页](papers/ghost-networks/paper.pdf#page=4) |
| Dropout Erosion | Dropout Erosion | 用于非残差网络（Inc-v3、Inc-v4）：每个块密集 dropout 并除以 1−Λ | [§3，PDF 第 3 页](papers/ghost-networks/paper.pdf#page=3) |
| Skip Connection Erosion | Skip Connection Erosion | 用于残差网络（Res-50/101/152、IncRes-v2）：跳连乘 λ_l~U[1−Λ,1+Λ]，不重训 | [§3，PDF 第 3–4 页](papers/ghost-networks/paper.pdf#page=3) |
| JSD | Jensen-Shannon Divergence | 衡量两个模型 softmax 输出分布的差异；Fig 5 用它比较 ghost 与独立训练模型的多样性 | [§4，PDF 第 6 页](papers/ghost-networks/paper.pdf#page=6) |
| SMER | Stochastic Mini-batch black-box attack with Ensemble Reweighing using reinforcement learning | 本篇方法名；「mini-batch」是每步一个代理，「reinforcement learning」是奖励驱动 SGD，引用时不要写成策略梯度 | [Abstract，PDF 第 1 页](papers/ensemble-diversity-smer/paper.pdf#page=1) |
| SVRE | Stochastic Variance Reduced Ensemble Adversarial Attack | 本篇方法名；用 SVRG 控制变量压低代理间梯度方差，权重固定 1/K；在 SMER 中作为基线（SMER 的「不压制多样性」与其相反） | [§3.3，PDF 第 4 页](papers/svre/paper.pdf#page=4)；[SMER §2，PDF 第 3 页](papers/ensemble-diversity-smer/paper.pdf#page=3) |
| AdaEA | Adaptive Model Ensemble Adversarial Attack | 基线；用 disparity-reduced filter 融合输出；表 1 的 MI-FGSM 对抗训练组 37.0 低于 Ens 44.0 | [§2，PDF 第 3 页](papers/ensemble-diversity-smer/paper.pdf#page=3) |
| Ens | Ensemble attack on logits | 基线；logits 等权集成（MI-FGSM [8] 的集成做法） | [§3.1，PDF 第 4 页](papers/ensemble-diversity-smer/paper.pdf#page=4) |
| SVRG | Stochastic Variance Reduced Gradient | SVRE 借用的方差缩减优化器；内层用「当前点梯度 − 外层点单模型梯度 + 外层集成梯度」作控制变量 | [§3.3，PDF 第 4 页](papers/svre/paper.pdf#page=4)；[SMER §1，PDF 第 2 页](papers/ensemble-diversity-smer/paper.pdf#page=2) |

见[收录判据与登记命令](../glossary.md#收录判据)。
