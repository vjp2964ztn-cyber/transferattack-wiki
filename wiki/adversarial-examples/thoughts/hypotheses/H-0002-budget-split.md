---
type: Hypothesis
title: H-0002 等反传预算下，步数与副本数的分配会改变迁移率
description: 固定 BP=300 的四格对照，检验把预算花在更多迭代步还是更多平移副本上，并给出「分配无关」与「测不出」的分界。
tags: [hypothesis, budget, allocation, sampling]
generated:
  by: workbuddy/agent
  at: 2026-12-04T15:12:00+08:00
status: draft
stale_after: 2027-12-04T00:00:00+08:00
sources:
  - id: note-budget
    resource: ../notes/budget-split.md
    title: 来源笔记
  - id: note-noise
    resource: ../notes/sample-size-noise.md
    title: 抽样噪声定标
  - id: impl
    resource: ../codebase-map.md
    implementation_hint: transferattack/attack/
    title: 攻击实现入口
related:
  - /adversarial-examples/thoughts/notes/budget-split.md
  - /adversarial-examples/thoughts/notes/sample-size-noise.md
  - /adversarial-examples/thoughts/notes/calibration-t4-2026-12-04.md
  - /adversarial-examples/thoughts/evaluation-protocol.md
  - /adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/experiment.md
  - /adversarial-examples/thoughts/problems/P-0002-code-mapping-missing.md
---

# H-0002 预算怎么切

## 猜想

在反传预算 BP=300 固定、RN-50 作代理、ε=16/255、α=ε/T、μ=1.0 的条件下，用 LI-Boost 的平移采样器（k=6、对数分布）跑四格分配：

| 格 | T | N | BP |
|---|---|---|---|
| A | 10 | 30 | 300 |
| B | 30 | 10 | 300 |
| C | 100 | 3 | 300 |
| D | 300 | 1 | 300 |

对 7 个黑箱模型的平均 ASR 排序会随分配改变，四格极差 R ≥ 5 个百分点。方向由机制决定：若梯度噪声是主导，多副本一端（A）更高；若更新路径精度是主导，多步一端（C、D）更高。

若 R ≤ 3 个百分点，则本猜想不成立——它等价于说「等预算下怎么切都无所谓」，而这一结论本身有价值：现有工作为 N=30 付的 30 倍成本，换不到 3 个点。

## 为什么可能是真的

两条机制方向相反，正好构成这个对照的意义：

- **副本多了，每步梯度更稳**。N 个副本的平均把随机采样的方差按 1/√N 降，单步方向更接近真实期望。代价是总步数少，L∞ 边界只被走 10 次，路径粗。
- **步数多了，路径更细**。每步走得小，能贴着边界调整；但每步只有一个副本，方向噪声大，且 α=ε/T 变小后单步位移可能被 clip 与 sign 吃掉。

现有唯一的旁证是 [LI-Boost 的等算力对照](../../input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/experiment.md)：MI 从 10 步加到 300 步，ASR 从 34.5 降到 30.4。但它同时把步长从 1.6/255 缩到 1/300，步数与步长一起动了——它能排除「多算梯度所以更好」，不能排除「步长没调所以更差」。四格中 A 与 D 的对照正好拆开这一对：两者 BP 相同，一个 10 步 × 30 副本，一个 300 步 × 1 副本，步长各自按 ε/T 取。

这也解释了为什么值得做：如果 R ≤ 3 点，本方向过去几年的主要成本增量（N 从 1 涨到 30）在等预算下是净亏；如果 R ≥ 5 点，那「怎么切」本身就是一个没人问过的方法学问题——依据是[状态](#状态)段的查新记录：库内 0 命中，库外最接近 arXiv:2301.12968（步长调度，动的是 T 的调度而非 T×N 的分配）。

## 怎么验证

四格同时跑，除分配外全部固定：同一批图、同一随机种子、同一采样器（k=6、对数分布、β 与 p 取 LI-Boost 原值）、同一 ε、同一 α 换算规则 α=ε/T。

```bash
# 标定：每格各跑 20 张，量吞吐 q（图/秒，端到端）。N 不同则变换开销不同，四格不共用一个 q
# 探路 200 张，四格都跑通再看差异；差异 ≥5 点再上 1000 张
python main.py --input_dir ./data --output_dir adv/A --attack <li-boost-mi 注册名> --model resnet50 --T 10  --N 30
python main.py --input_dir ./data --output_dir adv/B --attack <同上> --model resnet50 --T 30  --N 10
python main.py --input_dir ./data --output_dir adv/C --attack <同上> --model resnet50 --T 100 --N 3
python main.py --input_dir ./data --output_dir adv/D --attack <同上> --model resnet50 --T 300 --N 1
```

> 命令里的 `--attack` 注册名与 `--T/--N` 参数名以 `transferattack/attack/__init__.py` 为准，须先核对。四格必须共用同一批样本与同一随机种子。

## 成本全景

| 阶段 | BP | 图数 | 折合标准实验 | 墙钟（T4 实测，2026-12-04） |
|---|---|---|---|---|
| 探路 | 2.4×10⁵ | 4 × 200 | 24 | 约 0.5 小时 |
| 确认 | 1.2×10⁶ | 4 × 1000 | 120 | 约 2.4 小时 |

**量级建议：中。** 依据是探路只要 24 个标准实验、半小时就能判出极差是否够 5 点，若探路 `R` 明显小于 3 就停在探路，期望成本压到确认阶段的三分之一以下。三个种子重跑确认阶段约 7.2 小时，仍在「中」档。

墙钟来自 [T4 标定记录](../notes/calibration-t4-2026-12-04.md)：Tesla T4、ResNet-50、batch=25、224×224，四格各 0.46–0.47 图/秒，1000 张 35.6–36.1 分钟。**表里的数是最乐观下界**——标定脚本没有数据加载与落盘，真实 `main.py` 只会更慢。换机器、换 batch 重标，旧值不并列比较。

四格墙钟极差 1.4%，所以「等 BP」在本机上也等于「等时间」，四格对照只动了分配这一个变量。这一点不是先验的，是标定出来的：若变换比反传贵得多，等 BP 就不等时间，对照的前提会破。

成本不设上限，贵不贵由看这张表的人定；判定只用下面那张阈值表。

墙钟的取法（已执行，可复现）：

```bash
python wiki/scripts/calibrate.py --grid 10x30,30x10,100x3,300x1
```

## 判定标准

主效应取四格平均 ASR 的极差 `R = max − min`，事先定死：

| 结果 | 结论 |
|---|---|
| R ≥ 5 点 | 分配重要。写出最优格与次优格的差，并据此回答「N=30 值不值」 |
| R ≤ 3 点 | 不成立。等预算下分配无关，N 的提升需另找解释（可能是训练无关的采样多样性，而非预算）。**同时报四格的绝对 ASR**，不许只报极差 |
| 3 < R < 5 点 | 测不出。加种子或扩大样本后再判，不许就地解释成「有一定影响」 |

阈值取 5 与 3 的依据是 [抽样噪声笔记](../notes/sample-size-noise.md)：1000 张下单次 ASR 的 95% 区间半宽约 3 点。下限与噪声半宽齐平，是「不成立」能成立的最松位置；原先写 2 点在噪声带以内，即使真实效应为 0 也会被推过 2 点，判成「测不出」而不是「不成立」，等于把最该给出的否定结论让掉了。

**残余风险，写明不掩盖**：`R` 是四格极差，不是单点差值，纯噪声下的极差期望比 3 点宽。所以 R ≤ 3 判「不成立」仍可能是噪声；对抗办法是加种子重跑，看极差在种子间是否稳定，而不是把下限再往上抬——抬到 5 就把整条灰带挤没了。上限 5 同理，只是单批图下的一阶近似，要真正断言「分配重要」需 ≥3 个种子的极差都大于 5。

**替代解释的处置**（先写明，免得事后改口）：若出现 D 显著最低、且 A→B→C→D 单调下降，说明起作用的可能是步长缩小而非分配，本猜想不成立但结论要保留——写成「T 与步长在 α=ε/T 下不可分」，并作为新问题登记，不许悄悄并进「分配重要」。

## 影响

若成立（R ≥ 5 点），**报 ASR 时 T 与 N 必须一起报**，只写 `T=10` 的表格不可复现，也不能跨方法比。受影响的对象是具体的：

- 库里把 T 冻结在 10 的四篇（MI-FGSM、NI-FGSM、SID、LI-Boost），主表在等预算下互不可比，须补 N 一列。
- [评测口径](../evaluation-protocol.md)的「算力对齐」一节要从定性描述（对齐／不对齐）改成分档的 N×T 表——现在这一栏五篇有五种写法，机器读不出可比性。
- [T4 标定记录](../notes/calibration-t4-2026-12-04.md)的换算系数要按 N 分档：变换开销与 N 同比例增长，单一系数只对 N=1 成立。

若不成立（R ≤ 3 点），结论反过来而且更刺人：过去几年的主要成本增量（N 从 1 涨到 30）在等预算下是净亏，LI-Boost 这类每步 30 副本的方法必须重新论证它的开销，而不只是报「效果更好」。

## 状态

查新：PROCEED · 检索词「adversarial transferability number of iterations」「iteration augmentation compute budget」· 库内 0 命中；库外未找到做等 BP 四格分配的工作，最接近 arXiv:2301.12968（步长调度，动的是 T 的调度而非 T×N 的分配）· 2026-12-04

**未开工**。前置依赖 [P-0002](../problems/P-0002-code-mapping-missing.md)：`--attack` 的注册名对不上，四条命令一条都跑不通，与 [H-0001](H-0001-dim-confound.md) 卡在同一处。

进度：成本已标定（[T4 记录](../notes/calibration-t4-2026-12-04.md)，四格墙钟等长、极差 1.4%），判定阈值与四格配置都已定死，只差实验代码跑通。标定值是最乐观下界，真实 `main.py` 的 q 会低，探路实际耗时以首格跑完的实测为准。
