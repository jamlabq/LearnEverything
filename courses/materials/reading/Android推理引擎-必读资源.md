# Android Rust 推理引擎：必读资源与停止位置

- 制定日期：2026-11-26
- 最近选读建议：2026-12-08；按课程阶段、资源清单与 CS 自学指南组织阅读顺序
- 信息类型：助手推荐与资料核验，不代表用户已读或掌握
- 对应目标：[课程、作业与验收安排](../goals/Android-Rust-Qwen3推理引擎课程.md)
- 使用方法：按[2026-11-30 开始的周课表 v4](../goals/Android推理引擎-周课表.md)读指定部分；顺序为 NPU/HTP → GPU（Adreno Vulkan、NVIDIA CUDA）→ ARM CPU 完整后端。整本书、整个仓库都不是默认作业。

## 当前阅读入口（2026-12-08）

先看[阅读路线：选材理由、停止位置与 W 作业对应](推理引擎课程/阅读路线.md)。完成基础作业后，W10/W11 从[已有 CPU 程序到高通测试工具的导学](推理引擎课程/作业/W10.md)开始。R0—R15 继续用作资源索引，不按编号全读；补入 CMU10-414 的硬件/后端、MIT6.5940 的量化选讲，CS336 仅在相应阶段选读。阅读计入推理原有每周 6 小时，不改 v4 日历或成绩。

以下保留 11 月 29 日的历史建议及原依据。“下一步主读 Rust 第 3 章”不是当前待办，不要求重复完成已通过练习。D2L 网页会更新目录编号，阅读以节标题和本次路线中的可用入口为准。

## 历史选材：当时水平适合的教材与课程（2026-11-29）

建议先建立输入、权重、运算、预测之间的联系；编程、数学和框架基础按实际练习校准。

以下是助手的选材建议，不表示用户已读、采纳或需要同时学习三套资料。补充阅读不新增验收条件。

| 资料与角色 | 先读到哪里 | 对当前学习的用途 |
| --- | --- | --- |
| **《Rust程序设计语言》中文译本：编程主教材** | 第3章的变量、数值与数组、函数、控制流；随后按W03读引用/slice、Vec和Result | 将已经会手算的评分变成Rust函数；已有开发经验可以加快通用语法阅读，把注意力放在实际使用与Rust差异上 |
| **3Blue1Brown神经网络入门：解释概念的辅助课** | 第一课神经网络的结构、加权求和；第二课损失与如何调整参数，梯度先理解方向和作用 | 回答“系数是什么、为什么要乘加、系数怎样通过数据调整”；视频之外可读配图网页 |
| **《动手学深度学习》中文版：按问题查读的基础教材** | 2.1数组/shape/索引；2.3标量、向量、矩阵、张量、点积和矩阵乘法；3.1选读模型、损失、参数更新与预测 | 把术语和具体数组运算对应起来；为W03—W06的点积、矩阵运算及训练/推理区别提供背景 |

### 下一步主读：Rust第3章

[第三章入口](https://kaisery.github.io/trpl-zh-cn/ch03-00-common-programming-concepts.html)，具体是3.1、3.2、3.3、3.5；围绕`let`/`mut`、`f32`、固定数组及下标、函数参数/返回值、`if`/`for`。已有的W02评分程序就是阅读后的输出，不额外安排一套语法练习。完成第1章后，教材第2章猜数字游戏可选，不作为W02前置。

### 数字含义仍不清楚时：3Blue1Brown两节基础课

- [But what is a Neural Network?](https://www.3blue1brown.com/lessons/neural-networks/)：先看输入数值如何进入网络、权重和偏置如何参与计算，以及网络作为函数的含义。
- [Gradient descent, how neural networks learn](https://www.3blue1brown.com/lessons/gradient-descent/)：先理解用损失衡量预测与目标的差异，再通过参数更新尝试降低损失。多变量微积分细节可留待需要时补充，不要求先推导反向传播。

这两篇是英文配图正文并附视频，本次已读取网页，未核验视频播放与中文字幕可用性。示例以手写数字识别为背景，展示像素数值作为输入；语言模型的token/embedding另按R3与课表学习，不能直接将像素编码套成文字编码。

### 数组与预测的联系：D2L指定小节

- [2.1 数据操作](https://zh.d2l.ai/chapter_preliminaries/ndarray.html)：先看2.1.1入门和2.1.4索引/切片，认识shape、reshape和元素位置；广播、内存复用等按需回查。
- [2.3 线性代数](https://zh.d2l.ai/chapter_preliminaries/linear-algebra.html)：2.3.1—2.3.4认识数值对象，2.3.7—2.3.9连接点积、矩阵向量乘法和矩阵乘法。W03用点积，W04—W05用矩阵，不要求一次读完全部。
- [3.1 线性回归](https://zh.d2l.ai/chapter_linear-networks/linear-regression.html)：3.1.1.1模型、3.1.1.2损失、3.1.1.4参数更新的用途、3.1.1.5预测。先用少量输入理解权重、预测误差和训练的联系；解析解、正态分布推导及整套训练实现暂不展开。

D2L并非无先修要求的通俗读物。当前先看中文解释、形状和小算例；代码选PyTorch标签对照，遇到不认识的Python语法按具体行解释。无需为了当前选读安装所有框架或另开一门Python课程。能将一个公式中的数对应到输入、参数和结果，比看完章节数量更有用；该理解检查结合原作业，不新增提交。

### 基础连起来后再用的一本书

Sebastian Raschka的[Build a Large Language Model (From Scratch)](https://www.manning.com/books/build-a-large-language-model-from-scratch)，[作者配套代码](https://github.com/rasbt/LLMs-from-scratch)。当已经能解释矩阵形状、简单前向计算，并能阅读基本Python/PyTorch示例时，再依次选读第2章文本处理、第3章注意力、第4章GPT模型。作者将Python编程基础列为重要先修，不能因为有Android经验就默认已经满足。

它适合以后将token、embedding、注意力和完整前向串起来；当前不必与Rust和D2L并行完整学习。主要示例是GPT风格模型和PyTorch实现，不直接提供Qwen3 GGUF解析、高通HTP或CUDA/Vulkan推理引擎；这些仍以现有课表和对应平台资料为准。

本阶段不将CS336、完整《深度学习》理论教材或llama.cpp全源码作为主入口；它们的先修与阅读范围超过当前要解决的小问题。初学阶段将 Rust 第3章与 W02 评分函数相连，其他材料只在遇到对应疑问时选读。

核验范围：2026-11-29已访问Rust第3章入口、上述D2L三节、3Blue1Brown两篇正文、Raschka出版社说明与作者仓库；确认页面与相应主题。没有通读整本书、运行示例或验证视频/字幕，推荐不代表这些额外检查已完成。

## R0：眼前的第一课

[输入怎样变成输出](AI推理入门-输入怎样变成输出.md)，助手编写。只需加法和乘法，先看两个候选项的完整演算，再做一个变式。它是手工评分模型，不是训练过的语言模型。

输出：自己的两行算式与一句解释。这个材料只负责建立起点，不能替代后续教材和实际验证。

## R1：Rust，只学当前项目用到的部分

主资料：[《Rust 程序设计语言》中文译本](https://kaisery.github.io/trpl-zh-cn/)，对照[官方英文版](https://doc.rust-lang.org/book/)。中文译本是社区翻译。

- 第 1、3 章：Cargo、变量、数值类型、函数、循环。
- 第 4 章：所有权、引用、借用和 slice。用“函数接收一段数值，不复制整块模型数据”理解用途。
- 第 5、6 章：struct、enum、Option；结合 Tensor 和数据类型使用。
- 第 8 章只读 8.1 `Vec<T>`，第 9 章读 `Result` 与错误传播，第 11 章读测试。
- 模块、迭代器、线程与 FFI 在对应阶段补读；暂不要求宏、高级生命周期、异步网络或 unsafe 优化。

输出：自己写一个接受两个 `&[f32]` 的点积函数，处理长度不一致，并给出手算核对。先看教师示范，再独立写变式；这不是第一天就要完成的题。

## R2：把数组、矩阵、预测和损失联系起来

主资料：[《动手学深度学习》中文源文](https://github.com/d2l-ai/d2l-zh)。2026-12-08 将下列活动入口更新为已核对的网页，节标题优先于旧版编号。只读：

1. [数据操作](https://zh.d2l.ai/chapter_preliminaries/ndarray.html)：数组、shape、reshape 和索引。先跳过 GPU、广播高级用法和框架安装。
2. [线性代数](https://zh.d2l.ai/chapter_preliminaries/linear-algebra.html)：标量、向量、矩阵、张量、点积、矩阵与向量相乘、矩阵乘法。暂不要求证明和分解算法。
3. [线性回归](https://zh.d2l.ai/chapter_linear-regression/linear-regression.html)：只读模型、损失、训练与预测的关系。
4. [softmax 回归](https://zh.d2l.ai/chapter_linear-classification/softmax-regression.html)：softmax 运算、损失函数、预测。先理解用途，不以推导反向传播作为推理入门门槛。

输出：手算 `2×3` 矩阵乘 3 维向量，标出结果形状；解释为什么分数与概率不同、为什么生成时通常不更新权重。后续实现稳定 softmax，并与教师提供的独立参考结果比较。

## R3：先看到 Transformer 的数据如何流动

主资料：3Blue1Brown 的 [Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt) 与 [Attention in transformers, step-by-step](https://www.3blue1brown.com/lessons/attention)。英文视频与网页讲解，可配合可用的字幕；字幕可用性未逐项核验。遇到术语由助手用中文拆解。

先看第一篇中 token、embedding、输出分数的说明；掌握矩阵乘法后再看注意力一篇。不要一次背所有名词。

补充查阅：[D2L 注意力评分函数](https://github.com/d2l-ai/d2l-zh/blob/master/chapter_attention-mechanisms/attention-scoring-functions.md)中缩放点积与掩蔽 softmax。

输出：一个只有 2—3 个位置的注意力演算，标清 Q、K、V 的形状；用改变未来位置输入的实验说明因果掩码的作用。后续做缓存开关前后的数值对比。

## R4：看懂一个小型 CPU 推理实现

主资料：[karpathy/llama2.c](https://github.com/karpathy/llama2.c)，可对照[上游源码](https://github.com/karpathy/llama2.c/blob/master/run.c)。

阅读顺序：`run.c` 的 `matmul` → `rmsnorm` → `softmax` → `forward`；每次只跟一个算子或一个 token。`model.py` 作为 PyTorch 对照，助手负责提供可核对的小输入与输出，不要求用户同时精通 Python。

输出：在 Rust 中实现对应小算子，逐步组成一个微型解码器；能解释输入输出、内存布局、缓存生命周期和错误案例。

边界：它主要展示 Llama 2，不完整覆盖 Qwen3，不支持本目标所需的全部 GGUF/K-quant 行为。这里学的是小型实现的组织方式，不能把它直接重命名为 Qwen3 引擎。

## R5：最终目标模型的权威说明与实际实现

必读：

- [Qwen3-8B 官方模型卡](https://huggingface.co/Qwen/Qwen3-8B)：模型结构、推理示例、thinking/non-thinking 与模板说明。
- [官方 config.json](https://huggingface.co/Qwen/Qwen3-8B/blob/main/config.json)：hidden size、层数、head 数、KV head 数、head_dim、RoPE 参数。
- [Qwen3-8B-GGUF](https://huggingface.co/Qwen/Qwen3-8B-GGUF)：权重发布说明；实际运行仍以所选文件哈希和元数据为准。
- [llama.cpp 的 Qwen3 实现](https://github.com/ggml-org/llama.cpp/blob/master/src/models/qwen3.cpp)：读 Q/K 归一化、RoPE、GQA、前馈和残差连接。[固定版本源码](https://github.com/ggml-org/llama.cpp/blob/47c786924ad1ab7e91da2cdc72fcdb563780c2bd/src/models/qwen3.cpp)可用于稳定对照。

输出：把 config 中的参数映射到自己一层实现的张量形状；用同一输入、同一权重与独立参考比较中间值。特别检查 Q/K norm、分组查询注意力、RoPE 配对约定和模板生成的 token ID。

停止位置：只支持本次 dense Qwen3 目标。MoE、多模态、长上下文扩展、分布式训练不列入本课程。

## R6：GGUF 与 Q4_K_M，按实际文件支持

主资料：[GGUF 规范](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md)的文件结构、类型、对齐、标准键值和张量命名。

量化以 llama.cpp/ggml 的实现为依据：

- [ggml-common.h](https://github.com/ggml-org/llama.cpp/blob/master/ggml/src/ggml-common.h)：`block_q4_K`、`block_q6_K`、`QK_K`。
- [ggml-quants.c](https://github.com/ggml-org/llama.cpp/blob/master/ggml/src/ggml-quants.c)：`dequantize_row_q4_K`、`dequantize_row_q6_K`。先讲普通整数映射与 scale，再看具体打包，不能直接从位运算开始猜。

输出：Rust 解析器列出目标 GGUF 的张量清单；Q4_K、Q6_K 块解码与固定版本参考实现对齐；量化矩阵乘法与小块解码后的 FP32 结果对比。还需理解块内 FP16 scale 的读取，即使文件中没有单独的 F16 张量。

Q4_K_M 是量化配方名，不是每个张量统一使用的一种四位格式。教学用目标文件包含 Q4_K、Q6_K、F32 三类张量；实际文件需自行核对；不要先做“通用所有 GGUF 模型”支持。

## R7：Rust 部署到 Android

主资料：[Rust Android target 支持说明](https://doc.rust-lang.org/rustc/platform-support/android.html)、[cargo-ndk](https://github.com/bbqsrc/cargo-ndk)。只读 `aarch64-linux-android`、NDK/API、构建和运行所需的内容。

输出：固定 Rust、NDK、target 和依赖版本，在平板运行一个自己的数值程序并核对输出；保存可重现的构建命令。先做 native 命令行，再在需要时加薄层 JNI/Android UI。

不因能读 C++ 就默认已经熟悉交叉编译或 Rust ABI。现有部署脚本仅作为参考材料。

## R8：Adreno GPU 计算，Rust 与 Vulkan 后端

主资料：

- [Learn Wgpu：Intro to Compute Pipelines](https://sotrh.github.io/learn-wgpu/compute/introduction/)，读计算流程、buffer、bind group、compute pipeline、dispatch、读回。
- [wgpu 官方 hello_compute 示例](https://github.com/gfx-rs/wgpu/tree/trunk/examples/standalone/01_hello_compute)，重点看 `src/main.rs` 和 `shader.wgsl`。首次使用时固定发布版本或提交；不要混用教程、最新分支和旧版本 API。
- [wgpu API](https://docs.rs/wgpu/latest/wgpu/)及 [Limits](https://docs.rs/wgpu/latest/wgpu/struct.Limits.html)，重点查设备能力、buffer/binding 上限、workgroup 限制。
- [WGSL 规范](https://www.w3.org/TR/WGSL/)仅按需查 storage buffer、对齐、compute entry point、workgroup 和屏障，不通读规范。
- [Android Vulkan 官方说明](https://developer.android.com/ndk/guides/graphics/getting-started)用于平台支持核对。

输出顺序：GPU 向量加法 → 矩阵乘法 → 量化块计算 → Qwen3 一层 → 完整模型。必须记录所选 adapter/Vulkan 后端，不能把软件适配器或 CPU 回退当作 Adreno 成功。

wgpu 管理设备、资源和命令提交；学习者编写核心推理 WGSL 算子与执行流程。GPU 可使用 f32 起步，f16、subgroup 等必须查询并启用支持后再优化。

本节负责Adreno路径；NVIDIA CUDA另见R14—R15。wgpu/Vulkan在NVIDIA上运行成功不算完成CUDA课程，也不能代替Adreno真机结果。

## R9：正确比较性能

主资料：[llama-bench](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench)，读 prompt processing、text generation、线程、GPU offload 和输出字段。对应[固定版本文档](https://github.com/ggml-org/llama.cpp/blob/47c786924ad1ab7e91da2cdc72fcdb563780c2bd/tools/llama-bench/README.md)。

输出：同模型、同 prompt token IDs、同上下文/输出长度条件下，分别记录 prefill、decode、首 token 时间、峰值内存及重复测量结果。模型加载时间单列；GPU 同时记录 kernel 与端到端耗时，等待真正完成后计时。

ARM NEON、直接 Vulkan/ash、OpenCL 是后续按瓶颈选择的资料。NPU/QNN 现为先行主线，资源见 R10—R12。不同硬件不预设速度排名；制品量化不同也必须注明，解释原因比挑选最好看的一次结果更重要。

## R10：Qualcomm NPU／HTP 与 QAIRT/QNN

2026-12-08 当前起点先读 [W10 导学](推理引擎课程/作业/W10.md)及[阅读路线](推理引擎课程/阅读路线.md)。下列 SDK 介绍页本次仅返回 JavaScript 页面壳，不声称取得正文；接口/兼容性以匹配版本的本地 SDK 文档与实际证据为准，官方 Genie 原文和 ORT QNN 页面可用作补充，不能代替具体版本支持表。

必读入口：[Qualcomm AI Engine Direct 官方介绍](https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct-sdk)、[QAIRT 获取入口](https://softwarecenter.qualcomm.com/catalog/item/Qualcomm_AI_Runtime_Community)。实际采用的 SDK 安装包内文档作为版本依据，读平台/固件支持、HTP backend、sample app、tensor/graph、量化类型、profiling 与错误码。不能从系统已有某个 .so 推定版本兼容。

辅助对照：[ONNX Runtime QNN EP 文档](https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html)的 HTP 配置、模型要求、算子支持、上下文缓存与 profiling。EP 的支持范围只是该接入层的限制，不自动代表所有 QNN/Genie 路径；本课程不额外开发一套完整 ORT 后端。

输出：SM8850P 的 SDK/固件/运行库兼容表，实际 HTP 小图执行证据，输入输出与数值参考，明确 CPU 辅助与回退。版本或权限阻塞记录具体事实，不当作个人学习能力不足。

## R11：Rust 调用厂商接口

主资料：[Rust 官方书 unsafe Rust / extern](https://doc.rust-lang.org/book/ch20-01-unsafe-rust.html)、[Rust Nomicon FFI](https://doc.rust-lang.org/nomicon/ffi.html)。先读 C ABI、指针和缓冲区、错误返回、回调生命周期；由导师用最小示范讲解，暂不通读 unsafe 编程。

QNN/Genie 示例常使用 C/C++；通过薄 C ABI shim 连接 Rust，明确谁分配、谁释放，避免假定直接调用 C++ 类的 ABI。保存与 SDK 版本匹配的头文件接口和构建信息；学习者须理解边界，不要求手写厂商内核。

输出：Rust 调用小图、运行时句柄、回调/取消、异常与重复释放检查。集成成功不等于掌握 SDK 内部实现。

## R12：高通设备上的 LLM 与 Genie

主资料：[Qualcomm 官方 llm_on_genie 教程](https://github.com/qualcomm/ai-hub-apps/blob/main/tutorials/llm_on_genie/README.md)，阅读顺序为要求 → QAIRT版本匹配 → bundle准备 → Android运行 → C++接口示例。教程以Qwen3-4B示范，并覆盖Snapdragon 8 Elite Gen 5；不能将示例模型/设备扩成所有8B制品已支持。

目标核验：[Qwen3-8B 的 AI Hub 页面](https://aihub.qualcomm.com/models/qwen3_8b)与[原始 Qwen3 模型卡](https://huggingface.co/Qwen/Qwen3-8B)。逐项核对下载/编译制品、目标设备、运行时版本、tokenizer、上下文、量化和许可；保留来源/哈希链。

输出：先教学小模型，再目标8B；每一步保存Rust接入、实际HTP放置、停止/重置、内存和质量证据。NPU是否允许改用同源适配格式当前待确认；QNN/Genie图制品不能直接称作原Q4_K_M.gguf，不能擅自改掉目标。

厂商Runtime可能接管生成、KV和采样。作业明确哪些由厂商实现、哪些由学习者实现，分别验收；不要求用不同量化的制品做逐位相同的比较。

## R13：GGUF 的 Hexagon 路径与版本限制（路线核验时读）

对照资料：[固定版本 Hexagon 后端](https://github.com/ggml-org/llama.cpp/blob/47c786924ad1ab7e91da2cdc72fcdb563780c2bd/ggml/src/ggml-hexagon/ggml-hexagon.cpp)、[构建设置](https://github.com/ggml-org/llama.cpp/blob/47c786924ad1ab7e91da2cdc72fcdb563780c2bd/ggml/src/ggml-hexagon/CMakeLists.txt)。先读算子支持判断、权重dtype与SDK要求，不通读所有内核。

2026-11-26 核对的固定提交 `47c786924ad1ab7e91da2cdc72fcdb563780c2bd` 中，矩阵乘法支持函数没有列 Q4_K/Q6_K，而目标GGUF包含这两种类型；因此不能假定加一个Hexagon开关就能把该文件的核心计算放上NPU。此结论只针对所读版本；将来若选择别的后端/版本，须重新取证。

输出：按模型张量/算子列“支持、回退、需适配、待验证”，区分QNN/Genie图路线与GGUF后端路线。它们利用同类硬件但制品和接口不相同；最终按用户确认的格式要求决定，不在课程中并行实现所有路线。

## R14：NVIDIA CUDA，设备代码与执行原理

主资料均为NVIDIA官方文档，按周读以下范围，不要求通读：

- [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/)：W57—W58读设备属性、host/device、kernel、grid/block/thread、内存分配与复制、启动/执行错误和同步；W59读矩阵索引、global/shared memory、合并访存和屏障；W61—W62按需要读归约、warp与stream顺序。
- [CUDA C++ Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/)：W59读数值正确性与浮点误差；W64—W67读数据传输、设备内存、带宽和计时。先保证正确，再讨论优化；Tensor Core、复杂流水线和多GPU通信暂不要求。
- [CUDA Compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/)与[GPU/compute capability清单](https://developer.nvidia.com/cuda-gpus)（旧卡查[历史清单](https://developer.nvidia.com/cuda-legacy-gpus)）：W57核对实际型号、驱动和toolkit支持范围。不能从“支持CUDA”推出任意新toolkit都支持这张卡。
- [nvcc官方手册](https://docs.nvidia.com/cuda/cuda-compiler-driver-nvcc/)：R15配合阅读编译阶段、`--gpu-architecture`/`--gpu-code`、PTX与cubin的区别。按实际设备选目标并记录版本。

输出：Rust启动自己写的CUDA C++ kernel；先向量、矩阵，再Q4_K/Q6_K、Norm/RoPE、Attention/KV，最后完整Qwen3。每步保存独立参考、误差、边界尺寸、同步和设备执行证据。W64之后按真实可用显存验证原8B模型，区分全驻留、分层传输与CPU计算回退；小模型成功不能替代8B验收。

阅读边界：WGSL与CUDA C++共用数学规则和测试输入，设备代码、资源管理与编译过程分别学习。这里“主工程用Rust”不意味着CUDA kernel也必须用Rust编写。

## R15：Rust 接入 CUDA，先建立最小可解释路径

主资料：[cudarc文档与示例](https://docs.rs/cudarc/latest/cudarc/)，这是第三方Rust库，不是NVIDIA官方Rust SDK。W57锁定与实际toolkit兼容的库版本，先看Driver API封装的设备/上下文、内存、module/function与launch示例；W58补读stream、同步、释放时机和错误返回。以所锁版本API为准，不混用不同版本教程。

配套：[CUDA Driver API](https://docs.nvidia.com/cuda/cuda-driver-api/)仅按需查设备、上下文、module、内存、stream与kernel launch；[nvcc](https://docs.nvidia.com/cuda/cuda-compiler-driver-nvcc/)负责将`.cu`编译为适合目标设备的PTX/cubin，Rust负责加载和启动。先由导师提供一个能运行的最小示范，再让学习者独立改输入、布局和边界检查；不要求一开始手写全部FFI。使用库的安全封装，并理解底层unsafe调用依赖的指针、长度、参数类型及生命周期条件。

输出：设备型号/显存/OS/驱动、toolkit和cudarc版本、编译目标、构建与运行命令，外加Rust→分配/复制→启动→同步→读回的实际日志。解释`nvidia-smi`中的CUDA Version与已安装toolkit版本的区别；主机Rust编译通过不能单独证明CUDA kernel执行过。

只有确有库兼容阻塞时才评估薄C ABI封装等替代接入，不同时维护多套CUDA绑定；仍以同一数值与真实设备标准检阅。

## 核验与阅读边界

资源经过入口与相关内容核验，不代表所有教材已通读或示例已运行。外链和 API 会变化，开始每阶段时应锁定版本。

本列表包含教材、视频、规范和参考源码，各自负责不同问题。W01 从 R0、R1 的入门部分开始；其他资源按周课表使用。助手负责先讲清当周的新概念、提供演算与参考输出，再布置需要独立完成的变式。

同日硬件修订时补充R10—R13：已读取Qualcomm SDK介绍、官方Genie教程、AI Hub Qwen3-8B页面和ORT QNN说明，并核对固定版本 Hexagon 类型支持；未实测SDK/固件/8B部署。本表不据网页介绍宣称设备验证通过。

CUDA 文档与绑定必须匹配实际型号、驱动、toolkit 和显存；网页可读不等于设备已经兼容。
