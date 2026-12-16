---
type: Digest
title: 速览：Boosting Adversarial Transferability with Learnable Patch-wise Masks
description: "LPM 用差分进化为每张图学一个 patch-wise 二值掩码，在迭代攻击的每次前向里用 x⊙M 丢弃模型特定区域以让梯度更通用；作为预处理可与现有方法叠加。Inc-v3 源下把 S2I-FGSM 的 12 列均值从 42.09% 抬到 49.13%（+7.04）；集成攻击对 7 个对抗/防御模型均值 93.01%。但 Table I–III 的 Avg 含白盒 100% 对角，DE 搜索的额外查询未按算力对齐，全篇无种子方差。"
status: draft
coverage: partial
paper_title: Boosting Adversarial Transferability with Learnable Patch-wise Masks
generated:
  by: workbuddy/agent
  at: 2026-12-16T19:25:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
- id: arxiv
  resource: https://arxiv.org/abs/2306.15931v2
  title: arXiv v2（2023-09-11）
stale_after: 2027-06-16T00:00:00+08:00
---

# 速览：Boosting Adversarial Transferability with Learnable Patch-wise Masks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 兼容集 1000 张、ε=16/255、T=10、α=1.6/255、无目标、单代理的设定下，LPM 为每张图学一个 patch-wise 二值掩码，在迭代攻击每次前向里用 `x⊙M` 丢弃「模型特定区域」，把 Inc-v3 源下 S2I-FGSM 的 12 列均值从 42.09% 抬到 **49.13%（+7.04 点）**、MI-FGSM 从 36.57% 抬到 42.74%（+6.17），并把集成攻击对 7 个对抗/防御模型的均值推到 **93.01%**。这是把「找通用区域」反转成「剪掉特定区域」的预处理，可与现有方法叠加。`[我的]` 主结果的 Avg 含白盒 100% 对角、纯黑盒增益被这个对角稀释；掩码学习阶段每张图额外跑 T_DE·P·T_m 次攻击迭代（默认 10·40·10），论文只在 Table VI 单列时间、未把这笔查询计入与基线的公平对比，全篇无种子数与方差。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 主实验单点 Inc-v3 / IRes-v2 / Res-152；集成攻击用 Inc-v3+IRes-v2+Res-101 logit 平均（各 1/3）作白盒 | [§4.1，PDF 第 6 页](experiment.md)；[§4.E，PDF 第 7 页](experiment.md) |
| 掩码学习的模拟模型 | 默认 ResNet-50 + VGG-16 + DenseNet-161 集成（s(·)，与白盒不同源）；消融用 1/2/3 个 | [§3.B，PDF 第 4 页](method.md)；[Fig.5，PDF 第 6 页](experiment.md) |
| 评测模型 | 6 正常 CNN（Inc-v3/v4/IRes-v2/Res-101/Res-152）+ 3 对抗训练（adv-Inc-v3/Inc-v3ens4/IRes-v2ens）+ 4 防御（R&P/FD/RS/NRP）+ 8 ViT | [§4.1，PDF 第 6 页](experiment.md)；[§5，PDF 第 7–9 页](experiment.md) |
| 数据集 | ImageNet 兼容集（NIPS17 竞赛集）1000 张，299×299×3 | [§4.1，PDF 第 6 页](experiment.md) |
| ε / 步数 / 步长 | ε=16/255；T=10；α=1.6/255；L∞ 无目标 | [§4.1 Hyperparameters，PDF 第 6 页](experiment.md) |
| 基线 | I-FGSM、MI-FGSM、NI-FGSM、VNI-FGSM（梯度类）；TI/DI/S²I-FGSM（输入变换类）；叠加版 LPM-* | [§4.1，PDF 第 6 页](experiment.md) |
| LPM 超参 | patch size ps=32；zeros rate r=0.1；DE 迭代 T_DE=10；种群 P=40；交叉率 ρ=0.3；变异概率 pm=1；搜索期迭代 T_m=10；掩码数 12（多掩码取交集） | [§4.1，PDF 第 6 页](experiment.md)；[Algorithm 1，PDF 第 4 页](method.md) |
| 计算预算是否对齐 | **未对齐**：LPM 每张图先跑 DE 搜索（T_DE·P·T_m=4000 次迭代量级），Table VI 报单图 14.9s（T_DE=10,T_m=10）vs 随机掩码 2.7s；与基线比成功率时未计这笔开销 | [Table VI，PDF 第 9 页](experiment.md)；方向 R2.1 |

## 方法

| 编号 | 做法 | 定位 |
|---|---|---|
| 核心更新 | 式 (3)：`x_{t+1}^adv = x_t^adv + α·sign(∇J(x_t^adv ⊙ M, y))`，M∈{0,1}^{m×n} 为 patch-wise 二值掩码，0 处 patch 被丢弃；换掉 I-FGSM 前向里的输入，等价于预处理后生成对抗样本 | [§3.B，PDF 第 4 页](method.md) |
| 反馈信号 | 式 (5)：用多个模拟模型对真类的交叉熵均值 + 方差作反馈 φ（同时最小化 CE、用方差避免陷入单个模型的局部最优），以此判断掩码是否剪掉了特定区域 | [§3.B 式 (5)，PDF 第 4 页](method.md) |
| 差分进化搜索 | 式 (4) `M*=D(M^(0),φ)`；三策略：交叉（取两个优个体逐 patch 组合，式 7）、变异（pm=1 完全重采样但保持 0 的个数即丢弃率不变，式 8）、选择（按 φ 取 Top-P 不重复个体，式 9） | [§3.C，PDF 第 4–5 页](method.md) |
| 多掩码取交集 | 一张图学多个掩码，最终攻击每步取其交集，消除单一预测掩码的随机性、提高迁移成功率（掩码数 12） | [§3.B，PDF 第 4 页](method.md)；[§4.B，PDF 第 6 页](experiment.md) |
| 机制解释 | 作者称前景与标签有直接语义关联→跨模型通用；背景缺语义引导→各模型关注不同处→模型特定。学到的掩码丢弃位置逐渐聚到背景、保留前景，并用显著性图的聚类系数量化（0.17–0.20→0.19–0.23） | [§3.D，PDF 第 5 页](method.md)；[§5.B，PDF 第 8–9 页](experiment.md) |

## 结果

| 论文声称 | 数值（我复算） | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| Inc-v3 源，5 个增强方法 12 列均值 | I 27.66 / TI 28.63 / DI 36.96 / MI 42.74 / S²I 49.13（+2.45/+3.26/+6.17/+6.17/+7.04，复算一致） | [Table I，PDF 第 7 页](experiment.md) | 单次、无方差；Avg 含白盒 100% 对角 | 同 eps/T/代理，LPM 与基线同预算；对角稀释增益 |
| IRes-v2 源，12 列均值 | I 26.71 / TI 28.83 / DI 35.93 / MI 44.65 / S²I 47.58 | [Table II，PDF 第 7 页](experiment.md) | 单次、无方差 | 同上 |
| Res-152 源，12 列均值 | I 33.33 / TI 37.41 / DI 45.54 / MI 46.68 / S²I 57.77 | [Table III，PDF 第 7 页](experiment.md) | 单次、无方差 | 同上；Res-152→Res-101 同源迁移高达 87–99% |
| 集成攻击对 7 对抗/防御模型均值 | LPM-S²I-MI-DTS 93.01（基线 92.60，+0.41）；LPM-MI-DTS 85.96（+5.39）；LPM-NI-DTS 85.99（+6.68） | [Table IV，PDF 第 8 页](experiment.md) | 单次、无方差；7 列均值复算一致 | 同 eps/T、三模型集成白盒；与 Table I 的 12 列口径不同 |
| 8 个 ViT 均值 | LPM-S²I-MI-DTS 86.46（基线 85.91，+0.55）；LPM-MI-DTS 83.80（+7.29）；LPM-NI-DTS 83.76（+6.13） | [Table V，PDF 第 9 页](experiment.md) | 单次、无方差 | CNN 集成白盒→ViT，跨架构；S²I 已高的基线增益仅 +0.55 |
| 消融：学习掩码 vs 随机/无掩码 | adv-Inc-v3 上 MI-FGSM 31.4 → 随机掩码 34.4 → 学 1 个模拟模型 35.2 → 2 个 36.3 → 3 个 36.6 | [Fig.5，PDF 第 6 页](experiment.md) | 单次、无方差 | 同设置；但正文把 36.6 误归给 LPM-MI-FGSM1 |
| 成本-收益 | 单图时间 2.7s（随机掩码）→14.9s（T_DE=10,T_m=10）；T_DE=5,T_m=8 为 6.5s 且性能接近 | [Table VI，PDF 第 9 页](experiment.md) | 单次 | 只报 LPM 自身时间，未与基线攻击时间并列 |
| 显著性聚类系数 | 三模型均值 benign 0.153–0.20 → masked 0.190–0.23（更聚集） | [Table VII，PDF 第 9 页](experiment.md) | 自设指标、无方差 | 自设指标，非迁移率；只证显著性更集中 |

## 局限

1. `[作者]` Table VI 自承 DE 迭代/搜索步数越小成本越低，T_DE=5,T_m=8 是性价比方案；即默认配置的 14.9s/图是真实代价。
2. `[我的]` 主结果 Avg 含白盒 100% 对角：Table I 中 I-FGSM 的 25.21% 是把白盒 100 与 11 个黑盒/防御一起平均，纯黑盒均值只有 18.41%；论文用这个被抬高的 Avg 描述「迁移成功率增益」，读者会高估绝对水平。
3. `[我的]` DE 掩码搜索的额外查询未计入预算。每张图先在模拟模型上跑 T_DE 代、每代 P 个个体、每个个体 T_m 步 I-FGSM（量级 10·40·10），这才是增益的主要成本；论文只在 Table VI 单列时间，主对比表不报基线时间，无法判断同等查询预算下 LPM 是否仍领先。
4. `[我的]` 全篇无种子数、重复次数与方差；Table I–V 均为单次 1000 图的百分数，而 +0.41（Table IV S²I）这类增益落入噪声带，不能称为「显著」。
5. `[我的]` 随机掩码已是强基线（Table VI 中 T_DE=0 的 19.3/30.8/27.4/23.8 已高于 I-FGSM 基线），学习机制相对随机掩码的净增益在 adv-Inc-v3 上仅约 +2.2 点（34.4→36.6）；论文主张的「找特定区域」比「随机丢 patch」多出的解释力有限。
6. `[我的]` 防御模型（R&P/FD/RS/NRP）与对抗训练模型均未报 clean accuracy，无法排除净化降精度带来的 ASR 抬升（领域 R2）。
7. `[我的]` 模拟模型的选取依赖「先验知识」：若有先验就选与目标相近的模型，无先验才用 Res-50/VGG-16/DenseNet-161。这使方法在真实黑盒场景的有效性取决于对目标架构的猜测，论文未量化先验错误时的退化。
8. `[我的]` Table III 中 Res-152→Res-101 高达 87–99%，是同架构（ResNet 家族）迁移，按领域 R2 不构成跨架构证据，却部分推高了该表的 Avg。
9. `[我的]` 机制解释（背景=特定、前景=通用）只用三个 CNN 的显著性图和聚类系数支撑，未证伪「掩码只是正则化/增加输入多样性」这一替代解释。
10. `[我的]` 论文写给 IEEE TMM（页眉 vol. 无年份），但 arXiv v2 为 2023-09-11 预印本；最终录用状态与卷期页码未在 PDF 中给出。

## 待核

- `[待核]` Table I–III 的 Avg 口径：是否含白盒对角 100%？我按 12 列复算与论文一致，需确认作者是否把「迁移成功率」误用为含白盒的均值。
- `[待核]` 掩码学习的查询预算：T_DE·P·T_m 是否全程在模拟模型上做、是否与最终攻击共享前向；Table VI 的 14.9s 是否含掩码学习。
- `[待核]` 模拟模型与白盒代理的关系：主实验白盒 Inc-v3/IRes-v2/Res-152，模拟模型固定 Res-50/VGG-16/DenseNet-161，两者不同源；「按先验选相近模型」在 Table I–V 中是否被使用。
- `[待核]` 公式 (5) 的符号：φ = −ΣCE + Σ(CE−mean)²，第一项取负意味着 CE 越大（越易误分类）反馈越大；需确认 DE 的 Top-P 选择是最大化 φ。
- `[待核]` 公式 (7) 的指示函数 I(x)：x=2→1、x=0→0、x=1→0/1 各 0.5，文档中写作 I(x)=1 if x=2；需按原文核对交叉逻辑。
- `[待核]` 图注/正文标签矛盾：Fig.5 图例写 LPM-I-FGSM1/2/3、RI-FGSM，正文 §4.C 写 LPM-MI-FGSM1/2/3、RMI-FGSM；且正文把 adv-Inc-v3 的 36.6% 归给 LPM-MI-FGSM1，图中该值属 LPM-MI-FGSM3。
- `[待核]` 掩码数 12 与多掩码取交集：交集随掩码数增多会越来越小，与 Fig.4 右「掩码数越多迁移越强」的趋势是否冲突，需看实现细节。
- `[待核]` ViT 实验的代理：§5 用 CNN 集成白盒攻击 8 个 ViT，未报 ViT 作代理的反向迁移；ViT 上 S²I 基线已 85.91%、LPM 仅 +0.55，增益是否稳定未知。
- `[待核]` 对抗训练/防御模型的 clean accuracy 与版本来源（NIPS-r3 等），能否排除防御退化。
- `[待核]` 代码仓 https://github.com/zhaoshiji123/LPM 是否开放、能否复现 Table I/IV 与 Fig.5（是否含随机种子）。

## 覆盖

本文 8 节、33 张图表（含 2 张矢量图裁切），覆盖第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）、[Acknowledge](acknowledge.md)（第 9 页）、[Conclusion](conclusion.md)（第 9 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（33 个文件，其中 fig-patch-size-mask-number / fig-ablation-de 为矢量图裁切）。
