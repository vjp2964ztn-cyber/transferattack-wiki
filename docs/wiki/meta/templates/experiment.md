---
type: Template
title: 模板 · 实验记录
description: /experiments/ 下每次实验的结构，先写假设再跑。
tags: [template, experiment]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:22:00+08:00
status: stable
stale_after: 2028-12-02T00:00:00+08:00
---

# 模板 · 实验记录

文件名 `YYYY-MM-DD-<slug>.md`。缺任一段，本记录不允许被 `/findings/` 引用。

```yaml
---
type: Experiment
title: <一句话描述>
description: <要回答的那个问题>
tags: [experiment, <主题>]
generated:
  by: human:<你的标识>
  at: <跑完的时间>
status: draft
sources:
  - id: impl
    resource: repo://transferattack/attack/<...>.py
    title: 被检验的实现
relates_to:
  - /hypotheses/H-xxxx-xxx.md
---
```

## 目的

这次要回答**一个**问题，写成疑问句。"跑一下看看"不是目的。

## 假设

跑之前你认为答案是什么、为什么。**先写这段再跑**。顺序反了就成了事后找理由。

## 设置

| 项 | 值 |
|---|---|
| 代理模型 | |
| 受害模型 | |
| 方法 + 参数 | |
| ε / α / T | |
| 数据集与样本数 | |
| targeted / untargeted | |
| 随机种子 | |
| 代码版本 | commit sha |
| 依赖 | torch / timm 版本 |

## 复现命令

```bash
# 完整可复制粘贴，含所有参数
```

## 原始结果

指向输出目录或日志路径。不要粘大段日志。

## 结果

| 受害模型 | white-box ASR | transfer ASR | 备注 |
|---|---|---|---|
| | | | |

## 结论

只允许三选一：**假设成立 / 不成立 / 无法判断**。不要写"有一定效果"。

与已有 `/findings/` 冲突时**不要改那条结论**，在这里说明冲突并记一条 `Problem`。

## 遗留问题

没解决的、下一步该测的。需要落账的写成 `Problem`。
