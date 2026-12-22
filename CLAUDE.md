# Renegade AI — Project CLAUDE.md

> 本文件是 `AGENTS.md` 的入口指针。**项目规则以 `AGENTS.md` 为唯一权威**；两者若冲突，以 `AGENTS.md` 为准。

## 最短必要事实

- **权威正文**：`book/Renegade_AI_v5.9.md`（784,450 B / 约 11.75 万词 / 107 条参考文献）。唯一可编辑的正文源。
- **当前公开版本是 v5.9**：2026-12-22 存入 Zenodo，record `25525120`，版本 DOI `10.5281/zenodo.25525120`（concept DOI `10.5281/zenodo.18723061` 始终指向最新版本）。对外讲「v5.9 改了什么」仍以 **v5.6** 为基线——5.7 / 5.7.1 / 5.8 从未入 Zenodo，读者手上没有那两个文本。
- **回滚点**：`book/drafts/Renegade_AI_v5.8.md`（仓库内草稿快照，未在 Zenodo 发布；冻结，勿改）。
- **归档**：`book/drafts/Renegade_AI_v5.7.md`（未发布的损坏草稿，Google Docs 导出，顶部已标 `ARCHIVED — DO NOT EDIT`，不可作格式基线）。
- **分章节**：`book/00_Preface.md` … `book/18_Glossary.md` 共 19 份，按 `^# ` 整块切自正文。校验不变量：19 份按序直接拼接（无分隔符）须与正文同 md5。
- **中文层**：`book/Renegade_AI_v5.9_ZH-CN.md` 为最新中文全文（652,139 B / 18.2 万汉字；本地排版 235 页 PDF，未入库）；5.8 无中译。19 份 `_ZH-CN.md` 分章统一单下划线命名。
- **网页入口**：`index.html`（Docsify）+ `_sidebar.md` + `_coverpage.md`；另有 `landing.html`（展示页）、`reader.html`（单页阅读器，`mdUrl` 指向当前版本正文）。

## 常用命令

```bash
npx docsify serve . --port 3000      # 本地预览

git add -A
git commit -m "v5.9 update: [简述]"
git push
```

## 硬约束

- 改正文后必核格式契约：`- ` 项目符号 94、数字编号列表 25、`\&` 转义 16、`^---$` 分隔线 162。
- 分章节同步只许按 h1 整块重切，不要逐段手改——逐段补会引入新的不对齐。
- 体例纪律：写 observed 不写 proven；生造概念首次出现标 "we term this"；引用他人研究保留其自我限定。
- DOI 两条：版本 DOI `10.5281/zenodo.25525120`（钉死 v5.9）、concept DOI `10.5281/zenodo.18723061`（始终指向最新版本）。引用具体版本用版本 DOI。

完整细节（关键文件、版本谱系、注意事项）见 `AGENTS.md`。
