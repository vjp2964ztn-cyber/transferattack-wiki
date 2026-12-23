# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=1)

对抗样本的可迁移性与鲁棒性是黑盒对抗攻击中两个实用且重要的性质。本文从网络层级的视角探索同时提升二者的有效机制：一个典型网络可按层级划分为输出阶段、中间阶段与输入阶段。由于源模型在输出阶段过度特化，我们几乎无法在该阶段提升对抗扰动的可迁移性与鲁棒性。因此，本文聚焦中间阶段与输入阶段，提出可迁移且鲁棒的对抗扰动生成（transferable and robust adversarial perturbation generation，TRAP）方法。具体而言，我们在中间阶段提出动态引导机制（dynamically guided mechanism），持续为扰动生成计算准确的方向引导；在输入阶段，不同于现有方法采用的单形式变换增广，我们利用多形式仿射变换增广进一步丰富输入多样性，提升对抗扰动的鲁棒性与可迁移性。大量实验表明，所提 TRAP 取得了可观的迁移性，并对特定干扰具备较高鲁棒性。
