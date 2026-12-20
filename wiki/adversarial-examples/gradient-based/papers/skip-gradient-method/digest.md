---
type: Digest
title: '速览：Skip Connections Matter: On the Transferability of Adversarial Examples Generated
  with ResNets'
description: SGM 把残差块梯度按衰减因子 γ 缩小、让更多梯度走跳连，从而改变更新方向；ImageNet 5000 张、ε=16、8 源模型→IncV3 下均值 27.20%→46.95%（+19.75），DN201→IncV3 达 65.48%（PGD 36.01%）；依赖 γ 与源架构、对鲁棒模型 SGM 单用不如 TI。
status: draft
coverage: full
paper_title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated
  with ResNets'
generated:
  by: workbuddy/agent
  at: 2026-12-20T18:25:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-18T00:00:00+08:00
---

# 速览：Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 验证集 5000 张、ε=16、8 个 ResNet/DenseNet 源模型→IncV3 的黑盒设定下，SGM 用衰减因子 γ 缩小残差模块梯度、让更多梯度走跳连，把 PGD 的迁移成功率从均值 27.20% 提到 46.95%（+19.75 点），DN201 源上从 36.01% 提到 65.48%；但幅度随 γ 与源架构变化很大，对鲁棒训练模型 SGM 单用（26–36%）还不如 TI（40–43%）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 8 个：ResNet-18/34/50/101/152、DenseNet-121/169/201（均 ImageNet 训练）；集成实验用 RN34+RN152+DN201 | §3.3、§4、§4.3 |
| 评测模型 | 7 个非鲁棒：VGG19、RN152、DN201、SE154、IncV3、IncV4、IncResV2；3 个鲁棒（集成对抗训练）：IncV3ens3、IncV3ens4、IncResV2ens3 | §4、Table 2/3/5 |
| 数据集 | ImageNet 验证集随机 5000 张，均被所有源模型正确分类；非鲁棒与鲁棒实验同批图 | §3.3、§4 |
| ε / 步数 / 步长 | L∞ ε=16（像素 0–255）；非鲁棒 10 步、鲁棒 20 步；步长 α=2；γ=0.2（ResNet 源）/0.5（DenseNet 源）用于多步，案例研究 γ=0.5；单步 FGSM 版 γ=0.5/0.7。VGG/ResNet/DenseNet 输入裁 224×224，Inception 系 299×299，源目标尺寸不符时缩放扰动 | §3.3、§4、§4.1、Table 1 |
| 基线 | FGSM、PGD；MI、DI、TI；组合 MI+DI；TI 为鲁棒模型主基线 | §4、Table 2–7 |
| 攻击设定 | untargeted；源目标同架构时直接用源模型当目标（等价白盒）；跨架构时按目标输入尺寸 resize 扰动 | §4 Threat Model |
| 计算预算是否对齐 | 对齐：SGM 与 PGD/MI/DI/TI 同为 10 步（非鲁棒）/20 步（鲁棒），α=2；SGM 仅反传时多乘一个 γ，作者称无额外计算开销 | §4、§3.2 |
| 种子 / 重复 | 5 次不同随机种子，报均值±标准差（Table 4 省略标准差，称很小） | §3.3、§4、Table 4 注 |

`[我的]` 方向必录项：梯度分解 `∂ℓ/∂x = (∂ℓ/∂z_L)·∏_{i=l}^{L−1}(∂f_{i+1}/∂z_i + 1)·∂z_l/∂x`（式 8），SGM 在残差项前乘 γ∈(0,1] 得 `∇̃_x ℓ = (∂ℓ/∂z_L)·∏_{i=0}^{L−1}(γ·∂f_{i+1}/∂z_i + 1)·∂z_0/∂x`（式 9），更新仍走 `sign(·)` 的迭代式（式 10）。γ=1 即普通 PGD，拿掉 γ 衰减后梯度回到原梯度、SGM 主张不成立，按方向 R4 归 gradient-based。这是改梯度估计本身，不是换目标（不归 advanced-objective）、不是换模型或模型组合（不归 model-related/ensemble）、不是变换输入（不归 input-transformation）；模型只是提供跳连这一可被操纵的结构，贡献落在更新方向。核心机制是γ 沿反传路径累积，越靠底的残差梯度被乘 γ 的次数越多（§3.2）。

## 方法

- 将残差网络按跳连分解为不同长度的路径，把 loss 对输入的梯度写成各残差块 `(∂f/∂z + 1)` 的连乘（式 6–8）→ [Method](method.md)
- 在分解式中给每个残差项的梯度乘衰减因子 γ∈(0,1]，相对放大跳连梯度，得到"skipped gradient"（式 9）→ [Method](method.md)
- 用该梯度的 sign 做迭代更新，即 FGSM/PGD 的反传 gradient 换成 skipped gradient（式 10）；γ 沿路径累积，浅层残差梯度被衰减更多 → [Method](method.md)
- γ 的选择只看源模型、与目标无关，作者据图 3 建议在源模型上调 γ（DenseNet 源约 0.5，ResNet 源要更大衰减）→ [Experiment](experiment.md)
- SGM 是通用的：任何有跳连的网络都能用，反传时给残差梯度乘 γ 即可，作者称无额外计算开销 → [Method](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 8 源→IncV3，SGM 普遍提升 PGD 迁移率，除 RN18 外增益均 >13% | 均值 27.20%→46.95%（+19.75）；逐源增益 5.69/19.05/13.91/15.40/18.28/26.67/29.55/29.47 | Table 1（p5）、§3.3 | 5 种子均值±std，std 量级 0.1–0.8 | 同 ε=16、同 10 步、同 α=2，仅 γ 不同；纯单变量对照 |
| `[作者]` DN201→IncV3 最佳，正文称 35.48%→65.38%（>29 点） | 表格实际 36.01%→65.48%（+29.47）；正文数字与表格差 0.53/0.10 | Table 1 vs §3.3 正文 | 5 种子 | 同预算；正文数字疑笔误 `[待核]` |
| `[作者]` 多步 RN152/DN201→7 非鲁棒目标，SGM 大幅领先 | 6 个黑盒目标均值：RN152 源 32.09%→62.42%，DN201 源 41.82%→70.09% | Table 3（p7）、§4.1 | 5 种子，std 0.02–1.22 | 同 10 步同 ε；对标 MI/DI/TI 同预算 |
| `[作者]` DN201→SE154 SGM 72.03%，比 MI/DI 高 >7%/>10% | 72.03% vs MI 64.38%、DI 61.75% | Table 3、§4.1 | 5 种子 | 同预算 |
| `[作者]` 与现有方法组合再提升；MI+DI+SGM 把 SOTA 从 ~71% 推到 ≥80.52% | Table 4 MI+DI 均值 82.42%→89.09%（+6.67）；最低目标 IncRes 71.05%→80.50% | Table 4（p8）、§4.1 | 5 种子，Table 4 省略 std | 同预算；正文"80.52"与表格 80.50 差 0.02 `[待核]` |
| `[作者]` 鲁棒模型上 SGM 单用不如 TI，组合 TI 再提升 | RN152 源三鲁棒均值：TI 43.12%、SGM 26.45%、TI+SGM 49.79%；DN201 源 TI 39.68%、SGM 36.24%、TI+SGM 44.27% | Table 5（p8）、§4.2 | 5 种子 | 同 20 步同 ε |
| `[作者]` 集成 3 源 + SGM 在鲁棒模型上超过 Dong et al. 2019 的 6 源结果 | IncV3ens3 上 TI+SGM 87.65% vs 文献 84.8% | Table 7（p9）、§4.3 | 5 种子 | 源模型数不同（3 vs 6）、架构不同，跨论文横比 `[我的]` 不可直接归因 |
| `[作者]` SGM 改进弱白盒 FGSM；ε≤2 时无优势 | 图 4a ε=8 白盒成功率；图 4b/c 扫 ε∈[1,64] | Figure 4（p10）、§4.3 | 单图无 std | 同 ε 对照 FGSM/SGM |

## 局限

- `[作者]` 鲁棒训练模型上 SGM 单用不如 TI（§4.2）；γ 过小会丢掉高层类别相关信息，反而不利（§4.3）；ε≤2 时 skip gradient 无优势（§4.3）。
- `[作者]` 提升来自"跳连暴露更多跨模型可迁移的低层信息"这一解释，是动机性论断而非直接观测。
- `[我的]` 主张与"换模型"纠缠：表格同时显示"同一源下 SGM 提升"与"同方法下更多跳连更迁移"两个效应，前者是梯度算法改动（本方向），后者是架构性质（model-related）；作者把两者都算作 SGM 的成绩，但只有前者是纯单变量。
- `[我的]` 跨论文比较（Table 7 vs Dong et al. 2019）源模型数量与架构都不同，领先不能归因于 SGM 本身。
- `[我的]` 图 1 的跳连成功率示意用 BIM 生成、只测一个 VGG19 目标，属于观察性案例，不构成统计证据。
- `[我的]` 增益高度依赖 γ 与源架构（RN18 仅 +5.69，DN201 +29.47），无"通用最优 γ"；作者给的调参法是在源模型上挑 γ，但目标未知时仍要多目标验证。
- `[我的]` 所有实验 L∞、untargeted，未报 L2 或 targeted；干净准确率未报告。

## 待核

- `[待核]` Table 1 正文（35.48%→65.38%）与表格（36.01%→65.48%）数字不一致，哪个为准。
- `[待核]` Table 4 正文"at least 80.52%"与表中最低 80.50% 差 0.02，是否笔误。
- `[待核]` 表 4 组合增益正文写 11.98%–21.98%，逐格差值实为 12.01–21.88（DN201 自列 99.84→99.52 为下降，被排除），范围不一致。
- `[待核]` 跨架构时"resize 扰动到目标输入尺寸"的具体缩放算法（插值方式）未说明，可能影响复现。
- `[待核]` 图 1 中 BIM 案例的具体攻击步数与 γ 未标注（只给了 ε=16、5000 张、VGG19 目标）。
- `[待核]` 鲁棒模型用的 3 个集成对抗训练模型（IncV3ens3 等）权重来源与版本未记。

## 覆盖

本文 9 节、6 张图表，覆盖 第 1–15 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 4 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 10 页）、[Conclusion](conclusion.md)（第 10 页）、[Reference](reference.md)（第 11 页）、[Appendix](appendix.md)（第 13 页）。
图表：[assets/index.md](assets/index.md)（6 个文件）。
