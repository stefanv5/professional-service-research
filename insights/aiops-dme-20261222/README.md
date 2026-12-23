# 存储 AIOps 专业服务报告 · 构建材料目录

主报告：`../storage-aiops-dme-professional-services-report.html`

保留此目录用于后续修订、证据复核与重构建构建：

- `*.part.html` + `build.py`：主报告分章节源文件与构建脚本。
- `chartdata.part.html` / `chartlib.part.html`：市场图表的配置与内联渲染代码。
- `archdata.part.html`：六大领域参考架构图数据。
- `competitor-originals/`：友商 AIOps 专业服务原文、清单（README/MANIFEST/00-INDEX）与 QA 报告。
- `source-notes/`：本报告引用的本地调研底稿、市场检索底稿、DME Data Sheet、原调研文档副本。
- `rebuild-20261223/`：第 1–3 轮多 subagent 研究、1+1 审稿与合成记录（r1/r2/r3）。
- `artifact.html`：Artifact 版本（本地保留）。
- `_tools/aggregate_originals.py`：友商原文清单聚合脚本。

重构建：在此目录运行 `python build.py`，输出到 `../storage-aiops-dme-professional-services-report.html`。

清理记录：历史旧版本目录（`storage-aiops-20261211`、`aiops-20261220`、`aiops-independent-20261219` 等）与旧根目录版本文件已按用户授权删除；被引用的本地底稿已迁入 `source-notes/`，报告内引用路径已同步更新。
