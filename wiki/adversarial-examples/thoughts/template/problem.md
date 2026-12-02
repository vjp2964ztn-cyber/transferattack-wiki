---
type: Template
title: 跨方向待核问题模板
description: 用可定位的证据记录影响解释或使用的问题，并说明如何关闭。
for_type: Problem
defaults:
  status: draft
  tags: [verification]
---

# 跨方向待核问题模板

将页面放在同级的 `problems/`，使用尚未分配的 `P-0000-<slug>.md` 编号。以下类别和严重度为示例，按证据选择。状态为 `fixed` 时，补充 `resolution` 说明处理和核验方式。

```yaml
type: Problem
title: 需要核对的问题
description: 可定位的问题及其影响
problem_type: P-GAP
problem_state: open
severity: medium
status: draft
```

## 现象

给出问题出现在何处，记录页码、字段、代码位置或数字。

## 影响

说明哪些判断、比较或复现步骤会受影响。

## 证据

链接相关页面与原始材料，注明证据所在位置。

## 关闭条件

说明要完成什么核对，以及怎样判定问题已解决。
