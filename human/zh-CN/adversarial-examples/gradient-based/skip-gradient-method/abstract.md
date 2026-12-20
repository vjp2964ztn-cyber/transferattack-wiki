# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/skip-gradient-method/paper.pdf#page=1)

跳连（skip connection）是当前最先进的深度神经网络（DNN）如 ResNet、WideResNet、DenseNet 和 ResNeXt 的关键组成部分。尽管它们在构建更深、更强大的 DNN 方面取得了巨大成功，我们在本文中发现了跳连一个令人惊讶的安全弱点：使用跳连可以让高迁移性的对抗样本更容易被生成。具体而言，在类 ResNet（带跳连）的神经网络中，梯度可以经由跳连或残差模块反向传播。我们发现，依据一个衰减因子让梯度更多地来自跳连而非残差模块，能够构造出具有高迁移性的对抗样本。我们的方法称为跳梯度方法（Skip Gradient Method, SGM）。我们对当前最先进的 DNN 进行了全面的迁移攻击，包括 ResNet、DenseNet、Inception、Inception-ResNet、Squeeze-and-Excitation 网络（SENet）以及经过鲁棒训练的 DNN。我们表明，在梯度流上应用 SGM 能在几乎所有情形下大幅提升所构造攻击的迁移性。此外，SGM 可以很容易地与现有黑盒攻击技术结合，相对当前最先进的迁移性方法取得显著提升。我们的发现不仅激发了对 DNN 架构脆弱性的新研究，也给安全 DNN 架构的设计提出了新的挑战。
