---
type: Digest
title: 速览：Boosting Adversarial Transferability through Augmentation in Hypothesis Space
description: OPS 把「模型增广」写成在假设空间里对代理做扰动——用输入变换算子复合与随机扰动各采样 Np/Ne 个邻居再对梯度求平均；主张在 ImageNet 1000 张、ε=16、T=10 下单代理黑盒最高 97.5%，但主表用 (Np,Ne)=(30,30) 即 9010 次反传，是 BSR 的 45 倍，且全文无附录、无种子数。
status: draft
coverage: full
paper_title: Boosting Adversarial Transferability through Augmentation in Hypothesis Space
generated:
  by: human:vjp2964ztn-cyber
  at: 2026-12-07T15:20:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Boosting Adversarial Transferability through Augmentation in Hypothesis Space

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 验证集 1000 张（1000 类各一张）、ε=16（**正文未写 /255**，§4.4 用 `0.06 ≈ 16/255` 旁证）、T=10、α=1.6、μ=1、**单一代理 ResNet-18** 的设定下，OPS 把代理模型在假设空间里的邻居近似成 `f_θ∘op(x+δ)`，每次迭代采样 Np 个算子复合与 Ne 个扰动，对 1+Np·Ne 个梯度取平均后按 MI 更新。取 (Np,Ne)=(30,30) 时，标准训练黑盒最高到 **97.5%**（ResNeXt-50）、跨架构 **76.3%**（ViT），八防御均值 **80.0%**；取默认 (5,5) 时仍到 **88.8/58.7**，与最强基线 L2T 的 88.6/51.6 基本持平或略高。`[作者]` 称在迁移性与计算开销两方面都优于 SOTA。`[我的]` 这个「开销」指 GPU 时间与显存（图 2 的圆盘面积），**不是梯度查询数**：OPS(10,30,30) 是 10×(30×30+1)=**9010** 次反传，BSR 是 200、DIM 是 10；只有默认档 (10,5,5)=260 与 BSR 的 200 大致同预算，那一档的领先也只有 ViT 上 +7.1 点、其余列 +0.1~+3.4 点。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | **单一代理**：图像用 ResNet-18；点云用 PointNet。没有跨代理验证 | [§4.2，PDF 第 5 页](experiment.md)；[§4.3，PDF 第 7 页](experiment.md) |
| 评测模型 | 图像 8 个：ResNet-18/101、ResNeXt-50、DenseNet-121、ViT、PiT、Visformer、Swin；防御侧 8 个：Inc-v3(ens3)、Inc-v4(ens4)、IncRes-v2(ens)、ResNet-50(fast-2px/fast-4px)、ResNet-50(RS)、ResNet-101(HGD)、ResNet-101(NRP) | [表 1–2，PDF 第 5–6 页](experiment.md) |
| 数据集 | ImageNet 验证集 1000 张、1000 类各一张；点云用 ModelNet40，测试样本从 250 扩到 1000（每类 25 个） | [§4.2，PDF 第 5 页](experiment.md)；[§4.3，PDF 第 7 页](experiment.md) |
| ε / T / α / μ | 图像 ε=16（**未写 /255**）、T=10、α=1.6、μ=1、batch size 32；点云每点 ℓ∞ 约束 0.18，对照实验另降到 0.06 | [§4.1，PDF 第 5 页](experiment.md)；[§4.3，PDF 第 7 页](experiment.md) |
| 基线 | 梯度类 4 个：VMI、GRA、PGN、NCS；输入变换类 4 个：DeCoWA、SIA、BSR、L2T。点云：KNN、GeoA3、HiT-ADV（白盒）＋ AdvPC、AOF、PF-Attack（迁移） | [§4.2，PDF 第 5 页](experiment.md)；[§4.3，PDF 第 7 页](experiment.md) |
| 变换池 P_b | 图像三类：(1) 常见的数据增广类变换（原文 data augmentation transformations）、(2) SIM 的尺度缩放、(3) **DIM 的随机缩放＋填充**；点云主要是刚体变换。再按 k 阶复合 P_b^k 扩池 | [§3.6，PDF 第 5 页](method.md)；[§3.3 式 (5)–(6)，PDF 第 4 页](method.md) |
| 算子与扰动采样 | K_list=[1,2,3,4] 指定复合阶数、每阶抽 |P_b| 个；R_list=[0.5,…,3.0]×ε 指定扰动球半径、每球抽 N_e 个；默认 N_e=N_p=5，主表另报 (10,10) 与 (30,30) | [§4.1，PDF 第 5 页](experiment.md)；[式 (6)–(7)，PDF 第 4 页](method.md) |
| 无变换对照 | **有**：图 2 的 OPS(4,0,0)/OPS(7,0,0)/OPS(10,0,0) 即纯 MI 在 T=4/7/10 下的曲线，与 DIM/DEM 同图对比 | [图 2 图注，PDF 第 5 页](method.md)；[§4.2，PDF 第 6 页](experiment.md) |
| 计算预算是否对齐 | 按 `BP = T·(N_p·N_e+1)`（[评测协议](../../../thoughts/evaluation-protocol.md)）：(5,5)=**260**、(10,10)=**1010**、(30,30)=**9010**；BSR=200、DIM=10、MI 族=10。**只有默认档与 BSR 同量级**，主表数字来自 9010 | [§3.5 Remark，PDF 第 5 页](method.md)；[表 1–2，PDF 第 5–6 页](experiment.md) |

## 方法

- `[作者]` **把迁移性写成「在代理的邻域里求期望」**：先定义假设空间 H、泛函 F(h)=∫J(h(x),y)p(x)dx、伪度量 d(h₁,h₂)=|F(h₁)−F(h₂)|、开球 B_r(h)；再论证好模型都落在 H={h|F(h)<a}，故目标模型集 V ⊂ B_a(f_θ)，于是把式 (3) 的「对目标模型求期望」换成式 (4) 的「对代理邻域求期望」。→ [§3.2 式 (4)，PDF 第 3–4 页](method.md)
- `[作者]` **邻域用两种「模型增广」近似**：算子形式 f′=f_θ∘op（改输入空间），扰动形式 f′(x)=f_θ(x+δ)（在输入前加偏移）；作者称后者在 Lipschitz 条件下有 d(f_θ,f′)≤Cδ，所以两种都算「代理的邻居」。→ [§3.3–3.4，PDF 第 4 页](method.md)
- `[作者]` **分层抽样保证算子分布均衡**：k 阶复合集 P_b^k 的算子越多、对代理的扰动越大，因此让每阶抽同样多（|P_b| 个），用 K_list 指定取哪几阶。→ [式 (5)–(6)，PDF 第 4 页](method.md)
- `[作者]` **扰动按半径分层**：在 R_list 指定的一系列开球 B_r 里各抽 N_e 个 δ，构成 D；这样近邻与远邻都被覆盖。→ [式 (7)，PDF 第 4 页](method.md)
- `[作者]` **更新规则不变，只换梯度估计点**：Algorithm 1 先算原图梯度作初值，再对 N_e×N_p 个 `op(x+δ)` 累加梯度、除以 N_e·N_p+1，然后走 MI 的动量归一化与 sign 更新；算力因此是 T·(N_p·N_e+1)。→ [Algorithm 1 与 Remark，PDF 第 5 页](method.md)
- `[作者]` **换算子集即可换模态**：OPS_img 与 OPS_pc 的唯一差别是 P_b；作者据此把方法扩展到 3D 点云，并自建 3DTAB 基准。→ [§3.6，PDF 第 5 页](method.md)
- `[我的]` 按方向 R4 判定归属：变换发生在**每次迭代的前向里**，只改变用于更新的梯度方向，不改损失项、不改动量规则，因此归 `input-transformation-based`。但它与 DIM/BSR 的关系不是并列而是**包含**——P_b 里直接放了 DIM 的 resize+pad 与 SIM 的 scale，所以「OPS 比 DIM 强」部分来自池子更大、采样更多，而不是一种新变换。→ [§3.6，PDF 第 5 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 标准训练模型上全面最优，跨架构（ResNet-18⇒ViT）超过 75% | OPS(10,30,30)：ResNet-101 **97.1**、ResNeXt-50 **97.5**、DenseNet-121 **99.9**、ViT **76.3**、PiT **82.1**、Visformer **92.6**、Swin **93.6**；最强基线 L2T 为 88.6/90.0/98.5/51.6/64.7/79.5/79.9 | [表 1，PDF 第 5–6 页](experiment.md) | 单次，未报种子数 | 同 1000 张、同 ε/T/α/μ、同代理；**但 OPS 为 9010 次反传**，L2T/BSR/SIA/DeCoWA 的 T 与副本数未报，无法折算成同预算 |
| `[作者]` 最轻配置 OPS(10,5,5) 已超过所有基线 | OPS(10,5,5)：88.8/90.3/98.6/58.7/68.1/81.4/82.1，对 L2T 的差为 +0.2/+0.3/+0.1/**+7.1**/+3.4/+1.9/+2.2 | [表 1，PDF 第 5–6 页](experiment.md) | 单次，未报种子数 | BP=260 对 BSR 的 200 大致同量级，这是全篇**最可比的一档**；除 ViT 外领先幅度都在 1000 张单次 ASR 的 ±3 点噪声带内（[sample-size-noise](../../../thoughts/notes/sample-size-noise.md)） |
| `[作者]` 防御模型上同样最优 | OPS(10,30,30)：97.3/97.8/95.5/61.2/52.2/57.8/97.8/86.4；OPS(10,5,5)：89.9/91.4/85.0/51.1/47.1/42.7/90.6/69.7；最强基线 L2T：86.7/87.1/76.7/44.1/43.0/33.6/87.6/62.2 | [表 2，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 同预算问题同上；**未报任何防御模型的 clean accuracy**，按领域 R2.1 不能把 ASR 变化单独归给攻击 |
| `[作者]` 点云上默认档即超过全部基线，且预算更低 | OPS_pc(ε=0.06)：PointConv **76.8**、DGCNN **50.0**、PointCNN **67.5**、Point-PN **38.2**、PT-v2 **67.3**、RSCNN **47.2**；PF-Attack：68.3/38.1/48.1/34.2/57.6/41.1 | [表 3，PDF 第 7 页](experiment.md) | 单次，未报种子数 | **这一表预算对齐做得最好**：作者单列「Used Budget」列，OPS 用 0.06 对基线的 0.06–0.17，是最小预算；`[我的]` 但 CurveNet 列 OPS 60.6 < PF-Attack 61.8、白盒 93.4 < 93.5，正文「全部最优」在这两格不成立 |
| `[作者]` 点云防御（Dup-Net、IF-Defense）上全面最优 | Dup-Net：OPS_pc 94.0/79.5/88.0/45.5/78.5/86.0/72.0/53.0，PF-Attack 87.0/75.0/87.0/38.5/77.0/83.0/68.0/38.5；IF-Defense 同样全列领先 | [表 4，PDF 第 7 页](experiment.md) | 单次，未报种子数 | 同 0.06 预算；作者另指出 Dup-Net 上多数方法 ASR 不降反升，归因于其上采样把点数扩到 4 倍 |
| `[作者]` 消融：N_e 与 N_p 越大越好，约 20 饱和；两者无优先级，故设 N_e=N_p | 图 3 为 ResNet-18⇒ViT 与 PointNet⇒PT-v1 的 N_e×N_p 热图；图 4 为 OPS_pc 跨模型随算力变化，Point-PN 反向下降 | [图 3–4，PDF 第 8 页](experiment.md)；[§4.4，PDF 第 8 页](experiment.md) | 单次，**数值只在图里** | `[我的]` 与主表有张力：消融说 20 附近饱和，主表却用 30 拿到最高值，两处对「饱和点」的口径不一致 |

## 局限

- `[作者]` 承认在图 2 上 **DIM 与 DEM 的曲线高于 OPS**，归因于「多数算子不如 DIM 有效」，N_p 小时抽不到 DIM 算子的概率高；作者把这条解释成「OPS 天花板更高」。→ [§4.2 Experiment Analysis，PDF 第 6 页](experiment.md)
- `[我的]` **算力不对称是全篇最大的问题**：主表数字来自 OPS(10,30,30)=9010 次反传，是 BSR（200）的 45 倍、DIM（10）的 900 倍。作者说的「cost 更优」指图 2 的墙钟时间与显存（batch 32 摊薄了单次成本），**不是梯度查询数**；这两件事不能互相替代。要按方向 R2.3 分离「假设空间增广」本身的贡献，只能看 (10,5,5) 那一档。→ [§3.5 Remark，PDF 第 5 页](method.md)；[图 2，PDF 第 5 页](method.md)
- `[我的]` **假设空间那套形式化只是动机，没有落到计算上**：F(h)、伪度量 d、开球 B_r 都没有被实际计算或估计，`V ⊂ B_a(f_θ)` 也没有验证；「可以证明诱导拓扑结构」「Lipschitz 下 d(f_θ,f′)≤Cδ」两处证明都指向附录，而**本 PDF 没有附录**。所以「在假设空间里增广」目前是一个解释框架，不是一个可检验的机制。→ [§3.2–3.4，PDF 第 3–4 页](method.md)
- `[我的]` **算子池不是新的**：P_b 的三类里，第二、三类直接就是 SIM 的 scale 与 DIM 的 resize+pad。因此 OPS 相对 DIM/SIM 的提升，至少一部分来自「池子更大 + 每步采样更多」，不能全归给「假设空间视角」。→ [§3.6，PDF 第 5 页](method.md)
- `[我的]` **只有单一代理**：图像全用 ResNet-18、点云全用 PointNet。方向 R2.2 要求换代理验证，否则「跨架构」的结论仍可能是 ResNet-18 的特性。→ [§4.2、§4.3，PDF 第 5、7 页](experiment.md)
- `[我的]` **表 3 并非全列最优**：CurveNet 上 OPS 60.6 < PF-Attack 61.8，白盒 93.4 < 93.5。正文「achieves the best results」「surpassed all baseline methods」在这两格不成立。→ [表 3，PDF 第 7 页](experiment.md)
- `[我的]` **单次运行、未报种子数**：Ne×Np 个随机算子与随机扰动叠加，方差来源比 DIM 更多；1000 张把抽样区间压到约 ±3 点，但采样方差完全没报，(10,5,5) 上 +0.1~+0.3 的差无法判稳。→ [表 1–4，PDF 第 5–7 页](experiment.md)；[sample-size-noise](../../../thoughts/notes/sample-size-noise.md)
- `[我的]` **防御侧未报 clean accuracy**，按领域 R2.1 不能把 ASR 变化单独归因；RS 是 certified 类，其 ASR 尤其依赖干净精度。→ [表 2，PDF 第 6 页](experiment.md)
- `[我的]` **点云基线部分数字与图像侧口径不同**：表 3 的「Used Budget」列让对照更公平，但表 4 又把 OPS 的 ε 固定 0.06、基线沿用各自默认，两个防御表之间的预算口径需要分开读。→ [表 3–4，PDF 第 7 页](experiment.md)

## 待核

- `[待核]` **本 PDF 没有附录**，但正文至少四处写「see Appendix」（拓扑结构证明、Lipschitz 界、3DTAB 细节、OPS_pc 算子集）。这四项都无法在本文件内核对；引用「已被证明」时必须注明证明不在归档 PDF 内。
- `[待核]` **基线的算力未报**：SIA、DeCoWA、L2T 的 T 与副本数、是否 batch=1 都没写清（图 2 只说 L2T 因显存把 batch 降到 2 并按 16 倍折算显存）。因此除 BSR 外无法把表 1–2 折算成同预算。
- `[待核]` **ε 的分母未写**：§4.1 只写 `ε = 16`、`α = 1.6`；§4.4 出现 `ℓ∞ = 0.06 ≈ 16/255`，可旁证图像侧是 16/255，但正文没有明说，本库不代填。
- `[待核]` **「饱和点」口径矛盾**：§4.4 说图 3 在 20 附近饱和，表 1 却用 30 报最高值；两者是否同一评测场景（表 1 是 ResNet-18⇒七个模型，图 3 只画 ViT 与 PT-v1）需核。
- `[待核]` **表 1 白盒格**：OPS(10,5,5) 的白盒 ASR 是 99.8，低于其他方法的 100.0；正文未讨论这一处。
- `[待核]` **图 2、图 3、图 4 的数值不在 PDF 文本层**，只能作趋势引用；「DIM/DEM 曲线更高」「Point-PN 随算力下降」都是作者据图读数。
- `[待核]` **3DTAB 是否公开**：正文只说「我们构建了 3DTAB」，未给链接；代码仓库 `https://github.com/the-full/OPS` 本次投喂未访问。
- `[待核]` **会议与版本**：页脚页码为 19177–19185，符合 CVPR 2025 论文集格式，但文件内未标会议名，本次投喂未核对正式版。

## 覆盖

本文 7 节、6 张图表，覆盖第 1–11 页（含参考文献第 9–11 页，无附录）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（6 个文件）。
