# objective — 目标函数与损失设计

这一类的增益常与 baseline 的损失实现细节耦合。记录时优先写清「它把哪一项换成了哪一项」，否则复现时最早出问题的就是这里。

<!-- auto:dir -->
**问的问题**：优化什么

**进**：改的是损失、logit 组合、特征距离或扰动约束；同一套梯度更新可直接套用。

**不进**：加了新模型结构（→ model）；目标是生成器训练（→ generation）

| 论文 | 年份 | coverage | 一句话 |
|---|---|---|---|
| — | | | 暂无 |

**本方向对应的方法页**：[AA](/methods/aa.md) · [PoTrip](/methods/potrip.md) · [Logit / Logit-Margin](/methods/logit.md) · [CFM](/methods/cfm.md) · [FFT](/methods/fft.md)
<!-- auto:dir:end -->
