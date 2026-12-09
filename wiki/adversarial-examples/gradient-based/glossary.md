---
type: Glossary
title: 方向术语 · Gradient-based
description: 查阅梯度更新、动量、Nesterov 前瞻、尺度不变性和实验比较的统一英文说法与原文位置。
generated:
  by: workbuddy/agent
  at: 2026-12-09T21:25:31+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Gradient-based

本表收录本方向论文中可复用于写作的术语和搭配。跨方向的统一用词见[对抗样本术语表](../glossary.md)。

两张表分工不同：「术语表」说一个概念该怎么写，「方法名与缩写」说一个方法叫什么。判据是术语列——纯 ASCII 的缩写进后者，含中文的概念留在前者。

`出处` 指向用到该说法的论文，新增或更新条目时定位到章节或 PDF 页。`—` 表示原文出处待补。

| 术语 | 统一叫法 | 用法与易混写法 | 出处 |
|---|---|---|---|
| 梯度估计 | gradient estimate | "梯度"（估计可来自近似模型，与真梯度不等价） | — |
| 更新规则 | update rule | "优化器"（更新规则指方向如何由估计与历史状态算出） | — |
| 动量 | momentum | 描述引入动量时可写 integrate momentum into iterative FGSM | [MI-FGSM §3.1，PDF 第 3 页](papers/boosting-adversarial-attacks-with-momentum/paper.pdf#page=3) · [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| Nesterov 前瞻 | Nesterov lookahead | 描述前瞻更新可用 anticipatory update，描述动作可用 look ahead | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| 尺度不变性 | scale invariance | 形容词写 scale-invariant，描述作者观察可用 scale-invariant property | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) · [NI-FGSM §4.2，PDF 第 6 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=6) |
| L1 归一化 | L1 normalization | 描述操作可写 normalize the gradient by its L1 norm | [MI-FGSM §3.1，PDF 第 4 页](papers/boosting-adversarial-attacks-with-momentum/paper.pdf#page=4) · [NI-FGSM 式（7），PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| Nesterov 加速梯度 | Nesterov accelerated gradient (NAG) | 泛称 momentum 会丢失具体优化方法 | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| 基于梯度的迭代攻击 | iterative gradient-based attack | 保留 iterative 与 gradient-based 两个限定 | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| 累积梯度 | accumulated gradient | 用来指迭代历史状态，单步梯度写 current gradient | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| 衰减因子 | decay factor | 本文用来指动量系数，步长写 step size | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| 稳定更新方向 | stabilize update directions | 明确被稳定的是更新方向 | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| 跳出较差的局部极大值 | escape from poor local maxima | 最大化设定下用 local maxima | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| 保损变换 | loss-preserving transformation | 用来描述标签不变时损失值近似保持的变换 | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| 模型增强 | model augmentation | 本文指从同一模型派生变换后的模型，训练数据扩充写 data augmentation | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| 尺度副本 | scale copy | 复数可写 scale copies of the input image，本文缩放的是像素值 | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| 缩放因子 | scale factor | 本文指像素值的倍率，副本数量写 number of scale copies | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| 在尺度副本上优化对抗扰动 | optimize adversarial perturbations over scale copies | 按语境补 of the input image | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| 避免对白盒模型过拟合 | avoid overfitting to the white-box model | 英文介词统一用 to，按语境保留 may 或 can help | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| 提高对抗样本的迁移性 | improve the transferability of adversarial examples | 描述性质用 transferability，报告特定评测比例时用对应的成功率术语 | [NI-FGSM §1，PDF 第 2 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=2) |
| 生成对抗样本 | generate adversarial examples | 原文也用 craft，叙述同一生成过程时优先沿用 generate | [NI-FGSM §3.1，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| 现有基线攻击 | existing baseline attacks | 比较对象可具体到方法名 | [NI-FGSM §1，PDF 第 2 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=2) |
| 平均损失 | average loss | 平均对象可写 average loss over the evaluated images | [NI-FGSM §4.2，PDF 第 6 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=6) |
| 单模型设定 | single-model setting | 修饰 setting 时 single-model 加连字符 | [NI-FGSM 表 1，PDF 第 8 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=8) |
| 多模型设定 | multi-model setting | 修饰 setting 时 multi-model 加连字符 | [NI-FGSM 表 2，PDF 第 8 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=8) |
| 等权模型集成 | an ensemble of models with equal ensemble weights | equal 修饰权重，模型成员另列 | [NI-FGSM §4.4，PDF 第 7 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=7) |
| 常规训练模型 | normally trained models | 本文与 adversarially trained models 配对使用 | [NI-FGSM §4.4，PDF 第 7 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=7) |
| 对抗训练模型 | adversarially trained models | 具体使用集成对抗训练时补充训练设定 | [NI-FGSM §4.4，PDF 第 7 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=7) |
| 在相同迭代次数下 | with the same number of iterations | 比较迭代次数时使用，只有计算预算也对齐时才可写 under the same computational budget | [NI-FGSM §4.6，PDF 第 9 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=9) |
| 用更少迭代达到相同攻击成功率 | achieve the same attack success rate with fewer iterations | 指匹配成功率后的迭代数比较 | [NI-FGSM §4.6，PDF 第 9 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=9) |
| 梯度一致性 | gradient consistency | — | [GI §3.1，PDF 第 3 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=3) · [GI §3.2，PDF 第 4 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4) |
| 梯度消除 | gradient elimination | 梯度消失 | [GI §3.1，PDF 第 3 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=3) · [GI §3.2，PDF 第 4 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4) |
| 预收敛 | pre-convergence | 预训练 | [GI §3.2，PDF 第 4 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4) · [GI §4.1，PDF 第 5 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=5) |
| 全局搜索因子 | global search factor | — | [GI §3.2，PDF 第 4 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4) · [GI §4.1，PDF 第 5 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=5) |
| 动量初始化 | momentum initialization | — | [GI §3.2，PDF 第 4 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4) |
| 对抗训练 | adversarial training | 本文目标 J̃ = αJ(θ,x,y) + (1−α)J(θ, x+ε sign(∇ₓJ))，全部实验取 α=0.5；与 L1 权重衰减对照 | [FGSM §6，PDF 第 4 页](papers/explaining-and-harnessing-adversarial-examples/paper.pdf#page=4) |
| 线性解释 | linear explanation | 用 wᵀx̃ = wᵀx + wᵀη 说明高维下微小扰动可累积成大的激活变化；不要写成“非线性假设” | [FGSM §3，PDF 第 2 页](papers/explaining-and-harnessing-adversarial-examples/paper.pdf#page=2) |
| 模型容量 | model capacity | 讨论 RBF 与线性单元的分工时用，原文写 capacity to learn to resist adversarial examples | [FGSM §7，PDF 第 6 页](papers/explaining-and-harnessing-adversarial-examples/paper.pdf#page=6) |
| 威胁模型 | threat model | 本文用它区分白盒与黑盒两档；白盒说的是权限，不是模型角色，别与代理模型混用 | [BIM §1，PDF 第 1 页](papers/adversarial-examples-in-the-physical-world/paper.pdf#page=1) |
| 破坏率 | destruction rate | 本文按 top-1 与 top-5 分别报告，不能笼统写误分类率 | [BIM §3.1，PDF 第 6 页](papers/adversarial-examples-in-the-physical-world/paper.pdf#page=6) |
| 裁剪 | clipping | 把每步结果投影回 ε 球，原文记作 Clip_{X,ε}；不要写成“截断” | [BIM §2.2，PDF 第 3 页](papers/adversarial-examples-in-the-physical-world/paper.pdf#page=3) |
| 最小置信类 | least-likely class | 指模型给出概率最低的类，不是真实标签的对立面；方法名写 iterative least-likely class method | [BIM §2.3，PDF 第 3 页](papers/adversarial-examples-in-the-physical-world/paper.pdf#page=3) |
| 平均情形与预筛情形 | average case / prefiltered case | 两种抽样口径；prefiltered 要求数字形态下 top-1 与 top-5 全错且置信度 ≥0.8 | [BIM §3.2，PDF 第 6 页](papers/adversarial-examples-in-the-physical-world/paper.pdf#page=6) |
| 物理世界中的对抗样本 | adversarial examples in the physical world | 指经打印、拍照、再分类后仍有效的样本；不要写成“真实场景攻击”，后者还含 query-based | [BIM §1，PDF 第 2 页](papers/adversarial-examples-in-the-physical-world/paper.pdf#page=2) |
| 局部扰动增强 | local perturbation augmentation | 局部扰动放大 | [LPAA §3.2，PDF 第 3 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=3) |
| 掩码子空间 | masked subspace | 随机遮蔽区域 | [LPAA 式（3），PDF 第 3 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=3) |
| 聚合梯度 | aggregated gradient | 累计梯度 | [LPAA 式（4），PDF 第 3 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=3) |
| 增强系数 | augmentation coefficient | — | [LPAA 式（5），PDF 第 3 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=3) · β=35 是扫出的取值 |
| 扰动初始化 | perturbation initialization | 预训练 | [LPAA §3.3，PDF 第 4 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=4)；与 GI 的动量初始化不同 |
| 邻域采样 | neighborhood sampling | 邻域搜索 | [LPAA §3.4，PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |
| 投影上界因子 | upper bound factor of the projection range | 裁剪系数 | [LPAA 式（7），PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5)；原文记作 η |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| NI-FGSM | Nesterov Iterative Fast Gradient Sign Method (NI-FGSM) | 首次出现写全称，后文统一用 NI-FGSM | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| SIM | Scale-Invariant Attack Method (SIM) | 指具体方法；模型性质写 scale invariance | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| SI-NI-FGSM | Scale-Invariant Nesterov Iterative Fast Gradient Sign Method (SI-NI-FGSM) | 指 NI-FGSM 与 SIM 的组合 | [NI-FGSM §3.4，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| SI-NI-TI-DIM | SI-NI-TI-DIM | 全文统一按 §3.4 与表 1–3 的写法；§4.1 另作 SI-NI-TIM-DIM，是同一方法的两种写法，不是两个方法 | [NI-FGSM §3.4，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| GI | Global Momentum Initialization | 指本文提出的全局动量初始化策略；与具体攻击组合时写 GI-MI-FGSM / GI-CT-FGSM。本地文件名 GMI 不是论文术语。 | [GI §3.2，PDF 第 4 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4) |
| CT | Composite Transformation | 指 DIM、TIM、SIM 三者的组合（Lin et al., 2020）；原文未展开缩写全称，按组合含义写。 | [GI §2.2，PDF 第 2 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=2) |
| VT | Variance Tuning Method (VT) | 原文 §2.1 小标题拼作 Varience Tuning Method，属拼写错误；正文统一写 VT。VT 有额外时间与空间开销。 | [GI §2.1，PDF 第 2 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=2) |
| LPAA | Local Perturbation Augmentation Attack | 指完整攻击框架，含 LPA 与 PI；本地文件名 LPAA 与论文术语一致。 | [LPAA §3.3，PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |
| LPA | Local Perturbation Augmentation | 只指掩码子空间采样机制，不等于 LPAA。 | [LPAA §3.2，PDF 第 4 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=4) |
| PI | Perturbation Initialization | 指 GMIPI 与 LPAPI 的组合；单独出现时注意区分。 | [LPAA §3.3，PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |
| GMIPI | GMI-based perturbation initialization | 把 GMI 动量方向投影成初始扰动，不是初始化动量。 | [LPAA 式（7），PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |
| LPAPI | LPA-based perturbation initialization | 用 LPA 处理 x+δ_M 得到初始扰动。 | [LPAA 式（8），PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |

见[收录判据与登记命令](../glossary.md#收录判据)。
