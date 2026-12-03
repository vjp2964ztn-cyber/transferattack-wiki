# 补充材料

[中文目录](index.md) · [原始 PDF 第 16 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/paper.pdf#page=16)

## A. 参数设置

**表 A-1.** 各类基于迁移的攻击基线的超参数。

| 类别 | 方法 | 参数 |
| --- | --- | --- |
| 基于梯度的攻击 | MI-FGSM [24] | 扰动预算 $\epsilon = 16/255$；迭代次数 $T = 10$；步长 $\alpha = \epsilon/T = 1.6/255$；衰减因子 $\mu = 1.0$ |
| 基于梯度的攻击 | VMI-FGSM [26] | 采样样本数 $N_s = 20$；邻域上界 $\zeta = 1.5$ |
| 基于梯度的攻击 | PGN [59] | 采样样本数 $N_s = 20$；平衡系数 $c_b = 0.5$；邻域上界 $\zeta = 3.0 \times \epsilon$ |
| 基于梯度的攻击 | MUMODIG [60] | 位置因子 $\lambda_p = 0.65$；区域数 $N_R = 2$；插值点数量 $N_T = 1$；采样基线数 $N_B = 1$；采样变换数 $N_T = 6$ |
| 基于输入变换的攻击 | DIM [29] | 缩放率 $r = 1.1$；多样性概率 $p_{di} = 0.5$ |
| 基于输入变换的攻击 | TIM [104] | 核类型：高斯；核大小 $k_s = 15$ |
| 基于输入变换的攻击 | Admix [30] | 缩放副本数 $m_1 = 5$；混合图像数 $m_2 = 3$；Admix 强度 $\eta = 0.2$ |
| 基于输入变换的攻击 | SIA [62] | 块数 $s = 3$；变换图像数 $N_t = 20$ |
| 基于输入变换的攻击 | BSR [31] | 块数 $s = 3$；打乱图像数 $N_u = 20$；旋转角范围 $\tau = 24^{\circ}$ |
| 基于输入变换的攻击 | SID [63] | 采样数 $N_s = 20$；下采样因子 $\beta = 0.1$；块数 $s = 2$；块融合概率 $p_{fusion} = 0.5$；线性融合权重 $w_{linear} = 0.5$ |
| 模型相关攻击 | SGM [27] | 残差梯度衰减 $\gamma = 0.5$ |
| 模型相关攻击 | Linbp [33] | 迭代次数 $T = 300$；首个被修改的层为第三个 meta block 中的第一个残差单元 |
| 模型相关攻击 | BPA [34] | 温度系数 $c_t = 10$；首个被修改的层为第三个 meta block 中的第一个残差单元 |
| 模型相关攻击 | VDC [54] | 块大小 $P_s = 16$；缩放因子 $s_f = 0.5$；残差梯度衰减 $\gamma = 0.5$ |
| 模型相关攻击 | FPR [64] | 多样性因子 $d_f = 25$；缩放因子 $s_f = 0.8$；衰减因子 $a_f = 0.3$；多样化块的索引集 $I = [0, 1, 4, 9, 11]$ |
| 高级目标函数 | ILA [35] | 系数 $c = 1.0$ |
| 高级目标函数 | FIA [28] | 丢弃概率 $p_{dr} = 0.3$；聚合梯度数 $N_a = 30$；攻击目标层为第二个 block 的最后一层 |
| 高级目标函数 | ILPD [36] | 迭代次数 $T = 100$；噪声大小 $\sigma = 0.05$；系数 $c = 0.1$；步长 $\alpha = 1/255$；攻击目标层为第二个 ResNet meta 层的第三个 building block |
| 高级目标函数 | BFA [66] | 扰动掩码大小 $s_{mask} = 28$；拟合迭代步数 $T = 30$；攻击目标层为第二个 block 的最后一层 |

> 译注：MUMODIG 一行中「插值点数量」与「采样变换数」在原文抽取文本中同记为 NT，疑为两个不同下标符号，此处照抄符号、未作区分。

本节给出本文所用基线攻击的详细参数设置。这些设置与各对应论文保持一致，以确保评估公平且全面。我们在表 A-1 中按类别列出各基线方法的超参数。

所有防御机制均在 ImageNet 数据集上预训练，并在单一模型上评估。AT [76] 与 HGD [78] 采用对应论文提供的官方模型。RS [21] 使用噪声水平为 0.5 的 ResNet-50 防御模型。对于 NRP [22] 与 DiffPure [79]，我们选择 ResNet-101 作为目标分类器。对于 MIMIR [80]，我们选择经 2 步 APGD [107] 对抗训练 300 个 epoch 得到的最鲁棒 ViT-B。

## B. 使用其他代理模型的扩展评估

为进一步验证 LI-Boost 的有效性，我们在多种代理模型上开展加入/不加入 LI-Boost 的对比实验。基于梯度的攻击的结果汇总于表 A-2，基于输入变换的攻击的结果列于表 A-3。需要指出的是，模型相关攻击与高级目标函数依赖深度学习模型的具体架构。由于这些方法未针对广泛的代理模型提供实现，我们同样不报告这些情形下的结果。

**表 A-2.** 使用不同代理模型时基于梯度的攻击的迁移攻击成功率（%）。最优结果加粗，融合 LI-Boost 的方法以灰色高亮。（见 PDF 第 17 页；本表在 PDF 中为整页排版表格，抽取文本的行列不可靠，故不转录数值）

**表 A-3.** 使用不同代理模型时基于输入变换的攻击的迁移攻击成功率（%）。最优结果加粗，融合 LI-Boost 的方法以灰色高亮。（见 PDF 第 18 页；本表在 PDF 中为整页排版表格，抽取文本的行列不可靠，故不转录数值）

这些实验结果一致表明，加入 LI-Boost 能在所有基线攻击上带来显著的性能增益，在多种架构上取得明显更高的攻击成功率。例如，以 Inc-v3 作为代理模型时，经典 PGN 攻击对 Swin 模型的攻击成功率为 57.3%。而结合 LI-Boost 后，性能显著提升至 70.4%，相当于 13.1% 的可观绝对增益。基于输入变换的攻击中也观察到类似的显著改进。例如，以 DN-121 作为代理模型攻击 ViT 时，基线 Admix 的攻击成功率为 45.2%。与 LI-Boost 结合后，性能显著提高至 67.0%，实现了 21.8% 的显著性能跃升。这些实验发现进一步验证：LI-Boost 始终是适用于广泛类别的多种攻击的有效增强手段，能够有效缩小代理模型与目标模型分布之间的差距。

## C. 采样分布

本节详述本研究所采用的三种像素平移采样分布：均匀分布、正态分布与对数分布。为简洁起见，我们将这些分布的随机变量定义为平移像素数。给定实际平移像素数 $x_p$ 与上界 $k$，概率质量函数如下：

均匀分布：

$$\mathrm{P}_{\mathrm{uniform}}(X = x_p; k) = \begin{cases} \dfrac{1}{k}, & \text{for } x_p \in \{1, 2, \ldots, k\} \\[4pt] 0, & \text{otherwise} \end{cases} \tag{A-1}$$

正态分布：

$$\mathrm{P}_{\mathrm{normal}}(X = x_p; k) = \begin{cases} \dfrac{\exp\left(-\dfrac{x_p^2}{2\sigma^2}\right)}{Z_{\mathrm{normal}}}, & \text{for } x_p \in \{1, 2, \ldots, k\} \\[4pt] 0, & \text{otherwise} \end{cases} \tag{A-2}$$

其中 $\mu = 0$、$\sigma = 2$，$Z_{\mathrm{normal}}$ 为归一化常数，由下式给出：

$$Z_{\mathrm{normal}} = \sum_{i=1}^{k}\exp\left(-\frac{i^2}{2\sigma^2}\right) = \sum_{i=1}^{k}\exp\left(-\frac{i^2}{8}\right) \tag{A-3}$$

对数分布：

$$\mathrm{P}_{\mathrm{logarithmic}}(X = x_p; k) = \begin{cases} \dfrac{\ln\left(\dfrac{k+1}{x_p}\right)}{Z_{\mathrm{logarithmic}}}, & \text{for } x_p \in \{1, 2, \ldots, k\} \\[4pt] 0, & \text{otherwise} \end{cases} \tag{A-4}$$

其中 $Z_{\mathrm{logarithmic}}$ 为归一化常数，定义为：

$$Z_{\mathrm{logarithmic}} = \sum_{i=1}^{k}\ln\left(\frac{k+1}{i}\right) \tag{A-5}$$

## D. 在阿里商业视觉 API 系统与 Claude-o 上的额外可视化

本节给出针对阿里视觉 API 的图像分类任务与 Claude-4o 的图像描述任务的对抗攻击可视化示例。

具体而言，图 A-1 展示了 LI-Boost 对商业图像分类 API 系统（例如阿里）的攻击效果。例如，MI-FGSM 与 BSR 等基线方法保持了正确预测，而我们经 LI-Boost 增强的方法成功诱发了误分类，例如蜻蜓被识别为乌龟、狼被识别为北极熊。这些示例证实，LI-Boost 成功注入了扰乱受害模型特征理解的对抗噪声，导致误分类，从而揭示出这些已部署系统中存在的显著安全漏洞。

**图 A-1.** 干净图像及其对抗对应图像在针对阿里视觉 API 系统的不同攻击方法下的可视化，代理模型为 RN-50。绿色文字表示真实标签。灰色文字表示对抗样本失败的结果。红色文字表示 LI-Boost 增强方法的误分类。（见 PDF 第 19 页）

此外，图 A-2 提供了有力的定性演示，说明 LI-Boost 如何超越简单的特征扰动，深刻削弱 Claude4-o 的高层语义推理能力。未加入 LI-Boost 的基线攻击（例如 ILA、BPA）生成的对抗样本仅表现出轻微的语义偏离。在这些情形下，受害 VLM 基本保留了对图像的正确语义理解，主要犯下轻微的属性或背景错误。相反，融合 LI-Boost 的方法诱发了剧烈的语义偏移与严重失配。例如，LI-Boost-ILA 成功触发了完全的幻觉，使目标模型将静态的儿童理发椅误解为装饰性眼镜蛇形水烟壶，而 LI-Boost-BPA 将虎鲸描述为海豹。这些结果表明，LI-Boost 不仅诱发严重的误分类，还从根本上破坏了受害 VLM 的语义推理能力，从而印证了其在生成高迁移性对抗样本上的优越性，并暴露出现代 VLM 中语义对齐的脆弱性。

**图 A-2.** 干净图像及其对抗对应图像在针对 Claude-o 的不同攻击方法下的可视化，代理模型为 RN-50。绿色文字表示真实描述。灰色文字表示对抗样本失败的结果。红色文字突出我们的 LI-Boost 方法所实现的显著语义偏离。（见 PDF 第 20 页）

## 原文图片

本页原文图表在 PDF 中以整页位图存放，抽取产物是位图碎片而非独立插图，无法按图号逐张对应，故按归档顺序列出，供回看原文时定位。

![page-19-image-01.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-01.png)
![page-19-image-02.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-02.png)
![page-19-image-03.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-03.png)
![page-19-image-04.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-04.png)
![page-19-image-05.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-05.png)
![page-19-image-06.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-06.png)
![page-19-image-07.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-07.png)
![page-19-image-08.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-08.png)
![page-19-image-09.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-09.png)
![page-19-image-10.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-10.png)
![page-19-image-11.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-11.png)
![page-19-image-12.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-12.png)
![page-19-image-13.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-13.png)
![page-19-image-14.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-14.png)
![page-19-image-15.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-15.png)
![page-19-image-16.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-16.png)
![page-19-image-17.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-17.png)
![page-19-image-18.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-18.png)
![page-19-image-19.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-19.png)
![page-19-image-20.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-20.png)
![page-19-image-21.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-21.png)
![page-19-image-22.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-22.png)
![page-19-image-23.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-23.png)
![page-19-image-24.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-24.png)
![page-19-image-25.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-25.png)
![page-19-image-26.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-26.png)
![page-19-image-27.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-27.png)
![page-19-image-28.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-28.png)
![page-19-image-29.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-29.png)
![page-19-image-30.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-30.png)
![page-19-image-31.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-31.png)
![page-19-image-32.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-32.png)
![page-19-image-33.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-33.png)
![page-19-image-34.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-34.png)
![page-19-image-35.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-35.png)
![page-19-image-36.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-36.png)
![page-19-image-37.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-37.png)
![page-19-image-38.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-38.png)
![page-19-image-39.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-39.png)
![page-19-image-40.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-40.png)
![page-19-image-41.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-41.png)
![page-19-image-42.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-42.png)
![page-19-image-43.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-43.png)
![page-19-image-44.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-44.png)
![page-19-image-45.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-45.png)
![page-19-image-46.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-46.png)
![page-19-image-47.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-47.png)
![page-19-image-48.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-19-image-48.png)
![page-20-image-01.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-01.png)
![page-20-image-02.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-02.png)
![page-20-image-03.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-03.png)
![page-20-image-04.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-04.png)
![page-20-image-05.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-05.png)
![page-20-image-06.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-06.png)
![page-20-image-07.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-07.png)
![page-20-image-08.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-08.png)
![page-20-image-09.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-09.png)
![page-20-image-10.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-10.png)
![page-20-image-11.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-11.png)
![page-20-image-12.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-12.png)
![page-20-image-13.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-13.png)
![page-20-image-14.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-14.png)
![page-20-image-15.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-15.png)
![page-20-image-16.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-16.png)
![page-20-image-17.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-17.png)
![page-20-image-18.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-18.png)
![page-20-image-19.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-19.png)
![page-20-image-20.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-20.png)
![page-20-image-21.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-21.png)
![page-20-image-22.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-22.png)
![page-20-image-23.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-23.png)
![page-20-image-24.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-20-image-24.png)
