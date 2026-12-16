---
type: Spec
title: improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer · 本层规则
description: STM 论文的速览与章节在本库里怎样算证据；重点是全部基线同用 T=10 而每步梯度样本数 N 不同（算力未对齐）、表 6 首行仍加噪而不是无变换基线、表 4 正文与表数矛盾、Avg 列混入白盒、无种子数与方差。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-16T11:07:11+08:00
review_after: 2027-06-01
---

# improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer · 本层规则

全库通用规则见 [spec](../spec.md)，方向与论文层规则见 [papers/spec.md](../spec.md)。本层只写这篇论文特有的判据。

## R4 归属

进本层的是 STM 的原文分节、图表与速览——可被引用的一手对象及其入口。变换发生在每次迭代的梯度估计点：由风格迁移网络 ST 把当前对抗样本 x<sub>t</sub><sup>adv</sup> 按采样嵌入 z 生成 x<sub>s</sub>，与干净原图 x 按 γ 混合并加噪声 r 得 x̄，再在 x̄ 上求梯度，N=20 张平均后走 MI-FGSM 的 sign 更新（[§3.3 式 (4)–(7)、Algorithm 1，PDF 第 5 页](method.md)）。它不新增损失项、不改动量归一化与符号更新，符合方向 R4「变换在优化循环内且是主要改动」。

不进本层的是「跨域风格化是否真的提升可迁移性」「同预算下还剩多少收益」这类判断。写进 `thoughts/`，用 `related` 指回 [method.md](method.md) 与 [experiment.md](experiment.md)，不在这里就地下结论。

## R2 不算证据

1. **算力未对齐，表 1–4 的领先不能写成同预算收益**。所有方法都写 T=10，但每步梯度样本数不同：DIM（p=0.5 单次变换）与 TIM（单次梯度 + 核卷积）约 1 个，SIM m1=5，Admix 按式 (1) 为 m1×m2=15，S2IM N=20，STM N=20 **另加每步 20 次 ST 网络生成前向**。原文无时间、FLOPs、查询数，也没有写「算力不对等」。按方向 R2.1，相对 DIM/TIM/SIM/Admix 的差值不可作为方法收益；相对 S2IM 的一组（表 2、表 3、表 4）是相对最可比的，但也没扣掉 ST 生成成本（[§4.1，PDF 第 6 页](experiment.md)；[Algorithm 1，PDF 第 5 页](method.md)；[表 1–2，PDF 第 6–7 页](experiment.md)）。
2. **没有无变换基线**。表 6 首行 ✗✗✗ 的脚注写明「Each strategy adds random noise by default」，仍加 r，不是 MI-FGSM；全文没有「关闭风格迁移、关闭混合、且 r=0」的一行。按方向 R2.3，无法把收益拆成风格化、混合、噪声或样本数量各自贡献；表 6 只能证明四个策略叠加时单调上升（[表 6，PDF 第 8 页](experiment.md)）。
3. **没有种子数、方差或重复次数**。§4 开头只说「performed multiple times and averaged」，未给次数、随机种子、方差或区间；表 1–6 每格单值。按方向 R2.2，随机变换（z 与 r 每步独立采样）的方差未报，+1.37（表 1 Inc-v4 Avg）与 +2.1（表 2 Res-101）这类小差不能判稳（[§4，PDF 第 6 页](experiment.md)；[表 1–2，PDF 第 6–7 页](experiment.md)）。
4. **表 4 与 §4.5 正文是两套数字，不能混引**。表 4 列 8 个防御（HGD、R&P、NIPS-r3、Bit-Red、JPEG、ComDefend、RS、NPR），Admix/S2IM/STM 均值为 61.6/72.4/82.0；表注与正文却写「six defense models」，正文给 66.9/77.5/84.7 与 17.8/7.2 点。两组各自自洽但互不相容；引用只能取表值或明确记录冲突（[表 4，PDF 第 8 页](experiment.md)；[§4.5，PDF 第 7 页](experiment.md)）。
5. **Avg 列混入白盒格**。表 1、表 3 的 Avg 含每个源模型自己的白盒格（99–100%，带 `*`），不是纯黑盒迁移率；按领域 R2.3 白盒与黑盒须分列。我按表 1 排除四行各自白盒格后复算 24 个黑盒格：STM 73.25% vs S2IM 68.74%（+4.51 点），与含白盒的 Avg 差不同。引用「Avg」时必须说明含白盒（[表 1，PDF 第 6 页](experiment.md)；[表 3，PDF 第 8 页](experiment.md)）。
6. **防御模型没有 clean accuracy**。表 4 的 8 个防御与三个对抗训练模型（Inc-v3<sub>ens3</sub>、Inc-v3<sub>ens4</sub>、IncRes-v2<sub>ens</sub>）均无干净精度；表 5 的 81.57% 是正常模型对输入图像的分类精度，不是防御干净精度。按领域 R2.1，ASR 变化不能单独归因于攻击方法（[表 4–5，PDF 第 8 页](experiment.md)）。
7. **只在 ImageNet-compatible 同一数据集内迁移**。代理与受害同为 ImageNet 1000 张、299×299，未报跨数据集或跨分辨率；按领域 R2.2 不能据此谈数据分布影响（[§4.1，PDF 第 6 页](experiment.md)）。
8. **targeted 主张没有正文证据**。§5 称在 non-target 与 targeted 上都优于 SOTA，但全文 6 张表全为 Untargeted attack success rates，§3.1 只定义了 targeted，§4.1 只提到数据集带 target labels；10 页 PDF 无附录（[§5，PDF 第 8 页](conclusion.md)）。不得把摘要或结论的 targeted 说法当已验证结果。
9. **domain bias 只是类比**。§1/§3.2 把输入变换类比为 domain generalization，但没有构造或测量域偏移、也没有真实跨域数据；风格化图是合成域。它支撑动机，不证明「跨域数据 = 迁移性提升」（[§3.2，PDF 第 4 页](method.md)）。
10. **语义保持只由分类精度近似**。表 5 显示风格化+混合后的图在 6 个正常模型上平均 81.57%，仍比原图 91.45% 低 9.88 点；细调集合（Inc-v3、Inc-v4、Res-101、Res-152）与表 5 的 6 个评测模型有 4 个重合。它说明「比未处理风格图好」，不等于语义等价或梯度准确（[表 5，PDF 第 8 页](experiment.md)）。
11. **消融只有累积式，没有参数扫描**。Table 6 只在默认 N=20、γ=0.5、β=2.0 下删除/恢复三个开关；§4 引言说研究「key parameters」，但正文没有 N、γ、β 或 ST 细调轮数的变化实验（[§4.6，PDF 第 7 页](experiment.md)；[表 6，PDF 第 8 页](experiment.md)）。
12. **只有 CNN 家族**。代理与受害模型全为 Inception / ResNet 系列及以其为基础的对抗训练版本，无 ViT 或其它架构；不得把结论外推成跨架构通用（[表 1–4，PDF 第 6–8 页](experiment.md)）。

## R5 禁止

1. 禁止把「`ϵ = 16`」写成「ε=16/255」。§4.1 只写 `ϵ = 16`、`α = 1.6`，全文未出现 `/255`；本库速览只写 ε=16 并在「待核」标注，不得代填。
2. 禁止省略 N 谈 STM。必须写清「每步 N=20 张风格化/混合图求平均，另加 N 次 ST 生成前向」；不得把 STM 与 DIM/TIM 的差值写成「同预算提升」。
3. 禁止把表 6 的 ✗✗✗ 行当无变换基线。该行默认加随机噪声 r；要引无变换基线须说明「全文无 r=0 且无变换的对照」。
4. 禁止把表 4 的 66.9/77.5/84.7 或「six defense models」当最终表值引用；只能写「表 4 是 8 个防御、61.6/72.4/82.0，正文另有 66.9/77.5/84.7 尚未对齐」。
5. 禁止用 `Avg` 列代表黑盒迁移率。必须先说明含白盒对角格，或引用排除白盒后的复算（表 1 的 24 个黑盒格：STM 73.25 vs S2IM 68.74）。
6. 禁止把 targeted 攻击当作已报告结果。PDF 10 页内只有 untargeted 表；§5 的说法只能标 `[待核]`。
7. 禁止把摘要/结论的 significantly 或「state-of-the-art」当统计显著或榜单结论。全文无种子数、无方差、无检验；跨论文比较须对齐 ε、T、N、代理、目标集与 targeted 与否（领域 R3）。
8. 禁止改 `pdf-extraction` 块内原文与图注；原文只由 `wiki.py extract` 重抽覆盖。表 4 的矛盾、下标混乱的式 (6)、DIM/TIM 引用互换都留在速览「待核」。
