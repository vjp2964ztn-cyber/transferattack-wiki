---
type: Digest
title: '速览：Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability'
description: P2FA 把优化变量从第 k 层特征图反演回像素，T=3、λ=10⁵、BFA 特征重要性；四源黑盒均值 94.0% 比 BFA 高 2.4 点，防御 62.6% 高 7.0 点；附录把 W 当常量的证明与动态更新 W 冲突，反演开销未计预算。
status: draft
coverage: partial
paper_title: 'Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability'
generated:
  by: workbuddy/agent
  at: 2026-12-06T17:45:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet-NIPS 1000 张、ε=16、聚合梯度 N=30 下，P2FA 以 T=3 次特征扰动、λ=10⁵、BFA 特征重要性，对四个源模型的常规训练黑盒均值达 94.0%，比最强基线 BFA 的 91.6% 高 2.4 点；叠加 PIM+DIM 后在六个防御模型上 62.6%（BFA 55.6%，+7.0 点）、四个视觉 Transformer 上 74.9%（BFA 59.2%，+15.7 点），但附录证明把特征重要性 W 当作常量，与本文每步动态更新 W 的设定冲突，特征反演开销也未计入预算。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Inc-v3、Inc-v4、IncRes-v2、Res-152 单代理；目标层分别为 Mixed 5b、feature.6、Conv2d 4a、block2 末层 | §4.1 |
| 评测模型 | 7 个常规训练（Inc-v3/v4/IncRes-v2/Res-50/Res-152/Vgg-16/19）；6 个防御（Adv-Inc-v3、Adv-Ens-IncRes-v2、R&P、FD、JPEG、Bit-Red）；4 个 ViT（PiT-S、CaiT-S、DeiT-B、Swin-B） | §4.1 |
| 数据集 | ImageNet-NIPS 2017 对抗竞赛 1000 张 | §4.1 |
| ε / 步数 / 步长 | ε=16（原文未写 /255）；基线动量衰减 μ=1.0、聚合梯度 N=30；P2FA 特征扰动次数 T=3、步长 λ=10⁵、动量 μ=1；α 未报 | §4.1、Algorithm 1 |
| 基线 | FIA、RPA、NAA、DANAA、SFVA、BFA；叠加 PIM+DIM 记 PIDI-前缀，叠加 BSR/SIA 见附录 Table 6–7 | §4.1 |
| 输入变换参数 | DIM 变换概率 0.7；PIM 放大系数 2.5、核 3×3 | §4.1 |
| 计算预算是否对齐 | 基线 T=10、N=30 与 P2FA T=3 不是同一循环；P2FA 每步算一次 W_t（N 个拟合图像梯度）并调用一次 `FeatureInversion`，论文未报反演迭代数、墙钟或梯度查询总数 | §4.1、Algorithm 1、式 (15) |
| 种子 / 重复 | 未报告 | 全文 |

`[我的]` 方向必录项：P2FA 优化变量是第 k 层特征图 `f_k`，目标 `max_{f_k} J(f_k,y)`，其中 `J(f_k,y) = −1_y·log softmax(f_k^post(f_k))`；更新为 `g_{t+1} = μ·g_t + W_t`、`f̃_k = f_k + λ·g_{t+1}/‖g_{t+1}‖₂`，`W_t = Σ_{n=1}^{N} ∇_{f_k}(x_t^IF) J(f_k(x_n^IF), y)`，`x_n^IF = x_adv_t + γ·∇_{x_{n−1}^IF}J/‖∇J‖₂`。约束靠反演后 clip 到 x 的 ε 球；无 mask、无语义约束。BFA 的 ω=1 是附录证明化简的前提，主文 §3.3 与式 (15) 未重写 ω，按 BFA 默认 1.0 记录。

## 方法

- 等价性推导：六种特征级攻击在附录 A.1 中被化归为 `max_{x_adv}⟨W, f_k(x_adv)⟩`；Cauchy–Schwarz 等号条件 `f_k(x_adv) = f_k(x) + s·W` 说明多次像素扰动等价于一步特征扰动 —— [Method §3.2，PDF 第 4–5 页](method.md)、[附录 A.1，PDF 第 12–14 页](reference.md)
- 换优化变量：把目标从像素图 `x_adv` 改成第 k 层特征图 `f_k`，直接对特征求解交叉熵，P2FA 因此在特征空间做多步扰动 —— [Method §3.3 式 (12)，PDF 第 6 页](method.md)
- 动态特征重要性：每步用 BFA 的拟合图像梯度重新计算 `W_t`，配合动量 `g_{t+1}` 稳定方向；式 (14) 用 `g/‖g‖₂` 归一化，步长 λ 只控制幅度 —— [Method §3.3 式 (13)–(15)，PDF 第 6 页](method.md)
- 特征反演：每步把扰动后的特征 `f̃_k` 用 Du 等 (2018) 的 guided feature inversion 映射回像素，得到下一步的输入；最后 clip 到 L∞ 球 —— [Method Algorithm 1，PDF 第 5 页](method.md)
- 验证实验：把每种基线的 W 一次性加到干净特征上再反演，得到 FIA*、RPA* 等；Table 5 的 SSIM 全在 0.9936–0.9984，成功率平均高 0.5–0.9 点 —— [Method §3.2，PDF 第 5 页](method.md)、[附录 Table 5，PDF 第 16 页](reference.md)

`[我的]` 换掉优化器后 `max_{f_k}J(f_k,y)` 与动态 W 仍是方法核心，归 advanced-objective 成立。PIM/DIM 只是叠加的评测组合，不参与归属。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 常规训练模型「比最佳基线平均高 2.1%」 | 四源、七目标黑盒均值：P2FA 94.0%、BFA 91.6%（`[我的]` 按 Table 2 非对角线复算，+2.4 点）；作者 2.1% 按含白盒对角线的 Average 列复算为 95.7 vs 93.6，+2.1 点 | Table 2、§4.2 | 单次，未报种子 | 同 ε/N/目标集；白盒对角线不参与我的复算 |
| `[作者]` PIDI-P2FA 常规训练「97.4%」 | 四源 Average 列均值 97.4%；PIDI-BFA 93.3%，差 4.1 点。白盒对角线仍在列内 | Table 3、§4.2 | 单次 | 两者同叠加 PIM+DIM，比较有效；含白盒 |
| `[作者]` 防御模型「62.6%，超过基线 7.0%」 | 四源 × 六防御：P2FA 62.56%、BFA 55.57%，+6.99 点（`[我的]` 复算，与作者一致） | Table 4、§4.2 | 单次 | 全部叠加 PIDI；六个防御未报 clean accuracy |
| `[作者]` ViT「74.9%，超过基线 15%」 | 四源 × 四 ViT：P2FA 74.88%、BFA 59.21%，+15.67 点（`[我的]` 复算） | Table 4、§4.2 | 单次 | 同上，叠加 PIDI；目标架构与 CNN 不同族 |
| `[作者]` FIA 与 FIA* 成功率相当、扰动分布几乎相同 | 24 组 FIA* 均略高于 FIA，Inc-v3 源 Average 84.3→85.0；SSIM 0.9936–0.9984 | Table 1、Table 5、§3.2 | 单次 | 只换扰动位置，同 W；差异小但方向一致 |
| `[作者]` 步长 λ 消融 | λ≥10⁴ 后趋稳，10⁵ 最好 | Fig. 3、§4.3 | 图读数，Inc-v3 单代理 | 无逐点数值 |
| `[作者]` 扰动次数 T 消融 | T=3 峰值，之后下降 | Fig. 4、§4.3 | 图读数，Inc-v3 单代理 | 无逐点数值，且 T 增加成本未报 |
| `[作者]` 重要性来源消融 | BFA 的 W 最好 | Fig. 5、§4.3 | 图读数，Inc-v3 单代理 | 无逐点数值 |

## 局限

- `[作者]` 结论只写「超过 SOTA」，没写失效情形；Impact Statement 称社会后果无需特别说明。
- `[我的]` 附录 A.1 把六种方法的 W 视作与 `x_adv` 无关的常量，才能用 Cauchy–Schwarz 得出「一步等价多次」；但 FIA 的聚合梯度、NAA 的路径积分、BFA 的拟合梯度都依赖当前样本，P2FA 自己也每步重算 `W_t`。证明的前提与方法的动机不一致，论文没有给出 W 随 `x_adv` 变化时的界。
- `[我的]` 等价性只说明目标值上界可达，还需存在满足 `‖x_adv−x‖∞≤ε` 且 `f_k(x_adv)=f_k(x)+s·W` 的像素样本；论文用 clip 保证 ε 球，但 clip 会改变特征，没有报告反演后特征与目标特征的差距。Table 5 的 SSIM 是扰动分布相似度，不是这个等式的验证。
- `[我的]` 目标函数在证明与方法中不是同一个：证明针对 `⟨W,f_k⟩`，P2FA 优化 `J(f_k,y)`。换目标与换优化变量、动态 W、动量同时发生，没有「只换优化变量、其余不动」的对照，按方向 R2.1 无法把收益单独归给任一改动。
- `[我的]` 计算预算没有对齐：P2FA 的 T=3 次特征扰动每次都算 N 个拟合图像梯度并调用一次特征反演，反演本身是迭代优化；论文只与 T=10、N=30 的基线比成功率，不比墙钟或梯度查询数。
- `[我的]` 消融只在 Inc-v3 上扫三个超参，没有消融动量 μ=1、反演算法、ε 或目标层，也没有损失轨迹、梯度范数或收敛迭代数；按方向 R2.3 无法判断新目标是否更平坦。
- `[我的]` 六个防御模型未报 clean accuracy，按领域 R2 不能把防御成功率变化单独归给攻击方法；Table 2–4 的 Average 列含白盒对角线，白盒成功率被混进迁移均值。
- `[我的]` 单数据集、单 ε、未报种子与方差；Table 4 中 Res-152 源 → Swin-B 的 PIDI-P2FA=76.4%，显著高于 Inc-v3 源的 60.3%，代理与 ViT 族的交互未分析。

## 待核

- 附录 A.1 的 W 是否在实际实现中被当作常量重新计算一次（如 FIA 只在初始化时算 Δ）；代码仓库 `github.com/WH-Lrp/P2FA` 本次未检查，无法判定证明前提与实现是否一致。
- `FeatureInversion` 的具体迭代次数、是否复用上一步初始化、目标函数与收敛判据均未报；无法核算其额外前向/反向次数。
- ε=16、γ 未写 /255，本库按 16/255 记录；γ（拟合图像扰动步长）在主文与附录均未给数值。
- Table 6–7 的 BSR/SIA 组合在附录，本次未逐格复核；正文只引用其结论。
- Fig. 3–5 无逐点数值，λ=10⁵、T=3、BFA 重要性只能作图读数。
- 种子数、重复次数、方差全文未报，所有表按单次运行处理。
- Table 5 中 FIA* 等 24 组均略高于原攻击，作者称「comparable」；差异虽小但方向一致，需确认是否来自 clip 或反演误差。
- 白盒对角线是否计入作者声称的「2.1%」：按 Average 列复算吻合，按黑盒非对角线复算为 +2.4 点，作者未说明口径。

## 覆盖

本文正文 8 节、附录 A.1–A.4、5 张图表，覆盖 PDF 第 1–18 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 4 页）、[Experiment](experiment.md)（第 6 页）、[Acknowledge](acknowledge.md)（第 9 页）、[Conclusion](conclusion.md)（第 9 页）、[Reference](reference.md)（第 9 页，含附录原文与 Table 5–7、Fig. 3–5 图注）。
图表：[assets/index.md](assets/index.md)（5 个文件，Fig. 1–5）。
