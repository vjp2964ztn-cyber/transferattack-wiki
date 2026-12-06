# 附录

[中文目录](index.md) · [原始 PDF 第 12 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=12)

在本附录中，我们首先提供把 BSR 与 DIM、TIM、Admix 及 PAM 集成的更多结果，这些对抗样本在另外三个模型上构造，即 Inc-v4、IncRes-v2 与 Res-101。随后我们提供使用不同方法的更多图像热图比较。

## 6.1. 关于组合输入变换的更多评估

我们提供在另外三个模型，即 Inc-v4、IncRes-v2 与 Res-101 上，把 BSR 与 DIM、TIM、Admix 及 PAM 集成所生成对抗样本的攻击结果。如表 5–7 所示，在这三个模型上生成对抗样本时，BSR 能显著提升各种基于输入变换的攻击的迁移性。Zhang 等人 [55] 已证明 PAM-TI-DIM 的组合取得了最先进的迁移性。然而，它在对抗训练模型上的性能仍相对较弱。我们提出的 BSR-SI-DI-TIM 以至少 6.4% 的幅度持续超过 PAM-TI-DIM。如此出色的性能提升进一步验证了所提出的 BSR 在提升对抗迁移性方面的高有效性。

> **译注（方法名写法）**：原文此处写 `BSR-SI-DI-TIM`，而表 5–7 与正文其他位置写 `BSR-SI-TI-DIM`。译文照原文分别保留两种写法，未统一。

[原始 PDF 第 13 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=13)

| Attack（攻击） | Inc-v3 | IncRes-v2 | Res-101 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens |
|---|---|---|---|---|---|---|
| BSR-DIM | 96.8↑24.8 | 94.1↑30.3 | 87.8↑30.4 | 59.7↑37.1 | 53.6↑32.5 | 37.6↑11.7 |
| BSR-TIM | 93.8↑34.7 | 91.7↑42.7 | 84.6↑42.7 | 69.4↑42.6 | 63.4↑40.5 | 51.1↑34.5 |
| BSR-SIM | 99.0↑18.6 | 97.9↑24.5 | 95.2↑25.8 | 86.7↑38.1 | 85.2↑40.0 | 70.2↑40.6 |
| BSR-Admix | 99.1↑10.1 | 98.5↑13.2 | 97.0↑18.0 | 88.0↑32.5 | 86.0↑34.3 | 74.0↑41.7 |
| BSR-PAM | 99.2↑12.5 | 98.2↑16.6 | 96.2↑20.3 | 87.2↑31.8 | 81.4↑30.9 | 62.8↑29.6 |
| Admix-TI-DIM | 91.0 | 88.6 | 83.2 | 76.0 | 74.7 | 64.3 |
| PAM-TI-DIM | 91.5 | 88.5 | 83.5 | 77.1 | 73.2 | 62.1 |
| BSR-TI-DIM | 91.2 | 88.5 | 83.5 | 77.1 | 73.2 | 62.1 |
| BSR-SI-TI-DIM | 98.1 | 96.2 | 94.7 | 90.1 | 89.0 | 80.0 |

**表 5.** 在单模型设定下、使用与 BSR 组合的各种输入变换时，在七个模型上的攻击成功率（%）。对抗样本在 Inc-v4 上构造。↑ 表示与 BSR 组合时攻击成功率的提升量。

| Attack（攻击） | Inc-v3 | Inc-v4 | Res-101 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens |
|---|---|---|---|---|---|---|
| BSR-DIM | 95.1↑24.8 | 95.0↑30.3 | 91.5↑33.5 | 71.7↑41.3 | 65.4↑41.9 | 54.8↑37.9 |
| BSR-TIM | 93.4↑31.2 | 93.2↑37.6 | 89.1↑38.8 | 80.3↑47.9 | 75.9↑48.4 | 70.0↑47.4 |
| BSR-SIM | 98.5↑12.6 | 98.4↑18.4 | 97.4↑21.3 | 92.5↑36.3 | 89.5↑40.4 | 81.9↑39.4 |
| BSR-Admix | 99.1↑8.3 | 99.3↑13.0 | 98.1↑15.9 | 93.7↑30.1 | 92.1↑35.5 | 87.3↑37.9 |
| BSR-PAM | 99.3↑10.7 | 99.2↑12.9 | 98.5↑16.9 | 94.2↑28.2 | 91.2↑32.9 | 83.3↑32.3 |
| Admix-TI-DIM | 90.9 | 89.5 | 86.5 | 81.7 | 77.7 | 76.4 |
| PAM-TI-DIM | 92.2 | 90.5 | 86.9 | 84.2 | 80.9 | 78.4 |
| BSR-TI-DIM | 94.5 | 93.6 | 90.6 | 81.0 | 77.5 | 72.9 |
| BSR-SI-TI-DIM | 98.6 | 98.1 | 96.3 | 95.4 | 94.0 | 91.7 |

**表 6.** 在单模型设定下、使用与 BSR 组合的各种输入变换时，在七个模型上的攻击成功率（%）。对抗样本在 IncRes-v2 上构造。↑ 表示与 BSR 组合时攻击成功率的提升量。

| Attack（攻击） | Inc-v3 | Inc-v4 | IncRes-v2 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens |
|---|---|---|---|---|---|---|
| BSR-DIM | 97.7↑21.7 | 96.6↑28.2 | 97.1↑26.8 | 82.7↑48.0 | 75.8↑44.0 | 59.7↑40.1 |
| BSR-TIM | 96.7↑36.8 | 95.6↑43.4 | 94.9↑43.0 | 86.6↑52.2 | 83.4↑52.2 | 75.3↑51.6 |
| BSR-SIM | 98.8↑20.3 | 98.3↑25.8 | 98.1↑26.9 | 91.5↑46.7 | 89.1↑49.0 | 75.8↑48.5 |
| BSR-Admix | 99.6↑15.1 | 99.2↑19.0 | 99.4↑18.7 | 94.2↑42.6 | 92.5↑47.8 | 82.4↑52.5 |
| BSR-PAM | 98.7↑21.3 | 97.2↑23.3 | 97.7↑22.0 | 90.0↑38.8 | 86.8↑40.3 | 70.3↑38.1 |
| Admix-TI-DIM | 89.5 | 85.6 | 87.5 | 80.4 | 75.2 | 67.5 |
| PAM-TI-DIM | 85.8 | 83.2 | 84.9 | 81.1 | 76.1 | 66.9 |
| BSR-TI-DIM | 97.3 | 95.1 | 95.6 | 88.3 | 85.4 | 76.1 |
| BSR-SI-TI-DIM | 97.4 | 97.0 | 96.6 | 94.8 | 93.2 | 89.1 |

**表 7.** 在单模型设定下、使用与 BSR 组合的各种输入变换时，在七个模型上的攻击成功率（%）。对抗样本在 Res-101 上构造。↑ 表示与 BSR 组合时攻击成功率的提升量。

> **译注（列数）**：表 5–7 的图注均说「七个模型」，但表体各只有六列，因为对抗样本分别构造于 Inc-v4、IncRes-v2 与 Res-101，对应的一列未列出。原文如此。

## 6.2. 关于注意力热图的可视化

为进一步支持我们的动机，我们在图 5 中可视化更多采样良性图像在源模型 Inc-v4 与目标模型 Inc-v3 上的注意力热图。我们可以观察到，由 BSR 在源模型上构造的对抗样本的注意力热图，比其它攻击的结果与目标模型上的热图更相似。这些结果验证了我们的动机：我们提出的方法能消除各种模型之间注意力热图的方差，这有利于生成更可迁移的对抗样本。

[原始 PDF 第 14 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=14)

> 图 5 在原 PDF 第 14 页由 56 张嵌入图像拼成（原文提取为 page-14-image-01.png 至 page-14-image-56.png），未被抽取为单张整图。文本层可确认的标注为：四组「Source: Inc-v3 / Target: Inc-v4」，以及图例 Raw Image、DIM、TIM、SIM、Admix、PAM、BSR。下方按提取顺序列出全部嵌入图像；本环境无 PDF 渲染工具，未能核对各面板与各嵌入图像的对应关系。

**图 5.** 由各种输入变换方法在源模型 Inc-v3 [36] 与目标模型 Inc-v4 [35] 上构造的对抗样本的注意力热图 [28] 可视化。

![page-14-image-01.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-01.png)
![page-14-image-02.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-02.png)
![page-14-image-03.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-03.png)
![page-14-image-04.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-04.png)
![page-14-image-05.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-05.png)
![page-14-image-06.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-06.png)
![page-14-image-07.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-07.png)
![page-14-image-08.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-08.png)
![page-14-image-09.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-09.png)
![page-14-image-10.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-10.png)
![page-14-image-11.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-11.png)
![page-14-image-12.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-12.png)
![page-14-image-13.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-13.png)
![page-14-image-14.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-14.png)
![page-14-image-15.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-15.png)
![page-14-image-16.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-16.png)
![page-14-image-17.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-17.png)
![page-14-image-18.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-18.png)
![page-14-image-19.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-19.png)
![page-14-image-20.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-20.png)
![page-14-image-21.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-21.png)
![page-14-image-22.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-22.png)
![page-14-image-23.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-23.png)
![page-14-image-24.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-24.png)
![page-14-image-25.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-25.png)
![page-14-image-26.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-26.png)
![page-14-image-27.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-27.png)
![page-14-image-28.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-28.png)
![page-14-image-29.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-29.png)
![page-14-image-30.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-30.png)
![page-14-image-31.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-31.png)
![page-14-image-32.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-32.png)
![page-14-image-33.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-33.png)
![page-14-image-34.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-34.png)
![page-14-image-35.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-35.png)
![page-14-image-36.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-36.png)
![page-14-image-37.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-37.png)
![page-14-image-38.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-38.png)
![page-14-image-39.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-39.png)
![page-14-image-40.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-40.png)
![page-14-image-41.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-41.png)
![page-14-image-42.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-42.png)
![page-14-image-43.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-43.png)
![page-14-image-44.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-44.png)
![page-14-image-45.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-45.png)
![page-14-image-46.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-46.png)
![page-14-image-47.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-47.png)
![page-14-image-48.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-48.png)
![page-14-image-49.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-49.png)
![page-14-image-50.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-50.png)
![page-14-image-51.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-51.png)
![page-14-image-52.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-52.png)
![page-14-image-53.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-53.png)
![page-14-image-54.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-54.png)
![page-14-image-55.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-55.png)
![page-14-image-56.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-14-image-56.png)
