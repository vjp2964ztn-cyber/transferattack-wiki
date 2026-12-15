---
type: Digest
title: '速览：Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive Interaction'
description: 'SADCA 在 ALBEF/TCL/CLIPViT/CLIPCNN 四个 VLP 代理上以正负样本对比损失（λ=0.2）、动态图文交互（I=5 × J=10）与语义增强（S=10）学多模态对抗样本，εv=8/255、文本 BERT-Attack εt=1。Flickr30K 三个黑盒目标的四源均值（我的复算）TR 81.96% / IR 84.68%，比最强基线 SA-AET(LI)+SIA 高 5.71 / 4.08 点；MSCOCO 只高 2.77 / 2.14 点。源模型列为白盒、与黑盒列同表；无种子与方差；Fig 4 消融只有柱图无数值；Table 4 与 Table 1 不一致，Table 8/9 多处破坏排序单调性。'
status: draft
coverage: partial
paper_title: 'Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive Interaction'
generated:
  by: workbuddy/agent
  at: 2026-12-15T20:25:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-13T00:00:00+08:00
---

# 速览：Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive Interaction

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 Flickr30K 图文检索上，以 ALBEF、TCL、CLIPViT、CLIPCNN 分别作代理（εv=8/255、文本 BERT-Attack εt=1、J=10、I=5、S=10、K=20、λ=0.2），SADCA 对三个黑盒 VLP 的平均 ASR 四源均值（我的复算）TR 81.96% / IR 84.68%，比最强基线 SA-AET(LI)+SIA 的 76.25% / 80.60% 高 5.71 / 4.08 点；同一口径在 MSCOCO 上只高 2.77 / 2.14 点（Table 1、Table 5）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | ALBEF、TCL（fusion-based）；CLIPViT、CLIPCNN（alignment-based）；四者轮流作源，其余三个作黑盒目标 | §4.1、Table 1 |
| 评测模型 | 同表三个黑盒 VLP；跨任务：ALBEF(ITR) 生成 → VG 用 ALBEF(VG)/RefCOCO+、IC 用 BLIP/MSCOCO；LVLM：LLaVA-1.5-7B、Qwen3-VL-8B、InternVL3-8B、Qwen2.5-VL-7B、GPT-5、GPT-4o-mini、Gemini-2.0、Claude-4.5 | §4.1–4.2、Table 2、Table 3 |
| 数据集 | Flickr30K、MSCOCO（ITR/IC）、RefCOCO+（VG）；评测样本量未报 | §4.1 |
| ε / 步数 / 步长 | 图像 l∞ εv=8/255、步长 α=2/255、动量 µ=1.0；内层图像迭代 J=10、外层动态交互 I=5（合计 50 步）；文本 BERT-Attack εt=1、候选词表 W 10 词；S=10、K=20、λ=0.2 | §4.1 |
| 基线 | PGD、BERT-Attack、Co-Attack、SGA、DRA、SA-AET（默认 J=10）；增强版 SGA(LI)+SIA、SA-AET(LI)+SIA（J=50） | §4.1、Table 1 |
| 计算预算是否对齐 | 只按迭代数：SADCA 50 步 = LI 版 J=50；未把 S=10 个增强视图折算成查询数（SIA 的 N 本篇未给），其余基线 J=10。Table 7 墙钟（ALBEF 源）：SADCA 4.40 h / 13.3 GB，SGA(LI)+SIA 3.95 h / 13.0 GB，SA-AET(LI)+SIA 11.08 h / 13.5 GB | §4.1、Table 7 |
| 种子 / 重复 | 未报告 | 全文 |

`[我的]` 方向必录项：目标由四组对比损失构成——正样本图像 `v_p = argmax_{v_p∈B[v,εv]} Σ_{m=1}^M Cos(v, t_m)`（式 (2)，原文 argmax 内写的是 `v` 而非 `v_p`）；图像损失 `L(v'_i, T_p, T_n) = Σ_{m=1}^M Cos(v'_i, t_{pm}) − λ Σ_{k=1}^K Cos(v'_i, t_{nk})`（式 (3)）与动态版 `L(v'_i, T'_i, T_n)`（式 (5)，把 `T_p` 换成第 i 步对抗文本 `T'_i`）；文本损失 `L(t'_i, v_p, V_n)`（式 (4)）与动态版 `L(t'_i, v'_i, V_n)`（式 (6)），形式均为 `Cos(正样本, t'_i) − λ Σ_{k=1}^K Cos(v_{nk}, t'_i)`；`T_p = T` 为原图配对的 M 条文本，`V_n`、`T_n` 为随机抽取的 K 个不配对样本（K=20、λ=0.2）。语义增强进入每次内层更新的前向：`V'_sa = {A_s(Resize(Crop(v'; r_s)))}^S_{s=1}`、`r_s ~ U(0.4, 0.8)`、`A ∈ {Rotate, Brightness, Flip, ...}`（式 (7)），`T'_sa = {Concat(t'_i, t'_j)}^S_{s=1}`、`i ≠ j`（式 (8)），S=10。约束集合：图像 `l∞` 范数 `‖·‖∞ ≤ 8/255` 并 `clip_{v,εv}`；文本至多 εt=1 词替换、候选词表 W 仅 10 词（BERT-Attack）；无 mask、无语义约束、无防御内层目标。特征目标取图像编码器 `FI(·)` 与文本编码器 `FT(·)` 的**输出特征**，具体取哪一层/是否池化/是否归一化原文未说明。权重只有负样本项 λ=0.2（由 Fig. 3 单点扫描选定），其余项系数为 1；未报损失轨迹、梯度范数或收敛迭代数，只报 ASR 与 Fig. 4 的柱高。分项消融：Fig. 4 的 CI/DI/SA 组合柱图（无数值表）、Table 4 四种负样本选择策略、Table 6 SA 模块对 DIM/SIA/BSR 的替换。

## 方法

- 问题设定：从白盒源 VLP 学图像-文本多模态对抗样本（图像 l∞ + 文本替换），迁移到未见过的 VLP、任务与 LVLM —— [§3.1，PDF 第 3 页](method.md)
- 正样本构造：用与同一图像配对的 M 条文本对齐出「语义中心」正图像 `v_p`；正文本集直接用原图配对文本 `T_p = T` —— [§3.2 式 (2)，PDF 第 3–4 页](method.md)
- 对比交互：图像端最小化与正文本的余弦、以 λ 拉开与 K 个负文本的余弦（式 (3)）；文本端对正图像与负图像同样处理（式 (4)）—— [§3.2 式 (3)–(4)，PDF 第 4 页](method.md)
- 动态交互：外循环 I=5 轮，每轮用当前对抗文本 `T'_i` 与对抗图像 `v'_i` 重算对比损失（式 (5)–(6)），交替更新文本与图像 —— [§3.2 式 (5)–(6)、Algorithm 1，PDF 第 4 页](method.md)
- 语义增强：图像端随机裁 40%–80% 面积并 resize、再随机施加 Rotate/Brightness/Flip；文本端随机选两条对抗文本拼接；各生成 S=10 个视图进入当步损失 —— [§3.2 式 (7)–(8)，PDF 第 5 页](method.md)
- 优化：内层 J=10 步，动量为 µ=1.0 的 sign 更新、步长 α=2/255、投影回 εv 球；文本用 10 词候选表搜索 —— [Algorithm 1、§4.1，PDF 第 4–5 页](method.md)

`[我的]` 主要改动是**损失构造**（式 (2)–(6)：把 SGA/SA-AET 的静态交互换成带正/负样本的对比损失并加动态交替）与**循环内语义增强**（式 (7)–(8)）。按 advanced-objective R4 的边界，把动量 sign 更新换成朴素梯度上升，对比损失与动态交互仍是方法核心，归本方向成立；SA 模块同时命中 input-transformation 方向 R4「变换发生在每次迭代前向、论文声称改变梯度」，本篇按主要贡献归 advanced-objective，引用 SA 消融时需注明这一交叉，不能把 SADCA 当作纯输入变换方法，也不能把 Table 6 读成 SIA/BSR 之间的比较。与库内 advanced-objective 的 LAMP（多图 MLLM 通用扰动）、FIA/NAA/P2FA（ImageNet 分类特征攻击）任务、代理、ε、T 都不同，数字不可横比；SIA、DIM、BSR 来自 input-transformation 方向，仅作为 SA 模块的替代基线出现。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` Flickr30K 四源三黑盒平均 ASR | SADCA 88.35/88.92（ALBEF 源）、88.11/90.48（TCL 源）、90.68/91.55（CLIPViT 源）、60.71/67.77（CLIPCNN 源）；最强基线 SA-AET(LI)+SIA 83.85/86.12、85.73/88.49、84.38/86.85、51.05/60.94（TR/IR） | Table 1、§4.2 | 单次，无种子方差 | 同表同设置；**同表含源模型白盒列**，Average 为三个黑盒目标的均值（逐格复算一致） |
| `[我的]` 四源均值复算（Flickr30K） | SADCA 81.96/84.68；SA-AET(LI)+SIA 76.25/80.60；差 +5.71/+4.08 点 | Table 1 复算 | — | 同上；逐源差值 +4.50/+2.80、+2.38/+1.99、+6.30/+4.70、+9.66/+6.83（TR/IR） |
| `[作者]` MSCOCO 四源三黑盒平均 ASR | SADCA 94.96/95.67、96.23/96.82、92.92/92.84、71.71/76.76；SA-AET(LI)+SIA 94.03/95.01、94.51/95.73、89.75/90.53、66.45/72.27 | Table 5、§8 | 单次 | 逐源差 +0.93/+0.66、+1.72/+1.09、+3.17/+2.31、+5.26/+4.49；四源均值复算 88.96/90.52 vs 86.19/88.39（+2.77/+2.14） |
| `[作者]` 跨任务（ALBEF 源） | VG Val/TestA/TestB：Clean 58.46/65.89/46.25 → SADCA 46.78/52.41/37.10；IC B@4/METEOR/ROUGE-L/CIDEr/SPICE：Clean 39.7/31.0/60.0/133.3/23.8 → 17.4/17.9/42.2/50.3/10.7 | Table 2、§4.2 | 单次 | 同表 Clean 与 4 方法，SADCA 八项均最低 |
| `[作者]` LVLM 迁移（ALBEF 源，Flickr30K，二元 Yes/No 模板） | SADCA 40.34、86.34、69.06、82.82、78.61、79.12、52.06、79.02（LLaVA-1.5-7B、Qwen3-VL-8B、InternVL3-8B、Qwen2.5-VL-7B、GPT-5、GPT-4o-mini、Gemini-2.0、Claude-4.5）；SA-AET(LI)+SIA 35.20、80.14、46.68、67.50、68.08、62.48、41.56、75.12 | Table 3、§4.2 | 单次；Clean 行口径未定义 | 同表可比；含闭源模型 |
| `[作者]` 超参分析（CLIPCNN 源） | I 1→10 升后趋平；S 2→20 升；λ 0.1→1.0 降；K 取 20 折中；默认 I=5、S=10、λ=0.2、K=20 | Fig. 3、§4.3 | 折线读数，无逐点数值 | 图注只写 CLIPCNN 源、其他黑盒模型 |
| `[作者]` 负样本策略（CLIPCNN 源） | 4 种策略：ALBEF 44.00–45.15 / 56.13–58.40；TCL 47.84–51.42 / 58.17–60.43；CLIPViT 73.13–75.71 / 76.80–79.22（TR/IR）；作者称随机最好 | Table 4、§4.4 | 单次 | `[我的]` 随机策略只在 4/6 列最高（ALBEF IR 57.48 < 策略 3 的 58.40；CLIPViT IR 79.06 < 79.22），且整表低于 Table 1 同源 SADCA |
| `[作者]` 模块消融（CLIPCNN 源） | Fig. 4：Baseline、+CI、+DI、+SA、+CI+DI、+CI+SA、+DI+SA、+CI+DI+SA、+CI+SA+Static 九根柱；全模块最高，DI+SA 明显跃升 | Fig. 4、§4.4 | 只有柱图，无数值 | 无法引用点值；缺逐项去一对照数值 |
| `[作者]` SA 模块对其它变换 | 固定 DCI 后换 DIM/SIA/BSR；SADCA 在多数格最高；例外：ALBEF→TCL 上 DCI+SIA 99.58/99.57、DCI+BSR 98.74/98.86 高于 SADCA 98.52/97.83；TCL→CLIPViT 上 DCI+BSR TR 79.97 高于 78.28 | Table 6、§9 | 单次 | 覆盖 4 源 × 3 黑盒 × 2 任务；DIM/SIA/BSR 参数未复述 |
| `[作者]` 开销（ALBEF 源） | SADCA 13.3 GB、4.40 h、88.35/88.92；SGA(LI)+SIA 13.0 GB、3.95 h、67.99/72.07；SA-AET(LI)+SIA 13.5 GB、11.08 h、83.85/86.12；SGA 10.5 GB、0.83 h、54.72/61.54；DRA 10.6 GB、1.57 h、62.46/69.06；SA-AET 10.5 GB、2.12 h、69.74/75.17 | Table 7、§10 | 单次墙钟，RTX 3090 | SADCA 为 SA-AET(LI)+SIA 的约 40% 时间、比 SGA(LI)+SIA 慢 11%；未给梯度查询次数 |
| `[作者]` R@1/R@5/R@10 完整表 | Flickr30K TR（Table 8）与 IR（Table 9）四源 × 9 方法；R@1 与 Table 1 逐格一致 | Table 8、Table 9、§11 | 单次 | `[我的]` 多处破坏 R@1 ≥ R@5 ≥ R@10（见待核），不能整表引用 |

## 局限

- `[作者]` 没有独立的局限章节；结论只写「consistently achieves superior transferability and outperforms SOTA」，未给适用边界。
- `[我的]` 全文单次运行，未报种子、方差、置信区间；摘要与正文的「significantly」「consistently surpasses」没有统计检验支撑。
- `[我的]` 没有防御实验：query-based、对抗训练、预处理等防御一概未测；域 R2 要求防御时报 clean accuracy，这里无对应结果。
- `[我的]` Table 1/5 把源模型自身那一列（白盒，100/100 等）与三个黑盒目标列放进同一张表；虽然 Average 只平均黑盒三列（复算一致），按域 R2.3 仍属白黑混列，引用时只能取 Average 或目标列，不能把源列当迁移结果。
- `[我的]` 算力没有真正对齐：SADCA 每步前向 S=10 个增强视图，内层 50 步约 500 次图像前向/反传；SGA(LI)+SIA 的 J=50 按 SIA 的 N 倍查询（SIA 的 N 本篇未给），其余基线 J=10。迭代数对齐不等于查询数对齐；Table 7 只对 6 个方法在 ALBEF 源上给了墙钟，能部分回应但未覆盖 PGD/BERT-Attack/Co-Attack。
- `[我的]` 方向 R2.1：新增项没有数字消融表——Fig. 4 只有柱高、无 y 轴数值标签，CI/DI/SA 的单去项组合只给趋势；Table 6 比较的是「换掉 SA」而不是「去掉 SA」；Table 4 的策略比较还低于主表同源 SADCA（待核）。按本方向口径，分项归因不完整。
- `[我的]` 方向 R2.3：只报 ASR 与下游指标，未报损失值、梯度范数、收敛迭代数等目标函数行为；无法验证对比损失是否真的让「语义散度」变大，只能看结果。
- `[我的]` 特征层未说明：式 (1)–(6) 的 `FI(v')`、`FT(t')` 取编码器哪一层、是否 L2 归一化、是否取 [CLS]/pooled 输出都没有交代；按方向 R2.2，换层/换 pooling 可能改变结果，本篇无法做同代理不同层对照。
- `[我的]` 超参 λ=0.2、I=5、S=10、K=20 都只给单一扫描曲线或一句话选定，没有多代理/多数据集联合验证；Fig. 3 只在 CLIPCNN 源 Flickr30K 上做。
- `[我的]` 与其他 VLP 攻击的 SOTA 比较只限于 SGA、DRA、SA-AET 及两个 SIA 增强版；OT-Attack、SA-Attack、TMA、AdvCLIP 等只在相关工作提及未列入表；「SOTA」是作者对参评集合的称谓（域 R5.3）。
- `[我的]` 评测集规模、随机种子、负样本抽样是否每步重抽、`M` 的取值与配对文本来源均未写，复现需要看代码。

## 待核

- 式 (2)：`v_p = argmax_{vp∈B[v,εv]} Σ_m Cos(v, t_m)`——argmax 变量是 `v_p`，但被优化项里写的是 `v`；无法判断作者本意是优化 `v_p` 还是从 `B[v,εv]` 搜索并回代 `v`。按原文照录。
- Algorithm 1 第 6 行：`Lt = L(t'_{im}, v'_i, I_n) + L(t'_{im}, v_p, I_n)` 里的 `I_n` 全文未定义（应为 `V_n`？）；同时把式 (4) 的正图像项与式 (6) 的对抗图像项相加，但后者定义中没有 `v_p`，文本端损失到底用哪个图像、λ 是否被重复计一次，原文未说清。
- 超参 `M`（与图像配对的文本数）在 §3.1 与 Algorithm 1 都是输入符号，实验节未给数值；`V_n`/`T_n` 的 K=20 个负样本是否每个外循环重新随机抽取也未说明（Table 4 的 Strategy (4) 对应「随机选 K 个」）。
- 文本攻击：§4.1 说遵循 SGA 采用 BERT-Attack、εt=1、W 为 10 个候选词；但式 (4)/(6) 与 Algorithm 1 第 7 行是 `arg min L_t`，如何从 10 词候选表或 BERT-Attack 生成 `T'_{i+1}`、是否每步重选、M 与 W 的关系（10 个词是每位置的候选还是全句替换）均未写明。
- Table 4 与 Table 1 不一致：Table 4（CLIPCNN 源）随机策略（Strategy 4）为 ALBEF 45.15/57.48、TCL 51.42/60.43、CLIPViT 75.71/79.06，逐格低于 Table 1 同源 SADCA 的 49.43/60.55、55.53/63.19、77.18/79.57；两表是否同一配置、是否少了某个模块，原文未说明。
- §4.4 称「random selection achieves the best performance」，但 Table 4 中 Strategy (3)（中等相似度）在 ALBEF IR 58.40 > 57.48、CLIPViT IR 79.22 > 79.06 两列为最高，随机策略只在 4/6 列最高，差距 0.16–1.92 点。
- Table 8 中 ALBEF→CLIPViT 的 SGA(LI)（TR）给出 R@1=4.36、R@5=15.47、R@10=10.06，既违反 R@1 ≥ R@5 ≥ R@10，也与同列 SGA 的 36.69 相差一个量级，疑为排版或抄写错误。
- Table 9 中 CLIPCNN→CLIPViT 的 SGA+SIA（IR）为 54.41/36.72/38.96（R@10 > R@5）；同源 DRA（IR）为 48.47/99.47/17.89，且这组三元组与 Table 8 同源 DRA 的 TR 行逐字相同，疑跨表复制。
- Table 3 的「Clean」行数值（LLaVA-1.5-7B 3.46、Qwen3-VL-8B 14.4、GPT-5 23.88 等）口径未定义：是 clean 输入上的 ASR（误报率）、clean accuracy，还是别的指标，原文只说「Clean」。二元 Yes/No 模板下 ASR 如何判定（回答与 ground truth 相反？）也未写。
- Table 2 的 Clean 行与攻击后指标均为单次数值；VG 的 Val/TestA/TestB 与 IC 的五个指标之间没有统一口径（前者越低越好，后者越低也代表退化更重），没有给出下降百分比定义；跨任务结论的基线只列 SGA/DRA/SA-AET。
- 数据集评测规模未报：Flickr30K 1k 测试集、MSCOCO 5k、RefCOCO+ 的划分与取多少张生成对抗样本均未写；LVLM 评测的样本数、提示模板对每个模型是否一致也未写。
- Fig. 3 与 Fig. 4 都只有图、没有数值表；Fig. 4 的 y 轴从 30 起、柱顶读数需靠像素估计，无法给出精确消融值；作者只给相对讨论。
- 「SADCA 在 Table 1 的 Average 上最高」经复算成立；但「significantly improves」「consistently surpasses SOTA」均无均值/方差/检验，且 SOTA 集合不含 OT-Attack、SA-Attack、TMA 等（见相关工作 [3,4,26]）。引用时写成 `[作者]` 的说法。
- Fig. 1(d) 的两组柱值（IR 约 52→63→65→65→72→81→84%，TR 约 43→56→60→57→65→77→81%；7 根柱标签含 SGA+SIA、SGA(LD)+SIA、SA-AET+SIA 等，其中「LD」亦疑为 LI 的排印）与 Table 1/5 的任一源行都对不上（Table 1 的 SADCA 四源平均 60.71–90.68 TR / 67.77–91.55 IR），Fig. 1(d) 的设定、数据来源与柱值未在正文交代。
- 预处理/适配问题：SA 模块用 `Crop(v'; r_s)` 后 `Resize` 到原图大小再送编码器，对 ALBEF/TCL/CLIP 三种不同分辨率与预处理（原文未写各自 resize/归一化）是否同一个 `Resize` 目标尺寸未说明。

## 覆盖

本文 9 节（正文 §1–6 + 补充 §7–12）、7 张图（Fig. 1–7）、9 张表（Table 1–9），覆盖第 1–17 页（正文第 1–9 页、附录第 11–17 页）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 8 页）、[Acknowledge](acknowledge.md)（第 9 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 11 页）。
图表：[assets/index.md](assets/index.md)（51 个文件：7 张裁切主图 + 44 张嵌入位图/分格）。
