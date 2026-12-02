# templates — 页面模板

新建页面时先复制这里的对应模板。模板本身是 `type: Template` 的概念文档，不参与覆盖率统计。

| 模板 | 用于 | 目录 |
|---|---|---|
| [method.md](/meta/templates/method.md) | 攻击方法 | `/methods/` |
| [model.md](/meta/templates/model.md) | 代理 / 受害模型 | `/models/` |
| [paper.md](/meta/templates/paper.md) | 读过的论文 | `/papers/<方向>/` |
| [reflection.md](/meta/templates/reflection.md) | 感悟与判断 | `/notes/` |
| [hypothesis.md](/meta/templates/hypothesis.md) | 可检验猜想 | `/hypotheses/` |
| [experiment.md](/meta/templates/experiment.md) | 单次实验 | `/experiments/` |

## 为什么模板也要进 bundle

因为"这一页写完没有"不该靠感觉判断。模板规定了固定段落，`wiki_check.py` 就能数段落、数空字段，把没写完的页面标出来。模板是机械检查的依据。

模板里凡是 `<...>` 的位置都是待填，不是占位文案——复制后必须全部替换掉。
