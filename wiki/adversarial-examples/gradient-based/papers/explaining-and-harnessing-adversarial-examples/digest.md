---
type: Digest
title: 速览：Explaining and Harnessing Adversarial Examples
description: 对抗脆弱性来自高维线性而非非线性；单步 sign 扰动让 MNIST 错误率到 89.4%–99.9%，对抗训练把它压到 17.9%。
status: draft
coverage: full
paper_title: Explaining and Harnessing Adversarial Examples
generated:
  by: deepseek-v4.1-flash/agent
  at: 2026-12-07T21:28:46+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-05T00:00:00+08:00
---

# 速览：Explaining and Harnessing Adversarial Examples

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 MNIST、预处理的 CIFAR-10 与 ImageNet 上，ε 取 0.007–0.25 的单步符号扰动（FGSM）把错误率从不到 1% 推到 87%–99.9%，而同样幅度的随机符号噪声只有 86.2%、均匀噪声 90.4%，所以起作用的不是幅度而是方向 [作者]。作者据此主张对抗脆弱性源于高维**线性**，不是模型非线性。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 被测模型自身，白盒（已知架构与参数） | [Method](method.md)（第 2 页） |
| 评测模型 | 同一模型；另做「原模型 ↔ 新模型」互攻的迁移对照 | [Experiment](experiment.md)（第 3–7 页） |
| 数据集 | MNIST、预处理的 CIFAR-10、ImageNet（GoogLeNet） | [Experiment](experiment.md)（第 3 页） |
| ε / 步数 / 步长 | MNIST ε=0.25、CIFAR-10 ε=0.1、ImageNet ε=0.007（8 bit 最小位）；T=1，步长即 ε | [Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 3 页） |
| 基线 | 干净图；随机 ±ε 符号噪声 86.2%；U(−ε,ε) 均匀噪声 90.4% | [Experiment](experiment.md)（第 6 页） |
| 计算预算是否对齐 | 幅度预算对齐（每像素 ≤ε）；计算预算未对齐——FGSM 需 1 次反传，两个噪声基线是 0 次 | [Method](method.md)（第 2 页） |

`[我的]` 这张表在库内的作用是给后续梯度类方法定零号基线：T=1、步长等于 ε、每像素幅度均匀。后入库的 BIM 与 MI-FGSM 都在这三条上做文章。

## 方法

- 方向只取梯度符号、幅度统一取 ε：η = ε·sign(∇ₓJ(θ,x,y))。每像素改动幅度相同，方向由交叉熵对输入的梯度符号决定 → [Method](method.md)（第 2 页）
- 线性解释给出这条式子的来路：wᵀx̃ = wᵀx + wᵀη，在 ‖η‖∞<ε 下最优解是 η = sign(w)，n 维输入下激活可涨 εmn。作者把这种高维累积称为 accidental steganography → [Method](method.md)（第 2 页）
- 对抗训练把扰动样本写进训练目标而不是改数据分布：J̃ = αJ(θ,x,y) + (1−α)J(θ, x+ε·sign(∇ₓJ))，全部实验取 α=0.5 → [Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）
- 在逻辑回归上该目标可精确求解，得 min E ζ(y(ε‖w‖₁ − wᵀx − b))，与 L1 权重衰减只差惩罚项的位置：这里从激活里减，不是加进代价 → [Method](method.md)（第 4 页）

四条里只有第一条是「怎么造样本」，后三条是「怎么解释它」和「怎么防」。缺了第二条，第一、三条就只是工程技巧，解释不了跨架构泛化。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| 单步符号扰动足以让 MNIST 浅层 softmax 几乎全错 | ε=0.25：错误率 99.9%，错误标签平均置信度 79.3% | [Experiment](experiment.md)（第 3 页） | 单次报告，无方差 | 与同表 maxout 同 ε |
| 更「深」的模型错误率更低，但错得更有把握 | ε=0.25：maxout 错误率 89.4%，置信度 97.6% | [Experiment](experiment.md)（第 3 页） | 单次 | 与浅层 softmax 同 ε |
| 预处理的 CIFAR-10 上同样成立 | ε=0.1：conv maxout 错误率 87.15%，错误标签平均概率 96.6% | [Experiment](experiment.md)（第 3 页） | 单次 | 同 ε |
| 极小扰动就能翻转 ImageNet 的 top-1 | ε=0.007：panda 57.7% → gibbon 99.3% | [Experiment](experiment.md)（Fig.1，第 1 页） | 单图示例，非统计口径 | 只作存在性证据 |
| 对抗训练显著压低对抗样本错误率 | 89.4% → 17.9% | [Experiment](experiment.md)（第 6 页） | 单次 | 与未做对抗训练的同架构比 |
| 对抗训练不显著损害干净精度 | maxout+dropout 0.94% → 0.84%；加到 1600 units/层并用对抗验证集早停，5 个种子 4 次 0.77%、1 次 0.83%，均值 0.782% | [Experiment](experiment.md)（第 6 页） | 5 个种子 | 与 dropout 微调 DBM 的 0.79% 统计上不可区分 |
| 随机噪声几乎无效，增益来自方向而非幅度 | 随机 ±ε 符号噪声 86.2%（置信度 97.3%）；U(−ε,ε) 90.4%（97.8%） | [Experiment](experiment.md)（第 6 页） | 单次 | 与 FGSM 同 ε |
| 扰动可跨模型迁移 | 原模型样本在新模型上 19.6%；新模型样本在原模型上 40.9%；误分类时平均置信度仍 81.4% | [Experiment](experiment.md)（第 6 页） | 单次 | 两模型同为 maxout |
| 生成式模型也脆弱，所以「生成式训练能解决」不成立 | MP-DBM（MNIST 干净错误率 0.88%）在 ε=0.25 对抗样本上错误率 97.5% | [Conclusion](conclusion.md)（§9，第 7 页） | 单次 | 与判别式 maxout 同 ε |
| 集成不能防御 | 12 个 maxout 集成：对整集成攻击 91.1%，对单成员攻击 87.9% | [Conclusion](conclusion.md)（§9，第 7 页） | 单次 | 与单模型 89.4% 同 ε |
| RBF 网络天然免疫，代价是置信度极低 | 无隐层 shallow RBF 在 ε=0.25 样本上错误率 55.4%，错误样本置信度仅 1.2%；干净样本平均置信度 60.6% | [Experiment](experiment.md)（§7，第 6–7 页） | 单次 | 与线性模型同 ε |
| 对抗样本占据宽子空间，不是细密口袋 | maxout 样本上 RBF 仅 16.0% 预测出 maxout 的类、softmax 54.6%；限定两者都错时 softmax 84.6%、RBF 54.3% | [Experiment](experiment.md)（§8，第 7 页） | 单次 | 同一批样本跨模型预测 |

## 局限

- `[作者]` 线性解释是假设而非证明：原文写的是「假设各网络近似同一个线性分类器」，再用 §8 的跨模型实验支撑。
- `[作者]` sign 的导数处处为 0 或未定义，对抗训练时模型无法预判对手的下一步反应；旋转、缩放这类可微的梯度变换虽可导，正则效果反而更弱。
- `[作者]` 线性模型没有容量做对抗训练，只有含隐层的模型（通用逼近定理适用）才值得训练；RBF 是精度-召回权衡的一端，深 RBF 与二次单元训练困难，作者没给可行解。
- `[作者]` 逻辑回归上的对抗训练只在小规模设置验证，L1 系数 0.0025 已使训练误差超过 5%。
- `[我的]` 除 §6 的 5 种子 0.782% 外，全文数字都是单次报告，没有方差；跨方法的「高 N 点」只能当点估计。
- `[我的]` 「随机噪声无效」这个对照偏弱：随机噪声不是攻击，它无效只说明扰动要朝向某个方向，不足以证明对抗训练等价于 hard example mining。
- `[我的]` 幅度预算对齐但计算预算不对齐（FGSM 1 次反传 vs 噪声 0 次）。这一项不影响本篇结论，但引它的后续工作若要谈「同成本」需另设对照。

## 待核

- Fig.4 的 ε 扫描曲线只以位图存在，正文说「连续区域而非细密口袋」，但坐标轴范围与采样间隔无法从文本层读出，判断不了扫描粒度是否足以排除离散口袋。
- §6 报告对抗训练后误分类时平均置信度仍 81.4%，没给同设置的干净图置信度，无法判断置信度校准是否变差。
- ImageNet 上只做了单图 FGSM 演示，没有对抗训练结果；「可扩展到大规模」是外推还是另有未列出的实验，PDF 文本层无法确定。
- 附录 A 的 rubbish class examples 只有定性描述，没给生成成功率的分母，「无处不在」缺量化含义。

## 覆盖

本文 9 节、11 张图表，覆盖 第 1–11 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 1 页）、[Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 3 页）、[Acknowledge](acknowledge.md)（第 9 页）、[Conclusion](conclusion.md)（第 7 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 10 页）。
图表：[assets/index.md](assets/index.md)（11 个文件）。
