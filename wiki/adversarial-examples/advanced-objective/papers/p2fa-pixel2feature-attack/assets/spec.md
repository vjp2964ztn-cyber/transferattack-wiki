---
type: Spec
title: assets · 本层规则
description: P2FA 图表层管什么：5 张图的归属、图号与读取边界。未写明的条款继承上级。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-06T17:45:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [宪法](../../../../spec.md)，本篇规则见 [论文层 spec](../spec.md)。

## R4 归属

本篇 `assets/` 存 PDF 抽出的 5 张原图，按 PDF 页码与图号对应：

| 文件 | PDF 页 | 图号与内容 |
|---|---|---|
| `page-01-image-01.png` | 1 | Fig. 1：原图与 FIA/RPA/NAA/DANAA/SFVA/BFA/Ours 的注意力热力图 |
| `page-04-image-01.png` | 4 | Fig. 2：现有特征级攻击（上）与 P2FA（下）的像素空间/特征空间示意 |
| `page-14-image-01.png` | 14 | Fig. 3：步长 λ 消融，横轴 10⁰–10⁶ |
| `page-15-image-01.png` | 15 | Fig. 4：特征扰动次数 T 消融，横轴 1–10 |
| `page-15-image-02.png` | 15 | Fig. 5：特征重要性来源消融，横轴六种攻击 |

Table 1–7 是文本表，原文已逐格落在章节页的 `pdf-extraction` 块内，不另存图片。

## R2 不算证据

1. Fig. 1 是定性热力图，只用于说明「模型关注区域变了」，不能给出成功率或区域占比。
2. Fig. 2 是作者画的机制示意，不是实验记录；证明在 method 的式 (8)–(15) 与附录 A.1。
3. Fig. 3–5 只有曲线没有数值表，按图读数引用；曲线峰值（λ=10⁵、T=3、BFA 重要性）只在 Inc-v3 上得到。

## R5 禁止

1. 禁止把附录 Fig. 3–5 的图注写成正文第 8 页的实验结果——PDF 第 8 页只有文字描述，图片在 PDF 第 14–15 页。
2. 禁止重命名抽出的图片文件；文件名中的页码是重取与核对的定位依据。
