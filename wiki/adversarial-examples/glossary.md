---
type: Glossary
title: 术语表
description: 核对代理模型、受害模型、迁移率与常见方法缩写，统一平均值和百分比的报告口径。
tags: [meta, glossary]
generated:
  by: workbuddy/agent
  at: 2026-12-16T10:26:27+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:06:00+08:00
status: stable
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /glossary.md
  - /adversarial-examples/gradient-based/glossary.md
  - /adversarial-examples/input-transformation-based/glossary.md
  - /adversarial-examples/advanced-objective/glossary.md
  - /adversarial-examples/model-related/glossary.md
  - /adversarial-examples/ensemble-based/glossary.md
  - /adversarial-examples/generation-based/glossary.md
---

# 术语表

同义词混用有两个后果：检索时漏召回，以及"两处说法不同"被误判成矛盾。所以用词是硬约定。

这张表收录跨方向的统一用词。各方向的 `glossary.md` 记录本方向论文里可复用于写作的术语和搭配。[收录判据与登记命令](#收录判据)

三档不是程度差别，是三种不同的判断：**首选**是全库统一写的那个；**可用**是同一概念在文献里也成立、引用原文时不必改的说法；**不要写成**是会让人读错词义、或一眼看出不熟悉这个领域的说法。中间一档存在，是因为把 `benign image` 这种通行写法一刀切成"禁止"并不诚实——它只是不如 `clean image` 常用。

| 概念 | 首选 | 可用 | 不要写成 | 依据 |
|---|---|---|---|---|
| 干净图（未加扰动的输入） | clean image / clean example | benign image（RobustBench 系惯用）、original image（仅"与变换后的图相对"时） | raw image（指未经预处理的原始文件，与"未加扰动"不同义）、normal image（不成词） | 库内 SAFER 图 1 的 "raw image" 指未做变换的图，与 clean 不是一回事；benign 在 NI、SAFER 里通用，但全库统一写 clean |
| 迁移攻击 | transfer-based attack / 迁移攻击 | — | "黑盒攻击" | 黑盒还包括 query-based，混用会把两族方法搅在一起 |
| 代理模型 | surrogate model / 代理模型 | source model（原文用词） | "白盒模型" | 白盒说的是攻击者权限，不是模型的角色，两者不同维度 |
| 受害模型 | target model / 受害模型 | victim model（原文用词） | "目标模型" | 会和 targeted 的"目标类"撞车 |
| 迁移率 | transfer success rate / 迁移率 | — | "成功率" | 未限定评估对象时含义不明 |
| 白盒成功率 | white-box success rate | — | 简称"成功率" | 同上 |
| 扰动预算 | perturbation budget, ε | — | "噪声大小" | — |
| 步长 | step size, α | — | "学习率" | 不是优化器的 lr |
| 迭代数 | number of iterations, T / steps | — | "epoch" | — |
| 无目标攻击 | untargeted attack | — | "非定向攻击" | 可用，但全库统一用前者 |
| 有目标攻击 | targeted attack | — | "定向攻击" | 同上 |
| 梯度方向失效 | gradient vanishing | — | "不 work"、"没效果" | 后者无法定位原因 |
| 对抗补丁 | adversarial patch / 对抗补丁 | — | 补丁攻击 | [§1，PDF 第 2 页](advanced-objective/papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=2) |
| 补丁检测器 | adversarial patch detector / 补丁检测器 | — | 补丁防御 | [§1，PDF 第 1 页](advanced-objective/papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=1) |
| 鲁棒精度 | robust accuracy / 鲁棒精度 | — | 鲁棒性 | [§5.1，PDF 第 10 页](advanced-objective/papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=10) |
| 干净精度 | clean accuracy / 干净精度 | — | 原始精度 | [§5.1，PDF 第 10 页](advanced-objective/papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=10) |
| 目标类 | target class / 目标类 | — | 目标模型 | [§3.1，PDF 第 6 页](advanced-objective/papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=6) |

## 缩写

这张表只回答「这个名字对应哪个全称、行文上注意什么」，不回答「一个概念该怎么写」——那是上面那张表的事。两类东西混在一张表里，读者就分不清哪行是"该这么写"、哪行是"这个方法叫什么"。

判断依据是术语列：纯 ASCII 的缩写或专名进这张表，含中文的概念名留在上一张表。`glossary.py check` 按这条硬判。

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| FGSM | Fast Gradient Sign Method | 单步，一次反传 | [原文](gradient-based/papers/explaining-and-harnessing-adversarial-examples/index.md) |
| I-FGSM / BIM | Iterative FGSM / Basic Iterative Method | 同一方法的两个名字，按所引论文用哪个写哪个；BIM 论文里写 basic iterative method，每步 α=1 | [原文](gradient-based/papers/adversarial-examples-in-the-physical-world/index.md) |
| MI-FGSM | Momentum Iterative FGSM | 不写 MIM | [原文](gradient-based/papers/boosting-adversarial-attacks-with-momentum/index.md) |
| TIM | Translation-Invariant Method | 指方法；模型性质写 translation invariance | — |
| DIM | Diverse Input Method | — | — |
| SIM | Scale-Invariant Method | 指方法；模型性质写 scale invariance | [原文](gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/index.md) |
| VMI | Variance-tuned Momentum Iterative | 常与 FGSM 连写成 VMI-FGSM | — |
| SGM | Skip Gradient Method | — | — |
| CFM | Clean Feature Mixup | — | — |
| AA | AutoAttack | RobustBench 的默认评测套件，是评测工具，不是一种新的攻击原理 | — |
| ASR | attack success rate (ASR) | 首次出现写全称，后文只写 ASR；不写「成功率」，也不与迁移率（transfer success rate）混用 | [§5.1，PDF 第 7 页](advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=7) |
| SSIM | structural similarity index measure (SSIM) | 首次出现写全称，后文只写 SSIM；取值范围 [0,1]，越高视觉质量越好 | [§5.1，PDF 第 7 页](advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=7) |
| PGD | projected gradient descent / ascent (PGD) | 优化器/攻击框架名；投影梯度上升可写 projected gradient ascent，不写「投影梯度下降法攻击」混用 | [§2，PDF 第 3 页](advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=3) |
| VLM | vision-language model (VLM) | 首次出现写全称 vision-language model (VLM)，后文只写 VLM；与 VLP（预训练模型）、LVLM（生成式大模型）区分 | [§1，PDF 第 2 页](advanced-objective/papers/breaking-rigidity-in-adversarial-patch-attacks/paper.pdf#page=2) |

## 数字口径

任何百分比必须同时给四项，缺一项即视为口径不明：

```
迁移率 92.3%（代理 ResNet-50 → 受害 ViT-B/16，ε=16/255，T=10，ImageNet-1k 1000 张，untargeted）
```

"提升 10%"、"达到 92%"这类句子，一律不合格——前者没说相对谁，后者没说测的谁。

## 平均迁移率

必须单独标注**对哪些模型求平均**。不同论文平均的模型集合不同，直接比较平均值是无意义的。这是本库最容易出现矛盾的地方。

## 收录判据

一个词进这张表，须满足下面三条**之一**（不是同时），外加前提前言：

> 前置：至少两个方向在用，或它决定全库怎么写。只在一个方向里出现的词，进该方向的 `glossary.md`。

1. **混用造成实质错误**——检索漏召回、实验设置对不上、结论被误读。
2. **词义精度**——两个词看着同义、实际不同指，混用会让读者理解错。`clean image` 与 `raw image` 是标本：前者指未加扰动的输入，后者指未经预处理的原始文件，在变换类方法里还专指"未做变换的图"。三者不是同一件事，写混了读者会以为攻击前后的对比做错了。
3. **领域惯例**——同一概念有一个明显的主流写法，非主流写法会让读者判断作者不熟悉这个领域。这一条**必须写出为什么不是另一个词**，不能只写"不专业"。写着写着说不出理由的，说明它只是口味，退回不进表。

第 2、3 条是后来加的。原先只收第 1 条，结果是表里全是"防误读"的硬约定，没有"该怎么写"的正面答案——写作者查完表仍然不知道该用 `clean` 还是 `benign`，而这恰恰是查术语表最常见的动机。

**依据列写什么**：优先引库内论文的章节或 PDF 页码；查不到库内证据时，明说是领域惯例并给一篇代表性论文，不许假装有出处。依据为空且 `不要写成` 非空的条目，`glossary.py check` 会提醒。

方向表也收录同一篇论文反复用来描述概念、操作、实验设定或结果的术语与固定搭配。登记时核对已有叫法，新条目写明统一说法和原文章节或 PDF 页码，已有条目补充出处或搭配。

**缩写与方法名不进术语表。** `SID`、`SAFER`、`SI-NI-FGSM` 这类词回答的是"这个方法叫什么"，不是"一个概念该怎么写"，登记到 `## 方法名与缩写` 节。判据只有一条：术语列是纯 ASCII 的进方法名表，含中文的留在术语表。`check` 按这条查，报错就说明放错了节。

新增条目用以下命令。更新已有条目后运行 `glossary.py check`。

```bash
# 领域表五列：--ok 是「可用」，--note 是依据
python3 wiki/scripts/glossary.py add adversarial-examples --term 干净图 \
  --canonical "clean image / clean example" --ok "benign image（RobustBench 系惯用）" \
  --avoid "raw image" --note "SAFER 图 1 的 raw 指未变换，与 clean 不同义"

# 方向表四列：--note 是出处
python3 wiki/scripts/glossary.py add adversarial-examples/gradient-based --term 累积梯度 \
  --canonical "accumulate gradients" \
  --note "[MI-FGSM，PDF 第 2 页](papers/boosting-adversarial-attacks-with-momentum/paper.pdf#page=2)"

# 方法名表：--canonical 是全称，--memo 是行文约定，--note 是出处
python3 wiki/scripts/glossary.py add adversarial-examples/input-transformation-based \
  --kind abbrev --term SID --canonical "Spatial Invariance Diversity (SID)" \
  --memo "不写「多位置攻击」" --note "[原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md)"
```

命令会查重、按表头列数写入（四列、五列、方法名表都能处理）、更新 `generated.at` 并写入 `log.md`。

写完之后用 `glossary.py lint` 反查自己写过的地方有没有踩到"不要写成"那一列——它扫 `thoughts/` 与各篇 `digest.md`，不扫原文摘录，也不扫 `spec.md`（宪法里必然要写被禁的说法，扫它只会自我命中）。

中文同义词没有词边界，`白盒成功率` 会被子串匹配判成 `成功率`，所以中文命中一律只算提醒、不改退出码，靠 [`schema/glossary-allow.yaml`](../schema/glossary-allow.yaml) 里的白名单压掉「迁移成功率」「闭源模型」这类正当搭配，剩下的逐条看。加 `--strict` 才把中文提醒也算失败。

三类表的列数不同，是因为回答的问题不同：方向表要追到论文，所以最后一列是**出处**；领域表要决定写法，所以多一列**可用**、末列是**依据**；方法名表要展开缩写，所以列是缩写、全称、备注、出处。
