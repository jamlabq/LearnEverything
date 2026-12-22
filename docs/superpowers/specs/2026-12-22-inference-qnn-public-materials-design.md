# 推理课程桥接与 QNN 示例公开材料设计

## 目标

把推理课程中“从乘加到选词”的概念桥接和 Qualcomm QAIRT/QNN 示例的来源链整理成一条连续、可公开阅读的 LearnEverything 学习路径，并保留可运行的 Rust 小例子。

## 范围

公开内容按以下顺序组织：

1. 两层网络、ReLU、候选 logits、softmax、argmax、embedding 查表和停止条件；
2. 从 `matvec` 到计算图，说明输入、固定权重、中间张量和算子依赖；
3. 阅读 QAIRT 里的 `qnn_model_float.cpp`，跟踪 `Conv2d → Relu → output` 的构图主线；
4. 说明原始模型、转换器、`model.cpp/model.bin`、模型库生成器、`.so`、`qnn-net-run` 和 HTP backend 的关系；
5. 说明哪些结果需要真实设备、匹配 SDK 或 profiling 证据，避免把工具启动成功当成 HTP 执行证明。

公开材料不包含 SDK、模型或厂商二进制，不包含个人学习进度、个人成绩、设备唯一标识、私人路径和未经编辑的运行日志。命令中的 SDK 路径使用占位符或公开的相对路径说明。

## 文件设计

- `courses/materials/reading/推理引擎课程/从乘加到选词.md`
  - 保留两课结构和固定数值例子；明确 logits、词编号、softmax、embedding 与停止条件的区别。
- `courses/materials/projects/inference-engine/examples/next_word.rs`
  - 提供与讲义一致的可运行示例，覆盖两层计算、四项候选打分、稳定 softmax、argmax、查表生成和终止条件。
- `courses/materials/reading/推理引擎课程/作业/W10.md`
  - 保留计算图与 HTP 工具分工导学，并链接独立的 QAIRT/QNN 来源链材料。
- `courses/materials/reading/推理引擎课程/QAIRT-QNN-模型来源与生成链.md`
  - 新增公开技术材料，解释官方示例文件、模型转换、模型库生成和 `qnn-net-run` 执行关系；只描述可由公开 SDK 文档和示例核对的内容。
- `courses/materials/reading/推理引擎课程/阅读路线.md`
  - 将桥接课、QNN 构图阅读和生成链阅读按先后顺序连接，给出停止位置。
- `courses/materials/README.md`、`inference/index.html`、`courses/manifest.json`
  - 更新公开导航和发布白名单，使新增材料能被课程导出和网站入口访问。
- `courses/materials/projects/inference-engine/README.md`
  - 保留示例运行命令和验证范围说明。

## 内容边界

课程只解释“如何读懂并核对 example”。本次不新增 Rust FFI 实现，不声称任何设备已经完成 HTP 运行，不把 `libminimal.so` 的未知来源写成官方事实，也不把公开示例的存在写成读者已经掌握。

## 验证

修改后从仓库根目录执行：

```bash
python3 scripts/build_courses.py
python3 scripts/check_courses.py
python3 scripts/check_wikis.py
cargo test --manifest-path courses/materials/projects/inference-engine/Cargo.toml --example next_word
cargo run --manifest-path courses/materials/projects/inference-engine/Cargo.toml --example next_word
```

同时检查：

- `git diff --check` 无空白错误；
- `courses/manifest.json` 包含所有新增公开文件；
- 生成的 HTML 能从 `inference/index.html` 和材料目录进入；
- 公开文件中没有私人路径、设备标识、个人进度或 SDK/模型二进制。

## 提交

先检查现有工作区修改均属于本次公开课程整理，再创建一个说明桥接课和 QNN 示例学习路径的提交，推送当前 `main` 分支到已有 `origin`。推送前保留构建和检查命令的实际输出。
