---
type: Spec
title: ensemble-diversity-smer · 本层规则
description: SMER 的归属边界（多代理集成权重 + 每步单代理扰动，归 ensemble-based）、算力未对齐（K=4M 内层步）、单次运行、数据集规模未写、RL 措辞与公式/算法不一致。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-28T22:55:00+08:00
review_after: 2027-06-01
---

# ensemble-diversity-smer · 本层规则

全库通用规则见 [spec](../spec.md)；方向判据见 [方向层](../../spec.md)。本层只写这篇论文特有的边界：归属、算力未对齐、单次运行与数据集未交代、RL 措辞与公式/算法不一致、基线复现与表 4 的混杂。

## R4 归属

进本层的是本文的原文分节、表 1–4、Fig 1–5、算法 1、速览与归档图片——可被引用的一手对象及其入口。归 `ensemble-based`，判据落到具体行为：

- **核心变量是「多个代理怎么加权、怎么在迭代中轮换」**：SMER 的输入是 4 个代理的集合 {f₁,…,f_M} 与权重 {ω₁,…,ω_M}，内层每步选一个 f_{ξ_k}，外层靠权重 ω 汇总奖励；把 M 降到 1 后权重优化与「代理多样性」都不存在，论文的全部对照（Ens/SVRE/AdaEA）也消失——符合方向层 R4 的「把集成的模型数降到 1，主要结论是否消失」判据。
- **不是单个代理的架构/权重研究**：所有代理都是现成模型，论文不研究单个模型的架构族、分辨率或权重来源，9 个 CNN 与 9 个 ViT 只是固定评测池。**不进 model-related**。
- **不是梯度更新规则本身**：I-FGSM / MI-FGSM / TIM / TI-DIM 的更新式未改，SMER 改的是「这一步用哪个（些）代理的梯度、权重怎么定」；与方向层 R4「集成只是实验设置、主张在算法上」的排除项不同，这里的算法主张就是集成方式本身。**不进 gradient-based**。
- **不是输入变换**：TI-DIM 只是被套用的基攻击，SMER 不引入新的输入变换。**不进 input-transformation-based**。
- **与同方向 [Ghost Networks](../ghost-networks/spec.md) 的边界**：Ghost Networks 用单个基模型侵蚀出虚拟模型池、按迭代轮换，没有可学习权重；SMER 用多个独立训练的代理、学习每代理权重、每内层步只用一个代理的梯度。两者都把「每步只碰一个模型」当作多样性来源，但 Ghost 的多样性来自权重共享下的随机侵蚀，SMER 的多样性来自不同模型各自的梯度方向；引用时不要都写成「单模型集成的多样性」。
- **与 [FPR](../../../model-related/papers/fpr-forward-propagation-refinement/spec.md) 的边界**：FPR 改单个代理的前向传播，没有「代理集合」；SMER 不改任何代理的前向，只改集成层的调度与权重。

不进本层的是「代理间梯度差异大是否因果地带来更高迁移率」这个一般性判断。Fig 4(a) 只给 discrepancy 的相关曲线，可作机制佐证；写成因果结论属超出原文，应进 `thoughts/`。

## R2 不算证据

1. **算力没有对齐也没有报告**：算法 1 每个外层迭代跑 K=4M 个内层步（M=4 时 16 步），每步 1 次反传，奖励还要过全部 M 个代理的前向；基线每外层迭代只有 1 次集成反传。原文没有 FLOPs、耗时、相对算力表，也没有把 T 或内层步数加给基线的对照。表 1–4 的增益无法排除「4 倍梯度步数」的贡献。[算法 1，PDF 第 3 页](paper.pdf#page=3)；[§4.1 Parameters，PDF 第 6 页](paper.pdf#page=6)。
2. **主表全是单次运行，无种子数、方差或重复次数**：表 2 I-FGSM 的 ViT 均值 75.6 vs AdaEA 75.4（+0.2 点）、Swin-S 63.5 vs 66.6（−3.1 点）这类差异没有噪声尺度，不能仅凭幅度称显著。[表 2，PDF 第 6 页](paper.pdf#page=6)。
3. **数据集规模与来源未写**：§4.1 只写「ImageNet-compatible datasets [30]」，未写张数、是否 1000 张、是否筛选；[30] 引的是 ILSVRC2015 论文而非 NIPS 2017 对抗样本数据集的说明。不能与别篇的 1000 张结果直接横比。[§4.1 Datasets，PDF 第 5 页](paper.pdf#page=5)。
4. **基线复现偏弱**：AdaEA 在表 1 的 MI-FGSM 对抗训练组 37.0 低于 Ens 的 44.0；SVRE 在表 2 的 I-FGSM 的 ViT 均值 49.3 低于 Ens 的 55.8。作者只说「identical implementations」，未说明是否用官方权重与超参；SMER 相对这些基线的优势可能部分来自复现差异。[表 1，PDF 第 5 页](paper.pdf#page=5)；[表 2，PDF 第 6 页](paper.pdf#page=6)。
5. **「强化学习」没有 RL 的实质成分**：没有策略、价值函数、状态转移或轨迹采样；实际是把标量奖励 R 经 J_R=−ln(R) 后交给 SGD 更新权重。权重是否归一化、能否为负、如何初始化、按图还是按数据集共享，原文均未交代。[§3.3，PDF 第 4–5 页](paper.pdf#page=4)。
6. **奖励与权重的符号/量纲有歧义**：R 是交叉熵损失（越大越差），文中既写「maximize R」又写「最小化 J_R=−ln(R)」，当 R>1 时 J_R<0，更新方向无法从文中确认；式 (8) 的「max J(·) − J_R(·)」把损失与奖励相减。[式 (6)–(8)，PDF 第 5 页](paper.pdf#page=5)。
7. **公式与算法不一致**：式 (4) 的内层步用 α，算法 1 第 13 行用 β（正文说 β=α）；式 (3) 的 δ*=inf_x G(x) 中 G 在下一段才定义；算法 1 第 9 行用单模型 logits 乘权重、第 11 行奖励用全体加权和，两处「当前 logits」口径不同。[§3.2–3.3，PDF 第 4 页](paper.pdf#page=4)；[算法 1，PDF 第 3 页](paper.pdf#page=3)。
8. **表 4 的「集成数越多增益越大」被模型集合混杂**：Only CNNs 的 3 模型（Res-18、Inc-v3、BiT-50）与 4 模型（再加 Inc-v4）不是嵌套同一集合的对照，Mix 的三行也各不相同；且表 4 只与 AdaEA 比、只用 MI-FGSM。[表 4，PDF 第 7 页](paper.pdf#page=7)。
9. **Fig 1(b) 的配置与数字对不上表 2**：图注说「based on TI-DIM」，图中 Mix 的 CNN 目标 SVRE/AdaEA/SMER 为 73.1/73.3/90.5、ViT 为 41.0/43.0/74.4，而表 2 的混合集成 TI-DIM 均值为 82.0/75.4/95.3 与 55.7/55.6/84.6；图的代理集合与样本数未写。[Fig 1(b)，PDF 第 1 页](paper.pdf#page=1)。
10. **表 3 题注与内容不符**：题注写「with four attack baselines respectively」，表内只有 TIM 与 TI-DIM 两行；目标标签如何选、是否各方法共享均未写；所有方法绝对 ASR 都很低（最高 31.2）。[表 3，PDF 第 6 页](paper.pdf#page=6)。
11. **Fig 3/4/5 只有图没有数值表**：Fig 5 的消融只测 I-FGSM/MI-FGSM/TIM、只对 3 个对抗训练目标取均值，没有对 K、权重学习率、奖励变换的敏感性实验，也没有在 ViT 或混合集成上做消融；柱高不能当精确数值引用。[Fig 3–5 与 §4.5，PDF 第 8 页](paper.pdf#page=8)。
12. **没有白盒成功率**：所有表只报黑盒目标 ASR，未报对抗样本在 4 个代理上的白盒成功率，无法确认迁移提升没有以牺牲白盒有效性为代价。[表 1–4，PDF 第 5–7 页](paper.pdf#page=5)。

## R3 引用

1. **「随机小批量」不是「一批模型」**：每个内层步只选 1 个代理 f_{ξ_k} 算梯度，K 步内遍历（随机或顺序）全部 M 个代理；「mini-batch」在这里指每次只用一个代理的梯度，不是一次取多个代理的子集。[§3.2，PDF 第 4 页](paper.pdf#page=4)；[Fig 5(a)，PDF 第 8 页](paper.pdf#page=8)。
2. **「强化学习」按原文措辞引用时要加限定**：原文称「reinforcement learning / reward」，实际更新是 SGD(lr=0.02) 作用于 J_R=−ln(R)；引用时写「作者称 RL，实为奖励驱动的权重 SGD」，不要写成「用策略梯度训练集成」。[§3.3，PDF 第 4–5 页](paper.pdf#page=4)；[§4.1 Parameters，PDF 第 6 页](paper.pdf#page=6)。
3. **三种攻击/集成术语不要混**：原文定义 1) homogeneous attacks based on homogeneous ensemble（CNN 集成→CNN 目标）、2) heterogeneous attacks based on homogeneous ensemble（CNN 集成→ViT 目标）、3) heterogeneous ensemble（Mix，CNN+ViT 代理）。「heterogeneous attack」指目标异构，「heterogeneous ensemble」指代理混合。[§1，PDF 第 2 页](paper.pdf#page=2)。
4. **表 1 的「Average」是三组防御各自组内平均**：对抗训练组（3 个模型）、输入变换组（6 个）、鲁棒 ViT 组（3 个）；不是 12 个目标的总平均。[表 1，PDF 第 5 页](paper.pdf#page=5)。
5. **表 2 的代理是混合 4 模型**（Res-18、Inc-v3、ViT-T、DeiT-T），不是表 1 的 4 个 CNN；两张表不可直接横比。[表 1–2，PDF 第 5–6 页](paper.pdf#page=5)。
6. **表 4 只比 AdaEA、只用 MI-FGSM**，且各行的代理集合不同；引用「集成数越多增益越大」时必须同时写出该行用的模型集合。[表 4，PDF 第 7 页](paper.pdf#page=7)。
7. **K 的取值**：原文「The internal loops K are four times of model number」，M=4 时 K=16；表 4 的 M=3/4 按同一规则推 K=12/16（原文未逐一列出）。[§4.1 Parameters，PDF 第 6 页](paper.pdf#page=6)。
8. **参数**：ε=16/255，T=10，α=ε/10，动量衰减 1.0，平移核 5×5，β=α，内层衰减=外层衰减，权重 SGD lr=0.02；「ImageNet-compatible datasets [30]」按原文引用，不补张数。[§4.1，PDF 第 5–6 页](paper.pdf#page=6)。
9. **Fig 3 的 SSIM 是「相对原图注意力图的相似度」**，越低表示改变越大；SMER 末步 0.4274–0.5151 vs SVRE 0.7112–0.8231，首步两边互有高低，不能只说「SMER 首步也更低」。[Fig 3，PDF 第 8 页](paper.pdf#page=8)。
10. **表 4 与正文的 13.9 差 0.1**：正文写三类集成最多领先 AdaEA 12.5%、18.1%、13.9%，表 4 的 Mix 最大差是 85.7−71.7=14.0；表 1 的 MI-FGSM 输入变换组 SVRE→SMER 为 65.4→81.6=16.2，正文写 16.1。引用以表为准并标口径差。[§4.2 与 §4.5，PDF 第 6–7 页](paper.pdf#page=6)。

## R5 禁止

1. **禁止把 SMER 的增益写成「同算力下优于 Ens/SVRE/AdaEA」**；原文没有报算力，SMER 每个外层迭代有 K=4M 个内层步，算力约为基线 4 倍。
2. **禁止把「reinforcement learning」转述成「用策略梯度/价值函数学习集成权重」**；原文实际是标量奖励经 J_R=−ln(R) 后做 SGD。
3. **禁止把表 2 的 I-FGSM 结果写成「SMER 在所有 ViT 上都优于 AdaEA」**：ViT 均值 75.6 vs 75.4（+0.2），Swin-S 63.5 低于 AdaEA 66.6。
4. **禁止把表 4 的「集成数越多增益越大」当作受控结论**：各行的模型集合不同，集成数与模型身份混杂。
5. **禁止把表 1 的「Average」写成 12 个目标的总体平均**；它是三组防御各自的组内平均。
6. **禁止把 Fig 1(b) 的数字当作表 2 的汇总或与表 2 混用**；图的代理集合未写，数字与表 2 不一致。
7. **禁止把 4 个代理上的黑盒 ASR 当成「白盒也成立」**；原文没有报白盒成功率。
8. **禁止在原文块内修正公式/算法的不一致或正文的 16.1/13.9**；差异留在速览「待核」，原文不可编辑。
