---
type: Digest
title: 速览：Boosting the Transferability of Adversarial Samples via Attention
description: ATA 在交叉熵上叠加注意力图距离正则项，ImageNet 单代理下 Inception V3 源对常规模型黑盒成功率比 BIM 高 40.4 点、对对抗训练模型高 29.3 点；增益为攻击成功率口径、λ 只有图读、单层选择无消融、无种子方差。
status: draft
coverage: full
paper_title: Boosting the Transferability of Adversarial Samples via Attention
generated:
  by: workbuddy/agent
  at: 2026-12-19T21:19:37+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-17T00:00:00+08:00
---

# 速览：Boosting the Transferability of Adversarial Samples via Attention

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 兼容集 1000 张、ε=16、K=5、单代理下，ATA 给交叉熵加一个注意力加权特征距离正则项，Inception V3 源对常规训练模型黑盒攻击成功率比 BIM 高 40.4 点、对四个对抗训练模型高 29.3 点；但增益是成功率口径、λ 只有图读、层数固定为最后一层且无消融。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | ResNet V2、Inception V3、Inception V4、Inception-ResNet V2，单代理；另报四者概率平均的 Ensemble | §5.1、Table 1–2 |
| 评测模型 | 常规训练：上述四模型 + Ensemble；对抗训练：Adv-Inc-v3、Adv-IncRes-v2、Ens3-Adv-Inc-v3、Ens4-Adv-Inc-v3 | §5.1 |
| 数据集 | 调参用 ILSVRC 2012 验证集；测试用 NeurIPS 2017 对抗竞赛 ImageNet-compatible 1000 张（不在原 ImageNet 内） | §5.1 |
| ε / 步数 / 步长 | ε=16、K=5、ε′=ε/K，L∞；原文未写 `/255`，按惯例读作 16/255 | §5.1、Algorithm 1 |
| 基线 | Random Noise、FGSM、BIM、C&W（l∞ 修改版）、JSMA、TAP；组合实验加 TI | §5.1、Table 1–3 |
| 目标项权重 | λ 在调参集上网格搜索，扫描 1e−4 至 1（log 步长 1），正文未给最优值 | §5.1、§5.3、Fig. 4 |
| 特征层 | 只用源模型最后一个卷积层，理由是「初步实验」，未给数据 | §5.1 Parameter |
| 计算预算是否对齐 | 同为 K=5 的迭代攻击，与 BIM/TAP 迭代数相同；但 ATA 每步要额外反传求注意力图，墙钟/反传次数未报 | §5.1、Algorithm 1 |

`[我的]` 方向必录项：目标函数是 `J(x,x′,t,f) = l(f(x′),t) + λ Σ_k ‖H_k^t(x′) − H_k^t(x)‖₂`（式 6/7）。注意力权重 `α_k^c[t] = (1/Z) Σ_m Σ_n ∂f(x)[t]/∂A_k^c[m,n]`，Z 归一化到 [−1,1]（式 4）；注意力图 `H_k^t = ReLU(Σ_c α_k^c[t]·A_k^c)`（式 5），取 ReLU 只为保留正贡献的支持特征。λ 是两项权衡权、网格搜索得来但未报最优值；特征层固定为最后一层卷积层；约束 L∞、ε=16、无 mask、无语义约束。优化器就是 BIM 的 `x′_{k+1}=clip{x′_k+ε′·sign(∂J/∂x)}`（式 8），把朴素梯度上升换回去、只留正则项的主张仍成立，归 advanced-objective。

## 方法

- 注意力提取：把一整个特征图当作一个基检测器，用空间池化的类别梯度 α 衡量它对类别 t 的重要性 —— [Method](method.md)
- 注意力可视化：α 加权各特征图再逐通道求和、ReLU 得热力图，双线性插值到输入分辨率；作为「不同模型注意力相似」的概念验证 —— [Method](method.md)
- 关键特征破坏：把注意力加权特征组合的距离作为第二目标项，让扰动优先改动高注意力特征 —— [Method](method.md)
- 优化：把 J 代入 BIM 迭代，与 TAP 的兼容性是再叠加一个平滑项、与 TI 的兼容性是把梯度卷积 —— [Method](method.md)、[Experiment](experiment.md)

`[我的]` 真正改变更新方向的只有正则项 `Σ_k ‖H_k^t(x′)−H_k^t(x)‖₂`：优化器、裁剪、迭代数与 BIM 完全一致，注意力图只是给梯度加权。换回朴素梯度上升、保留该正则项，主张仍成立。

## 结果

| 论文声称 | 数值（复算） | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` Inception V3 源对常规模型黑盒比 BIM 高 40.4 点 | ATA 68.28% / BIM 27.93% 成功率，差 40.35 | Table 1、§5.2 | 单次，未报种子 | 同 K=5、ε=16；白盒 Inc-v3 列不计入 |
| `[作者]` Inception V3 源对对抗训练模型比 BIM 高 29.3 点 | ATA 41.05% / BIM 11.75% 成功率，差 29.30 | Table 2、§5.2 | 单次 | 源为未防御模型，四个防御目标全黑盒 |
| `[作者]` 对 TAP / TI 的组合增益 6.8% / 4.6% | TAP 39.02→45.81（+6.79）、TI 38.41→43.00（+4.59）成功率 | Table 3、§5.4 | 单次 | Inception V4 源，白盒 Inc-v4 列不计入 |
| `[作者]` 白盒与 BIM 持平、几乎全面优于 TAP | Table 1 对角线 ATA 与 BIM 同为接近 100% 成功率；ATA 在两格略落后 TAP | Table 1–2、§5.2 | 单次 | 作者自己承认两处例外 |
| `[作者]` λ 的权衡曲线 | 1e−4 至 1，各模型先升后降 | Fig. 4、§5.3 | **图读数，无表格** | 源为 Inception V3，其他源「趋势相似」未展示 |

## 局限

- `[作者]` 承认有两格略落后 TAP；TAP 用两个正则项（内部特征距离 + 扰动平滑），ATA 只用一个。
- `[我的]` 增益口径是攻击成功率（100−准确率），Table 1–3 报的是准确率，读者直接相减会得到负号；本页已统一换算为成功率。
- `[我的]` 40.4 / 29.3 点都是 Inception V3 单一源模型上的最大口径，不是四代理平均；Table 1 中 ResNet V2 源的 ATA 反而在多格不如 TAP。
- `[我的]` 层数固定为最后一层卷积层、λ 最优值均未给数值，这两项直接决定正则项行为，却只以「初步实验」带过。
- `[我的]` 未报种子数与方差；29.3、40.4 点虽远超典型噪声带，但 Table 3 的 4.6 点落在 ±3 点噪声带附近，不能据此断言稳定增益。
- `[我的]` 未报每步额外反传次数与墙钟时间；与 BIM 只对齐迭代数，不对齐算力。
- `[我的]` 只在 ImageNet 内做模型间迁移，未跨数据集；防御侧只用对抗训练模型，未测 HGD/JPEG 等其他防御。

## 待核

- ε=16 是否按 255 归一化：原文只写 16，未写 /255。
- λ 网格搜索的最优取值与搜索范围的具体离散点：正文只给扫描区间与「权衡」描述。
- 「初步实验」选最后一层的具体对照数据：未出现在正文或附录。
- 每步求注意力图的额外反传开销、实际墙钟时间：未报。
- 随机种子数、运行次数与方差：全文未报。
- Fig. 4 的曲线数值：只在 PDF 图中，文本层无格值。
- Table 1–2 中 ATA 略输 TAP 的两格具体是哪两格：正文说「two cases」但未点名，需按表逐格比对。
- 作者代码：原文未给仓库链接。

## 覆盖

本文 8 节、11 张图表，覆盖 第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（11 个文件）。
