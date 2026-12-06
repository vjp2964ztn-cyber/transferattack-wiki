# 5. 结论

[中文目录](index.md) · [原始 PDF 第 9 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/paper.pdf#page=9)

在本文中，我们提出了一种黑盒特征攻击方法。在基于迁移的攻击中，我们根据源模型定义图像的白盒特征与黑盒特征。具体而言，通过破坏图像的白盒特征并提取模型的中间层特征图，得到拟合图像。随后，针对不同拟合程度的拟合图像求出拟合梯度。基于所得到的拟合梯度与特征图构造损失函数，以引导攻击更好地破坏图像的黑盒特征。大量实验表明，我们提出的方法生成的对抗样本具有更高的迁移性。因此，我们的方法可用于评估模型的鲁棒性。

## CRediT 作者贡献声明（CRediT authorship contribution statement）

Maoyuan Wang：概念化、方法、软件、撰写——初稿、撰写——审阅与编辑。Jinwei Wang：概念化、数据管理、形式分析、方法、监督、经费获取。Bin Ma：监督、验证、可视化、撰写——审阅与编辑。Xiangyang Luo：经费获取、调查、项目管理、资源、撰写——审阅与编辑。

[原始 PDF 第 10 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/paper.pdf#page=10)

## 利益冲突声明（Declaration of competing interest）

作者声明以下财务利益或个人关系可能被视为潜在的利益冲突：Jinwei Wang 报告获得南京信息工程大学的资助。

## 数据可用性（Data availability）

数据可应要求提供。
