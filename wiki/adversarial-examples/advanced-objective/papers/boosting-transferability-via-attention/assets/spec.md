---
type: Spec
title: assets · 本层规则
description: 本篇 11 个图表文件：4 张裁切图与 7 张嵌入位图；位图是裁切图的组件，不能当独立证据或遗漏。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-19T21:19:37+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [知识库宪法](../../../../../spec.md)；篇级规则见 [../spec.md](../spec.md)。

## R4 归属

`assets/` 收 PDF 归档出的 11 个文件，分两类：

- **裁切图（4 张）**：`fig1-attention-heatmaps.png`（p2，Fig.1 三种模型注意力热力图）、`fig2-ata-procedure.png`（p2，Fig.2 ATA 流程图）、`fig3-adversarial-image.png`（p7，Fig.3 干净图/ATA 图）、`fig4-lambda-effect.png`（p8，Fig.4 λ 对成功率曲线）。裁切参数是 PDF 左上角为原点的点坐标，写在 `extraction.json` 的 `figure_requests`。
- **嵌入位图（7 张）**：`page-02-image-01/02/05` 是 Fig.1 的热力图组件（ResNet V2、Inception V3 等），`page-02-image-03` 是猫原图，`page-02-image-04` 是 Fig.2 里的卡通图标，`page-07-image-01/02` 是 Fig.3 的两张猫图。这些是裁切图的内部对象，不是独立证据。

## R2 不算证据

1. **热力图当成注意力重叠度的量化**。Fig.1 与各热力图组件只做定性展示（「都看猫脸」），没有 IoU 或相关系数量化，不能据此声称注意力一致。
2. **Fig.4 曲线当精确数值**。λ 扫描曲线在文本层无格值，只有「先升后降」可读；引用具体最优点与差值须回 PDF 第 8 页目视。
3. **Fig.3 的单张样本当统计证据**。只有一张猫的干净图与 ATA 图，用来说明扰动不可见，不能支撑隐蔽性的定量结论。
4. **卡通图标当方法示意**。page-02-image-04 是 Fig.2 的装饰性图案，不承载算法信息。

## R5 禁止

1. **重抽时不带齐 `--figure` 参数**。四条裁切坐标必须与 `extraction.json` 一致，否则裁切图会退回空图或 0 尺寸；重抽命令照抄全部 `--figure`。
2. **手改 PNG 或用外部图替换归档图**。位图须能由 PDF 重新抽取复现。
3. **把嵌入位图当独立图表编号引用**。它们是裁切图的组件，引用应指向 fig1/fig3 裁切图。
4. **删除看似重复的位图**。page-02 的 5 张位图与 fig1 裁切图内容重叠，但属于原始 PDF 对象，保留供回看组件分辨率与拼版关系。
