# 推理与系统性能课程迁移计划

目标：加入可在仓库和 Pages 完整阅读的两门课程，保留课表、阅读、导学、作业流程、技术案例和源码；不发布个人档案、私人对话、实际设备身份及内部资料。

结构：`inference/` 与 `system-performance/` 提供独立入口；`courses/materials/` 保存共用 Markdown、示例代码和经过整理的技术附件；`courses/manifest.json` 明确允许发布的文件。构建器只从清单读取，生成无脚本也能阅读的 HTML，并保留 Markdown 下载。

- [x] 整理两课当前课表、全部已存在的教学资料、历史课表与技术案例；个人进度和访谈改为通用规则或留在原记录。
- [x] 增加课程内容清单与维护规则。设备日志只保留必要的技术输出摘录，注明经过编辑；不复制模型、SDK、二进制或未核验附件。
- [x] 为发布器增加内容范围与链接转换的行为测试，再实现 Markdown 页面生成；接入现有 Pages 构建。
- [x] 增加课程首页、总导航、README 与公开阅读入口。
- [x] 检查课表编号/日期、Markdown/HTML 链接、完整清单与隐私边界；运行 Rust 示例及现有构建检查，移动端/桌面验证无脚本阅读。
- [x] 形成可提交的公开课程范围；提交、推送与 Pages 状态按 GitHub 实际结果核实。

验证命令：`.venv/bin/python -m unittest discover -s scripts/tests -v`；`.venv/bin/python scripts/build_pages.py`；`.venv/bin/python scripts/check_courses.py`；`.venv/bin/python scripts/check_wikis.py`。示例从 `courses/materials/` 运行 `cargo run --offline --locked --manifest-path projects/inference-engine/Cargo.toml` 及 `--example w03_dot`、`--example w04_matvec`。

不修改既有 FPGA、英语、WLAN 或 Wiki 源正文。公开技术案例不等于任何读者已经完成作业，网站不自动提交学习记录。

验证记录：46 个公开源文件（29 Markdown、17 源码/技术摘录）；两课完整编号、连续日期、每周字段及 33 页本地链接检查通过。三份 Rust 示例在主机离线构建运行，输出与案例一致；不代表重新进行 Android/HTP 实机验证。W04 历史实现的空权重边界问题仍如实保留。

完整站点构建、6 项单元检查、两个 Wiki 的内容/链接检查通过。390/1280 宽度、有/无 JavaScript，各访问 8 个课程页面；正文、可展开代码、课表锚点、Markdown 原文、键盘跳转和页面横向边界均通过，已查看两种宽度截图。发布清单拒绝越界路径和符号链接，重建移除旧输出的行为已验证。

原样技术补丁中的单空格上下文行属于 unified diff 格式，保留；其余新增文件通过空白检查。
