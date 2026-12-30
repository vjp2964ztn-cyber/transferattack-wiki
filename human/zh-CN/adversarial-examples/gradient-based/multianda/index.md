# 通过集成渐近正态分布学习实现强迁移对抗攻击

*Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning*

作者 Zhengwei Fang、Rui Wang（通讯作者）、Tao Huang、Liping Jing，单位为北京交通大学计算机科学与技术学院（School of Computer Science and Technology, Beijing Jiaotong University）、交通数据分析与挖掘北京市重点实验室（Beijing Key Lab of Traffic Data Analysis and Mining）、轨道交通控制与安全协同创新中心（Collaborative Innovation Center of Railway Traffic Safety）。原文为 CVPR 2024 开放获取版（共 10 页主文，**本 PDF 不含附录**）。代码见 https://github.com/CLIAgroup/ANDA 。

论文的核心主张是：基于迁移的黑盒攻击通常从一个输入、一个确定性优化过程出发，得到的对抗样本容易过拟合源模型。作者利用随机梯度上升（SGA）的渐近正态性，把迭代轨迹上梯度的一二阶矩（均值 δ̄ 与协方差 σ=DDᵀ/(nT−1)）当作扰动后验分布的近似，提出 ANDA：每步对 n 个随机平移增广样本求梯度、取历史累积均值 δ̄，用 sign(δ̄) 更新，并可从 N(δ̄,σ) 采样最后一步得到任意多个对抗样本；再用同一模型 K 次不同随机初始化的 ANDA 组成混合高斯，得到 MultiANDA。实验为 ImageNet 1000 张、L∞、**无目标**、单代理（Inc-v3 / ResNet-50 / IncRes-v2 / VGG-19），在 7 个正常模型与 7 个防御模型上比较 10 个基线。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。原文表格里的加粗与下划线在纯文本译本中无法保留，表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [引言](introduction.md) | 1 |
| [相关工作](related-work.md) | 2 |
| [方法](method.md) | 3 |
| [实验](experiment.md) | 5 |
| [结论](conclusion.md) | 8 |
| [致谢](acknowledge.md) | 8 |
| [参考文献](reference.md) | 8 |

## 读图与读表提示

- **附录不在本 PDF**：正文五处写「in Appendix」（更详细的实验设置、完整 7 目标表、消融与开销分析），但文件只有 10 页主文。**ε、T、α、n、K 的实验取值、AUG 平移范围、基线超参全篇未给**；§3.1 的「T often =10 for non-targeted attacks」是一般陈述，不是实验设置；§4.4 只给 M=20。
- 归档的 12 张嵌入图全部是第 1 页 Fig 1 的 2 行 × 6 列示例格（上排蜂鸟、下排紫花；列依次为 x_adv/δ × VMI-FGSM、ANDA、MultiANDA）；Fig 2–4 是矢量图，未被提取，译本按图注翻译，不目测柱高或散点；表 1–2 与算法 1 在文本层。
- **表 2 的 Avg 列对 ANDA/MultiANDA 行算术不可能**：Inc-v3 源 ANDA 所示五列和 167.0，若 Avg=20.3 则七目标总和 142.1 < 167.0；ResNet-50 源 41.6×7=291.2 < 294.8；IncRes-v2 源 32.6×7=228.2 < 254.8；VGG-19 源 3.7×7=25.9 < 85.5；MultiANDA 四行中三行同样不可能。按印刷 Avg，VGG-19 源上 ANDA 3.7 / MultiANDA 7.9 远低于 TAIG 28.2，与 §4.3「in most cases 一致提升」矛盾；按所示五列均值（17.1 / 21.4）仍低于 TAIG 28.2。
- **表 1 的 Avg 口径不一致**：TIM 行 Avg 与所示四列黑盒均值差 +4.7 / −5.9 / −1.7 / +13.5 点（VGG-19 源 TIM 印 46.0，四列均值 32.5）；TIM 的白盒值 64.3*/77.0*/36.0* 远低于其他方法的 99–100%。
- **δ 的所指前后不一**：式 (2)(3) 的 δ 是一步扰动，式 (5) 的 δ 是受 ε 约束的图像扰动，而式 (6) 与算法 1 的 δ_i=∇J 是**梯度**（无界），N(δ̄,σ) 实际是梯度分布；摘要的「posterior over perturbations」把梯度分布当成了扰动分布。
- 全部表格是单次运行、无种子与方差；理论只有 3 张图 300 步的 t-SNE 目测，σ 为 d×d 必奇异且如何采样未说明；「开销相当」指向缺失的附录；§4.3 的 28.3% 对不上表 2（印刷最大为 TAIG 28.2）。
- 表 1 与表 2 同源同集、每个源只展示 5 个目标（正常模型缺 Inc-v4、ResNet-101；防御缺 Inc-v3ens4、RS）；完整 7 目标称在附录。
