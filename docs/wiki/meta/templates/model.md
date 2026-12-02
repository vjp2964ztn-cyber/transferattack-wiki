---
type: Template
title: 模板 · 模型页
description: /models/ 下模型页的结构，重点是输入预处理四项。
tags: [template, model]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:21:00+08:00
status: stable
stale_after: 2028-12-02T00:00:00+08:00
---

# 模板 · 模型页

复制到 `/models/<name>.md`。

```yaml
---
type: Model
title: <模型名>
description: <架构类型 + 在迁移攻击里的角色>
resource: repo://transferattack/models/<文件>.py
tags: [cnn, surrogate, victim]
coverage: partial
generated:
  by: human:<你的标识>
  at: <ISO8601>
status: draft
stale_after: <6 个月后>
sources:
  - id: <架构论文>
    resource: <arXiv URL>
    title: <论文名>
    author: <作者>
---
```

## 一句话

哪类架构，以及在迁移攻击里通常当代理还是当受害。

## 架构与关键性质

哪些结构性质决定了它的迁移行为：感受野与平移等变性、是否切 patch、归一化层类型。

## 输入预处理

| 项 | 值 | 源码位置 |
|---|---|---|
| resize | | |
| crop | | |
| mean / std | | |
| 输入范围 | | |

**这一栏必须核到代码**。四项里任一错，本库所有引用该模型的数字都会系统性偏移，而且不会报错。

## 在评测中的用法

`main.py --model=<name>` 的字符串、加载哪份权重（原始 / 对抗训练 / 仓库自带 checkpoint）。

## 已知问题

权重来源不明、预处理与论文不符、与其他模型的尺度不匹配。
