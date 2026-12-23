---
type: Digest
title: 速览：Improving the Transferability of Adversarial Examples with Restructure Embedded Patches
description: 'SAPR 在每次前向传播以概率 P 重排 ViT 注意力层的 embedded patches、打乱 patch 间连接；ImageNet 1000 张、ε=16、T=50、ℓ∞、MIM/DIM/SIM 三基线下，四白盒 ViTs 对 3 个黑盒 ViTs 平均提升 {MIM 20.80%、DIM 15.44%、SIM 26.12%}、对 6 个 CNN/MLP 提升 {MIM 16.74%、DIM 18.78%、SIM 25.00%}，但无纯基线对照、随机性未报种子、概率 P 逐模型手挑。'
status: draft
coverage: full
paper_title: Improving the Transferability of Adversarial Examples with Restructure Embedded Patches
generated:
  by: workbuddy/agent
  at: 2026-12-20T18:40:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-18T00:00:00+08:00
---

# 速览：Improving the Transferability of Adversarial Examples with Restructure Embedded Patches

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 1000 张（全部被所选模型正确分类）、ε=16、T=50、ℓ∞、untargeted、MIM/DIM/SIM 框架、单白盒 ViT 的设定下，SAPR 在每次前向以概率 P 重排注意力层的 embedded patches，四个白盒 ViTs（T2T-vit-24 / ViT-B/16 / DeiT-small / Swin-L）对 3 个黑盒 ViTs 的平均 ASR 提升按我复算为 **MIM +20.80、DIM +15.44、SIM +26.12 点**，对 6 个 CNN/鲁棒 CNN/MLP 为 **MIM +16.74、DIM +18.78、SIM +25.00 点**。摘要另称对 SOTA 的 SE 方法平均黑盒 ASR 高 9.71%、与 SE 组合后高 19.35%。`[我的]` 增益缺少「同更新规则、关闭重排」的无变换基线，随机重排未报种子，且 P 逐模型手挑，按方向 R2 只能作趋势引用。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单模型，11 个白盒 ViTs：T2T-vit-24/19、ViT-B/16、ViT-L/32、DeiT-tiny/small/B/16/distilled-small、Swin-B/L/T；Table 1 只用其中 4 个（T2T-vit-24、ViT-B/16、DeiT-small、Swin-L）作白盒 | [§4，PDF 第 3 页](experiment.md) |
| 评测模型 | 异构黑盒：VGG16、ResNet50、RepVGG-A0、AdvEfficientNet-b0（鲁棒）、T2T-vit-19、ViT-L/32、DeiT-tiny、Mixer-B/16、SwinMLP-T/C6；§4.1 的 P 扫描另称在 60 个黑盒上取均值 | [Table 1，PDF 第 4 页](experiment.md)；[§4.1，PDF 第 4 页](experiment.md) |
| 数据集 | ImageNet 1000 张，全部被所选模型成功分类；无 train/val 划分说明 | [§4，PDF 第 3 页](experiment.md) |
| ε / 步数 / 步长 | ε=16、T=50、ℓ∞，原文未写「/255」；步长 α 未给数值 | [§4，PDF 第 3 页](experiment.md)；[Algorithm 1，PDF 第 3 页](method.md) |
| 基线 | MI-FGSM（MIM）、DI-FGSM（DIM）、SI-FGSM（SIM），各自 +Ours；SOTA 对照为 self-Ensemble（SE），Token Refine（TR）因需 ImageNet 调参不比 | [§4，PDF 第 3 页](experiment.md)；[§4.4，PDF 第 5 页](experiment.md) |
| 计算预算是否对齐 | 三方（MIM/DIM/SIM）与各自 +Ours 同 T=50、同 ε；SAPR 只重排已有 patch 序列、不增前向次数，故组合前后查询数相同；但 MIM/DIM/SIM 三者本身每步前向数不同（DIM/SIM 含随机变换/尺度集成），彼此横比未对齐 | [Algorithm 1，PDF 第 3 页](method.md)；[§4，PDF 第 3 页](experiment.md) |
| 无变换对照 | **Table 1 无「P=0 / 关闭重排」行**；每行是某基线与其 +Ours，可作「开/关重排」的近似对照，但缺纯 MIM/DIM/SIM 在相同随机种子下的独立基线 | [Table 1，PDF 第 4 页](experiment.md) |

## 方法

- `[作者]` **自注意力 patch 连接**：ViT 第 l 层注意力接收嵌入块输出 O^(l−1)，经 Linear 得 Q,K,V，注意力图 A=softmax(Q·Kᵀ/√d_k) 编码 patch 间连接，输出 O^(l)=A·V。→ [§3，式 (1)(2)，PDF 第 2–3 页](method.md)
- `[作者]` **随机重排**：对每个注意力层采样 p_l∼N(0,1)，若 p_l≤P 则对该层输入的 embedded patches 做随机重排（打散整条 patch 序列再随机组合），否则不操作；p_l 在**每次前向传播**重采样。→ [§3，式 (3)(4)，PDF 第 3 页](method.md)
- `[作者]` **动机**：重排让注意力图 A 获得更多样的 patch 连接，避免在少数 patch 上过拟合、把全局 patch 纳入迁移；并使 ViT 在攻击中把兴趣区保持在目标物体上，产生更高迁移与更高图像质量的对抗样本。→ [§3，PDF 第 2–3 页](method.md)
- `[作者]` **优化问题**：argmax J(F(x_ori+δ, P), y)，s.t. ‖δ‖∞<ε；J 为交叉熵，δ 为扰动；可与任意基于梯度迁移的方法组合。→ [§3，式 (5)，PDF 第 3 页](method.md)
- `[作者]` **算法**：T 轮循环，每轮重采样各层 p，算 `output=F(x_adv,P)`、`g=∇_δ J(output,y)`、`x_adv=clip(x_adv+α·g)`。→ [Algorithm 1，PDF 第 3 页](method.md)
- `[我的]` **归属**：重排发生在每次迭代的前向里、直接改变梯度所见的 patch 排列，且是论文唯一主要改动，按方向 R4 归 `input-transformation-based`；它变换的是 ViT 内部 embedded patches（非输入图像像素），与 DIM/SIM 的像素级变换同属"优化循环内输入变换"族但不改目标函数，故不归 `advanced-objective`；贡献是攻击算法而非"固定算法换模型"，故不归 `model-related`。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 组合 SAPR 提升黑盒 ViTs | 作者给 {MIM 20.08%、DIM 15.44%、SIM 26.12%}；我按 Table 1 的 4 白盒×3 ViT 目标（T2T-vit-19/ViT-L/32/DeiT-tiny）逐格复算 gain 均值为 {MIM **20.80**、DIM 15.44、SIM 26.12}；9 目标 average 列全部精确命中（如 T2T-vit-24 MIM 24.08→43.12） | [Table 1 与 §4.2，PDF 第 4 页](experiment.md) | 单次，未报种子数 | 同 T=50、同 ε，配对基线开/关重排；MIM 的 20.08 与复算 20.80 疑数字调换（待核） |
| `[作者]` 组合 SAPR 提升黑盒 CNN/鲁棒 CNN/MLP | 作者给 {MIM 16.75%、DIM 18.78%、SIM 25.00%}；我按 6 目标（VGG16/R50/RepVGG-A0/AdvEfficientNet-b0/Mixer-B/SwinMLP）复算 {MIM **16.74**、DIM 18.78、SIM 25.00}，命中 | [Table 1 与 §4.3，PDF 第 4–5 页](experiment.md) | 单次，未报种子数 | 同设定配对对照；AdvEfficientNet-b0 为鲁棒模型但未报 clean accuracy |
| `[作者]` 对 SOTA 的 SE 平均高 9.71%、与 SE 组合高 19.35% | 摘要/引言给出这两个数；正文 §4.4 只做定性比较（Fig.2：8 白盒 ViTs 对 VGG16，除 ViT 系列外 SAPR 均超 SE，ViT 系列仍超原方法），未给 9.71/19.35 的来源表 | [Abstract，PDF 第 1 页](abstract.md)；[§4.4 与 Fig.2，PDF 第 5 页](experiment.md) | 单次，数字来源表缺失 | 9.71/19.35 的口径（平均哪些模型/方法）在正文无法核对，只能作作者声称引用 |
| `[作者]` 概率 P 影响迁移，0.15–0.45 最佳 | Fig.3：11 白盒 ViTs 用 MIM 在 60 黑盒上按 P 扫描，P 在 0.15–0.45 提升迁移、过大过小下降；逐模型最优 P 手挑（T2T-vit-24 0.5、ViT-B/16 0.15、DeiT-small 0.3、Swin-L 0.3 等） | [§4.1 与 Fig.3，PDF 第 4–5 页](experiment.md) | 单次，未报种子数 | P 为逐模型手工选择，不是统一超参；换模型需重调 |
| `[作者]` 重排把 ViT 兴趣区对齐 CNN | Fig.4 gradcam：MIM 迭代中兴趣区偏离物体，MIM+Ours 始终聚焦物体与全局 patch、与 ResNet50 兴趣区几乎一致；Fig.5 在 DeiT-B/16 上 MS-SSIM：MIM 0.9586→MIM+Ours 0.9638、DIM 0.9827→0.9836、SIM 0.9534→0.9516 | [§4.4、Fig.4、Fig.5，PDF 第 5–6 页](experiment.md) | 单次可视化；SIM 的 SSIM 反而下降 | 定性观察 + 单图指标，非统计；SIM 组合后图像质量下降与作者「更高图像质量」宣称不完全一致 |

## 局限

- `[作者]` TR 需 ImageNet 精确调参、代价高，故不与之比较（§4.4）；P 需按模型选（§4.1）。
- `[我的]` **无真正的无变换基线**。Table 1 只有「基线 vs 基线+Ours」的配对，没有纯 MIM/DIM/SIM 在关闭重排下与 +Ours 用同随机种子的独立对照；按方向 R2.3 无法把增益干净归给重排本身。
- `[我的]` **随机性未报种子与方差**。p_l 每次前向重排、patch 随机组合，全文未给种子数、重复次数或 std；单次实现的增益可能落在噪声内（方向 R2.2）。
- `[我的]` **概率 P 逐模型手挑**。11 个模型各给一个 P（0.15–0.5），Table 1 四个白盒也各用不同 P；这是逐模型调参而非统一超参，换模型需重调，且调参过程本身可能过拟合到所选黑盒。
- `[我的]` **9.71% / 19.35% 缺来源表**。摘要与引言给出对 SE 的两个提升数，正文只有 Fig.2 的定性比较，无法核对口径；引用时必须注明是作者声称。
- `[我的]` **P 扫描口径不一致**。§4.1 说在 60 个黑盒上取均值，Table 1 只列 9 个目标；两者目标集不同，P 的最优区间未必适用于 Table 1 的 9 目标。
- `[我的]` **图像质量宣称与 SIM 数据冲突**。作者称「更高图像质量」，但 Fig.5 的 SIM+Ours MS-SSIM 0.9516 低于 SIM 的 0.9534；仅 MIM/DIM 上升。
- `[我的]` **1000 张全是可正确分类样本**，与库内多篇一致的选择性采样，未说明随机抽样或覆盖难例，迁移率可能偏高。

## 待核

- `[待核]` 作者写 MIM 在黑盒 ViTs 上提升 20.08%，我按 Table 1 逐格复算为 20.80%（4 白盒×3 ViT 目标共 12 格 gain 均值）；疑为数字调换，引用时以复算值为准并标注冲突。
- `[待核]` ε=16、P 阈值全文未写「/255」；按 ImageNet 常见口径应为 16/255，原文只写 16。
- `[待核]` 步长 α 未给数值，Algorithm 1 只写 `x_adv ← clip(x_adv+α·g)`；无法核对 T=50 的步长设置。
- `[待核]` Restructure 的具体重排方式（打散后是否均匀随机排列、是否可能排回原序、是否跨空间位置）只写「打散整条 patch 序列并随机组合」，无算法细节或代码链接。
- `[待核]` 摘要 9.71% / 19.35% 的计算口径（哪些白盒、哪些黑盒、SE 与 SAPR+SE 的基线）正文未给；Fig.2 是图形无法逐格核对。
- `[待核]` Fig.3 的 60 黑盒目标清单未列出，与 Table 1 的 9 目标关系不明。
- `[待核]` 11 个白盒模型的 P 是作者手挑还是按 §4.1 扫描最优选取，未说明；换随机种子后最优 P 是否稳定未知。

## 覆盖

本文 7 节、12 张图表，覆盖第 1–7 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 3 页）、[Conclusion](conclusion.md)（第 6 页）、[Reference](reference.md)（第 7 页）。
图表：[assets/index.md](assets/index.md)（12 个文件：5 张裁切图 fig1–fig5 + 7 张 PDF 内嵌图 page-*）。
