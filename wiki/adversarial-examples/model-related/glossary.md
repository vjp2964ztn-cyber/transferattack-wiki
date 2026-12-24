---
type: Glossary
title: 方向术语 · Model-related
description: 区分代理模型、评测模型与模型预处理，便于核对角色和输入设定。
generated:
  by: workbuddy/agent
  at: 2026-12-24T19:26:02+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Model-related

本表收录本方向论文中可复用于写作的术语和搭配。跨方向的统一用词见[对抗样本术语表](../glossary.md)。

`出处` 指向用到该说法的论文，新增或更新条目时定位到章节或 PDF 页。`—` 表示原文出处待补。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 代理模型 | surrogate model | "源模型"、"白盒模型" | — |
| 评测模型 | evaluation model | "目标模型" | — |
| 模型预处理 | model preprocessing | "数据预处理" | — |
| 计算冗余 | computational redundancy | 计算浪费 | [§3.2，PDF 第 4 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=4) · 分 data-level 与 model-level 两层 |
| 注意力稀疏化 | attention sparsity manipulation | 注意力剪枝 | [§3.3 式(4)，PDF 第 4 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=4) · 在 softmax 前对 logits 乘二元掩码，与 token pruning 不是一回事 |
| 注意力头置换 | attention head permutation | 注意力头打乱 | [§3.3 式(5)，PDF 第 5 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=5) · 只置换 QK 头、V 投影不变 |
| 干净 token 正则 | clean token regularization | 干净样本增强 | [§3.3 Fig 4，PDF 第 6 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=6) · 每个 block 拼接少量干净样本 token 作稳定锚点 |
| 鲁棒化 token | robustification token | 对抗 token | [§3.3 式(8)，PDF 第 7 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=7) · 可训练并做测试时对抗训练，与干净 token 作用相反 |
| 冗余化学习 | learning to redundantize | 冗余剪枝学习 | [§4，PDF 第 7 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=7) · 用 REINFORCE 学逐层操作采样策略，不是学剪掉哪些计算 |
| 幽灵专家混合 | ghost Mixture-of-Experts | 真实 MoE | [§3.3 式(6)，PDF 第 6 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=6) · 专家是同一 FFN 施加不同 dropout mask 的稀疏子网络，参数共享、不新增参数 |
| 前向传播精修 | Forward Propagation Refinement | 前向传播攻击 | [§3，PDF 第 3 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=3) · 在前向阶段改代理中间量，区别于反向传播类的梯度精修 |
| 注意力图多样化 | Attention Map Diversification | 注意力图 dropout | [§3.2 式(3)，PDF 第 4 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=4) · 乘多样性矩阵再 softmax，与直接丢弃注意力块的 dropout 不同 |
| 多样性矩阵 | diversity matrix | 随机掩码 | [§3.2，PDF 第 4 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=4) · 元素服从 U(1−d,1+d)，d 是波动范围不是 dropout 率 |
| 动量 token 嵌入 | Momentum Token Embedding | 动量梯度 | [§3.3 式(6)，PDF 第 5 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=5) · 对 token 嵌入做时间维累积，不是对梯度做动量 |
| 索引集 | index set | 块编号列表 | [§3.2 与表 1，PDF 第 4、6 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=4) · AMD 施加的 transformer 块索引，是强超参；MTE 施加于所有块 |
| 隐式梯度消失 | implicit gradient vanishing | 梯度截断 | [§3.2 式(5)，PDF 第 5 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=5) · softmax 饱和自然导致，不直接改反向传播；与 PNAPO 的显式截断不同 |
| 参数重要度 | parameter importance score | 参数显著性 | [§3.A 式(5)，PDF 第 3 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=3) · 一阶 Taylor 近似 abs(∂L/∂θ_i·θ_i)，依赖当前输入与标签 |
| 掩码率 | masking ratio | 丢弃率、剪枝率 | [§3.B 与 §4.1，PDF 第 4、5 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=4) · 精确屏蔽的参数比例 r，Inc-v3/Inc-v4/DN121 分别取 15%/30%/25% |
| 二值掩码 | binary mask | 随机掩码、dropout 掩码 | [算法 1 第 5 步，PDF 第 4 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=4) · 由重要度阈值 τ 确定 M=V>τ，与 GN 的均匀随机 dropout 不同 |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| MHA | Multi-Head Attention | 多头自注意力；本篇与 FFN 配对描述 transformer block 的两类冗余 | [§3.1 式(2)，PDF 第 3 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=3) |
| FFN | Feed-Forward Network | 前馈网络；ghost MoE 作用于此，与注意力头冗余是两类 model-level 冗余 | [§3.1 式(2)，PDF 第 3 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=3) |
| CLS | class token | 分类 token；ViT/PiT 用它分类，Swin 没有、改聚合所有 token——这是 robust token 插入位置不同的原因 | [§3.1 与 §5，PDF 第 3、9 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=3) |
| MoE | Mixture-of-Experts | 专家混合；本篇的 ghost MoE 用 dropout mask 造专家，不新增参数，与常规 MoE 不同 | [§3.3 式(6)，PDF 第 6 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=6) |
| LN | Layer Normalization | 层归一化；描述 block 结构时用，不是攻击目标 | [§3.1 式(1)，PDF 第 3 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=3) |
| REINFORCE | REINFORCE estimator | 策略梯度估计器；本篇用来更新逐层操作采样矩阵 M，不是攻击更新规则 | [§4 式(9)(10)，PDF 第 7 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=7) |
| PGN | PGN（原文未展开全称） | 本篇主基线之一，指 Ge et al. 2023《Boosting adversarial transferability by achieving flat local maxima》；原文只写缩写，不要臆造全称 | [§5 表 2 与参考文献，PDF 第 8、10 页](papers/harnessing-computation-redundancy-vits/paper.pdf#page=8) |
| FPR | Forward Propagation Refinement | 本篇方法全称；与 TGR/GNS/PNAPO 同属代理精修类，但作用于前向而非反向 | [§3，PDF 第 3 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=3) |
| AMD | Attention Map Diversification | 注意力图多样化；只施加在索引集 I 指定的块，MTE 则施加于所有块 | [§3.2 式(3)，PDF 第 4 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=4) |
| MTE | Momentum Token Embedding | 动量 token 嵌入；η 与 s 是其两个权重，不是动量梯度的衰减因子 | [§3.3 式(6)，PDF 第 5 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=5) |
| PNAPO | PNAPO | 基线之一，显式截断注意力图梯度；与 AMD 的隐式梯度消失对照 | [§3.2 与表 2，PDF 第 4、7 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=4) |
| TGR | TGR | 基线之一，反向传播类代理精修；换用本篇索引集 I 后 ASR 大幅下降 | [表 2 与附录 B，PDF 第 7、11 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=7) |
| GNS | GNS | 基线之一，反向传播类代理精修 | [表 2，PDF 第 7 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=7) |
| PNA | PNA | 表 6 梯度消失对比里的基线，正文写作 PNAPO，表 6 简写 PNA，指同一方法 | [表 6，PDF 第 8 页](papers/fpr-forward-propagation-refinement/paper.pdf#page=8) |
| MUP | Masking Unimportant Parameters | 本篇方法；逐迭代按输入相关重要度掩码代理参数，不是模型压缩中的权重剪枝 | [§1 与 §3.B，PDF 第 2、4 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=2) |
| GN | Ghost Network | 对比方法；手工注入 dropout 层随机屏蔽神经元，与 MUP 的选择性参数掩码不同 | [§3.B 与 §4.2，PDF 第 4、5 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=4) |
| MUP-MIM | MUP-MIM | MUP 辅助 MIM；只把第 6 步输入梯度的模型换为 θ⊙M，动量与投影更新不变 | [算法 1，PDF 第 4 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=4) |
| MUP-SIM | MUP-SIM | MUP 辅助 SIM；式(6) 在多尺度损失中用 θ⊙M 计算输入梯度 | [§3.B 式(6)，PDF 第 4 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=4) |
| MUP-TAIG-R | MUP-TAIG-R | MUP 辅助 TAIG-R；式(7) 在积分采样损失中用 θ⊙M 计算输入梯度，本篇最强配置 | [§3.B 式(7) 与 §4.2 表 II，PDF 第 4、6 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=4) |
| TAIG-R | Transferable Attack based on Integrated Gradients on Random piece-wise linear path | TAIG 的较强版本，本篇高级优化器基线；TAIG 本体见 gradient-based 方向 | [§2.A 与 §4.1，PDF 第 3、5 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=3) |
| DN121 | DenseNet-121 | 本篇第三个代理模型；其 Average 覆盖 9 个受害模型，与 Inc-v3/Inc-v4 的 8 个不同 | [§4.1 与表 I–II，PDF 第 5、6 页](papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf#page=5) |

## 与领域表的关系

「评测模型」和[领域表](../glossary.md)的「受害模型」指**同一角色**，但两者不合并：

- 说**角色**（谁承受攻击）时用「受害模型」，这是领域表的统一叫法；
- 说**用途**（这个模型被拿来测什么）时用「评测模型」，本方向的实验段主要在这个意义上用它。

同一句话里不要两个词交替出现。若在同一段落里需要切换含义，先说明：「该模型作为受害模型，同时用于评测」。

这是库内已知的用词分叉，尚未裁定是否合并；写论文页时按上面两条走，不要自行统一。

见[收录判据与登记命令](../glossary.md#收录判据)。
