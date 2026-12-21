# 5 结论

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/paper.pdf#page=8)

本文提出前向传播精修（FPR），以在视觉 Transformer（ViT）上生成高迁移性的对抗样本。FPR 是首个完全在前向传播阶段精修 ViT 代理模型的工作。具体而言，FPR 由两部分构成：注意力图多样化（AMD）与动量 token 嵌入（MTE）。AMD 使注意力图多样化，并隐式地造成梯度消失，以提升迁移性；MTE 累积历史的 token 嵌入以稳定当前嵌入，从而获得更准确的更新。FPR 的优越性得到实验结果与理论分析两方面的支持。
