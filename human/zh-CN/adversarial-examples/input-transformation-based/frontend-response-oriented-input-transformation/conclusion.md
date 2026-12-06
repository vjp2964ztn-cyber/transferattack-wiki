# 5 小结

[中文目录](index.md) · [原始 PDF 第 16 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=16)

本文从隐式集成构建与前端响应关系的视角，重新审视了基于输入变换的迁移攻击。通过将源模型分解为前端特征提取器与后端分类器，输入变换被解释为在由变换诱导的前端响应之上构建隐式集成的一种方式。这一视角阐明了变换后的视图是如何促成可迁移的对抗扰动的。

基于这一视角，我们提出 FRO，一种面向前端响应的输入变换攻击。FRO 结合局部缩放算子（Local Scaling Operator）与投影算子（Projection Operator），以生成多样但语义一致的变换视图。跨不同源模型、目标架构和防御模型的实验表明，FRO 实现了较强的迁移性与鲁棒性。前端响应关系分析进一步表明，FRO 减小了 CNN 与 ViT 前端之间的跨架构响应关系差异，支持了从前端响应视角设计输入变换的有效性。
