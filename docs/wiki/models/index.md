# models — 代理模型与受害模型

归一化四项（resize / crop / mean-std / 输入范围）是本库最容易被忽略又最致命的一栏。任一错，所有引用该模型的数字都会系统性偏移，且不报错。

| 模型 | 架构 | 常见角色 | coverage | 页面 |
|---|---|---|---|---|
| ResNet-50 | CNN | 默认代理 | partial | [resnet50.md](/models/resnet50.md) |
| ViT-B/16 | Transformer | 受害 | stub | [vit-b16.md](/models/vit-b16.md) |
| Swin-B | Transformer | 受害 | stub | [swin-b.md](/models/swin-b.md) |
| PiT / Visformer | Transformer | 受害 | stub | [pit.md](/models/pit.md) |

## 为什么 CNN→ViT 要单列

跨架构迁移率显著低于同族迁移。只测 CNN→CNN 会把方法效果**系统性高估**，所以本库把受害模型按族分列，避免"平均迁移率"掩盖结构差异。

三个 Transformer 模型放在一起不是偷懒——它们的 patch 切分方式不同（ViT 固定 16×16、Swin 分层窗口、PiT 池化），对 TIM 这类依赖平移不变性的方法表现差异很大，正好可以做对照。
