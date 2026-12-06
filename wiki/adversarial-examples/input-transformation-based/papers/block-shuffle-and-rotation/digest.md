---
type: Digest
title: "速览：Boosting Adversarial Transferability by Block Shuffle and Rotation"
description: "BSR 把图像切成 2×2 块后随机打乱、每块独立旋转 ±24°，对 N=20 个变换图取平均梯度；单模型标准模型平均 93.8%，比最强基线 Admix 高至少 6.5 点，对抗训练模型 56.2% 比 PAM 高 11.0 点。本库 CWT 与 FRO 都以它为最强基线。"
status: draft
coverage: partial
paper_title: "Boosting Adversarial Transferability by Block Shuffle and Rotation"
generated:
  by: workbuddy/agent
  at: 2026-12-06T19:15:59+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Boosting Adversarial Transferability by Block Shuffle and Rotation

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 验证集 1000 张、ε=16/255、T=10、α=ε/T、μ=1、MI-FGSM 框架、L∞ 无目标、单代理的设定下，BSR 把图像切成 **2×2 块**、随机打乱、每块独立旋转 **±24°**，对 **N=20** 个变换图取平均梯度；四个标准代理上的黑盒平均为 **93.8%**，比最强基线 Admix 高 **至少 6.5 点**，三个对抗训练模型上平均 **56.2%**、比 PAM 高 **11.0 点**。`[作者]` 把收益归因于「打乱与旋转破坏了图像的内在关系，使注意力热图跨模型更一致」。`[我的]` 这是本库 input-transformation 方向目前增益最扎实的一篇：+6.5/+11.0 点远超 [sample-size-noise](../../../thoughts/notes/sample-size-noise.md) 的 ±3 点噪声带，且 N=20 与最强基线同 N、按 `BP = T×N` 口径算力对齐。**库内 CWT 与 FRO 两篇都把 BSR 当作最强基线**，本篇是它们的原始出处。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 四个标准模型单点：Inc-v3、Inc-v4、IncRes-v2（原文 §4.1 写 IncRes-v3，表 1 列名是 IncRes-v2）、Res-101 | [§4.1，PDF 第 5 页](experiment.md)；[Table 1，PDF 第 6 页](experiment.md) |
| 评测模型 | 上述四个 + 三个对抗训练集成 Inc-v3ens3、Inc-v3ens4、IncRes-v2ens，共 7 列；防御侧另测 HGD、R&P、NIPS-r3、Bit-RD、JPEG、FD、RS、NRP 共 8 种 | [§4.1，PDF 第 5 页](experiment.md)；[Table 4，PDF 第 7 页](experiment.md) |
| 数据集 | ImageNet 验证集 1000 张、1000 类各 1 张 | [§4.1，PDF 第 5 页](experiment.md) |
| ε / T / 步长 | 原文 ε=16、T=10、α=ε/T、μ=1（0–255 尺度，按本库口径即 **ε=16/255**）；L∞、untargeted | [§4.1，PDF 第 5 页](experiment.md) |
| 基线 | 五个输入变换方法，全部集成进 MI-FGSM：DIM（p=0.5）、TIM（7×7 核）、SIM（副本 5）、Admix（混 3 图、强度 0.2）、PAM（尺度 4、增强路径 3） | [§4.1，PDF 第 5 页](experiment.md) |
| 变换种类 | 切 n×n 块 → 随机打乱顺序 → 每块独立旋转 −τ≤β≤τ（越界部分裁掉、空隙补零） | [§3.3，PDF 第 4 页](method.md) |
| 采样分布 | 打乱为随机排列；旋转角在 [−τ, τ] 内随机；参数 n=2、τ=24° | [§3.3，PDF 第 4 页](method.md)；[§4.1，PDF 第 5 页](experiment.md) |
| 变换次数 N | **N=20**，对 20 个变换图取平均梯度；消融显示 N>20 后趋稳 | [式 (6)，PDF 第 4 页](method.md)；[§4.6 Fig 4，PDF 第 8 页](experiment.md) |
| 无变换对照 | **有，但间接**：Fig 3 用 MI-FGSM 作对照（BS、BR、BSR 三者都比 MI-FGSM 好），表 1 也含 MI-FGSM 家族的基线 | [§4.6 Fig 3，PDF 第 8 页](experiment.md) |
| 计算预算是否对齐 | **不对齐，且论文未折算**。§4.1 的 "For fairness" 仅指所有方法共用同一 MI-FGSM 框架。按本库 `BP = T×N`：BSR（N=20）=200，PAM（尺度 4×路径 3）≈120，SIM/Admix（副本 5）=50，DIM/TIM（无副本）=10。BSR 算力高于全部基线，主表的对比不是等预算 | [§4.1，PDF 第 5 页](experiment.md)；[评测协议](../../../thoughts/evaluation-protocol.md) |
| 变换后分类正确率 | **约 86.8%** 的变换图仍能被 Inc-v3 正确分类，论文据此说明变换引入的方差需要靠 N 次平均消除 | [§3.3，PDF 第 4 页](method.md) |
| 源码 | `https://github.com/Trustworthy-AI-Group/BSR` | [Abstract，PDF 第 1 页](abstract.md) |

## 方法

只写改变梯度估计点的机制：

- `[作者]` **块打乱破坏内在关系**：把图像切成 n×n 个块后随机打乱，构造视觉上与原因不同的新图。作者的论证是「人能从部分线索重建被遮挡物体」，打乱则破坏这种内在关系（如马腿在身体下方），从而扰乱注意力热图。→ [§3.3，PDF 第 4 页](method.md)
- `[作者]` **每块独立旋转**：打乱后再对每块独立旋转 −τ≤β≤τ，越界部分裁掉、空隙补零，进一步加大扰乱。→ [§3.3，PDF 第 4 页](method.md)
- `[作者]` **N 个变换图的平均梯度**：$\bar g=\frac1N\sum_{i=0}^{N}\nabla_{x^{adv}}J(T(x^{adv},n,\tau),y;\theta)$，再按 MI-FGSM 累积动量与 sign 更新。→ [式 (6)、Algorithm 1，PDF 第 4 页](method.md)
- `[作者]` **与 RLFAT 的区别**：RLFAT 只打乱不旋转、把变换当正则项；BSR 打乱加旋转、直接用变换图算梯度，目标也不同（RLFAT 是提升对抗训练泛化）。→ [§3.4，PDF 第 4 页](method.md)
- `[我的]` 归属 input-transformation-based：变换发生在每次迭代的前向里，论文明确声称它改变梯度（式 6 对 N 个变换图求平均），不引入新损失项、不改更新规则，符合方向 R4 的判据。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 标准模型平均 93.8%，比 Admix 高至少 6.5% | Inc-v3 代理 → Inc-v4 96.2 / IncRes-v2 94.7 / Res-101 90.5（Admix 82.2 / 81.1 / 73.8）；Inc-v3ens3 55.0 / ens4 51.6 / ens 29.3（Admix 38.7 / 37.9 / 19.8） | [Table 1，PDF 第 6 页](experiment.md) | 单次，未报种子；1000 张 | 同 T=10、同 MI-FGSM；`[我的]` 逐格 +14/+13.6/+16.7 点，远超噪声带，是本篇最硬的数字 |
| `[作者]` 对抗训练模型平均 56.2%，比 PAM 高 11.0% | Res-101 代理 → Inc-v3ens3 78.7 / ens4 74.7 / ens 55.6（PAM 51.2 / 46.3 / 32.2） | [Table 1，PDF 第 6 页](experiment.md) | 单次 | 同上；`[我的]` Res-101 代理行 +27.5/+28.4/+23.4 点，是全文最大单格差 |
| `[作者]` 与其他输入变换组合仍有效 | BSR-DIM / BSR-TIM / BSR-SIM / BSR-Admix / BSR-PAM 相对各自基线提升 16.7%~52.0%；BSR-TI-DIM 比 Admix-TI-DIM 平均高 2.6% | [Table 2，PDF 第 7 页](experiment.md)；[§4.3，PDF 第 7 页](experiment.md) | 单次 | 组合方法额外叠加变换，算力再增；`[我的]` 16.7%~52.0% 是区间，未给逐格值 |
| `[作者]` 集成设定下领先 | BSR 比 PAM 高 6.3%~8.1%；BSR-SI-TI-DIM 在对抗训练模型上平均 98.4%，比 PAM-TI-DIM 高至少 3.1% | [Table 3，PDF 第 7 页](experiment.md)；[§4.4，PDF 第 7 页](experiment.md) | 单次 | 同四模型集成；`[我的]` +3.1% 贴噪声带边缘，不如单模型结论硬 |
| `[作者]` 八种防御上平均 94.1% | BSR-SI-TI-DIM 平均 94.1 vs PAM-TI-DIM 91.6（+2.5）；RS 83.9 vs 74.0（+9.9）、NRP 84.2 vs 83.8（+0.4） | [Table 4，PDF 第 7 页](experiment.md)；[§4.5，PDF 第 7 页](experiment.md) | 单次 | `[待核]` 防御模型未报 clean accuracy，按领域 R2 其 ASR 变化不能单独归给攻击；NRP 上 +0.4 落在噪声内 |
| `[作者]` 消融四项 | shuffle 与 rotation 各自单独有效（Fig 3 的 BS、BR 都优于 MI-FGSM）；块数 n=2 最优（n=1 与 n>3 都降）；N=5 已超 MI-FGSM、N>20 趋稳；τ=24° 最优（τ<24 时增大有利、继续增大反降） | [§4.6、Fig 3–4，PDF 第 8 页](experiment.md) | 单次，曲线值只在图里 | `[我的]` 四项消融齐全且是单变量对照，符合方向 R2.1；但 Fig 3–4 数值不在文本层 |

## 局限

- `[作者]` 承认变换不能保证变换图仍被正确分类（约 86.8% 在 Inc-v3 上），需要靠 N 次平均消除方差。→ [§3.3，PDF 第 4 页](method.md)
- `[我的]` **算力高于所有基线，论文的「fairness」只覆盖优化器**。§4.1 原文是 "For fairness, all the input transformations are integrated into MI-FGSM"——这里的公平仅指所有方法共用同一 MI-FGSM 框架，**没有折算 N 的差异**。BSR 用 N=20，而 DIM/TIM 无副本（N=1）、SIM/Admix 副本 5、PAM 约 12；按本库 `BP = T×N` 口径 BSR=200、PAM≈120、SIM/Admix=50、DIM/TIM=10。因此「比 Admix 高 6.5 点」里含有约 4 倍算力差，这是本篇最需要标注的可比性问题。
- `[我的]` **N=20 是饱和点而非最优点**。§4.6 说「N>20 后趋稳」，意味着 20 已接近收益上限；这也说明提升不是靠继续堆副本。
- `[我的]` **n=2 的结论依赖单一代理**。消融全部在 Inc-v3 上做（§4.6 明说），未验证 n=2、τ=24° 对其他代理是否最优。
- `[我的]` **注意力热图一致性只是动机，不是被直接验证的机制**。论文用 Grad-CAM 热图（Fig 1–2）做定性展示，没有量化「热图一致性」与迁移率的相关系数；「打乱破坏内在关系→热图更一致→迁移更好」这条链只有端点被测量（迁移率），中间量没有。
- `[我的]` **组合实验的增益区间过宽**。§4.3 报「16.7%~52.0%」，跨 35 个点，未给逐格值，读者无法判断哪个组合真正有效。
- `[我的]` **防御实验的 NRP 上只 +0.4 点**，作者仍称「reveals the inefficiency of existing defenses」，这句概括在 NRP 一列不成立。

## 待核

- `[待核]` 种子数与重复次数完全未报；表 1–4 都是单次 1000 张结果。
- `[待核]` **本篇有四处内部不一致，已合并登记为 [P-0007](../../../thoughts/problems/P-0007-bsr-internal-inconsistencies.md)**：①§4.1 正文 `IncRes-v3` vs 表列 `IncRes-v2`；②Table 4 图注点名 SSA 与三种变换，表体是四种组合方法且无 SSA；③附录正文 `BSR-SI-DI-TIM` vs 表 5–7 的 `BSR-SI-TI-DIM`；④Table 2 与 5–7 图注说「seven models」而表体只有六列受害模型。引用时一律以表体为准。
- `[待核]` ε=16 原文无 `/255`；按 0–255 尺度理解（与库内其他篇一致），本库记 16/255，引用原文数值时须注明。
- `[待核]` **Table 1 的 Mean 口径**：正文的 93.8% 与 56.2% 是哪些列的平均、是否含白盒格，未明说。按表 1 的 7 列（4 标准 + 3 对抗训练），93.8 应只算 3 个黑盒标准列 + 可能含白盒；须按 [评测协议](../../../thoughts/evaluation-protocol.md) 重算并注明。
- `[待核]` Fig 3–4 的消融曲线数值只在图里，且文本层出现字体乱码（`%6`、`%5`、`%65` 分别是 BS、BR、BSR）；要引精确百分点须回看 PDF 第 8 页原图。
- `[待核]` 防御实验（Table 4）未报 clean accuracy，按领域 R2 其 ASR 变化不能单独归给攻击方法。
- `[待核]` 源码 `https://github.com/Trustworthy-AI-Group/BSR`；库内 [P-0002](../../../thoughts/problems/P-0002-code-mapping-missing.md) 的方法↔代码映射仍未核对，本篇的注册名与默认参数未验证。

## 覆盖

本文 5 节 + 附录，覆盖第 1–14 页（正文 p1–9、参考文献 p9–12、附录 p12–14）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 12 页）。§4.6 消融归入 Experiment。

图表：[assets/index.md](assets/index.md)（75 个文件）。

## 与库内其他论文的关系

- **CWT**（[速览](../component-wise-transformation/digest.md)）把 BSR 当作最强基线，报告 8 模型平均 CWT 84.5 vs BSR 81.1（+3.4 点，落在噪声带内）。本篇是 BSR 的原始出处，两篇的 N 都是 20，算力口径可比。
- **FRO**（[速览](../frontend-response-oriented-input-transformation/digest.md)）也把 BSR 当基线，且报 N 有多档（10/17/21/26/37/101），其中 N=21 与本篇的 N=20 最接近但不相等。
- 两篇都指出 BSR 在 Transformer 受害模型上的优势不如在新方法上明显；本篇 Table 1 未单列 ViT 受害模型（7 列中无 ViT），因此**「BSR 在 ViT 上的表现」在本篇查不到**，需回看 CWT/FRO 的对照表。
