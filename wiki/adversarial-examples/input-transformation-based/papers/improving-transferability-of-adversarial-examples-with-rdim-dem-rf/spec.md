---
type: Spec
title: improving-transferability-of-adversarial-examples-with-rdim-dem-rf · 本层规则
description: 本篇按输入变换收录；RDIM/DEM 是每次迭代前向的输入变换，RF 是更新规则改动（不改前向），二者同篇主张，不另立方向。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-17T10:25:00+08:00
review_after: 2027-06-16
---

# improving-transferability-of-adversarial-examples-with-rdim-dem-rf · 本层规则

全库通用规则见 [根 spec](../../../spec.md)；领域门槛见 [领域 spec](../../spec.md)；方向规则见 [方向 spec](../spec.md)。

## R4 归属

**进本层**：按方向 R4 判据——变换在每次迭代的前向里发生，且论文声称它改变了梯度。RDIM 在每次迭代把输入 `resize 到 a×a → pad 到 S1×S1 → resize 回 299×299` 后再前向求梯度（Algorithm 1，PDF 第 7 页）；DEM 对 5 个多样性尺度 `S_k` 的变换图 logits 融合后求梯度（式 (10)，第 8 页）。两者都是改输入以改梯度，归 input-transformation-based。

**同篇但不同类**：Region Fitting（RF，式 (11)，第 8 页）把更新步长 α 换成 ε 并每步 `Clip_ε`，是优化更新规则的改动，**不是输入变换**，不单独构成方向归属；它随 RDIM/DEM 同篇出现，一并记录，不另立 advanced-objective 目录。TIM 的 15×15 高斯核是已有梯度平滑（第 9 页 Algorithm 2 第 7 行），DIM、SIM、MI-FGSM、NI-FGSM 是既有基线，均不作为本篇新贡献。

**不进本层**：无。论文不涉及模型增广、损失构造、特征层扰动。

## R2 不算证据

1. **无种子、无方差的单点**：全篇所有百分比为单次结果，未报种子数、重复次数或 std。RDIM 每次迭代随机采样 `a` 与 pad 位置，是随机方法；Table 6 的 RDIM 增益 +0.40（82.30→82.70）落在噪声带内，不得称「显著提升」或「RDIM 在集成下也有效」。
2. **混杂对照不能单独归给 DEM**：Table 1 定义 SI-TIM = SIM+DIM+TIM+MI-FGSM，DE-TIM = RDIM+DEM+TIM+MI-FGSM；Table 4/5 的 +20.88 / +15.57 同时换了 RDIM↔DIM 与 DEM↔SIM，不能写成「DEM 带来 20.88 点」。DEM 没有单独消融。
3. **5 次前向的算力不对等**：DEM 每步 K=5 次前向，是 TI-DIM 的 5 倍；论文只声称单尺度方法耗时相近、RDIM 与 RF 不加前向，全篇无实测耗时。引用 DE-TIM/DE-NI-TIM 时必须写明「5 尺度/5 次前向」，与 1 次前向方法比时注明算力不对等（方向 R2.1）。
4. **93% 是四模型集成源下的数值**：RF-DE-TIM 的 93.02 来自 Inc-v3+Inc-v4+IncRes-v2+Res-v2-152 等权集成作源、六个黑盒防御的均值（Table 7，第 14 页）；不得与单模型源的 Table 2–5 混比，也不得写成「单模型迁移率 93%」。
5. **同数据集、同架构家族**：只在 ImageNet NIPS 2017 子集内迁移，代理与目标全是 CNN（Inception/ResNet 家族），无跨数据集、无跨架构（ViT 等）测试；按领域 R2.4 不构成完整「迁移性」证据。
6. **防御无 clean accuracy**：六个防御模型（Inc-v3ens3/ens4、IncRes-v2ens、HGD、R&P、NIPS-r3）未报干净精度，ASR 变化不能全归给攻击（领域 R2）。
7. **区间与语句不吻合**：正文「2%~14%」「11%~24%」与逐单元差值（0.8–13.7、8.9–28.7）不符；「Table 2/3/4/5 ... no less than 78%」仅 DE-TIM 打 IncRes-v2 行成立。不得把这两句当范围证据引用。
8. **机器抽取的表格行序错乱**：Table 2–5 的双栏表格被抽取器按行拼成 `TI-DIM TI-RDIM 46.6 59.1 ...` 交错形式，数字以 PDF 第 12–14 页目视表格为准；引用数字须回 PDF 核对，不得按抽取块顺序取数。

## 正向门槛（方向 R2.1/R2.3 落到本篇）

要把「RDIM / DEM / RF 提升迁移性」当论据，须同时给：
- **变换参数**：RDIM 的随机缩放区间 `[S, S1]`（S=299；单尺度 S1 正文未报，官方代码用 500——外部信息）、pad 到 `S1×S1` 的随机位置分布、最后 resize 回 299；DEM 的尺度表 [340,380,420,460,500]（K=5）与权重（正文未报，代码等权 1/5）。
- **每次迭代的变换次数 N**：RDIM 1 次/步；DEM 5 次/步（K=5，不随迭代变化）；TIM 为梯度卷积、不增加前向。
- **随机种子数与重复次数**：正文未报（待核，按方向 R2.2 属缺失）。
- **无变换基线**：TI-DIM（Table 2，49.70）、NI-TI-DIM（Table 3，50.25）、SI-TIM（Table 4，49.79）、SI-NI-TIM（Table 5，51.62）；作者称所有攻击超参相同，未给独立复现。
- **变换作用位置**：RDIM/DEM 作用于前向输入（梯度估计点）；TIM 作用于梯度（卷积）；RF 仅改更新步长。

## R5 禁止

1. **把 DE-TIM vs SI-TIM 的增益全归给 DEM**：该对照混杂 RDIM↔DIM 与 DEM↔SIM，只能写「DE-TIM 相对 SI-TIM 高 20.88 点」，不能写「DEM 单独贡献」。
2. **把 93% 写成单模型迁移率**：引用 RF-DE-TIM 的 93.02 必须同时带「四模型等权集成源、六防御均值、单次」。
3. **补原文没有的量**：不补种子数、不复算 clean accuracy；正文漏报的 S1 与 ω_k 若引用官方代码须标明「代码默认，非论文原文」，不得直接写成论文设置。
4. **改 `pdf-extraction` 块**：Table 2–5 在试验章节抽取块中行序错乱属提取事实，保留原样，只在 digest 注明按 PDF 重算；不手改块内数字或搬动表格。
5. **把「78% 下限」推广到全表**：仅 Table 4/5 的 DE-TIM 打 IncRes-v2 行最小 78.2 成立；Table 2/3 多数单元低于 50%。
6. **把 RF 写成输入变换**：RF 是更新规则改动（α→ε），归因时说清「更新规则」而非「变换」，不与 RDIM/DEM 混为一谈。
7. **把 DE-NI-TIM 的异常当结论**：Table 7 中 DE-NI-TIM 均值 76.73 比 DE-TIM 低 13.57 点，论文未解释；只记录为待核，不据此推断「NI 对 DEM 有害」或「DEM 与 NI 不兼容」。
