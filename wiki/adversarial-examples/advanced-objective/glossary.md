---
type: Glossary
title: 方向术语 · Advanced objective
description: 区分目标函数、特征目标与目标项权重，便于查阅损失设计。
generated:
  by: workbuddy/agent
  at: 2026-12-23T20:59:47+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Advanced objective

本表收录本方向论文中可复用于写作的术语和搭配。跨方向的统一用词见[对抗样本术语表](../glossary.md)。

两张表分工不同：「术语表」说一个概念该怎么写，「方法名与缩写」说一个方法叫什么。判据是术语列——纯 ASCII 的缩写进后者，含中文的概念留在前者。

`出处` 指向用到该说法的论文，新增或更新条目时定位到章节或 PDF 页。`—` 表示原文出处待补。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 目标函数 | objective function | "损失函数"（目标可以是特征层的量，不一定是损失） | — |
| 特征目标 | feature-level objective | "中间层损失" | — |
| 目标项权重 | objective term weight | "系数"（未指明是哪一项的） | — |
| 特征级攻击 | feature-level attack | 特征攻击 | [Method §3.2，PDF 第 3 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=3) |
| 权重矩阵 | feature importance weight matrix | 重要性矩阵 | [Method §3.2，PDF 第 3 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=3) |
| 语义特征 | semantic features | 语义信息（两者常混用，指频域时写 low-frequency components） | [Method §3.2，PDF 第 3 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=3) |
| 抽象特征 | abstract features | 高频特征（相关但不等同，频域说法写 high-frequency components） | [Method §3.2，PDF 第 3 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=3) |
| 高频成分 | high-frequency components | 高频特征 | [Method §3.2，PDF 第 3 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=3) |
| 块混合 | BlockMix | 分块混合、块替换 | [Method §3.4 式(3)，PDF 第 4 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=4) |
| 频谱自混合 | Self-Mix | 频谱混合、频谱扰动 | [Method §3.3 式(2)，PDF 第 4 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=4) |
| 混合强度 | mixing strength | 动量系数（本文 μ 同符两义，decay factor 另指 MIM 的衰减） | [Method §3.3，PDF 第 4 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=4) |
| 集成次数 | ensemble number | 变换次数（本文 N 指求权重矩阵时的变换副本数） | [Experiment §4.1，PDF 第 5 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=5) |
| 目标层 | target layer | 攻击层 | [Experiment §4.1，PDF 第 5 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=5)；[Experiment §4.1，PDF 第 6 页](papers/naa-neuron-attribution-based-attack/paper.pdf#page=6) |
| 白盒特征 | white-box feature | 源模型特征（太宽泛，本文指源模型敏感的那部分） | [Method §3.1 式(1)，PDF 第 3 页](papers/black-box-feature-attacks/paper.pdf#page=3) |
| 黑盒特征 | black-box feature | 未知模型特征（无法直接观测，本文借白盒攻击间接定义） | [Method §3.1 式(2)，PDF 第 3 页](papers/black-box-feature-attacks/paper.pdf#page=3) |
| 拟合图像 | fitted image | 对抗样本（拟合图像是用来估计梯度的中间产物，不是最终攻击样本） | [Method §3.2 式(4)，PDF 第 3 页](papers/black-box-feature-attacks/paper.pdf#page=3) |
| 拟合梯度 | fitted gradient | 特征梯度（拟合梯度是多个拟合程度的梯度聚合，不是单张图的） | [Method §3.3 式(7)，PDF 第 4 页](papers/black-box-feature-attacks/paper.pdf#page=4) |
| 损失因子 | loss factor | 损失值（损失因子是逐元素量 F，损失 L 由它按正负求和得到） | [Method §3.4 式(8)，PDF 第 5 页](papers/black-box-feature-attacks/paper.pdf#page=5) |
| 神经元归因 | neuron attribution | 特征重要性（太宽泛，归因特指沿路径积分到单个神经元的贡献） | [Method §3.2 式(3)，PDF 第 5 页](papers/danaa-double-adversarial-neuron-attribution/paper.pdf#page=5)；[Method §3，PDF 第 3–4 页](papers/naa-neuron-attribution-based-attack/paper.pdf#page=3) |
| 非线性路径归因 | non-linear path-based attribution | 积分梯度（Integrated Gradients 是线性路径，本文路径带 sign 与高斯噪声） | [Method §3.2，PDF 第 5 页](papers/danaa-double-adversarial-neuron-attribution/paper.pdf#page=5) |
| 归因路径步数 | integrated step, τ / n | 迭代次数 T（T 是攻击迭代数；DANAA 记 τ，NAA 记 n） | [Algorithm 1 第 2 步，PDF 第 6 页](papers/danaa-double-adversarial-neuron-attribution/paper.pdf#page=6)；[§4.3，PDF 第 8 页](papers/naa-neuron-attribution-based-attack/paper.pdf#page=8) |
| 聚合梯度 | aggregate gradient / 聚合梯度 | 平均梯度（原文强调是对随机变换副本的梯度做聚合，不是普通平均） | [Method §4.1 式(3)，PDF 第 4 页](papers/fia-feature-importance-aware-attack/paper.pdf#page=4) |
| 特征重要性 | feature importance / 特征重要性 | — | [Method §4.1，PDF 第 4 页](papers/fia-feature-importance-aware-attack/paper.pdf#page=4) |
| 物体感知特征 | object-aware features / 物体感知特征 | 语义特征（两者相关但不等同，FIA 强调的是跨模型稳健的物体相关特征） | [Method §4，PDF 第 3 页](papers/fia-feature-importance-aware-attack/paper.pdf#page=3) |
| 模型特有特征 | model-specific features / 模型特有特征 | — | [Method §4，PDF 第 3 页](papers/fia-feature-importance-aware-attack/paper.pdf#page=3) |
| 丢弃概率 | drop probability (p_d) / 丢弃概率 | 变换概率（DIM 的变换概率是 0.7，与 FIA 的 p_d 不是同一参数） | [Experiment §5.1，PDF 第 5 页](papers/fia-feature-importance-aware-attack/paper.pdf#page=5) |
| 层聚合梯度 | layer-aggregation gradient (LAG) / 层聚合梯度 | —（与 FIA 的 aggregate gradient 不同：后者是变换副本的梯度均值，LAG 是跨层递归融合，两者不可互称） | [Method §III-B 式(5)，PDF 第 4 页](papers/mfaa-multi-feature-attention-attack/paper.pdf#page=4) |
| 导引图 | guidance map / 导引图 | 注意力图（attention map 是 Grad-CAM 式的可解释性输出，导引图是攻击的特征重要性估计，且保留梯度正负） | [Method §III-B，PDF 第 4 页](papers/mfaa-multi-feature-attention-attack/paper.pdf#page=4) |
| 集成注意力 | ensemble attention (EA) / 集成注意力 | —（作为攻击目标时写全称 EA；区别于 Grad-CAM 的可视化注意力，本文保留梯度正负号） | [Method §III-C 式(6)，PDF 第 4 页](papers/mfaa-multi-feature-attention-attack/paper.pdf#page=4) |
| 随机像素消除 | random pixel elimination / 随机像素消除 | 随机像素丢弃（FIA 中写 drop probability，本文写 pixel elimination，概率记为 p=0.2；行文按各自原文说法） | [Method §III-E 式(9)，PDF 第 5 页](papers/mfaa-multi-feature-attention-attack/paper.pdf#page=5) |
| 物体特有特征 | object-specific features / 物体特有特征 | 物体感知特征（FIA/SAFER 用 object-aware features，本文用 object-specific，含义相近，沿用各自原文说法） | [Method §III-B，PDF 第 4 页](papers/mfaa-multi-feature-attention-attack/paper.pdf#page=4) |
| 积分注意力 | Integrated Attention (IA) / 积分注意力 | Grad-CAM 注意力（IA 是路径积分梯度均值，用作攻击权重） | [Method §3，PDF 第 4 页](papers/naa-neuron-attribution-based-attack/paper.pdf#page=4) |
| 相对激活 | relative activation (Δy_j) / 相对激活 | 绝对激活（未减去黑图基线激活） | [Method §3，PDF 第 4 页](papers/naa-neuron-attribution-based-attack/paper.pdf#page=4) |
| 加权归因 | weighted attribution (W^A_y) / 加权归因 | attribution sum（未含 γ 与变换函数） | [Method §3，PDF 第 4 页](papers/naa-neuron-attribution-based-attack/paper.pdf#page=4) |
| 归因变换函数 | attribution transformation function (f_p, f_n) / 归因变换函数 | 输入变换函数（f_p/f_n 作用于归因值，不是图像变换） | [Method §3，PDF 第 4 页](papers/naa-neuron-attribution-based-attack/paper.pdf#page=4) |
| 扰动空间 | perturbed space / perturbation space | 像素空间（本文特指被直接优化的对象所在空间，P2FA 把它从像素换成特征） | [Method §3.3，PDF 第 6 页](papers/p2fa-pixel2feature-attack/paper.pdf#page=6) |
| 特征反演 | feature inversion | 图像重建（本文用 guided feature inversion 把扰动后的特征映射回像素，不是通用重建） | [Method §3.3，PDF 第 6 页](papers/p2fa-pixel2feature-attack/paper.pdf#page=6) |
| 动态特征重要性 | dynamic feature importance (W_t) | 固定特征重要性（现有特征级攻击一次估计后固定，P2FA 每步重算） | [Method §3.3 式(15)，PDF 第 6 页](papers/p2fa-pixel2feature-attack/paper.pdf#page=6) |
| 扰动次数 | number of perturbations (T) | 迭代次数（P2FA 的 T 指特征被扰动的次数，每次含一次特征反演，不同于基线的像素迭代 T） | [Algorithm 1，PDF 第 5 页](papers/p2fa-pixel2feature-attack/paper.pdf#page=5)；[§4.3，PDF 第 8 页](papers/p2fa-pixel2feature-attack/paper.pdf#page=8) |
| 通用对抗扰动 | universal adversarial perturbation (UAP) | 通用对抗样本 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=3) |
| 多图大模型 | multi-image MLLM | 多模态大模型 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=1) |
| 传染损失 | adversarial contagious loss (L_ctg) | 传播损失 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=5) |
| 索引注意力抑制损失 | index-attention suppression loss (L_ias) | 位置损失 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=5) |
| 图像索引词元 | image index token | 位置标记 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=5) |
| 位置无关攻击 | position-invariant attack | 顺序无关攻击 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=5) |
| 扰动个数 | number of perturbations | 迭代次数 (T) | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=6)，原文符号记作两个竖线夹 delta，主实验取 2 |
| 污染指数 | contamination index (CI) | — | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=9) |
| 视觉-语言预训练模型 | vision-language pre-training (VLP) model | 多模态大模型（LVLM 指后文的生成式大模型，两者不混用） | [Abstract，PDF 第 1 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=1) |
| 跨模态对齐 | cross-modal alignment | 模态对齐（泛指，未说明是哪两个模态） | [§2.1，PDF 第 2 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=2) |
| 对比交互 | contrastive interaction (CI) | 对比学习（泛称；本篇 CI 是 SADCA 的模块名） | [§3.2、Fig. 4，PDF 第 4 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=4) |
| 动态交互 | dynamic interaction (DI) | 动态对比交互（DI 与 CI 在 Fig. 4 消融里可分别开关，不合并） | [§3.2、Fig. 4，PDF 第 4 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=4) |
| 语义增强模块 | semantic augmentation module (SA) | 语义增强（泛称；本篇 SA 含图像局部增强与文本混合增强两半） | [§3.2、Fig. 5，PDF 第 5 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=5) |
| 语义中心 | semantic center | 聚类中心（原文指与配对文本对齐的语义表示中心，非聚类） | [§3.2，PDF 第 3–4 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=3) |
| 语义一致性 | semantic consistency | 语义相似度（原文语义一致性指图文匹配关系，不是单一相似度数值） | [Abstract，PDF 第 1 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=1) |
| 离散 Gabor 帧 | discrete Gabor frame (DGF) | Gabor 基；离散 Gabor 基 | [§3 Def. 3，PDF 第 4 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=4) |
| 加权 Gabor 帧椭球 | weighted Gabor-frame ellipsoid (C_MD) | 频域球 | [§4 式 (11)，PDF 第 6 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=6) |
| 加权 Gabor 范数 | weighted Gabor-based norm (‖·‖_D) | 加权 ℓ2 范数 | [§4 式 (7)–(9)，PDF 第 5–6 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=5) |
| 对角加权矩阵 | diagonal weighting matrix (D) | 重要性矩阵；权重矩阵 | [§4 式 (8)，PDF 第 6 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=6) |
| 平均相干性 | average coherence (ν(Ψ)) | 互相干性；相干度 | [§3 式 (5)，PDF 第 4 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=4) |
| 分析算子 | analysis operator (Ψ) | 变换矩阵 | [§3 Def. 1，PDF 第 4 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=4) |
| 椭球投影 | projection onto C_MD (Π_C_MD) | 裁剪；截断 | [§4 Prop. 6 式 (13)，PDF 第 6 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=6) |
| 最速上升方向 | steepest ascent direction | 最优梯度方向 | [附录 B.2 式 (18)–(22)，PDF 第 13 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=13) |
| 体积匹配 | volume matching | 等体积攻击 | [§5.1，PDF 第 7 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=7) |
| 过完备变换 | overcomplete transform | 冗余变换 | [§1，PDF 第 2 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=2) |
| 帧 | frame | 框架；基 | [§3 Def. 1–3，PDF 第 4 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=4) |
| 可变形对抗补丁 | deformable adversarial patch | 非刚性补丁；形变补丁 | [§3，PDF 第 5 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=5) |
| 通用对抗补丁 | universal adversarial patch | 通用补丁 | [§1，PDF 第 2 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=2) |
| 向心 Catmull-Rom 样条 | centripetal Catmull-Rom spline | Catmull-Rom 曲线 | [§3.2，PDF 第 6–7 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=6) |
| 径向参数化 | radial parameterization | 径向编码 | [§3.2，PDF 第 6 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=6) |
| 面积归一化 | area normalization | 等面积攻击 | [§3.2 式 (7)，PDF 第 7 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=7) |
| 进化形状搜索 | evolutionary shape search | 形状梯度优化 | [§3.2，PDF 第 7–8 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=7) |
| 补丁纹理优化 | patch texture optimization | 纹理增强 | [§3.3，PDF 第 8 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=8) |
| 形状表示 | shape representation | 直接掩码优化 | [§3.2，PDF 第 6 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=6) |
| 特征动量 | feature momentum | 梯度动量（MIM 的梯度动量作用于更新方向 g_t，本文 β 的动量作用于导引图权重，符号分别为 µ 与 λ） | [§3.2 Def. 1 式(2)，PDF 第 3 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=3) |
| 动态导引图 | dynamic guidance map | 注意力图（导引图是逐元素特征权重且保留梯度符号，Grad-CAM 只是可视化） | [§3.2、Fig. 2，PDF 第 3 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=3)；[§1，PDF 第 2 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=2) |
| 类别相关特征 | category-relevant feature | 物体感知特征（FIA 写 object-aware features；本文用 category-relevant / category-irrelevant 二分） | [§1，PDF 第 2 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=2) |
| 类别无关特征 | category-irrelevant feature | 背景特征（原文把类别无关特征举例为 backgrounds，但术语是 category-irrelevant） | [§1，PDF 第 2 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=2) |
| 随机像素掩码 | random pixel masking | 随机像素消除（MFAA 写 random pixel elimination；本篇写 masking，且分首步/其余两段概率） | [§4.1，PDF 第 4 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=4) |
| 特征扰动 | feature disturbance | 特征攻击（泛称；此处指对中间层特征 F_i 的扰动，不是攻击类别名） | [§3.2，PDF 第 3 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=3) |
| 中间层扰动 | intermediate-level perturbation | 特征扰动（FMAA 的 feature disturbance 指对特征的破坏动作；本篇指 h(x+Δx)−h(x) 的表示差向量） | [§3.1，PDF 第 3 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=3)；[§1，PDF 第 1 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=1) |
| 中间层攻击 | intermediate-level attack | 特征级攻击（advanced-objective 的泛称；本篇特指扰动中间层表示的一类攻击） | [§3.1，PDF 第 2–3 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=2) |
| 方向导引 | directional guide | 导引图（FIA/FMAA 的 guidance map 是逐元素权重图；本篇的 guide 是特征空间向量 v） | [§3.1 式(2)，PDF 第 3 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=3)；[TRAP §3.1 式(3) 的 directional guidance h*_t 同属特征空间向量，PDF 第 4 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=4) |
| 扰动衰减 | perturbation decay | 扰动裁剪（本篇指特征扰动按 1/γ 缩放后送分类器 g，不是幅值裁剪） | [§3.2，PDF 第 4 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=4)；[标题与摘要，PDF 第 1 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=1) |
| 单阶段优化 | single-stage optimization | 单步攻击（single-stage 指无需先求 guide 两阶段流程，不是 T=1） | [Abstract，PDF 第 1 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=1)；[§3.2，PDF 第 3–4 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=3) |
| 梯度对齐 | gradient alignment | 梯度相似度（alignment 是跨模型梯度方向一致性的分析视角；可观测指标为 cosine similarity） | [§4.1，PDF 第 4 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=4)；[Fig. 3，PDF 第 5 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=5) |
| 标量投影 | scalar projection | 内积（作者写 scalar projection 且说明省略了 1/‖v‖₂） | [§3.1 式(2)，PDF 第 3 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=3) |
| 激活掩码 | activation mask | 注意力掩码（指 ReLU 非零激活对应的二值对角矩阵 D_i，不是注意力权重） | [§4.1 式(4)，PDF 第 5 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=5) |
| 输入梯度 | input gradient | 特征梯度（指 ∇_x L，不是 ∇_{F_i} 或 ∇_z） | [§4.1 式(4)，PDF 第 5 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=5) |
| 鲁棒模型 | robust model | 防御模型（原文 robust models 指对抗训练/鲁棒训练后的模型；random smoothing、NRP 另称 defense/defense methods） | [§5.2 与 Table 3，PDF 第 8 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=8) |
| 注意力提取 | attention extraction | attention visualization | [ATA §Method §4.1，PDF 第 4 页](papers/boosting-transferability-via-attention/paper.pdf#page=4) |
| 注意力权重 | attention weight | 特征重要性（本文特指空间池化类别梯度 alpha） | [ATA §Method §4.1 式(4)，PDF 第 4 页](papers/boosting-transferability-via-attention/paper.pdf#page=4) |
| 注意力图 | attention map | 导引图（MFAA 的导引图保留梯度正负，本文 H 取 ReLU 只留正贡献） | [ATA §Method §4.2 式(5)，PDF 第 4 页](papers/boosting-transferability-via-attention/paper.pdf#page=4) |
| 关键特征破坏 | critical feature destruction | 特征扰动（特指破坏注意力加权特征组合） | [ATA §Method §4.3，PDF 第 5 页](papers/boosting-transferability-via-attention/paper.pdf#page=5) |
| 空间池化梯度 | spatially pooled gradients | 全局平均池化（Grad-CAM 用 GAP，本文含归一化常数 Z） | [ATA §Method §4.1 式(4)，PDF 第 4 页](papers/boosting-transferability-via-attention/paper.pdf#page=4) |
| 支持特征 | supportive features | 正样本特征（本文指对目标类别有正影响的特征） | [ATA §Method §4.2，PDF 第 4 页](papers/boosting-transferability-via-attention/paper.pdf#page=4) |
| 注意力加权特征组合 | attention-weighted feature combination | 加权特征图（须写明是 H 加权后的组合） | [ATA §Method §4.3 式(6)，PDF 第 5 页](papers/boosting-transferability-via-attention/paper.pdf#page=5) |
| 兼容性 | complementing effect | 集成（本文指把 ATA 叠加到 TAP/TI 上） | [ATA §Experiment §5.4，PDF 第 8 页](papers/boosting-transferability-via-attention/paper.pdf#page=8) |
| 动态引导 | dynamically guided mechanism | 固定方向引导（ILA/ILA++ 的引导在基线阶段后固定，DGM 每步并入当前隐特征） | [§3.1 式(3)，PDF 第 4 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=4) |
| 多形式仿射变换 | multi-form affine transformation | 单形式变换（AIM 将平移、旋转、缩放、剪切的矩阵串联后一次施加） | [§3.2 式(5)–(9)，PDF 第 5 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=5) |
| 基线攻击阶段 | baseline attack phase | 初始阶段（TRAP 用 t1 步交叉熵攻击得到初始引导，t==t1 时重启） | [§3.1 与 Algorithm 1，PDF 第 4 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=4) |
| 增强阶段 | enhancement phase | 优化阶段（TRAP 在 t>=t1 后改用动态引导的 L2 目标） | [§3.1 式(4)，PDF 第 4 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=4) |
| 破坏率 | destruction rate | 攻击成功率（破坏率衡量扰动被噪声或模糊破坏后攻击失效的比例，越低越鲁棒） | [§4.3 与 Fig.5，PDF 第 8 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=8) |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| SAFER | Semantic and Abstract FEatures disRuption (SAFER) | 首次出现写全称，后文只写 SAFER，不写「SAFER 攻击」 | [Method §3.5，PDF 第 4 页](papers/disrupting-semantic-and-abstract-features/paper.pdf#page=4) |
| BFA | Black-box Feature Attack | 首次出现写全称，后文只写 BFA；不要写成「黑盒特征攻击」当作通用名词 | [Abstract，PDF 第 1 页](papers/black-box-feature-attacks/paper.pdf#page=1) |
| DANAA | Double Adversarial Neuron Attribution | 首次出现写全称；DANAA-PD 指叠加 DIM+PIM 的版本，不写成 DANAA 组合 | [Abstract，PDF 第 1 页](papers/danaa-double-adversarial-neuron-attribution/paper.pdf#page=1) |
| FIA | Feature Importance-aware Attack (FIA) | 特征重要性感知攻击；首次出现写全称，不写「FIA 攻击」；SAFER 沿用其权重矩阵估法 | [Method §4，PDF 第 3 页](papers/fia-feature-importance-aware-attack/paper.pdf#page=3) |
| MFAA | Multi-Feature Attention Attack (MFAA) | 多特征注意力攻击；首次出现写全称，不写「MFAA 攻击」；MFAA+PD 指叠加 PIM+DIM，写全配置时不省略 PD | [Method §III-E，PDF 第 5 页](papers/mfaa-multi-feature-attention-attack/paper.pdf#page=5) |
| NAA | Neuron Attribution-based Attack (NAA) | 基于神经元归因的攻击；首次出现写全称，后文只写 NAA；NAA-PD 指叠加 PIM+DIM 的版本 | [Abstract，PDF 第 1 页](papers/naa-neuron-attribution-based-attack/paper.pdf#page=1) |
| P2FA | Pixel2Feature Attack (P2FA) | 首次出现写全称，后文只写 P2FA；PIDI-P2FA 指叠加 PIM+DIM 的版本，BSR-/SIA- 指叠加 BSR/SIA；不写「P2FA 攻击」当作通用名词 | [Abstract，PDF 第 1 页](papers/p2fa-pixel2feature-attack/paper.pdf#page=1) |
| LAMP | Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models (LAMP) | 首次出现写全称，后文只写 LAMP；不写「LAMP 攻击」当作通用名词 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=1) |
| CPGC-UAP | CPGC-UAP | 对照方法，出自 Fang et al. 2025，缩写展开原文未给 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=2) |
| UAP-VLP | Universal Adversarial Perturbations for Vision-Language Pre-trained Models (UAP-VLP) | 对照方法 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=2) |
| Doubly-UAP | Doubly-Universal Adversarial Perturbations (Doubly-UAP) | 对照方法 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=2) |
| Jailbreak-MLLM | Jailbreak-MLLM | 对照方法，出自 Schaeffer et al. 2025，原文未给缩写展开 | [原文](papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=2) |
| SADCA | Semantic-Augmented Dynamic Contrastive Attack (SADCA) | 首次出现写全称，后文只写 SADCA；不写「SADCA 攻击」当作通用名词 | [Abstract，PDF 第 1 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=1) |
| SGA | Set-level Guidance Attack (SGA) | 对照方法，出自 Lu et al. 2023；原文未展开缩写，按引文标题写全称 | [§1，PDF 第 2 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=2) |
| SA-AET | Semantic-Aligned Adversarial Evolution Triangle (SA-AET) | 对照方法，出自 Jia et al. 2025；原文未展开缩写，按引文标题写全称；SGA(LI)+SIA / SA-AET(LI)+SIA 中的 LI、SIA 保留原写法 | [§1，PDF 第 2 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=2) |
| DRA | DRA | 对照方法，出自 Gao et al. 2024；原文未给缩写展开，分别写作 DRA，不补全称 | [§1，PDF 第 2 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=2) |
| VLP | vision-language pre-training (VLP) | 模型写 VLP model，不写「多模态大模型」 | [Abstract，PDF 第 1 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=1) |
| LVLM | large vision-language model (LVLM) | 后文的生成式大模型，与 VLP 区分 | [§4.2，PDF 第 7 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=7) |
| ITR | image-text retrieval (ITR) | 与 TR、IR 子任务并提时保留原缩写 | [§4.1，PDF 第 5 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=5) |
| TR | text retrieval (TR) | Table 1 起与 IR 成对报告（TR R@1 / IR R@1） | [§4.1，PDF 第 5 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=5) |
| IR | image retrieval (IR) | Table 1 起与 TR 成对报告 | [§4.1，PDF 第 5 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=5) |
| LI | large number of iterations (LI) | Fig. 1 图注给出；SGA(LI)、SA-AET(LI) 中保留括号写法 | [§1 Fig. 1 图注，PDF 第 1 页](papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=1) |
| DGF | Discrete Gabor Frame (DGF) | 首次出现写全称，后文只写 DGF；不写成「离散 Gabor 基」 | [§3 Def. 3，PDF 第 4 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=4) |
| DGF-PGD | DGF-PGD | 原文只在 Algorithm 1 命名，未给全称展开，照写 DGF-PGD，不自造全称 | [Algorithm 1，PDF 第 4 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=4) |
| F-PGD | Fourier Projected Gradient Descent (F-PGD) | 原文写 Fourier PGD (F-PGD)；首次出现给全称，后文只写 F-PGD | [§5.1，PDF 第 7 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=7) |
| SF | spatial-frequency (SF) | 作定语写 SF transforms、SF patterns，不写「空间频域」 | [§1，PDF 第 2 页](papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=2) |
| SmuDPatch | Smooth and Deformable Patch (SmuDPatch) | 原文 §3.2 首句写 Smooth and Deformable Patch (SmuDPatch)；首次出现写全称，后文只写 SmuDPatch，不写成 SmudPatch | [§3.2，PDF 第 6 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=6) |
| DAPatch | DAPatch | 对照方法，出自 Chen et al. ECCV 2022（Shape matters: deformable patch attack）；原文未展开缩写，按引文标题记录，不补全称 | [§1，PDF 第 2 页](papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=2) |
| FMAA | Feature-Momentum Adversarial Attack (FMAA) | 首次出现写全称，后文只写 FMAA；不写「FMAA 攻击」当作通用名词；与 FIA 同属特征级攻击 | [Abstract，PDF 第 1 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=1) |
| PIDIM | PIM + DIM (PIDIM) | 组合对照：PIM 与 DIM 叠加（§4.1 明确给出） | [§4.1，PDF 第 3 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=3) |
| TIDIM | TIM + DIM (TIDIM) | 组合对照：TIM 与 DIM 叠加（§4.1） | [§4.1，PDF 第 3 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=3) |
| PITIDIM | PIM + TIM + DIM (PITIDIM) | 组合对照：PIM、TIM、DIM 三者叠加（§4.1） | [§4.1，PDF 第 3 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=3) |
| PITIM | PIM + TIM (PITIM) | 原文未单列定义，按命名与 PITIDIM 并列关系记为 PIM+TIM；引用时注明展开系按命名推断 | [Table 2、§4.2，PDF 第 6 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=6) |
| VIM | VIM | 对照方法，出自 Wang and He 2021；原文未展开缩写，按原写法记录，不补全称 | [§4.1，PDF 第 3 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=3) |
| FDA | Feature Disruptive Attack (FDA) | 对照方法，出自 Ganeshan et al. 2019 ICCV；正式展开见参考文献标题 | [References，PDF 第 7 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=7) |
| NRDM | NRDM | 对照方法，出自 Naseer et al. 2018；原文未展开缩写，按原写法记录 | [§4.1，PDF 第 3 页](papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=3) |
| ILPD | Intermediate-level Perturbation Decay (ILPD) | 首次出现写全称，后文只写 ILPD；不写「ILPD 攻击」当作通用名词；对照 ILA/NAA/ILA++ 为两阶段 guide 投影法 | [Abstract，PDF 第 1 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=1) |
| ILA | Intermediate-Level Attack (ILA) | 对照方法，出自 Huang et al. 2019 [20]；原文未给缩写展开，按引文标题记录；§3.1 复述其式(2) 投影目标 | [§3.1，PDF 第 3 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=3) |
| ILA++ | ILA++ | 对照方法，原文合并标注 [26,16] 的改进版；未给全称展开，照写 ILA++，不补全称；实验采用官方实现并给梯度加 σ=0.05 噪声 | [§4.2，PDF 第 6 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=6)；[§5.1，PDF 第 7 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=7) |
| LinBP | LinBP | 对照方法，出自 Guo et al. [15]（backpropagating linearly in later layers）；原文未给缩写展开，照写 LinBP | [§4.2，PDF 第 6 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=6)；[References，PDF 第 7 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=7) |
| TAIG-R | TAIG-R | 对照方法，出自 Huang and Kong [21]（integrated gradients）；原文只写 TAIG-R，未给简称展开，照写 | [§5.2 与 Table 1，PDF 第 7 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=7) |
| NRP | NRP | 防御/净化方法，出自 Naseer et al. [33]；原文未给缩写展开，照写 NRP | [§5.2，PDF 第 8 页](papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=8) |
| ATA | Attention-guided Transfer Attack | 注意力引导迁移攻击；首次出现写全称，后文只写 ATA；与 MFAA 的注意力构造不同，不互称 | [ATA，PDF 第 5 页](papers/boosting-transferability-via-attention/paper.pdf#page=5) |
| TAP | Transferable Adversarial Perturbation | 两个正则项的迁移攻击基线；ATA 只用一个正则项、作者声称更优 | [ATA，PDF 第 6 页](papers/boosting-transferability-via-attention/paper.pdf#page=6) |
| TI | Translation-Invariant attack | 平移不变攻击；TI+ATA 是把梯度卷积，与 TAP+ATA 的加正则项不是一回事 | [ATA，PDF 第 8 页](papers/boosting-transferability-via-attention/paper.pdf#page=8) |
| TRAP | Transferable and Robust Adversarial Perturbation Generation | DGM 与 AIM 组合的完整方法；首次出现写全称 | [§3，PDF 第 3 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=3) |
| DGM | Dynamically Guided Mechanism | 中间层动态更新方向引导；TRAP 主归属依据 | [§3.1，PDF 第 3 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=3) |
| AIM | Affine-Invariant Perturbation Enhancement Mechanism | 输入侧多形式仿射变换增广；不要与 AI-MI-FGSM 混为一谈 | [§3.2，PDF 第 4 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=4) |
| DG-ILA | Dynamically Guided ILA | 把 DGM 套在 ILA 上的变体；同类还有 DG-ILA++ | [§4.2 Table 1，PDF 第 6 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=6) |
| AI-MI-FGSM | Affine-Invariant MI-FGSM | 把 AIM 套在 MI-FGSM 上的变体；单形式后缀 A1–A4 对应平移、旋转、缩放、剪切 | [§4.3 Table 2，PDF 第 7 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=7) |
| EOT | Expectation Over Transformation | Athalye 等提出的鲁棒对抗样本输入增广框架；本篇指出其只用单形式变换 | [§2，PDF 第 3 页](papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=3) |

见[收录判据与登记命令](../glossary.md#收录判据)。
