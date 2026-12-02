---
type: Template
title: 模板 · 假设
description: /hypotheses/ 下可检验猜想的结构：必须写清怎么验证、什么结果算不成立。
tags: [template, hypothesis]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:20:00+08:00
status: stable
stale_after: 2028-12-02T00:00:00+08:00
---

# 模板 · 假设

从 `/notes/` 里「什么会推翻它」写得出来的感悟升级而来。名字 `H-0001-<slug>.md`，编号一次性占用，不复用。

```yaml
---
type: Hypothesis
title: <一句话猜想>
description: <同上>
tags: [hypothesis, <主题>]
generated:
  by: human:<你的标识>
  at: <提出时间>
status: draft
stale_after: <1 年后>
sources:
  - id: <支撑它的论文或笔记>
    resource: </papers/xxx.md>
relates_to:
  - /notes/<来源感悟>.md
---
```

## 猜想

写成可判定的命题。包含三要素：**条件 + 预期结果 + 对比对象**。

> 在代理 ResNet-50、T=10、ε=16/255 下，若关掉 MI-FGSM 的动量项而保留 L1 归一化，迁移到 ViT-B/16 的 ASR 下降不超过 2 个百分点。

| 要素 | 值 |
|---|---|
| 条件 | |
| 预期 | |
| 对比 | |

## 为什么可能是真的

来自哪条感悟、哪个论文表、哪个代码细节。不用长篇，但要有具体指向。

## 怎么验证

必须可执行。写清命令、改哪个文件、跑几组。验证不了就不要立这条假设——「以后有机会看看」不是假设。

```bash
# 可复制执行的命令
```

## 判定标准

| 结果 | 结论 |
|---|---|
| <数值范围> | 成立 |
| <数值范围> | 不成立 |
| 其他 | 无法判断，需补设置 |

**「无法判断」这一档必须存在**。没有它，任何结果都会被解释成支持猜想。

## 状态

`待验证` / `验证中` / `成立` / `不成立` / `已搁置`

成立或不成之后：
- 成立 → 在 `/findings/` 建一条结论，回链本页，本页 `status: deprecated`（历史记录，不再活跃）
- 不成立 → 本页 `status: deprecated`，正文追加一段"实测结果与预期不符，原因是……"
- 需要更多数据 → 记一条 `/problems/` 的 `P-GAP`
