---
type: CodeMap
title: 代码目录与页面映射
description: 查找 TransferAttack 的候选实现位置及其核对状态，包括入口、方法目录和评测依赖。
tags: [meta, code]
implementation_hint: transferattack/
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:10:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
---

# 代码目录与页面映射

这张表记录原知识库中待核实的实现路径。核实后，在相关论文章节或思考记录中引用实现链接。

> 本页路径基于上游 `Trustworthy-AI-Group/TransferAttack` 的常见布局，**尚未在你的实际 fork 中逐条核对**。按实际目录和提交核对每条路径，再更新本表。

## 目录职责

| 路径 | 职责 | 对应页面 |
|---|---|---|
| `transferattack/attack/__init__.py` | 攻击注册表（方法名 → 类） | 领域索引 |
| `transferattack/attack/gradient_method/` | 梯度类 | [Gradient-based](../gradient-based/index.md) |
| `transferattack/attack/input_transformation/` | 输入变换类 | [Input transformation-based](../input-transformation-based/index.md) |
| `transferattack/attack/advanced_objective/` | 目标函数类 | [Advanced objective](../advanced-objective/index.md) |
| `transferattack/attack/generation_attack/` | 生成式 | [Generation-based](../generation-based/index.md) |
| `transferattack/models/` | 模型加载 | [Model-related](../model-related/index.md) |
| `transferattack/utils/` | 归一化、加载、指标 | [评测协议](evaluation-protocol.md) |
| `main.py` | CLI 入口（`--attack` `--model` `--eval`） | [评测协议](evaluation-protocol.md) |

## 方法 → 实现（核对状态）

| 方法 | 预期路径 | 已核对 |
|---|---|---|
| FGSM | `transferattack/attack/gradient_method/fgsm.py` | ☐ |
| I-FGSM | `transferattack/attack/gradient_method/i_fgsm.py` | ☐ |
| MI-FGSM | `transferattack/attack/gradient_method/mi_fgsm.py` | ☐ |
| NI-FGSM | `transferattack/attack/gradient_method/ni_fgsm.py` | ☐ |
| VMI-FGSM | `transferattack/attack/gradient_method/vmi_fgsm.py` | ☐ |
| TIM | `transferattack/attack/input_transformation/tim.py` | ☐ |
| DIM | `transferattack/attack/input_transformation/dim.py` | ☐ |
| AA | `transferattack/attack/advanced_objective/aa.py` | ☐ |
| CFM | `transferattack/attack/advanced_objective/cfm.py` | ☐ |
| TTP | `transferattack/attack/generation_attack/ttp.py` | ☐ |

核实后勾选对应行，并记录核对过的版本或提交。

## 高优先级核对：归一化

迁移攻击里最常见的"文档没问题但结果对不上"，根因几乎都在归一化：

1. 代理模型与受害模型的输入归一化（ImageNet mean/std）是否一致；
2. `main.py --input_dir` 期望 `[0,1]` 还是 `[0,255]`，float 还是 uint8；
3. 对抗样本落盘时是否反归一化，读回评估时是否又归一化了一次。

任一不一致，迁移率会静默偏低，应核查相关评测的设置。核对结论写进 [evaluation-protocol.md](evaluation-protocol.md)。
