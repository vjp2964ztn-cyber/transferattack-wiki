# 背景

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/ensemble-based/papers/ghost-networks/paper.pdf#page=2)

本节介绍两种基于迭代的方法：迭代快速梯度符号法（Iterative Fast Gradient Sign Method, I-FGSM）（Kurakin, Goodfellow, and Bengio 2017a）与动量 I-FGSM（Momentum I-FGSM, MI-FGSM）（Dong et al. 2018）。

I-FGSM 由 Kurakin 等人（Kurakin, Goodfellow, and Bengio 2017a）提出，通过下式学习对抗样本 I^adv：

I^adv_0 = I,
I^adv_{n+1} = Clip^ε_I{ I^adv_n + α sign( ∇_I L(I^adv_n, y_true; θ) ) },  (1)

其中 L 是参数为 θ 的网络的损失函数。Clip^ε_I 是裁剪函数，确保生成的对抗样本位于原图 I（真实标签 y_true）的 ε 球内。n 为迭代次数，α 为步长。

MI-FGSM 由 Dong 等人（Dong et al. 2018）提出，把动量项引入攻击过程以稳定更新方向并跳出较差的局部极大值。在第 n 次迭代，累积梯度 g_{n+1} 计算为：

g_{n+1} = µ · g_n + ∇_I L(I^adv_n, y_true; θ) / ‖∇_I L(I^adv_n, y_true; θ)‖₁,  (2)

其中 µ 是动量项的衰减因子。随后用累积梯度 g_{n+1} 的符号生成对抗样本：

I^adv_{n+1} = Clip^ε_I{ I^adv_n + α sign(g_{n+1}) }。  (3)

**译注**：本章标题原文为「Backgrounds」，不是「Related Work」；内容只回顾 I-FGSM 与 MI-FGSM 两种基础迭代攻击，没有独立的相关工作综述。式 (1)–(3) 的公式排版按 PDF 第 2 页重排。
