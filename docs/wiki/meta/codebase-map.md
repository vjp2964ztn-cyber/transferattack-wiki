---
type: CodeMap
title: 代码目录与页面映射
description: 方法页的 resource 字段该指向哪个实现，以及核对状态的唯一来源。
tags: [meta, code]
resource: repo://transferattack/
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:10:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
---

# 代码目录与页面映射

这张表是"文档↔代码"核对的桥梁。方法页 `resource` 字段必须能在这里找到对应行，且该行必须已勾选。

> 本页路径基于上游 `Trustworthy-AI-Group/TransferAttack` 的常见布局，**尚未在你的实际 fork 中逐条核对**。第一次在真实仓库跑 `wiki_check.py` 时，凡报 `resource` 指向不存在的文件，就按实际目录修正本表。

## 目录职责

| 路径 | 职责 | 对应页面 |
|---|---|---|
| `transferattack/attack/__init__.py` | 攻击注册表（方法名 → 类） | 所有 `/methods/` 的入口索引 |
| `transferattack/attack/gradient_method/` | 梯度类 | `/methods/fgsm` `/methods/mi-fgsm` 等 |
| `transferattack/attack/input_transformation/` | 输入变换类 | `/methods/tim` `/methods/dim` `/methods/sim` |
| `transferattack/attack/advanced_objective/` | 目标函数类 | `/methods/aa` `/methods/cfm` `/methods/logit` |
| `transferattack/attack/generation_attack/` | 生成式 | `/methods/ttp` `/methods/m3d` `/methods/aim` |
| `transferattack/models/` | 模型加载 | `/models/*` |
| `transferattack/utils/` | 归一化、加载、指标 | `/meta/evaluation-protocol` |
| `main.py` | CLI 入口（`--attack` `--model` `--eval`） | `/meta/evaluation-protocol` |
| `defense/` | 防御模型 | 不在本库范围，见 `/scope` |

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

核完一行，勾上 ☐→☑，并把方法页 `coverage` 从 `partial` 改成 `full`。这张表没勾满，就说明 `coverage: full` 的页面一个都不可信。

## 高优先级核对：归一化

迁移攻击里最常见的"文档没问题但结果对不上"，根因几乎都在归一化：

1. 代理模型与受害模型的输入归一化（ImageNet mean/std）是否一致；
2. `main.py --input_dir` 期望 `[0,1]` 还是 `[0,255]`，float 还是 uint8；
3. 对抗样本落盘时是否反归一化，读回评估时是否又归一化了一次。

任一不一致，迁移率会静默偏低，而所有方法页的数字都跟着不可信。核对结论写进 [evaluation-protocol.md](/meta/evaluation-protocol.md)。
