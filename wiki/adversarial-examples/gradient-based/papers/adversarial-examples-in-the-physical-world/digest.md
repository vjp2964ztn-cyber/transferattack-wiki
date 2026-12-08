---
type: Digest
title: 速览：Adversarial Examples in the Physical World
description: 打印、拍照、再分类之后，ε=16 的 FGSM 样本仍有约 2/3 的 top-1 被误判；迭代法数字上更强，但在物理变换下最脆弱。
status: draft
coverage: full
paper_title: Adversarial Examples in the Physical World
generated:
  by: deepseek-v4.1-flash/agent
  at: 2026-12-07T21:29:08+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-05T00:00:00+08:00
---

# 速览：Adversarial Examples in the Physical World

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet + Inception v3 上，把 ε=16（像素 [0,255] 尺度）的对抗图打印成 600 dpi、用手机拍照、再用四角 QR 码透视校正后送进分类器，FGSM 样本的 top-1 准确率从干净的 79.8% 掉到 36.4%，即约 2/3 的图在物理世界里仍然被攻破 [作者]。数字形态下更强的迭代法与 least-likely-class 变体，在拍照条件下反而破坏率更高（l.l. class ε=16 的 top-1 破坏率 72.2%），说明「数字域更强」不等于「物理域更强」[作者]。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 预训练 Inception v3，白盒（假设攻击者完全知道架构与参数） | [Introduction](introduction.md)（第 1 页）、[Method](method.md)（第 3 页） |
| 评测模型 | 同一 Inception v3；黑盒仅用 TensorFlow Camera Demo app 做定性演示 | [Experiment](experiment.md)（§3.4） |
| 数据集 | ImageNet 验证集（方法比较用全部 50,000 张；拍照实验每次随机抽 102 张） | [Method](method.md)（§2.4）、[Experiment](experiment.md)（§3.2） |
| ε / 步数 / 步长 | 像素 [0,255]；拍照与人工变换实验限制 ε≤16；fast 法 T=1；迭代法 α=1，迭代数 min(ε+4, 1.25ε)（ε=16 时 20 步） | [Method](method.md)（§2.1–§2.3） |
| 基线 | 干净图经同样打印-拍照流程的准确率（average case 65.7%–79.8%）；数字域对抗图准确率 | [Experiment](experiment.md)（§3.3 Table 1） |
| 计算预算是否对齐 | 未对齐：fast 1 次反传，迭代法 20 次（ε=16）；作者按「够到 ε 球边界」的启发式定迭代数，不是同成本比较 | [Method](method.md)（§2.2） |

`[我的]` 这张表在库内的价值是把「物理域」当成一个独立的评测条件记下来：ε、T、α 三项与数字域论文可对齐，唯一多出来的一维是打印-拍照链路。后续任何声称「物理世界可行」的工作，都该在这一维上给对照。

## 方法

- fast 法就是 FGSM：X_adv = X + ε·sign(∇ₓJ(X, y_true))，一次反传、闭式 → [Method](method.md)（§2.1，第 3 页）
- basic iterative 法把单步换成多步并每步投影回 ε 球：X_adv^{(N+1)} = Clip_{X,ε}{X_adv^{(N)} + α·sign(∇ₓJ(X_adv^{(N)}, y_true))}，α=1，步数 min(ε+4, 1.25ε) → [Method](method.md)（§2.2，第 3–4 页）
- least-likely class 变体改的是下降方向：先取 y_LL = argmin_y p(y|X)，再沿 −sign(∇ₓJ(X_adv, y_LL)) 走，把图推离最不可能的类 → [Method](method.md)（§2.3，第 4 页）
- 物理链路本身不做任何适配：PNG → PDF → 600 dpi 打印 → 手机拍照 → QR 码四角透视校正，攻击者不为打印/拍摄优化样本 → [Experiment](experiment.md)（§3.2，第 6 页）

四条合起来才构成这篇的论点。缺第四条，前三条只是 FGSM 家族的复述；作者特意不针对物理变换做优化，正是为了让「样本本来就能存活」这个观察成立。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| 单步法在物理世界仍能攻破约 2/3 的 top-1 | fast ε=16：照片上 clean top-1 79.8%，adv top-1 36.4%；数字形态 36.3% | [Experiment](experiment.md)（§3.3 Table 1） | 102 张单次抽取，无方差 | 与 clean 同链路同批图 |
| ε 越小越接近失效 | fast ε=8：70.6%/49.0%；ε=4：72.5%/52.9%；ε=2：65.7%/54.5% | [Experiment](experiment.md)（§3.3 Table 1） | 同上 | 同一链路，仅 ε 变 |
| 迭代法在照片上不如其数字形态 | iter basic ε=16：照片 72.9%/49.0%，数字形态 adv top-1 28.4% | [Experiment](experiment.md)（§3.3 Table 1） | 同上 | 同 ε 同批图 |
| least-likely class 数字域最强、物理域最弱 | l.l. class ε=16：照片 71.1%/60.0%，数字形态 adv top-1 1.0% | [Experiment](experiment.md)（§3.3 Table 1） | 同上 | 同 ε |
| 先筛掉「数字域不够狠」的样本，破坏率反而更高 | prefiltered：fast ε=16 adv top-1 5.1%（average case 36.4%）；iter basic 60.0%；l.l. class 87.5% | [Experiment](experiment.md)（§3.3 Table 2） | 同上，作者称此为意外结果 | 两组筛选口径不同，不可直接对比 |
| 按破坏率口径，fast 最鲁棒 | destruction rate top-1：fast ε=16 12.5%（average）/5.1%（prefiltered）；iter basic ε=16 40.4%/60.0%；l.l. class ε=16 72.2%/87.5% | [Experiment](experiment.md)（§3.3 Table 3） | 同上 | 分母是「原本被攻破的图」 |
| 亮度与对比度几乎不影响攻击 | fast 与 basic iter 破坏率 <5%，l.l. class <20% | [Experiment](experiment.md)（§4） | 1,000 张固定子集，单次 | 与其余变换同子集 |
| 模糊、噪声、JPEG 破坏力大但不彻底 | 迭代法破坏率可达 80%–90%，没有一种变换达到 100% | [Experiment](experiment.md)（§4） | 同上 | 同上 |
| 物理样本能跨模型迁移 | 打印的对抗图骗过 TensorFlow Camera Demo（设备端推理） | [Experiment](experiment.md)（§3.4） | 定性演示，无统计 | 与白盒结果不同口径 |

## 局限

- `[作者]` 白盒假设：攻击者完全知道模型架构与参数，作者写明这是为省事，不是现实威胁模型。
- `[作者]` 全程只用单个 Inception v3；迁移性没有做详细的物理实验，只有手机 app 的定性演示。
- `[作者]` 不为打印-拍摄过程做任何适配，所以报告的是「现成对抗样本的存活率」，不是物理攻击的成功率上界。
- `[我的]` 每次实验只有 102 张图、单次抽取，没有重复与置信区间；不同 ε 之间 1–3 个点的差距（如 fast ε=4 的 52.9% 与 ε=2 的 54.5%）不足以支撑排序结论。
- `[我的]` destruction rate 的分母是「数字域已被攻破的图」，所以它衡量的是「攻破的图里有多少活下来」，与准确率不是同一个量；把两个数字并列容易读成矛盾。
- `[我的]` 「迭代法在物理域更差」的解释是 co-adaptation（逐像素细微调整依赖数字域的精确对齐），作者只是推测，没有做去掉打印噪声的消融来验证。
- `[我的]` 打印-拍照链路里丢弃率 3%–6%（上限 10%），被丢掉的样本是否系统性偏向某一类扰动没有报告，可能存在选择偏差。

## 待核

- Table 1–3 在 PDF 中以位图存在，文本层只给出部分行列；表中 clean/adv 的 top-5 列未能逐格读出，本页只引 top-1。
- §3.2 的 prefiltered 筛选要求对抗图置信度 ≥0.8，但没说明这个阈值是否也用于 l.l. class（该类把概率压到接近 0，置信度口径可能不同）。
- 迭代法步数用 min(ε+4, 1.25ε) 的启发式，PDF 未给这条式子的推导；ε=2 时得 6 步、ε=16 时得 20 步，是否有更优步数未讨论。
- 打印分辨率 600 dpi 与拍照设备（Nexus 5x）固定，未做分辨率或相机型号的敏感性分析，无法判断结果对硬件的依赖程度。

## 覆盖

本文 6 节、27 张图表，覆盖 第 1–12 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）、[Conclusion](conclusion.md)（第 10 页）、[Reference](reference.md)（第 10 页）。
图表：[assets/index.md](assets/index.md)（27 个文件）。
