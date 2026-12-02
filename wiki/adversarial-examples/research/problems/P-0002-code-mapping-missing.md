---
type: Problem
title: 方法页的 resource 字段未在真实仓库中核对，文档↔代码核查链路是断的
description: codebase-map 的映射表全部未勾选，resource 路径按上游常见布局推断，未验证。
tags: [code-anchor, automation]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:54:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
sources:
  - id: map
    resource: ../codebase-map.md
    title: 代码目录与页面映射
  - id: code
    resource: ../codebase-map.md
    implementation_hint: transferattack/attack/
    title: 攻击实现目录
problem_type: P-BROKEN
problem_state: open
severity: high
related:
  - /adversarial-examples/research/codebase-map.md
  - /adversarial-examples/research/hypotheses/H-0001-dim-confound.md
---

# P-0002 方法 ↔ 代码映射缺失

## 现象

`/meta/codebase-map.md` 的「方法 → 实现」表全部为未勾选。方法页的 `resource` 字段按上游仓库常见布局推断填写，**没有在本仓库实际目录树中验证过**[^map]。

## 影响

这条优先级最高，因为它阻断了整个自动化链路：

- agent 巡检的核心动作是"打开 `resource` 指向的实现，比对默认参数与文档"。路径错了，动作直接失败。
- 失败后 agent 会退化为"按描述回答"，输出看起来正常但不可追溯——比明确报错更危险。
- `wiki_check.py` 的 resource 校验会全部失败，产生大量告警噪声，掩盖真问题。
- 连带影响 [H-0001](../hypotheses/H-0001-dim-confound.md)：验证命令里的 `--attack` 注册名不确定，四条命令一条都跑不通。

## 证据

`/meta/codebase-map.md` 核对状态列全为未勾选；未运行过真实目录校验[^code]。

## 建议处理

1. 在真实的 TransferAttack 仓库根目录跑 `python3 scripts/wiki_check.py`。
2. 逐条修 `resource` 指向不存在的页面，同时把 codebase-map 对应行勾上。
3. 顺手核对 `transferattack/attack/__init__.py` 的方法名注册表，确认页面里的方法名与 `--attack` 接受的字符串**完全一致**（大小写、连字符、下划线都可能不同）。
4. 某方法若在仓库中确实没有实现，删掉 `resource` 字段并记一条 `P-STALE`，不要留着错路径。

## 关闭条件

codebase-map 的映射表全部勾选，且 `wiki_check.py` 的 resource 校验 0 告警。

## 进展

目录重组将未核实的代码路径记为 `implementation_hint`。逐条核验仍待完成。
2026-12-02 建立本条，未开始。

[^map]: 见该页「方法 → 实现（核对状态）」表。
[^code]: 目录结构未经 `ls` 验证。
