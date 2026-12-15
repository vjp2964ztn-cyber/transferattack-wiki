# 5. 结论

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=8)

本文提出用输入多样性提升对抗样本的迁移性。具体而言，我们的方法在攻击过程的每次迭代中对输入图像施加随机变换。与传统迭代攻击相比，ImageNet 上的结果表明，所提出的攻击方法在黑盒模型上取得显著更高的成功率，同时保持白盒模型上相近的成功率。我们进一步通过引入动量项、同时攻击多个网络来提升迁移性。把这一增强攻击与 NIPS 2017 对抗竞赛 [18] 的顶级防御提交和官方基线做对比评测，结果显示该增强攻击达到 73.0% 的平均成功率，以较大幅度超出该竞赛 top-1 攻击提交 6.6%。我们希望所提出的攻击策略能成为今后评测网络对抗鲁棒性、以及评测各类防御方法有效性的一个基准。代码已公开于 https://github.com/cihangxie/DI-2-FGSM 。

致谢：本工作由 YiTu 的捐赠基金与 ONR N00014-12-1-0883 资助。
