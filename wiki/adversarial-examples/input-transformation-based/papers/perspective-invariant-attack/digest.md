---
type: Digest
title: 速览：Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples
description: Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples 的主张、设定、关键数字与可信边界。翻章节页之前先读这一页。
status: draft
coverage: partial
paper_title: Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples
generated:
  by: workbuddy/agent
  at: 2026-12-05T18:48:38+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-03T00:00:00+08:00
---

# 速览：Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 NIPS2017 的 1000 张 ImageNet、ε=16/255、T=10、RN-50 代理、8 个 CNN/ViT 受害模型的 untargeted 设定下，多自由度透视变换 PIA 把平均 ASR 从最强基线 SID 的 82.2% 提到 82.9%（+0.7 点），与辅助变换组池的 PIA-Mix 提到 85.5%（比 SID 高 3.3 点）。`[作者]` 更宽的增益出现在难模型上（RN-50 代理：ViT 60.0%、ConViT 54.3%，SID 为 58.1%、52.8%）。`[我的]` 单一 PIA 对最强基线只领先 0.7 点、落在多次运行的方差带内，真正拉开差距的是组池 PIA-Mix。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | ImageNet：RN-50、DN-121、Inc-v3、MB-v2，以及四个代理的集合；CIFAR-10：Inc-v3、MB-v2 及二者集合；MLLM 攻击固定 RN-50 | [§IV-A，PDF 第 6–7 页](experiment.md)；[表 IV，PDF 第 10 页](experiment.md) |
| 评测模型 | ImageNet：4 CNN（RN-50/DN-121/MB-v2/Inc-v3）+ 4 Transformer（ViT/LeViT/ConViT/PiT）+ 3 对抗训练集成（Inc-v3ens3/ens4、IR-v2ens）+ 净化防御（HGD/NRP/DiffPure 护 ViT、ConViT）；CIFAR-10：Inc-v3、MB-v2、RN-20、RN-20-ens-gal/dv；MLLM：Qwen2-VL、Claude-3.5、GPT-4o | [§IV-A，PDF 第 6–7 页](experiment.md)；[表 VI–VIII，PDF 第 10–13 页](experiment.md) |
| 数据集 | NIPS2017 竞赛 1000 张 ImageNet（299×299）；CIFAR-10 每类随机取 100 张共 1000 张（32×32）；MLLM 攻击从 ImageNet 集随机抽 100 张 | [§IV-A，PDF 第 7 页](experiment.md)；[§IV-E，PDF 第 11、13 页](experiment.md) |
| ε / 步数 / 步长 | ε=16/255；T=10；步长 η=2/255；动量 μ=1.0；untargeted，负交叉熵损失 | [§IV-A，PDF 第 7 页](experiment.md) |
| 基线 | DI、TI、DeCoWA、SIA、BSR、SID，均基于 MI-FGSM（省略 MI 前缀）；搜索框架 L2T、OPS；本文方法 PIA、PIA-Mix | [§IV-A，PDF 第 7 页](experiment.md) |
| 本文特有参数 | 失真预算 δmax=0.6；顶点模式分布 π=(0.4,0.3,0.2,0.1)（8/6/4/2 DOF）；组池 P=PIA+SID，概率 (0.5,0.5)；每迭代变换副本数 N=20 | [§IV-A，PDF 第 7 页](experiment.md)；[表 X–XII，PDF 第 11–13 页](experiment.md) |
| 计算预算是否对齐 | 名义对齐：表 II/表 XII 各攻击同为 T=10、N=20，组池保持 N 不变，耗时应同量级。表 V 实测固定变换类 0.729–1.217 s/张，PIA 0.739 s、PIA-Mix 0.962 s。`[我的]` 本方向 R2.1 的 T·N 口径下budget 相当；搜索类 L2T/OPS 的 T·N 高一个量级，单独分组列出 | [§IV-D 表 V，PDF 第 10 页](experiment.md) |

## 方法

只写改变梯度/更新方向的机制：

- `[作者]` **多自由度顶点采样**：把透视变换的 8 个自由度按层级组织为 2-DOF 平移、4/6-DOF 仿射到 8-DOF 射影；随机在四个角点附近按 ±δmax·h/2、±δmax·w/2 采样新顶点，解 3×3 单应矩阵，越界部分裁回原尺寸。线性实验显示 DOF 越高 ASR 单调上升（2/4/6/8 DOF 平均 73.6/75.2/76.9/80.7%），且 h31、h32 两个投影项是关键：强制置零使 8-DOF 从 80.7% 掉到 77.0%（6-DOF 水平）。→ [Method §III-B/III-C.2，PDF 第 3–5 页](method.md)、[表 X，PDF 第 12 页](experiment.md)
- `[作者]` **多 DOF 混合分布**：按类别分布 π=(π4,π3,π2,π1) 每次迭代抽不同 DOF 的变换，(0.4,0.3,0.2,0.1) 高 DOF 加权最优，平均 82.9%，比单一 8-DOF 的 80.7% 高 2.2 点；均匀分布 82.0% 亦高于单一 8-DOF。→ [§V-A，PDF 第 11–12 页](experiment.md)
- `[作者]` **互补变换组池（PIA-Mix）**：维护一个变换池，每副本按概率抽一种变换，PIA+SID (0.5,0.5) 默认；总副本数 N 固定，不增加算力。组池的增益来自变换互补而非多算：固定 PIA 概率 0.5 时，PIA+SID 85.5% > PIA+SIA 83.6% > PIA+BSR 83.4%，且 PIA+SID 优于四方法全池 85.2%。→ [Method §III-C，PDF 第 4–5 页](method.md)、[§V-C，PDF 第 12 页](experiment.md)
- `[作者]` **非刚性变换对照**：Table I 比较等量的弹性/TPS 等非刚性高自由度变换，结论是更高灵活性不带来更好迁移（Perspective 49.3% > Affine 41.3% > TPS 37.5% > Elastic 23.0%），作者据此论证 8-DOF 射影是保持直线与全局结构的"平衡点"。→ [Method §III-B 表 I，PDF 第 4 页](method.md)
- `[我的]` 按方向 R4 判断是否入本方向：变换在每次迭代的前向里施加，且论文明确声称它改变梯度方向（"reducing overfitting"、梯度平均），两项成立。它以射影变换扩大输入多样性，与已有 DI/TI/SI 同属输入变换家族，不引入新的损失项或更新规则，归 `input-transformation-based`。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` ImageNet 主表 SOTA（四代理平均最优） | RN-50 代理平均 ASR：PIA 82.9%、PIA-Mix 85.5% vs SID 82.2%；DN-121：82.5/85.1 vs 81.8；Inc-v3：78.9/80.3 vs 77.9；MB-v2：80.7/82.7 vs 80.6 | [表 II，PDF 第 8–9 页](experiment.md) | 单次，表 IX 另报 5 次运行 | 同 T=10、N=20、MI 框架；同 8 个受害模型 |
| `[作者]` 5 次运行稳定性 | PIA-Mix 最大标准差 0.30%，低于 BSR 0.81%、SID 0.64%；PIA 最大 0.50% | [表 IX，PDF 第 12 页](experiment.md) | 5 次运行，给出均值±标准差 | 同代理 RN-50、同 8 个受害模型；`[我的]` 0.7 点的单一 PIA 对 SID 领先需按逐模型标准差核（ViT PIA 0.39 vs SID 0.44、ConViT PIA 0.42 vs SID 0.47） |
| `[作者]` 组合兼容：固定 DI-TI | DI-TI-PIA-Mix RN-50 87.9% vs DI-TI-SID 85.4%（+2.5）、DI-TI-SIA 82.0%（+5.9） | [表 III，PDF 第 9–10 页](experiment.md) | 单次 | 同 N=20、T=10、MI 框架 |
| `[作者]` 组合兼容：搜索框架 | OPS+PIA 94.2% vs OPS 93.2%（+1.0）；L2T+PIA 92.1% vs L2T 90.9%（+1.2），RN-50 代理 | [表 III，PDF 第 9 页](experiment.md) | 单次 | 搜索框架 T·N≈2000+，与固定变换非同一算力档，作者单列一组 |
| `[作者]` 集成代理 | PIA-Mix 平均 94.1% vs SID 92.8%（+1.3）；PIA 93.2% | [表 IV，PDF 第 10 页](experiment.md) | 单次 | 同四代理集合、同 8 个受害模型 |
| `[作者]` 12 种防御配置 | RN-50 代理平均：PIA-Mix 45.4% vs SID 42.1%（+3.3）、BSR 36.8%；DN-121 代理 45.7% vs 42.6% | [表 VI，PDF 第 11 页](experiment.md) | 单次 | 同防御集合；`[待核]` 净化类防御（NRP/DiffPure）未报 clean accuracy，按领域 R2 其 ASR 变化不能单独归给攻击 |
| `[作者]` CIFAR-10 跨数据集（超参未改） | Inc-v3 代理平均：PIA-Mix 87.3% vs SIA 82.9%（+4.4）、SID 81.9%（+5.4）；集成代理 91.2% vs 87.1% | [表 VII，PDF 第 11 页](experiment.md) | 单次 | 同超参、同 4 个受害模型；CIFAR 仅用 CNN，无 ViT 受害模型 |
| `[作者]` 多模态大模型，闭合/开放两种提示 | MI 框架 PIA-Mix 平均 66.0/75.0% vs SID 59.3/66.0%；DI-TI 下 69.6/79.3% vs 64.6/72.3% | [表 VIII，PDF 第 13 页](experiment.md) | 单次，100 张样本 | 同 RN-50 代理、同 3 个 MLLM；开放协议用 Claude-3.5 当裁判 |
| `[作者]` 效率 | RTX 3090 上 PIA 0.739 s/张、PIA-Mix 0.962 s vs SID 1.217 s、SIA 0.823 s、BSR 0.729 s | [表 V，PDF 第 10 页](experiment.md) | 单机单次测量 | 同 T=10、N=20；硬件与 batch 口径未细报 |

## 局限

- `[作者]` 结论承认现有方法都在图像平面内做空间增广、忽略视角变化带来的全局透视变换；本文聚焦补上这一变换类型，未声称给出统一迁移理论。[Conclusion，PDF 第 13 页](conclusion.md)
- `[作者]` 在动机里主动提出一个边界：非刚性变换（TPS、Elastic）自由度更高却可能破坏稳定梯度方向；表 I 的对照支持"8-DOF 射影是平衡点"，但只对单个代理-目标对（RN-50→ConViT）做过。[Method §III-B 表 I，PDF 第 4 页](method.md)
- `[我的]` **单一 PIA 对最强基线的优势很薄**：主表四个代理里 PIA 比 SID 平均高 0.7、0.7、1.0、0.1 点。按表 IX 的 5 次运行标准差，这些差值普遍小于或接近波动范围；论文标题与结论的"显著超越"主要靠 PIA-Mix 支撑，而 PIA-Mix 是 PIA+SID 的组合，不能单独归功于透视变换。
- `[我的]` **预算口径需分两层看**：固定变换组内 T=10、N=20 对齐，表 V 耗时也支持"组池不额外增加算力"，这一层干净。但跨学科比较时（搜索框架 L2T/OPS 的 T·N≈2000+），PIA 作为插件加入(+1.0~1.2 点)是低算力增量；论文把两组放同一表但已分组，未混淆。
- `[我的]` **消融的规模偏小**：DOF、δmax、组池三组消融都在单一 RN-50 代理、8 个 ImageNet 目标上做，未验证结论对其它代理与 CIFAR-10 是否成立；"δmax=0.6 最优"可能因目标集而异。
- `[我的]` **"视角不变"是几何动机而非真实 3D 渲染**：论文在威胁模型里明说 viewpoint analogy 只是动机，透视变换纯是数字图像变换。因此本文测的是射影类输入增广的迁移性，不是对真实视角变化的不变性，命名容易误导。

## 待核

- `[待核]` 主表与消融表只给单次 ASR（表 IX 例外），按领域 R2 与方向 R2.2，需要确认 ±0.7 点的 PIA vs SID 差距在多种子下是否稳定；表 IX 虽给 5 次标准差但未对差值做显著性检验。
- `[待核]` 表 I（非刚性对照）只在 RN-50→ConViT 一个代理-目标对上做，且 Table I 的 Baseline MI-FGSM 13.7% 与主表 Table III 同代理 MI 的 ConViT 13.7% 一致；非刚性变换是否在不同的超参搜索下能追上 8-DOF，论文只说做了 sweep 未给全部数据点。
- `[待核]` 表 VI 防御配置中净化类（NRP、DiffPure）与对抗训练集成（Inc-v3ens*、IR-v2ens）未报 clean accuracy，按领域 R2 其 ASR 变化不能单独归给攻击方法。
- `[待核]` Table V 效率数字的 batch size、图像预处理与是否含模型加载未报，跨硬件不可直接比较。
- `[待核]` 表 VIII 开放式协议用 Claude-3.5 同时作为被攻击模型与裁判，存在自评偏差；论文未说明裁判是否在与被攻击时相同的配置下工作。
- `[待核]` 公式(8)的取整与越界裁剪（out-of-frame 裁回原尺寸）可能影响有效变换分布，消融未单独隔离这一处理的影响。

## 覆盖

本文 7 节、23 张图表，覆盖 第 1–14 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）、[Conclusion](conclusion.md)（第 13 页）、[Reference](reference.md)（第 13 页）。消融研究 V 节（第 11 页）归入 Experiment 章节。
图表：[assets/index.md](assets/index.md)（23 个文件）。
