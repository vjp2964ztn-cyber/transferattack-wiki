---
type: Digest
title: 速览：Improving the transferability of adversarial examples through black-box feature attacks
description: BFA 把图像特征分为「白盒特征」（代理敏感）与「黑盒特征」（代理不敏感），先用 I-FGM 破坏白盒特征得到拟合图像，再聚合其梯度当作权重构造损失去打黑盒特征；Inc-v3 代理对三个 CNN 的黑盒迁移率 95.8/91.7/80.9%，比 NAA 高 11–14 点，明显出界。
status: draft
coverage: partial
paper_title: Improving the transferability of adversarial examples through black-box feature attacks
generated:
  by: workbuddy/agent
  at: 2026-12-06T15:02:50+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
- id: original
  resource: https://doi.org/10.1016/j.neucom.2024.127863
  title: 原文 DOI（Neurocomputing 595 (2024) 127863）
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Improving the transferability of adversarial examples through black-box feature attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ILSVRC 2012 验证集 1000 张、ε=16/255、T=10、α=ε/T、MIM 优化器、L∞ 无目标、单代理设定下，BFA 用 Inc-v3 作代理时对其余三个正常模型的黑盒迁移率为 **95.8 / 91.7 / 80.9%**，比最强基线 NAA 的 84.8 / 79.1 / 67.0% 高 **+11.0 / +12.6 / +13.9 点**，比 SFVA 的 89.4 / 86.7 / 74.8% 高 +6.4 / +5.0 / +6.1 点。`[作者]` 把收益归因于「先破坏源模型敏感的白盒特征、再打相对增强的黑盒特征」。`[我的]` 这 11–14 点远超 [sample-size-noise](../../../thoughts/notes/sample-size-noise.md) 的 ±3 点噪声带，是本库目前收录的目标函数类论文中增益最扎实的一篇；但它比基线多花约 30% 墙钟（387.6 s vs NAA 298.7 s，1000 张、RTX 1080Ti），且「拟合迭代数取 30」明说是为了与基线一致而非最优点。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 四个正常模型单点：Inc-v3、Inc-v4、IncRes-v2、Res-152 | [§4.1.1，PDF 第 5 页](experiment.md) |
| 评测模型 | 上述四个中的其余三个 + 对抗训练 Inc-v3ᵃᵈᵛ、IncRes-v2ᵉⁿˢ；另测 5 种防御（R&P、NIPS-r3、FD、ComDefend、JPEG）与 3 种对抗训练集成 | [§4.1.1，PDF 第 5 页](experiment.md)；[Table 3，PDF 第 7 页](experiment.md) |
| 数据集 | ILSVRC 2012 验证集随机 1000 张（不同类），能被几乎所有受测模型正确分类 | [§4.1.1，PDF 第 5 页](experiment.md) |
| ε / 步数 / 步长 | 原文写 ε=16、α=1.6、T=10、μ=1.0（0–255 尺度，按本库口径即 **ε=16/255、α=1.6/255**）；L∞、untargeted | [§4.1.3，PDF 第 5 页](experiment.md) |
| 基线 | MIM（同优化器）、NRDM、FDA、FIA（本文基线）、NAA、SFVA；组合实验另加 DIM、PIM、Admix | [§4.1.2，PDF 第 5 页](experiment.md) |
| 计算预算是否对齐 | 部分对齐：拟合迭代数 M=30、生成迭代 N=10 与 FIA/NAA 报的聚合步数 30 名义一致；但拟合阶段是**额外**的 30 次前向+反传，实测生成 1000 张耗时 BFA 387.6 s、FIA 260.3 s、NAA 298.7 s、SFVA 350.2 s（同一张 RTX 1080Ti），BFA 最慢，比 FIA 慢约 49% | [§3.4.1，PDF 第 5 页](method.md)；[§4.1.3，PDF 第 5 页](experiment.md) |
| 方法特有参数 | 拟合图像由 I-FGM（式 4）迭代 M=30 次生成，拟合扰动强度 γ=28（l2 约束）；损失权重 **ω=1.2**；目标层：Inc-v3 取 Mixed 5b、Inc-v4 取 Mixed 5d、IncRes-v2 取 Conv 4a、Res-152 取第二块最后一层 | [§4.1.3，PDF 第 5 页](experiment.md)；[Algorithm 1，PDF 第 5 页](method.md) |
| 源码 | `https://github.com/tlemangen/BFA` | [§3.4，PDF 第 5 页](method.md) |

## 方法

只写改变被优化对象的机制：

- `[作者]` **把特征分成白盒/黑盒两类**：白盒特征 = 源模型敏感的特征（$M_w=f_k(x)$），黑盒特征 = 源模型不敏感的特征（$M_b=f_k(\text{attack}_w(x))$）。论文承认黑盒模型未知，因此黑盒特征只能借白盒攻击间接定义，不是直接观测到的量。→ [§3.1 式 (1)(2)，PDF 第 3 页](method.md)
- `[作者]` **用 I-FGM 迭代生成"拟合图像"以破坏白盒特征**：$x^{IF}_t=x+\gamma\cdot\nabla_x J_f(x^{IF}_{t-1},y)/\|\nabla_x J_f(\cdot)\|_2$，迭代 M=30 次；拟合图像与原图都被控制在 l2 界内，使各步只在拟合程度上不同。→ [§3.2–3.3 式 (4)(5)，PDF 第 3–4 页](method.md)
- `[作者]` **聚合拟合图像的中间层梯度作为黑盒特征权重**：从拟合图像取第 k 层特征图 $m_b=f_k(x^{IF}_t)$，反向求 $I^+=\nabla_{m_b}J_f(x^{IF}_t,y)$，对 M 个拟合程度的结果累加得拟合梯度 I。→ [§3.3 式 (6)(7)，PDF 第 4 页](method.md)
- `[作者]` **构造新损失并交给 MIM 求解**：损失因子 $F=f_k(x)\cdot I + I^2$（在 FIA 的 $f_k(x)\cdot I$ 上加了 $I^2$ 正则项），损失 $L=\sum_{F\ge 0}F-\omega\cdot\sum_{F<0}(-F)$，再用 MIM 更新动量与 sign 步。→ [§3.4 式 (8)–(11)，PDF 第 5 页](method.md)
- `[我的]` 归属 advanced-objective：改动落在**损失函数的构造**与**特征目标层的选择**上，优化器（MIM）和输入都没变；把优化器换成普通梯度上升，论文主张仍成立，符合方向 R4 的判据。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 正常模型单攻击领先 | Inc-v3 代理 → Inc-v4 / IncRes-v2 / Res-152：BFA 95.8 / 91.7 / 80.9，NAA 84.8 / 79.1 / 67.0，SFVA 89.4 / 86.7 / 74.8 | [Table 1，PDF 第 6 页](experiment.md) | 单次，未报种子；1000 张 | 同 ε、T、MIM；论文称拟合步数 30 与 FIA/NAA 聚合步数 30 一致，但 BFA 墙钟更长 |
| `[作者]` 对抗训练模型上仍领先 | Inc-v3 代理 → Inc-v3ᵃᵈᵛ 65.7、IncRes-v2ᵉⁿˢ 39.2，NAA 60.2 / 39.0，SFVA 64.2 / 34.4 | [Table 1，PDF 第 6 页](experiment.md) | 单次 | 同上；`[我的]` Inc-v3ᵃᵈᵛ 上 +5.5 点出界，但 IncRes-v2ᵉⁿˢ 上 +0.2 点对 NAA 落在噪声内，作者称「significant advantages」在最后一列不成立 |
| `[作者]` 组合输入变换后仍领先 | BFA+DIM / BFA+PIM 等组合超过对应基线；§4.2.2 称仍显著优于含 SFVA 的所有基线 | [§4.2.2，PDF 第 6–7 页](experiment.md) | 单次 | `[我的]` 组合实验的具体数值需回看 Table 2；BFA 本身含 30 次拟合，再叠加 DIM/PIM 的算力增量按方向 R2.1 不能只报最终成功率 |
| `[作者]` 高级防御上平均领先 | BFA 用 PIM/DIM 生成后对高级防御平均 ASR 84.4%，比 NAA/FIA 高 9.6 点、比 SFVA 高 2.6 点 | [§4.2.3、Table 3，PDF 第 7 页](experiment.md) | 单次 | `[待核]` 防御模型未报 clean accuracy，按领域 R2 其 ASR 变化不能单独归给攻击 |
| `[作者]` 不可感知性相当 | PSNR 26.38、SSIM 0.64（MIM 26.81 / 0.64）；作者称与同类方法几乎相同 | [Table 4，PDF 第 7 页](experiment.md) | 1000 张单次 | 同 ε 下同一种子；`[我的]` BFA 的 PSNR 不是最高（MIM、FIA 26.39 更高），作者表述为「almost the same」是准确的 |
| `[作者]` 分项消融 | 拟合图像生成方法：I-FGM 最好，**迁移性更高的攻击（MI-FGSM/VMI-FGSM）反而更差**；损失函数 L1 vs NAA 的 L2、FIA 的 L3 差别不大、L1 略优；目标层中间层 Mixed 5b 最好（Conv2d 1a/2b/3b 与 Mixed 6a/7a 都更低）；拟合迭代 0→100 上升、100→200 趋平；扰动强度 0→10 明显上升、10→28 缓升；ω=1.2 最优 | [§4.3.1–4.3.5、Fig 5–10，PDF 第 8–9 页](experiment.md) | 单次，曲线值只在图里 | `[我的]` 六项消融齐全，符合方向 R2.1/R2.2；但曲线数值不在文本层，只能作趋势引用，不能写成精确百分点 |

## 局限

- `[作者]` 承认不存在能完全破坏白盒/黑盒特征的攻击，本文只能**提高特征图中两类特征的比例**；黑盒特征的定义依赖白盒攻击的间接构造，不是直接观测。→ [§3.1，PDF 第 3 页](method.md)
- `[作者]` 承认计算开销：BFA 在 RTX 1080Ti 上生成 1000 张用 387.6 s，比 FIA 260.3 s、NAA 298.7 s 都慢。→ [§3.4.1，PDF 第 5 页](method.md)
- `[我的]` **"拟合迭代 30"是对齐基线而非最优点**。Fig 8 显示 0→100 区间迁移率仍在明显上升，100→200 才趋平；作者写「设为 30 是为了与基线保持一致」。这意味着报出的 +11~14 点是在**未充分优化**拟合步数下取得的——这是好消息（还有上升空间），但同时说明它与 FIA/NAA 的「30 次聚合」并非同一种操作，等步数不等于等算力。
- `[我的]` **增益结构在对抗训练模型上不完整**。正常模型上 +11~14 点整齐出界，但 IncRes-v2ᵉⁿˢ 上对 NAA 只高 0.2 点、对 SFVA 高 4.8 点，落在噪声带内；作者「对对抗训练模型也有显著优势」的概括需要按列拆开看。
- `[我的]` **ω 的消融幅度很小**。§4.3.5 自己写「the effect of weight ω is smaller」，ω=1.2 只是略优；按方向 R2.1，这个权重带来的收益不能单独归给损失设计。
- `[我的]` **缺对"目标函数行为"的直接观测**。方向 R2.3 要求报损失值轨迹、梯度范数或收敛所需迭代数，本篇除了 Fig 5–10 的 ASR 曲线外没有这些量；「黑盒特征被更精准地破坏」目前是由迁移率反推的，不是直接测到的。
- `[我的]` **缺无目标函数对照的纯 MIM 基线上限讨论**。表 1 有 MIM 行（Inc-v3 代理对 Inc-v4 仅 48.4%），但 FIA→NAA→SFVA→BFA 的增益里有多少来自「用特征图」、多少来自「拟合梯度加权」、多少来自 I² 正则，只有 Fig 6 的三条曲线作部分回答，且曲线数值不可读。

## 待核

- `[待核]` 种子数与重复次数完全未报；表 1–4 都是单次 1000 张结果，按方向 R2.2 随机扰动强度的方差不小，+11~14 点虽远超 ±3 点噪声带，但 Adv-trained 列的小幅领先不能判显著。
- `[待核]` Table 1 是 PDF 文本层表格，已将 Inc-v3 代理行逐格与正文核对（95.8/91.7/80.9 与 84.8/79.1/67.0 一致）；其余三个代理行未逐格核。
- `[待核]` **ε 与 α 的单位**：原文写 ε=16、α=1.6，正文多处没有 `/255`，但从 PSNR≈26.4 与 0–255 图像惯例判断应为 16/255 与 1.6/255。本库按 16/255 记，引用原文数值时须注明原文写法。
- `[待核]` **拟合扰动 γ=28 的量纲**：原文只写「the fitted image perturbation is 28」，未说 0–255 还是归一化尺度；式 (5) 在 0–255 图像上做 l2 拟合，按 28/255 理解更合理，但需作者确认。
- `[待核]` **图 2/5–10 的数值只存在于图里**，文本层拿不到逐格数据；要引用精确百分点需回看 PDF 第 4、8–9 页原图，不能从本页转抄。
- `[待核]` 防御实验（Table 3）未报 clean accuracy，按领域 R2 其 ASR 变化不能单独归给攻击方法。
- `[待核]` 「拟合迭代不增加计算开销」一句（§4.3.4）只针对**扰动强度**成立；拟合迭代数本身明显增加开销（§3.4.1 的耗时表为证）。两处表述并列容易误读，引用时须区分。

## 覆盖

本文 7 节、24 张图表，覆盖第 1–11 页（全文）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 9 页）、[Acknowledge](acknowledge.md)（第 10 页）、[Reference](reference.md)（第 10 页）。§4.3 消融归入 Experiment。

图表：[assets/index.md](assets/index.md)（24 个文件）。
