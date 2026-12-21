---
type: Digest
title: 速览：Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
description: FPR 把 ViT 代理的精修从反向传播移到前向：AMD 用多样性矩阵乘注意力图（隐式造成逐行梯度消失）、MTE 对 token 嵌入做动量累积。ILSVRC2012 1000 张、ε=16、T=10 下，ViT-B 代理对 12 个黑盒目标均值 84.3% 对 GNS 77.3%（+7.0 点）。表 2 的 Average 明确排除白盒，但正文把 84.3 误写成「六个 CNN」；无种子数、无算力对齐、索引集靠人工挑选。
status: draft
coverage: partial
paper_title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
generated:
  by: workbuddy/agent
  at: 2026-12-21T17:05:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-19T00:00:00+08:00
---

# 速览：Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ILSVRC2012 验证集 1000 张、ε=16、T=10、单代理 ViT-B 下，FPR 用 AMD（注意力图乘多样性矩阵）与 MTE（token 嵌入动量累积）在前向阶段精修代理，对 12 个黑盒目标平均 ASR 84.3%，比 GNS 的 77.3% 高 7.0 点、比基线 MIM 的 50.9% 高 33.4 点；`[我的]` 表 2 的 Average 明确排除白盒列（符合本库 R2.3），但正文把 84.3% 误写成「on six CNNs」，实际 6 个 CNN 是 83.8%，两种口径不能混用。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 四个 ViT：ViT-B、CaiT-S、PiT-T、DeiT-B；索引集 I 与超参逐模型手工给定（ViT-B: I={0,1,4,9,11}, d=25, s=0.8, η=0.3） | [§4.1 与表 1，PDF 第 6 页](experiment.md) |
| 评测模型 | 13 个：7 个 ViT（ViT-B、CaiT-S、PiT-B、Vis-S、Swin-T、DeiT-T、CoaT-T）+ 6 个 CNN（RN-18、VGG-16、DN-121、EN-b0、MN-v3、RNX-50）；另 5 种防御（AT+RN-50、HGD、NRP、JPEG、Bit）与 2 个在线 API（百度云、阿里云） | [§4.1，PDF 第 6 页](experiment.md)；[附录 A，PDF 第 11 页](appendix.md) |
| 数据集 | ILSVRC2012 验证集随机 1000 张 | [§4.1，PDF 第 6 页](experiment.md) |
| ε / 步数 / 步长 | ε=16（未写 /255）、T=10、α=1.6、动量衰减 µ=1；`[我的]` ε 与 α 的量纲未说明，若 ε=16 是像素值则 α=1.6 恰为 ε/T | [§4.1，PDF 第 6 页](experiment.md) |
| 基线 | 代理精修类：PNAPO、TGR、GNS（均建在 MIM 上）；plain 基线 MIM；另与 SIA/BSR/VTM/GRA 组合做兼容性 | [§4.1 与表 4，PDF 第 6–7 页](experiment.md) |
| 计算预算是否对齐 | `[我的]` 未报：FPR 每步用 PyTorch Hook 在所有 Attention/MLP 块上做 MTE 累积、在指定块做 AMD；与只改反向传播的 TGR/GNS 及 plain MIM 的前向开销未量化，论文只给「single RTX 4060」硬件，无时间/显存数字 | [§3.4 算法 1，PDF 第 7–8 页](method.md)；[§4.1，PDF 第 6 页](experiment.md) |

## 方法

- `[作者]` **AMD（注意力图多样化）**：把注意力图 A 乘多样性矩阵 M 后再 softmax，A′=softmax(A⊙M)，M 的每个元素 ~U(1−d, 1+d)，d 控制多样性；只施加在索引集 I 指定的 transformer 块。→ [§3.2 式 (3)，PDF 第 4 页](method.md)
- `[作者]` **AMD 的隐式梯度消失**：d 越大 S=A⊙M 越极端，softmax 把 A′ 推向 0 或 1，∂A′/∂S→0（式 5），使注意力图位置的梯度隐式消失；作者称这比 PNAPO 直接截断全部注意力梯度更细粒度（逐行、程度不同），且不改反向传播本身。→ [§3.2 式 (4)(5)，PDF 第 5 页](method.md)
- `[作者]` **MTE（动量 token 嵌入）**：对任意 Attention/MLP 块的输出 token 嵌入做时间维动量累积 Ê_t = η·Ê_{t−1} + s·E_t，η 为衰减因子、s 为尺度因子；施加于所有 Attention 与 MLP 块，借用视觉语言预训练的 Momentum Distillation，但不需要训练模型。→ [§3.3 式 (6)，PDF 第 5 页](method.md)
- `[作者]` **互补性论证**：AMD 在注意力图上抑制过拟合信息、MTE 在 token 嵌入上累积历史以缓解局部最优；两者分别作用在「注意力图」与「输出 token 嵌入」两个组件。→ [§3.4，PDF 第 5–7 页](method.md)
- `[作者]` **算法 1**：每步前向用 Hook 施加 AMD（按 I）与 MTE（全块），反向用 MIM 更新扰动；作者把 FPR 定位为「前向精修」，区别于 TGR/GNS/PNAPO 的反向精修。→ [算法 1，PDF 第 7–8 页](method.md)
- `[我的]` 归属 `model-related`：六种机制里 AMD/MTE 都改代理模型的前向中间量（注意力图、token 嵌入），拿掉后梯度更新退回普通 MIM；攻击目标函数与迭代更新规则未改，不进 advanced-objective / gradient-based。核心主张是「ViT 代理的哪类计算被扰动决定迁移性」，符合本方向「架构性质」。它不是换代理架构或权重来源，是同一代理的前向计算改写。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` ViT-B 代理「对六个 CNN 平均 84.3%」 | `[我的]` 84.3 实为表 2 的 Average 列 = **12 个黑盒目标**（6 ViT + 6 CNN，排除白盒 ViT-B）均值 84.26；6 个 CNN 单独是 **83.82**，6 个 ViT 是 84.70。正文口径写错 | [§4.2，PDF 第 6 页](experiment.md)；[表 2，PDF 第 7 页](experiment.md) | 图 3 的探索实验报 5 次重复，表 2/3 未报种子数 | 同 ε=16、T=10、1000 张、同 13 目标；`[我的]` 表 2 题注明确 Average 排除白盒，符合领域 R2.3，但正文叙述与表格口径不一致 |
| `[作者]` ViT-B 上超过 GNS/TGR/PNAPO 7.0/7.4/15.5 点 | `[我的]` 按表 2 Average 列复算：84.26−77.28=**6.98**、−76.92=**7.34**、−68.80=**15.46**，与正文 7.0/7.3/15.5 一致（TGR 正文写 7.4，按显示值复算 7.3，可能在未显示小数位上取整） | [§4.2，PDF 第 6 页](experiment.md)；[表 2，PDF 第 7 页](experiment.md) | 单次 | 四种代理下 FPR 的 Average 均最高：ViT-B 84.3、CaiT-S 88.1、PiT-T 72.9、DeiT-B 90.2 |
| `[作者]` 五种防御上平均 70.8% | `[我的]` 表 3 ViT-B 行 50.7/61.4/69.2/84.5/88.4 的 5 项均值 = 70.84，正文一致；超过 GNS 65.1（+5.7）、TGR 64.4（+6.4）、PNAPO 58.4（+12.4） | [§4.2，PDF 第 6 页](experiment.md)；[表 3，PDF 第 7 页](experiment.md) | 单次 | `[我的]` 防御模型只写名字，未在正文报 clean accuracy（领域 R2 要求防御模型报 clean accuracy）；Bit 在正文称 BDR，表 3 写 Bit |
| `[作者]` 与输入增广/梯度修正方法兼容 | 表 4：SIA 73.4/69.1→SIA+FPR 86.6/90.4；BSR 69.4/66.9→84.8/89.9；VTM 63.1/57.3→84.0/81.7；GRA 73.6/68.3→86.1/85.3（ViTs/CNNs） | [表 4，PDF 第 7 页](experiment.md) | 单次 | 四个方法各配 5 个增广副本、其他默认；`[我的]` 这是库内 [H-0001](../../../thoughts/hypotheses/H-0001-dim-confound.md) 关心的「MIM+输入增广兼容性表」，但表里只有「基础方法 vs 基础方法+FPR」，没有单独 MIM+输入增广档，四格归因仍未做 |
| `[作者]` 消融：AMD+MTE 最好 | 表 5（ViT-B 代理，ViTs/CNNs）：MIM 51.6/50.2、Dropout 55.8/58.9、TGR 77.6/76.2、GNS 80.0/74.6、AMD 82.1/78.4、MTE 78.4/79.6、FPR 84.7/83.8 | [表 5，PDF 第 7 页](experiment.md) | 单次 | `[我的]` AMD 与 MTE 互补性成立：AMD 偏 ViT（82.1 vs 78.4）、MTE 偏 CNN（79.6 vs 78.4），组合后两侧都最高 |
| `[作者]` AMD 隐式梯度消失弱于 TGR 强于 MIM | 表 6 注意力图输入梯度均值：MIM 2.9e−4、PNAPO 0.0、TGR 3.9e−10、GNS 2.4e−15、AMD 1.5e−5；对应 ASR 50.9/60.6/63.2/62.7/80.3 | [表 6，PDF 第 8 页](experiment.md) | 100 张图 × 10 迭代的梯度均值 | `[我的]` **ASR 与梯度消失程度不单调**：GNS 梯度最小（2.4e−15）但 ASR 62.7 < AMD 80.3（1.5e−5），作者也称「not a simple linear correlation」；不能用「梯度越小越可迁移」解释 AMD |
| `[作者]` 在线 API 上超过 TGR/GNS | 附录表 7：百度云 API TGR 0.78/GNS 0.76/FPR 0.86；阿里云 API TGR 0.78/GNS 0.74/FPR 0.80 | [附录 A 表 7，PDF 第 11 页](appendix.md) | 单次、未报样本数 | `[我的]` 0.78/0.86 等量纲未说明（似为比例而非 %），与正文 ASR 的 % 口径不同，不可直接横比 |

## 局限

- `[作者]` 探索实验（图 3）报 5 次重复，但主结果表 2/3/4/5 与表 6 都没有种子数与方差。→ [图 3，PDF 第 3 页](method.md)；[表 2–6，PDF 第 7–8 页](experiment.md)
- `[作者]` 索引集 I 需要逐模型给定（ViT-B 用 {0,1,4,9,11}、CaiT-S 用 {2,14,25} 等），附录 B.3 才讨论怎么找最优 I。→ [表 1，PDF 第 6 页](experiment.md)；[附录 B，PDF 第 11–12 页](appendix.md)
- `[我的]` **正文把表 2 的 Average（12 个黑盒目标）误写成「六个 CNN」**，84.3 与 83.8 是两个不同口径；引用时必须按表 2 题注写「12 个黑盒目标均值」。
- `[我的]` **梯度消失与 ASR 不单调**（表 6）：GNS 的梯度均值比 AMD 小五个数量级，ASR 却低 17.6 点。作者自己承认「not a simple linear correlation」，因此 AMD 的收益不能简单归因为「梯度消失更多」——这需要别的机制解释，论文没给。
- `[我的]` **索引集 I 是手工挑的、且对结果影响很大**：附录 B.2 显示 AMD 用 ALL 索引集时 ViTs/CNNs 掉到 34.1/47.0（默认 82.1/78.4），而 TGR/GNS 换成同一 I 也从 76.2/77.6 掉到 60.7/65.6。这说明「最优 I」本身是强超参，不同方法在不同 I 下的公平比较没做。
- `[我的]` **算力未对齐**：MTE 对所有 Attention/MLP 块做 Hook 累积、AMD 在指定块改注意力图，都是额外前向计算；论文只报单卡型号，无时间/显存/额外前向次数，与只改反向的 TGR/GNS 不可按算力横比。
- `[我的]` **防御评测缺 clean accuracy**：领域 R2 要求防御模型报 clean accuracy，表 3 只给 ASR，无法排除「防御本身降精度」造成的成功率变化。

## 待核

- `[待核]` **种子数与方差**：图 3 报 5 次重复，主结果表 2/3/4/5 未报；7.0/7.3 点的领先是否在噪声内无法判断。
- `[待核]` **ε=16 与 α=1.6 的单位**：§4.1 只写数字，未写 /255 或像素值；若按 ε=16/255 的惯例，α=1.6 不在同一量纲，需确认原文是否有排版遗漏。
- `[待核]` **表 2 正文「six CNNs」与表格 Average 口径冲突**：正文 84.3% 对应 12 个黑盒均值，6 个 CNN 单独 83.8%；保留两种说法并标出口径，不替原文改正文。
- `[待核]` **表 6 的梯度消失与 ASR 非单调**：作者称非线性相关但未给替代解释；AMD 为何在梯度均值更大时 ASR 更高，待进一步证据。
- `[待核]` **索引集 I 的选取准则**：附录 B.3 只给经验观察，无自动搜索算法；换代理或换数据集时 I 是否可迁移未验证。
- `[待核]` **在线 API 表 7 的量纲**：0.78/0.86 是比例还是别的度量未写；与正文 ASR 的 % 口径不可混用。
- `[待核]` **防御模型的 clean accuracy 与 Bit/BDR 命名**：表 3 写 Bit、正文写 BDR，是否同一防御未明确；五种防御均未在表内给 clean accuracy。
- `[待核]` **H-0001 猜想的兼容性条件**：库内 [H-0001](../../../thoughts/hypotheses/H-0001-dim-confound.md) 记「FPR 的兼容性表若已含 MIM+输入增广一档，四格只剩一格未测」。表 4 实为「基础方法 vs 基础方法+FPR」，没有 MIM+输入增广单独档，原 CAUTION 前提不成立——这一条现已核实，可回写猜想页。

## 覆盖

本文 9 节、18 张图表，覆盖 第 1–12 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）、[Conclusion](conclusion.md)（第 8 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 11 页）。
图表：[assets/index.md](assets/index.md)（18 个文件）。
