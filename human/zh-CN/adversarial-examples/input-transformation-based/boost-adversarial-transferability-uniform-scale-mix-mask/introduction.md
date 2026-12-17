# 1. 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=1)

深度神经网络（DNN）在计算机视觉任务中取得了显著成功。然而近期研究揭示，向图像添加人眼不可察觉的扰动即可欺骗这些模型[7]，带来严重的安全隐患。例如，这类攻击可能危及自动驾驶中的人身安全[21]，或给人脸识别系统造成问题[24]。一个令人担忧的现象是：为欺骗某个模型而构造的对抗样本，也能欺骗其它模型——即使它们具有不同的架构与参数。对抗样本的这种迁移性引起了广泛关注。攻击者无需掌握目标模型的细节即可利用这一性质，构成黑盒攻击。虽然这些对抗样本生成方法最初是为白盒攻击（攻击者完全掌握目标模型）提出的，但它们仍会过拟合源模型。当把这些对抗样本用于攻击其它黑盒模型时，迁移性就很弱。

![图 1：源图像以及由 DIM[35]、TIM[4]、SIM[16]、SIT[33]、Admix[31] 和我们提出的 US-MM 生成的对抗样本的热力图集合。红色区域对模型预测具有重要意义。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-01-image-01.png)

![图 1（续）：各攻击热力图对照。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-01-image-02.png)

![图 1（续）：各攻击热力图对照。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-01-image-03.png)

![图 1（续）：各攻击热力图对照。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-01-image-04.png)

![图 1（续）：各攻击热力图对照。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-01-image-05.png)

![图 1（续）：各攻击热力图对照。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-01-image-06.png)

![图 1（续）：各攻击热力图对照。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-01-image-07.png)

![图 1（续）：各攻击热力图对照。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-01-image-08.png)

为在黑盒设定下提升对抗迁移性，已有多种方法被提出。基于优化器的方法[3, 6, 14, 16, 22, 30]通过优化搜索路径与目标点来提升迁移性。基于中间层的方法[5, 11, 34, 37, 39]试图减小特定模型的影响：它们精心设计损失函数，拉大对抗样本在中间层的特征距离，以提升泛化性。集成模型方法[3, 15, 17, 36]利用多个网络的泛化能力，同时攻击多个网络并最大化各模型损失之和。基于输入变换的方法则尝试引入经过变换的图像（例如尺度变换）来构造对抗样本。现有工作表明，加入来自这些变换图像的额外信息可以增强对抗迁移性[18, 38]，这类方法在计算性能与攻击有效性上取得了领先地位。

然而，在当前最先进的基于变换的攻击中，人们很少关注变换因子的重要性。这些因子在对抗样本生成中起关键作用，极大影响相应方法的效果。例如，表现最好的方法之一——尺度不变方法（Scale-Invariant Method, SIM）[16]——用指数尺度把不同层级尺度的特征融入目标图像。虽然该策略已被证明能提升对抗迁移性，但当尺度数量增加时，使用多个尺度会限制其效果。因此 SIM 需要仔细选择尺度不变因子才能达到最优性能。最新的模型 Admix[31] 利用 mixup 策略，引入其它类别图像的信息来进一步提升迁移性。然而该 mixup 策略受限于线性方式：它只是无适应性地弱弱地叠加信息。此外，这种线性混合还可能破坏源图像的部分像素区域，导致对抗样本的迁移性受限。

为解决这些问题，我们提出一种新颖而灵活的攻击方法——均匀尺度与混合掩码方法（Uniform Scale and Mix Mask Method, US-MM）。US 组件通过在区间内均匀采样尺度值，克服了 SIM 的局限；MM 组件用混合掩码做乘法而非加法，改进了 mixup 策略。每个组件都能直接提升对抗样本的迁移性，二者结合可进一步增强性能。此外，US-MM 的两个部分都能单独集成到其它攻击方法中，以获得更强的效果。

我们的贡献总结如下：

- 提出一种名为均匀尺度方法（Uniform Scale Method, US）的新方法：在考虑扰动上下界的同时，在区间内均匀采样尺度值。这一方法能有效解决尺度副本数量过大带来的问题。
- 提出一种新的非线性 mixup 策略，即混合掩码方法（Mix Mask Method, MM）：把混合图像融入掩码。该方法能有效增强信息叠加，并克服源图像区域被破坏的问题。
- 通过消融实验验证 US 与 MM 两种方法的有效性。结果表明，两种方法各自都能显著提升对抗样本的迁移性；我们还考察了超参数对性能的影响。
- 在基准数据集 ImageNet 上，用 5 个当前最优基线进行对比实验。结果表明，所提出的 US-MM 方法相比基线取得显著更高的迁移攻击成功率。在最优设置下，US-MM 相比表现最佳的基线方法平均提升 7.3%。
