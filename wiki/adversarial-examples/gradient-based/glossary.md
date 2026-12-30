---
type: Glossary
title: 方向术语 · Gradient-based
description: 查阅梯度更新、动量、Nesterov 前瞻、尺度不变性和实验比较的统一英文说法与原文位置。
generated:
  by: workbuddy/agent
  at: 2026-12-30T17:22:10+08:00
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
| 梯度一致性 | gradient consistency | — | [GI §3.1，PDF 第 4 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4) · [GI §3.2，PDF 第 5 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=5) |
| 梯度消除 | gradient elimination | 梯度消失 | [GI §3.1，PDF 第 4 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4) · [GI §3.2，PDF 第 5 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=5) |
| 预收敛 | pre-convergence | 预训练 | [GI §3.2，PDF 第 5 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=5) · [GI §4.1，PDF 第 6 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=6) |
| 全局搜索因子 | global search factor | — | [GI §3.2，PDF 第 5 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=5) · [GI §4.1，PDF 第 6 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=6) |
| 动量初始化 | momentum initialization | — | [GI §3.2，PDF 第 5 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=5) |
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
| 特征置换 | feature permutation | 特征混洗（channel shuffle 是跨通道重排，本文只在选中的通道内重排空间位置） | [FPA §3.1 式（4），PDF 第 3 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=3) |
| 置换矩阵 | permutation matrix | 随机打乱（π 是每步每样本重抽的矩阵，写“打乱”会丢掉可微与可复现这两层） | [FPA 式（5），PDF 第 4 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=4) |
| 通道比例 | channel ratio | 置换比例（γ 与 p 都在选通道：γ 定比例、p 是每张特征图过不过门的概率，平均置换通道比例是 γ·p；不要把 p 读成「通道内换多少像素」，π 作用时是整幅置换） | [FPA §3.1 与 §4.1，PDF 第 4、7 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=7) |
| 长程依赖 | long-range dependency | 全局特征（依赖是架构性质，全局特征是它对特征表示的影响） | [FPA §1，PDF 第 2 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=2) |
| 异质迁移性 | heterogeneous transferability | 跨架构迁移（可作解释，但标题与实验口径统一用异质/同质） | [FPA 标题与 §4.1，PDF 第 1、6 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=6) |
| 感受野 | receptive field | 视野（早期层神经元能取到的输入范围，写“扩大感受野”而不是“看到更多图”） | [FPA §3.2(a)，PDF 第 5 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=5) |
| 隐式集成 | implicit ensemble effect | 模型集成（本文只有一个代理模型，是把它在每步实例化成不同卷积核） | [FPA §3.2(c)，PDF 第 6 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=6) |
| 虚拟层 | virtual layer | 插件层（zero FLOP and zero parameters 是它的定义特征，写“插件”会丢掉这两个前提） | [FPA §3.1，PDF 第 3 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=3) |
| 零 FLOP | zero FLOP | 零开销（层本身不耗 FLOP，但每次迭代仍要做完整前向与反传，Table 3 的 4.2/4.3 分钟即此） | [FPA §3.1 与表 3，PDF 第 3、8 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=8) |
| 积分路径 | integration path | attack path | [MuMoDIG §Integrated Gradients in Transferable Attacks, PDF 第 2 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=2) |
| 单调积分路径 | monotonic integration path | monotonic path | [MuMoDIG §Definition 1, PDF 第 3 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=3) |
| 下界量化 | lower bound quantization (LBQ) | random quantization | [MuMoDIG §Attack with Multiple Monotonic Integration Paths, PDF 第 3 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=3) |
| 基线（IG 起点） | baseline | initial image | [MuMoDIG §Integrated Gradients in Transferable Attacks, PDF 第 2 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=2) |
| 插值点 | interpolated point | intermediate image | [MuMoDIG §Integrated Gradients in Transferable Attacks, PDF 第 2 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=2) |
| 梯度余弦相似度 | cosine similarity of gradients | gradient correlation | [MuMoDIG §Attack with Diversified Integration Paths, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| 辅助输入 | auxiliary input | extra input | [MuMoDIG §Parameters, PDF 第 5 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=5) |
| 位置因子 | position factor | interpolation weight | [MuMoDIG §Integrated Gradients in Transferable Attacks, PDF 第 2 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=2) |
| 区域数 | region number | number of regions | [MuMoDIG §Attack with Multiple Monotonic Integration Paths, PDF 第 3 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=3) |
| 复合输入变换 | composite input transformation | data augmentation | [MuMoDIG §Attack with Diversified Integration Paths, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| 缩放与填充 | resizing and padding (RP) | resize-padding | [MuMoDIG §Attack with Diversified Integration Paths, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| 仿射变换 | affine transformation (AF) | affine augmentation | [MuMoDIG §Attack with Diversified Integration Paths, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| 对代理模型过拟合 | overfitting to the surrogate model | overfitting the surrogate | [MuMoDIG §Attack with Diversified Integration Paths, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| 符号冲突 | sign conflict | direction conflict | [MuMoDIG §Attack with Multiple Monotonic Integration Paths, PDF 第 3 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=3) |
| 模型归因 | model attribution | visual explanation | [MuMoDIG §Introduction, PDF 第 1 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=1) |
| 完整性公理 | completeness axiom | completeness property | [TAIG §3.1 式(2)，PDF 第 3 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=3) |
| 随机分段线性路径 | random piecewise linear path | random path | [TAIG §3.2 式(4)(6)，PDF 第 4 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=4) |
| 向后差分 | backward difference | forward difference | [TAIG §3.3 式(12)(13)，PDF 第 5 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=5) |
| 同号率 | sign agreement rate | approximation accuracy | [TAIG §3.3 Fig.2，PDF 第 5 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=5) |
| 强度增广 | intensity augmentation | brightness augmentation | [TAIG §3.3，PDF 第 6 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=6) |
| 转折点 | turning point | interpolation point | [TAIG §3.2 式(6)，PDF 第 4 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=4) |
| 关键特征 | key features | important features | [TAIG §3.3，PDF 第 5 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=5) |
| 跳连 | skip connection | shortcut connection; skip-connection | [SGM §3.1，PDF 第 4 页](papers/skip-gradient-method/paper.pdf#page=4) |
| 残差模块 | residual module | residual block | [SGM §3.1，PDF 第 4 页](papers/skip-gradient-method/paper.pdf#page=4) |
| 梯度分解 | gradient decomposition | path decomposition | [SGM §3.1 式(6)(7)，PDF 第 4 页](papers/skip-gradient-method/paper.pdf#page=4) |
| 跳连梯度 | skip gradient | shortcut gradient | [SGM Fig.1，PDF 第 2 页](papers/skip-gradient-method/paper.pdf#page=2) |
| 残差梯度衰减 | residual gradient decay | gradient decay factor | [SGM §3.2 式(9)，PDF 第 4 页](papers/skip-gradient-method/paper.pdf#page=4) |
| 低层信息 | low-level information | low level feature | [SGM §5，PDF 第 10 页](papers/skip-gradient-method/paper.pdf#page=10) |
| 构建块 | building block | residual block | [SGM §3.1，PDF 第 4 页](papers/skip-gradient-method/paper.pdf#page=4) |
| 初始化扰动 | initialization perturbation (IP) | 初始噪声（δ 是外层学出来的轨迹种子，不是随机噪声；正文 δ₁ 是噪声只是演化早期） | [BMAT §3.1，PDF 第 5 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=5) |
| soft weights | soft weights | 软标签（是代理的可适配权重 ω，与标签无关；每 batch 从 ω₀ 恢复） | [BMAT §3.2 式(5)，PDF 第 6 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=6) |
| 超梯度 | hypergradient | 高阶梯度（外层对 δ 的梯度 ∇δF，用 IGA 线性系统近似，不等于显式二阶求导） | [BMAT §3.2 式(6)(7)，PDF 第 7 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=7) |
| 伪代理 | pseudo-surrogate | 替身模型（P 复用白盒代理或其贝叶斯版，用于外层评估 IP，不是第二个独立代理） | [BMAT §3.2，PDF 第 6 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=6) |
| 相对增益 | relative ASR gain | 提升百分点（BMAT 正文的 23.28% 是相对增长率，绝对只 +5.07 点，两者差 4.6 倍） | [BMAT 表1与§4.1，PDF 第 9 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=9) |
| 反向传播次数 | backward passes (BP) | 迭代次数（BP 是表3的预算口径，不等于 K；IGA 的共轭梯度迭代不计入 BP） | [BMAT 表3，PDF 第 10 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=10) |
| 符号法 | sign method (SM) | 符号函数法 | [§3.2，PDF 第 3 页](papers/staircase-sign-method/paper.pdf#page=3) · 只取梯度符号、丢弃幅值差异；本文称其造成 poor gradient estimation |
| 阶梯符号法 | staircase sign method (S2M) | 阶梯符号函数 | [§3.3，PDF 第 4 页](papers/staircase-sign-method/paper.pdf#page=4) · 按梯度绝对值的百分位分 K 段、段权 (2k+1)/K；只改 sign 这一步，K=1 退化为 SM |
| 阶梯权重 | staircase weight | 阶梯系数 | [§3.3 式 (4)，PDF 第 4 页](papers/staircase-sign-method/paper.pdf#page=4) · W_t∈[1/K, 2−1/K]，K=64 时为 [1/64, 127/64]；每段像素数相同、均值 1 |
| 阶梯数 | staircase number | 阶梯数量 | [§4.2，PDF 第 6 页](papers/staircase-sign-method/paper.pdf#page=6) · K=1 为 SM，K=64 用于所有实验；K>64 后曲线稳定 |
| 百分位间隔 | percentile interval | 百分位区间 | [§3.3，PDF 第 4 页](papers/staircase-sign-method/paper.pdf#page=4) · τ=100/K，p 从 100/K 到 100；按梯度绝对值的百分位分段 |
| 差的梯度估计 | poor gradient estimation | 梯度误差 | [§3.2–3.3，PDF 第 3–4 页](papers/staircase-sign-method/paper.pdf#page=3) · 原文对 SM 局限的称呼；论文未直接测量该量，只用余弦相似度作佐证 |
| 随机梯度上升 | stochastic gradient ascent (SGA) | 随机梯度下降 | [§3.1，PDF 第 4 页](papers/multianda/paper.pdf#page=4) · 最大化损失设定下对 SGD 的称呼；原文摘要写 SGA，§2.2 标题写 SGD |
| 渐近正态性 | asymptotic normality | 渐近高斯 | [§3.1，PDF 第 4 页](papers/multianda/paper.pdf#page=4) · 原文前提：衰减学习率、光滑梯度、满秩平稳分布；本文只有 t-SNE 目测佐证 |
| 平稳分布 | stationary distribution | 稳态分布 | [§3.1，PDF 第 4 页](papers/multianda/paper.pdf#page=4) · 常数且足够小的学习率、接近局部最优时随机梯度迭代的极限分布 |
| 后验分布 | posterior distribution | 后验概率 | [§3.2，PDF 第 4 页](papers/multianda/paper.pdf#page=4) · 本文用梯度序列的均值与协方差近似；δ_i 是梯度，不是扰动 |
| 梯度噪声 | gradient noise | 噪声梯度 | [§3.1，PDF 第 4 页](papers/multianda/paper.pdf#page=4) · 由随机增广引入；原文称 sign() 与投影使噪声明显增大 |
| 随机增广 | random augmentation | 随机数据增强 | [§3.1，PDF 第 4 页](papers/multianda/paper.pdf#page=4) · 本文实验用图像平移，每步注入随机性 |
| 深度集成 | deep ensemble | 深度模型集成 | [§3.3，PDF 第 5 页](papers/multianda/paper.pdf#page=5) · 本文指同一模型 K 次不同随机初始化的运行集合，不是多代理集成 |
| 混合高斯 | mixture of Gaussians | 高斯混合模型 | [§3.3，PDF 第 5 页](papers/multianda/paper.pdf#page=5) · 每次 ANDA 保留 N(δ̄_k, σ_k)，整体为混合高斯 |
| 贝叶斯边缘化 | Bayesian marginalization | 贝叶斯边缘化近似 | [§1，PDF 第 2 页](papers/multianda/paper.pdf#page=2) · 原文称深度集成是其有效近似 |
| 多模态边缘化 | multimodal marginalization | 多峰边缘化 | [§3.3，PDF 第 5 页](papers/multianda/paper.pdf#page=5) · 对 K 个高斯分量取平均 δ̄_mean；不是多模态模型 |
| 累积平均 | cumulative average | 滑动平均 | [§3.2 式 (9)，PDF 第 5 页](papers/multianda/paper.pdf#page=5) · 等权累积平均，无衰减；与 MI-FGSM 的指数滑动平均不同 |
| 协方差矩阵 | covariance matrix | 协方差阵 | [§3.2 式 (10)，PDF 第 5 页](papers/multianda/paper.pdf#page=5) · σ=DDᵀ/(nT−1)，D 为偏差矩阵；秩 ≤ nT−1 必奇异 |
| 偏差矩阵 | deviation matrix | 离差矩阵 | [§3.2，PDF 第 5 页](papers/multianda/paper.pdf#page=5) · D 的列 D_j=δ_i^{(t)}−δ̄^{(t+1)}，j=t×n+i |
| 增广感知扰动 | augmentation-aware perturbation | 增强扰动 | [§3.2 式 (6)，PDF 第 4 页](papers/multianda/paper.pdf#page=4) · 原文把每个增广样本的梯度 δ_i^{(t)} 称为 perturbation，实为梯度 |
| 随机重启 | random restart | 随机重新开始 | [§1，PDF 第 1 页](papers/multianda/paper.pdf#page=1) · PGD 的初始化策略；原文称其样本同质、缺乏多样性 |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| NI-FGSM | Nesterov Iterative Fast Gradient Sign Method (NI-FGSM) | 首次出现写全称，后文统一用 NI-FGSM | [NI-FGSM §3.2，PDF 第 4 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4) |
| SIM | Scale-Invariant Attack Method (SIM) | 指具体方法；模型性质写 scale invariance | [NI-FGSM §3.3，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| SI-NI-FGSM | Scale-Invariant Nesterov Iterative Fast Gradient Sign Method (SI-NI-FGSM) | 指 NI-FGSM 与 SIM 的组合 | [NI-FGSM §3.4，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| SI-NI-TI-DIM | SI-NI-TI-DIM | 全文统一按 §3.4 与表 1–3 的写法；§4.1 另作 SI-NI-TIM-DIM，是同一方法的两种写法，不是两个方法 | [NI-FGSM §3.4，PDF 第 5 页](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) |
| GI | Global Momentum Initialization | 指本文提出的全局动量初始化策略；与具体攻击组合时写 GI-MI-FGSM / GI-CT-FGSM。本地文件名 GMI 不是论文术语。 | [GI §3.2，PDF 第 5 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=5) |
| CT | Composite Transformation | 指 DIM、TIM、SIM 三者的组合（Lin et al., 2020）；原文未展开缩写全称，按组合含义写。 | [GI §2.2，PDF 第 2 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=2) |
| VT | Variance Tuning Method (VT) | 原文 §2.1 小标题拼作 Varience Tuning Method，属拼写错误；正文统一写 VT。VT 有额外时间与空间开销。 | [GI §2.1，PDF 第 2 页](papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=2) |
| LPAA | Local Perturbation Augmentation Attack | 指完整攻击框架，含 LPA 与 PI；本地文件名 LPAA 与论文术语一致。 | [LPAA §3.3，PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |
| LPA | Local Perturbation Augmentation | 只指掩码子空间采样机制，不等于 LPAA。 | [LPAA §3.2，PDF 第 4 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=4) |
| PI | Perturbation Initialization | 指 GMIPI 与 LPAPI 的组合；单独出现时注意区分。 | [LPAA §3.3，PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |
| GMIPI | GMI-based perturbation initialization | 把 GMI 动量方向投影成初始扰动，不是初始化动量。 | [LPAA 式（7），PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |
| LPAPI | LPA-based perturbation initialization | 用 LPA 处理 x+δ_M 得到初始扰动。 | [LPAA 式（8），PDF 第 5 页](papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=5) |
| FPA | Feature Permutation Attack (FPA) | 标题与摘要用复数 Attacks，§3.1 定义处写单数 Attack；正文统一写 FPA，展开时按定义处的单数。 | [FPA §3.1，PDF 第 3 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=3) |
| FPA-R | FPA with Random Permutation | γ=0.3、p=0.2、插在第 5 个卷积块后；引用任何 FPA-R 结果都要带这三个设定，否则数值无意义。 | [FPA §3.1，PDF 第 5 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=5) |
| FPA-N | FPA with Neighborhood Permutation | γ=0.6、p=0.5、插在第 2 个卷积块后；与 FPA-R 的超参和位置都不同，两者不可互换。 | [FPA §3.1，PDF 第 5 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=5) |
| FP | Feature Permutation | 既指置换操作 P(·)，也指承载它的虚拟层；写“FP 操作”指前者，写“FP 层”指后者，不要混用。 | [FPA §3.1 式（4）（5），PDF 第 3–4 页](papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=3) |
| IG | Integrated Gradients | 指归因方法及其在攻击中的积分梯度估计；不要写成 integrated gradient attack 来指具体方法 | [MuMoDIG, PDF 第 1 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=1) |
| MIG | Momentum Integrated Gradients | 本文的主要 IG 基线；与 MI-FGSM 区分 | [MuMoDIG, PDF 第 1 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=1) |
| MuIG | Multiple Integrated Gradients | 只做多基线，未加单调约束 | [MuMoDIG, PDF 第 3 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=3) |
| MuMoIG | Multiple Monotonic Integrated Gradients | 多基线加单调路径，未做变换多样性 | [MuMoDIG, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| MuMoDIGall | Multiple Monotonic Diversified Integrated Gradients all | 保留全部多样路径（含非单调），是消融对照，不是最终方法 | [MuMoDIG, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| MuMoDIG | Multiple Monotonic Diversified Integrated Gradients | 最终方法；丢弃非单调路径并叠加动量 | [MuMoDIG, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| LBQ | Lower Bound Quantization | 生成逐元素不超过输入的基线；不要与 Randomized Quantization 混称 | [MuMoDIG, PDF 第 3 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=3) |
| RP | Resizing and Padding | 输入变换族之一，与 AF 等概率随机选择 | [MuMoDIG, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| AF | Affine Transformation | 输入变换族之一，与 RP 等概率随机选择 | [MuMoDIG, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| NI | number of interpolation points | 插值点数；与 NI-FGSM 是不同的缩写 | [MuMoDIG, PDF 第 2 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=2) |
| NB | number of sampled baselines | 采样基线数；与 BIM 无关 | [MuMoDIG, PDF 第 4 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=4) |
| NT | number of sampled transformations | 采样变换数；N=NT·NB·NI 为每步辅助输入总数 | [MuMoDIG, PDF 第 6 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=6) |
| NR | number of regions in LBQ | LBQ 的分段数；NR=1 即黑色基线 | [MuMoDIG, PDF 第 7 页](papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=7) |
| TAIG | Transferable Attack based on Integrated Gradients | 指方法族；TAIG-S/TAIG-R 是其两版 | [TAIG Abstract，PDF 第 1 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=1) |
| TAIG-S | Transferable Attack based on Integrated Gradients on Straight-line Path | 直线路径版，更新用 sign(IG) | [TAIG §3.2 式(3)，PDF 第 3 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=3) |
| TAIG-R | Transferable Attack based on Integrated Gradients on Random Piecewise Linear Path | 随机分段线性路径版，更新用 sign(RIG)；不要写成 TAIG random | [TAIG §3.2 式(7)，PDF 第 4 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=4) |
| RIG | random path integrated gradients | 随机路径积分梯度；与 MuMoDIG 的 IG 系列区分 | [TAIG §3.2 式(4)，PDF 第 4 页](papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=4) |
| SGM | Skip Gradient Method | 用衰减因子 γ 缩小残差模块梯度、放大跳连梯度；单步版等价 FGSM+残差衰减，多步版等价 PGD+残差衰减 | [SGM §3.2，PDF 第 4 页](papers/skip-gradient-method/paper.pdf#page=4) |
| MI | Momentum Iterative | 论文写 MI 而非 MI-FGSM；库内 NI-FGSM 条目写 MI-FGSM 指同一类动量迭代，按本篇写法记 MI | [SGM §4，PDF 第 5 页](papers/skip-gradient-method/paper.pdf#page=5) |
| DI | Diverse Input | 输入变换类基线；库内 DIM 指同一方法，本篇写 DI | [SGM §4，PDF 第 5 页](papers/skip-gradient-method/paper.pdf#page=5) |
| TI | Transition Invariant | 平移不变；库内 TIM 指同一方法，本篇写 TI；鲁棒模型上 TI 单用优于 SGM | [SGM §4，PDF 第 5 页](papers/skip-gradient-method/paper.pdf#page=5) |
| BMAT | Bilevel-Minimax Adversarial Transfer | 标题全称用 Bilevel-Minimax Optimization，方法名统一写 BMAT；Fast 与 Full 是它的两档变体，引用结果须注明哪一档。 | [BMAT §1.1，PDF 第 3 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=3) |
| SWM | Soft Weight Modulator | 内层联合更新扰动与代理 soft weights 的模块；soft weights 每 batch 从预训练 ω₀ 恢复，不可写成换代理模型。 | [BMAT §3.2 式(5)，PDF 第 6 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=6) |
| IGA | Implicit Gradient Approximator | 用 Fletcher-Reeves 共轭梯度解隐函数定理给出的线性系统以近似超梯度，避免展开内层；不可写成显式 Hessian 求逆。 | [BMAT §3.2 算法2，PDF 第 7 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=7) |
| IP | initialization perturbation | 初始扰动 δ，是外层优化的变量与攻击轨迹的种子；正文也写 IP 或 initialization，统一写初始化扰动 δ。 | [BMAT §3.1，PDF 第 5 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=5) |
| VTA | Vanilla Transfer Attack | 本文的零初始化标准攻击基线，不是无攻击；拿掉 BMAT 的 δ 学习与 SWM 后梯度退回 VTA。 | [BMAT §3.1 式(1)(2)，PDF 第 5 页](papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=5) |
| SM | Sign Method | 只取梯度符号、丢弃幅值差异；本文称其造成 poor gradient estimation | [§3.2，PDF 第 3 页](papers/staircase-sign-method/paper.pdf#page=3) |
| S2M | Staircase Sign Method | 本篇方法名；把 sign 换成 sign⊙W，K=64；K=1 退化为 SM | [Abstract，PDF 第 1 页](papers/staircase-sign-method/paper.pdf#page=1) |
| FGS2M | FGSM with Staircase Sign Method | 泛指套用 S2M 的 FGSM 族；具体变体写 I-FGS2M、DI2-FGS2M 等 | [§3.3，PDF 第 4 页](papers/staircase-sign-method/paper.pdf#page=4) |
| I-FGS2M | Iterative FGSM with Staircase Sign Method | 算法 1 的变体；论文用它展示 S2M 的集成方式 | [Algorithm 1，PDF 第 5 页](papers/staircase-sign-method/paper.pdf#page=5) |
| AoE | AoE (average white-box success rate over each model) | 原文未展开全称，只定义为各白盒模型成功率的平均；与 Ensemble（整体白盒）、Hold-out（留出黑盒）区分 | [§4.1 Evaluation Metrics，PDF 第 6 页](papers/staircase-sign-method/paper.pdf#page=6) |
| ANDA | Asymptotically Normal Distribution Attack (ANDA) | 单次运行的 ANDA：每步对 n 个增广样本求梯度并累积平均，输出 x^{(T)} 或从 N(δ̄,σ) 采样最后一步 | [Algorithm 1，PDF 第 5 页](papers/multianda/paper.pdf#page=5) |
| MultiANDA | Multiple Asymptotically Normal Distribution Attacks (MultiANDA) | 标题与摘要用复数 Attacks，§3.3 小标题写 Multiple Implementations of ANDA；K 次不同随机初始化的 ANDA，混合高斯 | [Abstract，PDF 第 1 页](papers/multianda/paper.pdf#page=1) |
| SGA | stochastic gradient ascent | 本文对最大化设定下随机梯度上升的称呼；与 SGD 是同一过程的两种表述 | [Abstract，PDF 第 1 页](papers/multianda/paper.pdf#page=1) |
| FIA | feature importance-aware (FIA) | 原文未展开全称，只写 feature importance-aware [46]；利用中间层信息 | [§4.1，PDF 第 6 页](papers/multianda/paper.pdf#page=6) |
| VMI-FGSM | VMI-FGSM | 原文未展开全称，只称 variance reduction strategy [45]；即方差调优 MI-FGSM | [§4.1，PDF 第 6 页](papers/multianda/paper.pdf#page=6) |
| VNI-FGSM | VNI-FGSM | 原文未展开全称，只称 variance reduction strategy [45]；即方差调优 NI-FGSM | [§4.1，PDF 第 6 页](papers/multianda/paper.pdf#page=6) |
| HGD | High-level representation Guided Denoiser (HGD) | 防御模型之一，[24] | [§4.1，PDF 第 6 页](papers/multianda/paper.pdf#page=6) |
| NRP | Neural Representation Purifier (NRP) | 防御模型之一，[32] | [§4.1，PDF 第 6 页](papers/multianda/paper.pdf#page=6) |
| RS | Randomized Smoothing (RS) | 防御模型之一，[6]；与随机重启无关 | [§4.1，PDF 第 6 页](papers/multianda/paper.pdf#page=6) |
| NIPS-r3 | Rand-3 submission in the NIPS 2017 defense competition (NIPS-r3) | 防御模型之一；原文写作 NIPS-r3 | [§4.1，PDF 第 6 页](papers/multianda/paper.pdf#page=6) |
| ADT | adversarial distributional training (ADT) | Dong 等 [10]；以自然输入 x 为中心学分布，面向对抗训练，不是迁移攻击 | [§2.1，PDF 第 3 页](papers/multianda/paper.pdf#page=3) |
| SWAG | SWAG | 原文只称 Gaussian posterior approximation method (SWAG)，未展开全称；用 SGD 迭代的一二阶矩 | [§2.2，PDF 第 3 页](papers/multianda/paper.pdf#page=3) |
| N attack | N attack | Li 等 [23] 定义并学习对抗分布；基于查询的黑盒威胁模型，原文拼写为 NATTACK | [§2.1，PDF 第 3 页](papers/multianda/paper.pdf#page=3) |

见[收录判据与登记命令](../glossary.md#收录判据)。
