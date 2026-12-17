---
type: Spec
title: assets · 本层规则
description: 本篇 11 张资产均为 PDF 内嵌位图（Fig.1–6 的子图），文件名顺序与图号不一致（page-09 前两张是 Fig.6、后两张是 Fig.5）；图为定性/曲线证据，Table 1–5 均为文字可抽表，图读数不可当数值证据。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-17T15:46:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [知识库宪法](../../../../../spec.md)；收录与图表可重取要求见 [论文收录规则](../../spec.md)。

本层只记本篇图表特有的陷阱。

## R4 归属

11 个资产全部是 ingest 从 PDF 抽出的嵌入位图，按图号归属如下（`[我的]` 由渲染图与正文比对确认）：

- **Fig. 1（第 3 页）**：`page-03-image-01.png` = (a) Substitute model，`page-03-image-02.png` = (b) Victim model；热图是「标量投影 vs 余弦相似度」下的预测损失（颜色条），属 §3.1 的快速示意。
- **Fig. 2（第 4 页）**：`page-04-image-01.png`；散点为 ILA（×）与 ILPD 的 1/γ=1.0,…,0.1（深浅色圆点），横轴中间层扰动模长、纵轴受害模型预测损失。
- **Fig. 3（第 5 页）**：`page-05-image-01.png` = (a) 输入梯度余弦相似度随迭代变化，`page-05-image-02.png` = (b) 成功率随迭代变化（含 60–100 步 inset）；四条线为 I-FGSM、Replace ∇_z L、Replace D_i、Replace both。
- **Fig. 4（第 6 页）**：`page-06-image-01.png` = (a) 余弦相似度，`page-06-image-02.png` = (b) 成功率（含 inset）；I-FGSM vs ILPD。
- **Fig. 5（第 9 页）**：**`page-09-image-03.png` = (a) ResNet-50（ImageNet）**, **`page-09-image-04.png` = (b) VGG-19（CIFAR-10）**；横轴 Position，纵轴成功率。
- **Fig. 6（第 9 页）**：**`page-09-image-01.png` = (a) ImageNet ResNet-50**, **`page-09-image-02.png` = (b) CIFAR-10 VGG-19**；横轴 1/γ，纵轴成功率。

`[我的]` 关键陷阱：第 9 页四张内嵌图的文件名顺序不是 Fig. 5 后 Fig. 6，而是 **image-01/02 对应 Fig. 6(a)/(b)，image-03/04 对应 Fig. 5(a)/(b)**；按文件名序号猜图号会把两张消融图对调。Table 1–5 都是文本抽取的表格，不在 assets 内。

## R2 不算证据

1. **Fig. 1 是单设定示意**。用 CIFAR-10 的 VGG-19 代理和故意共享同一 h 的 VGG-19 受害模型，guide 由 10 步 I-FGSM 得到；只有颜色条与一条文字「ILA 余弦相似度约 0.90」，没有全基准统计，不能量化「方向偏离造成多少点损失」。
2. **Fig. 2 只有 1/γ 扫描点与 ILA 一个 ×**。点为 1/γ∈{1.0,0.9,…,0.1}，正文只提 (4.08→4.54) 的损失对比；无逐点数值表，不能当作跨模型性能表。
3. **Fig. 3/4 的阴影不是种子方差**。图注写的是 ten pairs of substitute and victim models 的标准差；且 §4 未明说数据集与 ε（只知步长 ε/100）。「+4.00% at 100 iterations」只能按图读数或正文声称引用。
4. **Fig. 5/6 只有曲线**。层位置（ResNet-50 的「0」到「3-3」等、VGG-19 的 1–16 层）与 γ 消融没有逐点表；正文写出的 53.12% / 前 11 层 >53% / 1/γ=0.1 / 1/γ=0.3 之外的具体数字不存在。
5. **图为示意/曲线，不替代表格**。所有可复算数字（57.06 / 62.82 / 24.66 / 63.23 等）来自正文 Table 1–5，不是从图中读出的。

## R5 禁止

1. **按 `page-09-image-0x` 的文件名顺序对应 Fig. 5/6**。必须按上面的映射写：image-01/02=Fig. 6(a)/(b)，image-03/04=Fig. 5(a)/(b)。
2. **把 Fig. 1/2 的 VGG-19 示意当全基准定量证据**；也不得据颜色条估读成功率或损失差。
3. **给 Fig. 5/6 编造逐点数值**（例如「1/γ=0.2 为 61%」），或把 Fig. 3/4 的阴影写成「种子标准差」。
4. **把 Table 1–5 当作图片资产计数**；资产清单只有 11 个位图文件，表格随章节文本抽取。
5. **重新 extract 时跳过坐标核对**：本篇所有图均已被 ingest 自动嵌入抽取，重抽应以 `extraction.json` 与正文图号映射为准，不要再用 `--figure` 叠加重复裁切。
