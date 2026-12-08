# 推理与系统性能课程

入口：[推理引擎](../inference/index.html)、[系统性能](../system-performance/index.html)、[完整材料目录](materials/README.md)。所有已整理教学正文、历史课表、代码与技术摘录保存在 `materials/`，网页构建时转换 Markdown 并提供原文下载。参考教材仍前往原作者链接，不复制受限全文。

`manifest.json` 逐项列出可发布材料；发布器拒绝目录穿越、符号链接、缓存/本地目录及超过 10 MiB 的文件。`materials/local/` 是本地原件、个人进度和模型/SDK 的存放区，已加入忽略；只有经检查的技术材料才能提交 Git。

在仓库根运行：

```bash
.venv/bin/python scripts/build_pages.py
.venv/bin/python -m unittest discover -s scripts/tests -v
.venv/bin/python scripts/check_courses.py
.venv/bin/python scripts/check_wikis.py
```

页面不依赖 JavaScript。长表格和代码可在各自区域横向滚动。课程源码的运行目录为 `courses/materials/`，详见 [Rust 工程](materials/projects/inference-engine/README.md)。
