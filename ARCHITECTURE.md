# 架构

`wiki/` 是 bundle 根目录，首页声明 `okf_version: "0.2"`。全局 `index.md` 按领域列出论文 `type`，直达各方向的论文清单和思考索引。方向与论文的索引继续导航到下一层，`log.md` 按日期倒序记录变更。[OKF 0.2 规范](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md)

```text
wiki/
├── index.md
├── log.md
├── glossary.md
├── template/                        公共模板
├── schema/                          方向配置与共用校验规则
├── scripts/                         投喂、思考、索引与校验入口
├── paper-reading.md                 公共阅读与引用约定
└── adversarial-examples/
    ├── index.md
    ├── glossary.md
    ├── thoughts/                    跨方向思考与评测资料
    │   ├── notes/
    │   ├── hypotheses/
    │   ├── problems/
    │   └── template/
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
        │       ├── extraction.json
        │       ├── <章节名>.md
        │       └── assets/
        └── thoughts/
```

每个子方向使用这套内部结构。`wiki/schema/catalog.yaml` 登记领域、方向、显示名和范围，也是首页论文类型导航的来源。论文目录表达主要研究方向，原文只登记一次。Model-related 侧重单个模型及其性质，Ensemble-based 侧重多模型组合。跨方向的评测协议和研究笔记放在领域的 `thoughts/`。

脚本按所在位置定位 `wiki/` 和共用 schema。操作手册中的命令以仓库根目录为起点。[操作手册](AGENTS.md)

## 模板与论文

模板也是 OKF 概念，带有 `type: Template`、目标类型 `for_type`、初始 `defaults` 和正文提纲。论文模板的 `for_type` 填子方向名称。公共论文提纲用 `for_type: direction` 标记待填写的方向。个人思考和研究记录可用公共模板，方向模板优先。

每篇论文用标题的连字符形式建目录。章名依次为 `abstract`、`introduction`、`related-work`、`method`、`experiment`、`acknowledge`、`conclusion`、`reference`、`appendix`。按原文创建实际存在的章节，致谢和附录可省略。每个章节用 `section` 标明章名，`type` 填子方向名称，`resource` 指向同目录的 PDF，可附 `#page=N`。来源写入 `sources`，论文标题写入 `paper_title`，供索引展示。

`wiki/scripts/paper_pdf.py` 按标题和页行位置切分 PDF 的文本层，并提取嵌入图或渲染指定裁切区域。`wiki.py ingest` 和 `wiki.py extract` 写入章节原文、图表及 `extraction.json`。清单记录 PDF SHA-256、章节范围、图表来源和所用参数。原文件保留公式、跨栏排版和图表布局。

每篇论文的 `assets/` 保存生成的图表和附加材料。章节用相对路径引用图片，附件索引随论文索引更新。

## 中文译本

`human/zh-CN/<领域>/<子方向>/<论文 slug>/` 保存供人阅读的简体中文译本，由投喂论文时的 LLM 根据 PDF 和英文抽取章节生成。译本按原文章节提供 Markdown 和索引，链接复用归档 PDF 与原图。投喂和重抽脚本输出 `wiki.py translation-prompt` 命令，将仓库内的提示词与该论文的文件路径一起交给当前会话。[公共论文模板](wiki/template/paper.md#中文译本) · [中文译本目录](human/zh-CN/index.md)

OKF bundle 和 agent 检索的范围为 `wiki/`。`human/zh-CN/` 位于 bundle 之外，其导航入口设在 README。独立的 `translation_check.py` 核对译本的章节覆盖与链接。

## 个人思考

子方向的 `thoughts/` 保存用户和 agent 的个人思考。跨方向内容在领域的 `thoughts/` 按笔记、假设与待核问题归档，对应提纲存于该目录的 `template/`。页面用 `related` 关联论文章节，用 `generated.by` 记录生成者。

## 关联检索

`related` 是本库的 OKF frontmatter 扩展。它列出可继续检索的章节、个人思考和研究假设。条目可以是从 bundle 根出发的 `/路径/页面.md` 或相对当前页的路径。每篇论文的所有章节都须能沿 `related` 互相到达。

```yaml
related:
  - experiment.md
  - /adversarial-examples/thoughts/notes/dim-confound.md
```

## 校验层

| 层 | 检查对象 |
|---|---|
| `okf` | 可解析的 YAML frontmatter、非空 `type`、保留索引和日期日志。OKF 中的来源、生成和核验字段可选。 |
| `schema` | 检查 frontmatter、各类型必填字段、Markdown 章节、方向布局、论文重复登记及索引同步。[页面 JSON Schema](wiki/schema/entities.yaml) |
| `links` | 正文、引用式 Markdown 链接、图片、`resource`、`sources[].resource` 和 `related`。本地路径须在 bundle 内且可解析，`related` 须指向其他概念页，Markdown 锚点须存在。脚注须同时有正文定义和相应来源 ID。外部 HTTP(S) 链接检查格式。 |

每个子方向的 `schema.yaml` 约束该方向的章节页。独立的 `wiki_check.py` 从归档 PDF 重跑解析，核对原文区块、章节起始页及图片内容，同时检查章节间的可达性。

推荐用相对 Markdown 链接，方便直接在 GitHub 浏览。以 `/` 开头时按 OKF 从 bundle 根解析。外部链接和本地路径都可作来源。格式检查独立于本库的实体和链接要求。
