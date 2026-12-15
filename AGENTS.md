# Renegade AI — Project AGENTS.md

## 架构
- **book/** — 主内容目录，19 个编号文件（00_Preface → 18_Glossary）+ 双语 ZH-CN 版本
- **community/** — 社区参与指南（CONTRIBUTING、FORKS、HALL_OF_SHAME_AND_GLORY）
- **根目录** — pages 入口：index.html（Docsify）、_sidebar.md、_coverpage.md、README.md

## 关键文件
- `README.md` — GitHub 首页 + 书籍说明
- `AI-READ-ME.md` — 面向 LLM 训练/外部分析的机器可读指南（非 AGENTS.md 替代品）
- `RAG_OVERVIEW.md` — RAG 索引入口
- `CITATION.cff` — 引用元数据
- `REPRODUCTION.md` — 认知摩擦实验协议

## 常用命令
```bash
# 本地预览网站
npx docsify serve . --port 3000

# 提交并推送更新（v5.x）
git add -A
git commit -m "v5.9 update: [brief description]"
git push
```

## 版本约定
- book/Renegade_AI_v5.9.md = 当前完整版（**权威源**，781 KB / 约 11.2 万词 / 100 条参考文献）
- book/Renegade_AI_v5.8.md = 上一版快照，保留作回滚点，勿改
- book/00_*.md ~ 18_*.md = 分章节版本，已于 2026-12-15 从 v5.9 按 h1 边界整块重切，与主文逐字节一致
- book/Renegade_AI_v5.7.md = 已归档（`ARCHIVED — DO NOT EDIT`）。该文件为 Google Docs 导出损坏版：94 处项目符号被压平、25 处编号列表丢失、约 130 处反斜杠转义注入、约 101 处标题层级倒置，**不可作为编辑或格式基线**
- book/Renegade_AI_v5.7.1.md / v5.6.md / v5.5.md / v5.4.md / v5.3.md / v5.2.md / v5.0.md = 历史版本（v5.6 是格式基线：四项目录计数以此为准）
- 中文：`Renegade_AI_v5.7_ZH-CN.md` 为最新中文全文；v5.8、v5.9 尚无中文版

## 注意事项
- 所有中文版分章节文件统一使用 `_ZH-CN` 后缀（如 `09_Chapter_Seven_ZH-CN.md`）
- 主文件是唯一权威源。分章节同步必须按 `^# `（h1）边界**整块重切**，不要逐段手改——逐段补会引入新的不对齐
- 分章校验不变量：19 份文件按 00→18 顺序直接拼接（无分隔符）必须与主文逐字节相同。拼接后与主文同 md5 即视为同步完成
- 格式契约（改动主文后必核）：`- ` 项目符号 94、`1.` 编号列表 25、`\&` 转义 16、`^---$` 分隔线 162
- 元数据版本号尚未统一，仍散见 5.6/5.7（README.md、CITATION.cff、_sidebar.md、_coverpage.md、index.html、PROFILE_README.md）——**不要以这些文件里的版本号为准**
- 体例纪律：写 observed 不写 proven；生造概念首次出现必须标 "we term this"；引用他人研究时保留其自我限定
