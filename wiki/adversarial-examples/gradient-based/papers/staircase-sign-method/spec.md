---
type: Spec
title: staircase-sign-method · 本层规则
description: S2M 的归属边界（只改 sign 归一化为按 |梯度| 百分位的阶梯权重，归 gradient-based）、算力基本对齐、单次无种子、Proposition 1 证明不严谨、12.8%/17.1% 复算不符、算法 1 伪代码与附录表标签问题。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-29T22:15:00+08:00
review_after: 2027-06-01
---

# staircase-sign-method · 本层规则

全库通用规则见 [spec](../spec.md)；方向判据见 [方向层](../../spec.md)。本层只写这篇论文特有的边界：归属、单次运行、证明与复算问题、伪代码与附录表的笔误。

## R4 归属

进本层的是本文的原文分节、表 1–5 与附录表 6–9、Fig 1–7、算法 1、速览与归档图片——可被引用的一手对象及其入口。归 `gradient-based`，判据落到具体行为：

- **改动落在 sign 这一步（归一化）**：S2M 不改变梯度 G_t 的求法，也不改损失或输入，只把 `sign(G_t)` 换成 `sign(G_t)⊙W_t`，其中 W_t 由 |G_t| 的百分位分段给出。按方向层 R4「改动落在梯度估计、归一化（L1 归一化、sign）……」进本方向；把这一步拿掉，梯度仍是原来的梯度。
- **不是 advanced objective**：损失仍是交叉熵（目标攻击最小化 J(x*, y*)），Po-FGSM 的 Poincaré 损失只是被套用的基攻击之一。**不进 advanced-objective**。
- **不是 input-transformation-based**：DI2/TI 只是基攻击，S2M 不引入新的输入变换。**不进 input-transformation-based**。
- **不是 ensemble-based**：§3.4 的 logits 等权集成沿用 MI-FGSM [5]，把代理数降到 1 后 S2M 的结论仍成立（附录表 6–9 就是单模型代理的非目标实验）。**不进 ensemble-based**。
- **与同方向 [NI-FGSM](../nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/spec.md) 的边界**：NI/SI 改的是梯度估计点（前瞻）与输入尺度副本；S2M 改的是「梯度→扰动」的映射（符号归一化加权的阶梯化），不碰梯度估计点。
- **与同方向 [MI-FGSM](../boosting-adversarial-attacks-with-momentum/spec.md) 的边界**：MI 改的是历史状态（动量累积）；S2M 不看历史状态，只看当前步 |G_t| 的百分位；两者可叠加（M-DI2-FGS2M、T-Po-M-DI2-FGS2M）。

不进本层的是「阶梯权重让更新方向更接近受害模型梯度，因而迁移性更高」这个一般性因果判断。Fig 3 与 Fig 6 只有余弦相似度的相关性证据，写成因果结论属超出原文，应进 `thoughts/`。

## R2 不算证据

1. **单次运行、无种子/方差/误差棒**：全部表格为 1000 张图像的单次结果，未报重复次数或标准差；表 1 的 MI Hold-out 均值 3.6→3.8、表 2 的 P-T-DI2++ 52.7→56.7 这类小差值没有噪声尺度。[§4.1，PDF 第 5 页](paper.pdf#page=5)；[表 1–2，PDF 第 7–8 页](paper.pdf#page=7)。
2. **摘要与结论的 12.8% 复算不出**：表 2 的 Hold-out 均值差为 35.93−24.78=11.15，表 3 为 43.81−31.61=12.21，两表合并 11.76；12.8 恰等于表 3 的 T-Po-M-DI2 行 21.9→34.7。[摘要，PDF 第 1 页](paper.pdf#page=1)；[§5，PDF 第 9 页](paper.pdf#page=9)；[表 2–3，PDF 第 8 页](paper.pdf#page=8)。
3. **§4.2 的 17.1% 对不上表 2 与 Fig 4(c)**：T-DI2-FGS2M 相对 T-DI2-FGSM 在表 2 的 Ensemble 列为 56.5→78.1（+21.6），Fig 4(c) 曲线也约 56→78。[§4.2，PDF 第 6 页](paper.pdf#page=6)；[表 2，PDF 第 8 页](paper.pdf#page=8)。
4. **机制只有相关性证据**：没有直接测梯度估计偏差或梯度方差；Fig 3 是首次迭代、1000 张图平均的余弦相似度（SM 0.64 vs S2M 0.84），Fig 6 是 4 个留出模型上「更新方向 vs 受害模型原始梯度」的余弦相似度（平均高 37.8%）。不能据此断言「方向更准→迁移性更高」。[Fig 3，PDF 第 5 页](paper.pdf#page=5)；[§4.7 与 Fig 6，PDF 第 8–9 页](paper.pdf#page=8)。
5. **Proposition 1 证明不严谨**：式 (6) 把 ‖Σ_t α·sign(G_t)⊙W_t‖_∞ 写成固定像素的 α·Σ_t W^{i,j}_t，忽略同一像素跨步的符号翻转抵消，也把 max 与期望交换；W_t 由 |G_t| 的百分位确定、不是 i.i.d. 均匀随机。‖δ‖_∞≤ε 实际由 clip 保证。[§3.3 式 (6)–(8)，PDF 第 4 页](paper.pdf#page=4)。
6. **「without being more visible」未测**：没有 L2/L∞ 范数分布、SSIM/LPIPS 或感知指标，只有 ε 约束与 Fig 3 的扰动可视化。[摘要，PDF 第 1 页](paper.pdf#page=1)；[Fig 3，PDF 第 5 页](paper.pdf#page=5)。
7. **「computational overhead negligible」未测**：没有墙钟时间或 FLOPs；百分位计算需对每个像素的 |G| 排序/求分位。[§4.2，PDF 第 6–7 页](paper.pdf#page=6)。
8. **算法 1 伪代码有 off-by-one 与初始化问题**：`for t←0 to T`、`for k←0 to K` 应为 T−1 与 K−1；p 只在第 3 行初始化一次（p=100/K）、内层 `p=p+τ` 不重置，按字面跑第二个外层迭代时 p 会超过 100。[算法 1，PDF 第 5 页](paper.pdf#page=5)。
9. **表 1 的 AVG 舍入不一致**：T-DI2 的 Hold-out 均值 11.65 记 11.6，T-Po-M-DI2 的 33.65 记 33.7。[表 1，PDF 第 7 页](paper.pdf#page=7)。
10. **附录表 9 行标签错、表 8 有异常值与例外**：Table 9 题注说 crafted via Res-152，表左侧行标签写「IncRes-v2」；表 8 的 DI 行出现「54.38」两位小数；表 8 的 MI 在 Inc-v3 上 76.1→75.8（−0.3），与附录 C「consistently outperform」不符。[表 8–9 与附录 C，PDF 第 13 页](paper.pdf#page=13)。
11. **表 1 与表 2/3 不可横比**：表 1 是四个正常模型四选三（3 模型集成），表 2/3 是 9 个模型取 8（含对抗训练模型）。[表 1–3，PDF 第 7–8 页](paper.pdf#page=7)。

## R3 引用

1. **S2M 只改 sign 这一步**：G_t 的求法与基线相同，W_t 由 |G_t| 的百分位分段给出（W_t∈[1/K, 2−1/K]）；K=1 退化为原 SM，论文中所有 S2M 结果取 K=64。[§3.3 式 (3)–(5)，PDF 第 4 页](paper.pdf#page=4)。
2. **「10 种 FGSM 族」的名单**：表 1 为 I、MI、DI2、TI、Po、PI、M-DI2、T-DI2、T-Po-M-DI2、P-T-DI2；§4.3 正文只列 9 个（漏 PI-FGSM）。[表 1，PDF 第 7 页](paper.pdf#page=7)；[§4.3，PDF 第 7 页](paper.pdf#page=7)。
3. **组合名沿用前作，本文未给全称**：P（PI，patch-wise）、T（TI，translation-invariant）、Po（Poincaré 损失）、M（momentum）、DI2（DI-FGSM）；附录把 DI2 写回 DI-FGSM。[§4.1，PDF 第 5 页](paper.pdf#page=5)；[附录 A，PDF 第 12 页](paper.pdf#page=12)。
4. **指标口径**：Ensemble = 对集成整体的白盒成功率；AoE = 各白盒模型成功率的平均；Hold-out = 留出黑盒模型的成功率（即迁移性）。[§4.1 Evaluation Metrics，PDF 第 6 页](paper.pdf#page=6)。
5. **主实验是目标攻击**：ε=16、T=20、α=0.8；非目标攻击在附录（T=10、α=1.6、单模型代理）。目标攻击的 ASR 是「预测为预置目标类」，非目标按惯例是「预测为非真实类」。[§4.1 Parameters，PDF 第 5 页](paper.pdf#page=5)；[附录 A，PDF 第 12 页](paper.pdf#page=12)。
6. **数值精度与平均**：表 1–3 的 AVG 列是 4/3/4 个模型列的算术平均（个别行有舍入不一致）；摘要的 5.1% 与表 1 Hold-out 均值差 5.06 一致，12.8% 与表 2/3 复算不符。[表 1–3，PDF 第 7–8 页](paper.pdf#page=7)。
7. **Fig 3 与 Fig 6 的余弦相似度**：Fig 3 是首次迭代、1000 张图平均、对扰动归一化到 [0,1] 后算的（SM 0.64、S2M 0.84）；Fig 6 是四个留出模型上「代理更新方向 vs 受害模型原始梯度」的柱（+38.1%/+38.6%/+38.1%/+36.2%，平均 37.8%）。[Fig 3，PDF 第 5 页](paper.pdf#page=5)；[Fig 6，PDF 第 9 页](paper.pdf#page=9)。
8. **表格题注的「-」**：表 1–2 的列名「-Inc-v3」等表示该模型是留出模型，不是排除该模型。[表 1–2，PDF 第 7–8 页](paper.pdf#page=7)。

## R5 禁止

1. **禁止把 S2M 写成「改损失 / 改输入变换 / 改集成」**；它只改 sign 这一步，Po/TI/DI2 与集成都是被套用的基攻击。
2. **禁止把摘要/结论的 12.8% 当作表 2/3 的汇总引用**；需同时写出复算值（11.15 / 12.21 / 合并 11.76）或标待核。
3. **禁止把 §4.2 的 17.1% 当作表 2 的数值引用**；表 2 与 Fig 4(c) 都是约 21.6 点。
4. **禁止把 Proposition 1 写成「S2M 保证到达 ε 球边界」**；其前提是 W_t i.i.d. 均匀，证明忽略了符号翻转与 max/期望交换，实际靠 clip。
5. **禁止把「not more visible」写成有感知指标支持**；原文没有测 L2/L∞ 分布、SSIM 或 LPIPS。
6. **禁止把「梯度估计更准」写成已直接测量的机制**；Fig 3 与 Fig 6 只有余弦相似度的相关性。
7. **禁止把表 1 与表 2/3 横比**；代理集合与模型数不同（4 选 3 vs 9 取 8）。
8. **禁止把「consistently outperform」写成无例外**；附录表 8 的 MI 在 Inc-v3 上 76.1→75.8。
9. **禁止在原文块内修正算法 1 的循环边界、p 的初始化、表 9 的行标签或表 8 的 54.38**；差异留在速览「待核」，原文不可编辑。
