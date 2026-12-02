# problems — 问题台账

整套知识库的**产出区**。价值不在写了多少页，而在于这里有多少条被证据支撑的真问题、以及它们的解决速率。

| 编号 | 问题 | 类型 | 严重度 | 状态 |
|---|---|---|---|---|
| [P-0001](/problems/P-0001-coverage-gap.md) | 方法页覆盖不足，stub 占绝大多数 | P-GAP | medium | open |
| [P-0002](/problems/P-0002-code-mapping-missing.md) | 方法页与代码实现未建立映射 | P-BROKEN | high | open |

## 准入三条

同时满足才建，缺一条就是噪声：

1. **可指认**——能指到文件、行号、数字；
2. **有证据**——引用了代码片段、论文位置或实验输出；
3. **有影响**——会让复现、结论或使用方式出错。

噪声会稀释真问题的可见度，比不记更糟。

## 类型

| 代码 | 判据 | 例子 |
|---|---|---|
| `P-CONFLICT` | 两处说法不能同时为真 | 页面写 `decay=0.5`，代码默认 `1.0` |
| `P-UNSOURCED` | 结论没有可追溯出处 | "提升明显"但没给出处 |
| `P-GAP` | 该有而没有 | 只测 CNN→CNN，没测 CNN→ViT |
| `P-STALE` | 已过时 | 链接失效、代码重构、论文更新 |
| `P-BROKEN` | 结构问题 | 断链、孤儿页、缺必填字段、编号重复 |
| `P-AMBIG` | 口径不明 | "提升 10%"没说基线和设置 |
| `P-RISK` | 复现风险 | 未固定种子、依赖未锁 |

## 字段（本库扩展）

OKF 的 `status` 只有 draft/stable/deprecated，表达不了"问题处理到哪一步"，所以本库加两个扩展键：

```yaml
problem_type: P-CONFLICT        # 上面的类型代码
problem_state: open             # open | confirmed | fixed | wontfix
severity: high                  # high | medium | low
```

OKF `status` 与 `problem_state` 的对应：

| problem_state | OKF status |
|---|---|
| open / confirmed | `draft` |
| fixed | `stable` |
| wontfix | `deprecated` |

## 严重度判据

- `high` — 会导致复现失败或结论方向性错误
- `medium` — 会让数字偏差，或让读者误用方法
- `low` — 结构或表述问题，不影响结论

## 状态流转

```
open → confirmed → fixed
              ↘ wontfix
```

- `fixed` 必须写 `resolution`，且写清**怎么验证**（跑了什么、对比了什么）。只写"已修复"视为未修复。
- `wontfix` 必须写理由，否则下一个人会重新发现同一个问题。

## 编号

`P-0001` 起递增，四位，**一次性占用不复用**。删页不回填空号——否则历史引用会指向错误的问题。
