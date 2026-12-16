---
type: Digest
title: "速览：Transferable Adversarial Examples with Bayesian Approach"
description: "BayAtk 把迁移攻击解释为常数先验下的 MLE，设计像素级删除与区域软删除两种 transferability-promoting prior 加自适应动态加权；实际每步在输入上做 14×14 棋盘随机软删并采 Q=20 个实例求加权梯度。标准模型黑盒 20 格平均 94.23%（BSR 91.30%，+2.93），ViT 68.80%（BSR 62.94%，+5.86）。"
status: draft
coverage: partial
paper_title: "Transferable Adversarial Examples with Bayesian Approach"
generated:
  by: workbuddy/agent
  at: 2026-12-16T18:30:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-16T00:00:00+08:00
---

# 速览：Transferable Adversarial Examples with Bayesian Approach

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 子集 1000 张、ε=16/255、T=10、α=1.6/255、L∞ 无目标、单代理的设定下，BayAtk 把「迁移攻击」重新解释为常数先验 `p(x+δ|M)=1` 下的 MLE，主张换用能破坏更广特征的 transferability-promoting prior；落地的实际操作是**每次迭代对输入施加掩码变换**——把图切成 14×14 棋盘、随机选一格填 [0,1] 随机标量做软删除，采 Q=20 个实例，用模型对真类的置信度作权重求梯度。`[作者]` 报 6 个标准模型上 20 个黑盒格平均 **94.23%**（最强基线 BSR 91.30%，+2.93 点），4 个 ViT 上 16 格平均 **68.80%**（BSR 62.94%，+5.86 点），并称收益来自破坏更均衡的跨模型特征（oddness 0.28–0.32 vs BIM 0.56–0.62）。`[我的]` 与最强基线 BSR/PAM 同为 T=10、N=20，算力口径对齐；但贝叶斯推导式 (9) 与前文对 `t₁` 大小的假设自相矛盾、消融为累进叠加且全篇无种子方差，真实世界评估靠 3 名志愿者主观判定，理论主张的证据链弱于数字本身。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 数据集 | ImageNet 子集 1000 张（均可被所用模型正确分类）；另在 CIFAR-10 训练 4 个模型、测 10000 张测试图 | [§4.1，PDF 第 7–8 页](experiment.md)；[Table 5，PDF 第 9 页](experiment.md) |
| ε / T / α | 16/255 / 10 / 1.6/255（α·T=ε）；L∞；无目标为主 | [§4.1 Hyperparameters，PDF 第 8 页](experiment.md) |
| 代理模型 | 主实验单点 Inc-v3、Inc-v4、IncRes-v2、Res-152；Table 4 targeted 用 Res-50+DenseNet121+VGG16 集成、500 迭代、logit loss | [§4.1 Models，PDF 第 8 页](experiment.md) |
| 目标模型 | 6 标准 CNN（Inc-v3/v4/IncRes-v2/Res-50/101/152）+ 4 ViT（ViT-B、PiT-B、Visformer-S、Swin）+ 9 防御（ens3/ens4/ens、HGD、R&P、NIPS-r3、JPEG、RS、NRP） | [§4.1，PDF 第 8 页](experiment.md) |
| 基线 | MI、DI、PI、SSA、PAM、BSR；均用原文默认超参 | [§4.1 Competitor，PDF 第 8 页](experiment.md) |
| 变换参数 | 14×14 非重叠棋盘格；每步随机选 1 格乘 [0,1] 随机标量（区域软删除）；Q=20 实例/迭代，随迭代不变 | [§3.4，PDF 第 6–7 页](method.md)；[§4.1，PDF 第 8 页](experiment.md) |
| 预算对齐 | BayAtk 每步 Q=20 次前向；BSR、PAM 同为 N=20，口径对齐；MI/DI/SSA 为 N=1，未对齐 | [Table 1/2](experiment.md)；方向 R2.1 |
| 种子 / 方差 | 主实验未报种子数与方差；仅 §4.6 效率曲线报 10 次平均 | [§4.6，PDF 第 11 页](experiment.md) |
| 防御 clean acc | 未报 9 个防御模型的干净精度 | [§4.3，PDF 第 10–11 页](experiment.md)；领域 R2 |
| targeted / untargeted | 分开报：Table 1/2/5/6/7 无目标，Table 3/4 有目标 | [Table 3/4，PDF 第 8 页](experiment.md) |
| 算力 | GTX 4090；§4.6 用 Res-18 代理、batch 64、T=5 时约 4.9s/64 图，混合精度约 2.5s；T=10 的 Res-152 约 98.8s | [§4.6，PDF 第 11 页](experiment.md) |

## 方法

| 编号 | 做法 | 定位 |
|---|---|---|
| 贝叶斯重述 | 式 (3)–(4)：把 δ* 的最小化拆成 `p(y\|x+δ,M)·p(x+δ\|M)`；常规攻击把先验 `p(x+δ\|M)` 设为 1，即常数先验下的 MLE | [§3.2，PDF 第 3–4 页](method.md) |
| 先验定义 | Def 3.1（只破坏跨模型特征，不可操作）→ Def 3.2（更宽松：更均衡地破坏更广特征）；论据是式 (5)–(9) 的特征分解与梯度余弦相似度 | [§3.2，PDF 第 5–6 页](method.md) |
| 像素级删除先验 | §3.3：`p(x)=x⊙m_l`，m_l 只在第 l 位为 0，l 从 K 类均匀采；Theorem 3.3 声称其为 transferability-promoting；式 (11) 用泰勒展开导出一个与梯度幅值成正比的「反向作用力」项 | [§3.3，PDF 第 6 页](method.md) |
| 区域软删除先验 | §3.4：把 K 从像素数降到区域数 d；棋盘切块，随机选一块乘 [0,1] 随机标量（软删而非硬删） | [§3.4，PDF 第 6–7 页](method.md) |
| 自适应动态加权 | §3.5：`L = (1/Q)Σ M((x+δ)⊙m_i)[y]·M((x+δ)⊙m_i)[y]`，第一个 M 为权重（不参与梯度），第二项为被最小化的损失；按模型置信度给信息更丰富的实例更大权重 | [§3.5 式 (12)，PDF 第 7 页](method.md) |
| targeted 版 | 式 (13)：把 `[y]` 换成 `[¬y_t]`（非目标类的概率），Algorithm 2 给出步骤 | [§3.6，PDF 第 7 页](method.md) |

## 结果

| 论文声称 | 数值（我复算） | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| 标准模型 6 个、20 黑盒格平均 ASR | BayAtk 94.23%，BSR 91.30%，PAM 77.64%（+2.93 / +16.59） | [Table 1，PDF 第 7 页](method.md)；[§4.2](experiment.md) | 单次、无方差 | 与 BSR/PAM 同 T=10、N=20；与 MI/DI/SSA 算力未对齐 |
| 4 个 ViT、16 格平均 ASR | BayAtk 68.80%，BSR 62.94%，PAM 58.96%（+5.86 / +9.84） | [Table 2，PDF 第 8 页](experiment.md) | 单次、无方差 | 四种代理均在标准 CNN 上，目标全为 ViT |
| 有目标 ASR（默认 10 迭代） | 数值极低（如 Inc-v3→Inc-v4 仅 4.6%） | [Table 3，PDF 第 8 页](experiment.md) | 单次、无方差 | 作者称因迭代太少，另做 Table 4 |
| 有目标 ASR（集成代理 + 500 迭代 + logit） | BayAtk 29.8/27.1/22.0/14.6/15.6，全面高于 PAM+Logit、BSR+Logit | [Table 4，PDF 第 8 页](experiment.md) | 单次、无方差 | 与 Table 3 设置不同，不可并表 |
| CIFAR-10 三模型平均 | BayAtk 89.49%，BSR 85.40%，PAM 82.57%（+4.09 / +6.92） | [Table 5，PDF 第 9 页](experiment.md) | 单次、无方差 | 跨数据集，但训练配方不同 |
| 对抗训练 / 输入变换防御 9 个 | 例 Inc-v3 代理：ens3 55.6 vs BSR 51.0；JPEG 58.4 vs 53.0 | [Table 6/7，PDF 第 9 页](experiment.md) | 单次、无方差、无 clean acc | 同为 T=10、N=20 |
| oddness（越低越均衡，100 样本） | BayAtk 0.282/0.287/0.322 vs BIM 0.615/0.584/0.560 | [Table 8，PDF 第 9 页](experiment.md) | 100 样本、无方差 | 自设指标，非迁移率 |
| 分项消融（Inc-v4→三目标） | BIM 21.7/15.2/13.4 → +像素删除 54.5 → +硬区域删 90.7 → +软区域删 95.8 → +加权 97.0 | [Table 9，PDF 第 10 页](experiment.md) | 单次、累进叠加 | 同代理同设置，可归因 |
| 棋盘尺寸灵敏度 | 14×14 最优（97.0/95.6/89.7），7×7/28×28/56×56 略低 | [Table 10，PDF 第 10 页](experiment.md) | 单次、无方差 | 单一代理 Inc-v3 |
| 真实世界（Google MLaaS / Claude3，100 样本） | Google ASR BSR 43.33% vs BayAtk 74.67%；Claude3 语义一致率 BSR 32–40% vs BayAtk 71–82% | [§5，PDF 第 11–12 页](experiment.md) | 3 名志愿者主观判定、无客观标注 | 跨模型（Res-152→商业模型），但判定口径与标注未公开 |

## 局限

1. `[我的]` 理论推导式 (9) 与前文对 `t₁` 的假设矛盾：§3.2 先说 h₁ 是代理特有、对目标影响小故 `t₁'` 小，式 (9) 却要求 `t_i (i≠1)` 显著小于 `t₁` 才得结论——两者方向相反，Theorem 3.3 的证明基础不牢。
2. `[我的]` 式 (11) 泰勒展开后的反向作用力项写法混乱：求和下标 `h_i∈H₁` 未定义，末行把对 l 与对 i 的求和混在一起，`f_i'` 的下标丢失。
3. `[我的]` 全篇不报随机种子数、重复次数与方差；Table 8 的 oddness 仅 100 样本。
4. `[我的]` 跨数据集只有 CIFAR-10 一处，且 CIFAR-10 模型从零训练、ImageNet 用现成模型，设置不同不能直接并表。
5. `[我的]` 9 个防御模型均未报 clean accuracy，无法排除防御本身降精度带来的 ASR 抬升（领域 R2）。
6. `[我的]` 与 MI/DI/SSA 的对比算力未对齐（N=1 vs N=20），只有 BSR/PAM 同预算；作者未明写这一点。
7. `[我的]` 未与同方向 BSR 之外的强方法（如 S2I-FGSM 的新近变体）在相同 N 下比较。
8. `[我的]` 真实世界评估用 3 名志愿者主观判定，无客观标注与一致性检验；BSR vs BayAtk 在 Google 上差 31 点，与主实验 +2.93 点量级差异巨大。
9. `[我的]` Figure 5 的 Claude3 例子（蝴蝶被认成电路板等）是个案展示，不能当成功率证据。
10. `[我的]` §4.6 效率叙述自相矛盾：「T=10 的 Res-152 约 98.8s」却说换成 Res-152、T=5 后「开销降到原来的 1/40」，4.9s 与 98.8s 约 1/20；「one-eighty」疑为笔误。
11. `[我的]` 论文是未定稿的 ACM 模板：CCS Concepts 留着「Do Not Use This Code」、会议名「Conference acronym 'XX」、年份 2018、DOI 占位符，投稿/录用状态不明。
12. `[作者]` 自适应动态加权的权重用被优化模型对真类的置信度，随优化过程变化，其本身是否引入偏差未做对照（Table 9 只报「加/不加」总增益）。

## 待核

- `[待核]` 式 (9) 的最终比值 `Σ_{i≠1} f_i t_i / (t₁ Σ f_i)`：文中说 `t_i (i≠1)` 显著小于 `t₁`，则比值应 <1，与「跨模型特征相似度更高」的结论相反；需查原稿是否把 `t₁`/`t_i` 写反。[§3.2，PDF 第 5–6 页](method.md)
- `[待核]` Theorem 3.3 证明中 `H₁` 的定义、末行对 l/i 求和的合并与 `f_i'` 下标丢失；数学表述不成立还是排版问题。[§3.3 式 (11)，PDF 第 6 页](method.md)
- `[待核]` 「approximately 93%」的口径：我按 Table 1 的 20 个黑盒格复算为 94.23%；作者是否含白盒对角格或别的平均方式。[§4.2，PDF 第 8 页](experiment.md)
- `[待核]` Table 1 中 Res-152 代理下 BayAtk 对 Res-101 为 98.4、而 PAM 为 98.5（PAM 更高），与「全面超越」的说法需核对。
- `[待核]` Q=20 的实例是否每步重新采样、采样是否有放回；`m` 的随机标量只说 [0,1] 均匀，未给方差或消融。
- `[待核]` CIFAR-10 的 4 个模型训练配方（epoch、学习率、数据增广）与 Res-50 代理的选择依据未写。
- `[待核]` 防御模型的来源与版本（NIPS-r3 指向 GitHub 链接），clean accuracy 是否齐全。
- `[待核]` 真实世界评估中 Claude3 的具体版本、prompt 模板与随机性；100 张是否来自与 ImageNet 子集同一批。
- `[待核]` §4.6 的「1/40」「one-eighty」与 4.9s/98.8s/2.5s 数值是否自洽。
- `[待核]` 代码是否公开（PDF 未给仓库链接）；能否复现 Table 1/9。
- `[待核]` 版本状态：arXiv:2208.06538v2（2025-01-07）与 ACM 模板占位符并存，是否已录用、最终书目信息为何。
- `[待核]` Table 1 因 PDF 双栏布局被提取进 `method.md`（PDF 第 7 页顶部），而正文 §4.2 在 `experiment.md` 引用它；需按 PDF 核对表格归属。

## 覆盖

本文 8 节、11 张图表，覆盖第 1–13 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 7 页）、[Acknowledge](acknowledge.md)（第 12 页）、[Conclusion](conclusion.md)（第 12 页）、[Reference](reference.md)（第 13 页）。
图表：[assets/index.md](assets/index.md)（11 个文件）。
