---
type: Digest
title: 速览：Improving Transferability of Adversarial Examples with Input Diversity
description: DIM 在每次迭代以概率 p 把输入随机缩放到 [299,330) 再补零到 330，用变换后的输入求梯度；梯度查询数与 I-FGSM 相同，主张在 ImageNet 5000 张、ε=15、N≈18.75 下单代理黑盒比 I-FGSM 高 10–30 点，NIPS 2017 六项均值 73.0%，但未报种子数、p 需手调。
status: draft
coverage: full
paper_title: Improving Transferability of Adversarial Examples with Input Diversity
generated:
  by: human:vjp2964ztn-cyber
  at: 2026-12-07T14:52:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Improving Transferability of Adversarial Examples with Input Diversity

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 验证集 5000 张、ε=15（**原文未写 /255 分母**）、N=min(ε+4, 1.25ε)、α=1、μ=1、变换概率 p=0.5 的单代理设定下，DI2-FGSM 在标准训练黑盒模型上的成功率比 I-FGSM 高 10–30 点（以 Res-152 为代理：Inc-v3 上 **53.8% vs 20.8%**，Inc-v3ens4 上 **11.1% vs 4.6%**），白盒几乎不掉（**99.2% vs 99.1%**）；叠加动量后的 M-DI2-FGSM 在 NIPS 2017 三个防御提交与三个官方基线上的六项均值为 **73.0%**，比官方 top-1 高 **6.6 点**。`[作者]` 机制是「每次迭代以概率 p 变换输入再求梯度」，不改变更新规则。`[我的]` 关键优势是**梯度查询数不增加**：每次迭代仍只做一次前向-反向，BP 与 I-FGSM 同为 N，这是本方向少见的算力对齐；但 p 是手调超参（默认 0.5，NIPS 实验改用 0.4），且全文未报种子数。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单模型设置：Inc-v3、Inc-v4、IncRes-v2、Res-152 四个标准训练模型轮换；集成设置：六模型同步攻击、留一验证 | [§4.1–§4.3，PDF 第 4–6 页](experiment.md)；[表 1](experiment.md)、[表 3](experiment.md) |
| 评测模型 | 7 个：Inc-v3、Inc-v4、IncRes-v2、Res-152（标准训练）＋ Inc-v3ens3、Inc-v3ens4、IncRes-v2ens（对抗训练集成）；NIPS 实验另加 TsAIL、iyswim、Anil Thomas、Inc-v3adv | [§4.1，PDF 第 4 页](experiment.md)；[表 4，PDF 第 8 页](experiment.md) |
| 数据集 | ImageNet 验证集 5000 张，筛选条件是「被所有被测网络正确分类」，统一 resize 到 299×299×3；C&W 实验另用 1000 张 | [§4.1，PDF 第 4 页](experiment.md)；[§4.2，PDF 第 6 页](experiment.md) |
| ε / 步数 N / 步长 α | ε=15（**未写 /255**）；α=1；N=min(ε+4, 1.25ε)；动量衰减 μ=1；ℓ∞ 约束；攻击成功按「受害模型误分类」计（untargeted 口径，原文未显式声明） | [§4.1，PDF 第 4 页](experiment.md)；[式 (1)–(4)，PDF 第 2–3 页](method.md) |
| 基线 | FGSM、I-FGSM、MI-FGSM；C&W（250 iter、lr 0.01、confidence 10）作非 FGSM 族的泛化验证；NIPS 侧含 MI-FGSM 官方成绩 | [表 1–2，PDF 第 5–6 页](experiment.md)；[表 4，PDF 第 8 页](experiment.md) |
| 变换种类与参数 | T(·)=随机缩放→随机补零：先 resize 到 rnd×rnd×3，`rnd ∈ [299, 330)`，再随机补零到 330×330×3；**可微**，梯度可穿过变换回传 | [§3.3 与脚注 1，PDF 第 3 页](method.md)；[§4.1，PDF 第 4 页](experiment.md) |
| 变换概率 p | p=0.5（默认，原文「对原图与变换图同等关注」）；NIPS 实验按图 4 趋势取 p=0.4 | [§4.1，PDF 第 4 页](experiment.md)；[§4.5，PDF 第 7 页](experiment.md) |
| 变换次数 N | **每次迭代只对 1 个输入求梯度**，以概率 p 决定该输入是否被变换；不存在「N 个副本平均」。因此梯度查询数 = 迭代数 | [式 (5)–(6)，PDF 第 4 页](method.md) |
| 无变换对照 | **有，且同代码同超参**：p=0 退化为 I-FGSM / MI-FGSM，表 1、表 3、表 4 均并列这两个基线行 | [§3.4，PDF 第 4 页](method.md)；[表 1，PDF 第 5 页](experiment.md) |
| 计算预算是否对齐 | 按 `BP = T × N`（[评测协议](../../../thoughts/evaluation-protocol.md)）：DI2-FGSM / M-DI2-FGSM 均为 **BP ≈ 18.75**（NIPS 实验 N=10），与 I-FGSM / MI-FGSM **完全相同**；集成设置按 K 个模型各一次反传，故 BP 乘 6 或 8 | [§4.1、§4.3、§4.5，PDF 第 4–7 页](experiment.md) |

## 方法

- `[作者]` **变换只作用在梯度估计点**：更新式 Xadv_{n+1} = Clip{Xadv_n + α·sign(∇_X L(T(Xadv_n; p), y; θ))}，扰动加在**原图**上，T 只改变求梯度的位置；这是它与「先变换输入再攻击」类方法的差别。→ [§3.3 式 (5)，PDF 第 3–4 页](method.md)
- `[作者]` **T 是随机缩放＋随机补零**：先 resize 到 rnd×rnd×3（rnd∈[299,330)），再随机补零回 330×330×3。两者都可微，所以梯度能穿过变换回传到 Xadv_n；作者在脚注说明也试过旋转与翻转，但缩放＋填充迁移性最好（**无数值**）。→ [§3.3 与脚注 1，PDF 第 3 页](method.md)
- `[作者]` **p 是白盒-黑盒折中旋钮**：p=0 退化为 I-FGSM（过拟合）；p=1 只用变换输入，黑盒显著升、白盒显著降，因为攻击者「看不到原图」。→ [§3.3，PDF 第 3–4 页](method.md)；[图 4，PDF 第 6 页](experiment.md)
- `[作者]` **M-DI2-FGSM 只把式 (4) 的梯度换成变换输入的梯度**：g_{n+1} = μg_n + ∇L(T(Xadv_n;p),y;θ) / ‖∇L(T(Xadv_n;p),y;θ)‖₁，其余动量归一化与 sign 更新不变。→ [式 (7)，PDF 第 4 页](method.md)
- `[作者]` **退化关系明确**：p=0 → MI-FGSM / I-FGSM；μ=0 → DI2-FGSM；N=1 → FGSM。三个旋钮把整个 FGSM 族串成一张图（图 2）。→ [§3.4 与图 2，PDF 第 4 页](method.md)
- `[作者]` **集成按 logits 加权融合**：l(X;θ₁…θ_K)=Σ w_k·l_k(X;θ_k)，Σw_k=1；单模型集成实验取 w_k=1/6，NIPS 实验前七个模型 1/7.25、Inc-v3adv 0.25/7.25。→ [§3.5 式 (8)，PDF 第 4 页](method.md)；[§4.3、§4.5，PDF 第 6–7 页](experiment.md)
- `[我的]` 按方向 R4 判定归属：变换发生在**每次迭代的前向里**，只改变用于更新的梯度方向，不改损失项、不改动量规则、不引入额外优化步，因此归 `input-transformation-based`。它与后续 BSR/CWT 的分野在于：DIM 的变换**保内容**（只改尺度与位置），BSR 打乱块序、CWT 做块内插值。→ [§3.3，PDF 第 3–4 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 单模型设置下 DI2-FGSM 显著提升黑盒、白盒几乎不掉 | 以 Res-152 为代理：Inc-v3 **53.8 vs 20.8**（+33.0）、Inc-v3ens4 **11.1 vs 4.6**（+6.5）、白盒 Res-152 **99.2 vs 99.1** | [表 1，PDF 第 5 页](experiment.md)；[§4.2，PDF 第 5–6 页](experiment.md) | 单次，未报种子数 | 同代码同超参（cleverhans 实现），p=0 即 I-FGSM 行，**预算完全对齐**，是本方向少见的干净对照 |
| `[作者]` 叠加动量后 M-DI2-FGSM 大幅领先 MI-FGSM | 以 IncRes-v2 为代理：Inc-v4 **67.4 vs 45.9**（+21.5）、Inc-v3ens3 **25.1 vs 15.3**（+9.8） | [表 1，PDF 第 5 页](experiment.md)；[§4.2，PDF 第 5 页](experiment.md) | 单次，未报种子数 | 同 ε/N/α/μ、同 7 个受害模型；两行均为单次梯度、预算相同 |
| `[我的]` 表 1 全表汇总 | 我按 12 个标准黑盒格重算：M-DI2 **65.3** vs MI-FGSM **41.4**（+23.9）；DI2 **36.9** vs I-FGSM **15.6**（+21.4）。12 个对抗训练黑盒格：M-DI2 **18.5** vs MI-FGSM **10.7**（+7.8） | [表 1，PDF 第 5 页](experiment.md) | 单次，未报种子数 | 均值跨 4 个代理 × 3 个受害模型，口径统一；作者未报这组均值，仅给单点例子 |
| `[作者]` 输入多样性不限于 FGSM 族，C&W 同样受益 | D-C&W vs C&W：以 Res-152 为代理，Inc-v3 **33.0 vs 11.4**、Inc-v3ens3 **13.1 vs 4.4**；1000 张、250 iter | [表 2，PDF 第 6 页](experiment.md)；[§4.2，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 1000 张与主实验的 5000 张不同，两表数值不可混算；C&W 预算 250 iter 远高于 FGSM 族的 ~19，只作族内对照 |
| `[作者]` 集成设置下 M-DI2-FGSM 在所有黑盒模型上最好 | 留出 Inc-v3ens3：M-DI2 **44.6** vs I-FGSM 12.9 / DI2 36.3 / MI-FGSM 22.8 | [表 3，PDF 第 6 页](experiment.md)；[§4.3，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 六模型集成、留一评测，同预算（BP 乘 6）；白盒侧 DI2/M-DI2 反而略低于 I-FGSM/MI-FGSM（作者承认，§4.3） |
| `[作者]` NIPS 2017 六项均值 73.0%，超 top-1 6.6 点 | M-DI2 **73.0** vs MI-FGSM 66.4、MI-FGSM\* 64.2、DI2 68.1、I-FGSM 62.4 | [表 4，PDF 第 8 页](experiment.md)；[§4.5，PDF 第 7–8 页](experiment.md) | 单次，未报种子数 | 八个模型集成、N=10、p=0.4；**6.6 点是与复现的 MI-FGSM（66.4）比，不是与官方成绩（64.2）比**，口径见「待核」 |
| `[作者]` 消融：p、N、α 三条曲线 | p 从 0 到 1：黑盒升、白盒降，p 小时黑盒升幅最大而白盒只小降；N 从 15 到 31：DI2 双升，M-DI2 在对抗训练模型上饱和；α 从 1/5 到 1/30：白盒升，DI2 黑盒不敏感 | [图 4–6，PDF 第 6–7 页](experiment.md)；[§4.4，PDF 第 6–7 页](experiment.md) | 单次，**数值只在图里** | 全部在六模型集成上做；只能作趋势引用，不能写成精确百分点 |

## 局限

- `[作者]` §4.6 承认「变换为何提升迁移」只是假设（不同网络决策边界共享结构、变换图落在边界附近的恶意区域），明确写「未来再用理论或实验验证」。→ [§4.6，PDF 第 8 页](experiment.md)
- `[作者]` 白盒有代价：集成设置下 DI2/M-DI2 的白盒成功率低于 I-FGSM/MI-FGSM，作者归因于「同时攻击多个网络更难」，并建议用更小的 p、更大的 N 或更小的 α 补回。→ [§4.3，PDF 第 6 页](experiment.md)
- `[我的]` **p 是手调超参，且随场景改**：默认 0.5，NIPS 实验按图 4 改 0.4；作者给的建议是「知道黑盒全新就取 p=1，混合就取中等值」。这意味着部署时 p 需要目标模型信息，不是无参数方法。→ [§4.4，PDF 第 6 页](experiment.md)；[§4.5，PDF 第 7 页](experiment.md)
- `[我的]` **变换族只有缩放＋填充**，脚注称试过旋转与翻转但「缩放＋填充最好」，没有给出对比数值；因此「随机变换」这个说法的适用范围比标题暗示的窄。→ [脚注 1，PDF 第 3 页](method.md)
- `[我的]` **单次运行、未报种子数**：变换本身是随机的（每步独立采样 rnd 与填充位置），其方差与抽样方差是两回事；5000 张把抽样区间压到约 ±1.4 点（n=5000、p≈0.5），但变换随机性的方差没有任何报告，无法判断 +6.5 这类小幅提升是否稳定。→ [表 1–4，PDF 第 5–8 页](experiment.md)；对照 [sample-size-noise](../../../thoughts/notes/sample-size-noise.md)（那篇按 n=1000 算 ±3 点，本文 n=5000 更窄）
- `[我的]` **只有 ImageNet 一个数据集**，按领域 R2.2 测不出数据分布的影响；也没有跨分辨率（299 固定）的验证。→ [§4.1，PDF 第 4 页](experiment.md)
- `[我的]` **NIPS 防御侧只评 3 个防御提交**（TsAIL、iyswim、Anil Thomas）＋3 个官方基线，且**未报任何模型的 clean accuracy**，按领域 R2.1 不能把 ASR 变化单独归因于攻击方法。→ [表 4，PDF 第 8 页](experiment.md)
- `[我的]` **73.0% 的领先口径偏乐观**：摘要与正文都说「超过 top-1 提交 6.6 点」，但表 4 里被称作「官方成绩」的 MI-FGSM\* 只有 64.2，66.4 是作者自己复现的 MI-FGSM。若以官方 64.2 为参照，领先是 8.8 点；以复现的 66.4 为参照才是 6.6 点。两种读法差别不大，但「top-1 提交」到底指哪一行，原文没有说清。→ [表 4，PDF 第 8 页](experiment.md)
- `[我的]` **对抗训练黑盒上的绝对水平仍然很低**：表 1 里 M-DI2-FGSM 在 IncRes-v2ens 上最高只有 19.0%（Res-152 代理），作者据此转入集成设置——这说明单模型＋输入变换对「集成对抗训练」几乎无效，不宜把 73.0% 的均值读成「对强防御有效」。→ [§4.3，PDF 第 6 页](experiment.md)

## 待核

- `[待核]` **ε 的分母未写**：全文写 `ϵ = 15`，未标 `/255`。同库其它论文写 15/255，但不能代填；NIPS 实验的 ε 从 {4,8,12,16}/255 里抽，倒是写清了分母。
- `[待核]` **N = min(ε+4, 1.25ε) 在 ε=15 时等于 18.75，不是整数**，取整方式（18 还是 19）未说明；这个公式来自 MI-FGSM 原文，那里 ε=16 恰好取到整数 20。
- `[待核]` **targeted / untargeted 未显式声明**：攻击成功按「误分类率」定义（表 1 图注），据此推断是 untargeted，但原文没写明，也没有 targeted 实验。
- `[待核]` **损失函数未明确指定**：式 (1) 写成 −1_{y_true}·log(softmax(l(X;θ)))，形式上是交叉熵，但正文没有一句「我们用交叉熵」；C&W 用的是另一套目标。
- `[待核]` **种子数、重复次数、方差均未报告**，表 1–4 都是单次结果。
- `[待核]` **MI-FGSM 与 MI-FGSM\* 的数值关系自相矛盾**：表 4 中 MI-FGSM=66.4、MI-FGSM\*=64.2，图注说 `*` 是「竞赛官方报告的结果」；正文却说「top-1 提交 MI-FGSM 只拿到 66.4%」。若官方是 64.2，则 66.4 是复现值，「超 top-1 6.6 点」的比较基准就不是官方成绩。需对照 NIPS 2017 排行榜原文。
- `[待核]` **5000 张的筛选口径**：原文写「被我们测试的所有网络正确分类」，是 7 个网络都对，还是仅 4 个标准训练网络？这决定评测集是否偏向「易样本」，进而影响 ASR 的绝对水平。
- `[待核]` **C&W 实验的 1000 张与主实验 5000 张的关系未说明**：是子集、重新抽样，还是另一批？两表的 ASR 不能直接并列。
- `[待核]` **图 4–6 的数值不在 PDF 文本层**，只能作趋势引用；「p 小则黑盒升幅最大」「M-DI2 在对抗训练模型上随 N 饱和」「DI2 对 α 不敏感」都是作者据图读数。
- `[待核]` **本文 PDF 是 arXiv:1803.06978v4**（页脚日期 2019-06-01），文件内未标会议；常被引作 CVPR 2019，但本次投喂未核对正式版是否有差异。
- `[待核]` 摘要称代码在 `https://github.com/cihangxie/DI-2-FGSM`，本次投喂未访问该仓库核对默认参数与变换实现。

## 覆盖

本文 7 节、14 张图表，覆盖第 1–10 页（含参考文献第 9–10 页，无附录）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 4 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（14 个文件）。
