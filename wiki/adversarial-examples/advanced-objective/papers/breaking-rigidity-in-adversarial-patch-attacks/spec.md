---
type: Spec
title: breaking-rigidity-in-adversarial-patch-attacks · 本层规则
description: 只记录 SmuDPatch 的可变形 mask 约束（N=25 径向样条轮廓、固定 2500 px 面积）与两阶段形状-纹理优化在本论文页内如何被引用；DAPatch/白盒列/无附录的细节不得越用。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-16T10:30:00+08:00
review_after: 2027-06-01
---

# breaking-rigidity-in-adversarial-patch-attacks · 本层规则

全库通用规则见 [spec](../spec.md)，方向规则见 [papers/spec](../spec.md)。本层只约束 SmuDPatch 这一篇的页面。

## R4 归属

**进本层**：把补丁的**扰动支撑（mask）从固定方形/圆形改为可变形平滑轮廓**这一约束改动——N=25 个等角锚点、径向向量 r、向心 Catmull-Rom 样条闭合轮廓 μ_con、二值 mask μ、面积归一化到 2500 像素（≈5%，式 (1)–(7)）；以及由此产生的两阶段序贯优化：进化形状搜索（30 个体×20 代、fitness=1/(L_shape+ε)，式 (8)–(10)）与固定形状后的纹理优化（式 (11)：对 3 个代理 ViT/ResNet50/MobileNetV2 的交叉熵求和，随机仿射 EOT，2000 epochs、lr=1）。目标是常规 targeted 交叉熵、无新增损失项、无特征层目标、无独立权重。

**不进本层**：

- EOT 随机仿射 A（旋转 ±π/8、平移 ±68 px、缩放幅度未给）是物理鲁棒化的标准工具，不是论文的主要改动；与 input-transformation 方向有术语交叉（每次 epoch 发生变换），**引用时必须标明此交叉，但不得把本文写成输入变换方法**；同理不得把 Table 1 的 3 模型集合当作集成方法贡献，3 代理只是攻击配置（ensemble-based 交叉）。
- DAPatch [7]、Pintor [36]、NAPGuard/AdvPatchXAI、LLaVA-NeXT、SAM-3、NASNet/VGG16 的检测结果是外部对照/防御评测，机制不属于本层；进本层的只有 Table 1/2/3、Fig. 1–4 中能回到约束/两阶段优化的数字。
- VLM 检测提示词、COCO OOD 数据、物理世界拍摄协议只写在 `experiment.md` / `digest.md`，不当本层目标函数证据。

判据：固定 mask（例如换成同样 2500 px 的圆形）后，式 (11) 与优化流程仍是普通通用补丁攻击；SmuDPatch 的主张「可变形平滑形状使攻击更强/更难被检测」依赖的是**扰动支撑的几何约束**，因此归 advanced-objective 的约束集合项。若抽掉的是形状搜索本身（只保留纹理梯度），那只剩常规 patch attack；若只讨论进化/梯度求解器细节而不涉及 mask 约束，则不进本方向（也不进 gradient-based，后者只改梯度估计而不改被优化对象）。

## R2 不算证据

1. **把 Table 1 的 DAPatch 列当同设定基线**。原文明确 DAPatch [7] 是逐图（per-image）局部优化形状+纹理，SmuDPatch 是跨图通用补丁；ResNet50 的 28.5 vs 66.9 鲁棒精度、62.1 vs 3.5 ASR 主要是通用 vs 局部设定的差异（作者自己也解释 DAPatch 在 universal 设置下失效）。不能写成「同预算/同迁移设定下 SmuDPatch 比 DAPatch 更优」。
2. **把 15 列 Table 1 的均值或「15 个模型」当跨模型迁移证据**。前 3 列 ENS（MobileNetV2、ResNet50、ViT）是优化时见过的代理；按域 R2.3 白盒与黑盒要分开报。我的复算：3 个 seen 的平均 ASR 42.23，12 个 unseen 仅 11.09（0.2–1.3 的列不少）；全表 SmuDPatch ASR 17.32 不能当黑盒迁移率。未见列中没有 Transformer（唯一 ViT 是代理），「对 transformer 有效」只能算白盒结果。
3. **只在 ImageNet 同数据集内评测**。训练/优化图与测试图均来自 ImageNet 验证集（5000 张），按域 R2 的「同一数据集内迁移不算迁移证据」处理；COCO 只用于 OOD 检测/目标检测，不是跨数据集分类攻击。无 targeted/untargeted 对照（只有 targeted）。
4. **拿 ASR 与鲁棒/干净精度互推，或把 ASR 当无条件成功率**。原文只写「success rate of the attack in fooling a model」，无定义式；Table 1 中 Clean−Robust 与 ASR 对不上（ENS MobileNetV2 71.9−31.6=40.3 vs ASR 44.2；ResNet50 76.7−28.5=48.2 vs 62.1；Wong [53] 53.5−38.4=15.1 vs 0.2；DAPatch 1.4 vs Clean−Robust 11.4），100−Robust 也不等于 ASR。引用 ASR 只能照抄并标「定义未给」，不得用 100−Robust 替代。
5. **无种子/方差/重复的单次数值当作显著或可复现**。全表、柱图、物理实验、SAM-3、目标检测都未报种子、标准差、误差条或重复次数；不能写 significantly、consistently 或计算显著性。
6. **把 Fig. 3/Fig. 4 的柱高当精确数值或混并对照**。Fig. 3（Pintor [36]）与 Fig. 4（检测/分割）无数字表、无误差条；正文只给个别数字（如 765 vs 1704、mAP 45.97 vs 64.07）。Fig. 3 的基线优化协议/预算未知，不能与 Table 1 的 DAPatch/Circle 数字合并排序。
7. **检测/防御指标当攻击迁移证据**。NAPGuard mAP、AdvPatchXAI 检出、LLaVA-NeXT 检出计数、SAM-3 mIoU、NASNet/VGG16 检测准确率衡量的是检测器表现，受检测器训练形状与阈值影响，不能换算成攻击成功率或「可迁移」。
8. **物理世界 120 图实验当未见模型迁移**。4 物品 ×10 补丁 ×3 旋转平移 =120 图，且只测 ResNet50、MobileNetV2、ViT 这 3 个代理（均为 ENS）；不是未见模型，也无重复/方差。只能当「在 3 个已知代理上有物理打印效果的初步展示」。
9. **把未归档附录的说法当已核事实**。原文 §3.2/§4/§5.5/§5.6/§5.7 多处「见附录」，但归档 PDF 只有 19 页、到文献 [66] 结束、无 appendix；样条闭式、8%/10% 面积、COCO OOD 训练、自然度可微变体（软 mask/平滑正则/联合优化/Laplacian 混合）的细节与数字都**不能**从本 PDF 核，也不能自行补全。
10. **把 NAPGuard 差值算术照抄**。45.97 与 64.07 的绝对差为 18.10 点，不是正文写的「14.1% lower」；相对降幅也约 28.25%，也不等。引用时照录原文并注明与算术不符（见 digest 待核）。

## R5 禁止

1. **把 SmuDPatch 写成「迁移攻击方法」并按域 R2 的三条跨架构/跨分布迁移门槛放行**：它只在同数据集、且 15 列中 3 列是白盒代理；黑盒证据仅 12 个未见模型且平均 ASR 11.09。引用迁移结论必须带上这个分组与限制。
2. **把白盒代理列与外推的黑盒均值混写**：Table 1 的 ENS 3 列不能当作 transferability 结果；写「跨架构」时不得把 ViT 列为未见目标。
3. **把 DAPatch 的逐图局部优化与 SmuDPatch 的通用设定当同预算比较，或用「SOTA」代替判断**（域 R5.3）。可写「论文称优于 DAPatch/Circle」，不可写「比 SOTA 高 N 点」。
4. **替作者补全附录或未报告的细节**：N=25 已给，但 σ、内层优化步数/学习率、batch size、缩放幅度、像素裁剪、ASR 定义、seed、墙钟/FLOPs 未给就不填；§5.7 的「有效」只能写作者定性说法。
5. **抹平表内/文本间矛盾**：ASR 与 Clean−Robust 不一致、NAPGuard 14.1% vs 18.1 点、LLaVA-NeXT 把 1704 归 Pintor [36] 而图例为 Ojaswee [35]、Table 1 「ConvNext-L」与正文「ConvNeXt」不一致——按原文照录并在 digest 待核标注，不就地改数字。
6. **把 `page-01-image-01.png` 的图内文字（LLaVA prompt、NAPGuard 柱上数字）当正文段落引用**；引用图内读数必须同时给出图号与对应正文页码，不能当作独立数字表。
7. **把输入变换 EOT 当作本层机制题目**：随机仿射只在式 (11) 的期望里出现，论文没有研究变换设计；不要按 DIM/TIM 一类的 input-transformation 方法归类或引用其术语。
