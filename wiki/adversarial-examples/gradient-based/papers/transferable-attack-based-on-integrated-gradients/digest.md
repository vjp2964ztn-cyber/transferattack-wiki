---
type: Digest
title: 速览：Transferable Adversarial Attack based on Integrated Gradients
description: TAIG 用单条积分梯度项 sign(IG) 同时承担标准目标、注意力与平滑三种作用替换普通梯度作更新方向；ImageNet 5000 张、ε=0.03、ResNet 代理下 TAIG-R 五目标均值 52.82% 对比 LinBP 47.05%，六防御 ε=16/255 下 70.82% 对比 LinBP 45.21%（+25.61）；各方法迭代预算不同、sign(IG) 只弱近似 sign(∇f)（68% 一致），无方差。
status: draft
coverage: full
paper_title: Transferable Adversarial Attack based on Integrated Gradients
generated:
  by: workbuddy/agent
  at: 2026-12-20T17:45:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-18T00:00:00+08:00
---

# 速览：Transferable Adversarial Attack based on Integrated Gradients

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 验证集 5000 张、ResNet 代理、ε=0.03 下，TAIG-R 用单条积分梯度项 `x̃ = x − α·sign(IG(f_y, x))` 替换普通梯度作更新方向，对五个黑盒目标的均值是 52.82%，比 LinBP 的 47.05% 高 5.77 点、比 SI 的 27.00% 高 25.82 点；但这个比较里 LinBP 跑 300 步、TAIG-R 跑 20 步，算力未对齐，且作者自己承认 sign(IG) 只有 68% 像素与 sign(∇f) 同号。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | ResNet50（主实验）；另测 SENet、VGG19、Inception、DenseNet 作代理 | §4.1、§4.5 |
| 评测模型 | InceptionV3、PNASNet-5-Large、SENet154、DenseNet121、MobileNetV2（常规）；HGD、R&P、MMD、FD、ComDefend、RS（六防御） | §4.1、§4.3 |
| 数据集 | ImageNet 验证集随机 5000 张，均能被所有网络正确分类 | §4.1 |
| ε / 步数 / 步长 | ε=0.03、0.05、0.1（归一化尺度，非 /255）；附录另报 4/255、8/255、16/255；TAIG-S/R 分别 20/50/100 步，步长 1/255；LinBP 300 步；SI/AOA 与 TAIG 同步数；防御实验 ε=16/255 | §4.1、§4.2、§4.3 |
| 攻击设定 | untargeted 为主，targeted 仅在正文报均值（TAIG-R 26%，LinBP 10.1%，完整表在附录 Table 7） | §4.2、Table 1、附录 A.3 |
| 方法参数 | TAIG-S 用 30 个采样点估计 IG；TAIG-R 转折点 E=30、τ=ε，每段 1 个采样点；参考图取黑图 | §4.1、§3.2 |
| 基线 | LinBP、SI、AOA；组合实验另比 IFGSM、MIFGSM、NIFGSM 后端 | §4.2、§4.4 |
| 计算预算是否对齐 | 未对齐：LinBP 300 步 vs TAIG 20/50/100 步；作者另在附录 Table 8 给「同梯度计算次数」下 LinBP/SI 结果，但正文未据此重排结论 | §4.2 |
| 种子 / 重复 | 未报告 | 全文 |

`[我的]` 方向必录项：更新式 `x̃ = x − α·sign(IG(f_y, x))`（TAIG-S，式 3）与 `x̃ = x − α·sign(RIG(f_y, x))`（TAIG-R，式 7），IG 为黑图基线到 x 的直线路径积分（式 1），RIG 为随机分段线性路径逐段积分之和（式 4），转折点 `x_e = x₀ + (e/E)(x_E − x₀) + v`、`v ~ U(−τ, τ)`（式 6）。核心是换掉被积分的梯度估计而非换损失或加项：把 IG 拿掉后更新方向退回普通梯度，TAIG 主张不成立，按方向 R4 归 gradient-based。内部用完整性公理把 `min f` 写成 `min Σᵢ IGᵢ`（式 8），并借 ReLU 网络 `∇f = Σᵢ ∇(IGᵢ)`（式 9）与向后差分 `∂IGᵢ/∂xᵢ ≈ IGᵢ(x)/h`（式 13）论证 sign(IG) 近似 sign(∇f)。

## 方法

- 完整性公理：`f(x) − f(r) = Σᵢ IGᵢ(f, x, r)`，参考 r 取黑图；RIG 逐段积分仍满足完整性 `ΣᵢΣₑ IGᵢ(f, x_{e+1}, xₑ) = f(x_E) − f(x₀)` → [Method §3.1–3.2，PDF 第 3–4 页](method.md)
- TAIG-S：直线路径积分梯度取符号作更新方向，`x̃ = x − α·sign(IG(f_y, x))`，可迭代使用，sign 因 L∞ 约束而取 → [Method §3.2，PDF 第 3 页](method.md)
- TAIG-R：随机分段线性路径的 RIG 替换 IG，转折点加 `[−τ, τ]` 均匀噪声，其余与 TAIG-S 相同 → [Method §3.2，PDF 第 4 页](method.md)
- 三视角统一：作者用完整性公理把标准目标（sign(IG) 近似 sign(∇f)，Fig. 2 平均 68% 像素同号）、注意力（IG 标出关键特征，攻击前后 IG/RIG 显著改变，Fig. 1/3）、平滑（黑图基线使 TAIG-S 等价于强度增广梯度和，TAIG-R 再加噪声增广）收进同一单条项 → [Method §3.3，PDF 第 4–6 页](method.md)
- 作为后端替换：IG/RIG 可替换 LinBP、DI、ILA 中的标准梯度，产生 ILA+TAIG-S/R、LinBP+TAIG-S/R、DI+MTAIG-S/R → [Experiment §4.4，PDF 第 8 页](experiment.md)

`[我的]` 这是纯粹的梯度估计替换：损失仍是 `f_y`，没有新增正则项，也没有改动量或步长调度。作者用「三视角统一」叙事，但方法本身只动更新方向这一处；按方向 R2，Fig. 2 的 68%/58% 同号率是中间量，可用来区分「方向更稳」与「只是多走几步」，是本篇少有的本方向可观测证据。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 常规模型黑盒迁移，ε=0.03 | TAIG-R 52.82%、LinBP 47.05%、TAIG-S 31.72%、SI 27.00%、AOA 23.08%（五目标均值，不含代理列） | Table 1、§4.2 | 单次，未报种子 | 同 ε、同目标集；**步数不同**（TAIG 20 / LinBP 300） |
| `[作者]` 常规模型黑盒迁移，ε=0.05 / 0.1 | TAIG-R 79.83% / 96.90%，LinBP 75.33% / 96.42%；ε=0.1 时差仅 0.48 点 | Table 1、§4.2 | 单次 | 同上；ε 越大差越小 |
| `[作者]` VGG19 代理对 DAmageNet 对比 | TAIG-R 97.43% vs AOA-SI 83.76%（六目标均值，ε=0.1） | Table 1、§4.2 | 单次 | 各自 5000 张、同源图；TAIG-R 非公开数据集 |
| `[作者]` 六防御平均，ε=16/255 | TAIG-R 70.82%、LinBP 45.21%、SI 28.61%、AOA 14.08%；TAIG-R 比第二好高 25.61 点 | Table 2、§4.3 | 单次，ResNet 单代理 | 六防御同表；防御未报 clean accuracy |
| `[作者]` targeted 平均，ε=0.1 | TAIG-R 26%，LinBP 10.1% | §4.2 | 单次，正文仅报均值 | 完整表在附录 Table 7；AOA 未参与 |
| `[作者]` 换代理模型 | TAIG-R 平均 88.08%（SENet）、90.27%（VGG19）、90.69%（Inception）、93.30%（DenseNet），ε=16/255 | Table 3、§4.5 | 单次 | 代理数=4；Average 列把代理自身列计入（见待核） |
| `[作者]` 组合作为后端 | ILA+TAIG-R ε=0.1 均值 98.15% vs ILA+IFGSM 91.36%；LinBP+TAIG-R 99.60% vs LinBP+IFGSM 94.50%；DI+MTAIG-R 98.46% vs DI+MIFGSM 70.16% | Table 4、§4.4 | 单次 | 同 ε、同后端迭代数，组合内可比 |

复算：Table 1 五列黑盒均值、Table 2 六防御均值均与作者 Average 列逐格一致；Table 2 的 25.61 点与正文吻合。Table 4 的 DI 组合增益（+28.30 点）最大，但 DI 基线的 MIFGSM 后端本身弱于 IFGSM 后端，基线选择影响幅度。

## 局限

- `[作者]` 结论写「TAIG-R outperforms all the state-of-the-art methods in all the settings」，未写适用范围与失败情形，无独立局限章节。
- `[我的]` 核心近似不是精确替换：作者脚注明说 sign(IG) 与 sign(∇f) 平均仅 68% 像素同号（RIG 58%），且「更好的近似不是目标」；这意味着 TAIG 的迁移收益不能归因于「更准的梯度」，作者也未把「同号率」与迁移率做成对照。按方向 R2.3，本篇提供了中间量，但没有把中间量与终值逐点对应。
- `[我的]` 主比较算力未对齐：LinBP 固定 300 步、TAIG-S/R 20/50/100 步、SI/AOA 调到与 TAIG 同步数；ε=0.1 时 TAIG-R 对 LinBP 仅剩 0.48 点，附录 Table 8 的同梯度计算次数结果未进入正文结论。按方向 R2.2，不同迭代预算下的横比无效。
- `[我的]` 防御模型未报 clean accuracy；按领域 R2，防御本身降精度时成功率变化不能归给攻击方法。
- `[我的]` 5000 张全部来自「所有网络都能正确分类」的子集，是最易分类样本，难度偏置未讨论。
- `[我的]` 所有结果单次运行，无种子、无方差、无显著性；Table 1 在 ε=0.1 上 TAIG-R 与 LinBP 的 0.48 点差落在随机波动可能的范围内，作者未说明该差是否显著。
- `[我的]` 白盒代理列恒为 100.00（Table 1）、Table 3 的 Average 把代理自身列计入，与其他表「不含代理列」口径不同；白盒成功率不参与迁移判据（领域 R2.3）。
- `[我的]` 方法参数只在主代理上固定：参考图取黑图、采样点 30、E=30、τ=ε 未做跨代理/跨数据集/跨 ε 的敏感性扫描；附录 A.6 只有采样点数消融的图读数。
- `[我的]` 复杂度只字未提：n=30 路径积分（TAIG-S）与 E=30 分段（TAIG-R）都需额外前向/反向，作者只给两块 3090 的硬件，不给墙钟或与基线的梯度计算次数对齐（除附录 Table 8）。

## 待核

- Table 1 的 ε=0.03/0.05/0.1 未写 /255，本库按归一化尺度记录，不自行换算成 8/255 等；附录 Table 6 的 4/255、8/255、16/255 是另一口径，未逐格核验。
- Table 3 的 Average 列：Inception 行 90.69 含代理自身的 100.00，与其他表明确「不含代理列」的平均口径不同；作者未解释，按原文照录。
- 附录 A.3 的 Table 5–13 与 A.6 消融只取了图读数，PDF 文本层未逐格核对，不能当精确数字证据。
- 作者称「TAIG-R outperforms all in all settings」，但 Table 1 的 SENet 列 TAIG-R 73.46%（ε=0.05）未超过 LinBP 的 77.08%；正文也承认「except for SENet」，结论句与结果段不一致。
- 附录 A.5 对两种基于检测的防御只给了结论，未核对数值。
- targeted 均值 26% vs 10.1% 只在 §4.2 一句话出现，完整 Table 7 在附录，未逐格核对。
- 代码仓库 `github.com/yihuang2016/TAIG` 在摘要中给出，本次未检查代码版本、默认参数与论文设置是否一致。
- ε=0.03 下 TAIG-R 52.82% 与 LinBP 47.05% 的 5.77 点差，步数不对齐时能否复现未知；附录 Table 8 的同预算结果未逐格核对。

## 覆盖

本文 9 节、42 张图表，覆盖第 1–26 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）、[Acknowledge](acknowledge.md)（第 10 页）、[Conclusion](conclusion.md)（第 9 页）、[Reference](reference.md)（第 10 页）、[Appendix](appendix.md)（第 14 页）。
图表：[assets/index.md](assets/index.md)（42 个文件）。
