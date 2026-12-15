---
type: Digest
title: 速览：Improving Adversarial Transferability with Local Perturbation Augmentation
description: Improving Adversarial Transferability with Local Perturbation Augmentation 的主张、设定、关键数字与可信边界。翻章节页之前先读这一页。
status: draft
coverage: full
paper_title: Improving Adversarial Transferability with Local Perturbation Augmentation
generated:
  by: workbuddy/agent
  at: 2026-12-09T21:09:48+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-07T00:00:00+08:00
---

# 速览：Improving Adversarial Transferability with Local Perturbation Augmentation

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。论文为 CVPR 开放获取版，页脚声明与录用版相同；归档 PDF 共 11 页，正文引用了附录但没有附上来。

## 一句话

在 ILSVRC 2012 验证集 1000 张图、ε=16/255、T=10、RN-50 代理下，LPAA 对十个黑盒目标的平均攻击成功率是 **78.5%**，PGN 是 **75.0%**，高 **3.5 点**；论文表的 80.0% 把白盒列也计入了均值，重算后才是黑盒口径。[表 1，PDF 第 6 页](experiment.md)

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 主表用 RN-50、RNX-50、ViT-B；组合实验用 RN-50 | [§4.1，PDF 第 5–6 页](experiment.md) |
| 评测模型 | 5 CNN（RN-50、DN-121、RNX-50、CNX-T、Inc-v3）+ 6 ViT（ViT-B、PiT-B、Vis-S、CaiT-S、Swin-T、DeiT-S）+ 3 对抗训练模型；防御：NRP、HGD、Bit-Red | [§4.1.3，PDF 第 5 页](experiment.md) |
| 数据集 | ILSVRC 2012 验证集随机 1000 张，几乎所有被测模型都分类正确 | [§4.1.1，PDF 第 5 页](experiment.md) |
| ε / 步数 / 步长 | ε=16/255（L∞）、T=10、α=1.6/255=ε/T、μ=1.0；LPAA 另用 N=20、p=0.95、β=35；PI 用 T=5、α=3.2/255、η=3 | [§4.1.4，PDF 第 6 页](experiment.md) |
| 基线 | GRA、PGN、ANDA、MuMoDIG；DIM、TIM、SIM、Admix、SIA；邻域采样类 VMI-FGSM、GRA、PGN、GAA | [§4.1.2，PDF 第 5 页](experiment.md) |
| 计算预算是否对齐 | **未对齐**。MuMoDIG 被单独放宽到 NT=20；LPAA 每步算 N=20 个子空间梯度，论文没有报梯度调用数或墙钟时间 | [`[我的]` 见局限](experiment.md) |

## 方法

- `[作者]` **LPA**：每步对当前扰动按二值掩码取子空间，在 `x + δ⊙M_i·β` 处求梯度，再对 N 个独立掩码的梯度取平均后 sign 更新。p=0.95 表示每元素以 0.95 概率置零，β=35 放大保留分量的采样范围。[式 (3)–(6)、算法 1，PDF 第 3–4 页](method.md)
- `[作者]` **PI**：GMIPI 把 GMI 的动量方向投影到 `[-ηα, ηα]` 得到初始扰动；再用 LPA 处理 `x+δ_M` 得 δ₀，投影后作为首步方向先验。原文明确 δ₀ 只作第一步的方向先验，后续更新独立。[式 (7)–(8)，PDF 第 5 页](method.md)
- `[我的]` 改动落在**梯度求值点与更新方向**：掩码和 β 改变的是求梯度的位置，平均与 mask 后的 sign/动量决定更新方向，因此归 gradient-based；输入变换类方法在这里是组合项，不是主要贡献。[Method](method.md)
- `[我的]` 与库内 GMI 的关系是反向借用：GMI 初始化动量，LPAA 把 GMI 的动量方向转成初始扰动，再叠加自己的 LPA 初始化。算法 1 第 11 行在 t=1 时写 `δ=t−1 ← 0`，与正文「δ₀ 作为首步方向先验」冲突；表 5 显示初始化确实有效，推断该行是记号或排印问题。[待核](method.md)
- `[作者]` 与随机邻域采样的区别定位在扰动本身而非迭代点：掩码控制子空间大小，β 控制采样范围，作者称采样区域更大、更新方向更一致。[§3.4、图 3，PDF 第 5 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` RNX-50 代理平均 86.5%，PGN 82.2% | 86.5 / 82.2，差 4.3 | [表 1，PDF 第 6 页](experiment.md) | 单次，无种子数 | 均值含白盒列；黑盒重算 LPAA 84.5 / PGN 80.7 |
| `[作者]` ViT-B 代理平均 91.5%，SIA 85.8% | 91.5 / 85.8，差 5.7 | [表 1，PDF 第 6 页](experiment.md) | 单次，无种子数 | 均值含白盒 99.4；黑盒重算 LPAA 90.6 / SIA 84.6 |
| `[作者]` RN-50 代理打五个防御平均 76.6%，PGN 70.9% | 76.6 / 70.9，差 5.7 | [表 2，PDF 第 6 页](experiment.md) | 单次 | 同为 T=10；防御模型未报 clean accuracy |
| `[作者]` 与输入变换组合平均提升近 50% | DIM 40.1→85.5、TIM 27.8→80.7、SIM 36.7→88.3、Admix 41.8→90.0 | [表 3，PDF 第 7 页](experiment.md) | 单次 | 组合式收益，各基线预算未在表内重述 |
| `[作者]` PI 与 LPA 可迁移到别的采样方法 | PI 平均 +7.75，LPA 再 +3.2；VMI-FGSM 在 ViT-B/PiT-B 目标上反而下降 | [表 4，PDF 第 7 页](experiment.md) | 单次 | 同表内有负例，作者已点名 |
| `[作者]` GMIPI+LPAPI 初始化最优 | 87.2 / 72.7 / 79.7（CNN / ViT / ATM），无初始化 64.6 / 50.1 / 53.3 | [表 5，PDF 第 8 页](experiment.md) | 单次 | 只换初始化，其余超参固定 |
| `[我的]` β 与 p 只给热力图 | p≈0.75–0.97 区间较高，p=0.99 下降；最终 p=0.95、β=35 | [图 4，PDF 第 8 页](experiment.md) | 定性 | 位图里的数字受字体编码影响，机器读不准；ViT 图在缺失的附录 D.1 |

## 局限

- `[作者]` 作者把「只利用部分扰动也能迭代优化」作为新视角写进结论，但没有给出理论界。[结论，PDF 第 8 页](conclusion.md)
- `[我的]` **均值混入白盒列**。表 1 的 Avg. 把带 `*` 的白盒成功率一起平均，RN-50 LPAA 十一个格子均值 79.96 才约等于表中 80.0；剔除白盒后是 78.47。领域 R2 要求白盒与黑盒分开报，这里的平均口径会让迁移性被高估约 1.5 点。
- `[我的]` **算力差异未被记入对照**。LPA 每步取 N=20 个子空间，T=10 已是 200 次梯度计算，再加 PI 的两段初始化；GRA/PGN/SIA 等基线只跑 T=10。论文只给 MuMoDIG 加了 NT=20，没有给 LPAA 做任何等算力基线，也没有墙钟时间，因此表格领先不能归因为更新规则本身。
- `[我的]` **附录缺失**。正文五处指向 Appendix A、C.1、C.2、C.3、D、D.1，提供的 11 页 PDF 没有附录；算法细节、更多结果表与 ViT 消融无法核对。
- `[我的]` 所有结果为单次实验，全文没有种子数、重复次数或方差；表 1 多数领先幅度在 1.5–5.7 点，方差未知时不能称显著。
- `[我的]` 表 2 的防御实验没有报 NRP、HGD、Bit-Red 的 clean accuracy，按领域 R2 不能把成功率变化单独归给攻击方法。
- `[我的]` 算法 1 第 11 行与 §3.3 的初始化叙述相互冲突，无法从正文判断实现里 δ₀ 是否真正参与首步。

## 待核

- 附录是否另存为补充材料；若存在，补核 Appendix A 的 flat local optimum 论证与 D.1 的 ViT 参数扫描。
- GMIPI「follow GMI 默认设置」的具体预收敛步数与步长；本库 GMI 条目记 P=5、S=10，但原文此处没有复述。
- 表 3、表 4 中组合方法各自使用的 T 与梯度预算是否与 LPAA 相同。
- 算法 1 第 11 行 `δ=t−1 ← 0` 是否为排印错误，以及开源实现是否保留了初始化扰动。
- 图 4 热力图的精确数值；位图字体编码导致提取文本不可读，需回 PDF 第 8 页人工读取。
- 防御模型 clean accuracy 与多随机种子结果。

## 覆盖

本文 8 节、15 张图表，覆盖 第 1–11 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（15 个文件）。
