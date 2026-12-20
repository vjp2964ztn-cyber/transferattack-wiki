# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=1)

深度神经网络对对抗样本的脆弱性已引起学界的极大关注。构造对抗样本常用三类方法：优化标准目标函数、利用注意力图、平滑决策面。通过将这三类方法紧密整合，本文提出一种新的简单算法——基于积分梯度的可迁移攻击（Transferable Attack based on Integrated Gradients, TAIG），它能为黑盒攻击找到高迁移性的对抗样本。与以往使用多个计算项或与其他方法组合的方法不同，TAIG 把这三类方法整合进单一一个项。本文研究了 TAIG 的两个版本，分别在直线路径和随机分段线性路径上计算积分梯度。两个版本都具备强迁移性，且能与已有方法无缝协同。实验结果表明，TAIG 优于当前最先进的方法。¹

> 译注¹：原文脚注为「代码将发布于 https://github.com/yihuang2016/TAIG」。
