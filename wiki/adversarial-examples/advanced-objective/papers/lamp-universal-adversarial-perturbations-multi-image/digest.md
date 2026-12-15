---
type: Digest
title: '速览：LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
description: 'LAMP 在冻结的 Mantis-CLIP 上用 17,000 条 Mantis Instruct 样本训 20 epoch，学 2 个 336×336 通用扰动，ε=12/255，5 个损失项（语言建模、隐状态余弦、注意力 Pompeiu-Hausdorff、传染、索引注意力抑制）。7 个目标模型、5 个基准上 Table 1 平均 56.3%→75.8%（+19.5 点），但含代理本身那一行白盒结果；去掉该行按 Table 6 复算为 57.1%→76.5%（+19.4 点）。只有 L_ias 有单去项消融，Table 3 与 Table 7 同一组合数值不一致，未报种子与方差。'
status: draft
coverage: partial
paper_title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
generated:
  by: workbuddy/agent
  at: 2026-12-15T19:41:38+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-13T00:00:00+08:00
---

# 速览：LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 Mantis-CLIP 上以 17,000 条样本训练 20 epoch（ε=12/255、|δ|=2、336×336），LAMP 用 5 个损失项学通用扰动；7 个目标模型、5 个多图基准上 Table 1 报平均 ASR 56.3%→75.8%（+19.5 点），其中一行目标就是代理 Mantis-CLIP、不属于 zero-shot，去掉该行按 Table 6 复算为 57.1%→76.5%（+19.4 点）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Mantis-CLIP（图像编码器与语言模型冻结，只优化扰动 δ1、δ2）；只此一个代理 | §5.1 Model and Dataset |
| 评测模型 | 多图：Mantis-CLIP（代理本身，Table 1 阴影行）、Mantis-SIGLIP、Mantis-Idefics2、VILA-1.5、LLaVA-v1.6、Qwen-VL-Chat、Qwen-2.5；单图 VQA 另有 MiniGPT4 | §5.1、Table 1、Table 4、Table 6 |
| 数据集 | 训练：Mantis Instruct 17,000 条；评测：NLVR2 6967、Q-Bench 1000、Mantis-Eval 217、BLINK 1901、MVBench 4000；另 MM-Vet、LLaVA-Bench、OK-VQA、MSCOCO | §5.1、Table 5 |
| ε / 步数 / 步长 | ε=12/255；扰动尺寸 336×336；\|δ\|=2；训练 20 epoch、batch 128、AdamW、初始学习率 10⁻⁴、余弦调度、衰减率 0.2、最大上下文 8192；无逐样本迭代 T | §5.1、§5.2、Fig. 3 |
| 方法参数 | 5 项权重 λ1=λ2=λ3=1，λ4=λ5=1.2；Table 12 只比全 1（72.9%）与 1.2（73.43%）两点；Hausdorff 的 k 值与实现未写 | Appendix J、Table 12 |
| 基线 | CPGC-UAP、UAP-VLP、Doubly-UAP、Jailbreak-MLLM；另在 Mantis-CLIP 上单测 Pandora's box、X-transfer；消融变体为 L_lm、+L_dec、+L_h、+L_ctg | §5.2、Table 6、Table 7 |
| 计算预算是否对齐 | 训练约 48 GPU 小时（A100，全部损失的梯度更新）；各基线训练预算未报；测试每样本 0.5 s（Jailbreak-MLLM 600 s） | Appendix I Table 10、Table 11 |
| 种子 / 重复 | 未报告 | 全文 |

`[我的]` 方向必录项：目标 `L_adv = λ1 L_lm + λ2 L_dec + λ3 L_h + λ4 L_ctg + λ5 L_ias`，其中 `L_lm = −(1/N) Σ log(1 − Pθ(t_{i+1} | s_{1:i}))`；`L_dec = (1/L) Σ_l cos(z^adv_l, z^clean_l)`；`L_h = −(1/L) Σ_l d_hd(Ā^clean_l, Ā^adv_l)`，`d_hd` 取 relaxed Pompeiu-Hausdorff（式 (3) 带 kth 选取，式 (5) 又变成全集 sup/inf，k 未给）；`L_ctg = −(1/(LH)) Σ_l Σ_h Σ_{i∈C} Σ_{j∈N} A^(l)_{:,h,i,j}`；`L_ias = (1/(LH)) Σ_l Σ_h Σ_{k=1}^{K} Σ_{i∈I^(k)} A^(l)_{h,i,t_idx^(k)}`。约束为 `‖δ_k‖∞ ≤ ε`，`δ_k ∈ R^{336×336}`，`x'_k = x_k + δ_k`（k<M，主实验 k=2）；无 mask，无语义约束，无防御内层目标。特征目标取在 LLM decoder 的全部 L 层、每层 H 个注意力头（未列具体层名/索引）。权重由单点比较定（Appendix J），不是网格搜索；未报告损失轨迹、梯度范数或收敛迭代数，只有 CI（0.14→0.31）和 ΔCLIPScore=−0.33 两个辅助量（Appendix L）。分项消融见 Table 3。

## 方法

- 问题设定：黑盒场景下学固定数量的通用扰动 δ1…δk（k<m），推理时不知道目标模型用多少张图、什么顺序，攻击者也不能改文本 embedding —— [Problem Setting，PDF 第 3 页](method.md)
- 对抗语言建模损失：压低正确 token 的概率（最小化 `−Σ log(1−Pθ)`），使错误 token 概率上升 —— [Eq. (1)，PDF 第 3 页](method.md)
- 对抗隐状态损失：逐层取头平均隐状态与干净输入隐状态的余弦相似度求均值的负值，推开 clean/adv 表示 —— [Eq. (2)，PDF 第 3 页](method.md)
- 对抗注意力损失：头平均后的注意力分布用 Pompeiu-Hausdorff 距离度量，按层取负均值最大化差异 —— [Eq. (3)–(6)，PDF 第 4–5 页](method.md)
- 传染损失：提高干净 token 对扰动图像 token 的注意力权重，使固定数目的扰动也能经由自注意力影响未扰动图 —— [Eq. (7)，PDF 第 5 页](method.md)
- 索引注意力抑制：压低图像 token 对「Image k:」索引 token 的注意力，削弱位置锚定 —— [Eq. (8)，PDF 第 5 页](method.md)
- 联合目标与优化：式 (9) 加权求和，冻结 MLLM 只优化扰动，AdamW 20 epoch、批 128 —— [Eq. (9)、§5.1，PDF 第 5 页](method.md)

`[我的]` 改的是被优化的量：在冻结代理的 decoder 上叠 5 个损失项，优化器换成朴素梯度上升后损失构造仍是方法核心，归 advanced-objective 成立。与 FIA/NAA/P2FA 等特征级迁移攻击不共享代理、ε、T 的口径，数字不可直接横比。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 跨 7 个目标模型、5 个数据集平均 | LAMP 75.8%、最强基线 56.3%，+19.5 点；`[我的]` 按 Table 6 复算 75.81% / 56.26% / +19.55，基线口径是 4 个通用基线逐数据集取最优再跨数据集平均 | Table 1、Table 6、§5.2 | 单次，未报种子 | 同表内对齐；**含白盒行**（阴影行 Mantis-CLIP 51.5→71.9） |
| `[我的]` 去掉白盒行复算 | 6 个目标模型：57.05%→76.45%，+19.40 点；白盒行 51.51%→71.94%，+20.43 点 | Table 6 复算 | — | 域 R2 要求白盒与黑盒分开报 |
| `[作者]` 逐目标模型 | Mantis-CLIP 71.9（+20.4）、SIGLIP 71.9（+20.3）、Idefics2 72.4（+23.2）、VILA-1.5 76.2（+20.1）、LLaVA-v1.6 78.9（+20.4）、Qwen-VL-Chat 79.9（+15.5）、Qwen-2.5 79.4（+16.9） | Table 1、Table 6 | 单次 | 同上 |
| `[作者]` 逐数据集 | Mantis Eval 77.7、NLVR2 59.7、BLINK 85.7、Q-Bench 76.0、MVBench 80.0 | Table 1 | 单次，表内均值 | 同上 |
| `[作者]` 损失消融（Mantis Eval / NLVR2 / BLINK） | 全 5 项 73.43/52.73/84.86；去 L_ias 70.32/49.33/82.64；lm+h+ias 67.12/48.56/78.90；lm+dec+ctg 67.89/48.10/77.87；lm+h+ctg 67.32/48.34/78.90；lm+dec+h 68.66/44.35/74.34 | Table 3、§5.2 | 单次；非全因子 | 与 Table 7 的 lm+dec+h+ctg=71.88/50.47/80.86 冲突，见待核 |
| `[作者]` 预算 / 扰动数 / 位置 | Fig. 3：ε 升到 12/255 后 ASR 趋平；\|δ\| 由 1 到 2 明显上升后趋平；first_two 最好、last_two 次之、first/last 最差 | Fig. 3，§5.2 | 图读数，无逐点数值 | 3a 图例含 6 个模型，3b 只写 Mantis-CLIP/Mantis-Eval |
| `[作者]` 权重敏感性 | 全 1：72.9%；λ1–3=1、λ4–5=1.2：73.43%（Mantis-CLIP，Mantis Eval） | Appendix J、Table 12 | 单模型单数据集 | 只比两点 |
| `[作者]` 黑盒防御 | 两种 query-based 防御下 70.23%、69.21%（对照方法 56.33%、20.21%） | Table 2、Table 8 | 单次，未报 clean accuracy | 与主表 73.43 不同，防御设置未细说 |
| `[作者]` 不可感知性 | LPIPS 0.021，最强基线 0.068 | §5.2 正文 | 单次数值 | Appendix K 写「Tab. 12」但该表是权重表 |
| `[作者]` 单图/多图 VQA 泛化 | Mantis-CLIP 上 Mantis Eval 70.32、MM-Vet 73.45、LLaVA Bench 68.31 | Table 4 | 单次 | Mantis Eval 与主表 73.43 不一致（待核） |
| `[作者]` 训练/测试开销 | 48 GPU 小时（A100）、每样本 0.5 s；Jailbreak-MLLM 600 s | Table 10、Table 11 | 均值，无方差 | 基线训练预算未报 |

## 局限

- `[作者]` 没有独立的局限或失败分析章节；结论只写「promising results demonstrate the superiority」，未写适用边界。
- `[我的]` 全文单次运行，未报种子、方差或置信区间，摘要与 Table 1 却写「significantly outperforms」「significantly in all settings」——无统计检验支撑。
- `[我的]` 只训练过一个代理（Mantis-CLIP），未换代理（如 Mantis-SIGLIP 或非 Mantis 家族）验证「通用扰动 + decoder 损失」的可迁移性；跨目标模型成立，跨代理没测。
- `[我的]` Table 1 的 Overall 把代理本身一行（白盒）算进平均。按域 R2.3 必须分开：黑盒 6 行复算 +19.40 点，白盒行 +20.43 点，差值本身不大，但混合口径仍不合格。
- `[我的]` 消融缺单因子：只有去 L_ias 是单独去掉一项（73.43→70.32）；L_dec 与 L_ctg、L_h 与 L_ias 等都成对去掉，且没有不带 L_lm 的组合。按方向 R2.1，除 L_ias 外各项的贡献都不能单独归因。
- `[我的]` 权重 λ4=λ5=1.2 只在 Mantis-CLIP / Mantis-Eval 上比了两点（全 1 为 72.9，1.2 为 73.43），没有跨模型、跨数据集的权重扫描，也没有与其它 λ 组合的对照。
- `[我的]` 方向 R2.3：论文只报 ASR；没有五个损失项各自的损失值轨迹、梯度范数或收敛行为。Appendix L 的污染指数 CI 和梯度相似度（0.0032、0.0021）是对「传染」机制的行为证据，但不覆盖 L_dec、L_h、L_ias。
- `[我的]` 基线训练预算未报（LAMP 为 17,000×20 epoch、5 项损失、48 GPU 小时）；「最强基线」是否在同等训练量下得到，无法从论文确认。
- `[我的]` 防御实验（Table 2/8）未报 clean accuracy（域 R2）：防御本身是否降低模型精度、进而抬高 ASR，无法区分。
- `[我的]` Table 6 有多行重复：Jailbreak-MLLM 在 Mantis-CLIP 行的 5 个数字与 UAP-VLP 行完全相同；VILA-1.5 与 LLaVA-v1.6 的 Jailbreak-MLLM 行逐格相同；不少单元格尾数集中在 .23/.32/.45/.54/.67。按原文照录，但数字可信度打折。
- `[我的]` 论文称「first adversarial attack targeting multi-image MLLMs to our knowledge」，但 Related Work 列了 AnyDoor、MLAI 等多图/视频攻击；「first」限定了通用扰动与多图 MLLM，行文需照抄限定词，不能写成「首个多图 MLLM 攻击」。

## 待核

- Table 3 与 Table 7 的同一消融组合 lm+dec+h+ctg 在 Mantis-CLIP 上数值不一致：Table 3 为 70.32 / 49.33 / 82.64，Table 7 为 71.88 / 50.47 / 80.86（三列同为 Mantis Eval / NLVR2 / BLINK）。
- Table 4 的 Mantis-CLIP 行 LAMP Mantis Eval 为 70.32，与 Table 1、Table 6 的 73.43 不一致；Table 4 的基线（CPGC-UAP 49.23、Jailbreak-MLLM 44.45、Doubly-UAP 46.45）也与 Table 6 同模型同数据集（51.66、54.68、56.87）不一致。
- Table 2 与 Table 8 四个数字逐格相同（70.23 / 69.21 / 56.33 / 20.21），Table 8 只是把对照方法从 Liu et al. 2024a 换成 Huang et al. 2025；两次是否为独立实验、还是同一结果的复用，原文未说明。
- Appendix K 写「as detailed in Appendix K」「Tab. 12」报告 LPIPS，但 Table 12 是超参数敏感性表（72.9 与 73.43）；LPIPS 0.021 / 0.068 只在 §5.2 正文出现，无对应表。
- Appendix L 写「without L_ctg，CI=0.14、ASR 61.1；with L_ctg，CI=0.31、ASR 73.4」，但 61.1 低于 Table 3 中任何含其余四项的 3/4 损失组合（最低 67.12）；该组实验的损失配置未写明。
- 式 (3) 的 relaxed `d_hd` 含 kth 选取，式 (5) 改为全集 sup/inf；k 的取值、近似方式与实现未给。注意力矩阵为 T×T（上下文上限 8192），Hausdorff 的复杂度未分析，Appendix I 只给总 GPU 小时数。
- `L_ctg` 中式 (7) 的 `A^(l)_{:,h,i,j}` 方向：正文写「how much clean token i contributes to the perturbed image token j」，图 2 图注写「clean tokens to place greater attention to noisy image tokens」；按注意力矩阵惯例 `A_{i,j}` 应为 query i 对 key j 的注意力，两种读法方向相反。
- 「position-invariant」与 Fig. 3c：扰动按槽位分配（`x'_k = x_k + δ_k`），且 first_two 最好、first/last 最差，说明位置仍影响 ASR；Fig. 7/8 的翻转示例是定性展示，没有位置置换的定量表。
- 336×336 的扰动如何适配其他目标 MLLM（VILA-1.5、Qwen-VL-Chat、LLaVA-v1.6 等）的图像分辨率与预处理，原文未说明。
- 开放式任务（MM-Vet、LLaVA-Bench、OK-VQA、MSCOCO captioning）上 ASR 的判定规则未定义；Table 9 图注用 CIDEr 与 accuracy，Appendix H 正文却说报告「与攻击者选定标签 Unknown 的语义相似度」，两处口径不同。
- 全文未报种子、重复次数与方差；代码链接未给出，复现入口只有 arXiv 编号 2601.21220v1。

## 覆盖

本文 9 节、8 张主图（Fig. 1–8）、12 张表，覆盖第 1–16 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 7 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Appendix](appendix.md)（第 8 页）、[Reference](reference.md)（第 10 页）。
图表：[assets/index.md](assets/index.md)（45 个文件：8 张裁切主图 + 37 张嵌入分格）。
