---
type: Model
title: ResNet-50
description: CNN，迁移攻击里的默认代理模型，几乎所有方法页的基线数字都以它为代理。
resource: repo://transferattack/models/
tags: [cnn, surrogate, victim]
coverage: partial
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:36:00+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:36:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
sources:
  - id: he2015
    resource: https://arxiv.org/abs/1512.03385
    title: Deep Residual Learning for Image Recognition
    author: He et al.
    last_modified: 2015-12-10T00:00:00+00:00
  - id: impl
    resource: repo://transferattack/models/
    title: 模型加载实现
    author: Trustworthy-AI-Group
---

# ResNet-50

## 一句话

CNN，迁移攻击里**默认的代理模型**——`main.py` 的示例命令都用它[^impl]。

## 架构与关键性质

- 残差连接 + BatchNorm + 3×3 卷积堆叠，步长卷积与 maxpool 交替降采样[^he2015]。
- 感受野随深度线性增长，具备一定平移等变性但**不严格**（stride 与 padding 破坏严格等变）。
- 迁移攻击里的意义：CNN 受害模型的代表，也是与 ViT 对比时的锚点。

## 输入预处理

| 项 | 值 | 源码位置 |
|---|---|---|
| resize | 224×224（是否先 resize 到 256 再中心裁剪待核） | 待核对 |
| crop | 待核对 | 待核对 |
| mean / std | ImageNet: [0.485,0.456,0.406] / [0.229,0.224,0.225] | 待核对 |
| 输入范围 | 归一化后送入，不在 [0,1] | 待核对 |

**这一栏任一数字错，本库所有迁移率都会系统性偏移，且不会报错。** 跑通第一次实验后必须回来填实。

## 在评测中的用法

`main.py --model=resnet50`。权重来自 torchvision 预训练还是仓库自带 checkpoint，决定了结果能否与论文对齐——待核对。

## 已知问题

- 作为代理时对 ViT 系迁移率普遍偏低，这是结构差异导致的，不代表方法失效。
- 与 ResNet-101 / ResNeXt-50 的迁移率显著高于跨架构迁移，所以"只测 CNN→CNN"会高估方法效果。

[^he2015]: He et al., CVPR 2016（arXiv 2015）。
[^impl]: 加载路径与权重来源需在 `transferattack/models/` 下确认。
