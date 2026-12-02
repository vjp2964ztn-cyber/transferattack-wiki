# meta — 规则与工具

本目录是对知识库自己的描述，不是攻击知识。agent 读完 `index.md` 之后应该先来这一层，再进正题。

| 文件 | 内容 | 什么时候读 |
|---|---|---|
| [conventions.md](/meta/conventions.md) | OKF v0.2 落地约定：字段、type 词表、引用、信任等级 | 写任何页面前 |
| [codebase-map.md](/meta/codebase-map.md) | 代码目录 ↔ wiki 页面映射，核对状态的唯一来源 | 核对 `resource` 字段时 |
| [evaluation-protocol.md](/meta/evaluation-protocol.md) | 数据集、指标口径、复现最低要求 | 写实验记录或引用数字前 |
| [templates/](/meta/templates/index.md) | 各类页面的模板 | 新建页面前 |

## 为什么规则也算知识

因为规则是 agent 唯一能"自己检查自己"的依据。没有 `conventions.md`，agent 只能凭语感判断一个页面写完没有；有了它，`wiki_check.py` 就能机械判定，agent 只需要处理机器判不了的那部分。

规则页用 `status: stable`，但同样有 `stale_after`——规则也会过时，尤其是当 OKF 发布新版本时。
