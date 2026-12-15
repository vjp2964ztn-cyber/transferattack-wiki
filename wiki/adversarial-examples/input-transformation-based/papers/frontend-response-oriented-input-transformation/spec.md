---
type: Spec
title: frontend-response-oriented-input-transformation · 本层规则
description: FRO 在本库里怎样算证据：表 1 的 CWT 行与表 3 的 SID 行逐格相同，引用任何 CWT/SID 数值前必须交叉核对；Transformer 上的出界增益与 CNN 上的入界增益不可混写；前端响应是诊断而非机制。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-06T14:08:19+08:00
review_after: 2027-06-01
---

# frontend-response-oriented-input-transformation · 本层规则

全库通用规则见 [spec](../spec.md)；本方向判据见 [上级方向页](../spec.md)。本层只写这篇论文特有的判据：增益的结构性、前端响应框架的效力、表 1 与表 3 的转录冲突，以及两套标题带来的引用陷阱。

## R4 归属

**进本层**：FRO 的原文分节、五张表、七张图与速览——即可被引用的一手对象及其入口。

**不进本层**：

- 「增益到底来自分块算子还是投影算子」「前端响应多样性是否真的解释了迁移性」「参数最优点是否随 N 移动」这三类判断。它们写进 `thoughts/`，用 `related` 指回 `method.md` / `experiment.md`，不在这里就地下结论。
- CWT 论文的任何内容。CWT 是 FRO 的基线之一，但归属在 `papers/component-wise-transformation/`；本层只在「跨篇比较需重算」这一意义上引用它，不复制它的页面。

判断边界：本层的表值与图值可以引用；由表值推出的机制解释只能作为 `[我的]` 判断。

## R2 不算证据

1. **五块平均的黑盒均值不能单独引用**。FRO 的领先是分层的：ResNet-18 代理块 CNN 侧逐格 +0.1 到 +2.4 点、ViT 侧 +6.2 到 +8.2 点；Inception-v3 块 ViT 侧最高 +12.4 点；ResNet-101 块几乎全部在 ±1.3 点内；ViT 代理块 FRO 平均 85.89% 反而低于 SID 的 86.68%。引用「FRO 平均高 3.83 点」而不给这个结构，等于把 Transformer 上的出界增益摊平到 CNN 上的入界增益里。**必须同时给出代理块、受害模型架构与逐格差值。**
2. **单点差值与抽样噪声同量级时不得写成方法效果**。1000 张上单个 ASR 的 95% 未配对半宽约 ±3 点（p≈0.5 时 ±3.1，p≈0.95 时 ±1.35）。表 1 的 CNN 侧差值多数落在这一带内；只有 Transformer 侧的 +6.2 以上、以及 Inception-v3 块 ViT 列的 +12.4 明显出界。全文单种子、无方差，方向 R2.2 不满足，因此任何差值都不能报显著性。
3. **表 4 的 Gap/Corr 排序不是机制证据**。它是 6 个方法各一个标量的跨方法相关：n=6，且排序与迁移率排序不一致（SIA 的 Gap 0.1158 优于 OPS 的 0.1263，但 RN-18 块平均迁移率 78.53% 低于 OPS 80.58%；OPS 的 Corr 最高却不是最强方法）。诊断只取 ResNet-18 `layer1.0.conv2` 与 ViT-B/16 `blocks.0` 一层一对，无层位置消融。可以引用「FRO 的 Gap Mean 最低」这个观测，不能引用「因此迁移性来自前端响应多样性」这个因果。
4. **表 3 的 N 扫描不是等 BP 的 T×N 分配对照**。T 固定为 10，只动 N，回答的是「同一 N 下谁更强」。它不回答「同样的 BP 总量该分给 T 还是 N」，不能作为 H-0002 的证据。
5. **表 5 的耗时不能当作「同 N 即同算力」的证明**。它恰好证反：N=101 时 FRO 1.85 s/图、SID 39.52 s/图，差 21 倍。同 N 只对齐了「按 N 计的反传次数」，没对齐每个视图的工作量。
6. **正文与表格对不上的三处数字不能引用**。§4.3 的「31 个 block-wise 最佳」与表格加粗不符：按字体层判定，表 1 的加粗在 **55/55 列**上与块内逐列最大吻合，FRO 占 **38 格**（独占 37，另 1 格与 SID 并列于 ViT 代理块 Inc-v4 的 86.3）。§4.3 的「Swin 只低 0.8%」按表算 0.2、按块内算 1.0，两种读法都不是 0.8。表 2 标题的「eight classifiers」与表体 9 列不符，正文「eight of the nine」才是对的。三处都记在 [P-0006](../../../thoughts/problems/P-0006-fro-table-text-mismatch.md)，在关闭前只能引表格、不能引正文那几句。
7. **表 1 与表 3 的 CWT、SID 行互斥，不能任取其一当「CWT 的迁移率」**。两表同为 ResNet-18 代理、N=21：SIA、DeCoWA、OPS、FRO 四行在 10 个共有列上逐格相同，CWT 行有 8/10 不同、SID 行有 9/10 不同，且**表 3 的 SID 行逐格等于表 1 的 CWT 行**。表 3 的加粗另有 3/72 与列最大不符，3 处全落在 CWT 上，方向一致地指向「印出来的 CWT 行高于加粗所依据的数据」。引用 CWT 或 SID 的任何数值时，必须写明取自哪张表；写「FRO 比 CWT 高 3.83 点」时必须限定为「比表 1 中名为 CWT 的那一行」。

## R3 引用陷阱

1. **表 1 的列集与表 3 的列集不同**。表 1 是 RN-18、RN-50、RNX-50、DN-121、Inc-v3、Inc-v4、ViT、PiT、Visformer、Swin、CaiT（11 列，无 Average）；表 3 是 RN-18、RN-50、**RN-101**、**VGG-16**、RegX-50、Inc-v3、Inc-v4、ViT、PiT、Vis、Swin、CaiT（12 列，无 DN-121）。两表的同名列（RNX-50 / RegX-50）数值一致，DN-121 与 VGG-16 是不同模型、不能互代。
2. **表 3 的 `N` 列是行分组标记，不是每行都有值**。36 行按 N=10/17/21/26/37/101 分六组，每组六行方法；引某一格时必须带 (N, 方法, 受害模型) 三元，只写「FRO 在 RN-50 上 95.6」在表 3 里对应 N=21 那一格，换成别的 N 就不成立。
3. **表 2 的标题有两个毛病**。一是「eight image classifiers」与 9 列不符；二是「setting the number scale to 21」把 N 说成「number scale」，正文一律叫「number of transformed views」。引用表 2 时用正文措辞。
4. **图 2 里的 7 处 `Block Stretch and Shrink` 是 v1 标签**，不是本篇方法名；图 2 与图 3 的位图切片只覆盖第 8、11 页，图 4–6 是矢量图未切片，按页码引用。
5. **表 4 只给了 12 个标量**（6 方法 × Gap/Corr），没有逐图或逐视图的分布；「Gap Mean 最低」是 6 个数的排序，不能写成「显著低于」。`[待核]` 表 4 未报标准差或置信区间。

## R5 禁止

1. **禁止把「frontend response 多样性」写成增益的成因**。论文自己在 §3.2 写两个算子「not used to directly optimize the target model or minimize the cross-front-end gap」，并承认「cross-front-end response preservation is not a sufficient condition for transferability」。把框架写成机制，是超出原文的断言；本库对它的定位是「与结论方向大致相容的诊断量」。
2. **禁止把 v1 标题当作本篇标题**。归档文件名与 PDF `/Title` 元数据是 v1 的 `Enhancing Adversarial Transferability through Block Stretch and Shrink`，正文与 `paper_title` 是 v2 的 `Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks`。引用、建目录、写 `related` 一律用正文标题；需要提旧标题时明写「v1 标题」。图 2 里残留的 7 处 `Block Stretch and Shrink` 标签属于 v1 痕迹，不是本篇的方法名。见 [P-0005](../../../thoughts/problems/P-0005-fro-two-titles.md)。
3. **禁止把表 1 与表 3 的均值互比**。表 1 的受害集是 11 个（6 CNN + 5 Transformer，含 DN-121、不含 RN-101 与 VGG-16），表 3 是 12 个（含 RN-101、VGG-16，不含 DN-121），且表 3 多两档 N。两张表的「平均」分母不同。
4. **禁止在原文块内修正公式排版或图内残留标签**。式 (12)(13) 的取整与 Adj 修正在文本层被压平，图 2 的 v1 标签也是原文的一部分；差异记入速览「待核」，不改 `pdf-extraction`。

