---
type: Digest
title: '速览：Admix: Enhancing the Transferability of Adversarial Attacks'
description: 'Admix 把原图与其他类别采样图按主从方式混合、标签不变，用混合图算梯度；ImageNet 1000 张、T=10、ε=16/255 下黑盒均值 63.7% 高于 SIM 的 55.7%，但每次迭代算 15 个梯度、是 SIM 的 3 倍，属算力不对等。'
status: draft
coverage: full
paper_title: 'Admix: Enhancing the Transferability of Adversarial Attacks'
generated:
  by: workbuddy/agent
  at: 2026-12-06T18:28:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Admix: Enhancing the Transferability of Adversarial Attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 验证集 1000 张、ε=16/255、T=10、α=1.6、MI-FGSM 框架、untargeted、单代理的设定下，Admix 在四个 CNN 代理上的 24 格黑盒平均 ASR 为 **63.7%**，最强基线 SIM 为 **55.7%**（+8.0 点，我按 Table 2 排除白盒对角线复算）；集成模型 + 九个高级防御的设定下，Admix-TI-DIM 平均 **83.3%** 对 SI-TI-DIM **79.9%**（+3.4 点，Table 5）。`[我的]` 这两处领先都伴随算力不对等：Admix 每次迭代算 m1·m2=15 个梯度，SIM 是 m=5（3 倍）、DIM/TIM 各 1 个（15 倍）；去掉预算差后，无法从本论文判定"混合其他类别信息"本身贡献多少。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单模型：Inc-v3、Inc-v4、IncRes-v2、Res-101；集成模型：四个正常训练模型等权融合 logit | [§4.1–4.4，PDF 第 5–6 页](experiment.md) |
| 评测模型 | 3 个对抗训练集成模型（Inc-v3^ens3、Inc-v3^ens4、IncRes-v2^ens）+ 9 个高级防御（HGD、R&P、NIPS-r3、Bit-Red、FD、JPEG、RS、ARS、NRP）；单模型表含 7 列（4 正常 + 3 集成） | [§4.1 与 §4.5，PDF 第 5、7 页](experiment.md)；[表 5，PDF 第 7 页](experiment.md) |
| 数据集 | ImageNet ILSVRC 2012 验证集 1000 张、1000 类各 1 张，沿用 Lin 等 [18] 的抽样 | [§4.1，PDF 第 5 页](experiment.md) |
| ε / T / 步长 / 动量 | ε=16/255；T=10；α=1.6（=ε/10）；μ=1.0；ℓ∞、untargeted | [§4.1，PDF 第 5 页](experiment.md) |
| 基线 | DIM（p=0.5）、TIM（7×7 高斯核）、SIM（m=5），均集成进 MI-FGSM；组合 SI-DIM / SI-TIM / SI-TI-DIM | [§4.1，PDF 第 5 页](experiment.md) |
| 混合参数 | γ_i=1/2^i（i=0..m1-1，m1=5）；m2=3 张其他类别采样图；η=0.2；标签用原图 y，不混标签 | [§4.1，PDF 第 5 页](experiment.md)；[式 (2)(3)，PDF 第 4 页](method.md) |
| 变换次数 N / 预算 | 每次迭代 m1·m2=15 个梯度（式 3）；SIM=5、DIM/TIM=1。按本库 `BP=T·N`：Admix=**150**、SIM=**50**、DIM/TIM=**10**。Table 2/3 未对齐预算 | [式 (3)，PDF 第 4 页](method.md)；[§4.1，PDF 第 5 页](experiment.md) |
| 无变换对照 | 有：m2=0 或 η=0 时 Admix 退化为 SIM（作者明说），Figure 2/3 的 m2=0、η=0 点即该对照 | [§3.2 与 §4.6，PDF 第 4、7 页](method.md)；[图 2–3，PDF 第 8 页](experiment.md) |

## 方法

- `[作者]` **主从式混合**：`x̃ = γ·x + η′·x′ = γ·(x + η·x′)`，γ∈[0,1]、η′∈[0,γ)。原图是主、采样图是从，保证 x′ 占比更小；标签始终用原图 y。→ [§3.2 式 (2)，PDF 第 4 页](method.md)
- `[作者]` **混合图上的平均梯度**：`ḡ_{t+1} = (1/(m1·m2)) Σ_{x′∈X′} Σ_{i=0}^{m1-1} ∇J(γ_i·(x^adv_t + η·x′), y; θ)`，通过改 γ_i 与换采样类别拿到多样的梯度估计点；η=0 时退化为 SIM。→ [§3.2 式 (3)，PDF 第 4 页](method.md)
- `[作者]` **沿用 MI-FGSM 动量**：`g_{t+1}=μ·g_t + ḡ_{t+1}/‖ḡ_{t+1}‖₁`，`x^adv_{t+1}=x^adv_t + α·sign(g_{t+1})`，不改更新规则。→ [算法 1，PDF 第 4 页](method.md)
- `[作者]` **与 mixup 的三点区分**：目标不同（泛化 vs 迁移）、混合方式不同（等权且混标签 vs 主从且不混标签）、几何约束不同（mixup 线性插值，admix 无此约束，Figure 1 绿三角区域更大）。→ [§3.3 与图 1，PDF 第 4 页](method.md)
- `[我的]` **归属判据**：混合在每次迭代的前向里发生、直接改写梯度估计点，符合 `input-transformation-based` 的 R4；它改的是"梯度在什么输入上算"，不是"用什么损失"或"怎么更新"，与 advanced-objective、gradient-based 分开。采样图来自**其他类别**是本方法区别于 DIM/SIM 的单一变量，但每次迭代多算的 14 个梯度是伴随变量（见局限）。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 单模型迁移优于 DIM/TIM/SIM | 表 2 全 24 黑盒格均值：Admix 63.7% vs SIM 55.7%、DIM 43.4%、TIM 37.9%（我排除 4 个白盒对角线格复算）；逐源模型 Admix 均最高（56.0 / 64.8 / 71.7 / 62.2 vs SIM 46.7 / 57.6 / 64.9 / 53.6） | [表 2，PDF 第 5 页](experiment.md) | 单次，未报种子数 | 同 T=10、ε、MI 框架、7 个受害模型；但 N=15 vs SIM 的 5、DIM/TIM 的 1，**预算不对等**；作者举例 Inc-v3 代理下 82.6 vs SIM 69.4（+13.2 点）正是这种横比 |
| `[作者]` 与 DIM/TIM 组合后继续提升 | 表 3：Inc-v3 代理下 Admix-DIM 90.5 / 87.7 / 83.5 vs SI-DIM 85.0 / 81.3 / 76.3（Inc-v4 / IncRes-v2 / Res-101 列，+4~7 点）；Admix-TIM 83.9 / 80.4 / 74.4 vs SI-TIM 71.8 / 68.6 / 62.2（+8~12 点）；Admix-TI-DIM 89.0 / 87.0 / 83.1 vs SI-TI-DIM 83.6 / 80.8 / 76.7（+5~7 点） | [表 3，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 同表逐行对照；预算随组合叠加（Admix-TI-DIM 每步 15+1+1 个梯度 vs SI-TI-DIM 的 5+1+1），仍未对齐 |
| `[作者]` 集成模型设定下最优 | 表 4：集成代理下 Admix-TI-DIM 对三个对抗训练模型 93.9 / 92.3 / 90.0%，SI-TI-DIM 为 91.1 / 90.3 / 86.8%（+2.8 / +2.0 / +3.2 点） | [表 4，PDF 第 7 页](experiment.md) | 单次，未报种子数 | 同集成模型、同 T；白盒四列两者都接近 100 |
| `[作者]` 九个高级防御平均 +3.4% | 表 5：Admix-TI-DIM 平均 83.3% vs SI-TI-DIM 79.9%（我按九列复算 83.42 vs 79.89，+3.53 点，与作者 3.4% 吻合）；RS 74.9 vs 69.2（+5.7）、ARS 51.4 vs 46.4（+5.0） | [表 5，PDF 第 7 页](experiment.md) | 单次，未报种子数；防御模型未报 clean accuracy | 同集成代理、同 T；按领域 R2.1 缺干净精度时不能把 ASR 变化单独归给攻击 |
| `[作者]` 消融给出最优超参 | Figure 2：m2≤3 时迁移随 m2 升，m2>3 在正常训练模型下降、对抗训练模型仍升，取 m2=3；Figure 3：η=0 退化 SIM，η=0.2 附近达峰；Figure 4：Admix > Admix_lm > Mixup_wlm > Mixup；Figure 5：Cutmix 在正常训练模型优于 SIM、对抗训练模型劣于 SIM，但两者都低于 Admix | [图 2–5，PDF 第 8 页](experiment.md) | 曲线值只在图里，单次 | 均在 Inc-v3 单代理、七个黑盒受害模型上做；只能作趋势引用 |

## 局限

- `[作者]` m2 增大带来计算成本，故取 m2=3 平衡（§4.6）；η 取 0.2 为经验峰值（§4.6）。[§4.6，PDF 第 7 页](experiment.md)
- `[我的]` **算力不对等是最大局限**。Admix 每步 15 个梯度、SIM 5 个、DIM/TIM 各 1 个，Table 2 的 +8.0 点（对 SIM）与 +20 点以上（对 DIM/TIM）里混着 3 倍/15 倍的梯度查询差。作者只在 m2 消融里承认"m2 越大计算越贵"，没有把 T·N 对齐后再横比，按方向 R2.1 这批数字只能作趋势。
- `[我的]` **"更靠近决策边界"的机理是假设，不是验证**。§4.7 用 Cutmix 做对照：Cutmix 不是插值、不保证靠近边界，结果它在正常训练模型上比 SIM 好、对抗训练模型上比 SIM 差，作者据此说"验证了该假设"。这个对照只能说明"引入其他类别信息不总有效"，不能证明 Admix 的点真的更靠近边界，也没有测决策边界距离。
- `[我的]` **单次结果、无种子与方差**。全部 Table 与 Figure 均为单次实现；Figure 2/3 的曲线在 m2=3、η=0.2 附近变化平缓，峰值区域的差值可能落在随机采样的方差内。按方向 R2.2 这是主要不确定来源。
- `[我的]` **防御侧缺干净精度**。Table 5 的九个防御模型未报 clean accuracy，ASR 升高可能部分来自防御本身的低精度，而非攻击更强。[表 5，PDF 第 7 页](experiment.md)
- `[我的]` **白盒与黑盒混列**。表 2–4 的 Average/正文举例把代理自身的白盒列（≈100%）与黑盒列放一起，领域 R2.3 要求分开报；上表的 +8.0 点是我排除白盒后复算的口径。

## 待核

- `[待核]` 随机种子数与重复次数全文未报；Figure 2/3 的峰值是否有方差支撑无法判断。
- `[待核]` 每次迭代的 15 个梯度是否为 15 次独立前向（等价于 T·N=150），正文只给公式未报墙钟时间或查询数；若是并行批算，预算口径需另算。
- `[待核]` 九个高级防御模型（尤其 RS/ARS 认证防御）的 clean accuracy 未报，无法排除防御降精度带来的 ASR 假升。
- `[待核]` 采样图 x′ 是否每步从全 ImageNet 随机抽、是否排除与原图同类以外的过滤规则，§4.1 只说"from another category"，未给类别采样分布。

## 覆盖

本文 8 节、5 张图表，覆盖第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 4 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
