---
type: Glossary
title: 方向术语 · Input transformation-based
description: 解释输入变换、变换分布和变换次数，区分优化过程与固定预处理。
generated:
  by: workbuddy/agent
  at: 2026-12-20T18:35:21+08:00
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
| 变换次数 | number of transformations, N | "采样数" | [Algorithm 1，PDF 第 5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=5)；本篇 N=20 是每步风格化/混合图数量，须与 T 一并计入（另有 N 次 ST 生成前向） |
| 局部不变性 | local invariance | 平移不变性（TIM 的 translation invariance 指模型对整图平移的鲁棒；SIA 的 invariant 是结构不变，指各块锚点的相对关系不被块级变换破坏，也不是平移；本文指扰动平移后仍骗过代理模型的比例，是可测指标） | [原文](papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md) |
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
| 掺混操作 | admix operation | 混合操作（admix 特指主从式、小比例掺入且不混标签；mixup 才是等权插值混标签） | [Method §3.2 式(2)，PDF 第 4 页](papers/admix-enhancing-transferability-adversarial-attacks/paper.pdf#page=4) |
| 掺混图像 | admixed image | 混合图像（原文 mixed image 指 mixup 的产物，admixed image 专指 admix 产物，Figure 1 两者分开标注） | [Method §3.2 式(2) 与 Figure 1，PDF 第 4 页](papers/admix-enhancing-transferability-adversarial-attacks/paper.pdf#page=4) |
| 掺混强度 | admixed strength, η | 混合系数 λ（λ 是 mixup 的等权插值系数，η 是 admix 中从图相对主图的比例，η′/γ） | [§4.6 与 Figure 3，PDF 第 7-8 页](papers/admix-enhancing-transferability-adversarial-attacks/paper.pdf#page=7) |
| 采样图像数 | number of sampled images, m2 | 副本数 m（m 是 SIM 的尺度副本数；m2 是 Admix 从其他类别采样的图像数，m1 才是掺混副本数） | [§3.2 式(3)、§4.6 图 2，PDF 第 4、7 页](papers/admix-enhancing-transferability-adversarial-attacks/paper.pdf#page=4) |
| 输入多样性 | input diversity / 输入多样性 | 输入多样化（把方法名改成动词，与原文 DI2-FGSM 的叫法脱节） | [§3.3，PDF 第 3 页](papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=3) |
| 变换概率 | transformation probability p / 变换概率 | 变换比例（p 是「以多大概率施加变换」，不是变换幅度） | [§3.3 式 (6)，PDF 第 4 页](papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=4) |
| 随机缩放与填充 | random resizing and padding / 随机缩放与填充 | 随机裁剪（DIM 先缩放到 [299,330) 再补零到 330，不裁掉内容，与裁剪是两回事） | [§3.3 与脚注 1，PDF 第 3 页](papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=3) |
| 难样本 | hard examples / 难样本 | 难例（训练侧的说法；本文的 hard example 特指变换后不再能骗过模型的样本，与对抗样本不是一回事） | [§1，PDF 第 2 页](papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=2) |
| 假设空间 | hypothesis space / 假设空间 | 模型空间（H 的元素是函数 h:x→z，不是权重的空间） | [§3.2，PDF 第 3 页](papers/augmentation-in-hypothesis-space/paper.pdf#page=3) |
| 模型增广 | model augmentation / 模型增广 | 模型扩增（原文是采样代理的邻居，不是把模型数量扩增） | [§3.1 与 §3.3，PDF 第 3–4 页](papers/augmentation-in-hypothesis-space/paper.pdf#page=3) |
| 变换算子 | input transformation operator / 变换算子 | 变换组合（op1∘op2 是函数复合，不是把两种变换并列使用） | [§3.3 式 (5)，PDF 第 4 页](papers/augmentation-in-hypothesis-space/paper.pdf#page=4) |
| 算子采样 | operator sampling / 算子采样 | 算子搜索（这里是按阶分层随机采样，不是搜索） | [§3.3 式 (6)，PDF 第 4 页](papers/augmentation-in-hypothesis-space/paper.pdf#page=4) |
| 扰动采样 | perturbation sampling / 扰动采样 | 噪声注入（δ 是加在输入前的有界扰动，不是噪声注入攻击） | [§3.4 式 (7)，PDF 第 4 页](papers/augmentation-in-hypothesis-space/paper.pdf#page=4) |
| 图像结构 | structure of image / 图像结构 | 语义结构 | [Definition 1，PDF 第 4 页](papers/structure-invariant-transformation/paper.pdf#page=4)；原文把它限定为各块锚点之间的相对关系，不是任意语义关系 |
| 锚点 | anchor point / 锚点 | 中心点 | [Definition 1，PDF 第 4 页](papers/structure-invariant-transformation/paper.pdf#page=4)；特指图像块的中心，写「中心点」会被读成图像中心 |
| 分块数 | splitting number, s / 分块数 | 块数 | [§4.1，PDF 第 5 页](papers/structure-invariant-transformation/paper.pdf#page=5)；s 是每边的分割数，实际块数是 s×s，s=3 时是 9 块，写成「块数」会把 3 读成总块数 |
| 变换图集合 | set of transformed images, X / 变换图集合 | 变换集 | [Algorithm 1 第 3 行，PDF 第 4 页](papers/structure-invariant-transformation/paper.pdf#page=4)；X 是 N 张 SIT 图的集合，用于求平均梯度，「变换集」易读成变换种类的集合 |
| 谱显著图 | spectrum saliency map, S_φ / 谱显著图 | 频域注意力图 | [式 (4)，PDF 第 6 页](papers/frequency-domain-model-augmentation/paper.pdf#page=6)；它是损失对频谱的梯度 ∂J/∂D(x)，用来区分模型，不是注意力可视化 |
| 谱变换 | spectrum transformation, T(·) / 谱变换 | 频域扰动 | [式 (5)(6)，PDF 第 7 页](papers/frequency-domain-model-augmentation/paper.pdf#page=7)；T 是「频域加性噪声 ξ + 逐元素乘性增益 M」的复合，用来造代理邻居，不是给图像加攻击扰动 |
| 平移不变性 | translation invariance / 平移不变性 | 平移鲁棒 | [§3.2.1，PDF 第 4 页](papers/translation-invariant-attack/paper.pdf#page=4)；指 CNN 在 k≤10 小位移内近似成立的模型性质，是 TIM 把多平移压成一次梯度的依据，不是攻击自身的性质 |
| 平移集 | set of translated images / 平移集 | 平移副本 | [式 (7)，PDF 第 4 页](papers/translation-invariant-attack/paper.pdf#page=4)；T_ij 沿两维各移 i,j 像素、i,j∈{−k..k}，共 (2k+1)² 张；「副本」易与 SIM 的尺度副本混淆 |
| 最大平移量 | maximal number of pixels to shift, k / 最大平移量 | 核长 | [§3.2 与 §3.2.2，PDF 第 4–5 页](papers/translation-invariant-attack/paper.pdf#page=4)；k 是单维像素位移上限，核长是 2k+1。文中核长取 15×15 即 k=7，混写会把 15 当成 k |
| 核卷积 | convolving the gradient with a kernel / 核卷积 | 梯度平滑 | [式 (12)(13)，PDF 第 5 页](papers/translation-invariant-attack/paper.pdf#page=5)；卷积是式 (8) 近似后的实现方式，把「对 (2k+1)² 张平移图求梯度」换成「一次梯度 + 一次卷积」，不是事后平滑技巧 |
| 分段高斯金字塔 | segmented Gaussian pyramid (SGP) | 分块高斯金字塔 | [§3.2，PDF 第 5 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=5)；segmented 指每层产出三种分辨率，不是把图像分块 |
| 金字塔层数 | number of pyramid layers (m) | 尺度数 | [§3.2，PDF 第 6 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=6)；m=3 时共 3m−2=7 个样本 |
| 多尺度样本 | multi-scale examples | 多尺度图像 | [§3.2，PDF 第 5 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=5)；含原图与 3(m−1) 个增强样本 |
| 行列采样 | row&column sampling | 降采样 | [§3.2 式 (3)，PDF 第 6 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=6)；只采奇数行与奇数列，边长各减半 |
| 单行采样 | row-only sampling | 纵向缩放 | [§3.2 式 (3)，PDF 第 6 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=6)；高度减半、宽度不变，会改变长宽比 |
| 单列采样 | column-only sampling | 横向缩放 | [§3.2 式 (3)，PDF 第 6 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=6)；宽度减半、高度不变，会改变长宽比 |
| 复合梯度 | composite gradient | 平均梯度 | [§3.3 式 (4)，PDF 第 6 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=6)；3m−2 个样本梯度的算术平均 |
| 高斯金字塔 | Gaussian pyramid | 高斯降采样 | [§3.2，PDF 第 5 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=5)；传统金字塔每层一张，本篇每层三张 |
| 风格迁移网络 | style transfer network (ST) | 风格转换网络 | [§3.3，PDF 第 4–5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=4) |
| 任意风格迁移 | arbitrary style transfer | 任意风格转换 | [Abstract，PDF 第 1 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=1) |
| 风格嵌入 | style embedding (z) | 风格向量 | [§3.3 式 (4)–(5)，PDF 第 5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=5) |
| 风格化图像 | stylized image | 风格图 | [§3.3 式 (5)，PDF 第 5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=5) |
| 混合比例 | mixing ratio, γ | 掺混强度（Admix 的 η 是另一个量） | [§3.3 式 (7) 与 Algorithm 1，PDF 第 5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=5) |
| 噪声上界 | noise upper bound, β | 噪声大小 | [§3.3，PDF 第 5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=5) |
| 领域偏差 | domain bias | 域偏移 | [§1，PDF 第 2 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=2) |
| 领域泛化 | domain generalization | 域泛化 | [§2.2，PDF 第 3 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=3)；[§3.2，PDF 第 4 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=4) |
| 语义一致性 | semantic consistency | 语义相似度 | [§3.3，PDF 第 5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=5) |
| 随机噪声 | random noise, r | 随机扰动 | [§3.3 式 (7) 与 Algorithm 1，PDF 第 5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=5) |
| 迁移性促进先验 | transferability-promoting prior | 可迁移先验；促进迁移的先验分布 | [§3.2 Def. 3.1–3.2，PDF 第 5–6 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=5) |
| 像素级删除先验 | pixel-level removal prior | 像素删除；逐像素掩码 | [§3.3，PDF 第 6 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=6) |
| 区域软删除先验 | region-based soft removal prior | 区域擦除；软掩码 | [§3.4，PDF 第 6–7 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=6) |
| 自适应动态加权 | adaptive dynamic weighting strategy | 动态权重；置信度加权 | [§3.5 式 (12)，PDF 第 7 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=7) |
| 棋盘布局 | chessboard layout | 网格划分（本篇特指 14×14 非重叠方格，每步随机软删一格） | [§3.4 与 §4.1，PDF 第 6、8 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=6) |
| 跨模型特征 | cross-model features | 共享特征（本篇定义为多种 DNN 都会学到的特征，与模型特有特征相对） | [§3.2，PDF 第 5 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=5) |
| 模型特有特征 | model-specific features | 私有特征 | [§3.2，PDF 第 5 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=5) |
| 反常度 | oddness (score) | 异常度（本篇特指 14×14 分区扰动和的标准差，越低表示扰动越均衡） | [§4.4，PDF 第 10–11 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=10) |
| 模型特定判别区域 | model-specific discriminative regions / 模型特定判别区域 | 模型特有判别区（与 BayAtk 的模型特有特征相区分：这里指图像上各模型关注不同的区域，是 LPM 要剪掉的对象） | [Abstract 与 §1，PDF 第 1 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=1)；[§3.D，PDF 第 5 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=5) |
| 模型通用判别区域 | model-generic discriminative regions / 模型通用判别区域 | 共享判别区 | [§1，PDF 第 1 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=1) |
| 判别区域 | discriminative regions / 判别区域 | — | [§1，PDF 第 1 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=1)；原文用 smoothgrad 可视化，梯度与判别区域直接相关 |
| 补丁大小 | patch size, ps / 补丁大小 | 块大小（本文 patch 是掩码的基本单元，默认 ps=32） | [§3.B，PDF 第 4 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=4)；[§4.1，PDF 第 6 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=6) |
| 丢弃率 | zeros' rate, r / 丢弃率 | 置零比例（可同义，但原文记号 r 指掩码中 0 的占比，默认 0.1） | [Algorithm 1，PDF 第 4 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=4)；[§4.1，PDF 第 6 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=6) |
| 模拟模型 | simulated model / 模拟模型 | 代理模型（代理是攻击白盒 f，模拟模型 s 是为掩码学习提供反馈的一组不同源模型，两者不是一回事） | [§3.B，PDF 第 4 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=4)；默认 ResNet-50+VGG-16+DenseNet-161 集成 |
| 掩码数 | number of masks / 掩码数 | 采样数（这里是一张图学到的掩码个数，默认 12，多掩码取交集） | [§3.B，PDF 第 4 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=4)；[§4.B，PDF 第 6 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=6) |
| 聚类系数 | clustering coefficient / 聚类系数 | 显著度（聚类系数量化显著性图节点成团程度，本篇用来佐证掩码后注意力更集中） | [§5.B 式 (10)，PDF 第 8–9 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=8)；[Table VII，PDF 第 9 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=9) |
| 引导反馈 | feedback, ϕ / 引导反馈 | — | [§3.B 式 (5)，PDF 第 4 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=4)；多个模拟模型交叉熵的均值加方差，用于筛选掩码个体 |
| 尺度下界 | scale lower bound, L / 尺度下界 | 缩放最小值（原文记号 L，默认 0.1，与 SGP 的 pyramid layer 无关） | [§4.2 式(6)，PDF 第 4 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=4)；[§5.2.1 图 4，PDF 第 6 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=6) |
| 尺度上界 | scale upper bound, H / 尺度上界 | 缩放最大值（原文记号 H，默认 0.75；H=1 退化为含原始尺度、作者称会过拟合） | [§4.2 式(6)，PDF 第 4 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=4)；[§5.2.1 图 5，PDF 第 6 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=6) |
| 均匀尺度副本 | uniform scale copies / 均匀尺度副本 | 尺度副本（SIM 的 x/2^i 是指数衰减副本；USM 的在 [L,H] 等距，二者机制不同） | [§4.2 式(7)，PDF 第 4 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=4) |
| 混合掩码 | mix mask, M_mix / 混合掩码 | 掺混图像（Admix 是线性相加图像；MM 是由异类图构造掩码后逐元素乘回源图，两者不是一回事） | [§4.3 式(8–9)，PDF 第 5 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=5) |
| 混合范围 | mix range size, r / 混合范围 | 掺混强度 η（η 是 Admix 从图比例；r 决定 MM 掩码元素落在 [1−r,1+r]，默认 0.5） | [§4.3 式(8)，PDF 第 5 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=5)；[§5.2.2 图 7，PDF 第 8 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=8) |
| 双向变换 | bidirectional transformation / 双向变换 | 单向增广（MM 因掩码在 [1−r,1+r] 而同时含正负方向，Admix 线性相加只往正向加） | [§4.3，PDF 第 5 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=5) |
| 增强路径 | augmentation path / 增强路径 | 插值路径 | [§3.2，PDF 第 4 页](papers/path-augmented-method-pam/paper.pdf#page=4)；从目标图到一条纯色基线的线性插值路径，SIM/Admix 只有到原点一条 |
| 基线图像 | baseline image / 基线图像 | 基线模型（baseline 在这里指增强路径的终点纯色图 x₀，不是对比的基线方法或代理模型） | [§3.3.1，PDF 第 4–5 页](papers/path-augmented-method-pam/paper.pdf#page=4)；SIM 的基线是原点，PAM 从 27 个纯色图中选 |
| 纯色图像 | pure color image / 纯色图像 | 空白图像（原文 pure color image 指各像素 RGB 相同的图，原点是其特例） | [§3.2，PDF 第 4 页](papers/path-augmented-method-pam/paper.pdf#page=4)；归一化空间里原点 0 回原色彩空间后是一张纯色图 |
| 候选增强路径池 | candidate augmentation path pool / 候选增强路径池 | 路径集合（池由 27 条代表路径构成，RGB 每通道取 -1/0/1，3³=27） | [§3.3.1，PDF 第 4–5 页](papers/path-augmented-method-pam/paper.pdf#page=5) |
| 语义比例 | semantic ratio / semantic scaling factor, r / 语义比例 | 语义相似度（语义比例是 SP 输出的路径长度比例 r∈[0,1]，不是两图的相似度量；与 STM 的 semantic consistency 不同） | [§3.3.2，PDF 第 5 页](papers/path-augmented-method-pam/paper.pdf#page=5)；SP 每条路径输出一个 r_j 乘在基线上以截短路径 |
| 开发集 | development set / 开发集 | 测试集（开发集是另采的 1000 张，专用于训 SP 和给 27 条路径排名，与 1000 张测试集分开） | [§4.1，PDF 第 6 页](papers/path-augmented-method-pam/paper.pdf#page=6) |
| 增强路径数 | number of augmentation paths, n / 增强路径数 | 尺度副本数 m（n 是选入梯度的路径条数，默认 8；m 是每条路径的缩放副本数，默认 4；算力 n×m=32） | [§3.3.3，PDF 第 5 页](papers/path-augmented-method-pam/paper.pdf#page=5)；[§4.1，PDF 第 6 页](papers/path-augmented-method-pam/paper.pdf#page=6) |
| 多样性尺度 | diversity scale | 缩放尺度（太泛：这里是 RDIM 的目标边长 S1，不是缩放因子也不是 SIM 的尺度副本数 m） | [§3.2 观察 2，PDF 第 7 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=7)；[Algorithm 1，PDF 第 7 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=7)；[§4.1，PDF 第 9 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=9) |
| 重缩放多样性输入 | resized diverse inputs | 随机缩放（漏了三段式：resize 到 a、pad 到 S1、resize 回 299） | [Algorithm 1，PDF 第 7 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=7)；[§3.3，PDF 第 7 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=7) |
| 区域拟合 | region fitting | 区域训练（fitting 是逐迭代拟合扰动，不是训练；且 RF 是更新规则改动） | [§3.5 式 (11)，PDF 第 8 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=8) |
| 值拟合 | value fitting | 值训练 | [§3.5，PDF 第 8 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=8)；与区域拟合相对，按步长 α 逐像素累加扰动 |
| 梯度条纹 | vertical and horizontal stripes | 伪影（作者把梯度可视化中的黑白条纹当作可被 TIM 利用的结构，不是伪影） | [§3.2 观察 1–2，PDF 第 7 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=7)；[Fig.3，PDF 第 3 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=3) |
| 内部关系 | internal relationship | 相关性（指 DIM 与 TIM 的互补机制关系，不是统计相关） | [§1，PDF 第 4 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=4)；[§4.2，PDF 第 10 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=10) |
| 双混合策略 | dual-blending strategy / 双混合策略 | 双重混合攻击（丢掉 dual 指输入与梯度两路，不是两种变换） | [§III-B，PDF 第 3–4 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=4)；Part I 同时混合输入与梯度两类操作 |
| 随机像素块 | random pixel-block / 随机像素块 | 噪声块（p 是 [0,1] 均匀分布的 RGB 像素块，不是叠加噪声） | [§III-A–B 与 Table II，PDF 第 3–4 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=3)；patch size 默认 1×1 |
| 输入混合 | input blending / 输入混合 | 图像混合（Admix 用其他类别图像；Foolmix 用随机像素块，且仅指双混合的输入一路） | [§III-B 与 Table VII，PDF 第 4、9 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=4)；与梯度混合相对 |
| 梯度混合 | gradient blending / 梯度混合 | 标签混合（混的是真类梯度与随机他类标签的整合梯度，不是只换标签） | [§III-B 式 (4)(5)，PDF 第 4 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=4)；β=1.0 等比例混合 |
| 混合图 | blended image, x′ / 混合图 | 掺混图像（admix 的 admixed image 指主从式掺入他类图产物；此处是原图+随机像素块，且 admix 术语表已有专条） | [§III-B 式 (3)，PDF 第 4 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=4)；x′=δ·x+δ̃·p=δ(x+ζp) |
| 前向方向更新 | forward direction update / 前向方向更新 | 步长更新（改的是每轮起点方向，不是衰减 α） | [§III-C，PDF 第 4–5 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=5)；Part II，每轮按 top-k 算 d 后减去 γ·d·α·M/mean(abs(d)) |
| 全局最短距离方向 | global shortest distance direction, d(x_adv) / 全局最短距离方向 | 最短距离（只记得最短，漏了它是沿方向 d 的更新向量） | [式 (6)–(8)，PDF 第 5 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=5)；借 DeepFool 最短距离但用于远离原类边界 |
| 随机其他类标签 | random other-class label, l∈L / 随机其他类标签 | 随机标签（须说明 l≠y，是从剩余类中抽的他类标签） | [§III-B 式 (4)，PDF 第 4 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=4)；每块 z 个，n×z=3 |
| 同错 | same mistake / 同错 | 共同错误（same mistake 是预测为同一错误类别的计数，不是泛指错误） | [§IV-F 与 Table IX，PDF 第 10–11 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=10)；计数值除以成功攻击全部目标的样本数 |
| 像素块边长 | pixel-block size (原文 patch size) / 像素块边长 | 补丁大小（库内 LPM 的 patch size 是与掩码单元绑定的 32×32；本篇是随机像素块边长 1–16，最终取 1×1） | [§IV-E 图 7–9，PDF 第 8–10 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=10) |
| 嵌入块重排 | embedded patches restructuring, Restructure | patch 打乱（口语；原文用 Restructure 指打散整条 patch 序列再随机组合） | [§3 式 (3)(4)，PDF 第 3 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=3) |
| 注意力连接 | patches connection (in self-attention) | 注意力关联（原文指注意力图 A 中每个位置代表两个 patch 之间的连接） | [§3 式 (1)(2)，PDF 第 2–3 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=2) |
| 概率阈值 | probability threshold P | 重排概率（P 是判定 p_l≤P 是否重排的阈值，逐模型手挑，不是每层的重排概率本身） | [§3 与 §4.1，PDF 第 3–4 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=3) |
| 兴趣区 | region of interest | 关注区域（原文指 ViT 注意力聚焦的图像区域，用 gradcam 可视化） | [§4.4 与 Fig.4，PDF 第 5–6 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=5) |
| 全局 patch | global patches | 全局块（原文指整幅图的 patch 序列，与少数局部 patch 相对；重排把全局 patch 纳入注意力连接） | [§1 与 §3，PDF 第 2–3 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=2) |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| SID | Spatial Invariance Diversity (SID) | 不写「多位置攻击」——那只说位置，漏了多尺度与融合 | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| SIA | Structure Invariant Attack (SIA) | 首次出现写全称。配置必须带 s 与 N——算力是 T×N=10×20=200，与 SSA、BSR 同量级，不写 N 就会被当成 10 次反传的方法去和 DIM 比。不要写成「结构不变性攻击」——invariant 修饰的是变换对图像结构的保持，不是模型对某变换不变 | [§3.2 与 Algorithm 1，PDF 第 4 页](papers/structure-invariant-transformation/paper.pdf#page=4)；库内 SID、LI-Boost 均以它为 N=20 的基线 |
| SSA | Spectrum Simulation Attack (SSA) | 首次出现写全称。不要写成「频谱攻击」——spectrum simulation 指在频域模拟多样的代理模型（模型增广），不是对频谱本身做攻击。配置必须带 N：算力是 T×N=10×20=200 | [Abstract，PDF 第 1 页](papers/frequency-domain-model-augmentation/paper.pdf#page=1)；[Algorithm 1，PDF 第 8 页](papers/frequency-domain-model-augmentation/paper.pdf#page=8) |
| BSR | Block Shuffle and Rotation (BSR) | 首次出现写全称；不要写成「块打乱攻击」——漏了 rotation，shuffle 是打乱重拼、rotation 是逐块旋转，两者缺一不可 | [原文](papers/block-shuffle-and-rotation/index.md)；库内 CWT、FRO 均以它为最强基线 |
| LI-Boost | Local Invariance Boosting approach（LI-Boost） | 它不改更新规则，是插件；写「在 X 之上加 LI-Boost」，不写「局部不变性攻击」 | [原文](papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md) |
| OptiEncode | OptiEncode（输入侧扰动编码策略） | Grad-CAM 共识区 ∩ Sobel 高频区增强 + 丢弃非关键 patch；机制上正交可叠加于 SE/PNA/FPR；首次出现写全称 | [Method §3.3，PDF 第 6 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=6) |
| PIA | Perspective-Invariant Attack (PIA) | 视角不变攻击；首次出现写全称，它只是单一透视变换，不写「PIA 组合攻击」 | [Method §III-C.4，PDF 第 6 页](papers/perspective-invariant-attack/paper.pdf#page=6) |
| PIA-Mix | PIA with Complementary Transformation Pool (PIA-Mix) | PIA 的组池扩展；默认 PIA+SID 概率 (0.5,0.5)，写全配置时不省略概率 | [Method §III-C.5，PDF 第 6 页](papers/perspective-invariant-attack/paper.pdf#page=6) |
| TPS | Thin-Plate Spline (TPS) | 薄板样条，非刚性变换对照；不要与透视变换混为一谈 | [§V-D，PDF 第 12 页](papers/perspective-invariant-attack/paper.pdf#page=12) |
| CWT | Component-Wise Transformation (CWT) | 分块变换攻击；首次出现写全称，不要写成「组件变换」——原文 component-wise 指图像的块，不是模型组件 | [Abstract，PDF 第 1 页](papers/component-wise-transformation/paper.pdf#page=1) |
| US-MM | Uniform Scale and Mix Mask Method (US-MM) | 首次出现写全称。本库已收录其原论文（Wang 等，arXiv:2311.12051v1）：US 均匀采样尺度、MM 乘法掩码混合。作为基线引用时保留缩写即可；配置须带 m_us=5、m_mix=3、L=0.1、H=0.75、r=0.5 | [原论文题目/摘要，PDF 第 1 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=1)；[Related Work §2.1，PDF 第 2 页](papers/component-wise-transformation/paper.pdf#page=2) |
| MaskBlock | MaskBlock | 块级掩码基线；与 CWT 同为分块类，但用遮挡而非插值，是「丢信息」那一侧的对照 | [§4.1，PDF 第 5 页](papers/component-wise-transformation/paper.pdf#page=5) |
| Admix | Admix | 掺混攻击；首次出现写方法来源（Wang 等，ICCV 2021），不要写成「混合攻击」或「混合图像攻击」——mixup 才是那类。Admix-TI-DIM 指叠加 TIM+DIM 的版本，写全配置时不省略 TI-DIM | [Abstract，PDF 第 1 页](papers/admix-enhancing-transferability-adversarial-attacks/paper.pdf#page=1)；[Related Work §2.1，PDF 第 2 页](papers/component-wise-transformation/paper.pdf#page=2) |
| FRO | Frontend Response-Oriented input transformation (FRO) | 首次出现写全称；不要写成「块拉伸-收缩攻击」——那是 v1 标题的方法名，v2 已加 Projection Operator 并改以前端响应框架命名 | [Abstract，PDF 第 1 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=1)；v1 标题见 P-0005 |
| T-FRDM | transformation-induced frontend response dissimilarity matrix (T-FRDM) | 首次出现写全称；不要写成「特征相似度矩阵」 | [§3.6 式 (30)，PDF 第 10 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=10) |
| Local Scaling Operator | Local Scaling Operator (LS) | 缩写 LS；原文是 Scaling 不是 Scale，不要写成 Local Scale Operator | [§3.4.1，PDF 第 7 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=7) |
| Projection Operator | Projection Operator (Proj) | 缩写 Proj；与 PIA 的透视变换都是射影类，但参数化不同（共享倾角/轴角/焦距 vs 独立扰动四角），不要混写 | [§3.4.2，PDF 第 8 页](papers/frontend-response-oriented-input-transformation/paper.pdf#page=8) |
| Mixup_wlm / Admix_lm | Mixup without label mixing / Admix with label mixing | §4.7 判别实验的两个变体：Mixup_wlm 是不混标签的 mixup，Admix_lm 是混标签的 admix；下标 wlm/lm 不能丢，否则与标准 Mixup/Admix 混淆 | [§4.7 与 Figure 4，PDF 第 7-8 页](papers/admix-enhancing-transferability-adversarial-attacks/paper.pdf#page=7) |
| DI2-FGSM | Diverse Inputs Iterative Fast Gradient Sign Method (DI2-FGSM) | 本文提出的方法，是 DI 系列的源头；首次出现写全称。不要写成 DI-FGSM 之外的拼法，也不要只说「DIM」——DIM 常指整套攻击，DI2-FGSM 特指 I-FGSM 版本 | [§3.3，PDF 第 3 页](papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=3) |
| M-DI2-FGSM | Momentum Diverse Inputs Iterative Fast Gradient Sign Method (M-DI2-FGSM) | DI2-FGSM 叠加动量项；μ=0 退化为 DI2-FGSM，p=0 退化为 MI-FGSM，写全配置时不省略这两个退化条件 | [§3.3 式 (7)，PDF 第 4 页](papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=4) |
| OPS | Operator-Perturbation-based Stochastic optimization (OPS) | 首次出现写全称。必须带配置写成 OPS(T,N_p,N_e)——算力是 T·(N_p·N_e+1)，不写配置就没法比；OPS_img / OPS_pc 分别指图像版与点云版，只差基本算子集 P_b | [§3.5 与 Algorithm 1，PDF 第 5 页](papers/augmentation-in-hypothesis-space/paper.pdf#page=5) |
| 3DTAB | 3D Transfer Attack Benchmark (3DTAB) | 作者自建的点云迁移攻击基准；正文只说「我们构建了」，未给公开链接，引用时不要写成「已有基准」 | [§4.1，PDF 第 5 页](papers/augmentation-in-hypothesis-space/paper.pdf#page=5) |
| SIT | Structure Invariant Transformation (SIT) | 首次出现写全称；不要写成「结构不变攻击」——SIT 是变换，SIA 是用 SIT 的攻击，两者不可互换 | [§3.2，PDF 第 4 页](papers/structure-invariant-transformation/paper.pdf#page=4) |
| S2I-FGSM | Spectrum Simulation Iterative Fast Gradient Sign Method (S2I-FGSM) | 首次出现写全称。配置必须带 N——算力是 T×N=10×20=200，与 VT、Admix 同量级，是 MI/DI/FI 的 20 倍；不写 N 就会被当成 10 次反传的方法去比 | [Algorithm 1，PDF 第 8 页](papers/frequency-domain-model-augmentation/paper.pdf#page=8) |
| TI-FGSM | Translation-Invariant Fast Gradient Sign Method (TI-FGSM) | 首次出现写全称；它是把 TIM 挂到 FGSM 上的结果，不是另一个独立方法。写「TI-FGSM」而不是「TIM-FGSM」 | [§3.2.3，PDF 第 5 页](papers/translation-invariant-attack/paper.pdf#page=5) |
| TI-DIM | Translation-Invariant Diverse Inputs Method (TI-DIM) | 本篇最强配置（TIM + DIM）。引用「82%」时必须写「四模型等权集成」，单代理最高只有 66.2；TI-DIM 的算力与 DIM 相同（BP=10），不需要折算 | [表 4–5，PDF 第 8 页](papers/translation-invariant-attack/paper.pdf#page=8) |
| SGP | Segmented Gaussian Pyramid | 论文 §4.1、§4.2 有三处误写成 SPG，同一方法；本库统一写 SGP。 | [§3.2，PDF 第 5 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=5) |
| STDM | SI-TI-DM | 库里已有条目，此处补本篇出处；表 2 的组合基线。 | [§4.1，PDF 第 7 页](papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=7) |
| STM | Style Transfer Method (STM) | 首次出现写全称 Style Transfer Method (STM)，后文只写 STM；不写成「风格迁移攻击」；配置须带 N=20（每步风格化/混合图数）与 T=10 | [Abstract，PDF 第 1 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=1)；[Algorithm 1，PDF 第 5 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=5) |
| S2IM | S2I-FGSM（库内统一名） | STM 原文写 S²IM（S2IM），与方向表 S2I-FGSM 同指 Long 等 ECCV 2022（参考文献 [26]）；引用表 1–4 可保留 S²IM，跨论文统一写 S2I-FGSM；配置 N=20 | [§3.1 式 (2)，PDF 第 3 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=3)；[表 1，PDF 第 6 页](papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=6) |
| BayAtk | BayAtk | 原文直接以 BayAtk 命名、未展开全称；首次出现写 BayAtk，不补造「贝叶斯攻击」全称。配置须带 Q=20、棋盘 14×14、软删一格 | [Algorithm 1，PDF 第 4 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=4) |
| PI | PI（Gao 等，特征空间定向攻击） | 本篇 PI 指 Gao et al. 的特征空间攻击（参考文献 [11]），不是本方向 DI 系列里的某个变体；首次出现须点明是特征攻击，避免与 PIA（透视不变攻击）混淆 | [§2.1，PDF 第 3 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=3) |
| MLE | maximum likelihood estimation (MLE) | 首次出现写全称 maximum likelihood estimation (MLE)；本篇用它指常数先验下的迁移攻击，不写「极大似然攻击」 | [§1，PDF 第 2 页](papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=2) |
| LPM | Learnable Patch-wise Mask (LPM) | 首次出现写全称。它是预处理插件，写「在 X 攻击上加 LPM」，不写成独立的「LPM 攻击」。配置须带 T_DE=10、P=40、T_m=10、ps=32、掩码数=12 | [§1，PDF 第 2 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=2)；[Algorithm 1，PDF 第 4 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=4) |
| DE | differential evolution (DE) | 首次出现写全称 differential evolution (DE)，不写成「差分进化算法」以外的自造译名；DE 用于搜索掩码，不是梯度更新 | [§3.C，PDF 第 4–5 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=4) |
| DTS | DTS = TI + DI + SI 的组合 | DTS 指 TI-FGSM+DI-FGSM+SI-FGSM 三者组合，不是独立方法；写全配置时保留 DTS 后缀，如 MI-FGSM-DTS | [§4.E，PDF 第 7 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=7)；[Table IV，PDF 第 8 页](papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=8) |
| US | Uniform Scale (US) | 首次出现写全称。US 是 US-MM 的尺度部分，替换 SIM 用；写「US 组件」不写成独立攻击。配置须带 L=0.1、H=0.75、m_us=5 | [§1 贡献点，PDF 第 2 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=2)；[§4.2，PDF 第 4 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=4) |
| USM | Uniform Scale Method (USM) | USM 是 US 作为独立方法时的全称（消融里 r=0 的退化版本）；US 是组件简称，USM 是方法名，二者同指尺度部分但语境不同 | [§4.2，PDF 第 4 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=4)；[§5.2.1，PDF 第 6 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=6) |
| MM | Mix Mask (MM) | 首次出现写全称。MM 是 US-MM 的掩码混合部分，可单独嵌进其它攻击（如 SIM-MM）；写「MM 组件」不写成独立攻击。配置须带 r=0.5、m_mix=3 | [§1 贡献点，PDF 第 2 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=2)；[§4.3，PDF 第 5 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=5) |
| SIM-MM | SIM + Mix Mask (SIM-MM) | 消融对照变体：用 SIM 的指数尺度 + MM 掩码隔离 US 的作用；不要写成 US-MM（后者是均匀尺度+掩码） | [§5.2.2 图 8，PDF 第 8 页](papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=8) |
| PAM | Path-Augmented Method (PAM) | 首次出现写全称。PAM 是攻击方法名，配置必须带 n=8、m=4、27 条候选路径，算力 n×m=32；与 SIM/Admix 比较时须说明「同称同复杂度但 Admix 用 8 副本，折算未明」 | [§1，PDF 第 2 页](papers/path-augmented-method-pam/paper.pdf#page=2)；[§3.3，PDF 第 5 页](papers/path-augmented-method-pam/paper.pdf#page=5) |
| SP | Semantics Predictor (SP) | 首次出现写全称。SP 是轻量 5 层网络（2 Conv+2 AvgPool+1 FC），输出每条路径的语义比例 r；不要写成「语义检测器」或「语义模型」。SIM+SP 指给 SIM 加上语义约束的消融变体 | [§3.3.2，PDF 第 5 页](papers/path-augmented-method-pam/paper.pdf#page=5)；[§4.3 Table 4，PDF 第 8 页](papers/path-augmented-method-pam/paper.pdf#page=8) |
| DT | DT = DIM + TIM 的组合扩展 | DT 指给攻击叠加 DIM 与 TIM 两种输入变换（如 PAM-DT、Admix-DT），不是独立方法；注意与 DTS（TI+DI+SI）区分——DT 只含 DIM+TIM 两项，无 SI | [§4.1，PDF 第 6 页](papers/path-augmented-method-pam/paper.pdf#page=6)；[Table 2，PDF 第 7 页](papers/path-augmented-method-pam/paper.pdf#page=7) |
| RDIM | Resized-Diverse-Inputs Method (RDIM) | 首次出现写全称。相对 DIM 三点改动：去掉变换概率 p（每步必变换）、放大多样性尺度 S1、每次把变换图 resize 回原尺寸 299。配置须带 S=299 与 S1（单尺度正文未报，官方代码 500）；每步 1 次前向 | [§3.3 与 Algorithm 1，PDF 第 7 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=7) |
| DEM | Diversity-Ensemble Method (DEM) | 首次出现写全称。DEM 是 RDIM 的多尺度版，对 K 个多样性尺度融合 logits；K=5、尺度 [340,380,420,460,500]、代码等权 1/5（正文未报 ω_k）。每步 5 次前向，引用必须带「5 尺度/5 次前向」 | [§3.4 式 (10)，PDF 第 8 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=8)；[§4.1，PDF 第 9 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=9) |
| RF | Region Fitting (RF) | 首次出现写全称。RF 是更新规则改动不是输入变换：式 (11) 把步长 α 换成 ε，每步 Clip_ε；不加前向。与 TI-RDIM / DE-TIM 组合写 RF-TI-RDIM / RF-DE-TIM | [§3.5 式 (11)，PDF 第 8 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=8) |
| RF-DE-TIM | Region Fitting + RDIM + DEM + TIM + MI-FGSM (RF-DE-TIM) | 论文最强组合：四模型等权集成源下六防御均值 93.02%。Algorithm 2 第 8 行写 Eq. (6)（Nesterov 式）但正文称 MI-FGSM，引用按 MI-FGSM 并注原文不一致；配置含 DEM 5 尺度 | [Algorithm 2，PDF 第 9 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=9)；[Table 7，PDF 第 14 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=14) |
| DE-TIM | RDIM + DEM + TIM + MI-FGSM (DE-TIM) | 与 SI-TIM（SIM+DIM+TIM+MI-FGSM）对照时同时换了 RDIM↔DIM 与 DEM↔SIM，不是单因素消融，不能把差值全归给 DEM；单模型四源六防御 24 单元均值 70.67 vs SI-TIM 49.79 | [Table 1，PDF 第 10 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=10)；[Table 4，PDF 第 13 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=13) |
| TI-RDIM | RDIM + TIM + MI-FGSM (TI-RDIM) | 单尺度 RDIM 组合，与 TI-DIM（DIM+TIM+MI-FGSM）构成单变量对照；四源六防御 24 单元均值 58.39 vs 49.70（+8.68） | [Table 2，PDF 第 12 页](papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=12) |
| Foolmix | Foolmix (Dual-Blending and Direction Update Strategy) | 首次出现写方法全称并给来源（Li 等，IEEE TIFS 2024）。两部件：Part I 输入混合+梯度混合，Part II 前向方向更新。配置必须带 m=5、δ_i=1/2^i、ζ=0.2、β=1.0、γ=0.1、k=5、n×z=3、patch_size=1×1；每步梯度 n·m·(1+z)：Foolmix13=20、Foolmix31=30，Admix=15、SIM/SNIM=5、DIM/TIM=1 | [§III 与 Algorithm 1，PDF 第 3–5 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=3)；[§4.1，PDF 第 6 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=6) |
| Foolmix13 / Foolmix31 | Foolmix with n random pixel-blocks each mapped to z random labels (Foolmix_nz) | 下标 13/31 是 n×z 的映射记号，不是版本号：Foolmix13 = 1 个随机像素块对应 3 个随机标签，Foolmix31 = 3 个块各对应 1 个标签；n×z 恒为 3 是对齐 Admix 的总标签数，不代表同梯度数——Foolmix13 每步 20 次、Foolmix31 每步 30 次梯度 | [§IV-B 与 §4.1，PDF 第 6 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=6)；[Fig.4，PDF 第 4 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=4) |
| AFmix | Admix input blending + Foolmix gradient blending and Part II (AFmix) | 诊断用混合体：Admix 的输入混合（其他类别图像）替换掉 Foolmix 随机像素块，其余梯度混合与方向更新沿用 Foolmix。只在 Table VIII 做机制对照，不是独立攻击方法，不要与 Foolmix 混写 | [§IV-E 与 Table VIII，PDF 第 9–10 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=9) |
| Foolmix-TIDIM | Foolmix integrated with TIM and DIM (Foolmix-TIDIM_nz) | Foolmix 叠加 TIM+DIM 的版本；配置仍带 n、z（13 或 31）。Table V 另有四代理等权集成源；单代理指 Inc-v3。与 Admix-TIDIM、ODITIM 同表对照时预算仍不对等（Foolmix n·m·(1+z) + TIM/DIM） | [§IV-C–D 与 Table IV/V，PDF 第 7–8 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=7) |
| ODIM | Object-based Diverse Input Method (ODIM) | Byun 等，CVPR 2022：把对抗图绘制到 3D 物体、随机视角渲染。本文作为最强变换基线之一（p=0.5 与 DIM 相同）；不要写成 ODITIM——ODITIM 是其叠加 TIM 的版本 | [§II-B，PDF 第 3 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=3)；[§4.1，PDF 第 6 页](papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=6) |
| SAPR | Self-Attention Patches Restructure | 首次出现写全称；重排 ViT 注意力层 embedded patches 的输入变换方法；不是改目标函数 | [Abstract 与 §3，PDF 第 1–3 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=1) |
| SE | self-Ensemble (self-ensemble) | 自集成，Naseer 等提出的 ViT 迁移基线，用每层类别标签+共享分类头构造集成；SAPR 的主要 SOTA 对照 | [§2 与 §4.4，PDF 第 2、5 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=2) |
| TR | Token Refine | token 微调模块，需 ImageNet 调参；SAPR 因代价高明确不比较 | [§2 与 §4.4，PDF 第 2、5 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=2) |
| MSA | multi-headed self-attention | 多头自注意力，ViT 注意力层；不要写成多尺度注意力 | [§3，PDF 第 2–3 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=2) |
| MS-SSIM | multi-scale structural similarity | 多尺度结构相似度，Fig.5 图像质量指标；越接近 1 越接近原图 | [§4.4 与 Fig.5，PDF 第 6 页](papers/sapr-self-attention-patches-restructure/paper.pdf#page=6) |

见[收录判据与登记命令](../glossary.md#收录判据)。
