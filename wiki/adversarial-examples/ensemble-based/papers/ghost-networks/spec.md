---
type: Spec
title: ghost-networks · 本层规则
description: Ghost Networks 的归属边界（单基模型侵蚀出的虚拟集成，归 ensemble-based）、表 1 Res-152 异常值、正文 6.70 与表 2 5.70 的口径差、单次运行与 5000 张筛选集的证据限制。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-28T22:25:00+08:00
review_after: 2027-06-01
---

# ghost-networks · 本层规则

全库通用规则见 [spec](../spec.md)；方向判据见 [方向层](../../spec.md)。本层只写这篇论文特有的边界：归属、表 1/表 2 的数字问题、单次运行与筛选评测集、表 3/4 未报配置。

## R4 归属

进本层的是本文的原文分节、表 1–4、Fig 1–6、速览与附录材料——可被引用的一手对象及其入口。归 `ensemble-based`，判据落到具体行为：

- **核心变量是「集成了几个模型」以及「怎么融合」**：单个 ghost（S2）比基模型更差（Res-50 MI-FGSM 17.4 vs 29.4），只有把 10 个 ghost 做 longitudinal ensemble 才超过基模型（S3 39.4）；论文自己的结论是「the number of intrinsic models is essential」。把模型数降到 1，主要结论消失——符合方向层 R4 的「多个模型联合」判据。
- **不是多代理的独立训练集成，而是单基模型的虚拟集成**：所有 ghost 共享同一个基模型的权重，不存储、不训练，只靠 dropout 掩码或跳连缩放系数在攻击时生成。论文明确把它定位为「single-model attack where only one base model is accessible」也可用的集成方法。归 ensemble-based 的理由是「模型数量与融合方式」，不是「换了更强的代理」。
- **不进 model-related**：本文不研究单个代理的架构族、权重来源/版本、输入分辨率或预处理；9 个基模型只是固定设置。也不进 gradient-based：I-FGSM / MI-FGSM 的更新规则未改，ghost 只改变每一步用哪个（被侵蚀的）模型算梯度。也不进 input-transformation-based：侵蚀作用在模型内部特征/跳连上，不是输入变换。
- **与 model-related 的 [FPR](../../../model-related/papers/fpr-forward-propagation-refinement/spec.md) 边界**：FPR 在单个代理的前向阶段改注意力图与 token 嵌入、没有「模型池」；Ghost Networks 的机制核心是「从一个基模型侵蚀出大量虚拟模型，并按迭代轮换融合」。两者都改代理前向，但引用时不要混为同一类。

不进本层的是「ghost 多样性是否真的导致迁移提升」这个因果判断。Fig 5 只给 JSD 相关性证据，可作依据；写成因果结论属超出原文，应进 `thoughts/`。

## R2 不算证据

1. **主结果全是单次运行，无种子数、方差或重复次数**。表 1–4 的差值（Inc-v3 的 I-FGSM 仅 +1.0 点、表 2 的 +4.7/+5.7 点）没有噪声尺度，不能仅凭幅度称显著。[表 1–4，PDF 第 5–7 页](paper.pdf#page=5)。
2. **表 1 的 Res-152 列在 S5 处异常**：60.1/64.9，而同列 S4 为 25.6/41.9，其他五个源模型的 S5 只有 12.3–35.9（I-）/ 28.3–51.4（MI-）。该格被加粗为「同 CC 最高」，但增量 34.5/23.0 点远超其余列（1.5–10.1 点），疑为排印或抄录错误，引用前须标待核。[表 1，PDF 第 5 页](paper.pdf#page=5)。
3. **正文「M5 beats M2 by 6.70」与表 2 不符**：表 2 的 MI-FGSM 为 52.5 vs 46.8，差 5.70；I-FGSM 为 38.3 vs 33.6，差 4.7。引用以表内 5.7 为准，不得照抄 6.70。[§4 Multi-model Attack，PDF 第 6 页](paper.pdf#page=6)；[表 2，PDF 第 5 页](paper.pdf#page=5)。
4. **评测集是按「9 个模型都分类正确」筛出的 5000 张**，这 5000 张上 9 个模型的 clean accuracy 恒为 100%；它不是随机 1000 张子集，迁移率不能直接与别篇的随机子集横比，也不能外推到全验证集。[§4 Experimental Setup，PDF 第 5 页](paper.pdf#page=5)。
5. **表 1 的黑盒平均口径未写明**：题注只写「average black-box attack rate」，未说明是对其余 8 个模型（9 个里排除源模型）还是 9 个全取平均；按设置推定是 8 个。[表 1 题注，PDF 第 5 页](paper.pdf#page=5)。
6. **表 3/表 4 的 `+ours` 未报 ghost 数量、#S/#L 与 CC**，这两张表的提升无法按算力与基线对齐核验。[表 3–4，PDF 第 7 页](paper.pdf#page=7)。
7. **表 4 与表 1–3 不可横比**：表 4 的 ε 从 {4,8,12,16} 随机、α=ε/10、攻击 8 模型加权集成；表 1–3 固定 ε=8、T=10。[§4 NeurIPS 2017，PDF 第 7 页](paper.pdf#page=7)。
8. **表 4 白盒 Inc-v3 一列下降**（97.30→95.48），正文只说「显著提升」，未提这一列；白盒平均的提升来自另外两列。[表 4，PDF 第 7 页](paper.pdf#page=7)。
9. **Fig 5 的 JSD 只覆盖 Res-50 一个架构、每组 3 个模型**，未逐对验证多样性与迁移率的对应；只能作「ghost 输出分布有差异」的辅助证据。[Fig 5，PDF 第 4 页](paper.pdf#page=4)。

## R3 引用

1. **表 1/表 2 的符号别对调**：MT=B 是基模型、M 是 ghost；#S 是每次迭代做标准集成的模型数，#L 是每个分支做 longitudinal ensemble 的模型数，#I 是 intrinsic models 总数，CC 是相对算力（S1=1）。[表 1 题注，PDF 第 5 页](paper.pdf#page=5)。
2. **「single-model attack」指只能访问一个基模型，不是只用一个网络**：S3 用了 10 个 ghost（#I=10），只是共享同一个基模型权重。[§4 Single-model Attack，PDF 第 6 页](paper.pdf#page=6)。
3. **Longitudinal ensemble 与 standard ensemble 不是一回事**：前者第 j 次迭代只攻击 ghost M_j（每步一次前向/反传），后者每次迭代要平均池里所有模型的梯度（每步 N 次）。S3 与 S1 同 CC=1，S4/S5 的 CC=10。[§3 Longitudinal Ensemble 与 Fig 3，PDF 第 4 页](paper.pdf#page=4)。
4. **侵蚀幅度 Λ 不是统一值**：Inc-v3 0.006、Inc-v4 0.012、Res-50 0.22、Res-101 0.16、Res-152 0.12、IncRes-v2 0.08，按「top-1 精度掉约 10%」逐模型选。[§4 Analysis of Ghost Networks，PDF 第 5–6 页](paper.pdf#page=6)。
5. **Table 4 的黑盒/白盒划分**：黑盒是三个防御提交（TsAIL、iyswim、Anil Thomas），白盒是三个官方基线（Inc-v3_adv、IncRes-v2_ens、Inc-v3）。[表 4 与 §4 NeurIPS 2017，PDF 第 7 页](paper.pdf#page=7)。
6. **epsilon 与步长的单位未写**：§4 只写 ε=8、α=1，未写 /255 或像素值。[§4 Parameter Specification，PDF 第 5 页](paper.pdf#page=5)。

## R5 禁止

1. **禁止把 ghost networks 写成「多个独立训练模型的集成」**；它们共享同一基模型权重、不存储、不训练，是虚拟模型。
2. **禁止照抄正文「M5 比 M2 高 6.70」而不标表 2 的 5.70**。
3. **禁止把表 1 的 Res-152 列 60.1/64.9 当作已验证结果引用**而不加异常值说明。
4. **禁止把表 4 的挑战赛数字与表 1–3 的固定 ε=8 结果横比**。
5. **禁止把「single-model attack」读成「只用一个网络」**；S3 的 #I=10。
6. **禁止把 5000 张筛选集的攻击率写成「ImageNet 验证集上的迁移率」**而不提筛选条件。
7. **禁止在原文块内修正表 1 的 Res-152 异常值或正文的 6.70**；差异留在速览「待核」，原文不可编辑。
