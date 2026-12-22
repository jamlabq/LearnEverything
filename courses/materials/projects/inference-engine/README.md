# 推理课程的长期代码工程

这里固定保存本课程新写的Rust程序，以及后续CUDA、WGSL、C/C++接入代码。当前可运行的是 W02 两项评分技术案例，包名沿用原工程的 `w02`。来源与复跑结果见 [W02 技术案例](../../reading/推理引擎课程/作业/W02.md)。W03 点积示例可用 `cargo run --manifest-path projects/inference-engine/Cargo.toml --example w03_dot` 运行。[W03 技术案例](../../reading/推理引擎课程/作业/W03.md)

在课程材料根目录运行 `cargo run --manifest-path projects/inference-engine/Cargo.toml --example w04_matvec` 可查看矩阵向量乘法的正常输出和三种错误返回。[W04 技术案例](../../reading/推理引擎课程/作业/W04.md)

运行 `cargo run --manifest-path projects/inference-engine/Cargo.toml --example next_word` 可查看从两层网络到四项词表逐步生成的完整数值链。该示例同时包含 `cargo test --manifest-path projects/inference-engine/Cargo.toml --example next_word` 所覆盖的形状错误、softmax 平移、三组分数和停止条件。

## 运行评分程序

在课程材料根目录（`courses/materials/`）运行

```bash
cargo run --manifest-path projects/inference-engine/Cargo.toml
```

`src/main.rs` 是程序入口。`Cargo.toml` 和 `Cargo.lock` 随源码保存，构建产物位于已忽略的 `target/`。

从 Rust 数值示例继续阅读 QNN 模型来源时，按[QAIRT/QNN 模型来源与生成链](../../reading/推理引擎课程/QAIRT-QNN-模型来源与生成链.md)追踪 `model.cpp/model.bin`、模型 `.so`、`qnn-net-run` 和 HTP backend 的职责；本目录不包含 SDK 或厂商二进制。

## 记录和材料

- 审查后可公开的技术案例：`reading/推理引擎课程/作业/Wxx.md`。
- 经编辑的技术输出摘录：`assets/inference-course/Wxx/r1/`，修正后新增`r2/`。
- 大模型与SDK等：`local/inference-course/`，仅本地保存。

所有路径相对于课程材料根目录（`courses/materials/`）。具体命名、大小限制和版本记录见[提交规范](../../reading/推理引擎课程/提交规范.md)。示例用于学习与检验，不是完整的推理引擎。

个人原件与成绩保存到 `local/progress/inference/`；公布代码前检查内容，网站还需加入显式发布清单。W04 的历史实现保留一个空权重时跳过输入长度校验的已知问题，详见对应案例；不要将其视为生产实现。
