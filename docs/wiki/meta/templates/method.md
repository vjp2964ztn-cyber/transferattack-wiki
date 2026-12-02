---
type: Template
title: 模板 · 攻击方法页
description: /methods/ 下每个方法页的固定六段与 frontmatter 示例。
tags: [template, method]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:15:00+08:00
status: stable
stale_after: 2028-12-02T00:00:00+08:00
---

# 模板 · 攻击方法页

复制到 `/methods/<slug>.md`，改 `type` 之外全部字段。六段都要写，「已知失效场景」和「与相邻方法的差异」写不出就先 `coverage: stub`。

```yaml
---
type: AttackMethod
title: <方法名>
description: <一句话：相对基线改了什么。不要复述摘要>
resource: repo://transferattack/attack/<子目录>/<文件>.py
tags: [gradient-based, <特征>]
coverage: partial
generated:
  by: human:<你的标识>
  at: <ISO8601 带时区>
status: draft
stale_after: <6 个月后>
sources:
  - id: <第一作者+年份>
    resource: <arXiv URL 或 DOI>
    title: <论文全名>
    author: <作者>
    last_modified: <出版日期>
  - id: impl
    resource: repo://transferattack/attack/<子目录>/<文件>.py
    title: 实现
---
```

## 一句话

用一句话说清它相对基线**改了什么**。写不出这句，说明还没读懂。

## 做法

更新公式 + 每个符号对应代码里的哪个变量。公式和变量对不上，是这一页最大的坑。

## 关键参数

| 参数 | 论文值 | 代码默认值 | 影响 |
|---|---|---|---|
| ε | | | |
| α | | | |
| T | | | |

两列分开填。不一致本身就是一条 `Problem`。

## 迁移性证据

每条写全口径：`迁移率 X%（代理 → 受害，ε，T，数据集，targeted/untargeted）`，并挂脚注到 `sources` 的 id。

| 代理 → 受害 | 本方法 | 基线 | Δ | 出处 |
|---|---|---|---|---|
| | | | | |

没出处的数字不要填，记一条 `Problem`。

## 已知失效场景

什么情况下不成立、收益消失、代价超过收益。这节决定这个方法能不能被安全使用。

## 与相邻方法的差异

和最容易混淆的那个比，差在哪、什么时候选谁。
