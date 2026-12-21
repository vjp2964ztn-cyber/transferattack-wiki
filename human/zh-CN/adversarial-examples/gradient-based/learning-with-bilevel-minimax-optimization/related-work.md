# 1.1 贡献 与 2 相关工作

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=3)

## 1.1 贡献

为弥合上述空白，我们把上述层级依赖形式化为一个统一的双层极小极大优化框架，将迁移攻击的三元交互纳入一个有数学原理的表述。BMAT（Bilevel-Minimax Adversarial Transfer）把迁移攻击表述为一个带极小极大的双层问题：内层极小极大联合适配扰动与代理的 soft weights（一次反向传播），以浮现出鲁棒、可迁移的梯度；外层则使用一种避免展开的共轭梯度超梯度来学习 IP。在算法上，我们设计了定制的自下而上求解器，其中 Soft Weight Modulator（SWM）对扰动与代理软权重执行单步联合更新，Implicit Gradient Approximator（IGA）利用隐式反馈细化 IP，而不引入嵌套梯度计算的开销。在理论上，我们分析了正则化 BMAT 求解器的联合优化动态，给出其稳定性与下降行为的洞见。图 1 表明 BMAT 在分类与分割任务上一致地提升跨攻击者的对抗样本迁移性。主要贡献总结如下：

- **表述（Formulation）**。BMAT 把迁移攻击纳入统一的双层极小极大框架，显式耦合初始化、扰动与代理，从而实现层级化的动态协调。
- **算法（Algorithm）**。我们的自下而上求解器编排一个 SWM 用于跨架构泛化、一个 IGA 用于自适应初始化引导，实现高效的轨迹播种与热启动的快速迁移。
- **分析（Analysis）**。我们对正则化双层极小极大求解器给出面向稳定性的分析，刻画这些耦合变量的联合优化动态。
- **实验（Experiments）**。跨 30 余个受害模型、2 项任务（分类与分割）的评测表明，BMAT 一致地改善架构内与跨架构的迁移性。

## 2 相关工作

### 输入与梯度层面的迁移攻击

大多数迁移攻击在固定代理上操作，通过在迭代中重塑梯度和/或变换输入来提升迁移性 [25,40,60]。基于动量的方法（如 MI [12]、NI [41]、VMI [73]）通过累积或重加权历史梯度来稳定轨迹。与此同时，输入变换技术（包括 DI [80]、TI [13]、SI [41]、Admix [74]）通过随机缩放、填充、平移或补丁混合注入多样性以减轻过拟合 [84]。目标层面的设计进一步编码架构或任务先验，例如分类中的 SGM [77] 与 Ghost [39] [7,27,61,79]，以及稠密预测中的 SegPGD [26] 或 CosPGD [1]。近期工作如 RAP [63] 通过重复的显式最大化鼓励更平坦的损失地形，但仍停留在单层极小极大框架内。

**小结**。尽管这些攻击有很强的实证表现，它们仍把代理与初始化当作固定的设计选择，只以单层方式优化扰动，缺乏对「扰动为何以及如何跨模型迁移」的原理性表述。

### 代理集成与适配

另一条互补的线索通过集成或自适应建模来操纵代理侧。基于集成的攻击聚合多个架构的梯度以减少模型偏差 [6,37]，动态重加权进一步稳定多模型信号 [3]。除集成之外，GFCS [54] 利用共图像采样，欠训练代理使损失地形平坦化 [56]，DRA [91] 对扰动分布做正则化，FAUG [71] 增广代理特征。元学习策略 [17,85] 学习跨模型更新规则，但通常依赖代理集成或定制的训练管线。BETAK [51] 引入集成引导的初始化学习，但仍缺乏统一的优化表述。

**小结**。尽管这些方法强调代理是关键组件，代理适配通常与扰动生成和初始化解耦，或者以大规模集成的高代价实现。

### 对抗鲁棒性中的双层优化

双层优化 [45,47,48,57] 为层级化学习提供了原理性框架 [18,23,33]。一条重要线索把对抗训练重述为双层问题：内层问题最小化扰动数据上的损失，外层问题更新模型参数以获得鲁棒性，从而得到更稳定高效的训练方案 [16,21,46,87]。除对抗训练外，双层表述也被用于调节鲁棒性相关的超参数 [55] 与自适应攻击预算 [38]。

**定位**。与之相比，据我们所知，我们的工作是最早把双层极小极大表述系统应用于基于迁移的黑盒攻击的工作之一，在一个优化方案中显式耦合三个变量，而不是把它们当作固定或独立的组件。

![图 2：BMAT 流程示意](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-46.png)

**图 2**：BMAT 流程。左：双层极小极大表述，展示三个变量之间的三元耦合交互。上：BMAT 的整体数据流与监督信号。中：SWM 展示内层对扰动与代理软权重的单遍联合更新，以获得跨架构梯度。右：IGA 展示使用 Fletcher-Reeves 共轭计算 IP 的超梯度。

**译注**：图 2 在原 PDF 中由第 4 页的多个嵌入位图拼成，这里选用其中最大的 `page-04-image-46.png`；拼版顺序在文本层已丢失，完整图须对照 PDF 第 4 页。

<!-- 归档图片索引 -->

<details>
<summary>本章归档图片（43 张，含提取碎片；原图按 PDF 顺序编号）</summary>

![page-04-image-01.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-01.png)
![page-04-image-105.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-105.png)
![page-04-image-106.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-106.png)
![page-04-image-108.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-108.png)
![page-04-image-109.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-109.png)
![page-04-image-114.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-114.png)
![page-04-image-13.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-13.png)
![page-04-image-22.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-22.png)
![page-04-image-24.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-24.png)
![page-04-image-26.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-26.png)
![page-04-image-27.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-27.png)
![page-04-image-29.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-29.png)
![page-04-image-32.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-32.png)
![page-04-image-33.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-33.png)
![page-04-image-34.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-34.png)
![page-04-image-35.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-35.png)
![page-04-image-37.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-37.png)
![page-04-image-39.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-39.png)
![page-04-image-40.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-40.png)
![page-04-image-41.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-41.png)
![page-04-image-42.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-42.png)
![page-04-image-43.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-43.png)
![page-04-image-46.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-46.png)
![page-04-image-47.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-47.png)
![page-04-image-48.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-48.png)
![page-04-image-59.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-59.png)
![page-04-image-65.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-65.png)
![page-04-image-66.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-66.png)
![page-04-image-67.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-67.png)
![page-04-image-68.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-68.png)
![page-04-image-70.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-70.png)
![page-04-image-73.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-73.png)
![page-04-image-74.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-74.png)
![page-04-image-78.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-78.png)
![page-04-image-79.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-79.png)
![page-04-image-82.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-82.png)
![page-04-image-83.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-83.png)
![page-04-image-84.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-84.png)
![page-04-image-85.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-85.png)
![page-04-image-86.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-86.png)
![page-04-image-87.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-87.png)
![page-04-image-95.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-95.png)
![page-04-image-99.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-04-image-99.png)

</details>
