---
type: Digest
title: 速览：Boosting the transferability of adversarial attacks with global momentum initialization
description: GI 把 MI-FGSM 的动量起点从 g0=0 换成「先跑 P=5 步、步长放大 S=10 倍」得到的全局动量，再进正式 T=10 步；在 ImageNet 1000 张、ε=16、α=1 下，GI-MI-CT 相对 MI-CT 平均 +8.1 点，四模型集成打九个防御平均 95.4%（SOTA 89.0%）。预算上 GI 多花 P 步，但表 8 给基线补了同样 P+T 步做对照，仍差 13.2 点；这是本库里少见的做了预算对齐的动量论文。
status: draft
coverage: full
paper_title: Boosting the transferability of adversarial attacks with global momentum initialization
generated:
  by: human:vjp2964ztn-cyber
  at: 2026-12-08T22:10:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-06T00:00:00+08:00
---

# 速览：Boosting the transferability of adversarial attacks with global momentum initialization

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 1000 张、ε=16、T=10、α=1、P=5、S=10 下，**GI-MI-CT-FGSM 相对 MI-CT-FGSM 的七模型平均成功率从 73.2% 提到 81.3%（+8.1 点）**；四模型集成打九个高级防御时 GI-VNI-CT-FGSM 平均 **95.4%**，比此前 SOTA 的 89.0% 高 6.4 点。`[我的]` 关键不在 +8.1 点，而在表 8：作者给基线补了**同样的 P+T=15 步**（前 5 步大步长）后，基线只有 68.1%，仍比 GI 的 81.3% 低 13.2 点——这排除了「只是多跑了几步」这个最平凡的归因，是本库动量类论文里少见的正面对照。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | **单代理**：Inc-v3、Inc-v4、IncRes-v2、Res-101 逐个作为白盒代理；集成设定用这四者 | [§4.1，PDF 第 6 页](experiment.md)；[表 5，PDF 第 9 页](experiment.md) |
| 评测模型 | 四个正常训练模型 + 三个对抗训练模型（Inc-v3ens3/ens4、IncRes-v2ens）；另外专门测 ViT、Swin-b、Mixer-mlp、DeiT 与两个对抗训练架构；防御九个：HGD、R&P、NIPS-r3、JPEG、FD、ComDefend、NRP、RS、Bit-Red | [§4.1，PDF 第 6 页](experiment.md)；[表 4、表 6，PDF 第 8–9 页](experiment.md) |
| 数据集 | ILSVRC 2012 验证集随机 1000 张（与 NIPS 2017 对抗赛同源），各类别不同且原本都被正确分类；视频用 UCF-101 | [§4.1，PDF 第 6 页](experiment.md)；[§4.6，PDF 第 9 页](experiment.md) |
| ε / T / α / μ | **ε=16（原文未写 /255）**、T=10、**α=1**（注意不是本库常用的 ε/T=1.6）、μ=1；DIM 变换概率 0.5、TIM 7×7 高斯核、SIM 尺度数 5 | [§4.1，PDF 第 6 页](experiment.md) |
| GI 超参 | 预收敛步数 **P=5**、全局搜索因子 **S=10**（预收敛步长 S·α=10） | [§4.1，PDF 第 6 页](experiment.md)；[§4.7，PDF 第 9 页](experiment.md) |
| 基线 | 优化类：MI-FGSM、NI-FGSM、VT；变换类：DIM、TIM、SIM、CT（三者组合）；更新类 SOTA：SIA、Admix、EMI、SSA、PI-FGSM；视频：FGSM、TT | [§4.1，PDF 第 6 页](experiment.md)；[§4.6，PDF 第 9 页](experiment.md) |
| 计算预算是否对齐 | **部分对齐，且作者做了一次关键对照**。按 `BP = T × N`：MI-FGSM=10、GI-MI-FGSM=**15**（多 P=5 步）；CT 里 SIM 的尺度数 5 使每步可能不止一次反传，GI-MI-CT 的具体 BP 原文未给。但**表 8 让 MI-CT-FGSM 也跑 P+T=15 步**，在同样迭代数下 GI 仍领先 13.2 点。相比之下视频实验的 T=1 却未说明 P 是否同步调整 | [表 8，PDF 第 11 页](experiment.md)；[§4.6，PDF 第 9 页](experiment.md) |

## 方法

- `[作者]` **把动量起点从零改成「预热过的全局动量」**：算法 1 先在预收敛阶段跑 P 步 MI 更新，再把得到的 $g_P$ 赋给正式攻击的 $g_0$。被改的只有历史状态，损失、投影、步长规则都没动——按本方向 R4 判据，归属 gradient-based 无争议。→ [算法 1，PDF 第 5 页](method.md)
- `[作者]` **预收敛阶段用放大 S 倍的步长**：$x_{adv}^{t+1} = \mathrm{Clip}(x_{adv}^t + S\alpha\,\mathrm{sign}(g_{t+1}))$。作者的理由是常规小步长把样本困在很窄的数据分布里，直接放大正式攻击的步长又会过拟合（图 2a），所以把「大步探索」隔离到**不作用于最终图像语义**的预热阶段。→ [§3.2，PDF 第 5 页](method.md)
- `[作者]` **「梯度消除」的定义**：动量是时间序列过程，前几步的梯度还没收敛，余弦相似度接近零，方向随机；作者把「因未充分收敛导致攻击方向一致性低」命名为 gradient elimination。图 4 用相邻迭代梯度余弦相似度与「隔相同距离的第 1 步 vs 第 10 步」的对比展示该现象。→ [§3.1 与图 4，PDF 第 4 页](method.md)
- `[作者]` **理论依据**：用两次泰勒展开得到 $\Delta J_1 \approx \mathrm{sign}(g_1)\cdot\mathrm{sign}(g_1) > 0$，进而写成 $\Delta J_n \approx \mathrm{sign}(g_1)\cdot\mathrm{sign}(g_n)$，据此主张「梯度一致性越高、损失增长越大」。→ [式 (3)–(6)，PDF 第 5 页](method.md)
- `[作者]` **可组合性**：GI 不绑定某一攻击，论文给出 GI-MI、GI-NI、GI-VT 与 CT、SSA、Admix、SIA、PI 等组合。→ [§4.3，PDF 第 8 页](experiment.md)
- `[我的]` **「全局」是探索步长带来的，不是全局最优的证明**。S=10、P=5 都在同一批被攻击模型上调出来（§4.7、图 5），作者没有给出「找到的动量更接近全局最优」的直接量，只给了成功率。按方向 R2.3，缺的是中间量：GI 前后相邻梯度余弦相似度虽然在图 4 定性展示，但没有任何一张表把它与成功率做逐样本对应。→ [§4.7，PDF 第 9 页](experiment.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 只加 GI 就能提升单代理迁移性 | IncRes-v2 代理打 Inc-v3：MI 58.7→**73.9**（+15.2）、NI 61.6→**77.1**（+15.5）；四代理 Avg 列 MI 36.2→40.6、IncRes-v2 43.3→49.6 | [表 1，PDF 第 7 页](experiment.md) | 单次，未报种子数 | **不对等**：GI=15 步 vs 基线 10 步；但表 8 补做了同迭代数对照 |
| `[作者]` 对对抗训练模型提升有限 | Inc-v3 代理打 Inc-v3ens3：MI 14.5→**14.3**（反而 -0.2）、NI 13.7→**13.4**（-0.3）；打 Inc-v3ens4 的 NI 13.9→**12.0**（-1.9） | [表 1，PDF 第 7 页](experiment.md) | 单次 | 同表内对照；作者自己承认这一点，并说叠加输入变换后消失 |
| `[作者]` 与 CT 组合平均提升 8.1 点 | Inc-v3 代理：MI-CT 73.2→GI-MI-CT **81.3**；NI-CT 69.7→GI-NI-CT **79.7**；VMI-CT 81.7→GI-VMI-CT **90.7**；VNI-CT 83.2→GI-VNI-CT **90.7** | [表 2，PDF 第 7 页](experiment.md) | 单次 | VT 系列有额外时间/空间代价，作者明说 GI 版耗时「不到十分之一」，但这是墙钟比较，不是反传数比较 |
| `[作者]` 能叠到已有 SOTA 上 | Inc-v3 代理七模型平均：SSA-CT-MI 90.2→**93.5**、SIA-MI 80.2→**87.6**、Admix 78.5→**84.5**、EMI 69.3→**75.8**、PI-CT-MI 69.6→73.1 | [表 3，PDF 第 8 页](experiment.md) | 单次 | 全部为 +P 步后的比较；SSA 那一档只 +3.3 点，接近噪声带 |
| `[作者]` 跨架构也有效 | 集成代理：MI-CT 61.1→GI-MI-CT **67.6**；VMI-CT 64.1→GI-VMI-CT 70.6。但对抗训练的 Resnet-101ᵃᵈᵛ 只 25.7→28.6、Swin-bᵃᵈᵛ 20.6→21.8 | [表 4，PDF 第 8 页](experiment.md) | 单次 | 非对抗架构的 +6.5 点出噪声带；两个对抗训练列的 +2.9/+1.2 点落在噪声里 |
| `[作者]` 集成攻击接近白盒水平 | 四模型集成：GI-MI-CT Avg 94.8→**98.6**；GI-VNI-CT 97.0→**99.3** | [表 5，PDF 第 9 页](experiment.md) | 单次 | 同设定同预算口径（均 +P 步） |
| `[作者]` 九个防御平均 95.4%，超 SOTA 6.4 点 | 集成代理：VNI-CT 89.0→GI-VNI-CT **95.4**；MI-CT 84.4→GI-MI-CT 91.8；NI-CT 82.6→GI-NI-CT 91.6 | [表 6，PDF 第 9 页](experiment.md) | 单次 | 摘要的 95.4% 是**集成 + 九个防御**的均值，不是单代理；RS 列仍只有 87.2 |
| `[作者]` 视频上平均 +15% 以上 | TT→GI-TT-FGSM：NL-Res101 代理 54.5→**69.7**（+15.2）、SlowFast-Res101 54.1→**73.3**（+19.2）、TPN-Res101 52.5→**69.5**（+17.0） | [表 7，PDF 第 10 页](experiment.md) | 单次 | `[待核]` 视频设 T=1，但 P 是否仍为 5 未说；若仍是 5，则 GI 用 6 步打 FGSM/TT 的 1 步，预算不对等 |
| `[作者]` 同迭代数下 GI 仍大幅领先 | MI-CT-FGSM 跑满 P+T=15 步：68.1；GI-MI-CT-FGSM：**81.3** | [表 8，PDF 第 11 页](experiment.md) | 单次 | **本篇最干净的对照**：迭代数相同，唯一变量是动量初始化。注意该基线 68.1 与表 2 的 73.2 不同，因为前 5 步用了大步长 |

## 局限

- `[作者]` **明确写了局限节**：跨模型结构（ViT 等）下性能仍显著下降，本文方法「没有很好解决」；只在分类任务上验证，其他任务待探索。结论还把「把预收敛过程并入迭代攻击以降低时间成本」列为未来工作。→ [§5，PDF 第 10 页](conclusion.md)
- `[作者]` 承认单独用 GI 时，对**对抗训练模型**的提升远不如正常训练模型，原因是其本身迁移性低、原攻击方向探索不到更好的全局方向；叠加输入变换后该现象消失。→ [§4.2 末段，PDF 第 7 页](experiment.md)
- `[我的]` **理论式里的两个量被偷换了**。式 (6) 先写 $\Delta J_1 = \alpha\cdot\mathrm{sign}(g_1)\cdot g_1$，下一行变成 $\approx \mathrm{sign}(g_1)\cdot\mathrm{sign}(g_1)$——既丢了 $\alpha$，又把 $g_1$ 换成 $\mathrm{sign}(g_1)$。而图 4 用的「梯度一致性」是**余弦相似度**，和符号向量的点积不是一回事（后者随维度线性放大、也不归一化）。所以「一致性越高损失越大」的推导只在同一段里自洽，不能当成对余弦一致性成立。→ [式 (6)，PDF 第 5 页](method.md)；[图 4，PDF 第 4 页](method.md)
- `[我的]` **图 4 是定性证据，关键数字不在文本层**。「第 1 步与第 3 步的一致性比第 10 步与第 8 步低近 0.3，GI 后小于 0.1」是作者据图读数；PDF 文本层没有任何一格数值。本方法的核心诊断量只存在于图里。→ [图 4，PDF 第 4 页](method.md)
- `[我的]` **P=5、S=10 是在评测集上扫出来的**。§4.7 用六个黑盒模型扫 P 与 S，取稳定点，然后 §4.2–4.6 又在同一批模型上报成绩；图 5 的数值同样只在曲线里。这给表 1–6 的数字带来一点乐观偏差。→ [§4.7 与图 5，PDF 第 9–10 页](experiment.md)
- `[我的]` **视频实验的预算口径没交代**。§4.6 设 T=1，但没有说预收敛 P 是否仍取 5；如果仍取 5，GI-FGSM/GI-TT-FGSM 每样本跑了 6 次反传，而 FGSM 只跑 1 次，「+15%」就不能直接归给动量初始化。→ [§4.6 与表 7，PDF 第 9–10 页](experiment.md)
- `[我的]` **α=1 偏离本库的标准口径**。MI-FGSM/NI-FGSM 的通行设置是 ε=16、T=10、α=ε/T=1.6；本篇写 α=1 并称沿用 Wang & He (2021)、Xie et al. (2019) 的标准设置，原文没有解释这个差异。引用跨论文数字时须带上 α。→ [§4.1，PDF 第 6 页](experiment.md)
- `[我的]` **单次运行、未报种子数**。表 1–8 全部没有方差，P=5/S=10 的消融图也没有误差条。表 3 中 SSA 那档只 +3.3 点、表 4 的对抗训练列只 +1.2 点，都在噪声带内。→ [表 3–4，PDF 第 8 页](experiment.md)；[sample-size-noise](../../../thoughts/notes/sample-size-noise.md)
- `[我的]` **防御侧未报 clean accuracy**，按领域 R2.1 不能把 ASR 变化单独归因到攻击变强。→ [表 6，PDF 第 9 页](experiment.md)
- `[我的]` **「GMI」这个文件名与论文方法名不一致**：PDF 里方法缩写是 **GI**（Global Momentum Initialization）；GMI 是本地文件名，不是论文术语，术语表按 GI 收录。→ [摘要，PDF 第 1 页](abstract.md)

## 待核

- `[待核]` 全篇未报种子数、重复次数与方差（表 1–8、图 2–5）。
- `[待核]` ε=16 原文没有写「pixel values in [0,255]」，无法确认是 16/255 还是其他尺度。
- `[待核]` α=1 与通行 α=1.6 的差异原因。
- `[待核]` 预收敛阶段是否与正式攻击使用同一套输入变换（CT/SIM）。算法 1 里写的是 $\nabla_x J(x_{adv}^t,y)$，没有变换算子；但组合实验名为 GI-MI-CT-FGSM，实际实现是否对预热步也做 CT 未交代，直接影响 BP 的核算。
- `[待核]` 表 8 的基线「前 P 步大步长、后 T 步小步长」的大步长具体取值（是否等于 S·α=10）未写。
- `[待核]` 视频实验 T=1 时 P 与 S 的取值。
- `[待核]` 图 2、图 3、图 5 的数值只在曲线/示意里，文本层读不到。代码仓库 https://github.com/Omenzychen/Global-Momentum-Initialization 本次未访问。
- `[待核]` 版本为期刊正式版：*Expert Systems With Applications* 255 (2024) 124757，DOI `10.1016/j.eswa.2024.124757`，2023-12-20 收稿、2024-07-08 录用、2024-07-14 在线；不是预印本。→ [PDF 第 1 页](paper.pdf#page=1)

## 覆盖

本文 8 节、9 张图表，覆盖第 1–10 页（含参考文献第 10 页）。第 1 页 3 张、第 2 页 2 张、第 3 页 2 张、第 9 页 1 张位图未落入任何章节；第 4 页 1 张归 method。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 9 页）、[Acknowledge](acknowledge.md)（第 10 页）、[Reference](reference.md)（第 10 页）。
图表：[assets/index.md](assets/index.md)（9 个文件）。
