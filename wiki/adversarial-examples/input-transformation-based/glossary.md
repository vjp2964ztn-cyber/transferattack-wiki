---
type: Glossary
title: 方向术语 · Input transformation-based
description: 解释输入变换、变换分布和变换次数，区分优化过程与固定预处理。
generated:
  by: workbuddy/agent
  at: 2026-12-06T19:17:17+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Input transformation-based

本表收录本方向论文中可复用于写作的术语和搭配。跨方向的统一用词见[对抗样本术语表](../glossary.md)。

两张表分工不同：「术语表」说一个概念该怎么写，「方法名与缩写」说一个方法叫什么。判据是术语列——纯 ASCII 的缩写进后者，含中文的概念留在前者。

`出处` 指向用到该说法的论文，新增或更新条目时定位到章节或 PDF 页。`—` 表示原文出处待补。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 输入变换 | input transformation | "数据增强"（增强指训练期做法，这里是优化期做法） | — |
| 变换分布 | transformation distribution | — | — |
| 变换次数 | number of transformations | "采样数" | — |
| 局部不变性 | local invariance | 平移不变性（SIA、TIM 的 translation invariance 指模型对整图平移的鲁棒；本文指扰动平移后仍骗过代理模型的比例，是可测指标） | [原文](papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md) |
| 共识区域 | consensus region / 共识区域 | 关键目标区域（笼统，未说明是跨架构共识） | [Method §3.1，PDF 第 4-5 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=4) |
| 高频区域 | high-frequency region / 高频区域 | — | [Method §3.2，PDF 第 5 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=5) |
| 输入侧扰动编码 | input-side perturbation encoding / 输入侧扰动编码 | — | [Method §3.3，PDF 第 6 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=6) |
| 透视变换 | perspective transformation / 透视变换 | 视角变换（原文用 perspective，指射影类几何变换，不是视角渲染） | [Method §III-C.1，PDF 第 4 页](papers/perspective-invariant-attack/paper.pdf#page=4) |
| 自由度 | degrees of freedom (DOF) / 自由度 | — | [Method §III-B，PDF 第 3 页](papers/perspective-invariant-attack/paper.pdf#page=3) |
| 多自由度顶点采样 | multi-DOF vertex sampling / 多自由度顶点采样 | — | [Method §III-C.3，PDF 第 5 页](papers/perspective-invariant-attack/paper.pdf#page=5) |
| 互补变换池 | complementary transformation pool / 互补变换池 | — | [Method §III-C.5，PDF 第 6 页](papers/perspective-invariant-attack/paper.pdf#page=6) |
| 形变预算 | distortion budget / 形变预算 | 角点位移范围（只说位移，漏了它是采样框的预算参数；与 ε 的扰动预算是两回事，引用时写全名） | [Method §III-C.2，PDF 第 5 页](papers/perspective-invariant-attack/paper.pdf#page=5) |
| 分块变换 | component-wise / block-wise transformation | 块重排（BSR 的 shuffle 是重排位置，CWT 是块内插值，机制不同） | [Method §3.3，PDF 第 4 页](papers/component-wise-transformation/paper.pdf#page=4) |
| 预插值 | pre-interpolation / 预插值 | 整图 resize（DIM 式整图缩放；CWT 是块内两步插值，缩与放用同一个因子 s） | [Method §3.3 第 2 步，式 (5)(6)，PDF 第 4 页](papers/component-wise-transformation/paper.pdf#page=4) |
| 选择性旋转 | selective rotation / 选择性旋转 | 全块旋转（漏了只从 n² 个块里抽 k 个这个约束，写成全块就退化成 BSR） | [Method §3.3 第 4 步，式 (9)，PDF 第 4 页](papers/component-wise-transformation/paper.pdf#page=4) |
| 缩放因子 | scaling factor, s | — | [式 (4)，PDF 第 4 页](papers/component-wise-transformation/paper.pdf#page=4) |
| 前端响应 | frontend response / 前端响应 | 特征响应（太笼统，且原文限定在 frontend 即模型前段，不是任意中间层） | [§3.1 与 §3.6，PDF 第 4、10 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=4)；取层为 ResNet-18 的 layer1.0.conv2 与 ViT-B/16 的 blocks.0，见附录 A 第 21 页 |
| 隐式集成 | implicit ensemble / 隐式集成 | 模型集成（常规集成是多个模型的梯度聚合，隐式集成的成员是 fs∘Ti 复合函数，代理模型只有一个） | [§3.2 式 (1)(2)，PDF 第 5 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=5) |
| 隐式集成规模 | implicit ensemble size, N / 隐式集成规模 | 采样数（只说次数，漏了它同时是前端响应成员数与反传次数） | [§3.7 式 (36)-(38)，PDF 第 11-12 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=11)；N 同时控制视图数、前端响应成员数与模型评估次数 |
| 分块拉伸-收缩 | block-wise stretch-and-shrink / 分块拉伸-收缩 | 局部缩放（只说缩放，漏了它先按分段点切块、再把各块重采样回原总长，整图尺寸不变） | [§3.4.1 式 (7)-(15)，PDF 第 7-8 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=7) |
| 相干透视形变 | coherent perspective deformation / 相干透视形变 | 随机角点扰动（PIA 是独立扰动四个角点；这里四角由同一组倾角/轴角/焦距导出，才叫 coherent） | [§3.4.2 式 (16)-(21)，PDF 第 8-9 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=8) |
| 前端响应关系差距 | frontend response relation gap, Gap / 前端响应关系差距 | 前端差异（太笼统，且 Gap 是关系矩阵逐元素的平均绝对差，不是特征距离） | [§3.6 式 (34)，PDF 第 11 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=11)；值越低表示 CNN 与 ViT 前端的响应关系越一致 |
| 变换诱导响应差异矩阵 | transformation-induced frontend response dissimilarity matrix, T-FRDM / 变换诱导响应差异矩阵 | 响应相似度矩阵（原文是差异 dissimilarity，且元素是归一化耦合响应距离，方向反了会读错） | [§3.6 式 (29)-(33)，PDF 第 10 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=10) |
| 块打乱 | block shuffle | 块重排（重排未强调打乱后重新拼合这个动作，且易与 CWT 的块内插值混） | [Method §3.3，PDF 第 4 页](papers/block-shuffle-and-rotation/paper.pdf#page=4) |
| 内在关系 | intrinsic relation | 语义关系（本文指物体部件间的空间关系，如马腿在身体下方，不是语义标签关系） | [Method §3.3，PDF 第 4 页](papers/block-shuffle-and-rotation/paper.pdf#page=4) |
| 注意力热图一致性 | attention heatmap consistency | 注意力一致性（未指明是 Grad-CAM 热图这一具体量） | [Method §3.2、Fig 1–2，PDF 第 3 页](papers/block-shuffle-and-rotation/paper.pdf#page=3) |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| SID | Spatial Invariance Diversity (SID) | 不写「多位置攻击」——那只说位置，漏了多尺度与融合 | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| SIA | Structure Invariant Attack (SIA) | — | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| SSA | 本文未展开，引 [19] 的标题为 Frequency domain model augmentation | 原文没给展开式，不要自己拼一个 | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| BSR | Block Shuffle and Rotation (BSR) | 首次出现写全称；不要写成「块打乱攻击」——漏了 rotation，shuffle 是打乱重拼、rotation 是逐块旋转，两者缺一不可 | [原文](papers/block-shuffle-and-rotation/index.md)；库内 CWT、FRO 均以它为最强基线 |
| LI-Boost | Local Invariance Boosting approach（LI-Boost） | 它不改更新规则，是插件；写「在 X 之上加 LI-Boost」，不写「局部不变性攻击」 | [原文](papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md) |
| OptiEncode | OptiEncode（输入侧扰动编码策略） | Grad-CAM 共识区 ∩ Sobel 高频区增强 + 丢弃非关键 patch；机制上正交可叠加于 SE/PNA/FPR；首次出现写全称 | [Method §3.3，PDF 第 6 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=6) |
| PIA | Perspective-Invariant Attack (PIA) | 视角不变攻击；首次出现写全称，它只是单一透视变换，不写「PIA 组合攻击」 | [Method §III-C.4，PDF 第 6 页](papers/perspective-invariant-attack/paper.pdf#page=6) |
| PIA-Mix | PIA with Complementary Transformation Pool (PIA-Mix) | PIA 的组池扩展；默认 PIA+SID 概率 (0.5,0.5)，写全配置时不省略概率 | [Method §III-C.5，PDF 第 6 页](papers/perspective-invariant-attack/paper.pdf#page=6) |
| TPS | Thin-Plate Spline (TPS) | 薄板样条，非刚性变换对照；不要与透视变换混为一谈 | [§V-D，PDF 第 12 页](papers/perspective-invariant-attack/paper.pdf#page=12) |
| CWT | Component-Wise Transformation (CWT) | 分块变换攻击；首次出现写全称，不要写成「组件变换」——原文 component-wise 指图像的块，不是模型组件 | [Abstract，PDF 第 1 页](papers/component-wise-transformation/paper.pdf#page=1) |
| US-MM | US-MM | 原文只给缩写、未给展开式；不要自己拼全称。作为基线之一与 Admix 同属 mixed image-based | [Related Work §2.1，PDF 第 2 页](papers/component-wise-transformation/paper.pdf#page=2) |
| MaskBlock | MaskBlock | 块级掩码基线；与 CWT 同为分块类，但用遮挡而非插值，是「丢信息」那一侧的对照 | [§4.1，PDF 第 5 页](papers/component-wise-transformation/paper.pdf#page=5) |
| Admix | Admix | 混合图像类基线；不要写成「混合攻击」——它靠混入其它图的特征扩大输入多样性 | [Related Work §2.1，PDF 第 2 页](papers/component-wise-transformation/paper.pdf#page=2) |
| FRO | Frontend Response-Oriented input transformation (FRO) | 首次出现写全称；不要写成「块拉伸-收缩攻击」——那是 v1 标题的方法名，v2 已加 Projection Operator 并改以前端响应框架命名 | [Abstract，PDF 第 1 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=1)；v1 标题见 P-0005 |
| T-FRDM | transformation-induced frontend response dissimilarity matrix (T-FRDM) | 首次出现写全称；不要写成「特征相似度矩阵」 | [§3.6 式 (30)，PDF 第 10 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=10) |
| Local Scaling Operator | Local Scaling Operator (LS) | 缩写 LS；原文是 Scaling 不是 Scale，不要写成 Local Scale Operator | [§3.4.1，PDF 第 7 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=7) |
| Projection Operator | Projection Operator (Proj) | 缩写 Proj；与 PIA 的透视变换都是射影类，但参数化不同（共享倾角/轴角/焦距 vs 独立扰动四角），不要混写 | [§3.4.2，PDF 第 8 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=8) |

见[收录判据与登记命令](../glossary.md#收录判据)。
