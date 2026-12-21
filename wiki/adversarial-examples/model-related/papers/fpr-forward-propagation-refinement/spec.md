---
type: Spec
title: fpr-forward-propagation-refinement · 本层规则
description: FPR 的归属边界（改代理前向中间量、更新规则不变）、表 2 Average 排除白盒但正文写成六 CNN 的口径、梯度消失与 ASR 非单调、索引集是强超参。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-21T17:08:00+08:00
review_after: 2027-06-01
---

# fpr-forward-propagation-refinement · 本层规则

全库通用规则见 [spec](../spec.md)；方向判据见 [方向层](../../spec.md)。本层只写这篇论文特有的边界：归属、表 2 口径、梯度消失解释、索引集。

## R4 归属

进本层的是本文的原文分节、表 1–7、Fig 1–4、速览与附录——可被引用的一手对象及其入口。归 `model-related`，判据落到具体行为：

- **AMD 与 MTE 改的是代理前向中间量**：AMD 在注意力图上乘多样性矩阵（式 3）、MTE 在 Attention/MLP 块的输出 token 嵌入上做时间维动量累积（式 6），都由 Hook 在前向阶段施加；外层更新仍是标准 MIM（式 3 的 sign/projection 梯度上升），目标函数与更新规则未改。把 AMD/MTE 拿掉后梯度退回普通 MIM，不进 gradient-based / advanced-objective。
- **核心主张是「ViT 代理的哪类计算被扰动决定迁移性」**：先在 Fig 3 用「丢少量注意力块反而提升迁移」验证冗余，再据此设计 AMD/MTE。把攻击算法固定不动、只换代理计算路径，论文主张仍成立——按方向层 R4 进 model-related。
- **不是换代理架构或权重来源**：删掉 AMD/MTE 后还是同一个 ViT-B、同一份权重；是本方向「架构性质」的子类，不是「换权重/换架构」子类。
- **与同方向的 [ViT 冗余攻击](../harnessing-computation-redundancy-vits/spec.md) 边界**：那篇用 REINFORCE 在线选操作并学 robust token，这篇用固定的多样性矩阵与动量累积、操作施加位置靠索引集 I 手工给定；两者都改代理前向，但一个有策略学习、一个没有，引用时不要混为「同一类前向精修」。

不进本层的是「AMD 的收益是否真由梯度消失带来」这个判断。表 6 显示梯度均值与 ASR 不单调，可作证据；写成因果结论属超出原文，应进 `thoughts/`。

## R2 不算证据

1. **表 2 的 Average 排除白盒，但正文把 84.3% 写成「on six CNNs」**。表 2 题注明确写 Average 排除灰体白盒结果，ViT-B 档 FPR 的 84.3 是 12 个黑盒目标（6 ViT + 6 CNN）均值；6 个 CNN 单独是 83.8。[表 2，PDF 第 7 页](paper.pdf#page=7)；[§4.2，PDF 第 6 页](paper.pdf#page=6)。引用须写「12 个黑盒目标均值」，不得写「六个 CNN」。
2. **表 2 对 TGR 的 7.4 点差与显示值复算不符**。按显示两位小数，84.26−76.92=7.34（正文写 7.4），可能在未显示小数位上取整；引用统一写「约 7 点」。[§4.2，PDF 第 6 页](paper.pdf#page=6)。
3. **梯度消失程度不能单独解释 ASR**。表 6 的注意力图输入梯度均值：TGR 3.9e−10、GNS 2.4e−15 都比 AMD 1.5e−5 小几个数量级，但 ASR 分别 63.2/62.7/80.3，AMD 反而最高；作者称「not a simple linear correlation」。[表 6，PDF 第 8 页](paper.pdf#page=8)。不得写「AMD 通过更强的梯度消失提升迁移」。
4. **索引集 I 是手工挑选的强超参**。附录 B.2 显示 AMD 用 ALL 索引集时 ViTs/CNNs 掉到 34.1/47.0（默认 82.1/78.4），TGR/GNS 换同一 I 也从 76.2/77.6 掉到 60.7/65.6。[附录 B，PDF 第 11–12 页](paper.pdf#page=11)。跨方法比较必须固定 I，否则测的是索引集选择。
5. **主结果表无种子数与方差**。图 3 的探索实验报 5 次重复，表 2–6 全是单次；7 点的领先无法与噪声区分。[图 3，PDF 第 3 页](paper.pdf#page=3)；[表 2–6，PDF 第 7–8 页](paper.pdf#page=7)。
6. **防御评测缺 clean accuracy**。表 3 只给五种防御的 ASR，未给 clean accuracy；按领域 R2，防御本身降精度时成功率变化不能全归给攻击。[表 3，PDF 第 7 页](paper.pdf#page=7)。
7. **在线 API 表 7 的量纲与正文 ASR 不同**。0.78/0.86 等未写单位（似为比例而非 %），不可与正文的 % ASR 横比。[附录 A 表 7，PDF 第 11 页](paper.pdf#page=11)。

## R3 引用

1. **`d` 不是 dropout 率**：d 是多样性矩阵 M 的元素波动范围 U(1−d, 1+d)，默认取 25/30（整数），不是概率；Dropout 基线才是比例。[§3.2 式 (3)、表 1，PDF 第 4、6 页](paper.pdf#page=4)。
2. **`s` 与 `η` 是 MTE 的两个权重**：Ê_t = η·Ê_{t−1} + s·E_t，s 是当前 token 嵌入的尺度因子、η 是历史累积的衰减因子；正文说 s 在 0.6–0.8、η 在 0.2–0.3 稳定，引用别把两者对调。[§3.3 式 (6)、§4.3，PDF 第 5、8 页](paper.pdf#page=5)。
3. **`I` 是 AMD 施加的块索引集，不是 MTE 的**：MTE 施加于所有 Attention/MLP 块，只有 AMD 按 I 选块；算法 1 与 Fig 2 都明确这一点。[§3.4 算法 1，PDF 第 7–8 页](paper.pdf#page=7)。
4. **表 4 的兼容性不等于四格归因**。表 4 是「基础方法 vs 基础方法+FPR」，没有单独的 MIM+输入增广档；库内 [H-0001](../../../thoughts/hypotheses/H-0001-dim-confound.md) 关心的 DIM × 动量四格仍未做。[表 4，PDF 第 7 页](paper.pdf#page=7)。

## R5 禁止

1. **禁止把表 2 的 84.3% 写成「六个 CNN 的平均」**；它是 12 个黑盒目标均值，六个 CNN 单独是 83.8%。
2. **禁止把 AMD 的收益写成「梯度消失更强」**；表 6 显示梯度消失与 ASR 非单调，作者自己否认简单线性关系。
3. **禁止在未固定索引集 I 的情况下横比 AMD/MTE/TGR/GNS**；I 是强超参，换 I 会让数值掉 30 点以上。
4. **禁止把 FPR 归入 advanced-objective / gradient-based / ensemble-based**；归属理由见 R4，改写前须先推翻那三条判据。
5. **禁止在原文块内修正表 2 正文的 CNN 口径或表 6 的解释**；差异留在速览「待核」，原文不可编辑。
6. **禁止把附录可视化样本图注里的置信度当 ASR 引用**；两者量纲不同，见 assets 层 R2。
