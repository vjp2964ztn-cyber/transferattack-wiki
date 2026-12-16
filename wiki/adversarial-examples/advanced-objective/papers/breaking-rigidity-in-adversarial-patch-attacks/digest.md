---
type: Digest
title: '速览：Breaking Rigidity in Adversarial Patch Attacks'
description: 'SmuDPatch 把对抗补丁从固定方形/圆形改为可变形平滑轮廓（N=25 径向向量 + 向心 Catmull-Rom 样条，面积归一化到 2500 px≈5%，30 个体/20 代进化形状搜索 + 2000 个训练轮次 纹理优化，代理 ViT/ResNet50/MobileNetV2，随机旋转 ±π/8、平移 ±68 px）。ImageNet 15 模型上平均鲁棒精度 47.44%、ASR 17.32%（同表圆形 56.24%/6.08%，我的复算），但 12 个未见模型平均 ASR 只有 11.09%，DAPatch 是逐图局部优化、基线设置不对等；无种子/方差/ASR 定义/分项消融，附录不在本 PDF，多处数字口径不自洽。'
status: draft
coverage: partial
paper_title: 'Breaking Rigidity in Adversarial Patch Attacks'
generated:
  by: workbuddy/agent
  at: 2026-12-16T10:28:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-14T00:00:00+08:00
---

# 速览：Breaking Rigidity in Adversarial Patch Attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 的 15 个图像分类模型上（其中 ViT [12]、ResNet50 [16]、MobileNetV2 [40] 是攻击优化时用到的 3 个代理/已知模型，其余 12 个未见；5000 张验证图 ×10 个目标类 ×2 种形状；每个目标类补丁从排除目标类的验证图取 20 张训练图；纹理优化 2000 个训练轮次、学习率 1、随机旋转 ±π/8 与平移 ±68 px），两阶段可变形平滑补丁 SmuDPatch（进化形状搜索 + 纹理梯度优化）报告全表平均鲁棒精度 47.44%、平均 ASR 17.32%（Clean 70.36%；同表圆形基线 56.24%/6.08%，DAPatch 63.49%/0.89%，均为我的复算）；但 12 个未见模型的平均 ASR 只有 11.09%（3 个代理为 42.23%），全表无种子/方差，ASR 定义与 Clean−Robust 不自洽（Table 1，PDF 第 11 页）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 模型集成（ENS，攻击时已知）：ViT [12]、ResNet50 [16]、MobileNetV2 [40]；式 (11) 对三者损失求和（F=3） | §4.1、§5.1、Table 1、式 (11)（PDF 第 8–11 页） |
| 评测模型 | 共 15 个：3 个 ENS（已知）+ 5 个 Standard（ResNet18、AlexNet、GoogLeNet、SqueezeNet、ConvNeXt-L）+ 3 个 Adv-robust（Salman [13,39]、Wong [53] 等，RobustBench）+ 2 个 Augm（Hendrycks [17]、Engstrom [14]）+ 2 个 More-Data（Yalniz [58]-(a)/(b)）；后 12 个为未见 | §5.1、Table 1（PDF 第 10–11 页） |
| 数据集 | ImageNet 验证集，5000 张测试子集（对齐 RobustBench）；优化集从未用验证图中采样：目标类补丁随机取 20 张、排除目标类（例：目标 “cup” 从其余 999 类中取 20 类各 1 张）；10 个目标类；每个类 2 形状（可变形、circle），共 20 个补丁、100,000 张补丁图（5000×10×2） | §4.1（PDF 第 9 页） |
| 攻击类型 | 有目标（targeted）通用对抗补丁（同一补丁用于多图）；10 个目标类如 soap dispenser、banana、cup 等；无 targeted/untargeted 对照、无 untargeted 实验 | §3.1、§4.1（PDF 第 6、9 页） |
| 扰动约束 | 补丁像素由 mask μ 选支撑：x^adv=(1−μ)⊙x+μ⊙δ；μ 为闭合轮廓内 1、外 0；轮廓由 N=25 个等角锚点径向距离 r 的向心 Catmull-Rom 样条生成；面积固定 A_target=2500 像素（≈224×224 的 5%），按 s=√(A_target/A(μ_con)) 径向缩放；另生成 8%、10% 面积补丁（附录，未在本 PDF） | §3.1–3.2 式 (1)–(7)（PDF 第 6–7 页） |
| 步数 / 步长 / 优化 | 形状：进化搜索，30/代、共 20 代（总评估数未说明）；初始 r_i∼max(5, r0+U(−10,10))，r0=40；每候选分配随机临时纹理并「短内层优化」若干步，fitness=1/(L_shape+ε)；单点交叉 + 高斯变异（σ 未给）；选择最高 fitness。纹理：固定最佳 mask 后「SGD/梯度下降」优化纹理 2000 个训练轮次、lr=1（batch、动量、权重衰减未给）；每轮对补丁施加随机仿射（旋转 ±π/8、平移 ±68 px，另有缩放但范围未给）后再贴图 | §3.2–3.3 式 (8)–(11)、§4.1（PDF 第 7–9 页） |
| 基线 | Table 1：DAPatch [7]（逐图局部优化形状+纹理，非通用）与 Circle（圆形固定形状，来源/是否同两阶段协议未说明）；Fig. 3：Pintor et al. [36]（固定方形/ImageNet-Patch，柱图，无数字表）；无同预算通用可变形基线 | §5.4、Table 1、Fig. 3（PDF 第 11–12 页） |
| 计算预算是否对齐 | 未对齐：Table 1 无墙钟/FLOPs；DAPatch 逐图优化 vs SmuDPatch 单补丁 2000 个训练轮次×20 图（30×20 形状评估另计）；Fig. 3 的 Pintor 基线优化协议未报；数据集在 A6000 48GB 上实现，未报耗时 | §4（PDF 第 10 页）；Table 1、Fig. 3 |
| 种子 / 重复 / 方差 | 全篇没有报告种子、重复次数、标准差、置信区间或误差条；所有表格与柱图均为单次数字 | Table 1–3、Fig. 3–4（全文）；`[待核]` |

`[我的]` 方向必录项：**目标函数**为对目标标签 y_t 的交叉熵，对随机仿射 A 与 F=3 代理模型、I 张训练图取期望和（式 (11)）：

$$\min_{\delta}\ \mathbb{E}_{A\sim\mathcal{T}}\left[\sum_{f=1}^{F}\sum_{i=1}^{I}\mathcal{L}(x_i\oplus A\delta,\ y_t;\ \theta_f)\right]$$

**没有新增损失项、没有特征层目标、没有单独权重**（目标项权重均为 1）；**约束集合**是可变形的二值 mask 支撑 μ（平滑星形闭合样条轮廓、固定面积 2500 px，无 ℓp 球、无语义约束），这是与常规固定方形/圆 patch 的唯一结构性差别。**分项消融表：没有**——没有「去掉进化搜索（随机形状）」「样条 vs 多边形」「面积归一化」「关随机仿射」「集成换单模型」的单项开关对照；Table 1 只比较整条 SmuDPatch 与 DAPatch/Circle，且 DAPatch 设置不对等。按方向 R2.1、R9，此篇缺少分项归因证据。

## 方法

- 问题形式：有目标对抗补丁 $x^{adv}=(1-\mu)\odot x+\mu\odot\delta$（式 (1)），μ 决定补丁落在图像哪里、δ 是补丁像素；称 universal 是因为同一优化补丁用于多张图 —— [§3.1 式 (1)，PDF 第 5–6 页](method.md)
- 形状表示：中心 c=(c_a,c_b)，N=25 个等角锚点 θ_i=2πi/N，径向向量 r=[r_0,…,r_{N−1}]，锚点 P_i=c+r_i(cosθ_i,sinθ_i)（式 (2)–(4)）；坐标由 r 完全控制、角度固定；用向心 Catmull-Rom 样条在相邻锚点间插值成闭合轮廓 μ_con，再由轮廓内外定义二值 mask μ（式 (5)）；按 A_target=2500 px 与缩放因子 s=√(A_target/A(μ_con)) 做面积归一化（式 (6)–(7)） —— [§3.2，PDF 第 6–7 页](method.md)
- 进化形状优化：因样条采样/栅格化/二值化不可导，不用反向传播；初始化 r_i∼max(5, r0+U(−10,10))（r0=40）；每个候选先建 mask 并分配随机临时纹理，做短内层优化后以 fitness=1/(L_shape+ε) 排序；保留前一半作父代，单点交叉 + 高斯变异 r_i'=max(5,r_i+η_i)（式 (8)–(10)），30 个体、20 代，取最高 fitness 形状 —— [§3.2，PDF 第 7–8 页](method.md)
- 纹理优化：固定最佳 mask，最小化式 (11)；每轮把补丁经随机仿射 A（旋转 ±π/8、平移 ±68 px，声称还含缩放但未给范围）贴到 20 张训练图，累加 F=3 模型（ViT/ResNet50/MobileNetV2）交叉熵梯度，每轮末更新一次补丁，2000 个训练轮次、lr=1（文中称 gradient descent/SGD） —— [§3.3 式 (11)、§4.1，PDF 第 8–9 页](method.md)
- 顺序而非联合：先形状后纹理两阶段；§5.7 另有一个「自然度增强的可微变体」（软 mask、形状平滑正则、联合形状-纹理优化、Laplacian 金字塔混合），但方法细节与结果全部在未归档的附录中 —— [§3、§5.7，PDF 第 5、14–15 页](method.md)
- 数据集产物：ImageNet SmuDPatch（100,000 张，5000 测试 ×10 目标类 ×2 形状）与 COCO OOD SmuDPatch（2000 clean + 2000 patched 图，各自 20 个补丁→40,000 张；合计声称 140,000 张），用于鲁棒评测与补丁检测 —— [§4.1–4.2，PDF 第 9–10 页](experiment.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 可变形补丁大幅降低分类模型性能（Table 1，15 列） | ResNet50（代理）：Clean 76.7→Robust 28.5、ASR 62.1；ViT：80.9→65.5、ASR 20.4；GoogLeNet：69.8→46.0、ASR 18.4；Wong [53]：53.5→38.4、ASR 0.2 | Table 1（PDF 第 11 页） | 单次、无方差/种子 | 同表：ENS 3 列为白盒/已知，其余 12 列未见；ASR 与 Clean−Robust 不相等（见待核），不可互推 |
| `[我的]` 全表与分组复算（Table 1） | 15 模型均值：SmuDPatch Robust 47.44、ASR 17.32；Circle 56.24/6.08；DAPatch 63.49/0.89（Clean 70.36）；仅 12 个未见模型：SmuDPatch ASR 11.09、Robust 48.83；3 个 ENS（seen）：ASR 42.23、Robust 41.87 | 由 Table 1 逐列求平均，未在原文给出 | 我的算数复算，非作者声明 | 全表 15 列混合 seen/unseen；不能把 17.32 当作黑盒迁移率 |
| `[作者]` 优于 DAPatch 与 fixed/Circle（论文称 SOTA 对标） | ResNet50 上 SmuDPatch Robust 28.5 vs DAPatch 66.9；ASR 62.1 vs 3.5（文本 §5.4 再次引用） | §5.2/§5.4、Table 1（PDF 第 11、13 页） | 单次数字 | **不对等**：DAPatch 逐图局部优化、非通用；Circle 设置与来源未说明；不能当同预算方法优势 |
| `[作者]` 与 Pintor et al. [36] 对比 | Fig. 3 左/右柱图：robust accuracy 与 ASR，按 7 个模型逐组比较；正文未给任何数值，只称 proposed outperform | Fig. 3（PDF 第 12 页） | 柱图，无误差条、无原始数字表 | 基线优化设置、预算、评测子集未说明；不能与 Table 1 的 DAPatch/Circle 并表 |
| `[作者]` 物理世界效果 | 4 件物品（橙子、刀、鼠标、遥控器）× 10 个 SmuDPatch 变体 × 3 种旋转平移 = 120 图；ResNet50 准确率 66.6→2.5%，MobileNetV2 53.33→4.17%，ViT 74.17→31.67% | §5.3（PDF 12 页） | 120 图小样本，无方差；仅 3 个模型 | 这 3 个恰好是 ENS 代理（seen），不是未见模型迁移；观测条件/拍摄设置未全报 |
| `[作者]` 补丁检测器 NAPGuard / AdvPatchXAI 难以检出 | NAPGuard mAP 45.97% vs 方形 64.07%（文本称低 14.1%、比 circle 低 29.9%）；AdvPatchXAI 检出 patch-8 比 fixed-shape 低 14% | §5.5、Fig. 1(c)(d)（PDF 第 3、13 页） | 单次；检测指标不是攻击 ASR | 45.97 与 64.07 差 18.1 点，与「14.1%」不符（待核）；训练/测试检测器设置未给 |
| `[作者]` VLM 与 SAM-3 检测更难 | LLaVA-Next：每形状每类 2000 图计 “Yes” 响应，Fig. 4a 显示 SmuDPatch 765 检测 vs 橙色条 1704（文本归给 Pintor [36] patch-0，图例写 Ojaswee [35]）；SAM-3：mIoU 39.54→9.41，mDice 39.84→9.56，mBF1 40.14→9.68，IoU>0.5 41.6→10.5，检出 3212/8000→778/8000 | Fig. 4a（PDF 第 13 页）、Table 2（PDF 第 14 页） | 单次；无 clean 图误报/置信区间 | 图例与正文归属冲突；prompt/样本构造可复现性不足；mIoU 等是分割指标，不能当攻击成功率 |
| `[作者]` 扩展到目标检测与 OOD 检测 | 目标检测 mAP：Average 41.86→36.63；Faster R-CNN 36.88→32.50；YOLO-v8 36.69→33.25；YOLO-v9 51.87→47.47；YOLO-v10 38.22→34.86；YOLO-v11 45.66→35.09（最大降 10.57）。OOD 检测（Fig. 4b）仅柱图：在 COCO 上训练 NASNet/VGG16 的跨形状检测准确率 | Table 3（PDF 第 15 页）、§5.6、Fig. 4b（PDF 第 13–14 页） | 单次；无方差；图 4b 无表 | 检测器未在这些攻击下训练；OOD 柱图数值仅能从图读，协议在缺失附录 |

## 局限

- `[作者]` 自述：攻击成功率仍有限（「limited attack successes」），虽优于现有攻击；防御不是论文核心；未来要解决成功率限制、发展统一防御。
- `[作者]` 明确称 §5.7 的「自然度增强可微变体」只是补充扩展，不推翻基础方法；但变体方法/结果均放附录，本 PDF 未包含。
- `[我的]` **核心对比不对等**：DAPatch 用逐图局部优化、SmuDPatch 是跨图通用对抗补丁，Table 1 的 28.5 vs 66.9 / 62.1 vs 3.5 主要反映通用 vs 局部的设定差异，作者自己也说 DAPatch 在 universal 设置下失败；不能把这组数当「同设定下方法更优」。
- `[我的]` **无分项消融**：形状参数化（样条/径向/25 点）、面积归一化、进化搜索、随机仿射、3 模型集成、纹理 2000 个训练轮次 都没有单独开关对照；按方向 R2.1，无法归因收益来自「可变形」本身；按 R9 缺分项消融表。
- `[我的]` **无目标函数行为证据**：不报损失轨迹、梯度范数、收敛/收敛迭代或训练样本选择敏感性；只有最终鲁棒精度/ASR（方向 R2.3）。
- `[我的]` **无种子/方差/重复**：15 个模型的每个值、物理实验、SAM-3、目标检测、柱图都是单次数值，不能称 significantly、consistently 或做显著性判断。
- `[我的]` **转移性证据弱且被高估**：全部为 ImageNet 同数据集（训练/测试同分布），按域 R2.2 不构成跨分布迁移；12 个未见模型上的平均 ASR 仅 11.09%（多个接近 0：0.2–1.3），真正高 ASR 集中在 3 个代理上；未见模型里没有 ViT/Transformer（唯一 ViT 是代理），「对 transformer 有效」仅有白盒 ViT 支持；白盒（ENS）与未见混在同一张 Table 1 中，按域 R2.3 必须分开引用。
- `[我的]` **物理世界实验只测 3 个代理模型**：ResNet50/MobileNetV2/ViT 都是集成成员，不能支持「物理世界下也可迁移到未见模型」；120 图样本量小、无重复。
- `[我的]` **ASR 定义不清且数表不自洽**：Table 1 的 ASR 与 100−Robust、Clean−Robust 都不对应（如 MobileNetV2 Clean−Robust=40.3 vs ASR 44.2；Wong [53] 差 15.1 但 ASR 0.2），不能用来推断条件成功率；也无法核对每个数的分母。
- `[我的]` **防御评测不是同条件比较**：检测器 mAP/检出数依赖训练数据与形状偏置（如 Fig. 4b 用「Train: SmuDPatch」与「Train: Ojaswee et al. (Square)」两组），且无 clean 图像误报率/阈值，不能直接推导「可变形补丁更难检测」；且这属于检测/防御问题，不是攻击迁移的主证据。
- `[我的]` **计算预算未对齐**：没有墙钟/FLOPs、基线优化设置、形状搜索评估次数与纹理迭代的折算；无法判断边际收益相对算力是否划算。
- `[我的]` **重复引用的附录不在 PDF**：§3.2 细节、§4 数据集细节、§5.5 patch-wise、§5.6 OOD、§5.7 变体、Fig. 2 实现均说「见附录」，本 PDF 19 页到 [66] 结束，无法核。

## 待核

- **附录缺失**：全文多次引用 appendix（样条公式与细节、8%/10% 面积生成、两阶段实现、OOD 检测 NASNet/VGG16 训练、§5.7 可微变体的定量/定性结果、patch-wise 检测结果），但归档 PDF 只有正文+参考文献 19 页，需补附录或代码/开放材料才能核。`[待核]`
- **ASR 定义与自洽性**：正文仅写「success rate of the attack in fooling a model」，未说明条件（仅原分类正确样本？分数阈值？目标类命中？）。例：ENS MobileNetV2 Clean 71.9、Robust 31.6（差 40.3）但 SmuDPatch ASR 44.2；ResNet50 差 48.2 而 ASR 62.1；Wong [53] 差 15.1 而 ASR 0.2；DAPatch ASR 1.4 而 Robust 60.5/Clean 71.9。需公式或代码定义。`[待核]`
- **基线来源/设置**：DAPatch 是逐图局部优化（是否复跑、用多少图/预算/是否同 10 类、同 5000 图评测）？Circle 是否同样两阶段（同类进化搜索？还是固定圆形 + 同纹理流程）？Pintor [36] 在 Fig. 3 的模型集合/优化设置/是否 square ImageNet-Patch 原值？均未交代。`[待核]`
- **攻击数字来源**：Table 1 的 DAPatch/Circle 数值是否同一评测代码复跑？Table 3 的检测模型是否在这些补丁上做过对抗训练或微调？「unseen patch setting」具体 train/test 划分是什么？`[待核]`
- **进化形状搜索细节**：单点交叉具体形式、σ 数值、每候选内层优化步数/学习率/初始化纹理、fitness 的 ε、每代是否保留精英、总候选数；「30 个体 × 20 代」是否含初始代。`[待核]`
- **纹理优化细节**：batch size、SGD 是否动量/权重衰减、缩放仿射的范围与采样分布、随机仿射是否作用于每张训练图（EOT 期望式 (11) 中 A 与外层/内层采样关系）、训练图像 20 张是每目标类 20 张还是全部 20 张、2000 个训练轮次 是否指 2000 步/全数据、补丁像素是否裁剪到 [0,1]、mask 二值化边界（inside 判定）和亚像素栅格化规则。`[待核]`
- **体量与预算可比性**：面积固定 2500 px（5%）是与哪些基线匹配？DAPatch/Pintor 的补丁面积、像素值范围、优化步数/查询预算各是多少？Table 1 没有报告推理/训练成本。`[待核]`
- **Table 1 的表头与模型归属**：列名 `[13]` 是 RobustBench 的 robustness 库（Engstrom 等），不是单一模型名；`[39]` Salman 等、`[53]` Wong 等；表头「ConvNext-L」与正文「ConvNeXt」拼写不一致；ViT 为 seen 模型，表内未见 ViT 的「unseen」列。`[待核]`
- **NAPGuard 算术**：45.97 vs 64.07 的绝对差是 18.10 个百分点，正文写「14.1% lower」；若相对降幅 (64.07−45.97)/64.07=28.25%，也对不上；而「比 circle 低 29.9%」反推 circle mAP 约 75.87%（或相对值），文中未给 circle mAP 数值。`[待核]`
- **AdvPatchXAI 的 14%**：说 patch-8 低 14%，未说明是绝对 mAP/检出率差还是相对降幅、评价集与检测器训练协议。`[待核]`
- **Fig. 4a 归属冲突**：正文把 1,704 次检测归给 Pintor et al. [36] 的 patch-0，但图例橙条写「Ojaswee et al.」、图题写 square patches [35]；2000 张/形状/类的类别配对、是否同一组 10 类、clean 图误报率均未报。`[待核]`
- **Fig. 4b 与 OOD 训练**：NASNet/VGG16 的「Train: SmuDPatch」「Train: Ojaswee et al. (Square)」以及「Circle」柱组的数值与训练/测试数量未给表，仅图；「unseen patch detection / OOD」设置的具体图像集（COCO 2000 train/800 test？）在缺失附录。`[待核]`
- **§5.7 自然度增强可微变体**：只给组件列表（软 mask、平滑正则、联合优化、Laplacian 混合）与「部分情况下更好」的定性描述，无任何数字与实现；与主方法比较的超参、预算均缺。`[待核]`
- **物理世界实验**：4 件物体、120 图的采集/打印/光照/角度协议、模型输入预处理、clean 准确率 66.6%/53.33%/74.17% 的评测集定义未报；3 个模型均为代理。`[待核]`
- **目标检测 Table 3**：检测器是否在 COCO 训练、是否用 COCO 的 2000 张子集做干净/补丁评测、补丁尺寸/位置/贴附方式（缩放后面积占比）均未在本 PDF 说明；Object detection 结果是否 5 次/单次。`[待核]`
- **代码与可复现性**：作者给 GitHub 链接 `visheshrajput2408/SmuDPatch.git`，本次未检查仓库是否可访问/内容是否匹配；PDF 无 arXiv 编号；会议信息（ECCV 2026 poster）来自外部网页而非 PDF 正文。`[待核]`
- **论文数据/出版状态**：PDF 元数据生成于 2026-06-28（LaTeX），无版权页或 arXiv 章；归档来源记为 ECCV 2026 poster 网页，需与正式 camera-ready/补充材料核对。`[待核]`

## 覆盖

本文（PDF 共 19 页，正文第 1–15 页、参考文献第 15–19 页，**无附录**）抽取 8 个章节：Abstract（1）、Introduction（2）、Related Work（3）、Method（5，§3）、Experiment（9，§4–§5）、Acknowledge（15）、Conclusion（15）、Reference（15）；全部 6 张图表（嵌入位图）：Fig. 1（p1，abstract）、Fig. 2（p5，method）、Fig. 3 左右（p12，experiment）、Fig. 4 左右（p13，experiment）。正文声称的 appendix 不在归档 PDF 内，相关附录细节均列为待核。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 2 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 5 页）、[Experiment](experiment.md)（第 9 页）、[Acknowledge](acknowledge.md)（第 15 页）、[Conclusion](conclusion.md)（第 15 页）、[Reference](reference.md)（第 15 页）。
图表：[assets/index.md](assets/index.md)（6 个文件）。
