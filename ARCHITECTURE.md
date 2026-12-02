# 架构

`wiki/` 是 [OKF 0.2](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md) bundle 根目录。首页声明 `okf_version: "0.2"`。每一层的 `index.md` 用 Markdown 链接和一句话描述披露下一级内容，`log.md` 按日期倒序记录变更。

```text
wiki/
├── index.md
├── log.md
├── glossary.md
├── template/                        公共模板
├── paper-reading.md                 公共阅读与引用约定
└── adversarial-examples/
    ├── glossary.md
    ├── research/                    跨方向的协议、笔记、假设和问题
    ├── gradient-based/
    ├── input-transformation-based/
    ├── advanced-objective/
    ├── model-related/
    ├── ensemble-based/
    └── generation-based/
        ├── index.md
        ├── glossary.md
        ├── schema.yaml
        ├── template/
        ├── papers/
        │   └── <论文标题>/
        │       ├── index.md
        │       ├── paper.pdf
        │       ├── <章节名>.md
        │       └── assets/
        └── thoughts/
```

每个子方向使用这套内部结构。`schema/catalog.yaml` 登记领域、方向、显示名和范围。论文目录表达主要研究方向，原文只登记一次。Model-related 侧重单个模型及其性质，Ensemble-based 侧重多模型组合。跨方向的评测协议和研究笔记放在领域的 `research/`。

仓库根目录的 `schema/` 存放方向配置和共用校验规则。`scripts/` 提供投喂、创建思考页、刷新索引和校验的入口。[操作手册](AGENTS.md)

## 模板与论文

模板也是 OKF 概念，带有 `type: Template`、目标类型 `for_type`、初始 `defaults` 和正文提纲。论文模板的 `for_type` 填子方向名称。公共论文提纲用 `for_type: direction` 标记待填写的方向。个人思考和研究记录可用公共模板，方向模板优先。

每篇论文用标题的连字符形式建目录。章名依次为 `abstract`、`introduction`、`related-work`、`method`、`experiment`、`acknowledge`、`conclusion`、`reference`、`appendix`。按原文创建实际存在的章节，致谢和附录可省略。每个章节用 `section` 标明章名，`type` 填子方向名称，`resource` 指向同目录的 PDF，可附 `#page=N`。来源写入 `sources`，论文标题写入 `paper_title`，供索引展示。

每篇论文的 `assets/` 保存原图、图表和补充文件。章节用相对路径引用附件，附件索引随论文索引更新。

子方向的 `thoughts/` 保存用户和 agent 的个人思考。页面用 `related` 关联论文章节，用 `generated.by` 记录生成者。

## 关联检索

`related` 是本库的 OKF frontmatter 扩展。它列出可继续检索的章节、个人思考和研究假设。条目可以是从 bundle 根出发的 `/路径/页面.md` 或相对当前页的路径。每篇论文的所有章节都须能沿 `related` 互相到达。

```yaml
related:
  - experiment.md
  - /adversarial-examples/research/notes/dim-confound.md
```

## 校验层

| 层 | 检查对象 |
|---|---|
| `okf` | 可解析的 YAML frontmatter、非空 `type`、保留索引和日期日志。OKF 中的来源、生成和核验字段可选。 |
| `schema` | 按 [页面 JSON Schema](schema/entities.yaml) 检查 frontmatter、各类型必填字段和 Markdown 章节，并检查方向布局、论文重复登记及索引同步。 |
| `links` | 正文、引用式 Markdown 链接、图片、`resource`、`sources[].resource` 和 `related`。本地路径须在 bundle 内且可解析，`related` 须指向其他概念页，Markdown 锚点须存在。脚注须同时有正文定义和相应来源 ID。外部 HTTP(S) 链接检查格式。 |

每个子方向的 `schema.yaml` 约束该方向的章节页。论文投喂和全库巡检都执行共用规则和方向规则，并检查原始 PDF、页码范围、章节命名与章节间的可达性。

推荐用相对 Markdown 链接，方便直接在 GitHub 浏览。以 `/` 开头时按 OKF 从 bundle 根解析。外部链接和本地路径都可作来源。格式检查独立于本库的实体和链接要求。
