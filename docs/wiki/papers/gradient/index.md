# gradient — 梯度与更新规则

这一目录的论文是 `/methods/` 里梯度类方法页的出处：方法页写「做了什么」，这里写「论文凭什么这么做、哪一步没站住」。

<!-- auto:dir -->
**问的问题**：梯度怎么算、迭代方向怎么定

**进**：方法的核心改动发生在反向传播之后、施加扰动之前。去掉它的输入变换和目标函数，方法本身仍成立。

**不进**：只是在输入上加变换（→ transform）；只换损失（→ objective）

| 论文 | 年份 | coverage | 一句话 |
|---|---|---|---|
| [Boosting Adversarial Attacks with Momentum（MI-FGSM）](/papers/gradient/boosting-adversarial-attacks-with-momentum.md) | 2018 | stub | 用动量累积梯度并做 L1 归一化，把迭代攻击的迁移率提上去；本文的增益主要来自"稳定方向"而非"更强白盒"。 |

**本方向对应的方法页**：[FGSM](/methods/fgsm.md) · [I-FGSM (BIM)](/methods/i-fgsm.md) · [MI-FGSM](/methods/mi-fgsm.md) · [NI-FGSM](/methods/ni-fgsm.md) · [VMI-FGSM](/methods/vmi-fgsm.md) · [VNI-FGSM](/methods/vni-fgsm.md) · [EMI-FGSM](/methods/emi-fgsm.md) · [AI-FGTM](/methods/ai-fgtm.md) · [GRA](/methods/gra.md) · [GNP](/methods/gnp.md) · [MIG](/methods/mig.md) · [FGSRA](/methods/fgsra.md) · [ANDA](/methods/anda.md) · [MEF](/methods/mef.md)
<!-- auto:dir:end -->
