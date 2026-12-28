---
type: Digest
title: 速览：Learning Transferable Adversarial Examples via Ghost Networks
description: Ghost Networks 用 dropout 侵蚀与跳连侵蚀把单个代理模型变成大量虚拟模型（ghost networks），再按迭代轮换做 longitudinal ensemble。ILSVRC2012 5000 张、ε=8、T=10 下，Res-50 代理 MI-FGSM 黑盒平均攻击率从 29.4% 升到 39.4%（同算力）；同算力 1 个基模型 + 30 个 ghost 的 52.5% 高于 3 个独立 Res-50 的 46.8%。单次运行无种子，表 1 Res-152 一行与正文「M5 比 M2 高 6.70」均与表内数值不符。
status: draft
coverage: partial
paper_title: Learning Transferable Adversarial Examples via Ghost Networks
generated:
  by: workbuddy/agent
  at: 2026-12-28T22:20:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-26T00:00:00+08:00
---

# 速览：Learning Transferable Adversarial Examples via Ghost Networks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ILSVRC2012 验证集 5000 张、ε=8、T=10 的设定下，对单个 Res-50 代理做跳连侵蚀得到 10 个 ghost 网络并按迭代轮换（longitudinal ensemble，算力 CC=1），MI-FGSM 的黑盒平均攻击率从基线 29.4% 升到 39.4%（+10.0 点）；同算力（CC=3）下 1 个基模型 + 30 个 ghost 的 52.5% 高于 3 个独立训练的 Res-50 集成 46.8%（+5.7 点，正文写 6.70）。`[我的]` 单次运行、无种子数，且表 1 的 Res-152 行与正文的两处数字对不上，引用前须回表核对。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 9 个 ImageNet 模型：6 个正常训练（Res-50、Res-101、Res-152、IncRes-v2、Inc-v3、Inc-v4）+ 3 个对抗训练（Inc-v3_ens3、Inc-v3_ens4、IncRes-v2_ens）。单模型攻击只攻 6 个正常模型，3 个对抗训练模型只作目标；多模型攻击用 6 个正常模型 | [§4 Experimental Setup，PDF 第 4–5 页](experiment.md) |
| 评测模型 | 同上 9 个。单模型攻击时每个源模型对其余 8 个黑盒目标取平均（表 1 题注只写「average black-box attack rate」，未写明是 8 个，按「9 个里排除源模型」推定） | [表 1，PDF 第 5 页](experiment.md)；[表 3，PDF 第 7 页](experiment.md) |
| 数据集 | ILSVRC2012 验证集中 5000 张，要求 9 个基模型全部正确分类（沿用 Xie et al. 2019） | [§4 Experimental Setup，PDF 第 5 页](experiment.md) |
| ε / 步数 / 步长 | ε=8（未写 /255）、T=N=min(ε+4, 1.25ε)=10、α=1；MI-FGSM 动量衰减 µ=1。表 4 另用 ε∈{4,8,12,16} 随机、α=ε/10 | [§4 Experimental Setup，PDF 第 5 页](experiment.md)；[§4 NeurIPS 2017，PDF 第 7 页](experiment.md) |
| 侵蚀幅度 Λ | 逐模型选到 top-1 精度约掉 10%：Inc-v3 0.006、Inc-v4 0.012、Res-50 0.22、Res-101 0.16、Res-152 0.12、IncRes-v2 0.08 | [§4 Analysis of Ghost Networks，PDF 第 5–6 页](experiment.md) |
| 基线 | 基础模型上的 I-FGSM / MI-FGSM（S1）；单 ghost（S2）；10 ghost 标准集成（S4）；10×10 混合（S5）；多模型：3 个独立 Res-50 标准集成（M2）、5/6 模型留出集成（表 3）、NeurIPS 2017 冠军提交（表 4） | [表 1–4，PDF 第 5–7 页](experiment.md) |
| 计算预算是否对齐 | 部分对齐：表 1 用相对算力 CC（S1=1，S3=1，S4/S5=10）；表 2 中 M2–M6 均 CC=3；表 3/4 的 `+ours` 行未报 CC、#S、#L 或 ghost 数 | [表 1 题注，PDF 第 5 页](experiment.md)；[表 2，PDF 第 5 页](experiment.md) |

## 方法

- `[作者]` **Dropout 侵蚀（用于非残差网络 Inc-v3、Inc-v4）**：在每个块密集插入 dropout，g_l(x_l) = f_l( r_l ⊙ x_l / (1−Λ) )，r_l ~ Bernoulli(1−Λ)，除以 1−Λ 保持期望输入不变；Λ 是侵蚀幅度，越大丢得越多。→ [§3 Dropout Erosion 式 (4)–(7)，PDF 第 3 页](method.md)
- `[作者]` **跳连侵蚀（用于残差网络 Res-50/101/152、IncRes-v2）**：权重先按恒等跳连训练，攻击时换成随机缩放跳连 x_{l+1} = λ_l x_l + F(x_l, W_l)，λ_l ~ U[1−Λ, 1+Λ]；不是按式 (9) 重新训练。→ [§3 Skip Connection Erosion 式 (8)–(11)，PDF 第 3–4 页](method.md)
- `[作者]` **生成 ghost 池**：对 r（或 λ）独立采样 N 次，得到 M={M1,…,MN}；这些网络不存储、不训练，攻击时按需生成。→ [§3 Generate Ghost Network，PDF 第 3–4 页](method.md)
- `[作者]` **Longitudinal ensemble**：第 j 次迭代只攻击 ghost 网络 M_j，每次迭代换一个 ghost，而不是每次迭代都把池里所有模型的梯度平均；因此每步只有一次前向/反传，算力与攻击单个基模型相同。→ [§3 Longitudinal Ensemble 与 Fig 3，PDF 第 4 页](method.md)
- `[作者]` **与标准集成组合 / 多模型扩展**：标准集成（每次迭代平均多个模型的梯度）可与 longitudinal ensemble 叠加，得到 10×10=100 个 intrinsic models；多模型攻击把每个基模型当作一个分支，分支内再做 longitudinal ensemble。→ [§3 Longitudinal Ensemble，PDF 第 4 页](method.md)；[§4 Multi-model Attack，PDF 第 6 页](experiment.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 单个 ghost 不如基模型 | 表 1 S2 vs S1：Res-50 MI-FGSM 17.4 vs 29.4；Res-101 19.9 vs 31.3 | [表 1，PDF 第 5 页](experiment.md) | 单次、无种子数 | 同 CC=1、同 ε=8、T=10、5000 张；`[我的]` 说明收益不是「换成一个更弱的模型」带来的 |
| `[作者]` 10 个 ghost 做 longitudinal ensemble（S3，CC=1）超过基模型（S1） | MI-FGSM 六个源模型：29.4→39.4、31.3→40.1、29.6→38.0、20.0→26.8、13.7→17.6、18.4→22.4；I-FGSM 16.3→23.4 等 | [表 1，PDF 第 5 页](experiment.md) | 单次、无种子数 | 同 CC=1；`[我的]` Inc-v3 的 I-FGSM 仅 +1.0 点（5.3→6.3），在无方差报告下不能当显著 |
| `[作者]` 标准集成（S4，CC=10）与 10×10 混合（S5，CC=10，100 个 intrinsic models）更高 | S4 MI-FGSM 44.5/43.2/41.9/30.4/17.9/25.6；S5 50.6/51.4/64.9/33.3/28.3/37.4（按 Res-50…Inc-v4 列序） | [表 1，PDF 第 5 页](experiment.md) | 单次、无种子数 | 同 CC=10 的 S4 与 S5 可比；`[我的]` S5 的 Res-152 列 60.1/64.9 远高于 S4 的 25.6/41.9 与其余 S5 列，疑为排版或抄录错误，见待核 |
| `[作者]` 同算力下 ghost 集成胜过独立训练集成 | 表 2 M5（1 基模型 + 30 ghost，CC=3）vs M2（3 个独立 Res-50，CC=3）：I-FGSM 38.3 vs 33.6（+4.7）、MI-FGSM 52.5 vs 46.8（+5.7；正文写 6.70） | [表 2，PDF 第 5 页](experiment.md)；[§4 Multi-model Attack，PDF 第 6 页](experiment.md) | 单次、无种子数 | 同 CC=3、同数据集与攻击设置；`[我的]` 正文 6.70 与表内 52.5−46.8=5.70 不符，引用以表为准并标待核 |
| `[作者]` 多模型留出测试上提升明显 | 留出 Res-50：I-FGSM 71.08→80.22、MI-FGSM 79.32→87.14；留出 Inc-v4：I-FGSM 50.86→67.84、MI-FGSM 66.64→79.18；三个对抗训练目标上 Inc-v3_ens3 的 MI-FGSM 29.98→39.56 | [表 3，PDF 第 7 页](experiment.md) | 单次、无种子数 | 攻击 5/6 个正常模型的集成，与表 1 单模型设置不可横比；`[我的]` `+ours` 未报 ghost 数与 CC，算力对齐无法核 |
| `[作者]` NeurIPS 2017 挑战赛上超过 No.1 提交 | 黑盒平均 33.57→39.59（+6.02）；iyswim 43.20→52.28（+9.08）；白盒平均 94.90→96.37（+1.47，其中 Inc-v3 97.30→95.48） | [表 4，PDF 第 7 页](experiment.md) | 单次、无种子数 | ε 从 {4,8,12,16} 随机、α=ε/10，与表 1–3 的 ε=8 不可横比；`[我的]` 白盒 Inc-v3 一列下降 1.82 点，正文未提 |
| `[作者]` ghost 之间的多样性与独立训练模型相当或更高 | Fig 5 的平均 JSD（×10⁻²）：ghost 对 16.2/14.8/11.8，独立训练 Res-50 对 13.5/12.4/9.0 | [Fig 5，PDF 第 4 页](method.md) | 单次；仅 Res-50 一个架构、每组 3 个模型 | `[我的]` JSD 只比较 softmax 输出差异，未逐对验证它与迁移率的对应；3 个独立模型同配方训练，多样性低不奇怪 |

## 局限

- `[作者]` 侵蚀只做了 dropout 与跳连缩放两类；作者把「对 BN、ReLU 等其他层做侵蚀」和「用其他方式侵蚀残差单元」留作未来工作。→ [§5 Conclusion，PDF 第 7 页](conclusion.md)
- `[作者]` Λ 不是自动选的：逐模型画精度曲线，选到 top-1 精度约掉 10% 为止（6 个值见设定表）。→ [§4 Analysis of Ghost Networks，PDF 第 5–6 页](experiment.md)
- `[我的]` **主结果全是单次运行，未报种子数、方差或重复次数**。表 1–4 的所有差值（尤其 Inc-v3 的 +1.0 点、表 2 的 +4.7/+5.7 点）都没有噪声尺度，不能仅凭幅度称显著。
- `[我的]` **评测集是按「9 个模型都分类正确」筛出来的 5000 张**，因此在这 5000 张上 9 个模型的 clean accuracy 恒为 100%；这避免了「攻击原本就分错的图」，但也是选择后的子集，迁移率不能直接外推到全验证集。
- `[我的]` **Λ 的选择用了整个 ILSVRC2012 验证集的精度曲线，而 5000 张评测图来自同一验证集**；论文未说明选 Λ 时是否排除了这 5000 张，存在超参选择与评测共用数据的风险。
- `[我的]` **没有 ASR 随 Λ 变化的消融**。Fig 4 只画 top-1 精度随 Λ 的下降；Λ 取 0.006–0.22 的依据是「掉 10% 精度」，不是「迁移率最高」。也没有 ghost 数量 N 的系统消融（只比较了 1、10、100 三档）。
- `[我的]` **没有与同算力的其他廉价多样性来源对照**：例如输入变换（DIM 等）在相同前向/反传次数下的迁移率，表 1 未列；因此「ghost 是便宜替代」只相对「独立训练多模型」成立。
- `[我的]` **表 3、表 4 的 `+ours` 未报 ghost 数量、#S/#L 与相对算力**，这两张表的提升无法与基线按算力对齐核验。
- `[我的]` **表 1 的 Res-152 行在 S5 处异常**：60.1/64.9，而同列 S4 为 25.6/41.9，其他五个源模型的 S5 只有 12.3–35.9（I-）/ 28.3–51.4（MI-）。数值被加粗为「同 CC 最高」，无法判断是真实结果还是排印错误。
- `[我的]` **正文说 M5 比 M2 高 6.70，表 2 显示 52.5−46.8=5.70**（MI-FGSM）；I-FGSM 为 38.3−33.6=4.7。引用必须用表内 5.7，并把 6.70 标为原文口径问题。
- `[我的]` **Table 4 白盒 Inc-v3 从 97.30 降到 95.48**，正文只说「显著提升」，未提这一列下降；且白盒平均的提升主要来自另外两列。
- `[我的]` **术语「single-model attack」指只能访问一个基模型，但仍用了 10 个 ghost 网络**；不要读成「只用一个网络」。

## 待核

- `[待核]` **ε=8 的单位**：§4 只写 ε=8，未写 /255 或像素值；α=1 同。
- `[待核]` **表 1 的黑盒平均口径**：题注写「average black-box attack rate」，未写明是对其余 8 个模型（9 个里排除源模型）取平均，还是对 9 个全取；按设置推定是 8 个。
- `[待核]` **表 1 S5 的 Res-152 列 60.1/64.9** 是否排印错误；同表 S4 为 25.6/41.9，差距 34.5/23.0 点，远大于其他列的 S4→S5 增量（1.5–10.1 点）。
- `[待核]` **正文「M5 beats M2 by 6.70」与表 2 的 5.70 不符**；若 6.70 用了未显示的小数位，表内只有一位小数，无法复核。
- `[待核]` **表 3/表 4 的 `+ours` 具体配置**：#L、#S、ghost 数量与 CC 均未在表中给出；表 3 正文只说「our method」，表 4 沿用 No.1 提交的 8 模型集成加权，再加 ghost 的方式未写。
- `[待核]` **Longitudinal ensemble 在 N 与 T 不等时如何采样**：表 1 的 S3 是 N=10、T=10，恰好一轮用完；是否放回抽样、N>T 时是否重复使用同一 ghost，原文未写。
- `[待核]` **Λ 的选取是否与 5000 张评测图隔离**：选 Λ 的精度曲线用整个 ILSVRC2012 验证集，评测集是其子集。
- `[待核]` **随机种子数与重复次数**：全文未报；表 1–4 均为单次结果。

## 覆盖

本文 7 节、5 张嵌入图，覆盖 第 1–9 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 4 页）、[Conclusion](conclusion.md)（第 7 页）、[Reference](reference.md)（第 8 页）。
图表：[assets/index.md](assets/index.md)（5 个文件）。
