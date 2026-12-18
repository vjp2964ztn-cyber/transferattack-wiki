---
type: Spec
title: assets · 本层规则
description: 本篇 8 张裁切图与 16 张 PDF 内嵌位图的证据边界；重抽须带齐 figure 参数。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-18T18:34:41+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。

## R4 归属

**归本目录**：8 张按图号裁切的矢量图——fig1-attribution（第 1 页，引言，归因对比）、fig2-integration-paths（第 3 页，方法，五种子路径示意）、fig3-high-curvature（第 3 页，方法，输出流形高曲率示意）、fig4-lbq-baselines（第 4 页，方法，LBQ 与基线样例）、fig5-gradient-cosine（第 4 页，方法，插值点梯度余弦热力图）、fig6-auxiliary-number（第 6 页，实验，N 扫描曲线）、fig7-baidu-api（第 6 页，实验，百度云 API 样例）、fig8-parameter-ablation（第 7 页，实验，λ 与 NR 消融曲线）；以及 16 张 PDF 内嵌位图：page-01-image-01..06（Fig.1 的六张照片/归因碎片）、page-03-image-01（Fig.3）、page-04-image-01..05（Fig.4 的 LBQ 示意与样例）、page-06-image-01..04（Fig.7 的四组样例）。

**不归本目录**：Table 1–7 是正文表格，读数值回章节页，不另裁成图片计数；作者代码仓库与百度云 API 的线上返回不是本目录的一手图表。

## R2 不算证据

1. fig1 与 fig7 是定性可视化，只能说明可视化现象，不能替代 ASR 数值。
2. fig5 的余弦相似度热力图没有配套数值表，不能量化「多样性提升多少」。
3. fig7 中的预测标签与置信度示例不等于正文一句 91.0% ASR；后者只在文字段报告，且基于 100 张。
4. 嵌入位图是裁切图对应区域的原始碎片，与 fig1/fig3/fig4/fig7 不是彼此独立的证据，不重复计数。
5. fig6 与 fig8 的曲线点从图上读数只作趋势判断，精确数值以 Experiment 表 4、表 5、表 6 为准。

## R5 禁止

1. 重抽时必须照抄 `extraction.json` 中的全部 `--figure` 参数，否则裁切图回退为 0 或坐标错误。
2. 不手改任何 PNG，也不删除嵌入位图；要改只能由 `wiki.py extract` 重生成。
3. 不把表格单独裁成图片冒充一手数据表。
4. 不把在线 API 截图或第三方复现图当作库内已核验的证据。
